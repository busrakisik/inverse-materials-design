"""Inspect the pinned archive's paths and author routing code, not measurements."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile
from scripts.bhs_v1231_figshare_inventory import read_bounded

SOURCE = "https://api.figshare.com/v2/file/download/43144126"
SIZE = 66702726
SHA = "c3876fceed4cb9752ecc6c474d9e48e04ca03d5d03f35371de636a20148846cc"
MD5 = "e64b1578cad03aff81fa4b9280d25a42"


def inspect(raw):
    if len(raw) != SIZE or hashlib.sha256(raw).hexdigest() != SHA or hashlib.md5(raw).hexdigest() != MD5:
        raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        members = z.infolist()
        seen = set()
        paths = []
        routing = []
        for member in members:
            name = member.filename
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or "\\" in name or name in seen:
                raise ValueError("Unsafe or duplicate member")
            seen.add(name)
            if member.is_dir():
                continue
            suffix = path.suffix.lower()
            paths.append({"path":name,"bytes":member.file_size,"extension":suffix})
            if suffix == ".m":
                if member.file_size > 256*1024:
                    raise ValueError("Author script exceeds inspection limit")
                text = z.read(member).decode("utf-8-sig", errors="strict")
                # Preserve only source line references and routing cues, not the full script.
                cues = []
                for i,line in enumerate(text.splitlines(),1):
                    low = line.lower()
                    if any(s in low for s in ("filename","file_name","fopen","importdata","readtable","load(",".st",".dic","simul","experiment","specimen","testname","test_name","dir(","legend")):
                        cues.append({"line":i,"text":line.strip()[:300]})
                routing.append({"path":name,"sha256":hashlib.sha256(text.encode()).hexdigest(),"cues":cues[:150]})
        return {"source_sha256":SHA,"member_count":len(members),"files":paths,
                "author_routing_cues":routing,"numeric_outcomes_inspected":False,
                "physical_calibration_allowed":False}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    result=inspect(read_bounded(SOURCE,SIZE))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
