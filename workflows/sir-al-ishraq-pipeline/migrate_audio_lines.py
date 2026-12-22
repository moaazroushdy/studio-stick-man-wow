#!/usr/bin/env python3
"""Give the archive's old specs an `audio.lines[]` block without inventing anything.

The `vo` gate refuses a spec with no `audio.lines`, which is right for a new film and misleading for
an old one: an old spec would fail on a missing field, not on a defect in the film. This migration
fills the block from the audio that actually exists, with transcripts that were actually produced.

It never edits the film's text. When a transcript does not match the text the spec carries, the line
is marked `legacy_mismatch: true` and left alone: the film stays refused until a person looks at it.

Transcription is not done here - there is no local ASR in this repo. The transcripts come from the
operator's transcription tool, one entry per wav, and are handed to --apply as JSON:

    {"<wav path>": {"transcript": "...", "at": "2026-12-22T05:10:00", "engine": "tools read"}}

usage:
  migrate_audio_lines.py SPEC_DIR --list  > worklist.json
  migrate_audio_lines.py SPEC_DIR --apply transcripts.json
  migrate_audio_lines.py SPEC_DIR --apply transcripts.json --dry-run
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

AR_DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")


def normalize_ar(s):
    s = str(s or "")
    s = AR_DIACRITICS.sub("", s)
    for a, b in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ٱ", "ا"), ("ى", "ي"),
                 ("ئ", "ي"), ("ؤ", "و"), ("ة", "ه")):
        s = s.replace(a, b)
    s = re.sub(r"[^\u0621-\u064a0-9A-Za-z\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def spec_wavs(spec, spec_path):
    """The wavs this spec actually points at, per-line first, then the assembled track."""
    film = (spec.get("lane") or {}).get("film") or spec.get("id") or spec_path.stem.replace("spec_", "")
    out = Path(spec.get("out") or "").parent if spec.get("out") else spec_path.parent
    found = []
    for suffix in ("_A", "_B", "_C", "_D"):
        w = out / f"{film}{suffix}.wav"
        if w.exists():
            found.append({"id": f"{film}{suffix}", "kind": "narration", "wav": str(w), "per_line": True})
    track = spec.get("wav")
    if track and Path(track).exists():
        found.append({"id": f"{film}_track", "kind": "narration", "wav": track, "per_line": False})
    rec = spec.get("recitation") or {}
    if rec.get("source") and Path(rec["source"]).exists():
        found.append({"id": f"{film}_rec", "kind": "verse", "wav": rec["source"], "per_line": True})
    return found


def intended_texts(spec, film, spec_dir=None):
    """The text the spec already carries, per line, from a speak file when there is one."""
    scripts = Path(spec.get("_scripts_dir") or (Path(spec_dir) / "scripts" if spec_dir else ""))
    speak = scripts / f"{film}_speak.txt"
    if speak.exists():
        return [l.strip() for l in speak.read_text(encoding="utf-8").splitlines() if l.strip()]
    return []


def main(argv=None):
    ap = argparse.ArgumentParser(description="migrate old specs to audio.lines[]")
    ap.add_argument("spec_dir")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--apply")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    specs = sorted(Path(a.spec_dir).glob("spec_*.json"))
    if not specs:
        print(f"no spec_*.json in {a.spec_dir}", file=sys.stderr)
        return 2

    if a.list:
        work = {}
        for sp in specs:
            spec = json.loads(sp.read_text(encoding="utf-8"))
            if (spec.get("audio") or {}).get("lines"):
                continue
            wavs = spec_wavs(spec, sp)
            if wavs:
                work[str(sp)] = wavs
        print(json.dumps(work, ensure_ascii=False, indent=1))
        print(f"{len(work)} spec(s) without audio.lines, "
              f"{sum(len(v) for v in work.values())} wav(s) to transcribe", file=sys.stderr)
        return 0

    if not a.apply:
        print("pass --list or --apply", file=sys.stderr)
        return 2

    transcripts = json.loads(Path(a.apply).read_text(encoding="utf-8"))
    changed = matched = mismatched = unmapped = 0
    for sp in specs:
        spec = json.loads(sp.read_text(encoding="utf-8"))
        if (spec.get("audio") or {}).get("lines"):
            continue
        film = (spec.get("lane") or {}).get("film") or spec.get("id") or sp.stem.replace("spec_", "")
        wavs = spec_wavs(spec, sp)
        if not wavs:
            continue
        have = [w for w in wavs if transcripts.get(w["wav"])]
        if not have:
            continue
        # The archive has no per-line mapping between a wav and a line of the script, and guessing one
        # is how a check starts lying. So the comparison is made where it is honest: the film's whole
        # narration against the film's whole script. A film that matches is marked matched; a film that
        # does not is marked and left refused for a person to look at.
        speak = intended_texts(spec, film, a.spec_dir)
        script_text = normalize_ar(" ".join(speak)) if speak else ""
        per_line = [w for w in have if w["kind"] == "narration" and w.get("per_line")]
        narration = per_line or [w for w in have if w["kind"] == "narration"]
        said = normalize_ar(" ".join(transcripts[w["wav"]]["transcript"] for w in narration))
        # Character-level, spaces out: «وما فيش» and «ومفيش» are the same words, and a word-level
        # comparison of a machine transcript against a written script drowns in tokenisation noise.
        film_matches = bool(script_text) and script_text.replace(" ", "") == said.replace(" ", "")
        missing = [w for w in Counter(script_text.split()) if Counter(script_text.split())[w] > Counter(said.split()).get(w, 0)]
        extra = [w for w in Counter(said.split()) if Counter(said.split())[w] > Counter(script_text.split()).get(w, 0)]
        lines = []
        for w in have:
            rec = transcripts[w["wav"]]
            line = {"id": w["id"], "kind": w["kind"], "wav": w["wav"],
                    "transcript": rec["transcript"], "transcribed_at": rec.get("at", "")}
            if rec.get("engine"):
                line["engine"] = rec["engine"]
            if not w.get("per_line"):
                line["legacy_full_track"] = True
            if w["kind"] == "verse":
                line["legacy_unmapped"] = True
                unmapped += 1
            elif film_matches:
                line["legacy_matched"] = True
                matched += 1
            else:
                line["legacy_mismatch"] = True
                if not speak:
                    line["legacy_reason"] = "no script on file to compare against"
                elif missing or extra:
                    line["legacy_diff"] = {"missing": missing[:12], "extra": extra[:12]}
                mismatched += 1
            lines.append(line)
        spec.setdefault("audio", {})["lines"] = lines
        if not a.dry_run:
            sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        changed += 1
    print(f"{'would change' if a.dry_run else 'changed'} {changed} spec(s); "
          f"{matched} line(s) matched, {mismatched} marked legacy_mismatch, {unmapped} marked legacy_unmapped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
