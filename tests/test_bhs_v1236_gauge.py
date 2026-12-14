import unittest
import numpy as np
from scripts.bhs_v1236_gauge import nearest_index,gauge_metrics,summary
class GaugeTests(unittest.TestCase):
    def test_clock_bound(self):
        self.assertIsNone(nearest_index(np.array([0.,10.]),5.,1.))
    def test_nearest(self):
        self.assertEqual(nearest_index(np.array([0.,1.,2.]),1.2,1.),1)
    def test_symmetric(self):
        a=[0,0,.001,-.001]
        self.assertEqual(gauge_metrics(a,a),(0,0))
    def test_bending_contrast(self):
        a=[0,0,.001,-.001];b=[0,0,.002,-.002]
        self.assertAlmostEqual(gauge_metrics(a,b)[0],2000)
        self.assertAlmostEqual(gauge_metrics(a,b)[1],0)
    def test_common_axial(self):
        a=[0,0,.001,-.001];b=[0,0,.002,0]
        self.assertAlmostEqual(gauge_metrics(a,b)[0],0)
        self.assertAlmostEqual(gauge_metrics(a,b)[1],1000)
    def test_no_optical(self):
        r=summary([[1,2,float("nan")]])
        self.assertEqual(r["optical_pairs"],0)
        self.assertIsNone(r["pearson_within_phase"])
