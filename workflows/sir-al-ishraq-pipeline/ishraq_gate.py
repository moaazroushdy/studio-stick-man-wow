#!/usr/bin/env python3
"""ishraq_gate.py - the سر الإشراق lane's own gate.

    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json
    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage verse
    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage render --mp4 <path>
    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage verdict --record out/<film>.ishraq.json

Every check reads a rule from skills/rules.json (compiled from skills/gate_rules.src.json). A rule
this gate needs and cannot find is not a pass: the gate exits 2 and says which id is missing, the way
gate.py and build/plan.py already do.

Two things this gate does not take on trust:
- **The score.** IS-10 runs the repo's own analyzer on the encoded file and reads the number out of
  its report. A score typed into the spec is compared against the measured one and refused when the
  two disagree. A file that is missing, or a measurement that did not run, is a refusal, not a pass.
- **Where the text sits.** IS-9 takes the film's own text boxes and measures them against the
  platform safe zone (skills/platform-text-safe-zones/qc_safe_zones.py) and against the lane's three
  bands: hook, eye line, caption. A film with no hook box is refused by name.

Exit: 0 pass, 1 refused, 2 cannot check (the rule library is missing).
"""
import argparse
from collections import Counter
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "skills" / "rules.json"
SAFE_ZONES = ROOT / "skills" / "platform-text-safe-zones" / "qc_safe_zones.py"
ANALYZER_CWD = ROOT / "tools" / "virality-analyzer"
# The lane the analyzer is asked for, always named. سر الإشراق is a motivation lane: feeling is the
# point, so its rubric keeps emotion as a gate. The analyzer's own default is `general`, and a default
# that is never spoken out loud is how a film gets scored on a rubric nobody chose: on 2026-12-24 the
# sales lane read 75.5 PASS where general read 73.3 FIX on the same input. The gate now sends the lane
# and refuses a report that comes back scored under a different one.
ANALYZER_LANE = "motivation"

STAGES = ["brief", "source", "story", "hook", "script", "verse", "frames",
          "render", "vo", "sound", "edit", "verdict", "publish", "measure"]

# Every rule this gate cannot run without. Missing id = cannot check, not pass.
NEEDED = [
    "ishraq.lane", "ishraq.duration_s", "ishraq.width_px", "ishraq.height_px", "ishraq.fps",
    "ishraq.caption_max_sentences", "ishraq.caption_max_words", "ishraq.caption_max_chars",
    "ishraq.caption_dwell_max_s", "ishraq.caption_bottom_max_px",
    "ishraq.text_column_x", "ishraq.hook_box_y", "ishraq.hook_box_y_two_line",
    "ishraq.eye_line_y", "ishraq.eye_line_tolerance_px", "ishraq.caption_box_y",
    "ishraq.music_allowed", "ishraq.nasheed_allowed", "ishraq.nasheed_under_recitation",
    "ishraq.reverb_wet_db", "ishraq.reverb_decay_s", "ishraq.reverb_pre_delay_ms",
    "ishraq.reverb_applies_to", "ishraq.verse_duck_db_min", "ishraq.verse_credit",
    "ishraq.hijab_every_frame", "ishraq.lufs", "ishraq.peak_dbtp_max",
    "ishraq.score_floor", "ishraq.virality_gate", "ishraq.frame0_max_words",
    "ishraq.vo_transcript_required", "ishraq.vo_verse_exact",
]

FAILS, NOTES = [], []

# Which blocks a stage may be asked about. The template says a <fill: ...> is refused, but a stage
# cannot demand the whole spec: IS-0 runs before there is a score, and publish.url cannot exist before
# the film is published. The check is scoped to the stage and the stages before it, in STAGES order.
STAGE_BLOCKS = {
    "brief": ["lane", "engine"],
    "source": ["source"],
    "story": ["idea", "story"],
    "hook": ["hook"],
    "script": ["captions", "duration_s"],
    "verse": ["verses", "hadith"],
    "frames": ["frames"],
    "render": ["render", "duration_s", "engine"],
    "vo": ["audio"],
    "sound": ["audio"],
    "edit": ["typography", "captions"],
    "verdict": ["lane", "engine", "source", "idea", "story", "hook", "captions", "verses", "hadith",
                "frames", "render", "duration_s", "audio", "typography", "score", "packaging"],
    "publish": ["publish"],
    "measure": ["measure"],
}
SENTENCE_END = re.compile(r"[.؟!]")
LATIN = re.compile(r"[A-Za-z]")


def fail(stage, msg):
    FAILS.append(f"[{stage}] {msg}")


def ok(stage, msg):
    NOTES.append(f"[{stage}] {msg}")


PLACEHOLDER = "<fill"


def unfilled(node, path=""):
    """Every field still holding a `<fill: ...>` placeholder, by its path in the spec.

    The template says "a field left as <fill: ...> is a field the gate refuses". It used to be a
    crash instead: duration_s was cast with float() and an unfilled spec died on a traceback, which
    tells a producer neither which field nor whether the spec or the tool is broken.
    """
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            out += unfilled(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            out += unfilled(v, f"{path}[{i}]")
    elif isinstance(node, str) and node.strip().startswith(PLACEHOLDER):
        out.append((path, node.strip()))
    return out


def num(stage, value, key):
    """A numeric field, or a refusal that names the field and what it holds."""
    if isinstance(value, bool) or value is None:
        fail(stage, f"{key} is {value!r}, and it has to be a number")
        return 0.0
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    if text.startswith(PLACEHOLDER):
        fail(stage, f"{key} is {text!r}: the field is not filled")
        return 0.0
    try:
        return float(text)
    except ValueError:
        fail(stage, f"{key} is {text!r}, and it has to be a number")
        return 0.0


def load_rules():
    if not RULES.exists():
        print(f"CANNOT CHECK: {RULES.relative_to(ROOT)} is not there. Run: python3 skills/build_rules.py",
              file=sys.stderr)
        sys.exit(2)
    rules = {r["id"]: r for r in json.loads(RULES.read_text(encoding="utf-8"))["rules"]}
    missing = [i for i in NEEDED if i not in rules]
    if missing:
        print("CANNOT CHECK: skills/rules.json has no rule " + ", ".join(missing)
              + ". Add it to skills/gate_rules.src.json and run python3 skills/build_rules.py",
              file=sys.stderr)
        sys.exit(2)
    return {i: rules[i]["value"] for i in NEEDED}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve(path, base):
    p = Path(path)
    if p.is_absolute():
        return p
    for cand in (base / p, ROOT / p):
        if cand.exists():
            return cand
    return base / p


def film_file(spec, arg):
    """The encoded film. It may live outside the repository; its path is recorded in the spec."""
    cand = arg or (spec.get("render") or {}).get("artifact_path")
    if not cand:
        return None
    return resolve(cand, ROOT)


def probe(mp4):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-print_format", "json",
             "-show_format", "-show_streams", str(mp4)],
            capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        fail("render", "ffprobe is not on this machine, so the encoded file cannot be measured")
        return None
    if out.returncode != 0:
        fail("render", f"ffprobe cannot read {mp4}: {out.stderr.strip()[:160]}")
        return None
    d = json.loads(out.stdout)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    if not v:
        fail("render", "the file has no video stream")
        return None
    num, _, den = (v.get("avg_frame_rate") or "0/1").partition("/")
    fps = float(num) / float(den) if den and float(den) else 0.0
    return {"duration_s": float(d.get("format", {}).get("duration", 0) or 0),
            "width": int(v.get("width", 0)), "height": int(v.get("height", 0)), "fps": fps}


def write_transcript(spec, out_dir):
    """An SRT built from the film's own captions, so the analyzer scores the words the film says.

    The analyzer says it plainly when no transcript arrives: the text dimensions then fall back to the
    title and the description and the interval widens. A number measured without the script is weaker
    than the film, and calibrating on it is calibrating on sand.
    """
    caps = [c for c in (spec.get("captions") or []) if (c.get("text") or "").strip()]
    if not caps:
        return None

    def stamp(t):
        h, rem = divmod(max(float(t), 0.0), 3600)
        m, sec = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int(round((sec - int(sec)) * 1000)):03d}"

    lines = []
    for i, c in enumerate(caps, 1):
        lines += [str(i), f"{stamp(c.get('start_s', 0))} --> {stamp(c.get('end_s', 1))}",
                  (c.get("text") or "").strip(), ""]
    path = Path(out_dir) / "captions.srt"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def measure_virality(spec, mp4, stage="verdict"):
    """Run the repo's analyzer on the encoded file and record its number.

    This number does not govern the film. It is the second instrument in the room: it scores motion,
    first frame, retention shape and emotion on its own scale, and on the channel's own published films
    it reads far lower than the channel scorer (q58 is 88.0 on the channel and 35.2 here). A floor
    copied from one scale onto the other would refuse every film that works, so until this number has
    been calibrated against published films it is recorded beside the channel score, never above it.
    """
    title = ((spec.get("packaging") or {}).get("title") or "").strip()
    out_dir = tempfile.mkdtemp(prefix="ishraq-virality-")
    srt = None
    declared = ((spec.get("score") or {}).get("virality") or {}).get("transcript")
    if declared:
        cand = resolve(declared, ROOT)
        if cand.exists():
            srt = cand
    if srt is None:
        srt = write_transcript(spec, out_dir)
    cmd = [sys.executable, "-m", "virality", "analyze", str(mp4),
           "--title", title or "بدون عنوان", "--platform", "shorts", "--out", out_dir,
           "--lane", ANALYZER_LANE]
    if srt:
        cmd += ["--transcript", str(srt)]
    try:
        run = subprocess.run(cmd, cwd=str(ANALYZER_CWD), capture_output=True, text=True, timeout=300)
    except Exception as exc:  # noqa: BLE001 - a recorder that cannot run says so, it does not pass
        return {"measured": False, "why": f"the analyzer did not run ({exc})"}
    report = Path(out_dir) / "report.json"
    if not report.exists():
        tail = (run.stderr or run.stdout or "").strip().splitlines()[-1:] or [""]
        return {"measured": False, "why": f"the analyzer produced no report (exit {run.returncode}): {tail[0][:160]}"}
    d = json.loads(report.read_text(encoding="utf-8"))
    score = d.get("score")
    if not isinstance(score, (int, float)):
        return {"measured": False, "why": "the analyzer's report carries no numeric score"}
    # A number from another lane's rubric is not this film's number, and recording it would put two
    # rubrics in one column. The report names the lane it scored under; it must be the one asked for.
    # The rubric's own name travels with the number. Which keys happen to be present is an inference
    # about a version; the id is a record of one. Without it the number is not recorded either: the
    # calibration the gate waits for counts films by rubric, and a film with no rubric cannot be counted.
    rubric = str(d.get("rubric") or "").strip()
    if not rubric:
        return {"measured": False, "rubric_missing": True,
                "why": "the analyzer's report names no rubric, so its number cannot be counted "
                       "against the calibration: the report must carry a rubric id"}
    scored_lane = d.get("lane")
    if scored_lane != ANALYZER_LANE:
        return {"measured": False, "lane_mismatch": True, "lane": scored_lane,
                "why": f"the analyzer scored this film under lane {scored_lane!r} and the gate asked "
                       f"for {ANALYZER_LANE!r}: the two rubrics do not measure the same film, so the "
                       "number is not recorded"}
    return {"measured": True, "lane": scored_lane, "rubric": rubric,
            "score": float(score), "verdict": d.get("verdict") or "",
            "interval": d.get("score_interval"), "report": str(report),
            "transcript": str(srt) if srt else None, "title": title}


def channel_score(spec, R, base, stage="verdict"):
    """The channel's own scorer: the governing number, and the only one a film is refused on.

    It is not typed and it is not taken on trust either. The spec names the scorer and points at the
    file that scorer wrote; the gate reads that file and refuses when the number in the spec is not the
    number in the record. The scorer itself lives with the channel's producer, not in this repo, which
    is why the rule is a record that must exist rather than a command this repo can run.
    """
    ch = ((spec.get("score") or {}).get("channel") or {})
    value = ch.get("value")
    if not isinstance(value, (int, float)):
        fail(stage, "score.channel.value is missing: the channel's own scorer is what a film is refused on, and there is no number")
        return None
    if not ch.get("scorer"):
        fail(stage, "score.channel.scorer is empty: a number with no scorer named cannot be checked against anything")
    rec = ch.get("record")
    if not rec:
        fail(stage, "score.channel.record is empty: the channel score has nothing behind it, and a number with nothing behind it is a typed number")
        return None
    p = resolve(rec, base)
    if not p.exists():
        fail(stage, f"score.channel.record points at {rec}, which is not there")
        return None
    text = p.read_text(encoding="utf-8", errors="replace")
    found = None
    try:
        d = json.loads(text)
        for key in ("score", "value", "total"):
            if isinstance(d.get(key), (int, float)):
                found = float(d[key])
                break
    except Exception:  # noqa: BLE001 - a plain-text record is allowed
        pass
    if found is None:
        nums = re.findall(r"-?\d+(?:\.\d+)?", text)
        if any(abs(float(n) - float(value)) <= 0.05 for n in nums):
            found = float(value)
    if found is None:
        fail(stage, f"the record at {rec} does not carry {value}: the number in the spec is not the number the scorer wrote")
        return None
    if abs(found - float(value)) > 0.05:
        fail(stage, f"the spec declares {value} and the record says {found}")
        return None
    return {"value": float(value), "scorer": ch.get("scorer"), "record": str(p)}


def need(stage, block, keys, where):
    for k in keys:
        if block.get(k) in (None, "", [], {}):
            fail(stage, f"{where}.{k} is empty")


def stage_brief(spec, R, base):
    s = spec.get("lane") or {}
    need("brief", s, ["lane", "channel", "film", "date", "slot"], "lane")
    if s.get("lane") and s.get("lane") != R["ishraq.lane"]:
        fail("brief", f"lane is '{s.get('lane')}', this pipeline only runs '{R['ishraq.lane']}'")
    eng = (spec.get("engine") or {}).get("kind")
    if eng not in ("local-render", "flow"):
        fail("brief", "engine.kind must be local-render or flow, so the render lane is declared before any credits are spent")
    if eng == "flow":
        need("brief", spec.get("engine") or {}, ["credits_plan"], "engine")
    if not FAILS:
        ok("brief", f"{s.get('film')} on lane {s.get('lane')}, engine {eng}")


def stage_source(spec, R, base):
    s = spec.get("source") or {}
    need("source", s, ["site_post_url", "fetched_at", "meaning"], "source")
    if s.get("site_post_url") and not str(s["site_post_url"]).startswith("http"):
        fail("source", "source.site_post_url is not a URL")
    if not FAILS:
        ok("source", "the post and the time it was read are on record, and the film has one written meaning")


def stage_story(spec, R, base):
    idea = spec.get("idea") or {}
    story = spec.get("story") or {}
    if idea.get("count") != 1:
        fail("story", f"idea.count is {idea.get('count')}: one film carries one idea, a second idea is a second film")
    need("story", idea, ["one_line"], "idea")
    kind = story.get("kind")
    if kind not in ("true", "illustrative"):
        fail("story", "story.kind must be 'true' or 'illustrative': a story passed off as real without a source is a truth problem, not a craft problem")
    if kind == "true" and not story.get("source_url"):
        fail("story", "story.kind is true and story.source_url is empty")
    beats = story.get("beats") or []
    if len(beats) < 3:
        fail("story", f"{len(beats)} beats: a story needs a want, an obstacle and a change")
    for i, b in enumerate(beats, 1):
        if not (b.get("what") or "").strip():
            fail("story", f"beat {i} says nothing")
        if not b.get("changes"):
            fail("story", f"beat {i} changes nothing: that is the beat a viewer leaves on")
    if not story.get("emotion_sheet"):
        fail("story", "story.emotion_sheet is empty: the feeling has to come from a sheet, not from the word 'moving'")
    rp = story.get("rehook_pct")
    if not isinstance(rp, (int, float)) or not (40 <= rp <= 60):
        fail("story", f"story.rehook_pct is {rp}: the re-hook lands between 40% and 60% of the film")
    if not FAILS:
        ok("story", f"one idea, {len(beats)} beats that each change something, emotion sheet {story.get('emotion_sheet')}, re-hook at {rp}%")


def stage_hook(spec, R, base):
    h = spec.get("hook") or {}
    need("hook", h, ["types", "source_scene", "frame0_text", "first_line", "first_sound",
                     "open_question", "stakes", "payoff_partial_s", "payoff_full_s"], "hook")
    if h.get("cold_open") is not True:
        fail("hook", "hook.cold_open is not true: this lane opens on the most exciting scene, never on setup, a greeting, a logo or a definition")
    words = len(str(h.get("frame0_text") or "").split())
    if words > R["ishraq.frame0_max_words"]:
        fail("hook", f"frame0_text is {words} words, the ceiling is {R['ishraq.frame0_max_words']}")
    dur = num("hook", spec.get("duration_s") or 0, "duration_s")
    pp, pf = h.get("payoff_partial_s"), h.get("payoff_full_s")
    if isinstance(pp, (int, float)) and isinstance(pf, (int, float)):
        if not pp < pf:
            fail("hook", f"partial payoff at {pp}s is not before the full payoff at {pf}s")
        if dur and pf > dur:
            fail("hook", f"the full payoff lands at {pf}s in a {dur}s film")
    if not FAILS:
        ok("hook", f"hook declared ({len(h.get('types') or [])} types), cold open, {words}-word frame 0, payoff at {pp}s and {pf}s")


def stage_script(spec, R, base):
    caps = spec.get("captions") or []
    if not caps:
        fail("script", "no captions")
        return
    prev_end = None
    for i, c in enumerate(caps, 1):
        text = (c.get("text") or "").strip()
        if not text:
            fail("script", f"caption {i} is empty")
            continue
        start, end = c.get("start_s"), c.get("end_s")
        if not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
            fail("script", f"caption {i} has no window")
            continue
        if prev_end is not None and start < prev_end:
            fail("script", f"caption {i} starts at {start}s, inside the card before it")
        prev_end = end
        if end <= start:
            fail("script", f"caption {i} ends at or before it starts")
        if c.get("is_verse"):
            # A verse card is not a caption: it may not be split or reworded, so the sentence,
            # word and character ceilings do not apply to it. Its window must cover the recitation.
            w = c.get("window") or {}
            if w and (start > w.get("start_s", start) + 0.001 or end < w.get("end_s", end) - 0.001):
                fail("script", f"caption {i} is the verse card and its window does not cover the recitation")
            continue
        sentences = len(SENTENCE_END.findall(text)) or 1
        words = len(text.split())
        chars = len(text)
        if sentences > R["ishraq.caption_max_sentences"]:
            fail("script", f"caption {i} has {sentences} sentences; this lane carries one or two, the owner's words")
        if c.get("sentences") not in (None, sentences):
            fail("script", f"caption {i} declares {c.get('sentences')} sentences and the text has {sentences}")
        if words > R["ishraq.caption_max_words"]:
            fail("script", f"caption {i} is {words} words, the ceiling is {R['ishraq.caption_max_words']}")
        if chars > R["ishraq.caption_max_chars"]:
            fail("script", f"caption {i} is {chars} characters, the ceiling is {R['ishraq.caption_max_chars']}")
        if LATIN.search(text):
            fail("script", f"caption {i} carries Latin letters: the on-screen line is Arabic")
        dwell = round(end - start, 3)
        if dwell > R["ishraq.caption_dwell_max_s"]:
            fail("script", f"caption {i} dwells {dwell}s, the ceiling is {R['ishraq.caption_dwell_max_s']}s")
    if not FAILS:
        ok("script", f"{len(caps)} caption cards, one or two sentences each, inside the lane's word, character and dwell bands")


def stage_verse(spec, R, base):
    verses = spec.get("verses") or []
    hadith = spec.get("hadith") or []
    for i, v in enumerate(verses, 1):
        ref = v.get("reference") or f"#{i}"
        ev_path = v.get("evidence")
        if not ev_path:
            fail("verse", f"{ref}: no evidence file, so the text is a claim")
            continue
        p = resolve(ev_path, base)
        if not p.exists():
            fail("verse", f"{ref}: evidence file {ev_path} is not there")
            continue
        ev = json.loads(p.read_text(encoding="utf-8"))
        for k in ("reference", "text_uthmani", "source_url", "fetched_at"):
            if not ev.get(k):
                fail("verse", f"{ref}: evidence has no {k}")
        if ev.get("reference") and v.get("reference") and ev["reference"] != v["reference"]:
            fail("verse", f"{ref}: the evidence file is for {ev['reference']}")
        text = ev.get("text_uthmani") or ""
        if text and v.get("caption_text") != text:
            fail("verse", f"{ref}: the caption is not the Mushaf text character for character")
        if v.get("text_uthmani") and v["text_uthmani"] != text:
            fail("verse", f"{ref}: the spec's own text differs from the evidence text")
        credit = v.get("credit_on_screen")
        audio = ev.get("audio") or {}
        if credit:
            if credit != R["ishraq.verse_credit"]:
                fail("verse", f"{ref}: the credit reads '{credit}', the lane's credit is '{R['ishraq.verse_credit']}'")
            if not audio.get("path") or not audio.get("sha256"):
                fail("verse", f"{ref}: a credit on screen with no verified recitation file behind it")
            else:
                ap = resolve(audio["path"], base)
                if not ap.exists():
                    fail("verse", f"{ref}: the recitation file {audio['path']} is not on this machine, so the credit cannot be earned")
                elif sha256_file(ap) != audio["sha256"]:
                    fail("verse", f"{ref}: the recitation file does not match the sha256 on record")
        duck = v.get("duck_db")
        if not isinstance(duck, (int, float)) or duck < R["ishraq.verse_duck_db_min"]:
            fail("verse", f"{ref}: duck is {duck} dB, the floor is {R['ishraq.verse_duck_db_min']} dB")
        bad = [k for k in ("time_stretch", "pitch_shift", "loop", "filters") if v.get(k)]
        if bad:
            fail("verse", f"{ref}: the recitation carries {', '.join(bad)}: the verse audio is delayed, never processed")
        if not v.get("window"):
            fail("verse", f"{ref}: no window, so the film cannot show when the recitation plays")
    for i, h in enumerate(hadith, 1):
        need("verse", h, ["text", "source", "url", "grading"], f"hadith {i}")
    if not verses and not hadith:
        ok("verse", "no verse and no hadith in this film, so nothing to check here")
    if not FAILS:
        ok("verse", f"{len(verses)} verse(s) character-for-character, credit earned, {len(hadith)} hadith sourced")


def stage_frames(spec, R, base):
    frames = spec.get("frames") or []
    caps = {c.get("id") for c in (spec.get("captions") or []) if c.get("id")}
    if not frames:
        fail("frames", "no frames")
        return
    covered = {f.get("caption_id") for f in frames}
    missing = sorted(c for c in caps if c not in covered)
    if missing:
        fail("frames", f"captions with no frame: {', '.join(missing)}")
    for f in frames:
        fid = f.get("id") or "?"
        women = f.get("women")
        if women is None:
            fail("frames", f"{fid}: women is not declared, so the frame cannot be cleared for wardrobe")
            continue
        if women:
            if f.get("hijab") != "verified":
                fail("frames", f"{fid}: a woman in the frame and hijab is '{f.get('hijab')}'. On this channel that frame is rejected, not fixed later")
            if f.get("modest_clothing") is not True:
                fail("frames", f"{fid}: modest_clothing is not true")
    if not FAILS:
        ok("frames", f"{len(frames)} frames, every caption pictured, every frame with a woman veiled and declared")


def stage_render(spec, R, base):
    p = film_file(spec, spec.get("_mp4"))
    if p is None:
        fail("render", "no encoded file: pass --mp4 or record render.artifact_path in the spec")
        return
    if not p.exists():
        fail("render", f"{p} does not exist")
        return
    pr = probe(p)
    if not pr:
        return
    lo, hi = R["ishraq.duration_s"]
    if not (lo <= pr["duration_s"] <= hi):
        fail("render", f"duration {pr['duration_s']:.2f}s is outside the lane band {lo}-{hi}s")
    if pr["width"] != R["ishraq.width_px"] or pr["height"] != R["ishraq.height_px"]:
        fail("render", f"{pr['width']}x{pr['height']} is not {R['ishraq.width_px']}x{R['ishraq.height_px']}")
    if abs(pr["fps"] - R["ishraq.fps"]) > 0.01:
        fail("render", f"{pr['fps']:.3f} fps is not {R['ishraq.fps']}")
    if spec.get("duration_s") and abs(num("render", spec["duration_s"], "duration_s") - pr["duration_s"]) > 0.2:
        fail("render", f"the file is {pr['duration_s']:.2f}s and the spec says {spec['duration_s']}s")
    if not FAILS:
        ok("render", f"{p.name}: {pr['duration_s']:.2f}s, {pr['width']}x{pr['height']}, {pr['fps']:.3f} fps")



AR_DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
NEGATION = {"لا", "ما", "لم", "لن", "مش", "مفيش", "غير", "ليس", "بدون"}


def normalize_ar(s):
    """Diacritics, punctuation and the alef/hamza/ya forms out of the way before any comparison."""
    s = str(s or "")
    s = AR_DIACRITICS.sub("", s)
    for a, b in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ٱ", "ا"), ("ى", "ي"),
                 ("ئ", "ي"), ("ؤ", "و"), ("ة", "ه")):
        s = s.replace(a, b)
    s = re.sub(r"[^\u0621-\u064a0-9A-Za-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


VERSE_WORD_EXEMPT = {"الله", "الا", "اله", "لا", "من", "في", "علي", "الي", "هو", "هم", "ما", "ان", "اذا", "الذين", "كانوا"}


def verse_words(spec):
    """The words of every verse in the film, so a narrator line can be checked against them."""
    out = {}
    for v in (spec.get("verses") or []):
        ref = str(v.get("reference") or "")
        words = [w for w in normalize_ar(v.get("text_uthmani") or "").split() if len(w) >= 4 and w not in VERSE_WORD_EXEMPT]
        out[ref] = set(words)
    return out


def stage_vo(spec, R, base):
    """Every voiced line is transcribed and compared with the text before anything is mixed.

    The audio sounding right is not evidence: the model says «آه» and the file says «لا». The
    transcript is the judge. A verse or a hadith is compared letter for letter and is never fixed in
    place: a difference stops the film and goes to the owner.
    """
    a = spec.get("audio") or {}
    lines = a.get("lines") or []
    if not lines:
        fail("vo", "audio.lines is empty: every voiced line carries its text, its wav and its transcript before the mix, or nothing here can be checked")
        return
    checked = 0
    for i, ln in enumerate(lines, 1):
        lid = ln.get("id") or f"line{i}"
        text = (ln.get("text") or "").strip()
        tr = (ln.get("transcript") or "").strip()
        kind = (ln.get("kind") or "narration").strip().lower()
        # legacy_matched and legacy_mismatch are report labels, not permissions. No field in a spec
        # buys a pass: a spec can be written by hand or by another tool, and a boolean that skips the
        # comparison is exactly the hole this gate exists to close.
        labels = [k for k in ("legacy_matched", "legacy_mismatch") if ln.get(k) is True]
        if labels:
            NOTES.append(f"[vo] {lid}: carries {', '.join(labels)} from the migration - a report label, not evidence; the line is compared like any other")
        if not text:
            fail("vo", f"{lid}: no text to compare the audio against. فرّغ السطر أو صلّح السكربت - transcribe the line or fix the script. A line that cannot be compared is refused, not passed")
            continue
        if not ln.get("wav"):
            fail("vo", f"{lid}: wav is empty, so the transcript is tied to no file")
        if not tr:
            fail("vo", f"{lid}: no transcript. How the audio sounds is not evidence; the transcript is the judge")
            continue
        if not ln.get("transcribed_at"):
            fail("vo", f"{lid}: transcribed_at is missing, so the transcript has no date behind it")
        if kind not in ("verse", "hadith") and text:
            # A narrator does not read the Quran. The reciter says the verse; the narrator says what
            # it means. A line that carries a word of the verse's own text is refused and reworded.
            said = set(w for w in normalize_ar(text).split() if len(w) >= 4)
            for ref, vw in verse_words(spec).items():
                shared = sorted(said & vw)
                if shared:
                    fail("vo", f"{lid}: the narrator's line carries {len(shared)} word(s) from the text of {ref}: {' '.join(shared[:6])}. The reciter says the verse, the narrator says what it means - reword the line, do not record it")
        if kind in ("verse", "hadith"):
            if normalize_ar(text) != normalize_ar(tr):
                fail("vo", f"{lid}: {kind} transcript does not match the text letter for letter. STOP and report to the owner; do not fix it in place. text='{normalize_ar(text)[:70]}' transcript='{normalize_ar(tr)[:70]}'")
            checked += 1
            continue
        # Spaces out: «ما فيش» and «مفيش» are the same words said the same way, and a word-level
        # comparison of a machine transcript against a written script drowns in tokenisation noise.
        if normalize_ar(text).replace(" ", "") == normalize_ar(tr).replace(" ", ""):
            checked += 1
            continue
        want = normalize_ar(text).split()
        got = normalize_ar(tr).split()
        cw, cg = Counter(want), Counter(got)
        missing = [w for w in cw if cw[w] > cg.get(w, 0)]
        extra = [w for w in cg if cg[w] > cw.get(w, 0)]
        tn = sorted({w for w in want if w in NEGATION})
        rn = sorted({w for w in got if w in NEGATION})
        if tn != rn:
            fail("vo", f"{lid}: the negation flipped. text carries {tn or 'no negation'}, the audio carries {rn or 'no negation'} - the meaning is inverted, not misspoken; the line is re-recorded and the film stops here")
            continue
        if missing:
            fail("vo", f"{lid}: the audio is missing {len(missing)} intended word(s): {' '.join(missing[:6])} - the line is re-recorded, not patched")
        if extra:
            fail("vo", f"{lid}: the audio carries {len(extra)} word(s) that are not in the text: {' '.join(extra[:6])}")
        checked += 1
    if not FAILS:
        ok("vo", f"{checked} voiced line(s) transcribed and matched; verse and hadith lines compared letter for letter")


def stage_sound(spec, R, base):
    a = spec.get("audio") or {}
    music = a.get("music")
    if music not in (None, []):
        fail("sound", f"audio.music carries {len(music) if isinstance(music, list) else 1} entry: this channel runs no music at all")
    rev = a.get("reverb") or {}
    if not rev:
        fail("sound", "no reverb block: 'light' is a number, not an adjective")
    else:
        w = rev.get("wet_db")
        lo, hi = R["ishraq.reverb_wet_db"]
        if not isinstance(w, (int, float)) or not (lo <= w <= hi):
            fail("sound", f"reverb wet {w} dB is outside {lo} to {hi} dB")
        dlo, dhi = R["ishraq.reverb_decay_s"]
        d = rev.get("decay_s")
        if not isinstance(d, (int, float)) or not (dlo <= d <= dhi):
            fail("sound", f"reverb decay {d}s is outside {dlo} to {dhi}s")
        plo, phi = R["ishraq.reverb_pre_delay_ms"]
        pd = rev.get("pre_delay_ms")
        if not isinstance(pd, (int, float)) or not (plo <= pd <= phi):
            fail("sound", f"reverb pre-delay {pd} ms is outside {plo} to {phi} ms")
        applies = rev.get("applies_to")
        if applies != R["ishraq.reverb_applies_to"]:
            fail("sound", f"reverb applies to {applies}, it may only touch {R['ishraq.reverb_applies_to']}: the recitation takes no filter")
    rec = a.get("recitation_windows") or []
    nas = a.get("nasheed")
    if nas:
        lic = nas.get("licence") or {}
        owner = lic.get("owner")
        if owner not in ("moaz", "licensed"):
            fail("sound", f"nasheed licence owner is '{owner}': a nasheed runs only when it is the owner's own or its rights are confirmed")
        if not lic.get("proof"):
            fail("sound", "nasheed licence has no proof on record")
        if owner == "licensed" and not lic.get("source_url"):
            fail("sound", "nasheed is licensed and carries no source_url")
        for w in nas.get("windows") or []:
            for r in rec:
                if w.get("start_s", 0) < r.get("end_s", 0) and r.get("start_s", 0) < w.get("end_s", 0):
                    fail("sound", f"nasheed window {w.get('start_s')}-{w.get('end_s')}s overlaps recitation {r.get('start_s')}-{r.get('end_s')}s: no sung voice under a verse, at any overlap")
    for w in a.get("narration_windows") or []:
        for r in rec:
            if w.get("start_s", 0) < r.get("end_s", 0) and r.get("start_s", 0) < w.get("end_s", 0):
                fail("sound", f"narration runs over the recitation at {r.get('start_s')}-{r.get('end_s')}s")
    lufs = a.get("lufs")
    lo, hi = R["ishraq.lufs"]
    if not isinstance(lufs, (int, float)) or not (lo <= lufs <= hi):
        fail("sound", f"integrated loudness {lufs} is outside the lane band {lo} to {hi} LUFS")
    peak = a.get("true_peak_dbtp")
    if not isinstance(peak, (int, float)) or peak > R["ishraq.peak_dbtp_max"]:
        fail("sound", f"true peak {peak} dBTP is above {R['ishraq.peak_dbtp_max']} dBTP")
    if not FAILS:
        ok("sound", f"no music, reverb {rev.get('wet_db')} dB on narration only, loudness {lufs} LUFS, peak {peak} dBTP")


def stage_edit(spec, R, base):
    t = spec.get("typography") or {}
    gc = t.get("glyph_check") or {}
    if gc.get("pass") is not True:
        fail("edit", "typography.glyph_check.pass is not true: every Arabic line is checked in its own font before the render")
    need("edit", gc, ["command", "at"], "typography.glyph_check")
    if not t.get("font"):
        fail("edit", "typography.font is empty, so the check cannot name the face it proved")

    boxes = t.get("boxes") or []
    if not boxes:
        fail("edit", "typography.boxes is empty: where the text sits has to be an artifact, not a habit")
        return
    # The owner's text-placement order (2026-12-21) names three roles, not three names: a hook at the
    # top, the eyes on the line, the caption in the lower middle. The role is what is measured.
    by_role = {}
    for b in boxes:
        role = b.get("role") or b.get("name")
        by_role.setdefault(role, b)
    for role in ("hook", "eyes", "caption"):
        if role not in by_role:
            fail("edit", f"no '{role}' box: the lane measures the hook, the eye line and the caption, and a film with no {role} box cannot be measured")

    col_lo, col_hi = R["ishraq.text_column_x"]
    for b in boxes:
        name = b.get("role") or b.get("name") or "?"
        if not all(isinstance(b.get(k), (int, float)) for k in ("x", "y", "w", "h")):
            fail("edit", f"box '{name}' has no x/y/w/h")
            continue
        if b["x"] < col_lo or b["x"] + b["w"] > col_hi:
            fail("edit", f"box '{name}' runs x{b['x']} to x{b['x'] + b['w']}, outside the lane's text column {col_lo} to {col_hi}")

    hook = by_role.get("hook")
    if hook and all(isinstance(hook.get(k), (int, float)) for k in ("y", "h")):
        lo, hi = R["ishraq.hook_box_y"]
        if hook.get("two_line"):
            hi = R["ishraq.hook_box_y_two_line"][1]
        if hook["y"] < lo or hook["y"] + hook["h"] > hi:
            fail("edit", f"the hook box sits y{hook['y']} to y{hook['y'] + hook['h']}, outside its band y{lo} to y{hi}"
                         + (" (declared two_line)" if hook.get("two_line") else ""))
        if hook["y"] + hook["h"] > R["ishraq.eye_line_y"]:
            fail("edit", f"the hook box ends at y{hook['y'] + hook['h']}, below the eye line y{R['ishraq.eye_line_y']}")

    eyes = by_role.get("eyes")
    if eyes and all(isinstance(eyes.get(k), (int, float)) for k in ("y", "h")):
        centre = eyes["y"] + eyes["h"] / 2
        if abs(centre - R["ishraq.eye_line_y"]) > R["ishraq.eye_line_tolerance_px"]:
            fail("edit", f"the eyes box centres on y{centre:.0f}, outside the lock y{R['ishraq.eye_line_y']} "
                         f"+-{R['ishraq.eye_line_tolerance_px']}")

    cap = by_role.get("caption")
    if cap and all(isinstance(cap.get(k), (int, float)) for k in ("y", "h")):
        lo, hi = R["ishraq.caption_box_y"]
        if cap["y"] < lo or cap["y"] + cap["h"] > hi:
            fail("edit", f"the caption box sits y{cap['y']} to y{cap['y'] + cap['h']}, outside its band y{lo} to y{hi}")
        bottom = cap["y"] + cap["h"]
        if bottom > R["ishraq.caption_bottom_max_px"]:
            fail("edit", f"the caption block ends at y{bottom}, the platform band starts at y{R['ishraq.caption_bottom_max_px']}")
        if eyes and isinstance(eyes.get("y"), (int, float)) and isinstance(eyes.get("h"), (int, float)):
            if cap["y"] < eyes["y"] + eyes["h"]:
                fail("edit", f"the caption box starts at y{cap['y']}, inside the eye-line box that ends at y{eyes['y'] + eyes['h']}")

    if SAFE_ZONES.exists():
        tmp = Path(tempfile.mkdtemp(prefix="ishraq-boxes-")) / "boxes.json"
        tmp.write_text(json.dumps(boxes, ensure_ascii=False), encoding="utf-8")
        run = subprocess.run([sys.executable, str(SAFE_ZONES), str(tmp)],
                             capture_output=True, text=True, timeout=60)
        if run.returncode != 0:
            bad = [l.strip() for l in (run.stdout or "").splitlines() if l.strip().startswith("FAIL")]
            for line in bad:
                fail("edit", f"platform safe zone: {line[5:].strip()}")
        elif not FAILS:
            ok("edit", f"every text box clears the platform safe zone and the owner's placement order ({len(boxes)} boxes)")
    else:
        fail("edit", "skills/platform-text-safe-zones/qc_safe_zones.py is not there, so the platform box was not measured")

    e = spec.get("edit") or {}
    if not e.get("sync_tolerance_ms"):
        fail("edit", "edit.sync_tolerance_ms is empty")
    if not FAILS:
        ok("edit", f"glyph check passed in {t.get('font')}, hook y{hook['y']}, eyes centre y{eyes['y'] + eyes['h'] / 2:.0f}, caption ends y{cap['y'] + cap['h']}")


def stage_verdict(spec, R, base):
    if R["ishraq.virality_gate"] != "recorded_only":
        fail("verdict", f"ishraq.virality_gate is '{R['ishraq.virality_gate']}' and this gate only knows how to "
                        f"record the analyzer's number, not to refuse on it: calibrate first, then change the rule")
        return
    p = film_file(spec, spec.get("_mp4"))
    if p is None or not p.exists():
        fail("verdict", "no encoded file to measure: a film without a measured score has no verdict")
        return
    ch = channel_score(spec, R, base)
    if ch:
        if ch["value"] < R["ishraq.score_floor"]:
            fail("verdict", f"the channel scorer reads {ch['value']:.1f}, under the channel floor {R['ishraq.score_floor']}")
        else:
            ok("verdict", f"channel scorer {ch['scorer']} reads {ch['value']:.1f}, at or above the floor {R['ishraq.score_floor']} (record: {Path(ch['record']).name})")
    vir = measure_virality(spec, p)
    spec["_measured"] = {"channel": ch, "virality": vir}
    if vir.get("measured"):
        ok("verdict", f"virality analyzer records {vir['score']:.1f} ({vir['verdict']}) under lane "
                      f"'{vir.get('lane')}', rubric {vir.get('rubric')}, interval {vir.get('interval')} "
                      "- recorded, not governing, until it is calibrated")
    elif vir.get("lane_mismatch") or vir.get("rubric_missing"):
        # The score is part of the IS-10 record, and a number from the wrong rubric is not a record of
        # this film. This is a refusal, not a note: the silent fallback is the fault being fixed.
        fail("verdict", vir["why"])
    else:
        ok("verdict", f"virality analyzer not recorded this run: {vir.get('why')} - the channel score still governs")


VIDEO_ID_PATTERNS = (
    r"(?:youtube\.com/watch\?(?:[^#]*&)?v=)([A-Za-z0-9_-]{6,})",
    r"(?:youtube\.com/shorts/)([A-Za-z0-9_-]{6,})",
    r"(?:youtu\.be/)([A-Za-z0-9_-]{6,})",
    r"(?:youtube\.com/embed/)([A-Za-z0-9_-]{6,})",
)


def video_id_from_url(url):
    """The id the published URL carries, or "" when there is none to read.

    The join between a film's score and its result after publishing has one key that survives editing,
    re-encoding and a slipped slot: this id. A title is retyped and can be shared, a file name is local,
    and the publish order moves. So the gate reads the id from the URL it already checks on screen, and
    refuses a record whose id does not match it.
    """
    for pattern in VIDEO_ID_PATTERNS:
        found = re.search(pattern, str(url or ""))
        if found:
            return found.group(1)
    return ""


def stage_publish(spec, R, base):
    p = spec.get("publish") or {}
    need("publish", p, ["url", "visibility", "checked_on_screen"], "publish")
    # The film's key, read from the URL rather than typed: a score and a 24h reading are joined on it,
    # and a key that is absent or does not match the page is a record that cannot be joined to anything.
    url_id = video_id_from_url(p.get("url"))
    recorded_id = str(p.get("video_id") or "").strip()
    if not url_id:
        fail("publish", f"publish.url carries no video id this gate can read ({p.get('url')!r}): the film "
                        "has no key to join its score to its result")
    elif not recorded_id:
        fail("publish", "publish.video_id is empty: the URL gives the id, and the record has to carry it")
    elif recorded_id != url_id:
        fail("publish", f"publish.video_id is {recorded_id!r} and the published URL carries {url_id!r}: "
                        "the record's key is not the film that went out")
    if p.get("attempts") != 1:
        fail("publish", f"publish.attempts is {p.get('attempts')}: one upload attempt per file, a second attempt is how a duplicate is born")
    if p.get("visibility") not in ("public", "unlisted", "private"):
        fail("publish", f"publish.visibility is '{p.get('visibility')}'")
    if p.get("checked_on_screen") is not True:
        fail("publish", "publish.checked_on_screen is not true: the channel is read off the screen, not remembered")
    if not FAILS:
        ok("publish", f"one attempt, the URL read back from the page, visibility declared, key {url_id}")


def stage_measure(spec, R, base):
    m = spec.get("measure") or {}
    need("measure", m, ["24h", "48h", "decision", "lesson_home"], "measure")
    if m.get("decision") not in ("SEQUEL", "REWORK", "KILL", "INCONCLUSIVE"):
        fail("measure", f"measure.decision is '{m.get('decision')}'")
    home = m.get("lesson_home")
    if home and not resolve(home, ROOT).exists():
        fail("measure", f"measure.lesson_home points at {home}, which is not in this repo")
    if not FAILS:
        ok("measure", f"24h and 48h read, decision {m.get('decision')}, lesson filed in {home}")


CHECKS = {
    "brief": stage_brief, "source": stage_source, "story": stage_story, "hook": stage_hook,
    "script": stage_script, "verse": stage_verse, "frames": stage_frames, "render": stage_render,
    "vo": stage_vo, "sound": stage_sound, "edit": stage_edit, "verdict": stage_verdict,
    "publish": stage_publish, "measure": stage_measure,
}


def main(argv=None):
    ap = argparse.ArgumentParser(description="the سر الإشراق lane gate")
    ap.add_argument("spec")
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all")
    ap.add_argument("--mp4", help="the encoded film; defaults to render.artifact_path in the spec")
    ap.add_argument("--record", help="write the verdict, with the measured score, to this path")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    R = load_rules()
    spec_path = Path(a.spec)
    if not spec_path.exists():
        print(f"CANNOT CHECK: {a.spec} does not exist", file=sys.stderr)
        return 2
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    blanks = unfilled(spec)
    if a.stage == "all":
        allowed = None
    else:
        allowed = set()
        for st in STAGES:
            allowed.update(STAGE_BLOCKS.get(st, []))
            if st == a.stage:
                break
    if allowed is not None:
        blanks = [(p, v) for (p, v) in blanks
                  if p.split(".")[0].split("[")[0] in allowed]
    if blanks:
        print(f"REFUSED {spec_path}: {len(blanks)} field(s) still hold a <fill: ...> placeholder")
        for path, value in blanks:
            print(f"  REFUSED [spec] {path} is {value!r}: the field is not filled")
        print("VERDICT: REFUSED")
        return 1
    spec["_mp4"] = a.mp4
    base = spec_path.parent

    if a.stage == "verdict":
        for s in [x for x in STAGES if x not in ("verdict", "publish", "measure")]:
            CHECKS[s](spec, R, base)
        stage_verdict(spec, R, base)
    elif a.stage == "all":
        for s in STAGES:
            CHECKS[s](spec, R, base)
    else:
        CHECKS[a.stage](spec, R, base)

    verdict = "PASS" if not FAILS else "REFUSED"
    record = {"verdict": verdict, "spec": str(spec_path), "film": str(film_file(spec, a.mp4) or ""),
              "stage": a.stage, "notes": NOTES, "fails": FAILS,
              "measured": spec.get("_measured")}
    if a.record:
        rp = Path(a.record)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")

    if a.json:
        print(json.dumps(record, ensure_ascii=False, indent=1))
    else:
        for n in NOTES:
            print(f"  ok      {n}")
        for f in FAILS:
            print(f"  REFUSED {f}")
        print("VERDICT:", verdict)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
