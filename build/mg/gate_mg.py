#!/usr/bin/env python3
"""gate_mg.py - the layered-motion lane's gate of record.

    python3 build/mg/gate_mg.py --spec build/specs/mg1.spec.json --out out/mg1.mp4

It reads what the lane already wrote - the motion measurement, the draw log, the render record and
the spec - and asks the mg.* rules in skills/gate_rules.src.json of them. Exit 0 pass, 1 fail. The
checks are printed with the number that decided each one, so a failure is a number and a file, not
an opinion.

This gate ADDS to gate.py; it never replaces it. gate.py still asks the film for its stills,
freezes, loudness, contrast, letterbox, caption schedule and label overlaps. What this gate asks
for is the thing the owner actually complained about: that the picture moves, that it never goes
empty, that every scene has a camera and three moving layers, and that the opening poses the
question he asked for.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hook as hook_mod  # noqa: E402


def rules():
    lib = json.loads((ROOT / "skills" / "rules.json").read_text(encoding="utf-8"))
    return {r["id"]: r["value"] for r in lib["rules"]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True, help="the encoded film (its siblings carry the records)")
    ap.add_argument("--second-frames", default=None,
                    help="frames.json of a second render of the same spec, to prove the render repeats")
    a = ap.parse_args(argv)

    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    mp4 = Path(a.out)
    mg = json.loads(mp4.with_suffix(".mg.json").read_text(encoding="utf-8"))
    labels = json.loads(mp4.with_suffix(".labels.json").read_text(encoding="utf-8"))
    render = json.loads(mp4.with_suffix(".render.json").read_text(encoding="utf-8"))
    R = rules()

    checks = []

    def chk(name, ok, detail):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})

    chk(f"no frame holds empty over {R['mg.max_empty_s']}s",
        mg["longest_empty_s"] <= float(R["mg.max_empty_s"]),
        f"longest empty stretch {mg['longest_empty_s']}s at {mg['longest_empty_at_s']}s; "
        f"least content in any frame {mg['content_share_min']} of the stage band "
        f"(floor {R['mg.min_content_share']})")

    chk(f"no still picture over {R['mg.max_static_s']}s",
        mg["longest_static_stretch_s"] <= float(R["mg.max_static_s"]),
        f"longest still {mg['longest_static_stretch_s']}s at {mg['longest_static_at_s']}s")

    worst_gap = max(s["largest_event_gap_s"] for s in mg["scenes"])
    chk(f"a visual event at least every {R['mg.max_event_gap_s']}s in every scene",
        worst_gap <= float(R["mg.max_event_gap_s"]),
        f"largest gap {worst_gap}s in " + ", ".join(f"{s['id']}:{s['largest_event_gap_s']}" for s in mg["scenes"]))

    thin = [s["id"] for s in mg["scenes"] if s["events_measured"] < int(R["mg.min_events_per_scene"])]
    chk(f"every scene carries at least {R['mg.min_events_per_scene']} measured events", not thin,
        f"scenes under the floor: {thin}" if thin else
        f"events per scene " + ", ".join(f"{s['id']}:{s['events_measured']}" for s in mg["scenes"]))

    still_layers = [(s["id"], l["id"], l["energy"]) for s in mg["scenes"] for l in s["layers"] if not l["moving"]]
    chk(f"every scene moves at least {R['mg.min_layers']} layers independently",
        all(s["layers_moving"] >= int(R["mg.min_layers"]) for s in mg["scenes"]),
        f"layers moving " + ", ".join(f"{s['id']}:{s['layers_moving']}/{s['layers_declared']}" for s in mg["scenes"])
        + (f"; still layers {still_layers[:3]}" if still_layers else ""))

    no_cam = [s["id"] for s in mg["scenes"] if not s.get("camera") or s.get("camera") == "locked"]
    chk("every scene declares one camera move", not no_cam,
        f"scenes with no camera move: {no_cam}" if no_cam else
        ", ".join(f"{s['id']}:{s['camera']}" for s in mg["scenes"]))

    fails_hook, notes_hook = hook_mod.check(spec, labels, R)
    chk("the opening poses the question the owner asked for", not fails_hook,
        "; ".join(fails_hook) if fails_hook else "; ".join(notes_hook))

    tags = render.get("colour_tags") or {}
    need = {"color_range": "tv", "colorspace": "bt709", "color_primaries": "bt709", "color_trc": "bt709"}
    got = {k: tags.get(k) for k in need}
    chk("the encode carries all four colour tags", got == need,
        f"{got}; x264 token {render.get('x264_range_token')}")

    band = R["mg.loudness_band"]
    I, P = render.get("delivered_lufs"), render.get("delivered_true_peak_dbtp")
    chk(f"delivered loudness inside {band[0]}..{band[1]} LUFS and peak under -0.5 dBTP",
        I is not None and band[0] <= I <= band[1] and P is not None and P <= -0.5,
        f"{I} LUFS, {P} dBTP, measured on the encoded file")

    frames = json.loads(mp4.with_suffix(".frames.json").read_text(encoding="utf-8"))
    chk("the render wrote one hash per frame", len(frames) == render["frames"],
        f"{len(frames)} hashes for {render['frames']} frames")
    if a.second_frames:
        other = json.loads(Path(a.second_frames).read_text(encoding="utf-8"))
        same = other == frames
        chk(f"two renders of the same spec are frame-identical (mg.determinism_frame_diff_px = {R['mg.determinism_frame_diff_px']}px)", same,
            "identical frame hashes" if same else
            f"{sum(1 for x, y in zip(frames, other) if x != y)} of {len(frames)} frames differ")

    fails = [c for c in checks if not c["pass"]]
    print(f"\n{a.out}  {render['duration_s']}s  {render['size'][0]}x{render['size'][1]}  "
          f"{render['frames']} frames")
    for c in checks:
        print(f"  {'PASS' if c['pass'] else 'FAIL':<5} {c['check']:<58} {c['detail']}")
    print(f"\n  {len(checks) - len(fails)}/{len(checks)} pass  -> {'PASS' if not fails else 'REFUSED'}")

    (mp4.with_suffix(".mg.gate.json")).write_text(json.dumps({
        "file": str(mp4), "spec": a.spec, "checks": checks,
        "verdict": "pass" if not fails else "refused",
        "passed": len(checks) - len(fails), "total": len(checks),
        "thresholds": {k: R[k] for k in R if k.startswith("mg.")},
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
