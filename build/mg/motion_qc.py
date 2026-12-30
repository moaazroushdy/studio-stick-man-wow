#!/usr/bin/env python3
"""motion_qc.py - the numeric motion QC of the layered-motion lane, measured off the encoded file.

    python3 build/mg/motion_qc.py --film out/mg1.mp4 --spec build/specs/mg1.spec.json --strip

skills/layered-motion-design asks for numbers, not impressions: a motion strip, a frame-difference
measurement, an event count per scene, a camera move per scene and at least three moving layers.
This is that measurement, and build/mg/gate_mg.py refuses the film when a number is out of band.

What is measured, and on what:
  * frame difference     mean absolute difference between consecutive frames at 270x480, in 0..1
  * static stretch       the longest run of frames whose difference is under mg.static_diff_max
  * visual event         a run of frames whose difference is at or above mg.event_diff_min, counted once
  * layers               for every layer the spec declares, the energy inside that layer's own
                         rectangle across the scene; a layer under mg.layer_motion_min did not move
  * camera               declared per scene in the spec (a spec fact), reported here per scene
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
W, H = 270, 480


def rules():
    lib = json.loads((ROOT / "skills" / "rules.json").read_text(encoding="utf-8"))
    return {r["id"]: r["value"] for r in lib["rules"]}


def frames(mp4, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={W}:{H}",
                          "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True)
    if raw.returncode != 0:
        raise RuntimeError("could not decode " + str(mp4) + ": " + raw.stderr.decode()[-400:])
    buf = np.frombuffer(raw.stdout, dtype=np.uint8)
    n = len(buf) // (W * H)
    return buf[: n * W * H].reshape(n, H, W).astype(np.float32) / 255.0


def content_share(F):
    """How much of the stage band carries something that is not the background.

    A frame can change and still be empty: at a scene cut the picture differs from the frame
    before it, so a difference measure calls it motion and moves on. This asks the other question -
    is there anything on the stage - by averaging 10x10 blocks (which turns the dot grid into a
    faint uniform tint) and counting the blocks that sit away from the frame's own background.
    """
    n, h, w = F.shape
    B = 10
    Hd, Wd = h // B, w // B
    D = F[:, : Hd * B, : Wd * B].reshape(n, Hd, B, Wd, B).mean(axis=(2, 4))
    stage = D[:, int(Hd * 0.28): int(Hd * 0.80), :]
    out = np.zeros(n, dtype=np.float32)
    for i in range(n):
        vals = stage[i].ravel()
        hist = np.bincount((vals * 255).astype(int).clip(0, 255), minlength=256)
        modal = float(hist.argmax()) / 255.0
        out[i] = float((np.abs(vals - modal) > 0.05).mean())
    return out


def measure(mp4, spec, R):
    fps = int(spec["fps"])
    F = frames(mp4, fps)
    n = len(F)
    diff = np.zeros(n, dtype=np.float32)
    diff[1:] = np.abs(F[1:] - F[:-1]).mean(axis=(1, 2))

    still_floor = float(R["mg.static_diff_max"])
    event_floor = float(R["mg.event_diff_min"])
    layer_floor = float(R["mg.layer_motion_min"])

    # longest static stretch
    longest, longest_at, run, run_start = 0.0, 0.0, 0, 0
    for i, d in enumerate(diff):
        if d < still_floor:
            if run == 0:
                run_start = i
            run += 1
            if run > longest * fps:
                longest, longest_at = run / fps, run_start / fps
        else:
            run = 0

    # empty frames: the run where the stage carries nothing at all
    share = content_share(F)
    empty_floor = float(R["mg.min_content_share"])
    empty_longest, empty_at, run_e, start_e = 0.0, 0.0, 0, 0
    for i, c in enumerate(share):
        if c < empty_floor:
            if run_e == 0:
                start_e = i
            run_e += 1
            if run_e > empty_longest * fps:
                empty_longest, empty_at = run_e / fps, start_e / fps
        else:
            run_e = 0

    # events: a run of frames above the event floor counts once
    events, i = [], 0
    while i < n:
        if diff[i] >= event_floor:
            j = i
            while j + 1 < n and diff[j + 1] >= event_floor:
                j += 1
            events.append({"t": round(i / fps, 2), "frames": j - i + 1,
                           "peak": round(float(diff[i:j + 1].max()), 4)})
            i = j + 1
        else:
            i += 1

    scenes = []
    for sc in spec["scenes"]:
        a, b = int(round(float(sc["start_s"]) * fps)), int(round(float(sc["end_s"]) * fps))
        a, b = max(0, a), min(n, b)
        seg = diff[a:b]
        ev = [e for e in events if a / fps <= e["t"] < b / fps]
        gap_floor = float(R["mg.max_event_gap_s"])
        marks = [float(sc["start_s"])] + [e["t"] for e in ev] + [float(sc["end_s"])]
        gap = max(y - x for x, y in zip(marks, marks[1:])) if len(marks) > 1 else float("inf")
        layers = []
        for L in sc.get("layers") or []:
            x0, y0, w, h = L["rect"]
            sx, sy = W / float(spec["width"]), H / float(spec["height"])
            xs, ys = int(x0 * sx), int(y0 * sy)
            ws, hs = max(2, int(w * sx)), max(2, int(h * sy))
            xs, ys = min(xs, W - 2), min(ys, H - 2)
            ws, hs = min(ws, W - xs), min(hs, H - ys)
            energy = float(np.abs(F[a + 1:b, ys:ys + hs, xs:xs + ws] - F[a:b - 1, ys:ys + hs, xs:xs + ws]).mean()) if b - a > 1 else 0.0
            layers.append({"id": L["id"], "role": L.get("role"), "energy": round(energy, 5),
                           "moving": energy >= layer_floor})
        scenes.append({
            "id": sc["id"], "start_s": sc["start_s"], "end_s": sc["end_s"],
            "camera": (sc.get("camera") or {}).get("move"),
            "events_measured": len(ev), "events_declared": len(sc.get("events") or []),
            "event_times": [e["t"] for e in ev], "largest_event_gap_s": round(gap, 2),
            "still_s": round(float((seg < still_floor).mean() * (b - a) / fps), 2),
            "empty_s": round(float((share[a:b] < empty_floor).sum()) / fps, 2),
            "layers_moving": sum(1 for l in layers if l["moving"]), "layers_declared": len(layers),
            "layers": layers,
        })

    return {
        "mp4": str(mp4), "fps": fps, "frames": n, "duration_s": round(n / fps, 2),
        "thresholds": {"static_diff_max": still_floor, "event_diff_min": event_floor,
                       "layer_motion_min": layer_floor},
        "longest_static_stretch_s": round(longest, 2), "longest_static_at_s": round(longest_at, 2),
        "longest_empty_s": round(empty_longest, 2), "longest_empty_at_s": round(empty_at, 2),
        "content_share_min": round(float(share.min()), 4),
        "content_share_mean": round(float(share.mean()), 4),
        "events_total": len(events), "events": events,
        "mean_frame_diff": round(float(diff[1:].mean()), 4),
        "scenes": scenes,
    }


def strip(mp4, out_path, every_s=2.0, cols=6):
    """One frame every `every_s` seconds, in one image: the strip skill 09 asks for."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", str(mp4)], capture_output=True, text=True).stdout.strip())
    times = [i * every_s for i in range(int(dur // every_s) + 1) if i * every_s < dur]
    tw, th = 216, 384
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (18, 20, 24))
    for k, t in enumerate(times):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(mp4), "-frames:v", "1",
                              "-vf", f"scale={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        im = Image.frombytes("RGB", (tw, th), raw[: tw * th * 3])
        sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
    sheet.save(out_path, quality=92)
    return {"path": str(out_path), "frames": len(times), "every_s": every_s, "grid": [cols, rows]}


def contact(mp4, spec, out_path, cols=3):
    tw, th = 288, 512
    scenes = spec["scenes"]
    rows = (len(scenes) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (18, 20, 24))
    for k, sc in enumerate(scenes):
        t = float(sc["start_s"]) + (float(sc["end_s"]) - float(sc["start_s"])) * 0.75
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(mp4), "-frames:v", "1",
                              "-vf", f"scale={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        sheet.paste(Image.frombytes("RGB", (tw, th), raw[: tw * th * 3]), ((k % cols) * tw, (k // cols) * th))
    sheet.save(out_path, quality=92)
    return {"path": str(out_path), "frames": len(scenes)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--strip", action="store_true")
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    R = rules()
    rep = measure(Path(a.film), spec, R)
    if a.strip:
        rep["motion_strip"] = strip(a.film, Path(a.film).with_name(Path(a.film).stem + "_motion_strip.jpg"))
        rep["contact_sheet"] = contact(a.film, spec, Path(a.film).with_name(Path(a.film).stem + "_contact.jpg"))
    Path(a.film).with_suffix(".mg.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"longest empty stretch {rep['longest_empty_s']}s at {rep['longest_empty_at_s']}s "
          f"(min content share {rep['content_share_min']}); "
          f"longest static stretch {rep['longest_static_stretch_s']}s at {rep['longest_static_at_s']}s; "
          f"{rep['events_total']} events; mean frame diff {rep['mean_frame_diff']}")
    for s in rep["scenes"]:
        print(f"  {s['id']}: events {s['events_measured']}, largest gap {s['largest_event_gap_s']}s, "
              f"layers moving {s['layers_moving']}/{s['layers_declared']}, camera {s['camera']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
