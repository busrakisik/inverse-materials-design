"""Versioned source intake: inspect workbook structure, not physical outcomes."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from openpyxl import load_workbook

SOURCE_ID = "4342867j9g"
VERSION = 1
EXPECTED = {f"Test Specimen {i}.xlsx" for i in range(1, 4)}
LIMIT = 30 * 1024 * 1024
ROOT = "https://data.mendeley.com/public-api/datasets/" + SOURCE_ID


def fetch(url, limit=LIMIT):
    if urlparse(url).scheme != "https":
        raise ValueError("HTTPS required")
    with urlopen(Request(url, headers={"User-Agent": "BHS source integrity research", "Accept": "*/*"}), timeout=25) as response:
        if urlparse(response.geturl()).scheme != "https":
            raise ValueError("HTTPS redirect required")
        payload = response.read(limit + 1)
    if len(payload) > limit:
        raise ValueError("Source exceeds bounded intake")
    return payload


def inspect_workbook(name, payload):
    if name not in EXPECTED:
        raise ValueError("Unexpected specimen workbook")
    book = load_workbook(io.BytesIO(payload), read_only=True, data_only=True)
    try:
        sheets = book.sheetnames
        required = {"Imperfection", "Data raw"}
        if not required.issubset(sheets):
            raise ValueError("Documented experimental sheets missing")
        return {"name": name, "sha256": hashlib.sha256(payload).hexdigest(),
                "bytes": len(payload), "sheet_names": sheets,
                "documented_experimental_sheets_present": True,
                "measurement_values_inspected": False,
                "physical_mechanism_admitted": False}
    finally:
        book.close()


def _entries(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for key in ("files", "folders", "results", "items", "data"):
            if isinstance(obj.get(key), list):
                return obj[key]
    raise ValueError("Unrecognized repository listing")


def get_files():
    # Public website listing endpoint; version remains fixed in every request.
    queue = ["root"]
    seen = set()
    found = {}
    while queue:
        folder = queue.pop()
        if folder in seen:
            continue
        if len(seen) >= 40:
            raise ValueError("Folder traversal limit")
        seen.add(folder)
        entries = _entries(json.loads(fetch(
            ROOT + "/files?folder_id=" + folder + "&version=1", 2*1024*1024)))
        folders = _entries(json.loads(fetch(
            ROOT + "/folders?parent_id=" + folder + "&version=1", 2*1024*1024)))
        for entry in folders:
            key = entry.get("id")
            if not isinstance(key, str) or not key or not all(c.isalnum() or c in "-_" for c in key):
                raise ValueError("Unexpected folder key")
            queue.append(key)
        for entry in entries:
            name = entry.get("filename") or entry.get("name")
            if name in EXPECTED:
                if name in found:
                    raise ValueError("Ambiguous workbook identity")
                content = entry.get("content_details") or {}
                link = content.get("download_url") or entry.get("download_url")
                if not link:
                    raise ValueError("No public workbook download link")
                found[name] = (link, content.get("sha256_hash"))
            elif entry.get("type") == "folder" or entry.get("is_folder") is True:
                key = entry.get("id")
                if not isinstance(key, str) or not key or not all(c.isalnum() or c in "-_" for c in key):
                    raise ValueError("Unexpected folder key")
                queue.append(key)
    if set(found) != EXPECTED:
        raise ValueError("All three uniquely named workbooks not located")
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = {"doi": "10.17632/4342867j9g.1", "version": VERSION,
              "status": "SOURCE_ACCESS_UNVERIFIED", "workbooks": [],
              "physical_calibration_allowed": False,
              "historical_prechoice_access_verified": False}
    try:
        files = get_files()
        for name, (url, expected_hash) in sorted(files.items()):
            record = inspect_workbook(name, fetch(url))
            if expected_hash and expected_hash.lower() != record["sha256"]:
                raise ValueError("Publisher checksum mismatch")
            record["publisher_checksum_matched"] = bool(expected_hash)
            result["workbooks"].append(record)
        result["status"] = "WORKBOOK_STRUCTURE_VERIFIED"
    except Exception as exc:
        result["error_class"] = type(exc).__name__
        if isinstance(exc, ValueError) and str(exc) in {"Unrecognized repository listing", "All three uniquely named workbooks not located", "Unexpected folder key", "No public workbook download link", "Publisher checksum mismatch", "Ambiguous workbook identity", "Documented experimental sheets missing"}:
            result["failure_reason"] = str(exc)
        # No signed URLs, tokens, or remote response bodies are emitted.
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["status"] != "WORKBOOK_STRUCTURE_VERIFIED":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
