"""
OPTIONAL downstream accuracy under shedding (lm-evaluation-harness). UNTESTED sketch: pip install lm_eval==0.4.5
Resumable per (policy, f): results are saved after each condition; finished ones are skipped.
  python src/04b_downstream.py --tasks hellaswag arc_easy piqa --limit 500 --f 0.2 0.4 --max-minutes 150
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import load_model
import moe_patch as mp
from lm_eval import evaluator
from lm_eval.models.huggingface import HFLM

ap = argparse.ArgumentParser()
ap.add_argument("--tasks", nargs="+", default=["hellaswag", "arc_easy", "piqa"]); ap.add_argument("--limit", type=int, default=500)
ap.add_argument("--f", type=float, nargs="+", default=[0.2, 0.4]); ap.add_argument("--load", default="bf16"); ap.add_argument("--dtype", default="bfloat16")
ap.add_argument("--policies", nargs="+", default=["gate", "slot", "random"]); ap.add_argument("--max-minutes", type=float, default=0)
ap.add_argument("--out", default="results/downstream.json"); a = ap.parse_args()
out = Path(a.out); res = json.load(open(out)) if out.exists() else {}
conds = [("none", 0.0)] + [(p, f) for p in a.policies for f in a.f]
todo = [(p, f) for p, f in conds if f"{p}_{f}" not in res]
if not todo: print("all done"); sys.exit(0)
tok, model = load_model(a.load, a.dtype); mp.install(model)
lm = HFLM(pretrained=model, tokenizer=tok, batch_size=4)
deadline = time.time()+a.max_minutes*60 if a.max_minutes else None
for pol, f in todo:
    if deadline and time.time() > deadline: print("TIME LIMIT; re-run to resume"); break
    mp.set_policy(pol, f=f, seed=0)
    r = evaluator.simple_evaluate(model=lm, tasks=a.tasks, limit=a.limit, num_fewshot=0, random_seed=0, numpy_random_seed=0, torch_random_seed=0)
    res[f"{pol}_{f}"] = {t: r["results"][t] for t in a.tasks}
    out.parent.mkdir(exist_ok=True); json.dump(res, open(out, "w"), indent=1, default=str)
    print(pol, f, {t: r["results"][t].get("acc,none") for t in a.tasks}, flush=True)
