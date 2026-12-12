# BHS V12.25 B1 — First Real Source-Grouped Slenderness and Boundary Diagnostic

**12 December 2026. Exploratory physical mechanism-adequacy diagnostics, not a source-independent validation, causal estimate or full BHS demonstration.** Initial source B0 study grouping and first failure concentration were inspected before selecting the physical-covariate diagnostic, and B1 source-cohort thresholds and exact fields were subsequently frozen **before inspecting per-case original `KL/rb`, `BC` or `Sections_Category` values**.

## 1. Provenance and first numerical result

Official University of Bristol original CFS_BCDatabase.V3 under Non-Commercial Government Licence, original SHA-256 pinned across all four CSV files in prior V12.24 records, source DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`.

First B0 50-source-study cohort protocol `research/BHS_V1225_FROZEN_STUDY_PROVENANCE_AND_GROUPED_MECHANICS.md` Git blob `c7b01aea66b7894d40d334f01203558fb200bfb2` was fixed before reading grouped source data. First B0 run `48953035375` succeeded **43/43** tests, found 1,194 samples from 50 papers, group sizes 4–59, study-disjoint fivefold source-only planned partition (fold sample totals 234,177,251,248,284), and historical source global errors concentrated in 11/10 studies for single-section/built-up models. First B0 JSON SHA256 `4154df1831d29eda010845934fa759a981159bacbd95d5063f33baf0461bf36f`.

B1 physical covariates fixed *post-B0 outcome, but prior to covariate values*: `research/BHS_V1225_B1_FROZEN_SLENDERNESS_BOUNDARY_SOURCE_COHORTS.md` Git blob `58a1bb4e48aee0c77c930c025cedbf118f017da3`. It predeclares source `KL/rb` bands **below 50 / 50–below 100 / 100+**, exact author boundary `BC` codes, and `Sections_Category` codes, retaining original reported source *pure GLOBAL* mechanisms and the frozen V12.24 2% near-tie abstention rules. No source-driven threshold learning or model fitting.

First B1 original real physical source run `48953319466`, `https://github.com/busrakisik/inverse-materials-design/actions/runs/48953319466`, **SUCCESS 54/54 synthetic/source tests** (B1 11, source group B0 11, earlier physical B0 14, original modes B1 9 and onset B2 9). All four original source bytes re-fetched and SHA-256 reverified before original data read. The original first B0 JSON exactly re-generated SHA256 `4154df1831d29eda010845934fa759a981159bacbd95d5063f33baf0461bf36f`. First B1 anonymous aggregated result `runs/bhs_v1225_b1_first_real_slenderness_boundary_strata.json`, SHA256 **`734ca42e98bfea9466f8ce203031ee65784580e515aeae29df4165e5397147bb`**, GitHub artifact ID `16608340006` (archive contains two anonymous aggregate JSON files and no original source specimen rows).

**The B1 study is motivated by prior observed errors and is not independently blinded or confirmatory.**

## 2. Frozen empirical result: original GLOBAL reported failure subset

The author observed `Failure Mode` contains **150 pure GLOBAL** specimens (exact codes `F`, `F[trailing space]`) from 50 source studies. Original `KL/rb` is the documented effective column slenderness for original geometry/boundary conditions; do not confuse it with a calibrated physical likelihood or an independently tested material response.

| Fixed source `KL/rb` | Original globally labeled n | Independent studies in cohort | Single-section correct / decided | Built-up-section correct / decided |
| --- | ---: | ---: | ---: | ---: |
| `0<x<50` | **29** | 4 | **1/29 = 3.45%** | **1/29 = 3.45%** |
| `50<=x<100` | **48** | 9 | **26/46 = 56.52%** | **27/46 = 58.70%** |
| `x>=100` | **73** | 8 | **41/73 = 56.16%** | **43/70 = 61.43%** |

Source invalid/missing slenderness count **0** among pure GLOBAL. Original primary wrongly predicted global outcomes remain 28 + 20 + 32 = **80**; secondary 28 +19 +27=**74**. Near-equal abstentions fixed primary 2, secondary 5; **no previously unfavorable result improved via post-hoc threshold selection.**

This striking LOW-Lambda discrepancy is an **exploratory observational link** between recorded member slenderness and a *simple pre-fixed elastic-onset heuristic's disagreement with original ultimate failure mode labels*. **It does not establish that low slenderness causes any specific real buckling mechanism, or that the source original labels are independently confirmed from images.** Only 4 distinct source studies contain the 29 low-slenderness global specimens, so source paper confounding remains possible.

## 3. Other physical source covariates (do not invent mechanical interpretations)

**Exact reported boundary conditions** (not mapped into inferred fixture stiffness):
- `Fixed`: n=6 from **3** studies, single correct 4/6 and built-up 5/6.
- `Pinned`: n=134 from **11** studies, single correct 62/134 and built-up 64/131 (built-up three 2%-tie abstentions).
- `Semi-Fixed`: n=10 from **2** studies, single correct 2/8, built-up correct 2/8 (both two near-ties). Small groups and source confounding preclude a general fixture conclusion.

**Exact reported section types**:
- `Closed`: n=87 from **10** studies, single 41/87 and built-up 44/84 (three built-up 2%-tie abstentions).
- `Open`: n=45 from **5** studies, single 27/43 and built-up 27/43 (two near-ties in each variant).
- `Half-Closed`: n=18 from **ONE study**, single 0/18 and built-up 0/18. This is a one-study observation, **not evidence that all half-closed columns universally fail the elastic comparison.**

## 4. Limits and the next needed physical causality check

The source study itself compiled 1,194 physical tests from 50 publications. Per-study `E` and `Fy` material tests may not establish exact historic pre-test decision-time information; `Pcre` and sectional critical elastic loads are author-calculated CUFSM estimates assembled after reading old experiments. The original `Failure Mode` label is literature-compiled, not reverified independent synchronized deformation imaging. Published category regroupings used DSM *predictions*, so derived categories cannot serve as independent ground truth. Source original 596 interactive/mixed observed failure modes remain excluded only from this specifically pure-global conditional question, not deleted.

Our finding motivates a **within-source-study overlap** check for low vs high original GLOBAL specimens (and shared boundary/section conditions), to determine whether slenderness patterns can be separated even descriptively from original study selection. If few or no studies provide both regimes, the pooled correlation is **not identifiable as a within-study physical effect**. Any further comparison is post-result exploratory; it cannot be promoted to an independent test.

No original source data were redistributed, no new raw test rows generated, no BHS calibrated physical posterior, experiment policy, GP/RF fair equal-budget comparison or superiority claim. The historical V11 old kernel underperformance, V12.21 zero conditional synthetic benefit and V12.22 original no-go evidence remain preserved.

**Decision: `REAL_PHYSICAL_SOURCE_ASSOCIATION_OBSERVED`, `MECHANISM_CAUSAL_IDENTIFICATION_AND_BHS_DISCOVERY_GAIN_NOT_VERIFIED`.**
