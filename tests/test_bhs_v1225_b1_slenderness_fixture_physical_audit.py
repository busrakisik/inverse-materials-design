"""Predeclared post-result physical source covariate strata (fabricated fixtures only)."""
import unittest

from scripts import bhs_v1225_b1_slenderness_fixture_physical_audit as study


def invented():
    # Original raw label, global Pcr, sectional s, sectional b,
    # effective slenderness, original fixture BC, section category.
    return {
        "1_1":("F","50","100","100","45","P-P","Open"),
        "1_2":("F","100","50","50","110","F-F","Closed"),
        "2_1":("F","100","100","100","75","P-P","Closed"),
        "3_1":("L","100","20","20","20","P-P","Open"),
        "4_1":("L+F","100","20","20","150","P-P","Half-Closed"),
    }


class SourceCovariatePhysicsTests(unittest.TestCase):
    def test_slenderness_bands_predeclared_without_fitting(self):
        for original,expected in (
            ("49.999","LOW_LT_50"),("50","MID_50_TO_LT_100"),
            ("99.999","MID_50_TO_LT_100"),("100","HIGH_GE_100"),
            ("250","HIGH_GE_100"),
            ("-1","INVALID_OR_MISSING"),("0","INVALID_OR_MISSING"),
            ("nan","INVALID_OR_MISSING"),("inf","INVALID_OR_MISSING"),
            ("","INVALID_OR_MISSING"),("bad","INVALID_OR_MISSING")):
            with self.subTest(raw=original):
                self.assertEqual(study.slenderness_band(original),expected)

    def test_source_code_normalization_is_explicitly_whitespace_only(self):
        self.assertEqual(study.raw_source_code(" Fixed ","MISSING_BC"),"Fixed")
        self.assertEqual(study.raw_source_code("","MISSING_BC"),"MISSING_BC")
        self.assertEqual(study.raw_source_code("  ","MISSING_SECTION_CATEGORY"),
                         "MISSING_SECTION_CATEGORY")
        with self.assertRaises(study.PhysicalStrataContractError):
            study.raw_source_code("ABC\nDEF","MISSING_BC")

    def test_all_fake_original_global_cases_in_three_strata(self):
        r=study.stratify_original_global_cases(invented(),expected_count=3)
        self.assertEqual(r["pure_original_global_cases_accounted_for"],3)
        self.assertEqual(r["n_source_studies_from_original_Test_ID"],4)
        self.assertEqual(r["source_mode_scope"],
                         {"GLOBAL":3,"SECTIONAL":1,"MIXED_OR_UNRESOLVED":1})
        for values in r["source_covariate_strata"].values():
            self.assertEqual(sum(x["original_global_specimens"] for x in values.values()),3)
        sl=r["source_covariate_strata"]["slenderness_KL_over_rb"]
        self.assertEqual(sl["LOW_LT_50"]["frozen_elastic_mechanics_methods"]["single_section"]["correct"],1)
        self.assertEqual(sl["HIGH_GE_100"]["frozen_elastic_mechanics_methods"]["single_section"]["wrong"],1)
        self.assertEqual(sl["MID_50_TO_LT_100"]["frozen_elastic_mechanics_methods"]["single_section"]["near_equal_abstention"],1)

    def test_provenance_is_distinct_from_specimen_filenames(self):
        r=study.stratify_original_global_cases(invented(),expected_count=3)
        for value in r["source_covariate_strata"]["original_BC_code"].values():
            self.assertGreater(value["original_research_study_count"],0)
        self.assertNotIn("1_1",str(r))
        self.assertNotIn("1_2",str(r))
        self.assertNotIn("2_1",str(r))
        self.assertTrue(r["no_literature_source_test_ID_or_specimen_record_export"])

    def test_observed_mixed_modes_never_count_as_pure_global(self):
        a=invented()
        a["3_1"]=("L+F","50","100","100","20","P-P","Open")
        r=study.stratify_original_global_cases(a,expected_count=3)
        self.assertEqual(r["pure_original_global_cases_accounted_for"],3)
        self.assertEqual(r["source_mode_scope"]["MIXED_OR_UNRESOLVED"],2)

    def test_frozen_physical_global_negative_counts_not_rewritten(self):
        self.assertEqual(study.FROZEN_GLOBAL_COUNTS,
           {"single_section":{"correct":68,"wrong":80,"near_equal":2},
            "built_up_section":{"correct":71,"wrong":74,"near_equal":5}})
        self.assertFalse(study.NO_GO["source_strata_are_independent_causal_treatments"])
        self.assertFalse(study.NO_GO["new_model_fitted_or_hyperparameters_tuned"])
        self.assertFalse(study.NO_GO["claim_of_superiority"])

    def test_invalid_mechanics_inputs_are_retained_as_abstentions(self):
        a=invented()
        a["1_1"]=("F","n/a","100","100","-1","P-P","Open")
        r=study.stratify_original_global_cases(a,expected_count=3)
        t=r["source_covariate_strata"]["slenderness_KL_over_rb"]["INVALID_OR_MISSING"]
        self.assertEqual(t["frozen_elastic_mechanics_methods"]["single_section"]["invalid_input_abstention"],1)
        self.assertEqual(t["original_global_specimens"],1)

    def test_corrupted_duplicate_canonical_source_id_is_rejected(self):
        a=invented()
        a["1-1"]=a["1_1"]
        with self.assertRaises(study.PhysicalStrataContractError):
            study.stratify_original_global_cases(a,expected_count=4)

    def test_original_global_denominator_must_be_complete(self):
        with self.assertRaisesRegex(study.PhysicalStrataContractError,
                                    "ORIGINAL_SOURCE_GLOBAL_COUNT_CHANGED"):
            study.stratify_original_global_cases(invented(),expected_count=150)

    def test_boundary_code_excessive_cardinality_rejected(self):
        a={f"{i}_1":("F","50","100","100","100",f"BC-{i}","Open")
           for i in range(1,32)}
        with self.assertRaisesRegex(study.PhysicalStrataContractError,
                                    "TOO_MANY_ORIGINAL_BOUNDARY_CODES"):
            study.stratify_original_global_cases(a,expected_count=31)

    def test_literal_section_category_not_replaced_with_mechanics_target(self):
        r=study.stratify_original_global_cases(invented(),expected_count=3)
        self.assertEqual(set(r["source_covariate_strata"]["source_section_category"]),
                         {"Closed","Open"})
        self.assertFalse(r["new_physical_mode_labels_independently_verified_from_imaging"])
        self.assertFalse(r["independent_source_heldout_model_score"])

if __name__=="__main__":
    unittest.main()
