import unittest
import numpy as np
from scripts.bhs_v1238_material import predict,ramp_sample
class MaterialTests(unittest.TestCase):
    def test_elastic(self):
        np.testing.assert_allclose(predict(np.array([0.,.001,-.001]),np.array([200000.]),0),[0,200,-200])
    def test_perfect_plastic(self):
        np.testing.assert_allclose(predict(np.array([0.,.004,.003,-.004]),np.array([200000.,400.]),1),[0,400,200,-400])
    def test_linear_combined_reduces(self):
        e=np.array([0.,.004,-.004,.006])
        np.testing.assert_allclose(predict(e,np.array([200000.,400.,0.,1000.]),4),predict(e,np.array([200000.,400.,1000.]),3))
    def test_voce_zero_reduces(self):
        e=np.array([0.,.004,-.004,.006])
        np.testing.assert_allclose(predict(e,np.array([200000.,400.,1000.,0.,10.]),5),predict(e,np.array([200000.,400.,1000.]),3),atol=1e-4)
    def test_sample_keeps_boundary(self):
        r=np.r_[np.zeros(100),np.ones(100)]
        self.assertTrue({0,99,100,199}.issubset(set(ramp_sample(r))))
