"""Equal-cost retrospective optical acquisition replay; no future target access."""
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import TRIALS,SERIES
from scripts.bhs_v1235_spatial import parse,curvature,paired_indices
from scripts.bhs_v1236_gauge import gauge
from scripts.bhs_v1237_challenge import prior_index
BLOCKS=(4,8,16)
SEEDS=tuple(range(30))

def collect(z,t):
    if SERIES+t+"_TEST_R.dic" not in z.namelist():return None
    a,x,y,_=parse(z,t+"_TEST_L");b,u,v,_=parse(z,t+"_TEST_R")
    l,r=gauge(z,t,"L"),gauge(z,t,"R")
    rows=[]
    for i,j in paired_indices(a,b):
        if abs(a[i,1]-b[j,1])>100 or abs(a[i,2]-b[j,2])>100000:continue
        c,d=curvature(x[i],y[i],150.),curvature(u[j],v[j],150.)
        if c is None or d is None:continue
        k=prior_index(l[:,0],a[i,0]);m=prior_index(r[:,0],a[i,0])
        if k is None or m is None:continue
        left,right=l[k],r[m]
        if not np.isfinite(left).all() or not np.isfinite(right).all() or abs(left[1]-right[1])>1.:continue
        g=np.r_[left[2:],right[2:]]
        rows.append((max(a[i,0],b[j,0]),(left[1]+right[1])/2,
                     abs((g[0]-g[1])-(g[2]-g[3])),abs((g[0]+g[1]-g[2]-g[3])/2),
                     abs(c-d)*1000))
    q=np.asarray(rows)
    if len(q)<3 or np.any(np.diff(q[:,0])<=0):raise ValueError("Insufficient eligible frames")
    return q

def thresholds(train,block):
    # Only gauge/actuator inputs from other thickness, no target used.
    lag=max(1,block//2)
    drifts=np.concatenate([np.abs(q[lag:,1:4]-q[:-lag,1:4]) for q in train if len(q)>lag])
    return np.maximum(np.quantile(drifts,.75,axis=0),1e-12)

def replay(q,block,scale,policy,seed=0):
    """Shared two-frame warmup then exactly one query per block."""
    n=len(q); rng=np.random.default_rng(seed)
    seen=[];acquired=[];errors=[];unqueried=[]
    for start in range(0,n):
        i=start
        if i<2:choose=True
        else:
            base=2+((i-2)//block)*block;end=min(n,base+block)
            if i==base:
                chosen=False
                planned=(base+(end-base-1)//2 if policy=="periodic_middle" else end-1)
                if policy=="random":planned=int(rng.integers(base,end))
            if chosen:choose=False
            elif policy in ("periodic_middle","periodic_end","random"):choose=i==planned
            elif policy in ("gauge_trigger","displacement_trigger","joint_trigger"):
                # Difference from last acquired frame; no access to target column.
                drift=np.abs(q[i,1:4]-q[seen[-1][0],1:4])/scale
                score=(max(drift[1:]) if policy=="gauge_trigger" else drift[0] if policy=="displacement_trigger" else max(drift))
                choose=bool(score>=1 or i==end-1)
            else:raise ValueError("Unknown policy")
            if choose:chosen=True
        if choose:
            # Revealed only after action is decided.
            estimate=float(q[i,4]);seen.append((i,float(q[i,0]),estimate));acquired.append(i)
        else:
            _,t1,y1=seen[-1];_,t0,y0=seen[-2]
            estimate=max(0.,y1+(y1-y0)*(q[i,0]-t1)/(t1-t0))
            unqueried.append(i)
        errors.append(abs(estimate-q[i,4]))
    expected=2+int(np.ceil((n-2)/block))
    if len(acquired)!=expected:raise AssertionError("Unequal budget")
    err=np.asarray(errors)
    return {"queries":len(acquired),"frames":n,"mae":float(err.mean()),
            "unqueried_mae":float(err[unqueried].mean()) if unqueried else None,
            "p95_abs_error":float(np.quantile(err,.95)),"selected_indices":acquired}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        data={t:q for t in TRIALS if (q:=collect(z,t)) is not None}
    report={}
    for block in BLOCKS:
        rows=[]
        for t,q in data.items():
            scale=thresholds([v for k,v in data.items() if k[:2]!=t[:2]],block)
            methods={name:replay(q,block,scale,name) for name in ("periodic_middle","periodic_end","gauge_trigger","displacement_trigger","joint_trigger")}
            rand=[replay(q,block,scale,"random",seed) for seed in SEEDS]
            methods["random_mean"]={k:float(np.mean([r[k] for r in rand])) for k in ("mae","unqueried_mae","p95_abs_error","queries","frames")}
            methods["random_mean"]["seed_count"]=len(SEEDS)
            rows.append({"trial":t,"training_thickness":sorted({k[:2] for k in data if k[:2]!=t[:2]}),
                         "methods":methods})
        macro={m:float(np.mean([r["methods"][m]["mae"] for r in rows])) for m in rows[0]["methods"]}
        report[str(block)]={"macro_mae_per_m":macro,"trials":rows}
    result={"source_sha256":SHA,"candidate_count":sum(len(q) for q in data.values()),"results":report,
            "offline_eligible_schedule_known":True,"independent_external_validation":False,
            "actual_laboratory_cost_measured":False,"physical_action_authorized":False}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"candidate_count":result["candidate_count"],"results":{b:{"macro_mae_per_m":v["macro_mae_per_m"],"trials":[{"trial":r["trial"],"methods":{k:{f:x for f,x in m.items() if f!="selected_indices"} for k,m in r["methods"].items()}} for r in v["trials"]]} for b,v in report.items()}},indent=2))
if __name__=="__main__":main()
