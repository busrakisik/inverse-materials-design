"""Finite-hypothesis discrimination for protocol development.

Numerical scores are conditional on supplied probability models. This module
does not verify physical observations, authorize a laboratory action, or
estimate likelihoods from experimental records.
"""
from math import fsum, isclose, isfinite, log2


def _probabilities(values, n):
    if not isinstance(values, (list, tuple)) or len(values) != n or n < 2:
        raise ValueError("Invalid probability vector dimensions")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or
           not isfinite(x) or x < 0 or x > 1 for x in values):
        raise ValueError("Invalid probability")
    if not isclose(fsum(values), 1.0, abs_tol=1e-12, rel_tol=0):
        raise ValueError("Probability vector must sum to one")
    total = fsum(values)
    return tuple(x / total for x in values)


def information_bits(prior, likelihood):
    """I(H;Y), including ambiguous or missing observations as explicit outcomes."""
    p = _probabilities(prior, len(prior))
    if not isinstance(likelihood, (list, tuple)) or len(likelihood) != len(p):
        raise ValueError("One likelihood row per hypothesis required")
    if not isinstance(likelihood[0], (list, tuple)):
        raise ValueError("Invalid outcome row")
    n = len(likelihood[0])
    rows = [_probabilities(row, n) for row in likelihood]
    marginal = [fsum(p[h] * rows[h][y] for h in range(len(p))) for y in range(n)]
    terms = []
    for h, ph in enumerate(p):
        for y, q in enumerate(rows[h]):
            w = ph * q
            if w > 0:
                terms.append(w * (log2(q) - log2(marginal[y])))
    result = fsum(terms)
    if result < -1e-10:
        raise ArithmeticError("Negative mutual information")
    return max(0.0, result)


def rank_candidates(scenarios, candidates, budget, minimum_rate):
    """Maximize worst-case conditional information per cost; abstain on ties.

    Identical hypothesis/outcome labels must be defined by the caller's frozen
    protocol across all scenarios. Cost and budget use the same positive unit.
    Eligibility is a protocol input, not a verified safety certificate.
    """
    if not isinstance(scenarios, dict) or not scenarios:
        raise ValueError("Nonempty scenario mapping required")
    if not isinstance(candidates, dict):
        raise ValueError("Candidate mapping required")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or
           not isfinite(x) or x < 0 for x in (budget, minimum_rate)):
        raise ValueError("Invalid budget or threshold")
    priors = {name: _probabilities(p, len(p)) for name, p in scenarios.items()}
    if len({len(p) for p in priors.values()}) != 1:
        raise ValueError("Scenario hypothesis dimensions disagree")
    scores, excluded = {}, {}
    for key, item in candidates.items():
        cost = item["cost"]
        if isinstance(cost, bool) or not isinstance(cost, (int, float)) or not isfinite(cost) or cost <= 0:
            raise ValueError("Candidate cost must be positive and finite")
        models = item["likelihoods"]
        if set(models) != set(priors):
            raise ValueError("Every candidate needs every scenario")
        bits = {s: information_bits(priors[s], models[s]) for s in priors}
        if len({len(models[s][0]) for s in priors}) != 1:
            raise ValueError("Scenario outcome dimensions disagree")
        if item.get("eligible") is not True:
            excluded[key] = "NOT_ELIGIBLE"
            continue
        if cost > budget:
            excluded[key] = "OVER_BUDGET"
            continue
        rate = min(bits.values()) / cost
        if not isfinite(rate):
            raise ValueError("Nonfinite information rate")
        scores[key] = {"scenario_bits": bits, "worst_case_bits_per_cost": rate}
    order = sorted(scores, key=lambda k: (-scores[k]["worst_case_bits_per_cost"], k))
    selected = None
    if not order:
        status = "NO_ELIGIBLE_CANDIDATE"
    elif scores[order[0]]["worst_case_bits_per_cost"] <= minimum_rate:
        status = "INSUFFICIENT_CONDITIONAL_INFORMATION"
    elif len(order) > 1 and isclose(scores[order[0]]["worst_case_bits_per_cost"],
                                     scores[order[1]]["worst_case_bits_per_cost"],
                                     rel_tol=1e-10, abs_tol=1e-12):
        status = "UNRESOLVED_TIE"
    else:
        selected = order[0]
        status = "CONDITIONAL_RANKING_ONLY"
    return {"status": status, "candidate": selected, "scores": scores,
            "excluded": excluded, "physical_action_authorized": False}
