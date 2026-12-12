# BHS V12.21 — First Synthetic Conditional-Lookahead Audit (Original Result Preserved)

**12 December 2026. Source-free, fabricated fixture. Original first GitHub CI SUCCESS; first frozen result was examined before the separate numerical tie correction described below.** This report is an honest scientific negative result about the usefulness of the original diagnostic fixture and a positive software validation, not a result on original physical response data.

## 1. Pre-result protocol and original source

The initial protocol `research/BHS_V1221_TWO_STEP_CONDITIONAL_PROTOCOL.md`, Git blob `4e308064327ddd3dc04581d448c3ece99a7f2320`, was frozen before implementing the V12.21 planner. It was based on independently inspected V12.18 inherited source and literature, not on hidden physical responses. Original implementation `scripts/bhs_v1221_two_step_conditional_design.py`, first Git blob `308a491ad661e5b2b1df345c8e4e1cbebb13215b`; original tests `tests/test_bhs_v1221_two_step_conditional_design.py`, first Git blob `a896c78b4675c8fa61cf70ae6f47d6178de1e57b`.

First GitHub CI `48945402954`, immutable run link `https://github.com/busrakisik/inverse-materials-design/actions/runs/48945402954`, source commit `82da0e493f922c7c50524da38bcebae0b8f624ca`, **SUCCESS with 245/245 software checks**: 17 new V12.21 tests + 28 V12.20 + 24 V12.19 + 25 V12.18 +18 V12.17 + 13 V11 + 120 existing legacy. This does NOT constitute experimental validation.

First original source-free `bhs_v1221_first_conditional_synthetic.json`, produced as GitHub artifact ID `16604118840`, **54,286 bytes**, SHA-256 **`0642dfe804f6aff612dc9f9cc43719b720ed0ceccc674fa9e33bc973fdeecf89`**, independent ZIP download and file SHA verified. The first JSON must not be overwritten or recast as an empirical measurement.

## 2. Actual first invented outcome

Four fabricated designs were held fixed from the V12.18 example; all source features are synthetic public recipe coordinates. Both competing models remain **nested predictive regressions**; assumed coefficient prior SD 10 J and assumed Gaussian noise SD 5 J are uncalibrated.

| First proposed design | Immediate model-ID information (nats) | Total assumed two-step model-ID information (nats) | Added conditional advantage over best fixed-second plan (nats) | Does second chosen design change with hypothetical observation? |
| --- | ---: | ---: | ---: | --- |
| fabricated-a | 0 | 0.000014518405787367069 | **0** | No |
| fabricated-b | 0.000002947743603209929 | 0.000018637860782129238 | **0** | No |
| fabricated-c | 0.000002498465838773889 | 0.000014955256693080047 | **0** | No |
| fabricated-d | 0.0000000005512296175069764 | 0.000018637860782326698 | **0** | No |

The original code selected `fabricated-d` as the maximal computed two-step first action, while the inherited one-step method selected `fabricated-b`. However, **the computed two-step difference d minus b is only about 1.97×10⁻¹⁶ nats**. This is not defensible as a different scientific selection or any gain. The value is a numerical near-tie that the first code resolved by default floating-point ordering.

The first real-history update in this synthetic test was **not real**: an invented `12 J` result was revealed after the first selection. The subsequent synthetic planner selected `fabricated-b`; posterior odds were approximately `P(H_ADD)=0.49999888005582394` and `P(H_TWIST_THICKNESS)=0.5000011199441761` — essentially uninformative. In this fixture **every first-action model-mixture integration branch selected the same second candidate for each given first action**. No actual observation-contingent second-action advantage was seen. The mathematical branch updates are implemented and adversarially tested, but capability cannot be reported as experimentally beneficial from this fixture.

## 3. Numerical tie correction — transparently post-first-result

**Problem found only after viewing the original first run:** claiming that the first two-stage policy selects `fabricated-d` instead of `fabricated-b` because of an EIG difference of `~2e-16` would mislead users about the strength of the evidence. This is more than an ordinary formatting problem because a tiny numerical difference can change the selected first action.

Introduce **one explicitly post-result numerical-stability amendment**: define `FIRST_ACTION_ABSOLUTE_TIE_NATS=1e-12`. For final first-action selection (and for reporting the greedy initial reference only), treat alternatives within 1e-12 nats of the numeric maximum as indistinguishable and select the lexicographically first candidate. This threshold is well below the original reported approximate `10^-5` two-stage information and is NOT a fitted empirical hyperparameter or an improvement threshold. Do not alter predictive regression priors, likelihoods, quadrature, candidate feature definitions, synthetic outcomes, published first artifacts, historical negative baselines or protocol.

The model-integrated two-stage scores and branch actions remain unchanged; the correction only prevents spurious precision from promoting a different first candidate. Any future real scoring remains prohibited. A new CI is required to prove the corrected tie rule; it does NOT replace the original first run. Any future real-data experiment would need an independently justified tie criterion, different calibrated likelihoods, source time eligibility and a separate preregistered study.

## 4. Scientific conclusion

**Operational numerical observation-contingent software was implemented** and supports hypothetical posterior updates, complete first-stage branching, expected future value, and the under-the-model conditional-vs-fixed finite-horizon inequality. **No evidence of useful observation-contingent advantage was found in the first frozen fabricated fixture.** Even the apparent different first action was a machine-level near tie, not a meaningful improvement. Negative V11 old-kernel physical development results (GP–ARD EI 7.363 J, RF–UCB 8.983 J, inherited BHS v5 kernel 9.368 J), V12.18 weak first EIG and V12.19/20 external source gates remain unchanged.

No 2020/2024 real outcomes, source raw traces, physical mechanism labels, newly performed laboratory experiment, calibrated costs, cost savings, independent held-out performance or true full BHS comparison entered this work. Dr. Snapp has already been contacted by the researcher; source correspondence is awaited but is not required for the independent software milestone. No repeat initial correspondence was sent.
