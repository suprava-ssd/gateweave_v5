"""Validates a trace file and plots expert-popularity skew.  python src/02_trace_stats.py traces/olmoe_c4.npz"""
import sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
p=Path(sys.argv[1]); z=np.load(p); idx=z["idx"].astype(int); w=z["w"].astype(float); E=int(z["E"]); layers=z["layers"]
L,N,k=idx.shape; print(f"layers={layers.tolist()} tokens/layer={N} k={k} E={E}")
ok=True
for li in range(L):
    dup=(np.sort(idx[li],1)[:,1:]==np.sort(idx[li],1)[:,:-1]).any()
    print(f"layer {layers[li]}: dup_experts_in_token={dup}  w_min={w[li].min():.4f} w_max={w[li].max():.4f} "
          f"sum_w mean={w[li].sum(1).mean():.3f}  top1 mean={w[li][:,0].mean():.3f}")
    ok &= (not dup) and (w[li].min()>=0) and (w[li].max()<=1.0001)
print("VALID" if ok else "CHECK FAILED")
fig,axs=plt.subplots(1,L,figsize=(3.2*L,2.8),sharey=True)
axs=np.atleast_1d(axs); rows=[]
for li,ax in enumerate(axs):
    c=np.bincount(idx[li].ravel(),minlength=E); share=c/c.sum()
    ax.bar(range(E),share); ax.set_title(f"layer {layers[li]}"); ax.set_xlabel("expert")
    mm=c.max()/c.mean(); cv=c.std()/c.mean(); rows.append((int(layers[li]),round(float(mm),2),round(float(cv),2)))
axs[0].set_ylabel("share of assignments"); plt.tight_layout()
Path("figures").mkdir(exist_ok=True); out=Path("figures")/f"skew_{p.stem}.png"; plt.savefig(out,dpi=200)
print("layer, max-to-mean load, CV:",rows); print("wrote",out)
