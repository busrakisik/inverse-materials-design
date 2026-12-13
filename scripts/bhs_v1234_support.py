"""Retrospective common-support audit, not causal attribution."""
import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from scripts.bhs_v1233_compare import series, compare, turns, EVENTS
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import TRIALS,SERIES

BEFORE="BOTH_BEFORE_SOURCE_EVENT"
AFTER="BOTH_AFTER_SOURCE_EVENT"
CROSS="EVENT_CROSSING_OR_DIFFERENT_STAGE"
TOLERANCES=(1.,2.,3.,5.)

def annotate(test,sim,result):
    a,b=turns(test),turns(sim)
    rows=[]
    # Accumulated absolute displacement travel is a history proxy, not damage.
    travel=np.r_[0,np.cumsum(np.abs(np.diff(test[:,3])))]
    for row in result["branch_metrics"]:
        k=row["branch"]-1
        ta,tb=a[k:k+2]; sa,sb=b[k:k+2]
        t0,t1=map(float,test[[ta,tb],3])
        s0,s1=map(float,sim[[sa,sb],3])
        rows.append(dict(row,test_start_mm=t0,test_end_mm=t1,
                         model_start_mm=s0,model_end_mm=s1,
                         test_excursion_mm=abs(t1-t0),
                         cumulative_travel_mm=float(travel[ta]),
                         direction=int(np.sign(t1-t0))))
    return rows

def endpoint_distance(a,b):
    if a["direction"]!=b["direction"]:
        return float("inf")
    # Both measured and model endpoints must be similar.
    return max(abs(a[k]-b[k]) for k in ("test_start_mm","test_end_mm",
                                       "model_start_mm","model_end_mm"))

def match_phases(rows,tol,phase_a=BEFORE,phase_b=AFTER):
    left=[r for r in rows if r["phase"]==phase_a]
    right=[r for r in rows if r["phase"]==phase_b]
    if not np.isfinite(tol) or tol<=0: raise ValueError("Positive finite tolerance")
    if not left or not right:
        return {"count":0,"eligible_edges":0,"pairs":[],"mean_delta_pp":None}
    # Maximize cardinality before minimizing endpoint distance, no replacement.
    n,m=len(left),len(right)
    d=np.array([[endpoint_distance(a,b) for b in right] for a in left])
    valid=d<=tol
    penalty=(n+1)*(tol+1)
    cost=np.full((n,m+n),penalty)
    cost[:,:m]=np.where(valid,d,penalty*2)
    ii,jj=linear_sum_assignment(cost)
    pairs=[]
    for i,j in zip(ii,jj):
        if j>=m or not valid[i,j]: continue
        a,b=left[i],right[j]
        pairs.append({"earlier_branch":a["branch"],"later_branch":b["branch"],
                      "endpoint_distance_mm":float(d[i,j]),
                      "earlier_excursion_mm":a["test_excursion_mm"],
                      "later_excursion_mm":b["test_excursion_mm"],
                      "earlier_error_pct":a["moment_mae_pct_test_peak"],
                      "later_error_pct":b["moment_mae_pct_test_peak"],
                      "delta_pp":b["moment_mae_pct_test_peak"]-a["moment_mae_pct_test_peak"],
                      "travel_delta_mm":b["cumulative_travel_mm"]-a["cumulative_travel_mm"]})
    return {"count":len(pairs),"eligible_edges":int(valid.sum()),"pairs":pairs,
            "mean_delta_pp":float(np.mean([p["delta_pp"] for p in pairs])) if pairs else None}

def phase_summary(rows):
    out={}
    for phase in (BEFORE,CROSS,AFTER):
        v=[r for r in rows if r["phase"]==phase]
        out[phase]={"count":len(v),"excursion_range_mm":[min(r["test_excursion_mm"] for r in v),max(r["test_excursion_mm"] for r in v)] if v else None,
                    "cumulative_travel_range_mm":[min(r["cumulative_travel_mm"] for r in v),max(r["cumulative_travel_mm"] for r in v)] if v else None,
                    "mean_error_pct":float(np.mean([r["moment_mae_pct_test_peak"] for r in v])) if v else None}
    return out

def run(z,t,side):
    m=t[:2]+"SS"
    test=series(z,t+"_TEST_"+side)
    sim=series(z,m+"_SIM_S")
    result=compare(test,sim,EVENTS[t]-1,EVENTS[m]-1)
    rows=annotate(test,sim,result)
    return {"matched_branches":len(rows),"phases":phase_summary(rows),
            "before_after":{str(tol):match_phases(rows,tol) for tol in TOLERANCES},
            "before_crossing":{str(tol):match_phases(rows,tol,BEFORE,CROSS) for tol in TOLERANCES},
            "rows":rows}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA: raise ValueError("Source mismatch")
    trials=[]
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for t in TRIALS:
            row={"trial":t,"left":run(z,t,"L")}
            if SERIES+t+"_TEST_R.dic" in z.namelist(): row["right"]=run(z,t,"R")
            trials.append(row)
    summary={}
    for side in ("left","right"):
        rows=[r[side] for r in trials if side in r]
        summary[side]={}
        for tol in TOLERANCES:
            matches=[r["before_after"][str(tol)] for r in rows]
            values=[m["mean_delta_pp"] for m in matches if m["count"]]
            summary[side][str(tol)]={"matched_pairs":sum(m["count"] for m in matches),
                 "trials_with_support":len(values),"specimen_macro_delta_pp":float(np.mean(values)) if values else None}
    out={"source_sha256":SHA,"trial_count":len(trials),"summary":summary,"trials":trials,
         "causal_attribution_established":False,"independent_holdout":False}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
    # Log compact evidence, artifact contains detailed derived results.
    compact={"summary":summary,"trials":[{"trial":r["trial"],"sides":{s:{"phases":r[s]["phases"],"matched_branches":r[s]["matched_branches"],"before_after_counts":{k:v["count"] for k,v in r[s]["before_after"].items()},"before_crossing_counts":{k:v["count"] for k,v in r[s]["before_crossing"].items()}} for s in ("left","right") if s in r}} for r in trials]}
    print(json.dumps(compact,indent=2,sort_keys=True))

if __name__=="__main__": main()
