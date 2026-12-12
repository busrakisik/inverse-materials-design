"""Structural checks for stage-specific observations and decision-time access.

These checks do not authenticate external records or admit physical experiments.
"""
from datetime import datetime
from re import fullmatch

STAGES = {"ONSET", "PEAK_LOAD", "ULTIMATE_DEFORMATION"}
MODES = {"LOCAL", "GLOBAL_FLEXURAL", "DISTORTIONAL", "FLEXURAL_TORSIONAL",
         "INTERACTIVE", "OTHER", "AMBIGUOUS"}
OBSERVATIONS = {"PHYSICAL_IMAGE", "PHYSICAL_INSTRUMENT_TRACE"}


def _result(status):
    return {"admitted": False, "status": status}


def _instant(value):
    if not isinstance(value, str):
        raise ValueError("Missing timestamp")
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("Timestamp needs UTC offset")
    return stamp


def _digest(value):
    return isinstance(value, str) and fullmatch(r"[0-9a-f]{64}", value) is not None


def stage_observation(record, expected_trial, target_stage):
    if target_stage not in STAGES:
        return _result("UNKNOWN_TARGET_STAGE")
    if not isinstance(record, dict) or not isinstance(expected_trial, str) or not expected_trial.strip():
        return _result("MISSING_TRIAL_EVIDENCE")
    if record.get("kind") not in OBSERVATIONS:
        return _result("NOT_PHYSICAL_OBSERVATION")
    if record.get("identity_scope") != "EXACT_TRIAL" or record.get("trial_key") != expected_trial:
        return _result("TRIAL_IDENTITY_UNRESOLVED")
    if record.get("stage") != target_stage:
        return _result("OBSERVATION_STAGE_MISMATCH")
    if record.get("mode") not in MODES or record.get("mode") == "AMBIGUOUS":
        return _result("MODE_UNRESOLVED")
    if not _digest(record.get("record_sha256")) or not record.get("source_locator"):
        return _result("MISSING_SOURCE_RECORD")
    if target_stage == "ONSET" and record.get("time_resolved") is not True:
        return _result("ONSET_NOT_TIME_RESOLVED")
    return _result("EXTERNAL_TRIAL_AND_MECHANISM_REVIEW_REQUIRED")


def decision_access(record):
    if not isinstance(record, dict):
        return _result("MISSING_ACCESS_EVIDENCE")
    if record.get("outcome_dependent") is not False:
        return _result("OUTCOME_DEPENDENCE_NOT_EXCLUDED")
    if not _digest(record.get("record_sha256")) or not record.get("source_locator"):
        return _result("MISSING_SOURCE_RECORD")
    if not record.get("candidate_pool_ref") or not record.get("decision_log_ref") or not record.get("decision_actor_ref"):
        return _result("MISSING_DECISION_CONTEXT")
    try:
        created, available, selected, started = (
            _instant(record.get(k)) for k in (
                "created_at", "available_to_actor_at", "selected_at", "test_started_at"))
    except (ValueError, TypeError, OverflowError):
        return _result("MISSING_OR_INVALID_CHRONOLOGY")
    if not created <= available < selected < started:
        return _result("CHRONOLOGY_NOT_PREDECISION")
    if record.get("matching_revision_and_batch") is not True:
        return _result("REVISION_OR_BATCH_UNRESOLVED")
    return _result("EXTERNAL_ACCESS_AND_TIMELINE_REVIEW_REQUIRED")
