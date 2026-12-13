"""The five Closa laws of 13 Dec 2026, as checks rather than as prose.

Ruled by Moaz in Telegram message_id 116657747, received 14:24:09 EET on 13 Dec 2026, five numbered
rules, reported through the director. They replace the story-lane spec where they conflict. The prose
lives in skills/rules.json under closa.law_*; this module is what refuses a film.

No format name and no character name is written in this file. gate.length_s_by_lane declares the
formats, gate.characters_by_lane declares the character each format runs, closa.law_baseline_lane
names the one baseline format, closa.law_no_stick_man names the refused character. A format id
describes structure and the character is a declared field, so settling who the baseline girl is never
renames a format. An earlier draft hardcoded "story-maryam" here while the bands declared push,
comparison and story, and the two files refused each other's films.
"""
import json
import re
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "skills" / "rules.json"

SERIES_WORDS = ["استكمال", "تكملة", "الجزء", "جزء", "الحلقة", "حلقة"]
EPISODE_NUMBER = re.compile(r"(?:^|\s)(?:#|رقم\s*)?\d+\s*(?:من|/)\s*\d+")


def _lib():
    try:
        return {r["id"]: r for r in json.loads(RULES.read_text(encoding="utf-8"))["rules"]}
    except Exception as e:
        raise SystemExit(f"refused: cannot read {RULES}: {e}")


def _rule(rid):
    r = _lib().get(rid)
    if r is None:
        raise SystemExit(f"refused: skills/rules.json carries no {rid}, so the law cannot be read")
    return r


def formats():
    """Every declared format id, from the one rule that declares them."""
    return sorted(_rule("gate.length_s_by_lane")["value"])


def baseline():
    """The format law 2 makes the baseline lane."""
    fmt = _rule("closa.law_baseline_lane").get("format")
    if not fmt:
        raise SystemExit("refused: closa.law_baseline_lane declares no format, so no lane is baseline")
    return fmt


def characters(fmt):
    """The characters a format runs, as declared; empty when the format declares none."""
    return list(_rule("gate.characters_by_lane")["value"].get(fmt, []))


def refused_characters():
    return list(_rule("closa.law_no_stick_man").get("characters", []))


def laws():
    return {k: v["value"] for k, v in _lib().items() if k.startswith("closa.law_")}


def check_title(title, description=""):
    """Law 3: title and description describe only this video."""
    bad = [w for w in SERIES_WORDS if w in title or w in description]
    if bad:
        raise SystemExit(f"refused: {bad} in the title or description; law 3 says describe only this video")
    if EPISODE_NUMBER.search(title):
        raise SystemExit("refused: an episode number in the title; law 3 says describe only this video")
    return True


def check_format_repeat(fmt, published):
    """Law 4: no repeat of a format until the published attempt in that format has numbers."""
    prior = [p for p in published if p.get("format") == fmt]
    if not prior:
        return True
    last = sorted(prior, key=lambda p: p.get("published_at", ""))[-1]
    if last.get("views") is None:
        raise SystemExit(f"refused: {fmt!r} was published as {last.get('id')} with no numbers yet; law 4 says wait")
    if last.get("verdict") == "bad":
        raise SystemExit(f"refused: {fmt!r} last published as {last.get('id')} with bad numbers; law 4 says the next "
                         f"video is a different format, not a better copy of itself")
    return True


def check_shape(fmt, title, closing_line, numbers_on_screen, character=None):
    """Laws 1, 2 and 5: the lane, the closing line, and every number sourced."""
    if fmt not in formats():
        raise SystemExit(f"refused: {fmt!r} is not a declared format; the rule file declares {formats()}")
    if character is not None:
        if character in refused_characters():
            raise SystemExit(f"refused: law 1, no stick-man film on Closa; {character!r} is refused there")
        declared = characters(fmt)
        if declared and character not in declared:
            raise SystemExit(f"refused: {character!r} is not a character {fmt!r} runs; it runs {declared}")
    if fmt != baseline():
        raise SystemExit(f"refused: {fmt!r} is not the baseline format; law 2 makes {baseline()!r} the lane the "
                         f"pipeline is built around")
    if not closing_line:
        raise SystemExit("refused: law 5, a closing line in the last three seconds is required")
    if not numbers_on_screen:
        raise SystemExit("refused: law 5, no number on screen without a source")
    for n in numbers_on_screen:
        if not n.get("source"):
            raise SystemExit(f"refused: law 5, the number {n.get('value')!r} carries no source")
    return True


if __name__ == "__main__":
    print(json.dumps({"laws": laws(), "formats": formats(), "baseline": baseline(),
                      "characters": {f: characters(f) for f in formats()},
                      "refused_characters": refused_characters()}, ensure_ascii=False, indent=1))
    cases = [
        ("title with a series word", lambda: check_title("استكمال الحلقة")),
        ("title with an episode number", lambda: check_title("عرض ١٢ صنف 2/5")),
        ("baseline film, character declared", lambda: check_shape("story", "t", "line", [{"value": 1, "source": "s"}], "girl")),
        ("stick-man on Closa", lambda: check_shape("story", "t", "line", [{"value": 1, "source": "s"}], "stick-man")),
        ("undeclared format", lambda: check_shape("story-maryam", "t", "line", [{"value": 1, "source": "s"}])),
        ("non-baseline format", lambda: check_shape("push", "t", "line", [{"value": 1, "source": "s"}])),
    ]
    for name, fn in cases:
        try:
            fn()
            print(f"passed  {name}")
        except SystemExit as e:
            print(f"refused {name}: {e}")
