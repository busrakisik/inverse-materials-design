"""Retrospective, predeclared elastic onset order vs published physical failure codes.

This is neither an end-to-end hypothesis search nor a prospective experiment.
Loads are source-author computed mechanics estimates, not original policy inputs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path

from scripts import bhs_v1224_b0_bristol_source_headers as b0
from scripts import bhs_v1224_b1_original_failure_mode_census as b1

GLOBAL_CODES=frozenset(("F","F "))
SECTIONAL_CODES=frozenset(("L","L ","D"))
NEAR_TIE_RELATIVE=0.02
GLOBAL_FIELD="Pcre (kN)"
SECTIONAL_FIELDS={
    "single_section":"P(crl,crd)_s",
    "built_up_section":"P(crl,crd)_b",
}
REQUIRED_FIELDS=("Test_ID","Failure Mode",GLOBAL_FIELD,*SECTIONAL_FIELDS.values())
TOTAL=b0.EXPECTED_TOTAL
EXPECTED_RAW_MODE_COUNTS={"GLOBAL":150,"SECTIONAL":448,"MIXED_OR_UNRESOLVED":596}
EXPLICIT_NOT_VALIDATED={
    "source_data_are_original_compiled_experiments":True,
    "score_is_simple_author_mechanics_threshold_screen":True,
    "true_physical_mechanism_independently_observed_from_video":False,
    "experimental_source_study_groups_safely_split":False,
    "source_mechanics_computations_proven_available_before_original_tests":False,
    "new_untested_experiment_counterfactuals_available":False,
    "source_mixed_label_cases_lost":False,
    "individual_source_rows_redistributed":False,
    "scored_bhs_policy_comparison_allowed":False,
    "independent_holdout_used":False,
    "real_bhs_gp_rf_comparison_ready":False,
    "claim_of_superiority":False,
}


class ElasticModeStudyError(ValueError):
    pass


def mapped_observed_mode(source_raw: str) -> str:
    if source_raw in GLOBAL_CODES:
        return "GLOBAL"
    if source_raw in SECTIONAL_CODES:
        return "SECTIONAL"
    return "MIXED_OR_UNRESOLVED"


def _positive_source_number(raw: str) -> float | None:
    if type(raw) is not str or not raw.strip():
        return None
    try:
        n=float(raw)
    except (ValueError,OverflowError):
        return None
    if not math.isfinite(n) or n<=0:
        return None
    return n


def predicted_elastic_onset(global_source: str,sectional_source: str) -> str:
    g=_positive_source_number(global_source)
    s=_positive_source_number(sectional_source)
    if g is None or s is None:
        return "ABSTAIN_INVALID_OR_MISSING_LOAD"
    if abs(g-s)/max(g,s) <= NEAR_TIE_RELATIVE:
        return "ABSTAIN_NEAR_EQUAL_ONSET"
    return "GLOBAL" if g<s else "SECTIONAL"


def _blank_confusion():
    return {
        "GLOBAL":{"GLOBAL":0,"SECTIONAL":0},
        "SECTIONAL":{"GLOBAL":0,"SECTIONAL":0},
    }


def _evaluate(mode_and_loads: dict,variant: str) -> dict:
    wrong_key = {"single_section":"s","built_up_section":"b"}
    if variant not in wrong_key:
        raise ElasticModeStudyError("UNKNOWN_SOURCE_MECHANICS_VARIANT")
    confusion=_blank_confusion()
    abst=Counter()
    selected_ids=set()
    all_predictions={}
    for ident,(raw_mode,global_val,section_s,section_b) in mode_and_loads.items():
        true=mapped_observed_mode(raw_mode)
        if true=="MIXED_OR_UNRESOLVED":
            continue
        src_section=section_s if variant=="single_section" else section_b
        predicted=predicted_elastic_onset(global_val,src_section)
        all_predictions[ident]=predicted
        if predicted.startswith("ABSTAIN"):
            abst[predicted]+=1
        else:
            confusion[true][predicted]+=1
            selected_ids.add(ident)
    decided=sum(sum(row.values()) for row in confusion.values())
    total_valid=sum(x=="GLOBAL" or x=="SECTIONAL" for x in
                    (mapped_observed_mode(v[0]) for v in mode_and_loads.values()))
    if decided+sum(abst.values())!=total_valid:
        raise ElasticModeStudyError("ELASTIC_SCREEN_ACCOUNTING_DID_NOT_CLOSE")
    correct=confusion["GLOBAL"]["GLOBAL"]+confusion["SECTIONAL"]["SECTIONAL"]
    return {
        "author_method":variant,
        "pure_source_mode_cases":total_valid,
        "decided":decided,
        "abstained":dict(sorted(abst.items())),
        "confusion_original_vs_elastic_onset":confusion,
        "correct_decided":correct,
        "incorrect_decided":decided-correct,
        "descriptive_fraction_correct_among_decided":(
            correct/decided if decided else None),
        "_model_predictions_by_original_test_id_not_redistributed":all_predictions,
        "_model_decided_ids_not_redistributed":selected_ids,
    }


def study_official_experiments(source_dir: Path) -> dict:
    files=[source_dir/name for name in b0.FILENAMES]
    source_gate=b0.audit_tables(files)
    for f,table in zip(files,source_gate["tables"]):
        if table["sha256"]!=b1.PINNED_SHA256[f.name]:
            raise ElasticModeStudyError("EXTERNAL_EXPERIMENT_SOURCE_SHA_CHANGED")
    master=source_dir/b0.FILENAMES[0]
    with master.open(encoding="utf-8-sig",newline="") as f:
        reader=csv.reader(f)
        header=next(reader)
        if not all(field in header[:b0.SOURCE_NAMED_COLUMNS] for field in REQUIRED_FIELDS):
            raise ElasticModeStudyError("NO_AUTHENTIC_SAME_UNIT_PHYSICAL_LOAD_COLUMN")
        idx=[header.index(field) for field in REQUIRED_FIELDS]
        values={}
        for row in reader:
            if not any(x.strip() for x in row[:b0.SOURCE_NAMED_COLUMNS]):
                continue
            ident,raw,load_g,load_s,load_b=(row[i] for i in idx)
            if ident in values:
                raise ElasticModeStudyError("DUPLICATE_SOURCE_RECORD")
            values[ident]=(raw,load_g,load_s,load_b)
    if len(values)!=TOTAL:
        raise ElasticModeStudyError("SOURCE_COMPLETE_COUNT_MISMATCH")
    labels=Counter(mapped_observed_mode(x[0]) for x in values.values())
    if dict(labels)!=EXPECTED_RAW_MODE_COUNTS:
        raise ElasticModeStudyError("PREDECLARED_SOURCE_RAW_LABEL_COUNTS_MISMATCH")
    primary=_evaluate(values,"single_section")
    secondary=_evaluate(values,"built_up_section")
    both=set(primary["_model_decided_ids_not_redistributed"])&set(
             secondary["_model_decided_ids_not_redistributed"])
    paired={}
    for item in (primary,secondary):
        raw_predictions=item["_model_predictions_by_original_test_id_not_redistributed"]
        correct=sum(raw_predictions[k]==mapped_observed_mode(values[k][0]) for k in both)
        paired[item["author_method"]]={
            "same_specimens_decided_in_both":len(both),
            "correct_on_same_specimens":correct,
            "incorrect_on_same_specimens":len(both)-correct,
            "descriptive_fraction_correct_among_paired_decided":(
                correct/len(both) if both else None),
        }
        del item["_model_predictions_by_original_test_id_not_redistributed"]
        del item["_model_decided_ids_not_redistributed"]
    return {
        "schema":"BHS_V12_24_B2_AUTHOR_ELASTIC_ONSET_VS_REPORTED_EXPERIMENTAL_MODE",
        "source_doi":b0.SOURCE_DOI,
        "source_sha256":dict(sorted(b1.PINNED_SHA256.items())),
        "physically_tested_source_total":TOTAL,
        "prespecified_raw_mode_evaluation_scope":dict(sorted(labels.items())),
        "author_elastic_critical_onset_screening_variants":{
            "single_section":primary,
            "built_up_section":secondary,
        },
        "paired_comparable_pure_specimens":paired,
        "comparison_not_new_independent_mechanism_discovery":True,
        "not_a_full_BHS_experiment":True,
        "not_observation_time_certified":True,
        "external_source_license_noncommercial":True,
        **EXPLICIT_NOT_VALIDATED,
    }


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-directory",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    summary=study_official_experiments(args.source_directory)
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    print("Physical source specimens:",summary["physically_tested_source_total"])
    print("Original reported pure-mode test scope:",summary["prespecified_raw_mode_evaluation_scope"])
    for name,v in summary["author_elastic_critical_onset_screening_variants"].items():
        print(name,"decided",v["decided"],"correct",v["correct_decided"],
              "wrong",v["incorrect_decided"],"abstentions",v["abstained"])
    print("BHS full hypothesis-policy comparison performed:",False)


if __name__=="__main__":
    main()
