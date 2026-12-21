# EDL template + QC sheet — professional-montage-editing

## EDL (one row per cut; fill before timeline work)
```yaml
film: <name>            # dialogue cartoon, NO narrator
format: 9:16 | 16:9     # fps: 25/30
reference_mean_shot_s: 2.94   # measured XsGxLAZHxaU teardown
music_L5: OFF           # or: owner-ordered <track+licence>
shots:
  - id: S01
    tc_in: 00:00.00
    tc_out: 00:02.80
    dur_s: 2.80
    story_job: hook — problem visible Frame 0
    emotion: curiosity
    cut_in: hard | on-action | J-cut | L-cut | match | whip | zoom
    cut_reason: Murch emotion/story/rhythm + what changed (subject/viewpoint/action/info)
    transition_sfx: whoosh-whip @peak-frame | silence-declared: <reason>
    L1_dialogue: {speaker: <character>, line: "<exact line>", voice: <cast id>}
    L2_foley: [footsteps-concrete @00:01.20, cloth @00:02.00]
    L3_cartoon_sfx: [pop @00:02.80]
    L4_ambience: rain-loop (J-cut -0.5s, -20dB under L1)
    L5_music: OFF
    captions: ["word group 1", "word group 2"]   # ±80ms sync
    rehook: false        # true + mechanism at 30-45s long / 7-10s Shorts
    grade_note: palette lock id / continuity note
```
Rules: every row declares all five layers (OFF is a declaration);
transition SFX or deliberate silence+reason; rehook rows flagged;
shot-length column must plot a curve (no 3 equal in a row).

## QC sheet (attach numbers, not adjectives)
| Check | Target [rule] | Measured | Pass? |
|---|---|---|---|
| Integrated loudness | −14 LUFS ±1 | | |
| True peak | ≤ −1.5 dBTP | | |
| Caption/dialogue sync | ±80ms | | |
| Foley/SFX peak vs event frame | ±1 frame | | |
| Dead air (undesigned) | none >0.5s in-scene | | |
| Mean shot vs reference | ~2.94s (band 2.5–3.2 hypothesis) | | |
| Longest still, no state change | ≤3s | | |
| Rehook intervals | 30–45s long / 7–10s Shorts | | |
| Layers present vs EDL | 5/5 declared, none dropped | | |
| Ledger complete | every file rowed | | |
| Muted read / eyes-closed / phone-mono | pass notes | | |
