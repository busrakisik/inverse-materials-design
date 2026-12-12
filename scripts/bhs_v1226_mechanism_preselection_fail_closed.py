"""Fail-closed scientific evidence gate for true specimen mode and preselection inputs.

An article reporting experimental failure is not the same as re-verifying a
specific specimen image. A later engineering calculation is not proof that
the calculation existed before the original experiment was selected.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path

CANONICAL_MODES=("GLOBAL","LOCAL","DISTORTIONAL","INTERACTIVE","AMBIGUOUS")
OUTCOME_ONLY={
    "Failure Mode", "Failure Mode_S", "Failure Mode_b", "CFM",
    "Ptest(kN)", "Ptest", "Pt/PDSM_s", "Pt/PDSM_b",
}
AUTHORED_POSTCOMPUTED={
    "Pcre (kN)", "P(crl,crd)_s", "P(crl,crd)_b",
}
COUPON_DEPENDENT={"E(Mpa)", "Fy(Mpa)"}
DESIGN_POTENTIALLY_PRETEST={
    "Test_Label", "Section_Types", "Sections_Category",
    "L(mm)", "t(mm)", "h(mm)", "b(mm)", "BC", "FS (mm)",
}

class PhysicalAuditContractError(ValueError):
    pass


def original_specimen_mechanism_gate(cert:dict|None)->dict:
    if not isinstance(cert,dict):
        return {
            "admitted":False,
            "status":"SOURCE_REPORTED_MODE_NOT_INDEPENDENTLY_VERIFIED",
            "why":"NO_EXACT_SPECIMEN_AND_INDEPENDENT_IMAGE_REVIEW_EVIDENCE",
        }
    mandatory=(
      "original_peer_reviewed_source_uri","original_author_specimen_key",
      "unambiguous_dataset_to_paper_specimen_mapping",
      "original_photograph_or_instrumented_deformation_source_uri",
      "same_specimen_image_or_shape_evidence",
      "physically_observed_failure_mode",
      "independent_reviewer_evidence_uri",
      "reviewer_reproduction_record_sha256",
    )
    if any(not cert.get(k) for k in mandatory):
        return {"admitted":False,"status":"SOURCE_REPORTED_MODE_NOT_INDEPENDENTLY_VERIFIED",
                "why":"MISSING_ONE_OR_MORE_SAME_SPECIMEN_PHYSICAL_MODE_PROOFS"}
    if cert["physically_observed_failure_mode"] not in CANONICAL_MODES:
        raise PhysicalAuditContractError("UNKNOWN_PHYSICAL_MECHANISM_ADJUDICATION")
    if (cert["physically_observed_failure_mode"]=="AMBIGUOUS" or
        cert.get("original_photo_is_simulation_or_theoretical",True) or
        cert.get("reviewer_saw_original_same_specimen_image",False) is not True or
        cert.get("dataset_specimen_mapping_crosschecked",False) is not True or
        cert.get("independent_mode_adjudication_completed",False) is not True):
        return {
            "admitted":False,
            "status":"SOURCE_REPORTED_MODE_NOT_INDEPENDENTLY_VERIFIED",
            "why":"PHYSICAL_MODE_AMBIGUOUS_OR_ORIGINAL_IMAGE_NOT_INDEPENDENTLY_ADJUDICATED",
        }
    # Contract-satisfied only: no external visual reviewer or paper fetch is
    # actually conducted by this function, so it cannot certify source truth.
    return {
        "admitted":False,
        "status":"EXTERNAL_INDEPENDENT_REVIEW_REQUIRED",
        "why":"EVIDENCE_FIELDS_PRESENT_BUT_SOURCE_IMAGE_AUTHENTICITY_NOT_REVIEWED_BY_EXECUTION",
    }


def source_feature_preselection_gate(feature:str,cert:dict|None)->dict:
    if feature in OUTCOME_ONLY:
        return {"admitted":False,"status":"PROHIBITED_OUTCOME_LEAKAGE",
                "why":"SOURCE_OUTCOME_OR_DERIVED_FAILURE_MODE_KNOWN_AFTER_TEST"}
    if feature in AUTHORED_POSTCOMPUTED:
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION",
                "why":"BRISTOL_CUFSM_POSTCOMPILED_COMPUTATION_WITH_NO_ORIGINAL_CHOICE_LOG"}
    if not isinstance(cert,dict):
        kind=("COUPON_TIMING_NOT_PROVEN" if feature in COUPON_DEPENDENT else
              "ORIGINAL_DECISION_TIME_NOT_PROVEN")
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION","why":kind}
    keys=(
        "original_source_uri",
        "record_creation_timestamp",
        "original_candidate_selection_timestamp",
        "source_record_hash",
        "source_specimen_or_material_batch_match",
        "independent_source_timeline_review_uri",
    )
    if any(not cert.get(k) for k in keys):
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION",
                "why":"MISSING_ORIGINAL_TIMESTAMPS_OR_BATCH_MATCH_AND_INDEPENDENT_REVIEW"}
    if cert.get("chronology_confirmed_by_independent_source",False) is not True:
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION",
                "why":"HISTORICAL_SOURCE_CHRONOLOGY_NOT_CHECKED"}
    try:
        created=datetime.fromisoformat(cert["record_creation_timestamp"])
        selected=datetime.fromisoformat(cert["original_candidate_selection_timestamp"])
    except (TypeError,ValueError,OverflowError):
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION",
                "why":"ORIGINAL_DATES_NOT_VALID_ISO_TIMESTAMPS"}
    if created.tzinfo is None or selected.tzinfo is None:
        return {"admitted":False,"status":"NOT_PROVEN_PRESELECTION",
                "why":"SOURCE_TIMESTAMPS_LACK_EXPLICIT_TIME_ZONE"}
    if created >= selected:
        return {"admitted":False,"status":"SOURCE_RECORD_POSTSELECTION",
                "why":"NOT_STRICTLY_BEFORE_ORIGINAL_CANDIDATE_CHOICE"}
    return {"admitted":False,"status":"EXTERNAL_TIMELINE_REVIEW_REQUIRED",
            "why":"FORMAL_MANIFEST_ONLY; ORIGINAL_SOURCE_DATES_NOT_VERIFIED_BY_THIS_EXECUTION"}


def research_readiness(original_sources:dict|None=None)->dict:
    original_sources=original_sources or {}
    studies={}
    for source_id in ("29","34"):
        evidence=original_sources.get(source_id,{})
        mechanism=original_specimen_mechanism_gate(evidence.get("mechanism"))
        features={}
        for f in ("Test_Label","BC","E(Mpa)","Fy (Mpa)","Pcre (kN)",
                  "P(crl,crd)_s","P(crl,crd)_b","Ptest(kN)","Failure Mode",
                  "Failure Mode_S","CFM"):
            features[f]=source_feature_preselection_gate(
                f,(evidence.get("preselection_certificates") or {}).get(f))
        studies[source_id]={
            "same_specimen_independently_observed_mechanism":mechanism,
            "original_experiment_choice_time_feature_proofs":features,
            "mechanism_admitted":False,
            "all_required_preselection_inputs_admitted":False,
            "qualified_for_physical_bhs_policy_evaluation":False,
        }
    return {
        "schema":"BHS_V12_26_STRICT_PHYSICAL_MECHANISM_AND_PRESELECTION_GATE",
        "underlying_real_physical_experiments_exist":True,
        "source_original_reported_failure_modes_exist":True,
        "independent_per_specimen_mechanism_validation_completed":False,
        "historical_preselection_availability_confirmed":False,
        "eligible_actual_historical_policy_experiments":0,
        "source_paper_gates":studies,
        "independent_counterfactual_action_outcomes_observed":False,
        "calibrated_physical_hypothesis_likelihoods":False,
        "independent_real_source_holdout_validated":False,
        "full_bhs_gp_rf_policy_comparison_allowed":False,
        "claim_of_physical_mechanism_discovery":False,
    }


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    r=research_readiness()
    args.out.parent.mkdir(exist_ok=True,parents=True)
    args.out.write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print("Historical experimental mechanism validated independently:",False)
    print("Original decision-time mechanical input availability verified:",False)
    print("Real physically grounded BHS policy experiment admitted:",False)

if __name__=="__main__":
    main()
