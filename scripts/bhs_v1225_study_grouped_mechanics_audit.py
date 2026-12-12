"""V12.25: Original-source blocked diagnostics for physical mode onset screens.

No parameter fitting, no future outcomes as selection features, and no
independent-data claim. Group identity is from author documented Test_ID.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
import re
from statistics import median

from scripts import bhs_v1224_b0_bristol_source_headers as b0
from scripts import bhs_v1224_b1_original_failure_mode_census as b1
from scripts import bhs_v1224_b2_elastic_onset_vs_experimental_modes as b2

SOURCE_ID_PATTERN = re.compile(r"^([1-9][0-9]*)[_-]([1-9][0-9]*)$")
EXPECTED_INDEPENDENT_SOURCE_ARTICLES = 50
FROZEN_FOLD_COUNT = 5
REQUIRED_FIELDS = ("Test_ID", "Failure Mode", "Pcre (kN)",
                   "P(crl,crd)_s", "P(crl,crd)_b")
FROZEN_HISTORICAL_COUNTS = {
    "single_section": {"decided":596, "correct":516, "wrong":80, "near_ties":2,
                       "original_global_correct":68, "original_global_wrong":80},
    "built_up_section": {"decided":593, "correct":519, "wrong":74, "near_ties":5,
                         "original_global_correct":71, "original_global_wrong":74},
}
NO_GO = {
    "study_source_identifiers_authenticated_from_original_manual":True,
    "study_disjoint_structural_folds_constructed":True,
    "group_heldout_model_actually_trained":False,
    "blind_external_physical_holdout_evaluated":False,
    "source_computed_loads_proven_available_preexperiment":False,
    "original_lab_imaging_revalidated":False,
    "physical_mechanism_likelihoods_calibrated":False,
    "full_bhs_gp_rf_benchmark_performed":False,
    "unperformed_experiment_responses_available":False,
    "new_material_laboratory_tests_performed":False,
    "independent_physical_validation_claimed":False,
    "original_third_party_specimen_rows_redistributed":False,
    "claim_of_superiority":False,
}


class SourceGroupingContractError(ValueError):
    pass


def original_study_from_test_id(raw: str) -> tuple[int, int]:
    """Only published `study_specimen` / `study-specimen` encodings."""
    if type(raw) is not str:
        raise SourceGroupingContractError("UNTRUSTED_EXPERIMENT_SOURCE_IDENTIFIER")
    match = SOURCE_ID_PATTERN.fullmatch(raw)
    if not match:
        raise SourceGroupingContractError("UNRECOGNIZED_SOURCE_STUDY_TEST_ID_SYNTAX")
    source, specimen = (int(part) for part in match.groups())
    if source <= 0 or specimen <= 0 or source > 2000 or specimen > 1000000:
        raise SourceGroupingContractError("OUT_OF_DOMAIN_SOURCE_TEST_ID")
    return source, specimen


def _study_folds(studies: dict[int, list[tuple]], nfolds: int) -> list[dict]:
    if not isinstance(nfolds,int) or nfolds < 2 or len(studies) < nfolds:
        raise SourceGroupingContractError("NOT_ENOUGH_INDEPENDENT_STUDIES")
    assigned=[[] for _ in range(nfolds)]
    for index,source in enumerate(sorted(studies)):
        assigned[index % nfolds].append(source)
    if len({src for xs in assigned for src in xs})!=len(studies):
        raise SourceGroupingContractError("CROSS_FOLD_STUDY_LEAKAGE")
    folds=[]
    for i,subset in enumerate(assigned):
        rows=[row for src in subset for row in studies[src]]
        labels=Counter(b2.mapped_observed_mode(r[1]) for r in rows)
        folds.append({
            "fold_index":i,
            "distinct_source_articles":len(subset),
            "source_specimens":len(rows),
            "original_reported_global":labels["GLOBAL"],
            "original_reported_sectional":labels["SECTIONAL"],
            "original_reported_mixed_or_other":labels["MIXED_OR_UNRESOLVED"],
        })
    if sum(f["source_specimens"] for f in folds)!=sum(map(len,studies.values())):
        raise SourceGroupingContractError("SOURCE_GROUP_COVERAGE_FAILED")
    return folds


def _one_screen(studies: dict[int, list[tuple]], section_index: int) -> dict:
    per_group=[]
    confusion={"GLOBAL":{"GLOBAL":0,"SECTIONAL":0},
               "SECTIONAL":{"GLOBAL":0,"SECTIONAL":0}}
    abst=Counter()
    for group,rows in studies.items():
        stats={"source":group,"global_total":0,"global_decided":0,
               "global_correct":0,"global_wrong":0,
               "section_total":0,"section_decided":0,
               "section_correct":0,"section_wrong":0,
               "near_tie":0,"invalid":0}
        for _ident,mode,global_load,sec_s,sec_b in rows:
            observed=b2.mapped_observed_mode(mode)
            if observed=="MIXED_OR_UNRESOLVED":
                continue
            pred=b2.predicted_elastic_onset(global_load,
                                          sec_s if section_index==3 else sec_b)
            if observed=="GLOBAL":
                stats["global_total"]+=1
            else:
                stats["section_total"]+=1
            if pred.startswith("ABSTAIN_"):
                abst[pred]+=1
                stats["near_tie" if pred=="ABSTAIN_NEAR_EQUAL_ONSET" else "invalid"]+=1
                continue
            confusion[observed][pred]+=1
            if observed=="GLOBAL":
                stats["global_decided"]+=1
                stats["global_correct" if pred==observed else "global_wrong"]+=1
            else:
                stats["section_decided"]+=1
                stats["section_correct" if pred==observed else "section_wrong"]+=1
        per_group.append(stats)
    decided=sum(sum(v.values()) for v in confusion.values())
    correct=confusion["GLOBAL"]["GLOBAL"]+confusion["SECTIONAL"]["SECTIONAL"]
    wrong=decided-correct
    sample_global=sum(x["global_decided"] for x in per_group)
    active_global=[x for x in per_group if x["global_decided"]]
    group_error_counts=sorted((x["global_wrong"] for x in per_group),reverse=True)
    global_wrong=sum(group_error_counts)
    macro=(sum(x["global_correct"]/x["global_decided"] for x in active_global)
           / len(active_global) if active_global else None)
    return {
        "decided":decided,
        "correct":correct,
        "wrong":wrong,
        "abstentions":dict(sorted(abst.items())),
        "confusion_original_label_rows_prediction_columns":confusion,
        "original_global_decided":sample_global,
        "original_global_correct":confusion["GLOBAL"]["GLOBAL"],
        "original_global_wrong":confusion["GLOBAL"]["SECTIONAL"],
        "study_groups_with_decided_global_mode":len(active_global),
        "study_groups_with_at_least_one_correct_global_mode":sum(
            x["global_correct"]>0 for x in per_group),
        "study_groups_with_at_least_one_wrong_global_mode":sum(
            x["global_wrong"]>0 for x in per_group),
        "global_correct_share_specimen_weighted":(
            confusion["GLOBAL"]["GLOBAL"]/sample_global if sample_global else None),
        "global_correct_share_macro_over_source_studies_with_decided_global":macro,
        "top_three_source_studies_count_of_all_wrong_global_modes":
            sum(group_error_counts[:3]),
        "top_three_source_studies_share_of_all_wrong_global_modes":
            sum(group_error_counts[:3])/global_wrong if global_wrong else None,
        "source_group_identifiers_and_specimen_records_exported":False,
    }


def grouped_exploratory_diagnostic(rows: dict[str, tuple],
                                   expected_studies: int = EXPECTED_INDEPENDENT_SOURCE_ARTICLES) -> dict:
    """Rows: original source Test_ID -> (Failure Mode, global Pcr, section s, section b)."""
    if not isinstance(rows,dict) or not rows:
        raise SourceGroupingContractError("SOURCE_STUDY_DATA_EMPTY")
    by_study: dict[int,list[tuple]] = defaultdict(list)
    within=set()
    for ident,values in rows.items():
        if not isinstance(values,tuple) or len(values)!=4:
            raise SourceGroupingContractError("UNVERIFIED_MECHANICS_OR_MODE_SCHEMA")
        source,number=original_study_from_test_id(ident)
        if (source,number) in within:
            raise SourceGroupingContractError("DUPLICATE_SOURCE_WITHIN_STUDY_SPECIMEN")
        within.add((source,number))
        by_study[source].append((ident,*values))
    if len(by_study)!=expected_studies:
        raise SourceGroupingContractError("PUBLISHED_50_SOURCE_ARTICLES_NOT_REPRODUCED")
    orig=Counter(b2.mapped_observed_mode(v[0]) for v in rows.values())
    # Actual source counts mandatory in real execution; small manufactured tests may
    # verify group mechanics with a separately declared expected_studies count.
    if len(rows)==b0.EXPECTED_TOTAL and dict(orig)!=b2.EXPECTED_RAW_MODE_COUNTS:
        raise SourceGroupingContractError("ORIGINAL_PHYSICAL_MODE_HISTOGRAM_DRIFT")
    primary=_one_screen(by_study,3)
    secondary=_one_screen(by_study,4)
    if len(rows)==b0.EXPECTED_TOTAL:
        for key,r in (("single_section",primary),("built_up_section",secondary)):
            frozen=FROZEN_HISTORICAL_COUNTS[key]
            if (r["decided"]!=frozen["decided"] or
                r["correct"]!=frozen["correct"] or
                r["wrong"]!=frozen["wrong"] or
                r["abstentions"].get("ABSTAIN_NEAR_EQUAL_ONSET",0)!=frozen["near_ties"] or
                r["original_global_correct"]!=frozen["original_global_correct"] or
                r["original_global_wrong"]!=frozen["original_global_wrong"]):
                raise SourceGroupingContractError("IMMUTABLE_ORIGINAL_B2_RESULT_CHANGED")
    totals={key:sum(b2.mapped_observed_mode(r[1])==key for r in group)
            for key,group in []}  # no hidden training or label updates
    modes_per_group=[set(b2.mapped_observed_mode(r[1]) for r in group)
                     for group in by_study.values()]
    sizes=[len(grp) for grp in by_study.values()]
    folds=_study_folds(by_study,FROZEN_FOLD_COUNT)
    if len(rows)==b0.EXPECTED_TOTAL and sum(x["source_specimens"] for x in folds)!=b0.EXPECTED_TOTAL:
        raise SourceGroupingContractError("FOLD_TOTAL_NOT_COMPLETE")
    return {
        "schema":"BHS_V12_25_AUTHOR_STUDY_GROUPED_PHYSICAL_ONSET_DIAGNOSTIC",
        "original_source_specimen_count":len(rows),
        "verified_distinct_source_study_count":len(by_study),
        "manual_declared_distinct_source_articles":EXPECTED_INDEPENDENT_SOURCE_ARTICLES,
        "source_id_parsed_by_official_manual_not_row_index":True,
        "source_group_size_min":min(sizes),
        "source_group_size_median":median(sizes),
        "source_group_size_max":max(sizes),
        "original_reported_mode_scope":dict(sorted(orig.items())),
        "source_studies_with_at_least_one_pure_global":sum(
            "GLOBAL" in m for m in modes_per_group),
        "source_studies_with_at_least_one_pure_sectional":sum(
            "SECTIONAL" in m for m in modes_per_group),
        "source_studies_with_at_least_one_mixed_mode":sum(
            "MIXED_OR_UNRESOLVED" in m for m in modes_per_group),
        "source_studies_with_both_pure_global_and_sectional":sum(
            {"GLOBAL","SECTIONAL"} <= m for m in modes_per_group),
        "source_studies_only_one_of_pure_global_or_sectional":sum(
            len(m & {"GLOBAL","SECTIONAL"})==1 for m in modes_per_group),
        "source_studies_without_any_pure_mode":sum(
            len(m & {"GLOBAL","SECTIONAL"})==0 for m in modes_per_group),
        "structural_source_disjoint_folds_for_future_untrained_work":folds,
        "source_ids_and_specimen_level_data_redistributed":False,
        "historical_elastic_onset_recomputed_without_retraining":{
            "single_section":primary,"built_up_section":secondary,
        },
        "physical_source_of_mechanism_labels":"ORIGINAL_COMPILED_LITERATURE_CODES_NOT_INDEPENDENTLY_REIMAGED",
        "no_source_specific_label_group_assumed_independent":True,
        **NO_GO,
    }


def read_exact_original_author_source(source_dir: Path) -> dict[str,tuple]:
    files=[source_dir/name for name in b0.FILENAMES]
    original=b0.audit_tables(files)
    for f,meta in zip(files,original["tables"]):
        if meta["sha256"]!=b1.PINNED_SHA256[f.name]:
            raise SourceGroupingContractError("AUTHENTICATED_ORIGINAL_SOURCE_BYTES_CHANGED")
    with files[0].open(encoding="utf-8-sig",newline="") as stream:
        reader=csv.reader(stream)
        header=next(reader)
        if not set(REQUIRED_FIELDS).issubset(set(header[:b0.SOURCE_NAMED_COLUMNS])):
            raise SourceGroupingContractError("AUTHOR_SOURCE_MECHANICS_FIELDS_NOT_VERIFIED")
        ix=[header.index(field) for field in REQUIRED_FIELDS]
        values={}
        for raw in reader:
            if not any(v.strip() for v in raw[:b0.SOURCE_NAMED_COLUMNS]):
                continue
            ident,mode,global_p,section_s,section_b=(raw[i] for i in ix)
            if ident in values:
                raise SourceGroupingContractError("DUPLICATE_AUTHOR_TEST_ID")
            values[ident]=(mode,global_p,section_s,section_b)
    if len(values)!=b0.EXPECTED_TOTAL:
        raise SourceGroupingContractError("NOT_ALL_AUTHENTIC_SPECIMENS_INCLUDED")
    return values


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument("--source-directory",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    report=grouped_exploratory_diagnostic(read_exact_original_author_source(args.source_directory))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("Original study groups:",report["verified_distinct_source_study_count"])
    print("Source group size range:",report["source_group_size_min"],report["source_group_size_max"])
    for key,screen in report["historical_elastic_onset_recomputed_without_retraining"].items():
        print("SOURCE_GROUPED_DIAGNOSTIC",key,
              "groups_with_global_wrong",screen["study_groups_with_at_least_one_wrong_global_mode"],
              "global_macro_correct",screen["global_correct_share_macro_over_source_studies_with_decided_global"],
              "global_weighted_correct",screen["global_correct_share_specimen_weighted"])
    print("Independent heldout mechanistic hypothesis evaluation:",False)


if __name__=="__main__":
    main()
