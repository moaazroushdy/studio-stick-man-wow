# Production pipeline & QC gates

## Shot-list JSON schema (validator-enforced)
```json
{"film":"slug","title":"...","duration_s":420,"format":"1280x720 letterbox 2:1",
 "hook":{"types":["..."],"frame0":"...","text":"<=4 words","first_line":"...",
         "first_sound":"...","question":"...","stakes":"...",
         "partial_payoff_s":105,"full_payoff_s":330},
 "start_frame":{"state":"shown|approved|change-requested","file":"proof/frame1.png"},
 "shots":[{"id":1,"t0":0.0,"t1":2.9,"size":"wide|medium|insert",
   "camera":"locked|push-in|pan-left|pan-right|palette-swap|in-world-wipe",
   "action":"pose/action from movement-library","narration":"line",
   "signage":"text or empty","transition":"cut|card|wipe|flash",
   "sfx":"name or SILENCE: reason"}]}
```
Validate: `python3 skills/notanextra-whatif-story-engine/scripts/validate_package.py <shotlist.json>`
Checks (numeric): hook declared complete; start_frame state present;
shots contiguous, mean 2.6-3.2s, max <=6.5s unless insert-hold declared;
size mix wide 35-50% / medium 15-30% / insert 28-45%; camera locked
>=80%; every shot has action+narration+sfx-or-silence; narration words
960-1280 for 6-8min; second-person >=5/100 words; sentence mean <=7.5.

## Render route (runnable, repo-native)
Deterministic Python+Pillow frame(t) per skills/render-pipeline:
1280x720 canvas, 2:1 picture letterboxed, draw at 2x supersample,
downscale LANCZOS. Character/set drawing functions live in
scripts/render_proof.py (proof frames) and are reused by the film script
build/<film>.py with a timeline from the shot list; frames piped to
ffmpeg libx264 crf19, AAC, loudnorm -14 LUFS / -1.5 dBTP ceiling.
Voice recorded/generated FIRST; shot t0/t1 re-timed to voice word
timestamps, never stretch voice to picture. Music bed continuous,
ducked -12 to -18dB under voice; SFX from sound-library-sfx (CC0 core →
synthesise → approved external), frame-exact peak alignment, ledger per
transition or declared silence. Captions: long-form none burned
(reference law); Shorts cutdown captions-artistry 1-3 word groups.

## QC gates (pass/fail, report each line)
- [ ] Stage 0 signed; hook tournament ledger present; winner declared.
- [ ] Script: words/wpm/sentence/second-person/gag-spacing measured.
- [ ] Virality BEFORE report filed; fixes one lever at a time.
- [ ] Shot list validator exit 0.
- [ ] Proof frames rubric avg>=8, no axis<7; 168px + grayscale pass;
      side-by-side vs reference frames filed.
- [ ] Start-frame owner approval recorded BEFORE full render.
- [ ] Palette sampled from output frames matches lock HEX (Delta-E ~3).
- [ ] Contact sheet every 10s reviewed; no still >3s; no garbled text.
- [ ] Audio -14 LUFS, peak <=-1.5 dBTP, SFX ledger complete/licensed.
- [ ] Virality AFTER report filed (score report-only for scheduled
      uploads until calibrated; garbled text/Arabic vetoes always).
- [ ] Originality: story/cast/signage/music original; style only cloned.
