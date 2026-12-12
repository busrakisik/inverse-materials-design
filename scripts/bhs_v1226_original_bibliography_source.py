"""Read ONLY original workbook bibliographic references and workbook source hashes.

No specimen sheets, outcome cells, image pixels, mode labels or other original
protected experimental records are copied or returned.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import zipfile
from xml.etree import ElementTree as ET

SOURCE_URL=("https://data.bris.ac.uk/datasets/"
            "2lplkqbj91rhq2fc3h85xv1cqy/CFS_BCDatabase_V3.xlsx")
SOURCE_CATALOG="https://data.bristol.ac.uk/data/dataset/2lplkqbj91rhq2fc3h85xv1cqy"
MAX_WB_BYTES=12_000_000
MAX_MEMBERS=200
MAX_MEMBER_UNCOMPRESSED=50_000_000
MAIN_NS="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
DOC_REL="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL="http://schemas.openxmlformats.org/package/2006/relationships"
NS={"m":MAIN_NS,"r":DOC_REL}


class BibliographySourceError(ValueError):
    pass


def _get_xml(z:zipfile.ZipFile,path:str):
    if path not in z.namelist():
        raise BibliographySourceError("AUTHOR_WORKBOOK_XML_PART_MISSING")
    return ET.fromstring(z.read(path))


def _cell_value(c, shared):
    typ=c.get("t","")
    if typ=="s":
        raw=c.findtext("m:v",default="",namespaces=NS)
        try:
            return shared[int(raw)]
        except (ValueError,IndexError) as exc:
            raise BibliographySourceError("INVALID_AUTHOR_SHARED_STRING_REFERENCE") from exc
    if typ=="inlineStr":
        return "".join(t.text or "" for t in c.findall(".//m:is/m:t",namespaces=NS))
    raw=c.findtext("m:v",default=None,namespaces=NS)
    if raw is not None:
        return raw
    return None


def original_references_only(path: Path)->dict:
    if not isinstance(path,Path) or not path.is_file():
        raise BibliographySourceError("OFFICIAL_REFERENCE_WORKBOOK_UNAVAILABLE")
    raw=path.read_bytes()
    if not raw or len(raw)>MAX_WB_BYTES:
        raise BibliographySourceError("OFFICIAL_REFERENCE_WORKBOOK_SIZE_REJECTED")
    try:
        archive=zipfile.ZipFile(path)
    except (OSError,zipfile.BadZipFile) as exc:
        raise BibliographySourceError("OFFICIAL_WORKBOOK_ARCHIVE_MALFORMED") from exc
    with archive as z:
        entries=z.infolist()
        if len(entries)>MAX_MEMBERS or sum(e.file_size for e in entries)>MAX_MEMBER_UNCOMPRESSED:
            raise BibliographySourceError("UNEXPECTED_WORKBOOK_MEMBER_EXPANSION")
        for entry in entries:
            name=PurePosixPath(entry.filename)
            if name.is_absolute() or ".." in name.parts or "\\" in entry.filename:
                raise BibliographySourceError("SOURCE_WORKBOOK_ARCHIVE_PATH_UNSAFE")
        wb=_get_xml(z,"xl/workbook.xml")
        rel=_get_xml(z,"xl/_rels/workbook.xml.rels")
        lookup={r.get("Id"):r.get("Target") for r in rel.findall(
            f"{{{PACKAGE_REL}}}Relationship")}
        sheets=wb.findall("m:sheets/m:sheet",namespaces=NS)
        names=[s.get("name","") for s in sheets]
        if len(names)<2:
            raise BibliographySourceError("SOURCE_WORKBOOK_LACKS_REFERENCES_SHEET")
        reference_sheet=sheets[1]
        tag=reference_sheet.get(f"{{{DOC_REL}}}id")
        target=lookup.get(tag)
        if not target:
            raise BibliographySourceError("SOURCE_BIBLIOGRAPHY_RELATIONSHIP_NOT_FOUND")
        if target.startswith("/xl/"):
            member=target.lstrip("/")
        elif target.startswith("xl/"):
            member=target
        else:
            member="xl/"+target
        if member not in z.namelist():
            raise BibliographySourceError("SOURCE_BIBLIOGRAPHY_SHEET_MISSING")
        shared=[]
        if "xl/sharedStrings.xml" in z.namelist():
            st=_get_xml(z,"xl/sharedStrings.xml")
            for item in st.findall("m:si",namespaces=NS):
                shared.append("".join(n.text or "" for n in item.findall(".//m:t",namespaces=NS)))
        xml=_get_xml(z,member)
        rows=[]
        for row in xml.findall(".//m:sheetData/m:row",namespaces=NS):
            values={}
            for c in row.findall("m:c",namespaces=NS):
                ref=c.get("r","")
                match=re.fullmatch(r"([A-Z]{1,4})([0-9]{1,7})",ref)
                if not match:
                    continue
                value=_cell_value(c,shared)
                if value is not None and str(value).strip():
                    values[match.group(1)]=str(value).strip()
            if values:
                rows.append({"row_number":int(row.get("r","0")),
                             "reference_sheet_cells":values})
        if not rows or len(rows)>160:
            raise BibliographySourceError("UNEXPECTED_REFERENCE_SHEET_STRUCTURE")
    return {
        "schema":"BHS_V12_26_BRISTOL_WORKBOOK_BIBLIOGRAPHY_ONLY",
        "official_source_url":SOURCE_URL,
        "official_catalog":SOURCE_CATALOG,
        "official_workbook_sha256":hashlib.sha256(raw).hexdigest(),
        "official_workbook_bytes":len(raw),
        "sheet_names":names,
        "bibliography_sheet_name":reference_sheet.get("name",""),
        "bibliography_sheet_record_count_including_header":len(rows),
        "references_sheet_rows":rows,
        "source_specimen_experimental_sheets_examined":False,
        "original_specimen_rows_redistributed":False,
        "physical_failure_modes_verified_by_source_images":False,
        "original_feature_chronology_verified":False,
        "full_physical_bhs_ready":False,
    }


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--workbook",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    args=p.parse_args()
    result=original_references_only(args.workbook)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,sort_keys=True,indent=2,ensure_ascii=False)+"\n")
    print("AUTHENTIC_BIBLIOGRAPHY_SHEET",result["bibliography_sheet_name"])
    print("AUTHOR_WORKBOOK_SHA256",result["official_workbook_sha256"])
    print("NUMBER_OF_REFERENCE_ROWS",result["bibliography_sheet_record_count_including_header"])
    print("BIBLIOGRAPHIC_FIRST_6_ROWS",result["references_sheet_rows"][:6])
    print("SPECIMEN_LEVEL_ORIGINAL_MODE_IMAGES_VERIFIED",False)
    print("PRESELECTION_PHYSICAL_INPUT_CHRONOLOGY_VERIFIED",False)

if __name__=="__main__":
    main()
