# BHS V12.26 — Original Two-Paper Elastic Modulus Units: Authentic Source Addendum

**12 December 2026. Added AFTER discovering the printed Roy 2018 modulus inconsistency; source values here are first read in the later separately run source-authentic unit audit.** The original V12.26 report `research/BHS_V1226_FIRST_ORIGINAL_PAPERS_PHYSICAL_TIMELINE_AUDIT.md` remains intact and chronological.

## Why this source check was needed

Original Roy, Ting, Lau & Lim (2018), DOI `10.1016/j.istruc.2018.09.009`, source `#29` in University of Bristol V3 reference sheet: original manuscript sec. 3.2 lists a Young modulus **207 N/mm²** while sec. 4.3 states the numerical simulation uses **207 GPa**. Both cannot be equivalent. Source-model 207 GPa corresponds to **207,000 MPa**; a directly literal 207 N/mm² corresponds to **207 MPa**, a factor of **1,000 difference**. Do not silently repair the original source printed text. The original coupons' actual acquisition record/worksheet and any source erratum are still unverified.

Original 2009 Whittle & Ramseyer, DOI `10.1016/j.tws.2008.05.014`, source `#34`, documented coupon measurements before fabrication of the physical specimens but did **not** authenticate the date the original experiment selection decision was made.

## First real author-compiled source material field audit

Run [48956062395](https://github.com/busrakisik/inverse-materials-design/actions/runs/48956062395), **SUCCESS**. Source-authentic exact hash-locked author four CSVs reacquired from the university; official complete workbook exact SHA-256 `457650bd4f246b79784598e28cb01dedaf69a742bbc018ceb4456d06a6313f6c` rechecked. Source experimental rows read only within GitHub Actions, and **only material field aggregate ranges/counters** exported (no original sample ID, no individual load or failure).

- Source **29** (Roy 2018): **59 original physical specimens appear in Bristol 2025 compilation**, despite the original 2018 paper reporting 60 tests. Source `E(Mpa)` values for all 59 are **207000 MPa**, consistent with original 2018 numerical simulation's **207 GPa**, NOT literal 207 N/mm² sec. 3.2. Source `Fy(Mpa)` is **559.99 MPa** in the compiler's 59 rows. **This supports which value the 2025 compiler used, but does not prove the printed 2018 coupon value was an erratum or that the original source raw coupon record is correct.** Do not assume all original paper's 60 experimental photographs or cases map to those 59 rows.
- Source **34** (Whittle & Ramseyer 2009): **48 original physical specimens** appear in Bristol 2025 compilation, while the original 2009 paper reports >150 experiments; this is a strict subset, not the whole original experiment. Source `E(Mpa)` 203000 MPa for all 48, `Fy(Mpa)` ranges **425–495 MPa**. The original coupons were described as measured before fabrication; original first candidate choice chronology remains **unverified**, as does independent specimen-specific mode imaging.
- All **107** of these compiled source rows had finite positive `E` and `Fy` values, but those are **compiled per-paper or per-batch constants**, NOT 107 independent material coupon tests or independently timed original measurements. No original coupon raw instrument curves, source original data books, date of fabrication decision, source-first-decision evidence or historical CUFSM calculation logs were verified.

Original source direct links:
- https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy
- https://doi.org/10.1016/j.istruc.2018.09.009
- https://doi.org/10.1016/j.tws.2008.05.014

## Interpretation and strict data admission

**Verified**: The compiler's **2025 posthoc** 59 Roy rows use 207000 MPa and the paper's 2018 modeling text uses 207 GPa. The 207 N/mm² textual inconsistency must remain flagged as source ambiguity, never corrected silently. The two paper subsets in this compiled database are **59 and 48**, not original source totals 60 and >150.

**Not verified**: A original measured coupon record resolving the discrepancy, independent source image for each of 107 specimens, history of material value availability before *choosing* each physical experiment or that the 2025 calculated `Pcre` and sectional critical loads were available in 2009 or 2018. Thus no physical mode posterior, prospective experiment acquisition, group-heldout new cohort test or credible BHS advantage over GP/RF can be asserted.

**BHS policy:** Mode provenance and predecision input source contract remain **NO-GO**, as enforced by `scripts/bhs_v1226_mechanism_preselection_fail_closed.py` and its passing science-integrity tests. Scientific negative results from earlier 2020–V12.25 studies are unchanged, no source rows redistributed, no protected default merge or Zenodo publication.
