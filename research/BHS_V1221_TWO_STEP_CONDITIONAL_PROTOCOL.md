# BHS V12.21 — Frozen observation-contingent two-step design protocol

**Frozen 12 December 2026, after inspection of previously committed V12.18 program and earlier source documents, before implementing V12.21 code or running its tests. This is a software-methods experiment, NOT a blinded physical-data study, and no external physical outcome bytes may enter the component.**

## Motivation

V12.17 proved there was no trustworthy end-to-end observation-contingent scientific decision pathway across the eleven inspected entrypoints: the open-loop PUCT prototype branches on candidate identifiers, not hypothetical revealed measurements. V12.18 added executable conjugate updates, posterior model odds and one-step information gain for **two nested predictive regression forms**, not established physical material-mechanism hypotheses. V12.20 established a further source-timing and missing-counterfactual NO-GO for a different 2024 physical campaign. The lack of a response from an external data custodian does not prevent implementing and inspecting the missing *planning capability*.

This work reuses the **unchanged** V12.18 `H_ADD` and `H_TWIST_THICKNESS` models, predeclared 4-D geometry transforms, 0.5/0.5 original priors, Gaussian coefficient SD 10 J, assumed observational SD 5 J, and 16-point one-step expected information gain quadrature. They are *nested statistical predictive assumptions*; they do NOT identify buckling, ductility, fracture, physical cause, or calibrated likelihoods. The V12.18 original synthetic result of **2.947743603209929e-6 nats** from its original four designs remains unchanged, unoptimized and deliberately unconvincing. The 2020 V11 real development outcome also remains unchanged: GP–ARD EI regret 7.363 J, RF–UCB 8.983 J, old BHS v5 kernel portfolio 9.368 J, random 15.951 J (lower is better). This new planner is NOT scored on those labels.

## Scientific motivation and correct limited claim

A fully sequential Bayesian design policy must choose the next action based on **the value actually obtained** from earlier actions. Myopic selection chooses a candidate that maximizes `I(M ; Y_a | D)`, where `M` is the model identity, `D` already revealed data and `Y_a` a hypothetical future observation at candidate `a`. A finite two-step observation-contingent policy instead maximizes:

`Q(a) = I(M ; Y_a | D) + E_{Y_a|D}[ max_{b != a} I(M ; Y_b | D, a, Y_a) ]`.

All candidates are selected from a **finite, caller-provided public design pool**. Nothing in the lookahead samples/reads the true hidden outcomes for unselected candidates. Each hypothetical first observation `y` is integrated from the *current* two-component Gaussian-mixture predictive distribution. Under each branch, clone V12.18's current conditional regression posteriors and their log marginal evidences, update BOTH models with only this **hypothetical** measurement, recalculate hypothesis posterior weights, then select best feasible second candidate using the preexisting one-step objective. No branch may inspect a real response for an unchosen candidate.

The first-stage score sums immediate expected model-identity information and the expected value of the best conditional second-stage action, so it uses **two equal-cost hypothetical observations**. For an **open-loop fixed two-candidate order** given the same budget, each possible second action `b` has value `I(M;Y_a|D) + E_y[I(M;Y_b|D,a,y)]`; consequently the observation-contingent **two-step** score must be at least the best fixed second-action score *under the same numerical quadrature*. The improvement is a formal advantage of choosing from a broader policy class under the assumed model, NOT any measured improvement in physical material selection. There is no extra real experiment or spending: all future observations are integrated mathematically.

This is a deterministic approximate finite-horizon dynamic program (one conditional second step), **not an actual Monte Carlo tree search**, **not PUCT**, not a full hypothesis-centred architecture and not experimental cost optimization. It is not acceptable to name it "physical hypothesis search complete."

## Frozen numerical and computational choices

- First-step hypothetical outcomes: fixed **6-point Gauss–Hermite** quadrature per conditional model component (12 weighted branches total), integrating the mixture `p(y|D,a) = sum_m p(m|D) N(y|mu_m(a),sigma_m^2(a))`.
- Each second-step `I(M;Y_b|D,a,y)` is computed with the **unchanged 16-point Gauss–Hermite** V12.18 one-step routine. This nested quadrature is an approximation, not exact integral or proof of globally optimal policy.
- First-stage greedy/myopic one-step `I(M;Y_a|D)` and second-stage EIG scores use the inherited 16-point quadrature. The first-stage expected `max_b` uses 6-point quadrature, and all fixed-order comparisons reuse exactly those 6-point branches. Do not compare scores estimated using different quadratures.
- Require exactly **two yet-unrevealed candidate IDs**, at minimum. Limit to at most **6 total public candidates** to prevent exponential or accidental mass planning; no arbitrary expansion or parameter search. IDs are sorted and ties broken lexicographically.
- Only the existing V12.18 public source keys `n`, `theta_deg`, `r_mm`, `t_mm` are accepted. Only already revealed, valid, nonnegative scalar synthetic observations are passed to the historical updater. If a Gaussian hypothetical `y` is negative, allow that *inside the speculative branch* and prominently report the nonphysical Gaussian predictive assumption; never treat such a speculative result as a real nonnegative toughness observation.
- All planning model states must be cloned per hypothetical branch; inputs and parent's posteriors cannot be mutated by scoring branches. Recompute original V12.18 posterior odds from log evidence per branch, rejecting nonfinite or invalid values.
- Return a trace containing each first candidate's immediate/expected conditional second/two-stage scores; first-stage chosen candidate, posterior model weights from observed history, **hypothetical branch second-action IDs** with mixture probability weights; a mathematically consistent fixed-second comparator under the same quadrature. Make explicit that branch-weight sums are 1 up to tolerance, and that selecting the first or second action in a synthetic script triggers no real physical experiment.
- For all displayed scores, clamp numerical roundoff less than 1e-8 as V12.18 already does. Reject negative/off-domain first-step metrics outside this tolerance rather than presenting negative mutual information as signal.
- Refrain from reporting the numeric differences as experimental win; no tuning outcomes after seeing the first synthetic fixture.

## Predeclared adversarial software tests

1. Against a generated **manufactured** pool, return finite nonnegative two-stage score and valid hypothetical second actions; reject insufficient pool.
2. The two-stage score is `immediate + expected_second`, branch weights sum to 1 for each first action, each second branch never repeats the first or an already revealed candidate.
3. Conditional 2-step score is not less than best **fixed** second candidate under identical quadrature, with 1e-8 numerical tolerance, because a branchwise maximum dominates maximum of expectations.
4. Verify that different artificial observation values can change the updated posterior, that cloned branch model states are not written back to the real-history parent, and that no actual candidate oracle/source outcome is imported.
5. Repeatability against public candidate reordering, unchanged old V12.18 results, invalid public descriptors, duplicate/unknown observations, improper horizon/unknown numerical control.
6. First synthetic study is frozen without changing a fixture to improve a target metric after seeing outcomes. If the chosen second candidate happens to remain constant under all branches, report that no observed branching in that fixture occurred rather than claiming it did.

## Evidence gates (unchanged)

No original 2020, 2024 or DFT response record is opened or imported. No lab measurements, actual materials improvements, independent holdout tests, physical mechanism likelihoods, calibrated experiment costs, authentic timestamps or complete BHS vs strong baselines evaluation. The new component is **development-only** and must return `scored_validation_allowed=false`, `independent_holdout_used=false`, `physical_mechanisms_identified=false`, `prospective_lab_results=false`, `full_bhs_fair_comparison_ready=false`, `claim_of_superiority=false`, `laboratory_action_allowed=false`.

Data custodian response may unlock future external source audit; it is **not a blocker** for this software architecture milestone. Preserve V11 unfavourable results, V12.16 negative lineage, weak V12.18 synthetic evidence, V12.19–20 no-go gates, previous first failed runs, protected NIST seeds and all preexisting draft PRs. The original public default branch and v1.0.1 release remain unchanged. Further scientific value requires externally validated physical alternative models and source-backed evidence/likelihoods before prospective evaluation.

## Methodological sources

- Huan and Marzouk, Numerical approaches for sequential Bayesian optimal experimental design, *J. Comput. Phys.* 2013, MIT institutional record `https://dspace.mit.edu/entities/publication/77b47218-6e8a-442d-81cc-73a1b7eadf38`.
- Chu and Huan, Bayesian sequential optimal experimental design for nonlinear models using policy gradient reinforcement learning, 2023, `https://www.sciencedirect.com/science/article/pii/S0045782523004280`.
- Gongora et al., experimental design context in mechanical materials, *Sci Adv.* 2020 DOI `10.1126/sciadv.aaz1708`. No original physical responses used for this stage.
