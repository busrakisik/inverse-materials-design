"""Bilateral spatial discrepancy on version-pinned processed optical records.

Independent quadratic shape proxy, not reproduction of the author curvature
algorithm or a measurement of true local surface strain.
"""
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import TRIALS,SERIES,ROOT
from scripts.bhs_v1233_compare import EVENTS
WINDOWS=(100.,150.,200.)
TIME_TOL=1.
FORCE_TOL=100.
MOMENT_TOL=100000.
CENTER_TOL=1.

def parse(z,key):
    with z.open(SERIES+key+".dic") as f:
        h=[f.readline().decode("utf-8-sig").strip() for _ in range(17)]
        fields=h[-1].lstrip("%").split()
        n=(len(fields)-3)//2
        if fields[:3]!=["t","F","M"] or len(fields)!=3+2*n or fields[3:3+n]!=[f"z{i}" for i in range(1,n+1)] or fields[3+n:]!=[f"y{i}" for i in range(1,n+1)]:
            raise ValueError("Schema mismatch")
        a=np.loadtxt(f,ndmin=2)
    if a.shape[1]!=len(fields) or not np.isfinite(a[:,:3]).all() or not np.all(np.diff(a[:,0])>0):
        raise ValueError("Global signals invalid")
    # Author class uses z block as spatial abscissa, y block as displacement.
    # Paper prose reverses these labels. Verify geometry instead of assuming.
    x=a[:,3:3+n]; y=a[:,3+n:]
    if not np.isfinite(x[0]).all() or not np.isfinite(y[0]).all():
        raise ValueError("Missing initial coordinates")
    dx=x[0]-x[0,0]
    if np.ptp(dx)<200 or np.ptp(y[0])>0.2*np.ptp(dx) or abs(x[0,0])>10:
        raise ValueError("Coordinate mapping not supported by initial geometry")
    direction=np.sign(dx[-1])
    if direction==0 or np.any(np.diff(direction*dx)<-1e-6):
        raise ValueError("Initial axial coordinate order ambiguous")
    return a[:,:3],direction*(x-x[:,:1]),y,{"axial_initial_span_mm":float(np.ptp(dx)),"transverse_initial_span_mm":float(np.ptp(y[0])),"initial_axis_direction":int(direction),"initial_points":n}

def curvature(x,y,window):
    # centered transverse shape; current axial coordinate, free slope,
    # quadratic coefficient scaled for numerical stability.
    if not np.isfinite(x[0]) or not np.isfinite(y[0]): return None
    if not np.isfinite(x).all() or np.any(np.diff(x)<-1e-6): return None
    if x[-1]<window: return None
    valid=(x>=0)&(x<=window)&np.isfinite(y)
    if valid.sum()<8 or np.max(x[valid])<.9*window: return None
    q=x[valid]/window
    design=np.c_[q*q,q]
    if np.linalg.cond(design)>100: return None
    coef=np.linalg.lstsq(design,y[valid]-y[0],rcond=None)[0]
    return float(2*coef[0]/window**2)

def paired_indices(a,b):
    # unique nearest timestamps, mutual nearest, never duplicate or interpolate.
    def nearest(t,vec):
        i=np.searchsorted(vec,t)
        opts=[k for k in (i-1,i) if 0<=k<len(vec)]
        return min(opts,key=lambda k:(abs(vec[k]-t),k))
    pairs=[]
    for i,t in enumerate(a[:,0]):
        j=nearest(t,b[:,0])
        if abs(t-b[j,0])<=TIME_TOL and nearest(b[j,0],a[:,0])==i:
            pairs.append((i,j))
    return pairs

def summarize(values):
    if not values: return {"count":0,"mean_abs_difference_per_m":None,"median_abs_difference_per_m":None,"symmetric_mae_floor_per_m":None}
    v=np.asarray(values)
    return {"count":len(v),"mean_abs_difference_per_m":float(v.mean()),"median_abs_difference_per_m":float(np.median(v)),"symmetric_mae_floor_per_m":float(v.mean()/2)}

def audit(z,t):
    a,x,y,meta=parse(z,t+"_TEST_L")
    if SERIES+t+"_TEST_R.dic" not in z.namelist():
        return {"trial":t,"status":"NO_BILATERAL_OPTICAL_RECORD","left_geometry":meta}
    b,u,v,meta_r=parse(z,t+"_TEST_R")
    event=EVENTS[t]-1
    if event>=len(a) or event>=len(b): raise ValueError("Event outside data")
    candidates=paired_indices(a,b)
    groups={str(w):{"before":[],"after":[],"excluded_shape":0} for w in WINDOWS}
    rejects={"global_mismatch":0,"event_boundary":0}
    global_ok=0
    for i,j in candidates:
        if abs(a[i,1]-b[j,1])>FORCE_TOL or abs(a[i,2]-b[j,2])>MOMENT_TOL or not np.isfinite([y[i,0],v[j,0]]).all() or abs(y[i,0]-v[j,0])>CENTER_TOL:
            rejects["global_mismatch"]+=1;continue
        global_ok+=1
        # Exclude the source-marked row itself and discordant stages.
        if i<event and j<event: phase="before"
        elif i>event and j>event: phase="after"
        else: rejects["event_boundary"]+=1;continue
        for w in WINDOWS:
            l=curvature(x[i],y[i],w); rr=curvature(u[j],v[j],w)
            g=groups[str(w)]
            if l is None or rr is None: g["excluded_shape"]+=1;continue
            g[phase].append(abs(l-rr)*1000)
    return {"trial":t,"status":"DESCRIPTIVE_BILATERAL_AUDIT","left_rows":len(a),"right_rows":len(b),
            "left_geometry":meta,"right_geometry":meta_r,"time_pairs":len(candidates),"global_ok":global_ok,
            "rejects":rejects,"windows":{w:{"before":summarize(g["before"]),"after":summarize(g["after"]),
                                         "excluded_shape":g["excluded_shape"]} for w,g in groups.items()}}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA: raise ValueError("Source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        # Validate the coordinate interpretation against author processing code.
        m=z.read(ROOT+"test_sim_object.m").decode("utf-8-sig").replace(" ","")
        if "u2=obj.field(j,(4+NN2):end);" not in m or "u3=obj.field(j,4:(3+NN2));" not in m:
            raise ValueError("Author coordinate mapping not verified")
        rows=[audit(z,t) for t in TRIALS]
    report={"source_sha256":SHA,"coordinate_label_conflict_with_article":True,
            "physical_cause_identified":False,"independent_holdout":False,"trials":rows}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=="__main__":main()
