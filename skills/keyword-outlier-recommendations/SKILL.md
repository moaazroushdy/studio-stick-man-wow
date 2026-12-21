---
name: keyword-outlier-recommendations
description: Rank keywords, outliers, titles and tags by a published formula instead of a black-box score, keyword score 0-100 from demand, growth, niche fit and competition; outlier multiple views÷channel-median plus VPH; a declared title heuristic. Load beside search-demand at the idea and package stages when choosing between several phrases or between several titles. It does not pull the demand evidence (search-demand does) and it does not own the title phrase.
---

# Keyword and outlier ranking (ترتيب الكيورد والأوت لاير)

Two different jobs, kept apart on purpose. `skills/search-demand/` **pulls** the evidence: one dated
file, real search demand, the phrase the title leads with. This skill **ranks** several candidates
against each other with a formula you can read and argue with. It never invents a number; every
indicator carries its source and the date it was read.

**The law stays:** no script before demand evidence. A keyword is not decoration in a title; it is the
viewer's own wording of a demand that exists. An outlier is proof that demand was already paid for in
views on a channel like ours.

## Where the indicators come from, cheapest evidence first

1. **The channel's own search terms** (Analytics > Reach > YouTube search terms), demand that already
   arrived. On a young channel the number is a wording signal, not a volume; record it and move on.
2. **Outlier titles and tags in the niche**, a video that beat its channel's median is paid demand.
   Copy the wording, never the film.
3. **YouTube autocomplete**, type the seed plus a letter or a word (إزاي، ليه، العميل، غالي) and record
   the suggestions verbatim. This is the searcher's phrasing.
4. **YouTube search itself**, approximate result count, age of the newest first-page videos, and
   whether small channels are breaking through (breakable competition).
5. **Google Trends, YouTube Search filter, Egypt**, growth and seasonality; Rising/Breakout is a wave
   arriving.
6. **Comment wording**, repeated questions and objections are long-tail keywords and question titles
   already written for us.
7. **Free tiers of paid tools**, a few readable rows for relative calibration. Vendor estimates, never
   platform data. Never subscribe before the free sources are exhausted.

For every keyword record: the verbatim phrase, its source, the date, and the indicators below.

## The score: published, 0-100, an estimate

- `demand`, approximate search demand (strong autocomplete, result counts, Trends, a tool's volume;
  monthly searches >=1M approaches 100 logarithmically).
- `growth_pct`, % growth over the comparison period; becomes `clamp(50 + growth_pct/4)`, so zero growth
  scores 50.
- `competition`, strength of the first page (big recent channels = high; small or old channels = low,
  breakable).
- `niche_fit`, fit to the channel promise and the seed viewer (100 = the centre of the niche).

```
score = 0.35*demand + 0.20*growth_score + 0.30*niche_fit + 0.15*(100 - competition)
```

Bands: >=70 production priority · 55–69 strong candidate · 40–54 supporting long-tail · <40 archive.
**Calibration is explicit:** the score ranks inside our own list; it does not promise views. Re-check it
after publish against realised views, and change the weights only on evidence from >=10 films. A missing
indicator is written `uncertain` and estimated as a range, never as a fake-precise number.

Run it:

```bash
python3 skills/keyword-outlier-recommendations/scripts/keyword_score.py keywords.json --titles
echo '[{"keyword":"...","demand":80,"growth_pct":20,"competition":70,"niche_fit":95,
        "source":"autocomplete 2026-12-21"}]' | python3 skills/keyword-outlier-recommendations/scripts/keyword_score.py -
```

The built-in title templates in the script are the **Closa sales lane** ("تخسر العميل", "الحقيقة
بالأرقام"). They are a starting point, not a decision: a values or explainer film takes its title wording
from `search-demand`'s pulled phrase plus `hook-taxonomy-mandatory`, and the title tournament is scored
by hand against the packaging rules.

## Outliers: the multiple and the velocity

```
outlier_multiple = views / channel_median_views
VPH              = views / hours_since_publish
```

- >=3× is a signal, >=10× is a proven engine, >=30× is study it now.
- A multiple without VPH is half the picture: an old video can look like an outlier by accumulation.
  Record the publish date beside every multiple.
- Extract the **engine**, not the topic: what opening, what retention device, what payoff. Then rebuild
  it for our seed viewer with our own formulation.
- Paid brand catalogue views, hit-song-driven videos and award accumulations are not organic mechanism
  proof. Flag them and exclude them from the ranking.

## Overlaps, and who wins

- `skills/search-demand/`, owns the pull, the dated file, the freshness rule (a pull older than 7 days
  is not evidence) and the phrase the title leads with. **It wins** on all four. This skill reads its
  output and ranks several candidates.
- `skills/trend-idea-mining/`, owns the trend brief and its sources. It wins on where demand evidence
  comes from; this skill scores the keywords inside that brief.
- `skills/marketing-and-distribution/`, owns description, tags and the package. It wins on the package;
  this skill hands it a ranked tag list.
- `skills/viral-thumbnail-design/`, owns the thumbnail and the zero-duplication rule with the title.
- `skills/virality-score-gate/`, the film's score. A keyword score is not a film score; do not mix them.

## Bounded Hill-Climb Contract

- **Candidates:** 5–8 keyword or title candidates per film, each with a recorded source.
- **Objective (frozen first):** the published formula, plus the hard gates: the phrase must be the
  viewer's wording, the claim must be true, the title must not duplicate the thumbnail.
- **Budget:** micro = 3 candidates, 1 refinement; standard = 5–8 screened to beam 3, max 2 rounds.
- **Evidence:** the dated indicator rows and the source for each; the pull file when one exists.
- **Stop:** a clear winner above the band, or two rounds with no movement.
- **Ledger:** predicted keyword/title score against realised multiple, per film, in the calibration log.
