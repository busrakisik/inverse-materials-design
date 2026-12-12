"""Adversarial scientific source contracts: no observational or timing assertions pass by text alone."""
import unittest
from scripts import bhs_v1226_mechanism_preselection_fail_closed as g


class TrueMechanismEvidenceTests(unittest.TestCase):
    def test_no_image_is_not_an_independent_physical_mode(self):
        a=g.original_specimen_mechanism_gate(None)
        self.assertFalse(a["admitted"])
        self.assertEqual(a["status"],"SOURCE_REPORTED_MODE_NOT_INDEPENDENTLY_VERIFIED")

    def test_source_failure_mode_code_alone_is_not_photographic_evidence(self):
        r=g.original_specimen_mechanism_gate({
            "original_peer_reviewed_source_uri":"https://doi.org/10.1016/j.istruc.2018.09.009",
            "physically_observed_failure_mode":"GLOBAL",
        })
        self.assertFalse(r["admitted"])

    def test_fabricated_document_fields_dont_prove_original_review(self):
        certificate={
            "original_peer_reviewed_source_uri":"https://doi.org/example",
            "original_author_specimen_key":"invented",
            "unambiguous_dataset_to_paper_specimen_mapping":"invented",
            "original_photograph_or_instrumented_deformation_source_uri":"https://example.org/fig",
            "same_specimen_image_or_shape_evidence":"invented",
            "physically_observed_failure_mode":"GLOBAL",
            "independent_reviewer_evidence_uri":"https://example.org/report",
            "reviewer_reproduction_record_sha256":"1"*64,
            "original_photo_is_simulation_or_theoretical":False,
            "reviewer_saw_original_same_specimen_image":True,
            "dataset_specimen_mapping_crosschecked":True,
            "independent_mode_adjudication_completed":True,
        }
        r=g.original_specimen_mechanism_gate(certificate)
        self.assertFalse(r["admitted"])
        self.assertEqual(r["status"],"EXTERNAL_INDEPENDENT_REVIEW_REQUIRED")

    def test_mixed_and_ambiguous_modes_not_forced_pure(self):
        r=g.original_specimen_mechanism_gate({
            "original_peer_reviewed_source_uri":"https://doi.org/example",
            "original_author_specimen_key":"X",
            "unambiguous_dataset_to_paper_specimen_mapping":"X",
            "original_photograph_or_instrumented_deformation_source_uri":"https://example.org/f",
            "same_specimen_image_or_shape_evidence":"image inspected",
            "physically_observed_failure_mode":"AMBIGUOUS",
            "independent_reviewer_evidence_uri":"https://example.org/review",
            "reviewer_reproduction_record_sha256":"1"*64,
            "original_photo_is_simulation_or_theoretical":False,
            "reviewer_saw_original_same_specimen_image":True,
            "dataset_specimen_mapping_crosschecked":True,
            "independent_mode_adjudication_completed":True,
        })
        self.assertFalse(r["admitted"])

    def test_cufsm_postcompilation_load_is_not_original_action_feature(self):
        for f in g.AUTHORED_POSTCOMPUTED:
            self.assertEqual(g.source_feature_preselection_gate(f,None)["status"],
                             "NOT_PROVEN_PRESELECTION")

    def test_coupon_before_fabrication_still_not_proof_before_candidate_choice(self):
        for f in g.COUPON_DEPENDENT:
            r=g.source_feature_preselection_gate(f,None)
            self.assertFalse(r["admitted"])
            self.assertEqual(r["why"],"COUPON_TIMING_NOT_PROVEN")

    def test_source_failure_code_and_lab_force_are_prohibited_as_input(self):
        for f in g.OUTCOME_ONLY:
            r=g.source_feature_preselection_gate(f,None)
            self.assertFalse(r["admitted"])
            self.assertEqual(r["status"],"PROHIBITED_OUTCOME_LEAKAGE")

    def test_missing_original_selection_timestamps_never_substituted(self):
        r=g.source_feature_preselection_gate("BC",{"record_creation_timestamp":"2020-01-01"})
        self.assertFalse(r["admitted"])

    def test_manifest_date_values_still_require_external_independent_review(self):
        cert={
           "original_source_uri":"https://doi.org/example",
           "record_creation_timestamp":"2009-01-01T00:00:00+00:00",
           "original_candidate_selection_timestamp":"2009-03-01T00:00:00+00:00",
           "source_record_hash":"a"*64,
           "source_specimen_or_material_batch_match":"X",
           "independent_source_timeline_review_uri":"https://example.org/review",
           "chronology_confirmed_by_independent_source":True
        }
        self.assertEqual(g.source_feature_preselection_gate("BC",cert)["status"],
                         "EXTERNAL_TIMELINE_REVIEW_REQUIRED")
        cert["record_creation_timestamp"]="2009-03-02T00:00:00+00:00"
        self.assertEqual(g.source_feature_preselection_gate("BC",cert)["status"],
                         "SOURCE_RECORD_POSTSELECTION")

    def test_unzoned_dates_and_invalid_source_timestamps_are_rejected(self):
        cert={
           "original_source_uri":"https://doi.org/example",
           "record_creation_timestamp":"2009-01-01",
           "original_candidate_selection_timestamp":"2009-03-01",
           "source_record_hash":"a"*64,
           "source_specimen_or_material_batch_match":"X",
           "independent_source_timeline_review_uri":"https://example.org/review",
           "chronology_confirmed_by_independent_source":True,
        }
        self.assertEqual(g.source_feature_preselection_gate("BC",cert)["why"],
                         "SOURCE_TIMESTAMPS_LACK_EXPLICIT_TIME_ZONE")
        cert["record_creation_timestamp"]="fabricated"
        self.assertEqual(g.source_feature_preselection_gate("BC",cert)["why"],
                         "ORIGINAL_DATES_NOT_VALID_ISO_TIMESTAMPS")

    def test_no_decision_evidence_for_original_papers_even_if_research_exists(self):
        r=g.research_readiness()
        self.assertTrue(r["underlying_real_physical_experiments_exist"])
        self.assertTrue(r["source_original_reported_failure_modes_exist"])
        self.assertFalse(r["independent_per_specimen_mechanism_validation_completed"])
        self.assertFalse(r["historical_preselection_availability_confirmed"])
        self.assertEqual(r["eligible_actual_historical_policy_experiments"],0)
        self.assertFalse(r["full_bhs_gp_rf_policy_comparison_allowed"])
        self.assertFalse(r["claim_of_physical_mechanism_discovery"])
        self.assertEqual(set(r["source_paper_gates"]),{"29","34"})

    def test_full_paper_citation_does_not_turn_absent_case_evidence_into_go(self):
        fake={"29":{
           "mechanism":{"physically_observed_failure_mode":"GLOBAL"},
           "preselection_certificates":{"E(Mpa)":{"original_source_uri":"https://doi.org/example"}}
        }}
        r=g.research_readiness(fake)
        self.assertFalse(r["source_paper_gates"]["29"]["mechanism_admitted"])
        self.assertFalse(r["source_paper_gates"]["29"]["qualified_for_physical_bhs_policy_evaluation"])

if __name__=="__main__":
    unittest.main()
