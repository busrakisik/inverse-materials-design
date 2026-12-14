# V12.35 — measured bilateral spatial discrepancy

14 December 2026. Source DOI 10.6084/m9.figshare.24560773.v1, SHA-256 c3876fceed4cb9752ecc6c474d9e48e04ca03d5d03f35371de636a20148846cc. Draft PR #42. Original protocol b250dee1a284a40f5ad4a24d061f2536da4c260c; initial run 49218203855 failed its coordinate origin gate after 7 tests passed. Initial-frame-only diagnostic 49218307630 succeeded. Corrected specification e004bfad17ccb5a910231a9bc4a11c2dd8667f1c before phase outcomes. Final run 49218439506 job 151414226431 succeeded, 8/8 contract tests. Six physical specimens with bilateral DIC files; T5S3 excluded from bilateral inference, not imputed. 7431 mutually matched timestamps, global force and moment tolerance satisfied for all, six event rows excluded, 4485 before and 2940 after, no shape-fit exclusions in any of three windows. These are repeated observations, not independent specimens. Shared global force/moment signals are matching checks, not independent sensors.

## Results

Equal specimen means of absolute bilateral quadratic second-derivative proxy differences (m^-1):

| Common current axial interval mm | Before | After | Before symmetric MAE lower bound | After symmetric MAE lower bound |
|---|---:|---:|---:|---:|
| 80–180 |0.0037052191|0.2772966125|0.0018526096|0.1386483062|
| 80–230 (primary) |0.0027366695|0.2143147780|0.0013683347|0.1071573890|
| 80–280 |0.0021145696|0.1556202435|0.0010572848|0.0778101217|

Primary interval per specimen, before/after:
T3S1 0.0015594140 / 0.1884407533;
T3S2 0.0012987089 / 0.1848755237;
T3S3 0.0016457323 / 0.1949225323;
T4S1 0.0034575153 / 0.2302736638;
T4S2 0.0041281152 / 0.2403170245;
T4S3 0.0043305311 / 0.2470591701.
All six increase in all three intervals. Primary macro after/before ratio approximately 78.31; absolute differences are preferable to ratios with small denominators.

## Interpretation and limits

For any equal bilateral prediction k, mean absolute discrepancy to two observations L,R is at least abs(L-R)/2. This is a sharp mathematical lower bound on observation-space discrepancy under symmetry; not the measured error of the actual FE solver, a true-curvature or true-strain bound, or structural acceptance criterion. Approximate quadratic shape proxy over finite spatial interval, free intercept and slope. Decreasing difference with wider window is consistent with spatially localized disagreement but window averages overlap and do not localize an exact buckle. The source article (10.1016/j.dib.2024.110122, section 4 and Fig. 3) already documents asymmetry after buckling and the limited validity of the symmetry assumption, so this is quantitative retrospective reproduction/extension, not a new discovery of asymmetry. No independent holdout, original camera frames or calibrated optical uncertainty; coordinate labels in prose versus author class conflict, mapping checked on initial geometry and code. Initial processed frames are flat, not imperfection measurements. V12.33 y1 is first optical point proxy, not independently measured centroid displacement; use that qualification for V12.33–34. Event phase remains confounded with amplitude/history per V12.34. No evidence of causal attribution or BHS policy superiority.

Next: compare independently recorded strain gauge channels (not the author's duplicated right-field struct), verify units and clock, estimate optical-vs-gauge concordance at comparable phases without conflating different spatial locations. Obtain independent measured initial imperfections and an asymmetric model with frozen geometry and loading before comparative validation. No raw rows committed, no merge or Zenodo changes.
