"""Descriptive matched-loading comparison of the pinned author series."""
import hashlib, io, json, zipfile, argparse
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import SERIES,TRIALS

# One-based indices transcribed from source process_st_dic_files.m lines 25–43.
EVENTS={"T3S1":682,"T3S2":692,"T3S3":690,"T4S1":811,"T4S2":808,
        "T4S3":808,"T5S3":950,"T3SS":603,"T4SS":712,"T5SS":844}
EXPECTED_MIN={"T3S1":112.905,"T3S2":113.233,"T3S3":113.257,"T4S1":134.403,
              "T4S2":134.338,"T4S3":134.026,"T5S3":155.905,
              "T3SS":86,"T4SS":113,"T5SS":155.583}

def series(z,key):
    name=SERIES+key+".dic"
    with z.open(name) as f:
        h=[f.readline().decode("utf-8-sig").strip() for _ in range(17)]
        fields=h[-1].lstrip("%").split()
        if fields[:3]!=["t","F","M"] or (len(fields)-3)%2:
            raise ValueError("Unexpected optical schema")
        n=(len(fields)-3)//2
        if fields[3:3+n]!=[f"z{i}" for i in range(1,n+1)] or fields[3+n:]!=[f"y{i}" for i in range(1,n+1)]:
            raise ValueError("Unexpected coordinate order")
        arr=np.loadtxt(f,usecols=(0,1,2,3+n),ndmin=2)
    if not np.isfinite(arr).all() or len(arr)<3 or not (np.diff(arr[:,0])>0).all():
        raise ValueError("Nonfinite or nonmonotone signal")
    return arr

def event(s,key):
    i=EVENTS[key]-1
    if i>=len(s):
        raise ValueError("Source event outside record")
    t=float(s[i,0]/60)
    if abs(t-EXPECTED_MIN[key])>0.6:
        raise ValueError(f"Source event time mismatch: {key}, {t}")
    return {"index_one_based":i+1,"time_min":t,"force_kN":float(s[i,1]/1000),
            "moment_kNm":float(s[i,2]/1e6),"displacement_mm":float(s[i,3])}

def turns(s):
    d=s[:,3]
    # Resolved extrema only; 2 mm prominence excludes small oscillations.
    idx=np.sort(np.r_[find_peaks(d,prominence=2)[0],find_peaks(-d,prominence=2)[0]])
    return np.r_[0,idx,len(d)-1]

def branch(s,i,j):
    v=s[i:j+1]
    if len(v)<3: return None
    sign=np.sign(v[-1,3]-v[0,3])
    if sign==0: return None
    x=sign*v[:,3]
    # Reject nonmonotone paths with reversal greater than 0.5 mm.
    if np.max(np.maximum.accumulate(x)-x)>0.5: return None
    # Sort only within an accepted nearly monotone branch; collapse equal abscissae.
    order=np.argsort(x,kind="stable")
    x,indices=np.unique(x[order],return_index=True)
    values=v[order[indices],1:3]
    if len(x)<2: return None
    return sign,x,values

def compare(test,sim,test_event,sim_event):
    a,b=turns(test),turns(sim)
    rows=[]; skipped={}
    peak=float(np.max(np.abs(test[:,2])))
    if peak<=0: raise ValueError("Zero peak moment")
    # Do not re-synchronize after a mismatch: later branch indices may refer to different cycles.
    for k in range(min(len(a),len(b))-1):
        ta,tb=a[k:k+2]; sa,sb=b[k:k+2]
        u,v=branch(test,ta,tb),branch(sim,sa,sb)
        if u is None or v is None or u[0]!=v[0]:
            skipped["branch_identity_or_monotonicity"]=int(k+1); break
        _,x,y=u; _,q,w=v
        if max(abs(x[0]-q[0]),abs(x[-1]-q[-1]))>max(2.0,0.10*max(x[-1]-x[0],q[-1]-q[0])):
            skipped["endpoint_mismatch"]=int(k+1); break
        low,high=max(x[0],q[0]),min(x[-1],q[-1])
        if high-low<1 or (high-low)/max(x[-1]-x[0],q[-1]-q[0])<.8:
            skipped["insufficient_common_displacement"]=int(k+1); break
        grid=np.linspace(low,high,21)
        mt=np.interp(grid,x,y[:,1]); ms=np.interp(grid,q,w[:,1])
        ft=np.interp(grid,x,y[:,0]); fs=np.interp(grid,q,w[:,0])
        if tb<test_event and sb<sim_event: phase="BOTH_BEFORE_SOURCE_EVENT"
        elif ta>=test_event and sa>=sim_event: phase="BOTH_AFTER_SOURCE_EVENT"
        else: phase="EVENT_CROSSING_OR_DIFFERENT_STAGE"
        rows.append({"branch":int(k+1),"phase":phase,"test_time_min":[float(test[ta,0]/60),float(test[tb,0]/60)],
                     "sim_time_min":[float(sim[sa,0]/60),float(sim[sb,0]/60)],
                     "moment_mae_kNm":float(np.mean(np.abs(ms-mt))/1e6),
                     "moment_mae_pct_test_peak":float(100*np.mean(np.abs(ms-mt))/peak),
                     "force_mae_kN":float(np.mean(np.abs(fs-ft))/1000)})
    phases={}
    for ph in ("BOTH_BEFORE_SOURCE_EVENT","EVENT_CROSSING_OR_DIFFERENT_STAGE","BOTH_AFTER_SOURCE_EVENT"):
        vals=[r["moment_mae_pct_test_peak"] for r in rows if r["phase"]==ph]
        phases[ph]={"branches":len(vals),"mean_branch_mae_pct_test_peak":float(np.mean(vals)) if vals else None}
    return {"matched_branches":len(rows),"test_branches":len(a)-1,"sim_branches":len(b)-1,
            "stop_reason":skipped,"phases":phases,"branch_metrics":rows,
            "test_peak_moment_kNm":peak/1e6,"sim_peak_moment_kNm":float(np.max(np.abs(sim[:,2]))/1e6)}

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--out",type=Path,required=True);args=parser.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA: raise ValueError("Pinned source mismatch")
    out=[]
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for t in TRIALS:
            m=t[:2]+"SS"
            # Left is fixed primary, so all seven trials including T5S3 use one side consistently.
            test=series(z,t+"_TEST_L");sim=series(z,m+"_SIM_S")
            e=event(test,t); f=event(sim,m)
            row={"trial":t,"model":m,"test_event":e,"model_event":f,
                 "model_minus_test_event_min":f["time_min"]-e["time_min"],
                 "comparison":compare(test,sim,EVENTS[t]-1,EVENTS[m]-1)}
            # Secondary independent-side file is a within-trial sensitivity, not a replicate.
            if SERIES+t+"_TEST_R.dic" in z.namelist():
                right=series(z,t+"_TEST_R")
                row["right_event"]=event(right,t)
                row["right_comparison"]=compare(right,sim,EVENTS[t]-1,EVENTS[m]-1)
            out.append(row)
    result={"source_sha256":SHA,"trial_count":len(out),"model_count":3,"primary_side":"L",
            "source_event_not_independent_mechanism":True,"independent_holdout":False,
            "historical_prechoice_verified":False,"trials":out}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__": main()
