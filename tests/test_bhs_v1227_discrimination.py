import unittest
from scripts.bhs_v1227_discrimination import information_bits, rank_candidates


class DiscriminationTests(unittest.TestCase):
    def test_perfect_binary(self):
        self.assertAlmostEqual(information_bits([.5,.5], [[1,0],[0,1]]), 1)

    def test_uninformative(self):
        self.assertAlmostEqual(information_bits([.5,.5], [[.2,.8],[.2,.8]]), 0)

    def test_missing_observation_retained(self):
        self.assertAlmostEqual(information_bits([.5,.5], [[.6,0,.4],[0,.6,.4]]), .6)

    def test_zero_prior(self):
        self.assertAlmostEqual(information_bits([1,0], [[1,0],[0,1]]), 0)

    def test_noisy_binary(self):
        self.assertAlmostEqual(information_bits([.5,.5], [[.9,.1],[.1,.9]]), .5310044064107188)

    def test_invalid_probability(self):
        for row in ([1.1,-.1], [float("nan"),0], [.4,.4], [True,0]):
            with self.subTest(row=row), self.assertRaises(ValueError):
                information_bits([.5,.5], [row,[0,1]])

    def test_inconsistent_shape(self):
        with self.assertRaises(ValueError):
            information_bits([.5,.5], [[1,0],[0,0,1]])

    def setUp(self):
        self.priors = {"nominal":[.5,.5], "shift":[.5,.5]}
        self.perfect = [[1,0],[0,1]]
        self.none = [[.5,.5],[.5,.5]]
        self.partial = [[.9,.1],[.1,.9]]

    def item(self, a, b, cost=1, eligible=True):
        return {"cost":cost,"eligible":eligible,"likelihoods":{"nominal":a,"shift":b}}

    def test_robust_not_nominal(self):
        r = rank_candidates(self.priors, {"fragile":self.item(self.perfect,self.none),
            "stable":self.item(self.partial,self.partial)}, 2, .01)
        self.assertEqual(r["candidate"], "stable")
        self.assertFalse(r["physical_action_authorized"])

    def test_cost_changes_order(self):
        r = rank_candidates(self.priors, {"costly":self.item(self.perfect,self.perfect,3),
            "cheap":self.item(self.partial,self.partial)}, 3, 0)
        self.assertEqual(r["candidate"], "cheap")

    def test_budget_and_eligibility(self):
        r = rank_candidates(self.priors, {"large":self.item(self.perfect,self.perfect,3),
            "blocked":self.item(self.perfect,self.perfect,1,False)}, 2, 0)
        self.assertEqual(r["status"], "NO_ELIGIBLE_CANDIDATE")
        self.assertEqual(r["excluded"], {"large":"OVER_BUDGET","blocked":"NOT_ELIGIBLE"})

    def test_ties_defer(self):
        a = self.item(self.perfect,self.perfect)
        r = rank_candidates(self.priors, {"a":a,"b":a}, 1, 0)
        self.assertEqual(r["status"], "UNRESOLVED_TIE")
        self.assertIsNone(r["candidate"])

    def test_zero_gain_defers(self):
        r = rank_candidates(self.priors, {"a":self.item(self.none,self.none)}, 1, 0)
        self.assertEqual(r["status"], "INSUFFICIENT_CONDITIONAL_INFORMATION")

    def test_missing_scenario_rejected(self):
        a = self.item(self.perfect,self.perfect)
        del a["likelihoods"]["shift"]
        with self.assertRaises(ValueError):
            rank_candidates(self.priors, {"a":a}, 1, 0)

    def test_invalid_cost(self):
        for cost in (0,-1,float("inf"),True):
            with self.subTest(cost=cost), self.assertRaises(ValueError):
                rank_candidates(self.priors, {"a":self.item(self.perfect,self.perfect,cost)}, 1, 0)

    def test_threshold_equality_defers(self):
        r = rank_candidates(self.priors, {"a":self.item(self.perfect,self.perfect)}, 1, 1)
        self.assertEqual(r["status"], "INSUFFICIENT_CONDITIONAL_INFORMATION")

    def test_outcome_dimension_change_rejected(self):
        with self.assertRaises(ValueError):
            rank_candidates(self.priors, {"a":self.item(self.perfect, [[1,0,0],[0,1,0]])}, 1, 0)
