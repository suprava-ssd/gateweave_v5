"""
RESUMABLE simulation runner. Every job is saved to results/jobs/<exp>/<id>.csv as soon as it finishes.
Re-running the SAME command skips finished jobs. Ctrl+C is safe. --max-minutes N stops cleanly after a batch.
  python src/03_run_experiments.py --exp E2 --trace traces/olmoe_c4.npz --seeds 20 --layers 10 --tpg 256 --workers 16
Experiments: E2 skew x baselines | E3 gray failure | E5 threshold sweep | E7 ablations | E8 scale (32/64/128 GPUs) | E9 sensitivity
  E3/E7 recommended: --tpg 1024 --layers 6.   E8/E9 use synthetic Zipf traffic.   --merge-only rebuilds results/<exp>.csv
"""
import argparse, hashlib, os, sys, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
import gw_sim as gs

CONDS = {
 'lossless':      ('lossless', {}),                                   # RoCE + PFC
 'taildrop':      ('taildrop', {}),                                   # tail-drop + RTO
 'trim':          ('trim', {}),                                       # NDP / Ultra Ethernet trimming
 'capacity':      ('capacity', dict(cap_order='token')),              # Switch Transformer / GShard capacity factor
 'capacity-rand': ('capacity', dict(cap_order='random')),             # random-priority capacity drop
 'capacity-bpr':  ('capacity', dict(cap_order='weight')),             # V-MoE batch-prioritised routing
 'mlt':           ('mlt', dict(bl_p=0.10)),                           # MLT: priority classes + bounded loss
 'optireduce':    ('besteffort', dict(tb_factor=1.5)),                # OptiReduce: adaptive timeout, no retransmit
 'celeris':       ('besteffort', dict(tb_factor=3.0)),                # Celeris: stateless best effort, coarse timeout
 'reps':          ('trim', dict(avoid='timeout', avoid_delay=0.0)),   # REPS: trimming + endpoint path recycling
 'spraysense':    ('trim', dict(detect=True, avoid='ztest', avoid_delay=10e-6)),
 'linkguardian':  ('lossless', dict(lg=3, lg_delay=3e-6)),            # link-local retransmission
 'varuna':        ('lossless', dict(avoid='timeout', rto=1e-4, log_bytes=64)),
 'shift':         ('lossless', dict(avoid='timeout')),
 'gw-gate':       ('gateweave', dict(policy='gate')),
 'gw-slot':       ('gateweave', dict(policy='slot')),
 'gw-random':     ('gateweave', dict(policy='random')),
 'gw-gate-nofo':  ('gateweave', dict(policy='gate', failover=False)),
 'gw-random-nofo':('gateweave', dict(policy='random', failover=False)),
}
E2_CONDS = ['lossless','taildrop','trim','capacity','capacity-rand','capacity-bpr','mlt','optireduce','celeris','gw-gate','gw-slot','gw-random']
E3_CONDS = ['lossless','taildrop','trim','mlt','optireduce','celeris','reps','spraysense','linkguardian','varuna','shift','gw-gate','gw-gate-nofo']
TRACE_EXPS = {"E2", "E3", "E5", "E7"}
def jid(j): return hashlib.md5(repr(j).encode()).hexdigest()[:12]

def run_job(j):
    exp, cond, extra, seed, zs, layers, tpg, trace_path, jdir = j
    mode, kw = CONDS[cond]; kw = {**kw, **extra}
    R = kw.get('R', 8); HPR = kw.get('HPR', 4); A = kw.get('A', 4); G = R*HPR
    if kw.get('gray_p', 0) > 0:
        r = np.random.default_rng(1000+seed); kw['gray_link'] = (int(r.integers(A)), int(r.integers(R)))
    trace = gs.load_trace(trace_path) if trace_path else None
    E = 2*G if exp == "E8" else 64
    res = gs.run(mode, seed=seed, zs=zs, layers=layers, tpg=tpg, trace=trace, E=E, **kw)
    cfg = gs.Cfg(**{k: v for k, v in kw.items() if k in gs.Cfg.__dataclass_fields__})
    rows = []
    for li, r in enumerate(res):
        row = dict(exp=exp, cond=cond, mode=mode, seed=seed, zipf=(-1 if trace is not None else zs), layer=li, tpg=tpg, G=G,
                   R=R, HPR=HPR, A=A, rto=cfg.rto, nack=cfg.nack, buf=cfg.buf, gap_to=cfg.gap_to, bl_p=cfg.bl_p, tb_factor=cfg.tb_factor, cap_order=cfg.cap_order, q_lo=cfg.q_lo, q_hi=cfg.q_hi,
                   gray_p=cfg.gray_p, cap_factor=cfg.cap_factor, policy=cfg.policy, failover=cfg.failover)
        sw = r.pop('swq'); row.update(r); row.update({f'swq{i}': sw[i] for i in range(16)}); rows.append(row)
    f = Path(jdir)/f"{jid(j[:-1])}.csv"; tmp = f.with_suffix(".tmp")
    pd.DataFrame(rows).to_csv(tmp, index=False); os.replace(tmp, f)
    return 1

def build(exp, a):
    J = []; seeds = range(a.seeds); tr = a.trace if exp in TRACE_EXPS else None
    base = {k: v for k, v in dict(R=a.R, HPR=a.HPR, A=a.A).items() if v is not None}
    if exp == 'E2':
        for zs in ([0.0, 0.5, 1.0, 1.5] if tr is None else [1.0]):
            for c in E2_CONDS:
                for s in seeds: J.append((exp, c, dict(base), s, zs, a.layers, a.tpg, tr))
    if exp == 'E3':
        for p in [0.01, 0.02, 0.05]:
            for c in E3_CONDS:
                for s in seeds: J.append((exp, c, dict(base, gray_p=p), s, 1.0, a.layers, a.tpg, tr))
    if exp == 'E5':
        L = min(a.layers, 5)
        for ql in [32, 64, 128]:
            for span in [64, 128]:
                for c in ['gw-gate', 'gw-slot', 'gw-random']:
                    for s in seeds: J.append((exp, c, dict(base, q_lo=ql, q_hi=ql+span), s, 1.0, L, a.tpg, tr))
        for cf in [0.6, 0.8, 1.0, 1.25]:
            for c in ['capacity', 'capacity-rand', 'capacity-bpr']:
                for s in seeds: J.append((exp, c, dict(base, cap_factor=cf), s, 1.0, L, a.tpg, tr))
    if exp == 'E7':
        for c in ['gw-gate', 'gw-gate-nofo', 'gw-random', 'gw-random-nofo']:
            for s in seeds: J.append((exp, c, dict(base, gray_p=0.05), s, 1.0, a.layers, a.tpg, tr))
    if exp == 'E8':
        for (R, HPR, A) in [(8, 4, 4), (8, 8, 4), (16, 8, 8)]:
            for c in ['lossless', 'trim', 'capacity-bpr', 'mlt', 'optireduce', 'gw-gate', 'gw-slot', 'gw-random']:
                for s in seeds: J.append((exp, c, dict(R=R, HPR=HPR, A=A), s, 1.0, min(a.layers, 5), a.tpg, None))
    if exp == 'E9':
        variants = [{}] + [dict(rto=v) for v in (2e-4, 1e-3)] + [dict(nack=v) for v in (1e-5, 5e-5)] + \
                   [dict(buf=b, q_lo=b//4, q_hi=3*b//4) for b in (128, 512)] + [dict(gap_to=v) for v in (1e-5, 1e-4)] + [dict(bl_p=v) for v in (0.05, 0.2)] + [dict(tb_factor=v) for v in (1.25, 2.0)]
        for var in variants:
            for c in ['lossless', 'taildrop', 'trim', 'capacity', 'mlt', 'optireduce', 'gw-gate']:
                for s in seeds: J.append((exp, c, dict(base, **var), s, 1.0, min(a.layers, 5), a.tpg, None))
    return J

def run_exp(exp, a, pool):
    suffix = "_trace" if (a.trace and exp in TRACE_EXPS) else ""
    jdir = Path("results/jobs")/f"{exp}{suffix}"; jdir.mkdir(parents=True, exist_ok=True)
    jobs = [j+(str(jdir),) for j in build(exp, a)]
    todo = [j for j in jobs if not (jdir/f"{jid(j[:-1])}.csv").exists()] if not a.merge_only else []
    print(f"[{exp}{suffix}] {len(jobs)} jobs, {len(jobs)-len(todo)} done, {len(todo)} to run", flush=True)
    t0 = time.time(); deadline = time.time()+a.max_minutes*60 if a.max_minutes else None; n = 0; stopped = False
    step = max(a.workers*2, 2)
    for i in range(0, len(todo), step):
        batch = todo[i:i+step]
        for _ in pool.imap_unordered(run_job, batch): n += 1
        el = time.time()-t0; print(f"  {n}/{len(todo)} jobs, {el:.0f}s, ETA {el/n*(len(todo)-n):.0f}s", flush=True)
        if deadline and time.time() > deadline and n < len(todo):
            stopped = True; break
    if stopped: print(f"TIME LIMIT: {len(todo)-n} jobs left. Re-run the same command to resume."); return False
    files = [jdir/f"{jid(j[:-1])}.csv" for j in jobs if (jdir/f"{jid(j[:-1])}.csv").exists()]
    if files:
        out = Path("results")/f"{exp}{suffix}{a.tag}.csv"
        pd.concat([pd.read_csv(f) for f in files], ignore_index=True).to_csv(out, index=False); print("  merged ->", out, f"({len(files)}/{len(jobs)} jobs)")
    return True

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", default="E2"); ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--layers", type=int, default=10); ap.add_argument("--tpg", type=int, default=256)
    ap.add_argument("--workers", type=int, default=16); ap.add_argument("--trace", default=None)
    ap.add_argument("--max-minutes", type=float, default=0); ap.add_argument("--merge-only", action="store_true")
    ap.add_argument("--R", type=int, default=None); ap.add_argument("--HPR", type=int, default=None); ap.add_argument("--A", type=int, default=None)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    exps = ["E2", "E3", "E5", "E7", "E8", "E9"] if a.exp == "all" else a.exp.split(",")
    pool = Pool(a.workers)
    try:
        for e in exps:
            if not run_exp(e, a, pool): break
    except KeyboardInterrupt:
        pool.terminate(); print("Interrupted. Finished jobs are saved. Re-run the same command to resume.")
    finally:
        pool.close()
