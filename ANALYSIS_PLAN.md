# Analysis plan (LOCK THIS BEFORE RUNNING FINAL EXPERIMENTS; commit it to git with the date)

Date locked: 2026-12-14    Authors: Suprava Saha Dibya, Tanvir, Ahmed Sayef    Git commit: 9a31b300

## Confirmatory hypotheses (alpha = 0.05, Holm within family)
| ID | Family | Hypothesis | Endpoint | Unit | Test | Effect size / CI |
|---|---|---|---|---|---|---|
| H1_1 | RQ1_confirmatory | Gate-aware shedding gives a smaller perplexity increase than random at equal shed fraction (targets 0.1-0.4) | per-window delta NLL | window | exact Wilcoxon signed-rank, Holm over targets | rank-biserial; bootstrap CI of ppl ratio |
| H1_2 | RQ2_E2, RQ2_E3 | GateWeave has lower mean CCT than lossless RoCE under skew (E2) and gray failure (E3) | per-seed mean CCT | seed | exact Wilcoxon, Holm over strata x baselines | rank-biserial; cluster-bootstrap CI of P99 ratio |
| H1_3 | RQ3 | Bitmap completion has fewer premature completions than naive atomic counters | violations per window | trial | Fisher exact; Clopper-Pearson CI | rate difference |

## Exploratory (reported as such, separate Holm family)
gate vs static slot priority, gate vs capacity factor, slot vs random; omnibus Friedman test; ablations (E7); sensitivity (E9); scaling (E8); tolerable shed fraction.

## Pre-declared practical thresholds (smallest effect of interest)
- Quality: perplexity increase <= 1% (strict) and <= 2% (relaxed) are "tolerable".
- Latency: a reduction of >= 10% in mean CCT or P99 CCT counts as practically relevant.
- Detection: report detection layer and the share of seeds that detect before the last layer.

## Sample sizes
- Seeds >= 20 per condition (min attainable exact p = 2/2^20). Windows >= 200 per condition (512 tokens), decided from a pilot: n = (1.96 * sd_dNLL / 0.005)^2.
- Layers per seed: 10 (E2), 6 (E3/E7, tpg 1024), 5 (E5/E8/E9).

## Rules
1. No seed or window is dropped after seeing results. Failed runs are re-run with the same seed and the failure is logged.
2. All numbers in the paper come from results/tables/*.csv created by src/08_stats_final.py.
3. Any change to this plan after data collection starts is listed as a deviation in the paper.
