# Calibration log: predicted vs real

The analyzer predicts; reality grades it. One row per published film, filled from analytics only.

| Date | Film (link) | BEFORE | AFTER | Interval | Views 48h | Stayed/VVSA | APV | Subs + | Shares | Verdict vs reality | Lesson appended to |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---|---|
| _example row, from the source library, not this repo's lane_ | Youssef healing film, @ClosaEG (published) | 64.1 | 74.4 | 68.4–80.4 | fill from Studio | | | | | pending measurement |, |

## Rules

- Fill 48 h and 7 d from Studio analytics. **Below 500 views, write "below sample floor, no conclusion"**
  and leave the weights alone. 500–2,000 is a weak signal; above 2,000 is readable.
- Never fake a row, never back-fill from memory, never round a score up to match the outcome.
- If AFTER >=75 but stayed <50% twice on the same format, the hook/retention weights are suspect: propose
  a change with those two rows as evidence, one lever at a time, and record the change here.
- If a film below 60 was published by owner order, record the outcome honestly. An override is data, not
  an error to hide.
- The score interval matters more than the point: a result inside the interval is not evidence of
  anything except that the interval was honest.
- What the score cannot see stays visible in this log's notes column: a lane rule broken, a promise not
  paid, a thumbnail that lied. Those are the failures the number will never catch.
