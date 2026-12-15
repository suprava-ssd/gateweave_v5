"""
RESUMABLE gate-trace extraction (safe for shared GPUs). Progress is saved in shards; re-run the SAME command to resume.
  python src/01_extract_traces.py --name olmoe_c4 --domain c4 --tokens 500000 --max-minutes 150
  python src/01_extract_traces.py --name olmoe_c4 --merge-only            # rebuild traces/olmoe_c4.npz from shards
Shards: traces/shards/<name>/shard_XXXX.npz (idx int16 [L,N,k], w float16, layers, tokens, last_doc).
Final: traces/<name>.npz (idx, w, layers, E, meta) = same format the simulator reads.
Weights follow the model's rule: softmax(float32) -> top-k -> renormalise iff config.norm_topk_prob.
"""
import argparse, sys, time
from pathlib import Path
import numpy as np, torch
sys.path.insert(0, str(Path(__file__).parent))
from common import load_model, get_texts, MODEL_NAME

ap = argparse.ArgumentParser()
ap.add_argument("--name", default="olmoe_c4"); ap.add_argument("--domain", default="c4")
ap.add_argument("--tokens", type=int, default=500000); ap.add_argument("--layers", type=int, nargs="+", default=[2, 6, 10, 14])
ap.add_argument("--maxlen", type=int, default=512); ap.add_argument("--load", default="bf16"); ap.add_argument("--dtype", default="bfloat16")
ap.add_argument("--shard-tokens", type=int, default=20000); ap.add_argument("--max-minutes", type=float, default=0)
ap.add_argument("--merge-only", action="store_true"); ap.add_argument("--model", default=MODEL_NAME)
a = ap.parse_args()
sd = Path("traces/shards")/a.name; sd.mkdir(parents=True, exist_ok=True)

def shards(): return sorted(sd.glob("shard_*.npz"))
def state():
    tok = 0; last = -1
    for f in shards():
        z = np.load(f); tok += int(z["tokens"]); last = max(last, int(z["last_doc"]))
    return tok, last
def merge(E=None, meta=None):
    fs = shards()
    if not fs: sys.exit("no shards yet")
    zs = [np.load(f) for f in fs]
    idx = np.concatenate([z["idx"] for z in zs], axis=1); w = np.concatenate([z["w"] for z in zs], axis=1)
    E = int(E if E is not None else (idx.max() + 1))
    out = Path("traces")/f"{a.name}.npz"
    np.savez_compressed(out, idx=idx, w=w, layers=zs[0]["layers"], E=E,
                        meta=np.array(meta or [a.model, a.domain, a.load, "merged"]))
    print("merged", out, idx.shape)

tokens_done, last_doc = state()
if a.merge_only: merge(); sys.exit(0)
if tokens_done >= a.tokens:
    print("target already reached"); merge(); sys.exit(0)
if shards():
    L0 = np.load(shards()[0])["layers"].tolist()
    assert L0 == a.layers, f"layers differ from existing shards {L0}; use another --name"
print(f"resuming: {tokens_done} tokens done, last doc {last_doc}")

tok, model = load_model(a.load, a.dtype, a.model)
cfg = model.config; K = cfg.num_experts_per_tok; E = cfg.num_experts
renorm = bool(getattr(cfg, "norm_topk_prob", False))
nl = len(model.model.layers); assert max(a.layers) < nl, f"model has {nl} layers"
print(f"layers={nl} E={E} k={K} norm_topk_prob={renorm}")
cap = {}
def mk(l):
    def hook(mod, inp, out): cap[l] = out.detach()
    return hook
for l in a.layers: model.model.layers[l].mlp.gate.register_forward_hook(mk(l))

buf_i = {l: [] for l in a.layers}; buf_w = {l: [] for l in a.layers}; buf_tok = 0
deadline = time.time() + a.max_minutes*60 if a.max_minutes else None
def flush(last):
    global buf_i, buf_w, buf_tok, tokens_done
    if buf_tok == 0: return
    n = len(list(sd.glob("shard_*.npz")))
    idx = np.stack([np.concatenate(buf_i[l]) for l in a.layers]); w = np.stack([np.concatenate(buf_w[l]) for l in a.layers])
    tmp = sd/f"tmp_{n:04d}.npz"
    np.savez_compressed(tmp, idx=idx, w=w, layers=np.array(a.layers), tokens=buf_tok, last_doc=last)
    tmp.replace(sd/f"shard_{n:04d}.npz")
    tokens_done += buf_tok; buf_i = {l: [] for l in a.layers}; buf_w = {l: [] for l in a.layers}; buf_tok = 0
    print(f"[saved shard {n}] total tokens {tokens_done}", flush=True)

t0 = time.time(); dev = 0 if a.load != "offload" else "cuda:0"; doc_id = -1
with torch.no_grad():
    for doc_id, text in enumerate(get_texts(a.domain)):
        if doc_id <= last_doc: continue
        ids = tok(text, return_tensors="pt", truncation=True, max_length=a.maxlen).input_ids.to(dev)
        if ids.shape[1] < 16: continue
        model(input_ids=ids)
        for l in a.layers:
            p = torch.softmax(cap[l].float(), dim=-1); w, idx = p.topk(K, dim=-1)
            if renorm: w = w/w.sum(-1, keepdim=True)
            buf_i[l].append(idx.cpu().numpy().astype(np.int16)); buf_w[l].append(w.cpu().numpy().astype(np.float16))
        buf_tok += ids.shape[1]
        if buf_tok >= a.shard_tokens: flush(doc_id)
        if tokens_done + buf_tok >= a.tokens: break
        if deadline and time.time() > deadline:
            flush(doc_id); print("TIME LIMIT reached. Re-run the same command to resume."); sys.exit(0)
flush(doc_id)
if tokens_done >= a.tokens:
    merge(E, [a.model, a.domain, a.load, f"norm_topk_prob={renorm}"])
else:
    print("data source exhausted before target; merging what exists"); merge(E, [a.model, a.domain, a.load, f"norm_topk_prob={renorm}"])
