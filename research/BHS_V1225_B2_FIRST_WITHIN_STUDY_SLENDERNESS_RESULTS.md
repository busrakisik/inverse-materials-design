# BHS V12.25 B2 — First Within-Original-Study Low/High Physical Slenderness Identifiability Result

**12 December 2026. Retrospective SOURCE MATCHING ONLY.** B2 protocol was frozen **after** observing V12.25 B1 low-slenderness model errors and before analyzing original source study × low/high overlap. This is explicitly after-the-fact exploratory work; results are NOT a blind physical replication, randomized treatment, calibrated Bayesian likelihood or full BHS GP/RF comparison.

## Mechanic source provenance and frozen question

In Bristol CFS_BCDatabase.V3, DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`, the authors document 1,194 physical compression experiments drawn from 50 source studies, with `Test_ID` encoding original paper index and within-paper specimen. The V12.25 B0 group check verified precisely 50 genuine source IDs, under original fixed SHA-256 of all four university CSV files. Prior B1 result verified 150 original reported pure GLOBAL cases (29 `0<KL/rb<50`, 48 `50<=KL/rb<100`, 73 `KL/rb>=100`) and low-slenderness correct fraction **1/29** vs high **41/73** primary single-section, **43/70** secondary built-up. The B1 comparison was predeclared only after observing B0 global misclassification concentration.

**B2 follow-up predeclared:** count original research studies which contain both LOW `KL/rb<50` and HIGH `KL/rb>=100` pure GLOBAL reported failure cases, then check the stricter same original source **AND same `BC` condition AND same `Sections_Category`**. Compare only frozen elastic-onset threshold predictions without fitting or changing any 2% tie criterion. All 150 pure GLOBAL and all 1,194 source cases remain accounted. Original B0 study-error, B1 fixed cohorts, V12.24 unfavorable global mechanism false negatives and V11 former kernel deficit remain unchanged.

Frozen B2 protocol `research/BHS_V1225_B2_FROZEN_WITHIN_STUDY_SLENDERNESS_GATE.md` Git blob `3e3e8d804cfd5afd77f7a93c9fdee8570ca46e5d`.

## FIRST actual author-source result

GitHub Actions first B2 run `48953559058` at `https://github.com/busrakisik/inverse-materials-design/actions/runs/48953559058`, **SUCCESS 62/62 unit/source checks** (B2 8, B1 covariate 11, source-study 11, previous B2 elastic 9, previous B1 original modes 9, physical source intake 14), exact original four source CSV hash identities and no raw rows redistributed.

- Original **only 2/50 source publications** contain **both** LOW and HIGH `KL/rb` pure GLOBAL cases.
- Both of those 2 original source publications also have eligible low-versus-high records under the **same reported boundary condition and same reported source section category**.
- In total across these 2 matched original source groups and identical source BC/section cells: **8 low-slenderness global cases**, of which **1** agrees with source-authored elastic onset prediction; **25 high-slenderness global cases**, of which **all 25** agree with that prediction. This matched grouping result is **identical** under author single-section and built-up-section formulations; their computed 2% near-tie abstentions in the paired groups are zero.
- Unweighted **per-source-study** mean (high correct share minus low correct share) is **+0.50** on these two sources, whereas simple pooled correct shares differ by `100%-12.5%=87.5 percentage points`; these estimands are different and MUST NOT be interchanged. With only two source studies, neither can be treated as a stable physical mechanism effect.
- Other 48 source papers cannot contribute to the strict low/high within-publication test. Original B1 evidence of 29 low and 73 high global specimens remains unchanged; B2 matched 33 samples is a much smaller, **selected overlap subset**. Matching the same source and reported BC/section does NOT match material yield, coupon chronology, geometry thickness, residual stresses, imperfections, joint stiffness, specimen length distribution or test procedure; the sample was not randomized.
- There is **NO independent causal identification** of slenderness effect. Even within those two publications, different low/high geometries and manufacturing/setup details could explain any divergence, and the observations' original physical failure mode codes remain compiled literature rather than independently inspected original deformation imaging.

First authored B2 summary JSON `bhs_v1225_b2_first_original_study_low_high_overlap.json`, SHA-256 `51b91f555ee9c176fbcfa31e5b40a1ef3a7808069f92d9e9ba4b95281cb1830e`, GitHub artifact ID `16608031172` (also contains original first B0 and B1 anonymous aggregate JSONs, not original individual source data).

## Scientific interpretation / next controlled steps

The simple linear-elastic earliest-buckling-onset ordering systematically disagrees with original physically observed ultimate GLOBAL failures at low recorded slenderness in the retrospective source dataset. Source grouping does NOT eliminate the pattern: a within-study, same BC and coarse section category contrast exists in two independent studies, but sample size and uncontrolled within-study factors preclude attributing discrepancy to slenderness itself. This is genuinely more informative source-based physical model falsification than a 1,194-row pooled accuracy calculation, not proof that the BHS model correctly diagnosed buckling mechanisms.

Critical next step before meaningful quantitative posterior evidence: independently reconstruct a physically justified *mechanism likelihood* with source-specific material coupons and calibrated measurement error, verify original test onset and sources' per-specimen mechanism images, and obtain separate group-held-out **unseen** real physical tests rather than reusing source records already inspected during B0–B2. The source-computed `Pcre` / sectional critical eigenvalues are not verified as pre-test available, and old physical data do not provide unperformed counterfactual measurements. Therefore no experimentally validated full BHS discovery policy or new equal-budget GP/RF comparative performance exists.

V11 GP–ARD EI 7.363 J, RF–UCB 8.983 J vs old BHS kernel portfolio 9.368 J, V12.21 null synthetic adaptive advantage and V12.22 12,448 source no-signature cases remain unchanged.

**Decision: `WITHIN_ORIGINAL_STUDY_PHYSICAL_CONTRAST_OBSERVABLE_BUT_NOT_CAUSALLY_IDENTIFIED`; `CALIBRATED_PHYSICAL_HYPOTHESIS_AND_FAIR_POLICY_BENCHMARK_NO_GO`.**
