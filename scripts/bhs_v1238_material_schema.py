"""Pinned UCSD material archive documentation and CSV schema intake."""
import hashlib,io,zipfile,json,csv,collections
from scripts.bhs_v1231_figshare_inventory import read_bounded
URL="https://zenodo.org/records/22087404/files/archive.zip?download=1"
SIZE=11959958
SHA="087fb4647344d07833f542475c71cb0c4d64b1f62b59cb44435cc1ad5cc99d46"

def inspect(raw):
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=[m.filename for m in z.infolist() if not m.is_dir()]
        if len(names)!=len(set(names)):raise ValueError("Duplicate member")
        docs={}
        schemas=collections.defaultdict(list)
        groups=collections.Counter()
        for name in names:
            if name.lower().endswith((".md",".txt")):
                if z.getinfo(name).file_size>100000:raise ValueError("Documentation too large")
                docs[name]=z.read(name).decode("utf-8-sig")
            if name.endswith(".csv"):
                parts=name.split("/")
                if len(parts)!=5 or parts[:2]!=["experimental","data"]:raise ValueError("Unexpected source path")
                with z.open(name) as stream:
                    line=stream.readline(65537)
                if len(line)>65536:raise ValueError("Header too large")
                fields=next(csv.reader([line.decode("utf-8-sig").strip()]))
                schemas[(parts[2],tuple(fields))].append(name)
                groups[(parts[2],parts[3])]+=1
        return {"sha256":SHA,"documentation":docs,"schema_groups":[{"type":k[0],"fields":k[1],"count":len(v),"example_path":v[0]} for k,v in sorted(schemas.items())],"source_group_counts":[{"type":k[0],"nominal_section":k[1],"count":v} for k,v in sorted(groups.items())],"numeric_rows_inspected":False}
if __name__=="__main__":
    print(json.dumps(inspect(read_bounded(URL,SIZE)),indent=2))
