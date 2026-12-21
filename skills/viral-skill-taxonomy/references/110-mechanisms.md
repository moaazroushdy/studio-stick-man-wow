# The 110 mechanisms: one table, with the owner of each

Source: the viral-video-system library (2026-12-18/21), which generated its numbered skills from a
table. This file is that table, with one column added: **which skill in this repo owns the mechanism
now.** A row with an owner is not a second copy of the rule: the owner's numbers win. A row marked
**gap** has no owner here yet: that is the honest list of what this repo does not do.

Evidence label (b): practitioner and platform-source synthesis from catalogues of 200 videos, 200 books
and 200 courses at catalogue/essence level. Not a controlled experiment. Validate on channel data (VVSA,
APV, shares and saves per engaged view) and append lessons. No row promises virality.


## 01-seed-audience

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 1 | **Seed Viewer Definition**: YouTube tests on a seed audience first; a vague audience gets a vague test. | Before scripting write seed_viewer: exact person, last 5 videos they completed, tension, language, usual length. | Gate: seed sheet filled; no script without it | audience-persona-per-video |
| 2 | **Audience Is The Algorithm**: The algorithm is viewer behaviour aggregated; satisfy a real viewer, not a machine. | Design for one viewer's next 3 seconds at every beat. | Metric: VVSA/stayed-to-watch | virality-and-algorithm |
| 3 | **Wave Expansion Design**: Expansion goes to colder viewers; the promise must survive strangers. | Stranger test: silent, no channel context, understood <1s. | Gate: 5 strangers retell promise | **gap**: no owner |
| 4 | **Seed Poisoning Prevention**: Mixed topics/languages/lengths teach YouTube the wrong seed. | One channel promise; bridge topics gradually, never borrow alien audiences. | Monthly audit of topic/language/length spread | **gap**: no owner |
| 5 | **Persona Pain Language**: People stop for their own words, not expert words. | Title/hook use persona's spoken pain phrase verbatim. | Gate: phrase sourced from comments/search | audience-persona-per-video |
| 6 | **Completion Neighbourhood**: Seed viewers complete videos like yours in length/format; match that neighbourhood. | Length within seed's completed range unless payoff scales. | Metric: APV vs channel median | **gap**: no owner |
| 7 | **Search vs Feed Intent**: Search viewers want an answer; feed viewers want a feeling. Packaging differs. | Declare intent; search=exact query words, feed=emotion+curiosity. | Gate: intent declared in brief | search-demand |
| 8 | **Language & Dialect Lock**: Language mixing splits the seed and halves expansion. | One language per video/channel lane; captions match speech. | Gate: language declared, no mid-video switch | **gap**: no owner |
| 9 | **Returning Viewer Bridge**: Returning viewers seed faster when format is recognisable. | Fixed fingerprint: opening frame, character, phrase, structure. | Metric: returning viewer share | **gap**: no owner |
| 10 | **Cold Audience Test**: Warm fans forgive; cold viewers decide virality. | Test Frame0+title on 5 people who never saw channel. | Gate: >=4/5 understand + want next 3s | **gap**: no owner |

## 02-idea-trend

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 11 | **Trend Brief Before Script**: No script before demand evidence from two sources. | Trend brief: official platform + external, demand/competition/fit/visual >=6/8. | Gate: brief attached | trend-idea-mining |
| 12 | **Proven Story Imitation**: Imitate proven demand with genuine formulation difference, never copy. | Take story engine, change perspective/formulation/packaging. | Gate: difference statement written | creative-script |
| 13 | **Outlier Mining**: Videos beating their channel median reveal transferable engines. | Mine outliers, extract engine not topic, adapt to seed. | Metric: outlier multiple recorded | video-deconstruction |
| 14 | **Idea Scoring Matrix**: Score ideas before production cost is sunk. | Score demand, emotion, visual, novelty, producibility 0-2 each. | Gate: >=7/10 to produce | **gap**: no owner |
| 15 | **Curiosity Gap Engine**: A gap between known and wanted-to-know pulls completion. | Open one specific question, delay answer, pay it fully. | Gate: question + payoff timestamp | attention-and-curiosity |
| 16 | **Stakes Escalation Idea**: Low stakes = low completion; raise cost of failure. | Make failure cost visible: time, money, dignity, relationship. | Gate: stakes visible Frame0 | story-and-hook |
| 17 | **Contrast Pair Idea**: Opposite outcomes in one frame explain themselves silently. | Pair winner/loser, before/after, right/wrong in Frame0. | Gate: contrast readable muted | story-and-hook |
| 18 | **Process-First Idea**: Showing making/effort earns appreciation; result is end reward. | Start raw/unfinished mid-effort; polished result withheld to payoff. | Gate: process_opening declared | retention-by-action |
| 19 | **Timeliness Window**: Trend value decays; speed beats perfection inside window. | Publish inside rising window; note decay date in brief. | Metric: trend age at publish | trend-idea-mining |
| 20 | **Series Engine**: Series train seed and returning viewers; singles gamble. | Design repeatable format with variable episode engine. | Gate: 10 episode titles listed | **gap**: no owner |

## 03-packaging

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 21 | **Packaging Before Render**: Title/thumbnail/Frame0 decide the click/stay before craft matters. | Lock packaging before rendering; render serves packaging. | Gate: packaging sheet approved | viral-thumbnail-design |
| 22 | **One Promise Three Surfaces**: Title, thumbnail, hook = one promise, zero duplication. | Each surface adds a different piece of same promise. | Gate: no repeated words across surfaces | viral-thumbnail-design |
| 23 | **Thumbnail Stamp Test**: If unreadable at 120px it does not exist in feed. | Test 168px, grayscale, 120px stamp; <=3 elements, 0-4 words. | Gate: all three tests pass | viral-thumbnail-design |
| 24 | **Title Curiosity Formula**: Specific + tension + unfinished beats clever. | 35-50 chars Shorts; number/contrast/question when true. | Gate: 3 title variants scored | search-demand + marketing-and-distribution |
| 25 | **Frame0 Thumbnail Unity**: Frame0 is the Shorts thumbnail; compose it as cover. | 2160x3840 master, center safe zone, nothing critical bottom/right. | Gate: safe-zone overlay check | viral-thumbnail-design |
| 26 | **Clickbait Satisfaction Line**: Promise broken = satisfaction death even with clicks. | Promise exactly what payoff delivers, earlier not later. | Metric: satisfaction/like per engaged view | **gap**: no owner |
| 27 | **Visual Hierarchy Packaging**: Eye lands one place first; make it the tension. | One focal point, scale contrast, face/eyes or object hero. | Gate: squint test | viral-thumbnail-design |
| 28 | **Color Contrast Packaging**: Contrast stops scroll; pretty harmony does not. | Complementary pop vs background, test grayscale value contrast. | Gate: grayscale still readable | colour-and-grade |
| 29 | **Packaging A/B Variants**: One variant is an opinion; variants are data. | Prepare 3 thumbnails/titles; long-form Test&Compare, Shorts measure swipe/card CTR. | Metric: variant results logged | pairwise-qa-gate |
| 30 | **Description SEO Seed**: Description/hashtags classify seed for search/browse. | First line = promise + keywords persona searches; 3-5 hashtags. | Gate: keywords from autocomplete | marketing-and-distribution |

## 04-hook

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 31 | **First 1.5s Hook**: Stay/swipe decided in first 1.5 seconds. | Motion + tension + question inside 1.5s, no logos/intros. | Metric: VVSA | hook-taxonomy-mandatory |
| 32 | **Visual+Verbal Hook**: Silent-understandable visual plus spoken tension doubles stop. | Frame0 readable muted; first line adds stakes. | Gate: muted test | hook-taxonomy-mandatory |
| 33 | **Open Loop Hook**: Unfinished action/question compels completion. | Start mid-action, withhold outcome to payoff. | Gate: loop + close timestamp | hook-taxonomy-mandatory |
| 34 | **Pattern Interrupt Hook**: Brain ignores predicted frames; violate prediction safely. | Impossible scale, wrong object, reversed roles in Frame0. | Gate: interrupt named | hook-taxonomy-mandatory |
| 35 | **Negative / Warning Hook**: Loss aversion stops faster than gain. | Warn of cost/mistake truthfully, then deliver fix. | Gate: warning proven in video | hook-taxonomy-mandatory |
| 36 | **Number Hook**: Specific numbers signal concrete payoff. | Real measured number in hook/title, source known. | Gate: number sourced | hook-taxonomy-mandatory |
| 37 | **Identity Hook**: 'People like me' stops; generic advice swipes. | Name seed identity/situation in first line. | Gate: seed named | hook-taxonomy-mandatory |
| 38 | **In Medias Res**: Start at crisis, explain backwards. | First frame = worst moment; context after hook. | Gate: crisis Frame0 | story-and-hook |
| 39 | **Hook Payoff Contract**: Every hook is a contract; pay early partial, full at end. | Partial payoff by 25%, full payoff at climax. | Gate: payoff map | hook-taxonomy-mandatory |
| 40 | **Re-Hook**: Mid-video dip needs second hook before drop. | New question/stakes at 40-60% mark. | Metric: retention curve dip | full-cartoon-film-rehook-system + story-and-hook |

## 05-story

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 41 | **But/Therefore Arc**: And-then is boring; but/therefore creates causality. | Every beat connects but/therefore, never and-then. | Gate: beat sheet connectors | story-and-hook |
| 42 | **Three-Act Short**: Setup-conflict-payoff compressed to seconds. | 0-15% setup, 15-80% escalation, 80-100% payoff+loop. | Gate: act timestamps | story-and-hook |
| 43 | **Want vs Need**: Want drives plot, need drives meaning. | Character wants X, needs Y, ending grants Y. | Gate: want/need written | hollywood-story-craft |
| 44 | **Antagonist Force**: No resistance, no story. | Person, system, time, self - visible opposing force. | Gate: antagonist in Frame0/early | hollywood-story-craft |
| 45 | **Escalation Ladder**: Each attempt fails bigger until insight. | 3 escalating attempts, cost rises each time. | Gate: ladder listed | story-and-hook |
| 46 | **Earned Twist**: Twist must surprise and feel inevitable. | Plant clue early, twist recontextualises it. | Gate: clue timestamp | story-and-hook |
| 47 | **Emotional Arc Design**: Feeling curve is retention curve. | Map emotion per beat: tension-hope-despair-triumph. | Gate: emotion sheet | emotional-voice-storytelling + performance-and-emotion |
| 48 | **Wisdom Verdict Ending**: Ending verdict gives share/save reason. | One-line wisdom + slogan + CTA, story unchanged. | Gate: verdict line | story-and-hook |
| 49 | **Loop Ending**: Ending that restarts beginning multiplies watch time. | Last frame/line connects to first; loop seamless. | Metric: APV >100% possible | edit-and-rhythm |
| 50 | **Dialogue Economy**: Every line must move plot, character, or emotion. | Cut lines doing none; short breaths 6-10 words Arabic. | Gate: line audit | creative-script |

## 06-retention

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 51 | **Visual Reset ~2s**: State change every ~2s prevents habituation. | Meaning/state change, not random cuts; longest still <=3s. | Metric: measure_video cuts/stills | movement-and-animation |
| 52 | **Retention By Action**: Unfinished physical task beside speech holds attention. | Delay task completion to end; progress visible. | Gate: task + completion beat | retention-by-action |
| 53 | **Progress Counter**: Visible progress makes waiting tolerable. | Counter/bar/steps showing distance to payoff. | Gate: counter in frame | **gap**: no owner |
| 54 | **Information Drip**: Reveal in pieces, each piece opens next question. | No info dump; one reveal per beat. | Gate: reveal map | **gap**: no owner |
| 55 | **Rhythm Variation**: Metronome cuts numb; varied rhythm breathes. | Shot length CV 0.35-0.9, median ad 0.8-1.8s. | Metric: CV measured | edit-and-rhythm |
| 56 | **Dead Air Killer**: Silence/stillness without tension = swipe. | Remove pauses unless tension pause before verdict. | Metric: static seconds =0 | qa-gate |
| 57 | **Retention Curve Reading**: Curve shape diagnoses exact broken beat. | Read dip timestamp, fix that beat one variable. | Metric: curve archived | shorts-stuck-diagnosis |
| 58 | **Completion Engineering**: Shorter with full payoff beats longer diluted. | Cut to shortest length keeping payoff; length drag measured. | Metric: completion % | edit-and-rhythm |
| 59 | **Satisfaction Signals**: Satisfaction per engaged view drives expansion beyond watch. | Deliver promise, emotional payoff, no filler. | Metric: likes/shares per engaged | **gap**: no owner |
| 60 | **Sequel/Rework/Kill**: Data decides next video, not hope. | Winner sequel one variable; loser rework/kill by thresholds. | Gate: decision logged | **gap**: no owner |

## 07-psychology

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 61 | **Named Share Trigger**: People share to a specific person, not to everyone. | Name recipient: send to your father who... | Metric: shares per engaged | **gap**: no owner |
| 62 | **Save Trigger Utility**: Saves come from future-use value. | Checklist/steps/formula worth saving, shown clearly. | Metric: saves | **gap**: no owner |
| 63 | **Comment Tension**: Comments need a side to pick. | Binary contest/question with two defensible sides. | Metric: comments per engaged | marketing-and-distribution |
| 64 | **Identity Signal**: Sharing signals who I am; give identity badge. | Make sharer look smart/kind/funny by sharing. | Gate: identity named | **gap**: no owner |
| 65 | **Honest Social Proof**: Real proof persuades; fake proof destroys trust. | Only measured numbers, labelled estimates. | Gate: proof sourced | safety-and-ethics |
| 66 | **Loss Aversion Frame**: Losses loom larger than gains. | Frame cost of inaction truthfully. | Gate: claim verified | **gap**: no owner |
| 67 | **Curiosity vs Confusion**: Curiosity pulls, confusion swipes; gap must be specific. | Viewer knows question, lacks answer - never lacks context. | Gate: stranger retell | attention-and-curiosity |
| 68 | **Peak-End Rule**: Memory = peak + ending; engineer both. | Strongest moment + verdict ending, weak middle cut. | Gate: peak timestamp | emotional-voice-storytelling |
| 69 | **Relatability Mirror**: Seen-feeling drives shares more than impressed-feeling. | Mirror seed's exact daily moment. | Gate: moment sourced | **gap**: no owner |
| 70 | **Moral Clarity**: Clear virtue/vice is shareable; mush is not. | Balance/dignity verdict, no cruelty, no preaching dump. | Gate: verdict one line | safety-and-ethics |

## 08-visual

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 71 | **Visual Fingerprint**: Recognisable in 0.5s = returning seed. | Fixed palette/character/frame/composition across videos. | Gate: fingerprint sheet | studio-standard |
| 72 | **Character Appeal & Beauty**: Crude characters kill trust and stop-rate. | Beauty avg>=8 no axis<7; generated/painted art, no kindergarten figure. | Gate: beauty rubric | fine-arts-character-drawing |
| 73 | **Composition & Depth**: Flat staging reads cheap; depth holds eye. | Foreground/mid/background, parallax, camera travel. | Metric: motion frame-diff | scene-composition |
| 74 | **Color Script**: Color per beat carries emotion before words. | 60-30-10, harmony, warm near/cool far, emotion palette. | Gate: color script | colour-and-grade |
| 75 | **Lighting & Mood**: Light directs eye and feeling. | Key light on hero, glow accent, readable faces. | Gate: frame check | lighting |
| 76 | **Typography & Safe Zones**: Broken/misplaced text vetoes regardless of score. | Safe box x120-888 y288-1248, captions y990-1240, word-split Arabic. | Gate: overlay check | platform-text-safe-zones + arabic-video-typography |
| 77 | **Icon & Shape Language**: Shapes explain faster than squares/text. | Concept->shape dictionary, silhouette test. | Gate: silent comprehension | drawing-and-colour |
| 78 | **Camera Motion Purpose**: Camera moves to reveal/follow, never randomly. | Pan/zoom/travel tied to story beat, no chaos jumps. | Gate: camera plan | camera-angles + cinematography |
| 79 | **Thumbnail Frame Craft**: One composed frame serves cover + Frame0. | Glossy 3D kids for stickman, sticker-lift type, <=3 elements. | Gate: stamp tests | viral-thumbnail-design |
| 80 | **Visual Metaphor**: Abstract idea needs physical metaphor. | One live metaphor, token travels through system. | Gate: metaphor named | production-design |

## 09-audio

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 81 | **Voice Emotion Direction**: Voice must feel story, not read text. | Per-line emotion sheet tied to beat/pose. | Gate: direction sheet | emotional-voice-storytelling |
| 82 | **Arabic Pronunciation Gate**: Garbled Arabic vetoes any score. | Spoken-dialect voice text, selective tashkeel, transcribe-back. | Gate: zero meaning errors | arabic-ai-voice-pronunciation |
| 83 | **Golden Announcer Voice**: Controlled authority, not forced bass. | Cairo dialect, pause before verdict/brand, pitch falls close. | Gate: hardest line audition | egyptian-golden-announcer-voice |
| 84 | **Music Emotion Bed**: Music amplifies arc or fights voice. | Duck under voice, arc-matched, rights cleared, none if ordered. | Metric: LUFS -14ish | sound-and-music |
| 85 | **SFX & Transition Design**: Sound marks state change for brain. | Whoosh/pop/riser on beats, foley synced, SFX ledger. | Gate: ledger | sound-library-sfx |
| 86 | **Silence As Tool**: Pause before verdict creates weight. | Deliberate silence <=1s before payoff only. | Gate: pause marked | sound-and-music |
| 87 | **Mix & Loudness**: Bad mix = swipe before story. | Denoise-EQ-compression-ducking-limiter, -16 to -14 LUFS. | Metric: loudness report | audio-synthesis-foley + qa-gate |
| 88 | **Caption Rhythm**: Captions pace reading and retention. | <=17 chars/sec, word-synced, max 2 lines. | Gate: caption audit | voice-and-captions-sync |
| 89 | **Audio Hook First**: First sound is hook too. | Voice/action sound in first 0.5s, no silent intro. | Metric: first-sound time | hook-taxonomy-mandatory |
| 90 | **Voice-Character Match**: Gender/age mismatch breaks belief. | Voice matches speaker, distinct per character, no pitch-shift. | Gate: cast sheet | voice-casting-and-narration |

## 10-editing

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 91 | **Edit On Beat**: Cuts on dialogue/music beats feel invisible. | Cut on word/action beat, sync ledger. | Gate: sync check | beat-sync-editing |
| 92 | **Jump Cut Economy**: Remove every frame not earning attention. | Cut breaths/dead frames, keep tension pauses. | Metric: duration vs script | edit-and-rhythm |
| 93 | **B-Roll Proof**: Show proof, don't claim it. | Visual evidence for every claim within 2s. | Gate: claim-proof map | highlight-mining |
| 94 | **Speed Ramp Purpose**: Speed change marks effort/time passage. | Ramp process, slow payoff moment. | Gate: ramp beats | movement-and-animation |
| 95 | **Pattern Interrupt Edit**: Interrupt every 2-4s with meaning change. | Zoom, angle, object, text - tied to beat. | Metric: interrupt interval | edit-and-rhythm |
| 96 | **Cold Open Edit**: No intro, no logo, crisis first. | First frame story, branding end only. | Gate: Frame0 audit | story-and-hook |
| 97 | **Subtitle Burn Decision**: Burned captions help muted feed, hurt if messy. | Burn clean safe-zone captions or platform captions, decide per lane. | Gate: muted watch | voice-and-captions-sync |
| 98 | **Aspect Versioning**: Each platform crop is its own packaging. | 9:16 master, safe center for 4:5/1:1 derivatives. | Gate: crop check | auto-reframe |
| 99 | **QC Frame Strip**: Never sign done from one screenshot. | Motion strip, console=0, mobile+desktop, Arabic ligatures. | Gate: QC checklist | qa-gate |
| 100 | **Render Determinism**: Reproducible render = fixable video. | Manifest, seeds, versions, measure_video output archived. | Gate: manifest check | render-pipeline |

## 11-publish-measure

| # | Mechanism | The rule it imposes | Gate / metric | Owner here |
|---:|---|---|---|---|
| 101 | **Publish Timing Slots**: Slot matters less than seed fit, but measure slots. | 3/day 02/14/20 EET test, strongest 02:00, compare weekly. | Metric: slot VVSA | marketing-and-distribution |
| 102 | **Viral Probability Interval**: Pre-publish virality is interval, never certainty. | Score/100, interval capped 35%, >=75 publish <60 reject. | Gate: score sheet | viral-probability-gate + virality-score-gate |
| 103 | **Persona Before Script**: Persona sheet before any script line. | Exact person, pain words, objections, share recipient, swipe triggers. | Gate: persona attached | audience-persona-per-video |
| 104 | **Analytics Funnel Diagnosis**: Earliest broken stage is the fix. | Feed->VVSA->engaged->APV->satisfaction->CTR order. | Metric: funnel table | shorts-stuck-diagnosis |
| 105 | **Symptom-Cause-Fix**: No views/comments/likes each has distinct cause. | Matrix scoring, primary row=2, <9/14 rework. | Gate: matrix | symptom-cause-fix-diagnostics |
| 106 | **Prediction Calibration**: Record prediction, compare outcome, calibrate. | Brier after 30-50 videos, honest base rate. | Metric: calibration log | virality-score-gate |
| 107 | **Comment Pin & CTA**: Pinned comment extends story and debate. | Wisdom + question pin, subscribe/like/remember end. | Gate: pin posted | marketing-and-distribution |
| 108 | **Cross-Platform Adaptation**: Same video, native packaging per platform. | TikTok/Facebook/YouTube captions, options enabled, loop wording. | Metric: per-platform VVSA | marketing-and-distribution |
| 109 | **Reused Content Guard**: Re-upload without genuine addition loses reach. | Formulation/perspective difference documented. | Gate: difference statement | safety-and-ethics |
| 110 | **Weekly PDCA Review**: Systems beat motivation; review weekly with numbers. | Plan-Do-Check-Act, one variable, lessons append-only. | Gate: weekly log | **gap**: no owner |

## Gaps: mechanisms with no owner in this repo (19 of 110)

- **003 Wave Expansion Design**: Expansion goes to colder viewers; the promise must survive strangers.
- **004 Seed Poisoning Prevention**: Mixed topics/languages/lengths teach YouTube the wrong seed.
- **006 Completion Neighbourhood**: Seed viewers complete videos like yours in length/format; match that neighbourhood.
- **008 Language & Dialect Lock**: Language mixing splits the seed and halves expansion.
- **009 Returning Viewer Bridge**: Returning viewers seed faster when format is recognisable.
- **010 Cold Audience Test**: Warm fans forgive; cold viewers decide virality.
- **014 Idea Scoring Matrix**: Score ideas before production cost is sunk.
- **020 Series Engine**: Series train seed and returning viewers; singles gamble.
- **026 Clickbait Satisfaction Line**: Promise broken = satisfaction death even with clicks.
- **053 Progress Counter**: Visible progress makes waiting tolerable.
- **054 Information Drip**: Reveal in pieces, each piece opens next question.
- **059 Satisfaction Signals**: Satisfaction per engaged view drives expansion beyond watch.
- **060 Sequel/Rework/Kill**: Data decides next video, not hope.
- **061 Named Share Trigger**: People share to a specific person, not to everyone.
- **062 Save Trigger Utility**: Saves come from future-use value.
- **064 Identity Signal**: Sharing signals who I am; give identity badge.
- **066 Loss Aversion Frame**: Losses loom larger than gains.
- **069 Relatability Mirror**: Seen-feeling drives shares more than impressed-feeling.
- **110 Weekly PDCA Review**: Systems beat motivation; review weekly with numbers.
