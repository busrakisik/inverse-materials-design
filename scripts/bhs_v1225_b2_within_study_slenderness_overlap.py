"""Exploratory post-result: same-source evidence availability for two physical regimes.

No individual specimen records or group IDs are returned. This is not a new
physical experiment or a causal estimate.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from scripts import bhs_v1224_b0_bristol_source_headers as original
from scripts import bhs_v1224_b2_elastic_onset_vs_experimental_modes as onset
from scripts import bhs_v1225_study_grouped_mechanics_audit as groups
from scripts import bhs_v1225_b1_slenderness_fixture_physical_audit as strata

LOW="LOW_LT_50"
HIGH="HIGH_GE_100"
EXPECTED_BANDS={LOW:29,"MID_50_TO_LT_100":48,HIGH:73}
NO_GO={
 "exploratory_after_aggregate_errors_inspected":True,
 "new_study_heldout_physical_likelihood_calibrated":False,
 "true_causal_slenderness_difference_identified":False,
 "original_individual_mechanism_images_reverified":False,
 "real_BHS_vs_GP_RF_policy_benchmark_ready":False,
 "source_specific_specimen_or_study_indices_exported":False,
 "claim_of_superiority":False,
}
class OverlapEvidenceError(ValueError):
    pass

def _screen(pglobal,section):
    x=onset.predicted_elastic_onset(pglobal,section)
    return "correct" if x=="GLOBAL" else (
        "wrong" if x=="SECTIONAL" else
        "near_equal" if x=="ABSTAIN_NEAR_EQUAL_ONSET" else "invalid")

def _contrast(pairs,method):
    valid=[]
    for lo,hi in pairs:
        lower=[v for v in lo if v[method] in ("correct","wrong")]
        higher=[v for v in hi if v[method] in ("correct","wrong")]
        if lower and higher:
            nlo=sum(v[method]=="correct" for v in lower)
            nhi=sum(v[method]=="correct" for v in higher)
            valid.append((len(lower),len(higher),nlo,nhi,
                          nhi/len(higher)-nlo/len(lower)))
    return {
        "n_overlap_units_with_decisions_in_both_bands":len(valid),
        "low_decided_from_these_units":sum(x[0] for x in valid),
        "high_decided_from_these_units":sum(x[1] for x in valid),
        "low_correct_from_these_units":sum(x[2] for x in valid),
        "high_correct_from_these_units":sum(x[3] for x in valid),
        "macro_high_minus_low_correct_fraction":(
            sum(x[4] for x in valid)/len(valid) if valid else None),
        "at_least_two_comparable_units":len(valid)>=2,
        "independent_causal_evidence":False,
    }

def examine_original_study_overlap(records:dict[str,tuple],
                                    global_total:int=150)->dict:
    """Record tuple: original Failure Mode, Pcre, Ps, Pb, KL/rb, BC, Section."""
    studies=defaultdict(lambda:defaultdict(list))
    cells=defaultdict(lambda:defaultdict(list))
    band_counts=Counter()
    class_counts=Counter()
    results={"single_section":Counter(),"built_up_section":Counter()}
    seen=set()
    source_count=set()
    for test_id,record in records.items():
        if not isinstance(record,tuple) or len(record)!=7:
            raise OverlapEvidenceError("ORIGINAL_SOURCE_ROW_SCHEMA_INVALID")
        source,sample=groups.original_study_from_test_id(test_id)
        if (source,sample) in seen:
            raise OverlapEvidenceError("ORIGINAL_CANONICAL_TEST_ID_DUPLICATE")
        seen.add((source,sample))
        source_count.add(source)
        mode,pg,ps,pb,slender,bc,section=record
        typ=onset.mapped_observed_mode(mode)
        class_counts[typ]+=1
        if typ!="GLOBAL":
            continue
        band=strata.slenderness_band(slender)
        band_counts[band]+=1
        status={"single_section":_screen(pg,ps),"built_up_section":_screen(pg,pb)}
        for method,value in status.items():
            results[method][value]+=1
        if band in (LOW,HIGH):
            bc=strata.raw_source_code(bc,"MISSING_BC")
            section=strata.raw_source_code(section,"MISSING_SECTION_CATEGORY")
            studies[source][band].append(status)
            cells[(source,bc,section)][band].append(status)
    if class_counts["GLOBAL"]!=global_total:
        raise OverlapEvidenceError("ORIGINAL_PURE_GLOBAL_CASES_MISSING")
    if len(records)==original.EXPECTED_TOTAL:
        if (dict(class_counts)!=onset.EXPECTED_RAW_MODE_COUNTS or
            len(source_count)!=50 or
            dict(band_counts)!=EXPECTED_BANDS):
            raise OverlapEvidenceError("ORIGINAL_STUDY_OR_SLENDERNESS_SCOPE_DRIFT")
        for method,old in strata.FROZEN_GLOBAL_COUNTS.items():
            if any(results[method][key]!=expected for key,expected in old.items()):
                raise OverlapEvidenceError("IMMUTABLE_GLOBAL_ERRORS_CHANGED")
    source_pairs=[(item[LOW],item[HIGH]) for item in studies.values()
                  if item.get(LOW) and item.get(HIGH)]
    cell_pairs=[(item[LOW],item[HIGH]) for item in cells.values()
                if item.get(LOW) and item.get(HIGH)]
    independent_source_cell_ids={
        source for (source,bc,sec),item in cells.items()
        if item.get(LOW) and item.get(HIGH)}
    return {
        "schema":"BHS_V12_25_B2_ORIGINAL_STUDY_LOW_HIGH_IDENTIFIABILITY",
        "original_source_specimen_total":len(records),
        "original_source_study_count":len(source_count),
        "original_pure_global_total":global_total,
        "same_predeclared_slenderness_cohort_global_counts":dict(sorted(band_counts.items())),
        "n_original_studies_with_both_low_and_high_global":len(source_pairs),
        "n_original_studies_with_both_low_high_same_BC_and_section":len(independent_source_cell_ids),
        "n_source_BC_section_cells_with_low_high":len(cell_pairs),
        "study_matched_source_contrasts":{
            method:_contrast(source_pairs,method)
            for method in ("single_section","built_up_section")},
        "same_study_same_BC_same_section_contrasts":{
            method:_contrast(cell_pairs,method)
            for method in ("single_section","built_up_section")},
        "study_covariate_overlap_is_not_randomized_assignment":True,
        **NO_GO,
    }

def main()->None:
    p=argparse.ArgumentParser()
    p.add_argument("--source-directory",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    samples=strata.get_author_pinned_covar_values(args.source_directory)
    prior=strata.stratify_original_global_cases(samples)
    if prior["pure_original_global_cases_accounted_for"]!=150:
        raise OverlapEvidenceError("B1_SOURCE_INTEGRITY_NOT_VERIFIED")
    data=examine_original_study_overlap(samples)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    print("Source studies with actual low/high global overlap:",
          data["n_original_studies_with_both_low_and_high_global"])
    print("Source studies with within-BC and section overlap:",
          data["n_original_studies_with_both_low_high_same_BC_and_section"])
    print("Original source study causal mechanism established:",False)

if __name__=="__main__":
    main()
