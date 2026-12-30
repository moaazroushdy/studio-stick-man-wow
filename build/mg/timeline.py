#!/usr/bin/env python3
"""timeline.py - the film spec becomes one seekable HTML page.

    python3 build/mg/timeline.py --spec build/specs/mg1.spec.json --out out/mg1.html

This is the stage the five ported skills attach to:

  * skills/html-render-core       one clock, frame-addressable, lint before render, replay-identical
  * skills/layered-motion-design  L0..L4 layer stack, one camera move per scene, staggered entry,
                                  draw-on paths, a state change the eye can see
  * skills/shapes-icons-visual-language   every concept gets a shape that looks like its meaning
  * skills/modern-illustration-characters flat 2.0: one stroke, one shadow, a limited palette
  * skills/arabic-motion-graphics-merge   RTL is structural, words reveal as words, never characters

The page it writes has no animation of its own: engine.js computes the whole frame from t, so the
renderer can ask for 3.400 s twice and get the same pixels both times.
"""
import argparse
import json
import string
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENGINE = Path(__file__).resolve().parent / "engine.js"

STYLE = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden;background:$bg;
  font-family:"Noto Sans Arabic","Noto Sans",sans-serif;-webkit-font-smoothing:antialiased}
#root{position:relative;width:100%;height:100%;overflow:hidden}
.scene{position:absolute;left:0;top:0;width:${W}px;height:${H}px;display:none}
.cam{position:absolute;left:0;top:0;width:${W}px;height:${H}px}
.layer{position:absolute;left:0;top:0;width:${W}px;height:${H}px}
.el{position:absolute}
.el svg{display:block;overflow:visible}
.txt{position:absolute;direction:rtl;white-space:normal}
.w{display:inline-block}
.wi{display:inline-block;clip-path:inset(0 0 0 100%)}
.glyph{font-weight:900;line-height:1;text-align:center;direction:rtl}
.bgwrap{position:absolute;left:0;top:0;width:100%;height:100%}
.glow{position:absolute;left:0;top:0;width:100%;height:100%;border-radius:50%}
.bgwrap.cream{background:
  radial-gradient(120% 80% at 50% 0%, $paper 0%, $bg 58%, $bg2 100%)}
.bgwrap.dots{background-image:radial-gradient($dot 2.6px, transparent 2.7px);
  background-size:56px 56px;opacity:0.5}
.bgwrap.warm{background:
  radial-gradient(80% 50% at 78% 12%, $heroSoft 0%, rgba(255,255,255,0) 62%),
  radial-gradient(70% 46% at 18% 88%, $supportSoft 0%, rgba(255,255,255,0) 66%)}
.bgwrap.rule{background:linear-gradient(180deg, transparent 0%, transparent 62%, $heroSoft 100%)}
"""


def normalise(spec):
    """Every key time in the spec is absolute seconds on the film's clock; the engine works in
    scene-local time. Convert once, here, so an author never has to remember which is which -
    a scene whose keys were left absolute simply never reached them, and the first render showed
    five frozen scenes because of it."""
    for sc in spec.get("scenes", []):
        st = float(sc["start_s"])
        cam = sc.get("camera") or {}
        for k in cam.get("keys") or []:
            k["t"] = round(float(k["t"]) - st, 4)
        for e in sc.get("elements") or []:
            for k in e.get("keys") or []:
                k["t"] = round(float(k["t"]) - st, 4)
    return spec


def build_html(spec, engine_js):
    spec = normalise(spec)
    pal = spec["palette"]
    css = string.Template(STYLE).substitute(
        W=spec["width"], H=spec["height"],
        bg=pal["bg"], bg2=pal.get("bg2", pal["bg"]), paper=pal.get("paper", "#FFFFFF"),
        dot=pal.get("dot", pal.get("ink", "#14213D")),
        heroSoft=pal.get("heroSoft", "rgba(230,58,46,0.16)"),
        supportSoft=pal.get("supportSoft", "rgba(14,124,134,0.14)"),
    )
    return (
        "<!doctype html><html lang=\"ar\" dir=\"rtl\"><head><meta charset=\"utf-8\">"
        f"<title>{spec['film']}</title><style>{css}</style></head><body>"
        "<div id=\"root\"></div>"
        f"<script>window.MG_SPEC = {json.dumps(spec, ensure_ascii=False)};</script>"
        f"<script>{engine_js}</script>"
        "</body></html>"
    )


def write(spec_path, out_path):
    spec_path, out_path = Path(spec_path), Path(out_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(build_html(spec, ENGINE.read_text(encoding="utf-8")), encoding="utf-8")
    return out_path


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    p = write(a.spec, a.out)
    print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
