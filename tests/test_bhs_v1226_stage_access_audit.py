import unittest
from scripts import bhs_v1226_stage_access_audit as g


class StageAccessTests(unittest.TestCase):
    def setUp(self):
        # Hypothetical contract fixtures; no historical experiment is represented.
        self.obs = dict(kind="PHYSICAL_IMAGE", identity_scope="EXACT_TRIAL",
                        trial_key="fixture-1", stage="ONSET", mode="LOCAL",
                        record_sha256="a"*64, source_locator="fixture",
                        time_resolved=True)
        self.access = dict(outcome_dependent=False, record_sha256="b"*64,
                           source_locator="fixture", candidate_pool_ref="pool",
                           decision_log_ref="log", decision_actor_ref="actor",
                           created_at="2020-01-01T00:00:00+00:00",
                           available_to_actor_at="2020-01-02T00:00:00+00:00",
                           selected_at="2020-01-03T00:00:00+00:00",
                           test_started_at="2020-01-04T00:00:00+00:00",
                           matching_revision_and_batch=True)

    def test_series_caption_is_not_trial_identity(self):
        self.obs["identity_scope"] = "SERIES"
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET")["status"], "TRIAL_IDENTITY_UNRESOLVED")

    def test_wrong_trial(self):
        self.assertEqual(g.stage_observation(self.obs, "fixture-2", "ONSET")["status"], "TRIAL_IDENTITY_UNRESOLVED")

    def test_exact_simulation_label_is_not_physical(self):
        self.obs["kind"] = "FINITE_ELEMENT"
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET")["status"], "NOT_PHYSICAL_OBSERVATION")

    def test_final_photo_not_onset(self):
        self.obs["stage"] = "ULTIMATE_DEFORMATION"
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET")["status"], "OBSERVATION_STAGE_MISMATCH")

    def test_static_image_not_time_resolved(self):
        self.obs["time_resolved"] = False
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET")["status"], "ONSET_NOT_TIME_RESOLVED")

    def test_ambiguous_mode_not_forced(self):
        self.obs["mode"] = "AMBIGUOUS"
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET")["status"], "MODE_UNRESOLVED")

    def test_complete_manifest_still_not_physical_proof(self):
        self.assertEqual(g.stage_observation(self.obs, "fixture-1", "ONSET"), dict(admitted=False, status="EXTERNAL_TRIAL_AND_MECHANISM_REVIEW_REQUIRED"))

    def test_missing_availability_timestamp(self):
        del self.access["available_to_actor_at"]
        self.assertEqual(g.decision_access(self.access)["status"], "MISSING_OR_INVALID_CHRONOLOGY")

    def test_old_record_late_access(self):
        self.access["available_to_actor_at"] = "2020-01-03T01:00:00+00:00"
        self.assertEqual(g.decision_access(self.access)["status"], "CHRONOLOGY_NOT_PREDECISION")

    def test_equal_time_in_different_zones_not_before(self):
        self.access["available_to_actor_at"] = "2020-01-03T03:00:00+03:00"
        self.assertEqual(g.decision_access(self.access)["status"], "CHRONOLOGY_NOT_PREDECISION")

    def test_test_starts_before_selection(self):
        self.access["test_started_at"] = "2020-01-02T12:00:00+00:00"
        self.assertEqual(g.decision_access(self.access)["status"], "CHRONOLOGY_NOT_PREDECISION")

    def test_outcome_dependency(self):
        self.access["outcome_dependent"] = True
        self.assertEqual(g.decision_access(self.access)["status"], "OUTCOME_DEPENDENCE_NOT_EXCLUDED")

    def test_unresolved_revision(self):
        self.access["matching_revision_and_batch"] = False
        self.assertEqual(g.decision_access(self.access)["status"], "REVISION_OR_BATCH_UNRESOLVED")

    def test_missing_decision_actor(self):
        del self.access["decision_actor_ref"]
        self.assertEqual(g.decision_access(self.access)["status"], "MISSING_DECISION_CONTEXT")

    def test_complete_manifest_still_not_access_proof(self):
        self.assertEqual(g.decision_access(self.access), dict(admitted=False, status="EXTERNAL_ACCESS_AND_TIMELINE_REVIEW_REQUIRED"))


if __name__ == "__main__":
    unittest.main()
