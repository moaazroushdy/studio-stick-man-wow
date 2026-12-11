# How a Short is judged

The only metric that matters for a short film is **the share of people who kept watching past the
first seconds** — the platform reports it as the split between viewers who watched and viewers who
swiped away. Likes, comments and saves follow that number; they do not cause it.

## 1. What we do not have

We do not have our own measured thresholds. The figures commonly quoted for this split (a floor
below which a short dies, a band in which it spreads) come from outside surveys and are
**unverified**. They are not written into any gate threshold and must not be quoted to him as fact.

## 2. What we do instead

1. **Predict, then measure.** Before publishing, write the pre-publish score and a blind prediction
   into `RETRO_LOG` (`success-factors/references/retro-loop.md`).
2. **Read the split at 3 days**, from the platform's own screen, with the read time recorded beside
   it.
3. **Only then** compare our number to the borrowed bands, and record whether the band held for our
   audience. After three films we will have a house threshold measured on his own channel; until
   then any threshold is someone else's.

## 3. The two things a short can control

- **The first two seconds.** A swipe is decided there, and nothing after it can recover the viewer.
- **The last half second.** It decides whether the viewer starts again, and a rewatch is the only
  honest loop.

Everything else — length, music, caption style — is downstream of those two.

## 4. Reporting rule

A view count moves. Every number that reaches him carries the time it was read. What we cannot see
(retention curves, click-through, the platform's internal distribution) we say we cannot see,
rather than estimating it.
