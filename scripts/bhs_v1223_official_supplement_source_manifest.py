"""Validate an official supplementary ZIP without inferring physical mechanisms.

Reads only source ZIP metadata and content hashes. Does not extract files,
decode images, inspect movies, train predictors, or use experiment responses.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import zipfile

SOURCE_URI = (
    "https://knowledge.uchicago.edu/records/gcrgr-b6n12/files/"
    "pgag272_supplementary_data.zip?download=1"
)
SOURCE_MD5 = "da629ec552a4bf8950a6d427b009cf7b"
SOURCE_CATALOG = "https://knowledge.uchicago.edu/records/gcrgr-b6n12"
MAX_ZIP_BYTES = 20_000_000
MAX_MEMBERS = 256
MAX_TOTAL_UNCOMPRESSED_BYTES = 500_000_000

NO_GO = {
    "only_original_archive_metadata_inspected": True,
    "paired_force_and_imaging_verified": False,
    "individual_experimental_mechanism_labeled": False,
    "physical_mode_classification_accuracy_evaluated": False,
    "gcs_external_mechanism_labels_transferred": False,
    "full_bhs_gp_rf_comparison_ready": False,
    "scored_validation_allowed": False,
    "independent_holdout_used": False,
    "claim_of_superiority": False,
    "source_original_bytes_redistributed": False,
    "original_private_correspondence_repeated": False,
}


class SourceAdmissionError(ValueError):
    pass


def validate_member_name(name: str) -> str:
    if not name or "\\" in name or "\0" in name:
        raise SourceAdmissionError("INVALID_SOURCE_ZIP_MEMBER_NAME")
    p = PurePosixPath(name)
    if p.is_absolute() or ".." in p.parts or len(name) > 400 or ":" in p.parts[0]:
        raise SourceAdmissionError("POTENTIAL_ZIP_PATH_TRAVERSAL")
    if len(p.parts) > 18:
        raise SourceAdmissionError("SOURCE_NESTING_EXCEEDS_AUDIT")
    return name


def audit_official_zip(path: Path) -> dict:
    if not isinstance(path, Path) or not path.is_file():
        raise SourceAdmissionError("OFFICIAL_ZIP_BYTES_NOT_PRESENT")
    if path.stat().st_size <= 0 or path.stat().st_size > MAX_ZIP_BYTES:
        raise SourceAdmissionError("OFFICIAL_ZIP_SIZE_OUTSIDE_FROZEN_BOUND")
    data = path.read_bytes()
    actual_md5 = hashlib.md5(data).hexdigest()
    if actual_md5 != SOURCE_MD5:
        raise SourceAdmissionError("OFFICIAL_SOURCE_MD5_MISMATCH")
    try:
        z = zipfile.ZipFile(path)
    except (zipfile.BadZipFile, OSError) as exc:
        raise SourceAdmissionError("ORIGINAL_ARCHIVE_INVALID_ZIP") from exc
    with z:
        members = z.infolist()
        if not members or len(members) > MAX_MEMBERS:
            raise SourceAdmissionError("ORIGINAL_ZIP_MEMBER_COUNT_OUTSIDE_BOUND")
        if sum(m.file_size for m in members) > MAX_TOTAL_UNCOMPRESSED_BYTES:
            raise SourceAdmissionError("ORIGINAL_ZIP_EXPANSION_TOO_LARGE")
        if len({m.filename for m in members}) != len(members):
            raise SourceAdmissionError("DUPLICATE_ZIP_MEMBER_NAME")
        details = []
        for m in members:
            name=validate_member_name(m.filename)
            if m.flag_bits & 1:
                raise SourceAdmissionError("ENCRYPTED_SOURCE_ZIP_MEMBER")
            if stat.S_ISLNK((m.external_attr >> 16) & 0xFFFF):
                raise SourceAdmissionError("SYMLINK_IN_SOURCE_ZIP")
            if m.file_size > 150_000_000:
                raise SourceAdmissionError("INDIVIDUAL_ARCHIVE_MEMBER_TOO_LARGE")
            if m.is_dir():
                details.append({
                    "filename":name,"is_directory":True,"size_bytes":0,
                    "extension":"","sha256":None
                })
                continue
            h=hashlib.sha256()
            with z.open(m) as f:
                while True:
                    chunk=f.read(1_048_576)
                    if not chunk:break
                    h.update(chunk)
            details.append({
                "filename":name,
                "is_directory":False,
                "size_bytes":m.file_size,
                "extension":PurePosixPath(name).suffix.lower(),
                "sha256":h.hexdigest(),
            })
        files=[m for m in details if not m["is_directory"]]
        exts=Counter(x["extension"] or "(none)" for x in files)
    return {
        "schema":"BHS_V12_23_FROZEN_CHICAGO_SUPPLEMENT_SOURCE_INVENTORY",
        "official_source_url":SOURCE_URI,
        "official_source_catalog":SOURCE_CATALOG,
        "original_zip_md5_expected":SOURCE_MD5,
        "original_zip_md5_verified":actual_md5,
        "original_zip_sha256":hashlib.sha256(data).hexdigest(),
        "original_zip_size_bytes":len(data),
        "archive_member_count":len(members),
        "archive_regular_file_count":len(files),
        "extension_counts":dict(sorted(exts.items())),
        "archive_members":details,
        "archive_source_bytes_authenticated":True,
        "next_evidence_decision":"INSPECT_SCHEMA_AND_TRUE_SAME_TRIAL_PAIRS_BEFORE_MECHANISM_LABELS",
        **NO_GO
    }


def main() -> None:
    p=argparse.ArgumentParser()
    p.add_argument("--zip",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    record=audit_official_zip(args.zip)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(record,indent=2,sort_keys=True)+"\n")
    print("Original author archive authenticated:",record["archive_source_bytes_authenticated"])
    print("Source file extensions:",record["extension_counts"])
    print("Paired experimental image-force records verified:",False)
    print("Physical mechanisms independently labeled:",False)


if __name__=="__main__":
    main()
