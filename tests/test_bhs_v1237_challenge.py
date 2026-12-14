import unittest
import numpy as np
from scripts.bhs_v1237_challenge import elastic_contrast,prior_index,fit_predict
class ChallengeTests(unittest.TestCase):
    def test_elastic_relation(self):
        self.assertAlmostEqual(elastic_contrast(100,10,20,200,100),.125)
    def test_future_gauge_rejected(self):
        self.assertIsNone(prior_index(np.array([1.,2.]),.9))
    def test_stale_gauge_rejected(self):
        self.assertIsNone(prior_index(np.array([1.,5.]),3.))
    def test_last_gauge(self):
        self.assertEqual(prior_index(np.array([1.,2.]),1.9),0)
    def test_prediction_does_not_use_target(self):
        rng=np.random.default_rng(42)
        train=[{"x":rng.random(13).tolist(),"y":float(rng.random())} for _ in range(80)]
        test=[{"x":rng.random(13).tolist(),"y":0.} for _ in range(3)]
        a=fit_predict(train,test)
        for r in test:r["y"]=1000.
        b=fit_predict(train,test)
        self.assertTrue(all(np.array_equal(a[k],b[k]) for k in a))
