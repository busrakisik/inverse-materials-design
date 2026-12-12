# V12.28 — Observation-channel identifiability audit

12 December 2026. No physical calibration performed. The V12.27 protocol and source files remain unchanged.

## Source-access audit
- Lama Salomon, Fratamico, Schafer and Moen (2016), https://www.aisc.org/globalassets/continuing-education/ssrc-proceedings/2016/full-field-cold-formed-steel-column-buckling-measurements-with-high-resloution-image-based-reconstruction.pdf : abstract documents full-length 3D plus time reconstructions for six built-up column tests. Original point clouds, load synchronization, rights, and decision-time logs have not been obtained. This is a particularly relevant measurement-development candidate, not an independent cohort.
- Pawlak (2026), https://doi.org/10.18150/M5N88A : repository indexed metadata lists six JPG files under CC0, not a raw displacement-field time series. Direct repository access was denied; no files inspected.
- Paczos, Plust, Pawlak and Rychlik (2026), https://doi.org/10.18150/VX9XLQ : repository indexed metadata describes compression measurements, imperfections, scan geometries and finite element results. No individual files inspected. Distinguish pre-load scans, measured responses and simulated results.
- ETH DOI 10.3929/ethz-b-000639467 remains inaccessible in this review. No source is admitted for physical likelihood estimation. No new measurements or probabilities are claimed.

## Mathematical counterexample
For equal prior mass on two hypotheses, consider three outcomes: resolved L, resolved G, unresolved. Candidate A has rows (1,0,0) and (0,0,1). Its total mutual information is one bit, solely from whether a measurement resolves. Its expected conditional resolved-content information is zero. Candidate B has rows (0.9,0.1,0) and (0.1,0.9,0): total and resolved-content information both 0.5310044064 bits. Equal costs lead the original total-information ranking to select A; a resolved-content objective selects B. This is an exact analytical counterexample, not a physical result.

Let R indicate whether Y resolves. Since R is a deterministic function of Y, the chain rule gives I(H;Y)=I(H;R)+P(R=1) I(H;Y|R=1)+P(R=0) I(H;Y|R=0). All three terms are nonnegative. Report all terms and resolution probability. The alternate ranking uses the finite-scenario minimum of the resolved-content term per cost and a worst-scenario coverage floor. This is a different objective, not an improvement theorem: missingness may carry valid scientific information if an externally calibrated observation process establishes its meaning. Conditioning on resolution changes the hypothesis distribution; the implementation uses the conditional prior, not the original prior. Neither criterion proves causal identification.

## Remaining identification issue
V12.27's stage categories describe specimen outcomes, not necessarily persistent competing physical models across candidate geometries. A global prior over a specimen-specific outcome is generally inappropriate when design changes its distribution. Before policy evaluation, define a common latent model parameter or competing response laws shared across the candidate universe, with candidate-specific predicted outcome distributions; distinguish the observation channel from the physical process. Do not silently reinterpret H. Require expert-approved stage definitions, common labels, externally reviewed same-trial evidence, independent development blocks, and a prospective decision log. No physical policy comparison is authorized.

## Scope
The companion implementation and analytical fixtures test decomposition, edge cases, label mismatch, coverage, scenario sensitivity, and deferral. No physical calibration, measurements, or external superiority claim. Retain all earlier negative results.
