# Rules written as prose, not as thresholds

The threshold file is counted and quoted as the number of thresholds the gate holds. On 1 January 2027 seven rules were moved out of it for having no reader in either repo. Six of them came back the same day: the file already carried their provenance (`[أمر مستخدم]`, `[owner order 2026-12-21]`), and a rule the owner ordered is a rule whether or not code reads it yet. The missing reader was the code's gap, not the rule's.

The count went 156 -> 149 -> 155. What is left here is the one rule with no owner order behind it and no reader in either repo.

| rule | value | skill | the rule as written | why it is prose |
|---|---|---|---|---|
| `gate.max_vo_speed_ratio` | 1.08 x | voice-and-captions-sync | [house, unproven 2027-01-01: no check in either repo reads this rule, and none of our films carries a voice track (film7 declares voice: null), so it cannot refuse anything today.] Never speed up spoken voiceover past 1.08x to force fit a visual beat. | No check reads it and no film of ours carries a voice track (film7 declares voice: null), so as a threshold it can refuse nothing. It becomes a threshold again the day a lane ships speech and a check measures the delivered rate against the source's. |

## The six that came back, and the check that reads each one

| rule | owner source | what reads it now |
|---|---|---|
| `closa.max_still_s` | storytelling-explainer-video `docs/OWNER-FEEDBACK-LEDGER.md` row 1 (2026-12-17, "No still scene >2s"); `templates/event-ledger.md` ("largest gap between two events ... must be <=2.0"); voice note 8 Dec 2026 | `gate.py`, on a film whose plan declares `channel: closa`: the mg lane's own still measure where that lane took one (mg1: 0.83 s), the film's moving-area measure otherwise. The moving-area number is printed beside the verdict and does not decide where the lane measured, because it moves with the render box - mg1 read 1.93 s on one box and 2.13 s on another from the same spec. The mg lane is stricter still (`mg.max_static_s` = 1.5 s). |
| `closa.motion_reset_s` | same three sources | Twice: the mg lane asks every scene (`mg.max_event_gap_s` = 2.0, mg1 largest gap 1.6 s), and `gate.py` asks a `channel: closa` film, reading the mg lane's per-scene number where that lane measured it. |
| `camera_move.declared_per_shot` | owner order 2026-12-21 | Human QC, marked `[declared, QC-enforced]`: the reviewer confirms the camera block on every shot; the skill says so where it states the rule. The mg lane's lint asks the same question of mg scenes only (6 of 6 on mg1). |
| `montage.sync_max_ms` | owner order 2026-12-21 | Human QC, marked `[declared, QC-enforced]`: the editor checks sync against the EDL and the reviewer confirms it. No film we hold ships an EDL yet. |
| `character.beauty_rubric_min_axis` | owner order 2026-12-17 | Human QC, marked `[declared, QC-enforced]`: the reviewer scores the rubric from rendered art and records it; an unscored character is not approved. This is the owner's taste rule, so it is the one that gets a recorded score first. |
| `cast.trait_hair_sheet_required` | owner order 2026-12-21 | Human QC, marked `[declared, QC-enforced]`: the reviewer confirms the sheets and the lineup before start-frame approval. |

**The marker, and the rule that ends this argument (main, 1 Jan 2027):** no rule sits in `skills/gate_rules.src.json` without one of two things - a reader in code, or the marker `[declared, QC-enforced]` with the skill stating the same human review step. A document that reads like an automated threshold while nothing enforces it is worse than no rule at all.
