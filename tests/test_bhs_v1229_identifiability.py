import unittest
from scripts.bhs_v1229_identifiability import audit_plan, compare_plans


class IdentifiabilityTests(unittest.TestCase):
    def setUp(self):
        self.experiments = {"A":["0","1"], "B":["0","1"]}
        # Hypothetical models, not specimen outcomes. Nuisance persists.
        self.models = {
            "same": {"low":{"A":[1,0],"B":[1,0]},
                     "high":{"A":[0,1],"B":[0,1]}},
            "opposite": {"low":{"A":[1,0],"B":[0,1]},
                         "high":{"A":[0,1],"B":[1,0]}}}

    def test_each_single_experiment_has_collision(self):
        for a in self.experiments:
            r = audit_plan(self.models,self.experiments,[a])
            self.assertEqual(r["minimum_pair_distance"],0)
            self.assertEqual(r["maximum_equal_prior_pair_error"],.5)

    def test_joint_plan_separates_persistent_variants(self):
        r = audit_plan(self.models,self.experiments,["A","B"])
        self.assertEqual(r["minimum_pair_distance"],1)
        self.assertEqual(r["maximum_equal_prior_pair_error"],0)
        self.assertEqual(len(r["pairs"]),4)
        self.assertFalse(r["physical_action_authorized"])

    def test_pair_order_invariance(self):
        a = audit_plan(self.models,self.experiments,["A","B"])
        b = audit_plan(self.models,self.experiments,["B","A"])
        self.assertEqual(a["minimum_pair_distance"],b["minimum_pair_distance"])

    def test_identical_models_cannot_be_separated(self):
        m = {"first":self.models["same"], "second":self.models["same"]}
        self.assertTrue(audit_plan(m,self.experiments,["A","B"])["numerical_collision_at_1e_12"])

    def test_noisy_pair(self):
        m = {"m":{"s":{"A":[.8,.2],"B":[.5,.5]}},
             "n":{"t":{"A":[.3,.7],"B":[.5,.5]}}}
        r = audit_plan(m,self.experiments,["A"])
        self.assertAlmostEqual(r["minimum_pair_distance"],.5)
        self.assertAlmostEqual(r["maximum_equal_prior_pair_error"],.25)

    def test_invalid_repeated_experiment(self):
        with self.assertRaises(ValueError):
            audit_plan(self.models,self.experiments,["A","A"])

    def test_incomplete_variant(self):
        del self.models["same"]["low"]["B"]
        with self.assertRaises(ValueError):
            audit_plan(self.models,self.experiments,["A"])

    def test_invalid_probability(self):
        self.models["same"]["low"]["A"] = [1.2,-.2]
        with self.assertRaises(ValueError):
            audit_plan(self.models,self.experiments,["A"])

    def test_budget_blocks_joint_plan(self):
        r = compare_plans(self.models,self.experiments,{"single":["A"],"joint":["A","B"]},
                          {"A":1,"B":1},1,.1)
        self.assertEqual(r["status"],"NO_SEPARATING_PLAN")
        self.assertEqual(r["excluded"]["joint"],"OVER_BUDGET")

    def test_select_joint_plan(self):
        r = compare_plans(self.models,self.experiments,{"single":["A"],"joint":["A","B"]},
                          {"A":1,"B":1},2,.1)
        self.assertEqual(r["candidate"],"joint")
        self.assertFalse(r["physical_action_authorized"])

    def test_zero_threshold_does_not_admit_collision(self):
        r = compare_plans(self.models,self.experiments,{"single":["A"]},{"A":1,"B":1},1,0)
        self.assertEqual(r["status"],"NO_SEPARATING_PLAN")

    def test_equivalent_plan_tie(self):
        r = compare_plans(self.models,self.experiments,{"one":["A","B"],"two":["B","A"]},
                          {"A":1,"B":1},2,.1)
        self.assertEqual(r["status"],"UNRESOLVED_TIE")

    def test_invalid_labels(self):
        self.experiments["A"] = ["0","0"]
        with self.assertRaises(ValueError):
            audit_plan(self.models,self.experiments,["A"])

    def test_joint_limit(self):
        ex = {str(i):["0","1"] for i in range(17)}
        row = {a:[.5,.5] for a in ex}
        with self.assertRaises(ValueError):
            audit_plan({"m":{"s":row},"n":{"s":row}},ex,list(ex))
