#!/usr/bin/env python3
"""check_spec_glyphs.py - fail before the render when a spec asks for a character its font cannot draw.

    python3 build/check_spec_glyphs.py --spec build/specs/film7.spec.json
    python3 build/check_spec_glyphs.py --text "الشرطة — هنا"

Every string in the spec is drawn with the font the renderer resolves for it (Arabic or Latin, as
build/studio.py decides), and a character that font cannot draw is refused with its codepoint and
the font named. Two films shipped a tofu box on 25 Dec 2026 for exactly this reason: a long dash
and an ellipsis, neither of them in Noto Sans Arabic.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import text_glyphs as tg  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", nargs="*", default=[], help="spec file(s) to check")
    ap.add_argument("--text", default=None, help="check one string instead of a spec")
    a = ap.parse_args()
    if not a.spec and a.text is None:
        ap.error("give --spec or --text")

    failed = 0
    if a.text is not None:
        bad = tg.scan({"text": a.text})
        if bad:
            failed += 1
            print(f"::error::the font cannot draw {len(bad)} character(s): {tg.describe(bad)}")
        else:
            print("every character draws")
    for spec_path in a.spec:
        p = Path(spec_path)
        if not p.exists():
            print(f"::error::spec not found: {spec_path}")
            failed += 1
            continue
        try:
            spec = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:                                    # noqa: BLE001
            print(f"::error::{spec_path}: {e}")
            failed += 1
            continue
        bad = tg.scan(spec)
        if bad:
            failed += 1
            print(f"::error::{spec_path}: {len(bad)} character(s) the font cannot draw: {tg.describe(bad)}")
        else:
            print(f"{spec_path}: every character draws")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
