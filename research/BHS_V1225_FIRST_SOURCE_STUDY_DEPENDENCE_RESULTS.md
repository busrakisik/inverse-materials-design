# BHS V12.25 — First Actual 50-Study Physical Buckling Error Dependence Audit

**12 December 2026. FIRST original source grouping run `48953035375`, SUCCESS with 43/43 software/source checks.** This is a post-V12.24 exploratory *dependence and study-heterogeneity audit*, NOT new independent physical experiment or an out-of-study test of trained probabilistic BHS models.

## Original publication grouping now authenticated

Bristol `CFS_BCDatabase.V3` author's official April 2025 manual **explicitly defines `Test_ID` as `source-article index` then `within-publication specimen number`**, using examples `3-1` and `1_1`. The database describes 50 source publications (not 1,194 independent research studies). This meaning was verified before the first group-specific numeric read and fixed in `research/BHS_V1225_FROZEN_STUDY_PROVENANCE_AND_GROUPED_MECHANICS.md` Git blob `c7b01aea66b7894d40d334f01203558fb200bfb2`.

The source-group reader accepts only one explicit source-index separator, checks original author file SHA256 and all raw `Test_ID` uniqueness, and **independently confirms precisely 50 actual source study identifiers** across all 1,194 specimens. Study sizes range **4–59 specimens** (median **18.5**). No source paper identifier, individual specimen row, exact test label or proprietary author data included in public evidence; aggregate-only result.

## Why the previous pooled 86–87% "accuracy" was misleading

The 1,194 authored original physical mode codes comprise 150 pure GLOBAL, 448 pure SECTIONAL and 596 mixed/other. The V12.24 physical onset comparison was frozen before case-by-case author elastic loads were read but AFTER label histogram, so retrospective and exploratory, **not independent blind model evaluation**. One group's repeated coupons, machining, fixture convention, source reporting and mode labeling potentially couple all its rows.

Only **16/50 source studies** include original GLOBAL cases for which the fixed `Pcre` vs `P(crl,crd)` rule generated a non-abstained global prediction. Study-unweighted and specimen-weighted global-mode correct fractions remain low:

| Fixed author-computed elastic onset rule | Specimen-weighted correct among decided GLOBAL | Equal-weight per original source study with decided GLOBAL | Studies with ≥1 wrongly classified GLOBAL |
| --- | ---: | ---: | ---: |
| Single-section `P(crl,crd)_s` | `68/148 = 45.9459%` | `43.2870%` | **11** |
| Built-up section `P(crl,crd)_b` | `71/145 = 48.9655%` | `47.9745%` | **10** |

Absolute original globally reported error counts stay **80** and **74**, unchanged from V12.24. **48 of the original 80 (60%)** primary GLOBAL failures and **48 of original 74 (64.865%)** secondary GLOBAL failures occur in the THREE source studies with the largest numbers of such errors in each variant. Those are descriptive post-result error concentration measures, not evidence that any particular author study's experiments were flawed.

A fixed fivefold *source-disjoint allocation protocol* was structurally created: sorted official source indices, round-robin ten whole studies per fold, no study overlaps. Actual fold source sample totals: **234, 177, 251, 248, 284**. Original physical class composition differs enormously across folds: original GLOBAL totals **8, 16, 11, 63, 52** respectively, while original SECTIONAL totals **79, 51, 112, 106, 100** and mixed/other totals **147, 110, 128, 79, 132**. Hence plain random specimen-level splits or even a naive single fivefold average would hide strong source and mode composition shift. **No model fitted or evaluated in these folds**; they are source-blocking structural inventory, not untouched validation.

## What did we learn, and what remains unknown?

**Verified**: source-study identities exist and are independently recoverable, preventing inadvertent train/test overlap; source-dependent global-mode weakness persists after equal source weighting, and global-mode failures are concentrated across a minority of author studies. The author physical mode labels are compiled from literature, not directly reverified by BHS from raw specimen videos. Authors' `Pcre`, `P(crl,crd)_s` and `P(crl,crd)_b` are post-compilation CUFSM calculations that have **not been proven to have been available at the actual historic decision time**. Source E and Fy come from per-study material coupons, and their chronology is also not proven.

**Not inferred**: a physical causal explanation for these discrepancies, calibrated physical mechanism posterior odds, a trained source-generalizable model, independent out-of-lab accuracy, a full BHS policy experiment or a prospective BHS–GP/RF result. A small sample of source studies with global failure also means the evidence for generalization remains limited.

## Original reproducibility anchors

- First successful CI: `https://github.com/busrakisik/inverse-materials-design/actions/runs/48953035375`. New V12.25 group parser tests 11, plus original B0 14/B1 9/B2 9 = **43/43**.
- All four original Bristol CSV source hashes are unchanged and source bytes revalidated against V12.24 exact hash pins.
- First aggregate `bhs_v1225_first_study_grouped_physical_diagnostic.json` generated and uploaded as GitHub Actions artifact ID `16607593324`, original JSON SHA-256 **`4154df1831d29eda010845934fa759a981159bacbd95d5063f33baf0461bf36f`**. Do not overwrite this original artifact even if rerun on another computer.
- Original V12.24 source-specific physical error counts, original GP v11 advantage over old BHS kernel portfolio, V12.21 synthetic conditional null and V12.22 12,448 of 12,705 neither-signature cases are retained.

## Next source-physics step, explicitly exploratory

Investigate whether originally reported effective member slenderness `KL/rb`, source `BC` boundary setting and section category `Sections_Category` are associated with global elastic onset screening errors, under a separately fixed stratification rule. This is a **post-error audit**, not an independent prediction or mechanistic causal identification. Future genuine Bayesian physical rival likelihood validation needs study-disjoint external cohorts, original image evidence or prospective measurements, and independently timed physical inputs.

**Decision:** Original-source group provenance and physical failure heterogeneity documented; `GROUP_LEAKAGE_PROTECTION_GO`, `NEW_BLIND_PHYSICAL_DISCOVERY_SUPERIORITY_NO_GO`.
