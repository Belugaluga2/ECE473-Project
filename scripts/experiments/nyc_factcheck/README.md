# Independent check of doc 37 (2026-11-29)

Code written for the independent check of
[doc 37](../../../docs/analysis/37_nyc_weather_activity.md), without using
`scripts/run_nyc_weather_activity.py`. The findings are in
[the check report](../../../docs/research/factcheck_notes/factcheck_37_numbers_method.md) and
summarized in doc 37 ("Independent check") and [doc 39](../../../docs/analysis/39_fact_check_docs_35_37.md).

Everything reads the committed `data/processed/nyc_*.csv` and needs no network. Run each from the
repo root with the project interpreter, for example
`.venv/bin/python scripts/experiments/nyc_factcheck/recompute.py`.

| Script | What it checks | Saved output |
|---|---|---|
| `tables.py` | every cell of doc 37's numbers table against the CSVs | `output_tables.txt` |
| `prose.py` | value-and-interval triples in the prose of docs 36 and 37 against the CSVs | not saved (long) |
| `recompute.py` | the rain effects and hedge effectiveness of the five open series, rewritten from the Method section, plus a dry-neighbour baseline and a fixed-effects version | `output_recompute.txt` |
| `gap.py` | why the two baselines differ for the large-effect series | `output_gap.txt` |
| `extra.py` | timing block, look-ahead variants, by-year runs, timing against amount, multiple comparisons | `output_extra.txt` |
| `weatherpart.py` | the "share of the weather-driven part" score and its placebo | `output_weatherpart.txt` |
| `otcal.py` | OpenTable day counts from the calendar rules | `output_otcal.txt` |
| `misc.py` | fixed against refitted bootstrap; the block B6 count | `output_misc.txt` |

OpenTable, card spending and Google mobility are not in the committed panel, so their effects were
checked against the CSVs only.
