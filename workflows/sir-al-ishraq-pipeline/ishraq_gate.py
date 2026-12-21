#!/usr/bin/env python3
"""ishraq_gate.py - the سر الإشراق lane's own gate.

    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json
    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage verse
    python3 workflows/sir-al-ishraq-pipeline/ishraq_gate.py build/ishraq/<film>.spec.json --stage render --mp4 out/<film>.mp4

Every check reads a rule from skills/rules.json (compiled from skills/gate_rules.src.json). A rule
this gate needs and cannot find is not a pass: the gate exits 2 and says which id is missing, the
way gate.py and build/plan.py already do. The same rule applies to an input it cannot measure: a
recitation file that is not on this machine is a refusal with that reason, never a silent pass.

Exit: 0 pass, 1 refused, 2 cannot check.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "skills" / "rules.json"

STAGES = ["brief", "source", "story", "hook", "script", "verse", "frames",
          "render", "sound", "edit", "verdict", "publish", "measure"]

# Every rule this gate cannot run without. Missing id = cannot check, not pass.
NEEDED = [
    "ishraq.lane", "ishraq.duration_s", "ishraq.width_px", "ishraq.height_px", "ishraq.fps",
    "ishraq.caption_max_sentences", "ishraq.caption_max_words", "ishraq.caption_max_chars",
    "ishraq.caption_dwell_max_s", "ishraq.caption_bottom_max_px",
    "ishraq.music_allowed", "ishraq.nasheed_allowed", "ishraq.nasheed_under_recitation",
    "ishraq.reverb_wet_db", "ishraq.reverb_decay_s", "ishraq.reverb_pre_delay_ms",
    "ishraq.reverb_applies_to", "ishraq.verse_duck_db_min", "ishraq.verse_credit",
    "ishraq.hijab_every_frame", "ishraq.lufs", "ishraq.peak_dbtp_max",
    "ishraq.score_floor", "ishraq.frame0_max_words",
]

FAILS, NOTES = [], []
SENTENCE_END = re.compile(r"[.؟!]")
LATIN = re.compile(r"[A-Za-z]")


def fail(stage, msg):
    FAILS.append(f"[{stage}] {msg}")


def ok(stage, msg):
    NOTES.append(f"[{stage}] {msg}")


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


def probe(mp4):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-print_format", "json",
             "-show_format", "-show_streams", str(mp4)],
            capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        print("CANNOT CHECK: ffprobe is not on this machine, so the encoded file cannot be measured",
              file=sys.stderr)
        sys.exit(2)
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
    dur = float(spec.get("duration_s") or 0)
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
    mp4 = spec.get("_mp4")
    if not mp4:
        print("CANNOT CHECK: --mp4 is required for the render stage", file=sys.stderr)
        sys.exit(2)
    p = Path(mp4)
    if not p.exists():
        fail("render", f"{mp4} does not exist")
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
    if spec.get("duration_s") and abs(float(spec["duration_s"]) - pr["duration_s"]) > 0.2:
        fail("render", f"the file is {pr['duration_s']:.2f}s and the spec says {spec['duration_s']}s")
    if not FAILS:
        ok("render", f"{pr['duration_s']:.2f}s, {pr['width']}x{pr['height']}, {pr['fps']:.3f} fps")


def stage_sound(spec, R, base):
    a = spec.get("audio") or {}
    music = a.get("music")
    if music in (None, []):
        pass
    else:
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
    e = spec.get("edit") or {}
    bottom = e.get("caption_bottom_px")
    if not isinstance(bottom, (int, float)) or bottom > R["ishraq.caption_bottom_max_px"]:
        fail("edit", f"the caption block reaches y{bottom}, the platform band starts at y{R['ishraq.caption_bottom_max_px']}")
    if not e.get("sync_tolerance_ms"):
        fail("edit", "edit.sync_tolerance_ms is empty")
    if not FAILS:
        ok("edit", f"glyph check passed in {t.get('font')}, captions end at y{bottom}")


def stage_verdict(spec, R, base):
    sc = spec.get("score") or {}
    v = sc.get("value")
    if not isinstance(v, (int, float)):
        fail("verdict", "score.value is missing: a film without a score is a film nobody measured")
    elif v < R["ishraq.score_floor"]:
        fail("verdict", f"score {v} is under the channel floor {R['ishraq.score_floor']}")
    if sc.get("verdict") != "PASS":
        fail("verdict", f"score.verdict is '{sc.get('verdict')}'")
    if not FAILS:
        ok("verdict", f"score {v} at or above the floor {R['ishraq.score_floor']}, verdict PASS")


def stage_publish(spec, R, base):
    p = spec.get("publish") or {}
    need("publish", p, ["url", "visibility", "checked_on_screen"], "publish")
    if p.get("attempts") != 1:
        fail("publish", f"publish.attempts is {p.get('attempts')}: one upload attempt per file, a second attempt is how a duplicate is born")
    if p.get("visibility") not in ("public", "unlisted", "private"):
        fail("publish", f"publish.visibility is '{p.get('visibility')}'")
    if p.get("checked_on_screen") is not True:
        fail("publish", "publish.checked_on_screen is not true: the channel is read off the screen, not remembered")
    if not FAILS:
        ok("publish", "one attempt, the URL read back from the page, visibility declared")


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
    "sound": stage_sound, "edit": stage_edit, "verdict": stage_verdict,
    "publish": stage_publish, "measure": stage_measure,
}


def main(argv=None):
    ap = argparse.ArgumentParser(description="the سر الإشراق lane gate")
    ap.add_argument("spec")
    ap.add_argument("--stage", choices=STAGES + ["all"], default="all")
    ap.add_argument("--mp4")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    R = load_rules()
    spec_path = Path(a.spec)
    if not spec_path.exists():
        print(f"CANNOT CHECK: {a.spec} does not exist", file=sys.stderr)
        return 2
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    spec["_mp4"] = a.mp4
    base = spec_path.parent

    before_verdict = [s for s in STAGES if s not in ("verdict", "publish", "measure")]
    if a.stage in ("verdict", "all") and not a.mp4:
        print("CANNOT CHECK: the render stage needs --mp4; a gate that skips the encoded file is not a gate",
              file=sys.stderr)
        return 2
    if a.stage == "verdict":
        for s in before_verdict:
            CHECKS[s](spec, R, base)
        stage_verdict(spec, R, base)
    elif a.stage == "all":
        for s in STAGES:
            CHECKS[s](spec, R, base)
    else:
        CHECKS[a.stage](spec, R, base)

    if a.json:
        print(json.dumps({"verdict": "PASS" if not FAILS else "REFUSED",
                          "notes": NOTES, "fails": FAILS}, ensure_ascii=False, indent=1))
    else:
        for n in NOTES:
            print(f"  ok      {n}")
        for f in FAILS:
            print(f"  REFUSED {f}")
        print("VERDICT:", "PASS" if not FAILS else "REFUSED")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
