# Encoding-related theta and alpha subsequent-memory effects in two public EEG datasets: a locally locked conceptual replication with null primary results

**Author:** DONG JiaJun · ORCID: 0009-0006-1270-2554 · Independent researcher  
**AI assistance:** 凛 (Lin), DSH agent (DeepSeek Harness) — analysis, code, and writing assistance

**Version:** 1.0.1 · 2026-12-28  
**Status:** Technical report / preprint · not peer-reviewed

## Abstract

**Background.** Words that are later recalled have been reported to show higher encoding-period theta power and lower alpha/beta power than words that are later forgotten. We tested this subsequent-memory pattern in two public human EEG datasets using analysis plans that were fixed locally and hash-locked before the recall-related EEG outcome was computed for each dataset.

**Methods.** The primary dataset was PEERS (OpenNeuro ds004395 v2.0.0; word-list learning and free recall; one ltpFR session per participant). The second dataset was the ReadOnly condition of ds004706 v1.0.0 (one complete 150-word session per participant). For every word, Welch power during 0–1.5 s after word onset was estimated in theta (4–8 Hz) and alpha (8–13 Hz), relative to a −0.2–0 s baseline and averaged over good EEG channels. Within each participant we computed D = (mean power for recalled words − mean power for not-recalled words) / pooled SD. The locked directional hypotheses were Dθ > 0 and Dα < 0, tested with one-sided one-sample t-tests across participants at α = .025 per band (Bonferroni within each dataset). The plans were locally locked with SHA-256, not publicly preregistered; prior literature, behavioural information and some EEG quality information had been inspected before locking.

**Results.** In PEERS, 226 of 230 participants contributed 55,489 word trials (29,523 recalled). Theta did not differ in the predicted direction: Dθ = +.0094, 95% CI [−.0089, .0278], dz = .0675, one-sided p = .1557. Alpha was in the opposite direction to the hypothesis: Dα = +.0201, 95% CI [.0017, .0385], dz = .1435, one-sided p = .9840 in the predicted direction. In ds004706, 25 of 32 participants passed the locked channel-quality rule and contributed 3,646 word trials (2,541 recalled). The point estimates were directionally consistent with the hypotheses but not statistically supported: Dθ = +.0546, 95% CI [−.0231, .1322], dz = .290, one-sided p = .0799; Dα = −.0264, 95% CI [−.1227, .0699], dz = −.113, one-sided p = .2884.

**Conclusions.** Neither dataset provided statistically supported evidence for the locked theta-enhancement or alpha-suppression hypotheses. The ds004706 point estimates were directionally consistent but imprecise, and the PEERS alpha estimate was opposite to the hypothesis. These null primary results do not establish the absence of an effect. A post hoc relaxed-quality analysis of ds004706 including the seven excluded participants gave a theta p = .0205, but it was not confirmatory and was sensitive to single-participant deletion.

## 1. Introduction

Subsequent-memory analyses ask whether neural activity while an item is being encoded differs according to whether that item is later remembered. A large literature has examined encoding-related oscillatory power. Two findings are central here: (i) theta-band (approximately 4–8 Hz) power has been reported to be greater for subsequently recalled words, and (ii) alpha/beta-band power has been reported to be lower for subsequently recalled words (for example, Dougherty et al., 2024). A 2026 preprint by Falkenburg, Broitman and Kahana reported theta enhancement and alpha suppression for later-recalled words and suggested that the pattern may be stronger in poorer learners; that was the direct motivation for the PEERS analysis plan.

These directional predictions have been reported in prior work, so the present study is a conceptual replication, not a blind discovery. We analysed two public datasets with the same spectral definitions and the same subject-level effect size, while preserving each dataset's own session-selection and quality-control rules. We also inspected ds006801 for feasibility, but it could not address the trial-level encoding hypothesis and was not included in any primary test.

## 2. Data sources

### 2.1 PEERS (OpenNeuro ds004395 v2.0.0)

PEERS is a CC0 human single-neuron/EEG dataset of word-list learning and free recall (doi:10.18112/openneuro.ds004395.v2.0.0). The primary task was ltpFR. Among 237 participants with ltpFR metadata, 231 had an events table and an EDF file for the same earliest session. Before inspecting EEG outcomes, we fixed the primary session as each participant's earliest session with both events and EDF, and required at least 30 recalled and 30 not-recalled words. This behavioural-feasibility rule excluded sub-LTP331 and left 230 participants and 58,816 WORD trials (30,910 recalled; 52.55%). Events/labels and non-outcome EEG quality had been inspected before the final plan lock; a fixed, non-random pilot of 30 participants was also analysed while data collection was scaled to the full sample. Analysis was not stopped on the basis of the pilot result.

For each WORD, recall was scored as 1 if the same item_name occurred in a REC_WORD event in the same trial; cross-trial intrusions were not counted as correct, and repeated recalls were treated as a set. After applying the locked EEG quality rules, three participants were excluded because more than 20% of EEG channels were bad (LTP175: 31/124 channels; LTP178: 29; LTP225: 29). One additional participant (LTP156) had invalid event timing (all WORD sample values −1 and onsets −0.002) and was excluded as a data-quality deviation. The final PEERS sample was 226 participants, 55,489 WORD trials and 29,523 recalled words (53.2%).

EEG was recorded at 125 EEG channels (including Cz). Cz was dropped and the remaining 124 channels were filtered 0.5–30 Hz, resampled to 250 Hz and average-referenced. Epochs ran from −0.5 to 1.5 s around WORD onset and were baseline-corrected using −0.2 to 0 s. A channel was marked bad if peak-to-peak amplitude exceeded 150 µV in more than 50% of epochs; epochs with more than 20% of remaining channels above that threshold were dropped. Bad channels were excluded rather than interpolated. Participants with more than 20% bad channels or more than 50% dropped epochs were excluded by the locked rule. Spectral power was computed with a Hann-windowed Welch PSD over 0–1.5 s (nperseg = 256, noverlap = 128, nfft = 512) and over the baseline (nperseg = 50, noverlap = 25, nfft = 512). Band power was averaged within 4–8 Hz and 8–13 Hz, log10-transformed, baseline-subtracted, and averaged over good EEG channels.

### 2.2 ds004706 NiclsCourierReadOnly (OpenNeuro ds004706 v1.0.0)

ds004706 is a CC0 dataset (doi:10.18112/openneuro.ds004706.v1.0.0) containing ReadOnly and ClosedLoop conditions. We used only the ReadOnly condition; ClosedLoop was excluded because its timing is closed-loop manipulated. ReadOnly contained 34 participants and 202 sessions (28,950 WORD events; 20,716 recalled, 71.6%). Before the EEG outcome lock, the primary session was fixed as each participant's earliest ReadOnly session with a complete set of 150 WORDs. This gave 32 participants (one in ses-0, 31 in ses-1; 4,800 WORD trials; 3,356 recalled, 69.9%). Two participants (LTP454 and LTP487) had no complete session and were not eligible. Recall labels used REC_WORD items from the same phase and trial; CUED_REC_WORD, FFR_REC_WORD and REC_WORD_VV events were not used, and practice trials were excluded.

To avoid downloading whole 6.24 GB BDF files, the analysis read only the BDF records needed for the union of 150 WORD windows (−0.5 to 1.5 s around onset; 450 of 7,418 one-second records per session, about 379 MB per session). This partial-BDF reader was used only for ds004706. Epochs were formed at the native 2048 Hz, filtered 0.5–30 Hz with a FIR filter, baseline-corrected using −0.2–0 s, resampled to 250 Hz and average-referenced, giving 500 samples from 0 to 1.496 s. The locked quality rule marked a channel bad if more than 50% of epochs exceeded 150 µV peak-to-peak, excluded a participant if more than 20% of channels were bad, dropped epochs if more than 20% of remaining channels exceeded threshold, and excluded a participant if more than 50% of epochs were dropped. Seven participants exceeded the 20% bad-channel limit and were excluded (LTP457: 31 bad channels; LTP479: 26; LTP484: 32; LTP488: 45; LTP491: 35; LTP494: 31; LTP500: 28; out of 128 EEG channels). The final sample was 25 participants, 3,646 WORD trials, 2,541 recalled words (69.7%), with a mean of 145.84 trials per participant. Alpha and theta were computed with the same Welch settings from the full 0–1.496 s window and the −0.2–0 s baseline.

The ds004706 plan was locked with a SHA-256 file after the behaviour and prior literature had been read and after quality checks on one session that did not condition on recall. A smoke calculation of the primary effect for sub-LTP448 was run after locking and before the batch analysis; no locked analysis choice was changed in response to it. The 004706 analysis is therefore best described as a locally locked conceptual replication of a known directional pattern, not a blind prediction.

### 2.3 ds006801 v1.0.0 (not used in the primary tests)

OpenNeuro ds006801 v1.0.0 (doi:10.18112/openneuro.ds006801.v1.0.0; CC0) contains 21 undergraduate participants in three groups of seven (Active, Passive, Control). EEG was 32-channel ActiChamp at 500 Hz from pre- and post-intervention resting state only. The dataset has no trial-level encoding EEG, no trial-level quiz/recall labels and no continuous learning EEG. It therefore cannot test the present encoding–recall hypothesis. We report this feasibility assessment for transparency; no ds006801 data entered the primary analysis or the sensitivity analyses below.

## 3. Locally locked analysis plans and documented deviations

The original PEERS planning document (v1.1) has SHA-256 `f185098cf507ae6355df157537fe4379bc1760f32a3fec24676cbe4918a3c235`; the ds004706 plan (v1.0) has SHA-256 `64afc6961af44af5f70e06f0bd617e2ee64d685bcbc3c80ae1b9273d05161b44`. Both match the archived files and their accompanying `.sha256` files in `locked_plan/`. The plans were not deposited in OSF or another public registry and carry no independent time-stamped registration. They are unpublished working records that were hash-locked locally; readers should treat them as procedural provenance, not as externally verifiable preregistration.

Several changes occurred before the respective outcome lock: the PEERS plan went through v0.1 → v0.2 (behavioural feasibility threshold and session definition) and v1.0 → v1.1 (a PSD parameter placeholder corrected); the ds004706 plan went through v0.1 → v1.0 (fixed complete-session rule and epoch-level filtering). Early sections of the archived PEERS file retain superseded wording (for example, an interpolation option) from the drafting history; the locked primary definitions are those in its v1.0/v1.1 sections. The ds004706 file contains an internal line citing an earlier SHA-256 record that does not equal the archived file hash; the hash of the archived file is the one in `.sha256`, and the analysis rules themselves are unambiguous. These issues are disclosed in full in `DEVIATIONS.md`.

There were four primary directional tests (two datasets × two bands). α = .025 was allocated to each band within a dataset, matching each locked plan; no uniform correction was applied across all four tests. All four primary p values are at least .079, so the negative conclusion does not depend on a different multiplicity correction. No primary hypothesis or threshold was changed after seeing the outcome.

## 4. Primary results

| Dataset | n; trials (recalled) | Theta D [95% CI]; dz; directional p | Alpha D [95% CI]; dz; directional p |
|---|---:|---|---|
| PEERS ds004395 (ltpFR) | 226; 55,489 (29,523) | +.0094 [−.0089, .0278]; dz = .0675; p = .1557 | +.0201 [.0017, .0385]; dz = .1435; p = .9840 |
| ds004706 ReadOnly | 25; 3,646 (2,541) | +.0546 [−.0231, .1322]; dz = .290; p = .0799 | −.0264 [−.1227, .0699]; dz = −.113; p = .2884 |

All p values are one-sided t-tests across participants in the prespecified direction (theta > 0; alpha < 0) with α = .025 per band. D is the within-participant standardized difference (mean recalled − mean not recalled) / pooled SD of trial-level spectral power. For theta, 113 of 226 PEERS participants and 15 of 25 ds004706 participants had positive Dθ. For alpha, 94 of 226 PEERS participants and 15 of 25 ds004706 participants had negative Dα.

In PEERS, theta showed no support for the predicted enhancement (t(225) = 1.015, p = .1557). Alpha was significantly higher, not lower, for recalled words; the two-sided p = .0321 is an uncorrected, exploratory description of this opposite-direction difference and does not substitute for the locked one-sided H1b test (p = .9840). In ds004706, the point estimates were in the predicted directions, but both confidence intervals crossed zero and neither test passed α = .025 (theta t(24) = 1.451; alpha t(24) = −.566).

## 5. Post hoc sensitivity analyses

The following analyses were specified or computed after the primary results were seen. They are exploratory and do not replace the primary tests.

- **ds004706 with relaxed subject-level quality control (n = 32).** Re-including the seven participants who exceeded the locked 20% bad-channel limit after retaining each participant's good channels gave Dθ = +.0790, SD = .2094, dz = .377, 95% CI [.0034, .1545], one-sided p = .0205; Dα = −.0152, SD = .2698, dz = −.056, p = .3758. The seven excluded participants had a mean Dθ of +.166 (6 of 7 positive), which is why adding them moved theta below .025. In leave-one-out analysis of the 32-participant set, theta p ranged .0067–.0384 and 16 of 32 deletions produced p ≥ .025. This result uses participants excluded by the locked quality rule and is not confirmatory.
- **ds004706 primary sample influence analysis (n = 25).** Leave-one-out theta p ranged .0407–.1508 and alpha p ranged .0842–.4392; no single-participant deletion brought either result below .025. The counts of positive theta effects and negative alpha effects were each 15 of 25 (one-sided sign test p = .212 for each).
- **ds004706 alternative window (300–1300 ms; n = 25).** Using the same preprocessing and 25 valid participants with a 0.3–1.3 s post-onset window (Welch nperseg = 200, noverlap = 100, nfft = 512; same baseline) gave Dθ = +.0279, SD = .1967, dz = .142, p = .242 and Dα = −.0562, SD = .1870, dz = −.301, p = .073. The directions were unchanged; neither result passed .025. Low theta (3–5 Hz) p = .515 and beta (13–30 Hz) p = .878 were also explored and were not significant.
- **PEERS partial-EDF reading check.** For sub-LTP063, analysis of the partial EDF (the record range needed around WORDs) matched analysis of the full EDF on the final values (Dθ = .1066, Dα = .0119) and on bad-channel/epoch decisions. This check was not repeated for all PEERS sessions, and no analogous full-BDF versus partial-BDF numeric comparison was performed for ds004706.
- **No additional primary-band or subject subset was selected to obtain a significant result.** Secondary models mentioned in the PEERS plan (serial-position terms, logistic mixed models, additional bands, alternative sessions) were not run for this report.

## 6. Interpretation and limitations

1. **The primary hypotheses were not supported.** In PEERS the theta estimate was near zero and the alpha estimate was opposite to prediction; in ds004706 both point estimates were in the predicted direction but imprecise. The appropriate statement is that these data do not provide statistically supported evidence for the locked directional hypotheses, not that the effects are absent.
2. **The ds004706 sample was small.** Only 25 of 32 eligible participants (78.1%) survived the locked bad-channel rule (7/32 = 21.9% excluded), with 150 trials per participant and one session per participant. Its confidence intervals are wide and power for small effects is limited; the theta p = .0799 should not be read as evidence of no effect.
3. **The analyses were not blind predictions.** The direction was known from prior reports, including Dougherty et al. (2024); the plans were locally hash-locked but not publicly registered. Some behavioural information, QC information, a PEERS pilot and (for ds004706) one smoke calculation after the lock were part of the working process. The lock is weaker provenance than a public preregistration.
4. **The tests were narrower than the original studies.** The primary outcome was an all-good-channel average of band-specific log power in a single time window. This is not a replication of region-of-interest, time-frequency-cluster or multivariate classifier analyses in Dougherty et al. (2024), and only a subset of available sessions was used. Different tasks, session selection and preprocessing also limit direct comparison.
5. **Multiplicity and secondary analyses.** Four directional primary tests were reported; no uniform correction across all four was applied, although all p values are ≥ .079. Many secondary analyses were not performed; the exploratory α two-sided p = .0321 and the relaxed-QC theta p = .0205 are not confirmatory.
6. **Data-processing limitations.** ds004706 used partial BDF reads and epoch-level filtering; a full-BDF numerical validation was not performed (the PEERS partial-reader check covered one participant only). The ds004706 plan has an internal hash-record inconsistency described in `DEVIATIONS.md`.
7. **ds006801 could not be used** because it lacks the required trial-level encoding EEG and recall outcome; no auxiliary resting-state tests are reported.

## 7. Data and code availability

Raw data are available from OpenNeuro under CC0 licenses: ds004395 v2.0.0 (doi:10.18112/openneuro.ds004395.v2.0.0), ds004706 v1.0.0 (doi:10.18112/openneuro.ds004706.v1.0.0) and ds006801 v1.0.0 (doi:10.18112/openneuro.ds006801.v1.0.0). Raw EEG is not redistributed with this report. Derived result tables, locked plan files, sanitized analysis scripts and a verification script are included in this repository/release. The public code and data release is archived on Zenodo (concept DOI for all versions: https://doi.org/10.5281/zenodo.25705007; this version, 1.0.1: https://doi.org/10.5281/zenodo.25705279).

Quick numeric verification (from the included derived tables only; it does not re-process raw EEG):

```text
python verify_results.py
# PEERS n=226: theta .00944, one-sided p=.15569030; alpha .02012, p=.98395948
# ds004706 n=25: theta .05458, one-sided p=.07992075; alpha -.02640, p=.28844140
```

GitHub: https://github.com/A111222333444555/subsequent-memory-eeg-replication

## 8. AI assistance and responsibility

The data processing, checks, tables and drafts were produced with DeepSeek Harness (DSH), a coding and writing agent. 凛 (Lin), a DSH agent, is credited as an AI assistant for analysis, code and writing; the agent is not a human author. The human author, DONG JiaJun, is responsible for the research and this release. The AI tools used are not authors of the underlying datasets.

## References

- Dougherty, M. R., Chang, W., Rudoler, J. H., Katerman, B. S., Halpern, D. J., Bruska, J. P., Diamond, N. B., & Kahana, M. J. (2024). Neural correlates of memory in a naturalistic spatiotemporal context. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 50(9), 1404–1420. doi:10.1037/xlm0001341. Preprint: doi:10.1101/2022.11.30.518606.
- Falkenburg, B., Broitman, A. W., & Kahana, M. J. (2026). Spectral correlates of encoding distinguish good from poor learners. bioRxiv. doi:10.64898/2026.07.29.741612. (As cited in the locally locked plans.)
- OpenNeuro datasets: PEERS ds004395 v2.0.0 (doi:10.18112/openneuro.ds004395.v2.0.0); ds004706 v1.0.0 (doi:10.18112/openneuro.ds004706.v1.0.0); ds006801 v1.0.0 (doi:10.18112/openneuro.ds006801.v1.0.0).

## Release notes

Version 1.0.1, 2026-12-28. First public release: version 1.0, 2026-12-28. Version 1.0.1 corrects the Zenodo concept/version DOI labeling in the README, reports and citation metadata; the analyses, data and results are unchanged from version 1.0. The related SUMMER single-neuron OOF content-residualization report is a separate study and is not part of this release.