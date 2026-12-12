# BHS V12.22 — Frozen physical rival hypotheses, observable signatures and source admission

**12 December 2026. Frozen AFTER reading primary published papers, source software, source README and CSV HEADER NAMES; BEFORE reading a single actual GCS numeric experimental data row, performing a curve screening calculation, writing V12.22 analytic code or running a source-consuming test.** This is a transparent preanalysis commitment against the named processed dataset, not proof of unobserved physical failure causes.

## A concrete new independent experimental source

Silverman, Snapp, Brown and Whiting, *Data-Driven Nonlinear Deformation Design of 3D-Printable Shells*, *3D Printing and Additive Manufacturing* **13** (2026) 90–100. DOI `10.1089/3dp.2024.0175`. The author publicly hosted repository `samsilverman/nonlinear-deformation-design`, **frozen HEAD** `d7096226e06b64233f5586bfff5d40627c296a81`, README Git blob `f459a5d2d64858bc47014ea68ad4ef1cf1a5bcc3`, documents **12,705 processed force–displacement experiment samples**, each represented by a **100-point resampled force curve** and one maximum displacement value; eleven nominal GCS geometrical design parameters plus material identity.

Source files are **public under the authors' software repository** but 2024 underlying experimental dataset has a separately declared `CC BY-NC-SA 4.0` license; repo `MIT` notice does not unambiguously grant unrestricted rights in upstream experimental rows. This stage performs research-only aggregate checks and distributes NO original data rows. Consult rights before any commercial or redistributed derived-data products.

Original author Git blobs, header-only verified:
- `data/parameters.csv` blob `74f19a976f99082a4bd74e507dc15435d64cce3e`: `ID_Number,c4_base,c8_base,c4_top,c8_top,twist_linear,twist_amplitude,twist_period,perimeter_ratio,height,mass,thickness,material`.
- `data/displacements.csv` blob `38b8a669eef41ed7133e84ccb850df279485c071`: `ID_Number,Displacement` (maximum mm, source describes constructing 100 values from 0 to this max).
- `data/forces.csv` blob `21620031891edeeafd9530cbb6479f7e15500e9f`: `ID_Number,Force1,...,Force100` (N) on that interpolated grid.
- `src/nonlinear_deformation_design/data/load_data.py` uses `pd.read_csv(...,header=0)`, discards first ID column and concatenates source rows **positionally** for learning; original IDs therefore MUST be checked explicitly before independently pairing rows, rather than presuming row ordering. The published `split_indices.py` uses a random row split and is NOT a documented source-action chronological holdout. We do not use it for any policy performance score.

This is **distinct** from the original Gongora crossed-barrel 2020 600×3 *toughness-only* historic v11 set and from the full 2024 OpenBU `CampaignData.csv` and raw Instron archives. This processed author repository may directly unlock measurement-curve observability even without email follow-up. However, the resampling discards original instrument sampling rates, dates, replicate lineage, video-derived deformation modes, untested candidate responses and potentially mode-specific diagnostic details.

## Two physically motivated, operationally distinct rivals

This is an **observability study**, NOT a claim that the curve reveals an unambiguous causal physical mechanism. Both below are *scientifically plausible response-mechanism hypotheses*. They are falsifiable in principle with deformation imaging synchronized to compressive force, postyield calibration and independent labeling.

**H1 — localized instability / abrupt load-loss dominated response.** A shell can reach a local/global buckling or fracture instability, followed by a pronounced postpeak load loss. Hypothesis predicts a load-bearing peak in the first ~60% of compressive travel, a large force decrease shortly after it, and low late postpeak support. **Independent falsifier:** synchronized imaging/shape tracking showing sustained progressive, distributed folding without a localized instability at the force-loss event, or recorded curve retaining load after the alleged onset. A force drop alone can be brittle fracture or fixture/slip artefact and must NOT be called buckling.

**H2 — progressive collapse / sustained load-bearing response.** A shell may undergo progressive/local folding, material dissipation and/or compaction while retaining substantial force across travel rather than a single catastrophic loss. Hypothesis predicts a sustained mid/late force plateau and meaningful normalized work. **Independent falsifier:** measured late load quickly vanishes after first collapse and synchronized imaging confirms failure of the load path. Plateau alone may also arise from non-collapsing material stiffness or contact, so it is NOT proof of plastic collapse.

**Both mechanisms may coexist**, and the GCS design covers hyperelastic and elastoplastic polymers and varied shell geometries. A monotonic F–D trace alone is not enough to separate irreversible plasticity from reversible hyperelasticity; unloading/reloading hysteresis or permanent-set measurements would be needed. Thus compute **curve signatures** only, preserve `BOTH`, `NEITHER`, and `INELIGIBLE`, and explicitly prohibit turning signature counts into verified physical labels, scientific likelihoods or new BHS benchmark wins.

## Frozen observable signatures (not tuned on actual curve values)

A source record requires exactly one matching ID across all three CSVs, unique nonempty ID in each, strict complete field schema, finite nonnegative 100 forces (N), finite positive maximum displacement (mm), finite design geometry and nonempty material. **No missing records may be dropped silently**; if the source contains negative instrument baselines, NaNs, unmatched IDs or other exceptions, record a NO-GO and investigate sources before revising in a separately declared new protocol.

Let `F_i`, `i=0..99` be the 100 interpolated nonnegative forces; `Fmax=max_i F_i`, `d_i = i*dmax/99`. If `Fmax<=0`, classify `INELIGIBLE` (do not divide by zero). Define `Ehat = sum_i 0.5*(F_i+F_(i+1))*(d_(i+1)-d_i) / (Fmax*dmax)` — a dimensionless integral proxy based on **processed** curves, not actual raw instrument toughness or calibrated dissipation. It is post-test, never a candidate-selection feature.

A. **Abrupt load-loss signature** `LOCAL_LOSS`: find first index of highest force `F_i` for `i=10..59`; require this early peak >= 0.80 * global `Fmax`; require min force in next `min(20, 99-i)` points <= 0.60 * that early peak; and median force at indices `70..89` <= 0.55 * that peak. This is a **signature consistent with abrupt collapse**, not an experimentally verified instability mode.

B. **Sustained-load signature** `SUSTAINED`: median force over indices `30..79` >= 0.50 * `Fmax` AND `Ehat >= 0.45`. This is a **signature consistent with load-bearing progressive response**, not proof of plasticity, folding or recoverability.

Thresholds were chosen as explicit, inspectable engineering heuristics **before any real numeric source data were read**; they are not fitted or validated physical classifiers. If both true report `BOTH`, if neither true `NEITHER`, otherwise `LOCAL_ONLY` or `SUSTAINED_ONLY`. All original source rows MUST count in the audit; no post-hoc cherry-picking of signature-positive records and no model fit to determine thresholds. Any material subgroup summary is descriptive, not proof of mechanism or true polymer constitutive class. No per-ID rows, measurement arrays or original data downloaded into public BHS repository or uploaded as GitHub artifacts.

## Actual physical model alternatives requiring independent material data

The *ideal, straight, thin, uniform, isotropic circular cylindrical shell* (NOT the general lobed/twisted GCS) under axial compression offers a true dimensional mechanics comparison:

- `H_BUCKLING_FIRST`: classical perfect-shell elastic axial buckling threshold `F_cr = 2π E t² / sqrt(3 (1-ν²))`.
- `H_MATERIAL_YIELD_FIRST`: approximate uniform axial cross-section yield threshold `F_y = 2π R t σ_y`.
- Ratio `F_cr/F_y = E t / (R σ_y sqrt(3(1-ν²)))`. Under ideal assumptions the smaller threshold nominally initiates first; thresholds are not authenticated failure labels, particularly under imperfections, nonlinearity, contact and rate dependence. Use strict evidence-proven `E`, `ν`, `σ_y`, `R`, `t` and geometry/fixture eligibility **known before selecting that experimental test**, with appropriate measurement units (MPa=N/mm² and mm). For a genuinely viscoelastic/hyperelastic response lacking a well-defined yield stress, do not force a `H_MATERIAL_YIELD_FIRST` comparison.
- Require independently authenticated deformation images/synchronized shape evolution AND an observed onset force with known raw curve alignment to discriminate a mechanism from competing possibilities. A scalar peak alone is not enough.
- The 12 GCS design parameter CSV **does NOT** provide the full independent modulus/yield/Poisson/boundary/curvature/actual radius evidence required to evaluate this textbook circular-cylinder comparison on the original 12,705 experiments. **Explicit NO-GO for applying classical perfect-cylinder labels to arbitrary GCS curves.** The ideal-shell analytic check may be implemented only on clearly manufactured examples to verify algebra and predeclared gates.

## Required staged source audit and acceptance decisions

1. Check each external source file's SHA1 Git blob in a **pinned source checkout**, all source field names, column counts, exactly identical ID sets and strictly parseable records; infer no experiment chronological order from numeric IDs.
2. If the above passes, calculate only the preregistered aggregate `INELIGIBLE` / `LOCAL_ONLY` / `SUSTAINED_ONLY` / `BOTH` / `NEITHER` counts, material category counts, source min/max domain diagnostics with no individual experiment row or identifying data leak; any invalid source row causes a fail-closed NO-GO.
3. Report if the 12,705 author-declared row count is confirmed or not. No training/test split, BHS/GP/RF selection, new hypothesis posterior evidence, performance metric or physical mechanism success rate allowed in this phase.
4. Distinguish three statuses: `SOURCE_PHYSICAL_PROCESSED_CURVES_VERIFIED` once source bytes and IDs verified; `CURVE_SIGNATURES_DESCRIPTIVE_ONLY` for observable morphology; `PHYSICAL_MECHANISM_DISCRIMINATED` remains FALSE without independent imaging/verified constitutive parameters. `SEQUENTIAL_POLICY_EVALUABLE` remains FALSE because continuous action counterfactual outcomes and chronological candidate support remain unavailable.

Scientific follow-up: source-author apparatus images and force-trace mapping for a **predeclared independent validation subset**, original filament calibration/constitutive properties and deformation evidence, original experimental chronology/eligibility; prior email to Dr. Snapp already sent, reply pending. Alternative independent Dryad shell photogrammetry dataset DOI `10.5061/dryad.pk0p2ngw8` shows shape deformation and curve for a particular shell, but is *different experiment/source*, not a label for GCS samples.

No public default branch edit, Zenodo release, PR merge or old evidence rewrite. Preserve original V11 negative GP/RF results and weak V12.18/21 synthetic results exactly.
