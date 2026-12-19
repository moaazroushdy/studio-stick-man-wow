# Rig sources — verified 2026-12-19 via GitHub API (stars/license/pushed_at)
| Repo | Stars | License | Last push | Role in synthesis |
|---|---:|---|---|---|
| airbnb/lottie-web | 33,202 | MIT | 2025-09-01 | shape layers, easing curves |
| greensock/GSAP | 32,557 | free standard (no SPDX) | 2026-11-04 | CHOSEN runtime: deterministic timeline |
| opentoonz/opentoonz | 8,546 | NOASSERTION (BSD-style) | 2026-12-19 | cutout/warp concepts |
| EsotericSoftware/spine-runtimes | 5,404 | NOASSERTION (proprietary editor) | 2026-12-18 | skins/IK/mesh concepts only |
| synfig/synfig | 2,554 | GPL-3.0 | 2026-12-19 | cutout hierarchy, deform |
| rive-app/rive-wasm | 1,077 | MIT | 2026-12-19 | state machines, mesh |
| DragonBones/DragonBonesJS | 868 | MIT | 2026-12-12 | bones + IK + slots |
Live2D Cubism: proprietary editor/format — facial-parameter concept only,
no repo adopted. No proprietary code/assets copied; all mechanics
reimplemented in own code (SVG+GSAP). Install: npm i gsap playwright-core;
render: seek(t) screenshots in headless Chromium -> FFmpeg.
Scoring (articulation/deterministic/license/maintenance/integration, /50):
GSAP+SVG 46, Rive 38 (editor-locked), DragonBones 36 (editor export),
Lottie 33 (AE authoring), Spine 31 (proprietary), Synfig/OpenToonz 29 (GUI).
