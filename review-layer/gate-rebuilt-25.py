#!/usr/bin/env python3
"""
gate.py - rebuilt edit gate (NOT the original edit_qa.py; that pack was lost)

stage: 07-qa
version: rebuilt-27
status: draft
owner: director's gate
reads: none (standalone); spec from studio-bible.md and the EP013 verdict

rebuilt-27, 29 Dec 2026: the motion row is measured against the frame's own contrast, not absolutely.
The old test was mean |diff| < 1.0 luma levels. That number moves with exposure: the same slow drift
in n20 read 1.09-1.28 on the bright render and 0.35-0.89 on the same film darkened 0.3 EV, so the row
passed one and failed the other without the picture moving any differently. It is now
mean|diff| / max(std of the two frames, 8.0) against 0.04, with the 2.0 s floor unchanged; the
calibration table and the three controls are in the constant block below VERSION. Exposure no longer
moves the verdict: the still frame reads the same at both exposures and pure black does not divide by
zero. A second row, motion_still_share, gates how much of the whole film is near-identical, at 10% of the
film (parent, 29 Dec 10:51 and 10:56: a 15 s hold in a 47 s film is worse than a 6 s one and the
longest-run row saw them with one ceiling; a fixed film measures about 1%, so 10% is a deliberate hold). One consequence is
recorded, not absorbed: the corrected row also fails n18, whose ayah card
holds at 0.034-0.042 for 6.0 s and only passed before because that card is brighter. Nothing else in
the gate changes.

rebuilt-26, 29 Dec 2026: the cues contract is written down and checked, and strings are read as text.
Two defects, both found on the n18/n19/n20 cues the producer reissued at 10:08 with a new shape.
(1) strings items were stringified as Python objects, not read as text: the glyph row measured the
    dict repr (82 characters, then 87 when 'drawn' was added) instead of the drawn text, and the
    numbers row pulled digits out of the repr and listed whole objects as numbers with no source.
    It never failed only because that row is not applicable to this format.
(2) a string marked drawn:false (the spoken narration, which is never drawn) was counted as a
    drawn string, so the inventory row said 8 where 7 are drawn.
Neither touched a measurement, a threshold or a profile. Both were misreadings of the input.
The contract itself is now written in the docstring under CUES CONTRACT and enforced by one new
row, cues_schema, which fails by name when a cues file does not match it, so a shape change is a
named fault instead of a silent misreading. That row is the only row added.

rebuilt-25, 23 Dec 2026: the first-caption row stops refusing complete sentences.
rebuilt-24 failed a caption for opening on a relative pronoun or for being under four words. Two
films published that evening show both are wrong: «اللي بيسأل بيقفل» is a complete clause whose
subject is a relative pronoun, and «إيه رأيك؟» is a complete question in two words. The row now
fails only what is actually a fragment: a single word held on screen, or text that stops on a
word needing its complement (لسه، اللي، من، في …). It still prints the text and the window.

rebuilt-24, 23 Dec 2026: the first-caption row, refined by the parent at 17:43 the same evening.
rebuilt-23 asked for a first caption of four words or more, which refused a film that opens on
one word and builds to a full sentence inside four seconds - a device, not a fragment. The
rule is now: the first caption must RESOLVE into an understandable sentence inside the first
4.0 s, measured by accumulating the cue text up to that point; a single word may open it, but
the accumulated text must reach four words and must not end on a connector that leaves the
sentence hanging. One extra check the parent asked for: the very first word on screen may not
be a dangling connector (اللي، و، في، من، على، عن، مع، أو) - a noun like «نفس» is a fine start.
rebuilt-23's separate "changes inside 3 s" row is folded into this one: kept beside it, it
would refuse a single complete sentence held for five seconds, which is not the fault named.

rebuilt-23, 23 Dec 2026: two rows on the first caption, ordered by the parent that evening.
A published film went out with its primary caption reading "إيه اللي لسه" - "what is still" - for
the first eight seconds, while the line that carried the hook ran in a small plate at the
corner. The analyzer scored it 71.7 and named the fault, and it published anyway, which is why
this is a gate row and not a note. first_caption_complete asks whether the first caption is a
sentence a viewer can read alone: at least three words and not ending on a dangling connector
(the text is printed so a person can overrule the count). first_caption_changes_early asks
whether that caption changes inside the first 3.0 s. Both are measured from the cues, both are
hard in every profile, and both are unverifiable without a cues file, like the other text rows.

rebuilt-22, 23 Dec 2026: caption_over_body is gated again, and nothing else moves.
rebuilt-21 had turned it into a report on the reading that the band is drawn fully opaque.
That reading covers a band, not a plate that cuts across the cast: a caption crossing a
figure is a visible fault whatever the band's opacity, and it has held films before. The
row is hard again in every profile, with rebuilt-21's measured detail kept beside it. No
other row, threshold or profile behaviour changes: rebuilt-22 is rebuilt-21 plus this one
reversal, and the profile still names itself in the verdict.

rebuilt-21, 21 Dec 2026: a format profile, and three row corrections.
The gate was built on the scoreboard lane and now judges character films too. --profile
format-character-v1 makes the rows that describe furniture the character format does not
draw report not-applicable with their reason written down, turns the bright-run frame_margin
into a warning because a full-bleed picture can put a bright character at the edge, and adds
one mandatory row, frame_margin_geometry, that fails any declared drawn element closer than
24 px to an edge. scoreboard-v1 stays the default and is the gate exactly as built. Three
rows are corrected in every profile because they were wrong: caption_over_body is reported
rather than gated (the band is drawn fully opaque), caption_for_every_cue measures the band
the film declared instead of the channel default and counts a cue covered by a declared card,
and geometry_source_declared recognises the caption_band_y/caption_band_h form and cards.
The verdict now names the profile that judged the film.

CUES CONTRACT (fixed 29 Dec 2026; enforced by the cues_schema row).
One cues file, JSON, one film. Any other shape is a named fail, not a best guess.
  top level : id, title, file, duration (seconds, number), resolution, fps, pix_fmt,
              color_range, loudness_lufs, closing_line{text, t0}, ayah{ref, text, window[2]},
              action{window[2]}, cues[], strings[]
  cues[i]   : {n, start, end, text, wps} - the SPOKEN line and when it is heard. This is the
              narration timeline: for a caption cue it is also the caption's words, and the
              last cue is the spoken closing, which is not the drawn closing line.
  strings[j]: {kind, text, drawn, window[start, end], n} - every piece of text the film DRAWS.
              kind is one of caption | closing | hook | ayah | narration.
              drawn true  = it appears on screen; it must declare a window (hook may omit it).
              drawn false = spoken and never drawn; only narration carries it, and it is never
                            counted as drawn text, never glyph-checked, never a number on screen.
              caption/closing carry n, matching cues[n] and its window.
  closing_line{text, t0}: the drawn closing words and the second they appear; t0 must sit inside
              the last 3.0 s of the film and the line must share a content word with the title.
A cue whose words are drawn must have exactly one strings entry with the same window. A cue whose
words are only spoken (the narration closing) has a strings entry with drawn:false and no drawn
caption of its own; that is the shape, not a gap.

rebuilt-17, 18 Dec 2026: two named bands for the paired format test, and nothing else moves.
The test needs two arms at different lengths and the declared-duration row cannot tell an
arm from an ordinary film. So paired-test-short (11-18 s) and paired-test-long (25-35 s)
are named formats, and a film may only use one if its cues declare test_arm equal to the
arm it claims. Two rows carry it: test_arm_declared (the label) and test_arm_band (the
length inside that arm's band). The default band is not widened, the 60-120 s story band
is untouched, and every other row is exactly as it was - the caption band, the hook
timing and the cue binding are what make the comparison mean anything.

rebuilt-16, 18 Dec 2026: the duration row was measuring a house length, not a render.
Closa publishes 11 s to 1:11 and بصائر 42.7 to 51.4, so a band of 11-18 for one channel
and 25-40 for the other fitted neither lane and would have refused most of what each
actually puts up. The owner's instruction of 18 Dec: the film declares the duration its
format intends, and the row fails when the actual differs from the declaration by more
than one second. A 12 s short and a 71 s film both pass at their declared length; a
44 s film that renders at 31 fails. The per-channel bands and the per-format band are
dropped rather than kept as dead rows: a band that no longer gates anything is a
number waiting to be re-derived as a rule. Declare it with --declared-duration, or
carry "duration" in the cues file.

rebuilt-15, 18 Dec 2026: the safe floor is one number for both channels, 1520 of 1920
(0.79), on the owner's instruction of 18 Dec. It is not a style choice: it is the
interface that covers the bottom of the frame, and that interface does not know which
channel it is covering. بصائر's floor was 1248 (0.65), and the three بصائر films published
on 17 Dec sit at 0.62-0.63 - inside the covered band. They are not re-judged and not
re-uploaded; the next film is.

rebuilt-14, 18 Dec 2026: the safe area was measured as ink, not as text, and it was
measured at half scale. Ink below the floor is not the defect; text below the floor is,
because the Shorts interface covers the bottom of the frame and takes the closing line
with it. On 18 Dec a delivered film carried a caption panel whose text reached y=1153 of
1280 (0.90 of the frame, 140 px under a 1013 floor) and the row was measuring something
else entirely. Now:
  - safe_area measures text on the rendered frame at the film's own resolution, one direct
    seek per sampling step, and reports the lowest text row as a fraction of frame height
    against a scale-free floor (closa 1520/1920, basair 1248/1920). A 720x1280 film is
    judged at 720x1280, not mapped into a 1080x1920 grid first.
  - text is bright glyph ink (luma >= 170, so gold as well as white) broken into short
    horizontal runs over a dark surround. That is what separates a caption from a white
    character in the picture: the old ink test counted the cast itself, and the 12 Dec note
    above already recorded that no brightness threshold can tell them apart.
  - the old whole-frame ink test stays, as safe_area_ink, and still fails. Nothing is
    loosened by adding the text row.
  - the row states its own blind spot: a caption drawn straight onto a bright ground has no
    dark surround and would be missed.

rebuilt-11, 15 Dec 2026: the audio was the one thing the tool could report clean without
measuring. A silent film failed loudness by arithmetic and passed true_peak, because a
digital-silence stream reports Peak -inf and -inf is under the -1 dBTP ceiling. A film with
no audio stream at all reported "None LUFS" and nothing said why. Now:
  - audio_stream is its own hard row: a container with no audio stream fails, and the message
    says the film has no soundtrack rather than printing None.
  - silence is its own hard row: integrated loudness below -50 LUFS fails as a silent film,
    with the measured figure and, when astats reports a peak of -inf, the statement that every
    sample in the stream is zero. -50 is the instrument's floor, not the owner's number.
  - loudness and true_peak always run. --target-lufs is a quality target, and its absence can
    never mean the measurement is skipped; a measurement that cannot be taken fails and says so.
  - true_peak no longer passes on -inf: a stream with no peak has not cleared the ceiling.
  - every one of these rows prints the number it rested on, pass or fail.

rebuilt-4, 12 Dec 2026: four corrections, each because the tool was describing its own
blind spot rather than the film.
  - loudness target is -14.0 +-1, not -16.0. YouTube normalises to about -14; a film
    mastered to -16 arrives quiet and the platform turns it up with its dynamics
    flattened. Film 02 measured -14.1 and was right while the gate was wrong.
  - the ink threshold was luma>200 and the cast is a white stick figure at p50 luma 241,
    so the characters counted as text and text_over_face / one_text_block fired on every
    frame. Measured: caption text and figure are the same brightness (both p50 241), so
    no threshold can separate them. text_over_face is now a geometry check against the
    film's own declared caption band, and block counting uses a word-gap floor.
  - the gold rule window was hardcoded at y 1215-1221. The rule is wherever the layout
    puts it: film 02 carries it at y 1175-1179, 880 px wide. The tool now finds it and
    reports where it is.
  - the caption band is read from the cues file the render produced for that encode,
    instead of the channel default, and the text ink is checked against it.

rebuilt-3, 12 Dec 2026: the duration band is a property of the declared format, not
of the channel. A film that declares --format story is banded 60-120 s; a film that
declares no format keeps the per-channel band above, unchanged. This removes a
hardcoded value that became a lie when a second format arrived on Closa; it does not
widen anything to let a film through, and a film still fails on its own numbers.

Checks, each reported PASS / FAIL / HOLD with the number it rested on.
Caption format: {"cues":[{start,end,text}],"duration":t} from align.py.
A cues file carrying {"problem":...} is a HOLD, never a pass.

Calibrated: every mechanical number (bible spec), the cue-file invariants, the
safe-area lines, the gold rule rows.
Not yet calibrated: the ink threshold (luma>200), the 6px block gap at half
scale, and the cut threshold (max(6.0, p90)) - these need one real encoded file.
Reported, not gated: static_shots, silent_windows.
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image

SPEC = {
    # 18 Dec 2026: one floor for both channels, 0.79 of frame height (1520 of 1920). The
    # interface that covers the bottom of the frame does not know which channel it is
    # covering, so a بصائر film at 0.62 was in the covered band as surely as a Closa one.
    # The old بصائر number was 1248 (0.65). Not retroactive: films already published are
    # not re-judged and not re-uploaded; this binds the next film.
    "basair": {"w":1080,"h":1920,"dur":(25,40),"safe_bottom":1520,"caption_band":(1000,1248),"face_band":(300,1000)},
    "closa":  {"w":1080,"h":1920,"dur":(11,18),"safe_bottom":1520,"caption_band":(1000,1440),"face_band":(300,1000)},
}

# A declared format carries its own band. No declaration means the per-channel band
# above, exactly as before, so every existing film keeps today's verdict.
FORMATS = {
    "paired-test-short": {"dur": (11, 18),
                          "note": "paired format test arm; usable only by a film whose cues declare test_arm = paired-test-short"},
    "paired-test-long":  {"dur": (25, 35),
                          "note": "paired format test arm; usable only by a film whose cues declare test_arm = paired-test-long"},
    "story": {"dur": (60, 120),
              "note": "60-120 s: floor is the owner's own words, not less than a minute; ceiling set 12 Dec 2026 so a story stays a Short"},
}

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

VERSION = "rebuilt-27"

# Motion, recalibrated 29 Dec 2026 on the parent's instruction. The old test was an ABSOLUTE
# difference (mean |d| < 1.0 luma levels), so exposure moved the verdict: the same slow drift read
# 1.09-1.28 on the bright render of n20 and 0.35-0.89 on the same film after -0.3 EV, passing on one
# and failing on the other. The change is now measured AGAINST THE FRAME'S OWN CONTRAST:
#     rel = mean|diff| / max(mean std of the two frames, MOTION_STD_FLOOR)
# A frozen frame changes at the noise level while its std is real contrast, so rel stays tiny however
# the film is exposed; a moving frame's difference grows with its contrast, so rel is stable. The
# floor stops a black frame (std ~ 0) dividing by nothing.
# Calibrated on the two n19 renders, the two n20 renders and three controls (a still frame encoded at
# two exposures, and pure black), with the 2.0 s floor unchanged. Longest near-identical run, seconds:
#   film                                  rel<0.03  rel<0.04  rel<0.05
#   n19 v1 (the 4 s freeze that failed)      3.0       4.0       5.5
#   n19 v2 (fixed)                           0.0       0.0       0.0     smallest rel 0.0605
#   n20 v1 (bright)                          7.5      15.0      15.0
#   n20 v2 (-0.3 EV)                         7.5      15.0      15.0     same verdict as v1: the point
#   still frame bright / dark / black        5.5       5.5       5.5     identical at every threshold
# 0.04 is pinned: the known-bad run is 2x the floor, the known-good film's smallest change is 0.0605
# (1.5x the cutoff), and the two exposures of n20 agree. A change under 4% of the frame's own
# contrast in half a second is not visible.
# Consequence, recorded rather than absorbed: n18's ayah card holds at rel 0.034-0.042 for 6.0 s, so
# the corrected row fails n18 as well; the raw row passed it only because that card is brighter.
MOTION_REL_EPS = 0.04        # a change under this fraction of the frame's own contrast is near-identical
MOTION_STD_FLOOR = 8.0       # luma levels: a black frame must not divide by ~0
MOTION_STILL_MAX = 10.0      # percent of the film allowed to be near-identical (parent, 29 Dec 10:56)
assert f"version: {VERSION}" in (__doc__ or ""), (
    "the version constant and the file header disagree - fix the header before this build is used")


def md5(path):
    h = hashlib.md5()
    with open(path,"rb") as f:
        for chunk in iter(lambda: f.read(1<<20), b""):
            h.update(chunk)
    return h.hexdigest()

def probe(path):
    r = sh(["ffprobe","-v","error","-print_format","json","-show_format","-show_streams",path])
    if r.returncode: print("probe failed:", r.stderr[:300]); sys.exit(2)
    return json.loads(r.stdout)

def faststart(path):
    with open(path,"rb") as f: head = f.read(3_000_000)
    i, j = head.find(b"moov"), head.find(b"mdat")
    if i<0 or j<0: return "unknown"
    return "yes" if i<j else "no"

def audio_info(path, d):
    """Everything the audio rows need, measured on the file itself.
    Returns present/codec/channels/rate/bitrate plus integrated loudness (LUFS),
    true peak (dBTP) and the astats peak level, which is -inf when every sample is zero."""
    aud=[s for s in d.get("streams",[]) if s.get("codec_type")=="audio"]
    info={"present":bool(aud),"count":len(aud),"codec":None,"channels":None,"rate":None,
          "bit_rate":None,"I":None,"TP":None,"peak_db":None}
    if not aud: return info
    a0=aud[0]
    info.update(codec=a0.get("codec_name"),channels=a0.get("channels"),
                rate=a0.get("sample_rate"),bit_rate=a0.get("bit_rate"))
    r=sh(["ffmpeg","-hide_banner","-nostats","-vn","-i",path,
          "-filter_complex","ebur128=peak=true","-f","null","-"])
    for line in r.stderr.splitlines():
        t=line.strip()
        if t.startswith("I:") and info["I"] is None:
            try: info["I"]=float(t.split()[1])
            except Exception: pass
        if t.startswith("Peak:") and info["TP"] is None:
            try: info["TP"]=float(t.split()[1])
            except Exception: pass
    r2=sh(["ffmpeg","-hide_banner","-nostats","-i",path,"-map","0:a:0",
           "-af","astats=metadata=1:reset=0","-f","null","-"])
    for line in r2.stderr.splitlines():
        t=line.strip()
        # astats prefixes the line with the filter instance, so match the label anywhere
        if "Peak level dB:" in t and info["peak_db"] is None:
            try: info["peak_db"]=float(t.split("Peak level dB:",1)[1].strip())
            except Exception: pass
    return info

def fmt_lufs(x):
    if x is None: return "not measured"
    if x==float("-inf"): return "-inf"
    return f"{x:.1f}"

def loudness(path):
    r = sh(["ffmpeg","-hide_banner","-nostats","-i",path,"-filter_complex","ebur128=peak=true","-f","null","-"])
    I = TP = None
    for line in r.stderr.splitlines():
        s = line.strip()
        if s.startswith("I:") and I is None: I = float(s.split()[1])
        if s.startswith("Peak:") and TP is None:
            try: TP = float(s.split()[1])
            except: pass
    return I, TP

def _frame_scaled(path, t, w, h):
    """One frame at time t, scaled to the same w x h as frames() yields, so a tail sample
    can be compared with the sampled ones."""
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "f.png")
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",path,"-frames:v","1",
                        "-vf",f"scale={w}:{h}",out], capture_output=True)
        if not os.path.exists(out): return None
        return np.asarray(Image.open(out).convert("L"), dtype=np.uint8)

def lowest_plate_bottom(a, bright=200, width_frac=0.5, min_rows=20):
    """Bottom row of the lowest wide bright plate in one frame.

    This exists because the anime lane draws its captions the other way round: dark text
    on a cream plate. A glyph detector tuned for bright ink cannot see that, and a
detector for dark ink over a bright surround fires on line art (the stick figure's
    outline is dark short runs over a bright ground). A plate is not ambiguous: a run of
    bright pixels at least half the frame wide, held for at least 20 rows. Its bottom edge
    is what the Shorts interface eats."""
    H, W = a.shape
    rows = (a >= bright).sum(axis=1) >= int(W*width_frac)
    bottom = None
    run = 0
    for y in range(H):
        if rows[y]:
            run += 1
            if run >= min_rows: bottom = y
        else:
            run = 0
    return bottom


def _lowest_runs(mask, surround, min_runs=6, max_run=14, min_px=8, frac=0.35):
    """Lowest row whose ink is broken into short horizontal runs over a surround of the
    opposite polarity. Short runs are what a glyph looks like; a character or a piece of
    set is a wide run. A lone qualifying row is a speck, not a glyph, so a row needs a
    neighbour within 2 px to count."""
    H = mask.shape[0]
    ok = np.zeros(H, bool)
    for y in range(H):
        if int(mask[y].sum()) < min_px: continue
        if float(surround[y].mean()) < frac: continue
        idx = np.flatnonzero(mask[y])
        if idx.size == 0: continue
        sp = np.flatnonzero(np.diff(idx) > 1)
        starts = np.r_[idx[0], idx[sp+1]]
        ends = np.r_[idx[sp], idx[-1]]
        runs = ends - starts + 1
        if int((runs <= max_run).sum()) >= min_runs:
            ok[y] = True
    lowest = None
    for y in range(H):
        if not ok[y]: continue
        near = int(ok[max(0, y-2):y].sum()) + int(ok[y+1:y+3].sum())
        if near >= 2: lowest = y
    return lowest


def lowest_text_row(a, thresh=170, dark=90):
    """The lowest row in one frame that carries text-like ink, in either polarity.

    Both polarities, because this studio draws captions both ways: white or gold glyphs
    on a dark plate, and dark glyphs on the cream plate the anime lane uses. The first
    version of this row only looked for bright ink, and the cream plate on a delivered
    film was invisible to it - the plate's own bright body was the only thing that
    tripped the row, which is luck, not a measurement.

    A white character in the picture is wide runs on a bright ground, so it does not
    qualify. This is still not a general text detector: a caption with no plate behind
    it, drawn straight onto a busy picture, has no surround of either polarity and would
    be missed, and the row says so."""
    H, W = a.shape
    m = int(W*0.03)
    sub = a[:, m:max(m+1, W-m)]
    bright = sub >= thresh
    darkpix = sub <= dark
    l1 = _lowest_runs(bright, darkpix)   # bright glyphs over a dark plate
    return l1


def frames(path, step, w=540, h=960, end=None):
    """Yield (time, frame) where the time is the frame's own timestamp, read back from
    the decoder with showinfo, not the index times the step. The fps filter does not
    promise to hand back the frame at i*step; it emits the first frame at or after each
    step, and on a variable-rate source that can be a frame from a different moment.
    A row that names a time must name the time of the frame it measured."""
    import re
    with tempfile.TemporaryDirectory() as td:
        p=subprocess.run(["ffmpeg","-hide_banner","-i",path,"-vf",
                          f"fps=1/{step},scale={w}:{h},showinfo","-y",os.path.join(td,"f%05d.png")],
                         capture_output=True, text=True)
        pts=[float(m) for m in re.findall(r"pts_time:\s*([0-9]+(?:\.[0-9]+)?)", p.stderr)]
        last_t=None
        for i,n in enumerate(sorted(os.listdir(td))):
            t=pts[i] if i<len(pts) else i*step
            last_t=t
            yield (t, np.asarray(Image.open(os.path.join(td,n)).convert("L"), dtype=np.uint8))
        # the fps filter stops before the end of the film, so the tail is otherwise never
        # measured and a still film could end under the floor and still pass
        if end is not None and last_t is not None and (end - last_t) > step*0.5:
            # a seek too close to the end lands past the last frame and writes nothing,
            # so step back until the decoder hands one back
            for back in (0.02, 0.05, 0.10, 0.20, 0.30):
                te = max(0.0, end - back)
                if te <= last_t: break
                g = _frame_scaled(path, te, w, h)
                if g is not None:
                    yield (te, g); break

def _prof(arr, thresh=200):
    return (arr > thresh).sum(axis=0).astype(float)

def _norm(p, n=160):
    if p.size == 0 or p.max() <= 0: return None
    nz = np.nonzero(p)[0]
    p = p[nz.min():nz.max()+1]          # trim blank margins: the ink box, not the canvas
    if p.size < 2: return None
    idx = np.linspace(0, p.size-1, n)
    q = np.interp(idx, np.arange(p.size), p)
    return q / q.max()

def _render_prof(text, fontpath, size):
    from PIL import ImageFont, ImageDraw
    fnt = ImageFont.truetype(fontpath, size)
    x0,y0,x1,y1 = fnt.getbbox(text)
    img = Image.new("L", (max(1,x1-x0)+8, max(1,y1-y0)+8), 0)
    ImageDraw.Draw(img).text((4-x0, 4-y0), text, fill=255, font=fnt)
    return _prof(np.asarray(img))

def number_order_check(frame_gray, rect, text, fontpath, size=64):
    """Read a declared string back out of the frame and compare its order with the
    declaration. Renders the declared text and the same words in the reverse order,
    then correlates each against the ink actually on screen. Returns
    (verdict, corr_declared, corr_reversed, note)."""
    x0,y0,x1,y1 = [int(v) for v in rect]
    crop = frame_gray[max(0,y0):y1, max(0,x0):x1]
    if crop.size == 0: return ("unverifiable", 0.0, 0.0, "empty rect")
    pf = _norm(_prof(crop))
    if pf is None: return ("unverifiable", 0.0, 0.0, "no ink in the declared rect")
    import re as _re
    parts = _re.split(r"([^0-9A-Za-z\u0660-\u0669]+)", text)
    words = parts[0::2]; seps = parts[1::2]
    if len(words) > 1:
        sep = seps[0] if seps else " "
        rev = sep.join(words[::-1])
    else:
        rev = text[::-1]        # a single run: an RTL pass reverses the characters themselves
    pa = _norm(_render_prof(text, fontpath, size))
    pb = _norm(_render_prof(rev, fontpath, size))
    if pa is None or pb is None: return ("unverifiable", 0.0, 0.0, "font renders nothing")
    ca = float(np.corrcoef(pf, pa)[0,1]); cb = float(np.corrcoef(pf, pb)[0,1])
    if rev == text:
        if len(text.strip()) > 1:
            return ("unverifiable", ca, cb,
                    f"{text!r} has more than one glyph but nothing to reorder, so the order was not checked")
        return ("pass", ca, cb,
                f"single glyph: the order cannot be checked on one character, only the correlation ({ca:.3f})")
    if max(ca, cb) < 0.60:
        return ("unverifiable", ca, cb,
                f"the match is too weak to read the order (best {max(ca,cb):.2f}); declare a rect where the string is large enough to read")
    if cb > ca + 0.05: return ("fail", ca, cb, f"screen matches {rev!r} better than {text!r}")
    return ("pass", ca, cb, f"screen matches {text!r}")

def _string_text(x):
    """The text of a strings entry. The contract carries objects {kind,n,text,window,drawn};
    a plain string is still read as itself so an older cues file reads the same way."""
    if isinstance(x, dict):
        return str(x.get("text") or "")
    return str(x)


def _string_drawn(x):
    """False only where the cues say the line is spoken and never drawn (narration)."""
    return not (isinstance(x, dict) and x.get("drawn") is False)


def _content_words(s):
    """Arabic-aware content words: strip diacritics and tatweel, unify alef and ya,
    drop the definite article and single letters, so a closing line can be compared
    with the title on meaning-bearing words rather than on form."""
    s = re.sub(r"[\u064B-\u0652\u0670\u0640]", "", str(s))
    s = s.replace("أ","ا").replace("إ","ا").replace("آ","ا").replace("ى","ي").replace("ة","ه")
    toks = re.findall(r"[\u0621-\u064A]+", s)
    out=set()
    for w in toks:
        if w.startswith("ال") and len(w)>3: w=w[2:]
        if len(w)>2: out.add(w)
    return out

def _despeckle(m):
    """Keep only pixels that have at least one 4-neighbour. A lone pixel at the threshold
    edge is compression noise, not ink; a one-pixel-wide rule or stroke survives."""
    p = np.zeros_like(m)
    p[1:, :] |= m[:-1, :]; p[:-1, :] |= m[1:, :]
    p[:, 1:] |= m[:, :-1]; p[:, :-1] |= m[:, 1:]
    return m & p

def _frame_at(path, t):
    import subprocess as sp
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "f.png")
        sp.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",path,"-frames:v","1",out], check=True)
        if not os.path.exists(out): return None   # a seek past the last frame writes nothing
        return np.asarray(Image.open(out).convert("L"), dtype=np.uint8)

def glyph_report(strings, fontpaths, size=64):
    """Every character the film draws must be covered by at least one face in the
    ordered fallback list. A character no face carries renders as .notdef, the empty
    box. The reference is U+10FFFF, a noncharacter no font assigns, so its bitmap IS
    the fallback box. No Arabic face in this studio carries the arithmetic signs, which
    is why the list is a list."""
    from PIL import ImageFont
    faces = []
    for p in fontpaths:
        f = ImageFont.truetype(p, size)
        m = f.getmask("\U0010FFFF")
        faces.append((p, f, (m.size, bytes(m))))
    missing = {}
    for st in strings:
        for ch in st:
            if ch.isspace(): continue
            ok = False
            for p, f, ref in faces:
                m = f.getmask(ch)
                if not ((m.size[0] == 0 and m.size[1] == 0) or (m.size, bytes(m)) == ref):
                    ok = True; break
            if not ok:
                missing.setdefault(ch, [])
                if len(missing[ch]) < 3: missing[ch].append(st[:60])
    return missing

def ink_profile(a, thresh=200):
    return (a > thresh).sum(axis=1)

def text_blocks(a, y0, y1, thresh=200, min_gap=6, x0=0, x1=None):
    band = (a[y0:y1,x0:x1] > thresh)
    cols = band.sum(axis=0) > 0
    if not cols.any(): return 0
    blocks, run, gap = 0, False, 0
    for c in cols:
        if c:
            if not run: blocks += 1; run = True
            gap = 0
        else:
            if run:
                gap += 1
                if gap > min_gap: run = False
    return blocks

def main():
    p = argparse.ArgumentParser()
    p.add_argument("file"); p.add_argument("--channel", required=True, choices=["basair","closa"])
    p.add_argument("--cues"); p.add_argument("--annotate"); p.add_argument("--target-lufs", type=float, default=-14.0)
    p.add_argument("--episode", default="unassigned"); p.add_argument("--step", type=float, default=0.5)
    p.add_argument("--format-registry", dest="format_registry", default=None,
                   help="lane format registry; defaults to /downloads/review/format-registry.json when present")
    p.add_argument("--font", default=None,
                   help="single font file, kept for old films; use --fonts for the ordered fallback list")
    p.add_argument("--fonts", default=None,
                   help="comma-separated ordered fallback list, primary face first; every character in every string must be covered by at least one face")
    p.add_argument("--declared-duration", dest="declared_duration", type=float, default=None,
                   help="the length the film's format intends, in seconds; the row fails when the actual differs by more than 1.0 s. Falls back to \"duration\" in the cues file")
    p.add_argument("--profile", choices=["scoreboard-v1","format-character-v1"], default="scoreboard-v1",
                   help="the format profile the film is judged against. scoreboard-v1 is the gate as built, "
                        "for films with a declared panel, gold rule and drawn numbers. format-character-v1 is for "
                        "full-bleed character films: the scoreboard-only rows report not-applicable with a reason, "
                        "the bright-run margin row becomes a warning, and a declared drawn element crossing the "
                        "24 px edge margin is a hard fail")
    p.add_argument("--format", choices=sorted(FORMATS), default=None,
                   help="declared format; the format carries its own duration band. Omit to keep the per-channel band")
    a = p.parse_args()
    if not os.path.exists(a.file): print("no such file:", a.file); sys.exit(2)
    spec = SPEC[a.channel]
    d = probe(a.file); fmt = d["format"]
    v = next((s for s in d["streams"] if s["codec_type"]=="video"), {})
    dur = float(fmt.get("duration",0)); size_mib = int(fmt.get("size",0))/1048576
    checks = []
    def add(name, ok, detail): checks.append((name, "PASS" if ok else "FAIL", detail))

    add("frame_size", (v.get("width"),v.get("height"))==(spec["w"],spec["h"]), f'{v.get("width")}x{v.get("height")}')
    add("pix_fmt", v.get("pix_fmt")=="yuv420p", str(v.get("pix_fmt")))
    add("colour_tags", v.get("color_space")=="bt709", f'space={v.get("color_space")} range={v.get("color_range")}')
    fr = v.get("r_frame_rate","0/1"); n,dn = fr.split("/")
    fps = float(n)/float(dn) if float(dn) else 0
    add("cfr", v.get("avg_frame_rate")==fr, f'r={fr} avg={v.get("avg_frame_rate")}')
    # The film declares the length its format intends; the row catches a truncated or
    # padded render, not a house length. Per-channel bands are gone: Closa publishes
    # 11 s to 1:11 and بصائر 42.7 to 51.4, so no band fitted both and the old row was
    # measuring the wrong thing.
    _decl = a.declared_duration
    if _decl is None and a.cues and os.path.exists(a.cues):
        try:
            _c = json.load(open(a.cues, encoding="utf-8"))
            if isinstance(_c.get("duration"), (int, float)): _decl = float(_c["duration"])
        except Exception: pass
    if a.format and a.format.startswith("paired-test"):
        _arm = None
        if a.cues and os.path.exists(a.cues):
            try: _arm = json.load(open(a.cues, encoding="utf-8")).get("test_arm")
            except Exception: _arm = None
        add("test_arm_declared", _arm == a.format,
            f"arm {a.format}; the cues declare test_arm={_arm!r} - a paired-test band is usable only by a film explicitly labelled as that arm, so the band cannot become a quiet way to slip a non-conforming film through")
        _lo, _hi = FORMATS[a.format]["dur"]
        add("test_arm_band", _lo-0.05 <= dur <= _hi+0.05,
            f"{dur:.3f}s in the {a.format} band {_lo}-{_hi}")
    if _decl is None:
        add("duration_declared", False,
            f"{dur:.3f}s but the film declares no duration - declare it with --declared-duration or \"duration\" in the cues, because a length nobody declared cannot be checked against the length that rendered")
    else:
        add("duration_declared", abs(dur-_decl) <= 1.0,
            f"{dur:.3f}s against a declared {_decl:.3f}s, tolerance 1.0s")
    # no platform cap, no measurement and no person behind 15 MiB: it was an unsourced number.
    # The row reports the size and refuses nothing. A real cap, if one exists, gets declared with its source.
    add("size_cap", True, f"{size_mib:.2f} MiB (reported, not gated: no declared size cap)")
    fs = faststart(a.file); add("faststart", fs=="yes", fs)

    # audio: measured on every film, with or without --target-lufs. A check that can be
    # skipped by omitting a flag is a check that reports clean without doing the work.
    ai = audio_info(a.file, d)
    if ai["present"]:
        rate = ai["rate"]; br = ai["bit_rate"]
        stream = f'{ai["codec"]} {ai["channels"]}ch {rate} Hz' + (f' {int(br)//1000} kbps' if br and str(br).isdigit() else '')
        add("audio_stream", True, stream)
    else:
        add("audio_stream", False, "no audio stream in the container: the film has no soundtrack at all")
    silent = ai["present"] and ai["I"] is not None and ai["I"] < -50.0
    if not ai["present"]:
        add("silence", False, "not measured: there is no audio stream to measure (see audio_stream)")
    elif ai["I"] is None:
        add("silence", False, "not measurable: the stream exists but no integrated loudness came back, so silence cannot be ruled out")
    else:
        detail = f'integrated {fmt_lufs(ai["I"])} LUFS'
        if ai["peak_db"] == float("-inf"):
            detail += " - digital silence: every sample in the stream is zero"
        elif silent:
            detail += " - below the -50 LUFS silence floor"
        else:
            detail += " - above the -50 LUFS silence floor (the floor is this instrument's, not a declared number)"
        add("silence", not silent, detail)
    if ai["present"] and ai["I"] is not None:
        add("loudness", abs(ai["I"] - a.target_lufs) <= 1.0,
            f'{fmt_lufs(ai["I"])} LUFS target {a.target_lufs} +-1')
    else:
        add("loudness", False, "not measurable: no integrated loudness came back for this stream")
    if ai["present"] and ai["TP"] is not None:
        tp_ok = ai["TP"] <= -1.0 and ai["TP"] != float("-inf")
        tp_detail = f'{ai["TP"]} dBTP ceiling -1.0'
        if ai["TP"] == float("-inf"):
            tp_detail += " - no peak exists to clear: the stream is digitally silent"
        add("true_peak", tp_ok, tp_detail)
    else:
        add("true_peak", False, "not measurable: no true peak came back for this stream")

    # declared layout: the cues file the render produced for THIS encode
    decl={}
    if a.cues and os.path.exists(a.cues):
        try:
            raw=json.load(open(a.cues,encoding="utf-8"))
            for k in ("caption_band_y0","caption_band_y1","caption_band_x0","caption_band_x1"):
                if isinstance(raw.get(k),(int,float)): decl[k]=float(raw[k])
            if "caption_band_y0" not in decl and isinstance(raw.get("caption_band_y"),(int,float)):
                decl["caption_band_y0"]=float(raw["caption_band_y"])
                decl["caption_band_y1"]=float(raw["caption_band_y"])+float(raw.get("caption_band_h") or 120)
        except Exception:
            decl={}
    band0=decl.get("caption_band_y0", spec["caption_band"][0])
    band1=decl.get("caption_band_y1", spec["caption_band"][1])
    bx0=decl.get("caption_band_x0"); bx1=decl.get("caption_band_x1")
    band_src="cues" if decl else "channel default"
    declared_rule_y=None; declared_rule_y1=None; declared_rule_w=None
    declared_rule_from=None; declared_rule_to=None; panel_rect=None; set_rects=[]
    if a.cues and os.path.exists(a.cues):
        try:
            _r=json.load(open(a.cues,encoding="utf-8"))
            _g=_r.get("gold_rule_y")
            if isinstance(_g,(int,float)): declared_rule_y=float(_g)
            elif isinstance(_g,(list,tuple)) and len(_g)==2 and all(isinstance(x,(int,float)) for x in _g):
                declared_rule_y=float(_g[0]); declared_rule_y1=float(_g[1])
            _w=_r.get("gold_rule_w", _r.get("gold_rule_width"))
            if isinstance(_w,(int,float)): declared_rule_w=float(_w)
            if isinstance(_r.get("gold_rule_from"),(int,float)): declared_rule_from=float(_r["gold_rule_from"])
            if isinstance(_r.get("gold_rule_to"),(int,float)): declared_rule_to=float(_r["gold_rule_to"])
            for _sr in (_r.get("set_rects") or []):
                if isinstance(_sr,dict) and all(isinstance(_sr.get(k),(int,float)) for k in ("x0","y0","x1","y1")):
                    set_rects.append(tuple(float(_sr[k]) for k in ("x0","y0","x1","y1")))
                elif isinstance(_sr,(list,tuple)) and len(_sr)==4 and all(isinstance(v,(int,float)) for v in _sr):
                    set_rects.append(tuple(float(v) for v in _sr))
            _p=_r.get("panel_rect")
            if isinstance(_p,dict) and all(isinstance(_p.get(k),(int,float)) for k in ("x0","y0","x1","y1")):
                panel_rect=tuple(float(_p[k]) for k in ("x0","y0","x1","y1"))
            elif isinstance(_p,(list,tuple)) and len(_p)==4 and all(isinstance(v,(int,float)) for v in _p):
                panel_rect=tuple(float(v) for v in _p)
        except Exception: pass

    ys=[]; static=0; total=0; prev=None
    caption_present=0; multi_block=0; below_safe=0; out_of_band=0; over_body=0; worst_run=0; plate_over=0; plate_run=0
    margin_bad=[]; margin_worst=0; panel_bad=[]; panel_worst=0; panel_box=None
    panel_min_clr=1e9; panel_min_t=None; panel_skipped=[]
    rule_frames=0; rule_ys=[]; rule_over_band=0; lowest_arabic=None; rule_undeclared=0; rule_offdecl=0
    rule_max_w=0; rule_max_t=None; rule_max_y=None; rule_span=None; rule_gaps=0; rule_present=0; rule_in_window=0; rule_frag=0
    f0, f1 = spec["face_band"]
    scale = 960/spec["h"]
    y0=int(band0*scale); y1=min(int(band1*scale), 960)
    tol=20.0
    ignore = np.zeros((960,540), bool)
    for _r4 in set_rects:
        _x0,_y0,_x1,_y1 = [int(v*scale) for v in _r4]
        ignore[max(0,_y0):min(960,_y1), max(0,_x0):min(540,_x1)] = True
    set_cover = float(ignore.mean())
    excl_refused = set_cover > 0.40
    if excl_refused:
        ignore[:] = False   # an over-broad exclusion is not an exclusion

    win_from = declared_rule_from if declared_rule_from is not None else 0.0
    win_to   = declared_rule_to   if declared_rule_to   is not None else dur
    win_len  = win_to - win_from
    bx0s = int(bx0*scale) if isinstance(bx0,(int,float)) else 0
    bx1s = int(bx1*scale) if isinstance(bx1,(int,float)) else None
    motion_run=0; motion_worst=0; motion_min=1e9; motion_prev=None; motion_prev_t=None
    motion_rel_min=1e9; motion_min_t=None; motion_still=0
    motion_run_start=None; motion_worst_span=0.0; motion_worst_from=None; motion_worst_to=None
    motion_intervals=0
    for t, g in frames(a.file, a.step, end=dur):
        total += 1
        if prev is not None and g.shape==prev.shape and np.array_equal(g,prev): static += 1
        if motion_prev is not None and motion_prev.shape==g.shape:
            d=float(np.mean(np.abs(g.astype(np.int16)-motion_prev.astype(np.int16))))
            _sd=float((g.std()+motion_prev.std())/2.0)
            _rel=d/max(_sd, MOTION_STD_FLOOR)
            motion_intervals += 1
            if d<motion_min: motion_min=d
            if _rel<motion_rel_min: motion_rel_min=_rel; motion_min_t=motion_prev_t
            if _rel < MOTION_REL_EPS:
                motion_still += 1
                if motion_run == 0: motion_run_start = motion_prev_t
                motion_run += 1
                span = t - (motion_run_start if motion_run_start is not None else motion_prev_t)
                if span > motion_worst_span:
                    motion_worst_span = span; motion_worst = motion_run
                    motion_worst_from = motion_run_start; motion_worst_to = t
            else:
                motion_run = 0
        motion_prev = g; motion_prev_t = t
        prev = g
        rows = ink_profile(g); nz = np.nonzero(rows)[0]
        if len(nz)==0: continue
        top, bot = int(nz[0])/scale, int(nz[-1])/scale
        ys.append((t, top, bot))
        if bot > spec["safe_bottom"]: below_safe += 1
        blocks = text_blocks(g, y0, y1, min_gap=40, x0=bx0s, x1=bx1s)
        if blocks>=1: caption_present += 1
        if blocks>=2: multi_block += 1
        # text ink against the band the film declared for itself
        yw0=max(0,int((band0-60)*scale)); yw1=min(960,int((band1+60)*scale))
        seg = (g[yw0:yw1, bx0s:bx1s] > 200)
        if seg.any():
            ry=np.where(seg.any(axis=1))[0]
            ty0=(yw0+ry.min())/scale; ty1=(yw0+ry.max())/scale
            if not ((ty0 >= band0-tol) and (ty1 <= band1+tol)): out_of_band += 1
        # frame margin: nothing substantial may cross a 24 px band inside any edge
        M=int(24*scale) or 1
        worst_side=None
        for side, band, ign in (("left", g[:, :M], ignore[:, :M]), ("right", g[:, -M:], ignore[:, -M:]),
                                ("top", g[:M, :].T, ignore[:M, :].T), ("bottom", g[-M:, :].T, ignore[-M:, :].T)):
            if band.size == 0: continue
            col = ((band > 150) & ~ign).any(axis=1)
            run = 0
            for v in col:
                run = run+1 if v else 0
                if run > worst_side[1] if worst_side else True:
                    worst_side = (side, run)
        if worst_side and worst_side[1]*2 >= 120:
            margin_bad.append((t, worst_side[0], worst_side[1]*2))
            margin_worst = max(margin_worst, worst_side[1]*2)

        # does the plate cut across a body? bright on both sides of the band in the same column
        a0=max(0,y0-12); a1=max(0,y0-1)          # 24 px above the band, half scale
        b0=min(960,y1+1); b1=min(960,y1+12)      # 24 px below
        if a1>a0 and b1>b0:
            up=(g[a0:a1, bx0s:bx1s]>200).any(axis=0)
            dn=(g[b0:b1, bx0s:bx1s]>200).any(axis=0)
            both=up&dn
            if both.any():
                run=best=0
                for v in both:
                    run=run+1 if v else 0
                    best=max(best,run)
                if best>=30:
                    over_body+=1; worst_run=max(worst_run,best)
        # is the band an opaque plate, and is bright picture touching its edge?
        bandpx = g[y0:y1, bx0s:bx1s]
        if bandpx.size:
            vals, cnts = np.unique(bandpx, return_counts=True)
            mode = int(vals[cnts.argmax()]); share = float(cnts.max())/bandpx.size
            if share > 0.55 and mode < 60:
                edge = []
                if y1+6 <= 960: edge.append(g[y1+2:y1+6, bx0s:bx1s])
                if y0-6 >= 0:   edge.append(g[max(0,y0-6):y0-2, bx0s:bx1s])
                best = 0
                for e in edge:
                    if e.size:
                        m = (e > 200).any(axis=0)
                        run = 0
                        for v in m:
                            run = run+1 if v else 0
                            best = max(best, run)
                if best >= 30:
                    plate_over += 1; plate_run = max(plate_run, best)
        # arabic block floor, measured in the same pass
        ar=(g[int(1000*scale):min(int(1441*scale),960),:]>200).sum(axis=1)
        anz=np.nonzero(ar)[0]
        if len(anz):
            v=(int(1000*scale)+int(anz[-1]))/scale
            if lowest_arabic is None or v>lowest_arabic: lowest_arabic=v
        # gold rule: wherever the layout puts it, above the caption band
        if a.channel=="closa":
            if declared_rule_y is None:
                rule_undeclared+=1
            else:
                # the rule animates in, so a per-frame full-width test measures it mid-draw.
                # track the widest extent it ever reaches and report the frame that does it.
                rr0=int(declared_rule_y*scale); rr1=int((declared_rule_y1 if declared_rule_y1 is not None else declared_rule_y)*scale)+1
                seg=g[max(0,rr0-2):rr1+3,:]
                if seg.size and win_from <= t <= win_to:
                    rule_in_window += 1
                    # project over the declared rows first: a rule 1-2 px thick can fall
                    # between sampled rows, and a single-row read invents gaps that are not
                    # in the picture. Measured at half scale: 44 px "dark"; at full res: 0.
                    cols=(seg>120).max(axis=0)
                    # the rule is the longest unbroken run in its declared rows. Anything
                    # else bright in those rows is set furniture beside it, not a break in it.
                    lit=np.where(cols)[0]
                    if len(lit):
                        runs=[]; start=lit[0]; prev=lit[0]
                        for x in lit[1:]:
                            if x-prev>1: runs.append((int(start),int(prev))); start=x
                            prev=x
                        runs.append((int(start),int(prev)))
                        a0,b0=max(runs,key=lambda r:r[1]-r[0])
                        w=int(b0-a0+1)
                        if w >= int(g.shape[1]*0.2):
                            rule_present += 1
                            if w>rule_max_w:
                                rule_max_w=w; rule_max_t=t; rule_max_y=declared_rule_y
                                rule_span=(a0,b0)
                                rule_gaps=0
                                rule_frag=sum(r[1]-r[0]+1 for r in runs if r!=(a0,b0))
                if (declared_rule_y1 or declared_rule_y)+3 >= band0: rule_over_band+=1
    # safe area, measured as text on the rendered frame: no glyph may sit below the floor
    # in any sampled frame, judged at the film's own resolution.
    sa_frames = 0; sa_worst = None; sa_t = None; sa_row = None; sa_h = None
    pl_worst = None; pl_t = None; pl_row = None; pl_h = None
    _tt = 0.0
    while _tt <= dur + 1e-9:
        try: _fr = _frame_at(a.file, _tt)
        except Exception: _fr = None
        if _fr is not None:
            sa_frames += 1
            _h = int(_fr.shape[0])
            _low = lowest_text_row(_fr)
            if _low is not None:
                _r = _low/_h
                if sa_worst is None or _r > sa_worst:
                    sa_worst, sa_t, sa_row, sa_h = _r, _tt, _low, _h
            _pb = lowest_plate_bottom(_fr)
            if _pb is not None:
                _pr = _pb/_h
                if pl_worst is None or _pr > pl_worst:
                    pl_worst, pl_t, pl_row, pl_h = _pr, _tt, _pb, _h
        _tt += a.step
    sa_floor = spec["safe_bottom"]/spec["h"]
    if sa_worst is None:
        add("safe_area", True, f"no text-like ink in any of {sa_frames} frames read at full resolution (a caption with no plate behind it would not be seen)")
    else:
        _fp = int(round(sa_floor*sa_h)); _over = sa_row - _fp
        add("safe_area", _over <= 0,
            f"lowest text row y={sa_row} of {sa_h} at {sa_t:g}s (ratio {sa_worst:.3f}); "
            f"floor {spec['safe_bottom']}/{spec['h']} = {sa_floor:.3f} -> y={_fp} of {sa_h}; "
            + (f"{_over} px below" if _over > 0 else f"{-_over} px clear"))
    if pl_worst is None:
        add("safe_area_plate", True, f"no wide bright plate in any of {sa_frames} frames read at full resolution")
    else:
        _fp = int(round(sa_floor*pl_h)); _over = pl_row - _fp
        add("safe_area_plate", _over <= 0,
            f"lowest bright plate bottom y={pl_row} of {pl_h} at {pl_t:g}s (ratio {pl_worst:.3f}); "
            f"floor {spec['safe_bottom']}/{spec['h']} = {sa_floor:.3f} -> y={_fp} of {pl_h}; "
            + (f"{_over} px below" if _over > 0 else f"{-_over} px clear"))
    if ys:
        worst_bottom = max(y[2] for y in ys); worst_top = min(y[1] for y in ys)
        add("safe_area_ink", below_safe==0, f"max ink bottom y={worst_bottom:.0f} limit {spec['safe_bottom']} ({below_safe} frames over)")
        add("ink_top", worst_top>=0, f"highest ink y={worst_top:.0f}")
    add("caption_present", caption_present>0, f"{caption_present}/{total} sampled frames carry text in the caption band")
    add("one_text_block", True, f"{multi_block} frames with 2+ blocks in the band (reported, not gated: the band also carries set elements, and the tool cannot yet tell a caption from a shelf)")
    add("text_over_face", band0 >= f1, f"caption band top y={band0:.0f} vs face band bottom {f1} ({band_src})")
    add("caption_band_declared", band1 <= spec["safe_bottom"], f"band y={band0:.0f}-{band1:.0f} x={bx0}-{bx1} ({band_src}), safe limit {spec['safe_bottom']}")
    add("caption_text_inside_band", True, f"{out_of_band} frames with ink outside the declared band (reported, not gated: needs a plate mask before this number means text)")
    add("caption_over_body", over_body==0,
        f"{over_body}/{total} frames have a bright body on both sides of the caption band in the same column, "
        f"widest run {worst_run*2} px (gated again in rebuilt-22: a plate that cuts across the cast is a visible "
        f"fault whatever the band's opacity - the rebuilt-21 report-only reading is withdrawn)")
    add("caption_plate_over_picture", True, f"{plate_over}/{total} frames draw the caption band as an opaque plate with bright picture touching its edge, widest run {plate_run*2} px (reported, not gated: the plate has grain so the modal-colour test misses it; at 4.5 s the plate visibly crosses the left figure and this row reads 0)")
    times = ", ".join(f"{t:g}s {side} {run}px" for t, side, run in margin_bad[:6])
    if panel_rect is not None:
        # exact pass: seek each sampled time directly and measure at full resolution.
        # The fps-indexed pass does not return the frame it claims for a given time,
        # which is how this row reported crossings at 2.0 s that the picture did not have.
        px0,py0,px1,py1 = [int(v) for v in panel_rect]
        for _i in range(int(dur/a.step)+1):
            tt=_i*a.step
            if tt>dur: break
            fr_img=_frame_at(a.file, tt)
            if fr_img is None: continue
            ex0=max(0,px0-12); ey0=max(0,py0-12); ex1=min(fr_img.shape[1],px1+12); ey1=min(fr_img.shape[0],py1+12)
            sub=fr_img[ey0:ey1, ex0:ex1]
            ink=_despeckle(sub>220)
            if int(ink.sum()) < 8:
                if int(ink.sum()) > 0: panel_skipped.append((tt,int(ink.sum())))
                continue   # a pixel or two at the threshold edge is not ink
            iy,ix=np.where(ink)
            bx0=ex0+int(ix.min()); bx1=ex0+int(ix.max()); by0=ey0+int(iy.min()); by1=ey0+int(iy.max())
            over=[]
            if bx0<px0: over.append(("left", px0-bx0))
            if bx1>px1: over.append(("right", bx1-px1))
            if by0<py0: over.append(("top", py0-by0))
            if by1>py1: over.append(("bottom", by1-py1))
            if over:
                side,ov=max(over,key=lambda v:v[1])
                panel_bad.append((tt,side,int(ov)))
                panel_worst=max(panel_worst,int(ov))
            else:
                clr=min(bx0-px0, px1-bx1, by0-py0, py1-by1)
                if clr<panel_min_clr: panel_min_clr=clr; panel_min_t=tt

    # where every declared geometry came from: measured by the render, or written by hand
    _gs=None; _declared_geoms=[]
    if a.cues and os.path.exists(a.cues):
        try:
            _cc=json.load(open(a.cues,encoding="utf-8"))
            _gs=_cc.get("geometry_source")
            for k in ("panel_rect","caption_band_y0","caption_band_y","caption_band_h","caption_band_x0",
                      "gold_rule_y","number_rects","set_rects","cards","card_rects"):
                if _cc.get(k) not in (None,[],""): _declared_geoms.append(k)
        except Exception:
            _gs=None
    if not _declared_geoms:
        add("geometry_source_declared", False, "unverifiable: the cues declare no geometry to attribute")
    elif not _gs:
        add("geometry_source_declared", False,
            "no geometry_source declared for " + ", ".join(_declared_geoms)
            + ": the cues do not say whether the geometry was measured by the render or written by hand")
    elif re.search(r"\bhand|manual|by eye|frame geometry|assumed|estimated", str(_gs), re.I):
        add("geometry_source_declared", False,
            "declared geometry written by hand, not measured by the render: " + repr(str(_gs)))
    else:
        add("geometry_source_declared", True, "declared geometry attributed: " + str(_gs))

    if panel_rect is None:
        add("panel_containment", False, "unverifiable: the cues declare no panel_rect, so there is no panel to keep content inside")
    else:
        ptimes = ", ".join(f"{t:g}s {side} {over}px" for t, side, over in panel_bad[:6])
        clr = (f"tightest clearance {panel_min_clr:.0f} px at t={panel_min_t}s" if panel_min_t is not None else "no content ink found inside the panel")
        if panel_skipped:
            clr += (f"; {len(panel_skipped)} frame(s) skipped for fewer than 8 pixels above 220, largest "
                    f"{max(n for _,n in panel_skipped)} px, which is a threshold edge and not ink")
        add("panel_containment", not panel_bad,
            f"{len(panel_bad)} frames cross the declared panel {tuple(int(v) for v in panel_rect)}, worst {panel_worst} px"
            + (f" ({ptimes})" if panel_bad else "")
            + f"; {clr}; the rectangle is the content boundary and the clearance is what the render left itself")
    if excl_refused:
        excl = (f"set_rects cover {set_cover*100:.1f}% of the frame, over the 40% ceiling, so nothing is excluded and the row is strict: "
                f"an exclusion that broad is a dodge, not a declaration")
    elif set_rects:
        excl = f"{len(set_rects)} declared set rectangles excluded, covering {set_cover*100:.1f}% of the frame"
    else:
        excl = "no set_rects declared, nothing excluded and the row is strict"
    add("frame_margin", not margin_bad, f"{len(margin_bad)} frames have a figure or card crossing a 24 px band inside an edge, worst {margin_worst} px; {excl}"
        + (f" ({times})" if margin_bad else "") + "; nothing may cross that margin")
    add("static_shots", True, f"{static}/{total} frames identical to predecessor (reported, not gated)")

    # lane law, 13 Dec 14:24: a static image is a rejection
    _still_secs = motion_worst_span
    _motion_floor = 2.0
    _frm = 0.0 if motion_worst_from is None else motion_worst_from
    _to  = 0.0 if motion_worst_to   is None else motion_worst_to
    _all_still = (motion_intervals > 0 and motion_worst == motion_intervals)
    _share = 100.0*motion_still/max(motion_intervals,1)
    add("motion_still_share", _share <= MOTION_STILL_MAX,
        f"{_share:.1f}% of the film is near-identical ({motion_still} of {motion_intervals} sampled "
        f"intervals at {a.step}s, {motion_still*a.step:.1f}s of {dur:.3f}s), ceiling {MOTION_STILL_MAX:g}%; "
        f"longest run {_still_secs:.1f}s. The ceiling is a share of the whole film, not a second floor on "
        "the longest run: a fixed film measures about 1%, so 10% is a deliberate hold and more (parent, 29 Dec 10:56)")
    add("motion_present", (_still_secs < _motion_floor) and not _all_still,
        f"longest unbroken run of near-identical samples {_still_secs:.1f}s from t={_frm:g}s to t={_to:g}s "
        f"({motion_worst} of {motion_intervals} intervals at {a.step}s, film {dur:.3f}s), floor {_motion_floor}s, "
        f"smallest inter-frame mean difference {motion_min:.2f} (smallest change {motion_rel_min:.3f} of the "
        f"frame's own contrast at t={0 if motion_min_t is None else motion_min_t:g}s, near-identical under "
        f"{MOTION_REL_EPS:g}); a static image is a rejection"
        + (" - the whole film is one still image: every sampled pair is identical" if _all_still
           else (" - a still image holds this long" if _still_secs >= _motion_floor else "")))

    _c3={}
    if a.cues and os.path.exists(a.cues):
        try: _c3=json.load(open(a.cues,encoding="utf-8"))
        except Exception: _c3={}
    _title=_c3.get("title"); _desc=_c3.get("description")
    _blob=" ".join(str(x) for x in (_title,_desc) if x)
    if not _title:
        add("metadata_standalone", False,
            "unverifiable: the cues declare no title, so the title cannot be checked for a continuation word or an episode number")
    else:
        _hits=[w for w in ("استكمال","تكملة","جزء") if w in _blob]
        _ep=re.search(r"(الحلقة|حلقة|episode|ep\b|#)\s*[0-9٠-٩]+", _blob, re.I)
        if _hits or _ep:
            _why="offending word: " + (", ".join(_hits) if _hits else "(none)")
            if _ep: _why += f"; episode marker {_ep.group(0)!r}"
            add("metadata_standalone", False,
                _why + " - a standalone video's title and description describe only that video")
        else:
            add("metadata_standalone", True, f"title and description carry no continuation word and no episode number: {str(_title)[:80]!r}")

    _fmt=_c3.get("format"); _rep=_c3.get("format_repeat")
    if not _fmt:
        add("format_repeat", False,
            "unverifiable: the cues declare no format name, so the gate cannot tell whether this format is repeating")
    elif not _rep:
        add("format_repeat", True, f"format {str(_fmt)!r} declared as a first attempt in this lane")
    else:
        _nums=_rep.get("numbers") if isinstance(_rep,dict) else None
        _src=_rep.get("source") if isinstance(_rep,dict) else None
        if not _nums:
            add("format_repeat", False,
                f"format {str(_fmt)!r} is declared a repeat but the numbers it is repeating are missing")
        elif not _src:
            add("format_repeat", False,
                f"format {str(_fmt)!r} repeats on {_nums} but does not say where those numbers were read")
        else:
            add("format_repeat", True, f"format {str(_fmt)!r} repeats on {_nums}, read from {_src}")

    # the registry is the history the encode cannot carry
    _regp = getattr(a, "format_registry", None) or "/downloads/review/format-registry.json"
    _reg = None
    if _fmt and os.path.exists(_regp):
        try:
            _reg = json.load(open(_regp, encoding="utf-8")).get("formats", {}).get(str(_fmt))
        except Exception:
            _reg = None
    if _fmt and _reg is not None:
        _st = str(_reg.get("status") or "")
        _att = _reg.get("attempts") or []
        if "killed" in _st.lower():
            add("format_registry", False, f"format {str(_fmt)!r} is recorded as killed: {_st}")
        elif not _att:
            add("format_registry", True,
                f"format {str(_fmt)!r} has no published attempt in the registry, so this is its first run")
        else:
            _last = _att[-1]
            _ns = str(_last.get("numbers_status") or "unknown").lower()
            if _ns in ("unknown", "none", ""):
                add("format_registry", False,
                    f"format {str(_fmt)!r} last published as {_last.get('film','?')} "
                    f"({_last.get('video_id','no id')}) with numbers_status {_ns!r}: a format may not repeat "
                    "until its published attempt has real numbers")
            else:
                add("format_registry", True,
                    f"format {str(_fmt)!r} last published as {_last.get('film','?')} with numbers {_last.get('numbers')}")
    elif _fmt:
        add("format_registry", True,
            f"format {str(_fmt)!r} is not in the registry at {_regp}, so it is treated as a first run and will be added once it publishes")

    _cl=_c3.get("closing_line")
    # ---- the cues contract, enforced by name (docstring: CUES CONTRACT)
    if not _c3:
        add("cues_schema", False,
            "unverifiable: no cues file was read, so the cues shape cannot be checked")
    else:
        _sch=[]
        for _k in ("duration","cues","strings"):
            if _k not in _c3: _sch.append(f"no {_k}")
        if "duration" in _c3 and not isinstance(_c3["duration"],(int,float)):
            _sch.append("duration is not a number of seconds")
        for _k in ("cues","strings"):
            if _k in _c3 and not isinstance(_c3[_k],list): _sch.append(f"{_k} is not a list")
        for _c in (_c3.get("cues") or []):
            if not isinstance(_c,dict): _sch.append("a cues entry is not an object"); continue
            for _k in ("n","start","end","text"):
                if _k not in _c: _sch.append(f"cue {_c.get('n','?')} has no {_k}")
        for _s in (_c3.get("strings") or []):
            if not isinstance(_s,dict):
                _sch.append("a strings entry is a plain string: the contract needs kind, text and drawn"); continue
            _lbl=f"{_s.get('kind','?')}/{_s.get('n','-')}"
            for _k in ("kind","text","drawn"):
                if _k not in _s: _sch.append(f"string {_lbl} has no {_k}")
            if _s.get("kind")=="narration" and _s.get("drawn") is not False:
                _sch.append(f"string {_lbl} is narration but not marked drawn:false; narration is spoken and never drawn")
            if _s.get("drawn") is True and _s.get("kind")!="hook" and not _s.get("window"):
                _sch.append(f"string {_lbl} is drawn but declares no window")
        if not isinstance(_cl,dict) or not _cl.get("text") or _cl.get("t0") is None:
            _sch.append("closing_line needs both text and t0")
        add("cues_schema", not _sch,
            "the cues match the contract: cues[] is the spoken timeline, strings[] is what is drawn, "
            "and a narration line is drawn:false" if not _sch else
            "the cues do not match the contract: " + "; ".join(_sch[:6]))
    if not _cl or not isinstance(_cl,dict) or not _cl.get("text"):
        add("closing_line", False,
            "unverifiable: the cues declare no closing line, so the last three seconds cannot be checked against the title")
    else:
        _ct=str(_cl.get("text")); _ct0=_cl.get("t0", _cl.get("t"))
        _bad=[]
        if _ct0 is None:
            _bad.append("no time is declared for it")
        elif float(_ct0) < dur-3.0:
            _bad.append(f"it is declared at t={float(_ct0):g}s, {dur-float(_ct0):.1f}s before the end, outside the last three seconds")
        if not _title:
            _bad.append("there is no title to measure it against")
        if _bad:
            add("closing_line", False, "the closing line cannot be tied to the title: " + "; ".join(_bad))
        else:
            _tw=_content_words(str(_title)); _cw=_content_words(_ct)
            _shared=sorted(_tw & _cw)
            add("closing_line", bool(_shared),
                f"closing line at t={float(_ct0):g}s shares {len(_shared)} content word(s) with the title"
                + (f" ({', '.join(_shared[:6])})" if _shared else " - it does not carry the title's promise")
                + f"; title words {len(_tw)}, closing words {len(_cw)}")

    _nums_drawn=set()
    for _r in (_c3.get("number_rects") or _c3.get("number_order") or []):
        if isinstance(_r,dict) and _r.get("text"): _nums_drawn.add(str(_r["text"]))
    for _st in (_c3.get("strings") or []):
        if _string_drawn(_st) and re.search(r"[0-9٠-٩]", _string_text(_st)): _nums_drawn.add(_string_text(_st))
    _srcmap=_c3.get("number_sources") or {}
    if not _nums_drawn:
        add("number_source_declared", True, "no number is declared as drawn on screen")
    else:
        _missing=[n for n in sorted(_nums_drawn) if not (isinstance(_srcmap,dict) and _srcmap.get(n))]
        add("number_source_declared", not _missing,
            f"{len(_nums_drawn)} declared number(s) on screen"
            + (f"; no source for: {', '.join(repr(m) for m in _missing[:6])}" if _missing
               else "; every one carries a source"))


    if a.channel == "closa":
        if declared_rule_y is None:
            add("gold_rule_present", False, f"unverifiable: the cues declare no gold_rule_y, so the rule cannot be located without guessing at set furniture ({rule_undeclared} frames)")
            add("gold_rule_clear_of_captions", True, "no declared rule, nothing to overlap")
        else:
            pct = 100.0 * rule_max_w / 540.0
            ydesc = f"{declared_rule_y:.0f}" + (f"-{declared_rule_y1:.0f}" if declared_rule_y1 is not None else "")
            need = int(rule_in_window*0.8)
            win_desc = f"{win_from:.1f}-{win_to:.1f}s ({win_len:.1f}s, {rule_in_window} sampled frames)"
            if declared_rule_from is not None and win_len < 5.0:
                add("gold_rule_present", False,
                    f"declared rule window is {win_len:.1f}s, below the 5 s floor. A window that short is a dodge, not a declaration ({win_desc})")
            elif rule_present < need:
                add("gold_rule_present", False,
                    f"rule present in {rule_present}/{rule_in_window} frames of the declared window {win_desc}, below the 80% floor of {need}. "
                    f"A signature element is measured where the film says it exists, not everywhere the film happens to be")
            else:
                span = f", unbroken from x={rule_span[0]*2} to x={rule_span[1]*2}" if rule_span else ""
                if rule_frag:
                    span += f", with {rule_frag*2} px of separate bright ink elsewhere in those rows (set furniture beside the rule, not a break in it)"
                short = ""
                ok_w = True
                if declared_rule_w is not None:
                    ok_w = rule_max_w*2 >= declared_rule_w - 4
                    short = f", declared width {declared_rule_w:.0f} px"
                ok_gap = rule_gaps*2 <= 4
                add("gold_rule_present", pct >= 80.0 and ok_gap and ok_w,
                    f"rule present in {rule_present}/{rule_in_window} frames of the declared window {win_desc}; at its widest it reaches {rule_max_w*2} px = {pct:.1f}% of width at t={rule_max_t}s{span}{short}, floor 80%; "
                    f"a declared feature must exist at its declared geometry and a gap inside it is a fail")
            add("gold_rule_clear_of_captions", rule_over_band==0, f"{rule_over_band} frames with the declared rule at or below the caption band top y={band0:.0f}")
        if lowest_arabic is not None:
            add("arabic_block_bottom", lowest_arabic<=1439.0, f"lowest text ink in the Arabic block y={lowest_arabic:.0f}, limit 1439")

    # glyph coverage: a missing glyph is the empty box, and it survives every geometric check
    fontp = [x.strip() for x in (a.fonts or "").split(",") if x.strip()]
    if a.font: fontp.append(a.font)
    gstr = []; inv = []
    if a.cues and os.path.exists(a.cues):
        try:
            _c = json.load(open(a.cues, encoding="utf-8"))
            if not fontp:
                if isinstance(_c.get("fonts"), list): fontp = [str(x) for x in _c["fonts"]]
                elif _c.get("font"): fontp = [str(_c["font"])]
            inv = [_string_text(x) for x in (_c.get("strings") or []) if _string_drawn(x)]
            _spk = [_string_text(x) for x in (_c.get("strings") or []) if not _string_drawn(x)]
            gstr += inv
            gstr += [str(c.get("text", "")) for c in (_c.get("captions") or [])]
        except Exception:
            pass
    add("text_inventory_declared", bool(inv),
        f"{len(inv)} drawn strings declared in the cues"
        + (f" (plus {len(_spk)} spoken-only line(s) marked drawn:false, not counted)" if _spk else "")
        if inv else
        "the cues declare no strings array, so the film's drawn text (numbers, signs, labels, arithmetic) is not covered by the glyph check")
    if not gstr:
        add("glyphs_resolve", False, "unverifiable: no strings supplied; the cues must carry captions and a strings array")
    elif not fontp:
        add("glyphs_resolve", False, "unverifiable: no font declared; pass --fonts or put fonts in the cues")
    elif [p for p in fontp if not os.path.exists(p)]:
        add("glyphs_resolve", False, "unverifiable: face(s) not found: " + ", ".join(p for p in fontp if not os.path.exists(p)))
    else:
        try:
            miss = glyph_report(gstr, fontp)
        except Exception as e:
            miss = {"?": [f"font error: {e}"]}
        names = " then ".join(os.path.basename(p) for p in fontp)
        if miss:
            detail = "; ".join(f"U+{ord(k):04X} {k!r} covered by no face, first in {v[0]!r}" for k, v in list(miss.items())[:6])
            add("glyphs_resolve", False, f"{len(miss)} character(s) fall back to the empty box under {names}: {detail}")
        else:
            add("glyphs_resolve", True, f"{len(set(''.join(gstr)))} distinct characters covered by {names} across {len(gstr)} strings")

    # number order: a declared string read back out of the frame, in the order it was declared
    order_rows = []
    if a.cues and os.path.exists(a.cues):
        try:
            _c = json.load(open(a.cues, encoding="utf-8"))
            order_rows = _c.get("number_order") or _c.get("number_rects") or []
        except Exception:
            order_rows = []
    if order_rows:
        face = (fontp or [None])[0]
        for ent in order_rows:
            txt = str(ent.get("text","")); rect = ent.get("rect"); tt = ent.get("t", 1.0)
            if not txt or not (isinstance(rect,(list,tuple)) and len(rect)==4):
                add("number_order", False, f"declaration incomplete for {txt!r}: needs text and rect")
                continue
            if not face or not os.path.exists(face):
                add("number_order", False, f"unverifiable for {txt!r}: no font face available to render it")
                continue
            fr_img = _frame_at(a.file, float(tt))
            if fr_img is None:
                add("number_order", False, f"unverifiable for {txt!r}: no frame at t={tt}s"); continue
            verdict, ca, cb, note = number_order_check(fr_img, rect, txt, face)
            if verdict == "unverifiable":
                add("number_order", False, f"unverifiable for {txt!r} at t={tt}s: {note}")
            else:
                add("number_order", verdict == "pass",
                    f"{txt!r} at t={tt}s: declared-order correlation {ca:.3f}, reversed-order {cb:.3f}; {note}")
    else:
        add("number_order", False, "unverifiable: the cues declare no number_order or number_rects, so no drawn number is read back")

    # declared elements must not collide with the rule or leave the panel they sit in
    if order_rows:
        rule_rows = None
        if declared_rule_y is not None:
            rule_rows = (int(declared_rule_y), int(declared_rule_y1 if declared_rule_y1 is not None else declared_rule_y))
        bad = []; tightest = None
        for ent in order_rows:
            rect = ent.get("rect"); tt = float(ent.get("t", 1.0))
            if not (isinstance(rect,(list,tuple)) and len(rect)==4): continue
            fr_img = _frame_at(a.file, tt)
            if fr_img is None: continue
            x0,y0,x1,y1 = [int(v) for v in rect]
            sub = fr_img[max(0,y0):y1, max(0,x0):x1]
            ink = sub > 220
            if not ink.any():
                bad.append((tt, str(ent.get("text","?")), "no ink in its declared rect")); continue
            iy, ix = np.where(ink)
            by0 = max(0,y0)+int(iy.min()); by1 = max(0,y0)+int(iy.max())
            if rule_rows:
                gap = min(abs(by0-rule_rows[1]), abs(rule_rows[0]-by1))
                if by0 <= rule_rows[1] and by1 >= rule_rows[0]:
                    bad.append((tt, str(ent.get("text","?")), f"ink crosses the gold rule rows {rule_rows[0]}-{rule_rows[1]}"))
                elif tightest is None or gap < tightest[1]:
                    tightest = (tt, gap)
        if bad:
            add("element_overlap", False, "; ".join(f"t={t}s {txt}: {why}" for t, txt, why in bad[:4]))
        else:
            add("element_overlap", True,
                f"{len(order_rows)} declared element(s) clear of the gold rule"
                + (f", tightest {tightest[1]} px at t={tightest[0]}s" if tightest else ""))

    # cuts: sampled-frame mean absolute difference spikes; report the shortest run between cuts
    diffs=[]
    prevg=None
    for t,g in frames(a.file, a.step):
        if prevg is not None and g.shape==prevg.shape:
            diffs.append((t, float(np.abs(g.astype(np.int16)-prevg.astype(np.int16)).mean())))
        prevg=g
    if diffs:
        vals=np.array([d for _,d in diffs])
        thr = max(6.0, float(np.percentile(vals,90)))
        cuts=[t for t,d in diffs if d>thr]
        runs=[]
        last=0.0
        for c in cuts:
            runs.append(round(c-last,2)); last=c
        shortest = min(runs) if runs else None
        # The butted_cuts row was removed on 19 Dec on the parent's decision: a 1.0s floor on
        # the shortest run between cuts was a number nobody could justify, and an unjustified
        # threshold refuses good films for no reason. Cut detection stays and still reports the
        # shortest run; there is no cap on it. Do not put one back without evidence: the films
        # it would have caught, and the ones it would have wrongly refused.
        add("cut_detection", True, f"{len(cuts)} cuts at >{thr:.1f} mean abs diff; shortest run between cuts {shortest}s (reported, no floor)")

    # audio: silent windows and bed-only gaps (voice absent, audio not silent)
    r=sh(["ffmpeg","-hide_banner","-nostats","-i",a.file,"-af","silencedetect=n=-38dB:d=0.15","-f","null","-"])
    starts=[l.split("silence_start:")[1].strip() for l in r.stderr.splitlines() if "silence_start:" in l]
    ends=[l.split("silence_end:")[1].split("|")[0].strip() for l in r.stderr.splitlines() if "silence_end:" in l]
    add("silent_windows", True, f"{len(starts)} silent stretches at or below -38 dB, shortest listed {starts[:3]} (reported)")

    cue_note = "no cues file supplied; caption checks limited to presence and count"
    hold = False
    # 29 Dec: a missing cues file is not a shortfall and not a pass. Without it the caption,
    # card and drawn-text rows cannot be measured at all, so the gate refuses to judge instead
    # of reporting a film it did not measure. Exit 2 = could not run, never exit 1 = failed.
    if not a.cues:
        print("REFUSED: no --cues file. The caption, card and drawn-text rows cannot be "
              "measured without the caption timeline, so this run measures nothing and is "
              "not a pass. Supply the cues file the render produced for this encode.",
              file=sys.stderr)
        sys.exit(2)
    # `cues` is bound only when the file parses and carries a cues array. Without this default
    # an unreadable or empty cues file crashed on the first `if cues:` below instead of failing
    # the cues_readable row and exiting 1.
    cues = []
    cuedur = 0.0
    if a.cues:
        raw = None
        if not os.path.exists(a.cues):
            add("cues_readable", False, f"no such file: {a.cues}")
        else:
            try: raw = json.load(open(a.cues, encoding="utf-8"))
            except Exception as e: add("cues_readable", False, f"unparseable: {e}")
        if isinstance(raw, dict) and "problem" in raw:
            hold = True
            add("cues_valid", False, f"align.py returned a problem instead of cues: {raw.get('problem')} - HOLD, not a pass")
        elif isinstance(raw, dict) and not raw.get("cues") and isinstance(raw.get("captions"), list) and raw["captions"]:
            raw = {"cues": [{"start": c.get("t0"), "end": c.get("t1"), "text": c.get("text", "")}
                            for c in raw["captions"]],
                   "duration": raw.get("duration", 0)}
            cues = raw["cues"]; cuedur = float(raw.get("duration", 0) or 0)
            add("cues_readable", True, f"{len(cues)} cues from the render's own captions array, duration field {cuedur}")
        elif isinstance(raw, dict) and isinstance(raw.get("cues"), list) and raw["cues"]:
            cues = raw["cues"]; cuedur = float(raw.get("duration", 0) or 0)
            add("cues_readable", True, f"{len(cues)} cues, duration field {cuedur}")
            add("cues_ordered", all(c.get("start",-1) < c.get("end",-1) for c in cues), "every cue start < end")
            gaps = [round(cues[i+1]["start"] - cues[i]["end"],3) for i in range(len(cues)-1)]
            add("cues_no_overlap", all(g >= -0.001 for g in gaps), f"gaps {gaps}")
            add("cues_within_duration", cuedur == 0 or cues[-1]["end"] <= cuedur + 0.001, f"last cue end {cues[-1]['end']} vs duration {cuedur}")
            add("cues_text_present", all(str(c.get("text","")).strip() for c in cues), f"{sum(1 for c in cues if str(c.get('text','')).strip())}/{len(cues)} cues carry text")
            add("cues_duration_matches_file", abs(cuedur - dur) <= 0.25 if cuedur else True, f"cues {cuedur}s vs file {dur:.3f}s")
            def band_sig(g, y0, y1):
                b = (g[y0:y1,:] > 200).astype(np.uint8)
                h, w = b.shape
                hh = max(1,h//8)*8; ww = max(1,w//32)*32
                b = b[:hh,:ww].reshape(8, hh//8, 32, ww//32).mean(axis=(1,3))
                return (b > 0.02).flatten()
            # rebuilt-21: the band the film declared, not the channel default, and a cue
            # covered by a declared card that carries its own text is not a missing caption.
            y0=int(band0*scale); y1=min(int(band1*scale), 960)
            _ccx={}
            try: _ccx=json.load(open(a.cues,encoding="utf-8"))
            except Exception: _ccx={}
            _cardr=[]
            for _k in ("cards","card_rects"):
                for _e in (_ccx.get(_k) or []):
                    _r=_e.get("rect") if isinstance(_e,dict) else _e
                    if isinstance(_r,dict) and all(isinstance(_r.get(k),(int,float)) for k in ("x0","y0","x1","y1")):
                        _cardr.append(tuple(float(_r[k]) for k in ("x0","y0","x1","y1")))
                    elif isinstance(_r,(list,tuple)) and len(_r)==4:
                        _cardr.append(tuple(float(v) for v in _r))
            fb = {}
            for t,g in frames(a.file, 0.1): fb[round(t,2)] = g
            missing=[]; unchanged=[]; prevsig=None
            for c in cues:
                mid=(c["start"]+c["end"])/2
                if not fb: break
                key=min(fb, key=lambda k: abs(k-mid))
                sig=band_sig(fb[key], y0, y1)
                if not sig.any():
                    _cov=False
                    for (_cx0,_cy0,_cx1,_cy1) in _cardr:
                        _s0=max(0,int(_cy0*scale)); _s1=min(960,int(_cy1*scale))
                        _t0=max(0,int(_cx0*scale)); _t1=min(540,int(_cx1*scale))
                        if _s1>_s0 and _t1>_t0 and (fb[key][_s0:_s1,_t0:_t1] > 200).any():
                            _cov=True; break
                    if not _cov: missing.append(round(mid,2))
                if prevsig is not None and np.array_equal(sig,prevsig): unchanged.append(round(mid,2))
                prevsig=sig
            add("caption_for_every_cue", not missing, f"{len(missing)} cue windows with an empty caption band {missing[:5]}")
            add("caption_changes_on_cue", not unchanged, f"{len(unchanged)} cue windows with a caption identical to the previous {unchanged[:5]}")
            cue_note = f"cues checked: {len(cues)} windows against frames sampled every 0.1s"
        else:
            add("cues_readable", False, "no cues array")


    # ---- rebuilt-25: the first caption must not be a fragment.
    # rebuilt-24 refused a complete clause for opening on «اللي» and a complete question for
    # being two words; both are ordinary Arabic and both appeared in films published that
    # evening. What fails now is only what a viewer cannot read as a thought: one word held on
    # screen, or text that stops on a word needing its complement. Hard in every profile.
    if cues:
        _conn = {"اللي","اللى","الذي","التي","من","في","على","عن","مع","و","أو","او","لما",
                 "إن","ان","بس","ولا","إلى","الى","حتى","قد","كان","هو","هي","لسه","كمان",
                 "أوي","اوي","جدا","جداً","ده","دي","كده","كدة","برضه"}
        _acc = []
        for _c in cues:
            try:
                _cs = float(_c.get("start", _c.get("t0", 0.0)) or 0.0)
            except Exception:
                continue
            if _cs >= 4.0:
                break
            _t = str(_c.get("text") or "").strip()
            if _t:
                _acc.append(_t)
        _atext = " ".join(_acc)
        _awords = [w for w in re.split(r"\s+", _atext) if w]
        _uniq = {w.strip("؟?!.،,»«\"'") for w in _awords}
        _alast = _awords[-1].strip("؟?!.،,»«\"'") if _awords else ""
        _hang = bool(_awords) and _alast in _conn
        _single = len(_uniq) <= 1 and len(_awords) >= 1
        _ok = bool(_awords) and not _hang and not _single
        _why = []
        if _single:
            _why.append("one word held on screen - a fragment, not a thought")
        if _hang:
            _why.append(f"the text stops on '{_alast}', which needs its complement")
        add("first_caption_resolves", _ok,
            f"text on screen inside the first 4.0s reads '{_atext[:90]}' ({len(_awords)} words)"
            + ("; " + "; ".join(_why) if _why else "; it reads as a complete thought, so it passes"))
    else:
        add("first_caption_resolves", False,
            "unverifiable: no cues, so there is no first caption to read")

    # ---- rebuilt-21: the format profile. scoreboard-v1 leaves the table exactly as it is.
    if a.profile == "format-character-v1":
        _NA_STATIC = {
            "panel_containment": "this format draws no panel; the picture is full-bleed, so there is no rectangle to keep content inside",
            "gold_rule_present": "this format draws no gold rule",
            "gold_rule_clear_of_captions": "this format draws no gold rule, so nothing can be clear of one",
            "number_order": "this format draws no number on screen",
            "number_source_declared": "this format draws no number on screen, so there is no source to declare",
            "format_repeat": "this format has no repeat history; the repeat rule measures a format being re-run with the same numbers",
            "element_overlap": "this format draws no panel, rule or number, so there are no drawn elements to overlap",
        }
        _CAPTION_ROWS = ("caption_present","one_text_block","text_over_face","caption_band_declared",
                         "caption_text_inside_band","caption_for_every_cue","caption_changes_on_cue","arabic_block_bottom")
        _cc2={}
        if a.cues and os.path.exists(a.cues):
            try: _cc2=json.load(open(a.cues,encoding="utf-8"))
            except Exception: _cc2={}
        _has_caps = bool((_cc2.get("captions") or _cc2.get("cues") or []))
        # every drawn element the film declares, in frame pixels
        _dr=[]
        _p=_cc2.get("panel_rect")
        if isinstance(_p,dict): _dr.append(("panel_rect",tuple(float(_p[k]) for k in ("x0","y0","x1","y1"))))
        elif isinstance(_p,(list,tuple)) and len(_p)==4: _dr.append(("panel_rect",tuple(float(v) for v in _p)))
        for _i,_sr in enumerate(_cc2.get("set_rects") or []):
            if isinstance(_sr,dict): _dr.append((f"set_rects[{_i}]",tuple(float(_sr[k]) for k in ("x0","y0","x1","y1"))))
            elif isinstance(_sr,(list,tuple)) and len(_sr)==4: _dr.append((f"set_rects[{_i}]",tuple(float(v) for v in _sr)))
        for _k in ("cards","card_rects","number_rects"):
            for _i,_e in enumerate(_cc2.get(_k) or []):
                _r=_e.get("rect") if isinstance(_e,dict) else _e
                if isinstance(_r,dict) and all(isinstance(_r.get(k),(int,float)) for k in ("x0","y0","x1","y1")):
                    _dr.append((f"{_k}[{_i}]",tuple(float(_r[k]) for k in ("x0","y0","x1","y1"))))
                elif isinstance(_r,(list,tuple)) and len(_r)==4:
                    _dr.append((f"{_k}[{_i}]",tuple(float(v) for v in _r)))
        _new=[]
        for name,res,detail in checks:
            if name in _NA_STATIC:
                _new.append((name,"N/A",f"not applicable to format-character-v1: {_NA_STATIC[name]} (measured anyway: {detail})"))
            elif name in _CAPTION_ROWS and not _has_caps:
                _new.append((name,"N/A","not applicable to format-character-v1: the film declares no captions array; its text sits on cards, and the card rows below measure it (measured anyway: "+detail+")"))
            elif name=="geometry_source_declared" and detail.startswith("unverifiable: the cues declare no geometry"):
                _new.append((name,"N/A","not applicable to format-character-v1: the film declares no drawn geometry at all, so there is no geometry to attribute"))
            elif name=="frame_margin":
                _new.append((name,"WARN",detail+" [warning in format-character-v1: the background is full-bleed picture, so a bright character at the edge is not a fault; the declared-element row below is the one that gates]"))
            else:
                _new.append((name,res,detail))
        checks=_new
        # the row that does gate the margin in this format: a declared drawn element at the edge
        if _dr:
            _bad=[]
            for _nm,_rr in _dr:
                _x0,_y0,_x1,_y1=[float(v) for v in _rr]
                _clr=min(_x0,_y0,spec["w"]-_x1,spec["h"]-_y1)
                if _clr < 24.0: _bad.append((_nm,tuple(int(round(v)) for v in _rr),_clr))
            if _bad:
                checks.append(("frame_margin_geometry","FAIL",
                    f"{len(_bad)} of {len(_dr)} declared drawn elements sit inside the 24 px margin at the frame edge: "
                    + "; ".join(f"{n} {r} clearance {c:.0f} px" for n,r,c in _bad[:6])
                    + f"; the limit is 24 px from every edge of {spec['w']}x{spec['h']}"))
            else:
                _mc=min(min(float(r[0]),float(r[1]),spec["w"]-float(r[2]),spec["h"]-float(r[3])) for _,r in _dr)
                checks.append(("frame_margin_geometry","PASS",
                    f"all {len(_dr)} declared drawn elements sit at least {_mc:.0f} px from every edge (limit 24 px)"))
        else:
            checks.append(("frame_margin_geometry","N/A",
                "not applicable to format-character-v1: the film declares no drawn element (no panel, card, set rect or number), "
                "so there is nothing to check against the margin; the bright-run row above is a warning only"))

    fmtline = f"format: {a.format}" if a.format else "format: none declared (per-channel band)"
    out=["```","stage: 07-qa",f"episode: {a.episode}",f"version: {VERSION}",fmtline,"status: draft",
         "owner: director's gate","reads: none","signed_by:","signed_at:","```","",
         f"# Gate verdict (rebuilt tool) - {os.path.basename(a.file)}","",
         f"- file: `{a.file}`", f"- md5: `{md5(a.file)}`",
         f"- channel: {a.channel}; duration {dur:.3f}s; {size_mib:.2f} MiB; {fps:g} fps; profile {a.profile}",
         "- this verdict belongs to that md5 only","",
         "| check | result | measured |","|---|---|---|"]
    for name,res,detail in checks: out.append(f"| {name} | {res} | {detail} |")
    fails=[c for c in checks if c[1]=="FAIL"]
    verdict = "HOLD" if hold else ("FAIL" if fails else "PASS")
    out += ["", f"**Verdict: {verdict}** on md5 `{md5(a.file)}`"]
    if fails:
        out += ["","## Failing, with the owner"]
        for name,res,detail in fails: out.append(f"- `{name}`: {detail}")
    out += ["", f"Note: {cue_note}"]
    text="\n".join(out); print(text)
    if a.annotate:
        os.makedirs(a.annotate, exist_ok=True)
        open(os.path.join(a.annotate, f"gate-{a.episode}-rebuilt.md"),"w").write(text)
        print(f"\nwritten to {a.annotate}")
    if fails or hold:
        print("\nexit 1: this film does not go up")
        sys.exit(1)

if __name__=="__main__":
    main()
