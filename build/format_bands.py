"""The duration band and the word range come from the film's declared format.

A film that does not declare a format is refused, not given a default. Both records are read from
skills/rules.json, generated from skills/gate_rules.src.json, so the writer's check, the pre-render
check and the gate all read the same numbers.

Written 12 Dec 2026, twice over. The first time because the review lane carried a 25-35 second band
and a 90-word ceiling from before the story format existed. The second because a single pace of 2.6
words a second, derived from two published shorts, was governing the story lane at twice its measured
pace. A number derived for one format silently governs every format unless the format supplies it.
"""
import json
import math
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "skills" / "rules.json"


def _value(rid):
    try:
        lib = json.loads(RULES.read_text(encoding="utf-8"))
    except Exception as e:
        raise SystemExit(f"refused: cannot read {RULES}: {e}")
    for r in lib.get("rules", []):
        if r.get("id") == rid:
            return r["value"]
    raise SystemExit(f"refused: skills/rules.json carries no {rid}, so the number cannot be read")


def band(fmt):
    if not fmt:
        raise SystemExit("refused: the film declares no format, so no duration band applies to it")
    bands = _value("gate.length_s_by_lane")
    if fmt not in bands:
        raise SystemExit(f"refused: {fmt!r} is not a declared format; known formats are {sorted(bands)}")
    lo, hi = bands[fmt]
    return float(lo), float(hi)


def pace(fmt):
    band(fmt)
    paces = _value("gate.pace_words_per_s_by_lane")
    if fmt not in paces:
        raise SystemExit(f"refused: no pace is recorded for {fmt!r}; the word range cannot be derived")
    lo, hi = paces[fmt]
    return float(lo), float(hi)


def words(fmt):
    """The word range a film in this format's band can hold: band times the format's measured pace."""
    lo, hi = band(fmt)
    plo, phi = pace(fmt)
    return int(math.ceil(lo * plo)), int(math.floor(hi * phi))


def check(fmt, duration, count):
    lo, hi = band(fmt)
    if not (lo <= float(duration) <= hi):
        raise SystemExit(f"refused: {duration}s is outside the {fmt} band {lo:g}-{hi:g}s")
    wlo, whi = words(fmt)
    if int(count) > whi:
        raise SystemExit(f"refused: {count} words is over the {fmt} ceiling of {whi} at {pace(fmt)[1]:g} words/s")
    return lo, hi, wlo, whi


if __name__ == "__main__":
    import sys
    fmt = sys.argv[1] if len(sys.argv) > 1 else None
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    print(check(fmt, dur, n))
