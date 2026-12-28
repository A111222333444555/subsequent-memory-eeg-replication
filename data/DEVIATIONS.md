# Deviations, corrections and provenance notes

Release 1.0.1 · 2026-12-28

This file documents changes to the analysis plans and corrections made before or after the respective outcome locks. The original working documents are included unchanged in `locked_plan/`. Their Chinese wording sometimes calls the locally hash-locked plans "预注册" (preregistration); in this public release the plans are described as **locally locked analysis plans**, because they were not deposited in a public registry and have no independent timestamp.

## Lock scope and timing

- The PEERS primary-effect plan was locked locally on 2026-12-27 before the recall-conditioned EEG outcome was inspected. The ds004706 plan was locked locally on 2026-12-27 before its recall-conditioned EEG outcome was inspected. The working logs state these timings; there is no public registry receipt or external timestamp.
- The PEERS plan went through v0.1, v0.2, v1.0 and v1.1. The ds004706 plan went through v0.1 and v1.0. All plan changes listed below occurred before the relevant outcome lock unless explicitly labelled post hoc.
- Before locking, the following had been seen: behavioural events and recall counts; metadata/channel tables; EEG quality summaries that did not condition on recall; and, for ds004706, the previously published directional result of Dougherty et al. (2024). Neither analysis is a blind prediction.

## PEERS (ds004395)

- **v0.1 → v0.2 (before outcome):** the primary session was operationalised as each participant's earliest session with both events and EDF. A behavioural feasibility threshold of at least 30 recalled and 30 not-recalled words was added, excluding sub-LTP331 (244/256 recalled). This left 230 participants, 58,816 WORD trials and 30,910 recalled words. The threshold was based on event/behaviour counts, not EEG outcomes.
- **Preprocessing clarification before lock:** an early draft mentioned interpolating bad channels. Because channel coordinates were not used and to avoid an interpolation dependency, the locked rule was changed to exclude bad channels rather than interpolate.
- **v1.0 → v1.1 (before outcome):** corrected a placeholder typo in the locked PSD parameters (`nperseg=375?`) to the explicit main-window parameters nperseg=256, noverlap=128, nfft=512 and baseline nperseg=50, noverlap=25, nfft=512. No outcome comparison was used for this correction.
- **Retracted pilot slice error:** an early run of sub-LTP063 used an incorrect epoch slice starting at −.25 s and produced Dθ=.224, Dα=.205. It was retracted. The correctly sliced partial-EDF value was Dθ=.107, Dα=.012; the final full-table value for sub-LTP063 is Dθ=.1066, Dα=.0119.
- **Fixed pilot n=30:** a non-random set of 30 participants was analysed while data collection was being extended to the full sample. The pilot was observed during the process and gave theta p=.269 and alpha p=.960 (hypothesised directions). Data collection was not stopped on this basis, and the final primary test uses all valid participants.
- **Final sample flow:** 230 locked-eligible participants → 3 excluded by the locked bad-channel rule (sub-LTP175: 31/124 bad channels; sub-LTP178: 29; sub-LTP225: 29) plus 1 data-quality exclusion (sub-LTP156: all WORD sample values −1 and onsets −.002, making alignment invalid) → 226 valid participants. The reported summary is "pre-lock QC excluded 3 + data-quality exclusion 1"; LTP156 was not an individually pre-specified exclusion.
- **Channel-name normalisation:** ten participants' EDF channel names carried prefixes such as `EEG ` or `EOG `; names were normalised against `channels.tsv`. The EDF channel E129 was mapped by position to channels.tsv's Cz, then Cz was dropped. These steps were done without reference to recall labels.
- **Partial-EDF check:** for sub-LTP063, partial-EDF and full-EDF analyses agreed on D values and bad-channel/epoch decisions. No equivalent check was run for every PEERS participant.
- **Unperformed secondary analyses:** the plan mentioned serial-position exclusions/terms, logistic mixed models, additional frequency bands and alternative sessions. These were not run for this report. No exploratory result was promoted to a primary result.

## ds004706 (NiclsCourierReadOnly)

- **Prior knowledge:** the original paper by Dougherty et al. (2024) reports increased theta (T+) and decreased alpha/beta (A−) during successful encoding. This was read before locking. The present analysis is a locally locked conceptual replication, not a blind prediction.
- **v0.1 → v1.0 (before outcome):** the primary sample was fixed as each participant's earliest complete 150-WORD ReadOnly session (32 participants; 4,800 WORD trials; 3,356 recalled). ClosedLoop was excluded. Because the planned partial-BDF reading required a different boundary treatment, preprocessing was changed from continuous filtering to epoch-level filtering: epochs at 2048 Hz, then 0.5–30 Hz FIR, baseline correction, 250 Hz resampling and average reference. The plan was hash-locked in this form.
- **Pre-lock inspection:** all 202 ReadOnly event files (behaviour) were inspected. One session's EEG quality was inspected without conditioning on recall. A total of 34 participants was reduced to 32 by the complete-session rule; LTP454 and LTP487 had no complete 150-WORD session.
- **Post-lock smoke check:** after the lock and before the batch run, the primary effect was computed for sub-LTP448. This was a pipeline check; no locked rule was changed in response.
- **Locked quality exclusions:** of the 32 initial participants, 7 exceeded the 20% bad-channel limit and were excluded (LTP457: 31; LTP479: 26; LTP484: 32; LTP488: 45; LTP491: 35; LTP494: 31; LTP500: 28 bad EEG channels out of 128). The remaining n=25 contributed 3,646 trials with 2,541 recalled words. This exclusion follows the locked rule and was not an ad hoc selection.
- **Post hoc sensitivity after primary results:**
  - Including the seven excluded participants after retaining their good channels (n=32) gave theta mean D=.0790, SD=.2094, dz=.377, 95% CI [.0034,.1545], one-sided p=.0205 and alpha mean D=−.0152, SD=.2698, p=.3758. The seven excluded participants' theta mean was +.166 (6/7 positive). In the 32-person leave-one-out analysis, theta p ranged .0067–.0384 and 16 of 32 deletions produced p≥.025. This analysis is exploratory and not confirmatory.
  - The primary 25-person leave-one-out ranges were theta p=.0407–.1508 and alpha p=.0842–.4392. The counts of positive theta and negative alpha effects were 15/25 each (one-sided sign test p=.212 each).
  - An alternative 300–1300 ms window in the 25 primary participants gave theta D=.0279, SD=.1967, dz=.142, one-sided p=.2421 and alpha D=−.0562, SD=.1870, dz=−.301, p=.0728. Low theta (3–5 Hz) p=.515 and beta (13–30 Hz) p=.878 were exploratory and non-significant.
- **Not done:** the original paper's ROI, time-frequency-cluster and multivariate-classifier analyses were not replicated; only one session per participant was analysed; the other 202 ReadOnly sessions were not analysed. The ds004706 partial-BDF output was not compared numerically with the corresponding full-BDF output at the time of this release.
- **ds006801:** the dataset was inspected only for feasibility and was not used in any primary or sensitivity analysis; it has no trial-level encoding EEG or recall labels.

## Integrity and provenance notes

- **Hashes of the archived files.** PEERS v1.1 file SHA-256: `f185098cf507ae6355df157537fe4379bc1760f32a3fec24676cbe4918a3c235`, matching `13_prereg_peers_v1.1.sha256`. ds004706 v1.0 file SHA-256: `64afc6961af44af5f70e06f0bd617e2ee64d685bcbc3c80ae1b9273d05161b44`, matching `25_004706_prereg_v1.0.sha256`.
- **Internal hash-record inconsistency in the ds004706 plan.** The archived ds004706 plan text contains a "Lock record" line citing SHA-256 `f7493cc68ed1fcee4c3887c1f9c9a6484a4dc90e1e689ad1e25bc38da2cc3c67`. The archived file itself hashes to `64afc696...` (the value in the `.sha256` file). The origin of the earlier internal digest could not be reconstructed from the available files; it does not equal the archived file or simple whitespace variants of it. The analysis rules are unchanged and unambiguous. This provenance limitation is disclosed rather than resolving it by rewriting the locked file.
- **Superseded text inside the PEERS plan.** The archived PEERS v1.1 file is a cumulative working document. Its earlier sections still contain draft language (for example, interpolation and "to be verified" notes) and earlier hashes. The locked primary methods are those in the v1.0 lock section and its v1.1 correction; the locked document is included verbatim for transparency, not as a cleaned public protocol.
- **Local locking is procedural evidence only.** SHA-256 matching values demonstrate file integrity after archiving; they do not independently prove when a file was created or that it was not edited before the outcome. No public registry timestamp exists.
- **Multiplicity.** There were four directional primary tests (two datasets × two frequency bands). Each dataset's plan allocated α=.025 per band; no uniform correction across all four tests was applied. All four primary p values are ≥.079.

## Changes made for this public release

- The public report uses "locally locked analysis plan" rather than unqualified "preregistration", and discloses pre-lock inspection and known prior findings.
- The reproduction scripts were copied from the working analysis directory with machine-specific absolute paths replaced by package-relative paths and a configurable cache directory (`MEMORY_EEG_CACHE`; see `REPRODUCING.md`). Analysis formulas and thresholds were not changed. One pandas accessor bug in a diagnostic script (`d.sub` → `d['sub']`) was fixed so the public check script runs.
- Two derived input lists and their behaviour-summary JSONs (PEERS event/session metadata) were added to `data/` so the public scripts can start from the documented lists rather than from private workspace paths.
- The report contains no machine-local paths, personal contact details or unrelated private information. Raw EEG is not redistributed. The license and citation metadata were added for the public release.
- **Version 1.0.1 (2026-12-28)** corrects the Zenodo concept/version DOI labels in the README, reports and citation metadata (concept DOI 10.5281/zenodo.25705007; version 1.0.1 DOI 10.5281/zenodo.25705279). The scientific content, data, scripts and results are unchanged from version 1.0.

Questions about the provenance notes can be directed to the author via the public repository issue tracker.