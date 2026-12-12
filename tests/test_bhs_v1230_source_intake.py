import io
import unittest
from openpyxl import Workbook
from scripts.bhs_v1230_source_intake import inspect_workbook, _entries


class IntakeTests(unittest.TestCase):
    def workbook(self, include_raw=True):
        w = Workbook()
        w.active.title = "Imperfection"
        if include_raw:
            w.create_sheet("Data raw")
        w.create_sheet("Data row FE")
        stream = io.BytesIO()
        w.save(stream)
        return stream.getvalue()

    def test_structure_only(self):
        r = inspect_workbook("Test Specimen 1.xlsx", self.workbook())
        self.assertFalse(r["measurement_values_inspected"])
        self.assertFalse(r["physical_mechanism_admitted"])
        self.assertEqual(len(r["sha256"]),64)

    def test_missing_raw_sheet(self):
        with self.assertRaises(ValueError):
            inspect_workbook("Test Specimen 1.xlsx", self.workbook(False))

    def test_wrong_filename(self):
        with self.assertRaises(ValueError):
            inspect_workbook("FE_Output.xlsx", self.workbook())

    def test_unrecognized_listing(self):
        with self.assertRaises(ValueError):
            _entries({"unexpected":[]})

    def test_list_formats(self):
        self.assertEqual(_entries({"files":[1]}), [1])
        self.assertEqual(_entries([1]), [1])
