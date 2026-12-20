---
name: product-3d-modeling
description: Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection (CAD lathe vs TRELLIS scan + decal), anisotropic ratio correction, decal surgery, PBR separation, and the automated qc_3d.py gate. Load it before any product 3D job.
---
# Product 3D modeling

A product file is judged against the real product, not against the
previous render. Geometry must match the photos; label text must be
legible at normal preview size. A scan alone is never the final label,
and a code approximation is never the final geometry after the user
rejects it once.

## 1. Measurement-first axiom

Never touch geometry before logging, from the photos or the user:

- Base diameter, cap height as % of total height, neck groove
  radius and y, label band `[y_min, y_max]`, exact hex colours,
  cap rib count, and the true aspect ratio (height / max width).
- Mepapple reference (verified 2026-12-09): body radius 3.12 cm, cap
  radius 3.085 cm, cap height 3.20 cm (26.7%), neck groove 2.86 cm at
  y 8.47 cm, label band y 1.80–7.73 cm, red `#DA0403`, blue `#09246A`,
  96 cap ribs, true H/W ~1.90. Use 1 unit = 1 cm, Y-up, origin at
  base centre.
- Check every build's bounding-box H/D against the logged ratio
  before any texture work. The QC gate refuses beyond ±2%.

## 2. Engine selection protocol (strict branching)

- **Branch A — CAD lathe / revolve.** For rotationally symmetric
  packaging (round bottles, jars, cans): extract the 2D silhouette
  spline from the front photo and lathe it 360° procedurally
  (trimesh / scipy). Zero GPU, ~2 seconds, 100% geometric
  perfection, perfectly even cap ribs, UV pre-mapped 0..1 for the
  decal. Prefer this branch whenever the silhouette is a surface of
  revolution — do not scan what can be lathed.
- **Branch B — TRELLIS scan + decal wrap.** For complex /
  non-cylindrical shapes or organic caps: TRELLIS-image-large on
  Colab T4 (seed 42, sparse steps 20 cfg 8.5, slat steps 20 cfg 3.5,
  simplify 0.90, texture 2048). Then always overlay the real-label
  decal (§4) — the baked texture is pseudo-text, never the label.
- **Hard rule on procedural rejection.** If the user rejects a
  procedural approximation as inaccurate, NEVER attempt another
  procedural tweak. Switch immediately to Branch B (Colab scan) +
  decal pass. A third procedural version is not a fix, it is a
  repeat of the rejected approach.

## 3. Anisotropic ratio correction law

Image-to-3D scans inherit squat camera distortion (TRELLIS Mepapple
measured 1.714 vs real 1.90). Do not rescan. Correct with one
anisotropic scale — **on the axis that disagrees with the photo
measurements (§1)**, not blindly on Y:

- Height already verified correct and the body too fat (Mepapple v4:
  height 12.0 cm correct, body radius 3.45 cm vs real 3.12 cm) → scale
  X/Z: `sx = (height / target_ratio) / current_width`, vertices about
  the centre axis. v5 proof: 0.902 → 12.0 × 6.316 cm, ratio 1.900,
  body radius 3.11 cm, decal circumference 19.84 cm (real ≈ 19.6 cm).
- Diameter verified correct and the height short → scale Y:
  `scale_y = target_h_w / current_h_w`, diameter untouched.
- Stretching the wrong axis fixes the ratio while breaking a real
  dimension (Y-stretch on Mepapple would have made a 13.3 cm bottle).
  Apply before the decal pass, and re-verify with `qc_3d.py`.

Build hygiene: never zip `scene.dump()` with `scene.geometry.keys()`
— dump order does not match dict order and swaps geometry names.
Iterate `scene.geometry.items()` directly (v4's node transforms are
identity, so stored vertices are world-space).

## 4. Decal layering and anti-ghost surgery

- TRELLIS baked label text is strictly pseudo-text. Always overlay
  a clean open-cylinder decal shell: radius = body radius + 0.05 cm,
  extending 0.15 cm past the baked band top/bottom so no pseudo-text
  peeks out. Geometry stays untouched during a texture pass.
- **Text surgery fill rule.** To erase or modify text lines on a
  decal without reflowing, sample the surrounding colour with strict
  median filtering (for pure red: `G < 10, B < 10`). Never use a flat
  solid-colour fill — it leaves a visible patch and a pink fringe.
- **Bright pixel gate.** Audit every erase zone with
  `np.sum((r > 200) & (g > 150) & (b > 150)) == 0`. Zero white
  fringe pixels allowed. A loose red definition (G<40, B<40) dragged
  pink anti-alias fringe into the v4 intermediate fill (424 bright
  px EN, 136 AR); the strict rule brought it to 0 under every
  definition tried.
- Keep source photos and clean renders beside the model so the next
  fix can reuse them. Version every iteration (v1–v4) with README +
  previews; never overwrite a delivered version.

## 5. PBR material separation

Bottle glass/plastic, aluminium seal, paper decal, and ribbed
plastic caps must define distinct glTF/GLB PBR properties
(`metallicFactor`, `roughnessFactor`). Never leave the whole model
at one default uniform grey/specular — that is the grey-plastic
shine the user reads as "disgusting". The QC gate refuses a model
with fewer than 2 distinct roughness values across materials.

## 6. Account and cloud gate

Check model-sharing permissions before promising a download. A share
page with no native export control lives in the owner's private
workspace — do not attempt browser-side signed-URL extraction. The
only routes are signing in as the owner account or an API key from
that account. Do not pay for anything.

## 7. Frozen Colab environment (4 hours -> 3 minutes)

The 4h18m TRELLIS setup cost was rebuilding `nvdiffrast`, `kaolin`
and `diff-gaussian-rasterization` from source every run. After
building the environment once on Colab, tar the env folder and
upload it to Google Drive (`trellis_env.tar.gz`). Later runs download
and extract it in ~180 seconds instead of rebuilding. Document the
tarball path in the job README; a run that rebuilds from scratch
without a reason is a wasted run. (The tarball itself can only be
built inside a Colab session, not from this VM.)

## 8. Automated QC gate

Every model passes `build/qc_3d.py` before delivery:

```bash
python3 build/qc_3d.py path/to/model.glb --target-ratio 1.90 --label-y 1.95 7.70 --check-seams
```

It verifies bounding-box ratio (±2%), renders 8-angle stills
(0°–315°) plus a contact sheet, checks designated erase zones for
ghost pixels (0 allowed), and checks PBR distinctness. It exits
non-zero on any failure with a numerical delta report. A model the
gate refuses is not delivered; the fix belongs in the skill or the
build script, then rebuild and re-gate.

## Lessons from teardowns

- [measurement] Log every dimension from the photos before any geometry; a build checked against the real H/W ratio (1.90) catches a squat scan (1.74) before texture work starts. (source: mepapple-v4, 2026-12-11)
- [engine] A procedural GLB can be dimensionally exact and still be rejected as inaccurate; after one rejection, switch to a scan plus decal instead of tweaking the approximation. (source: mepapple-v2, 2026-12-10)
- [decal] TRELLIS baked text is pseudo-text; a real-photo decal shell (radius +0.05 cm, 0.15 cm past the baked band) is what makes front and back labels legible. (source: mepapple-v2, 2026-12-10)
- [surgery] Erasing label text with strict saturated-red medians (G<10, B<10) cloned from surrounding photo-red leaves 0 bright pixels; a loose definition (G<40, B<40) leaves a pink ghost. (source: mepapple-v4, 2026-12-11)
- [ratio] A rotationally symmetric scan is fixed with one anisotropic Y scale (target/current ratio); diameter untouched, no rescan needed. (source: mepapple-v4, 2026-12-11)
- [account] A shared model page with no download control means the file lives in the owner's workspace; check ownership before promising a download. (source: meshy-mrc9gp, 2026-12-10)
- [box] A six-face box builds cleanly from one dewarped clean render plus phone photos for narrow faces; barcode is bars only, never invented digits. (source: mepatendo-box, 2026-12-10)

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../bounded-hill-climbing/SKILL.md). Apply them to **product-3d-modeling** — Enterprise 3D product modeling for supplement packaging and rotationally symmetric products: measurement-first, engine selection CAD lathe vs TRELLIS scan + decal, anisotropic ratio correction, decal surgery, PBR separat
- **Candidates:** generate diverse model/feature candidates differing by data source, feature set, model family, blend, calibration, and explanation; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** unseen accuracy 40, interval calibration 20, robustness 15, explanation/completeness 15, latency/cost 10.
- **Hard gates:** no leakage; time/unseen split; asking vs executed data labelled; uncertainty shown; lawful data use.
- **Evidence:** holdout/time-split metrics, error slices, calibration/coverage, latency and completeness checks; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** verify current-price accuracy and explanation in the real user flow; then run the repo final-whole climb before ship/publish.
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
