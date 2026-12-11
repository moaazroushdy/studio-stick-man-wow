---
name: qa-gate
description: The last gate before a film goes to the client. Load it before every delivery and after any change to a film. It runs the measured checks on the encoded file, records the review, and refuses to sign a gate that was not actually checked.
---
# QA gate
The gate is not a formality and not a summary of intent. It reads the encoded file. A gate with no evidence is reported as unchecked, and an unchecked gate is a fail.
Contributes to studio-standard: gate G5 and the delivery line of every other gate.
## 1. Run these, in this order
- [qa-gate] A mined candidate's LLM score (0-100) ranks candidates only; it is never a gate input and never a substitute for a measured profile. (source: ai-shorts-gen, 2026-12-11)
