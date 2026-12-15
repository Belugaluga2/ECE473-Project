# RainCheck: Can Kalshi Rain Contracts Compete with USDA's PRF Insurance?

[![tests](https://github.com/Belugaluga2/ECE473-Project/actions/workflows/tests.yml/badge.svg)](https://github.com/Belugaluga2/ECE473-Project/actions/workflows/tests.yml)

ECE473 research project by Maya, Evan, and Jack.

We study whether portfolios of rainfall event contracts can reproduce USDA's
Pasture, Rangeland, Forage (PRF) insurance or offer different drought-focused
payments. RainCheck is our prototype for constructing and comparing those portfolios.

## Start here: final-report evidence

The **[final-report source guide](docs/FINAL_REPORT_GUIDE.md)** maps the report's
main findings to analysis notes, runnable scripts, and saved results. Its links
use fixed research commits so readers can find the evidence while branches are reviewed.

The final manuscript is being finalized in Overleaf for the December 15, 2026
submission. The older `docs/final/final_paper.tex` and PDF on the research branch
are a December 2 working draft, not the final submission. See the guide before
using their wording or figures.

**Findings as of December 14, 2026:**

- **Replacing PRF:** the tested Kalshi portfolios cost about $109 per $100 of
  expected payout, versus $61 paid by the PRF producer after subsidy. The
  lowest-error optimizer achieves median out-of-sample hedge effectiveness
  (HE) of 0.37 across 11 constructed farm profiles. These are modeled costs
  and rain-index payment comparisons.
- **Supplementing PRF:** the PRF Companion adds payments in months outside the
  example policies' selected coverage. Its holdout median HE is 0.61, versus
  0.23 for copying their selected PRF periods. A separate saved-order-book
  capacity test reduces median HE from 0.67 to 0.18.
- **Concentrating on severe drought:** at the same modeled producer budget,
  a hypothetical farm-grid digital design pays more than PRF in nine of 12
  severe farm-years and comes within 2% in a tenth. The tested replication
  using listed airport contracts exceeds PRF in none of those cases. This
  is an exploratory payment-design result, not demonstrated farm-income protection.
- **Measuring nearer the farm:** using the same monthly PRF-style rule on a
  common recent sample, HE rises from 0.47 with airport rain to 0.71 with
  near-farm MRMS rain. The monthly design is a proposed extension: Cover's
  available windows were generally limited to 24 hours when checked December 14.

Sources, assumptions, and the capital-cost, New York restaurant, and Zambia
extensions are collected in the [source guide](docs/FINAL_REPORT_GUIDE.md).

## Which version contains what?

`main` contains the merged Milestone II work, contract designer, and app through
November 13. Later research supporting the final report is still under review:

| Reading path | Contents |
|---|---|
| [Final-report source guide](docs/FINAL_REPORT_GUIDE.md) | Claim-to-evidence map and fixed research snapshots |
| [PR 13](https://github.com/Belugaluga2/ECE473-Project/pull/13) | Integrated later research, including `maya-paper-evidence`, capital costs, and urban activity |
| [PR 14](https://github.com/Belugaluga2/ECE473-Project/pull/14) | Cover and local-settlement follow-up, based on PR 13's branch |
| [Paper evidence guide](docs/PAPER_EVIDENCE_GUIDE.md) | Docs 30-34: actual PRF curves, matched-budget and PRF-kept comparisons, direct risk optimization, loss and liquidity audits, Chipata pilot, offline commands |
| [Doc 38](docs/analysis/38_capital_cost_reconciliation.md), [doc 39](docs/analysis/39_fact_check_docs_35_37.md), [doc 40](docs/analysis/40_point_settled_rain_contracts.md) | November 29 completion pass: capital-cost figures reconciled, independent check of docs 35-37, and the farm-settlement test |
| [Older report draft](docs/final/README.md) | Working draft with a source for every number in it; not the final submission |
| [Milestone overview](docs/00_OVERVIEW.md) | Earlier study index and project progression |
| [Milestone II summary](docs/MILESTONE_2.md) / [submitted update](docs/milestone2/milestone2_update.pdf) | November milestone results |
| [Demo guide](docs/DEMO.md) | Presentation and app walkthrough |
| [Contributor guide](AGENTS.md) | Development conventions and reproduction guidance |
| [Archive](archive/README.md) | Alternative-topic research and historical context |

## Run the app and tests

Requires Python 3.11+. From the repository root:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/python -m pytest
.venv/bin/python scripts/run_app.py
```

On Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe scripts/run_app.py
```

Open `http://localhost:8473/?demo` for the Companion, `?demo=exotic` for the
designer, or `?demo=advisor` for the advisor. Without an API key, the advisor
uses the rule-based path. Prices use committed estimates when live books are
unavailable; proposed orders are not completed purchases.

Raw downloads default to `data/raw/` (gitignored). Set `AGRI_HEDGE_RAW_DIR` to
keep them outside OneDrive. Saved inputs and outputs are in `data/processed/`;
example farms are in `data/scenarios/`; the package is in `src/agri_hedge/`.
Later-study scripts and data require the research snapshot linked in the guide.

## Workflow

- `main` is the shared branch. Don't commit to it directly.
- Work on a branch and open a pull request into `main`.
- GitHub Actions runs the test suite on every pull request; merge only when it
  passes and a teammate has looked at it.
- Every reported number needs a source or an explicit unverified label.
- Update `docs/00_OVERVIEW.md` when adding a study or changing a headline finding.
- Preserve research inputs, saved order books, and historical results; label
  superseded drafts rather than treating them as the current report.
