# Beats, motion, effects and the camera

Sections 5.3, 5.4, 5.4a and 5.5 of the spec, plus the beat gate (5b). Two of the systems here are
specified but have never been tuned on a finished video: the effects system (5.4a) and the Fast pace
toolkit. Say so when you show them.

## 5.3 Visual beats

**Rhythm.** Follow the pace chosen in Step 2. At Standard pace, something new to look at about every
2.5 seconds: a cut to a new place, a camera arrival, a prop landing, a character action or a text
reveal. No picture sits unchanged past 2.5 seconds. Cuts between places are plain hard cuts. At
Standard and Calm pace the camera floats inside a place instead of cutting; at Fast pace it also cuts
between approved angles inside a place, about every 2 seconds (see the Fast pace toolkit below).

**Shot vocabulary**

- **Story scene** - cast acting inside a full set. The default.
- **Skit scene** - two or three characters facing each other. Only the speaker moves; hold the
  punchline face for half a second.
- **Literal metaphor** - the idea built as a thing: an empty jacket on a museum stand behind a velvet
  rope; an org chart as a glowing bicycle wheel; rivals as a staircase of blocks; a data center
  drinking a lake through a straw.
- **Hero object** - design one persistent object that stands for the thesis (a glowing jacket, a
  glowing data center looking for a home). It appears in every chapter and is the final image. Let it
  pull the camera slightly whenever it is on screen.
- **Black text card** - see below.
- **Title card** - once, at `[TITLE]`: bold hand-brushed caps, slightly tilted, accent underline
  swipe, radial speed lines, the hero object glowing behind. About 2 to 3 seconds.
- **Triptych** - the frame split into three panels with dark dividers; panels slide in one by one as
  the narrator lists three things. May stay flat 2D.
- **Table-top** - a map or document lying flat, seen from above, with pins or objects standing on it.
- **Data as objects** - never a bare chart. A ballot box with a counter, a betting board, price tags,
  block staircases, a wall screen with a falling line.
- **Close-ups are earned.** Cut or push to a close-up only when the line is about that face or that
  object: the number on the counter, the phone showing the score, the calendar page being torn, the
  one-word punchline. Reaction close-ups added just for variety were tested and rejected as
  unnecessary. When in doubt, stay wider.

**Black text cards.** Hard cut to pure `#000000` for 1.2 to 2.0 seconds on `[CARD]` lines, every 18
to 25 seconds. White handwritten font (Caveat, or Permanent Marker as fallback), set left of centre
on the vertical middle. The sentence writes itself on in sync with the voice with a slight scale pop.
Hard cut out the moment the sentence ends.

**On-screen text and UI parts** (hand-lettered, mostly caps):

- Date or place stamp on a small yellow tag hanging from a string at a top corner; drops in and
  swings like a damped pendulum.
- A wall calendar whose top page rips off and falls with gravity and a spin.
- Real quotes typed into an off-white rounded bar across the top, with the speaker's name.
- Rolling or counting numbers on a board inside the scene.
- Labels live inside the world: signs on posts, name plates, price tags, banners on strings.
- No running subtitles.

**Beat table.** For each beat write: number; start and end time; the words it covers; shot type; set;
characters with expression, pose and facing; key prop or metaphor; on-screen text; motion;
environmental effect, or "none", with its purpose in a few words; camera angle from the approved
list; camera path (start position, each arrival and the word it lands on); transition out.

The engine keeps this table in `engine/2d-documentary/src/beats.json`, one object per beat, with
those fields. `tools/stage-check.mjs` reads the same file, so the table and the checks cannot drift
apart.

## 5.4 Motion

- **Idle life always:** blink about every 3.2 seconds (never on frame 0), a small breathing bob, hair
  or prop sway.
- **Talking:** mouth shapes driven by the voice loudness, slight head tilt. Only the speaker moves.
- **Walking:** legs scissor from the hip while the body translates and bobs; entrances settle on a
  spring.
- **Props:** arrive with a pop (0.8 to 1.05 to 1.0), drop with gravity and a swing, count up as
  numbers.
- **Staged entrances** only when the line is about something appearing (a building rising on "the
  giant buildings").
- **Impact shake:** a short damped jolt only when something physically lands (a banner, a stamp, the
  key number).

Every movement needs a reason in the narration. Land each visual punch on the exact word it
illustrates.

Character limbs and mouths update on twos (every second frame); camera and physics run on every
frame. In code that is one helper, not a habit to remember:

```ts
const twos = (frame: number) => Math.floor(frame / 2) * 2;   // limbs and mouths
```

## 5.4a Environmental effects system

Selected scenes get subtle environmental motion so they feel alive and cinematic. This is a
selective enhancement, not a feature of every scene. **The system is written but not yet tuned on a
finished video, so show the effects plan at the beat gate and expect feedback.**

**Creative rules**

- Do not add effects to every scene. First identify the scenes that benefit; the rest stay clean.
- An effect must match the environment, the story and the emotional tone of the beat.
- Keep effects subtle. No dense particle clouds, random movement, clutter, or anything that pulls the
  eye off the subject.
- Every effect has a stated purpose: creating atmosphere, showing environmental movement, adding
  realism, or emphasising a story moment. If you cannot name the purpose in a few words, leave the
  effect out.
- An effect never hides a face, a sign, on-screen text or the thing the line is about.

**Two kinds of effect.** The camera floats, so where an effect lives matters.

- **In-world effects** sit at a position inside the 3D set and shift correctly as the camera moves:
  dust in a light beam, rain, snow, smoke from a chimney, steam, sparks, falling leaves, blowing
  papers, ground mist. Build these in the set. An in-world effect painted flat over the frame looks
  stuck to the lens.
- **Lens effects** stay on the frame on purpose: soft glow, vignette, a light flare, a faint overall
  haze. Use flat layered 2D for these. When the camera is fully still, a flat layered effect is also
  acceptable for in-world atmosphere because nothing reveals the difference.

**Effects menu.** Dust particles floating through sunlight or a spotlight. Wind: trees, leaves,
flags, curtains, litter and papers; on characters only hair tips, a tie, a scarf or a held paper.
Characters are flat cut-outs, so clothing cannot truly billow. Smoke, steam, fog and ground mist.
Sparks, glowing particles and electrical flicker. Rain, snow, floating debris and moving clouds.
Light rays, screen glow and flickering lights. Fake light rays with soft translucent cones or planes;
do not use true volumetric lighting. Heat shimmer: rare, at most once per video, because it distorts
the image per pixel and is slow to render without a graphics card.

**Choose by the tone of the scene**

| Scene tone | Effects that fit |
| --- | --- |
| Calm interior, flashback | Dust in a light beam, soft light rays, slow curtain sway |
| Tension, trouble | Flickering light, drifting smoke, sparks |
| Night, secrecy | Mist near the ground, window glow, slow haze |
| Outdoors, daytime | Moving clouds, wind in trees and flags, blowing leaves |
| Loss, bad news | Rain, grey mist, papers on the ground |
| Technology, power | Screen glow, small glowing particles, electrical flicker |
| Factory, kitchen, city | Steam, chimney smoke, heat shimmer (rarely) |

**Budgets.** Per scene: at most one main effect and one quiet background effect at the same time. Per
video: roughly a third of scenes get a main effect. The accent colour stays reserved: glowing
particles in the accent colour appear only around the hero object.

**Style.** Draw effects in the same cartoon hand as everything else: smoke and steam as soft rounded
puffs, rain as short ink strokes, sparks and dust as small simple shapes, mist as soft flat bands.
Realistic smoke or fog next to stick figures looks pasted in.

**How to build them.** Drive every effect from the frame number with a fixed random seed, so each
render is identical and effects loop cleanly. Do not use GSAP or any clock-based animation library:
Remotion renders one frame at a time, and clock-based tweens add a failure point with no benefit. Use
Three.js for in-world effects (instanced particles, planes, cones) and Remotion with React, SVG, CSS
or Canvas for lens effects. Keep particle counts low: dozens, not thousands. Fade effects in and out
over half a second; never pop them on. Wind has one direction and strength per scene, shared by
everything it touches. Keep particles out of the camera's path and away from the lens; a particle
passing close to the camera becomes a large blur.

**Check.** When reviewing frames, confirm each planned effect is visible but quiet, matches the tone,
covers nothing important, and that scenes marked "none" are clean.

## 5.5 Camera: floating through the world

The camera lives inside the set and moves like a crane or drone, not like a slide show. Earlier tests
taught three lessons: a locked camera feels dead; a camera that pushes in on every beat hides what
the line is about; and cutting to close-ups inside a scene just for variety feels jumpy. So the
camera floats, and it floats for a reason.

**Decide per beat what the viewer must look at, then choose:**

- **WIDE** - the line is about a place, a group, a total, "everyone". Show it all; drift slowly or
  pull back to reveal.
- **HERO** - the line names one object, number or person. Glide toward it so it is clearly the
  centre, keeping its supporting elements in frame.
- **FOLLOW** - something moves (a truck, a walker). Travel with it.
- **STILL** - nothing needs emphasis. Hold with a barely visible drift.

**How it moves.** Describe each camera position as a target point plus an orbit angle, an elevation
and a distance. Interpolating those gives true arcs: the camera swings around its subject instead of
sliding in a straight line.

One continuous move, never stop-and-go. A camera path is a single smooth curve through all its
waypoints (for example a Catmull-Rom spline over position and view direction). Waypoints are points
the camera passes through at speed, not places to stop. Do not ease each leg separately: that makes
the camera halt for a fraction of a second at every waypoint, which reads as a deliberate pause
mid-move and was flagged as a defect.

Slow down only at the true start and true end of a move, and where the story needs the camera to
settle (arriving on a group before a skit). Along the way the speed may vary gently around a turn but
never drops to zero. Do not place two waypoints close together to fake a hold; if a hold is wanted,
end the move there.

One camera idea per beat. Add a very slow hand-held drift so still moments stay alive.

Use the angles the 3D set makes possible, chosen per scene: straight down on a table map, low angle
looking up at a tower or a sign, a crane up from street level over rooftops, a swing around a
standoff.

Speed-matched moves. Tie camera speed to the pace of the narration: travel faster through quick,
punchy lines and slow down on heavy ones, so the camera's pace follows the voice. Time each arrival
to the word it is about.

### Approved angle list

Pick from these per beat and name the chosen angle in the beat table. They are deliberately simple
and all suit flat cut-out characters; avoid anything that looks straight down on a person or circles
closely around one.

Angles for people:

- **Over-the-shoulder** - the camera sits behind one character, whose head and shoulder frame the
  edge of the shot, looking at the person they are talking to. The first choice for skits: it puts
  two people in the same room and gives each cut a purpose. Use the back view for the near character.
- **Point-of-view** - the camera sees what a character sees: the phone in their hands, the building
  outside their window, the crowd in front of the podium. Use right after a reaction, to show what
  caused it.
- **Two-shot profile** - two characters face each other in side view, one at each side of the frame,
  with the set between them. For a standoff or an argument.
- **Hero low angle** - the camera at knee height looking slightly up at one character. For a boss, a
  winner, or someone making a bold claim.
- **Back view reveal** - the character in the foreground with their back to us, looking at something
  large beyond them. For lines about what they are facing: a building, a crowd, a falling chart.
  Pairs well with the hero object.

Angles for places and objects:

- **Establishing high-wide** - raised and far back, the whole location visible with the characters
  small inside it. Use as the first shot in every new location, so the viewer knows where they are
  before the camera moves in.
- **Through-the-frame** - shot through a doorway, a window or between two foreground objects, so the
  scene sits inside a natural frame. An occasional variation on a plain wide shot.
- **Ground-level** - the camera almost on the floor, looking along it. For a vehicle arriving, feet
  walking in, or a row of objects stretching away.
- **Object hero shot** - close and slightly below one object, with the scene soft behind it. For the
  hero object, a money bag, a sign, a ballot box.
- **Slight tilt** - the whole frame leans a few degrees. Use rarely, at most once or twice per video,
  for a moment of trouble: a crash, a scandal, a panic.

**How to choose:** start every new place with the establishing high-wide; use over-the-shoulder and
two-shot profile for dialogue; use back view reveal and hero low angle when the line is about scale
or power; use point-of-view and object hero shot when the line names a thing; keep ground-level,
through-the-frame and the tilt as occasional variety. Do not repeat the same angle more than three
beats in a row. Every angle still obeys the staging and framing rules: characters fully in or fully
out of frame, nobody sliced by a wall.

**Dialogue is the exception: cut.** In skits use locked shots that cut between angles on the start of
each line, each with only a barely visible drift. No dolly or zoom during a line.

**Groups stay wide and still.** When three or more people stand together, frame the whole group with
some of the set around them and do not push in. A push-in is for a single subject with space around
it. Zooming into a packed group was tested and made the scene worse.

**Continuous opening.** Start the video with one unbroken flight that carries the viewer into the
world (from the street, through the door, down the hall, around to the people the story is about).

**Dolly-through transitions.** At chosen scene changes, arc smoothly into one object until it fills
the frame and open the next scene from it: through a doorway, out through a window, into a phone
screen, into a banner, into a glowing window. Prefer real pass-throughs (an actual opening in the
wall). Where that is not possible, hide the join with a brief wash of the object's own colour, six to
nine frames each side. Use four or five per minute at most; every other scene change is a plain hard
cut.

**Finish with an orbit around the final image** when the story ends on a standoff or the hero object.

### Fast pace toolkit

Use when the pace is Fast. Speed comes from cutting more often and travelling quicker, never from
stopping and starting. **This toolkit is written but not yet tuned on a finished video, so show it in
the storyboard and expect feedback.**

- **Cut about every 2 seconds.** Most shots last 1 to 3 seconds. Inside one location, cut between
  angles from the approved list on the start of a sentence or on a key word, instead of floating the
  whole time.
- **Short, quick camera moves.** A move covers its path in roughly 0.5 to 1 second, with a quick
  launch and a firm landing, then holds with a slight drift until the next cut. It is still one
  smooth curve with no pause on the way.
- **Whip-pans.** A very fast sideways sweep of about a third of a second with motion blur, used at
  scene changes. Up to about four per minute; alternate the direction.
- **Punch-in cuts.** On a key word, jump straight to a closer framing with no camera travel. Use only
  on a single subject or object that the line is about, never on a group of three or more.
- **Two or three events per beat.** Props popping in, numbers counting, signs dropping, each landing
  on its word. Entrances take 4 to 6 frames instead of settling slowly.
- **Quicker dolly-throughs.** Keep them, but cover the push in under half a second.
- **Give it breathing room.** After a big reveal, on each black card, and on a skit punchline, hold
  for a full beat. Do not run more than three one-second shots in a row; constant speed with no rest
  becomes tiring and hard to follow.
- **Everything else still applies.** Characters fully in frame or fully out, nobody sliced by a wall,
  no zoom during a dialogue line, groups stay wide, the effects budgets, and every cut and move tied
  to a word in the narration.

### Keep the camera out of trouble

Each of these produced a broken shot in testing:

- For every camera key, compute the actual camera position and confirm it is inside the room, in
  front of walls and curtains, above the floor, and not inside furniture or a character. Check the
  midpoint of every move too: an arc between two safe positions can swing through a wall.
- Do not let a floor piece, carpet or road run underneath or behind the camera, and never fly through
  a cut-out character. Hide or shorten such pieces while the camera passes.
- When the camera passes through a door or window, switch which side of the wall is drawn at the
  moment the opening fills the frame.
- Draw only the faces of a box that look toward the camera.
- After a dolly-in, check that sign text and the hero object are not cropped at the frame edge.

### Framing rules for characters

- **Fully in or fully out.** At the start, middle and end of every shot, each character is either
  completely inside the frame with a margin, or completely outside it. A character cut by the frame
  edge, by a wall or by a prop fails; re-frame the shot. The only allowed exceptions are a character
  briefly entering or leaving during a pan, and the near character in an over-the-shoulder shot.
- **Approach a row of people from the front.** Never swing the camera around the end of a row of
  cut-outs: seen side-on they stack into one column, and at close range they blur. To reach a group,
  travel past at a distance and then turn to face them front-on.
- **Keep a sensible distance.** Do not bring the camera closer to a character than about two body
  heights unless the shot is an earned close-up.
- **No blank walls in a pan.** Any wall the camera sweeps across needs detail on it (panels, lamps,
  windows, posters), so a turn never passes through an empty single-colour frame.

## Beat gate (5b)

Send the beat table plus a storyboard contact sheet: rendered stills at the start, middle and end of
each beat so the camera path is visible. For videos over 5 minutes, send the full table and stills for
the first 90 seconds plus each chapter's key shot. Wait for approval.
