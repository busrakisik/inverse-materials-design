"""Source-authenticated empirical buckling failure-mode code census only.

Original physical mode labels and two separate technical outputs are *not*
interchangeable. This module performs no prospective inference or fitting.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path

from scripts import bhs_v1224_b0_bristol_source_headers as intake

PINNED_SHA256 = {
    "All Dataset.csv":"083ea0ee6493aadf05aa516b9f1ba5040492054cfd99f1eddcbd4350ee1a62bc",
    "Local and Local_Global Buckling.csv":"d7f7b537f85a93b9fbb9337dc1b22c29defe0ab94358ba1e0c57b659ac2114f8",
    "Distortional Buckling.csv":"7272f7668355417ad7ef9ae79377016cbc29e84504f22106400f779ee7cedf6b",
    "Global Buckling.csv":"df1324e4b94d04d09bf4a57b858f7a01da964f61f2f724e3505dc6e4fbfe846f",
}
FIELDS = ("Test_ID","Failure Mode","Failure Mode_S","Failure Mode_b")
MISSING_LABEL = "EMPTY_OR_UNRESOLVED_RAW_LABEL"
MAX_MODE_VALUES = 40
SOURCE_GROUPS = (
    "Local and Local_Global Buckling.csv",
    "Distortional Buckling.csv",
    "Global Buckling.csv",
)
NO_GO = {
    "original_compiled_experimental_mode_codes_audited":True,
    "independently_revalidated_modes_from_source_photographs":False,
    "technical_method_labels_treated_as_independent_observations":False,
    "subgroup_files_used_as_raw_failure_mode_truth":False,
    "mode_causal_predictions_fitted_or_evaluated":False,
    "computed_thresholds_verified_as_predecision_features":False,
    "source_row_replicates_and_study_groups_predeclared":False,
    "scored_validation_allowed":False,
    "independent_holdout_used":False,
    "full_bhs_gp_rf_comparison_ready":False,
    "source_original_rows_redistributed":False,
    "claim_of_superiority":False,
}


class ModeEvidenceError(ValueError):
    pass


def _mode_value(raw: str) -> str:
    if type(raw) is not str or len(raw)>48:
        raise ModeEvidenceError("MODE_CODE_NOT_A_SHORT_SOURCE_LABEL")
    if not raw.strip():
        return MISSING_LABEL
    if any(ord(c)<32 for c in raw):
        raise ModeEvidenceError("CONTROL_CHARACTER_IN_MODE_LABEL")
    return raw


def _observations_from_full_master(path: Path) -> dict:
    """Load source labels; never read mechanical outcome or geometry fields."""
    modes={}
    with path.open("r",newline="",encoding="utf-8-sig") as f:
        reader=csv.reader(f)
        hdr=next(reader)
        ix=[hdr.index(k) for k in FIELDS]
        for row in reader:
            if not any(x.strip() for x in row[:intake.SOURCE_NAMED_COLUMNS]):
                continue
            values=[row[j] for j in ix]
            source_id=values[0]
            if not source_id or source_id in modes:
                raise ModeEvidenceError("DUPLICATE_OR_MISSING_EXPERIMENT_ID")
            modes[source_id]=tuple(_mode_value(v) for v in values[1:])
    if len(modes)!=intake.EXPECTED_TOTAL:
        raise ModeEvidenceError("ORIGINAL_SOURCE_MODE_COUNT_NOT_REPRODUCED")
    return modes


def _ids_of_verified_subset(path: Path) -> set[str]:
    with path.open("r",newline="",encoding="utf-8-sig") as f:
        reader=csv.reader(f)
        header=next(reader)
        idx=header.index("Test_ID")
        return {row[idx] for row in reader}


def summarize_author_modes(directory: Path) -> dict:
    if not isinstance(directory,Path):
        raise ModeEvidenceError("SOURCE_PATH_MUST_BE_LOCAL")
    paths=[directory/name for name in intake.FILENAMES]
    proven=intake.audit_tables(paths)
    for p in paths:
        if proven["tables"][list(intake.FILENAMES).index(p.name)]["sha256"]!=PINNED_SHA256[p.name]:
            raise ModeEvidenceError("ORIGINAL_AUTHOR_SOURCE_SHA256_CHANGED")
    main=_observations_from_full_master(paths[0])
    observed=Counter()
    technical_s=Counter()
    technical_b=Counter()
    for original,mode_s,mode_b in main.values():
        observed[original]+=1
        technical_s[mode_s]+=1
        technical_b[mode_b]+=1
    if any(len(hist)>MAX_MODE_VALUES for hist in (observed,technical_s,technical_b)):
        raise ModeEvidenceError("MODE_CATEGORIES_UNEXPECTEDLY_HIGH_CARDINALITY")
    source_cross={}
    for name in SOURCE_GROUPS:
        subset=_ids_of_verified_subset(directory/name)
        joint=Counter(main[key][0] for key in subset)
        source_cross[name]=dict(sorted(joint.items()))
    if any(sum(v.values())!=proven["subset_source_rows_by_filename"][name]
           for name,v in source_cross.items()):
        raise ModeEvidenceError("PHYSICAL_SOURCE_SUBSET_ACCOUNTING_FAILED")
    if (sum(observed.values())!=intake.EXPECTED_TOTAL or
        sum(technical_s.values())!=intake.EXPECTED_TOTAL or
        sum(technical_b.values())!=intake.EXPECTED_TOTAL):
        raise ModeEvidenceError("ORIGINAL_MODE_CATEGORY_TOTAL_INCOMPLETE")
    return {
        "schema":"BHS_V12_24_B1_ORIGINAL_AUTHOR_EXPERIMENTAL_FAILURE_MODES",
        "source_doi":intake.SOURCE_DOI,
        "pinned_author_files_sha256":dict(sorted(PINNED_SHA256.items())),
        "unique_source_experiments":len(main),
        "original_experimental_Failure_Mode_raw_codes":dict(sorted(observed.items())),
        "separate_technical_Failure_Mode_S_raw_codes":dict(sorted(technical_s.items())),
        "separate_technical_Failure_Mode_b_raw_codes":dict(sorted(technical_b.items())),
        "source_file_subgroup_vs_original_reported_Failure_Mode":source_cross,
        "raw_mode_code_dictionary_independently_validated":False,
        "mixed_original_modes_retained_not_forced_into_pure_classes":True,
        "manual_notes_DSM_predicted_reassignment_of_interactions":True,
        "no_per_specimen_mode_records_exported":True,
        **NO_GO,
    }


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-directory",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    record=summarize_author_modes(args.source_directory)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(record,indent=2,sort_keys=True)+"\n")
    print("Original compiled experiment mode codes, not independently re-imaged modes:")
    print(record["original_experimental_Failure_Mode_raw_codes"])
    print("Author subgroup grouping is not independent physical truth.")
    print("BHS hypothesis prediction accuracy: NOT MEASURED")


if __name__=="__main__":
    main()
