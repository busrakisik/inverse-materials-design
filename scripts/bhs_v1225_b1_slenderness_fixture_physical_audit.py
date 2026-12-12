"""V12.25 B1: exploratory physical slenderness and fixture strata.

This is a post-V12.24 engineering diagnosis of author-computed elastic onset
errors, not a fitted hypothesis search or a test on new physical specimens.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path

from scripts import bhs_v1224_b0_bristol_source_headers as b0
from scripts import bhs_v1224_b1_original_failure_mode_census as b1
from scripts import bhs_v1224_b2_elastic_onset_vs_experimental_modes as b2
from scripts import bhs_v1225_study_grouped_mechanics_audit as grouped

PHYSICAL_SOURCE_COLS = (
    "Test_ID","Failure Mode","Pcre (kN)",
    "P(crl,crd)_s","P(crl,crd)_b",
    "KL/rb","BC","Sections_Category",
)
GLOBAL_CODES = frozenset(("F","F "))
FROZEN_GLOBAL_COUNTS = {
    "single_section":{"correct":68,"wrong":80,"near_equal":2},
    "built_up_section":{"correct":71,"wrong":74,"near_equal":5},
}
LIMIT_BC=30
LIMIT_SECTION=15

NO_GO={
    "only_source_compiled_global_mode_observations_stratified":True,
    "new_physical_mode_labels_independently_verified_from_imaging":False,
    "source_strata_are_independent_causal_treatments":False,
    "source_group_covariates_preexperimental_proven":False,
    "source_specific_material_coupon_time_verified":False,
    "new_model_fitted_or_hyperparameters_tuned":False,
    "independent_source_heldout_model_score":False,
    "full_bhs_gp_rf_experiment_ready":False,
    "unperformed_physical_counterfactuals_available":False,
    "original_experiment_rows_redistributed":False,
    "claim_of_superiority":False,
}


class PhysicalStrataContractError(ValueError):
    pass


def slenderness_band(raw: str) -> str:
    if type(raw) is not str:
        return "INVALID_OR_MISSING"
    try:
        value=float(raw)
    except (ValueError,OverflowError):
        return "INVALID_OR_MISSING"
    if not math.isfinite(value) or value<=0:
        return "INVALID_OR_MISSING"
    if value<50:
        return "LOW_LT_50"
    if value<100:
        return "MID_50_TO_LT_100"
    return "HIGH_GE_100"


def raw_source_code(raw: str,missing: str) -> str:
    if type(raw) is not str or len(raw)>100:
        raise PhysicalStrataContractError("INVALID_AUTHOR_CATEGORICAL_SOURCE_VALUE")
    out=raw.strip()
    if any(ord(c)<32 for c in out):
        raise PhysicalStrataContractError("CONTROL_CHARACTER_AUTHOR_SOURCE_CODE")
    return out or missing


def _variant_outcome(global_p: str,section_p: str) -> str:
    predicted=b2.predicted_elastic_onset(global_p,section_p)
    if predicted=="GLOBAL":
        return "correct"
    if predicted=="SECTIONAL":
        return "wrong"
    if predicted=="ABSTAIN_NEAR_EQUAL_ONSET":
        return "near_equal"
    if predicted=="ABSTAIN_INVALID_OR_MISSING_LOAD":
        return "invalid"
    raise PhysicalStrataContractError("UNKNOWN_FROZEN_MECHANICS_DECISION")


def _make_table():
    return {
        "global_specimens":0,
        "source_groups":set(),
        "single_section":Counter(),
        "built_up_section":Counter(),
    }


def stratify_original_global_cases(rows:dict[str,tuple],
                                   expected_count:int=150) -> dict:
    """Each original Test_ID maps to (raw physical mode, Pcre, Ps, Pb, KL/rb, BC, section)."""
    if not isinstance(rows,dict) or not rows:
        raise PhysicalStrataContractError("NO_AUTHENTIC_STRATIFICATION_ROWS")
    strata={
        "slenderness_KL_over_rb":defaultdict(_make_table),
        "original_BC_code":defaultdict(_make_table),
        "source_section_category":defaultdict(_make_table),
    }
    full_mode_counts=Counter()
    source_groups=set()
    seen_group_specimens=set()
    for ident,row in rows.items():
        if not isinstance(row,tuple) or len(row)!=7:
            raise PhysicalStrataContractError("SOURCE_PHYSICAL_STRATA_SCHEMA_INVALID")
        source,specimen=grouped.original_study_from_test_id(ident)
        if (source,specimen) in seen_group_specimens:
            raise PhysicalStrataContractError("DUPLICATE_CANONICAL_STUDY_SPECIMEN")
        source_groups.add(source)
        seen_group_specimens.add((source,specimen))
        raw_mode,pglobal,ps,pb,slender,bc,section=row
        original=b2.mapped_observed_mode(raw_mode)
        full_mode_counts[original]+=1
        if raw_mode not in GLOBAL_CODES:
            continue
        keys={
            "slenderness_KL_over_rb":slenderness_band(slender),
            "original_BC_code":raw_source_code(bc,"MISSING_BC"),
            "source_section_category":raw_source_code(section,"MISSING_SECTION_CATEGORY"),
        }
        single=_variant_outcome(pglobal,ps)
        built=_variant_outcome(pglobal,pb)
        for kind,key in keys.items():
            item=strata[kind][key]
            item["global_specimens"]+=1
            item["source_groups"].add(source)
            item["single_section"][single]+=1
            item["built_up_section"][built]+=1
    if full_mode_counts["GLOBAL"]!=expected_count:
        raise PhysicalStrataContractError("ORIGINAL_SOURCE_GLOBAL_COUNT_CHANGED")
    if len(strata["original_BC_code"])>LIMIT_BC:
        raise PhysicalStrataContractError("TOO_MANY_ORIGINAL_BOUNDARY_CODES")
    if len(strata["source_section_category"])>LIMIT_SECTION:
        raise PhysicalStrataContractError("TOO_MANY_ORIGINAL_SECTION_CODES")
    if len(rows)==b0.EXPECTED_TOTAL:
        if dict(full_mode_counts)!=b2.EXPECTED_RAW_MODE_COUNTS:
            raise PhysicalStrataContractError("ORIGINAL_SOURCE_MODE_HISTOGRAM_CHANGED")
        if len(source_groups)!=grouped.EXPECTED_INDEPENDENT_SOURCE_ARTICLES:
            raise PhysicalStrataContractError("ORIGINAL_SOURCE_STUDY_COUNT_CHANGED")
    result={}
    for kind,groups in strata.items():
        out={}
        for key,item in sorted(groups.items()):
            count=item["global_specimens"]
            stats={}
            for method in ("single_section","built_up_section"):
                counts=item[method]
                correct=counts["correct"]
                wrong=counts["wrong"]
                near=counts["near_equal"]
                invalid=counts["invalid"]
                if correct+wrong+near+invalid!=count:
                    raise PhysicalStrataContractError("GLOBAL_SOURCE_STRATIFICATION_LOST_CASES")
                decided=correct+wrong
                stats[method]={
                    "correct":correct,"wrong":wrong,
                    "near_equal_abstention":near,
                    "invalid_input_abstention":invalid,
                    "decided":decided,
                    "descriptive_global_correct_fraction_on_decided":(
                        correct/decided if decided else None),
                }
            out[key]={
                "original_global_specimens":count,
                "original_research_study_count":len(item["source_groups"]),
                "frozen_elastic_mechanics_methods":stats,
            }
        if sum(item["original_global_specimens"] for item in out.values())!=expected_count:
            raise PhysicalStrataContractError("GLOBAL_STRATUM_TOTAL_NOT_FULL")
        result[kind]=out
    # Verify the original 80/74 global errors were not altered by covariate analysis.
    for method,expected in FROZEN_GLOBAL_COUNTS.items():
        for metric in ("correct","wrong","near_equal"):
            lookup={"correct":"correct","wrong":"wrong",
                    "near_equal":"near_equal_abstention"}[metric]
            total=sum(g["frozen_elastic_mechanics_methods"][method][lookup]
                      for g in result["slenderness_KL_over_rb"].values())
            if len(rows)==b0.EXPECTED_TOTAL and total!=expected[metric]:
                raise PhysicalStrataContractError("PREVIOUS_GLOBAL_ERROR_COUNTS_CHANGED")
    return {
        "schema":"BHS_V12_25_B1_POST_RESULT_PHYSICAL_SLENDERNESS_FIXTURE_DIAGNOSTIC",
        "source_doi":b0.SOURCE_DOI,
        "n_authentic_original_specimens":len(rows),
        "n_source_studies_from_original_Test_ID":len(source_groups),
        "source_mode_scope":dict(sorted(full_mode_counts.items())),
        "pure_original_global_cases_accounted_for":expected_count,
        "source_covariate_strata":result,
        "only_raw_author_category_codes_and_fixed_slenderness_bands":True,
        "no_literature_source_test_ID_or_specimen_record_export":True,
        "post_original_error_view_exploratory_analysis":True,
        **NO_GO,
    }


def get_author_pinned_covar_values(source_dir:Path)->dict[str,tuple]:
    if not isinstance(source_dir,Path):
        raise PhysicalStrataContractError("ORIGINAL_SOURCE_ROOT_REQUIRED")
    authors=[source_dir/name for name in b0.FILENAMES]
    admission=b0.audit_tables(authors)
    for path,table in zip(authors,admission["tables"]):
        if table["sha256"]!=b1.PINNED_SHA256[path.name]:
            raise PhysicalStrataContractError("CHANGED_ORIGINAL_EXPERIMENT_SOURCE")
    rows={}
    with authors[0].open(newline="",encoding="utf-8-sig") as f:
        reader=csv.reader(f)
        hdr=next(reader)
        if not set(PHYSICAL_SOURCE_COLS).issubset(set(hdr[:b0.SOURCE_NAMED_COLUMNS])):
            raise PhysicalStrataContractError("AUTHOR_SOURCE_COVARIATE_SCHEMA_NOT_VERIFIED")
        idx=[hdr.index(name) for name in PHYSICAL_SOURCE_COLS]
        for raw in reader:
            if not any(v.strip() for v in raw[:b0.SOURCE_NAMED_COLUMNS]):
                continue
            key,*values=(raw[i] for i in idx)
            if key in rows:
                raise PhysicalStrataContractError("DUPLICATE_AUTHOR_TEST_ID")
            rows[key]=tuple(values)
    if len(rows)!=b0.EXPECTED_TOTAL:
        raise PhysicalStrataContractError("ORIGINAL_SOURCE_SPECIMEN_COUNT_MISMATCH")
    # Recompute old source-group partition and unchanged numerical errors before cohorting.
    previous=grouped.read_exact_original_author_source(source_dir)
    anchored=grouped.grouped_exploratory_diagnostic(previous)
    if anchored["verified_distinct_source_study_count"]!=50:
        raise PhysicalStrataContractError("SOURCE_GROUP_PROVENANCE_NOT_ADMITTED")
    return rows


def main()->None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-directory",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    result=stratify_original_global_cases(get_author_pinned_covar_values(args.source_directory))
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("150 original GLOBAL source labels and 80 / 74 fixed errors retained.")
    for field,categories in result["source_covariate_strata"].items():
        print("PHYSICAL_SOURCE_STRATUM",field,{
            k:{"source_global":v["original_global_specimens"],
               "study_groups":v["original_research_study_count"],
               "single_wrong":v["frozen_elastic_mechanics_methods"]["single_section"]["wrong"],
               "builtup_wrong":v["frozen_elastic_mechanics_methods"]["built_up_section"]["wrong"]}
            for k,v in categories.items()})
    print("Physical cause of global misclassification proved:",False)


if __name__=="__main__":
    main()
