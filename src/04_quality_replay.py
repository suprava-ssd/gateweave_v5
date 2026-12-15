"""
RESUMABLE model-quality replay (RQ1). Checkpoints every --ckpt windows; re-run the SAME command to resume.
  python src/04_quality_replay.py --nseq 20 --seqlen 256 --f 0.2 --cf 1.0 --out results/quality_smoke.csv   # smoke test
  python src/04_quality_replay.py --nseq 200 --seqlen 512 --max-minutes 150 --out results/quality.csv      # a GPU slot
Per-window shedding randomness is seeded by (seed, window), so results do not depend on pauses.
Rows: policy,f,cf,renorm,seq,nll,shed_frac,mass_kept  (shed_frac and mass_kept are PER WINDOW).
Policies: none | gate | slot | random (fraction f of NON-primary slots) | capacity (factor cf) | wq (simulator-matched)
"""
import argparse, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd, torch
sys.path.insert(0, str(Path(__file__).parent))
from common import load_model
import moe_patch as mp

ap = argparse.ArgumentParser()
ap.add_argument("--load", default="bf16"); ap.add_argument("--dtype", default="bfloat16")
ap.add_argument("--nseq", type=int, default=200); ap.add_argument("--seqlen", type=int, default=512)
ap.add_argument("--f", type=float, nargs="+", default=[0.1, 0.2, 0.3, 0.4, 0.5])
ap.add_argument("--cf", type=float, nargs="+", default=[0.5, 0.75, 1.0, 1.25])
ap.add_argument("--policies", nargs="+", default=["gate", "slot", "random", "ratio", "hot", "layer_late", "layer_early", "oracle", "capacity", "capacity_rand", "capacity_bpr"])
ap.add_argument("--renorm", type=int, default=1); ap.add_argument("--wq_json", default=None)
ap.add_argument("--seed", type=int, default=0); ap.add_argument("--out", default="results/quality.csv")
ap.add_argument("--ckpt", type=int, default=10); ap.add_argument("--max-minutes", type=float, default=0)
ap.add_argument("--force", action="store_true")
a = ap.parse_args()

from datasets import load_dataset
tok, model = load_model(a.load, a.dtype)
text = "\n\n".join(load_dataset("Salesforce/wikitext", "wikitext-2-raw-v1", split="test")["text"])
ids = tok(text, return_tensors="pt").input_ids[0]
nwin = min(a.nseq, ids.numel()//a.seqlen)
wins = [ids[i*a.seqlen:(i+1)*a.seqlen].unsqueeze(0).to(0) for i in range(nwin)]
print("windows:", nwin)

@torch.no_grad()
def nll(win): return float(model(input_ids=win, labels=win).loss)

orig = [nll(w) for w in wins[:5]]
mp.install(model); mp.set_policy("none"); pat = [nll(w) for w in wins[:5]]
rel = abs(np.exp(np.mean(pat))-np.exp(np.mean(orig)))/np.exp(np.mean(orig))
print(f"SANITY ppl orig={np.exp(np.mean(orig)):.3f} patched={np.exp(np.mean(pat)):.3f} rel.diff={rel:.4%}")
if (rel > 0.01 or not np.isfinite(rel)) and not a.force:
    sys.exit("Sanity check failed (>1% or NaN). Try --load 8bit, check transformers==4.46.3. Never use --force for final results.")

conds = [("none", 0.0, 0.0)]
for p in a.policies:
    if p in ("gate", "random", "slot", "ratio", "hot", "layer_late", "layer_early", "oracle"): conds += [(p, f, 0.0) for f in a.f]
    if p.startswith("capacity"): conds += [(p, 0.0, c) for c in a.cf]
wq = json.load(open(a.wq_json)) if a.wq_json else None
if wq: conds += [("wq", 0.0, 0.0)]

out = Path(a.out); out.parent.mkdir(exist_ok=True)
rows = pd.read_csv(out).to_dict("records") if out.exists() else []
done = {(r["policy"], round(r["f"], 4), round(r["cf"], 4), int(r["seq"])) for r in rows}
deadline = time.time()+a.max_minutes*60 if a.max_minutes else None
def save(): pd.DataFrame(rows).to_csv(out.with_suffix(".tmp"), index=False); out.with_suffix(".tmp").replace(out)
new = 0
for pol, f, cf in conds:
    todo = [i for i in range(nwin) if (pol, round(f, 4), round(cf, 4), i) not in done]
    if not todo: continue
    t0 = time.time()
    for n, i in enumerate(todo, 1):
        kw = dict(policy=pol, f=f, cf=cf, renorm=bool(a.renorm), seed=a.seed*1000003+i)
        if pol == "wq": kw.update(probs=torch.tensor(wq["probs"]), bins=torch.tensor(wq["bins"]))
        mp.set_policy(**kw); v = nll(wins[i]); st = mp.STATE
        rows.append(dict(policy=pol, f=f, cf=cf, renorm=a.renorm, seq=i, nll=v,
                         shed_frac=st["shed"]/max(st["total"], 1), mass_kept=st["mass_kept"]/max(st["mass_total"], 1e-9)))
        new += 1
        if new % a.ckpt == 0: save()
        if deadline and time.time() > deadline:
            save(); print(f"TIME LIMIT reached at {pol} f={f} cf={cf}. Re-run the same command to resume."); sys.exit(0)
    save(); print(f"{pol:8s} f={f:.2f} cf={cf:.2f} done ({len(todo)} windows, {time.time()-t0:.0f}s)", flush=True)
save(); print("ALL CONDITIONS COMPLETE ->", out)
