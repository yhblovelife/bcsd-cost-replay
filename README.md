# BCSD replication package

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release: v1.0.1](https://img.shields.io/badge/Release-v1.0.1-success.svg)](https://github.com/yhblovelife/bcsd-cost-replay/releases/tag/v1.0.1)

Official `v1.0.1` replication package for *Budget-Constrained Ranking for Vulnerability Verification: Cost Replay and External Diagnostics* (*Zhao Yang*, Chengdu Institute of Computer Application, Chinese Academy of Sciences & University of Chinese Academy of Sciences).

The complete `201`-file offline bundle (`bcsd-cost-replay-v1.0.1.zip`) is distributed in **[GitHub Release `v1.0.1`](https://github.com/yhblovelife/bcsd-cost-replay/releases/tag/v1.0.1)**. Extract the distribution before running the checks below. The numerical inputs are the archived Juliet results and predictions, the official SV-COMP 2026 result metadata, and the derived sensitivity analyses. For the exact file digests in `v1.0.1`, use [`SHA256SUMS.txt`](SHA256SUMS.txt).

On Windows, extract under a parent path of at most 60 characters, such as `D:\bcsd`, to accommodate the nested SV-COMP files.

## Reproduce the results

The checks were validated on Windows x64 with Python 3.12.10, NumPy 2.5.3, SciPy 1.18.1, scikit-learn 1.8.0 and Matplotlib 3.11.2. Run the following commands from the extracted replication directory.

```powershell
py -3.12 -B run_review_checks.py --manifest-only
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-replay.txt
.\.venv\Scripts\python.exe -B run_review_checks.py --full
```

The last command repeats 48 Juliet matched-input and lowest-cost checks, the full 10,044-variant timing decomposition and repeated holdouts, both SV-COMP model and replay runs, and the table checks for Tables 5, 10 and 14. It verifies the file manifest before and after the run. It reads archived outcome records and numerical features. The monitored computations do not execute benchmark targets.

The corresponding POSIX interpreter path after `python3.12 -m venv .venv` is `.venv/bin/python`. This version's bitwise replay verification used Windows with the pinned dependencies.

## Evidence and files

| Material | Location |
| --- | --- |
| Revised English manuscript | [PDF](current/MANUSCRIPT_EN.pdf) and [Markdown](current/MANUSCRIPT_EN.md) |
| Revised Chinese companion | [PDF](current/MANUSCRIPT_figures_replaced.pdf) and [Markdown](current/MANUSCRIPT_figures_replaced.md) |
| Editable figures and numerical tables | [Figures](current/FIGURES.md) and [Tables](current/TABLES.md) |
| Juliet outcome, cost and forecast provenance | [Input manifest](inputs/juliet-provenance.json) |
| Full-pool timing and repeated holdouts | [Script](current/run_full_pool_check.py) and [output](current/supplemental/full_pool_cwe_check.json) |
| Original software-systems task replay | [Protocol and results](current/external_e7a/svcomp2026/RESULTS.md) |
| Source-disjoint termination replay | [Results and source audit](current/external_e7a/svcomp2026/independent/RESULTS.md) |
| Real-project record coverage | [Helium audit](current/external_e7a/HELIUM_ARCHIVE_AUDIT.md) and [data requirements](current/external_e7a/REPLAY_READINESS.md) |

Saved forecasts and outcome records support the Juliet replay. The original generator for the E6 cost vector and the PrimeVul test-pair manifest and scores are unavailable. PrimeVul and the reported leave-one-CWE results are archive-level summaries. The Helium review provides candidate and log coverage. Complete real-project alert replay remains a separate validation step.

## Citation and licenses

Use [CITATION.cff](CITATION.cff) to cite the companion. Author-written code is distributed under the [MIT License](LICENSE). Third-party data retain their source terms. The SV-COMP result artifacts are from the [official v2 archive](https://zenodo.org/records/19736446), which identifies its license as CC BY 4.0. Juliet records in this bundle contain measured and derived data with provenance in the input manifest. The Helium audit links to the [source artifact](https://zenodo.org/records/5034975).
