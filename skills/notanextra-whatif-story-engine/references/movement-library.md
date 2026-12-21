# Movement library — pose-to-pose, held beats (timing in frames @30fps)

Reference motion is small: median 0.2s frame-diff 0.86/255. Animation =
pose A (hold) → eased transition → pose B (hold). Anticipation 3-5f,
action 6-10f, settle 4-6f with overshoot <=4%. Ease: out-cubic for
gestures, in-out for walks/turns, out-back (small) for pops/stamps.

| action | construction | timing |
|---|---|---|
| idle stand | arms variants (down/hips/point/raise/shrug), 1-2px bob | bob 24f loop, blink 4f every 60-120f |
| point | arm extends to target, head turns first (gaze leads) | anticip 4f, extend 7f, hold >=12f |
| shrug | both arms up-out, head tilt 4° | up 8f, hold 10f, drop 6f |
| yawn | head back 6°, O-mouth grows, arms stretch | 18f total, hold peak 8f |
| knuckle crack / fist pump | fists meet at chest, tiny star pop | 8f + pop 4f |
| walk (side profile) | small steps, slight bob, arms swing opposite | cycle 16f (8+8), step ~0.35 head-widths, foot plant no slide |
| glide/hover (future folk) | no leg cycle, ring under feet, bob | bob 30f, ring pulse 20f |
| crouch/duck/kneel | hips drop, torso lean, head stays readable | down 8f, hold, up 8f |
| sit | on bed/floor/chair edge, legs straight or dangling | settle 10f, leg swing 24f |
| hold overhead | both arms up, prop + glow halo pulse | raise 10f, halo pulse 18f |
| shove/slide prop | lean, arms extend, prop slides with friction ease-out | 12f, prop decel last 5f |
| run + fall/slide | lean 12°, fast cycle, fall = rotate to floor, slide decel | cycle 10f, slide 14f |
| stamp (authority) | arm + stamp down fast, card shakes 2px, ink pop | down 5f, impact hold 6f |
| crowd reaction | unison pose swap, stagger per character | stagger 3-5f each |
| machine pop | label pill scales 0.8→1.05→1.0 over head | 9f out-back, SFX pop on frame 1 |

Expression sheet (eye/mouth swaps only, no brow rig):
dot eyes = alert · half-lid slits = sleepy/smug (protagonist default) ·
closed arcs = content · wide dots + O mouth = shock · arc smile = warm ·
angled slits = determined/angry. Blink = closed arcs 4f. Gaze direction
moves before head turn (faces-expressions law).
Walk/IK/foot-plant physics: movement-and-animation + character-rigging
skills own correctness; this library owns which poses this grammar uses.
