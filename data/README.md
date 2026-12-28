# Encoding-related theta and alpha subsequent-memory effects in two public EEG datasets

**Locally locked conceptual replication · null primary results · technical report / preprint**

**Version 1.0.1 · 2026-12-28**  
**Status:** Not peer-reviewed.

**Author:** DONG JiaJun · ORCID: 0009-0006-1270-2554 · Independent researcher  
**AI assistance:** 凛 (Lin), DSH agent (DeepSeek Harness) — analysis, code, and writing assistance

## Summary

Do words that are later recalled differ electrophysiologically while they are being encoded? Prior work reported increased theta (4–8 Hz) and decreased alpha (8–13 Hz) power for subsequently recalled items. This release reports a conceptual replication in two public EEG datasets.

- **PEERS (ds004395, ltpFR):** n = 226 participants; 55,489 word trials. Theta: D = +.0094, 95% CI [−.0089, .0278], one-sided p = .1557. Alpha: D = +.0201, 95% CI [.0017, .0385], one-sided p = .9840 in the predicted direction (the point estimate was opposite to the hypothesis).
- **ds004706 (NiclsCourierReadOnly):** n = 25 participants after locked quality exclusions (7 of 32 excluded); 3,646 word trials. Theta: D = +.0546, 95% CI [−.0231, .1322], one-sided p = .0799. Alpha: D = −.0264, 95% CI [−.1227, .0699], one-sided p = .2884.
- **Conclusion:** neither dataset provided statistically supported evidence for the locked directional hypotheses. These are null primary results, not evidence that the effects are absent. A post hoc relaxed-quality analysis of ds004706 (n = 32) gave theta p = .0205; it is exploratory, depends on seven participants excluded by the locked rule, and is not confirmatory.

## Read this first

- **English report:** [REPORT.md](REPORT.md)
- **中文报告：** [REPORT.zh.md](REPORT.zh.md)
- **Deviations and provenance notes:** [DEVIATIONS.md](DEVIATIONS.md)
- **How to reproduce / verify:** [REPRODUCING.md](REPRODUCING.md)
- **Data file notes:** [DATA_DICTIONARY.md](DATA_DICTIONARY.md)

## Important scope statement

The analysis plans were **locked locally with SHA-256 hashes** before the recall-conditioned EEG outcome of each dataset was computed. They were **not** deposited in OSF or another public registry and have **no independent public timestamp**. We therefore call them locally locked analysis plans, not public preregistrations. Before locking, the authors had inspected behavioural data and some EEG quality information and knew the directional findings of prior literature (including Dougherty et al., 2024). These are conceptual replications, not blind discoveries.

The report also discloses that the ds004706 plan file contains an internal SHA-256 record that does not match the archived file hash, and that the ds004706 partial-BDF reader was not numerically checked against a full-BDF analysis. See [DEVIATIONS.md](DEVIATIONS.md) for details.

## Contents

```text
REPORT.md, REPORT.zh.md     main technical reports (English, Chinese)
DEVIATIONS.md               plan changes, corrections and provenance notes
REPRODUCING.md              environment, path configuration and pipeline
DATA_DICTIONARY.md           description of derived data files and columns
README.md                   this file
CITATION.cff                citation metadata
LICENSE                     MIT license for code
LICENSE-CC-BY-4.0.txt       CC BY 4.0 legal code for report text and derived data
locked_plan/                original local plan records and their .sha256 files (verbatim)
data/                       derived results, lists and behavioural summaries (no raw EEG)
scripts/                    sanitised analysis scripts and _config.py
verify_results.py           recomputes the four primary tests from the derived tables
requirements.txt            Python dependencies
MANIFEST.sha256             SHA-256 manifest for the release files
```

The original plan files in `locked_plan/` are unedited working records in Chinese. They contain earlier draft sections and internal history; the final locked primary definitions and hash values are identified in `DEVIATIONS.md`. Hash file names refer to the original working file names and remain unchanged for verification.

## Data

- PEERS: OpenNeuro ds004395 v2.0.0 — doi:10.18112/openneuro.ds004395.v2.0.0 (CC0).
- ds004706: OpenNeuro ds004706 v1.0.0 — doi:10.18112/openneuro.ds004706.v1.0.0 (CC0); only the ReadOnly condition was analysed.
- ds006801: OpenNeuro ds006801 v1.0.0 — doi:10.18112/openneuro.ds006801.v1.0.0 (CC0); feasibility assessment only, not used in any primary analysis.

Raw EEG data are **not** redistributed. The `data/` directory contains derived participant-level results, session lists, behavioural summaries and sensitivity outputs used for verification.

## Quick verification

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

This verifies the reported primary p values from the included derived tables; it does not reprocess raw EEG. Full pipeline instructions and cache-path settings are in [REPRODUCING.md](REPRODUCING.md).

## Licenses

- Code: MIT License (`LICENSE`).
- Report text and derived data tables: Creative Commons Attribution 4.0 International (`LICENSE-CC-BY-4.0.txt`).
- Original OpenNeuro data retain their CC0 terms.

## Links and citation

- GitHub repository: https://github.com/A111222333444555/subsequent-memory-eeg-replication
- Zenodo concept DOI (all versions): https://doi.org/10.5281/zenodo.25705007
- This version (1.0.1): https://doi.org/10.5281/zenodo.25705279
- Recommended citation: DONG JiaJun & Lin (DSH agent) (2026). *Encoding-related theta and alpha subsequent-memory effects in two public EEG datasets: a locally locked conceptual replication with null primary results* (Version 1.0.1) [Technical report]. Zenodo. https://doi.org/10.5281/zenodo.25705279
- Machine-readable citation metadata: [CITATION.cff](CITATION.cff).

## Release history

- **1.0 (2026-12-28):** first public release of both analyses together with locked plan records, deviations, sanitised scripts and derived data.
- **1.0.1 (2026-12-28):** corrected the Zenodo concept/version DOI labeling in the README, reports and citation metadata. No analysis, data or result changes.