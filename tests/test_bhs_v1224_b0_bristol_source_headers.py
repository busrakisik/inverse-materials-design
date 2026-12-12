"""Experimental source tabular admission with intentionally fabricated, nonphysical data."""
import csv
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch
from scripts import bhs_v1224_b0_bristol_source_headers as gate


def fake_columns():
    return (["Test_ID"]+[f"fabricated_numeric_{i}" for i in range(45)]+[""]*31)


def fabricate(folder):
    """3 fake complete specimens plus one deliberate all-empty export row."""
    assert len(fake_columns())==77
    paths=[]
    groups={gate.FILENAMES[0]:["S0","S1","S2"],
            gate.FILENAMES[1]:["S0"],
            gate.FILENAMES[2]:["S1"],
            gate.FILENAMES[3]:["S2"]}
    for name in gate.FILENAMES:
        p=Path(folder)/name
        with p.open("w",newline="") as f:
            w=csv.writer(f)
            w.writerow(fake_columns())
            for id in groups[name]:
                w.writerow([id]+["1.0"]*45+[""]*31)
            if name==gate.FILENAMES[0]:
                w.writerow([""]*77)
        paths.append(p)
    return paths


class PhysicalSourceAdmissionTests(unittest.TestCase):
    @staticmethod
    def run_fake(paths):
        with patch.object(gate,"EXPECTED_TOTAL",3),patch.object(
            gate,"EXPECTED_SUBSET_RECORDS",
            {gate.FILENAMES[1]:1,gate.FILENAMES[2]:1,gate.FILENAMES[3]:1}):
            return gate.audit_tables(paths)

    def test_source_exact_frozen_metadata(self):
        self.assertEqual(gate.EXPECTED_TOTAL,1194)
        self.assertEqual(gate.SOURCE_NAMED_COLUMNS,46)
        self.assertEqual(gate.SOURCE_PADDING_COLUMNS,31)
        self.assertEqual(sum(gate.EXPECTED_SUBSET_RECORDS.values()),1194)

    def test_fake_nonoverlap_and_export_padding_is_explicit(self):
        with tempfile.TemporaryDirectory() as folder:
            r=self.run_fake(fabricate(folder))
            self.assertEqual(r["master_table_physical_specimen_count"],3)
            self.assertEqual(r["source_master_raw_export_rows"],4)
            self.assertEqual(r["source_master_all_empty_export_padding_rows"],1)
            self.assertEqual(r["author_trailing_blank_column_count_verified_empty"],31)
            self.assertTrue(r["subsets_are_disjoint_and_cover_entire_experiment_master_by_original_test_id"])
            self.assertFalse(r["source_category_files_are_independent_physical_mode_labels"])
            self.assertTrue(r["source_manual_warns_DSM_prediction_based_mixed_mode_reassignment"])
            self.assertFalse(r["original_experiment_identifiers_exported"])
            self.assertFalse(r["observed_failure_mode_labels_counted"])

    def test_missing_source_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);files[0].unlink()
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_FILE_MISSING"):
                self.run_fake(files)

    def test_unexpected_filename_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"unverified.csv"
            p.write_text("header\na\n")
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_FILENAME_NOT_OFFICIAL"):
                gate.catalog_one(p)

    def test_missing_subset_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder)
            with self.assertRaisesRegex(gate.SourceFormatError,"FOUR_OFFICIAL_CSV_FILES_REQUIRED"):
                self.run_fake(files[:-1])

    def test_master_count_is_not_assumed_from_paper(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder)
            with patch.object(gate,"EXPECTED_TOTAL",1194):
                with self.assertRaisesRegex(gate.SourceFormatError,"ORIGINAL_MASTER_1194_SPECIMENS"):
                    gate.audit_tables(files)

    def test_source_header_duplicate_named_column_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            rows=list(csv.reader(p.open()))
            rows[0][2]=rows[0][1]
            with p.open("w",newline="") as f:
                w=csv.writer(f);w.writerows(rows)
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_NAMED_AND_PADDING_FIELDS_INVALID"):
                self.run_fake(files)

    def test_source_nonempty_padding_column_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            rows=list(csv.reader(p.open()))
            rows[1][46]="unexpected secret input"
            with p.open("w",newline="") as f:
                csv.writer(f).writerows(rows)
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_UNNAMED_CELLS_CONTAIN_DATA"):
                self.run_fake(files)

    def test_partial_padded_record_is_not_deleted(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            rows=list(csv.reader(p.open()))
            rows[-1][1]="partially present"
            with p.open("w",newline="") as f:csv.writer(f).writerows(rows)
            with self.assertRaisesRegex(gate.SourceFormatError,"INCOMPLETE_OR_CORRUPT_SOURCE_SPECIMEN"):
                self.run_fake(files)

    def test_one_extra_all_blank_master_row_is_required(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            rows=list(csv.reader(p.open()))
            with p.open("w",newline="") as f:csv.writer(f).writerows(rows[:-1])
            with self.assertRaisesRegex(gate.SourceFormatError,"ORIGINAL_MASTER_1194_SPECIMENS"):
                self.run_fake(files)

    def test_duplicate_test_id_must_not_create_extra_specimen(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            rows=list(csv.reader(p.open()))
            rows[2][0]=rows[1][0]
            with p.open("w",newline="") as f:csv.writer(f).writerows(rows)
            with self.assertRaisesRegex(gate.SourceFormatError,"DUPLICATE_ORIGINAL_SOURCE_TEST_ID"):
                self.run_fake(files)

    def test_wrong_row_width_fails_without_repair(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[0]
            with p.open("a") as f:f.write("too,few\n")
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_ROW_WIDTH_MISMATCH"):
                self.run_fake(files)

    def test_subsets_disjointness_must_be_proven(self):
        with tempfile.TemporaryDirectory() as folder:
            files=fabricate(folder);p=files[2]
            rows=list(csv.reader(p.open()))
            rows[1][0]="S0"
            with p.open("w",newline="") as f:csv.writer(f).writerows(rows)
            with self.assertRaisesRegex(gate.SourceFormatError,"ORIGINAL_SUBSET_TEST_ID_OVERLAP"):
                self.run_fake(files)

    def test_no_physical_model_score_or_source_data_redistribution(self):
        self.assertFalse(gate.NO_GO["processed_original_experiment_values_interpreted"])
        self.assertFalse(gate.NO_GO["source_critical_load_feature_availability_verified"])
        self.assertFalse(gate.NO_GO["source_original_experiment_rows_redistributed"])
        self.assertFalse(gate.NO_GO["claim_of_superiority"])

if __name__=="__main__":
    unittest.main()
