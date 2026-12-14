"""Physics baseline and grouped next-frame asymmetry forecasting challenge."""
import argparse,hashlib,io,json,zipfile
from pathlib import Path
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import HistGradientBoostingRegressor
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import TRIALS,SERIES
from scripts.bhs_v1233_compare import EVENTS
from scripts.bhs_v1235_spatial import parse,curvature,paired_indices
from scripts.bhs_v1236_gauge import gauge

FEATURES=("force_N","moment_Nmm","first_point_y_mm","elapsed_s","travel_mm",
          "L_top","L_bottom","R_top","R_bottom","bending_abs","axial_abs",
          "optical_last","optical_previous")
LOAD=list(range(5)); GAUGE=list(range(5,11)); HISTORY=[11,12]

def geometry(z,t):
    with z.open(SERIES+t+"_TEST_L.st") as f:
        h=[f.readline().decode("utf-8-sig").strip() for _ in range(17)]
    def val(i,label):
        if h[i]!=label:raise ValueError("Geometry field mismatch")
        return float(h[i+1].lstrip("%").strip())
    D=val(4,"% D_real [mm]");th=val(6,"% Thickness [mm]")
    L=val(8,"% Length [mm]");fy=val(10,"% fy [MPa]");E=val(12,"% E [MPa]")
    if not 0<2*th<D or min(L,fy,E)<=0:raise ValueError("Invalid section")
    I=np.pi/64*(D**4-(D-2*th)**4)
    return D,th,L,fy,E,I

def elastic_contrast(F,D,L,E,I):
    return np.abs(F)*L*D/(8*E*I)

def prior_index(v,t,tol=1.):
    j=int(np.searchsorted(v,t,side="right")-1)
    return j if j>=0 and 0<=t-v[j]<=tol else None

def gauges_at(l,r,t):
    j,k=prior_index(l[:,0],t),prior_index(r[:,0],t)
    if j is None or k is None:return None
    if not np.isfinite(l[j,1:]).all() or not np.isfinite(r[k,1:]).all() or abs(l[j,1]-r[k,1])>1:return None
    return np.r_[l[j,2:],r[k,2:]]

def elastic(z,t,a,l,r):
    D,th,L,fy,E,I=geometry(z,t)
    Mel=fy*I/(D/2)
    out={}
    for upper in (.25,.40):
        end=np.flatnonzero(np.abs(a[:,2])>upper*Mel)
        stop=min(int(end[0]) if len(end) else len(a),EVENTS[t]-1)
        rows=[]
        for i in range(stop):
            if abs(a[i,2])<.05*Mel:continue
            q=gauges_at(l,r,a[i,0])
            if q is None:continue
            expected=elastic_contrast(a[i,1],D,L,E,I)
            rows.append((expected,abs(q[0]-q[1]),abs(q[2]-q[3])))
        if not rows:
            out[str(upper)]={"count":0};continue
        v=np.asarray(rows)
        scale=np.mean(v[:,0])
        out[str(upper)]={"count":len(v),"theory_mean_microstrain":float(scale*1e6),
            "left_mae_microstrain":float(np.mean(abs(v[:,1]-v[:,0]))*1e6),
            "right_mae_microstrain":float(np.mean(abs(v[:,2]-v[:,0]))*1e6),
            "left_mean_measured_over_theory":float(np.mean(v[:,1])/scale),
            "right_mean_measured_over_theory":float(np.mean(v[:,2])/scale)}
    return {"D_mm":D,"thickness_mm":th,"length_mm":L,"E_MPa":E,"fy_MPa":fy,"elastic_windows":out}

def trial_data(z,t):
    a,x,y,_=parse(z,t+"_TEST_L")
    l,r=gauge(z,t,"L"),gauge(z,t,"R")
    baseline=elastic(z,t,a,l,r)
    if SERIES+t+"_TEST_R.dic" not in z.namelist():return baseline,[]
    b,u,v,_=parse(z,t+"_TEST_R")
    opt={}
    for i,j in paired_indices(a,b):
        # Forecast issue time is the later of the two optical timestamps.
        if abs(a[i,1]-b[j,1])>100 or abs(a[i,2]-b[j,2])>100000:continue
        c,d=curvature(x[i],y[i],150.),curvature(u[j],v[j],150.)
        if c is not None and d is not None:opt[i]=(abs(c-d)*1000,max(a[i,0],b[j,0]))
    travel=np.r_[0,np.cumsum(np.abs(np.diff(y[:,0])))]
    records=[]
    for i in range(1,len(a)-1):
        if not all(k in opt for k in (i-1,i,i+1)):continue
        last,issue=opt[i]; prev,past=opt[i-1]; target,when=opt[i+1]
        if not 5<=issue-past<=20 or not 5<=when-issue<=20:continue
        # Strictly previous gauge samples relative to left frame time;
        # later optical timestamp never leaks into load/gauge inputs.
        g=gauges_at(l,r,a[i,0])
        if g is None:continue
        feat=np.r_[a[i,1:3],y[i,0],a[i,0]-a[0,0],travel[i],g,
                   abs((g[0]-g[1])-(g[2]-g[3])),abs((g[0]+g[1]-g[2]-g[3])/2),last,prev]
        if not np.isfinite(feat).all():continue
        records.append({"trial":t,"group":t[:2],"x":feat.tolist(),"y":float(target),
                        "after_source_event":i+1>EVENTS[t]-1})
    return baseline,records

def fit_predict(train,test):
    x=np.asarray([v["x"] for v in train]);y=np.asarray([v["y"] for v in train])
    q=np.asarray([v["x"] for v in test])
    out={"zero_symmetry":np.zeros(len(q)),"train_median":np.full(len(q),np.median(y)),
         "persistence":q[:,11],"linear_extrapolation":np.maximum(0,2*q[:,11]-q[:,12])}
    for name,cols in (("load_only",LOAD),("load_gauge",LOAD+GAUGE),
                      ("optical_history",HISTORY),("all_available",LOAD+GAUGE+HISTORY)):
        out["ridge_"+name]=np.maximum(0,make_pipeline(StandardScaler(),Ridge(alpha=1.)).fit(x[:,cols],y).predict(q[:,cols]))
        out["hgb_"+name]=np.maximum(0,HistGradientBoostingRegressor(max_iter=100,max_leaf_nodes=15,min_samples_leaf=30,l2_regularization=1.,random_state=1729).fit(x[:,cols],y).predict(q[:,cols]))
    return out

def evaluate(records,split):
    key="group" if split=="thickness" else "trial"
    rows=[]
    for held in sorted({r[key] for r in records}):
        train=[r for r in records if r[key]!=held];test=[r for r in records if r[key]==held]
        pred=fit_predict(train,test)
        yy=np.asarray([r["y"] for r in test])
        for t in sorted({r["trial"] for r in test}):
            mask=np.array([r["trial"]==t for r in test])
            after=np.array([r["after_source_event"] for r in test])
            result={"trial":t,"held_out":held,"training_trials":sorted({r["trial"] for r in train}),"n":int(mask.sum()),"metrics":{}}
            for name,v in pred.items():
                err=np.abs(v-yy)
                result["metrics"][name]={"mae":float(err[mask].mean()),
                    "before_mae":float(err[mask&~after].mean()) if (mask&~after).any() else None,
                    "after_mae":float(err[mask&after].mean()) if (mask&after).any() else None}
            rows.append(result)
    macro={m:float(np.mean([r["metrics"][m]["mae"] for r in rows])) for m in rows[0]["metrics"]}
    after_macro={m:float(np.mean([r["metrics"][m]["after_mae"] for r in rows if r["metrics"][m]["after_mae"] is not None])) for m in macro}
    return {"rows":rows,"macro_mae_per_m":macro,"macro_after_mae_per_m":after_macro}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Source mismatch")
    records=[];elastic_rows={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for t in TRIALS:
            e,rs=trial_data(z,t);elastic_rows[t]=e;records.extend(rs)
    result={"source_sha256":SHA,"elastic":elastic_rows,"forecast_records":len(records),
            "thickness_holdout":evaluate(records,"thickness"),"specimen_holdout":evaluate(records,"specimen"),
            "independent_external_validation":False,"physical_model_calibration":False,"prospective_policy_evaluated":False}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
