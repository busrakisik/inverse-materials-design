"""Inspect only documented text headers and author processing definitions."""
import io, hashlib, zipfile, json
from scripts.bhs_v1232_origin_inventory import SOURCE, SIZE, SHA, read_bounded
from scripts.bhs_v1232_trial_crosswalk import SERIES, ROOT, TRIALS, MODELS

def main():
    raw=read_bounded(SOURCE,SIZE)
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        headers={}
        for key in [t+"_TEST_"+s for t in TRIALS for s in "LR"]+[m+"_SIM_S" for m in MODELS]:
            for ext in ("st","dic"):
                name=SERIES+key+"."+ext
                if name not in z.namelist():
                    continue
                with z.open(name) as f:
                    headers[key+"."+ext]=[f.readline().decode("utf-8-sig").strip() for _ in range(17)]
        scripts={}
        for name in ("test_sim_object.m","process_st_dic_files.m","comparison_figures.m"):
            lines=z.read(ROOT+name).decode("utf-8-sig").splitlines()
            scripts[name]=[f"{i}: {s}" for i,s in enumerate(lines,1)
                           if any(k in s.lower() for k in ("raw.","rawst","force","moment","displ","curv","time","interp","obj.phi","obj.m","obj.f","obj.d","ntfail","tname"))]
        print(json.dumps({"headers":headers,"author_definitions":scripts},indent=2))
if __name__=="__main__":
    main()
