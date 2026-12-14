# V12.36 — cross-modal strain evidence results

14 December 2026. Frozen protocol 1b12098fe210f055b156ee06c159cb3a965e56e2. Figshare DOI 10.6084/m9.figshare.24560773.v1, archive SHA-256 c3876fceed4cb9752ecc6c474d9e48e04ca03d5d03f35371de636a20148846cc. Run 49224138828 job 151432376374 completed successfully; 6/6 contract tests. All seven physical specimens, 14 original .st files, 28 strain channels, 8886 left DIC timestamps, 7 event boundary exclusions and 49 clock exclusions, 8830 accepted (5385 before, 3445 after), maximum absolute clock offset 0.81 s. No rejected nonfinite values, reused gauge samples, displacement mismatch, or phase crossing. All seven left/right strain arrays differ; this is not proof of independently calibrated sensors. T5S3 included in gauge analysis only. Six bilateral optical specimens yield 4450 before and 2940 after paired cross-modal observations. Repeated time points are not independent specimens.

Source paper DOI 10.1016/j.dib.2024.110122 sections 3–4, https://pmc.ncbi.nlm.nih.gov/articles/PMC10864825/, documents gauge positions L/4 from supports and optical fields near center. Original 2020 paper DOI 10.1061/(ASCE)ST.1943-541X.0002747, sections 3 and 4.1, describes gauge symmetry and elastic beam instrumentation checks; https://www.researchgate.net/publication/339956603_Critical_Buckling_Strains_in_Thick_Cold-Formed_Circular-Hollow_Sections_under_Cyclic_Loading. Neither symmetry nor instrumentation comparison is a new invention. Author E*A*strain formula supports native dimensionless convention; sensor calibration certificates not available. Results in microstrain are conditional on convention.

| Trial | Bending contrast abs L-R before | After | Axial average abs L-R before | After | Optical vs bending contrast after Pearson |
|---|---:|---:|---:|---:|---:|
|T3S1|25.0295|49.8000|7.1444|191.3502|0.0772|
|T3S2|56.5159|78.7686|6.5481|192.7843|0.3775|
|T3S3|40.5941|78.0899|10.2728|191.8616|0.3206|
|T4S1|54.4302|66.6691|7.7729|132.2194|0.1816|
|T4S2|67.2023|80.4974|18.4892|144.6384|0.1859|
|T4S3|27.2904|51.4081|26.7307|140.4344|-0.0325|
|T5S3|40.5705|46.6831|11.7014|85.2933|NA|
|Equal specimen macro|44.518977|64.559453|12.665662|154.083082|NA|

Both measures rise in all seven specimens. Bending contrast macro ratio 1.4502 and axial average difference ratio 12.1654 approximately. These are distinct measurement-space descriptors, not direct local bending strain, axial force, or damage estimates. Cross-modal after-phase correlations range -0.0325 to 0.3775; a local shape proxy cannot be replaced by remote gauges from this evidence. No independent sample-level inference or causal attribution. Gauge and DIC regions are not colocated and share loading history. V12.34 absent common support remains. Source-marked event labels and calibrated/comparison cohort are retrospective, no prospective model evaluation. Original 2020 paper discusses bearing friction and axial force; neither that nor damage is established as cause by this audit. Next: reproduce the elastic Euler–Bernoulli quarter-span consistency check from the 2020 paper using geometry, raw force and gauge contrast, verify scale/sign and residuals without fitting outside elastic range; then assess model predictions on independently documented cohorts, not additional abstract algorithms. Preserve protected default and Zenodo; no raw measurement rows committed.
