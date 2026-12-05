# Interpretable Temporal Chemometric Fusion for Gas-Transition Detection with Bidirectional Cross-Mixture Validation in Metal-Oxide Sensor Arrays

Vivekanandan N and Rajeswari K, Pimpri Chinchwad College of Engineering, Pune, India.

## Overview
Development-only standardization, temporal differencing, responsive-channel selection, median fusion, EWMA and validation-constrained threshold selection for event-level gas-transition detection.

## Reported results
| Evaluation | Recall | Precision | F1 |
|---|---:|---:|---:|
| Original held-out ethylene–CO | 0.5211 | 0.9487 | 0.6727 |
| CO to methane | 0.3248 | 0.7917 | 0.4606 |
| Methane to CO | 0.4032 | 0.8152 | 0.5396 |

Original held-out evaluation: 37/71 transitions, 0.8555 false alarms/hour, median delay 18 s. Circular moving-block bootstrap (600 s blocks, 10,000 repetitions per setting) gives a directional recall difference of 0.0784 (95% CI −0.0194 to 0.1725). The retrospective sampling-frequency analysis uses common native transition timestamps: adapted F1 0.6545 at 1 Hz and 0.7869 at 100 Hz. Top-12 sensor overlap: 11/12.

## Reproduction
Obtain the original UCI Gas Sensor Array under Dynamic Gas Mixtures dataset (see data/README.md). The intended execution environment is Google Colab. The original source and revision notebook, generated tables, figures and audits are pending upload. This repository is not yet a complete reproducibility archive.

## Limitations
Two continuous recordings; retrospective configuration-selection and sampling-frequency analyses; conditional bootstrap uncertainty. Not validated as a standalone safety-critical or fire detector.

## Citation
Manuscript publication details pending.
