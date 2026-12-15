"""Fixed-parameter strain-grid sensitivity; not model calibration."""
import argparse,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
from numba import njit
from scripts.bhs_v1239_nonlinear import af
from scripts.bhs_v1238_material import load
from scripts.bhs_v1238_material_schema import URL,SIZE,SHA,read_bounded

@njit
def exact_backstress(e,par,n,voce):
    """Analytic AF evolution over a constant plastic-flow-direction increment.
    A strain interval is treated as monotone; unrecorded reversals are not inferred.
    """
    E,Y=par[0],par[1];C=par[2:2+2*n:2];g=par[3:2+2*n:2]
    Q=par[-2] if voce else 0.;b=par[-1] if voce else 0.
    ep=0.;acc=0.;alpha=np.zeros(n);out=np.zeros(len(e))
    for i in range(len(e)):
        tr=E*(e[i]-ep);xi=tr-alpha.sum()
        f=abs(xi)-Y-Q*(-np.expm1(-b*acc))
        if f>0.:
            s=1. if xi>=0 else -1.
            lo=0.;hi=f/E
            for _ in range(40):
                d=(lo+hi)*.5;aa=0.
                for k in range(n):
                    if g[k]<1e-12:aa+=alpha[k]+C[k]*s*d
                    else:
                        m=-np.expm1(-g[k]*d)
                        aa+=alpha[k]*(1.-m)+(C[k]*s/g[k])*m
                res=s*(tr-E*s*d-aa)-Y-Q*(-np.expm1(-b*(acc+d)))
                if res>0:lo=d
                else:hi=d
            d=(lo+hi)*.5
            for k in range(n):
                if g[k]<1e-12:alpha[k]+=C[k]*s*d
                else:
                    m=-np.expm1(-g[k]*d)
                    alpha[k]=alpha[k]*(1.-m)+(C[k]*s/g[k])*m
            ep+=s*d;acc+=d
        out[i]=E*(e[i]-ep)
    return out

# Chosen fixed reference cases from the two predeclared optimizer starts;
# these are not fitted properties or engineering recommendations.
CASES={"af1_start":(1,False,[200000.,350.,10000.,80.]),
       "af2_start":(2,False,[200000.,350.,10000.,80.,3000.,5.]),
       "af2_voce_start":(2,True,[140000.,450.,30000.,300.,5000.,25.,100.,50.])}

def audit(d,par,n,voce):
    e=d["e"];idx=d["sample"];p=np.asarray(par)
    be_full=af(e,p,n,voce)[idx]
    be_sparse=af(e[idx],p,n,voce)
    ex_full=exact_backstress(e,p,n,voce)[idx]
    ex_sparse=exact_backstress(e[idx],p,n,voce)
    return {"path":d["path"],"samples":len(idx),"full_rows":len(e),
        "be_sampling_mae_MPa":float(np.mean(abs(be_full-be_sparse))),
        "exact_sampling_mae_MPa":float(np.mean(abs(ex_full-ex_sparse))),
        "full_integrator_disagreement_MPa":float(np.mean(abs(be_full-ex_full))),
        "sparse_integrator_disagreement_MPa":float(np.mean(abs(be_sparse-ex_sparse)))}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(URL,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        paths=sorted(n for n in z.namelist() if n.startswith("experimental/data/MC-W/") and n.endswith(".csv"))
        if len(paths)!=24:raise ValueError("Cohort mismatch")
        data=[load(z,n) for n in paths]
    out={}
    for name,(n,v,p) in CASES.items():
        rows=[audit(d,p,n,v) for d in data]
        keys=[k for k in rows[0] if k.endswith("_MPa")]
        out[name]={"macro":{k:float(np.mean([r[k] for r in rows])) for k in keys},"specimens":rows}
    report={"source_sha256":SHA,"fixed_unfitted_parameters":True,"specimens":len(data),"cases":out,"independent_validation":False}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"specimens":len(data),"macro":{k:v["macro"] for k,v in out.items()}},indent=2))
if __name__=="__main__":main()
