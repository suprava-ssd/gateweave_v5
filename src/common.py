"""Shared helpers: model loading (16 GB GPU friendly, shared-GPU guard) and text sources."""
import sys, torch
MODEL_NAME = "allenai/OLMoE-1B-7B-0924"      # verify the exact repo id on huggingface.co

def gpu_guard(min_free_gb):
    """Shared GPU: refuse to start if other users leave too little free VRAM (exit code 3)."""
    if not torch.cuda.is_available():
        sys.exit("CUDA not available.")
    free, total = torch.cuda.mem_get_info()
    print(f"GPU free {free/2**30:.1f} GB of {total/2**30:.1f} GB")
    if free/2**30 < min_free_gb:
        sys.exit(f"Only {free/2**30:.1f} GB free (< {min_free_gb} GB needed). Wait for your slot or use --load 8bit/4bit. Nothing was lost.")

def load_model(mode="bf16", dtype="bfloat16", name=MODEL_NAME, min_free_gb=None):
    """mode: bf16 (exact, ~14 GB, RTX 4080 Super) | 8bit (~7-8 GB) | 4bit (~4-5 GB) | offload (slow)."""
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
    need = {"bf16": 15.0, "8bit": 9.0, "4bit": 6.0, "offload": 11.0}[mode] if min_free_gb is None else min_free_gb
    gpu_guard(need)
    tok = AutoTokenizer.from_pretrained(name)
    if mode == "bf16":
        model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.bfloat16, device_map={"": 0})
    elif mode == "8bit":
        q = BitsAndBytesConfig(load_in_8bit=True, llm_int8_skip_modules=["gate", "lm_head"])
        model = AutoModelForCausalLM.from_pretrained(name, quantization_config=q, torch_dtype=getattr(torch, dtype), device_map={"": 0})
    elif mode == "4bit":
        q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=getattr(torch, dtype), llm_int8_skip_modules=["gate", "lm_head"])
        model = AutoModelForCausalLM.from_pretrained(name, quantization_config=q, torch_dtype=getattr(torch, dtype), device_map={"": 0})
    elif mode == "offload":
        model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.bfloat16, device_map="auto",
                    max_memory={0: "11GiB", "cpu": "48GiB"}, offload_folder="offload")
    else:
        raise ValueError(mode)
    return tok, model.eval()

def get_texts(domain):
    """Generator of raw texts. Domains: c4 | wikitext | gsm8k  (units: documents)."""
    from datasets import load_dataset
    if domain == "c4":
        for ex in load_dataset("allenai/c4", "en", split="validation", streaming=True):
            yield ex["text"]
    elif domain == "wikitext":
        for ex in load_dataset("Salesforce/wikitext", "wikitext-103-raw-v1", split="test"):
            t = ex["text"].strip()
            if len(t) > 200 and not t.startswith("="):
                yield t
    elif domain == "gsm8k":
        for ex in load_dataset("openai/gsm8k", "main", split="train"):
            yield ex["question"] + "\n" + ex["answer"]
    else:
        raise ValueError(domain)
