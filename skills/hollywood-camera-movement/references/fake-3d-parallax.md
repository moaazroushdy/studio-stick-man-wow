# Fake-3D Parallax + Implementation (2D / stickman / code / Flow)

## Layer model
Split every scene into FG / MG (subject) / BG (+ optional sky). Camera
translation (dx, dy) and scale s apply per layer:
- FG: translate 1.4x, scale s^1.15, blur 2-4px, darker/vivid silhouette
- MG: translate 1.0x, scale s, sharp (subject never blurs during move)
- BG: translate 0.4x, scale s^0.85, blur 1-3px, haze lift +10% brightness
Orbit simulation: BG slides opposite arc direction, FG sweeps across,
subject counter-translates 5% and scales +3%; add roll ±1.5° at arc ends.
Crane simulation: all layers translate down at layer speed + tilt
compensation = vertical keystone skew 2-4% + scale down 5-10%.
Dolly-zoom: MG scale locked, BG scale 1.00→1.30, FG scale 1.00→0.85.

## Transform math per frame (t in 0..1, eased)
```
scale = lerp(s0, s1, ease(t)); dx = lerp(x0, x1, ease(t)); roll = lerp(r0, r1, ease(t))
layer_dx = dx * layer_factor; layer_scale = scale ** layer_power
crop window per layer -> composite BG, MG, FG -> rotate(roll) -> crop safe
```
Easing: cubic in-out default; ease-out arrival; linear drone; spring
overshoot cartoon/comedy only. Handheld: dx += perlin(t*freq)*amp.

## PIL / ffmpeg
scripts/camera_moves.py in this skill renders labelled demo moves from a
still with the layer model above (FG = blurred darkened edge band +
vignette when only a flat still exists — labelled simulation).
ffmpeg zoompan is a last resort (jitter); prefer PIL/GSAP frame render.

## HTML / GSAP
```js
// layers: #bg #mg #fg absolutely positioned, will-change transform
gsap.to("#bg",{x:-40,scale:1.06,duration:6,ease:"power2.inOut"});
gsap.to("#mg",{x:-100,scale:1.15,duration:6,ease:"power2.inOut"});
gsap.to("#fg",{x:-160,scale:1.25,duration:6,ease:"power2.inOut"});
// deterministic render: seek timeline per frame, screenshot, encode
```

## Flow / AI-video prompt language (exact phrasing per move)
- Push-in: "slow cinematic dolly push-in toward her face, camera moves
  physically closer, background parallax shifts, no zoom, steady gimbal"
- Orbit: "camera arcs slowly 30 degrees around the subject at eye level,
  subject stays centered, background rotates behind him"
- Crane epic: "camera cranes up and tilts down revealing the valley,
  foreground rocks pass close to lens"
- Romantic arc: "slow romantic arc around the couple, shallow depth of
  field, warm bokeh background lights streak gently"
- Whip: "fast whip pan right with motion blur to the doorway"
- Handheld: "subtle handheld breathing, alive documentary feel, no shake"
- Dolly-zoom: "dolly zoom vertigo effect, subject same size, background
  stretches away"
Guards every clip: "single continuous shot, no cuts, character identity
and costume unchanged, no morphing, no generated text". Chain clips by
exact last frame; declare move + duration per clip in shot list.

## Blender / true 3D note
Repo blender-stickman lane: same catalogue applies literally — camera
rig with focal length per lens table, damped track to subject, ease
curves matching catalogue numbers, motion blur shutter 180°.
