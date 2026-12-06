# Interpretable Temporal Chemometric Fusion for Gas-Transition Detection with Bidirectional Cross-Mixture Validation in Metal-Oxide Sensor Arrays

## Authors

- Vivekanandan N
- Rajeswari K

Pimpri Chinchwad College of Engineering (PCCOE),
Pune, Maharashtra, India.

## Overview

This repository provides the computational materials, numerical results,
figures, supplementary tables and verification audits associated with
an interpretable temporal chemometric framework for event-level
gas-transition detection using a 16-channel metal-oxide sensor array.

The framework integrates development-only standardization, temporal
differencing, responsive-channel selection, robust median fusion,
exponentially weighted moving-average evidence accumulation and
validation-constrained operating-point selection.

## Research Components

1. Chronological development-validation-test partitioning.
2. Development-only standardization and sensor responsiveness ranking.
3. Validation-based detector configuration selection.
4. Conventional baseline and ablation comparisons.
5. Held-out event-level performance evaluation.
6. Bidirectional frozen cross-mixture transfer.
7. Circular moving-block bootstrap uncertainty analysis.
8. Sampling-frequency sensitivity analysis.
9. Computational efficiency evaluation.
10. Cross-mixture sensor responsiveness analysis.

## Principal Results

### Held-out Ethylene-CO Evaluation

| Performance metric | Value |
|---|---:|
| Reference transitions | 71 |
| Detected transitions | 37 |
| Missed transitions | 34 |
| Recall | 0.5211 |
| Alarm precision | 0.9487 |
| Event-level F1-score | 0.6727 |
| False alarms per hour | 0.8555 |
| Median detection delay | 18 s |

### Bidirectional Cross-Mixture Transfer

| Performance metric | CO to CH4 | CH4 to CO |
|---|---:|---:|
| Reference transitions | 351 | 372 |
| Detected transitions | 114 | 150 |
| Recall | 0.3248 | 0.4032 |
| Alarm precision | 0.7917 | 0.8152 |
| F1-score | 0.4606 | 0.5396 |
| False alarms per hour | 2.5843 | 2.9083 |

### Bootstrap Uncertainty Analysis

Circular moving-block bootstrap analysis was performed using
10,000 replicates and block durations of 300, 600, 1200 and
1800 seconds.

For the representative 600-second block duration, the observed
directional recall difference was 0.0784, with a 95% confidence
interval of -0.0194 to 0.1725.

The directional difference was not statistically distinguishable
from zero under the investigated block durations.

### Sampling-Frequency Sensitivity

| Sampling frequency | Adapted detector F1-score |
|---|---:|
| 1 Hz | 0.6545 |
| 2 Hz | 0.5825 |
| 5 Hz | 0.6545 |
| 10 Hz | 0.7119 |
| 100 Hz | 0.7869 |

The adapted detector incorporates fixed-duration temporal
differencing and short-gap alarm merging.

The supplementary sampling-frequency analysis uses common native
transition timestamps. Its 1 Hz result therefore differs from the
original held-out evaluation, which uses downsampled transition
timestamps. The original held-out 1 Hz F1-score is 0.6727; the common-native-reference 1 Hz F1-score is 0.6545. These are distinct evaluation protocols and should not be treated as interchangeable.

### Sensor Responsiveness

- Spearman rank correlation: 0.7176
- Kendall rank correlation: 0.5167
- Top-12 sensor overlap: 91.67%

These results describe empirical sensor responsiveness and do not
establish causal physicochemical mechanisms.

## Repository Structure

    Temporal-Chemometric-Gas-Transition-Detection/
    |
    |-- data/
    |   |-- README.md
    |
    |-- environment/
    |   |-- environment.json
    |
    |-- notebooks/
    |   |-- Dynamic_Gas_Reviewer_Revision_2026.ipynb
    |
    |-- src/
    |   |-- Dynamic_Gas_Reviewer_Revision_2026.py
    |   |-- mosquito_22_08 (1).py
    |
    |-- results/
    |   |-- Additional_Outputs/
    |   |-- Reviewer_Revision_Outputs/
    |       |-- Bootstrap_Analysis/
    |       |-- Sensor_Response_Analysis/
    |
    |-- README.md
    |-- requirements.txt
    |-- FILE_MANIFEST.csv
    |-- .gitignore

## Dataset Availability

The study uses the publicly available dataset:

**Gas Sensor Array under Dynamic Gas Mixtures**

UCI Machine Learning Repository:

https://archive.ics.uci.edu/dataset/322/gas+sensor+array+under+dynamic+gas+mixtures

Required recordings:

- ethylene_CO.txt
- ethylene_methane.txt

The original raw dataset is not redistributed in this repository.
Download it directly from the UCI Machine Learning Repository.

Additional dataset preparation instructions are provided in
[data/README.md](data/README.md).

## Computational Notebook

The original executed computational notebook is available at:

[Dynamic Gas Reviewer Revision Notebook](notebooks/Dynamic_Gas_Reviewer_Revision_2026.ipynb)

[Open in Google Colab](https://colab.research.google.com/github/virayupr/Temporal-Chemometric-Gas-Transition-Detection/blob/main/notebooks/Dynamic_Gas_Reviewer_Revision_2026.ipynb)

The notebook contains the original computational cells and
saved execution outputs.

## Reproduction Instructions

1. Download or clone this repository.
2. Obtain the original dataset from the UCI Machine Learning Repository.
3. Open the computational notebook in Google Colab.
4. Follow the dataset extraction and path configuration instructions.
5. Upload `src/mosquito_22_08 (1).py` and the dataset ZIP named `gas+sensor+array+under+dynamic+gas+mixtures (1).zip` when requested.
6. In a fresh Colab runtime, execute cells from the beginning in order. The second cell executes the original source through Cell 50, including development-only sensor ranking. Do not proceed to the top-12 sweep unless this initialization completes successfully. The sweep creates its output directory before writing results.
7. Compare the generated numerical outputs with the archived results.

The notebook includes Colab-specific operations and may require
manual file uploads and path adjustments.

The exported Python file is provided as a source-code reference
and is not guaranteed to execute as a standalone script.

## Computational Environment

The recorded computational environment and package versions
are available in:

- [environment/environment.json](environment/environment.json)
- [requirements.txt](requirements.txt)

Computational timing measurements may vary across hardware,
software environments and runtime conditions.

## Figures and Supplementary Materials

The final reviewer-revision results are located in:

[Reviewer Revision Outputs](results/Reviewer_Revision_Outputs/)

The repository includes:

- Corrected manuscript Figures 3-6.
- Supplementary Figures S1-S9.
- Supplementary Tables S1-S9.
- Validation and ablation results.
- Comparable false-alarm-budget baseline evaluations.
- Event-level detection and alarm records.
- Bootstrap confidence intervals and directional comparisons.
- Sampling-frequency sensitivity results.
- Computational efficiency benchmarks.
- Sensor responsiveness and ranking comparisons.
- Numerical verification and reproducibility audits.

Supplementary Table S1 corresponds to the comparable false-alarm
baseline results in 16_Comparable_FA_Baseline_Results.csv.

Figures are provided in PNG and PDF formats.

## Historical Outputs

The Additional_Outputs directory contains earlier computational
outputs retained for research traceability.

These historical files may correspond to earlier detector
configurations and should not be used in place of the corrected
manuscript figures and final reviewer-revision results.

For manuscript-related numerical results, use the files in
Reviewer_Revision_Outputs.

## File Integrity

FILE_MANIFEST.csv provides the relative path, file type, size
and SHA-256 checksum of each archived repository file.

The manifest excludes itself and internal Git metadata.

The original research archive was verified against its SHA-256
manifest before transfer to this repository.

## Scientific Limitations

The study is based on two continuous gas-mixture recordings.

Configuration-selection verification and sampling-frequency
sensitivity analyses are retrospective.

Bootstrap confidence intervals quantify conditional
within-recording uncertainty and do not establish
generalization across independent recording populations.

Validation-constrained false-alarm operating points do not
guarantee equivalent false-alarm rates under distribution shift.

The detector is intended for supplementary gas-transition
monitoring and is not validated as a standalone safety-critical
or fire-detection system.

## Reproducibility Status

The original executed notebook, source codes, numerical outputs,
figures and supplementary analyses are archived.

A previous user-run fresh-runtime reproduction reported 129 of 129 numerical checks passing. This is a reported computational result, not a new independent execution of the current repository revision. The exported Python source is synchronized with the notebook code cells; Colab-specific operations remain intentional.

## Citation

Please cite the associated research manuscript:

Vivekanandan N and Rajeswari K.
Interpretable Temporal Chemometric Fusion for Gas-Transition
Detection with Bidirectional Cross-Mixture Validation in
Metal-Oxide Sensor Arrays.

Publication details and DOI will be updated after publication.
