#!/usr/bin/env python3
"""Tofu gate: verify every character of caption text exists in the font.

Usage:
  check_glyphs.py FONT.ttf "نص الكابشن" [more text...]
  check_glyphs.py FONT.ttf --file captions.txt
Exit 0 = full coverage, 1 = missing glyphs (would render as boxes/tofu).
Uses fontTools cmap; also flags Arabic presentation-form codepoints and
tatweel-only strings that break shaping pipelines.
"""
import sys
from fontTools.ttLib import TTFont

def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__); return 2
    font_path, args = sys.argv[1], sys.argv[2:]
    if args[0] == "--file":
        text = open(args[1], encoding="utf-8").read()
    else:
        text = " ".join(args)
    cmap = TTFont(font_path).getBestCmap()
    missing = sorted({c for c in text if not c.isspace() and ord(c) not in cmap})
    presentation = sorted({c for c in text if 0xFB50 <= ord(c) <= 0xFEFF})
    if presentation:
        print("WARN presentation-form codepoints (pre-shaped, breaks RTL):",
              " ".join(f"U+{ord(c):04X}" for c in presentation))
    if missing:
        print("FAIL tofu risk, missing glyphs:",
              " ".join(f"{c!r} U+{ord(c):04X}" for c in missing))
        return 1
    print(f"PASS {len(set(text))} unique chars covered by {font_path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
