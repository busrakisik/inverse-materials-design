"""Independent material-coupon source inventory; no outcome access."""
import hashlib,io,json,zipfile,argparse
from pathlib import Path,PurePosixPath
from scripts.bhs_v1231_figshare_inventory import read_bounded
RECORD=22087404
DOI="10.5281/zenodo.22087404"
EXPECTED_MD5="0208d14ad7266a0826ddda590a44352d"

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    out={"doi":DOI,"status":"UNVERIFIED","numeric_outcomes_inspected":False,"same_physical_family":False}
    try:
        obj=json.loads(read_bounded("https://zenodo.org/api/records/"+str(RECORD),2*1024*1024))
        meta=obj["metadata"]
        if obj["id"]!=RECORD or (obj.get("doi") or meta.get("doi"))!=DOI:raise ValueError("Identity mismatch")
        lic=meta.get("license") or {}
        out["license"]=lic;out["title"]=meta.get("title");out["publication_date"]=meta.get("publication_date")
        out["creators"]=[c.get("name") for c in meta.get("creators",[])]
        fs=[f for f in obj["files"] if f["key"]=="archive.zip"]
        if len(fs)!=1:raise ValueError("Archive identity mismatch")
        f=fs[0];size=f["size"]
        out["listed_bytes"]=size;out["listed_checksum"]=f["checksum"]
        out["status"]="METADATA_VERIFIED"
        if not isinstance(lic,dict) or lic.get("id","").lower() not in ("cc-by-4.0","cc0-1.0","cc-by-sa-4.0"):
            raise ValueError("Reuse rights require review")
        if f["checksum"]!="md5:"+EXPECTED_MD5 or not 0<size<=20*1024*1024:
            raise ValueError("Pinned archive inventory mismatch")
        raw=read_bounded("https://zenodo.org/records/"+str(RECORD)+"/files/archive.zip?download=1",size)
        if len(raw)!=size or hashlib.md5(raw).hexdigest()!=EXPECTED_MD5:raise ValueError("Publisher checksum mismatch")
        out["sha256"]=hashlib.sha256(raw).hexdigest()
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            names=[m.filename for m in z.infolist() if not m.is_dir()]
            if len(set(names))!=len(names) or any(PurePosixPath(n).is_absolute() or ".." in PurePosixPath(n).parts for n in names):raise ValueError("Unsafe archive path")
            suffixes={}
            for n in names:
                ext=PurePosixPath(n).suffix.lower() or "(none)"
                suffixes[ext]=suffixes.get(ext,0)+1
            out["file_count"]=len(names);out["extensions"]=suffixes
            out["inventory"]=[{"path":m.filename,"bytes":m.file_size} for m in z.infolist() if not m.is_dir()]
        out["status"]="CHECKSUM_MATCHED_INVENTORY"
    except Exception as e:
        out["error_class"]=type(e).__name__
        if isinstance(e,ValueError):out["reason"]=str(e)
        if hasattr(e,"code"):out["http_status"]=e.code
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    print(json.dumps(out,indent=2,sort_keys=True))
    if out["status"]!="CHECKSUM_MATCHED_INVENTORY":raise SystemExit(1)
if __name__=="__main__":main()
