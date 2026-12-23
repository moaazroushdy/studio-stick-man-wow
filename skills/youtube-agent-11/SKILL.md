---
name: youtube-agent-11
description: The 11 YouTube channel skills from Jakeschincariol/youtube-agent-skill (MIT, studied in full 2026-12-23), adapted to Moaaz's channels and laws — plan, viral outliers, script/hooks, packaging, retention, shorts extraction, edit list, SEO, chapters, comments, channel audit. Use in ANY video repo stage they map to.
---

# YouTube Agent 11 — 11 سكيل يوتيوب، متذاكرة ومتركبة بأسلوب معاذ

Source: github.com/Jakeschincariol/youtube-agent-skill — MIT licence
(© Jake Schincariol), 11 skills + voice template + 21 hook formulas, all read
in full 2026-12-23 (662 lines). Adapted in our own words; upstream Python
tools NOT copied/run (security review) — mechanisms reimplemented through our
own analyzer/ffmpeg/scripts. Stars ~11K, 1 commit, stale since 2026-09:
checklists are the value, scores are heuristics.

## Voice profile first (every module)
Before writing anything spoken: who exactly is talked to (one person, named),
how they actually talk, banned words, signature phrases, claims never made,
format. Ours: @EverydayMindanimation = simple English, بصائر balance, slogan
"The Smart Way Is the Easy Way", SUBSCRIBE/LIKE/REMEMBER close; Closa =
Egyptian Arabic golden announcer; سر الإشراق = mature elegant, Alafasy
recitation untouched. Never invent a number/result/source — ask or drop it.

## The 11 modules → our pipeline stage
1. **plan** (Stage 0/week): ask hours available + what's half-made. Week =
   1 anchor (best analytics day, never assumed) + 1 cheap (clip/reaction/
   top-comment follow-up) + 3 Shorts cut from anchor. Ours overrides cadence:
   3/day bank, slots 02:00/14:00/20:00 EET, supply cron. Output table +
   honest hours + what drops first.
2. **viral outliers** (Stage 0): rank by multiple over each channel's OWN
   median (≥4 videos/channel or skip), never raw views. Formula label judges
   the title, not why it worked. Hand back top 5 + shared structure + which
   one we can actually make this week. = our keyword-outlier Stage 0.
3. **script/hooks** (Stage 1/3): first 15s confirm title promise + open
   unclosable question + prove payoff. Write 5 hooks, score, keep top 2 —
   never hand one hook. Turn 0:15–0:45 no intro/subscribe pitch. Body: one
   idea/beat + [ON SCREEN] every beat. Payoff delivered explicitly. Close:
   one ask. 21 formulas: statistic, someone's result, mistake, contrarian,
   reveal, superlative, clock, I-tried-it, question, before/after, teardown,
   stack, warning, list, receipt, insider, impossible, comparison, origin,
   deadline, direct-address. Hook score = heuristic (calibrated 74 hooks,
   separates bad from real, not hits from misses) — our 36-type declared
   hook + analyzer + 24/48h decide.
4. **package** (Stage 2): title+thumbnail ONE unit, different words same
   promise. Title ≤60 desktop / ≤40 mobile truncation, number/name/date >
   adjective, ≤2 all-caps words. Thumb ≤3 words (ours 0–4). Write 10, lint,
   show top 3 with issues; winner gets thumb brief (expression/framing/words/
   contrast). Ours: 3D-kid thumb, safe zones, 168px test.
5. **retention** (measure): HOOK LEAK first 30s (<25% healthy = script fix),
   CLIFFS single drops (name what was said there via transcript), SLIDE
   steady bleed (cut, don't rewrite). Hand back ONE biggest leak + one fix.
   Healthy hook + flat slide = packaging problem, not video problem.
6. **shorts extraction**: 20–55s spans that survive alone: opens complete,
   has a turn, ends on a line. New first line per Short (never the long
   video's), on-screen text first 2s different from spoken, loop point,
   crop note. Top 5 with timecodes for rejection.
7. **edit list**: transcript → cuts with timecodes. Dead gaps trimmed from
   MIDDLE (keep breath), filler-only cues, restarted sentences vs last real
   speech cue. Speech-% ≠ runtime-% when silent demos exist. Ours: sync
   ±80ms, captions-artistry.
8. **SEO**: feed video → spend on packaging, say so. Description first 2
   lines = snippet in viewer's typed words, resource above fold, chapters,
   then long version. Tags weak: ≤15 disambiguation only. Query test: 3
   queries it must win, words present in title+first lines or title is wrong.
9. **chapters**: 00:00 first, ≥3, each ≥10s or silently invalid. Boundaries
   from pauses+vocabulary shift; retitle each as section promise 3–5 words.
   Unnameable section = two sections or filler.
10. **comments**: triage 4 piles with counts first — questions (next topics),
    corrections (concede plainly), praise (few, specific), bait (never reply).
    Replies <30 words, answer first sentence, one real question back. Pin the
    question most people share, not the nicest. Ours: pin when verification
    allows; never promise unagreed video.
11. **audit**: last 10 titles as a set → thumbs at feed size → first 15s of
    3 recent → rhythm consistency not frequency → retention shape. Ends in
    ONE fix this week + 3 working things not to break + what NOT to do yet.
    Never 20-problem list.

## Owner laws override
Stage 0 → declared hook → packaging before render → reference frame study →
proof frame → FFmpeg self-verify → analyzer report-only → pre-publish
checklist → 24/48h age-matched, median not best, one variable, never delete
flops. Arabic veto. Nothing publishes from a checklist — our pipeline does.
