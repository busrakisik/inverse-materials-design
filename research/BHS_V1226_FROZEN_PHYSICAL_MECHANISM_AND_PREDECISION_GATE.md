# BHS V12.26 — Frozen specimen mechanism and decision-time evidence admission

**12 December 2026.** This protocol is frozen before inspecting the original Bristol V3 reference spreadsheet or any newly selected original physical experiment article. The existing V12.24/V12.25 original failure-mode histograms and source-group results have already been examined; the new source investigation is openly exploratory and is **not** an independently blind hypothesis test.

## The two independent questions (no conflation permitted)

1. **Physically observed mechanism:** Was a source-authored specimen actually observed failing through the claimed *local plate*, *distortional cross-section* or *global flexural* mechanism, with a verifiable same-specimen identifier, original experiment figure/photo or synchronized shape measurement, mode definition and original tested loading conditions? A compiler-transcribed `Failure Mode` code in the Bristol dataset is evidence of a literature **report**, **not independently verified same-specimen mechanism ground truth**. A photograph showing just one example from a paper cannot verify unphotographed tests. Source paper experimental narrative is supporting evidence but individual attribution requires actual same `Test_Label` or equivalent specimen-key mapping. A numerical CUFSM eigenmode is a **prediction**, never physical observed deformation.
2. **Decision-time availability:** Were specific candidate inputs known **before the physical experiment was selected**, not merely before its final outcomes were reported? Separate static, known-ahead **design and boundary conditions** (e.g. selected section type, nominal member length, declared fixture setting, original fabrication plan) from coupon-test measured `E` and `Fy` (timing not proven), original-computed elastic critical `Pcre`, `P(crl,crd)_s`, `P(crl,crd)_b` (CUFSM post-compilation according to university manual), observed outcome `Ptest`, `Failure Mode`, any model-derived `CFM`, `Failure Mode_S`, `Failure Mode_b` (NEVER candidate inputs).

**Global NO-GO at protocol freeze:** No original per-specimen physical photos/synchronized images with admissible source identifiers reviewed in V12.25. No dated experiment-candidate decision logs, coupon date, pre-choice CUFSM computations or original material calibration provenance. Therefore no specimen is currently eligible for a validated physically observed mechanism *or* original experimental decision-time Bayesian acquisition test, even though 1,194 original physical experiments, source reported mode labels and retrospective mechanical comparisons were truly reproducible.

## Minimum positive evidence package per specimen

**Mechanism evidence contract**:
- original paper bibliography with stable source identifier and experiment/test `Test_Label`, verified source worksheet reference mapping;
- original paper's experimental setup, boundary conditions, column load/geometry and actual posttest/strain-deformation figure/video/image or deformation field tied to the SAME specimen, not just a modeling figure;
- independently identifiable mechanism mode (`GLOBAL`, `LOCAL`, `DISTORTIONAL`, `INTERACTIVE`, `AMBIGUOUS`); mixed types MUST remain mixed; an actual photo plus expert-disclosed adjudication with physical mode definitions, not labels derived from DSM categories;
- observed image/specimen association authenticated by original paper and source mapping, and any force or frame alignment independently proven only when claimed.
- `original_author_reports_code` is distinct from `independent_specimen_mode_verified` and latter stays FALSE unless underlying actual source and mode evidence are explicitly checked; screenshots not inspected cannot qualify.
- *No inference of observed mechanism merely from a theoretical eigenvalue, force trace, source subgroup filename, or aggregate citation.*

**Decision-time provenance contract**: for each candidate feature, record `source_paper_uri`, physical original measurement/fabrication record `record_kind`, original timestamp `record_date`, actual trial selection timestamp `selection_date`, independent proof `chronology_proven`, before-selection relation `record_date < selection_date`, sample-consistent material/coupon mapping, `measurement_or_calculation_method`, applicable mechanics assumptions/units. Distinguish static design `documented_before_selection` from measured coupons `unverified_timing`, post-derived computed critical loads `unverified_timing`, and experiment outcomes `outcome_only`. A source paper year/date alone does **not** prove original coupons were measured prior to experiment selection, nor calculations run then. Never reinterpret post-compilation calculations as historically logged acquisition features.

## Admission result and fail-closed defaults

- `AUTHENTIC_LITERATURE_FAILURE_MODE_CODE_ONLY`: original Bristol source `Failure Mode` is a source-compiled reported label and must be *insufficient* for independent physical mechanism validation.
- `SOURCE_SPECIMEN_MECHANISM_VERIFIED`: requires ORIGINAL exact same-trial image/shape mechanism evidence and independent mode assessment with explicit source. If source does not expose exact same specimen visual evidence, keep `NO_GO`; no phantom images/videos fabricated.
- `FEATURE_PROVEN_AT_SELECTION_TIME`: requires original dated source/protocol proof and original selection time (or contemporaneous predecision documentation explicitly identifying available data). Merely computing author critical loads from eventual physical parameters after the fact -> `NO_GO`.
- `FULL_BHS_EXPERIMENT_READY` requires BOTH above for relevant trials, **plus** candidate sets, time ordered choices, permitted experimental actions, physical costs, calibrated independent likelihoods, unperformed counterfactual limitations and fair group-separated GP/RF comparison. These are not documented, so global `NO_GO`.
- Report statuses with links and reason codes but never claim source absence as proven merely because first search found nothing; `NOT_VERIFIED` describes evidence status, not ontological absence.

## First concrete verification stage

Access original Bristol official complete Excel workbook `CFS_BCDatabase_V3.xlsx` listed at https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy; **inspect bibliography sheet 2** to map original 50 paper study IDs, titles, publication years, and DOIs. Use hash-authenticated official file bytes. Do NOT print/copy original full experimental specimen sheets into BHS public artifacts. Bibliographic rows may be inspected for discovery and citation; original noncommercial specimen datasets stay at their source.

Then prioritize original sources for physical `F` cases where the frozen V12.24 model predicted sectionally. For each selected article independently inspect the test failure photo/figure, actual specimen key or text linking measured failure modes and coupon material calibration, methods chronological statements. If labels cannot be linked to exact original tests and predecision data chronology cannot be proven, do not assign positive evidence gate. A source paper's DOI metadata alone proves nothing about its individual physical experiment.

## Why prior results remain true but insufficient

V12.24 source original author mode codes: 150 reported pure GLOBAL, 448 reported pure SECTIONAL and 596 original mixed/other. The simple postcompiled `min(Pcre,Psection)` rule under frozen 2% near-tie had original globally reported incorrect **80/148** primary, **74/145** secondary. V12.25 real source 50-study grouping was reproduced; low `KL/rb<50` has only 1/29 correct against global reported labels, and two same-study low/high observational contrasts reproduced. **None** proves true physical mechanism with reexamined original images or dates decision-time feature origin.

Prior old 2020 V11 physical developmental GP/RF outperform former BHS kernel and V12.21 synthetic conditional zero; V12.22 GCS 12,448 neither-signature cases remain unchanged. No tuning of earlier original results, source reclassification, raw-source redistribution, protected public default merge or Zenodo release.

**Decision at freeze: `ORIGINAL_PHYSICAL_TESTS_YES; ORIGINAL_REPORTED_MODE_CODES_YES; INDEPENDENT_SOURCE_SPECIMEN_IMAGES_NOT_YET_VERIFIED; ORIGINAL_PRESELECTION_MECHANICAL_DATA_NOT_YET_VERIFIED; FULL_BHS_DISCOVERY_MODEL_NO_GO`.**

Official institutional evidence: https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/User%20Manual.pdf (pp.3–5,8), https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/Readme.txt, original paper https://doi.org/10.1016/j.istruc.2025.109546.
