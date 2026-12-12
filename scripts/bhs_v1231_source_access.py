"""Public archive diagnostics and separately labelled local workbook intake."""
import argparse
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from scripts.bhs_v1230_source_intake import EXPECTED, LIMIT, inspect_workbook

ENDPOINTS = {
    "mendeley_public_metadata": "https://api.data.mendeley.com/datasets/publics/4342867j9g?version=1",
    "mendeley_site_root_listing": "https://data.mendeley.com/public-api/datasets/4342867j9g/files?folder_id=root&version=1",
    "mendeley_site_folder_listing": "https://data.mendeley.com/public-api/datasets/4342867j9g/folders?parent_id=root&version=1",
    "figshare_alternative_metadata": "https://api.figshare.com/v2/articles/24560773",
}
MAX_METADATA = 2 * 1024 * 1024


def probe(url):
    result = {"url": url}
    try:
        with urlopen(Request(url, headers={"Accept": "application/json",
                                            "User-Agent": "BHS research source audit"}),
                     timeout=15) as response:
            result["http_status"] = response.status
            result["content_type"] = response.headers.get_content_type()
            body = response.read(MAX_METADATA + 1)
        if len(body) > MAX_METADATA:
            result["status"] = "METADATA_LIMIT_EXCEEDED"
            return result
        try:
            obj = json.loads(body)
        except (UnicodeError, ValueError):
            result["status"] = "NOT_JSON"
            return result
        result["status"] = "JSON_RESPONSE"
        result["root_type"] = type(obj).__name__
        if isinstance(obj, dict):
            result["root_keys"] = sorted(obj)
            for key in ("id", "version"):
                value = obj.get(key)
                if isinstance(value, (str, int)) and not isinstance(value, bool):
                    result[key] = value
        elif isinstance(obj, list):
            result["entry_count"] = len(obj)
        return result
    except HTTPError as exc:
        result.update(status="HTTP_ERROR", http_status=exc.code)
    except (URLError, OSError) as exc:
        result.update(status="NETWORK_ERROR", error_class=type(exc).__name__)
    return result


def inspect_local(directory):
    """Check three local copies without implying publisher authentication."""
    directory = Path(directory)
    if not directory.is_dir():
        raise ValueError("A local directory is required")
    records = []
    for name in sorted(EXPECTED):
        path = directory / name
        if not path.is_file() or path.is_symlink():
            raise ValueError("Expected ordinary workbook missing")
        with path.open("rb") as stream:
            payload = stream.read(LIMIT + 1)
        if len(payload) > LIMIT:
            raise ValueError("Workbook exceeds intake limit")
        record = inspect_workbook(name, payload)
        record["publisher_checksum_matched"] = False
        records.append(record)
    return {"doi_claimed": "10.17632/4342867j9g.1",
            "status": "LOCAL_WORKBOOK_STRUCTURE_ONLY",
            "source_authenticity_verified": False,
            "historical_prechoice_access_verified": False,
            "physical_calibration_allowed": False,
            "workbooks": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--local", type=Path)
    args = parser.parse_args()
    if args.local is None:
        result = {"status": "PUBLIC_ENDPOINT_DIAGNOSTICS_ONLY",
                  "endpoints": {k: probe(v) for k, v in ENDPOINTS.items()},
                  "publisher_workbooks_retrieved": 0,
                  "physical_calibration_allowed": False}
    else:
        result = inspect_local(args.local)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
