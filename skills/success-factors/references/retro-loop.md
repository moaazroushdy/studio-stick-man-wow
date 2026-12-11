# The retro loop

A rubric that never learns is just a taste. Every film gets a retro entry, and every proposed rule
change must survive an audit against the films already made.

## 1. RETRO_LOG

One row per film, written before publishing and completed after:

```markdown
| Film | Pre-publish score (n/100) | Blind prediction | Actual at 3 days | Rule changed |
|---|---|---|---|---|
| film7-en | | "holds, low spread" | | |
```

- **Pre-publish score** comes from `qa-gate` scoring the hundred factors on the encoded file.
- **Blind prediction** is written before the film goes anywhere: what the film will do, in the
  language of the split (holds / spreads / dies), with one sentence of why.
- **Actual at 3 days** is read from the platform's own screen, with the read time.
- **Rule changed** names the rule the result changed, or says none.

A prediction made after the result is not a prediction. If a film never publishes, the row says so.

## 2. The rubric audit

Before any new rule is adopted:

1. Apply the rule to the last three films we made, on paper.
2. If the rule would have failed a film that worked, the rule is wrong or its scope is too wide.
3. If the rule would have passed a film that failed, the rule does not test what it claims.
4. If the rule is right but the films predate the evidence, write the scope narrow enough that the
   old films are outside it, and say why.

Record the audit result in the CHANGELOG next to the rule.

## 3. What a lesson needs to enter the library

- A measured source (a film we opened and measured, or our own encode) **and** a number.
- A scope: which lane, which length, which style.
- The audit above, if it changes a threshold.

Craft from other people's repos and surveys enters as skill guidance, clearly attributed, with no
number attached. It never enters as a numbered lesson pretending to be teardown evidence.
