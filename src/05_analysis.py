"""
Statistics + figures from results/*.csv.   python src/05_analysis.py
Produces figures/*.png and results/tables/*.csv (skips anything whose input CSV is missing).
CI = 95% bootstrap over samples. Tests: Wilcoxon signed-rank (paired), Holm correction.
"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.stats import wilcoxon
R=Path("results"); F=Path("figures"); T=R/"tables"; F.mkdir(exist_ok=True); T.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(0)
LAB={'lossless':'Lossless RoCE','taildrop':'Tail-drop','trim':'Trimming (NDP-style)','capacity':'Capacity factor',
     'gw-gate':'GateWeave (gate-aware)','gw-random':'GateWeave (random shed)','gw-gate-nofo':'GateWeave, no failover',
     'gw-random-nofo':'Random shed, no failover','gw-slot':'GateWeave (static slot priority)'}
def boot(x,fn=np.mean,n=2000):
    x=np.asarray(x,float); b=[fn(rng.choice(x,len(x))) for _ in range(n)]
    return fn(x),np.percentile(b,2.5),np.percentile(b,97.5)
def holm(ps):
    ps=np.asarray(ps); o=np.argsort(ps); m=len(ps); adj=np.empty(m); run=0
    for r,i in enumerate(o): run=max(run,(m-r)*ps[i]); adj[i]=min(1,run)
    return adj
p99=lambda x: np.percentile(x,99)

def sim_summary(df,keys):
    rows=[]
    for k,g in df.groupby(keys):
        m,lo,hi=boot(g.cct*1e6,np.median); q,qlo,qhi=boot(g.cct*1e6,p99)
        rows.append(dict(zip(keys,k if isinstance(k,tuple) else (k,)),n=len(g),cct_median_us=m,med_lo=lo,med_hi=hi,
            cct_p99_us=q,p99_lo=qlo,p99_hi=qhi,surv=g.surv.mean(),mass=g.mass.mean(),prim_surv_min=g.prim_surv.min(),
            retx=g.retx.mean(),lost=g.lost.mean(),pfc=g.pfc.mean()))
    return pd.DataFrame(rows)

for name in ["E2","E2_trace"]:                               # ---- E2: skew sweep (RQ2) + gate vs random (RQ1, network side)
    f=R/f"{name}.csv"
    if not f.exists(): continue
    df=pd.read_csv(f); S=sim_summary(df,["cond","zipf"]); S.to_csv(T/f"{name}_summary.csv",index=False)
    print(S[["cond","zipf","n","cct_median_us","cct_p99_us","surv","mass","retx","pfc"]].round(3).to_string(index=False))
    fig,ax=plt.subplots(1,2,figsize=(8,3.2))
    for c,g in S.groupby("cond"):
        ax[0].errorbar(g.zipf,g.cct_median_us,yerr=[g.cct_median_us-g.med_lo,g.med_hi-g.cct_median_us],marker="o",capsize=2,label=LAB.get(c,c))
        ax[1].errorbar(g.zipf,g.cct_p99_us,yerr=[g.cct_p99_us-g.p99_lo,g.p99_hi-g.cct_p99_us],marker="o",capsize=2)
    ax[0].set_title("Median CCT"); ax[1].set_title("P99 CCT")
    for x in ax: x.set_xlabel("expert skew (Zipf s)" if name=="E2" else "real trace"); x.set_ylabel("CCT (us)"); x.grid(alpha=.3)
    ax[0].legend(fontsize=6); plt.tight_layout(); plt.savefig(F/f"fig_cct_vs_skew{'_trace' if name!='E2' else ''}.png",dpi=200); plt.close()
    a=df[df.cond=="gw-gate"].set_index(["zipf","seed","layer"]); b=df[df.cond=="gw-random"].set_index(["zipf","seed","layer"])
    j=a.join(b,lsuffix="_g",rsuffix="_r",how="inner"); out=[]
    for z,g in j.groupby(level=0):
        d=(g.mass_g-g.mass_r).values
        p=(wilcoxon(d).pvalue if np.any(d!=0) else 1.0) if np.any(d!=0) else 1.0
        out.append(dict(zipf=z,n_pairs=len(d),median_diff_mass=np.median(d),mean_surv_g=g.surv_g.mean(),mean_surv_r=g.surv_r.mean(),p=p))
    if out:
        o=pd.DataFrame(out); o["p_holm"]=holm(o.p.values); o.to_csv(T/f"{name}_gate_vs_random.csv",index=False); print(o.round(4).to_string(index=False))

f=R/"E3.csv" if (R/"E3.csv").exists() else R/"E3_trace.csv"                                                # ---- E3: gray failure
if f.exists():
    df=pd.read_csv(f); S=sim_summary(df,["cond","gray_p"]); S.to_csv(T/"E3_summary.csv",index=False)
    print(S[["cond","gray_p","n","cct_median_us","cct_p99_us","lost","retx"]].round(3).to_string(index=False))
    fig,ax=plt.subplots(figsize=(4.4,3.2))
    for c,g in S.groupby("cond"):
        ax.errorbar(g.gray_p*100,g.cct_p99_us,yerr=[g.cct_p99_us-g.p99_lo,g.p99_hi-g.cct_p99_us],marker="o",capsize=2,label=LAB.get(c,c))
    ax.set_xlabel("gray-failure loss rate (%)"); ax.set_ylabel("P99 CCT (us)"); ax.grid(alpha=.3); ax.legend(fontsize=6)
    plt.tight_layout(); plt.savefig(F/"fig_gray.png",dpi=200); plt.close()
    g=df[df.cond=="gw-gate"]; det=[]
    for (p,s),h in g.groupby(["gray_p","seed"]):
        h=h.sort_values("layer"); hit=h[h.active>0]; det.append(dict(gray_p=p,seed=s,detect_layer=(int(hit.layer.iloc[0]) if len(hit) else np.nan)))
    pd.DataFrame(det).to_csv(T/"E3_detection_layers.csv",index=False)

f=R/"E5.csv"
if not f.exists(): f=R/"E5_trace.csv"
if f.exists():                                              # ---- E5: Pareto
    df=pd.read_csv(f); df["cfg"]=df.apply(lambda r: f"{r.cond}|{r.q_lo}|{r.q_hi}|{r.cap_factor}",axis=1)
    P=df.groupby("cfg").agg(cond=("cond","first"),cct=("cct","mean"),mass=("mass","mean"),surv=("surv","mean")).reset_index()
    P["cct_us"]=P.cct*1e6; P.to_csv(T/"E5_pareto.csv",index=False)
    fig,ax=plt.subplots(figsize=(4.4,3.2))
    for c,g in P.groupby("cond"): ax.scatter(g.mass,g.cct_us,label=LAB.get(c,c))
    ax.set_xlabel("gate mass retained"); ax.set_ylabel("mean CCT (us)"); ax.grid(alpha=.3); ax.legend(fontsize=6)
    plt.tight_layout(); plt.savefig(F/"fig_pareto.png",dpi=200); plt.close()

f=R/"E7.csv" if (R/"E7.csv").exists() else R/"E7_trace.csv"
if f.exists():                                              # ---- E7: ablations
    df=pd.read_csv(f); S=sim_summary(df,["cond"]); S.to_csv(T/"E7_summary.csv",index=False); print(S.round(3).to_string(index=False))

f=R/"quality.csv"
if f.exists():                                              # ---- RQ1 model quality
    q=pd.read_csv(f); base=q[q.policy=="none"].set_index("seq").nll; rows=[]
    for (pol,fr,cf),g in q.groupby(["policy","f","cf"]):
        g=g.set_index("seq"); ppl=np.exp(g.nll.mean()); d=(g.nll-base.loc[g.index]).values
        m,lo,hi=boot(d); rows.append(dict(policy=pol,f=fr,cf=cf,shed_frac=g.shed_frac.mean(),mass_kept=g.mass_kept.mean(),
              ppl=ppl,ppl_delta_pct=100*(np.exp(m)-1),ci_lo_pct=100*(np.exp(lo)-1),ci_hi_pct=100*(np.exp(hi)-1)))
    Q=pd.DataFrame(rows).sort_values(["policy","shed_frac"]); Q.to_csv(T/"quality_summary.csv",index=False); print(Q.round(3).to_string(index=False))
    pw=[]
    for fr in sorted(q[q.policy=="gate"].f.unique()):
        a=q[(q.policy=="gate")&(q.f==fr)].set_index("seq").nll; b=q[(q.policy=="random")&(q.f==fr)].set_index("seq").nll
        if len(b)==0: continue
        d=(b-a.loc[b.index]).values; pw.append(dict(f=fr,median_nll_gain=np.median(d),p=(wilcoxon(d).pvalue if np.any(d!=0) else 1.0)))
    if pw:
        pw=pd.DataFrame(pw); pw["p_holm"]=holm(pw.p.values); pw.to_csv(T/"quality_gate_vs_random.csv",index=False); print(pw.round(5).to_string(index=False))
    fig,ax=plt.subplots(figsize=(4.4,3.2))
    for pol,g in Q[Q.policy!="none"].groupby("policy"):
        ax.errorbar(g.shed_frac*100,g.ppl_delta_pct,yerr=[g.ppl_delta_pct-g.ci_lo_pct,g.ci_hi_pct-g.ppl_delta_pct],marker="o",capsize=2,label=pol)
    ax.set_xlabel("shed assignments (%)"); ax.set_ylabel("perplexity increase (%)"); ax.grid(alpha=.3); ax.legend()
    plt.tight_layout(); plt.savefig(F/"fig_quality.png",dpi=200); plt.close()
print("analysis done")
