# GateWeave project (Windows 11 / PowerShell)

## 0. One-time setup  (PowerShell, inside this folder)
    python -m venv gw
    .\gw\Scripts\Activate.ps1          # if blocked:  Set-ExecutionPolicy -Scope Process Bypass
    python -m pip install --upgrade pip
    pip install torch --index-url https://download.pytorch.org/whl/cu121
    pip install -r requirements.txt
    python -c "import torch;print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
    huggingface-cli login               # paste your Hugging Face token (read access)

## 1. Pipeline test WITHOUT a GPU (5 minutes)
    python src/make_synthetic_trace.py
    python src/02_trace_stats.py traces/synthetic_zipf.npz
    python src/03_run_experiments.py --exp E2 --seeds 2 --layers 2 --tpg 128 --workers 2 --out results/E2.csv
    python src/05_analysis.py

## 2. Real traces (GPU)
    python src/01_extract_traces.py --domain c4 --tokens 2000 --out traces/olmoe_smoke.npz     # smoke test
    python src/02_trace_stats.py traces/olmoe_smoke.npz
    python src/01_extract_traces.py --domain c4 --tokens 200000 --out traces/olmoe_c4.npz
    python src/02_trace_stats.py traces/olmoe_c4.npz

## 3. Simulation experiments (CPU)
    python src/03_run_experiments.py --exp E2 --trace traces/olmoe_c4.npz --seeds 5 --layers 10 --tpg 256 --workers 4
    python src/03_run_experiments.py --exp E2 --seeds 5 --layers 10 --tpg 256 --workers 4          # synthetic Zipf sweep
    python src/03_run_experiments.py --exp E3 --seeds 5 --layers 6  --tpg 1024 --workers 4
    python src/03_run_experiments.py --exp E5 --trace traces/olmoe_c4.npz --seeds 5 --tpg 256 --workers 4
    python src/03_run_experiments.py --exp E7 --seeds 5 --layers 6 --tpg 1024 --workers 4
    python src/06_bitmap_test.py --trials 10000
    python src/07_detection_budget.py

## 4. Model-quality replay (GPU)
    python src/04_quality_replay.py --nseq 20 --seqlen 256 --f 0.2 --cf 1.0 --out results/quality_smoke.csv
    python src/04_quality_replay.py --nseq 100 --seqlen 512 --out results/quality.csv --resume
    python src/05b_make_wq_probs.py --trace traces/olmoe_c4.npz --csv results/E5_trace.csv --cond gw-gate --q_lo 64 --q_hi 192
    python src/04_quality_replay.py --nseq 100 --seqlen 512 --policies wq --wq_json results/wq_probs.json --out results/quality.csv --resume

## 5. Analysis
    python src/05_analysis.py            # tables in results/tables, figures in figures/

NOTE: results in pilot_synthetic/ come from synthetic Zipf traces and a tiny configuration. They are a
pipeline test, NOT findings. Regenerate everything with real traces before reporting results.
Tested here: gw_sim, 02, 03 (E2), 05 (E2 part), 06, 07, make_synthetic_trace.
NOT tested (no GPU in my sandbox): 01, 04, 04b, 05b, moe_patch -> run the smoke tests above first.

UPDATE: added policy 'slot' (static router-rank priority, an MLT-style analogue) to gw_sim/03/05/moe_patch/04, and an endpoint-logging (Varuna-style) comparator to 06_bitmap_test.py.
In the synthetic pilot, 'slot' retained as much gate mass as 'gate' -> gate-awareness must be shown on REAL traces before claiming an advantage over static priority.

=== FINAL-PHASE UPDATE (v3) ===
New: src/08_stats_final.py (all statistical tests), src/09_check_env.py, src/status.py, ANALYSIS_PLAN.md.
Resumable: 01_extract_traces.py (shards), 03_run_experiments.py (per-job files), 04_quality_replay.py (per-window checkpoints, --max-minutes), 04b_downstream.py.
Tested here (CPU): 03 (E3/E5/E8/E9 + resume), 06, 07, 08 (on synthetic and FAKE quality data), status, 09, py_compile of every script.
NOT tested (no GPU/torch in my environment): 01, 04, 04b, moe_patch, common.load_model. Run the smoke tests in the guide first.

=== v5 (expanded baselines) ===
RQ2: 14 network baselines (src/03: CONDS) incl. MLT-style, OptiReduce/Celeris-style, REPS/SpraySense/LinkGuardian/Varuna/SHIFT-style, V-MoE BPR capacity.
RQ1: 11 model-side policies in moe_patch.py (run `python src/moe_patch.py --selftest` FIRST on CPU), used by 04_quality_replay.py.
RQ3: nine completion mechanisms in 06_bitmap_test.py.  RQ4: src/10_overhead_table.py.  Statistics: 08_stats_final.py (confirmatory vs exploratory baselines, dominance, oracle gap).
TESTED: gw_sim (all modes), 06, py_compile of all scripts.  NOT TESTED: moe_patch policies (no torch here), 04, 01, and the 08/03 edits made for v5 (E5/E8/E9 changes, new E6 block, quality pairs).
