"""First-frame mapping diagnostics only; no phase outcomes."""
import hashlib,io,zipfile,json
import numpy as np
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import SERIES,ROOT,TRIALS
def main():
    raw=read_bounded(SOURCE,SIZE)
    if hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        code=z.read(ROOT+"test_sim_object.m").decode("utf-8-sig").splitlines()
        print("\n".join(f"{i+1}: {code[i]}" for i in range(110,187)))
        rows=[]
        for t in TRIALS:
            for side in "LR":
                name=SERIES+t+"_TEST_"+side+".dic"
                if name not in z.namelist():continue
                with z.open(name) as f:
                    for _ in range(17):f.readline()
                    a=np.fromstring(f.readline().decode(),sep=" ")
                n=(len(a)-3)//2
                row={"trial":t,"side":side,"n":n}
                for label,v in (("z",a[3:3+n]),("y",a[3+n:])):
                    row[label]={"first":float(v[0]),"last":float(v[-1]),"min":float(np.min(v)),"max":float(np.max(v)),"min_step":float(np.min(np.diff(v))),"max_step":float(np.max(np.diff(v))),"first_five":v[:5].tolist()}
                rows.append(row)
        print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
