"""
FINAL statistics for all research questions.   python src/08_stats_final.py        (skips parts whose CSV is missing)
Design rules (see ANALYSIS_PLAN.md):
 * UNIT OF ANALYSIS = SEED (simulation) or WINDOW (model quality). Layers inside a seed are NOT independent (shared failure,
   persistent detection state), so tests are run on per-seed aggregates (no pseudo-replication).
 * Paired exact Wilcoxon signed-rank + rank-biserial effect size; cluster bootstrap CI (resample seeds) for the P99 ratio.
 * Holm correction within a pre-declared family. n seeds -> smallest attainable two-sided exact p = 2/2^n (n=5: 0.0625!).
Outputs: results/tables/final_*.csv, results/tables/p_registry.csv, results/tables/STATS_REPORT.md
"""
import warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, friedmanchisquare, kendalltau, fisher_exact, rankdata
warnings.filterwarnings("ignore")
R = Path("results"); T = R/"tables"; T.mkdir(parents=True, exist_ok=True)
def pick(n): return R/f"{n}.csv" if (R/f"{n}.csv").exists() else R/f"{n}_trace.csv"
rng = np.random.default_rng(12345); ALPHA = 0.05; NBOOT = 2000
REPORT = []; REG = []
CONFIRM = {'lossless', 'trim', 'mlt', 'capacity-bpr'}      # pre-declared confirmatory comparators (closest baselines); all others exploratory

def holm(p):
    p = np.asarray(p, float); m = len(p); o = np.argsort(p); adj = np.empty(m); run = 0.0
    for r, i in enumerate(o): run = max(run, (m-r)*p[i]); adj[i] = min(1.0, run)
    return adj
def wilc_p(d):
    d = np.asarray(d, float); d = d[np.isfinite(d)]
    if len(d) < 2 or np.all(d == 0): return np.nan
    return float(wilcoxon(d).pvalue)
def rbc(d):
    d = np.asarray(d, float); d = d[np.isfinite(d) & (d != 0)]; n = len(d)
    if n == 0: return 0.0
    r = rankdata(np.abs(d)); return float((r[d > 0].sum()-r[d < 0].sum())/(n*(n+1)/2))
def pmin(n): return 2.0/2**n if n > 0 else np.nan
def boot_ci(x, fn=np.mean, n=NBOOT):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) == 0: return np.nan, np.nan, np.nan
    b = [fn(rng.choice(x, len(x))) for _ in range(n)]; return float(fn(x)), *np.percentile(b, [2.5, 97.5])
def emit(title, df, fname):
    df.to_csv(T/fname, index=False); REPORT.append(f"## {title}\n```text\n{df.round(4).to_string(index=False)}\n```\n"); print(f"\n== {title} ==\n{df.round(4).to_string(index=False)}")

def per_seed(df, keys):
    out = df.groupby(keys+["seed"]).agg(cct_mean=("cct", "mean"), cct_med=("cct", "median"), mass=("mass", "mean"), surv=("surv", "mean"),
                                       lost=("lost", "mean"), retx=("retx", "mean"), pfc=("pfc", "mean")).reset_index()
    out[["cct_mean", "cct_med"]] *= 1e6; return out

def p99_ratio_ci(a, b):
    m = a.merge(b, on=["seed", "layer"], suffixes=("_a", "_b"))
    if m.empty: return np.nan, np.nan, np.nan
    seeds = m.seed.unique(); grp = {s: (g.cct_a.values, g.cct_b.values) for s, g in m.groupby("seed")}
    est = np.percentile(m.cct_a, 99)/np.percentile(m.cct_b, 99); bs = []
    for _ in range(NBOOT):
        ss = rng.choice(seeds, len(seeds)); A = np.concatenate([grp[s][0] for s in ss]); B = np.concatenate([grp[s][1] for s in ss])
        bs.append(np.percentile(A, 99)/np.percentile(B, 99))
    return float(est), *np.percentile(bs, [2.5, 97.5])

def compare_sim(df, stratum, test, bases, family):
    rows = []
    for sv, d in df.groupby(stratum):
        ps = per_seed(d, ["cond"]); conds = set(d.cond)
        for b in bases:
            if test not in conds or b not in conds: continue
            A = ps[ps.cond == test].set_index("seed"); B = ps[ps.cond == b].set_index("seed"); s = A.index.intersection(B.index)
            dd = (A.loc[s, "cct_mean"]-B.loc[s, "cct_mean"]).values; dm = (A.loc[s, "mass"]-B.loc[s, "mass"]).values
            est, lo, hi = p99_ratio_ci(d[d.cond == test][["seed", "layer", "cct"]], d[d.cond == b][["seed", "layer", "cct"]])
            rows.append(dict(family=family, stratum=f"{stratum}={sv}", test=test, base=b, n_seeds=len(s), median_diff_cct_us=np.median(dd),
                             rank_biserial=rbc(dd), p=wilc_p(dd), p_min_possible=pmin(len(s)), p99_ratio=est, p99_lo=lo, p99_hi=hi,
                             median_diff_gate_mass=np.median(dm),
                             frac_seeds_dominate=float(np.mean((A.loc[s, 'cct_mean'].values < B.loc[s, 'cct_mean'].values) & (A.loc[s, 'mass'].values >= B.loc[s, 'mass'].values))),
                             role=('confirmatory' if b in CONFIRM else 'exploratory')))
    out = pd.DataFrame(rows)
    if len(out):
        out["p_holm"] = np.nan
        for role in out.role.unique(): out.loc[out.role == role, "p_holm"] = holm(out[out.role == role].p.fillna(1).values)
        for _, r in out.iterrows(): REG.append(dict(family=family, test=f"{r.test} vs {r.base} [{r.stratum}]", p=r.p, p_holm=r.p_holm, n=r.n_seeds))
        if out.n_seeds.min() < 8: REPORT.append(f"> WARNING ({family}): only {out.n_seeds.min()} seeds; Holm-corrected significance is unreachable below ~10 seeds.\n")
    return out

# ---------------------------------------------------------------- RQ2: skew / baselines (E2)
for name in ["E2", "E2_trace"]:
    f = R/f"{name}.csv"
    if f.exists():
        df = pd.read_csv(f)
        emit(f"RQ2 {name}: per-seed mean CCT, GateWeave(gate) vs baselines (+P99 ratio, cluster bootstrap)",
             compare_sim(df, "zipf", "gw-gate", ["lossless", "taildrop", "trim", "capacity", "capacity-rand", "capacity-bpr", "mlt", "optireduce", "celeris", "gw-slot", "gw-random"], f"RQ2_{name}"), f"final_{name}_tests.csv")
        ps = per_seed(df, ["cond", "zipf"]); rows = []
        for (c, z), g in ps.groupby(["cond", "zipf"]):
            m, lo, hi = boot_ci(g.cct_mean); mm, mlo, mhi = boot_ci(g.mass)
            rows.append(dict(cond=c, zipf=z, n_seeds=len(g), cct_mean_us=m, lo=lo, hi=hi, gate_mass=mm, mass_lo=mlo, mass_hi=mhi))
        emit(f"{name}: per-seed summary (95% bootstrap CI over seeds)", pd.DataFrame(rows), f"final_{name}_summary.csv")

# ---------------------------------------------------------------- RQ2: gray failure (E3), ablations (E7)
f = pick("E3")
if f.exists():
    df = pd.read_csv(f)
    emit("RQ2 E3 gray failure: GateWeave vs baselines", compare_sim(df, "gray_p", "gw-gate", ["lossless", "taildrop", "trim", "mlt", "optireduce", "celeris", "reps", "spraysense", "linkguardian", "varuna", "shift", "gw-gate-nofo"], "RQ2_E3"), "final_E3_tests.csv")
    g = df[df.cond == "gw-gate"]; rows = []
    for (p, s), h in g.groupby(["gray_p", "seed"]):
        h = h.sort_values("layer"); hit = h[h.active > 0]; dl = int(hit.layer.iloc[0]) if len(hit) else np.nan
        bef = h[h.layer < dl].lost.mean() if dl == dl and dl > 0 else np.nan; aft = h[h.layer >= dl].lost.mean() if dl == dl else np.nan
        rows.append(dict(gray_p=p, seed=s, detect_layer=dl, lost_before=bef, lost_after=aft))
    D = pd.DataFrame(rows); S = []
    for p, h in D.groupby("gray_p"):
        both = h.dropna(subset=["lost_before", "lost_after"])
        S.append(dict(gray_p=p, seeds=len(h), detected_frac=h.detect_layer.notna().mean(), median_detect_layer=h.detect_layer.median(),
                      n_paired=len(both), median_lost_before=both.lost_before.median(), median_lost_after=both.lost_after.median(),
                      p_wilcoxon=wilc_p((both.lost_after-both.lost_before).values), p_min_possible=pmin(len(both))))
    emit("RQ2 E3 detection and loss before/after failover", pd.DataFrame(S), "final_E3_detection.csv")
f = pick("E7")
if f.exists():
    df = pd.read_csv(f); emit("RQ2 E7 ablations (gw-gate vs variants)", compare_sim(df, "gray_p", "gw-gate", ["gw-gate-nofo", "gw-random", "gw-random-nofo"], "RQ2_E7"), "final_E7_tests.csv")

# ---------------------------------------------------------------- sensitivity (E9) and scale (E8)
f = R/"E9.csv"
if f.exists():
    df = pd.read_csv(f); vkey = lambda rto, nack, buf, g, b, t: f"rto={rto:.0e}|nack={nack:.0e}|buf={int(buf)}|gap={g:.0e}|bl={b}|tb={t}"
    df["variant"] = [vkey(a, b, c, g, bl, tb) for a, b, c, g, bl, tb in zip(df.rto, df.nack, df.buf, df.gap_to, df.bl_p, df.tb_factor)]; ps = per_seed(df, ["variant", "cond"])
    tab = ps.groupby(["variant", "cond"]).cct_mean.median().unstack(); ref = vkey(5e-4, 2e-5, 256, 3e-5, 0.1, 1.5); rows = []
    for v in tab.index:
        t = kendalltau(tab.loc[ref].values, tab.loc[v].values)[0] if ref in tab.index else np.nan
        rows.append(dict(variant=v, kendall_tau_vs_reference=t, gw_gate_faster_than_lossless=bool(tab.loc[v, "gw-gate"] < tab.loc[v, "lossless"])))
    emit("RQ2 E9 sensitivity: ranking stability across RTO / NACK / buffer settings", pd.DataFrame(rows), "final_E9_sensitivity.csv")
f = R/"E8.csv"
if f.exists():
    df = pd.read_csv(f); ps = per_seed(df, ["G", "cond"]); rows = []
    for (g, c), h in ps.groupby(["G", "cond"]):
        m, lo, hi = boot_ci(h.cct_mean); rows.append(dict(G=g, cond=c, n_seeds=len(h), cct_mean_us=m, lo=lo, hi=hi, gate_mass=h.mass.mean()))
    emit("RQ2 E8 scaling (32/64/128 GPUs, synthetic Zipf)", pd.DataFrame(rows), "final_E8_scaling.csv")

# ---------------------------------------------------------------- RQ3: completion semantics (E6, nine mechanisms)
f = R/"E6_bitmap.csv"
if f.exists():
    d = pd.read_csv(f); rows = []
    for (pdup, pack), g in d.groupby(["p_failover_dup", "p_ack_loss"]):
        gm = g.set_index("mechanism"); n = int(gm.loc["naive_fadd", "trials"]); naive = int(gm.loc["naive_fadd", "violations"])
        for m, r in gm.iterrows():
            v = int(r.violations)
            rows.append(dict(p_dup=pdup, p_ack_loss=pack, mechanism=m, violations=v, trials=n, rate=v/n, cp_lo=r.ci_lo, cp_hi=r.ci_hi,
                             rule_of_three_upper=(3/n if v == 0 else np.nan),
                             fisher_p_vs_naive=(fisher_exact([[v, n-v], [naive, n-naive]])[1] if m != "naive_fadd" else np.nan),
                             host_meta_writes=r.get("host_meta_writes", np.nan), extra_reads=r.get("extra_reads", np.nan), host_cpu_ops=r.get("host_cpu_ops", np.nan),
                             atomic_ops=r.get("atomic_ops", np.nan), switch_bits=r.get("switch_bits", np.nan)))
    O = pd.DataFrame(rows); emit("RQ3 completion violations and overheads (nine mechanisms; Clopper-Pearson, Fisher exact vs naive)", O, "final_E6_tests.csv")
    for _, r in O.dropna(subset=["fisher_p_vs_naive"]).iterrows(): REG.append(dict(family="RQ3", test=f"{r.mechanism} vs naive_fadd [dup={r.p_dup}]", p=r.fisher_p_vs_naive, n=r.trials))

# ---------------------------------------------------------------- RQ1: model quality
def interp_rows(sf, D, t): return np.array([np.interp(t, sf, D[:, i]) for i in range(D.shape[1])])
def cross(sf, y, thr):
    for i in range(1, len(sf)):
        if y[i] > thr:
            return float(sf[i-1]+(thr-y[i-1])*(sf[i]-sf[i-1])/(y[i]-y[i-1])) if y[i-1] <= thr else float(sf[i-1]), False
    return float(sf[-1]), True        # censored: never exceeded the threshold within the tested range
f = R/"quality.csv"
if f.exists():
    q = pd.read_csv(f); base = q[q.policy == "none"].set_index("seq").nll; wins = sorted(base.index); curves = {}
    for p in [x for x in ["gate", "slot", "random", "ratio", "hot", "layer_late", "layer_early", "oracle", "capacity", "capacity_rand", "capacity_bpr"] if x in set(q.policy)]:
        sf = [0.0]; D = [np.zeros(len(wins))]
        for (fr, cf), g in sorted(q[q.policy == p].groupby(["f", "cf"]), key=lambda kv: kv[1].shed_frac.mean()):
            g = g.set_index("seq").nll
            if not all(w in g.index for w in wins): continue
            sf.append(float(q[(q.policy == p) & (q.f == fr) & (q.cf == cf)].shed_frac.mean())); D.append((g.loc[wins]-base.loc[wins]).values)
        curves[p] = (np.array(sf), np.vstack(D))
    rows = []
    for p, (sf, D) in curves.items():
        for j in range(1, len(sf)):
            m, lo, hi = boot_ci(D[j]); rows.append(dict(policy=p, shed_frac=sf[j], n_windows=D.shape[1], ppl_increase_pct=100*(np.exp(m)-1),
                                                       ci_lo_pct=100*(np.exp(lo)-1), ci_hi_pct=100*(np.exp(hi)-1)))
    emit("RQ1 per-condition perplexity increase (paired bootstrap over windows)", pd.DataFrame(rows), "final_quality_conditions.csv")
    targets = [0.1, 0.2, 0.3, 0.4]; pairs = [("gate", "random", "RQ1_confirmatory")] + [("gate", o, "RQ1_exploratory") for o in curves if o not in ("gate", "random")] + [("slot", "random", "RQ1_exploratory")]
    rows = []
    for a, b, fam in pairs:
        if a not in curves or b not in curves: continue
        for t in targets:
            if t > min(curves[a][0].max(), curves[b][0].max()): continue
            x = interp_rows(*curves[a], t); y = interp_rows(*curves[b], t); d = x-y; m, lo, hi = boot_ci(d)
            rows.append(dict(family=fam, target_shed=t, A=a, B=b, n_windows=len(d), mean_dnll=m, ppl_ratio_A_over_B=np.exp(m), ratio_lo=np.exp(lo), ratio_hi=np.exp(hi),
                             rank_biserial=rbc(d), p=wilc_p(d)))
    P = pd.DataFrame(rows)
    if len(P):
        P["p_holm"] = np.nan
        for fam in P.family.unique(): P.loc[P.family == fam, "p_holm"] = holm(P[P.family == fam].p.fillna(1).values)
        for _, r in P.iterrows(): REG.append(dict(family=r.family, test=f"{r.A} vs {r.B} @shed={r.target_shed}", p=r.p, p_holm=r.p_holm, n=r.n_windows))
        emit("RQ1 equal-shed-fraction comparisons (ratio < 1 means A degrades less than B)", P, "final_quality_pairs.csv")
    rows = []
    for t in targets:
        have = [p for p in curves if t <= curves[p][0].max()]
        if len(have) >= 3:
            st = friedmanchisquare(*[interp_rows(*curves[p], t) for p in have]); rows.append(dict(target_shed=t, policies=",".join(have), friedman_chi2=st.statistic, p=st.pvalue))
    if rows: emit("RQ1 omnibus Friedman test across policies", pd.DataFrame(rows), "final_quality_friedman.csv")
    rows = []
    for p, (sf, D) in curves.items():
        for thr in (0.01, 0.02):
            est, cens = cross(sf, 100*(np.exp(D.mean(1))-1), thr*100); bs = []
            for _ in range(500):
                ii = rng.integers(0, D.shape[1], D.shape[1]); bs.append(cross(sf, 100*(np.exp(D[:, ii].mean(1))-1), thr*100)[0])
            rows.append(dict(policy=p, threshold_ppl_increase=f"{thr:.0%}", tolerable_shed_frac=est, censored=cens, ci_lo=np.percentile(bs, 2.5), ci_hi=np.percentile(bs, 97.5)))
    emit("RQ1 tolerable shed fraction (largest shed with perplexity increase <= threshold)", pd.DataFrame(rows), "final_quality_tolerable.csv")

if "curves" in globals() and all(p in curves for p in ("random", "gate", "oracle")):
    rows = []
    for t in [0.1, 0.2, 0.3, 0.4]:
        if t > min(curves[p][0].max() for p in ("random", "gate", "oracle")): continue
        dr, dg, do = (interp_rows(*curves[p], t).mean() for p in ("random", "gate", "oracle"))
        rows.append(dict(target_shed=t, dnll_random=dr, dnll_gate=dg, dnll_oracle=do, share_of_oracle_benefit_achieved=(dr-dg)/(dr-do) if dr != do else np.nan))
    if rows: emit("RQ1 how much of the oracle's advantage over random does gate-aware shedding achieve?", pd.DataFrame(rows), "final_quality_oracle_gap.csv")

# ---------------------------------------------------------------- seed-count power (pilot-based)
f = R/"E2.csv"
if f.exists():
    df = pd.read_csv(f); ps = per_seed(df[df.zipf == 1.0], ["cond"])
    if {"gw-gate", "lossless"} <= set(ps.cond):
        A = ps[ps.cond == "gw-gate"].set_index("seed").cct_mean; B = ps[ps.cond == "lossless"].set_index("seed").cct_mean; d = (A-B).dropna().values; rows = []
        for n in [6, 8, 10, 12, 15, 20, 30]:
            hits = sum(wilc_p(rng.choice(d, n)) < ALPHA/10 for _ in range(400)); rows.append(dict(n_seeds=n, power_at_alpha_0_005=hits/400, pilot_diffs=len(d)))
        emit("Power check (resampling pilot per-seed differences, Holm-like alpha=0.005); use real pilot with >=5 seeds", pd.DataFrame(rows), "final_power.csv")

if REG:
    G = pd.DataFrame(REG); G.to_csv(T/"p_registry.csv", index=False)
    REPORT.append("## p-value registry (all tests, per family)\n```text\n"+G.round(5).to_string(index=False)+"\n```\n")
(T/"STATS_REPORT.md").write_text("# Statistics report\n\n"+"\n".join(REPORT), encoding="utf-8"); print("\nwrote", T/"STATS_REPORT.md")
