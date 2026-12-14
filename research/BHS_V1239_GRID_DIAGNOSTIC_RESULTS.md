# V12.39-B — integration-grid diagnostic results

14 December 2026. Run 49239368857, job 151481874091, successful (4/4 tests). Code frozen at 42dc191763e57389919d4db29f1a21ff94a8ae55 before nonlinear benchmark outcome inspection. Same pinned UCSD source, 24 wall coupons. Three fixed unfitted parameter reference cases taken from prior optimizer starts; no calibration in this diagnostic.

| Case | Backward Euler sampling MAE MPa | Exponential sampling MAE MPa | Full-grid integrator disagreement MPa | Sparse-grid integrator disagreement MPa |
|---|---:|---:|---:|---:|
| AF1 |1.617402729|4.78014e-11|0.045103110|1.662078038|
| AF2 |1.929441904|4.74273e-11|0.044215115|1.960501593|
| AF2+Voce |3.079997994|2.76144e-11|0.103305549|3.182341518|

The exact exponential backstress evolution assumes a monotone imposed strain segment and fixed plastic-flow direction over each plastic increment. For these reference cases and archived ramp sampling it is effectively partition-invariant to numerical precision. This does not guarantee partition invariance for unseen within-step reversals, other data, all parameter sets, or the author's three-dimensional cm2. Backward Euler exhibits material grid sensitivity at the sparse training resolution. The two integrations agree closely at full resolution for the three fixed references, but this is not a bound on fitted-model differences. V12.39 stress MAE ranking must be re-evaluated by fitting and predicting consistently using the exponential method, not correcting the published MAE by the fixed-case diagnostics. Next: rerun all nonlinear folds using exact scalar integration, assess reversals and loading-history group holdouts, and benchmark source cm2 only if independent reproduction is possible. Preserve all negative results including path-work discrepancy. No external validation, new material law, BHS superiority, or physical action authorization. No raw records committed.