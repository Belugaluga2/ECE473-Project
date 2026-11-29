# Independent check of doc 40 (2026-11-29)

Code written to check [doc 40](../../../docs/analysis/40_point_settled_rain_contracts.md)
without importing `scripts/run_mrms_basis.py`. The pass ran out of usage before it wrote a
report, so its findings were written into doc 40 ("Independent check") by the analysis's author
from the code and outputs here. Everything reads committed data and needs no network. Run from
the repo root, for example `.venv/bin/python scripts/experiments/mrms_check/recompute.py`.

| Script | What it checks | Saved output |
|---|---|---|
| `recompute.py` | the pooled, seasonal, two-month and per-site hedge effectiveness, rewritten from the doc's description | printed |
| `dayshift.py` | daily MRMS at each station against the gauge at lags of -2 to +1 days; the headline with the MRMS day shifted | printed |
| `geometry.py` | each point lies in its grid cell; farm points match `farms.yaml`; station distances | printed |
| `robust.py`, `robust_fns.py` | the airport under every favourable treatment (PRF-cell normals, fitted ratios, per-site ratios and intercepts, rescaled index, oracle trigger); within-site and per-site scores; leave one site or year out | `output_robust.txt` |
| `target.py` | other targets: 1951-2025 normals, the CPC index, USDA's official two-month index; month window moved by a day | `output_target.txt` |
| `boot.py` | intervals under four resampling schemes, and under per-site fitted ratios | `output_boot.txt` |
| `common.py` | shared loading and scoring | |
