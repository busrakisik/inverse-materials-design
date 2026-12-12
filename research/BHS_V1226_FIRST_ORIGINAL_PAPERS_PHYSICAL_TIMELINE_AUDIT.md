# BHS V12.26 — Original Physical Papers, Experimental Mechanisms and Historical Input Timing

**12 December 2026. First source-specific literature evidence audit, open-source scholarly references and explicit NO-GO decisions.** This is NOT physical observation independently reannotated by BHS and NOT a retrospective result promoted to a prospective decision benchmark. Original source data are University of Bristol noncommercial copyright; do not republish individual rows.

## 1. Exact original paper mapping verified from the official workbook

Official original 2025 Bristol V3 `CFS_BCDatabase_V3.xlsx`, source file exact SHA-256 `457650bd4f246b79784598e28cb01dedaf69a742bbc018ceb4456d06a6313f6c`, `References` worksheet **51 populated bibliography rows including header** (50 actual papers), joined to 1,194 source-authenticated `Test_ID` source prefix ids from 50 papers. First bibliography-only run [48955003574](https://github.com/busrakisik/inverse-materials-design/actions/runs/48955003574) SUCCESS; original paper pairing run [48955286476](https://github.com/busrakisik/inverse-materials-design/actions/runs/48955286476) SUCCESS.

The two original source papers among V12.25's **2/50** studies permitting a same-research, same reported `BC` and same coarse `Sections_Category`, low vs high `KL/rb` contrast are:

- University bibliography **source 29**, Roy, Ting, Lau & Lim, *Effect of thickness on the behaviour of axially loaded back-to-back cold-formed steel built-up channel sections — Experimental and numerical investigation*, **2018**, `https://doi.org/10.1016/j.istruc.2018.09.009`. Original author manuscript at `https://www.researchgate.net/publication/327958635_Effect_of_thickness_on_the_behaviour_of_axially_loaded_back-to-back_cold-formed_steel_built-up_channel_sections_-_Experimental_and_numerical_investigation`.
- University bibliography **source 34**, Whittle & Ramseyer, *Buckling capacities of axially loaded, cold-formed, built-up C-channels*, **2009**, `https://doi.org/10.1016/j.tws.2008.05.014`. Original paper publication metadata at `https://www.sciencedirect.com/science/article/abs/pii/S0263823108001559`; original article reproduction text at `https://www.scribd.com/document/596991249/8-Buckling-Capacities-of-Axially-Loaded-Cold-Formed-Built-up-C-channels`.

The source mapping is **original author bibliography provenance**, not mechanism images or pre-choice feature evidence.

## 2. What original physical experiment articles actually support

### Roy et al. 2018

- **Genuine tested physical specimens:** yes, the source authors report **60 axial compression experiments** in back-to-back cold-formed steel channels, varying length, fastener spacing and material/geometry, with test setup, force and LVDT displacement evidence. Sec. 3.1 and 3.4 describe 300, 500, 1,000, 2,000 mm nominal column classes and support conditions.
- **Genuine physical phenomena documented:** yes, author Fig. 7 is titled *Failure modes observed during experimental tests*, and sec. 3.6 reports local buckling, global flexural and some flexural-torsional modes. Critically the authors say **BU75-L500 specimens showed local buckling waves during the initial stage of loading, but global buckling dominated the final observed deformation**. Therefore an original compiled single `F` ultimate report is not necessarily a pure **earliest physical onset**. The 2025 database `Failure Mode` is a *compiled literature code* and is not independently reannotated on all original 60 cases by BHS.
- **Material testing exists:** yes, sec. 3.2 describes material tensile coupons from web plates, strain gauges and extensometer; measured values are reported. **No authentic date/document was found that proves these measurements or their values were available before the original experiment design/selection choice.**
- **Important original source unit inconsistency:** sec. 3.2 text gives Young's modulus as **207 N/mm²**, while sec. 4.3 uses **207 GPa** for numerical modeling. Those values differ by a factor of 1,000 if interpreted literally. The latter is physically plausible steel modulus, but we must **NOT** silently repair the source; only original coupon results, original correct units, calibrated paper correction and matched Bristol `E(Mpa)` can resolve this. **Block absolute mechanics calculations from the contradictory 207-N/mm² figure unless unit provenance independently authenticated**. This does not prove the source raw coupon measurements were themselves wrong.
- **Historical CUFSM calculated critical loads:** Bristol 2025 manual explains these were computed for compiled specimen models and added to the database, NOT established as calculations available before Roy's original 2018 candidate selection.
- **Same-case image matching:** paper's Figure 7 cites representative case series and the original mode narrative; no reliable specimen-by-specimen mapping and independent image adjudication for the **specific 8 low / 25 high paired subset** has yet been completed. **NO-GO** for a claim that all individual modes are physically validated by BHS.

### Whittle & Ramseyer 2009

- **Genuine tested physical specimens:** yes, authors report **over 150 compression tests** on intermediately welded built-up cold-formed C-channel columns in an axial test rig, generally pinned-end; measured axial load, shortening and lateral response, with original paper photographs and lab notes described.
- **Genuine physical failure phenomena documented by authors:** yes, original article includes Fig. 13–20 photographs/narratives of single-channel flexural torsion, separate channel flexure, prying, gradual flexural buckling and sudden mixed or snap-through failure. **Paper-level images and descriptions are not an individually authenticated 2025 Bristol source record label for each one of the studied specimens.**
- **Strong but limited relative timing statement:** sec. 3.4 explicitly states **geometric property measurement and material coupon tests were completed BEFORE fabrication** of original column specimens. This is documentary evidence of **coupon measurement prior to physical specimen manufacture and compression test**, but **does not independently establish they predated the decision to choose which candidate specimen/design to fabricate and test**. Any original selection decision might have happened before these measurements. The distinction is mandatory.
- **Original recording and imaging:** strain gauges, LVDT/wire displacement and photographs during laboratory tests are reported. No authenticated lab log/time-stamped original sample mapping was found from the accessible article that would permit BHS to independently label every member in the V12.25 subset.
- **Historical CUFSM calculations:** those from 2025 Bristol are NOT shown to have been available to the 2009 experimental decision-making process. Computed `Pcre`, `P(crl,crd)` are retrospectively calculated or compiled source estimates, not verified acquisition inputs.

## 3. Feature-level decision-time classification: current evidence, not guesses

| Source parameter / evidence | Before original physical specimen load | Before historical experiment choice | Safe as observed physical label? |
| --- | --- | --- | --- |
| Nominal design `Section_Types`, `L`, `t`, planned fastener spacing | Often physically part of manufactured specimen design, paper supports setup existence | **Not independently documented at selection-time** | NO, geometry isn't failure |
| Fixture `BC` and effective `KL/rb` | Setup/geometry values recorded by authors | **Selection-time timing NOT VERIFIED** | NO |
| Roy 2018 `E,Fy` coupons | Source says tests done, original relative timing not confirmed | **NOT VERIFIED**; paper also has unresolved 207 N/mm² vs 207 GPa inconsistency | NO |
| Whittle 2009 `E,Fy` coupons | **YES: reported before fabrication** (sec. 3.4) | **NOT VERIFIED before deciding the next candidate design** | NO |
| Bristol 2025 `Pcre`, `P(crl,crd)_s`, `P(crl,crd)_b` | Computed by database compiler in/for 2025 reanalysis | **NOT VERIFIED historically available in 2009/2018** | NO |
| `Ptest`, peak force, physical force curves | Output from physical loading | **FORBIDDEN as preselection input** | Posttest performance only |
| `Failure Mode` author-compiled label | Original literature label captured after outcomes | **FORBIDDEN as preselection input** | Author-reported mode ONLY |
| `CFM`, `Failure Mode_S`, `Failure Mode_b` | Technical design mode assignments | **FORBIDDEN, prediction-derived** | NOT original independent physical truth |
| Original specimen photograph or tracked deformation | Some exemplar paper photos / physical narrative exist | **Outcome only**; may be assessed *after* experiment | Can validate only exact original test with independent image review and mapping |

**The original source papers corroborate that actual physical buckling phenomena were observed**, but the currently audited source evidence does not verify the physical mode of *each individual Bristol row* from original images, nor establish the full original candidate selection chronology. We must not call the V12.24/V12.25 numbers a real BHS mechanism-discovery accuracy evaluation.

## 4. Explicit failure mechanism of earlier elastic threshold comparison

A central source-backed concern is that Roy et al. report **early local plate buckling then ultimately global deformation in some columns**. The V12.24 naive rule contrasted a *linear elastic critical onset order* against a *reported ultimate failure code*; these can describe different moments and physical behavior. Thus 80/74 erroneous global choices are not automatic scientific evidence the original authors misclassified their physical modes or that BHS found a better physical theory. They instead show a **model/target mismatch plus potentially important nonlinear interaction and source heterogeneity**, with two-study post-hoc slenderness contrast and no independent causal determination.

## 5. Scientific decisions now

- `AUTHOR_ORIGINAL_PHYSICAL_EXPERIMENTS_VERIFIED=YES`.
- `ORIGINAL_PAPERS_REPORT_REAL_MECHANISM_OBSERVATIONS=YES`, for study-level lab observations and exemplar photo evidence.
- `ALL_BHS_PAIRED_SPECIMEN_MECHANISMS_INDEPENDENTLY_VISUALLY_VALIDATED=NO`.
- `ORIGINAL_CANDIDATE_CHOICE_TIME_INPUTS_PROVEN=NO`.
- `ORIGINAL_2009_COUPONS_BEFORE_FABRICATION=YES` as source documentary relative order, **not** before candidate design decision.
- `ORIGINAL_2018_COUPON_VALUE_AND_UNIT_VALIDATED=NO`.
- `RETROSPECTIVE_CUFSM_FEATURES_AVAILABLE_IN_2009_2018=NO_EVIDENCE`.
- `BHS_PHYSICAL_HYPOTHESIS_LIKELIHOODS_CALIBRATED=NO`.
- `FAIR_BHS_GP_RF_SEQUENTIAL_PHYSICAL_COMPARISON=NO`.
- `PROSPECTIVE_PHYSICAL_MECHANISM_SUPERIORITY_CLAIM=PROHIBITED`.

## 6. Next positive verification requirement

A positive physical mode verdict needs original same-specimen photos or displacement-field frames for the exact original source `Test_Label` and independent physical adjudication; verify original source crosswalk and any report that local onset was followed by ultimate global flexure. A positive predecision verdict separately needs **original dated selection log**, contemporaneously dated geometry and coupon batch/units, computational code or archived calculation executable **before that selection date**, source laboratory available outcome/action chronology, and no use of future test results. If any item lacks evidence, label it NOT VERIFIED, not false or impossible.

This report is an authentic audit of accessed publications and source chronology, not a fabricated completion certificate. Existing V12.24/V12.25 numeric negative results, all source group provenance and 2020 GP/RF stronger than inherited old BHS kernel remain unchanged. No Zenodo or protected default changes, and no original Bristol raw experimental rows republished.
