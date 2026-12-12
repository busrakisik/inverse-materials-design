"""Only source-authenticated aggregate E/Fy fields from two original papers.

Not per-specimen coupon measurements or original experiment choice-time data.
Original complete author rows and source test identifiers never leave CI.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import csv
import json
import math
from pathlib import Path
from scripts import bhs_v1224_b0_bristol_source_headers as source
from scripts import bhs_v1224_b1_original_failure_mode_census as checks
from scripts import bhs_v1225_study_grouped_mechanics_audit as groups

SOURCE_IDS=(29,34)
FIELDS=("Test_ID","E(Mpa)","Fy(Mpa)")
class SourceMaterialEvidenceError(ValueError):pass

def audit_material_unit_aggregates(directory:Path)->dict:
    inputs=[directory/name for name in source.FILENAMES]
    declared=source.audit_tables(inputs)
    for path,record in zip(inputs,declared["tables"]):
        if record["sha256"]!=checks.PINNED_SHA256[path.name]:
            raise SourceMaterialEvidenceError("UNVERIFIED_AUTHOR_DATA_SOURCE_HASH")
    data=defaultdict(lambda:{"E":[],"Fy":[],"invalid_E":0,"invalid_Fy":0,
                             "specimen_count":0})
    with inputs[0].open("r",encoding="utf-8-sig",newline="") as handle:
        reader=csv.reader(handle)
        header=next(reader)
        if not all(f in header[:source.SOURCE_NAMED_COLUMNS] for f in FIELDS):
            raise SourceMaterialEvidenceError("SOURCE_COUPON_FIELDS_NOT_PRESENT")
        idx=[header.index(x) for x in FIELDS]
        for row in reader:
            if not any(x.strip() for x in row[:source.SOURCE_NAMED_COLUMNS]):
                continue
            ident,e,fy=(row[i] for i in idx)
            src,_=groups.original_study_from_test_id(ident)
            if src not in SOURCE_IDS:
                continue
            rec=data[src]
            rec["specimen_count"]+=1
            for target,raw in (("E",e),("Fy",fy)):
                try:val=float(raw)
                except (TypeError,ValueError):val=float("nan")
                if not math.isfinite(val) or val<=0:
                    rec[f"invalid_{target}"]+=1
                else:
                    rec[target].append(val)
    if set(data)!=set(SOURCE_IDS):
        raise SourceMaterialEvidenceError("BOTH_ORIGINAL_PHYSICAL_SOURCES_NOT_IDENTIFIED")
    summary={}
    for paper in SOURCE_IDS:
        rec=data[paper]
        summary[str(paper)]={
            "physical_specimens_in_original_compilation":rec["specimen_count"],
            "compiled_E_MPa_valid_count":len(rec["E"]),
            "compiled_E_MPa_invalid_count":rec["invalid_E"],
            "compiled_E_MPa_min":min(rec["E"]) if rec["E"] else None,
            "compiled_E_MPa_max":max(rec["E"]) if rec["E"] else None,
            "compiled_Fy_MPa_valid_count":len(rec["Fy"]),
            "compiled_Fy_MPa_invalid_count":rec["invalid_Fy"],
            "compiled_Fy_MPa_min":min(rec["Fy"]) if rec["Fy"] else None,
            "compiled_Fy_MPa_max":max(rec["Fy"]) if rec["Fy"] else None,
            "exact_coupons_and_sampling_times_proven":False,
            "original_candidate_selection_timestamps_proven":False,
            "original_individual_sample_mode_photo_verified":False,
        }
    return {
        "schema":"BHS_V12_26_ORIGINAL_SOURCE_PAPER_COMPILED_MATERIAL_UNIT_AGGREGATES",
        "source_doi":source.SOURCE_DOI,
        "source_original_files_sha256":dict(sorted(checks.PINNED_SHA256.items())),
        "article_source_index_to_aggregate_compiled_material_fields":summary,
        "roy_2018_paper_section_3_2_printed_E":"207 N/mm^2",
        "roy_2018_paper_section_4_3_model_E":"207 GPa",
        "paper_elastic_modulus_unit_conflict_not_silently_corrected":True,
        "independent_original_coupon_test_reports_inspected":False,
        "source_aggregate_values_do_not_prove_preselection_access":True,
        "physical_mechanism_validated_for_original_individual_cases":False,
        "full_bhs_gp_rf_decision_comparison_allowed":False,
        "original_sample_level_data_exported":False,
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-directory",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    r=audit_material_unit_aggregates(a.source_directory)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print("SOURCE_AUTHENTIC_ORIGINAL_MATERIAL_AGGREGATES",
          r["article_source_index_to_aggregate_compiled_material_fields"])
    print("HISTORICAL_SELECTION_TIME_PROVEN",False)

if __name__=="__main__":
    main()
