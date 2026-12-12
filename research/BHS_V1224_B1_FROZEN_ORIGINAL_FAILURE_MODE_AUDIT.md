# BHS V12.24 B1 — Frozen original experimental failure-mode observation audit

**12 December 2026; frozen AFTER original-source B0 file authenticity, all headers and specimen identity checks, and manual field semantics but BEFORE reading any specimen-level `Failure Mode`, `Failure Mode_S` or `Failure Mode_b` cell values.** Transparent source-level, descriptive-only study, not an unseen independent holdout and not a new predictive policy experiment.

## Fixed and independently authenticated empirical input

Bristol University dataset Aloko, De Risi & De Luca (2025) DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`, experimental axial compression of 1,194 cold-formed steel built-up columns drawn from 50 source papers. Four official CSV SHA-256 digests (exact bytes after source URL download in first successful B0):
- `All Dataset.csv`: `083ea0ee6493aadf05aa516b9f1ba5040492054cfd99f1eddcbd4350ee1a62bc`.
- `Local and Local_Global Buckling.csv`: `d7f7b537f85a93b9fbb9337dc1b22c29defe0ab94358ba1e0c57b659ac2114f8`.
- `Distortional Buckling.csv`: `7272f7668355417ad7ef9ae79377016cbc29e84504f22106400f779ee7cedf6b`.
- `Global Buckling.csv`: `df1324e4b94d04d09bf4a57b858f7a01da964f61f2f724e3505dc6e4fbfe846f`.

All 4 files have 46 unique named columns followed by 31 verified empty unnamed export columns. The master has **1,194 complete records plus one completely empty exported row**; the three subset files contain **838,126,230 original `Test_ID` records** that form a disjoint complete cover of the master by exact original identifier. B0 original author source integrity proved before this protocol. The author manual is `https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/User%20Manual.pdf`, page 5.

## What the originally reported physical-mode values CAN and CANNOT tell us

The field `Failure Mode` is the **compiled specimen's reported experimental failure mode**. These are source-author compiled literature labels, not independently reviewed video/image annotations by BHS. Its raw string categories (including any local/global, local/distortional, multi-mode combinations, other/unknown) MUST be presented **verbatim as source label codes**, with no guessing, translation or lumping after seeing values. Empty or unrecognized codes are retained in a separate `UNRESOLVED` bucket, never silently dropped. A histogram of values from this one field reports **observed-source classes**, not measured accuracy of a new BHS classifier.

The author manuals explicitly state that original interactive `L+D`, `D+F`, `L+D+F` failure configurations are regrouped for DSM strength-calculation categories based on **predicted** failure modes. Therefore filenames `Local and Local_Global Buckling.csv`, `Distortional Buckling.csv`, `Global Buckling.csv` are **not independent raw physical ground-truth labels**. Under no condition map those subgroup filenames into `Failure Mode` as if they are observation-only labels. The separate columns `Failure Mode_S` and `Failure Mode_b` are technical model-derived mode fields, not raw observed physical classes. BHS must not train/test against self-derived labels and call the classifier physically validated.

## Frozen empirical calculations

1. Revalidate exact source SHA-256 of all four files and run existing B0 source-row/ID contract. Load only `Test_ID`, `Failure Mode`, `Failure Mode_S`, `Failure Mode_b` (and source group membership by previously proved original IDs) from physical rows. Do **not** parse failure load or geometry for this initial B1 run.
2. Compute exact raw `Failure Mode` category histogram across all 1,194, exact raw technical mode field histograms `Failure Mode_S` and `Failure Mode_b`, and source subgroup (3 files) × **original reported `Failure Mode` cross-tab**. Include all categories even very rare and preserve mixed-type labels. This reveals how source grouping aggregates the originally reported physical responses without assuming its names are the original truth.
3. No label conversion, no trained classifier, no posterior odds, no superiority, no accuracy/confusion matrix, no predictive scoring, no selected experiment, no original rows published, no source-specific specimen identifiers in output. All category counts and cross-tab cells must sum exactly to 1,194 and source subgroup counts must be 838,126,230. If any mode label is blank, preserve it under explicit `EMPTY_OR_UNRESOLVED_RAW_LABEL`, record missing count and keep source row.
4. Do not interpret raw coded classes semantically beyond what the original manual documents. To turn raw codes into distinct falsifiable mechanical hypotheses, a separate **prospective rule and a physically documented mode-code dictionary** is required (e.g. L, F, D, L+F etc). Any mathematical comparison with declared mechanistic predictions must be frozen after mode semantics/observable feature origin is checked, before evaluating those predictions, and grouped by source study.

**Success**: distinct failure modes are source-reported and independently available at physical-specimen identity level, with source-authentic code counts and mixed cases preserved. **No-go**: cannot claim BHS independently detected the underlying mechanisms from images, or that computed three-mode filename groups are independently labeled, or that a strong GP/RF policy has been beaten.

Keep V11 negative GP/RF results, V12.21 zero synthetic conditional gain and V12.22 12,448 unsigned/none GCS posttest curves untouched. Do not add downloaded noncommercial original Bristol rows to the public code repository or Zenodo. The original user outreach to a different source author has already been sent and is not a blocker for this independent dataset.
