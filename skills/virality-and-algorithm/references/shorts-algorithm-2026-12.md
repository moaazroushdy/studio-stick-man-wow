# Shorts algorithm patch, applied 2026-12-11

Source: `shorts-algorithm-2026-12-11`, prepared by the research task from `AUDIT.md`. Basis in the patch's own words:
"AUDIT.md in this folder. Every rule below carries the source that decided it and the date that source carries."

Applied to this tree by mapping the published skill names onto the ones here:
marketing-distribution to marketing-and-distribution, virality to virality-and-algorithm,
hook to story-and-hook, and packaging to marketing-and-distribution because this tree has no
packaging skill and packaging rules live there.

## The seven rules, and where each landed

- `marketing-distribution/L-originality` -> applied to marketing-and-distribution
- `marketing-distribution/L-seed-test` -> applied to marketing-and-distribution
- `virality/L-metric-names` -> applied to virality-and-algorithm
- `virality/L-no-loops` -> applied to virality-and-algorithm
- `packaging/L-shorts-cover` -> applied to marketing-and-distribution
- `hook/L-not-1.5` -> applied to story-and-hook
- `virality/L-no-cadence` -> applied to virality-and-algorithm

## The eight refusals

These were checked and refused, and they stay refused. Re-adding one because it sounds plausible is
how a library fills with folklore.

1. **Three named stages with a trigger each, 75/54 percent stayed bars, seed size, 22 to 45 second completion band**
   Refused because: No primary source. The numbers repeat only across marketing pages citing each other. YouTube publishes no weights, thresholds or targets.
2. **1.5 second hook window**
   Refused because: No platform number. Traces to ad research. Our 0.0 to 0.5 s gate is stricter and measurable.
3. **A visual reset every couple of seconds**
   Refused because: No source, and the one controlled experiment found the opposite effect on completion.
4. **Engineer comments, shares and replays; Shorts earn 31 percent of long-form comments per view**
   Refused because: Comments are not a film-side lever; the 31 percent figure is a third-party census of 1.47M channels, not a YouTube number; loops are excluded from engaged views.
5. **Best upload times and posting frequency**
   Refused because: Contradicted by YouTube's Shorts product lead: no time-of-day priority and no upload threshold.
6. **Clone an outlier three to five ways; repost a Short that failed**
   Refused because: Contradicted by the same interview (spam risk) and by the 1 October 2026 originality change.
7. **A/B test Shorts thumbnails**
   Refused because: The feature does not exist for Shorts.
8. **The deck's seed-test meter and hook decision clock**
   Refused because: The deck's own inventions drawn to look like mechanism. Quoting them would launder them.

## The one sentence that had to be corrected

The first audit said the marketing pages agree with each other. They do not: they contradict each
other, quoting 1.5 s, 2 s, 3 s and a claim that the first two seconds decide 80 percent of
performance - four windows, none with a sample, a date or a method. The corrected reason is the one
recorded above and in the library entry: the sources disagree with each other, which is a better
reason to hold the line than agreement would have been.

## Effect on the library

Recorded in `skills/CHANGELOG.md` with the content sha256 before and after.
