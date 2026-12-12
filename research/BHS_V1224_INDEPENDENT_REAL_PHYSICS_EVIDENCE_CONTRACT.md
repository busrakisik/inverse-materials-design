# BHS V12.24 — Evidence Archive and Independent Rerun Contract

**12 December 2026. This record freezes the first source-authenticated, retrospective, two-rival elastic-buckling-onset result before running independent replay.** Independent replay is a separate software/source reproducibility check, NOT independent new specimens, a holdout or field validation.

## Source, preanalysis and first results

The original University of Bristol 1,194 compiled experimental steel built-up-column tests are noncommercial university source data, never redistributed in this repository. Four original source files and SHA-256:
- `All Dataset.csv`: `083ea0ee6493aadf05aa516b9f1ba5040492054cfd99f1eddcbd4350ee1a62bc`
- `Local and Local_Global Buckling.csv`: `d7f7b537f85a93b9fbb9337dc1b22c29defe0ab94358ba1e0c57b659ac2114f8`
- `Distortional Buckling.csv`: `7272f7668355417ad7ef9ae79377016cbc29e84504f22106400f779ee7cedf6b`
- `Global Buckling.csv`: `df1324e4b94d04d09bf4a57b858f7a01da964f61f2f724e3505dc6e4fbfe846f`.

All 1,194 real `Test_ID` records join exactly across master and disjoint subgroups (838,126,230), with one fully empty master export line and 31 blank trailing columns. The subgroups are **NOT** independent physical-label buckets, because their mixed-mode membership was influenced by published calculated DSM modes. The raw `Failure Mode` experiment labels are separate from technical `Failure Mode_S` and `Failure Mode_b`.

Protocol chronology **before viewing data values within each stage**:
- B0 source-only master/intake `research/BHS_V1224_B0_PRE_SOURCE_EXPERIMENTAL_MODE_PROTOCOL.md` blob `b7e047422a913f760a40f252542d9c41c6630bcf`.
- B0 header-padding exception `research/BHS_V1224_B0_SOURCE_EXPORT_SCHEMA_ADDENDUM.md` blob `67b6b04e643dfe3d1367bb927bb13d6908286c5a`, after header-only diagnostics, before individual failures/loads.
- B1 raw original mode code histogram `research/BHS_V1224_B1_FROZEN_ORIGINAL_FAILURE_MODE_AUDIT.md` blob `e324ff47999d9f446a8867892f299aa9eef7d39e`, before individual mode cells.
- B2 two-rival onset order `research/BHS_V1224_B2_FROZEN_ELASTIC_MODE_ONSET_PROTOCOL.md` blob `c55a0aa1f93c13b0302ef334f12755ab13752846`, after B1 aggregated original mode counts but before any per-case physical critical onset values.
- Final first-result report `research/BHS_V1224_FIRST_REAL_PHYSICAL_BUCKLING_MECHANISM_RESULTS.md` blob `778600b37d730b9bf6b1cafd4e304ff82e3dee24`.

First B1 published-source aggregate file from GitHub run `48950691560`: 2,770 bytes, SHA256 `c5b4d539bb00af072a4fe7b4f92106657fac773cfe8aa82d874f077c31196cbe`, original artifact ID `16607166334`. Recorded 17 distinct raw failure code strings without category laundering, 1,194 all included.

First B2 authored original source run `48951155276` **SUCCESS** with 32 software checks; first aggregate JSON **3,245 bytes**, SHA256 `211e0a77674ccdf4a7454f7e2d7fcc8672f42856545ee49bfbef61715c39a017`, artifact ID `16607395204`. Primary single-section physical elastic onset decision among 598 pure original cases (150 global,448 local/distortional), 596 decided, 516 agree, 80 disagree, 2 near ties. Secondary built-up variant 593 decided, 519 agree, 74 disagree, 5 near ties; 596 remaining mixed cases entirely preserved. Source global cases have low screening agreement (68/148 primary, 71/145 secondary). Overall agreement is strongly affected by sectional majority. These are **source-author-calculated elastic critical onsets retrospectively compared to literature-compiled physical reported ultimate modes**, not a source-time verified experimental prediction.

## Independently repeat without fitting or modifying

1. Reacquire the **same four public university files** and verify SHA-256 against the above original digests. Do not upload raw files, specimen-level IDs or source CSVs as artifacts.
2. Re-run B1 and B2 source-code scripts fixed to original Git blobs; retain byte-for-byte aggregate output SHA as an exact **specific-run** test, and if it differs, preserve original and investigate rather than adjusting thresholds, first result or replacing the record.
3. Verify all 1,194 original physical cases accounted, 596 mixed excluded from pure-mode scores but counted, 598 pure modes, confusion records and optional abstention. Verify first source labels have no influence on calculating `Pcre<Psection` predictions and their input source chronology **remains unverified**.
4. Do not represent the replay as a new physical validation set, published experimental accuracy or improvement over GP/RF.

Original 2020 three-repeat physical developmental benchmark remains unfavorable to earlier BHS v5 statistical kernel: GP-ARD EI 7.363 J, RF-UCB 8.983 J, kernel portfolio 9.368 J (lower better). No full BHS policy was evaluated in V12.24 or prior experiments. Preserve V12.21 zero synthetic conditional benefit and V12.22 high missing-signature coverage (12,448/12,705) unchanged.

**Next essential physical gate**: confirm authoritative specimen-level original study grouping, pretest material/geometric source availability, mode imaging and uncertain physical likelihood calibration before any holdout mechanistic probabilistic model or GP/RF comparison. No automated PR merge, new DOI, Zenodo change, or duplicate author correspondence.
