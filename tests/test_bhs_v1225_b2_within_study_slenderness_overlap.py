"""Source pairing logic on fabricated observations, never imported lab rows."""
import unittest
from scripts import bhs_v1225_b2_within_study_slenderness_overlap as pairing


def invented():
    return {
        "1_1":("F","50","100","100","40","Pinned","Open"),
        "1_2":("F","50","100","100","120","Pinned","Open"),
        "2-1":("F","100","50","50","30","Pinned","Closed"),
        "3_1":("F","100","50","50","125","Fixed","Open"),
        "3_2":("F","50","100","100","35","Pinned","Open"),
        "4_1":("L","100","50","50","110","Pinned","Closed"),
        "5_1":("L+F","50","100","100","40","Pinned","Open"),
    }


class SourcePairedMechanicsTests(unittest.TestCase):
    def test_same_study_comparability_not_other_publication(self):
        r=pairing.examine_original_study_overlap(invented(),global_total=5)
        self.assertEqual(r["n_original_studies_with_both_low_and_high_global"],2)
        self.assertEqual(r["n_original_studies_with_both_low_high_same_BC_and_section"],1)
        self.assertEqual(r["n_source_BC_section_cells_with_low_high"],1)
        self.assertEqual(sum(r["same_predeclared_slenderness_cohort_global_counts"].values()),5)

    def test_actual_same_study_difference_only_when_low_and_high_both_decided(self):
        r=pairing.examine_original_study_overlap(invented(),global_total=5)
        m=r["study_matched_source_contrasts"]["single_section"]
        self.assertEqual(m["n_overlap_units_with_decisions_in_both_bands"],2)
        self.assertEqual(m["low_decided_from_these_units"],2)
        self.assertEqual(m["high_decided_from_these_units"],2)
        self.assertAlmostEqual(m["macro_high_minus_low_correct_fraction"],-0.5)
        self.assertFalse(m["independent_causal_evidence"])

    def test_same_BC_and_section_is_stricter_than_original_study(self):
        r=pairing.examine_original_study_overlap(invented(),global_total=5)
        m=r["same_study_same_BC_same_section_contrasts"]["built_up_section"]
        self.assertEqual(m["n_overlap_units_with_decisions_in_both_bands"],1)
        self.assertFalse(m["at_least_two_comparable_units"])
        self.assertIsNotNone(m["macro_high_minus_low_correct_fraction"])

    def test_global_mode_missing_invalid_shape_is_fatal(self):
        d=invented();d["1_1"]=("F","50")
        with self.assertRaises(pairing.OverlapEvidenceError):
            pairing.examine_original_study_overlap(d,global_total=5)

    def test_duplicate_canonical_study_specimen_rejected(self):
        d=invented();d["1-1"]=d["1_1"]
        with self.assertRaisesRegex(pairing.OverlapEvidenceError,"ORIGINAL_CANONICAL_TEST_ID_DUPLICATE"):
            pairing.examine_original_study_overlap(d,global_total=6)

    def test_repeated_studies_without_overlap_cannot_estimate_any_delta(self):
        d={"1_1":("F","100","50","50","20","Pinned","Open"),
           "2_1":("F","50","100","100","120","Pinned","Open")}
        r=pairing.examine_original_study_overlap(d,global_total=2)
        self.assertEqual(r["n_original_studies_with_both_low_and_high_global"],0)
        m=r["study_matched_source_contrasts"]["single_section"]
        self.assertIsNone(m["macro_high_minus_low_correct_fraction"])
        self.assertEqual(m["n_overlap_units_with_decisions_in_both_bands"],0)

    def test_mixed_mode_is_still_accounted_but_not_a_pure_global(self):
        d=invented()
        d["5_1"]=("L+D+F","50","100","100","120","Pinned","Open")
        r=pairing.examine_original_study_overlap(d,global_total=5)
        self.assertEqual(r["original_pure_global_total"],5)
        self.assertFalse(r["new_study_heldout_physical_likelihood_calibrated"])

    def test_no_fake_rival_model_superiority_or_new_labels(self):
        self.assertFalse(pairing.NO_GO["claim_of_superiority"])
        self.assertFalse(pairing.NO_GO["full_bhs_gp_rf_comparison_ready"] if "full_bhs_gp_rf_comparison_ready" in pairing.NO_GO else pairing.NO_GO["real_BHS_vs_GP_RF_policy_benchmark_ready"])
        self.assertFalse(pairing.NO_GO["true_causal_slenderness_difference_identified"])

if __name__=="__main__":
    unittest.main()
