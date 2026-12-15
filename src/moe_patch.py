"""
Monkey-patch OLMoE's sparse-MoE block so selected (token, expert) assignments are SHED after top-k.
Shedding = weight set to 0 + optional renormalisation so the token's total gate weight is preserved.
Requires transformers==4.46.3. CPU self-test (no model, no GPU):  python src/moe_patch.py --selftest

POLICIES (f = fraction of NON-primary slots shed unless noted; slot 0 = top-1 is never shed except by capacity policies)
  gate           lowest gate weights first                         (PROPOSED)
  slot           lowest router ranks first = static top-k reduction / MLT-style rank priority
  random         random non-primary slots
  ratio          lowest w_i / w_top1 first                         (dynamic expert skipping, "Not All Experts are Equal" style)
  hot            assignments to the most loaded experts first      (load-aware, importance-blind)
  layer_late     random victims, shed rate grows with depth        (MLT layer-aware analogue)
  layer_early    random victims, shed rate shrinks with depth      (MLT layer-aware analogue)
  capacity       per-expert capacity factor cf, token order        (Switch Transformer / GShard)
  capacity_rand  capacity factor, random priority
  capacity_bpr   capacity factor, highest gate weight kept         (V-MoE batch-prioritised routing)
  oracle         lowest ||w_i * E_i(x)|| first                     (NOT deployable: needs expert outputs; upper bound)
  wq             simulator-matched per-quality-code probabilities
"""
import math, sys, torch, torch.nn.functional as F

STATE = dict(policy="none", f=0.0, cf=1.0, renorm=True, probs=None, bins=None, seed=0, gen=None,
             shed=0, total=0, mass_kept=0.0, mass_total=0.0, nlayers=16)

def reset_stats(): STATE.update(shed=0, total=0, mass_kept=0.0, mass_total=0.0)
def set_policy(policy="none", f=0.0, cf=1.0, renorm=True, probs=None, bins=None, seed=0):
    STATE.update(policy=policy, f=f, cf=cf, renorm=renorm, probs=probs, bins=bins, seed=seed, gen=None); reset_stats()
def _gen(dev):
    g = STATE["gen"]
    if g is None or g.device != dev:
        g = torch.Generator(device=dev); g.manual_seed(STATE["seed"]); STATE["gen"] = g
    return g
def _rand(shape, dev): return torch.rand(shape, device=dev, generator=_gen(dev))
def _stats(w, keep):
    STATE["shed"] += int((~keep).sum()); STATE["total"] += keep.numel()
    STATE["mass_kept"] += float((w * keep).sum()); STATE["mass_total"] += float(w.sum())

def _cap_keep(sel, key, E, cap):
    T, k = sel.shape; flat = sel.reshape(-1); order = torch.argsort(key)
    oh = F.one_hot(flat[order], E); rank_sorted = (oh.cumsum(0) * oh).sum(-1)
    rank = torch.empty_like(rank_sorted); rank[order] = rank_sorted
    return (rank <= cap).reshape(T, k)

def apply_policy(w, sel, E, layer=0):
    S = STATE; pol = S["policy"]; f = S["f"]; T, k = w.shape; dev = w.device
    keep = torch.ones_like(w, dtype=torch.bool)
    if pol == "gate" and f > 0:
        keep[:, 1:] = w[:, 1:].float() > torch.quantile(w[:, 1:].float().flatten(), f)
    elif pol == "slot" and f > 0:
        m = int(round(f * (k - 1)))
        if m > 0: keep[:, k - m:] = False
    elif pol == "random" and f > 0:
        keep[:, 1:] = _rand((T, k - 1), dev) >= f
    elif pol == "ratio" and f > 0:
        ratio = (w[:, 1:] / w[:, :1].clamp_min(1e-9)).float()
        keep[:, 1:] = ratio > torch.quantile(ratio.flatten(), f)
    elif pol == "hot" and f > 0:
        load = torch.bincount(sel.reshape(-1), minlength=E).float()
        score = load[sel[:, 1:]] + _rand((T, k - 1), dev) * 0.5
        keep[:, 1:] = score <= torch.quantile(score.flatten(), 1 - f)
    elif pol in ("layer_late", "layer_early") and f > 0:
        x = (layer + 0.5) / S["nlayers"]; scale = 2 * x if pol == "layer_late" else 2 * (1 - x)
        keep[:, 1:] = _rand((T, k - 1), dev) >= min(0.95, f * scale)
    elif pol == "wq":
        bins = S["bins"].to(dev); probs = S["probs"].to(dev)
        wq = torch.bucketize(w[:, 1:].float().contiguous(), bins)
        keep[:, 1:] = _rand((T, k - 1), dev) >= probs[wq]
    elif pol.startswith("capacity"):
        cap = math.ceil(S["cf"] * T * k / E)
        if pol == "capacity": key = torch.arange(T * k, device=dev, dtype=torch.float32)
        elif pol == "capacity_rand": key = _rand((T * k,), dev)
        else: key = -w.reshape(-1).float()
        keep = _cap_keep(sel, key, E, cap)
    w2 = w * keep
    if S["renorm"] and pol != "none":
        w2 = w2 * (w.sum(-1, keepdim=True) / w2.sum(-1, keepdim=True).clamp_min(1e-9))
    _stats(w, keep)
    return w2

def moe_forward(self, hidden_states):
    B, Sq, D = hidden_states.shape
    x = hidden_states.reshape(-1, D); logits = self.gate(x)
    probs = F.softmax(logits, dim=1, dtype=torch.float)
    w, sel = torch.topk(probs, self.top_k, dim=-1)
    if self.norm_topk_prob: w = w / w.sum(-1, keepdim=True)
    layer = getattr(self, "_gw_layer", 0)
    if STATE["policy"] == "oracle" and STATE["f"] > 0:
        T, k = sel.shape; Y = torch.zeros(T, k, D, dtype=x.dtype, device=x.device)
        for e in range(self.num_experts):
            tok, slot = torch.where(sel == e)
            if tok.numel(): Y[tok, slot] = self.experts[e](x[tok])
        contrib = Y.float().norm(dim=-1) * w
        keep = torch.ones_like(w, dtype=torch.bool)
        keep[:, 1:] = contrib[:, 1:] > torch.quantile(contrib[:, 1:].flatten(), STATE["f"])
        w2 = w * keep
        if STATE["renorm"]: w2 = w2 * (w.sum(-1, keepdim=True) / w2.sum(-1, keepdim=True).clamp_min(1e-9))
        _stats(w, keep)
        return (Y * w2.to(x.dtype)[..., None]).sum(1).reshape(B, Sq, D), logits
    w = apply_policy(w, sel, self.num_experts, layer).to(x.dtype)
    out = torch.zeros_like(x)
    for e in range(self.num_experts):
        tok, slot = torch.where(sel == e)
        if tok.numel() == 0: continue
        wt = w[tok, slot]; m = wt > 0
        if not m.any(): continue
        tok, wt = tok[m], wt[m]
        out.index_add_(0, tok, (self.experts[e](x[tok]) * wt[:, None]).to(out.dtype))
    return out.reshape(B, Sq, D), logits

def install(model):
    from transformers.models.olmoe.modeling_olmoe import OlmoeSparseMoeBlock as Blk
    if not isinstance(model.model.layers[0].mlp.experts, torch.nn.ModuleList):
        raise RuntimeError("Unexpected transformers version: experts is not a ModuleList. pip install transformers==4.46.3")
    if not hasattr(Blk, "_orig_forward"):
        Blk._orig_forward = Blk.forward
    Blk.forward = moe_forward
    STATE["nlayers"] = len(model.model.layers)
    for i, l in enumerate(model.model.layers):
        blk = l.mlp
        blk._gw_layer = i
        if hasattr(blk, "_old_forward"):
            if not hasattr(blk, "_gw_orig_old_forward"):
                blk._gw_orig_old_forward = blk._old_forward
            blk._old_forward = moe_forward.__get__(blk, Blk)

def uninstall(model=None):
    from transformers.models.olmoe.modeling_olmoe import OlmoeSparseMoeBlock as Blk
    if hasattr(Blk, "_orig_forward"):
        Blk.forward = Blk._orig_forward
    if model is not None:
        for l in model.model.layers:
            blk = l.mlp
            if hasattr(blk, "_gw_orig_old_forward"):
                blk._old_forward = blk._gw_orig_old_forward

def _selftest():
    import torch.nn as nn
    torch.manual_seed(0); D, E, k, T = 16, 16, 4, 512
    class Blk(nn.Module):
        def __init__(s):
            super().__init__(); s.gate = nn.Linear(D, E, bias=False); s.experts = nn.ModuleList([nn.Linear(D, D) for _ in range(E)])
            s.top_k = k; s.num_experts = E; s.norm_topk_prob = False; s._gw_layer = 3
    blk = Blk(); x = torch.randn(1, T, D); STATE["nlayers"] = 8
    set_policy("none"); y0, _ = moe_forward(blk, x)
    p = torch.softmax(blk.gate(x.reshape(-1, D)), -1); w, sel = p.topk(k, -1); ref = torch.zeros(T, D)
    for e in range(E):
        t, s_ = torch.where(sel == e)
        if t.numel(): ref.index_add_(0, t, blk.experts[e](x.reshape(-1, D)[t]) * w[t, s_][:, None])
    print("none == reference:", bool(torch.allclose(y0.reshape(T, D), ref, atol=1e-5)))
    bad = 0
    for pol, kw in [("gate", dict(f=0.3)), ("slot", dict(f=0.3)), ("random", dict(f=0.3)), ("ratio", dict(f=0.3)), ("hot", dict(f=0.3)),
                    ("layer_late", dict(f=0.3)), ("layer_early", dict(f=0.3)), ("oracle", dict(f=0.3)),
                    ("capacity", dict(cf=1.0)), ("capacity_rand", dict(cf=1.0)), ("capacity_bpr", dict(cf=1.0))]:
        set_policy(pol, seed=1, **kw); y, _ = moe_forward(blk, x); S = STATE
        ok = bool(torch.isfinite(y).all()) and y.shape == (1, T, D); bad += (not ok)
        print(f"{pol:14s} finite/shape ok={ok}  shed_frac={S['shed']/S['total']:.3f}  gate_mass_kept={S['mass_kept']/S['mass_total']:.3f}")
    print("SELFTEST", "FAILED" if bad else "PASSED")
if __name__ == "__main__" and "--selftest" in sys.argv: _selftest()
