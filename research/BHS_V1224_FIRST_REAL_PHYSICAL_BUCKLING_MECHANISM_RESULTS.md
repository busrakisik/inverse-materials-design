# BHS V12.23–V12.24 — First Original Physical Mode Evidence and Honest Elastic-Onset Test

**12 December 2026. First genuine source-authenticated physical failure-mode labels (Bristol V3, 1,194 specimens) and the first predeclared binary elastic-onset mechanism screen on real experiments. These results are NOT a complete BHS implementation or independent prospective validation.**

## 1. Source boundaries and original preservation

**Separate physical systems must NOT be merged.** V12.22's Silverman et al. (2026) 12,705 processed GCS shell force curves are not directly matched to material failure videos; 12,448 of those had NEITHER of two frozen heuristic curve signatures, a negative/weak result. V12.23 independently acquired and authenticated the University of Chicago Meijer et al. (2026) supplementary ZIP, with official MD5 `da629ec552a4bf8950a6d427b009cf7b`. It includes **four original MP4 experiment/illustration videos and one supplementary PDF**, but **NO CSV physical force series or node-angle table** inside that ZIP. A video and paper do not establish same-trial load–image alignment. MDF extra storage requires further acquisition; no false pair matching was performed.

Bristol V3 is a **different physical system: original published experimental compression of 1,194 built-up cold-formed steel columns, collected from 50 publications**, Aloko, De Risi & De Luca, DOI `10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy`; official `https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy`. All source CSV bytes were downloaded read-only from university endpoints in GitHub Actions and SHA256 verified:
- `All Dataset.csv`: `083ea0ee6493aadf05aa516b9f1ba5040492054cfd99f1eddcbd4350ee1a62bc`.
- `Local and Local_Global Buckling.csv`: `d7f7b537f85a93b9fbb9337dc1b22c29defe0ab94358ba1e0c57b659ac2114f8`.
- `Distortional Buckling.csv`: `7272f7668355417ad7ef9ae79377016cbc29e84504f22106400f779ee7cedf6b`.
- `Global Buckling.csv`: `df1324e4b94d04d09bf4a57b858f7a01da964f61f2f724e3505dc6e4fbfe846f`.

The first source admission failed on an unexpected author CSV export: each source file has 46 named columns plus **31 empty trailing column headers**, with zero data inside those extra columns; master has **1,195 lines after header, of which exactly 1 is entirely empty padding and 1,194 complete physical samples**. Source category subsets have respectively 838, 126, 230 original specimens, and the verified `Test_ID` sets are disjoint with union exactly the 1,194 source master IDs. The first source rejection and later metadata-only diagnostics remain in GitHub workflow history; no real measurements were removed to improve a result. Original source rows cannot be redistributed under the university **Non-Commercial Government Licence**; only anonymous aggregate reports and source checksums are present in BHS.

## 2. A critical source-derived leakage finding

The original University of Bristol User Manual, PDF printed page 5 / indexed page 4, documents that observed combined failures such as **`L+D`, `D+F`, `L+D+F` were assigned into three DSM design categories using predicted failure modes**. Thus `Local and Local_Global Buckling.csv`, `Distortional Buckling.csv`, and `Global Buckling.csv` are **not independent ground-truth label buckets**. `Failure Mode_S` and `Failure Mode_b` also represent technical model-derived labels, NOT original experimental observations. BHS **never** used these columns/files as independent physical truth; it uses the source raw `Failure Mode` field to preserve the original literature-reported failure descriptions. Those codes are source-compiled, NOT revalidated original specimen images.

The original B1 source labels, counted from all 1,194, included `L=325`, `L[trailing space]=30`, `F=138`, `F[trailing space]=12`, `D=93`, `L+F=308`, `L+D=109` plus the other mixed/noncanonical original modes. Raw `L+D` examples split **80** into local/local-global subgroup, **29** into distortional subgroup despite the same observed original physical mode. Raw `L+D+F` counts split 34 local, 1 distortional, 15 global. The original user manual had warned of this retrospective reclassification. No specific mode causal claims are made from these source groupings.

**Frozen B1 protocol** `research/BHS_V1224_B1_FROZEN_ORIGINAL_FAILURE_MODE_AUDIT.md` Git blob `e324ff47999d9f446a8867892f299aa9eef7d39e` was committed before any original physical failure-mode cell value read. First successful source-only B1 workflow [48950691560](https://github.com/busrakisik/inverse-materials-design/actions/runs/48950691560) passed **9+14 software tests** plus immutable author file SHA checks; original aggregate `bhs_v1224_b1_first_original_reported_physical_failure_modes.json` **2,770 bytes**, SHA-256 `c5b4d539bb00af072a4fe7b4f92106657fac773cfe8aa82d874f077c31196cbe`, artifact ID `16607166334`. An earlier run `48950643167` failed only a mismatched JSON validation key *after generating* the original result; that history remains preserved, and no result-tuning occurred.

## 3. First actually tested mathematical physical hypothesis screen

**Exploratory B2 protocol frozen after reading the B1 aggregate failure-mode counts but before any per-specimen elastic threshold values were read:** `research/BHS_V1224_B2_FROZEN_ELASTIC_MODE_ONSET_PROTOCOL.md`, Git blob `c55a0aa1f93c13b0302ef334f12755ab13752846`. Thus the study is not independently blind to full data distribution or an untouched holdout. It deliberately chose TWO physical rival explanations:
- `H_GLOBAL_FIRST`: an earlier (lower) computed global elastic critical onset `Pcre (kN)` compared with `P(crl,crd)_s` predicts a physical **pure global flexural failure `F`**.
- `H_SECTIONAL_FIRST`: an earlier combined **sectional** local-or-distortional elastic onset `P(crl,crd)_s` predicts `L` or `D` physical pure sectional failure. The combined field is **NOT** a three-way local/distortional discriminator, and its source is an author-calculated elastically linear approximation.
- Exact original source mode label codes `F`, `F[space]` define GLOBAL (150). `L`, `L[space]`, `D` define SECTIONAL (448). **All 596 other original author modes**, including `L+F`, `L+D`, `Hinge`, `L+D+F`, remain mixed/unresolved; never forced into pure classes. The 598 pure mode labels are from actual compiled experiments and could be wrong or confounded.
- Both critical loads must be positive finite and differ by more than frozen **2%** of the larger magnitude; otherwise an explicit near-tie or invalid-input abstention. Built-up-section author `P(crl,crd)_b` is prespecified as secondary alternative, same thresholds; never chosen post-result to optimize performance.
- Inputs were **physically calculated from source geometry**, not observed labels, but their historical pre-action availability/timing is NOT verified. The classification is retrospective mechanics plausibility only, **not a BHS sequential acquisition policy**.

### First real physical result (actual source numeric rows, not synthetic)

| Fixed physical heuristic | Pure source modes | Decided | Correct among decided | Incorrect | Abstained | Raw descriptive correct share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Single-section critical onset | 598 | **596** | **516** | 80 | 2 near-equal | **86.58%** |
| Built-up-section critical onset | 598 | **593** | **519** | 74 | 5 near-equal | **87.52%** |

Original source confusion, **rows original physical label / columns predicted**:
- Single section: source GLOBAL: **68 predicted GLOBAL, 80 incorrectly SECTIONAL** (2 near-tie GLOBAL withheld); source SECTIONAL: **0 predicted GLOBAL, 448 predicted SECTIONAL**.
- Built-up section: source GLOBAL: **71 predicted GLOBAL, 74 incorrectly SECTIONAL** (5 near-tie GLOBAL withheld); source SECTIONAL: **0 predicted GLOBAL, 448 predicted SECTIONAL**.

**Interpretation is NOT "87% physical mechanism discovery."** Model success among classifiable single mode specimens is strongly driven by always selecting SECTIONAL for 448 sectional failures. On physically global cases with a definite prediction, global sensitivity is only `68/148 ≈45.9%` (single-section), `71/145 ≈49.0%` (built-up). A simple always-sectional majority decision would match `448/598 ≈74.9%` original physical class labels overall; this is a **post-result descriptive context**, not a preregistered predictive comparator. Multi-source experimental clustering, original literature label interpretation, nonlinear imperfection sensitivity, coupling and model assumptions all matter. No significance test or source-group holdout was performed. The two source-method variants both failed to identify a substantial share of global physical failure mechanisms.

For the **same 593 records decided by both**, single-section method had **516** correct (77 wrong) and built-up method **519** correct (74 wrong); difference of 3 cases is exploratory and not demonstrated generalizable improvement. The source reported mode and critical elastic failure are different physical quantities (observed ultimate mode versus idealized computed elastic bifurcation thresholds); discrepancies do not prove the original material tests wrong or that a new BHS model is right.

### Original first-result evidence and code

First source-only actual B2 GitHub CI [48951155276](https://github.com/busrakisik/inverse-materials-design/actions/runs/48951155276), **SUCCESS 9+9+14 = 32 adversarial software checks**, 4 official SHA-verified CSVs reloaded after verifying two frozen analysis protocols. First original aggregate `bhs_v1224_b2_first_mechanics_threshold_vs_observed_mode.json` **3,245 bytes**, SHA-256 `211e0a77674ccdf4a7454f7e2d7fcc8672f42856545ee49bfbef61715c39a017`, GitHub artifact ID `16607395204` downloaded and independently ZIP/JSON SHA-checked. Source code `scripts/bhs_v1224_b2_elastic_onset_vs_experimental_modes.py` Git blob `f0ae05ae78c76d9ff398f3f6987bc84b8265abe5`; 9 B2 software tests. These source-only aggregate artifacts have NO original row-level data, individual specimen IDs, geometry labels or copyrighted force curves.

## 4. What is physically established, and what is not

**VERIFIED physical experimental evidence:** Author-reported real tested specimen failure-mode categories are accessible and distinct from retrospective DSM technical grouping; 1,194 original specimens with 17 raw mode strings and mixed labels. A predeclared physically grounded elastic critical-order approximation has now actually been compared against 598 pure reported failure modes and has weak sensitivity for the global mechanism, an important negative model-adequacy finding.

**NOT independently established:** ground-truth failure modes from original synchronized images, source-specific correspondence between source camera and mechanical measurements, original experiment chronology and candidate pool; pre-measurement status of coupons and all computed critical buckling loads; calibrated probabilistic likelihoods for those physical mechanisms; full Bayesian hypothesis search using posterior and action-conditioned acquisition on these engineering cases; source study group-disjoint out-of-sample confirmatory performance; any real BHS advantage over properly matched GP/RF or physical laboratory savings.

The original V11 real crossed-barrel RETROSPECTIVE DEVELOPMENT result remains **unfavorable**: GP–ARD EI final regret 7.363 J, RF–UCB 8.983 J, old BHS v5 statistical kernel portfolio 9.368 J, random 15.951 J. V12.21 first synthetic conditional-vs-fixed advantage was **zero**. V12.22 original posttest GCS signatures had 12,448 NEITHER cases. All prior results and honest negative failures remain protected.

## 5. Next physical science milestone

The source DOI/label evidence finally supplies physically meaningful **mechanism response classes** for studying calibrated likelihoods, but cannot justify testing the original full BHS as a competitive sequential experimental selector. Next, establish study-level grouping by the original `Test_ID` study identifier, independent specimen-level verifications and source-available geometric/material inputs. On future **new** prospective or independently controlled studies, predeclare physical model priors, likelihood calibration and holdout groups; compare with strong GP/RF under actual identical experimental action costs and with observed valid counterfactual support, or plan a real experimental collaboration.

**DO NOT** merge the research draft PR, publish a new Zenodo version, edit the public default, redistribute Bristol noncommercial original rows, or send a duplicate initial source inquiry. The prior Dr. Snapp inquiry is already sent and unanswered; this independent source breakthrough did not require it.

**Decision: `REAL_PHYSICAL_MODE_SOURCE_EVIDENCE_AND_SIMPLE_MECHANICS_FALSIFICATION_GO; END_TO_END_PHYSICAL_BHS_AND_FAIR_GP_RF_POLICY_COMPARISON_NO_GO`.**
