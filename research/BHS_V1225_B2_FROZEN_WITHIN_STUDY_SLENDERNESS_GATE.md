# BHS V12.25 B2 — Frozen within-original-study physical slenderness identifiability gate

**12 December 2026. PRE first original per-study overlap calculation.** This is explicitly an **after-B1-result exploratory follow-up** prompted by a large descriptive low-versus-high `KL/rb` difference. B0 original 50 source studies and B1 physics cohorts already known; B2 protocol is therefore NOT a preregistered blinded physical experiment, not a new independent test and not a causal inference study.

## Narrow scientific question and fixed inputs

The original Bristol V3 physical source records 1,194 published axial tests from 50 distinct literature studies. Among **150** original pure GLOBAL `Failure Mode` labels, single-section/built-up elastic onset heuristic correct decisions under predeclared `KL/rb` bands were **1/29** among low `0<KL/rb<50`, vs **41/73** single-section or **43/70** built-up among high `KL/rb>=100`. Low n=29 came from 4 original studies; high n=73 from 8 studies. The 50–100 range had n=48 from 9 studies, and is retained in total accounting though not included in this deliberately **post-result low-vs-high contrast**.

**Key failure mode**: Because whole studies have distinct specimen manufacturing and BC conditions, the low-vs-high pooled difference could be entirely source-dependent. If none of the same original studies contain BOTH low and high pure GLOBAL specimens, a *within-study* covariate association is **not identifiable from this dataset**. Across-study comparisons cannot isolate slenderness effects.

## Prespecified B2 calculations

Using unmodified four source SHA256 hashes, source Test_ID index parsing from documented manual, fixed source mode labels and original B1 bins and 2% B2 previous threshold logic:

1. For all original pure GLOBAL records, cross-tab source-study index × three pre-fixed `KL/rb` bands; require all **150** accounted, same source class counts and no source ID errors.
2. Count the number of **different original source studies** which have at least one low and at least one high pure GLOBAL specimen, independently of whether mechanics algorithm abstains. Do **not** select studies based on whether they support a desired effect.
3. Repeat source overlap with all low and high records also having identical original literal, whitespace-trimmed `BC` and identical original `Sections_Category`: count **unique source studies** meeting this stricter condition and **source × BC × section cells** with both bands. It is a stricter *observational control*, not randomization or full covariate adjustment.
4. For each of the two fixed mechanical source methods separately, only for source studies with **at least one non-abstained decided** original GLOBAL specimen in BOTH low and high: report n of paired studies, total low/high decided specimens in paired groups, and unweighted average of within-study `correct_rate(high)-correct_rate(low)`. No rank, group name, specimen ID or individual values redistributions. If no paired groups, set metric `null` and `within_study_contrast_estimable=false`. Do not report a cross-paper comparison as a matched estimate.
5. Repeat for the stricter **same source+BC+section** cells; report cell count, unique original study count and unweighted mean contrasted correct fraction only when >=2 such independently sourced cells from >=2 original studies, otherwise `null` with insufficiency flag. No individual cells published.
6. No significance tests, bootstrap, external cohort accuracy or causal effects. If 1 paired study produces a numerical difference, show descriptive counts but do not claim scientific replicability across studies. Original projected global errors **80/74** and original B1 counts remain unchanged.

**Excluded from all mode-correctness comparisons, still included in raw source admission**: 448 SECTIONAL and 596 mixed/interactive original physical report codes. We do not turn mixed source failure into a pure global label. The original manually regrouped DSM subset filenames remain technical derived categories, not independent truth.

Strict NO-GOs: without original source images, source-specific independent failure evidence, coupon test timestamps, experimental policy selection time, calibrated likelihoods and prospective physical tests, none of this is proof of buckling causal mechanism or full Bayesian hypothesis-search advantage over identical-budget GP/RF. Preserve negative original v11 physical kernel result, v12.21 synthetic conditional zero gain, v12.22 12,448 no-signature records and v12.24 original global weakness, no metadata publication or public default merges.

Official source manual `https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/User%20Manual.pdf`, Bristol DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`.
