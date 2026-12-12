"""B1 physical failure label admission tests with only deliberately fabricated codes."""
from collections import Counter
import csv
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import bhs_v1224_b0_bristol_source_headers as b0
from scripts import bhs_v1224_b1_original_failure_mode_census as b1


def make_fabricated_files(folder):
    columns=["Test_ID","Failure Mode","Failure Mode_S","Failure Mode_b"]+[
        f"fabricated_unused_field_{k}" for k in range(42)]+[""]*31
    assert len(columns)==77
    specimens={
        "Z0":("L+D","F","L"),
        "Z1":("F","F","F"),
        "Z2":("D","D","F")
    }
    groups={b0.FILENAMES[0]:list(specimens),
            b0.FILENAMES[1]:["Z0"],
            b0.FILENAMES[2]:["Z2"],
            b0.FILENAMES[3]:["Z1"]}
    paths={}
    for name,ids in groups.items():
        p=Path(folder)/name
        with p.open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f);w.writerow(columns)
            for ident in ids:
                w.writerow([ident]+list(specimens[ident])+["1.0"]*42+[""]*31)
            if name==b0.FILENAMES[0]:
                w.writerow([""]*77)
        paths[name]=p
    return paths


class PhysicalOriginalModeTests(unittest.TestCase):
    def run_fixture(self,files):
        checksums={k:hashlib.sha256(p.read_bytes()).hexdigest()
                   for k,p in files.items()}
        with patch.object(b0,"EXPECTED_TOTAL",3),patch.object(b0,
             "EXPECTED_SUBSET_RECORDS",{b0.FILENAMES[1]:1,b0.FILENAMES[2]:1,
             b0.FILENAMES[3]:1}),patch.object(b1,"PINNED_SHA256",checksums):
            return b1.summarize_author_modes(next(iter(files.values())).parent)

    def test_original_mode_is_not_calculated_DSM_class(self):
        with tempfile.TemporaryDirectory() as folder:
            r=self.run_fixture(make_fabricated_files(folder))
            self.assertEqual(r["unique_source_experiments"],3)
            self.assertEqual(r["original_experimental_Failure_Mode_raw_codes"],
                             {"D":1,"F":1,"L+D":1})
            self.assertEqual(r["separate_technical_Failure_Mode_S_raw_codes"],
                             {"D":1,"F":2})
            self.assertEqual(r["separate_technical_Failure_Mode_b_raw_codes"],
                             {"F":2,"L":1})
            self.assertFalse(r["subgroup_files_used_as_raw_failure_mode_truth"])
            self.assertFalse(r["mode_causal_predictions_fitted_or_evaluated"])
            self.assertFalse(r["full_bhs_gp_rf_comparison_ready"])

    def test_cross_tab_preserves_interactive_label(self):
        with tempfile.TemporaryDirectory() as folder:
            r=self.run_fixture(make_fabricated_files(folder))
            self.assertEqual(r["source_file_subgroup_vs_original_reported_Failure_Mode"][
                b0.FILENAMES[1]],{"L+D":1})
            self.assertTrue(r["manual_notes_DSM_predicted_reassignment_of_interactions"])
            self.assertTrue(r["mixed_original_modes_retained_not_forced_into_pure_classes"])

    def test_b1_does_not_ignore_original_source_sha(self):
        with tempfile.TemporaryDirectory() as folder:
            files=make_fabricated_files(folder)
            with patch.object(b0,"EXPECTED_TOTAL",3),patch.object(b0,
                 "EXPECTED_SUBSET_RECORDS",{b0.FILENAMES[1]:1,b0.FILENAMES[2]:1,
                 b0.FILENAMES[3]:1}):
                with self.assertRaisesRegex(b1.ModeEvidenceError,
                                             "ORIGINAL_AUTHOR_SOURCE_SHA256_CHANGED"):
                    b1.summarize_author_modes(Path(folder))

    def test_empty_mode_is_categorized_explicitly(self):
        self.assertEqual(b1._mode_value(""),b1.MISSING_LABEL)
        self.assertEqual(b1._mode_value("  "),b1.MISSING_LABEL)

    def test_raw_codes_preserved_without_imagining_mechanisms(self):
        self.assertEqual(b1._mode_value("L+D+F"),"L+D+F")
        self.assertEqual(b1._mode_value("L+F"),"L+F")
        self.assertEqual(b1._mode_value("F"),"F")
        self.assertEqual(b1._mode_value("D"),"D")

    def test_long_or_control_code_cannot_be_included_as_a_raw_mode(self):
        with self.assertRaises(b1.ModeEvidenceError):
            b1._mode_value("X"*49)
        with self.assertRaises(b1.ModeEvidenceError):
            b1._mode_value("F\nforged")

    def test_no_source_identifiers_exported_in_public_summary(self):
        with tempfile.TemporaryDirectory() as folder:
            r=self.run_fixture(make_fabricated_files(folder))
            self.assertNotIn("Z0",str(r))
            self.assertNotIn("Z1",str(r))
            self.assertNotIn("Z2",str(r))
            self.assertTrue(r["no_per_specimen_mode_records_exported"])
            self.assertFalse(r["source_original_rows_redistributed"])

    def test_subset_reassigned_label_cannot_override_original_experimental_mode(self):
        with tempfile.TemporaryDirectory() as folder:
            files=make_fabricated_files(folder)
            original=self.run_fixture(files)
            rows=list(csv.reader(files[b0.FILENAMES[1]].open()))
            rows[1][1]="F"
            with files[b0.FILENAMES[1]].open("w",newline="") as f:
                csv.writer(f).writerows(rows)
            after=self.run_fixture(files)
            self.assertEqual(after["original_experimental_Failure_Mode_raw_codes"],
                             original["original_experimental_Failure_Mode_raw_codes"])
            self.assertEqual(after["source_file_subgroup_vs_original_reported_Failure_Mode"],
                             original["source_file_subgroup_vs_original_reported_Failure_Mode"])

    def test_unrecognized_original_modes_are_not_mapped_posthoc(self):
        self.assertEqual(b1._mode_value("mode not in manual"),"mode not in manual")
        self.assertFalse(b1.NO_GO["independently_revalidated_modes_from_source_photographs"])
        self.assertFalse(b1.NO_GO["computed_thresholds_verified_as_predecision_features"])
        self.assertFalse(b1.NO_GO["scored_validation_allowed"])

if __name__=="__main__":
    unittest.main()
