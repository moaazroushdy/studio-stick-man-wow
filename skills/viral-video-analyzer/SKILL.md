# Viral Video Analyzer

Reverse-engineer any viral video into evidence, then score it with our rubric.
Essence inspired by [udaysrinu/viral-video-analyzer](https://github.com/udaysrinu/viral-video-analyzer)
(MIT, © 2026 Uday Srinu) — pipeline idea only; code here is our own implementation,
extended with the ads-legendary / studio rubric. Their tool extracts; ours judges.

## Pipeline
URL or file → download (yt-dlp) → frames 1fps (ffmpeg) → audio 16kHz →
Whisper transcript + SRT → metadata → summary.md rubric → analyst fills scores
with frame/time evidence. No score without evidence.

## Usage
```bash
python3 analyze.py "<URL or video.mp4>" --fps 1 --out analysis/<id>
python3 analyze.py video.mp4 --skip-transcribe   # silent/music videos
# fast-cut content: --fps 2
```
Deps: ffmpeg required; yt-dlp for URLs; openai-whisper optional for transcript.

## Where it plugs in
- ads-legendary: competitor analysis + 20-video validation stage. Every trending
  ad measured hourly gets frames+transcript first, rubric second.
- studio-stick-man-wow: film plan (reference teardown before building) and gate
  (analyze our own render frame-by-frame before publish).

## Rubric (in summary.md)
Frame-0 hook · named-recipient share · fingerprint · But/Therefore beats ·
state change 2–5s · centering/negative space/color · comment contest ·
save checklist · loop ending · CTA. Descriptive, not causal proof.

## Legal
Public videos only, analysis/learning, respect platform ToS and copyright.
Never redistribute downloaded videos.
