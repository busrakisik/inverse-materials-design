"""Finite model discrimination under persistent nuisance alternatives.

Conditional independence of repeated observations given model and nuisance
is an explicit assumption. No physical likelihood or authorization is implied.
"""
from itertools import combinations, product
from math import fsum, isfinite, prod
from scripts.bhs_v1227_discrimination import _probabilities

MAX_JOINT_CELLS = 100_000
MAX_PAIR_CELL_WORK = 2_000_000


def _label(x):
    return isinstance(x, str) and bool(x.strip())


def audit_plan(models, experiments, plan):
    """Audit all cross-model nuisance pairs; never average away a collision.

    models: {model: {persistent_nuisance: {experiment: probability_vector}}}
    experiments: {experiment: ordered distinct outcome labels}
    plan: ordered unique experiment names (one observation per name)
    """
    if not isinstance(models, dict) or len(models) < 2:
        raise ValueError("At least two competing models required")
    if not isinstance(experiments, dict) or not experiments:
        raise ValueError("Experiment definitions required")
    if not isinstance(plan, (list, tuple)) or not plan:
        raise ValueError("Nonempty plan required")
    if any(not _label(x) or x not in experiments for x in plan) or len(set(plan)) != len(plan):
        raise ValueError("Unknown or repeated experiment")
    for name, labels in experiments.items():
        if (not _label(name) or not isinstance(labels, (list, tuple)) or len(labels) < 2
                or any(not _label(x) for x in labels) or len(set(labels)) != len(labels)):
            raise ValueError("Invalid outcome definitions")
    cells = prod(len(experiments[a]) for a in plan)
    if cells > MAX_JOINT_CELLS:
        raise ValueError("Joint outcome space exceeds exact audit limit")
    variants = {}
    for model, nuisance in models.items():
        if not _label(model) or not isinstance(nuisance, dict) or not nuisance:
            raise ValueError("Every model needs explicit nuisance alternatives")
        variants[model] = {}
        for label, rows in nuisance.items():
            if not _label(label) or not isinstance(rows, dict) or set(rows) != set(experiments):
                raise ValueError("All variants must cover the same experiments")
            variants[model][label] = {a: _probabilities(rows[a], len(experiments[a]))
                                      for a in experiments}
    pairs = sum(len(variants[m]) * len(variants[n]) for m, n in combinations(variants, 2))
    if pairs * cells > MAX_PAIR_CELL_WORK:
        raise ValueError("Pairwise audit exceeds exact work limit")

    def joint(rows):
        return tuple(prod(v) for v in product(*(rows[a] for a in plan)))

    joint_rows = {m: {s: joint(rows) for s, rows in nuisance.items()}
                  for m, nuisance in variants.items()}
    results = []
    for m, n in combinations(sorted(variants), 2):
        for s, t in product(sorted(variants[m]), sorted(variants[n])):
            distance = min(1.0, 0.5 * fsum(abs(a-b) for a,b in
                           zip(joint_rows[m][s], joint_rows[n][t])))
            results.append({"models": [m,n], "nuisance": [s,t],
                            "total_variation": distance,
                            "equal_prior_pair_error": (1-distance)/2})
    worst = min(r["total_variation"] for r in results)
    return {"plan": list(plan), "joint_cells": cells, "pairs": results,
            "minimum_pair_distance": worst,
            "maximum_equal_prior_pair_error": (1-worst)/2,
            "numerical_collision_at_1e_12": worst <= 1e-12,
            "conditional_independence_assumed": True,
            "physical_action_authorized": False}


def compare_plans(models, experiments, plans, costs, budget, required_distance):
    """Select the best finite feasible plan by minimum pairwise distance.

    The threshold is caller-specified and has no physical calibration here.
    Costs are additive. No adaptive-policy or continuous-nuisance guarantee.
    """
    for x in (budget, required_distance):
        if isinstance(x, bool) or not isinstance(x, (int,float)) or not isfinite(x) or x < 0:
            raise ValueError("Invalid budget or distance")
    if required_distance > 1:
        raise ValueError("Distance threshold exceeds one")
    if not isinstance(plans, dict) or not isinstance(costs, dict) or set(costs) != set(experiments):
        raise ValueError("Plan and cost mappings required")
    if any(isinstance(x, bool) or not isinstance(x, (int,float)) or not isfinite(x) or x <= 0
           for x in costs.values()):
        raise ValueError("Costs must be positive and finite")
    scores, excluded = {}, {}
    for name, plan in plans.items():
        if not _label(name):
            raise ValueError("Invalid plan name")
        r = audit_plan(models, experiments, plan)
        cost = fsum(costs[a] for a in plan)
        if cost > budget:
            excluded[name] = "OVER_BUDGET"
        elif r["numerical_collision_at_1e_12"] or r["minimum_pair_distance"] < required_distance:
            excluded[name] = "INSUFFICIENT_PAIR_SEPARATION"
        else:
            scores[name] = {"cost": cost, "audit": r}
    order = sorted(scores, key=lambda n: (-scores[n]["audit"]["minimum_pair_distance"],
                                          scores[n]["cost"], n))
    selected = order[0] if order else None
    if selected is not None and len(order) > 1:
        a,b = (scores[n] for n in order[:2])
        if abs(a["audit"]["minimum_pair_distance"]-b["audit"]["minimum_pair_distance"]) <= 1e-12 and abs(a["cost"]-b["cost"]) <= 1e-12:
            selected = None
    return {"candidate": selected, "scores": scores, "excluded": excluded,
            "status": ("CONDITIONAL_PLAN_ONLY" if selected else
                       "UNRESOLVED_TIE" if order else "NO_SEPARATING_PLAN"),
            "physical_action_authorized": False}
