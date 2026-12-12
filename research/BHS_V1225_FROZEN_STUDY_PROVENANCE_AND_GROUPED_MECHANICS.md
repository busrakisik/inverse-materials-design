# BHS V12.25 — Frozen original-study provenance and grouped physical falsification protocol

**12 December 2026; fixed before reading original Bristol `Test_ID` source-prefix distribution or grouped physical outcome results.** Original University of Bristol V3 manual PDF pp. 3–4 and 8 inspected. Earlier V12.24 source byte hashes, original `Failure Mode` aggregate histogram and simple elastic onset comparison (including unfavorable global mode detection) were ALREADY read. This is thus transparent **post-V12.24, exploratory source-structure diagnosis**, not a prospective blind holdout, external validation or new benchmark.

## First verified fact and high-priority methodological concern

The original University of Bristol CFS_BCDatabase.V3 user manual (April 2025) says **1,194 actual tested built-up cold-formed steel column specimens from 50 distinct publications**. It specifies `Test_ID` encodes **source publication number followed by the specimen number from that source** (prose example `3-1`; screenshot examples `1_1`, `1_2`). The `Test_Label` is a source-specific original specimen name, NOT the source grouping identity. Treating the 1,194 rows as mutually independent or random IID train/test examples would leak within-study material/coupon measurements, section manufacturing procedures, fixture effects and reported labeling conventions.

The manual also specifies per-study tensile coupon source `Fy (Mpa)` and `E(Mpa)`, and identifies `Pcre (kN)` as an **author-computed global elastic critical buckling estimate**, and `P(crl,crd)_s` and `P(crl,crd)_b` as **combined local-or-distortional author-computed critical loads**, created using CUFSM based on the recorded source sample properties. The source **does NOT certify that these calculated loads or coupon properties were known before choosing each original physical test**. The earlier V12.24 comparison remains a retrospective *falsification of the adequacy of a deterministic onset-order heuristic*, not evidence for sequential experimental discovery.

## Predeclared source grouping, original failure modes and physical diagnostics

- Use unchanged original SHA-256 values and source license from V12.24: `All Dataset.csv 083ea0ee6493aadf05aa516b9f1ba5040492054cfd99f1eddcbd4350ee1a62bc`; other three author CSVs retain exact V12.24 approved hashes and source integrity gate.
- Parse `Test_ID` using a strict full-match decimal-number `source_index`, then exactly one separator `_` or `-`, then a decimal-number `within_study_specimen_index`: regex `^([1-9][0-9]*)[_-]([1-9][0-9]*)$`. Do not guess a group from `No`, `Test_Label`, `Section_Types`, row position, or `Test_ID` string prefix alone. If authors have other formatting, **STOP**, save only format/count diagnostics and introduce explicitly post-first-result amendment instead of silently grouping mislabeled rows.
- Confirm all 1,194 authentic `Test_ID` values parsed, exactly **50 distinct source-publication indices** (as described by manual), each source-within-specimen pair unique and no test appears in two source groups. If 50 fail, report NO-GO; do not fit or select.
- Original author-compiled `Failure Mode` only: preserve exact raw observed strings and fixed V12.24 purity: pure `F`/`F ` 150 original GLOBAL; `L`/`L `/`D` 448 original SECTIONAL; **596 mixed or other**. Never use `CFM`, calculated DSM labels, source subgroup filenames, observed `Ptest(kN)` or posttest `Pt/PDSM_*` as pretest physical predictors.
- Reuse untouched V12.24 `predicted_elastic_onset(Pcre,Psection)` 2% near-tie abstention and both `_s` and `_b` physical author-computed comparisons. No changing prior decisions, source labels, variant weights, origin dates, thresholds, subsets, exclusions or source observations.
- Predeclared source-level metrics: total per-source specimens, pure/mixed original mode counts, single-section/built-up separately correct/wrong/abstained broken down by original GLOBAL and SECTIONAL. Aggregate:
  1. number of distinct groups with at least one GLOBAL, SECTIONAL, mixed; groups containing both pure global and sectional;
  2. number of distinct source studies containing >=1 **incorrect predicted physical global failure** under each fixed variant, number of groups with >=1 correct global report, global decided errors across studies, largest three groups' share of global errors;
  3. specimen-weighted global correct fraction and **source-unweighted macro global correct fraction** over studies with >=1 **decided** original GLOBAL record; no cherry-picked subgroup thresholds, exact source group counts disclosed.
  4. group composition and number of studies containing **only one** pure source outcome code: a strict source-group holdout would be methodologically different from random IID split.
  5. Declare whether a valid source-blocked plan can split original grouped records without study overlap. Generate deterministic group folds using source IDs ordered numerically, e.g. 5 folds as round-robin over 50 ordered groups, and report per-fold **source-group count**, specimen count, class counts, with **zero group overlap** as enforced invariant. These folds are **structural diagnostics only**, not actually used to train a model or claim an independent held-out result; because prior original aggregate labels and heuristics have already been inspected, any later model trained in this conversation would be exploratory, not prospectively blind.
- If raw source critical load values contain missing, nonpositive or unparseable values, preserve explicit abstention. Under no condition treat the entire 598 original pure observed modes as 598 decided cases if the frozen 2% near-tie logic abstains.

## Expected unchanged primary absolute pooled results (not fresh discovery)

- `N=1194`, exactly 598 original pure labels, 596 mixed/out-of-scope, 50 source studies per manual to verify independently.
- V12.24 primary (source single section): **596 decided, 516 correct, 80 incorrect, 2 near ties**. Original GLOBAL **68 correct/80 wrong**, 2 ties; SECTIONAL 448 correct.
- V12.24 secondary (source built-up): **593 decided, 519 correct, 74 incorrect, 5 ties**. Original GLOBAL **71 correct/74 wrong**, 5 ties; SECTIONAL 448 correct.

These frozen totals must remain exactly unchanged or fail. A high pooled correct percentage (~87%) is potentially misleading due to SECTIONAL majority, particularly under within-study dependence. A uniformly sectional trivial rule would be 448/598 on pure source modes; present as explanatory context only, not a preregistered new baseline winner.

## No-go gates and scientific interpretation

No physical independent imaging, independently authenticated mechanism labels, source-measurement timing, prospective tests, original experimental decision action costs, unperformed counterfactual measurements, calibrated rival hypothesis likelihoods, new held-out predictive performance or fair GP/RF comparison. Original author reported modes may differ from actual failure onset and vary between studies. A group-aware statistical likelihood model can be developed later only with clear grouping, independent study-heldout testing and prior-informed non-outcome features; original V12.24 observation already used for exploratory protocol selection must be disclosed.

Keep 2020 V11 real negative baseline GP–ARD EI 7.363 J, RF–UCB 8.983 J, inherited BHS v5 kernel 9.368 J; V12.21 first synthetic zero adaptive advantage; V12.22 GCS 12,448 NEITHER and V12.24 global-mode weakness. No raw original third-party rows committed or redistributed. Public default and Zenodo v1.0.1 unchanged. All PRs remain draft unless user authorizes merge. Dr. Snapp original inquiry ALREADY sent; no redundant contact.

**Primary official documentary references**: University of Bristol manual `https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/User%20Manual.pdf` pp.3–4,5,8; version DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`; 2025 source mechanics research DOI `10.1016/j.istruc.2025.109546`.
