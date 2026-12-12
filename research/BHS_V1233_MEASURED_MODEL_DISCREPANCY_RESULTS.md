# V12.33 — First measured model discrepancy results

12 December 2026. Frozen specification: commit c1f5ff7ed0b37015331ece12efc5318ef47d4657. Original source version 1 DOI 10.6084/m9.figshare.24560773.v1, archive SHA-256 c3876fceed4cb9752ecc6c474d9e48e04ca03d5d03f35371de636a20148846cc. Source article DOI 10.1016/j.dib.2024.110122. Source header audit 48986295805 and numeric run 48986442360 completed successfully; three contract tests passed. The first measured comparison uses left optical files of seven physical specimens and three reused nominal-thickness simulations. Right optical files provide within-specimen sensitivity only.

## Results

| Trial | Source event test min | Source event simulation min | Before MAE % | After MAE % | Peak moment overprediction % | Matched test branches |
|---|---:|---:|---:|---:|---:|---:|
| T3S1 |112.905|86|4.2933|12.2997|1.5404|44/45|
| T3S2 |113.233|86|4.9322|11.2622|1.4825|44/45|
| T3S3 |113.2565|86|4.2880|10.8383|0.8931|44/45|
| T4S1 |134.4033|113|5.0395|9.6943|4.6513|44/45|
| T4S2 |134.3383|113|4.7636|12.1995|3.6367|45/45|
| T4S3 |134.026|113|4.8159|12.3998|3.0862|44/45|
| T5S3 |155.9048|155.5833|5.8844|8.9850|0.4281|44/51|

Normalized moment MAE = mean absolute moment discrepancy over 21 common-displacement grid points, divided by that specimen's whole recorded peak absolute moment, then averaged over accepted branches within a phase. Specimen-equal macro before 4.8595574705%, crossing/differing stage 5.1173888829%, after 11.0969754732%; ratio 2.2835362151. 309/321 physical branches matched (215 before, 31 crossing/differing, 63 after). All seven primary left series and all six available right series have higher after-phase than before-phase error. Last branch mismatch stopped matching in six primary trials; T5S3 has seven unmatched physical branches. No extrapolation or replacement. Simulation peaks exceed all measured whole-record peaks by 0.4281–4.6513%. Source-assigned event times verified directly at original row indices, not independently adjudicated. Source comments place T3 physical events in (4,1+) versus simulation (3,1-), T4 physical in (4,2-) versus simulation (4,1+), T5 both (5,1+). Clock offsets are therefore accompanied by reported loading stage differences; these stage annotations are not reconstructed independent cycle labels.

## Interpretation

The supplied model can reproduce peak moment reasonably closely on this cohort yet display substantially larger disagreement later in the loading history. The source event occurs earlier in all seven comparisons, with large differences for nominal 3 and 4 mm families and a small difference for the single nominal 5 mm specimen. This is a retrospective, descriptive discrepancy, not independent predictive validation. Phase is confounded with amplitude, cumulative cycles, damage, geometry and potentially measurement reconstruction. The model uses ideal geometry and calibrated constitutive behavior; these are plausible contributors, not proven causes. Force and moment are mechanically related and not independent corroboration. The same nominal-thickness simulation is reused, so seven specimens do not constitute seven independent model realizations. Right/left optical channels are not independent specimens. Final unmatched branches and missing T5S3 right optical file limit coverage. No structural acceptance threshold, physical likelihood calibration, prospective decision chronology or policy superiority is established.

## Next falsifiable investigation

Separate loading amplitude and accumulated cycling from event phase by matching equal-amplitude branches where possible; if overlap is absent, report non-identifiability rather than causal attribution. Audit processed spatial curvature and genuinely separate strain channels against author definitions, with sensor uncertainty and source alignment documented before numerical analysis. Test whether a controlled response-law extension involving measured imperfections or cyclic damage explains the discrepancy better than the supplied model under matched inputs and held-out physical specimens. Do not fit to these seven and call them independent validation.
