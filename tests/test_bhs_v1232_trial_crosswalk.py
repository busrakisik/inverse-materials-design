import unittest
from scripts.bhs_v1232_trial_crosswalk import crosswalk, TRIALS, MODELS, SERIES, COMPARISON


def fixture():
    files=[]
    cues=[]
    for i,t in enumerate(TRIALS):
        for side in "LR":
            for ext in ("st","dic"):
                if t=="T5S3" and side=="R" and ext=="dic":
                    continue
                files.append({"path":SERIES+f"{t}_TEST_{side}.{ext}","extension":"."+ext})
        last="L" if t=="T5S3" else "R"
        cues.append({"line":i+5,"text":f"wh = {{'{t[:2]}SS_SIM_S', '{t}_TEST_L', '{t}_TEST_{last}'}}; name = 'Specimen {t}';"})
    for m in MODELS:
        for ext in ("st","dic"):
            files.append({"path":SERIES+f"{m}_SIM_S.{ext}","extension":"."+ext})
    return {"files":files,"author_routing_cues":[{"path":COMPARISON,"cues":cues}]}


class CrosswalkTests(unittest.TestCase):
    def test_missing_channel_and_duplicate(self):
        r=crosswalk(fixture())
        self.assertEqual((r["trial_count"],r["simulation_count"]),(7,3))
        self.assertEqual((r["physical_st_file_count"],r["physical_dic_file_count"]),(14,13))
        self.assertEqual(r["missing_optical_sides"],["T5S3:R"])
        self.assertEqual(r["duplicate_reference_trials"],["T5S3"])
        self.assertFalse(r["physical_mechanism_admitted"])
        self.assertTrue(all(not t["independent_bilateral_measurement_verified"] for t in r["trials"]))

    def test_unknown_path_rejected(self):
        f=fixture()
        f["files"].append({"path":SERIES+"unresolved.dic","extension":".dic"})
        with self.assertRaises(ValueError):
            crosswalk(f)

    def test_wrong_model_rejected(self):
        f=fixture()
        f["author_routing_cues"][0]["cues"][0]["text"]=f["author_routing_cues"][0]["cues"][0]["text"].replace("T3SS","T4SS")
        with self.assertRaises(ValueError):
            crosswalk(f)

    def test_absent_route_rejected(self):
        f=fixture()
        f["author_routing_cues"][0]["cues"].pop()
        with self.assertRaises(ValueError):
            crosswalk(f)

    def test_missing_comparison_file_rejected(self):
        f=fixture()
        f["files"]=[x for x in f["files"] if not x["path"].endswith("T3S1_TEST_L.dic")]
        with self.assertRaises(ValueError):
            crosswalk(f)

    def test_duplicate_file_rejected(self):
        f=fixture()
        f["files"].append(f["files"][0])
        with self.assertRaises(ValueError):
            crosswalk(f)
