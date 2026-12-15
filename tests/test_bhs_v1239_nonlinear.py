import unittest
import numpy as np
from scripts.bhs_v1239_nonlinear import af,metrics
from scripts.bhs_v1238_material import predict
class NonlinearTests(unittest.TestCase):
    def test_elastic_limit(self):
        e=np.array([0.,.0001,-.0001])
        np.testing.assert_allclose(af(e,np.array([200000.,400.,1000.,20.]),1,False),200000*e)
    def test_linear_limit(self):
        e=np.array([0.,.005,-.005,.02,-.03,0.])
        np.testing.assert_allclose(af(e,np.array([200000.,400.,2000.,0.]),1,False),predict(e,np.array([200000.,400.,2000.]),3),atol=1e-4)
    def test_zero_second_backstress(self):
        e=np.linspace(0,.05,100)
        np.testing.assert_allclose(af(e,np.array([200000.,400.,2000.,20.,0.,100.]),2,False),af(e,np.array([200000.,400.,2000.,20.]),1,False),atol=1e-5)
    def test_sign_symmetry(self):
        e=np.array([0.,.005,-.02,.04,-.01])
        p=np.array([200000.,400.,20000.,100.,1000.,5.,30.,10.])
        np.testing.assert_allclose(af(-e,p,2,True),-af(e,p,2,True),atol=1e-5)
    def test_yield_residual_one_increment(self):
        E,Y,C,g=200000.,400.,20000.,100.
        e=np.array([0.,.02])
        s=af(e,np.array([E,Y,C,g]),1,False)[-1]
        dp=e[-1]-s/E
        self.assertAlmostEqual(s-C*dp/(1+g*dp),Y,places=5)
    def test_zero_voce_limit(self):
        e=np.array([0.,.005,-.02,.04])
        p=np.array([200000.,400.,20000.,100.,1000.,5.])
        np.testing.assert_allclose(af(e,np.r_[p,0.,10.],2,True),af(e,p,2,False))
