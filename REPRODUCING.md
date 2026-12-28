# Reproducing and verifying the analyses

This document explains how to verify the reported numbers from the included derived tables and how the raw-EEG processing pipeline is organised. The public package contains derived data and code; it does not contain raw EEG.

## 1. Quick numeric verification (no raw data needed)

Requirements: Python 3.12 (tested with the versions pinned in `requirements.txt`).

```text
python -m pip install -r requirements.txt
python verify_results.py
```

Expected output:

```text
PEERS n= 226
theta 0.009444472256411344 0.15569030454190536
alpha 0.020117421410116517 0.9839594785643031
004706 n= 25
theta 0.0545841812134312 0.07992074794932862
alpha -0.02639749031187975 0.28844139849130906
```

`verify_results.py` reads `data/full230_results.csv` and `data/004706_results.jsonl`, recomputes the four one-sided one-sample t-tests and prints n, D means and p values. It does not reprocess raw EEG.

Additional statistics-only scripts (same environment, no raw data needed):

```text
python scripts/_full230_stats.py       # PEERS descriptives and t-tests
python scripts/_4706_main_stats.py     # ds004706 primary descriptives and tests
python scripts/_4706_robust1.py        # ds004706 leave-one-out and sign tests
python scripts/_4706_sens_stats.py     # relaxed-QC n=32 sensitivity
python scripts/_4706_window_stats.py   # 300–1300 ms window sensitivity
```

These diagnostics write only to standard output (except where a script is documented below as regenerating data). They all read `data/` via the package's `scripts/_config.py`.

## 2. Path configuration and caches

The working analysis used machine-specific absolute paths. For this release those paths were replaced with portable settings in `scripts/_config.py`:

- Package data are read from `data/` next to the package root.
- Downloaded events and partial EEG files are stored outside the repository under the directory given by the environment variable `MEMORY_EEG_CACHE`. If it is not set, the default is `~/.cache/memory_eeg_stage2`.

Cache subdirectories written/read by the scripts:

```text
<MEMORY_EEG_CACHE>/peers_events/                    PEERS events TSV files
<MEMORY_EEG_CACHE>/peers_partial/                   partial PEERS EDF files (~30 GB for 230 subjects)
<MEMORY_EEG_CACHE>/ds004706_readonly_events/        ds004706 ReadOnly events TSV files
<MEMORY_EEG_CACHE>/ds004706_partial/                partial ds004706 BDF/channel files (~12 GB for 32 subjects)
```

Set the variable before running pipeline scripts, for example in PowerShell:

```text
$env:MEMORY_EEG_CACHE = 'D:\memory_eeg_cache'
python scripts/_peers_first_events_scan.py
```

The code does not assume a drive letter or user name. The cache directories are created by the download scripts where needed.

## 3. What the scripts do

### PEERS (ds004395 v2.0.0, ltpFR, n=226 valid)

1. `scripts/_peers_first_events_scan.py` — reads the 237-session candidate list `data/peers_first_events_list.tsv`, downloads the events TSV files into `peers_events/`, and regenerates `data/peers_first_stats.json` (behaviour counts). The bundled JSON is the working version; rerunning replaces it.
2. `scripts/_peers_choose_session_stats.py` — reads `data/peers_first_stats.json` and `data/peers_first_both_list.tsv`, downloads any missing earliest-session events, reports the behavioural feasibility exclusions, and regenerates `data/peers_first_both_stats.json`.
3. The locked participant/session list is `data/main230_list.tsv` (230 rows). It is a locked derived input; no script chooses or changes it. The primary analysis drops the four documented non-valid participants through the quality rules, leaving 226.
4. `scripts/download_peers_partial.py` — downloads the partial EDF files for the 230 locked names using `scripts/_peers_partial_lib.py` (record ranges needed for WORD windows plus padding). This makes `peers_partial/`.
5. `scripts/analysis_peers_pilot.py` — contains the v1.1 processing function `process(sub, ses)`: channel-name normalisation, filtering/resampling/re-referencing, epoching, quality rules, label construction, Welch PSD and per-subject D. Running it directly processes the fixed 30-person pilot list `data/pilot30_list.tsv` and writes `data/pilot30_results.csv`. The pilot was not used to stop data collection or to replace the primary sample.
6. `scripts/analysis_peers_full230_resume.py` — applies the same `process` function to the 230-person list and writes `data/full230_rows.jsonl` and `data/full230_results.csv`. It resumes from the existing JSONL: **to rerun from scratch, work on a copy of the release and delete or empty `data/full230_rows.jsonl` first.** The bundled files contain the final 230 rows (226 with D values, 3 excluded and 1 error row).
7. `scripts/retry_full230_errors.py` — retries rows with errors, except sub-LTP156 (invalid WORD timing); this is how the invalid-timestamp case was handled.
8. `scripts/_full230_stats.py`, `scripts/_full230_check.py` — inspect the full result table and recompute descriptives/tests; `_full230_check.py` also confirms row counts and duplicate checks.

The primary PEERS test is a one-sided one-sample t-test over the 226 valid participants' D values: theta > 0, alpha < 0, α=.025 per band. `data/main230_list.tsv`, `data/sample_primary_230.tsv`, `data/pilot30_list.tsv`, `data/rest200_list.tsv` and the events/behaviour summaries are included for provenance. The participant CSV `data/sample_primary_230.tsv` is the pre-lock 230-person sample; `data/full230_results.csv` is the final 230-row result table.

### ds004706 (v1.0.0, NiclsCourierReadOnly, n=25 valid)

1. `scripts/_4706_download_events.py` — downloads all 202 ReadOnly event tables listed in `data/data_004706_readonly_sessions.tsv` into `ds004706_readonly_events/`.
2. `scripts/_4706_pick_primary_session.py` — inspects the behavioural summary `data/data_004706_readonly_behavior202.csv` and reports the first-complete-150-WORD session rule (32 participants).
3. `scripts/_4706_download_primary32.py` — downloads the partial BDF files and channel tables for the 32 primary sessions into `ds004706_partial/`, reading only the BDF records needed for the WORD windows. `data/data_004706_primary32_sessions.tsv` is the locked session list.
4. `scripts/analysis_004706_main.py` — processes the 32 sessions with the locked epoch-level pipeline and appends one JSON record per participant to `data/004706_results.jsonl` (rows with D values are valid; rows with `excluded` are the seven quality exclusions). It skips participants already present in the JSONL: **to rerun from scratch, work on a copy and delete or empty `data/004706_results.jsonl` first.**
5. `scripts/_4706_partial_bdf_test.py`, `scripts/_4706_partial_bdf_qc_epochfilter.py` and `scripts/_4706_analysis_one_locked.py` — single-session (sub-LTP448) utilities used to build/check the partial BDF reader and inspect quality/smoke results. They are included for provenance. The full-BDF version of the same session was not numerically compared in the original analysis.
6. `scripts/_4706_main_stats.py`, `_4706_robust1.py` — primary statistics and leave-one-out/sign checks.
7. `scripts/_4706_sensitivity_include_excluded.py` and `_4706_sens_stats.py` — relaxed-QC analysis that adds the seven excluded participants and prints the n=32 sensitivity; the script rewrites `data/004706_excluded7_sensitivity_D.json`.
8. `scripts/_4706_window_sensitivity.py` and `_4706_window_stats.py` — 300–1300 ms window (and low-theta/beta) sensitivity; the script rewrites `data/004706_window_sensitivity.json`.

### ds006801

Inspected for feasibility only. `data/dataset_doi.txt` gives the DOI; no analysis script uses ds006801 because it has no trial-level encoding EEG or recall labels.

## 4. What was and was not rerun when preparing this release

- The four primary p values and D means were recomputed from the bundled derived tables with `verify_results.py`; the printed values match the reports.
- Statistics scripts were run against this package and reproduced the reported main results, leave-one-out ranges, sensitivity values and sample counts.
- All public Python scripts were syntax-compiled. The original full raw-EEG pipeline was run in the working environment on 2026-12-27; it was **not** rerun end-to-end from OpenNeuro during packaging. The scripts here differ from the working scripts only by portable path handling (and one pandas accessor fix in a diagnostic).
- The ds004706 partial-BDF reader was not verified against full-BDF processing numerically. Only PEERS sub-LTP063 had a partial-vs-full comparison (Dθ=.1066, Dα=.0119).
- No raw EEG, downloaded event caches, or partial EEG files are included in this repository. Re-running the pipeline requires network access to OpenNeuro's public S3 bucket and about 42 GB of free disk space for both datasets' caches (less if only one dataset is rerun).

## 5. Software environment

Python 3.12.14 was used in the working environment with: numpy 2.3.5, pandas 3.0.1, scipy 1.18.1, mne 1.13.2, requests 2.34.2 (`requirements.txt`). The scripts use standard-library modules plus those packages. No GPU is required. OpenNeuro S3 endpoints appear in the download scripts and were current when the analysis was run on 2026-12-27; data versions are pinned by DOI but upstream S3 contents should be assumed mutable for long-term reuse.

## 6. Known limitations relevant to reproduction

- Local hash-locked plans are not public preregistrations and lack independent timestamps. See `DEVIATIONS.md`, including the ds004706 internal hash-record inconsistency.
- ds004706 has n=25 after the locked quality rule; the n=32 theta p=.0205 is exploratory.
- Different selection of epochs/channels or the full BDF path may produce small numerical differences; the reported results are defined by the archived derived tables and the locked rules.
- The scripts write regenerated results back into `data/`. Preserve the original release or work in a copy.