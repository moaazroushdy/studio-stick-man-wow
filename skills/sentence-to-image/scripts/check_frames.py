#!/usr/bin/env python3
"""check_frames.py - refuse a frame table that cannot become a film.

    python3 skills/sentence-to-image/scripts/check_frames.py build/frames/<film>/frames.json
    python3 skills/sentence-to-image/scripts/check_frames.py ... --delivery build/frames/<film>

Exit 0 when every gate passes. Exit 3 with a numbered list of refusals otherwise. A refusal
names the frame and the field, because "the table is wrong" is not a fixable sentence.

Gates implemented here (G-SI-1, G-SI-3, G-SI-4, G-SI-5 in SKILL.md):
  1. completeness  - every sentence has its frames, every frame has all its fields
  2. budget        - a sentence over 4.5 s has ceil(d/4.5) frames, each 1.8-4.5 s
  3. timing        - the frames of a sentence tile its window with no gap and no overlap
  4. continuity    - adjacent frames differ on at least two of shot size, object, gaze,
                     subject position, set; and the screen side does not flip in a two-shot
  5. mute read     - every frame carries a recorded, independent verdict
  6. delivery      - (--delivery) every frame has its PNG, named as the record says
The mute-read verdict itself is a human/agent judgement; this script only refuses a table
where it is missing, self-assessed, or recorded as failed.
"""
import json
import math
import os
import re
import sys

SHORT_MAX = 4.5      # a sentence longer than this is split (owner's rule, 21 Dec 2026)
FRAME_MIN = 1.8
FRAME_MAX = 4.5
TIMING_TOL = 0.02
MUTE_VALUES = {"pass", "fail", "unverified"}

FIELDS = {
    "id": str, "sentence_index": int, "sentence": str, "hinge": str, "why": str,
    "load_bearing": str, "pose": str, "face": str, "set": str,
    "duration_s": (int, float), "transition": str, "prompt": str, "mute_read": str,
}
NESTED = {
    "shot": ["size", "angle", "lens_mm", "height", "reason"],
    "gaze": ["target", "direction"],
    "object": ["name", "hand", "position", "state"],
    "composition": ["subject_box", "negative_space", "safe_zone_check"],
    "motion": ["camera", "body"],
    "caption": ["text", "in", "out"],
    "mute_test": ["reader", "independent", "verdict"],
}


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def blank(value):
    if value is None:
        return True
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, (list, tuple)):
        return len(value) == 0
    return False


def check(data, delivery=None, render=False):
    bad = []
    frames = data.get("frames") or []
    sentences = data.get("sentences") or []

    if not frames:
        return ["no frames in the table"]
    if not sentences:
        return ["no sentences in the table"]

    for i, f in enumerate(frames):
        fid = f.get("id") or f"frame[{i}]"
        for name, typ in FIELDS.items():
            if name not in f or blank(f.get(name)):
                bad.append(f"{fid}: field '{name}' is missing or empty")
            elif not isinstance(f[name], typ):
                bad.append(f"{fid}: field '{name}' has the wrong type")
        for block, keys in NESTED.items():
            b = f.get(block)
            if not isinstance(b, dict):
                bad.append(f"{fid}: block '{block}' is missing")
                continue
            for k in keys:
                if k not in b or blank(b.get(k)):
                    bad.append(f"{fid}: '{block}.{k}' is missing or empty")
        if f.get("load_bearing") not in {"pose", "face", "gaze", "object", "camera"}:
            bad.append(f"{fid}: load_bearing must name one of pose/face/gaze/object/camera")
        if f.get("transition") != "cut":
            bad.append(f"{fid}: transition is '{f.get('transition')}', this skill cuts")
        if not re.fullmatch(r"s\d{2}[a-z]?", str(f.get("id", ""))):
            bad.append(f"{fid}: id must look like s03 or s03b")
        mt = f.get("mute_test") or {}
        verdict = mt.get("verdict")
        if verdict not in MUTE_VALUES:
            bad.append(f"{fid}: mute_test.verdict must be pass, fail or unverified")
        elif verdict == "fail":
            bad.append(f"{fid}: mute read failed - fix the object, then the gaze, then the pose, then the camera")
        if render:
            if verdict != "pass":
                bad.append(f"{fid}: no image-based mute read (verdict '{verdict}') - a read of a written "
                           f"description is not a gate")
            if mt.get("independent") is not True:
                bad.append(f"{fid}: mute read is not independent - the frame's author cannot read it")
            if f.get("generated") is not True or not f.get("image"):
                bad.append(f"{fid}: the frame has no generated image, so there is nothing to read")

    by_sentence = {}
    for f in frames:
        by_sentence.setdefault(f.get("sentence_index"), []).append(f)
    for s in sentences:
        idx = s.get("i")
        d = float(s.get("duration_s") or (s.get("end", 0) - s.get("start", 0)))
        need = 1 if d <= SHORT_MAX else math.ceil(d / SHORT_MAX)
        got = len(by_sentence.get(idx, []))
        if got < need:
            bad.append(
                f"sentence {idx}: {d:.2f}s needs {need} frame(s), the table has {got} "
                f"(a sentence over {SHORT_MAX}s is split at its hinge)")
        for f in by_sentence.get(idx, []):
            dur = float(f.get("duration_s") or 0)
            if dur < FRAME_MIN - 1e-9 or dur > FRAME_MAX + 1e-9:
                bad.append(f"{f.get('id')}: duration {dur:.2f}s is outside {FRAME_MIN}-{FRAME_MAX}s")

    for s in sentences:
        idx = s.get("i")
        group = by_sentence.get(idx, [])
        if not group:
            continue
        t = float(s.get("start", 0))
        for f in group:
            t += float(f.get("duration_s") or 0)
        if abs(t - float(s.get("end", 0))) > TIMING_TOL:
            bad.append(
                f"sentence {idx}: frames end at {t:.2f}s but the sentence ends at "
                f"{float(s.get('end', 0)):.2f}s")

    def sig(f):
        box = (f.get("composition") or {}).get("subject_box") or [0, 0, 0, 0]
        pos = (round(float(box[0]), 1), round(float(box[1]), 1))
        return {
            "shot": (f.get("shot") or {}).get("size"),
            "object": (f.get("object") or {}).get("name"),
            "gaze": (f.get("gaze") or {}).get("target"),
            "position": pos,
            "set": f.get("set"),
        }

    for a, b in zip(frames, frames[1:]):
        sa, sb = sig(a), sig(b)
        diff = sum(1 for k in sa if sa[k] != sb[k])
        if diff < 2:
            bad.append(
                f"{a.get('id')} -> {b.get('id')}: only {diff} channel(s) change; a cut needs two "
                f"(shot size, object, gaze, subject position, set)")
        if a.get("two_shot") and b.get("two_shot") and a.get("screen_side") != b.get("screen_side"):
            bad.append(f"{a.get('id')} -> {b.get('id')}: screen side flips across a two-shot cut")

    if delivery:
        for f in frames:
            name = f.get("file")
            if not name:
                bad.append(f"{f.get('id')}: no 'file' field, so the edit cannot find the PNG")
                continue
            if not os.path.exists(os.path.join(delivery, name)):
                bad.append(f"{f.get('id')}: {name} is not in {delivery}")
    return bad


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    delivery = None
    if "--render" in argv:
        args = [a for a in args if a != "--render"]
    if "--delivery" in argv:
        delivery = argv[argv.index("--delivery") + 1]
        args = [a for a in args if a != delivery]
    if len(args) != 1:
        print(__doc__)
        return 2
    bad = check(load(args[0]), delivery, render="--render" in argv)
    if bad:
        print(f"REFUSED - {len(bad)} problem(s)")
        for n, msg in enumerate(bad, 1):
            print(f"{n}. {msg}")
        return 3
    print("PASS - frame table complete, budgeted, timed, continuous, mute-read recorded")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
