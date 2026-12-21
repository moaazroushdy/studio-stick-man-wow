#!/usr/bin/env python3
"""Validate a what-if story package shot list against the measured grammar.
Usage: validate_package.py <shotlist.json>  (exit 0 pass, 1 fail)"""
import json, re, sys
def main(path):
    d = json.load(open(path, encoding="utf-8")); errs, warns = [], []
    hook = d.get("hook", {})
    for k in ("types","frame0","text","first_line","first_sound","question","stakes","partial_payoff_s","full_payoff_s"):
        if not hook.get(k): errs.append(f"hook.{k} missing")
    if len(str(hook.get("text","")).split()) > 4: errs.append("hook text >4 words")
    if not d.get("start_frame", {}).get("state"): errs.append("start_frame.state missing (approval gate)")
    shots = d.get("shots", [])
    if not shots: errs.append("no shots")
    t = 0.0; sizes = {"wide":0,"medium":0,"insert":0}; locked = 0; words = 0; you = 0; sents = []
    for s in shots:
        if abs(s["t0"] - t) > 0.05: errs.append(f"shot {s['id']} gap/overlap at {s['t0']} vs {t:.2f}")
        dur = s["t1"] - s["t0"]; t = s["t1"]
        if dur > 6.5 and not s.get("insert_hold"): errs.append(f"shot {s['id']} {dur:.1f}s >6.5s")
        if dur <= 0: errs.append(f"shot {s['id']} non-positive duration")
        sizes[s["size"]] = sizes.get(s["size"], 0) + 1
        if s["camera"] == "locked": locked += 1
        for k in ("action","narration","transition","sfx"):
            if not s.get(k): errs.append(f"shot {s['id']} missing {k}")
        if s.get("sfx","").upper().startswith("SILENCE") and ":" not in s["sfx"]:
            errs.append(f"shot {s['id']} silence without reason")
        words += len(s["narration"].split())
        you += len(re.findall(r"\byou(?:r|'re|'ll|'ve)?\b", s["narration"], re.I))
        sents += [len(x.split()) for x in re.split(r"[.!?]+", s["narration"]) if x.strip()]
    n = max(1, len(shots)); mean = t / n
    if not (2.6 <= mean <= 3.2): errs.append(f"mean shot {mean:.2f}s outside 2.6-3.2")
    for k, (lo, hi) in {"wide":(35,50),"medium":(15,30),"insert":(28,45)}.items():
        pct = 100 * sizes.get(k,0) / n
        if not (lo <= pct <= hi): errs.append(f"{k} {pct:.0f}% outside {lo}-{hi}%")
    if 100 * locked / n < 80: errs.append(f"locked camera {100*locked/n:.0f}% <80%")
    if not (960 <= words <= 1280): warns.append(f"narration {words} words outside 960-1280 (6-8min)")
    if words and 100 * you / words < 5: errs.append(f"second-person {100*you/words:.1f}/100 words <5")
    if sents and sum(sents)/len(sents) > 7.5: errs.append(f"sentence mean {sum(sents)/len(sents):.1f} >7.5 words")
    print(f"shots={n} duration={t:.1f}s mean_shot={mean:.2f}s sizes={sizes} locked={100*locked/n:.0f}% "
          f"words={words} wpm={words/(t/60):.0f} you/100={100*you/max(1,words):.1f} "
          f"sentence_mean={sum(sents)/max(1,len(sents)):.2f}")
    for w in warns: print("WARN:", w)
    for e in errs: print("FAIL:", e)
    print("PASS" if not errs else f"REFUSED ({len(errs)} failures)")
    return 0 if not errs else 1
if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
