# Virality Report — examples/before-after-youssef/script.txt

**Verdict: FIX — one named lever, re-score once**  |  **Score 64.1/100** (interval 56.1–72.1)  |  RSC harness 62.5/100  |  Viral probability interval 4.9–16.1% (capped 35%, never certainty)

- Duration 23.8s, NonexNone, fps None, audio None, platform shorts
- Hook 50.0/100, sustain 100/100, peak at 0s, frames sampled 0

| Dimension | Weight | Score/10 | Points | Evidence |
|---|---:|---:|---:|---|
| first_frame | 10 | 6.0 | 6.0 | pre-render: Frame0 concept declared in brief, proof frame required before render; measured for real at the AFTER gate |
| hook_0_3s | 15 | 5.0 | 7.5 | visual change 0-3s avg 0.0; hook text: 'تعبت سنين في المشروع وما كبرش؟ وبعدين؟ مش هتنجح، بطل تحلم بق' |
| retention_architecture | 15 | 6.4 | 9.6 | pre-render beat plan: 1 script beats over 24s; visual resets ~2s must be declared in storyboard, measured for real at the AFTER gate |
| emotion_arousal | 10 | 4.0 | 4.0 | emotion words 1 (density 0.016), colorfulness 0, motion avg 0.0 |
| story_clarity_density | 10 | 8.5 | 8.5 | 62 transcript words, 2.6 words/s, 2 questions, 0 numbers |
| shareability | 10 | 6 | 6.0 | emotion + direct-address + curiosity proxies; verify a named recipient would send it |
| comment_worthiness | 5 | 9 | 4.5 | 2 spoken questions; closing question present |
| packaging_title_thumbnail | 10 | 7 | 7.0 | title 37 chars (35-50 ideal), curiosity ['وبعدين'], thumb contrast n/a; owner rule: glossy 3D-kids stickman thumbnail, <=4-word hook, zero title duplication |
| pacing_sound | 5 | 6.0 | 3.0 | mean None dB, max None dB, longest silence Nones |
| platform_fit | 5 | 10 | 5.0 | 9:16 vertical; 24s within 60s sweet spot; keep text in safe zones (x120-888, y288-1248 on 1080x1920) |
| originality_context | 5 | 6.0 | 3.0 | proxy default 6/10: agent/owner must judge novelty + standalone comprehension from the contact sheet (not machine-measurable) |

## Ranked fixes (one lever at a time)
1. **hook_0_3s** (5.0/10, +7.5 pts potential) — visual change 0-3s avg 0.0; hook text: 'تعبت سنين في المشروع وما كبرش؟ وبعدين؟ مش هتنجح، بطل تحلم بق'
2. **emotion_arousal** (4.0/10, +6.0 pts potential) — emotion words 1 (density 0.016), colorfulness 0, motion avg 0.0
3. **retention_architecture** (6.4/10, +5.4 pts potential) — pre-render beat plan: 1 script beats over 24s; visual resets ~2s must be declared in storyboard, measured for real at the AFTER gate
4. **first_frame** (6.0/10, +4.0 pts potential) — pre-render: Frame0 concept declared in brief, proof frame required before render; measured for real at the AFTER gate
5. **shareability** (6/10, +4.0 pts potential) — emotion + direct-address + curiosity proxies; verify a named recipient would send it
6. **packaging_title_thumbnail** (7/10, +3.0 pts potential) — title 37 chars (35-50 ideal), curiosity ['وبعدين'], thumb contrast n/a; owner rule: glossy 3D-kids stickman thumbnail, <=4-word hook, zero title duplication

**Next iteration:** Bounded hill-climbing: change ONLY the top lever (hook_0_3s), re-score, keep only if gain exceeds noise (~3 pts) and no hard gate regresses; max 2 rounds/stage, 3 final-whole.

## Warnings
- Script mode: scored before rendering (cheapest gate); visual/audio dimensions are proxies.

_Predictive proxy metrics, not guaranteed performance or clinical measures. Score is a calibrated interval._
