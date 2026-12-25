#!/usr/bin/env python3
"""text_glyphs.py - refuse text the chosen font cannot draw.

Two films shipped a tofu box in the encoded frame on 25 Dec 2026: a long dash in one, an ellipsis
in the other. Both characters are absent from Noto Sans Arabic, so the renderer drew .notdef, an
empty box. The code was right and the font could not draw the character, and nothing in the repo
asked the font before the frame was encoded.

This asks it, with Pillow alone. A character is missing when it renders byte-identically to a
private-use codepoint no font maps (the .notdef box), or when it renders nothing at all and is not
a combining mark. Whitespace, joiners and bidi marks are allowed to render nothing.

The font is the one the film draws with, not a font of this module's choosing: the same string is
fine in DejaVu and a box in Noto, which is exactly how the two films above failed.
"""
import os
import re
import sys
import unicodedata

from PIL import ImageFont

PROBES = ("\ue000", "\ue001")          # private use: no font maps these
ALLOWED_EMPTY = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}

_FONTS = {}


def _font(path, px):
    key = (path, px)
    f = _FONTS.get(key)
    if f is None:
        f = ImageFont.truetype(path, max(10, int(px)))
        _FONTS[key] = f
    return f


def _mask(font, ch):
    m = font.getmask(ch, mode="L")
    return (m.size, bytes(m))


def missing_glyphs(text, font_path, px=64):
    """[(char, codepoint)] for every character this font cannot draw."""
    if not text or not font_path or not os.path.isfile(font_path):
        return []
    f = _font(font_path, px)
    probes = {_mask(f, p) for p in PROBES}
    out = []
    for ch in str(text):
        if ch.isspace() or ch in ALLOWED_EMPTY:
            continue
        m = _mask(f, ch)
        if m in probes:
            out.append((ch, ord(ch)))
        elif not any(m[1]) and not unicodedata.combining(ch):
            # Renders nothing and is not a mark: the font has no glyph for it either.
            out.append((ch, ord(ch)))
    return out


def has_arabic(text):
    return any("\u0600" <= ch <= "\u06FF" or "\u0750" <= ch <= "\u077F" for ch in str(text))


def fonts():
    """(arabic, latin) exactly as the renderer resolves them, so the check judges the real font."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import studio                                    # noqa: F401  the renderer's own choice
        return studio.F_AR, studio.F_LAT
    except Exception:                                    # pragma: no cover - renderer unavailable
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        return (os.path.join(here, "fonts", "NotoSansArabic-Black.ttf"),
                os.path.join(here, "fonts", "DejaVuSans-Bold.ttf"))


# Keys whose strings are never drawn: identifiers, paths, hashes, provenance and notes. A note
# that says "see README - section" is not on screen, and refusing a render over it would be the
# check inventing a rule of its own.
NOT_DRAWN = {
    "id", "ids", "path", "paths", "file", "files", "sha256", "hash", "hashes", "script", "mp4",
    "source_video", "source", "notes", "note", "why", "rationale", "lane", "kind", "version",
    "url", "href", "profile", "plan", "exemption", "created", "updated", "author", "model",
}
IDENT = re.compile(r"^[A-Za-z0-9_.:/+-]+$")


def strings_in(obj, key=None):
    """Every string a spec or plan puts on screen, at any depth, in file order."""
    if isinstance(obj, str):
        if key in NOT_DRAWN:
            return
        if IDENT.match(obj):          # an id, a path, an enum: no space, no prose
            return
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings_in(v, k)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from strings_in(v, key)


def scan(obj, ar_font=None, lat_font=None):
    """[(text, char, codepoint, font)] for every character the film's font cannot draw."""
    ar_font, lat_font = ar_font or fonts()[0], lat_font or fonts()[1]
    bad = []
    seen = set()
    for text in strings_in(obj):
        font = ar_font if has_arabic(text) else lat_font
        for ch, cp in missing_glyphs(text, font):
            key = (text, ch, font)
            if key in seen:
                continue
            seen.add(key)
            bad.append((text, ch, cp, font))
    return bad


def describe(bad, limit=6):
    """One line per missing character, naming the text, the codepoint and the font."""
    lines = []
    for text, ch, cp, font in bad[:limit]:
        lines.append(f"{ch!r} U+{cp:04X} in {text[:48]!r} with {os.path.basename(font)}")
    if len(bad) > limit:
        lines.append(f"... and {len(bad) - limit} more")
    return "; ".join(lines)
