# Budget-Constrained Ranking for Vulnerability Verification: Cost Replay and External Diagnostics

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release: v1.0.0](https://img.shields.io/badge/Release-v1.0.0-success.svg)](https://github.com/yhblovelife/bcsd-cost-replay/releases/tag/v1.0.0)

Official replication package for **"Budget-Constrained Ranking for Vulnerability Verification: Cost Replay and External Diagnostics"** (*Zhao Yang*, Chengdu Institute of Computer Application, Chinese Academy of Sciences & University of Chinese Academy of Sciences).

## 1. Obtaining the Complete Replication Archive

Because the full offline verification archive (`200` integrity-checked files, ~66 MB uncompressed, including `10,044` Juliet 1.3 verification records, `540`-setting cost-sensitivity outputs, and paired `SV-COMP 2026` BenchExec replay archives for `4,394` software-systems tasks and `2,003` source-disjoint termination tasks) contains multi-megabyte data tables and raw BenchExec `.part` slices, the complete directory bundle is distributed in **GitHub Release [`v1.0.0`](https://github.com/yhblovelife/bcsd-cost-replay/releases/tag/v1.0.0)**:

1. Download **`bcsd-cost-replay-v1.0.0.zip`** from [Releases (`v1.0.0`)](https://github.com/yhblovelife/bcsd-cost-replay/releases/tag/v1.0.0).
2. Extract the archive to a local directory and follow the two-minute verification procedure below.

## 2. Quick-Start Verification (Offline Numerical & Table Audit)

All Python dependencies are pinned in [`requirements-replay.txt`](requirements-replay.txt) (validated on Python 3.12.10, `numpy==2.5.3`, `scipy==1.17.1`, `scikit-learn==1.8.0`). Running `run_review_checks.py` executes pure numerical analyses and table checks without compiling or executing any vulnerable C target binaries:

```powershell
# 1. Verify SHA-256 integrity across all 200 archived files (stdlib only)
python -B run_review_checks.py --manifest-only

# 2. Create an isolated virtual environment and install pinned dependencies
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-replay.txt

# 3. Re-run controlled Juliet replays, retrain out-of-group SV-COMP HistGB surrogates,
#    and verify manuscript Tables 5, 10, and A3 end-to-end
.\.venv\Scripts\python.exe -B run_review_checks.py --full
```

*(On Linux/macOS, substitute `python3.12 -m venv .venv` and `.venv/bin/python -B run_review_checks.py --full`.)*

## 3. Package Structure (`bcsd-cost-replay-v1.0.0.zip`)

| Path | Description |
| --- | --- |
| `run_review_checks.py` | Top-level integrity and end-to-end replication verifier (`--manifest-only` / `--full`) |
| `SHA256SUMS.txt` | SHA-256 checksums for every file in the replication bundle |
| `requirements-replay.txt` | Pinned Python package versions (`scikit-learn==1.8.0`, `numpy==2.5.3`, `scipy==1.17.1`) |
| `inputs/` | Flattened Juliet 1.3 (`10,044` variants) compile/run timing archive, out-of-sample predictions, and provenance checksums (`juliet-provenance.json`) |
| `current/MANUSCRIPT_EN.pdf` / `.md` | English preprint PDF and Markdown table source verified by `verify_manuscript_results.py` |
| `current/BCSD-controlled-replay.csv` | Controlled `2x2` (`v1`/`v2` probability x `v1`/`v2` cost) replay metrics across E3 and E6 |
| `current/run_full_pool_check.py` | Compile-vs-run phase timing decomposition and full `10,044`-variant (`10`-CWE) sensitivity check |
| `current/run_supplemental.py` & `supplemental/` | Throughput-precision midpoint decomposition and `540`-setting (`3,240`-row) paired synthetic cost sensitivity simulations |
| `current/run_robustness.py` & `robustness/` | `308` filename-family disjoint holdouts, `100` random tie-break permutations, and `bad`-only vs mixed-pool replays |
| `current/external_e7a/svcomp2026/` | Official SV-COMP 2026 BenchExec replay (`4,394` `C.SoftwareSystems` tasks) and `independent/` (`2,003` source-disjoint `C.termination` tasks) |
| `current/external_e7a/HELIUM_ARCHIVE_AUDIT.md` | Field-level audit of public Helium (`1,955` candidate keys, `11,122` logs), PrimeVul (`221` pairs), and `klib` static-candidate coverage |
| `current/figures/` & `build_*.py` / `make_*.py` | Editable pure-vector figures (`SVG`, `PDF`, `PNG`, and `fig1_overview.drawio`) and regeneration scripts |

## 4. Citation & License

Released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) for BibTeX / CFF citation metadata.
