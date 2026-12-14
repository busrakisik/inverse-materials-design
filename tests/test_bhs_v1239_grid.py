import unittest
import numpy as np
from scripts.bhs_v1239_grid import exact_backstress
from scripts.bhs_v1239_nonlinear import af
class GridTests(unittest.TestCase):
    def test_linear_limit(self):
        e=np.array([0.,.01,-.01,.02])
        p=np.array([200000.,350.,2000.,0.])
        np.testing.assert_allclose(exact_backstress(e,p,1,False),af(e,p,1,False),atol=1e-4)
    def test_monotone_partition_invariance(self):
        p=np.array([200000.,350.,10000.,80.,3000.,5.,30.,10.])
        e=np.linspace(0,.05,101)
        self.assertAlmostEqual(exact_backstress(e,p,2,True)[-1],exact_backstress(np.array([0.,.05]),p,2,True)[-1],places=5)
    def test_yield_consistency(self):
        E,Y,C,g=200000.,350.,10000.,80.
        e=np.array([0.,.02])
        s=exact_backstress(e,np.array([E,Y,C,g]),1,False)[-1]
        dp=e[-1]-s/E
        self.assertAlmostEqual(s-C/g*(-np.expm1(-g*dp)),Y,places=5)
    def test_sign_symmetry(self):
        e=np.array([0.,.01,-.01,.02,-.03])
        p=np.array([200000.,350.,10000.,80.,3000.,5.])
        np.testing.assert_allclose(exact_backstress(-e,p,2,False),-exact_backstress(e,p,2,False))
