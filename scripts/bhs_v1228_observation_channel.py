"""Decompose conditional information into observation availability and resolved content.

A score from supplied probabilities is not a calibrated physical likelihood.
"""
from math import fsum, isclose, isfinite
from scripts.bhs_v1227_discrimination import information_bits, _probabilities


def observation_information(prior, likelihood, resolved):
    """Return the chain-rule components for a binary resolution indicator.

    Resolved categories must share one frozen meaning across all candidates.
    The unresolved channel may contain multiple categories; its contribution
    is reported separately and never counted as resolved physical content.
    """
    p = _probabilities(prior, len(prior))
    total = information_bits(p, likelihood)
    n = len(likelihood[0])
    if (not isinstance(resolved, (list, tuple)) or len(resolved) != n or
            any(type(v) is not bool for v in resolved) or
            not any(resolved) or all(resolved)):
        raise ValueError("Specify resolved and unresolved categories")
    rows = [_probabilities(row, n) for row in likelihood]
    by_resolution = [[fsum(q for q, flag in zip(row, resolved) if flag),
                      fsum(q for q, flag in zip(row, resolved) if not flag)]
                     for row in rows]
    indicator = information_bits(p, by_resolution)

    def conditional(flag, col):
        indices = [i for i, v in enumerate(resolved) if v is flag]
        mass = fsum(ph * r[col] for ph, r in zip(p, by_resolution))
        if mass == 0 or len(indices) == 1:
            return mass, 0.0
        conditional_prior = [ph * r[col] / mass for ph, r in zip(p, by_resolution)]
        conditional_rows = [
            [row[i] / r[col] for i in indices] if r[col] else
            [1.0 / len(indices)] * len(indices)
            for row, r in zip(rows, by_resolution)]
        return mass, mass * information_bits(conditional_prior, conditional_rows)

    coverage, content = conditional(True, 0)
    _, unresolved_content = conditional(False, 1)
    if not isclose(total, indicator + content + unresolved_content,
                   abs_tol=1e-10, rel_tol=1e-10):
        raise ArithmeticError("Information chain rule mismatch")
    return {"total_bits": total, "resolution_indicator_bits": indicator,
            "resolved_content_bits": content,
            "unresolved_content_bits": unresolved_content,
            "resolved_probability": coverage}


def compare_resolved_candidates(priors, candidates, outcome_labels, resolved,
                                budget, minimum_coverage, minimum_rate):
    """Exploratory robust ranking by resolved content, not total information.

    No physical admission is made. Shared hypotheses and outcome semantics
    must be established externally; this function checks dimensions and labels.
    """
    if (not isinstance(outcome_labels, (tuple, list)) or
            any(not isinstance(x, str) or not x.strip() for x in outcome_labels) or
            len(set(outcome_labels)) != len(outcome_labels)):
        raise ValueError("Unique nonempty outcome labels required")
    if not isinstance(resolved, (list, tuple)) or len(resolved) != len(outcome_labels):
        raise ValueError("Resolution mask and labels disagree")
    if any(type(v) is not bool for v in resolved) or not any(resolved) or all(resolved):
        raise ValueError("Both resolution classes required")
    if not isinstance(priors, dict) or not priors:
        raise ValueError("Scenarios required")
    if not isinstance(candidates, dict):
        raise ValueError("Candidate mapping required")
    p = {k: _probabilities(v, len(v)) for k, v in priors.items()}
    if len({len(v) for v in p.values()}) != 1:
        raise ValueError("Hypothesis dimensions differ")
    for x in (budget, minimum_coverage, minimum_rate):
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not isfinite(x) or x < 0:
            raise ValueError("Invalid threshold or budget")
    if minimum_coverage > 1:
        raise ValueError("Coverage must not exceed one")
    scores, excluded = {}, {}
    for name, candidate in candidates.items():
        if tuple(candidate["outcome_labels"]) != tuple(outcome_labels):
            raise ValueError("Outcome labels differ")
        cost = candidate["cost"]
        if isinstance(cost, bool) or not isinstance(cost, (int, float)) or not isfinite(cost) or cost <= 0:
            raise ValueError("Invalid cost")
        if set(candidate["likelihoods"]) != set(p):
            raise ValueError("Scenario mismatch")
        parts = {s: observation_information(p[s], candidate["likelihoods"][s], resolved)
                 for s in p}
        if candidate.get("eligible") is not True:
            excluded[name] = "NOT_ELIGIBLE"
        elif cost > budget:
            excluded[name] = "OVER_BUDGET"
        elif min(v["resolved_probability"] for v in parts.values()) < minimum_coverage:
            excluded[name] = "INSUFFICIENT_RESOLUTION"
        else:
            rate = min(v["resolved_content_bits"] for v in parts.values()) / cost
            if not isfinite(rate):
                raise ValueError("Nonfinite score")
            scores[name] = {"scenarios": parts, "worst_resolved_bits_per_cost": rate}
    order = sorted(scores, key=lambda k: (-scores[k]["worst_resolved_bits_per_cost"], k))
    selected = None
    if not order:
        status = "NO_ELIGIBLE_CANDIDATE"
    elif scores[order[0]]["worst_resolved_bits_per_cost"] <= minimum_rate:
        status = "INSUFFICIENT_RESOLVED_CONTENT"
    elif len(order) > 1 and isclose(scores[order[0]]["worst_resolved_bits_per_cost"],
                                  scores[order[1]]["worst_resolved_bits_per_cost"],
                                  abs_tol=1e-12, rel_tol=1e-10):
        status = "UNRESOLVED_TIE"
    else:
        selected, status = order[0], "CONDITIONAL_RANKING_ONLY"
    return {"status": status, "candidate": selected, "scores": scores,
            "excluded": excluded, "physical_action_authorized": False}
