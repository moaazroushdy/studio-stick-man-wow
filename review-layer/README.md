# review-layer

The tools and records the review layer uses to judge a delivered film, cover or cues file before it
goes out. They are copies of the working set in `/workspace/review-layer/`; the copies here are the
durable ones, because `/workspace` is a single volume.

The file name `gate-rebuilt-25.py` is historical. **The build number inside the file is the source of truth** -
`VERSION = "rebuilt-27"` in the constant block, and the file asserts that its own header matches it before it
will run. The repo already has a `gate.py` of its own, which is why this one keeps its own name.

Every tool is standalone Python 3 with numpy and Pillow. They read a file and print a table of named
rows; they never publish, upload or write to a channel.

## Tools

| file | md5 | what it does |
|---|---|---|
| `gate-rebuilt-25.py` | `c7c5a0d1980e67e589c711e582c1ced0` | the gate of record, build **rebuilt-27**, 49 rows. Film, audio, text, cues contract and motion. `--profile format-character-v1` for a full-bleed character film. Exit 0 pass, 1 a named fail, 2 could not run. |
| `look-gate.py` | `6ad0fc6b08b78f5d0124efe066ae3d9b` | the سر الإشراق house look: L-4 brightness/black, L-4b accent share (natural light excluded by shape, 29 Dec), L-4c saturation, and the cover geometry rows. **سر الإشراق only** - never applied to a Closa film. |
| `cover-hook.py` | `2e563fab738347125d18635b6ca94664` | the cover as four named rows: `cover_padded`, `cover_geometry`, `cover_text_tail` (hook's lowest ink at or below 79.2% of the height, where the Shorts UI sits), `cover_contrast` (hook under 4.5:1 against the average background under it). Finds the hook as the longest single line of near-white text. |
| `caption-shot.py` | `fabdeaa5794874de4bb06ec12cb8820f` | whether a cut falls inside each cue's opening window. It does not read meaning: the words against the picture stay an eye check. |
| `ayah-static.py` | `ad6003e9ae66fa702087542afa58f734` | whether the ayah text itself moved inside its declared window: centroid drift, size change, ink-count change. Motion belongs in the background, never in the text (29 Dec). |
| `tools/public-snapshot.py` | `2887a008aac146cb4d81f2c66c2e7097` | a channel feed snapshot that prints only what changed. |

## Records

- `specs/sir-al-ishraq-look.md` - the look spec the gate measures against, including the accent
  definition (29 Dec) and the cover clause (9:16, white hook, placement per channel).
- `review/studio-bible.md` - the studio rules, with amendments A1-A8 at the top.
- `review/verdicts.md` - every verdict with the file's md5 and the numbers behind it.
- `prompts/` - the prompts the review wakes run on.

## The two rules that were learned the hard way

1. **A row that cannot run is exit 2, never a crash and never exit 1.** Exit 1 reads as "the film
   failed".
2. **A number that moves with its own definition is not a number.** The motion row was an absolute
   luma difference until 29 Dec, so darkening a film by 0.3 EV turned a passing film into a failing
   one. It is now measured against the frame's own contrast.
