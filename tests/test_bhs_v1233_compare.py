import unittest
import numpy as np
from scripts.bhs_v1233_compare import branch,compare

class BranchTests(unittest.TestCase):
    def test_exact_same_curve(self):
        x=np.array([0,1,2,3,2,1,0,-1,-2,-3,-2,-1,0],float)
        s=np.c_[np.arange(len(x)),x*1000,x*1e6,x]
        r=compare(s,s,7,7)
        self.assertGreater(r["matched_branches"],0)
        self.assertTrue(all(a["moment_mae_kNm"]==0 for a in r["branch_metrics"]))
    def test_nonmonotone_branch_rejected(self):
        x=np.array([0,3,1,5],float)
        s=np.c_[np.arange(len(x)),x,x,x]
        self.assertIsNone(branch(s,0,3))
    def test_shifted_history_stops(self):
        x=np.array([0,1,2,3,2,1,0,-1,-2,-3,-2,-1,0],float)
        s=np.c_[np.arange(len(x)),x*1000,x*1e6,x]
        q=s.copy();q[:,3]+=20
        self.assertEqual(compare(s,q,7,7)["matched_branches"],0)
