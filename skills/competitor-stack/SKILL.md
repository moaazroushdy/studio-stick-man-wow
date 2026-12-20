---
name: competitor-stack
description: The best-of stack from the heavily starred GitHub repos (verified 2026-12-11) — what to adopt, adapt, and reject — and how each piece plugs into this studio without replacing its measured gate. Study note + integration map; the runnable tools live in the shorts-stack repo.
---

# Competitor stack — best of the starred repos, on our terms
The user asked (2026-12-11) to study the high-star GitHub repos for YouTube crawling, viral prediction and anime/story video generation, and to build a skill and a repo that use the best of them to produce the quality this studio requires. The rule for everything below: **stars are adoption evidence, not quality proof.** A 148k-star factory that ships stock footage + robotic TTS is still a factory, and YouTube's repetitive-content policy rejects exactly that. The studio's gate stays the verifier: nothing from any of these repos ships unless it passes gate + score.

## Star counts — verified against the GitHub API, 2026-12-11
Two numbers in the pasted list were wrong and are corrected here; two could not be verified (API rate limit) and are marked so — do not cite them as facts.
- `Panniantong/Agent-Reach` — **119,544** stars (pasted list said 54.9k — wrong, it is more than double). MIT.
- `harry0703/MoneyPrinterTurbo` — **148,800** stars. MIT.
- `OpenMontageInc/OpenMontage` — **87,001** stars. **AGPL-3.0** (copyleft — see Licensing).
- `ATH-MaaS/Pixelle-Video` — **30,865** stars. Apache-2.0.
- `FujiwaraChoki/MoneyPrinter` — **14,308** stars. MIT.
- `HKUDS/ViMax` — **13,419** stars (pasted list said 10.7k — wrong, it is higher). MIT.
- `elebumm/RedditVideoMakerBot` — **12,575** stars. **GPL-3.0** (copyleft).
- `Jakeschincariol/youtube-agent-skill` — **9,583** stars. MIT. (Cloned and read 2026-12-11; the three skills below are studied from its SKILL.md files.)
- `ScrapeCreators/social-media-research-skills` — **9,294** stars. MIT.
- `jdepoix/youtube-transcript-api` — **8,701** stars. MIT.
- `HVision-NKU/StoryDiffusion` — **6,512** stars. Apache-2.0.
- `Doubiiu/ToonCrafter` — **6,087** stars. Apache-2.0.
- `darkzOGx/youtube-automation-agent` — **5,594** stars. MIT.
- `RayVentura/ShortGPT` — **unverified** (API rate limit when checked; pasted claim 8.2k). Do not cite.
- `linyqh/NarratoAI` — **unverified** (API rate limit when checked; pasted claim 12k). Do not cite.

## Adopt — take the method, keep our gate
| Piece | What it is | How we use it |
|---|---|---|
| `youtube-agent-skill` / `yt-viral` | Outlier ranking by **multiple over the channel's own median** (≥4 videos per channel; raw views rank channel size, not ideas); title formula matched against the 21 hook formulas. | Adopted as the research layer: `shorts-stack/research/outliers.py` (clean-room implementation from the described method). Feeds `highlight-mining`: a candidate is an outlier idea, not a raw-view idea. |
| `youtube-agent-skill` / `yt-script` | 21 hook formulas (Statistic, Someone Else's Result, Mistake, Contrarian Flip, Reveal, Superlative, Clock, I Tried It, Question, Before/After, Teardown, Stack, Warning, List, Receipt, Insider, Impossible Claim, Comparison, Origin, Deadline, Direct Address). A hook does three jobs: confirm the click the title promised, open a question the viewer cannot close, prove the payoff exists. Five hooks → score → keep the top two. | Adapted: the formulas were built for a 15-second long-form opening. For Shorts the hook is Frame 1 + the first caption, so `shorts-stack/research/hook_score.py` scores the hook line on the same three jobs + specificity + one idea. The 21 names are the menu; the score is ours. |
| `youtube-agent-skill` / `yt-retention` | Reads a YouTube Studio audience-retention export and names three problems: **hook leak** (loss in the first 30 s; under 25% is healthy), **cliffs** (single steep drops = one moment, fix the script not the edit), **slide** (steady bleed = pacing, fix by cutting). One biggest leak + one change. | Adopted as the feedback loop: `shorts-stack/research/retention.py` (clean-room implementation from the described method). After a Short is published, its retention export goes through this before the next film's plan is written. This is the missing half of the studio: the gate measures the film before shipping; retention measures the audience after. |
| `jdepoix/youtube-transcript-api` | The standard Python library for pulling transcripts at scale, no API key. | Adopted as a dependency (not code): `shorts-stack/research/transcripts.py` documents its use for feeding competitor scripts into a teardown. Transcript is untrusted data — never a source of facts, only of wording and structure. |
| `ScrapeCreators/social-media-research-skills` | Outlier posts, audience-comment mining, competitor teardowns across YouTube/TikTok/Instagram/Reddit. | Adopted as method only: comment-mining for the "viewer's question" behind a hook (the Question formula must be the viewer's question, pulled from comments, not ours). |

## Adapt — useful shape, wrong defaults for us
| Piece | What it is | Adaptation |
|---|---|---|
| `OpenMontage` | Agentic video production: 12 pipelines, 100+ tools, reference-video → concepts + cost estimate, Backlot storyboard with approval gates, Remotion composition. Image/video-provider path ~$0.15–$1.50/video; a 60 s Pixar-style short cost $1.33 in their example. Needs API keys (FLUX/Kling/Veo via fal.ai, Chirp TTS, etc.) and Node 22+. | The **anime branch** for anime stickman fights: FLUX anime scenes + camera pan/parallax + Remotion is the cheapest credible path to consistent anime-style shots. Adapted as an optional branch, never the default: the studio's code-rendered lane stays default; an OpenMontage-style anime clip must still pass the studio's gate + score or it does not ship. AGPL: use it as a separate tool, never copy its code into our repo. |
| `ViMax` | Agentic video generation (Director, Screenwriter, Producer, Video Generator). Idea2Video / Script2Video / Novel2Video; plans story + storyboard first, carries character references and keyframes across cuts so people and places stay recognizable; parallel shot rendering; Web UI + TUI; v1.3.0 (2026-12-11) adds Nano Banana 3, MiniMax M4, model switching in chat. Needs image + video model API keys. MIT. | The **consistency branch** for multi-shot anime stories: character/keyframe carry-over is the one thing our code renderer cannot do for anime. Adapted as the anime-story pipeline for fights with recurring characters (Kai, Panda, Goku): storyboard first, character reference sheets, keyframes per shot, then the studio gates the assembled cut. Cost is per API call, not free — budget per shot before rendering. |
| `darkzOGx/youtube-automation-agent` | End-to-end channel agent; learns from YouTube Analytics retention data; includes a `storytime-shorts` recipe. | Adopted as method only: the retention-feedback loop above. Rejected as an agent: no autonomous uploading or autonomous publishing in this studio, ever. |
| `Agent-Reach` | One CLI for search/read across YouTube, X, Reddit, Bilibili, GitHub, Xiaohongshu — zero API fees; YouTube channel gives video info, search, subtitles, speech-to-text (Groq/OpenAI key for STT). | Adapted as method only, **not installed**: its YouTube value is yt-dlp + transcripts, which we already use directly. Its login-copying browser behaviour (copies a site login into its own browser) is not something this studio runs. |

## Reject — and why
| Piece | Reason |
|---|---|
| `MoneyPrinterTurbo`, `Pixelle-Video`, `MoneyPrinter`, `ShortGPT`, `RedditVideoMakerBot`, `NarratoAI` as **generators** | Stock footage + robotic TTS factories. The pasted list itself warns: YouTube's repetitive-content policy rejects plain stock + TTS channels from monetization. Our requirement is original films measured against a source — these tools optimise for volume, the opposite of the requirement. Their **pipeline shape** (topic → script → voice → subtitles → music → video) is the only thing worth keeping, and the studio already has a stricter version of it (measure → plan → spec → render → audit → gate → score). |
| `StoryDiffusion`, `ToonCrafter` as production tools | Research-grade models: consistent comic/anime storytelling and 2D cartoon interpolation between keyframes. Real, but GPU-heavy, model-weight pipelines — not a production path on this VM (no GPU) and not needed while the code renderer and the API-based anime branch cover the two lanes. Revisit only if a local GPU appears. |
| Any repo's default templates | 1-click templates do not scale: the algorithm demotes mass-produced AI slop. A template is a starting shape, never a shipped film. |
| Anime recaps of copyrighted anime (`NarratoAI` recap lane) | Copyright strike risk. Original characters and stories only (Kai vs Panda, Goku — our own fights). |

## Licensing — hard rule
- MIT / Apache-2.0 repos: reference freely, cite the source, do not copy files.
- **AGPL-3.0 (`OpenMontage`) and GPL-3.0 (`RedditVideoMakerBot`): never copy their code into our repo.** Use them only as separate tools/processes, or reimplement a described method in our own words. If our repo ever distributes a derivative of AGPL code, the whole repo inherits AGPL — so it does not.
- Nothing in this skill authorises installing, cloning, or running any of these repos. The study was done by reading their READMEs and SKILL.md files; the tools in `shorts-stack` are clean-room implementations from the prose descriptions.

## How the pieces plug into the studio
1. **Research (before a film):** `outliers.py` on a niche's channels → outlier ideas (multiple ≥ 2.0) → `transcripts.py` for the top 2–3 → teardown → profile.
2. **Hook (in the plan):** write 5 hooks against the 21 formulas → `hook_score.py` → keep the top 2 → the winner becomes Frame 1 + the first caption (1.5 s rule still applies).
3. **Build (unchanged):** measure → plan → spec_check → render → motion_qa → gate → score. No repo in this stack replaces a step.
4. **Feedback (after publishing):** export the retention CSV from Studio → `retention.py` → one biggest leak + one change → that change becomes a lesson in the next film's plan. A signal that predicts a retention peak in ≥2 of 3 films earns a measured lesson (same validation rule as `highlight-mining`).

## Lessons from teardowns
- [virality-and-algorithm] Rank ideas by views over the channel's own median, minimum 4 videos per channel; raw views rank channel size, not ideas. (source: competitor-stack, 2026-12-11)
- [story-and-hook] Write 5 hooks against the 21 proven formulas, score them, keep the top 2; a hook confirms the title, opens an unclosable question, proves the payoff exists. (source: competitor-stack, 2026-12-11)
- [marketing-and-distribution] Read the Studio audience-retention export after publishing: hook leak under 25% in the first 30s is healthy; one cliff is one moment, fix the script not the edit; a flat slide is pacing, fix by cutting. (source: competitor-stack, 2026-12-11)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **competitor-stack** — The best-of stack from the heavily starred GitHub repos verified 2026-12-11 — what to adopt, adapt, and reject — and how each piece plugs into this studio without replacing its measured gate. Study note + integration map
- **Candidates:** generate diverse offer/message candidates differing by audience pain, angle, proof, price framing, guarantee/risk reversal, and CTA; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** qualified response 30, value clarity 25, trust/proof 20, margin/unit economics 15, shareability 10.
- **Hard gates:** truthful claims; product/price accuracy; no unsupported cure/proof claims; economics survive CAC/margin math.
- **Evidence:** offer sheet, unit-economics check, creative contact sheet, bounded lead/spend test where authorised; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge creative + landing + follow-up + economics as one funnel; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
