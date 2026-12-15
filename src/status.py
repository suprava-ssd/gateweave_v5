"""Shows progress of every resumable task.  python src/status.py"""
from pathlib import Path
import numpy as np, pandas as pd
print("== trace shards ==")
for d in sorted(Path("traces/shards").glob("*")) if Path("traces/shards").exists() else []:
    fs = sorted(d.glob("shard_*.npz")); tok = sum(int(np.load(f)["tokens"]) for f in fs); print(f"  {d.name}: {len(fs)} shards, {tok} tokens")
for f in sorted(Path("traces").glob("*.npz")): print("  merged:", f.name)
print("== simulation jobs (results/jobs) ==")
for d in sorted(Path("results/jobs").glob("*")) if Path("results/jobs").exists() else []:
    print(f"  {d.name}: {len(list(d.glob('*.csv')))} finished jobs")
print("== quality replay ==")
for f in sorted(Path("results").glob("quality*.csv")):
    q = pd.read_csv(f); g = q.groupby(["policy", "f", "cf"]).seq.nunique()
    print(f"  {f.name}: {len(g)} conditions, windows per condition min/max = {g.min()}/{g.max()}")
    print(g.to_string())
