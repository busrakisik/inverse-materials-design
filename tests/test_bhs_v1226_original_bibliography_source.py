"""Bibliography-only source tests using a fully fabricated small workbook archive."""
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile
from scripts import bhs_v1226_original_bibliography_source as m


def fixture(path):
    wb='''<?xml version="1.0" encoding="UTF-8"?>
    <workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
      <sheets><sheet name="General Information" sheetId="1" r:id="rId1"/>
      <sheet name="References" sheetId="2" r:id="rId2"/></sheets>
    </workbook>'''
    rel='''<?xml version="1.0"?>
    <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
      <Relationship Id="rId1" Target="worksheets/sheet1.xml"/>
      <Relationship Id="rId2" Target="worksheets/sheet2.xml"/>
    </Relationships>'''
    shared='''<?xml version="1.0"?>
    <sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
      <si><t>Source</t></si><si><t>Paper</t></si><si><t>1</t></si>
      <si><t>Fabricated Study</t></si><si><r><t>10.1111/</t></r><r><t>fabricated</t></r></si>
    </sst>'''
    sheet='''<?xml version="1.0"?>
    <worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
    <sheetData><row r="1">
      <c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c>
    </row><row r="2">
      <c r="A2" t="s"><v>2</v></c>
      <c r="B2" t="s"><v>3</v></c>
      <c r="C2" t="s"><v>4</v></c>
    </row></sheetData></worksheet>'''
    with ZipFile(path,"w") as z:
        z.writestr("xl/workbook.xml",wb)
        z.writestr("xl/_rels/workbook.xml.rels",rel)
        z.writestr("xl/sharedStrings.xml",shared)
        z.writestr("xl/worksheets/sheet2.xml",sheet)
    return path


class BibliographicOnlyTests(unittest.TestCase):
    def test_source_citation_is_official(self):
        self.assertTrue(m.SOURCE_URL.endswith("CFS_BCDatabase_V3.xlsx"))
        self.assertEqual(m.MAX_WB_BYTES,12_000_000)

    def test_only_bibliography_sheet_and_not_source_specimen_data(self):
        with tempfile.TemporaryDirectory() as folder:
            r=m.original_references_only(fixture(Path(folder)/"fake.xlsx"))
            self.assertEqual(r["bibliography_sheet_name"],"References")
            self.assertEqual(r["bibliography_sheet_record_count_including_header"],2)
            self.assertEqual(r["references_sheet_rows"][1]["reference_sheet_cells"]["C"],"10.1111/fabricated")
            self.assertFalse(r["source_specimen_experimental_sheets_examined"])
            self.assertFalse(r["physical_failure_modes_verified_by_source_images"])
            self.assertFalse(r["original_feature_chronology_verified"])
            self.assertFalse(r["original_specimen_rows_redistributed"])

    def test_missing_original_fails_not_fabricated_from_paper(self):
        with self.assertRaises(m.BibliographySourceError):
            m.original_references_only(Path("/this-is-not-a-source.xlsx"))

    def test_malformed_excel_zip_fails_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"broken.xlsx"
            p.write_bytes(b"not an Excel source")
            with self.assertRaises(m.BibliographySourceError):
                m.original_references_only(p)

    def test_bibliographic_parse_does_not_read_other_worksheet(self):
        with tempfile.TemporaryDirectory() as folder:
            p=fixture(Path(folder)/"fake.xlsx")
            with ZipFile(p,"a") as z:
                z.writestr("xl/worksheets/sheet1.xml","a fabricated non-bibliographic invalid XML")
            r=m.original_references_only(p)
            self.assertEqual(len(r["references_sheet_rows"]),2)

if __name__=="__main__":
    unittest.main()
