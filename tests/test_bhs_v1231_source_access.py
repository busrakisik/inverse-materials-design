import io
from pathlib import Path
import tempfile
import unittest
from openpyxl import Workbook
from scripts.bhs_v1231_source_access import inspect_local, EXPECTED


def populate(root):
    for name in EXPECTED:
        book = Workbook()
        book.active.title = "Imperfection"
        book.create_sheet("Data raw")
        book.create_sheet("Data row FE")
        book.save(root / name)


class LocalIntakeTests(unittest.TestCase):
    def test_local_structure_never_authenticates(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            populate(root)
            result = inspect_local(root)
            self.assertEqual(len(result["workbooks"]),3)
            self.assertFalse(result["source_authenticity_verified"])
            self.assertFalse(result["physical_calibration_allowed"])
            self.assertFalse(result["historical_prechoice_access_verified"])
            self.assertTrue(all(not r["publisher_checksum_matched"] for r in result["workbooks"]))

    def test_missing_workbook(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            populate(root)
            (root / sorted(EXPECTED)[0]).unlink()
            with self.assertRaises(ValueError):
                inspect_local(root)

    def test_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            populate(root)
            name = sorted(EXPECTED)[0]
            (root / name).unlink()
            (root / name).symlink_to(root / sorted(EXPECTED)[1])
            with self.assertRaises(ValueError):
                inspect_local(root)

    def test_non_workbook_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            populate(root)
            (root / sorted(EXPECTED)[0]).write_bytes(b"not a workbook")
            with self.assertRaises(Exception):
                inspect_local(root)
