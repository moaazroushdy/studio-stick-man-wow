#!/usr/bin/env python3
"""render.py - the HTML motion-graphics lane: lint, then one clock, then an encoded film.

    python3 build/mg/render.py --spec build/specs/mg1.spec.json --out out/mg1.mp4

The order is the contract:
  1. lint (build/mg/lint.py)          - a spec that fails is never opened in a browser
  2. the page (build/mg/timeline.py)  - one clock, MG.seek(t), no animation of its own
  3. the frames (build/mg/cdp.py)     - Chrome seeks, this script photographs, ffmpeg encodes
  4. the sound                        - cues placed on the events, then measure/close/measure
  5. the record                       - out/<film>.labels.json, .frames.json, .render.json

Colour and loudness follow AGENTS.md "measure the output, do not trust the filter": the four
colour tags and the -x264-params half that carries primaries and transfer are written on every
encode, and the delivered file's loudness is measured again after the encode, not before it.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint as lint_mod          # noqa: E402
import timeline                  # noqa: E402
from cdp import Chrome           # noqa: E402
from PIL import Image            # noqa: E402
import io                        # noqa: E402

COLOUR = ["-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
          "-color_primaries", "bt709", "-color_trc", "bt709"]


def x264_range_params():
    """The same colour metadata, in the spelling this build of x264 accepts.

    The four plain flags above leave transfer and primaries unset on this ffmpeg build, so the
    x264 parameter string carries them into the stream. Its range token is spelled `tv` on the
    build CI uses and `limited` on the build in this container: x264 refuses `range=tv` here with
    "Error parsing option 'range = tv'". Both spellings write the same tag, so the encoder tries
    `tv` first, falls back to `limited`, and the report records which one answered. That is a
    difference between two x264 versions, not a difference between two colours.
    """
    return ["colorprim=bt709:transfer=bt709:colormatrix=bt709:range=tv",
            "colorprim=bt709:transfer=bt709:colormatrix=bt709:range=limited"]


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def measure_loudness(path):
    """Integrated LUFS and true peak of the file itself."""
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
               "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)
    return (float(i[-1]) if i else None), (float(p[-1]) if p else None)


def build_audio(spec, R, out_wav, audio_dir):
    """Place a cue on every event that declares one, then close the loudness gap by measuring."""
    dur = float(spec["duration_s"])
    target = float(R["mg.loudness_target_lufs"])
    band = R["mg.loudness_band"]
    cues = []
    for sc in spec["scenes"]:
        for e in sc.get("events") or []:
            if e.get("sfx"):
                cues.append((float(e["t"]), str(e["sfx"]), float(e.get("gain", 0.0))))
    if not cues:
        return None, {"cues": 0}
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
           "-i", f"anullsrc=r=48000:cl=stereo", "-t", str(dur)]
    for _, path, _g in cues:
        cmd += ["-i", str(audio_dir / path)]
    parts, mix = [], []
    for i, (t, _path, g) in enumerate(cues):
        ms = int(round(t * 1000))
        parts.append(f"[{i + 1}:a]volume={g}dB,adelay={ms}|{ms},aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[c{i}]")
        mix.append(f"[c{i}]")
    graph = ";".join(parts) + f";[0:a]{''.join(mix)}amix=inputs={len(cues) + 1}:duration=first:normalize=0[mix]"
    raw = out_wav.with_name(out_wav.stem + ".raw.wav")
    r = run(cmd + ["-filter_complex", graph, "-map", "[mix]", "-t", str(dur), str(raw)])
    if r.returncode != 0:
        raise RuntimeError("audio mix failed: " + r.stderr[-800:])

    # measure -> close the gap -> measure. loudnorm alone reported -16 when asked for -14.
    passes = []
    cur = raw
    for step in range(3):
        I, P = measure_loudness(cur)
        passes.append({"pass": step + 1, "lufs": I, "true_peak_dbtp": P})
        if I is None:
            raise RuntimeError("loudness could not be measured on " + str(cur))
        if band[0] <= I <= band[1] and P is not None and P <= -0.5:
            break
        gain = target - I
        # a sparse click track has a 13 dB crest, so gain alone always ended against the limiter,
        # which gave the gain straight back (three passes, still -15.5 LUFS, 30 Dec 2026). A gentle
        # compressor brings the crest down first, and then the gain can reach the band.
        limiter = "acompressor=threshold=0.06:ratio=3:attack=4:release=120,alimiter=limit=0.88:level=disabled"
        nxt = out_wav if step == 2 else out_wav.with_name(out_wav.stem + f".p{step + 2}.wav")
        r = run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(cur),
                 "-af", f"volume={gain:.2f}dB,{limiter}", "-ar", "48000", "-ac", "2", str(nxt)])
        if r.returncode != 0:
            raise RuntimeError("loudness correction failed: " + r.stderr[-500:])
        cur = nxt
    if cur != out_wav:
        shutil.copyfile(cur, out_wav)
    I, P = measure_loudness(out_wav)
    return out_wav, {"cues": len(cues), "passes": passes, "final_lufs": I, "final_true_peak_dbtp": P,
                     "target_lufs": target, "band": band}


def capture(spec, spec_path, out_path, html):
    """Seek and photograph every frame. Writes out/<film>_frames/NNNNNN.png and the records."""
    fps, dur = int(spec["fps"]), float(spec["duration_s"])
    W, H = int(spec["width"]), int(spec["height"])
    n = int(round(dur * fps))
    fdir = out_path.with_name(out_path.stem + "_frames")
    if fdir.exists():
        shutil.rmtree(fdir)
    fdir.mkdir(parents=True)
    hashes, labels = [], []
    chrome = Chrome(W, H)
    try:
        chrome.goto(html)
        for i in range(n):
            t = i / fps
            chrome.seek(t)
            png = chrome.shot("jpeg")
            hashes.append(hashlib.sha256(png).hexdigest())
            (fdir / f"{i:06d}.jpg").write_bytes(png)
            if i % 6 == 0:
                r = chrome.call("Runtime.evaluate",
                                {"expression": "JSON.stringify(window.MG.labels())", "returnByValue": True})
                labels.append({"t": round(t, 2), "items": json.loads(r["result"]["value"])})
    finally:
        chrome.close()
    label_path = out_path.with_suffix(".labels.json")
    label_path.write_text(json.dumps(labels, ensure_ascii=False), encoding="utf-8")
    (out_path.with_suffix(".frames.json")).write_text(json.dumps(hashes), encoding="utf-8")
    return {"frames": n, "frames_dir": str(fdir), "frame_sha256": {
        "count": len(hashes), "first": hashes[0], "last": hashes[-1],
        "all": hashlib.sha256("".join(hashes).encode()).hexdigest()}, "labels": str(label_path)}


def encode(spec, out_path, audio_dir):
    """Encode the captured frames with the sound, then measure the delivered file."""
    R = lint_mod.rules()
    fps = int(spec["fps"])
    fdir = out_path.with_name(out_path.stem + "_frames")
    if not (fdir / "000000.jpg").exists():
        raise RuntimeError(f"no captured frames in {fdir}; run the capture stage first")
    wav, audio_report = build_audio(spec, R, out_path.with_suffix(".audio.wav"), audio_dir)
    base = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps),
            "-i", str(fdir / "%06d.jpg")]
    if wav:
        base += ["-i", str(wav)]
    tail = ["-preset", "veryfast", "-crf", "19"] + COLOUR + ["-movflags", "+faststart"]
    if wav:
        tail += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
    used, err = None, ""
    for params in x264_range_params():
        r = run(base + ["-c:v", "libx264"] + tail + ["-x264-params", params, str(out_path)])
        if r.returncode == 0:
            used = params
            break
        err = r.stderr[-800:]
    if used is None:
        raise RuntimeError("ffmpeg encode failed with both x264 range spellings: " + err)
    print(f"  colour: x264 range token accepted: {used.split('range=')[-1]}")
    I, P = measure_loudness(out_path)
    fix = []
    for step in range(2):
        if I is not None and R["mg.loudness_band"][0] <= I <= R["mg.loudness_band"][1] and P is not None and P <= -0.5:
            break
        gain = float(R["mg.loudness_target_lufs"]) - float(I)
        tmp = out_path.with_name(out_path.stem + f".remux{step}.mp4")
        r = run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_path),
                 "-c:v", "copy", "-af",
                 f"volume={gain:.2f}dB,alimiter=limit=0.88:level=disabled",
                 "-c:a", "aac", "-b:a", "192k", str(tmp)])
        if r.returncode != 0:
            raise RuntimeError("loudness remux failed: " + r.stderr[-500:])
        shutil.move(str(tmp), str(out_path))
        I, P = measure_loudness(out_path)
        fix.append({"step": step + 1, "gain_db": round(gain, 2), "lufs": I, "true_peak_dbtp": P})
    audio_report = dict(audio_report or {})
    audio_report["remux_passes"] = fix
    return {"delivered_lufs": I, "delivered_true_peak_dbtp": P, "audio": audio_report,
            "x264_range_token": used.split("range=")[-1],
            "colour_tags": {"pix_fmt": "yuv420p", "color_range": "tv", "colorspace": "bt709",
                            "color_primaries": "bt709", "color_trc": "bt709",
                            "x264_params": used}}


def measure_motion(mp4, spec_path):
    """Run the lane's motion measurement on the film that was just encoded."""
    r = run([sys.executable, str(Path(__file__).resolve().parent / "motion_qc.py"),
             "--film", str(mp4), "--spec", str(spec_path), "--strip"])
    if r.returncode != 0:
        raise RuntimeError("motion_qc failed: " + (r.stderr or r.stdout)[-600:])
    return {"ok": True, "mg_json": str(mp4.with_suffix(".mg.json")),
            "summary": (r.stdout or "").strip().splitlines()[0] if r.stdout.strip() else ""}


def write_listen(spec, mp4, rep):
    """The sound ledger the gate asks for, written from the cues the render actually placed."""
    cues = []
    for sc in spec["scenes"]:
        for e in sc.get("events") or []:
            if e.get("sfx"):
                cues.append((float(e["t"]), str(e["sfx"]), str(e.get("what", ""))))
    cues.sort()
    rows = ["# LISTEN — " + spec["film"] + f" ({spec['duration_s']:g} s)", "",
            "| Time | Cue | What is heard |", "|---|---|---|"]
    for t, f, what in cues:
        rows.append(f"| {t:.2f} s | {f} | {what} |")
    rows += ["", "The bed is silence by design: this lane carries sound effects only, so every picture "
                 "change has a sound and nothing covers the words.",
             f"Levels were closed by measuring the delivered file, not the mix: "
             f"{rep.get('delivered_lufs')} LUFS integrated, {rep.get('delivered_true_peak_dbtp')} dBTP "
             f"true peak."]
    path = mp4.with_name(mp4.stem + "_LISTEN.md")
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")
    return {"path": str(path), "cues": len(cues)}


def render(spec_path, out_path, audio_dir, second_pass=None, keep_html=None, stage="all"):
    spec_path, out_path = Path(spec_path), Path(out_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    R = lint_mod.rules()
    fails, notes = lint_mod.lint(spec, R, (Path(__file__).resolve().parent / "engine.js").read_text(encoding="utf-8"))
    if fails:
        for f in fails:
            print("  FAIL  " + f)
        raise SystemExit(f"lint refused the spec: {len(fails)} failure(s); no browser was opened")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    html = Path(keep_html) if keep_html else out_path.with_suffix(".html")
    timeline.write(spec_path, html)

    # the two stages write one record: a capture run and an encode run are halves of the same film,
    # and overwriting the file left the encode half without the frame hashes it was measured against.
    rpath = out_path.with_suffix(".render.json")
    rep = {}
    if rpath.exists():
        try:
            rep = json.loads(rpath.read_text(encoding="utf-8"))
        except Exception:
            rep = {}
    rep.update({"film": spec["film"], "spec": str(spec_path), "html": str(html), "mp4": str(out_path),
           "fps": int(spec["fps"]), "duration_s": float(spec["duration_s"]),
           "size": [int(spec["width"]), int(spec["height"])]})
    if stage in ("all", "capture"):
        rep.update(capture(spec, spec_path, out_path, html))
    if stage in ("all", "encode"):
        rep.update(encode(spec, out_path, audio_dir))
        # The gate reads the motion measurement and the sound ledger, so the render writes them:
        # a lane that only produces them when somebody remembers to run a second command is a lane
        # whose gate fails on a fresh clone (found in review, 30 Dec 2026: gate_mg.py raised
        # FileNotFoundError for out/mg1.mg.json on a tree rendered from the patch).
        rep["measurement"] = measure_motion(out_path, spec_path)
        rep["listen"] = write_listen(spec, out_path, rep)
    (out_path.with_suffix(".render.json")).write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    if second_pass:
        Path(second_pass).write_text(json.dumps(json.loads((out_path.with_suffix(".frames.json")).read_text()), ensure_ascii=False), encoding="utf-8")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--audio-dir", default=str(ROOT / "audio-library" / "starter"))
    ap.add_argument("--frames-out", default=None, help="also write the frame hashes here")
    ap.add_argument("--keep-html", default=None)
    ap.add_argument("--stage", default="all", choices=["all", "capture", "encode"],
                    help="all in one go, or the two stages separately on a slow box")
    a = ap.parse_args(argv)
    rep = render(a.spec, a.out, Path(a.audio_dir), a.frames_out, a.keep_html, a.stage)
    keep = [k for k in ("film", "frames", "duration_s", "delivered_lufs", "delivered_true_peak_dbtp",
                        "frame_sha256") if k in rep]
    print(json.dumps({k: rep[k] for k in keep}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
