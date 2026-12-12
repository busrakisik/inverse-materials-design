# V12.29 — finite persistent-model identifiability audit

This is an analytical development milestone, not a physical validation.

## Scientific scope and literature
Optimal experimental design for model discrimination is established, including Bayesian information objectives (Dehideniya et al., DOI 10.1007/s11222-022-10078-2). Practical parameter identification and competing-model discrimination are distinct aims (DOI 10.1016/j.mbs.2026.109710). Neither ordinary mutual information nor total variation is a new invention. The research question for BHS is whether explicit evidence admission, observation-channel separation and robust discrimination can improve real experimental decisions under equal resources. That contribution remains unproven.

## Persistent response models, not labels
A specimen outcome changes with geometry. A model is instead a shared predictive law that supplies a distribution at each feasible geometry, conditional on an explicit nuisance alternative. Physical candidates for later expert review include an independent-mode response law and a coupled nonlinear response law with measured imperfections and connection effects. Neither is specified or fitted sufficiently here to support numerical physical likelihoods. The observation channel must be modeled separately; no stage label is treated as a global physical model.

## Necessary pairwise discrimination check
For every cross-model pair of nuisance alternatives, compute total variation between the predicted joint observation laws of a fixed experiment plan. Under equal prior probabilities for that pair, the optimal classification error is (1-TV)/2. A collision means this pair cannot be distinguished by this plan under the supplied assumptions. A positive finite minimum rules out exact pair collisions only in the enumerated alternatives; it is not a guarantee of composite-model identification, causal identification, a uniform classifier, or discrimination for continuous or unrepresented nuisance values. Mixtures of variants may still overlap. Pairwise error is not the realized error of a single multi-model classifier.

The joint law is a product conditional on a persistent model and nuisance alternative. This assumption must be checked with independent blocks and shared calibration effects. It is not valid for arbitrary correlated observations or independently changing nuisance values. Restrict plans to unique named experiments, positive costs and finite bounded outcome spaces. Compare prespecified fixed plans by minimum pair separation under budget. The result is conditional, not an adaptive policy or a safety decision.

## Exact analytical counterexample
Two hypotheses, SAME and OPPOSITE, have a persistent binary nuisance U. For SAME, A=U and B=U; for OPPOSITE, A=U and B=1-U. Each experiment alone has cross-model collisions and a minimum pairwise distance of zero. Together, the predicted support is disjoint for every cross-model pair, giving a minimum distance of one. No physical experiment is represented. If U can change separately between A and B, that result no longer follows. A uniform random U also makes each individual marginal identical across models. Joint support separation explains why a plan may be useful although individual actions cannot separate models.

## Next evidence gate
Obtain raw synchronized displacement/force records and verified trial mapping. The relevant 2016 full-field built-up column experiment abstract documents six physical tests; original raw records and historical decision-time logs remain unverified. Define actual response laws, nuisance ranges and shared versus trial-specific parameters with a structural specialist. Freeze a development/holdout split, external observation review, calibration and equal-cost baseline comparison before outcomes. No historical result is promoted to prospective evidence. No physical calibration or policy superiority is claimed.
