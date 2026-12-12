# BHS V12.22 — First Real Physical Curves and Mechanism Observability Audit

**12 December 2026. Original 12,705 processed laboratory compression curves, but NOT original raw instrument time-series, mechanism-resolved imaging, validated experimental model selection or new BHS policy advantage.**

## Research question and frozen pre-numeric protocol

Can original author-processed force–displacement data (not just one scalar toughness value) support the falsification of two physically interpretable compressive-response hypotheses?

The study protocol `research/BHS_V1222_PHYSICAL_RIVALS_SOURCE_PROTOCOL.md`, Git blob `1c7e888a07251843ba030ef004b7bbad20d080b3`, was frozen **before inspecting any numerical row from these 2026 source files** or implementing the V12.22 screening program. Authors' published methods, software data loader, and three CSV header strings were inspected up front; this protocol is not blinded to their published description. The two response signatures and all numerical thresholds were fixed in that document; **no thresholds were altered after seeing the measured data**.

The independent physical source is Silverman et al., *Data-Driven Nonlinear Deformation Design of 3D-Printable Shells*, *3D Printing and Additive Manufacturing* 13 (2026) 90–100, DOI `10.1089/3dp.2024.0175`. Author repository `https://github.com/samsilverman/nonlinear-deformation-design`, exact inspected commit `d7096226e06b64233f5586bfff5d40627c296a81`. README reports 12,705 processed physical compression experiments, 12 source design parameters including material class and **100 resampled force values per test**. This is separate from the 2020 crossed-barrel V11 600×3 scalar toughness benchmark, the unverified raw 2020 force/replicate correspondence, and the complete underlying 2024 ADTS campaign.

Exactly verified external author Git blobs **AND independently checked actual local source checkout bytes**:
- `parameters.csv`: `74f19a976f99082a4bd74e507dc15435d64cce3e`.
- `displacements.csv`: `38b8a669eef41ed7133e84ccb850df279485c071`.
- `forces.csv`: `21620031891edeeafd9530cbb6479f7e15500e9f`.

Read-only source intake matched all 12,705 IDs between the three tables independently rather than joining only by their row position, and rejected any missing/duplicate ID, disallowed field, impossible source numeric field, negative or nonfinite force or incorrect published total. **All 12,705 records passed the frozen intake. No source outcome rows were committed, uploaded, republished or included in the aggregate artifact.**

## Two rival physically motivated responses, with strict limits

- **H1 localized instability / abrupt postpeak load loss:** sustained early force peak followed by fast loss of load-bearing force, physically consistent with possible localized collapse, buckling or fracture. The force curve alone cannot tell which.
- **H2 progressive load-bearing response:** load remains high over a substantial middle/late travel interval with substantial area under the processed curve, consistent with a progressive folding/crushing/densification response. The force curve alone cannot prove plasticity, folding or recoverability.

These are *rival qualitative physical response mechanisms*, not yet calibrated, individually verified mechanism hypotheses with specimen-level ground-truth. The preregistered post-test signal flags are **screening features only**. They are not posterior likelihoods or prospective candidate-selection attributes, and can overlap or fail simultaneously.

### First actual result: fixed thresholds, all source rows included

| Strict predeclared processed-curve signature | Source records | Interpretation |
| --- | ---: | --- |
| `LOCAL_ONLY` | **5** | Meets abrupt load-loss signature only; no verified buckling label |
| `SUSTAINED_ONLY` | **249** | Meets sustained postpeak support/integral signature only; no verified folding/plasticity label |
| `BOTH` | **3** | Meets both signals, showing neither is a mutually exclusive mechanism label |
| `NEITHER` | **12,448** | Does not meet either strict heuristic; does not mean it has no physical failure mechanism |
| `INELIGIBLE` | **0** | All 12,705 curves had usable positive maxima and accepted source numeric fields |

These categories total **12,705**. Most real experimental responses fall outside both highly specific simple signatures. This is a **negative identifiability finding for the FIRST FROZEN heuristics**, not a reason to loosen thresholds after seeing results, nor evidence that the physical mechanisms don't occur. In particular, no class proportions, ROC, predictive accuracy, posterior model odds or sensitivity/specificity can be validly reported without independent imaged mode labels.

The source six non-overlapping material identifiers (descriptive source category counts only; NOT physical mode rates) are: `PLA=5,207`, `Cheetah=4,025`, `PETG=1,063`, `Armadillo=967`, `NinjaFlex=824`, `Chinchilla=619`. These add to 12,705. The manufacturing material ID is a recipe field, not an independently measured constitutive stress–strain law.

## Historical test and audit evidence

- First source/synthetic GitHub run `48948329535` **FAILED on 9 of 23 unit tests** because a path-type check used `type(path) is Path` instead of accepting actual `PosixPath` instances; this failure was observed in the synthetic checks *before* source outcomes were analyzed. The original first failure is preserved.
- Corrected a single path type validation `isinstance(path, Path)`, updating the workflow pinned Git blob to the corrected script. No physical hypothesis, numeric threshold, author data, observed outcomes, source features or curve algorithm changed.
- First passing actual physical-data GitHub run **`48948382361` SUCCESS 23/23 new synthetic contract tests**, verified all original author source Git blob IDs plus actual file bytes, read all 12,705 published source samples, then emitted the first exact aggregate JSON.
- Source screening script `scripts/bhs_v1222_physical_curve_source_gate.py`, corrected Git blob `a2b9504ba99218886a8c01eb5c25f3349d524588`; tests `tests/test_bhs_v1222_physical_curve_source_gate.py`, original blob `f67f66e0f359d1b923375fe3e207c9e605872c3a`.
- First actual aggregate file `bhs_v1222_first_external_physical_curve_source_audit.json`, **2,206 bytes**, SHA-256 `1bd402fd437acd96b426c10dc00f693a0cbb8c03b30a770e7b9e7739b7e91eb2`, original GitHub Actions artifact ID **`16606080071`**. This report has only program flags, source digests, aggregate count categories and material labels; **no individual measurement rows**. Its exact original bytes were independently downloaded and verified in the working container.

## Necessary distinction: real response data versus real physical mechanisms

**Result A — VERIFIED:** Author-processed physical compression curves, their 12 nominal design coordinates/materials, maximum displacement and 100-force interpolation have accessible, pinned, row-joined source bytes. The original 2020/2024 raw laboratory archives did **not** need to be accessed for this statement.

**Result B — VERIFIED:** Under predeclared descriptive posttest flags, 5 records show only abrupt load loss, 249 show only sustained loading, 3 meet both, 12,448 neither; the measurement signatures can be calculated reproducibly.

**Result C — NOT VERIFIED:** Specific physical cause for those records (elastic local buckling versus gross failure versus progressive plastic folding), independent visual deformation modes, constitutive elasticity/plasticity, E/Poisson/yield parameters with true source chronology, verified original raw machine times, repeat group membership, and individually authenticated physical failure labels. The 100-point interpolation does NOT recover original machine resolution or those missing attributes.

**Result D — FORBIDDEN TO CLAIM:** Real world BHS/GP/RF superiority, unbiased counterfactual experiment selection, physical mechanism posterior success, budget savings, independent prospective validation or any commercial release of source files. The initial V11 GP–ARD EI **7.363 J**, RF–UCB **8.983 J**, historical BHS kernel **9.368 J** negative real development result remains unchanged.

## Physically meaningful analytical rivals are now executable *under strict domain evidence*

Classical ideal circular-shell buckling vs axial material yielding are separately defined: `F_cr=2πEt²/sqrt(3(1-ν²))`, `F_y=2πRtσ_y`. The V12.22 helper will only calculate nominal threshold order when a **near-perfect, uniform circular shell**, independent predecision E/σy/ν calibration, geometry and test fixture proof are explicitly provided. This condition is NOT met by the heterogeneous lobed/twisted GCS 12-parameter source and so this helper was tested **only with invented inputs**. Neither the 2026 processed force traces nor arbitrary GCS values may be automatically labeled `buckling-first` or `yield-first`.

## Next independent research source, no extra author email required

Two additional **different-sample** physically resolved sources have been located, but their raw data are not admitted into this current BHS experiment:

1. Raju et al., `https://doi.org/10.5061/dryad.pk0p2ngw8`: compressed TPU cylindrical shell, physically measured load–displacement worksheet, images and shape point clouds from photogrammetry. The archive lists five compression-state shape clouds, but its full 457 MB experimental archive requires login for download; **not the same 12,705 GCS specimens**. It can support a separately preregistered *within-specimen* mode validation if obtained, not independent labels for this source.
2. `Diffusive buckling fronts in lattice-based metamaterials`, *PNAS Nexus* (2026), DOI `10.1093/pnasnexus/pgag272`, Chicago Knowledge@UChicago supporting archive `https://knowledge.uchicago.edu/records/gcrgr-b6n12` (supplementary zip approximately 9.8 MB) and Materials Data Facility DOI `10.18126/089t-7503`. Paper explicitly observes local vs global buckling with force and side-view camera. **A different physical lattice experiment; no original supplementary video/force bytes have been inspected or source-joined in this V12.22 audit.**

These sources provide potential **imaging-based observable labels** independently of Dr. Snapp's prior inquiry, but a new pre-data protocol, specimen keys, exact file checksums, license and time-of-information audit will be required before BHS can claim to distinguish two physical mechanisms rather than just force-curve shapes.

## Decision

`V12_22_REAL_PROCESSED_MECHANICS_DATA_ACCESS_GO; PHYSICAL_MODE_CAUSAL_IDENTIFICATION_NO_GO; FULL_BHS_GP_RF_COMPARISON_NO_GO`.

**No scientific cherry-picking:** Leave the original strict thresholds, 12,448 `NEITHER` records, and previous negative results intact. Focus next on independent deformation images/time alignment and measured material constitutive law, not changing the thresholds to make this screening appear successful. All source rights and no-redistribution restrictions are preserved. The external custodian had been emailed already; no duplicate initial correspondence was sent.
