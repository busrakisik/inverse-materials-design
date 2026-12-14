# V12.37 — physical baseline, forecasting challenge, equal-budget replay and external source results

14 December 2026. Draft PR #44. Three completed GitHub Actions runs: 49233904393 (job 151464056110, 5/5 tests), 49234135964 (job 151464823974, source inventory), 49234419191 (job 151465744110, 4/4 tests). Figshare archive DOI 10.6084/m9.figshare.24560773.v1, SHA256 c3876fceed4cb9752ecc6c474d9e48e04ca03d5d03f35371de636a20148846cc. All numeric results are retrospective, no independent external validation of this observable.

## A. Physics reference

Euler–Bernoulli simply supported center point load, quarter-span moment FL/8, predicted extreme-fibre strain contrast |F|LD/(8EI). Source original paper DOI 10.1061/(ASCE)ST.1943-541X.0002747 section 2.2 and Table 2 confirm approximate 2390 mm span, tabulated L=2387 mm, gauges at L/4; section 4.1 already performs a related instrument consistency analysis. This is not a novel physical law or a reproduction of the full source regression. Restrictive chronological load prefixes yielded 46 observations across 7 specimens for 0.05–0.25 Mel and 90 at 0.05–0.40 Mel, with as few as one observation in a specimen in the primary window. Equal specimen mean measured/theoretical magnitude ratios left/right 0.8671789/0.8827213 (range 0.8276779–0.9244285), sensitivity 0.8831411/0.9014968 (range 0.8727823–0.9175950). The source headers round thickness and use E=200 GPa. Differences may reflect supports, force transfer, clock matching, geometry, instrumentation, and reference model; no causal attribution, sensor calibration, or generalization. Small sample and absolute-value comparison do not establish sensor sign accuracy.

## B. Forecasting challenge

5432 eligible next-frame observations in 6 specimens, two thickness groups. Same observations in both retrospective split designs. Forecasts are conditional on historical eligible consecutive frames, observed prior bilateral optical processing availability, and 5–20 s horizon; selection involves availability of later target and does not establish real-time deployment feasibility. Current/previous optical history available to persistence and extrapolation. No target stage or future strain inputs. MAE in m^-1, equal specimen weighting:

| Method | Thickness holdout | Specimen holdout | Thickness holdout after event |
|---|---:|---:|---:|
|zero symmetry|0.08739875|0.08739875|0.21577782|
|training median|0.08589003|0.08571981|0.21095486|
|persistence|0.00112992|0.00112992|0.00210347|
|linear extrapolation|0.00098949|0.00098949|0.00131430|
|ridge load|0.03647198|0.03513925|0.05511471|
|ridge load + gauge|0.05346612|0.03072481|0.11465690|
|ridge optical history|0.00124478|0.00115248|0.00239386|
|ridge all|0.00135998|0.00128628|0.00250238|
|HGB load|0.03924850|0.01212991|0.08428155|
|HGB load + gauge|0.03776832|0.01253940|0.08188193|
|HGB optical history|0.00835901|0.00132364|0.02212336|
|HGB all|0.01091166|0.00120654|0.02583203|

Linear extrapolation has lowest macro error in both splits (12.43% below persistence); learned alternatives do not beat it. Two thickness groups, shared source, prior development on cohort; not a fresh external validation. This comparison targets processed observation asymmetry rather than full FE prediction, failure probability, or independent physical law. No-optical-history input sets still contain global DIC force/moment and first-point transverse proxy. Preserve negative result.

## C. Equal-budget acquisition replay

Post-forecast follow-up, 5436 eligible archived bilateral observations (6 specimens). Two initial measurements shared, one per block of 4,8,16. Same exact number of queries per trial for all policies. Candidate schedule and eligibility known retrospectively; target not used in query decision. Input drift thresholds trained on other nominal thickness only. At unqueried frames, use time-scaled nonnegative extrapolation from last two queried frames. Queried frames observed exactly in replay; MAE includes their zero reconstruction errors. Query count is not monetary cost. All per-trial metrics and selected indices in run artifact.

| Block | Queries | Periodic-middle | Periodic-end | Random (30 seeds mean) | Gauge trigger | Displacement trigger | Joint trigger |
|---|---:|---:|---:|---:|---:|---:|---:|
|4|1371|0.001552514|0.001588371|0.001930487|0.001711688|0.001794153|0.001660100|
|8|692|0.004669786|0.004474036|0.005392970|0.004702759|0.004547508|0.004522243|
|16|354|0.009292182|0.009749710|0.010746081|0.009375782|0.009699068|0.009634987|

Best periodic macro baseline wins at all 3 budgets. Sensor triggers outperform random macro at all budgets but not best periodic; joint at block 8 is close but worse. Gauge trigger at block16 beats periodic-middle on 3/6 specimens, fails on other 3. No general adaptive advantage established. Random seeds are algorithmic replays, not independent physical experiments. The reduction in queried frames is a simulation conditional on archived availability, not a demonstrated lab cost reduction. The fixed candidate set is defined using archived DIC validity, not proven observable before measurement. Do not optimize these results and call same cohort a holdout.

## D. External material source

UC San Diego, Morrison and Wilson, Zenodo DOI 10.5281/zenodo.22087404 v1, published 2026-08-24, CC BY 4.0. Versioned archive.zip downloaded, 11959958 bytes, publisher MD5 0208d14ad7266a0826ddda590a44352d matched; SHA256 087fb4647344d07833f542475c71cb0c4d64b1f62b59cb44435cc1ad5cc99d46. 67 files: 55 CSV, one F90, one MD, nine PDF, one TXT. CSV paths classify BB 4, CNS 14, GP 5, MC-C 8, MC-W 24. No numerical values inspected. Independent institution but distinct specimen families, no pooling with Imperial bilateral optical dataset. Before opening outcomes, inspect documentation, source specimen inventory, units, loading ramps and parent-material dependence; freeze a constitutive-law comparison against established elastic/plastic and history-dependent baselines with parent-group split. The 55 files do not establish 55 independent material batches.

## Decision

Do not promote current ML or trigger policy as superior. Maintain simple forecast and periodic acquisition as empirical reference, with explicit limitations. Next scientific work should focus on physically meaningful history-dependent constitutive comparison on the separate source, then an independently pre-specified external decision benchmark with actual measurement availability and costs. Established literature includes Huan et al. 2024 Optimal experimental design: Formulations and computations, Acta Numerica, and NIST 2022 Benchmarking Active Learning Strategies for Materials Optimization and Discovery. BHS novelty remains unproven. No protected default merge, no Zenodo publication change, no raw data redistributed.