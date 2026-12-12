# BHS V12.24 — Frozen experimental buckling-mode source admission and physical comparison plan

**12 December 2026. Pre-numeric-data source protocol.** Fixed after reading only the official repository landing page and text README of the University of Bristol archive, and 2025 source paper abstract; NO physical data table header, original test row, individual physical label or critical-load numerical data has yet been inspected for this study. This is not an independent new laboratory campaign nor a blinded preregistration.

## Motivation and physical alternatives

V12.22 accessed 12,705 authenticated posttest force curves but could not ground physical failure labels. V12.23 obtained an institutionally MD5-verified supplementary ZIP from the UChicago Meijer et al. 2026 buckling paper; this file had four movies and one document, but **no machine-readable load–image matched table**; the video demonstrations alone do not certify per-trial force alignment. It is a *separate specimen system* from this study.

The public **University of Bristol CFS_BCDatabase.V3**, authors Numan Aloko, Raffaele De Risi, Flavia De Luca (2025), DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`, contains **1,194 documented experimental axial compression tests** on cold-formed steel built-up columns with independently reported specimen failure modes, varied boundary conditions and geometric/material descriptors. University archive official landing page `https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy`, original README `https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/Readme.txt`. It lists four CSV resources: `All Dataset.csv`, `Local and Local_Global Buckling.csv`, `Distortional Buckling.csv`, and `Global Buckling.csv`, plus a manual and XLSX source. Public catalog states a **Non-Commercial Government Licence**; do not rehost source CSV rows or mislabel it MIT. Original 2025 experimental mode categorization comes from compiled prior literature rather than independently reevaluated digital images by BHS.

**Mode hypotheses, predeclared independent engineering meaning (specimen-level):**

- `H_GLOBAL`: a system-level elastic flexural/torsional buckling instability, typically characterized by whole-member lateral displacements. Expected most likely when the ideal global elastic critical resistance is the lowest positive critical candidate under valid member geometry, material and boundary constraints.
- `H_SECTIONAL_LOCAL`: a local cross-section plate buckling instability (individual web/flange plates deform locally); geometrically distinct from member-wide global deflection. Expected when verified local elastic critical resistance is the lowest under valid constraints.
- `H_SECTIONAL_DISTORTIONAL`: a cross-sectional distortion involving stiffened flange/lip motion or section-shape rotation, distinct from uniform local plate folds and whole-member global buckling. Expected when verified distortional elastic critical resistance is the lowest under valid constraints.
- `INTERACTIVE`: any author-labeled mixed/multi-mode failure must be retained explicitly, not forced into the dominant mode. `UNKNOWN` and missing are also retained. Subset filename `Local and Local_Global Buckling.csv` does **not** mean each row can be treated as pure local failure.

Original study reports experimentally collected failure mode labels. However, first source-level job is to verify exactly which string values/fields they store; do not infer classes from filenames if actual case labels conflict. No physical mechanism probability labels can be fabricated.

## First-source admission (no supervised predictions)

1. Obtain **only** the official repository's four CSV files and README via its published URLs. Verify expected filenames and content hashes, byte counts, headers, unique original test record identifiers, complete count 1194 and whether all three modal subsets partition the master without duplicates. If experiment IDs are missing, record the absence; do not fabricate specimen keys from row number.
2. Preserve **all** rows and distinguish author-reported failure label from design-time candidate features and computed elastic critical loads. Test whether values and units are present and which are missing/nonfinite; never drop invalid rows silently to inflate coverage. Report aggregate observed mode counts only, explicitly distinguishing local, local-global interactive, distortional, global and ambiguous mixed.
3. No fitted statistical model, posterior evidence, mode accuracy, sensitivity, ROC, new GP/RF or BHS comparison for this admission step. Original source features like measured failure load, empirical axial resistance, final deformation or mode label are **outcome-only** and MUST NOT appear as pretest candidate descriptors. Values such as computed `P_crl`, `P_crd`, `P_cre` could be design-time quantities in principle but require independent evidence of source formula, material measurements and boundary eligibility before any prospective ranking.
4. Even if physically labeled categories are verified, they **do not** supply unperformed experiment outcomes or historical policy propensities for a fair adaptive acquisition comparison. There is NO justification to treat an ordinary 1,194-row compilation across different studies as one sequential campaign. Group by original source study/section/specimen and do not split repeated study rows iid for later evaluation.

## A separately gated physical hypothesis falsification step

**Only if explicitly verified source column semantics and prior-available critical buckling loads exist**, a later preanalysis addendum may evaluate a predeclared simple *elastic onset order* mechanism heuristic: for exactly three positive, physically compatible `P_{cr,local}`, `P_{cr,distortional}`, `P_{cr,global}` under the *same* material/section/fixture and with model computation independent of the observed failure, predict the unique lowest load, otherwise `ABSTAIN` (ties relative 1e-6). Compare to published specimen-level *exclusive* failure-mode labels with ambiguous/interactive specimens retained out-of-scope. Do not call a lowest elastic eigenvalue the observed nonlinear ultimate failure mode. Any comparison is descriptive cross-study retrospective mechanistic screening, not BHS advantage, and actual failures remain to be accepted even if most predictions are wrong.

No numeric thresholds, labels or feature sets may be adapted after observing outcomes without disclosing a new exploratory branch; no test set may be labeled held-out after viewing it. Raw experiment rows and original photographic evidence remain with source authors and licensing; only metadata, counts, limited aggregated negative results and checksums enter BHS public repository.

## Confirmation criteria

- `ORIGINAL_1194_EXPERIMENTAL_MODE_RECORDS_VERIFIED`: official source bytes, 1194 unique specimens/labels and category mapping checked.
- `PURE_MODE_COUNTERPART_OBSERVED`: at least one real author-labeled global, local and distortional, subject to field-level verification.
- `MECHANISM_RELIABLY_RECONSTRUCTED_FROM_IMAGES`: FALSE without independent raw imaging and physical review, even if labels in the university database are authentic.
- `SOURCE_COMPUTED_ELASTIC_LOADS_ADMISSIBLE`: FALSE until per-field pre-action provenance and author model calculation audits.
- `FULL_BHS_PHYSICAL_POLICY_EVALUATED`: FALSE even after an empirical mode labeling result.

Preserve old V11 physical development outcome: GP–ARD EI regret 7.363 J, RF–UCB 8.983 J, old BHS v5 statistical kernel portfolio 9.368 J. V12.22 12,448 no-signal GCS records and V12.21 zero synthetic conditional gain are unaffected. Public default, old Zenodo record, all prior draft PRs and external source copyrights unchanged.
