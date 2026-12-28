# Data file notes

This directory contains derived tables and lists only; raw EEG is not included. File names were preserved from the working analysis so that the scripts and archived records match. All files are UTF-8. CSV files have a header; JSONL files contain one JSON object per line.

## Primary result tables

- **`full230_results.csv`** — PEERS result table, one row per attempted locked participant (230 rows + header). Key columns: `sub`, `ses`, `n_trials`, `n_recalled`, `n_bad`, `n_drop`, `bad_frac`, `D_theta`, `D_alpha`, and mean baseline-corrected log power for recalled/not-recalled (`meanR_*`, `meanN_*`). Valid rows have non-missing `D_theta` and `D_alpha` (n=226). Exclusion/error rows are documented below.
- **`full230_rows.jsonl`** — line-by-line checkpoint equivalent of the PEERS table (230 JSON objects, including the 3 excluded rows and one error row).
- **`004706_results.jsonl`** — ds004706 result records, one per attempted locked participant (32 lines). Valid records have `D_theta`, `D_alpha`, mean powers, `n_trials`, `n_recalled`, `n_bad`, `n_drop` and `bad_names`; excluded records have `excluded: true`, `reason`, `n_bad`, `bad_names` (n=25 valid, 7 excluded). Sub and session IDs in this file are stored without the `sub-` prefix (for example `LTP448`, `ses-0`).
- **`004706_excluded7_sensitivity_D.json`** — seven excluded ds004706 participants' D values re-estimated under the relaxed sensitivity rule, with trial counts and retained channel counts. Exploratory only.
- **`004706_window_sensitivity.json`** — 300–1300 ms window sensitivity table (25 valid plus excluded entries), including theta, alpha, low-theta and beta D values. Exploratory only.
- **`dataset_doi.txt`** — versions and DOIs of the three OpenNeuro datasets used/assessed.

## Participant/session lists and behaviour summaries

- **PEERS:** `main230_list.tsv` is the locked 230 participant/session list for the primary analysis (header `subject	session`). `peers_first_events_list.tsv` lists 237 candidate events objects; `peers_first_both_list.tsv` lists the 231 participants with both events and EDF in the same session. `peers_first_stats.json` and `peers_first_both_stats.json` are derived behaviour summaries for those candidate sets. `sample_primary_230.tsv` is the pre-lock 230-person sample table with word and recall counts. `pilot30_list.tsv` and `pilot30_results.csv` are the fixed non-random pilot (not used as the primary test). `rest200_list.tsv` is a supporting session list from the working process.
- **ds004706:** `data_004706_readonly_sessions.tsv` lists 202 ReadOnly sessions; `data_004706_readonly_behavior202.csv` gives their word/recall counts. `data_004706_primary32_sessions.tsv` lists the 32 locked primary sessions, and `data_004706_primary32_behavior.csv` gives their behaviour (4,800 words; 3,356 recalled).

### PEERS exclusion/error rows

- Three participants were excluded by the locked bad-channel rule and appear with `excluded=True`, `nbad` and `ndrop` (sub-LTP175, sub-LTP178, sub-LTP225).
- sub-LTP156 has an error row (`error` populated) because all its WORD sample values were −1 and its onsets were −.002; it was excluded for invalid event timing (the four-name flow 230 → 226 = 3 pre-lock-rule exclusions + 1 data-quality exclusion).

## Conventions and caveats

- D values are within-participant standardized mean differences in baseline-corrected log band power: (mean recalled − mean not recalled) / pooled trial-level SD. The locked directional tests use theta > 0 and alpha < 0.
- PEERS subject IDs in `full230_*` carry the `sub-` prefix; ds004706 JSON IDs do not. Session IDs carry the `ses-` prefix.
- The `data_peers/` directory name used by some working scripts was replaced by this `data/` directory in the public package. The portable path settings are in `scripts/_config.py`.
- Exploratory outputs (n=32 relaxed quality; 300–1300 ms window; low-theta/beta) must not be presented as confirmatory results. See `DEVIATIONS.md` and the reports.