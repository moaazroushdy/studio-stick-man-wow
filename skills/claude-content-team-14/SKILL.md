---
name: claude-content-team-14
description: The 14 free Claude content-team tools verified on GitHub 2026-12-23 — what each really does, licence/maintenance truth, and how to use the useful mechanisms immediately in Moaaz's video style for quality, performance and success analysis. Use before reference study, competitor/outlier mining, packaging, editing, rendering, or post-publish analysis in ANY video repo.
---

# Claude Content Team 14 — فريق محتوى كلود، متتحقق ومدموج بأسلوب معاذ

Verified via GitHub API 2026-12-23. Headline truth: **all 14 exist and no star count
in the image was inflated** — every number was an older snapshot; today all are
higher. Stars ≠ quality: several 10K+ packs are unmaintained one-shot drops.
Mechanisms below are adapted in our own words; no code copied from AGPL/no-licence
repos. Owner laws always win over any tool default.

## Verified table (2026-12-23)

| # | Tool | Repo | Stars today (claimed) | Licence | Last push | Use verdict |
|---|---|---|---|---|---|---|
| 1 | claude-video `/watch` | bradautomates/claude-video | 24,209 (23.5K) | MIT | 2026-09-25 ⚠️ | USE mechanism: reference teardown |
| 2 | Apify MCP | apify/apify-mcp-server | 22,142 (20.6K) | MIT | 2026-12-23 ✅ | USE: competitor/outlier data (credits cost) |
| 3 | YouTube MCP | ZubeidHendricks/youtube-mcp-server | 634 (621) | MIT | 2026-08-08 ⚠️ | USE read-only data; description overclaims |
| 4 | Anything→NotebookLM | joeseesun/qiaomu-anything-to-notebooklm | 6,713 (6.7K) | MIT | 2026-04-28 ⚠️ | USE idea only; NO paywall bypass |
| 5 | YouTube Agent Skill | Jakeschincariol/youtube-agent-skill | 11,106 (9.8K) | MIT | 2026-09-16 ⚠️ 1 commit | USE checklists; hookscore = heuristic |
| 6 | Instagram Agent Skill | Jakeschincariol/instagram-agent-skill | 14,135 (13.1K) | MIT | 2026-09-13 ⚠️ 2 commits | USE checklists; never auto-post |
| 7 | Video Shotcraft | Vincentwei1021/video-shotcraft | 28,552 (26.8K) | Apache-2.0 | 2026-12-23 ✅ | USE STRONG: shot recipes, beat-sync |
| 8 | OpenMotion | nexu-io/openmotion | 20,721 (19.8K) | Apache-2.0 | 2026-12-23 ✅ | USE: reference→editable motion; heavy, renamed repo (inherited stars) |
| 9 | Stickman Director | doorlessai/stickman-video-director | 13,298 (11.5K) | MIT | 2026-12-21 ✅ | USE: two-engine grammar; our wow quality bar wins |
| 10 | Remotion Skills | remotion-dev/skills | 10,085 (9.2K) | ⚠️ none in repo | 2026-12-21 ✅ official | USE official patterns; framework licence governs commercial render |
| 11 | FFmpeg Skill | kajisho5/ffmpeg-skill | 18,570 (16.3K) | MIT | 2026-12-23 ✅ | USE STRONG: 41 local tools + self-verify |
| 12 | Herk Edit Kit | nateherkai/herk-edit-kit | 3,753 (3.6K) | MIT* + notices | 2026-10-14 ⚠️ | USE edit grammar; paid keys for Scribe/Kie |
| 13 | Claude Shorts | AgriciDaniel/claude-shorts | 950 (812) | MIT | 2026-12-23 ✅ | USE long→clips scoring; name ambiguous (alt fahniazz/shorts-studio-skills 1,051) |
| 14 | OpenMontage | OpenMontageInc/OpenMontage | 90,570 (87.3K) | **AGPL-3.0** ⚠️ | 2026-12-18 | STUDY pipeline only; no code copy, legal review before commercial use |

## Immediate-use routing — which tool, which stage (every video)

### Stage 0 / success analysis BEFORE script
- **Apify MCP** (official, active): mine competitor/outlier posts, comments, prices
  as structured data for keyword-outlier Stage 0. Gate: Actor runs burn credits —
  declare cost before running, free sources first (owner law), never scrape private/
  login-walled data, respect platform ToS.
- **YouTube MCP** (read-only): search videos/channels, details, transcripts,
  creator-finding with sub/activity filters for outlier mining. Needs own API key +
  quota. It does NOT do analytics/Shorts creation despite its description.
- **Anything→NotebookLM idea**: feed sources (our own files, public pages, transcripts)
  into NotebookLM-style source-grounded Q&A before scripting (marketing-sell-rain
  8 prompts). **Paywall-bypass feature is banned** — legal/ToS risk, never use.
- **YT/IG Agent checklists**: hook formulas scored, title+thumbnail linted as a PAIR,
  caption linter, retention audit, channel audit. Treat scores as heuristics
  (hookscore calibrated on 74 hooks), never predictors; our analyzer + 24/48h
  measurement decide. Output is copy-ready; publishing stays through our pipeline.

### Reference study (mandatory before any remake)
- **claude-video `/watch` mechanism**: download → timestamped frames + transcript
  (native captions first, local Whisper fallback) → answer with timestamps.
  This is exactly our reference-match-quality-gate: frame-by-frame spec (colours,
  placement, pacing beats) BEFORE build; summary-only build banned. Stale repo —
  use the mechanism with our own ffmpeg/yt-dlp/Whisper, don't depend on the plugin.

### Production / quality
- **Video Shotcraft** (strongest): shot-recipe cards + motion previews, storyboard,
  beat-sync, sound design, editable Remotion export. Adapt: pick shot recipes per
  beat from a declared card list, proof frame first, beat-sync ±80ms, export editable.
- **OpenMotion**: reference video → editable HTML/GSAP motion + MOTION.md guide.
  Adapt: every style clone ships a MOTION.md (timings, easings, stagger) beside the
  render. Heavy install (~400MB) — mechanism first, install only on declared need.
- **Stickman Director two engines**: Model Engine (storyboard+prompts for Flow-type
  models) vs Code Engine (code-animated layered assets → narrated MP4). Declare lane
  per film (owner law: locked vs hollywood; Flow vs local). Our bars override:
  professional side-view body, rich clear background, no black/flat, beauty ≥8.
- **Remotion Skills (official)**: best-practices router, captions, render, studio
  patterns when rendering in Remotion. No licence file in skills repo; Remotion
  framework licence (free ≤3-person teams) governs commercial rendering — check
  before client/commercial renders.
- **FFmpeg Skill**: 41 local tools — cut, captions burn, 9:16 reframe, silence
  removal, loudness/LUFS, platform export — and it **self-verifies output**
  (probe + measure). Adopt as QC law: every render probed (duration/res/fps),
  loudness measured (−14 LUFS / ≤−1.5 dBTP target), frame strip extracted,
  no "done" from an unrun command. Local only, no keys. Install: `npx ffmpeg-skill`.
- **Herk Edit Kit grammar**: cut silences, cut mistakes, storytelling pass,
  short-form edit, motion-graphic cards for talking-head/Reels. Adapt the edit
  decision list (transcript → cuts) for Closa/explainer talking heads. Paid
  ElevenLabs/Kie keys are owner's spend decision only.
- **Claude Shorts**: long video → Claude scores 8–12 candidate clips → cut on
  natural audio boundaries → animated captions (Bold/Bounce/Clean). Use for
  diploma/explainer long→Shorts repurposing; captions still obey captions-artistry
  + safe zones + Arabic anti-tofu.
- **OpenMontage**: agentic prompt→research→script→assets→edit→render pipeline with
  provider choice. Study its stage contracts only (AGPL — no code/assets copied
  into our repos; commercial use needs legal review). Stars = hype signal, output
  quality depends on paid providers chosen.

## Owner-style overlay (non-negotiable, beats every tool)
Stage 0 keyword/outlier → declared hook (36 types) → packaging before render
(3D-kid thumbnail, 0–4 words, safe zones) → reference frame study → proof/start
frame → render → FFmpeg self-verify + motion strip + analyzer AFTER (report-only
until calibrated) → pre-publish checklist → measure 24/48h age-matched, judge by
median not best video, one variable per experiment, never delete flops.
Arabic: Egyptian dialect, selective tashkeel, garbled Arabic = veto.
No tool score, star count, or author claim is a virality promise.

## Install shortlist (only when a stage needs it, declare first)
`npx ffmpeg-skill` · `npx skills add Vincentwei1021/video-shotcraft` ·
`npx skills add doorlessai/stickman-video-director --skill directing-stickman-videos` ·
`npx remotion skills add` (inside Remotion project) ·
Apify hosted MCP `https://mcp.apify.com` (OAuth, credits) ·
YouTube MCP `npx -y zubeid-youtube-mcp-server` (own API key).
Everything else: mechanism/checklist adopted above, no install needed.
