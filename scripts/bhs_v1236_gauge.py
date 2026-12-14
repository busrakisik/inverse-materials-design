"""Cross-modal descriptive audit of physically distinct measurement locations."""
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
from scripts.bhs_v1232_origin_inventory import SOURCE,SIZE,SHA,read_bounded
from scripts.bhs_v1232_trial_crosswalk import TRIALS,SERIES
from scripts.bhs_v1233_compare import EVENTS
from scripts.bhs_v1235_spatial import parse,curvature,paired_indices

def gauge(z,t,side):
    with z.open(SERIES+t+"_TEST_"+side+".st") as f:
        h=[f.readline().decode("utf-8-sig").strip() for _ in range(17)]
        if h[-1].lstrip("%").split()!=["t","Disp","STT","STB"]:
            raise ValueError("Gauge schema mismatch")
        if t not in h[0] or ("LHS" if side=="L" else "RHS") not in h[0]:
            raise ValueError("Gauge header identity mismatch")
        a=np.loadtxt(f,ndmin=2)
    if a.shape[1]!=4 or not np.isfinite(a[:,0]).all() or np.any(np.diff(a[:,0])<=0):
        raise ValueError("Gauge clock invalid: "+t+side)
    return a

def nearest_index(v,t,tol):
    i=int(np.searchsorted(v,t))
    choices=[j for j in (i-1,i) if 0<=j<len(v)]
    if not choices:return None
    j=min(choices,key=lambda j:(abs(v[j]-t),j))
    return j if abs(v[j]-t)<=tol else None

def mean(v):return float(np.mean(v)) if len(v) else None

def gauge_metrics(l,r):
    # STT/STB are dimensionless as implied by author axial force calculation.
    # Report native strain and derived microstrain only under that convention.
    d=(l[2]-l[3])-(r[2]-r[3])
    axial=(l[2]+l[3]-r[2]-r[3])/2
    return abs(d)*1e6,abs(axial)*1e6

def summary(rows):
    if not rows:return {"n":0}
    a=np.asarray(rows)
    out={"n":len(a),"mean_bending_contrast_difference_microstrain":mean(a[:,0]),
         "mean_axial_average_difference_microstrain":mean(a[:,1]),
         "mean_optical_difference_per_m":mean(a[np.isfinite(a[:,2]),2])}
    valid=np.isfinite(a[:,2])
    out["optical_pairs"]=int(valid.sum())
    x,y=a[valid,0],a[valid,2]
    out["pearson_within_phase"]=float(np.corrcoef(x,y)[0,1]) if len(x)>=3 and np.std(x)>0 and np.std(y)>0 else None
    return out

def audit(z,t):
    l,r=gauge(z,t,"L"),gauge(z,t,"R")
    a,x,y,_=parse(z,t+"_TEST_L")
    e=EVENTS[t]-1
    if e>=len(a):raise ValueError("Source event missing")
    right_present=SERIES+t+"_TEST_R.dic" in z.namelist()
    opt={}
    if right_present:
        b,u,v,_=parse(z,t+"_TEST_R")
        for i,j in paired_indices(a,b):
            if abs(a[i,1]-b[j,1])>100 or abs(a[i,2]-b[j,2])>100000:continue
            if (i<e and j<e) or (i>e and j>e):
                c,d=curvature(x[i],y[i],150.),curvature(u[j],v[j],150.)
                if c is not None and d is not None:opt[i]=abs(c-d)*1000
    groups={"before":[],"after":[]}
    used_l=set();used_r=set();reject={"clock":0,"reuse":0,"nonfinite":0,"displacement_mismatch":0,"stage":0}
    max_offset=0.
    for i,timestamp in enumerate(a[:,0]):
        if i==e:continue
        j=nearest_index(l[:,0],timestamp,1.);k=nearest_index(r[:,0],timestamp,1.)
        if j is None or k is None:reject["clock"]+=1;continue
        if j in used_l or k in used_r:reject["reuse"]+=1;continue
        if not np.isfinite(l[j,1:]).all() or not np.isfinite(r[k,1:]).all():reject["nonfinite"]+=1;continue
        if abs(l[j,1]-r[k,1])>1.:reject["displacement_mismatch"]+=1;continue
        phase="before" if i<e else "after"
        et=a[e,0]
        if (phase=="before" and max(l[j,0],r[k,0])>=et) or (phase=="after" and min(l[j,0],r[k,0])<=et):
            reject["stage"]+=1;continue
        used_l.add(j);used_r.add(k)
        max_offset=max(max_offset,abs(l[j,0]-timestamp),abs(r[k,0]-timestamp))
        g,h=gauge_metrics(l[j],r[k])
        groups[phase].append([g,h,opt.get(i,float("nan"))])
    return {"trial":t,"gauge_rows":[len(l),len(r)],"dic_rows":len(a),"right_dic_present":right_present,
            "gauge_exact_array_equal":bool(l.shape==r.shape and np.array_equal(l[:,2:],r[:,2:])),
            "max_abs_native_strain":[float(np.nanmax(np.abs(l[:,2:]))),float(np.nanmax(np.abs(r[:,2:])))],
            "max_time_offset_s":float(max_offset),"rejected":reject,
            "phases":{k:summary(v) for k,v in groups.items()}}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    raw=read_bounded(SOURCE,SIZE)
    if len(raw)!=SIZE or hashlib.sha256(raw).hexdigest()!=SHA:raise ValueError("Pinned source mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:rows=[audit(z,t) for t in TRIALS]
    result={"source_sha256":SHA,"trials":rows,"unit_basis":"dimensionless inferred from author E*area*strain formula; no sensor calibration certificate",
            "same_location_validation":False,"independent_holdout":False,"causal_attribution":False}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
