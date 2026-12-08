# Proposed BHS v1.1.0 — Scientific Audit and Evidence-Gated Research Software

**PREPUBLICATION DRAFT · 8 December 2026 · NOT A PUBLISHED GITHUB RELEASE OR ZENODO RECORD**

This proposed version follows the historical `v1.0.1` publication of 2 August 2026 (Zenodo record DOI `10.5281/zenodo.21761835`), whose primary emphasis was citation/provenance metadata. The present candidate reflects substantial *later, development-stage* implementations and independent source audits. A distinct new Zenodo version DOI must not be invented or reused before the record is actually published.

## What has changed since v1.0.1

- **Research evidence and real-data reference comparisons:** reproducible NIST retrospective development studies with seed/budget rules, model-adequacy diagnostics and adverse calibration results; a separate 600-design × 3 physical toughness replicate retrospective benchmark under equal 16-design/48-response budgets. These were **development studies, not independent prospective tests**.
- **Bayesian and search software:** executable mathematical posterior updates, statistical kernel selection components, PUCT prototype, reproducibility/CI contracts, and a later **two-model nested predictive hypothesis-discrimination component** with sequential updates and one-step expected information gain. The two nested regressions are not authenticated physical failure mechanisms, and the PUCT prototype is not verified observation-contingent scientific planning.
- **V12.13–V12.15:** pinned external ferritic Fe grain-boundary data ingestion, exact identity/checksum validation, group-split inspection, and per-feature pre-expensive-calculation lineage analysis. Publication/column presence is not decision-time access proof.
- **V12.16:** a preregistered original author example failed a strict original-input-versus-published `structure_unrel` geometry equality check: 42 atoms, identical lattice but **0.4521222246251549 Å maximum species-aware displacement**, versus a **pre-frozen 0.001 Å threshold**. The negative result remains intact.
- **V12.17:** audited 11 code entrypoints and established exactly what the implemented full-hypothesis architecture does **not** yet prove. Bayesian arithmetic is implemented; authenticated scientific likelihoods, a single end-to-end source-backed hypothesis policy, real experimental cost allocation and observation-contingent planning are not demonstrated.
- **V12.18:** an executable two-nested-predictive-structure statistical prototype and 25 adversarial tests; its first *invented* four-design scenario produced **only 2.947743603209929 × 10⁻⁶ nats** of expected model identity information. This weak synthetic result was retained without tuning the fixture to improve apparent success.
- **V12.19:** source records and software admission gate to distinguish the **original 2020 crossed-barrel** force/displacement data from separate 2021 expanded simulations and 2022/2024 physical datasets. Original per-trial raw curve-to-replicate identity remains **unverified**.
- **V12.20:** inspected published 2024 GCS experimental campaign methods and independent author code; introduced decision-stage feature gates (planned design, printed/measured, Instron-tested, reviewed, postpublication) with synthetic anti-leakage tests. Archived response records cannot provide missing physical results for *alternative experiments a new policy would have chosen*; honest counterfactual acquisition comparison remains unidentified. Published totals **25,387 attempts, 13,250 valid** are quoted from the paper, **not rederived from source CSV**.

## Important actual negative experimental evidence (must not be hidden)

| Comparison scope | Method | Reported mean final simple regret | Valid inference |
| --- | --- | ---: | --- |
| Physical 2020 crossed-barrel RETROSPECTIVE DEVELOPMENT (five seeds; equal selected budgets) | GP–ARD EI | **7.363 J** | Strong reference, lower is better |
| Same scope | RF–UCB | **8.983 J** | Strong reference |
| Same scope | Inherited BHS v5 **kernel portfolio**, NOT full system | **9.368 J** | Worse than GP and RF on mean in this development study |
| Same scope | Random | **15.951 J** | Weaker reference |

The NIST retrospective development experiments also did not establish a BHS win over GP–EI (reported normalized regret `GP–EI 0.0250` vs `BHS–BMA–EI 0.1392`), and predictive intervals were substantially undercalibrated. Preserve both original published development failures and the original source data caveats.

**No independently established BHS superiority, full-hypothesis physical mechanism identification, validated DFT acquisition, autonomous physical experiment, real-world cost saving, prospectively calibrated scientific likelihood or independent confirmatory policy comparison is claimed.**

## Evidence references (immutable scientific statements, not release hype)

- [Original NIST developmental results](https://github.com/busrakisik/inverse-materials-design/blob/bhs-scientific-audit/README.md) (canonical earlier default report and linked primary JSONs).
- [Physical V11 retrospective component comparison](https://github.com/busrakisik/inverse-materials-design/blob/bhs-scientific-audit/research/BHS_REPLICATE_POOL_V11_RESULTS.md).
- [V12.15 input-feature provenance and coverage](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1215-feature-provenance-evidence/research/BHS_V1215_FIRST_PRECOMPUTE_FEATURE_AUDIT.md).
- [V12.16 strict sample mismatch](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1216-first-lineage-evidence/research/BHS_V1216_FIRST_AUTHOR_INPUT_LINEAGE_AUDIT.md).
- [V12.17 implementation readiness](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1217-architecture-evidence-archive/research/BHS_V1217_FIRST_ARCHITECTURE_READINESS_RESULTS.md).
- [V12.18 weak fabricated discrimination](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1218-first-synthetic-evidence-archive/research/BHS_V1218_FIRST_SYNTHETIC_HYPOTHESIS_RESULTS.md).
- [V12.19 original 2020 source-access failure](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1219-trace-source-evidence-archive/research/BHS_V1219_FIRST_TRACE_SOURCE_ACCESS_AUDIT.md).
- [V12.20 2024 campaign access and missing counterfactuals](https://github.com/busrakisik/inverse-materials-design/blob/bhs-v1220-campaign-source-evidence-archive/research/BHS_V1220_FIRST_ADTS_DECISION_TIME_NO_GO.md).
- [First V12.20 audit workflow, 228 software checks](https://github.com/busrakisik/inverse-materials-design/actions/runs/43443412679).
- [Independent exact V12.20 audit reproduction](https://github.com/busrakisik/inverse-materials-design/actions/runs/43444153995).

**Citation rule:** any empirical result is tied to the exact method scope, historical source, fixed development seeds and scientific result; a software version DOI does not itself make experimental evidence independent. Cite the precise Git commit and corresponding evidence report.

## Scope and rights

- This is **research software under MIT**, with explicitly scoped historical evaluations and a strict no-score evidence gate.
- Source datasets underlying third-party studies are **not included by reference under the software MIT license**. The 2024 OpenBU experimental data is reported under **CC BY-NC-SA 4.0**; data access and commercial use require independent license review.
- Protected heldout seeds, old scientific evidence, first failures, prior draft/unmerged pull requests and historical release tags are not altered.
- Full BHS, prospective physical model comparison, legitimate experimental acquisition evaluation and source-time feature audit remain open research work.

## Release gate (not yet satisfied by this document)

A future actual publication must use a **single immutable reviewed commit**, confirm all repository files intended for distribution and applicable licenses, run the frozen code contracts on that commit, prepare matching Zenodo metadata and citation fields, and explicitly choose how new versioning is linked to the older Zenodo record. Do not publish a tag from a mutable branch and describe unrelated unmerged drafts as having been independently peer-reviewed. No GitHub release/tag or new Zenodo record has been created by preparing this document.
