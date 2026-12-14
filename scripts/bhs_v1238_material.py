"""Uniaxial constitutive benchmarks on UCSD wall coupons; disjoint section folds."""
import argparse,csv,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
from numba import njit
from scipy.optimize import least_squares
from scripts.bhs_v1238_material_schema import URL,SIZE,SHA,read_bounded
KSIMPA=6.894757293168
MODELS=("elastic","perfect_plastic","linear_isotropic","linear_kinematic","linear_combined","voce_kinematic")
BOUNDS={
 "elastic":([100000.],[250000.],[200000.]),
 "perfect_plastic":([100000.,100.],[250000.,1000.],[200000.,400.]),
 "linear_isotropic":([100000.,100.,0.],[250000.,1000.,30000.],[200000.,400.,1500.]),
 "linear_kinematic":([100000.,100.,0.],[250000.,1000.,30000.],[200000.,400.,1500.]),
 "linear_combined":([100000.,100.,0.,0.],[250000.,1000.,30000.,30000.],[200000.,400.,750.,750.]),
 "voce_kinematic":([100000.,100.,0.,0.,.01],[250000.,1000.,30000.,1000.,500.],[200000.,400.,1500.,100.,10.])
}

@njit
def predict(e,pars,kind):
    E=pars[0]; out=np.zeros(len(e))
    if kind==0:return E*e
    Y=pars[1];Hi=0.;Hk=0.;Q=0.;rate=0.
    if kind==2:Hi=pars[2]
    if kind==3:Hk=pars[2]
    if kind==4:Hi=pars[2];Hk=pars[3]
    if kind==5:Hk=pars[2];Q=pars[3];rate=pars[4]
    ep=0.;alpha=0.;acc=0.
    for i in range(len(e)):
        tr=E*(e[i]-ep);xi=tr-alpha
        strength=Y+Hi*acc+Q*(1-np.exp(-rate*acc))
        f=abs(xi)-strength
        if f>0:
            s=1. if xi>=0 else -1.
            if kind==5:
                lo=0.;hi=f/(E+Hk)
                for _ in range(28):
                    mid=(lo+hi)*.5
                    res=abs(xi)-(E+Hk)*mid-Y-Q*(1-np.exp(-rate*(acc+mid)))
                    if res>0:lo=mid
                    else:hi=mid
                dp=(lo+hi)*.5
            else:dp=f/(E+Hi+Hk)
            ep+=s*dp;alpha+=Hk*s*dp;acc+=dp
        out[i]=E*(e[i]-ep)
    return out

def ramp_sample(r):
    cuts=np.r_[0,np.flatnonzero(np.diff(r)!=0)+1,len(r)]
    return np.unique(np.concatenate([np.linspace(a,b-1,min(24,b-a)).round().astype(int) for a,b in zip(cuts[:-1],cuts[1:])]))

def load(z,path):
    with z.open(path) as f:
        reader=csv.reader(io.TextIOWrapper(f,encoding="utf-8-sig"))
        if next(reader)!=["t(s)","etrue","strue(ksi)","r"]:raise ValueError("Unexpected schema")
        a=np.array([[float(v) for v in row] for row in reader if row],float)
    if a.ndim!=2 or a.shape[1]!=4 or len(a)<3 or not np.isfinite(a).all():raise ValueError("Invalid numeric record")
    if np.any(np.diff(a[:,0])<0) or np.any(a[:,3]<0) or np.any(a[:,3]!=np.floor(a[:,3])) or np.any(np.diff(a[:,3])<0):raise ValueError("Unordered clock or ramp")
    e=a[:,1]-a[0,1];s=(a[:,2]-a[0,2])*KSIMPA
    idx=ramp_sample(a[:,3])
    return {"path":path,"group":path.split("/")[3],"e":e,"s":s,"sample":idx,"ramps":len(np.unique(a[:,3])),"initial_strain":float(a[0,1]),"initial_stress_MPa":float(a[0,2]*KSIMPA)}

def fit(train,name):
    kind=MODELS.index(name)
    lo,hi,start=map(np.array,BOUNDS[name])
    def residual(q):
        pars=lo+q*(hi-lo)
        # equal specimen influence; loss expressed in MPa
        return np.concatenate([(predict(d["e"][d["sample"]],pars,kind)-d["s"][d["sample"]])/np.sqrt(len(d["sample"])) for d in train])
    q=(start-lo)/(hi-lo)
    candidates=[q,np.clip(q*.65+.12,0.00001,.99999)]
    opts=[least_squares(residual,init,bounds=(0.,1.),max_nfev=120,ftol=1e-6,xtol=1e-6,gtol=1e-6) for init in candidates]
    opt=min(opts,key=lambda o:o.cost)
    return lo+opt.x*(hi-lo),{"success":bool(opt.success),"nfev":int(opt.nfev),"train_cost":float(opt.cost),"both_starts_success":all(o.success for o in opts)}

def evaluate(data):
    folds=[]
    for held in sorted({d["group"] for d in data}):
        train=[d for d in data if d["group"]!=held];test=[d for d in data if d["group"]==held]
        models={}
        for name in MODELS:
            pars,fit_info=fit(train,name)
            rows=[]
            for d in test:
                pred=predict(d["e"],pars,MODELS.index(name))
                err=np.abs(pred-d["s"])
                rows.append({"path":d["path"],"n":len(err),"full_mae_MPa":float(err.mean()),"ramp_sample_mae_MPa":float(err[d["sample"]].mean()),"rmse_MPa":float(np.sqrt(np.mean(err**2)))})
            models[name]={"parameters":pars.tolist(),"fit":fit_info,"specimens":rows,"macro_full_mae_MPa":float(np.mean([x["full_mae_MPa"] for x in rows])),"macro_ramp_mae_MPa":float(np.mean([x["ramp_sample_mae_MPa"] for x in rows]))}
        folds.append({"held":held,"training_groups":sorted({d["group"] for d in train}),"models":models})
    return folds

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(URL,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        paths=sorted(n for n in z.namelist() if n.startswith("experimental/data/MC-W/") and n.endswith(".csv"))
        if len(paths)!=24:raise ValueError("Wall cohort mismatch")
        data=[load(z,path) for path in paths]
    folds=evaluate(data)
    macro={name:float(np.mean([v["full_mae_MPa"] for f in folds for v in f["models"][name]["specimens"]])) for name in MODELS}
    macro_ramp={name:float(np.mean([v["ramp_sample_mae_MPa"] for f in folds for v in f["models"][name]["specimens"]])) for name in MODELS}
    out={"source_sha256":SHA,"specimens":len(data),"rows":sum(len(d["e"]) for d in data),"cohort":[{"path":d["path"],"n":len(d["e"]),"sample_n":len(d["sample"]),"ramps":d["ramps"],"initial_strain":d["initial_strain"],"initial_stress_MPa":d["initial_stress_MPa"]} for d in data],"folds":folds,"macro_full_mae_MPa":macro,"macro_ramp_mae_MPa":macro_ramp,"independent_material_batches_verified":False,"published_cm2_compared":False,"prospective_policy_evaluated":False}
    args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"specimens":out["specimens"],"rows":out["rows"],"cohort":out["cohort"],"macro_full_mae_MPa":macro,"macro_ramp_mae_MPa":macro_ramp,"folds":[{"held":f["held"],"models":{k:{q:v[q] for q in ("parameters","fit","macro_full_mae_MPa","macro_ramp_mae_MPa")} for k,v in f["models"].items()}} for f in folds]},indent=2))
if __name__=="__main__":main()
