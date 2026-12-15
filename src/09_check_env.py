"""Environment check + run manifest (for reproducibility).  python src/09_check_env.py"""
import json, os, platform, shutil, subprocess, sys
from pathlib import Path
info = dict(python=sys.version.split()[0], platform=platform.platform(), cpu_count=os.cpu_count())
try:
    import psutil; info["ram_gb"] = round(psutil.virtual_memory().total/2**30, 1)
except Exception: pass
for m in ["numpy", "pandas", "scipy", "matplotlib", "torch", "transformers", "accelerate", "datasets", "bitsandbytes"]:
    try: mod = __import__(m); info[m] = getattr(mod, "__version__", "?")
    except Exception as e: info[m] = f"MISSING ({type(e).__name__})"
try:
    import torch
    info["cuda"] = bool(torch.cuda.is_available())
    if info["cuda"]:
        free, total = torch.cuda.mem_get_info(); info["gpu"] = torch.cuda.get_device_name(0)
        info["vram_total_gb"] = round(total/2**30, 1); info["vram_free_gb_now"] = round(free/2**30, 1)
except Exception: pass
info["disk_free_gb"] = round(shutil.disk_usage(".").free/2**30, 1)
try:
    from huggingface_hub import whoami; info["hf_user"] = whoami().get("name")
except Exception: info["hf_user"] = "NOT LOGGED IN (run: huggingface-cli login)"
try: info["git_commit"] = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip() or "no git"
except Exception: info["git_commit"] = "no git"
try: info["pip_freeze"] = subprocess.run([sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True).stdout.splitlines()
except Exception: pass
Path("results").mkdir(exist_ok=True); json.dump(info, open("results/manifest.json", "w"), indent=1)
for k, v in info.items():
    if k != "pip_freeze": print(f"{k:18s} {v}")
warn = []
if info.get("transformers") != "4.46.3": warn.append("transformers should be 4.46.3 (moe_patch requires it)")
if info.get("numpy", "").startswith("2"): warn.append("numpy 2.x detected: pip install numpy==1.26.4")
if info.get("vram_free_gb_now", 99) < 15: warn.append("less than 15 GB VRAM free now: bf16 will not fit; use --load 8bit or wait for your slot")
if info.get("disk_free_gb", 999) < 60: warn.append("less than 60 GB disk free")
print("WARNINGS:" if warn else "ENVIRONMENT OK"); [print(" -", w) for w in warn]
