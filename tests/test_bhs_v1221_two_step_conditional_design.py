"""Adversarial, manufactured V12.21 two-step conditional-design checks."""
import ast
import math
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np

from scripts import bhs_v1218_dual_predictive_hypotheses as earlier
from scripts import bhs_v1221_two_step_conditional_design as planner


def invented_pool():
    return {
        "first": {"n": 12, "theta_deg": 90, "r_mm": 2.5, "t_mm": 1.0},
        "twist": {"n": 12, "theta_deg": 120, "r_mm": 2.5, "t_mm": 1.3},
        "reverse": {"n": 8, "theta_deg": 60, "r_mm": 2.2, "t_mm": 0.7},
        "other": {"n": 10, "theta_deg": 100, "r_mm": 2.8, "t_mm": 0.9},
    }


class ConditionalTwoStepTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pool = invented_pool()
        cls.first = planner.plan_two_step(cls.pool, ())

    def test_frozen_two_step_horizon_and_finite_scores(self):
        r=self.first
        self.assertTrue(r["observation_contingent_two_step_software_implemented"])
        self.assertEqual(r["numerical_quadrature_first_step_outcomes"],6)
        self.assertEqual(r["numerical_quadrature_second_step_information"],16)
        self.assertEqual(r["selection_objective"],
                         "TWO_STEP_EXPECTED_MODEL_ID_INFORMATION_NOT_MATERIAL_OPTIMIZATION")
        self.assertIn(r["first_selected_candidate_id"],self.pool)
        self.assertIn(r["greedy_first_candidate_id"],self.pool)
        for e in r["candidate_scores"].values():
            self.assertTrue(math.isfinite(e["two_step_information_nats"]))
            self.assertGreaterEqual(e["two_step_information_nats"],0)

    def test_first_run_near_tie_does_not_force_a_spurious_policy_change(self):
        result=self.first
        a=result["candidate_scores"]["twist"]["two_step_information_nats"]
        b=result["candidate_scores"]["other"]["two_step_information_nats"]
        self.assertGreater(abs(a-b),0)
        self.assertLess(abs(a-b),planner.FIRST_ACTION_ABSOLUTE_TIE_NATS)
        # Raw maximum and selected action are now explicitly a numeric near tie.
        # With this invented naming, 'other' precedes 'twist' lexicographically.
        self.assertEqual(result["first_selected_candidate_id"],"other")
        self.assertEqual(result["greedy_first_candidate_id"],"twist")
        self.assertTrue(result["post_first_result_numerical_stability_amendment"])
        original_fixture_names={
            "fabricated-a":dict(self.pool["first"]),
            "fabricated-b":dict(self.pool["twist"]),
            "fabricated-c":dict(self.pool["reverse"]),
            "fabricated-d":dict(self.pool["other"]),
        }
        repaired=planner.plan_two_step(original_fixture_names,())
        self.assertEqual(repaired["first_selected_candidate_id"],"fabricated-b")
        self.assertEqual(repaired["greedy_first_candidate_id"],"fabricated-b")

    def test_stable_tie_rule_selects_lexical_near_max(self):
        tol=planner.FIRST_ACTION_ABSOLUTE_TIE_NATS
        self.assertEqual(planner._first_action_numerically_stable({
            "z":1.0,"a":1.0-0.25*tol}),"a")
        self.assertEqual(planner._first_action_numerically_stable({
            "z":1.0,"a":1.0-2.0*tol}),"z")

    def test_stable_tie_rejects_nonfinite_scores(self):
        for d in ({},{"a":float("nan")},{"z":float("inf")}):
            with self.subTest(scores=d):
                with self.assertRaises(planner.PlanningContractError):
                    planner._first_action_numerically_stable(d)

    def test_two_step_is_immediate_plus_conditional_expectation(self):
        for cid,e in self.first["candidate_scores"].items():
            with self.subTest(candidate=cid):
                self.assertAlmostEqual(
                    e["two_step_information_nats"],
                    e["immediate_information_nats"]+
                    e["expected_conditional_second_information_nats"],
                    places=11)

    def test_adaptive_expected_value_bounds_fixed_order(self):
        for cid,e in self.first["candidate_scores"].items():
            with self.subTest(candidate=cid):
                self.assertGreaterEqual(
                    e["two_step_information_nats"]+1e-8,
                    e["best_fixed_second_two_step_information_nats"])
                self.assertGreaterEqual(
                    e["conditional_vs_fixed_information_nats_under_assumed_models"],0.0)

    def test_exact_12_hypothetical_first_measurement_nodes(self):
        for cid,e in self.first["candidate_scores"].items():
            with self.subTest(candidate=cid):
                self.assertEqual(e["hypothetical_branch_count"],12)
                self.assertEqual(len(e["hypothetical_branches"]),12)
                self.assertAlmostEqual(e["integration_weight_sum"],1.0,places=12)
                self.assertEqual(
                    set(x["integration_component_not_known_true_model"] for x in
                        e["hypothetical_branches"]),set(earlier.HYPOTHESES))
                self.assertEqual([x["branch_index"] for x in e["hypothetical_branches"]],
                                 list(range(12)))

    def test_branch_second_selection_never_repeats_revealed(self):
        for cid,e in self.first["candidate_scores"].items():
            for branch in e["hypothetical_branches"]:
                self.assertIn(branch["second_candidate_if_observed"],self.pool)
                self.assertNotEqual(cid,branch["second_candidate_if_observed"])
                self.assertAlmostEqual(sum(
                    branch["posterior_model_weights_if_observed"].values()),1.0,places=12)
                self.assertGreater(branch["integration_weight"],0)

    def test_branch_model_updates_condition_on_hypothetical_y(self):
        normalized,history,models,weights=earlier.fit_from_visible_history(self.pool,())
        base=normalized["twist"]
        branches=planner._future_branches(base,models,weights)
        self.assertEqual(len(branches),12)
        left=planner._hypothetical_update(models,base,branches[0].synthetic_y_j)
        right=planner._hypothetical_update(models,base,branches[-1].synthetic_y_j)
        left_models,left_weights=left
        right_models,right_weights=right
        self.assertNotAlmostEqual(float(left_models[0].mean[0]),
                                  float(right_models[0].mean[0]),places=5)
        self.assertNotEqual([float(m.mean[0]) for m in left_models],
                            [float(m.mean[0]) for m in right_models])
        self.assertAlmostEqual(sum(left_weights.values()),1.0)
        self.assertAlmostEqual(sum(right_weights.values()),1.0)

    def test_parent_model_posteriors_unchanged_by_all_hypothetical_branches(self):
        normalized,history,models,weights=earlier.fit_from_visible_history(self.pool,())
        before=[(m.mean.copy(),m.cov.copy(),m.log_evidence) for m in models]
        with patch.object(earlier,"fit_from_visible_history",
                          return_value=(normalized,history,models,weights)):
            planner.plan_two_step(self.pool,())
        for m,(mu,cov,log_evidence) in zip(models,before):
            np.testing.assert_array_equal(m.mean,mu)
            np.testing.assert_array_equal(m.cov,cov)
            self.assertEqual(m.log_evidence,log_evidence)
        self.assertEqual(weights,{"H_ADD":0.5,"H_TWIST_THICKNESS":0.5})

    def test_artificial_revealed_result_changes_real_history_posterior(self):
        first=self.first["first_selected_candidate_id"]
        future=planner.plan_two_step(self.pool,((first,12.0),))
        self.assertEqual(future["previously_revealed_count"],1)
        self.assertNotIn(first,future["candidate_scores"])
        self.assertNotEqual(first,future["first_selected_candidate_id"])
        self.assertEqual(len(future["candidate_scores"]),3)

    def test_policy_is_deterministic_and_order_independent(self):
        reversed_pool=dict(reversed(list(self.pool.items())))
        other=planner.plan_two_step(reversed_pool,())
        self.assertEqual(other,self.first)

    def test_source_1step_policy_unchanged_by_new_planner(self):
        original=earlier.choose_next(self.pool,())
        self.assertEqual(
            original["selected_candidate_id"],
            self.first["greedy_first_candidate_id"])
        self.assertFalse(original["scored_validation_allowed"])

    def test_early_termination_under_two_candidates_only(self):
        reduced=dict(list(self.pool.items())[:2])
        result=planner.plan_two_step(reduced,())
        self.assertEqual(len(result["candidate_scores"]),2)
        for cid,entry in result["candidate_scores"].items():
            self.assertEqual(
                set(b["second_candidate_if_observed"] for b in
                    entry["hypothetical_branches"]),set(reduced)-{cid})

    def test_not_enough_actions_rejected(self):
        first=dict(list(self.pool.items())[:1])
        with self.assertRaisesRegex(planner.PlanningContractError,
                                    "NEED_AT_LEAST_TWO_UNREVEALED_CANDIDATES"):
            planner.plan_two_step(first,())
        with self.assertRaisesRegex(planner.PlanningContractError,
                                    "NEED_AT_LEAST_TWO_UNREVEALED_CANDIDATES"):
            planner.plan_two_step(dict(list(self.pool.items())[:2]),(("first",12.0),))

    def test_resource_bound_rejects_more_than_6_candidates(self):
        long_pool={f"candidate-{k}":dict(self.pool["first"]) for k in range(7)}
        with self.assertRaisesRegex(planner.PlanningContractError,
                                    "CANDIDATE_POOL_EXCEEDS_FROZEN_SCOPE"):
            planner.plan_two_step(long_pool,())

    def test_unrevealed_or_unknown_response_rejected(self):
        with self.assertRaises(earlier.HypothesisContractError):
            planner.plan_two_step(self.pool,(("never-selected",12.0),))
        with self.assertRaises(earlier.HypothesisContractError):
            planner.plan_two_step(self.pool,(("first",12.0),("first",12.0)))

    def test_malformed_descriptor_and_future_target_rejected(self):
        altered={k:dict(v) for k,v in self.pool.items()}
        altered["twist"]["toughness_j"]=100.0
        with self.assertRaisesRegex(earlier.HypothesisContractError,
                                    "EXACT_PUBLIC_DESIGN_FIELDS_REQUIRED"):
            planner.plan_two_step(altered,())

    def test_no_real_labels_or_source_network_loader(self):
        source=Path(planner.__file__).read_text(encoding="utf-8")
        ast.parse(source)
        self.assertNotIn("read_csv(",source)
        self.assertNotIn("requests.get(",source)
        self.assertNotIn("urlopen(",source)
        self.assertNotIn("fetch_source(",source)
        self.assertNotIn("np.load(",source)
        self.assertNotIn("get_real_label(",source)
        self.assertTrue(self.first["hypothetical_future_outcomes_not_independently_measured"])
        self.assertFalse(self.first["true_source_response_rows_read"])

    def test_no_synthetic_software_claim_of_mechanism_or_real_improvement(self):
        r=self.first
        for key in ("scored_validation_allowed","independent_holdout_used",
                    "physical_mechanisms_identified","full_bhs_fair_comparison_ready",
                    "prospective_lab_results","claim_of_superiority",
                    "laboratory_action_allowed","real_cost_model_calibrated",
                    "experimental_performance_score_computed"):
            self.assertIs(r[key],False)


if __name__=="__main__":
    unittest.main()
