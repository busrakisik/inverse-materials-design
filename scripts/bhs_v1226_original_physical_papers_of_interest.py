"""Locate original peer-reviewed source papers for two physically paired studies.

Only bibliographic citation metadata is exported. Source specimen identifiers,
measurements, outcomes, and university-owned case records are not published.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
from scripts import bhs_v1225_b1_slenderness_fixture_physical_audit as covar
from scripts import bhs_v1225_study_grouped_mechanics_audit as grouped
from scripts import bhs_v1224_b2_elastic_onset_vs_experimental_modes as mode
from scripts import bhs_v1226_original_bibliography_source as bibliography

PINNED_ORIGINAL_REFERENCES_WORKBOOK_SHA256 = (
  "457650bd4f246b79784598e28cb01dedaf69a742bbc018ceb4456d06a6313f6c"
)

class SourcePaperEvidenceError(ValueError):
    pass


def collect_source_paper_references(source_dir:Path,workbook_path:Path)->dict:
    original=covar.get_author_pinned_covar_values(source_dir)
    if len(original)!=1194:
        raise SourcePaperEvidenceError("PHYSICAL_EXPERIMENT_SOURCE_COUNT_CHANGED")
    reference=bibliography.original_references_only(workbook_path)
    if reference["official_workbook_sha256"]!=PINNED_ORIGINAL_REFERENCES_WORKBOOK_SHA256:
        raise SourcePaperEvidenceError("ORIGINAL_BIBLIOGRAPHY_SOURCE_SHA_CHANGED")
    by_index={}
    for row in reference["references_sheet_rows"][1:]:
        values=row["reference_sheet_cells"]
        if set("ABCDF")-set(values):
            raise SourcePaperEvidenceError("ORIGINAL_SOURCE_CITATION_ROW_INCOMPLETE")
        try:
            idx=int(values["A"])
        except ValueError as exc:
            raise SourcePaperEvidenceError("NONNUMERIC_UNIVERSITY_SOURCE_PAPER_ID") from exc
        if idx in by_index:
            raise SourcePaperEvidenceError("DUPLICATE_OFFICIAL_BIBLIOGRAPHY_REFERENCE")
        by_index[idx]={
            "title":values["C"].replace("\n"," ").strip(),
            "authors":values["D"].replace("\n"," ").strip(),
            "publication_year":values["B"],
            "journal":values.get("E",""),
            "source_doi_url":values["F"].strip(),
        }
    if set(by_index)!=set(range(1,51)):
        raise SourcePaperEvidenceError("NOT_EXACTLY_50_ORIGINAL_SOURCE_ARTICLES")
    source_coverage=set()
    strict={}
    for test_id,record in original.items():
        source,_=grouped.original_study_from_test_id(test_id)
        source_coverage.add(source)
        raw_mode,pg,ps,pb,slender,bc,section=record
        if mode.mapped_observed_mode(raw_mode)!="GLOBAL":
            continue
        band=covar.slenderness_band(slender)
        if band not in ("LOW_LT_50","HIGH_GE_100"):
            continue
        key=(source,covar.raw_source_code(bc,"MISSING_BC"),
             covar.raw_source_code(section,"MISSING_SECTION_CATEGORY"))
        strict.setdefault(key,set()).add(band)
    if source_coverage!=set(range(1,51)):
        raise SourcePaperEvidenceError("REFERENCE_INDEX_NOT_MATCHED_TO_AUTHENTIC_TEST_ID")
    paired_source_ids={key[0] for key,bands in strict.items()
                       if {"LOW_LT_50","HIGH_GE_100"}.issubset(bands)}
    if len(paired_source_ids)!=2:
        raise SourcePaperEvidenceError("V1225_TWO_ORIGINAL_STUDIES_NOT_REPRODUCED")
    citations=[{"source_publication_index":idx,**by_index[idx]}
               for idx in sorted(paired_source_ids)]
    for citation in citations:
        if not citation["source_doi_url"].startswith("https://doi.org/"):
            raise SourcePaperEvidenceError("ORIGINAL_SOURCE_PAPER_LINK_NOT_A_DOI")
    return {
        "schema":"BHS_V12_26_BIBLIOGRAPHIC_ORIGIN_OF_TWO_PAIRED_PHYSICAL_STUDIES",
        "university_source_doi":"10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy",
        "original_university_workbook_sha256":
            PINNED_ORIGINAL_REFERENCES_WORKBOOK_SHA256,
        "original_case_count_revalidated":1194,
        "original_study_ids_referenced":len(source_coverage),
        "original_source_papers_in_low_high_same_BC_section_contrast":len(citations),
        "original_source_paper_citations_for_audit":citations,
        "no_original_specimen_rows_or_physical_values_exported":True,
        "no_author_failure_images_inspected_yet":True,
        "no_exact_sample_physical_mode_independently_validated":True,
        "no_historical_preselection_coupon_dates_verified":True,
        "no_preselection_CUFSM_computation_proven":True,
        "full_BHS_sequential_physical_policy_ready":False,
    }


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-directory",required=True,type=Path)
    p.add_argument("--workbook",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    args=p.parse_args()
    result=collect_source_paper_references(args.source_directory,args.workbook)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print("ORIGINAL_TWO_PHYSICAL_STUDIES_SOURCE_CITATIONS:",
          result["original_source_paper_citations_for_audit"])
    print("SPECIMEN_LEVEL_MECHANISM_IMAGES_INDEPENDENTLY_VERIFIED:",False)
    print("PREDECISION_CRITICAL_EIGENVALUES_VERIFIED:",False)

if __name__=="__main__":
    main()
