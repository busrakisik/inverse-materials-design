import unittest
import numpy as np
from scripts.bhs_v1235_spatial import curvature,paired_indices,summarize
class SpatialTests(unittest.TestCase):
    def test_quadratic(self):
        x=np.linspace(0,200,201)
        self.assertAlmostEqual(curvature(x,3+.02*x+.0001*x*x,150,start=0),.0002)
    def test_linear(self):
        x=np.linspace(0,200,201)
        self.assertAlmostEqual(curvature(x,2+.1*x,100,start=0),0)
    def test_no_extrapolation(self):
        x=np.linspace(0,90,91)
        self.assertIsNone(curvature(x,x,100,start=0))
    def test_reversed_axis(self):
        x=np.array([0,1,3,2,4,5,6,7,8,9,10],float)
        self.assertIsNone(curvature(x,x,10,start=0))
    def test_common_window_different_start(self):
        a=np.linspace(52,300,249); b=np.linspace(69,300,232)
        self.assertAlmostEqual(curvature(a,.0001*a*a,150),curvature(b,.0001*b*b,150))
    def test_pair_unique(self):
        a=np.array([[0,0,0],[.5,0,0],[10,0,0]])
        b=np.array([[.1,0,0],[10,0,0]])
        self.assertEqual(paired_indices(a,b),[(0,0),(2,1)])
    def test_floor(self):
        self.assertEqual(summarize([2,4])["symmetric_mae_floor_per_m"],1.5)
    def test_missing(self):
        self.assertIsNone(summarize([])["symmetric_mae_floor_per_m"])
