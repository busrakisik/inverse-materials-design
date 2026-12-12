"""A two-step observation-contingent design policy for *predictive-model identity*.

Research prototype only. Hypothetical outcomes are integrated from an assumed
Gaussian predictive mixture, never looked up from a physical-data response pool.
This does not identify a physical mechanism or demonstrate a laboratory gain.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss

from scripts import bhs_v1218_dual_predictive_hypotheses as prior


OUTCOME_QUADRATURE_POINTS = 6
MIN_REMAINING = 2
MAX_PUBLIC_CANDIDATES = 6
INTEGRATION_TOL = 1e-8
FIRST_ACTION_ABSOLUTE_TIE_NATS = 1e-12
NO_GO = {
    **prior.NO_GO,
    "observation_contingent_two_step_software_implemented": True,
    "two_step_mathematical_value_only": True,
    "physical_mechanisms_identified": False,
    "independent_holdout_used": False,
    "full_bhs_fair_comparison_ready": False,
    "scored_validation_allowed": False,
    "prospective_lab_results": False,
    "claim_of_superiority": False,
    "laboratory_action_allowed": False,
}


class PlanningContractError(ValueError):
    pass


@dataclass(frozen=True)
class Branch:
    """A *hypothetical* mixture-quadrature branch; not a measured test."""
    generating_model: str
    synthetic_y_j: float
    integration_weight: float


def _future_branches(base: np.ndarray, models: tuple, model_weights: dict) -> list[Branch]:
    nodes, weights = hermgauss(OUTCOME_QUADRATURE_POINTS)
    branches = []
    for m in models:
        probability = model_weights[m.hypothesis]
        mu, variance = m.predict(base)
        if type(probability) not in (int, float) or not math.isfinite(probability) or probability <= 0:
            raise PlanningContractError("INVALID_MODEL_BRANCH_WEIGHT")
        for node, weight in zip(nodes, weights):
            y = mu + math.sqrt(2.0 * variance) * float(node)
            branch_weight = float(probability) * float(weight) / math.sqrt(math.pi)
            if not math.isfinite(y) or not math.isfinite(branch_weight) or branch_weight <= 0:
                raise PlanningContractError("NONFINITE_HYPOTHETICAL_BRANCH")
            branches.append(Branch(m.hypothesis, y, branch_weight))
    if len(branches) != 2 * OUTCOME_QUADRATURE_POINTS:
        raise PlanningContractError("UNEXPECTED_BRANCH_COUNT")
    if abs(math.fsum(b.integration_weight for b in branches) - 1.0) > INTEGRATION_TOL:
        raise PlanningContractError("PREDICTIVE_MIXTURE_QUADRATURE_NOT_NORMALIZED")
    return branches


def _hypothetical_update(models: tuple, base: np.ndarray, y: float) -> tuple[tuple, dict]:
    # Calling reveal() is permitted with Gaussian hypothetical negative y.
    # Actual source observations are separately validated as nonnegative in V12.18.
    clones = tuple(
        prior.ConditionalLinearModel(
            hypothesis=m.hypothesis,
            mean=m.mean.copy(),
            cov=m.cov.copy(),
            log_evidence=m.log_evidence,
        ) for m in models
    )
    for clone in clones:
        clone.reveal(base, y)
    weights = prior._model_probabilities(clones)
    if abs(math.fsum(weights.values()) - 1.0) > INTEGRATION_TOL:
        raise PlanningContractError("HYPOTHETICAL_POSTERIOR_NOT_NORMALIZED")
    return clones, weights


def _one_step_gain(base: np.ndarray, models: tuple, weights: dict) -> float:
    value = prior.expected_model_information_gain(base, models, weights)
    if not math.isfinite(value) or value < -INTEGRATION_TOL:
        raise PlanningContractError("INVALID_SECOND_STEP_EXPECTED_INFORMATION")
    return max(0.0, float(value))


def _first_action_numerically_stable(scores: dict[str, float]) -> str:
    """Break an information-gain near tie by identifier, not numerical noise.

    This explicitly post-first-run tolerance is documented in the original
    negative-result audit. It does not alter Bayesian likelihoods or scores.
    """
    if not scores or any(not math.isfinite(x) for x in scores.values()):
        raise PlanningContractError("INVALID_FIRST_ACTION_INFORMATION_SCORES")
    highest = max(scores.values())
    close = [cid for cid, score in scores.items()
             if highest - score <= FIRST_ACTION_ABSOLUTE_TIE_NATS]
    return min(close)


def plan_two_step(public: dict, observations: list | tuple = ()) -> dict:
    """Compute two-step expected model-ID information; do not reveal any real result.

    First choice maximizes a mixture-integrated expected future optimum.
    The fixed-second comparator uses *exactly the same* outcome integration.
    """
    if type(public) is not dict or len(public) > MAX_PUBLIC_CANDIDATES:
        raise PlanningContractError("CANDIDATE_POOL_EXCEEDS_FROZEN_SCOPE")
    normalized, observed, models, weights = prior.fit_from_visible_history(
        public, observations
    )
    seen = {cid for cid, _ in observed}
    remaining = sorted(set(normalized) - seen)
    if len(remaining) < MIN_REMAINING:
        raise PlanningContractError("NEED_AT_LEAST_TWO_UNREVEALED_CANDIDATES")
    if not all(math.isfinite(p) and p > 0 for p in weights.values()):
        raise PlanningContractError("INVALID_PRIOR_MODEL_ODDS")
    scores = {}
    for first_id in remaining:
        first = normalized[first_id]
        second_ids = [cid for cid in remaining if cid != first_id]
        immediate = _one_step_gain(first, models, weights)
        future = 0.0
        fixed_future = {cid: 0.0 for cid in second_ids}
        branch_trace = []
        for node_index, branch in enumerate(_future_branches(first, models, weights)):
            hypothetical_models, hypothetical_weights = _hypothetical_update(
                models, first, branch.synthetic_y_j
            )
            future_scores = {
                cid: _one_step_gain(normalized[cid], hypothetical_models, hypothetical_weights)
                for cid in second_ids
            }
            best_second = min(second_ids, key=lambda cid: (-future_scores[cid], cid))
            future += branch.integration_weight * future_scores[best_second]
            for cid, gain in future_scores.items():
                fixed_future[cid] += branch.integration_weight * gain
            branch_trace.append({
                "branch_index": node_index,
                "integration_component_not_known_true_model": branch.generating_model,
                "hypothetical_observation_j_not_physical": branch.synthetic_y_j,
                "integration_weight": branch.integration_weight,
                "posterior_model_weights_if_observed": hypothetical_weights,
                "second_candidate_if_observed": best_second,
                "second_information_gain_nats": future_scores[best_second],
            })
        if not math.isfinite(future):
            raise PlanningContractError("NONFINITE_FUTURE_EXPECTATION")
        fixed_second = min(second_ids, key=lambda cid: (-fixed_future[cid], cid))
        fixed_value = immediate + fixed_future[fixed_second]
        adaptive_value = immediate + future
        if adaptive_value + INTEGRATION_TOL < fixed_value:
            raise PlanningContractError("ADAPTIVE_POLICY_BELOW_FIXED_POLICY")
        if adaptive_value < -INTEGRATION_TOL:
            raise PlanningContractError("NEGATIVE_TOTAL_INFORMATION")
        scores[first_id] = {
            "immediate_information_nats": immediate,
            "expected_conditional_second_information_nats": future,
            "two_step_information_nats": max(0.0, adaptive_value),
            "best_fixed_second_candidate_id": fixed_second,
            "best_fixed_second_two_step_information_nats": max(0.0, fixed_value),
            "conditional_vs_fixed_information_nats_under_assumed_models":
                max(0.0, adaptive_value - fixed_value),
            "hypothetical_branch_count": len(branch_trace),
            "integration_weight_sum": math.fsum(x["integration_weight"] for x in branch_trace),
            "hypothetical_branches": branch_trace,
            "different_conditional_second_actions": len(set(
                b["second_candidate_if_observed"] for b in branch_trace)) > 1,
        }
    selected = _first_action_numerically_stable({
        cid: scores[cid]["two_step_information_nats"] for cid in remaining
    })
    greedy = _first_action_numerically_stable({
        cid: scores[cid]["immediate_information_nats"] for cid in remaining
    })
    # This does not claim that the two-step and greedy actions must differ.
    # It only certifies software capability to condition second action on y.
    return {
        "status": "SYNTHETIC_ONLY_TWO_STEP_PREDICTIVE_MODEL_DISCRIMINATION",
        "selection_objective": "TWO_STEP_EXPECTED_MODEL_ID_INFORMATION_NOT_MATERIAL_OPTIMIZATION",
        "first_selected_candidate_id": selected,
        "greedy_first_candidate_id": greedy,
        "model_probabilities_from_revealed_history": weights,
        "previously_revealed_count": len(observed),
        "candidate_scores": scores,
        "numerical_quadrature_first_step_outcomes": OUTCOME_QUADRATURE_POINTS,
        "numerical_quadrature_second_step_information": prior.QUADRATURE_POINTS,
        "first_action_numerical_tie_nats": FIRST_ACTION_ABSOLUTE_TIE_NATS,
        "post_first_result_numerical_stability_amendment": True,
        "assumed_gaussian_predictive_may_generate_negative_toughness": True,
        "hypothetical_future_outcomes_not_independently_measured": True,
        "model_families_are_nested_statistical_regressions_not_physical_mechanisms": True,
        "real_cost_model_calibrated": False,
        "real_decision_chronology_verified": False,
        "true_source_response_rows_read": False,
        "experimental_performance_score_computed": False,
        **NO_GO,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    public = {
        "fabricated-a": {"n": 12, "theta_deg": 90, "r_mm": 2.5, "t_mm": 1.0},
        "fabricated-b": {"n": 12, "theta_deg": 120, "r_mm": 2.5, "t_mm": 1.3},
        "fabricated-c": {"n": 8, "theta_deg": 60, "r_mm": 2.2, "t_mm": 0.7},
        "fabricated-d": {"n": 10, "theta_deg": 100, "r_mm": 2.8, "t_mm": 0.9},
    }
    first = plan_two_step(public, ())
    # This independent response is deliberately manufactured, not the
    # Gaussian integration branches and not an actual lab measurement.
    chosen = first["first_selected_candidate_id"]
    second = plan_two_step(public, ((chosen, 12.0),))
    record = {
        "schema": "BHS-V12.21-TWO-STEP-OBSERVATION-CONTINGENT-SYNTHETIC",
        "initial_two_step_plan": first,
        "fabricated_revealed_response_j": 12.0,
        "posterior_plan_after_fabricated_response": second,
        "source_data_downloaded": False,
        "real_physical_scores_calculated": False,
        "hypothesis_mechanism_classification_calibrated": False,
        **NO_GO,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
    print("Synthetic first:", chosen)
    print("Synthetic second plan:", second["first_selected_candidate_id"])
    print("A real physical mechanism performance: NOT ESTABLISHED")


if __name__ == "__main__":
    main()
