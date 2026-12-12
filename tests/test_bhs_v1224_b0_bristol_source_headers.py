"""Unmodified physical-source header admission tests, fabricated rows only."""
import csv
import hashlib
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch
from scripts import bhs_v1224_b0_bristol_source_headers as gate


def fabricated_source(folder, rows=3, modified_name=None):
    paths=[]
    for name in gate.FILENAMES:
        dest=Path(folder)/name
        headers=["Specimen","ExperimentalMode","E_modulus","Pcr_global","Pcr_local"]
        if name==modified_name:
            headers.append("extra")
        with dest.open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f);w.writerow(headers)
            for i in range(rows):
                w.writerow([f"S{i}","unverified",1.0,2.0,3.0]+(["x"] if name==modified_name else []))
        paths.append(dest)
    return paths


class SourceHeaderAdmissionTests(unittest.TestCase):
    def test_official_source_doi_fixed(self):
        self.assertEqual(gate.SOURCE_DOI,"10.5523/bris.2lplkqbj91rhq2fc3h85xv1cqy")
        self.assertEqual(gate.EXPECTED_TOTAL,1194)
        self.assertEqual(len(gate.FILENAMES),4)

    def test_all_fake_files_have_frozen_sha_and_row_account(self):
        with tempfile.TemporaryDirectory() as temp:
            files=fabricated_source(temp)
            with patch.object(gate,"EXPECTED_TOTAL",3):
                r=gate.audit_tables(files)
            self.assertEqual(r["master_table_row_count"],3)
            self.assertEqual(len(r["tables"]),4)
            self.assertFalse(r["observed_failure_mode_labels_counted"])
            self.assertFalse(r["source_failure_labels_independently_authenticated"])
            self.assertFalse(r["full_bhs_gp_rf_policy_comparison_ready"])
            self.assertFalse(r["experiment_mode_predicted"])
            for item in r["tables"]:
                self.assertEqual(len(item["sha256"]),64)

    def test_missing_official_source_not_substituted(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=fabricated_source(folder)
            paths[0].unlink()
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_FILE_MISSING"):
                gate.audit_tables(paths)

    def test_unknown_file_name_fail_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"not_official.csv"
            path.write_text("x\na\n")
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_FILENAME_NOT_OFFICIAL"):
                gate.catalog_one(path)

    def test_unexpected_subset_not_repackaged(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=fabricated_source(folder)
            with self.assertRaisesRegex(gate.SourceFormatError,"FOUR_OFFICIAL_CSV_FILES_REQUIRED"):
                gate.audit_tables(paths[:3])

    def test_published_total_not_assumed_without_count(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=fabricated_source(folder)
            with self.assertRaisesRegex(gate.SourceFormatError,"PUBLISHED_1194_COUNT_NOT_REPRODUCED"):
                gate.audit_tables(paths)

    def test_duplicate_header_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=fabricated_source(folder)
            p=paths[0]
            data=p.read_text()
            p.write_text(data.replace("Pcr_local","Pcr_global",1))
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_HEADER_INVALID_OR_DUPLICATE"):
                gate.audit_tables(paths)

    def test_row_width_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=fabricated_source(folder)
            with paths[0].open("a") as f:
                f.write("not,wide\n")
            with self.assertRaisesRegex(gate.SourceFormatError,"SOURCE_CSV_ROW_WIDTH_MISMATCH"):
                gate.audit_tables(paths)

    def test_does_not_commit_or_train_on_specimen_outcomes(self):
        self.assertFalse(gate.NO_GO["processed_original_experiment_values_interpreted"])
        self.assertFalse(gate.NO_GO["source_critical_load_feature_availability_verified"])
        self.assertFalse(gate.NO_GO["source_original_experiment_rows_redistributed"])
        self.assertFalse(gate.NO_GO["claim_of_superiority"])

if __name__=="__main__":
    unittest.main()
