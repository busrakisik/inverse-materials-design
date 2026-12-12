"""Manufactured source study groups; original specimen rows are not fixtures."""
import unittest
from scripts import bhs_v1225_study_grouped_mechanics_audit as audit


def invented_source_studies():
    return {
       "1_1":("F","50","100","100"),
       "1_2":("L","100","50","50"),
       "2-1":("L+F","100","20","20"),
       "2-2":("F","100","50","50"),
       "3_1":("F","100","100","100"),
       "4-1":("D","100","50","50"),
       "5_1":("F","200","50","50"),
    }


class PhysicalStudyGroupingTests(unittest.TestCase):
    def test_original_user_manual_canonical_source_group_parser(self):
        self.assertEqual(audit.original_study_from_test_id("1_1"),(1,1))
        self.assertEqual(audit.original_study_from_test_id("3-1"),(3,1))
        self.assertEqual(audit.original_study_from_test_id("50_219"),(50,219))

    def test_malformed_or_ambiguous_source_identifiers_fail_closed(self):
        for raw in ("1", "1_1_2", "01_1","1_01","0_1","1-0","1_",
                    "3-2_extra"," 1_1","1:1","a_1","1/1","1_1 ","1__1",None):
            with self.subTest(raw=raw):
                with self.assertRaises(audit.SourceGroupingContractError):
                    audit.original_study_from_test_id(raw)

    def test_fabricated_studies_are_disjoint_and_experimental_mode_counts_close(self):
        r=audit.grouped_exploratory_diagnostic(invented_source_studies(),expected_studies=5)
        self.assertEqual(r["verified_distinct_source_study_count"],5)
        self.assertEqual(r["original_source_specimen_count"],7)
        self.assertEqual(r["source_group_size_min"],1)
        self.assertEqual(r["source_group_size_max"],2)
        self.assertEqual(r["original_reported_mode_scope"],
                         {"GLOBAL":4,"MIXED_OR_UNRESOLVED":1,"SECTIONAL":2})
        self.assertEqual(sum(f["source_specimens"] for f in r["structural_source_disjoint_folds_for_future_untrained_work"]),7)
        self.assertTrue(all(f["distinct_source_articles"]==1 for f in r[
            "structural_source_disjoint_folds_for_future_untrained_work"]))
        self.assertFalse(r["full_bhs_gp_rf_benchmark_performed"])

    def test_frozen_mechanics_reused_without_reweighting_or_threshold_change(self):
        d=audit.grouped_exploratory_diagnostic(invented_source_studies(),expected_studies=5)
        a=d["historical_elastic_onset_recomputed_without_retraining"]["single_section"]
        self.assertEqual(a["decided"],5)
        self.assertEqual(a["correct"],3)
        self.assertEqual(a["wrong"],2)
        self.assertEqual(a["abstentions"],{"ABSTAIN_NEAR_EQUAL_ONSET":1})
        self.assertEqual(a["original_global_decided"],3)
        self.assertEqual(a["original_global_correct"],1)
        self.assertEqual(a["original_global_wrong"],2)
        self.assertAlmostEqual(a["global_correct_share_specimen_weighted"],1/3)
        self.assertAlmostEqual(a["global_correct_share_macro_over_source_studies_with_decided_global"],1/3)
        self.assertEqual(a["study_groups_with_at_least_one_wrong_global_mode"],2)
        self.assertEqual(a["top_three_source_studies_share_of_all_wrong_global_modes"],1.0)

    def test_group_study_count_missing_is_an_explicit_no_go(self):
        with self.assertRaisesRegex(audit.SourceGroupingContractError,
                                     "PUBLISHED_50_SOURCE_ARTICLES_NOT_REPRODUCED"):
            audit.grouped_exploratory_diagnostic(invented_source_studies(),expected_studies=50)

    def test_source_specimen_duplicate_with_two_delimiters_fails(self):
        d=invented_source_studies()
        d["1-1"]=d["1_1"]
        with self.assertRaisesRegex(audit.SourceGroupingContractError,
                                     "DUPLICATE_SOURCE_WITHIN_STUDY_SPECIMEN"):
            audit.grouped_exploratory_diagnostic(d,expected_studies=5)

    def test_empty_or_bad_shape_rejected(self):
        with self.assertRaises(audit.SourceGroupingContractError):
            audit.grouped_exploratory_diagnostic({},expected_studies=5)
        d=invented_source_studies()
        d["1_1"]=("F","50")
        with self.assertRaisesRegex(audit.SourceGroupingContractError,
                                     "UNVERIFIED_MECHANICS_OR_MODE_SCHEMA"):
            audit.grouped_exploratory_diagnostic(d,expected_studies=5)

    def test_study_level_macro_and_specimen_weighting_are_not_conflated(self):
        d={
            "1_1":("F","50","100","100"),
            "1_2":("F","50","100","100"),
            "1_3":("F","50","100","100"),
            "2_1":("F","100","50","50"),
            "3_1":("L","100","50","50"),
            "4_1":("L+F","100","50","50"),
            "5_1":("D","100","50","50"),
        }
        r=audit.grouped_exploratory_diagnostic(d,expected_studies=5)
        s=r["historical_elastic_onset_recomputed_without_retraining"]["single_section"]
        self.assertAlmostEqual(s["global_correct_share_specimen_weighted"],3/4)
        self.assertAlmostEqual(s["global_correct_share_macro_over_source_studies_with_decided_global"],1/2)
        self.assertEqual(s["study_groups_with_decided_global_mode"],2)

    def test_future_structural_folds_do_not_use_outcomes_for_assignment(self):
        d=invented_source_studies()
        a=audit.grouped_exploratory_diagnostic(d,expected_studies=5)
        e={k:(("D","77","22","22") if k=="2-1" else v) for k,v in d.items()}
        b=audit.grouped_exploratory_diagnostic(e,expected_studies=5)
        self.assertEqual([f["source_specimens"] for f in
                          a["structural_source_disjoint_folds_for_future_untrained_work"]],
                         [f["source_specimens"] for f in
                          b["structural_source_disjoint_folds_for_future_untrained_work"]])
        self.assertEqual(a["original_source_specimen_count"],b["original_source_specimen_count"])

    def test_no_specimen_row_or_original_source_id_republished_in_aggregate(self):
        r=audit.grouped_exploratory_diagnostic(invented_source_studies(),expected_studies=5)
        self.assertNotIn("1_1",str(r))
        self.assertNotIn("2-2",str(r))
        self.assertFalse(r["source_ids_and_specimen_level_data_redistributed"])
        self.assertFalse(r["independent_holdout_used"] if "independent_holdout_used" in r else False)
        self.assertFalse(r["group_heldout_model_actually_trained"])

    def test_original_negative_outcome_constraints_unchanged(self):
        self.assertEqual(audit.FROZEN_HISTORICAL_COUNTS["single_section"],
            {"decided":596,"correct":516,"wrong":80,"near_ties":2,
             "original_global_correct":68,"original_global_wrong":80})
        self.assertEqual(audit.FROZEN_HISTORICAL_COUNTS["built_up_section"],
            {"decided":593,"correct":519,"wrong":74,"near_ties":5,
             "original_global_correct":71,"original_global_wrong":74})
        self.assertFalse(audit.NO_GO["blind_external_physical_holdout_evaluated"])
        self.assertFalse(audit.NO_GO["claim_of_superiority"])

if __name__=="__main__":
    unittest.main()
