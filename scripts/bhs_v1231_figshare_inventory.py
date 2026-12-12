"""Version-pinned inventory of a separate cyclic-bending source."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
import zipfile
import io

URI = "https://api.figshare.com/v2/articles/24560773/versions/1"
DOI = "10.6084/m9.figshare.24560773.v1"
MAX_FILE = 70 * 1024 * 1024
MAX_TOTAL = 72 * 1024 * 1024
PINNED = {43144132: (1704848, 'f4bec776de2b54d861e515dd18f2a0f4'),
          43144126: (66702726, 'e64b1578cad03aff81fa4b9280d25a42')}


def read_bounded(url, limit):
    if urlparse(url).scheme != "https":
        raise ValueError("HTTPS required")
    with urlopen(Request(url, headers={"User-Agent": "BHS research source audit"}), timeout=30) as response:
        if urlparse(response.geturl()).scheme != "https":
            raise ValueError("HTTPS redirect required")
        content = response.read(limit+1)
    if len(content) > limit:
        raise ValueError("Transfer limit exceeded")
    return content


def inventory(obj, rights_verified=False):
    if obj.get("id") != 24560773 or obj.get("version") != 1 or obj.get("doi") not in (DOI, "10.6084/m9.figshare.24560773"):
        raise ValueError("Source version mismatch")
    license_info = obj.get("license") or {}
    if license_info.get("value") != "CC BY 4.0" and not rights_verified:
        raise ValueError("Source licence mismatch")
    files = obj.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("Empty source inventory")
    records = []
    ids = set()
    for f in files:
        key = f.get("id")
        size = f.get("size")
        if type(key) is not int or key in ids or type(size) is not int or size < 1:
            raise ValueError("Invalid file identity")
        ids.add(key)
        md5 = f.get("computed_md5")
        if not isinstance(md5,str) or len(md5) != 32 or any(c not in "0123456789abcdef" for c in md5.lower()):
            raise ValueError("Publisher checksum missing")
        records.append({"id":key,"name":f["name"],"size":size,"publisher_md5":md5.lower()})
    if {r['id']: (r['size'], r['publisher_md5']) for r in records} != PINNED:
        raise ValueError('Pinned file inventory mismatch')
    return sorted(records,key=lambda x:(x["size"],x["id"]))


def acquire(records):
    remaining = MAX_TOTAL
    out = []
    for record in records:
        entry = dict(record)
        if record["size"] > min(MAX_FILE,remaining):
            entry["status"] = "DEFERRED_TRANSFER_LIMIT"
        else:
            remaining -= record["size"]
            try:
                raw = read_bounded("https://api.figshare.com/v2/file/download/"+str(record["id"]), record["size"])
                if len(raw) != record["size"] or hashlib.md5(raw).hexdigest() != record["publisher_md5"]:
                    raise ValueError("Publisher checksum or size mismatch")
                entry.update(status="PUBLISHER_CHECKSUM_MATCHED",sha256=hashlib.sha256(raw).hexdigest())
                if zipfile.is_zipfile(io.BytesIO(raw)):
                    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                        members=archive.infolist()
                        entry["archive_member_count"]=len(members)
                        suffixes={}
                        for member in members:
                            if not member.is_dir():
                                suffix=Path(member.filename).suffix.lower() or "(none)"
                                suffixes[suffix]=suffixes.get(suffix,0)+1
                        entry["archive_extension_counts"]=suffixes
            except Exception as exc:
                entry.update(status="TRANSFER_OR_STRUCTURE_UNVERIFIED",error_class=type(exc).__name__)
        out.append(entry)
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    report={"doi":DOI,"source_family":"CYCLIC_BENDING_CIRCULAR_HOLLOW_SECTIONS",
            "status":"SOURCE_INVENTORY_UNVERIFIED","files":[],
            "physical_measurements_inspected":False,"physical_calibration_allowed":False}
    try:
        obj=json.loads(read_bounded(URI,2*1024*1024))
        report["observed_identity"]={k:obj.get(k) for k in ("id","version","doi","license")}
        report["listed_file_count"]=len(obj.get("files") or [])
        rights_verified=False
        if not (obj.get("license") or {}).get("value"):
            # A missing version-endpoint licence must be checked against the exact DOI registry record.
            try:
                registry=json.loads(read_bounded("https://api.datacite.org/dois/"+DOI,2*1024*1024))
                attrs=registry["data"]["attributes"]
                rights=attrs.get("rightsList") or []
                report["registry_rights"]=rights
                rights_verified=(attrs.get("doi","").lower()==DOI and
                    any((x.get("rightsUri") or "").rstrip("/").lower() in
                        ("https://creativecommons.org/licenses/by/4.0","http://creativecommons.org/licenses/by/4.0",
                         "https://creativecommons.org/licenses/by/4.0/legalcode","http://creativecommons.org/licenses/by/4.0/legalcode")
                        for x in rights))
            except Exception as exc:
                report["registry_error_class"]=type(exc).__name__
        report["registry_version_rights_verified"]=rights_verified
        records=inventory(obj,rights_verified)
        report["status"]="VERSIONED_INVENTORY_VERIFIED"
        report["files"]=acquire(records)
    except Exception as exc:
        report["error_class"]=type(exc).__name__
        if isinstance(exc, ValueError) and str(exc) in {"Source version mismatch","Source licence mismatch","Empty source inventory","Invalid file identity","Publisher checksum missing"}:
            report["failure_reason"]=str(exc)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))
    if report["status"]!="VERSIONED_INVENTORY_VERIFIED":
        raise SystemExit(1)


if __name__=="__main__":
    main()
