import random
import unittest
from scripts.bhs_v1228_observation_channel import observation_information as info
from scripts.bhs_v1228_observation_channel import compare_resolved_candidates as rank


class ObservationChannelTests(unittest.TestCase):
    def test_perfect_missingness_is_not_resolved_content(self):
        r = info([.5,.5], [[1,0,0],[0,0,1]], [True,True,False])
        self.assertAlmostEqual(r["total_bits"], 1)
        self.assertAlmostEqual(r["resolution_indicator_bits"], 1)
        self.assertAlmostEqual(r["resolved_content_bits"], 0)

    def test_independent_erasure(self):
        r = info([.5,.5], [[.6,0,.4],[0,.6,.4]], [True,True,False])
        self.assertAlmostEqual(r["resolved_content_bits"], .6)
        self.assertAlmostEqual(r["resolution_indicator_bits"], 0)

    def test_all_unresolved(self):
        r = info([.5,.5], [[0,0,1],[0,0,1]], [True,True,False])
        self.assertEqual(r["resolved_probability"], 0)
        self.assertEqual(r["resolved_content_bits"], 0)

    def test_all_resolved(self):
        r = info([.5,.5], [[1,0,0],[0,1,0]], [True,True,False])
        self.assertAlmostEqual(r["resolved_content_bits"], 1)

    def test_unresolved_subcategories(self):
        r = info([.5,.5], [[0,0,1,0],[0,0,0,1]], [True,True,False,False])
        self.assertAlmostEqual(r["unresolved_content_bits"], 1)
        self.assertEqual(r["resolved_content_bits"], 0)

    def test_one_resolved_category(self):
        r = info([.5,.5], [[1,0],[0,1]], [True,False])
        self.assertEqual(r["resolved_content_bits"], 0)

    def test_zero_prior(self):
        r = info([1,0], [[.5,.5,0],[0,0,1]], [True,True,False])
        self.assertAlmostEqual(r["total_bits"], 0)

    def test_invalid_masks(self):
        for mask in ([True,True,True],[False,False,False],[1,1,0],[True,False]):
            with self.subTest(mask=mask), self.assertRaises(ValueError):
                info([.5,.5], [[1,0,0],[0,0,1]], mask)

    def test_chain_identity_many_analytic_fixtures(self):
        rng = random.Random(1228)
        for _ in range(1000):
            p = [rng.random() for _ in range(4)]
            p = [v/sum(p) for v in p]
            rows = []
            for _ in p:
                row = [rng.random() for _ in range(5)]
                rows.append([v/sum(row) for v in row])
            r = info(p, rows, [True,False,True,False,True])
            self.assertAlmostEqual(r["total_bits"], r["resolution_indicator_bits"] +
                                   r["resolved_content_bits"] + r["unresolved_content_bits"], 10)

    def setUp(self):
        self.labels = ["L","G","unresolved"]
        self.priors = {"nominal":[.5,.5]}
        self.mask = [True,True,False]

    def candidate(self, rows, cost=1, eligible=True):
        return {"outcome_labels":self.labels[:], "cost":cost, "eligible":eligible,
                "likelihoods":{"nominal":rows}}

    def test_ranking_reversal(self):
        a = self.candidate([[1,0,0],[0,0,1]])
        b = self.candidate([[.9,.1,0],[.1,.9,0]])
        r = rank(self.priors, {"A":a,"B":b}, self.labels, self.mask, 1, 0, 0)
        self.assertEqual(r["candidate"], "B")
        self.assertFalse(r["physical_action_authorized"])

    def test_coverage_filter(self):
        a = self.candidate([[.6,0,.4],[0,.6,.4]])
        r = rank(self.priors, {"A":a}, self.labels, self.mask, 1, .7, 0)
        self.assertEqual(r["excluded"]["A"], "INSUFFICIENT_RESOLUTION")

    def test_permuted_labels_rejected(self):
        a = self.candidate([[1,0,0],[0,1,0]])
        a["outcome_labels"] = ["G","L","unresolved"]
        with self.assertRaises(ValueError):
            rank(self.priors, {"A":a}, self.labels, self.mask, 1, 0, 0)

    def test_no_content_defers(self):
        a = self.candidate([[1,0,0],[0,0,1]])
        r = rank(self.priors, {"A":a}, self.labels, self.mask, 1, 0, 0)
        self.assertEqual(r["status"], "INSUFFICIENT_RESOLVED_CONTENT")

    def test_ties_defer(self):
        a = self.candidate([[1,0,0],[0,1,0]])
        r = rank(self.priors, {"A":a,"B":a}, self.labels, self.mask, 1, 0, 0)
        self.assertEqual(r["status"], "UNRESOLVED_TIE")

    def test_worst_scenario_coverage(self):
        a = self.candidate([[1,0,0],[0,1,0]])
        a["likelihoods"]["shift"] = [[0,0,1],[0,0,1]]
        r = rank({"nominal":[.5,.5],"shift":[.5,.5]}, {"A":a},
                 self.labels,self.mask,1,.1,0)
        self.assertEqual(r["excluded"]["A"], "INSUFFICIENT_RESOLUTION")
