# Film Cart — user spec (pasted deconstruction of WtvBlN9HfLw "Too Busy to Get Better?")

Saved for traceability. Source measured locally: 13.474 s, 608x1080, 30 fps,
motion 3.139, first_3s 2.642, verdict window 2.184, longest still 0.0 s,
grain sigma 1.476, views 3,164,394 (per user spec). Profile:
profiles/WtvBlN9HfLw.json (one profile only).

## Story
Two men push identical crate carts on square wheels. Top (KEEPS PUSHING,
muted grey) never stops, laughs "HA"/"HA HA", says "NO TIME", ends 165 M.
Bottom (STOPS TO FIX, glowing white, amber cart) stops at 30 M, kneels and
carves front wheel (3-4.5 s) then rear wheel (5-6.8 s) square->round with
white/amber sparks, counter frozen at 30 M while top climbs, accelerates,
overtakes at 10.0 s (140 M vs 139 M), blasts off-screen right, counter
438 -> 745 M. Verdict above top cart 11-13.5 s: "HE HAD NO TIME TO SAVE
TIME." Final image: top alone mid-stage still pushing square wheels under
the verdict; bottom lane empty except speed-dust trail, counter 745 M.

Psychology: chronic-busy illusion vs stopping to build leverage; mockery of
the man who "wastes time" fixing his tool, paid for when the counters invert.

## Format
13.5 s, 1080x1920, 30 fps, 0 hard cuts, locked-off, dark obsidian stage
#050507, glossy floor reflection under both ground lines (y~880 top,
y~1320 bottom), faint warm gradient far right, light dust particles and
faint floor glow pools (depth-texture-3d) without breaking contrast.
Figure: studio rig, side_right +1, back limbs darker, draw order
back_leg->back_arm->torso->head->front_leg->front_arm.

## Header HUD
"DISTANCE" centered (y=48, #6E7075, size 24 in spec; scaled for legibility).
Left col x=255: "KEEPS PUSHING" (y=115, white) + counter (y=185, size 68):
6->20->33->46->60->76->85->99->112->125->139->155->165 M.
Right col x=825: "STOPS TO FIX" + counter:
6->20->30 (hold 2..7 s)->72->85->140->438->745 M.
Overtake beat 140 vs 139 at 10.0 s and finals 165 vs 745 are exact.

## Top lane
Muted grey cart #5E6268, 3 stacked crates, angled axe in top crate,
45-degree rocking square diamond wheels; muted grey-white stickman #C8CACC.
0..13.5 s braced forward push lean ~32 deg, hands pinned to push-bar,
travels x=190->540, square wheels rock/clunk, cart jolts.
Captions: "HA" 3 s, "HA HA" 4-5 s, speech bubble "NO TIME" 9 s,
verdict "HE HAD NO / TIME TO SAVE TIME." 11-13.5 s white above top cart.

## Bottom lane
Warm amber wood cart #D49442, 3 crates + axe, glowing white stickman
#FFFFFF with rim halo. 0..2.0 s pushes x=190->280 (6->20 M). 2.0..2.8 s
halts upright lean ~4 deg (30 M). 2.8..6.8 s kneel (allow_kneel=True):
front wheel 3-4.5 s, rear 5-6.8 s, chipping sparks, wheels morph
square->round. 7.0..11.2 s braced lean ~24 deg, accelerates x=280->1220,
speed-dust trail, spinning wheels (>=180 deg/3 s), overtake 10.0 s,
off-screen ~11 s; dust + right sparkles sustain motion to 13.5 s.

## Audio
100% original synth pulse + claps, chisel/carving cues, synth mocking
laugh cue, launch whoosh, bass hits at overtake and 745 M. -14 LUFS.
Never reuse source music.

## Pipeline
plan.py (--source-video WtvBlN9HfLw --source-views 3164394) ->
specs/film_cart.spec.json -> spec_check -> film_cart.py ->
motion_qa --strip -> gate -> score. EN + AR.
NOTE: workflows/shorts-systems-2026/ deliberately NOT opened/run/copied
(no user go-ahead for that folder), though the pasted prompt mentions it.
