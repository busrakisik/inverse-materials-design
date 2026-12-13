import unittest
from scripts.bhs_v1234_support import match_phases,BEFORE,AFTER

def row(k,phase,x,y,err):
    return {"branch":k,"phase":phase,"test_start_mm":x,"test_end_mm":y,"model_start_mm":x,"model_end_mm":y,
            "direction":1 if y>x else -1,"test_excursion_mm":abs(y-x),"moment_mae_pct_test_peak":err,"cumulative_travel_mm":k*10}

class SupportTests(unittest.TestCase):
    def test_no_overlap(self):
        self.assertEqual(match_phases([row(1,BEFORE,-5,5,4),row(2,AFTER,-20,20,10)],2)["count"],0)
    def test_opposite_direction(self):
        self.assertEqual(match_phases([row(1,BEFORE,-5,5,4),row(2,AFTER,5,-5,10)],2)["count"],0)
    def test_no_replacement(self):
        r=match_phases([row(1,BEFORE,-5,5,4),row(2,AFTER,-5,5,10),row(3,AFTER,-5,5,12)],2)
        self.assertEqual(r["count"],1)
        self.assertEqual(r["eligible_edges"],2)
    def test_known_difference(self):
        r=match_phases([row(1,BEFORE,-5,5,4),row(2,AFTER,-5,5,10)],2)
        self.assertEqual(r["mean_delta_pp"],6)
    def test_model_endpoint_mismatch(self):
        a,b=row(1,BEFORE,-5,5,4),row(2,AFTER,-5,5,10)
        b["model_end_mm"]=10
        self.assertEqual(match_phases([a,b],2)["count"],0)
    def test_maximum_cardinality(self):
        a=[row(1,BEFORE,0,10,1),row(2,BEFORE,2,12,2),row(3,AFTER,1,11,3),row(4,AFTER,-1,9,4)]
        self.assertEqual(match_phases(a,1)["count"],2)
