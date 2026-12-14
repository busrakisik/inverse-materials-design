import unittest
import numpy as np
from scripts.bhs_v1237_replay import replay,thresholds
class ReplayTests(unittest.TestCase):
    def fixture(self):
        t=np.arange(23,dtype=float)
        return np.c_[t,t*.1,np.sin(t),np.cos(t),t*.01]
    def test_equal_budget(self):
        q=self.fixture()
        for b in (4,8,16):
            for p in ("periodic_middle","periodic_end","random","gauge_trigger","displacement_trigger","joint_trigger"):
                r=replay(q,b,np.ones(3),p)
                self.assertEqual(r["queries"],2+int(np.ceil(21/b)))
    def test_query_selection_ignores_targets(self):
        q=self.fixture();r=q.copy();r[:,4]=999
        for p in ("gauge_trigger","joint_trigger","displacement_trigger"):
            self.assertEqual(replay(q,4,np.ones(3),p)["selected_indices"],replay(r,4,np.ones(3),p)["selected_indices"])
    def test_training_thresholds_ignore_targets(self):
        q=self.fixture();r=q.copy();r[:,4]*=100
        np.testing.assert_equal(thresholds([q],4),thresholds([r],4))
    def test_linear_reconstruction(self):
        r=replay(self.fixture(),8,np.ones(3),"periodic_middle")
        self.assertLess(r["mae"],1e-12)
