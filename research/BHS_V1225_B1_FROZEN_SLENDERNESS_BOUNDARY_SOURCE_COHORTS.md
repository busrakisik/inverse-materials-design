# BHS V12.25 B1 — Frozen slenderness, boundary and cross-section physics audit

**12 December 2026. PRE source specimen-level B1 covariate inspection**: frozen after B0 study-group and failure-mode results, including 80 / 74 global misclassified outcomes, 50 source groups and the top-three-group concentration. No `KL/rb`, `BC` or `Sections_Category` specimen-level values have yet been inspected for B1. This is explicitly exploratory after observing error distributions, NOT blind external holdout or newly scored full BHS.

## Engineering explanation to inspect, not a proven causal mechanism

Global flexural failure depends on effective column length, boundary conditions, section stiffness, fastening and imperfection distribution. The author manual identifies:
- `KL/rb`: effective length/slenderness ratio, unitless source-reported value based on boundary assumptions;
- `BC`: source-reported experimental boundary condition, literal code value retained; **do not infer a physical restraint factor from undocumented codes**;
- `Sections_Category`: exact source category of original built-up steel section, e.g. Open / Closed / Half-Closed.
- `Pcre (kN)`, `P(crl,crd)_s`, `P(crl,crd)_b`: original authors' mechanics-estimated global and sectional elastic thresholds, not independently verified historic available inputs.
- `Failure Mode`: original literature-compiled *observed reported* label, distinct from `Failure Mode_S`, `Failure Mode_b` and `CFM` predicted outputs. We do NOT look up outcome columns `Ptest(kN)`, `Pt/PDSM_*`.

Question: among **150** pure source GLOBAL cases, when does the frozen elastic critical load ordering misidentify the reported physical global outcome as sectional? We will not alter the original 2% tie/abstention rule, priors, mechanical input sources or exact observed labels. This question was motivated by the known global errors and so is hypothesis-generating, not confirmatory.

### Predeclared stratification

**Slenderness `KL/rb` (original numerical value)**: strict finite, positive real. Four bins:
- `LOW_LT_50` if `0 < x < 50`.
- `MID_50_TO_LT_100` if `50 <= x < 100`.
- `HIGH_GE_100` if `x >= 100`.
- `INVALID_OR_MISSING` for blank, nonfinite, nonnumeric or nonpositive. Never infer/replace missing.

Engineering bounds 50 and 100 are **diagnostic fixed bands, not source-derived optimal cutoffs, validated engineering limits or learning parameters**. No post-outcome tuning of cutpoints.

**Boundary condition**: original `BC` raw string after ONLY leading/trailing whitespace trim (record that exact technical normalization); empty returns `MISSING_BC`, otherwise preserve all distinct codes and count. If more than 30 distinct, hard reject instead of dropping rare codes; don't map codes to fully/partially fixed without original source evidence.

**Section category**: original `Sections_Category` raw string after ONLY leading/trailing whitespace trim; empty `MISSING_SECTION_CATEGORY`; preserve original literal categories; reject more than 15 distinct.

For each covariate bin report: original pure GLOBAL specimen **all 150 accounted** across bins, source publication count represented by the bin, global correct/wrong/near-tie by BOTH earlier frozen single and built-up `P(crl,crd)` variants, independently verified modes, global decided correct ratio (or null if no decided), mode choice of physical mechanism is not inferred from these cohort sizes. Additionally preserve all **1,194** specimen label statuses and group membership integrity at the source audit stage; non-global values do not become selection outcomes.

**Caution**: the same original study may appear in multiple covariate bins, and cohorts may be confounded by geometry, boundary conventions, yielding material and study. No source-specific raw test IDs, individual outcomes, original rows or exact author data may be published by BHS. No causal effect, unobserved test outcome or new heldout score inferred. No p-values or bootstrap because studies are clustered and this analysis was motivated by prior grouped errors. If an apparent relationship emerges, treat it as a **post-result exploratory observational association**. Require independent source experiments/new material tests before confirmatory claims.

## Mandatory original-result continuity

Re-check original official author SHA-256 source bytes, same 50 source studies and Test_ID regex, 1,194 specimen and 150 pure GLOBAL (448 SECTIONAL, 596 mixed). Use the existing identical V12.24 prediction function with 2% indifference, not reimplement a tuned threshold. Confirm original global correct/wrong/near-tie: single `68/80/2`, built-up `71/74/5`. Any mismatch -> FAIL CLOSED. Use source category and boundary covariates only for posttest **stratification**, never as a trained BHS input or updated evidence likelihood.

No doctor source inquiry resent; source-independent work only. No Zenodo release, no default-branch edit, no PR merge. The V11 old BHS kernel physical development result remains worse than GP EI and RF UCB; V12.21 synthetic conditional benefit zero; V12.22 GCS 12,448 NEITHER, V12.24 and V12.25 original global weakness unchanged.

## Source references

University of Bristol CFS_BCDatabase.V3 2025 manual `https://data.bris.ac.uk/datasets/2lplkqbj91rhq2fc3h85xv1cqy/User%20Manual.pdf` pages 3–8; Aloko et al. 2025 source DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`.
