"""Physical mechanics candidate-onset tests on fabricated test data only."""
import math
import unittest
from scripts import bhs_v1224_b2_elastic_onset_vs_experimental_modes as a


class MechanicsOnsetTests(unittest.TestCase):
    def test_frozen_pure_original_codes_from_real_source_census(self):
        self.assertEqual(a.EXPECTED_RAW_MODE_COUNTS,
                         {"GLOBAL":150,"SECTIONAL":448,"MIXED_OR_UNRESOLVED":596})
        self.assertEqual(a.mapped_observed_mode("F"),"GLOBAL")
        self.assertEqual(a.mapped_observed_mode("F "),"GLOBAL")
        for raw in ("L","L ","D"):
            self.assertEqual(a.mapped_observed_mode(raw),"SECTIONAL")

    def test_mixed_and_ambiguous_original_failure_modes_never_force_pure(self):
        for raw in ("L+D","L+F","D+F","Hinge","FT+D","L+FT+F","(L)+(D)+F","IF"):
            self.assertEqual(a.mapped_observed_mode(raw),"MIXED_OR_UNRESOLVED")

    def test_frozen_mechanics_two_percent_indifference(self):
        self.assertEqual(a.NEAR_TIE_RELATIVE,0.02)
        self.assertEqual(a.predicted_elastic_onset("100","101"),"ABSTAIN_NEAR_EQUAL_ONSET")
        self.assertEqual(a.predicted_elastic_onset("100","100"),"ABSTAIN_NEAR_EQUAL_ONSET")
        self.assertEqual(a.predicted_elastic_onset("100","110"),"GLOBAL")
        self.assertEqual(a.predicted_elastic_onset("110","100"),"SECTIONAL")

    def test_original_computed_load_must_be_finite_and_positive(self):
        for invalid in ("","N/A","nan","inf","-inf","-1","0"):
            with self.subTest(invalid=invalid):
                self.assertEqual(a.predicted_elastic_onset(invalid,"100"),
                                 "ABSTAIN_INVALID_OR_MISSING_LOAD")
                self.assertEqual(a.predicted_elastic_onset("100",invalid),
                                 "ABSTAIN_INVALID_OR_MISSING_LOAD")

    def test_source_input_fields_preserve_ground_truth_separation(self):
        self.assertEqual(a.REQUIRED_FIELDS,
             ("Test_ID","Failure Mode","Pcre (kN)","P(crl,crd)_s","P(crl,crd)_b"))
        self.assertNotIn("Failure Mode_S",a.REQUIRED_FIELDS)
        self.assertNotIn("Ptest(kN)",a.REQUIRED_FIELDS)
        self.assertNotIn("Pt/PDSM_s",a.REQUIRED_FIELDS)
        self.assertFalse(a.EXPLICIT_NOT_VALIDATED["source_mechanics_computations_proven_available_before_original_tests"])

    def test_both_mechanical_variants_account_for_all_selected_original_modes(self):
        fake={
            "S0":("F","50","100","40"),
            "S1":("L","100","50","20"),
            "S2":("D","70","70","68"),
            "S3":("L+F","100","1","1"),
        }
        single=a._evaluate(fake,"single_section")
        built=a._evaluate(fake,"built_up_section")
        self.assertEqual(single["pure_source_mode_cases"],3)
        self.assertEqual(single["decided"],2)
        self.assertEqual(single["correct_decided"],2)
        self.assertEqual(single["abstained"],{"ABSTAIN_NEAR_EQUAL_ONSET":1})
        self.assertEqual(built["pure_source_mode_cases"],3)
        self.assertEqual(built["decided"],2)
        self.assertEqual(built["correct_decided"],1)
        self.assertEqual(built["abstained"],{"ABSTAIN_NEAR_EQUAL_ONSET":1})

    def test_abstention_is_counted_not_deleted(self):
        fake={"a":("F","","3","1"),"b":("D","10","10","9"),
              "c":("L+F","1","3","4")}
        result=a._evaluate(fake,"single_section")
        self.assertEqual(result["pure_source_mode_cases"],2)
        self.assertEqual(result["decided"],0)
        self.assertEqual(sum(result["abstained"].values()),2)
        self.assertIsNone(result["descriptive_fraction_correct_among_decided"])

    def test_unknown_mechanics_variant_rejected(self):
        with self.assertRaisesRegex(a.ElasticModeStudyError,"UNKNOWN_SOURCE_MECHANICS_VARIANT"):
            a._evaluate({},"fabricated-third-variant")

    def test_no_tuned_source_scientific_claims(self):
        self.assertFalse(a.EXPLICIT_NOT_VALIDATED["real_bhs_gp_rf_comparison_ready"])
        self.assertFalse(a.EXPLICIT_NOT_VALIDATED["scored_bhs_policy_comparison_allowed"])
        self.assertFalse(a.EXPLICIT_NOT_VALIDATED["individual_source_rows_redistributed"])
        self.assertFalse(a.EXPLICIT_NOT_VALIDATED["independent_holdout_used"])

if __name__=="__main__":
    unittest.main()
