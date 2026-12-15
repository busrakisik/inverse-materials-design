"""Uniaxial nonlinear hardening challenge on pinned UCSD wall coupons."""
import argparse,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
from numba import njit
from scipy.optimize import least_squares
from scripts.bhs_v1238_material import load,fit,predict,MODELS
from scripts.bhs_v1238_material_schema import URL,SIZE,SHA,read_bounded

# AF one or two backstresses; Voce isotropic saturation optional.
# Parameters E,Y,C1,gamma1[,C2,gamma2][,Q,b].
SPECS={"af1":1,"af2":2,"af2_voce":2,"af2_fixed_E":2}
@njit
def af(e,par,n,voce):
    E,Y=par[0],par[1]
    C=par[2:2+2*n:2];g=par[3:2+2*n:2]
    Q=0.;b=0.
    if voce:Q=par[-2];b=par[-1]
    ep=0.;acc=0.;alpha=np.zeros(n);out=np.zeros(len(e))
    for i in range(len(e)):
        tr=E*(e[i]-ep);xi=tr-alpha.sum()
        f=abs(xi)-Y-Q*(1-np.exp(-b*acc))
        if f>0:
            s=1. if xi>=0 else -1.
            lo=0.;hi=f/E
            for _ in range(32):
                d=(lo+hi)*.5
                aa=0.
                for k in range(n):aa+=(alpha[k]+C[k]*s*d)/(1+g[k]*d)
                res=s*(tr-E*s*d-aa)-Y-Q*(1-np.exp(-b*(acc+d)))
                if res>0:lo=d
                else:hi=d
            d=(lo+hi)*.5
            for k in range(n):alpha[k]=(alpha[k]+C[k]*s*d)/(1+g[k]*d)
            ep+=s*d;acc+=d
        out[i]=E*(e[i]-ep)
    return out

def bounds(name):
    n=SPECS[name]
    lo=[100000.,100.];hi=[250000.,1000.]
    a=[200000.,350.];b=[140000.,450.]
    for k in range(n):
        lo.extend([0.,0.]);hi.extend([200000.,1500.])
        a.extend([10000. if k==0 else 3000.,80. if k==0 else 5.])
        b.extend([30000. if k==0 else 5000.,300. if k==0 else 25.])
    if name=="af2_voce":
        lo.extend([0.,.01]);hi.extend([500.,500.]);a.extend([30.,10.]);b.extend([100.,50.])
    return tuple(np.asarray(v,float) for v in (lo,hi,a,b))

def fit_af(train,name):
    lo,hi,a,b=bounds(name);n=SPECS[name];fixed=name=="af2_fixed_E";voce=name=="af2_voce"
    def par(q):
        if fixed:return np.r_[200000.,lo[1:]+q*(hi[1:]-lo[1:])]
        return lo+q*(hi-lo)
    def res(q):
        p=par(q)
        return np.concatenate([(af(d["e"][d["sample"]],p,n,voce)-d["s"][d["sample"]])/np.sqrt(len(d["sample"])) for d in train])
    start=[(s-lo)/(hi-lo) for s in (a,b)]
    if fixed:start=[s[1:] for s in start]
    opts=[least_squares(res,s,bounds=(0.,1.),max_nfev=100,ftol=1e-6,xtol=1e-6,gtol=1e-6) for s in start]
    best=min(opts,key=lambda o:o.cost)
    return par(best.x),{"success":bool(best.success),"nfev":int(best.nfev),"cost":float(best.cost),"starts":[{"cost":float(o.cost),"success":bool(o.success)} for o in opts]}

def metrics(d,pred):
    err=pred-d["s"];idx=d["sample"]
    return {"path":d["path"],"n":len(err),"mae_MPa":float(np.mean(abs(err))),
            "sample_mae_MPa":float(np.mean(abs(err[idx]))),"rmse_MPa":float(np.sqrt(np.mean(err**2))),
            "signed_path_work_difference_MPa":float(np.trapz(pred-d["s"],d["e"])),
            "abs_path_work_difference_MPa":float(abs(np.trapz(pred-d["s"],d["e"])))}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(URL,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        paths=sorted(n for n in z.namelist() if n.startswith("experimental/data/MC-W/") and n.endswith(".csv"))
        if len(paths)!=24:raise ValueError("Cohort mismatch")
        data=[load(z,n) for n in paths]
    folds=[]
    for held in sorted({d["group"] for d in data}):
        train=[d for d in data if d["group"]!=held];test=[d for d in data if d["group"]==held]
        models={}
        for name in ("linear_kinematic",*SPECS):
            if name=="linear_kinematic":
                par,info=fit(train,name)
                rows=[metrics(d,predict(d["e"],par,MODELS.index(name))) for d in test]
            else:
                par,info=fit_af(train,name)
                rows=[metrics(d,af(d["e"],par,SPECS[name],name=="af2_voce")) for d in test]
            models[name]={"parameters":par.tolist(),"fit":info,"specimens":rows,"macro_mae_MPa":float(np.mean([v["mae_MPa"] for v in rows]))}
        folds.append({"held":held,"models":models})
    names=("linear_kinematic",*SPECS)
    macro={m:{k:float(np.mean([v[k] for f in folds for v in f["models"][m]["specimens"]])) for k in ("mae_MPa","sample_mae_MPa","rmse_MPa","abs_path_work_difference_MPa")} for m in names}
    result={"source_sha256":SHA,"specimen_count":len(data),"row_count":sum(len(d["e"]) for d in data),"macro":macro,"folds":folds,"same_cohort_development":True,"cm2_compared":False,"independent_validation":False}
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"macro":macro,"specimen_count":len(data),"row_count":result["row_count"],"folds":[{"held":f["held"],"models":{m:{"parameters":v["parameters"],"fit":v["fit"],"macro_mae_MPa":v["macro_mae_MPa"]} for m,v in f["models"].items()}} for f in folds]},indent=2))
if __name__=="__main__":main()
