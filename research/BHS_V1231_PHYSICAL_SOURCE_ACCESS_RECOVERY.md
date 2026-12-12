# V12.31 — physical source access recovery

The public landing page https://data.mendeley.com/datasets/4342867j9g/1 confirms version 1, publication date 12 December 2023, CC BY 4.0, and experimental and numerical spreadsheets. It does not expose individual files in the text representation obtained for this review. The original intake attempts remain unsuccessful. The official API documentation https://data.mendeley.com/api/docs/ and https://dev.mendeley.com/code/datasets_quick_start_guides.html provides public repository access methods. The new bounded diagnostic distinguishes HTTP errors, network failures and JSON metadata responses; a JSON response is not an authenticated measurement file. The independent Figshare repository lead is tested only for metadata access, not treated as interchangeable physical evidence.

If normal browser download succeeds, keep the untouched versioned archive, source URL, acquisition record and any publisher checksum. Extract the original three expected workbooks into a local directory. Run:

    python -m scripts.bhs_v1231_source_access --local /path/to/workbooks --out runs/v1231_local_structure.json

The local route hashes copies and checks sheet identities; without a publisher checksum or independently verified acquisition chain it deliberately leaves source authenticity unverified. It does not read measurement values. Manual intake is not a retrospective proof of what researchers knew before selecting experiments.

The next gate is genuine source acquisition, followed by an instrument mapping, documented units and sign conventions, synchronization and missingness audit frozen before numeric inspection. A physical mechanism requires independent same-specimen stage evidence and an appropriate measurement model. No physical likelihood, signal reconstruction or prospective benefit is asserted.
