"""Source-only archive admission tests; no external measurements read."""
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from scripts import bhs_v1223_official_supplement_source_manifest as gate


def write_fixture(directory, entries=None):
    entries=entries or {
        "docs/notes.txt":b"fabricated description only",
        "data/matching-looking-force.csv":b"frame,force\n1,2\n",
        "video/front-view.mp4":b"not a real video",
    }
    p=Path(directory)/"source.zip"
    with zipfile.ZipFile(p,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for name,body in entries.items():
            z.writestr(name,body)
    return p


class SupplementTests(unittest.TestCase):
    def test_pinned_provenance_matches_official_catalog(self):
        self.assertEqual(gate.SOURCE_MD5,"da629ec552a4bf8950a6d427b009cf7b")
        self.assertIn("knowledge.uchicago.edu/records/gcrgr-b6n12",gate.SOURCE_URI)
        self.assertFalse(gate.NO_GO["paired_force_and_imaging_verified"])

    def test_fake_source_only_inventory_does_not_claim_paired_trials(self):
        with tempfile.TemporaryDirectory() as folder:
            p=write_fixture(folder)
            with patch.object(gate,"SOURCE_MD5",hashlib.md5(p.read_bytes()).hexdigest()):
                result=gate.audit_official_zip(p)
            self.assertEqual(result["archive_regular_file_count"],3)
            self.assertEqual(result["extension_counts"],{".csv":1,".mp4":1,".txt":1})
            self.assertFalse(result["paired_force_and_imaging_verified"])
            self.assertFalse(result["individual_experimental_mechanism_labeled"])
            self.assertFalse(result["full_bhs_gp_rf_comparison_ready"])
            self.assertNotIn("real_force_measurements",result)
            self.assertNotIn("raw_video_frames",result)

    def test_known_source_checksum_is_mandatory(self):
        with tempfile.TemporaryDirectory() as folder:
            p=write_fixture(folder)
            with self.assertRaisesRegex(gate.SourceAdmissionError,"OFFICIAL_SOURCE_MD5_MISMATCH"):
                gate.audit_official_zip(p)

    def test_reject_missing_source(self):
        with self.assertRaisesRegex(gate.SourceAdmissionError,"OFFICIAL_ZIP_BYTES_NOT_PRESENT"):
            gate.audit_official_zip(Path("/definitely_missing/notreal.zip"))

    def test_path_traversal_and_absolute_paths(self):
        for x in ("../secrets","a/../../escape","/etc/passwd","a\\b",
                  "C:/root/file.txt","nested/"+("z"*410)):
            with self.subTest(x=x):
                with self.assertRaises(gate.SourceAdmissionError):
                    gate.validate_member_name(x)

    def test_source_file_member_names_are_authenticable_without_extract(self):
        with tempfile.TemporaryDirectory() as folder:
            p=write_fixture(folder)
            md5=hashlib.md5(p.read_bytes()).hexdigest()
            with patch.object(gate,"SOURCE_MD5",md5):
                record=gate.audit_official_zip(p)
            for member in record["archive_members"]:
                if member["is_directory"]:
                    continue
                self.assertEqual(len(member["sha256"]),64)
                self.assertGreater(member["size_bytes"],0)

    def test_corrupt_source_is_not_silently_accepted(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"source.zip";p.write_bytes(b"not a valid archive")
            with patch.object(gate,"SOURCE_MD5",hashlib.md5(p.read_bytes()).hexdigest()):
                with self.assertRaisesRegex(gate.SourceAdmissionError,"ORIGINAL_ARCHIVE_INVALID_ZIP"):
                    gate.audit_official_zip(p)

    def test_encrypted_and_symlink_members_are_not_extracted(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"source.zip"
            with zipfile.ZipFile(p,"w") as z:
                info=zipfile.ZipInfo("external")
                info.create_system=3
                info.external_attr=(0o120777<<16)
                z.writestr(info,b"elsewhere")
            with patch.object(gate,"SOURCE_MD5",hashlib.md5(p.read_bytes()).hexdigest()):
                with self.assertRaisesRegex(gate.SourceAdmissionError,"SYMLINK_IN_SOURCE_ZIP"):
                    gate.audit_official_zip(p)

    def test_source_reproduces_comparable_citation_only(self):
        self.assertTrue(gate.SOURCE_URI.startswith("https://"))
        self.assertEqual(gate.MAX_ZIP_BYTES,20_000_000)
        self.assertTrue(all(value is False for key,value in gate.NO_GO.items()
                            if key!="only_original_archive_metadata_inspected"))
        self.assertTrue(gate.NO_GO["only_original_archive_metadata_inspected"])

    def test_duplicate_member_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"source.zip"
            with zipfile.ZipFile(p,"w") as z:
                z.writestr("dupe.txt",b"x")
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore",UserWarning)
                    z.writestr("dupe.txt",b"y")
            with patch.object(gate,"SOURCE_MD5",hashlib.md5(p.read_bytes()).hexdigest()):
                with self.assertRaisesRegex(gate.SourceAdmissionError,"DUPLICATE_ZIP_MEMBER_NAME"):
                    gate.audit_official_zip(p)

if __name__=="__main__":
    unittest.main()
