"""Source-only inventory for university-archived experimental buckling tables.

This B0 step does not read/compare physical values or infer mechanism labels.
It only validates paths and reports immutable original file/column identities.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

SOURCE_DOI = "10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy"
SOURCE_REPO = "https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy"
FILENAMES = (
    "All Dataset.csv",
    "Local and Local_Global Buckling.csv",
    "Distortional Buckling.csv",
    "Global Buckling.csv",
)
EXPECTED_TOTAL = 1194
MAX_BYTES = 12_000_000
MAX_ROWS = 2500
MAX_COLS = 400

NO_GO = {
    "processed_original_experiment_values_interpreted": False,
    "source_failure_labels_independently_authenticated": False,
    "source_critical_load_feature_availability_verified": False,
    "experiment_mode_predicted": False,
    "real_specimen_footage_reverified": False,
    "full_bhs_gp_rf_policy_comparison_ready": False,
    "source_original_experiment_rows_redistributed": False,
    "claim_of_superiority": False,
    "published_source_dataset_license_mit": False,
}


class SourceFormatError(ValueError):
    pass


def catalog_one(path: Path) -> dict:
    if not isinstance(path, Path) or not path.is_file():
        raise SourceFormatError("SOURCE_CSV_FILE_MISSING")
    if path.name not in FILENAMES:
        raise SourceFormatError("SOURCE_CSV_FILENAME_NOT_OFFICIAL")
    raw=path.read_bytes()
    if not raw or len(raw)>MAX_BYTES:
        raise SourceFormatError("SOURCE_CSV_SIZE_OUTSIDE_ADMISSION")
    try:
        text=raw.decode("utf-8-sig")
    except UnicodeError as exc:
        raise SourceFormatError("SOURCE_ENCODING_UNVERIFIED") from exc
    lines=csv.reader(text.splitlines())
    head=next(lines,[])
    if not head or len(head)>MAX_COLS or len(head)!=len(set(head)):
        raise SourceFormatError("SOURCE_HEADER_INVALID_OR_DUPLICATE")
    if any(not v.strip() for v in head):
        raise SourceFormatError("EMPTY_SOURCE_COLUMN_NAME")
    length=0
    for line in lines:
        if not line or (len(line)==1 and not line[0].strip()):
            raise SourceFormatError("EMPTY_PHYSICAL_SOURCE_ROW")
        if len(line)!=len(head):
            raise SourceFormatError("SOURCE_CSV_ROW_WIDTH_MISMATCH")
        length+=1
        if length>MAX_ROWS:
            raise SourceFormatError("SOURCE_CSV_ROWS_EXCEED_FROZEN_LIMIT")
    return {
        "official_filename":path.name,
        "source_bytes":len(raw),
        "sha256":hashlib.sha256(raw).hexdigest(),
        "column_count":len(head),
        "header":head,
        "row_count":length,
    }


def audit_tables(files: list[Path]) -> dict:
    if len(files)!=len(FILENAMES) or len(set(p.name for p in files))!=len(FILENAMES):
        raise SourceFormatError("FOUR_OFFICIAL_CSV_FILES_REQUIRED")
    tables={p.name:catalog_one(p) for p in files}
    if set(tables)!=set(FILENAMES):
        raise SourceFormatError("OFFICIAL_CSV_RESOURCE_SET_MISMATCH")
    if tables["All Dataset.csv"]["row_count"]!=EXPECTED_TOTAL:
        raise SourceFormatError("PUBLISHED_1194_COUNT_NOT_REPRODUCED")
    return {
        "schema":"BHS_V12_24_B0_BRISTOL_ORIGINAL_EXPERIMENTAL_SOURCE_HEADERS",
        "source_doi":SOURCE_DOI,
        "source_repository":SOURCE_REPO,
        "published_specimen_count":EXPECTED_TOTAL,
        "master_table_row_count":tables["All Dataset.csv"]["row_count"],
        "tables":[tables[name] for name in FILENAMES],
        "observed_failure_mode_labels_counted":False,
        "possible_subset_overlaps_and_member_ids_verified":False,
        "source_file_name_is_not_a_specimen_ground_truth_label":True,
        "requires_followup_column_semantics_review":True,
        **NO_GO,
    }


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-directory",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    report=audit_tables([args.source_directory/name for name in FILENAMES])
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("Source official headers and row count inspected; physical labels NOT YET validated.")
    for table in report["tables"]:
        print("SOURCE_TABLE",table["official_filename"],"rows",table["row_count"],
              "fields",table["column_count"],"SHA",table["sha256"])


if __name__=="__main__":
    main()
