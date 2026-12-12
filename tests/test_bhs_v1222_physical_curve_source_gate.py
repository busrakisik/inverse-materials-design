"""V12.22 physically motivated, *not causally identified* signature contracts."""
from pathlib import Path
import ast
import csv
import math
import tempfile
import unittest
from unittest.mock import patch

from scripts import bhs_v1222_physical_curve_source_gate as a


def local_curve():
    return tuple([10.0*i/20 for i in range(20)]+[100.0]+[20.0]*79)


def sustained_curve():
    return tuple([0.0]+[70.0]*99)


def both_curve():
    return tuple([100.0*i/20 for i in range(20)]+[100.0]+
                 [30.0]*15+[53.0]*64)


def neither_curve():
    return tuple([2.0]*99+[100.0])


def synthetic_row_inputs():
    common={key:0.1 for key in a.SOURCE_FIELDS_GEOMETRY}
    common.update({"height":20.0,"mass":2.0,"thickness":0.5,
                   "perimeter_ratio":1.0})
    return [
        ("c", "PLA",local_curve(),10.0,common),
        ("a", "TPU",sustained_curve(),15.0,common),
        ("b", "PLA",tuple([0.0]*100),10.0,common),
    ]


def build_three_fake_csv_files(root,records=None):
    records=records or synthetic_row_inputs()
    paths=[Path(root)/name for name in
           ("parameters.csv","displacements.csv","forces.csv")]
    with paths[0].open("w",newline="") as f:
        w=csv.writer(f);w.writerow(a.EXPECTED_PARAMS)
        for ident,mat,values,disp,design in records:
            w.writerow([ident]+[design[k] for k in a.SOURCE_FIELDS_GEOMETRY]+[mat])
    with paths[1].open("w",newline="") as f:
        w=csv.writer(f);w.writerow(a.EXPECTED_DISPLACEMENT)
        for ident,mat,values,disp,design in records:
            w.writerow([ident,disp])
    with paths[2].open("w",newline="") as f:
        w=csv.writer(f);w.writerow(a.EXPECTED_FORCES)
        for ident,mat,values,disp,design in records:
            w.writerow([ident]+list(values))
    return paths


class PhysicalSignalContracts(unittest.TestCase):
    def test_source_metadata_is_specific_frozen_external_author(self):
        self.assertEqual(a.SOURCE_REPORTED_COUNT,12705)
        self.assertEqual(a.SOURCE_COMMIT,
              "d7096226e06b64233f5586bfff5d40627c296a81")
        self.assertEqual(len(a.EXPECTED_FORCES),101)
        self.assertEqual(len(a.EXPECTED_PARAMS),13)
        self.assertEqual(a.EXPECTED_PARAMS[-1],"material")
        self.assertEqual(a.EXPECTED_DISPLACEMENT,
                         ("ID_Number","Displacement"))

    def test_localized_drop_signature_not_a_causal_label(self):
        r=a.classify_processed_curve(local_curve(),10.0)
        self.assertEqual(r["category"],"LOCAL_ONLY")
        self.assertTrue(r["local_loss_signature"])
        self.assertFalse(r["sustained_signature"])

    def test_sustained_load_signature_only(self):
        r=a.classify_processed_curve(sustained_curve(),10.0)
        self.assertEqual(r["category"],"SUSTAINED_ONLY")
        self.assertTrue(r["sustained_signature"])
        self.assertFalse(r["local_loss_signature"])

    def test_both_signatures_are_preserved_without_label_forcing(self):
        r=a.classify_processed_curve(both_curve(),8.0)
        self.assertEqual(r["category"],"BOTH")
        self.assertTrue(r["local_loss_signature"])
        self.assertTrue(r["sustained_signature"])

    def test_neither_is_real_audit_category(self):
        r=a.classify_processed_curve(neither_curve(),10.0)
        self.assertEqual(r["category"],"NEITHER")

    def test_zero_force_remains_ineligible_not_deleted(self):
        r=a.classify_processed_curve(tuple([0.0]*100),10.0)
        self.assertEqual(r["category"],"INELIGIBLE")
        self.assertIsNone(r["normalized_integral"])

    def test_constant_signal_integral_is_unit_invariant(self):
        x=a.classify_processed_curve(sustained_curve(),10.0)
        y=a.classify_processed_curve(tuple(10*z for z in sustained_curve()),20.0)
        self.assertAlmostEqual(x["normalized_integral"],y["normalized_integral"])
        self.assertGreaterEqual(x["normalized_integral"],0.0)
        self.assertLessEqual(x["normalized_integral"],1.0+1e-10)

    def test_invalid_force_data_and_staging_rejected(self):
        for curve in ([0.0]*99,
                      [0.0]*99+[-1.0],
                      [0.0]*99+[float("nan")],
                      [0.0]*99+[float("inf")]):
            with self.subTest(bad=curve[-1]):
                with self.assertRaises(a.PhysicalEvidenceContractError):
                    a.classify_processed_curve(curve,10.0)
        with self.assertRaises(a.PhysicalEvidenceContractError):
            a.classify_processed_curve(sustained_curve(),0.0)

    def test_source_id_join_requires_full_experiment_equality(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            with patch.object(a,"SOURCE_REPORTED_COUNT",3):
                r=a.audit_processed_author_source(p,d,f)
            self.assertTrue(r["id_sets_identical_after_independent_join"])
            self.assertEqual(r["independently_checked_three_table_join_count"],3)
            self.assertEqual(sum(r["signature_count_summary"].values()),3)
            self.assertEqual(r["signature_count_summary"]["INELIGIBLE"],1)
            self.assertEqual(r["signature_count_summary"]["LOCAL_ONLY"],1)
            self.assertEqual(r["signature_count_summary"]["SUSTAINED_ONLY"],1)
            self.assertEqual(r["material_counts_sorted"],{"PLA":2,"TPU":1})
            self.assertFalse(r["physical_mechanisms_discriminated"])
            self.assertFalse(r["scored_validation_allowed"])

    def test_mismatched_sample_ids_not_joined_positionally(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            z=f.read_text().replace("\nc,","\nwrong,",1)
            f.write_text(z)
            with patch.object(a,"SOURCE_REPORTED_COUNT",3):
                with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                             "AUTHOR_EXPERIMENT_ID_SET_MISMATCH"):
                    a.audit_processed_author_source(p,d,f)

    def test_reordered_rows_are_matched_by_id(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            rows=d.read_text().splitlines()
            d.write_text("\n".join([rows[0]]+list(reversed(rows[1:])))+"\n")
            with patch.object(a,"SOURCE_REPORTED_COUNT",3):
                result=a.audit_processed_author_source(p,d,f)
            self.assertEqual(result["signature_count_summary"]["LOCAL_ONLY"],1)
            self.assertEqual(result["independently_checked_three_table_join_count"],3)

    def test_duplicate_experiment_ids_fail_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            lines=f.read_text().splitlines()
            lines[2]=lines[2].replace("a,","c,",1)
            f.write_text("\n".join(lines)+"\n")
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "MISSING_OR_DUPLICATE_SOURCE_ID"):
                a.audit_processed_author_source(p,d,f)

    def test_odd_or_missing_source_file_is_not_misinterpreted(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            f.unlink()
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "SOURCE_FILE_NOT_PRESENT"):
                a.audit_processed_author_source(p,d,f)

    def test_extra_csv_column_is_fatal_not_silently_dropped(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            lines=p.read_text().splitlines()
            lines[0]+=",target_toughness"
            p.write_text("\n".join(lines)+"\n")
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "SOURCE_HEADER_MISMATCH"):
                a.audit_processed_author_source(p,d,f)

    def test_missing_material_is_not_a_subgroup(self):
        with tempfile.TemporaryDirectory() as folder:
            records=synthetic_row_inputs()
            broken=(records[0][0],"",*records[0][2:])
            p,d,f=build_three_fake_csv_files(folder,[broken]+records[1:])
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "MISSING_SOURCE_MATERIAL"):
                a.audit_processed_author_source(p,d,f)

    def test_nonfinite_source_force_fails_without_dropping_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            with f.open("r") as h: lines=h.readlines()
            lines[1]=lines[1].replace(",100.0,",",nan,",1)
            f.write_text("".join(lines))
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "NONFINITE_OR_NONPOSITIVE"):
                a.audit_processed_author_source(p,d,f)

    def test_published_source_count_is_a_required_actual_audit_check(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                         "PUBLISHED_COUNT_NOT_REPRODUCED"):
                a.audit_processed_author_source(p,d,f)

    def test_ideal_perfect_shell_mechanics_buckling_first(self):
        v=a.ideal_cylinder_nominal_onsets(
            radius_mm=50.,thickness_mm=0.05,
            young_modulus_mpa=200000.,yield_stress_mpa=300.,poisson_ratio=0.3,
            ideal_circular_thin_shell_proven=True,
            predecision_material_tests_proven=True,
            fixture_and_boundary_conditions_proven=True)
        self.assertEqual(v["smaller_ideal_threshold"],"H_BUCKLING_FIRST")
        self.assertFalse(v["real_specimen_mechanism_diagnosed"])
        self.assertAlmostEqual(v["ideal_threshold_ratio"],
             v["elastic_perfect_shell_threshold_n"]/v["uniform_axial_yield_threshold_n"])

    def test_ideal_perfect_shell_mechanics_yield_first(self):
        v=a.ideal_cylinder_nominal_onsets(
            radius_mm=50.,thickness_mm=1.,
            young_modulus_mpa=200000.,yield_stress_mpa=300.,poisson_ratio=0.3,
            ideal_circular_thin_shell_proven=True,
            predecision_material_tests_proven=True,
            fixture_and_boundary_conditions_proven=True)
        self.assertEqual(v["smaller_ideal_threshold"],"H_MATERIAL_YIELD_FIRST")
        self.assertGreater(v["ideal_threshold_ratio"],1.0)

    def test_material_and_geometry_proofs_required_for_analytic_threshold(self):
        inputs=dict(radius_mm=50.,thickness_mm=0.5,
            young_modulus_mpa=200000.,yield_stress_mpa=300.,poisson_ratio=0.3,
            ideal_circular_thin_shell_proven=True,
            predecision_material_tests_proven=True,
            fixture_and_boundary_conditions_proven=True)
        for key in ("ideal_circular_thin_shell_proven",
                    "predecision_material_tests_proven",
                    "fixture_and_boundary_conditions_proven"):
            with self.subTest(key=key):
                x=dict(inputs);x[key]=False
                with self.assertRaisesRegex(a.PhysicalEvidenceContractError,
                                             "SOURCE_EVIDENCE_NOT_PROVEN"):
                    a.ideal_cylinder_nominal_onsets(**x)

    def test_nonideal_or_nonfinite_shell_domain_rejected(self):
        inputs=dict(radius_mm=50.,thickness_mm=0.5,
            young_modulus_mpa=200000.,yield_stress_mpa=300.,poisson_ratio=0.3,
            ideal_circular_thin_shell_proven=True,
            predecision_material_tests_proven=True,
            fixture_and_boundary_conditions_proven=True)
        for k,v in (("radius_mm",0),("thickness_mm",10.),
                    ("young_modulus_mpa",float("inf")),
                    ("yield_stress_mpa",0),("poisson_ratio",0.5)):
            with self.subTest(key=k):
                x=dict(inputs);x[k]=v
                with self.assertRaises(a.PhysicalEvidenceContractError):
                    a.ideal_cylinder_nominal_onsets(**x)

    def test_no_external_experiment_rows_distributed_by_program(self):
        source=Path(a.__file__).read_text()
        ast.parse(source)
        for forbidden in ("requests.get(","urlopen(","fetch_source(","read_json(","torch.load("):
            self.assertNotIn(forbidden,source)
        self.assertFalse(a.STUDY_NO_GO["physical_mechanisms_discriminated"])
        self.assertFalse(a.STUDY_NO_GO["new_bhs_gp_rf_policy_comparison_allowed"])

    def test_no_claim_of_complete_bhs_from_morphology(self):
        with tempfile.TemporaryDirectory() as folder:
            p,d,f=build_three_fake_csv_files(folder)
            with patch.object(a,"SOURCE_REPORTED_COUNT",3):
                r=a.audit_processed_author_source(p,d,f)
            self.assertFalse(r["claim_of_superiority"])
            self.assertFalse(r["physical_laboratory_action_performed"])
            self.assertFalse(r["original_action_timeline_verified"])
            self.assertFalse(r["counterfactual_unperformed_experiment_responses_available"])
            self.assertTrue(r["source_data_license_distinct_from_software_mit"])

if __name__=="__main__":
    unittest.main()
