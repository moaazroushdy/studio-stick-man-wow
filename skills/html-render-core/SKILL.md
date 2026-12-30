---
name: html-render-core
description: The deterministic HTML render core — one clock, frame-addressable, lint before render, replay-identical frames, and an export contract with the four colour tags. Implemented in build/mg/ (timeline.py, engine.js, cdp.py, render.py) and enforced by lint.py and gate_mg.py.
---

# HTML Render Core — رندر حتمي من HTML

Ported from `storytelling-explainer-video/skills/html-render-core`, 30 December 2026, and
implemented here as the lane's engine.

## The contract

1. **One clock.** `window.MG.seek(t)` computes the whole frame from `t`. There is no CSS animation,
   no CSS transition, no `requestAnimationFrame`, no `setTimeout`, no `Math.random`, no `Date`.
   `build/mg/lint.py` scans the engine for all of them and refuses the render if one appears.
2. **Frame-addressable.** Any `t` can be asked for in any order; the renderer asks for 0.0, then
   1/30, then 2/30, and the frame at 3.400 s is the same frame however it got there.
3. **Lint before render.** A spec that violates the lane's contract never opens a browser
   (`build/mg/lint.py` runs first inside `build/mg/render.py`).
4. **Replay-identical.** Two renders of the same spec produce the same frame hashes.
   `build/mg/render.py` writes `out/<film>.frames.json` (one sha256 per frame) and
   `build/mg/gate_mg.py --second-frames <other>.frames.json` refuses the film when they differ.
5. **Export contract, verified on the file.** 1080x1920, 30 fps, h264, `yuv420p`, and the four
   colour tags (`color_range=tv`, `colorspace=bt709`, `color_primaries=bt709`, `color_trc=bt709`)
   plus the `-x264-params` half that carries primaries and transfer into the stream. The gate
   re-reads them from the record and the film is probed after encode.

## How the browser is driven

`build/mg/cdp.py` is a Chrome DevTools Protocol client in the standard library: it launches headless
Chrome with flags that keep two runs on the same software path (`--disable-gpu`,
`--force-device-scale-factor=1`, `--font-render-hinting=none`, `--run-all-compositor-stages-before-draw`),
waits for `window.MG_READY` (set after `document.fonts.ready`), then seeks and photographs. No npm,
no puppeteer: the repository's promise is "clone it, install two python packages", and a frame that
depends on an npm tree is not a frame this repository can reproduce.

## Known limits, stated

- The page must fit the frame: the renderer photographs a 1080x1920 viewport, not a full-page shot.
- JPEG screenshots are the default (5x smaller, deterministic); a PNG mode exists for inspection.
- Chrome's software rasteriser is the reference; a different Chrome major version is a different
  renderer and its hashes are expected to differ.
