# BHS V12.23 — Frozen deformation-mode source-admission and node-rotation protocol

**12 December 2026. Source-only paper, public repository landing page and author methodological prose inspected BEFORE running the first supplementary archive download or viewing its member filenames. This is not a blind physical experiment or scored Bayesian model comparison.**

## Motivation: a physical falsifier, not curve shape as an invented cause

V12.22 proved independent access to 12,705 source-authenticated *processed* force–displacement curves from Silverman et al. (2026). Under predeclared heuristic posttest flags, LOCAL_ONLY 5, SUSTAINED_ONLY 249, BOTH 3, NEITHER 12,448. These flags do **not** establish which material structure actually underwent local buckling, global buckling, fracture or plastic collapse. The 2026 curves do not include independently matched deformation imaging. Never train on these flags as if they were true failure labels.

A distinct external source provides real observed geometric buckling modes: Meijer, Shaik, McDermott & Jaeger (2026), *Diffusive buckling fronts in lattice-based metamaterials*, PNAS Nexus **5** pgag272, DOI `10.1093/pnasnexus/pgag272`. The paper describes 3D-printed simple cubic lattice compression by Instron 5600 at typical 0.5 mm/s with a Sony alpha 1 side-view camera, repeated testing and 90° rotations across runs. The authors distinguish modes by measured **node rotation patterns**: neighboring nodes counter-rotate during local buckling, whereas co-rotating rows and one-sided lateral displacement characterize global buckling. The authors directly caution that the force–strain relationship alone does **not** identify the buckling mode. The test specimens are not the Silverman 12,705 GCS shells, and labels cannot be transferred across sources.

**Competing physically falsifiable rival statements:**

- `H_LOCAL_COUNTERROTATION`: at/after a correctly time-aligned onset in a lattice, visible adjacent center nodes in an explicitly selected front-view 2D plane preferentially rotate in opposite directions. Observable `s=mean(sign(theta_i)*sign(theta_j))` over predeclared adjacent horizontal pairs should be negative, and a representative local shear/buckling field should show local alternating rotation. Falsified by reliably tracked high-magnitude same-sign neighbors at onset under the same camera and 3D plane.
- `H_GLOBAL_COROTATION`: at/after onset, visible nodes within a horizontal row preferentially rotate in the **same** direction, and the middle row moves transversely as a group. Observable `s` should be positive, with independently measured lateral shift. Falsified by reliable repeated neighboring counterrotation without coherent side displacement in the corresponding view.
- `MIXED/ABSTAIN` is mandatory for ambiguous, missing, weak, asynchronous, nonfront, multi-plane or insufficient data. A side view can be different from the physical front after rotating a 3D specimen, so camera pose/plane metadata must be authenticated; pseudo-angular signals without node tracking cannot claim a mode.

These are predictions grounded in original author observations, **not a demonstration that BHS has beaten any model**. Hypothesis posterior odds require independently justified measurement errors, sample IDs, experimental design availability and material calibration; there is no likelihood fit in V12.23. A high-level paper statement is not sufficient to assign individual experimental labels.

## Specific source to verify *before* looking at experiment content

Official University of Chicago Knowledge **source catalog** `https://knowledge.uchicago.edu/records/gcrgr-b6n12`, published 2026-08-12, lists `pgag272_supplementary_data.zip`, 9.8 MB and **MD5 `da629ec552a4bf8950a6d427b009cf7b`**. Official file endpoint from its Download link: `https://knowledge.uchicago.edu/records/gcrgr-b6n12/files/pgag272_supplementary_data.zip?download=1`. This listing also hosts the original paper PDF (5.5 MB) but **no presumption** about what's actually inside the supplementary ZIP. The 2026 paper also points to Argonne Materials Data Facility DOI `10.18126/089t-7503`, whose portal is accessed through Globus; a catalog link does not prove direct anonymous data-file access.

**First stage** is strictly ZIP source admission; do not claim it contains paired image/force data before checking. Download only from documented official URL, with hard byte cap <=20 MB, MD5 exact check, valid ZIP format, no encrypted entries and no suspicious absolute/path-traversal member names. Record only source URL, expected/actual MD5, source file size, ordered member names/extensions/byte counts/checksums and coarse file types (no original sample rows, image pixels or video frames in BHS public artifacts). Do not guess what a file contains based solely on filename. No automatic extraction, execution, fitting, reading pixels or manual annotations in Stage 1. If blocked by HTTP/certificate/network/rate limit, output `SOURCE_BYTES_NOT_RETRIEVED` without substituting a third-party rehosted copy. No metadata fabricated.

**Second stage, only after actual manifest inspection**: determine whether there are original matched pairs `(specimen_id, repeat_id, camera_view, synchronized_frame_timestamp_or_strain, compressive_force)` and 2D node locations/directions. For each field, verify which file/source actually contains it and when it was generated. A movie and PDF in the same zip do NOT by themselves prove synchronized image-force pairs. No cross-lab sample labels; 12,705 GCS curves remain separate.

## Proposed mode observables IF trustworthy matched node trajectories become available

A calibrated node tracking table must include `specimen_id`, `trial_id`, `camera_plane`, `strain`, `node_i`, `node_j`, `theta_i_rad`, `theta_j_rad` and trustworthy `same_row`, `adjacent` evidence. A prespecified rotation magnitude floor with measurement uncertainty is required; sign alone for near-zero rotation is meaningless. Candidate empirical contrasts (not thresholds fitted to videos) are paired adjacent-node sign agreement and center-row horizontal displacement at a common onset; explicit mode labels must be verified by author imaging interpretation or independently blind human labels. Hold out different specimens, not every frame as an independent sample, to prevent repeated-view leakage.

The famous ideal circular-shell threshold equations from V12.22 must NOT be applied to these cubic node/bond lattices; they differ physically. Source movie frames are post-compression outcomes and must never be passed to a selection policy as pretest design attributes. Published figures and human annotations used to construct labels must not leak into held-out model development.

## Stage 1 success and future GO gates

- `SOURCE_BYTES_AUTHENTICATED`: actual official ZIP bytes retrieved with verified catalog MD5; immutable archive member inventory produced.
- `PAIRED_FORCE_AND_IMAGING_VERIFIED`: only after actual same-specimen trials, time/strain alignment and camera perspective are validated from source files. The presence of both modalities in *different* experiments is not enough.
- `PHYSICAL_HYPOTHESES_SEPARABLY_TESTABLE`: only when labeled same-instance measured node rotations and their repeatability are independently substantiated.
- `PHYSICAL_MODES_RELIABLY_CLASSIFIED`: NOT granted by a ZIP listing, formulas or tests on fabricated node angles.
- `FULL_BHS_GP_RF_COMPARISON_READY`: remains FALSE because historical adaptive campaigns still do not provide unmeasured alternatives/counterfactuals, policy logging or independent prospective outcomes.

No publication or Zenodo change, no PR merge, no raw source data redistribution, no new BHS effect claim. Preserve unchanged V11 real adverse GP/RF results (GP 7.363 J, RF 8.983 J, old BHS v5 kernel portfolio 9.368 J); V12.18 weak and V12.21 zero synthetic conditional advantage; original V12.22 12,448 NEITHER observations.

## Official source citations

- J.G. Meijer et al. (2026), `https://doi.org/10.1093/pnasnexus/pgag272`.
- UChicago supplemental `https://knowledge.uchicago.edu/records/gcrgr-b6n12` (file MD5 from catalog).
- MDF catalog `https://doi.org/10.18126/089t-7503`.
