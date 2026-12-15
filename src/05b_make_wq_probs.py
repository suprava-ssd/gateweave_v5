"""Builds results/wq_probs.json (bins from the trace, per-code shed probabilities from a simulator CSV) for the joint sim->model replay.
  python src/05b_make_wq_probs.py --trace traces/olmoe_c4.npz --csv results/E5_trace.csv --cond gw-gate --q_lo 64 --q_hi 192"""
import argparse, json, numpy as np, pandas as pd
ap=argparse.ArgumentParser(); ap.add_argument("--trace",required=True); ap.add_argument("--csv",required=True)
ap.add_argument("--cond",default="gw-gate"); ap.add_argument("--q_lo",type=float,default=64); ap.add_argument("--q_hi",type=float,default=192)
ap.add_argument("--out",default="results/wq_probs.json"); a=ap.parse_args()
z=np.load(a.trace); w=z["w"].astype(float)[:,:,1:].ravel(); bins=np.quantile(w,np.linspace(0,1,17)[1:-1]).tolist()
df=pd.read_csv(a.csv); d=df[(df.cond==a.cond)&(df.q_lo==a.q_lo)&(df.q_hi==a.q_hi)]
assert len(d)>0, "no matching rows: check --cond/--q_lo/--q_hi against the CSV"
probs=[float(d[f"swq{i}"].mean()) for i in range(16)]
json.dump(dict(bins=bins,probs=probs,cond=a.cond,q_lo=a.q_lo,q_hi=a.q_hi,n_rows=len(d)),open(a.out,"w"),indent=1)
print("wrote",a.out,"mean shed prob over codes:",round(float(np.mean(probs)),3))
