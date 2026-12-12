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
SOURCE_NAMED_COLUMNS = 46
SOURCE_PADDING_COLUMNS = 31
EXPECTED_SUBSET_RECORDS = {
    'Local and Local_Global Buckling.csv':838,
    'Distortional Buckling.csv':126,
    'Global Buckling.csv':230,
}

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
    rows=csv.reader(text.splitlines())
    header=next(rows,[])
    if len(header)!=(SOURCE_NAMED_COLUMNS+SOURCE_PADDING_COLUMNS):
        raise SourceFormatError("OFFICIAL_SOURCE_COLUMN_WIDTH_UNVERIFIED")
    named=header[:SOURCE_NAMED_COLUMNS]
    unnamed=header[SOURCE_NAMED_COLUMNS:]
    if (len(set(named))!=len(named) or
        any(not col.strip() for col in named) or
        any(col.strip() for col in unnamed)):
        raise SourceFormatError("SOURCE_NAMED_AND_PADDING_FIELDS_INVALID")
    if "Test_ID" not in named:
        raise SourceFormatError("NO_AUTHENTIC_SOURCE_TEST_ID")
    key_index=header.index("Test_ID")
    physical_count=0
    padding_rows=0
    id_values=set()
    line_count=0
    for line in rows:
        line_count+=1
        if len(line)!=len(header):
            raise SourceFormatError("SOURCE_CSV_ROW_WIDTH_MISMATCH")
        if any(value.strip() for value in line[SOURCE_NAMED_COLUMNS:]):
            raise SourceFormatError("SOURCE_UNNAMED_CELLS_CONTAIN_DATA")
        present=sum(bool(value.strip()) for value in line[:SOURCE_NAMED_COLUMNS])
        if present==0:
            padding_rows+=1
            continue
        if present!=SOURCE_NAMED_COLUMNS:
            raise SourceFormatError("INCOMPLETE_OR_CORRUPT_SOURCE_SPECIMEN")
        physical_count+=1
        ident=line[key_index].strip()
        if ident in id_values:
            raise SourceFormatError("DUPLICATE_ORIGINAL_SOURCE_TEST_ID")
        id_values.add(ident)
        if line_count>MAX_ROWS:
            raise SourceFormatError("SOURCE_CSV_ROWS_EXCEED_FROZEN_LIMIT")
    return {
        "official_filename":path.name,
        "source_bytes":len(raw),
        "sha256":hashlib.sha256(raw).hexdigest(),
        "physical_specimen_count":physical_count,
        "raw_export_rows_excluding_header":line_count,
        "fully_blank_export_padding_rows":padding_rows,
        "named_source_columns":SOURCE_NAMED_COLUMNS,
        "trailing_unnamed_columns_verified_empty":SOURCE_PADDING_COLUMNS,
        "header_named_only":named,
        "_transient_ids_not_exported":id_values,
    }


def audit_tables(files: list[Path]) -> dict:
    if len(files)!=len(FILENAMES) or len(set(p.name for p in files))!=len(FILENAMES):
        raise SourceFormatError("FOUR_OFFICIAL_CSV_FILES_REQUIRED")
    loaded={p.name:catalog_one(p) for p in files}
    if set(loaded)!=set(FILENAMES):
        raise SourceFormatError("OFFICIAL_CSV_RESOURCE_SET_MISMATCH")
    main=loaded["All Dataset.csv"]
    if (main["physical_specimen_count"]!=EXPECTED_TOTAL
        or main["fully_blank_export_padding_rows"]!=1
        or main["raw_export_rows_excluding_header"]!=EXPECTED_TOTAL+1):
        raise SourceFormatError("ORIGINAL_MASTER_1194_SPECIMENS_AND_1_PADDING_NOT_REPRODUCED")
    ids=main["_transient_ids_not_exported"]
    subset_unions=set()
    for name,n in EXPECTED_SUBSET_RECORDS.items():
        sub=loaded[name]
        if sub["physical_specimen_count"]!=n or sub["fully_blank_export_padding_rows"]!=0:
            raise SourceFormatError("SUBSET_PUBLISHED_SOURCE_COUNT_NOT_REPRODUCED")
        subset_ids=sub["_transient_ids_not_exported"]
        if subset_unions & subset_ids:
            raise SourceFormatError("ORIGINAL_SUBSET_TEST_ID_OVERLAP")
        subset_unions|=subset_ids
    if subset_unions!=ids:
        raise SourceFormatError("SOURCE_SUBSET_UNION_ID_MISMATCH")
    for table in loaded.values():
        del table["_transient_ids_not_exported"]
    return {
        "schema":"BHS_V12_24_B0_BRISTOL_ORIGINAL_EXPERIMENTAL_SOURCE_HEADERS",
        "source_doi":SOURCE_DOI,
        "source_repository":SOURCE_REPO,
        "published_specimen_count":EXPECTED_TOTAL,
        "master_table_physical_specimen_count":main["physical_specimen_count"],
        "source_master_raw_export_rows":main["raw_export_rows_excluding_header"],
        "source_master_all_empty_export_padding_rows":main["fully_blank_export_padding_rows"],
        "author_trailing_blank_column_count_verified_empty":SOURCE_PADDING_COLUMNS,
        "subsets_are_disjoint_and_cover_entire_experiment_master_by_original_test_id":True,
        "subset_source_rows_by_filename":{
           name:loaded[name]["physical_specimen_count"] for name in EXPECTED_SUBSET_RECORDS},
        "tables":[loaded[name] for name in FILENAMES],
        "original_experiment_identifiers_exported":False,
        "observed_failure_mode_labels_counted":False,
        "source_category_files_are_independent_physical_mode_labels":False,
        "source_manual_warns_DSM_prediction_based_mixed_mode_reassignment":True,
        "source_critical_load_feature_availability_verified":False,
        "requires_followup_original_Failure_Mode_field_analysis":True,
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
        print("SOURCE_TABLE",table["official_filename"],"specimens",table["physical_specimen_count"],
              "named_columns",table["named_source_columns"],"SHA",table["sha256"])


if __name__=="__main__":
    main()
