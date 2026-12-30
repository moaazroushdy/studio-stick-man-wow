#!/usr/bin/env python3
"""hook.py - does the opening actually pose the question the owner asked for?

    python3 build/mg/hook.py --spec build/specs/mg1.spec.json --labels out/mg1.labels.json \
        --film out/mg1.mp4

Owner order, 30 Dec 2026: "the video should open with a question, or something strange about
something famous, so the viewer is curious to continue." That is a named device in
skills/hook-taxonomy-mandatory: STRANGE-FACT-ABOUT-THE-FAMOUS. This asks the encoded film the
three questions that decide whether the device is on screen or only in the spec:

  1. is the famous subject named on screen before the question is answered?
  2. is a question mark on screen inside mg.hook_question_within_s?
  3. is the opening a moral or a sermon instead? (a list of openers that are a conclusion, not
     a curiosity)

It reads the draw log (out/<film>.labels.json), which is what the frame actually laid out, so a
hook that exists only in the spec fails here.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DEVICES = {
    "strange-fact-about-the-famous": "names something everyone knows, then says the one strange thing about it",
    "curiosity-question": "asks a question the viewer cannot answer yet",
    "impossible-number": "states a number that cannot be true until it is explained",
    "before-after": "shows the two ends and withholds the middle",
    "villain": "names the thing standing in the viewer's way",
}

# An opening that states the moral has already given the answer away, which is the opposite of
# the owner's order. These are the shapes a sermon opening takes in his lane.
MORAL_OPENERS = ["اعمل", "خليك", "النجاح", "الحكمة", "الدرس", "اتعلم", "عشان تنجح", "في يوم من الأيام",
                 "زي ما قال", "زي ما بيقول", "السر في"]


def words(s):
    return [w for w in re.split(r"[\s,،.؟?!:؛]+", str(s)) if w]


def shared(a, b, min_len=3):
    A = {w for w in words(a) if len(w) >= min_len}
    B = {w for w in words(b) if len(w) >= min_len}
    return A & B


def texts_upto(labels, t_max):
    out = []
    for fr in labels:
        if fr["t"] > t_max:
            break
        for it in fr.get("items", []):
            if it.get("kind") == "text" and it.get("text"):
                out.append({"t": fr["t"], "text": it["text"], "tag": it.get("tag"),
                            "box": it.get("box")})
    return out


def check(spec, labels, R):
    hook = spec.get("hook") or {}
    fails, notes = [], []
    dur = float(spec["duration_s"])
    limit = float(R["mg.hook_question_within_s"])
    device = str(hook.get("device") or "")
    if device not in DEVICES:
        fails.append(f"the hook device {device!r} is not one of {sorted(DEVICES)}")
        return fails, notes

    early = texts_upto(labels, limit)
    joined = " ".join(e["text"] for e in early)
    first_text = early[0] if early else None

    # 1. the famous subject is on screen inside the hook beat
    subj = str(hook.get("famous_subject") or "")
    sh = shared(subj, joined)
    if len(sh) < max(2, len(words(subj)) - 1):
        fails.append(f"the famous subject {subj!r} is not on screen inside {limit:g}s "
                     f"(words shared: {sorted(sh)}); on screen was {joined[:70]!r}")
    else:
        notes.append(f"famous subject on screen at {first_text['t'] if first_text else '?'}s: {sorted(sh)}")

    # 2. the question is on screen inside the hook beat, with its mark
    q_on = [e for e in early if "؟" in e["text"] or "?" in e["text"]]
    q_spec = float(hook.get("question_on_s") or 1e9)
    if not q_on:
        fails.append(f"no question mark on screen inside {limit:g}s: the opening states, it does not ask")
    elif q_on[0]["t"] > limit + 1e-6:
        fails.append(f"the question lands at {q_on[0]['t']}s, later than the {limit:g}s hook beat")
    elif q_spec > limit + 1e-6:
        fails.append(f"the spec puts the question at {q_spec}s, later than the {limit:g}s hook beat")
    else:
        notes.append(f"question on screen at {q_on[0]['t']}s: {q_on[0]['text']!r}")

    # 3. the opening is not the moral
    opening = (first_text or {}).get("text", "") + " " + " ".join(e["text"] for e in early[:2])
    hits = [m for m in MORAL_OPENERS if m in opening]
    if hits:
        fails.append(f"the opening is a moral, not a curiosity: {hits}")
    else:
        notes.append("the opening states no moral and no lesson")

    # 4. the first text is on screen at frame 1
    if not first_text or first_text["t"] > float(R["gate.frame1_text_max_s"]):
        fails.append(f"first on-screen text at {first_text['t'] if first_text else 'never'}s, "
                     f"the frame-1 rule wants <= {R['gate.frame1_text_max_s']}s")

    # 5. payoff and callback declared, inside the film, in that order
    pay = hook.get("payoff_s")
    cb = hook.get("callback_s")
    if pay is None or cb is None:
        fails.append("the hook declares no payoff_s/callback_s: the question is never answered on record")
    elif not (0 < float(pay) < dur and 0 < float(cb) <= dur and float(pay) <= float(cb)):
        fails.append(f"payoff {pay}s and callback {cb}s are not two ordered moments inside {dur}s")
    else:
        notes.append(f"payoff at {pay}s, callback at {cb}s")

    # 6. the closing line answers the title (the house law: closing line matching the title)
    title = str(spec.get("title_ar") or "")
    closing = [t for t in (spec.get("scenes") or [])[-1].get("texts") or [] if t.get("caption")]
    if title and closing:
        last = closing[-1]["text"]
        if not shared(title, last):
            fails.append(f"the closing line {last!r} shares no word with the title {title!r}")
        else:
            notes.append(f"closing line answers the title: {sorted(shared(title, last))}")
    return fails, notes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    labels = json.loads(Path(a.labels).read_text(encoding="utf-8"))
    lib = json.loads((ROOT / "skills" / "rules.json").read_text(encoding="utf-8"))
    R = {r["id"]: r["value"] for r in lib["rules"]}
    fails, notes = check(spec, labels, R)
    if a.json:
        print(json.dumps({"fails": fails, "notes": notes}, ensure_ascii=False, indent=1))
    else:
        for n in notes:
            print(f"  ok    {n}")
        for f in fails:
            print(f"  FAIL  {f}")
        print("HOOK:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
