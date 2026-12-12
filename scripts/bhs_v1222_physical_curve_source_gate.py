"""V12.22: admissible source-linked physical force-curve signatures.

Analyzes only explicitly passed source paths. Does not download, train a model,
assign physical failure-mode labels, or select experiments using test outcomes.
Real force traces remain in their independently licensed source repository.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
from statistics import median

EXPECTED_PARAMS = (
    "ID_Number", "c4_base", "c8_base", "c4_top", "c8_top",
    "twist_linear", "twist_amplitude", "twist_period", "perimeter_ratio",
    "height", "mass", "thickness", "material",
)
EXPECTED_DISPLACEMENT = ("ID_Number", "Displacement")
EXPECTED_FORCES = ("ID_Number",) + tuple(f"Force{i}" for i in range(1, 101))
SOURCE_COMMIT = "d7096226e06b64233f5586bfff5d40627c296a81"
SOURCE_GIT_BLOBS = {
    "parameters.csv": "74f19a976f99082a4bd74e507dc15435d64cce3e",
    "displacements.csv": "38b8a669eef41ed7133e84ccb850df279485c071",
    "forces.csv": "21620031891edeeafd9530cbb6479f7e15500e9f",
}
SOURCE_REPORTED_COUNT = 12705
SOURCE_FIELDS_GEOMETRY = EXPECTED_PARAMS[1:-1]
STUDY_NO_GO = {
    "development_only": True,
    "processed_source_curves_not_raw_instron": True,
    "original_action_timeline_verified": False,
    "historical_policy_propensities_verified": False,
    "source_experiment_images_matched_to_ids": False,
    "independently_measured_material_constitutive_laws_verified": False,
    "physical_mechanisms_discriminated": False,
    "curve_signatures_are_physical_mechanism_labels": False,
    "independent_holdout_used": False,
    "new_bhs_gp_rf_policy_comparison_allowed": False,
    "counterfactual_unperformed_experiment_responses_available": False,
    "scored_validation_allowed": False,
    "physical_laboratory_action_performed": False,
    "claim_of_material_discovery": False,
    "claim_of_superiority": False,
}
CATEGORIES = ("LOCAL_ONLY", "SUSTAINED_ONLY", "BOTH", "NEITHER", "INELIGIBLE")


class PhysicalEvidenceContractError(ValueError):
    pass


def _numeric(s: str, field: str, *, strictly_positive: bool = False) -> float:
    if type(s) is not str or not s.strip():
        raise PhysicalEvidenceContractError("MISSING_NUMBER_" + field)
    try:
        v = float(s)
    except ValueError as exc:
        raise PhysicalEvidenceContractError("NOT_NUMERIC_" + field) from exc
    if not math.isfinite(v) or (strictly_positive and v <= 0):
        raise PhysicalEvidenceContractError("NONFINITE_OR_NONPOSITIVE_" + field)
    return v


def _rows(path: Path, expected_header: tuple[str, ...], kind: str) -> dict:
    """Fail closed on source schema, IDs, extra/missing columns or duplicates."""
    if not isinstance(path, Path) or not path.is_file():
        raise PhysicalEvidenceContractError("SOURCE_FILE_NOT_PRESENT_" + kind)
    if path.stat().st_size > 35_000_000:
        raise PhysicalEvidenceContractError("SOURCE_FILE_SIZE_OUTSIDE_AUDIT_LIMIT")
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != expected_header:
            raise PhysicalEvidenceContractError("SOURCE_HEADER_MISMATCH_" + kind)
        out = {}
        for row in reader:
            if None in row or len(row) != len(expected_header):
                raise PhysicalEvidenceContractError("SOURCE_ROW_WIDTH_MISMATCH_" + kind)
            ident = row["ID_Number"]
            if type(ident) is not str or not ident.strip() or ident in out:
                raise PhysicalEvidenceContractError("MISSING_OR_DUPLICATE_SOURCE_ID_" + kind)
            if len(ident) > 128:
                raise PhysicalEvidenceContractError("UNBOUNDED_SOURCE_ID")
            if kind == "parameters":
                for field in SOURCE_FIELDS_GEOMETRY:
                    value = _numeric(row[field],field)
                    if field in ("height","mass","thickness","perimeter_ratio") and value <= 0:
                        raise PhysicalEvidenceContractError("NONPHYSICAL_SOURCE_GEOMETRY")
                if not row["material"] or not row["material"].strip():
                    raise PhysicalEvidenceContractError("MISSING_SOURCE_MATERIAL")
                out[ident] = row["material"].strip()
            elif kind == "displacements":
                out[ident] = _numeric(row["Displacement"],"Displacement",
                                     strictly_positive=True)
            elif kind == "forces":
                values = tuple(_numeric(row[key],key) for key in EXPECTED_FORCES[1:])
                if any(v < 0 for v in values):
                    raise PhysicalEvidenceContractError("NEGATIVE_PROCESSING_BASELINE_FORCE")
                out[ident] = values
            else:
                raise PhysicalEvidenceContractError("UNKNOWN_SOURCE_TABLE")
            if len(out) > 50000:
                raise PhysicalEvidenceContractError("SOURCE_ROW_COUNT_TOO_LARGE")
    if not out:
        raise PhysicalEvidenceContractError("EMPTY_SOURCE_" + kind)
    return out


def classify_processed_curve(forces: tuple[float, ...], max_disp_mm: float) -> dict:
    """No causal classification; 100-point, explicitly posttest curve signatures."""
    if not isinstance(forces,(tuple,list)) or len(forces) != 100:
        raise PhysicalEvidenceContractError("FORCE_LENGTH_MUST_BE_100")
    if type(max_disp_mm) not in (int,float) or not math.isfinite(max_disp_mm) or max_disp_mm<=0:
        raise PhysicalEvidenceContractError("INVALID_DISPLACEMENT")
    if any(type(v) not in (int,float) or not math.isfinite(v) or v < 0 for v in forces):
        raise PhysicalEvidenceContractError("INVALID_NONNEGATIVE_FORCE_CURVE")
    fmax=max(forces)
    if fmax<=0:
        return {"category":"INELIGIBLE","normalized_integral":None,
                "local_loss_signature":False,"sustained_signature":False}
    early_idx=max(range(10,60),key=lambda i:(forces[i],-i))
    peak=forces[early_idx]
    trough=min(forces[early_idx+1:min(100,early_idx+21)])
    late=median(forces[70:90])
    integral=sum((forces[i]+forces[i+1])/(2*99) for i in range(99))/fmax
    midlate=median(forces[30:80])
    local=(peak>=0.80*fmax and trough<=0.60*peak and late<=0.55*peak)
    sustained=(midlate>=0.50*fmax and integral>=0.45)
    category=("BOTH" if local and sustained else
              "LOCAL_ONLY" if local else
              "SUSTAINED_ONLY" if sustained else "NEITHER")
    return {"category":category,"normalized_integral":float(integral),
            "local_loss_signature":bool(local),"sustained_signature":bool(sustained)}


def ideal_cylinder_nominal_onsets(*, radius_mm:float, thickness_mm:float,
    young_modulus_mpa:float, yield_stress_mpa:float, poisson_ratio:float,
    ideal_circular_thin_shell_proven:bool, predecision_material_tests_proven:bool,
    fixture_and_boundary_conditions_proven:bool) -> dict:
    """Textbook *perfect uniform circular shell* onset comparison; not real GCS.

    Even successful numerical predictions do not identify observed mechanisms.
    """
    if not all((ideal_circular_thin_shell_proven,
                predecision_material_tests_proven,
                fixture_and_boundary_conditions_proven)):
        raise PhysicalEvidenceContractError("IDEAL_CYLINDER_SOURCE_EVIDENCE_NOT_PROVEN")
    vals=(radius_mm,thickness_mm,young_modulus_mpa,yield_stress_mpa,poisson_ratio)
    if any(type(v) not in (float,int) or not math.isfinite(v) for v in vals):
        raise PhysicalEvidenceContractError("INVALID_MATERIAL_OR_GEOMETRY_SCALAR")
    if (radius_mm<=0 or thickness_mm<=0 or thickness_mm/radius_mm>0.1
        or young_modulus_mpa<=0 or yield_stress_mpa<=0 or not (0<poisson_ratio<0.5)):
        raise PhysicalEvidenceContractError("CLASSICAL_SHELL_DOMAIN_NOT_MET")
    b=2*math.pi*young_modulus_mpa*thickness_mm**2/math.sqrt(
        3*(1-poisson_ratio**2))
    y=2*math.pi*radius_mm*thickness_mm*yield_stress_mpa
    return {"elastic_perfect_shell_threshold_n":b,
            "uniform_axial_yield_threshold_n":y,
            "ideal_threshold_ratio":b/y,
            "smaller_ideal_threshold":"H_BUCKLING_FIRST" if b<y
              else "H_MATERIAL_YIELD_FIRST" if y<b else "TIED_IDEAL_THRESHOLDS",
            "real_specimen_mechanism_diagnosed":False,
            "gcs_experiment_failure_mode_inferred":False,
            "source_2026_material_calibration_verified":False}


def audit_processed_author_source(params_path:Path,disp_path:Path,force_path:Path)->dict:
    """All numeric outcomes used only after frozen source/schema contract."""
    params=_rows(params_path,EXPECTED_PARAMS,"parameters")
    disp=_rows(disp_path,EXPECTED_DISPLACEMENT,"displacements")
    curves=_rows(force_path,EXPECTED_FORCES,"forces")
    keys=set(params)
    if keys!=set(disp) or keys!=set(curves):
        raise PhysicalEvidenceContractError("AUTHOR_EXPERIMENT_ID_SET_MISMATCH")
    if len(keys)!=SOURCE_REPORTED_COUNT:
        raise PhysicalEvidenceContractError("PUBLISHED_COUNT_NOT_REPRODUCED")
    counts=Counter()
    materials=Counter()
    for key in sorted(keys):
        outcome=classify_processed_curve(curves[key],disp[key])
        counts[outcome["category"]]+=1
        materials[params[key]]+=1
    if sum(counts.values())!=len(keys) or any(counts[x]<0 for x in counts):
        raise PhysicalEvidenceContractError("SOURCE_ACCOUNTING_INCOMPLETE")
    return {
       "schema":"BHS-V12.22-EXTERNAL-GCS-PROCESSED-PHYSICAL-CURVE-AUDIT",
       "source_repository":"samsilverman/nonlinear-deformation-design",
       "source_git_commit":SOURCE_COMMIT,
       "source_git_blob_ids":SOURCE_GIT_BLOBS,
       "source_reported_experiment_count":SOURCE_REPORTED_COUNT,
       "independently_checked_three_table_join_count":len(keys),
       "id_sets_identical_after_independent_join":True,
       "author_processed_curve_points":100,
       "materials_detected_count":len(materials),
       "material_counts_sorted":dict(sorted(materials.items())),
       "signature_count_summary":{x:counts[x] for x in CATEGORIES},
       "all_original_records_accounted_for":True,
       "experiment_level_results_redistributed":False,
       "source_file_sha_verified_externally_before_analysis_required":True,
       "source_curve_contents_read":True,
       "evidence_status":"PROCESSED_SOURCE_CURVES_AUDITED_DESCRIPTIVE_SIGNATURES_ONLY",
       "no_mechanism_inference_from_force_curve_only":True,
       "no_model_training_or_parameter_fitting":True,
       "no_physical_evaluation_of_hypothesis_bayes_likelihoods":True,
       "source_data_license_distinct_from_software_mit":True,
       **STUDY_NO_GO,
    }


def main()->None:
    p=argparse.ArgumentParser()
    p.add_argument("--parameters",type=Path,required=True)
    p.add_argument("--displacements",type=Path,required=True)
    p.add_argument("--forces",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    summary=audit_processed_author_source(args.parameters,args.displacements,args.forces)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("Source processed experiments:",summary["independently_checked_three_table_join_count"])
    print("Curve-signature counts:",summary["signature_count_summary"])
    print("Physical cause identified:",False)
    print("Any new BHS-vs-GP/RF score:",False)


if __name__=="__main__":
    main()
