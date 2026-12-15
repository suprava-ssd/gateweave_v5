"""
Detection budget for the passive z-test. z = p*sqrt(N(k-1))/k  =>  N_50% = k^2 z_a^2 / ((k-1) p^2);
N_95% uses (z_a+1.645). Monte-Carlo validated. Outputs results/E_detection.csv and figures/fig_detection.png
"""
import numpy as np, pandas as pd, matplotlib
from pathlib import Path
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng=np.random.default_rng(0); z=3.09; rows=[]
for k in [4,8]:
    for p in [0.005,0.01,0.02,0.05]:
        N_th=k*k*z*z/((k-1)*p**2); t_ms=N_th*4096*8/(k*400e9)*1e3
        N95=k*k*(z+1.645)**2/((k-1)*p**2); t95=N95*4096*8/(k*400e9)*1e3
        for mult in [0.25,0.5,1.0,2.0]:
            N=int(N_th*mult); trials=2000; hit=0; fp=0
            for _ in range(trials):
                probs=np.full(k,1/k); probs[0]=(1/k)*(1-p)
                probs=probs/probs.sum(); c=rng.multinomial(N,probs)
                Ntot=c.sum(); sd=np.sqrt(Ntot/k*(1-1/k))
                zz=(Ntot/k-c)/sd
                hit+=zz[0]>z; fp+=(zz[1:]>z).any()
            rows.append(dict(k=k,p=p,N_theory=int(N_th),line_rate_ms=round(t_ms,2),N95=int(N95),line_rate_ms_95=round(t95,2),
                             mult=mult,N=N,detect_rate=hit/trials,false_pos_rate=fp/trials))
Path("results").mkdir(exist_ok=True); Path("figures").mkdir(exist_ok=True)
df=pd.DataFrame(rows); df.to_csv("results/E_detection.csv",index=False)
print(df[df.mult==1.0].drop(columns=["mult","N"]).to_string(index=False))
print(df[df.mult==2.0][["k","p","mult","detect_rate","false_pos_rate"]].to_string(index=False))
fig,ax=plt.subplots(figsize=(4.2,3))
for p in [0.01,0.02,0.05]:
    d=df[(df.k==8)&(df.p==p)]; ax.plot(d.mult,d.detect_rate,marker="o",label=f"p={p:.0%}")
ax.set_xscale("log",base=2); ax.set_xlabel("N / N_theory"); ax.set_ylabel("detection probability"); ax.legend(); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("figures/fig_detection.png",dpi=200); print("wrote figures/fig_detection.png")
