# Interpretable Temporal Chemometric Fusion for Gas-Transition
# Detection with Bidirectional Cross-Mixture Validation
# in Metal-Oxide Sensor Arrays

## Authors

- Vivekanandan N
- Rajeswari K

Pimpri Chinchwad College of Engineering (PCCOE),
Pune, Maharashtra, India.

## Overview

This repository contains the computational materials and
numerical results associated with the study of interpretable
event-level gas-transition detection using a 16-channel
metal-oxide sensor array.

## Research components

1. Development-only standardization and sensor ranking
2. Robust median fusion and EWMA evidence accumulation
3. Validation-constrained operating-point selection
4. Conventional baseline and ablation comparisons
5. Bidirectional frozen cross-mixture transfer
6. Circular moving-block bootstrap uncertainty analysis
7. Sampling-frequency sensitivity analysis
8. Computational efficiency evaluation
9. Cross-mixture sensor responsiveness analysis

## Principal results

Original held-out ethylene-CO evaluation:

- Detected events: 37/71
- Recall: 0.5211
- Alarm precision: 0.9487
- Event-level F1-score: 0.6727
- False alarms per hour: 0.8555
- Median detection delay: 18 s

Frozen cross-mixture transfer:

- CO to CH4 F1-score: 0.4606
- CH4 to CO F1-score: 0.5396

Sampling-frequency sensitivity:

- Adapted 1 Hz F1-score: 0.6545
- Adapted 100 Hz F1-score: 0.7869

The sampling-frequency analysis uses common native transition
timestamps and a different event reference from the original
1 Hz evaluation.

Sensor responsiveness:

- Spearman rank correlation: 0.7176
- Kendall rank correlation: 0.5167
- Top-12 sensor overlap: 91.67%

## Repository structure

- notebooks/: Output-free Colab notebook reconstructed from the exported revision cells
- `mosquito_22_08 (1).py`: Original Python source
- `Dynamic_Gas_Reviewer_Revision_2026.py`: Exported revision code
- results/: Numerical outputs, tables and audits
- data/: Original dataset access instructions
- environment/: Software environment information
- requirements.txt: Recorded package versions


## Reproduction

1. Download the original UCI dataset.
2. Open [the revision notebook](https://colab.research.google.com/github/virayupr/Temporal-Chemometric-Gas-Transition-Detection/blob/main/notebooks/Dynamic_Gas_Reviewer_Revision_2026.ipynb) in Google Colab.
3. Upload the original Python source when requested.
4. Follow the notebook's dataset preparation instructions.
5. Execute the computational cells in the documented order.

The notebook contains Colab-specific operations and may
require manual file uploads and path adjustments.

The exported Python file is a source-code reference and
is not guaranteed to execute as a standalone script.

## Scientific limitations

The analysis is based on two continuous gas-mixture
recordings. Configuration-selection verification and
sampling-frequency sensitivity analyses are retrospective.

The detector is intended for supplementary gas-transition
monitoring and is not validated as a standalone
safety-critical or fire-detection system.

## Archive status

The source code, output-free notebook and numerical outputs are available. The original executed notebook, standalone figure files and complete checksum manifest have not yet been verified or uploaded in full. The reconstructed notebook has not been executed end-to-end in a fresh runtime. Figures can be regenerated using the analysis cells. Bootstrap intervals describe conditional within-recording uncertainty; directional differences are not statistically distinguishable under the investigated block lengths.

## Citation

Please cite the associated manuscript.
Publication details will be updated after acceptance.
