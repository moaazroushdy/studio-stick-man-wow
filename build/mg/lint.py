#!/usr/bin/env python3
"""lint.py - the pre-render contract of the HTML motion-graphics lane.

    python3 build/mg/lint.py --spec build/specs/mg1.spec.json

skills/html-render-core says lint before render: a page that is not deterministic, or whose text
is outside the safe zones, or whose scene has one layer, must not be encoded at all. This is that
lint, and build/mg/render.py refuses to open a browser when it fails.

What it refuses, and which skill each refusal comes from:
  * a page that can draw a different frame twice   html-render-core  (no random, no clock, no CSS animation)
  * a palette over mg.max_palette_colors roles     modern-illustration-characters
  * a scene with fewer than mg.min_layers layers   layered-motion-design
  * a scene with no camera move                    layered-motion-design
  * a declared event gap over mg.max_event_gap_s   layered-motion-design
  * fewer than three shape families in a scene     shapes-icons-visual-language
  * more than mg.max_cards_per_scene card shapes   shapes-icons-visual-language
  * a fill that is not in the palette              modern-illustration-characters
  * text outside the safe area, or too small       arabic-motion-graphics-merge + text-placement-safe-zones
  * a character the font cannot draw               text_glyphs (the tofu rule, 25 Dec 2026)
  * a hook block that names no device              hook-taxonomy-mandatory
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build"))
import text_glyphs as tg  # noqa: E402

ENGINE = Path(__file__).resolve().parent / "engine.js"

CAMERA_MOVES = {"push-in", "zoom-out", "pan-left", "pan-right", "crane-up", "crane-down", "locked"}
FAMILY = {
    "card": "rect", "pill": "rect", "doc": "rect",
    "hex": "poly", "diamond": "poly", "tag": "poly", "arrow": "poly",
    "can": "organic", "cloud": "organic", "heart": "organic", "spark": "organic", "pin": "organic",
    "cylinder": "solid", "gear": "solid", "coin": "solid", "ring": "solid", "stamp": "solid",
    "shield": "solid", "envelope": "solid", "phone": "solid", "avatar": "solid", "bars": "solid",
    "line": "line", "grid": "line", "glow": "light", "textglyph": "type",
}


def rules():
    lib = json.loads((ROOT / "skills" / "rules.json").read_text(encoding="utf-8"))
    return {r["id"]: r["value"] for r in lib["rules"]}


def _strip_comments(js):
    """Scan the code, not the prose about the code: a comment that names a banned call is not
    the call. Strings are left alone, because a banned name inside a string is still a call site
    waiting to happen."""
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", js)


def lint(spec, R, engine_text):
    engine_text = _strip_comments(engine_text)
    fails, notes = [], []

    def bad(msg):
        fails.append(msg)

    def ok(msg):
        notes.append(msg)

    need = ("film", "width", "height", "fps", "duration_s", "palette", "hook", "scenes")
    for k in need:
        if k not in spec:
            bad(f"spec has no {k}")
    if fails:
        return fails, notes

    # -- determinism: the page may not be able to draw a different frame twice -----------------
    forbidden = {
        r"Math\.random": "Math.random",
        r"Date\.now": "Date.now",
        r"new Date": "new Date",
        r"requestAnimationFrame": "requestAnimationFrame",
        r"setTimeout": "setTimeout",
        r"setInterval": "setInterval",
        r"performance\.now": "performance.now",
    }
    for pat, name in forbidden.items():
        if re.search(pat, engine_text):
            bad(f"html-render-core: the engine calls {name}; a frame must be a pure function of t")
    for word in ("transition", "animation", "@keyframes"):
        if re.search(r"^\s*[.#a-zA-Z][^\n{]*\{[^}]*\b" + word + r"\s*:", engine_text, re.M):
            bad(f"html-render-core: the engine's CSS declares {word}; CSS would animate outside the clock")

    # -- geometry -----------------------------------------------------------------------------
    W, H, dur = spec["width"], spec["height"], float(spec["duration_s"])
    safe = spec.get("safe") or {}
    side = float(safe.get("side", 0))
    top = float(safe.get("top", 0))
    bottom_line = float(safe.get("bottom_line", H))
    min_layer = int(R["mg.min_layers"])
    min_size = float(R["mg.min_text_px"])
    max_gap = float(R["mg.max_event_gap_s"])
    max_cards = int(R["mg.max_cards_per_scene"])
    max_palette = int(R["mg.max_palette_colors"])
    min_families = int(R["mg.min_shape_families"])

    scenes = spec["scenes"]
    if not scenes:
        bad("the film has no scenes")
    expect = 0.0
    for sc in scenes:
        sid = sc.get("id", "?")
        if abs(float(sc["start_s"]) - expect) > 1e-6:
            bad(f"{sid}: starts at {sc['start_s']}s, the previous scene ends at {expect}s")
        expect = float(sc["end_s"])

        # layers
        layers = sc.get("layers") or []
        if len(layers) < min_layer:
            bad(f"layered-motion-design: {sid} has {len(layers)} layers, the floor is {min_layer}")
        roles = {l.get("role") for l in layers}
        for must in ("background", "subject"):
            if must not in roles:
                bad(f"layered-motion-design: {sid} has no {must} layer")
        speeds = {round(float(l.get("speed", 1.0)), 3) for l in layers}
        if len(speeds) < min_layer:
            bad(f"layered-motion-design: {sid} moves {len(speeds)} layer speed(s); parallax needs {min_layer} different speeds")

        # camera
        cam = sc.get("camera") or {}
        if cam.get("move") not in CAMERA_MOVES:
            bad(f"layered-motion-design: {sid} declares camera move {cam.get('move')!r}, not one of {sorted(CAMERA_MOVES)}")
        if cam.get("move") != "locked" and not cam.get("keys"):
            bad(f"layered-motion-design: {sid} names a camera move and declares no camera keys")

        # events
        evs = sc.get("events") or []
        if len(evs) < 2:
            bad(f"layered-motion-design: {sid} declares {len(evs)} visual events; a scene needs at least two")
        # sorted: an event appended to the list is not an event that happens last
        times = sorted([float(sc["start_s"])] + [float(e["t"]) for e in evs] + [float(sc["end_s"])])
        gap = max(b - a for a, b in zip(times, times[1:]))
        if gap > max_gap:
            bad(f"layered-motion-design: {sid} leaves {gap:.2f}s between visual events, the ceiling is {max_gap:.1f}s")

        # shapes: three families, at most two cards
        els = sc.get("elements") or []
        fams = {}
        cards = 0
        for e in els:
            fam = FAMILY.get(e.get("shape"), "other")
            fams[fam] = fams.get(fam, 0) + 1
            if e.get("shape") == "card":
                cards += 1
        drawable = [f for f in fams if f in ("poly", "organic", "solid", "line", "type", "light")]
        if len(drawable) < min_families:
            bad(f"shapes-icons-visual-language: {sid} draws {len(drawable)} shape families ({sorted(drawable)}); "
                f"the floor is {min_families} - a diagram of rounded rectangles is a table in disguise")
        if cards > max_cards:
            bad(f"shapes-icons-visual-language: {sid} draws {cards} card shapes, the ceiling is {max_cards}")

        # fills, and the palette they have to come from
        pal = spec["palette"]
        if len(pal) > max_palette:
            bad(f"modern-illustration-characters: the palette declares {len(pal)} colours, the ceiling is "
                f"{max_palette} - an eleventh colour is a new role invented mid-film, not a colour drawn")
        for e in els:
            if e.get("fill") not in pal:
                bad(f"modern-illustration-characters: {sid}/{e.get('id')} fills with {e.get('fill')!r}, not a palette colour")
            if e.get("layer") not in {l.get("id") for l in layers}:
                bad(f"{sid}/{e.get('id')}: layer {e.get('layer')!r} does not exist in the scene")
        for t in sc.get("texts") or []:
            if t.get("color") and t["color"] not in pal:
                bad(f"modern-illustration-characters: {sid}/{t.get('id')} colours with {t['color']!r}, not a palette colour")

        # text geometry
        for t in sc.get("texts") or []:
            z = t.get("zone") or [0, 0, 0, 0]
            x, y, w, h = [float(v) for v in z]
            if x < side - 1 or x + w > W - side + 1:
                bad(f"arabic-motion-graphics-merge: {sid}/{t.get('id')} sits at x {x}-{x + w}, outside the {side:.0f}px side margin")
            if y < top - 1 or y + h > bottom_line + 1:
                bad(f"arabic-motion-graphics-merge: {sid}/{t.get('id')} sits at y {y}-{y + h}, outside the safe area {top:.0f}-{bottom_line:.0f}")
            if float(t.get("size", 0)) < min_size:
                bad(f"arabic-motion-graphics-merge: {sid}/{t.get('id')} is {t.get('size')}px, the phone floor is {min_size:.0f}px")
            if float(t.get("from_s", 0)) >= float(t.get("to_s", 0)):
                bad(f"{sid}/{t.get('id')} leaves at {t.get('to_s')}s before it enters at {t.get('from_s')}s")

        # caption dwell and length (gate.max_caption_dwell_s / caption_max_words / caption_max_chars)
        for t in sc.get("texts") or []:
            if not t.get("caption"):
                continue
            dwell = float(t["to_s"]) - float(t["from_s"])
            if dwell > float(R["gate.max_caption_dwell_s"]):
                bad(f"caption {sid}/{t.get('id')} is held {dwell:.2f}s, over {R['gate.max_caption_dwell_s']}s")
            words = str(t["text"]).split()
            if len(words) > int(R["gate.caption_max_words"]):
                bad(f"caption {sid}/{t.get('id')} is {len(words)} words, over {R['gate.caption_max_words']}")
            if len(str(t["text"])) > int(R["gate.caption_max_chars"]):
                bad(f"caption {sid}/{t.get('id')} is {len(str(t['text']))} characters, over {R['gate.caption_max_chars']}")
            if not t.get("em"):
                bad(f"caption {sid}/{t.get('id')} carries no emphasised word")
    if abs(expect - dur) > 1e-6:
        bad(f"the scenes end at {expect}s, the film is {dur}s")

    # -- the font must draw every character --------------------------------------------------
    missing = tg.scan(spec)
    if missing:
        bad("arabic-motion-graphics-merge: the font cannot draw " + tg.describe(missing))

    # -- Egyptian Arabic tells ------------------------------------------------------------------
    # gate.py scans the build source for AI tells. This lane has no studio source: its on-screen
    # strings are in the spec, so the same list is asked of every string the spec puts on screen,
    # here, before the render. The gate's source-based check is then exempted with this as the
    # substitute (build/exemptions/<film>.exemption.json), so nothing is left failing silently.
    tells_path = ROOT / str(R.get("gate.ar_ai_tells_file") or "")
    if tells_path.exists():
        banned = (json.loads(tells_path.read_text(encoding="utf-8")).get("banned") or [])
        onscreen = []
        for sc in scenes:
            for t in sc.get("texts") or []:
                onscreen.append(str(t.get("text", "")))
            for e in sc.get("elements") or []:
                if e.get("text"):
                    onscreen.append(str(e["text"]))
        hits = sorted({w for w in banned for q in onscreen if w in q})
        if hits:
            bad("arabic-motion-graphics-merge: on-screen Arabic carries " + str(len(hits)) + " AI tell(s): " + ", ".join(hits[:6]))
        else:
            ok(f"{len(onscreen)} on-screen Arabic line(s) clean against the tell list")

    # -- the hook -----------------------------------------------------------------------------
    hook = spec.get("hook") or {}
    for k in ("device", "famous_subject", "strange_claim", "open_question", "frame0_text"):
        if not str(hook.get(k) or "").strip():
            bad(f"hook-taxonomy-mandatory: the hook declares no {k}")

    if not fails:
        ok(f"{len(scenes)} scenes, {dur:g}s, {sum(len(s.get('elements') or []) for s in scenes)} elements")
    return fails, notes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    R = rules()
    fails, notes = lint(spec, R, ENGINE.read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps({"fails": fails, "notes": notes}, ensure_ascii=False, indent=1))
    else:
        for n in notes:
            print(f"  ok    {n}")
        for f in fails:
            print(f"  FAIL  {f}")
        print("LINT:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
