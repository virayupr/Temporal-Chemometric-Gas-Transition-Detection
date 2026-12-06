# Temporal Chemometric Gas-Transition Detection
# Exported from the research revision notebook.
# Contains Colab-specific and interactive operations.
# The notebook is the primary execution interface.


# =================================================================
# NOTEBOOK CELL 1
# =================================================================

from google.colab import files

uploaded = files.upload()

# =================================================================
# NOTEBOOK CELL 2
# =================================================================

import re
from pathlib import Path

# Use the actual uploaded filenames
source_file = Path("mosquito_22_08 (1).py")

dataset_file = Path(
    "gas+sensor+array+under+dynamic+gas+mixtures (1).zip"
)

# Verify both files
assert source_file.exists(), "Python source file not found."
assert dataset_file.exists(), "Dataset ZIP file not found."

print("Both files verified successfully.")

# Read original source code
source_code = source_file.read_text(encoding="utf-8")

# Stop before Cell 51
pattern = r"# CELL 51: HELD-OUT TEST ABLATION"

match = re.search(pattern, source_code)

if match is None:
    raise ValueError("Cell 51 marker not found.")

validation_code = source_code[:match.start()]

# Avoid uploading the dataset again
validation_code = validation_code.replace(
    "uploaded = files.upload()",
    f"uploaded = {{{str(dataset_file)!r}: None}}"
)

print("Original source code loaded.")
print("Code extracted up to Cell 50.")
print("Dataset:", dataset_file)
print("Starting execution...\n")

# Execute original code
exec(
    compile(
        validation_code,
        "original_validation_code",
        "exec"
    ),
    globals()
)

# =================================================================
# NOTEBOOK CELL 3
# =================================================================

from pathlib import Path
import json
OUTPUT = Path('Reviewer_Revision_Outputs')
OUTPUT.mkdir(parents=True, exist_ok=True)

# ============================================================
# COMPLETE TOP-12 VALIDATION THRESHOLD SWEEP
# ============================================================

selected_sensors = ranked_sensors[:12]

dev_raw = aggregate_sensor_changes(
    dev_delta,
    selected_sensors,
    "median"
)

val_raw = aggregate_sensor_changes(
    val_delta,
    selected_sensors,
    "median"
)

best, full_results, dev_scores, val_scores = (
    tune_ablation_variant(
        name="Top-12 Median + EWMA",
        dev_raw=dev_raw,
        val_raw=val_raw,
        apply_ewma=True,
        alpha=0.4
    )
)

top12_validation = pd.DataFrame(full_results)

top12_validation = top12_validation.sort_values(
    "Percentile"
).reset_index(drop=True)

print("=" * 65)
print("TOP-12 COMPLETE VALIDATION THRESHOLD SWEEP")
print("=" * 65)

display(top12_validation.round(6))

print("\nSelected operating point:")
print(best)

print("\nSelected sensors:")
print(selected_sensors)

top12_validation.to_csv(
    OUTPUT / "03_Top12_Threshold_Validation.csv",
    index=False
)

# Save frozen configuration
frozen_config = {
    "variant": "Top-12 Median + EWMA",
    "sensors": list(selected_sensors),
    "aggregation": "median",
    "ewma_alpha": 0.4,
    "percentile": float(best["Percentile"]),
    "threshold": float(best["Threshold"]),
    "detection_window_seconds": 30.0,
    "gap_tolerance": 1,
    "false_alarm_limit": 3.0,
    "validation_recall": float(best["Event_Recall"]),
    "validation_precision": float(best["Alarm_Precision"]),
    "validation_f1": float(best["Event_F1"]),
    "validation_false_alarms_per_hour": float(
        best["False_Alarms_per_Hour"]
    )
}

with open(
    OUTPUT / "04_Frozen_Configuration.json",
    "w"
) as f:
    json.dump(frozen_config, f, indent=4)

print("\nFrozen configuration saved.")

# =================================================================
# NOTEBOOK CELL 4
# =================================================================

from pathlib import Path
import json
import numpy as np
import pandas as pd

OUTPUT = Path("Reviewer_Revision_Outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

top12_validation.to_csv(
    OUTPUT / "03_Top12_Threshold_Validation.csv",
    index=False
)

print("Output directory created successfully.")
print("Top-12 validation results saved successfully.")

display(top12_validation)

# =================================================================
# NOTEBOOK CELL 5
# =================================================================

# ============================================================
# COMPLETE TOP-12 VALIDATION THRESHOLD SWEEP
# ============================================================

selected_sensors = ranked_sensors[:12]

dev_raw = aggregate_sensor_changes(
    dev_delta,
    selected_sensors,
    "median"
)

val_raw = aggregate_sensor_changes(
    val_delta,
    selected_sensors,
    "median"
)

best, full_results, dev_scores, val_scores = (
    tune_ablation_variant(
        name="Top-12 Median + EWMA",
        dev_raw=dev_raw,
        val_raw=val_raw,
        apply_ewma=True,
        alpha=0.4
    )
)

top12_validation = pd.DataFrame(full_results)

top12_validation = top12_validation.sort_values(
    "Percentile"
).reset_index(drop=True)

print("=" * 65)
print("TOP-12 COMPLETE VALIDATION THRESHOLD SWEEP")
print("=" * 65)

display(top12_validation.round(6))

print("\nSelected operating point:")
print(best)

print("\nSelected sensors:")
print(selected_sensors)

top12_validation.to_csv(
    OUTPUT / "03_Top12_Threshold_Validation.csv",
    index=False
)

# Save frozen configuration
frozen_config = {
    "variant": "Top-12 Median + EWMA",
    "sensors": list(selected_sensors),
    "aggregation": "median",
    "ewma_alpha": 0.4,
    "percentile": float(best["Percentile"]),
    "threshold": float(best["Threshold"]),
    "detection_window_seconds": 30.0,
    "gap_tolerance": 1,
    "false_alarm_limit": 3.0,
    "validation_recall": float(best["Event_Recall"]),
    "validation_precision": float(best["Alarm_Precision"]),
    "validation_f1": float(best["Event_F1"]),
    "validation_false_alarms_per_hour": float(
        best["False_Alarms_per_Hour"]
    )
}

with open(
    OUTPUT / "04_Frozen_Configuration.json",
    "w"
) as f:
    json.dump(frozen_config, f, indent=4)

print("\nFrozen configuration saved.")

# =================================================================
# NOTEBOOK CELL 6
# =================================================================

import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.labelsize": 13,
    "legend.fontsize": 11,
    "axes.linewidth": 1.2
})

df = top12_validation

selected_p = float(best["Percentile"])

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(
    df["Percentile"],
    df["Event_Recall"],
    marker="o",
    linewidth=2,
    label="Event recall"
)

ax.plot(
    df["Percentile"],
    df["Alarm_Precision"],
    marker="s",
    linewidth=2,
    label="Alarm precision"
)

ax.plot(
    df["Percentile"],
    df["Event_F1"],
    marker="^",
    linewidth=2,
    label="Event F1-score"
)

ax.axvline(
    selected_p,
    linestyle="--",
    color="black",
    linewidth=1.5,
    label=f"Selected percentile = {selected_p:g}"
)

ax.set_xlabel("Development-score percentile")
ax.set_ylabel("Metric value")

ax.set_ylim(0, 1.05)
ax.set_xlim(89.5, 100.2)

ax.grid(
    True,
    linestyle="--",
    alpha=0.3
)

ax.legend(loc="best")

fig.tight_layout()

fig.savefig(
    OUTPUT / "Fig_3_Corrected_Top12_Validation.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT / "Fig_3_Corrected_Top12_Validation.pdf",
    bbox_inches="tight"
)

plt.show()

# =================================================================
# NOTEBOOK CELL 7
# =================================================================

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(
    df["Percentile"],
    df["False_Alarms_per_Hour"],
    marker="o",
    linewidth=2,
    label="Validation false alarms"
)

ax.axhline(
    3.0,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label="False-alarm constraint = 3/h"
)

ax.axvline(
    selected_p,
    color="black",
    linestyle=":",
    linewidth=1.5,
    label=f"Selected percentile = {selected_p:g}"
)

ax.scatter(
    [selected_p],
    [float(best["False_Alarms_per_Hour"])],
    s=100,
    color="black",
    zorder=5
)

ax.set_xlabel("Development-score percentile")
ax.set_ylabel("False-alarm episodes per hour")

ax.set_xlim(89.5, 100.2)
ax.set_ylim(bottom=0)

ax.grid(
    True,
    linestyle="--",
    alpha=0.3
)

ax.legend(loc="best")

fig.tight_layout()

fig.savefig(
    OUTPUT / "Fig_4_Corrected_Top12_False_Alarms.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT / "Fig_4_Corrected_Top12_False_Alarms.pdf",
    bbox_inches="tight"
)

plt.show()

# =================================================================
# NOTEBOOK CELL 8
# =================================================================

expected = {
    "Percentile": 94,
    "Threshold": 0.042303,
    "Event_Recall": 0.6711,
    "Alarm_Precision": 0.9107,
    "Event_F1": 0.7727,
    "False_Alarms_per_Hour": 2.1387
}

checks = []

for metric, reference in expected.items():

    actual = float(best[metric])

    checks.append({
        "Metric": metric,
        "Previously_Reported": reference,
        "Recomputed": actual,
        "Absolute_Difference": abs(actual-reference),
        "Status": (
            "PASS"
            if np.isclose(
                actual,
                reference,
                atol=0.0001,
                rtol=0
            )
            else "INVESTIGATE"
        )
    })

verification = pd.DataFrame(checks)

display(verification)

verification.to_csv(
    OUTPUT / "05_Numerical_Verification.csv",
    index=False
)

if (verification["Status"] == "PASS").all():
    print("All reference values reproduced.")
else:
    print("Discrepancies detected. Investigate before submission.")

# =================================================================
# NOTEBOOK CELL 9
# =================================================================

import shutil
from google.colab import files

shutil.make_archive(
    "Reviewer_Revision_Validation_Results",
    "zip",
    root_dir=OUTPUT
)

files.download(
    "Reviewer_Revision_Validation_Results.zip"
)

# =================================================================
# NOTEBOOK CELL 10
# =================================================================

# ============================================================
# STEP 10: FROZEN TOP-12 HELD-OUT EVALUATION
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

OUTPUT = Path("Reviewer_Revision_Outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

# Load frozen validation-selected configuration
with open(OUTPUT / "04_Frozen_Configuration.json") as f:
    config = json.load(f)

final_sensors = config["sensors"]
final_threshold = float(config["threshold"])
final_alpha = float(config["ewma_alpha"])

print("Frozen sensors:", final_sensors)
print("Frozen threshold:", final_threshold)
print("EWMA alpha:", final_alpha)

# Generate held-out detector scores
final_test_raw = aggregate_sensor_changes(
    test_delta,
    final_sensors,
    "median"
)

final_test_scores = ewma(
    final_test_raw,
    alpha=final_alpha
)

# Original event-level evaluation function
final_test_result = evaluate_alarm_episodes(
    test,
    final_test_scores,
    final_threshold,
    detection_window=30.0,
    gap_tolerance=1
)

# Extract scalar performance metrics
test_summary = {
    key: value
    for key, value in final_test_result.items()
    if key not in ["episodes", "matches"]
}

test_summary_df = pd.DataFrame([test_summary])

print("\nFINAL TOP-12 HELD-OUT PERFORMANCE")
display(test_summary_df.T)

# Save summary
test_summary_df.to_csv(
    OUTPUT / "06_Final_Top12_Test_Summary.csv",
    index=False
)

# Save individual alarm episodes
final_test_result["episodes"].to_csv(
    OUTPUT / "07_Final_Top12_Alarm_Episodes.csv",
    index=False
)

# Save individual event-matching records
final_test_result["matches"].to_csv(
    OUTPUT / "08_Final_Top12_Event_Matching.csv",
    index=False
)

print("\nHeld-out evaluation completed.")

# =================================================================
# NOTEBOOK CELL 11
# =================================================================

# ============================================================
# STEP 11: HELD-OUT NUMERICAL VERIFICATION
# ============================================================

expected_test = {
    "events": 71,
    "detected_events": 37,
    "missed_events": 34,
    "alarm_episodes": 39,
    "matched_alarm_episodes": 37,
    "false_alarm_episodes": 2,
    "event_recall": 0.5211,
    "alarm_precision": 0.9487,
    "event_f1": 0.6727,
    "false_alarms_per_hour": 0.8555,
    "mean_delay_s": 19.70,
    "median_delay_s": 18.0,
    "max_delay_s": 30.0
}

checks = []

for metric, reference in expected_test.items():

    actual = float(final_test_result[metric])

    tolerance = (
        0.01 if metric == "mean_delay_s"
        else 0.0001
    )

    passed = np.isclose(
        actual,
        reference,
        atol=tolerance,
        rtol=0
    )

    checks.append({
        "Metric": metric,
        "Expected": reference,
        "Recomputed": actual,
        "Absolute_Difference": abs(actual-reference),
        "Status": "PASS" if passed else "INVESTIGATE"
    })

test_verification = pd.DataFrame(checks)

display(test_verification)

test_verification.to_csv(
    OUTPUT / "09_Heldout_Numerical_Verification.csv",
    index=False
)

if (test_verification["Status"] == "PASS").all():
    print("All held-out reference values reproduced.")
else:
    raise RuntimeError(
        "Discrepancies detected. Verify before plotting."
    )

# =================================================================
# NOTEBOOK CELL 12
# =================================================================

# ============================================================
# STEP 12: CORRECTED FIGURE 5
# DETECTOR RESPONSE AND TRUE TRANSITION EVENTS
# ============================================================

assert (
    test_verification["Status"] == "PASS"
).all(), "Complete numerical verification first."

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.labelsize": 13,
    "legend.fontsize": 11,
    "axes.linewidth": 1.2
})

test_time = test["time"].to_numpy()

true_event_times = test.loc[
    test["transition_event"] == 1,
    "time"
].to_numpy()

scores = np.asarray(final_test_scores)

fig, ax = plt.subplots(figsize=(12, 5))

# True gas-transition events
for i, event_time in enumerate(true_event_times):

    ax.axvline(
        event_time,
        color="gray",
        alpha=0.25,
        linewidth=0.8,
        label="True transition event" if i == 0 else None
    )

# Final Top-12 detector score
ax.plot(
    test_time,
    scores,
    color="tab:blue",
    linewidth=1.2,
    label="Top-12 detector score"
)

# Frozen operating threshold
ax.axhline(
    final_threshold,
    color="tab:red",
    linestyle="--",
    linewidth=1.5,
    label=f"Operating threshold = {final_threshold:.6f}"
)

ax.set_xlabel("Time (s)")
ax.set_ylabel("Detector score")

ax.set_xlim(test_time.min(), test_time.max())
ax.set_ylim(bottom=0)

ax.legend(loc="upper right")

fig.tight_layout()

fig.savefig(
    OUTPUT / "Fig_5_Corrected_Top12_Detector_Response.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT / "Fig_5_Corrected_Top12_Detector_Response.pdf",
    bbox_inches="tight"
)

plt.show()

# Export underlying figure data
pd.DataFrame({
    "Time_s": test_time,
    "Detector_Score": scores,
    "Operating_Threshold": final_threshold,
    "True_Transition_Event":
        test["transition_event"].to_numpy()
}).to_csv(
    OUTPUT / "10_Fig5_Source_Data.csv",
    index=False
)

# =================================================================
# NOTEBOOK CELL 13
# =================================================================

# ============================================================
# STEP 13: CORRECTED FIGURE 6
# DETECTION DELAY HISTOGRAM
# ============================================================

matches = final_test_result["matches"].copy()

detected_matches = matches.loc[
    matches["detected"] == 1
].copy()

delays = detected_matches["delay_s"].to_numpy()

# Mandatory consistency checks
assert len(delays) == 37, "Expected 37 detected events."
assert np.all(np.isfinite(delays))
assert np.all(delays >= 0)
assert np.all(delays <= 30.0)

mean_delay = np.mean(delays)
median_delay = np.median(delays)
max_delay = np.max(delays)

print("Detected events:", len(delays))
print("Mean delay:", mean_delay)
print("Median delay:", median_delay)
print("Maximum delay:", max_delay)

# Fixed histogram bins of 2 seconds
bins = np.arange(0, 32, 2)

fig, ax = plt.subplots(figsize=(8, 5))

counts, edges, patches = ax.hist(
    delays,
    bins=bins,
    color="tab:blue",
    edgecolor="black",
    alpha=0.85
)

# Verify histogram contains all detected events
assert int(counts.sum()) == 37

# Median delay marker
ax.axvline(
    median_delay,
    color="tab:red",
    linestyle="--",
    linewidth=1.8,
    label=f"Median delay = {median_delay:.1f} s"
)

# Add actual counts above non-empty bars
for count, left, right in zip(
    counts,
    edges[:-1],
    edges[1:]
):
    if count > 0:
        ax.text(
            (left + right) / 2,
            count + 0.15,
            str(int(count)),
            ha="center",
            va="bottom",
            fontsize=10
        )

ax.set_xlabel("Detection delay (s)")
ax.set_ylabel("Detected transition events")

ax.set_xlim(0, 31)
ax.set_ylim(0, max(counts) + 2)

ax.set_xticks(np.arange(0, 31, 5))

from matplotlib.ticker import MaxNLocator
ax.yaxis.set_major_locator(MaxNLocator(integer=True))

ax.legend(loc="upper left")

ax.text(
    0.97, 0.95,
    f"n = {len(delays)}\n"
    f"Mean = {mean_delay:.2f} s",
    transform=ax.transAxes,
    ha="right",
    va="top"
)

fig.tight_layout()

fig.savefig(
    OUTPUT / "Fig_6_Corrected_Top12_Detection_Delay.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT / "Fig_6_Corrected_Top12_Detection_Delay.pdf",
    bbox_inches="tight"
)

plt.show()

# Export actual histogram counts
histogram_df = pd.DataFrame({
    "Bin_Start_s": edges[:-1],
    "Bin_End_s": edges[1:],
    "Detected_Events": counts.astype(int)
})

display(histogram_df)

print("Total histogram count:", int(counts.sum()))

histogram_df.to_csv(
    OUTPUT / "11_Fig6_Histogram_Counts.csv",
    index=False
)

detected_matches.to_csv(
    OUTPUT / "12_Fig6_Individual_Detection_Delays.csv",
    index=False
)

# =================================================================
# NOTEBOOK CELL 14
# =================================================================

# ============================================================
# STEP 14: DOWNLOAD COMPLETE REVISED RESULTS
# ============================================================

import shutil
from google.colab import files

archive = shutil.make_archive(
    "Reviewer_Revision_Validation_and_Test_Results",
    "zip",
    root_dir=OUTPUT
)

print("ZIP file created:", archive)

files.download(archive)

# =================================================================
# NOTEBOOK CELL 15
# =================================================================

# ============================================================
# STEP 15: COMPLETE VALIDATION-ONLY ABLATION ANALYSIS
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT = Path("Reviewer_Revision_Outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

FA_LIMIT = 3.0

validation_rows = []
all_threshold_sweeps = []

assert len(ablation_variants) == 7

for variant in ablation_variants:

    name = variant["name"]
    sensors = variant["sensors"]
    aggregation = variant["aggregation"]
    use_ewma = variant["ewma"]

    print("Evaluating:", name)

    # Development-only aggregation
    ab_dev_raw = aggregate_sensor_changes(
        dev_delta,
        sensors,
        aggregation
    )

    # Validation aggregation
    ab_val_raw = aggregate_sensor_changes(
        val_delta,
        sensors,
        aggregation
    )

    # Original threshold tuning function
    ab_best, ab_sweep, _, _ = tune_ablation_variant(
        name=name,
        dev_raw=ab_dev_raw,
        val_raw=ab_val_raw,
        apply_ewma=use_ewma,
        alpha=0.4
    )

    ab_sweep = pd.DataFrame(ab_sweep).copy()

    ab_sweep["Sensors"] = len(sensors)
    ab_sweep["Aggregation"] = aggregation
    ab_sweep["EWMA"] = use_ewma

    all_threshold_sweeps.append(ab_sweep)

    # Apply strict false-alarm constraint
    eligible_points = ab_sweep.loc[
        ab_sweep["False_Alarms_per_Hour"] <= FA_LIMIT
    ].copy()

    if eligible_points.empty:

        print("No eligible operating point:", name)

        validation_rows.append({
            "Variant": name,
            "Sensors": len(sensors),
            "Eligible": False
        })

        continue

    # Select using validation metrics only
    selected = eligible_points.sort_values(
        ["Event_F1", "False_Alarms_per_Hour"],
        ascending=[False, True]
    ).iloc[0]

    validation_rows.append({
        "Variant": name,
        "Sensors": len(sensors),
        "Percentile": selected["Percentile"],
        "Threshold": selected["Threshold"],
        "Event_Recall": selected["Event_Recall"],
        "Alarm_Precision": selected["Alarm_Precision"],
        "Event_F1": selected["Event_F1"],
        "False_Alarms_per_Hour":
            selected["False_Alarms_per_Hour"],
        "Mean_Delay_s": selected["Mean_Delay_s"],
        "Median_Delay_s": selected["Median_Delay_s"],
        "Eligible": True
    })

# Complete ablation table
validation_ablation = pd.DataFrame(validation_rows)

# Complete threshold sweeps
complete_sweeps = pd.concat(
    all_threshold_sweeps,
    ignore_index=True
)

assert len(complete_sweeps) == 84

validation_ablation.to_csv(
    OUTPUT / "01_Ablation_Validation.csv",
    index=False
)

complete_sweeps.to_csv(
    OUTPUT / "13_All_Configurations_Threshold_Sweeps.csv",
    index=False
)

print("\nCOMPLETE VALIDATION ABLATION RESULTS")

display(validation_ablation.round(6))

print("\nTotal operating points:", len(complete_sweeps))

# =================================================================
# NOTEBOOK CELL 16
# =================================================================

# ============================================================
# STEP 16: VALIDATION-ONLY CONFIGURATION RANKING
# ============================================================

validation_ranking = validation_ablation.loc[
    validation_ablation["Eligible"] == True
].copy()

validation_ranking = validation_ranking.sort_values(
    ["Event_F1", "False_Alarms_per_Hour"],
    ascending=[False, True]
).reset_index(drop=True)

if validation_ranking.empty:
    raise RuntimeError("No eligible configuration.")

validation_ranking.insert(
    0,
    "Rank",
    np.arange(1, len(validation_ranking) + 1)
)

validation_ranking.to_csv(
    OUTPUT / "02_Validation_Configuration_Ranking.csv",
    index=False
)

print("=" * 65)
print("VALIDATION-ONLY CONFIGURATION RANKING")
print("=" * 65)

display(validation_ranking.round(6))

validation_winner = validation_ranking.iloc[0]

print("\nBEST VALIDATION CONFIGURATION")
print(validation_winner.to_string())

# Verify against frozen configuration
assert validation_winner["Variant"] == (
    "Top-12 Median + EWMA"
), "Unexpected validation winner."

assert validation_winner["Percentile"] == 94

assert np.isclose(
    validation_winner["Threshold"],
    0.04230292699780656,
    atol=1e-10,
    rtol=0
)

assert np.isclose(
    validation_winner["Event_F1"],
    0.7727272727,
    atol=1e-6,
    rtol=0
)

print("\nPASS: Top-12 is the validation winner.")
print("PASS: Selected percentile is 94.")
print("PASS: Frozen threshold reproduced.")
print("PASS: Validation F1-score reproduced.")

# =================================================================
# NOTEBOOK CELL 17
# =================================================================

# ============================================================
# STEP 18: VALIDATION ABLATION COMPARISON FIGURE
# ============================================================

plot_ablation = validation_ranking.sort_values(
    "Event_F1",
    ascending=True
)

colors = [
    "tab:green"
    if name == "Top-12 Median + EWMA"
    else "tab:blue"
    for name in plot_ablation["Variant"]
]

fig, ax = plt.subplots(figsize=(9, 5.5))

bars = ax.barh(
    plot_ablation["Variant"],
    plot_ablation["Event_F1"],
    color=colors,
    edgecolor="black",
    linewidth=0.5
)

for bar, value in zip(
    bars,
    plot_ablation["Event_F1"]
):
    ax.text(
        value + 0.012,
        bar.get_y() + bar.get_height()/2,
        f"{value:.4f}",
        va="center",
        fontsize=11
    )

ax.set_xlabel("Validation event-level F1-score")
ax.set_ylabel("Detector configuration")

ax.set_xlim(0, 1.0)
ax.grid(axis="x", linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

fig.tight_layout()

fig.savefig(
    OUTPUT / "Fig_S1_Validation_Ablation.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT / "Fig_S1_Validation_Ablation.pdf",
    bbox_inches="tight"
)

plt.show()

# =================================================================
# NOTEBOOK CELL 18
# =================================================================

# ============================================================
# STEP 19: DOWNLOAD ALL AUDITED RESULTS
# ============================================================

import shutil
from google.colab import files

archive = shutil.make_archive(
    "Reviewer_Revision_Complete_Ablation_Audit",
    "zip",
    root_dir=OUTPUT
)

files.download(archive)

# =================================================================
# NOTEBOOK CELL 19
# =================================================================

# ============================================================
# STEP 17A: IDENTIFY EXISTING BASELINE FUNCTIONS AND VARIABLES
# ============================================================

import inspect
import pandas as pd
import numpy as np

keywords = [
    "ewma", "cusum", "forest", "baseline",
    "threshold", "score", "match", "event",
    "validation", "train", "test", "dev",
    "feature", "alarm", "rf_", "scaler"
]

print("=" * 70)
print("AVAILABLE FUNCTIONS")
print("=" * 70)

for name, obj in sorted(list(globals().items())):
    if inspect.isfunction(obj):
        if any(k in name.lower() for k in keywords):
            print(f"{name}{inspect.signature(obj)}")

print("\n" + "=" * 70)
print("AVAILABLE VARIABLES")
print("=" * 70)

for name, obj in sorted(list(globals().items())):
    if name.startswith("_"):
        continue

    if any(k in name.lower() for k in keywords):
        if isinstance(obj, (pd.DataFrame, pd.Series, np.ndarray)):
            print(f"{name}: {type(obj).__name__}, shape={obj.shape}")

        elif isinstance(obj, (list, tuple, dict)):
            print(f"{name}: {type(obj).__name__}, length={len(obj)}")

print("\nSTEP 17A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 20
# =================================================================

# ============================================================
# STEP 17B.1: INSPECT ORIGINAL BASELINE CONFIGURATIONS
# ============================================================

import numpy as np
import pandas as pd

baseline_tables = {
    "Conventional EWMA": ewma_val_df,
    "Conventional CUSUM": cusum_val_df,
    "Random Forest": rf_val_df,
    "Top-12 Median + EWMA": top12_validation
}

for name, table in baseline_tables.items():

    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    print("Shape:", table.shape)
    print("Columns:", table.columns.tolist())

    display(table.head(5))

print("\nEWMA alpha values:")
print(ewma_alphas)

print("\nCUSUM k values:")
print(cusum_k_values)

print("\nRandom Forest configurations:")
print(rf_configs)

print("\nRandom Forest model keys:")
print(list(rf_models.keys()))

print("\nBest original EWMA configuration:")
print(best_ewma.to_string())

print("\nBest original CUSUM configuration:")
print(best_cusum.to_string())

print("\nComplete ablation sweep columns:")
print(complete_sweeps.columns.tolist())

print("\nSTEP 17B.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 21
# =================================================================

# ============================================================
# STEP 17B.2: AUDIT ORIGINAL BASELINE SOURCE CODE
# ============================================================

from pathlib import Path

source_path = Path("mosquito_22_08 (1).py")

if not source_path.exists():
    source_path = Path("mosquito_22_08.py")

assert source_path.exists(), "Original source file not found."

source_lines = source_path.read_text(
    encoding="utf-8"
).splitlines()

search_terms = [
    "ewma_validation_results =",
    "cusum_validation_results =",
    "rf_validation_results =",
    "rf_models =",
    "X_dev_rf =",
    "test_rf_probability =",
    "test_cusum_scores =",
    "test_ewma_scores ="
]

for term in search_terms:

    print("\n" + "=" * 70)
    print("SOURCE SEARCH:", term)
    print("=" * 70)

    found = False

    for i, line in enumerate(source_lines):

        if term in line:

            found = True

            start = max(0, i - 8)
            end = min(len(source_lines), i + 65)

            for j in range(start, end):
                print(f"{j+1}: {source_lines[j]}")

            break

    if not found:
        print("Exact expression not found.")

print("\nSTEP 17B.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 22
# =================================================================

# ============================================================
# STEP 17C: COMMON FALSE-ALARM BUDGET CONFIGURATION SELECTION
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path

OUTPUT = Path(OUTPUT)
OUTPUT.mkdir(parents=True, exist_ok=True)

FA_BUDGETS = [0.5, 1.0, 2.0, 3.0]

# ------------------------------------------------------------
# 1. Assemble the complete validation sweep
# ------------------------------------------------------------

ewma_sweep = ewma_val_df.copy()
ewma_sweep["Method"] = "Tuned EWMA"

cusum_sweep = cusum_val_df.copy()
cusum_sweep["Method"] = "Tuned CUSUM"

rf_sweep = rf_val_df.copy()
rf_sweep["Method"] = "Tuned Random Forest"

rf_sweep["Threshold"] = rf_sweep[
    "Probability_Threshold"
]

median16_sweep = complete_sweeps.loc[
    complete_sweeps["Variant"] == "Median-16 + EWMA"
].copy()

median16_sweep["Method"] = "Median-16 + EWMA"

top12_sweep = top12_validation.copy()
top12_sweep["Method"] = "Top-12 Median + EWMA"

baseline_sweep = pd.concat(
    [
        ewma_sweep,
        cusum_sweep,
        rf_sweep,
        median16_sweep,
        top12_sweep
    ],
    ignore_index=True,
    sort=False
)

baseline_sweep.to_csv(
    OUTPUT / "14_Baseline_Validation_Sweep.csv",
    index=False
)

print("=" * 70)
print("COMPLETE BASELINE VALIDATION SWEEP")
print("=" * 70)

display(
    baseline_sweep.groupby("Method")
    .size()
    .rename("Operating_Points")
    .to_frame()
)

assert len(baseline_sweep) == 193

# ------------------------------------------------------------
# 2. Select best eligible operating points
# ------------------------------------------------------------

selected_rows = []

for method, group in baseline_sweep.groupby("Method"):

    for budget in FA_BUDGETS:

        eligible = group.loc[
            group["False_Alarms_per_Hour"] <= budget
        ].copy()

        if eligible.empty:

            selected_rows.append({
                "Method": method,
                "FA_Budget": budget,
                "Eligible": False
            })

            continue

        eligible = eligible.sort_values(
            [
                "Event_F1",
                "False_Alarms_per_Hour",
                "Event_Recall",
                "Threshold"
            ],
            ascending=[False, True, False, False],
            kind="stable"
        )

        winner = eligible.iloc[0].to_dict()

        winner["FA_Budget"] = budget
        winner["Eligible"] = True

        selected_rows.append(winner)

selected_baselines = pd.DataFrame(selected_rows)

selected_baselines.to_csv(
    OUTPUT / "15_Baseline_Selected_Configurations.csv",
    index=False
)

print("\n" + "=" * 70)
print("VALIDATION-SELECTED OPERATING POINTS")
print("=" * 70)

display(
    selected_baselines[
        [
            "Method",
            "FA_Budget",
            "Eligible",
            "Threshold",
            "Event_Recall",
            "Alarm_Precision",
            "Event_F1",
            "False_Alarms_per_Hour"
        ]
    ].round(6)
)

assert len(selected_baselines) == 20

# ------------------------------------------------------------
# 3. Verify proposed detector operating points
# ------------------------------------------------------------

expected_top12 = {
    0.5: 99.5,
    1.0: 96.0,
    2.0: 96.0,
    3.0: 94.0
}

for budget, expected_percentile in expected_top12.items():

    row = selected_baselines.loc[
        (
            selected_baselines["Method"]
            == "Top-12 Median + EWMA"
        )
        &
        (
            selected_baselines["FA_Budget"]
            == budget
        )
    ].iloc[0]

    assert row["Eligible"]

    assert np.isclose(
        row["Percentile"],
        expected_percentile
    )

    print(
        f"PASS: Budget {budget}/h, "
        f"percentile {row['Percentile']}"
    )

print("\nSTEP 17C COMPLETED SUCCESSFULLY.")

# =================================================================
# NOTEBOOK CELL 23
# =================================================================

# ============================================================
# STEP 17D: FROZEN HELD-OUT BASELINE EVALUATION
# ============================================================

FROZEN_SENSORS = [
    "s6", "s5", "s14", "s16",
    "s8", "s7", "s13", "s12",
    "s3", "s15", "s4", "s11"
]

FROZEN_ALPHA = 0.4
DETECTION_WINDOW = 30.0
GAP_TOLERANCE = 1

# ------------------------------------------------------------
# 1. Reconstruct detector scores
# ------------------------------------------------------------

def get_baseline_scores(row, segment):

    method = row["Method"]

    if segment == "validation":

        mean_change = val_mean_change
        delta = val_delta
        rf_features = X_val_rf

    elif segment == "test":

        mean_change = test_mean_change
        delta = test_delta
        rf_features = X_test_rf

    else:

        raise ValueError("Unknown segment")

    if method == "Tuned EWMA":

        return ewma(
            mean_change,
            alpha=float(row["Alpha"])
        )

    elif method == "Tuned CUSUM":

        return cusum_score(
            mean_change,
            baseline_mean=cusum_mu,
            baseline_std=cusum_sigma,
            k_multiplier=float(row["k"])
        )

    elif method == "Tuned Random Forest":

        model_id = int(row["Model_ID"])

        return rf_models[model_id].predict_proba(
            rf_features
        )[:, 1]

    elif method == "Median-16 + EWMA":

        raw = np.median(
            delta.to_numpy(),
            axis=1
        )

        return ewma(
            raw,
            alpha=FROZEN_ALPHA
        )

    elif method == "Top-12 Median + EWMA":

        raw = np.median(
            delta[FROZEN_SENSORS].to_numpy(),
            axis=1
        )

        return ewma(
            raw,
            alpha=FROZEN_ALPHA
        )

    else:

        raise ValueError(
            f"Unknown method: {method}"
        )


# ------------------------------------------------------------
# 2. Verify validation score reconstruction
# ------------------------------------------------------------

eligible_rows = selected_baselines.loc[
    selected_baselines["Eligible"] == True
].copy()

validation_checks = []

metric_mapping = {
    "Event_Recall": "event_recall",
    "Alarm_Precision": "alarm_precision",
    "Event_F1": "event_f1",
    "False_Alarms_per_Hour": "false_alarms_per_hour"
}

for _, row in eligible_rows.iterrows():

    val_score = get_baseline_scores(
        row,
        "validation"
    )

    result = evaluate_alarm_episodes(
        val,
        val_score,
        float(row["Threshold"]),
        detection_window=DETECTION_WINDOW,
        gap_tolerance=GAP_TOLERANCE
    )

    for column, key in metric_mapping.items():

        expected = float(row[column])
        recomputed = float(result[key])

        passed = np.isclose(
            expected,
            recomputed,
            atol=1e-6,
            rtol=0
        )

        validation_checks.append({
            "Method": row["Method"],
            "FA_Budget": row["FA_Budget"],
            "Metric": column,
            "Expected": expected,
            "Recomputed": recomputed,
            "PASS": passed
        })

validation_checks = pd.DataFrame(
    validation_checks
)

validation_checks.to_csv(
    OUTPUT / "17_Baseline_Reconstruction_Audit.csv",
    index=False
)

failed_checks = validation_checks.loc[
    ~validation_checks["PASS"]
]

if not failed_checks.empty:

    display(failed_checks)

    raise RuntimeError(
        "Validation reconstruction mismatch. "
        "Do not proceed with held-out evaluation."
    )

print("PASS: All selected validation metrics reproduced.")

# ------------------------------------------------------------
# 3. Evaluate frozen configurations on held-out data
# ------------------------------------------------------------

heldout_rows = []

for _, row in selected_baselines.iterrows():

    record = {
        "Method": row["Method"],
        "FA_Budget": row["FA_Budget"],
        "Eligible": row["Eligible"]
    }

    if not row["Eligible"]:

        heldout_rows.append(record)
        continue

    threshold = float(row["Threshold"])

    test_score = get_baseline_scores(
        row,
        "test"
    )

    result = evaluate_alarm_episodes(
        test,
        test_score,
        threshold,
        detection_window=DETECTION_WINDOW,
        gap_tolerance=GAP_TOLERANCE
    )

    record.update({

        "Threshold": threshold,

        "Percentile": row.get(
            "Percentile", np.nan
        ),

        "Alpha": row.get(
            "Alpha", np.nan
        ),

        "CUSUM_k": row.get(
            "k", np.nan
        ),

        "RF_Model_ID": row.get(
            "Model_ID", np.nan
        ),

        "Validation_Recall":
            row["Event_Recall"],

        "Validation_Precision":
            row["Alarm_Precision"],

        "Validation_F1":
            row["Event_F1"],

        "Validation_FA_per_Hour":
            row["False_Alarms_per_Hour"],

        "Test_Events":
            result["events"],

        "Test_Detected":
            result["detected_events"],

        "Test_Missed":
            result["missed_events"],

        "Test_Alarm_Episodes":
            result["alarm_episodes"],

        "Test_False_Alarms":
            result["false_alarm_episodes"],

        "Test_Recall":
            result["event_recall"],

        "Test_Precision":
            result["alarm_precision"],

        "Test_F1":
            result["event_f1"],

        "Test_FA_per_Hour":
            result["false_alarms_per_hour"],

        "Test_Mean_Delay_s":
            result["mean_delay_s"],

        "Test_Median_Delay_s":
            result["median_delay_s"]

    })

    heldout_rows.append(record)

comparable_baselines = pd.DataFrame(
    heldout_rows
)

comparable_baselines.to_csv(
    OUTPUT / "16_Comparable_FA_Baseline_Results.csv",
    index=False
)

print("\n" + "=" * 70)
print("COMPARABLE FALSE-ALARM BASELINE RESULTS")
print("=" * 70)

display(
    comparable_baselines[
        [
            "Method",
            "FA_Budget",
            "Eligible",
            "Validation_F1",
            "Validation_FA_per_Hour",
            "Test_Detected",
            "Test_Recall",
            "Test_Precision",
            "Test_F1",
            "Test_FA_per_Hour"
        ]
    ].round(6)
)

# ------------------------------------------------------------
# 4. Verify original proposed operating point
# ------------------------------------------------------------

reference = comparable_baselines.loc[
    (
        comparable_baselines["Method"]
        == "Top-12 Median + EWMA"
    )
    &
    (
        comparable_baselines["FA_Budget"]
        == 3.0
    )
].iloc[0]

assert reference["Test_Detected"] == 37
assert reference["Test_Events"] == 71
assert reference["Test_False_Alarms"] == 2

assert np.isclose(
    reference["Test_F1"],
    0.6727272727,
    atol=1e-6
)

print("\nPASS: Original Top-12 held-out result reproduced.")
print("STEP 17D COMPLETED SUCCESSFULLY.")

# =================================================================
# NOTEBOOK CELL 24
# =================================================================

# ============================================================
# STEP 17E: COMPARABLE FALSE-ALARM PERFORMANCE FIGURES
# ============================================================

import matplotlib.pyplot as plt

plot_data = comparable_baselines.loc[
    comparable_baselines["Eligible"] == True
].copy()

markers = {
    "Tuned EWMA": "s",
    "Tuned CUSUM": "^",
    "Tuned Random Forest": "D",
    "Median-16 + EWMA": "v",
    "Top-12 Median + EWMA": "o"
}

colors = {
    "Tuned EWMA": "#1f77b4",
    "Tuned CUSUM": "#ff7f0e",
    "Tuned Random Forest": "#9467bd",
    "Median-16 + EWMA": "#7f7f7f",
    "Top-12 Median + EWMA": "#2ca02c"
}

figure_specs = [
    (
        "Test_Recall",
        "Held-out event recall",
        "Fig_S2_Recall_vs_FA"
    ),
    (
        "Test_F1",
        "Held-out event-level F1-score",
        "Fig_S3_F1_vs_FA"
    )
]

for metric, ylabel, filename in figure_specs:

    fig, ax = plt.subplots(figsize=(8, 5.5))

    for method, group in plot_data.groupby("Method"):

        group = group.drop_duplicates(
            subset=["Test_FA_per_Hour", metric]
        )

        ax.scatter(
            group["Test_FA_per_Hour"],
            group[metric],
            marker=markers[method],
            color=colors[method],
            s=85,
            edgecolor="black",
            linewidth=0.5,
            label=method
        )

    ax.axvline(
        3.0,
        color="red",
        linestyle="--",
        linewidth=1.2,
        label="Reference FA rate = 3/h"
    )

    ax.set_xlabel(
        "Held-out false-alarm episodes per hour",
        fontsize=12
    )

    ax.set_ylabel(ylabel, fontsize=12)

    ax.set_ylim(-0.03, 1.03)
    ax.set_xlim(left=-0.05)

    ax.grid(
        True,
        linestyle="--",
        alpha=0.25
    )

    ax.legend(
        fontsize=9,
        loc="best"
    )

    fig.tight_layout()

    fig.savefig(
        OUTPUT / f"{filename}.png",
        dpi=600,
        bbox_inches="tight"
    )

    fig.savefig(
        OUTPUT / f"{filename}.pdf",
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

print("STEP 17E COMPLETED SUCCESSFULLY.")

# =================================================================
# NOTEBOOK CELL 25
# =================================================================

# VERIFY MINIMUM DETECTION DELAY

print("Available columns:")
print(detected_matches.columns.tolist())

display(detected_matches.head())

delay_columns = [
    c for c in detected_matches.columns
    if "delay" in c.lower()
]

assert len(delay_columns) == 1, "Check delay column name."

delays = detected_matches[delay_columns[0]].dropna()

print("\nDETECTION DELAY VERIFICATION")
print("=" * 50)

print("Detected events:", len(delays))
print("Minimum delay:", delays.min(), "s")
print("Maximum delay:", delays.max(), "s")
print("Mean delay:", round(delays.mean(), 4), "s")
print("Median delay:", delays.median(), "s")

print("\nIndividual detection delays:")
print(sorted(delays.tolist()))

assert len(delays) == 37

if np.isclose(delays.min(), 15.0):
    print("\nPASS: Minimum detection delay is 15 s.")
else:
    print("\nCORRECTION REQUIRED:")
    print("Actual minimum delay:", delays.min(), "s")

# =================================================================
# NOTEBOOK CELL 26
# =================================================================

# ============================================================
# STEP 18A: IDENTIFY CROSS-MIXTURE RECORDS FOR BOOTSTRAP
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path
import inspect

keywords = [
    "external",
    "transfer",
    "methane",
    "ethylene",
    "ch4",
    "co_to",
    "to_co",
    "reverse",
    "forward",
    "match",
    "episode",
    "frozen",
    "generalization"
]

print("=" * 70)
print("AVAILABLE CROSS-MIXTURE VARIABLES")
print("=" * 70)

for name, obj in sorted(list(globals().items())):

    if name.startswith("_"):
        continue

    if any(k in name.lower() for k in keywords):

        if isinstance(obj, pd.DataFrame):

            print(f"\n{name}: DataFrame")
            print("Shape:", obj.shape)
            print("Columns:", obj.columns.tolist())

        elif isinstance(obj, (pd.Series, np.ndarray)):

            print(
                f"{name}: {type(obj).__name__}, "
                f"shape={obj.shape}"
            )

        elif isinstance(obj, dict):

            print(f"\n{name}: Dictionary")
            print("Keys:", list(obj.keys()))

        elif isinstance(obj, (list, tuple)):

            print(
                f"{name}: {type(obj).__name__}, "
                f"length={len(obj)}"
            )

        elif inspect.isfunction(obj):

            print(f"{name}{inspect.signature(obj)}")

print("\n" + "=" * 70)
print("AVAILABLE CSV FILES")
print("=" * 70)

for path in sorted(Path("/content").rglob("*.csv")):

    print(path)

print("\n" + "=" * 70)
print("AVAILABLE DATASET FILES")
print("=" * 70)

for extension in ["*.txt", "*.zip", "*.dat"]:

    for path in sorted(Path("/content").rglob(extension)):

        print(path)

print("\nSTEP 18A COMPLETED SUCCESSFULLY.")

# =================================================================
# NOTEBOOK CELL 27
# =================================================================

# ============================================================
# STEP 18B.1: EXTRACT ETHYLENE-METHANE DATASET
# ============================================================

from pathlib import Path
import zipfile
import shutil

DATA_DIR = Path("/content/dynamic_gas_data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

zip_path = Path(
    "/content/gas+sensor+array+under+dynamic+gas+mixtures (1).zip"
)

assert zip_path.exists(), "Original dataset ZIP not found."

with zipfile.ZipFile(zip_path, "r") as z:

    print("FILES INSIDE DATASET ZIP")
    print("=" * 60)

    for name in z.namelist():
        print(name)

    methane_files = [
        name for name in z.namelist()
        if "methane" in name.lower()
        and name.lower().endswith(".txt")
    ]

    assert len(methane_files) == 1, (
        "Check methane dataset filename."
    )

    methane_path = DATA_DIR / Path(methane_files[0]).name

    if not methane_path.exists():

        with z.open(methane_files[0]) as src:
            with open(methane_path, "wb") as dst:
                shutil.copyfileobj(src, dst)

print("\nMETHANE DATASET AVAILABLE")
print("=" * 60)
print("File:", methane_path)
print("Size (MB):", round(
    methane_path.stat().st_size / 1024**2, 2
))

print("\nFirst five lines:")

with open(methane_path, "r") as f:
    for _ in range(5):
        print(f.readline().strip())

print("\nSTEP 18B.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 28
# =================================================================

# ============================================================
# STEP 18B.2: AUDIT ORIGINAL CROSS-MIXTURE IMPLEMENTATION
# ============================================================

from pathlib import Path

source_path = Path("/content/mosquito_22_08 (1).py")

if not source_path.exists():
    source_path = Path("/content/mosquito_22_08.py")

assert source_path.exists(), "Original Python file not found."

source_lines = source_path.read_text(
    encoding="utf-8"
).splitlines()

print("=" * 70)
print("ORIGINAL NOTEBOOK CELL HEADINGS")
print("=" * 70)

for i, line in enumerate(source_lines):

    if "CELL " in line and line.strip().startswith("#"):
        print(f"{i+1}: {line}")

print("\n" + "=" * 70)
print("METHANE DATA LOADING AND PREPROCESSING")
print("=" * 70)

for i, line in enumerate(source_lines):

    if "CELL 55:" in line:

        for j in range(i, min(i+160, len(source_lines))):
            print(f"{j+1}: {source_lines[j]}")

        break

print("\nSTEP 18B.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 29
# =================================================================

# ============================================================
# STEP 18C.1: LOAD AND PREPROCESS METHANE DATA AT 1 Hz
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path

methane_file_path = Path(
    "/content/dynamic_gas_data/ethylene_methane.txt"
)

assert methane_file_path.exists()

methane_column_names = [
    "time", "methane", "ethylene"
] + [f"s{i}" for i in range(1, 17)]

# Original downsampling procedure
def skip_rows_1hz(i):
    if i == 0:
        return False
    return ((i - 1) % 100) != 0

df_methane = pd.read_csv(
    methane_file_path,
    sep=r"\s+",
    skiprows=skip_rows_1hz,
    skipinitialspace=True,
    names=methane_column_names,
    header=0,
    engine="c"
)

# Identify true concentration-transition events
df_methane["delta_methane"] = (
    df_methane["methane"].diff().fillna(0)
)

df_methane["delta_ethylene"] = (
    df_methane["ethylene"].diff().fillna(0)
)

df_methane["transition_event"] = (
    (df_methane["delta_methane"] != 0)
    |
    (df_methane["delta_ethylene"] != 0)
).astype(int)

methane_event_times = df_methane.loc[
    df_methane["transition_event"] == 1,
    "time"
].to_numpy()

methane_intervals = np.diff(methane_event_times)

methane_duration = (
    df_methane["time"].iloc[-1]
    - df_methane["time"].iloc[0]
)

print("=" * 65)
print("METHANE DATASET VERIFICATION")
print("=" * 65)

print("Shape:", df_methane.shape)
print("Recording duration (s):", methane_duration)
print("Recording duration (h):", methane_duration / 3600)
print("Median sampling interval (s):",
      df_methane["time"].diff().median())

print("Missing values:",
      df_methane.isna().sum().sum())

print("Total transition events:",
      len(methane_event_times))

print("\nINTER-EVENT INTERVAL STATISTICS")
display(pd.Series(methane_intervals).describe())

assert len(methane_event_times) == 351, (
    "Event count differs from original experiment."
)

assert df_methane.isna().sum().sum() == 0

print("\nPASS: Original 351 methane transition events recovered.")
print("STEP 18C.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 30
# =================================================================

# ============================================================
# STEP 18C.2: FROZEN CO TO CH4 TRANSFER
# ============================================================

from sklearn.preprocessing import StandardScaler

sensor_cols_18 = [f"s{i}" for i in range(1, 17)]

CO_FROZEN_SENSORS = [
    "s6", "s5", "s14", "s16",
    "s8", "s7", "s13", "s12",
    "s3", "s15", "s4", "s11"
]

CO_FROZEN_THRESHOLD = 0.04230292699780656
CO_FROZEN_ALPHA = 0.4
CO_FROZEN_WINDOW = 30.0

# Fit normalization using CO development data only
co_scaler_18 = StandardScaler()

co_scaler_18.fit(dev[sensor_cols_18])

# Apply frozen normalization to methane data
methane_z_18 = pd.DataFrame(
    co_scaler_18.transform(
        df_methane[sensor_cols_18]
    ),
    columns=sensor_cols_18,
    index=df_methane.index
)

# Temporal differencing
methane_delta_18 = methane_z_18.diff().abs()

methane_delta_18.iloc[0, :] = 0.0

# Top-12 median fusion
methane_raw_18 = (
    methane_delta_18[CO_FROZEN_SENSORS]
    .median(axis=1)
    .to_numpy()
)

# EWMA smoothing
methane_scores_18 = ewma(
    methane_raw_18,
    alpha=CO_FROZEN_ALPHA
)

# Frozen external evaluation
co_to_ch4_result = evaluate_alarm_episodes(
    df_methane,
    methane_scores_18,
    CO_FROZEN_THRESHOLD,
    detection_window=CO_FROZEN_WINDOW,
    gap_tolerance=1
)

print("=" * 65)
print("CO TO CH4 CROSS-MIXTURE TRANSFER")
print("=" * 65)

for key, value in co_to_ch4_result.items():

    if np.isscalar(value):
        print(f"{key}: {value}")

print("\nAVAILABLE RESULT KEYS")
print(list(co_to_ch4_result.keys()))

print("\nSTEP 18C.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 31
# =================================================================

# ============================================================
# STEP 18C.3: NUMERICAL REPRODUCIBILITY AUDIT
# ============================================================

expected_forward = {
    "events": 351,
    "detected_events": 114,
    "missed_events": 237,
    "alarm_episodes": 144,
    "false_alarm_episodes": 30,
    "event_recall": 114 / 351,
    "alarm_precision": 114 / 144,
    "event_f1": 228 / 495,
    "false_alarms_per_hour": 2.5843
}

audit_rows = []

for metric, expected in expected_forward.items():

    actual = co_to_ch4_result.get(metric, np.nan)

    passed = np.isclose(
        actual,
        expected,
        atol=0.0001,
        rtol=0
    )

    audit_rows.append({
        "Metric": metric,
        "Expected": expected,
        "Reproduced": actual,
        "Status": "PASS" if passed else "CHECK"
    })

forward_audit = pd.DataFrame(audit_rows)

display(forward_audit.round(6))

if (forward_audit["Status"] == "PASS").all():
    print("\nPASS: Original forward-transfer results reproduced.")
else:
    print("\nCHECK: Investigate discrepancies before bootstrap.")

# =================================================================
# NOTEBOOK CELL 32
# =================================================================

# ============================================================
# STEP 18D.1: METHANE SOURCE DEVELOPMENT AND VALIDATION
# ============================================================

from sklearn.preprocessing import StandardScaler

n_methane = len(df_methane)

methane_dev_end = int(0.60 * n_methane)
methane_val_end = int(0.80 * n_methane)

methane_dev_18 = df_methane.iloc[
    :methane_dev_end
].copy()

methane_val_18 = df_methane.iloc[
    methane_dev_end:methane_val_end
].copy()

methane_test_18 = df_methane.iloc[
    methane_val_end:
].copy()

ch4_scaler_18 = StandardScaler()

ch4_scaler_18.fit(
    methane_dev_18[sensor_cols_18]
)

def ch4_temporal_difference(frame):

    z = pd.DataFrame(
        ch4_scaler_18.transform(
            frame[sensor_cols_18]
        ),
        columns=sensor_cols_18,
        index=frame.index
    )

    delta = z.diff().abs()
    delta.iloc[0, :] = 0.0

    return delta

ch4_dev_delta_18 = ch4_temporal_difference(
    methane_dev_18
)

ch4_val_delta_18 = ch4_temporal_difference(
    methane_val_18
)

ch4_test_delta_18 = ch4_temporal_difference(
    methane_test_18
)

print("=" * 65)
print("METHANE SOURCE CHRONOLOGICAL SPLIT")
print("=" * 65)

for name, frame in [
    ("Development", methane_dev_18),
    ("Validation", methane_val_18),
    ("Test", methane_test_18)
]:

    print(f"\n{name}")
    print("Samples:", len(frame))
    print("Transition events:",
          int(frame["transition_event"].sum()))

assert int(
    methane_dev_18["transition_event"].sum()
) == 217

assert int(
    methane_val_18["transition_event"].sum()
) == 66

assert int(
    methane_test_18["transition_event"].sum()
) == 68

print("\nPASS: Original methane split reproduced.")

# =================================================================
# NOTEBOOK CELL 33
# =================================================================

# ============================================================
# STEP 18D.2: VERIFY METHANE-DERIVED FROZEN CONFIGURATION
# ============================================================

CH4_FROZEN_SENSORS = [
    "s8", "s13", "s16", "s14",
    "s15", "s7", "s12", "s5",
    "s6", "s3", "s4", "s2"
]

CH4_FROZEN_PERCENTILE = 96
CH4_FROZEN_ALPHA = 0.4
CH4_FROZEN_WINDOW = 30.0

CH4_REFERENCE_THRESHOLD = 0.05951173962509734

ch4_dev_raw_18 = (
    ch4_dev_delta_18[CH4_FROZEN_SENSORS]
    .median(axis=1)
    .to_numpy()
)

ch4_dev_scores_18 = ewma(
    ch4_dev_raw_18,
    alpha=CH4_FROZEN_ALPHA
)

CH4_FROZEN_THRESHOLD = float(
    np.percentile(
        ch4_dev_scores_18,
        CH4_FROZEN_PERCENTILE
    )
)

print("=" * 65)
print("METHANE FROZEN CONFIGURATION")
print("=" * 65)

print("Selected sensors:", CH4_FROZEN_SENSORS)
print("Number of sensors:", len(CH4_FROZEN_SENSORS))
print("Percentile:", CH4_FROZEN_PERCENTILE)
print("EWMA alpha:", CH4_FROZEN_ALPHA)
print("Reconstructed threshold:", CH4_FROZEN_THRESHOLD)
print("Reference threshold:", CH4_REFERENCE_THRESHOLD)

assert np.isclose(
    CH4_FROZEN_THRESHOLD,
    CH4_REFERENCE_THRESHOLD,
    atol=1e-10,
    rtol=0
), "Threshold mismatch. Investigate before proceeding."

print("\nPASS: Original methane threshold reproduced.")

# =================================================================
# NOTEBOOK CELL 34
# =================================================================

# ============================================================
# STEP 18D.3: FROZEN CH4 TO CO REVERSE TRANSFER
# ============================================================

# Reconstruct complete CO recording
df_co_18 = pd.concat(
    [dev, val, test],
    axis=0,
    ignore_index=True
)

assert df_co_18["time"].is_monotonic_increasing

assert int(
    df_co_18["transition_event"].sum()
) == 372

# Apply methane-derived normalization
co_delta_reverse_18 = ch4_temporal_difference(
    df_co_18
)

# Frozen Top-12 median fusion
co_raw_reverse_18 = (
    co_delta_reverse_18[CH4_FROZEN_SENSORS]
    .median(axis=1)
    .to_numpy()
)

# Frozen EWMA smoothing
co_scores_reverse_18 = ewma(
    co_raw_reverse_18,
    alpha=CH4_FROZEN_ALPHA
)

# Reverse-transfer evaluation
ch4_to_co_result = evaluate_alarm_episodes(
    df_co_18,
    co_scores_reverse_18,
    CH4_FROZEN_THRESHOLD,
    detection_window=CH4_FROZEN_WINDOW,
    gap_tolerance=1
)

print("=" * 65)
print("CH4 TO CO CROSS-MIXTURE TRANSFER")
print("=" * 65)

for key, value in ch4_to_co_result.items():

    if np.isscalar(value):
        print(f"{key}: {value}")

print("\nSTEP 18D.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 35
# =================================================================

# ============================================================
# STEP 18D.4: REVERSE-TRANSFER REPRODUCIBILITY AUDIT
# ============================================================

expected_reverse = {
    "events": 372,
    "detected_events": 150,
    "missed_events": 222,
    "alarm_episodes": 184,
    "false_alarm_episodes": 34,
    "event_recall": 150 / 372,
    "alarm_precision": 150 / 184,
    "event_f1": 300 / 556,
    "false_alarms_per_hour": 2.9083
}

reverse_audit_rows = []

for metric, expected in expected_reverse.items():

    actual = ch4_to_co_result.get(
        metric, np.nan
    )

    passed = np.isclose(
        actual,
        expected,
        atol=0.0001,
        rtol=0
    )

    reverse_audit_rows.append({
        "Metric": metric,
        "Expected": expected,
        "Reproduced": actual,
        "Status": "PASS" if passed else "CHECK"
    })

reverse_audit = pd.DataFrame(
    reverse_audit_rows
)

display(reverse_audit.round(6))

if (reverse_audit["Status"] == "PASS").all():

    print("\nPASS: Original reverse-transfer results reproduced.")

else:

    print("\nCHECK: Investigate discrepancies before bootstrap.")

# =================================================================
# NOTEBOOK CELL 36
# =================================================================

# ============================================================
# STEP 18E.1: INSPECT CROSS-MIXTURE EVENT AND ALARM RECORDS
# ============================================================

for direction, frame, result in [
    ("CO_to_CH4", df_methane, co_to_ch4_result),
    ("CH4_to_CO", df_co_18, ch4_to_co_result)
]:

    print("\n" + "=" * 70)
    print(direction)
    print("=" * 70)

    event_df = result["matches"]
    alarm_df = result["episodes"]

    print("\nEVENT-MATCHING RECORDS")
    print("Shape:", event_df.shape)
    print("Columns:", event_df.columns.tolist())
    display(event_df.head(10))

    print("\nALARM-EPISODE RECORDS")
    print("Shape:", alarm_df.shape)
    print("Columns:", alarm_df.columns.tolist())
    display(alarm_df.head(10))

    print("\nRECORDING INFORMATION")

    print("Start time:", frame["time"].iloc[0])
    print("End time:", frame["time"].iloc[-1])

    print(
        "Duration (s):",
        frame["time"].iloc[-1]
        - frame["time"].iloc[0]
    )

    print("Total samples:", len(frame))

    print(
        "Median sampling interval:",
        frame["time"].diff().median()
    )

    print("\nEVENT-MATCHING VERIFICATION")

    print("Total events:", len(event_df))

    print(
        "Detected events:",
        int(event_df["detected"].sum())
    )

    print(
        "Missed events:",
        int((event_df["detected"] == 0).sum())
    )

    print("Total alarm episodes:", len(alarm_df))

    print(
        "Unique matched alarm times:",
        event_df.loc[
            event_df["detected"] == 1,
            "alarm_time"
        ].nunique()
    )

print("\nSTEP 18E.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 37
# =================================================================

# ============================================================
# STEP 18E.2: SAVE VERIFIED CROSS-MIXTURE RECORDS
# ============================================================

from pathlib import Path

output_dir_18 = Path(
    "/content/Reviewer_Revision_Outputs/Bootstrap_Analysis"
)

output_dir_18.mkdir(
    parents=True,
    exist_ok=True
)

for direction, result in [
    ("CO_to_CH4", co_to_ch4_result),
    ("CH4_to_CO", ch4_to_co_result)
]:

    result["matches"].to_csv(
        output_dir_18 /
        f"{direction}_Event_Matching.csv",
        index=False
    )

    result["episodes"].to_csv(
        output_dir_18 /
        f"{direction}_Alarm_Episodes.csv",
        index=False
    )

forward_audit.to_csv(
    output_dir_18 /
    "Forward_Transfer_Reproducibility_Audit.csv",
    index=False
)

reverse_audit.to_csv(
    output_dir_18 /
    "Reverse_Transfer_Reproducibility_Audit.csv",
    index=False
)

print("SAVED FILES")
print("=" * 65)

for path in sorted(output_dir_18.glob("*.csv")):
    print(path.name)

print("\nSTEP 18E.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 38
# =================================================================

# ============================================================
# STEP 18F.1: CONSTRUCT CHRONOLOGICAL BOOTSTRAP RECORDS
# ============================================================

import numpy as np
import pandas as pd

def construct_bootstrap_records(frame, result):

    events = result["matches"].copy()
    alarms = result["episodes"].copy()

    start = float(frame["time"].iloc[0])
    end = float(frame["time"].iloc[-1])
    duration = end - start

    detected = events.loc[
        events["detected"] == 1
    ].copy()

    matched_times = detected[
        "alarm_time"
    ].to_numpy(dtype=float)

    alarm_times = alarms[
        "start_time"
    ].to_numpy(dtype=float)

    # Match alarm timestamps to original episode starts
    # without performing new event-alarm matching
    matched_mask = np.zeros(
        len(alarms), dtype=bool
    )

    for t in matched_times:

        idx = np.flatnonzero(
            np.isclose(
                alarm_times, t,
                atol=1e-6, rtol=0
            )
        )

        assert len(idx) == 1
        assert not matched_mask[idx[0]]

        matched_mask[idx[0]] = True

    false_alarms = alarms.loc[
        ~matched_mask
    ].copy()

    # Each matched event-alarm pair is kept together
    event_records = pd.DataFrame({
        "time_s": events["event_time"] - start,
        "TP": events["detected"].astype(int),
        "FN": 1 - events["detected"].astype(int),
        "FP": 0
    })

    false_alarm_records = pd.DataFrame({
        "time_s": false_alarms["start_time"] - start,
        "TP": 0,
        "FN": 0,
        "FP": 1
    })

    records = pd.concat(
        [event_records, false_alarm_records],
        ignore_index=True
    ).sort_values("time_s").reset_index(drop=True)

    assert records["time_s"].min() >= 0
    assert records["time_s"].max() <= duration

    tp = int(records["TP"].sum())
    fn = int(records["FN"].sum())
    fp = int(records["FP"].sum())

    assert tp == result["detected_events"]
    assert fn == result["missed_events"]
    assert fp == result["false_alarm_episodes"]

    assert tp + fn == result["events"]
    assert tp + fp == result["alarm_episodes"]

    return records, duration


forward_records, forward_duration = (
    construct_bootstrap_records(
        df_methane,
        co_to_ch4_result
    )
)

reverse_records, reverse_duration = (
    construct_bootstrap_records(
        df_co_18,
        ch4_to_co_result
    )
)

for direction, records, duration in [
    ("CO_to_CH4", forward_records, forward_duration),
    ("CH4_to_CO", reverse_records, reverse_duration)
]:

    print("\n" + "=" * 65)
    print(direction)
    print("=" * 65)

    print("Duration (s):", duration)
    print("Chronological records:", len(records))

    print("\nCOUNT VERIFICATION")
    print(records[["TP", "FN", "FP"]].sum())

    display(records.head(10))

    records.to_csv(
        output_dir_18 /
        f"{direction}_Bootstrap_Records.csv",
        index=False
    )

print("\nPASS: Chronological records verified.")
print("STEP 18F.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 39
# =================================================================

# ============================================================
# STEP 18F.2: MOVING-BLOCK BOOTSTRAP
# ============================================================

N_BOOTSTRAP = 10000
BLOCK_LENGTHS = [300, 600, 1200, 1800]
RANDOM_SEED = 42

METRIC_NAMES = [
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour"
]

def calculate_metrics(counts, duration):

    counts = np.asarray(counts, dtype=float)

    tp = counts[..., 0]
    fn = counts[..., 1]
    fp = counts[..., 2]

    def safe_divide(a, b):

        return np.divide(
            a, b,
            out=np.full_like(a, np.nan),
            where=b > 0
        )

    recall = safe_divide(tp, tp + fn)
    precision = safe_divide(tp, tp + fp)
    f1 = safe_divide(2 * tp, 2 * tp + fn + fp)
    fa_rate = fp * 3600 / duration

    return np.stack(
        [recall, precision, f1, fa_rate],
        axis=-1
    )


def moving_block_bootstrap(
    records,
    duration,
    block_length,
    n_bootstrap=10000,
    seed=42
):

    rng = np.random.default_rng(seed)

    times = records["time_s"].to_numpy(
        dtype=float
    )

    counts = records[
        ["TP", "FN", "FP"]
    ].to_numpy(dtype=np.int64)

    # Duplicate the recording's chronological
    # count records for circular block sampling
    times_extended = np.concatenate([
        times,
        times + duration
    ])

    counts_extended = np.vstack([
        counts,
        counts
    ])

    cumulative = np.vstack([
        np.zeros((1, 3), dtype=np.int64),
        np.cumsum(counts_extended, axis=0)
    ])

    n_full = int(duration // block_length)

    remainder = (
        duration - n_full * block_length
    )

    block_sizes = np.full(
        n_full, block_length, dtype=float
    )

    if remainder > 1e-9:

        block_sizes = np.append(
            block_sizes, remainder
        )

    assert np.isclose(
        block_sizes.sum(), duration
    )

    # Uniformly sample overlapping block starts
    starts = rng.uniform(
        0,
        duration,
        size=(n_bootstrap, len(block_sizes))
    )

    ends = starts + block_sizes

    left = np.searchsorted(
        times_extended, starts, side="left"
    )

    right = np.searchsorted(
        times_extended, ends, side="left"
    )

    block_counts = (
        cumulative[right] - cumulative[left]
    )

    bootstrap_counts = block_counts.sum(axis=1)

    bootstrap_metrics = calculate_metrics(
        bootstrap_counts,
        duration
    )

    return pd.DataFrame(
        bootstrap_metrics,
        columns=METRIC_NAMES
    )


bootstrap_results = {}
summary_rows = []

for direction_id, (direction, records, duration) in enumerate([
    ("CO_to_CH4", forward_records, forward_duration),
    ("CH4_to_CO", reverse_records, reverse_duration)
]):

    original_counts = records[
        ["TP", "FN", "FP"]
    ].sum().to_numpy()

    point_estimates = calculate_metrics(
        original_counts, duration
    )

    for block_length in BLOCK_LENGTHS:

        boot = moving_block_bootstrap(
            records,
            duration,
            block_length,
            n_bootstrap=N_BOOTSTRAP,
            seed=RANDOM_SEED + direction_id
        )

        bootstrap_results[
            (direction, block_length)
        ] = boot

        for i, metric in enumerate(METRIC_NAMES):

            values = boot[metric].dropna()

            lower, upper = np.percentile(
                values, [2.5, 97.5]
            )

            summary_rows.append({
                "Direction": direction,
                "Block_Length_s": block_length,
                "Metric": metric,
                "Point_Estimate": point_estimates[i],
                "Bootstrap_Mean": values.mean(),
                "Bootstrap_SE": values.std(ddof=1),
                "CI_Lower_95": lower,
                "CI_Upper_95": upper,
                "CI_Width": upper - lower,
                "Valid_Repetitions": len(values)
            })

        print(
            f"Completed: {direction}, "
            f"block={block_length} s"
        )

bootstrap_summary = pd.DataFrame(summary_rows)

bootstrap_summary.to_csv(
    output_dir_18 /
    "19_Block_Bootstrap_Confidence_Intervals.csv",
    index=False
)

print("\nBOOTSTRAP RESULTS: ALL BLOCK DURATIONS")

display(bootstrap_summary.round(6))

print("\nPRIMARY CANDIDATE: 600 s BLOCK")

display(
    bootstrap_summary.loc[
        bootstrap_summary["Block_Length_s"] == 600
    ].round(6)
)

print("\nSTEP 18F.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 40
# =================================================================

# ============================================================
# STEP 18F.3: DIRECTIONAL DIFFERENCE BOOTSTRAP
# ============================================================

difference_rows = []

forward_point = calculate_metrics(
    forward_records[["TP", "FN", "FP"]]
    .sum().to_numpy(),
    forward_duration
)

reverse_point = calculate_metrics(
    reverse_records[["TP", "FN", "FP"]]
    .sum().to_numpy(),
    reverse_duration
)

for block_length in BLOCK_LENGTHS:

    forward_boot = bootstrap_results[
        ("CO_to_CH4", block_length)
    ]

    reverse_boot = bootstrap_results[
        ("CH4_to_CO", block_length)
    ]

    for i, metric in enumerate(METRIC_NAMES):

        differences = (
            reverse_boot[metric].to_numpy()
            - forward_boot[metric].to_numpy()
        )

        differences = differences[
            np.isfinite(differences)
        ]

        lower, upper = np.percentile(
            differences, [2.5, 97.5]
        )

        difference_rows.append({
            "Block_Length_s": block_length,
            "Metric": metric,
            "Observed_Difference":
                reverse_point[i] - forward_point[i],
            "Bootstrap_Mean": differences.mean(),
            "Bootstrap_SE": differences.std(ddof=1),
            "CI_Lower_95": lower,
            "CI_Upper_95": upper,
            "CI_Excludes_Zero":
                "Yes" if lower > 0 or upper < 0
                else "No",
            "Valid_Repetitions": len(differences)
        })

directional_bootstrap = pd.DataFrame(
    difference_rows
)

directional_bootstrap.to_csv(
    output_dir_18 /
    "21_Directional_Difference_Bootstrap.csv",
    index=False
)

print("=" * 70)
print("DIRECTIONAL DIFFERENCE: CH4 TO CO MINUS CO TO CH4")
print("=" * 70)

display(directional_bootstrap.round(6))

print("\nPRIMARY CANDIDATE: 600 s BLOCK")

display(
    directional_bootstrap.loc[
        directional_bootstrap["Block_Length_s"] == 600
    ].round(6)
)

print("\nSTEP 18F.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 41
# =================================================================

# ============================================================
# STEP 18H.1: SUPPLEMENTARY FIGURE S4
# BOOTSTRAP CONFIDENCE INTERVALS
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.linewidth": 1.0
})

primary = bootstrap_summary.loc[
    bootstrap_summary["Block_Length_s"] == 600
].copy()

metrics = [
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour"
]

labels = [
    "Event recall",
    "Alarm precision",
    "Event-level F1-score",
    "False alarms per hour"
]

directions = ["CO_to_CH4", "CH4_to_CO"]

direction_labels = [
    r"CO $\rightarrow$ CH$_4$",
    r"CH$_4$ $\rightarrow$ CO"
]

colors = ["#2166AC", "#B2182B"]
markers = ["o", "s"]

fig, axes = plt.subplots(
    2, 2, figsize=(10, 7)
)

for ax, metric, label, panel in zip(
    axes.flat, metrics, labels, ["(a)", "(b)", "(c)", "(d)"]
):

    for i, direction in enumerate(directions):

        row = primary.loc[
            (primary["Direction"] == direction)
            & (primary["Metric"] == metric)
        ].iloc[0]

        point = row["Point_Estimate"]
        lower = row["CI_Lower_95"]
        upper = row["CI_Upper_95"]

        ax.errorbar(
            i,
            point,
            yerr=[[point-lower], [upper-point]],
            fmt=markers[i],
            color=colors[i],
            markersize=7,
            capsize=5,
            linewidth=1.8
        )

    ax.set_xticks([0, 1])
    ax.set_xticklabels(direction_labels)
    ax.set_xlim(-0.5, 1.5)
    ax.set_ylabel(label)

    ax.set_title(panel, loc="left")

    if metric != "False_Alarms_per_Hour":

        ax.set_ylim(0, 1)

    else:

        ax.set_ylim(0, 5)

        ax.axhline(
            3,
            color="gray",
            linestyle="--",
            linewidth=1
        )

    ax.grid(
        axis="y",
        linestyle=":",
        alpha=0.4
    )

fig.tight_layout()

fig.savefig(
    output_dir_18 / "Fig_S4_Bootstrap_CI.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    output_dir_18 / "Fig_S4_Bootstrap_CI.pdf",
    bbox_inches="tight"
)

plt.show()

print("Figure S4 saved successfully.")

# =================================================================
# NOTEBOOK CELL 42
# =================================================================

# ============================================================
# STEP 18H.2: SUPPLEMENTARY FIGURE S5
# BLOCK-LENGTH SENSITIVITY
# ============================================================

fig, axes = plt.subplots(
    2, 2, figsize=(10, 7)
)

difference_labels = [
    "Recall difference",
    "Precision difference",
    "F1-score difference",
    "False alarms/h difference"
]

for ax, metric, label, panel in zip(
    axes.flat,
    metrics,
    difference_labels,
    ["(a)", "(b)", "(c)", "(d)"]
):

    d = directional_bootstrap.loc[
        directional_bootstrap["Metric"] == metric
    ].sort_values("Block_Length_s")

    x = np.arange(len(d))

    point = d["Observed_Difference"].to_numpy()
    lower = d["CI_Lower_95"].to_numpy()
    upper = d["CI_Upper_95"].to_numpy()

    ax.errorbar(
        x,
        point,
        yerr=[
            point - lower,
            upper - point
        ],
        fmt="o",
        color="#2166AC",
        markersize=6,
        capsize=5,
        linewidth=1.8
    )

    ax.axhline(
        0,
        color="black",
        linestyle="--",
        linewidth=1
    )

    ax.set_xticks(x)

    ax.set_xticklabels(
        d["Block_Length_s"].astype(str)
    )

    ax.set_xlabel("Block duration (s)")
    ax.set_ylabel(label)
    ax.set_title(panel, loc="left")

    ax.grid(
        axis="y",
        linestyle=":",
        alpha=0.4
    )

fig.tight_layout()

fig.savefig(
    output_dir_18 / "Fig_S5_Block_Length_Sensitivity.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    output_dir_18 / "Fig_S5_Block_Length_Sensitivity.pdf",
    bbox_inches="tight"
)

plt.show()

print("Figure S5 saved successfully.")

# =================================================================
# NOTEBOOK CELL 43
# =================================================================

# ============================================================
# STEP 18H.3: EXPORT SUPPLEMENTARY TABLES
# ============================================================

bootstrap_summary.to_csv(
    output_dir_18 /
    "Table_S2_Bootstrap_Confidence_Intervals.csv",
    index=False
)

directional_bootstrap.to_csv(
    output_dir_18 /
    "Table_S3_Directional_Block_Sensitivity.csv",
    index=False
)

print("Supplementary tables saved successfully.")

display(bootstrap_summary.round(4))
display(directional_bootstrap.round(4))

# =================================================================
# NOTEBOOK CELL 44
# =================================================================

# ============================================================
# STEP 19A: ORIGINAL HIGH-FREQUENCY DATASET AUDIT
# ============================================================

from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path("/content/dynamic_gas_data")

raw_files = [
    DATA_DIR / "ethylene_CO.txt",
    DATA_DIR / "ethylene_methane.txt"
]

print("=" * 70)
print("ORIGINAL HIGH-FREQUENCY DATASET AUDIT")
print("=" * 70)

for path in raw_files:

    assert path.exists(), f"File not found: {path}"

    print("\nFile:", path.name)

    print(
        "File size (MB):",
        round(path.stat().st_size / 1e6, 2)
    )

    # Read only the first 10,000 observations
    # to avoid unnecessary memory consumption.

    preview = pd.read_csv(
        path,
        sep=r"\s+",
        skiprows=1,
        header=None,
        nrows=10000
    )

    timestamps = preview.iloc[:, 0].to_numpy(
        dtype=float
    )

    intervals = np.diff(timestamps)

    median_dt = np.median(intervals)

    print("Preview shape:", preview.shape)

    print("Number of columns:", preview.shape[1])

    print("Median sampling interval (s):", median_dt)

    print(
        "Estimated sampling frequency (Hz):",
        round(1 / median_dt, 4)
    )

    print("Minimum interval (s):", intervals.min())

    print("Maximum interval (s):", intervals.max())

    print(
        "Non-positive intervals:",
        np.sum(intervals <= 0)
    )

    print(
        "Missing values:",
        preview.isna().sum().sum()
    )

    display(preview.head())

print("\nSTEP 19A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 45
# =================================================================

# ============================================================
# STEP 19B: COMPLETE TIMESTAMP AND TRANSITION AUDIT
# ============================================================

from pathlib import Path
import numpy as np
import pandas as pd
import time

DATA_DIR = Path("/content/dynamic_gas_data")

audit_rows = []

for filename in ["ethylene_CO.txt", "ethylene_methane.txt"]:

    print("\n" + "=" * 70)
    print(filename)
    print("=" * 70)

    start = time.perf_counter()

    # Read only time and gas concentration columns
    # to reduce memory consumption.

    raw_meta = pd.read_csv(
        DATA_DIR / filename,
        sep=r"\s+",
        skiprows=1,
        header=None,
        usecols=[0, 1, 2],
        dtype=np.float64
    )

    raw_meta.columns = [
        "time",
        "gas",
        "ethylene"
    ]

    t = raw_meta["time"].to_numpy()

    dt = np.diff(t)

    gas_values = raw_meta[
        ["gas", "ethylene"]
    ].to_numpy()

    transitions = np.any(
        np.diff(gas_values, axis=0) != 0,
        axis=1
    )

    n = len(raw_meta)
    duration = t[-1] - t[0]

    repeated = np.sum(dt == 0)
    backward = np.sum(dt < 0)

    transition_count = np.sum(transitions)

    repeated_transition_count = np.sum(
        transitions & (dt == 0)
    )

    actual_frequency = (n - 1) / duration

    print("Total observations:", n)
    print("Start time (s):", t[0])
    print("End time (s):", t[-1])
    print("Duration (s):", duration)
    print("Duration (h):", duration / 3600)

    print("\nTIMESTAMP STATISTICS")

    print("Median interval (s):", np.median(dt))
    print("Mean interval (s):", np.mean(dt))
    print("Minimum interval (s):", np.min(dt))
    print("Maximum interval (s):", np.max(dt))

    print("Repeated timestamps:", repeated)
    print("Backward timestamps:", backward)

    print(
        "Repeated timestamp percentage:",
        100 * repeated / len(dt)
    )

    print(
        "Average acquisition frequency (Hz):",
        actual_frequency
    )

    print("\nTRANSITION STATISTICS")

    print(
        "Original transition events:",
        transition_count
    )

    print(
        "Transitions at repeated timestamps:",
        repeated_transition_count
    )

    print(
        "Missing values:",
        raw_meta.isna().sum().sum()
    )

    print("\nROW-BASED DOWNSAMPLING AUDIT")

    for fs in [1, 2, 5, 10, 100]:

        stride = 100 // fs

        sampled = raw_meta.iloc[::stride]

        sampled_gas = sampled[
            ["gas", "ethylene"]
        ].to_numpy()

        sampled_time = sampled[
            "time"
        ].to_numpy()

        sampled_transitions = np.sum(
            np.any(
                np.diff(sampled_gas, axis=0) != 0,
                axis=1
            )
        )

        sampled_dt = np.diff(sampled_time)

        retention = (
            100 * sampled_transitions /
            transition_count
        )

        audit_rows.append({
            "Dataset": filename,
            "Nominal_Frequency_Hz": fs,
            "Stride": stride,
            "Samples": len(sampled),
            "Duration_s": (
                sampled_time[-1] -
                sampled_time[0]
            ),
            "Median_Interval_s": np.median(
                sampled_dt
            ),
            "Repeated_Timestamps": np.sum(
                sampled_dt == 0
            ),
            "Backward_Timestamps": np.sum(
                sampled_dt < 0
            ),
            "Transition_Events": sampled_transitions,
            "Original_Transition_Events": transition_count,
            "Transition_Count_Ratio_pct": retention
        })

        print(
            f"{fs:3d} Hz | "
            f"Samples: {len(sampled):9d} | "
            f"Events: {sampled_transitions:4d} | "
            f"Count ratio: {retention:.2f}%"
        )

    print(
        "\nProcessing time (s):",
        round(time.perf_counter() - start, 2)
    )

    del raw_meta, t, dt, gas_values, transitions

# ============================================================
# CONSOLIDATED AUDIT TABLE
# ============================================================

sampling_audit_df = pd.DataFrame(audit_rows)

print("\n" + "=" * 70)
print("CONSOLIDATED SAMPLING FREQUENCY AUDIT")
print("=" * 70)

display(sampling_audit_df)

# Save results

OUTPUT_DIR = Path(
    "/content/Reviewer_Revision_Outputs"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

sampling_audit_df.to_csv(
    OUTPUT_DIR /
    "22_Sampling_Frequency_Dataset_Audit.csv",
    index=False
)

print("\nSTEP 19B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 46
# =================================================================

# ============================================================
# STEP 19C.1: ESTABLISH REFERENCE CONFIGURATION
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path

SAMPLING_FREQUENCIES = [1, 2, 5, 10, 100]

REFERENCE_SENSORS = [
    "s6", "s5", "s14", "s16",
    "s8", "s7", "s13", "s12",
    "s3", "s15", "s4", "s11"
]

REFERENCE_ALPHA = 0.4
REFERENCE_THRESHOLD = 0.04230292699780656

REFERENCE_WINDOW = 30.0
REFERENCE_FA_LIMIT = 3.0

REFERENCE_PERCENTILES = [
    90, 92, 94, 95, 96, 97,
    98, 99, 99.5, 99.7, 99.8, 99.9
]

# Original chronological split boundaries

DEV_END_TIME = float(val["time"].iloc[0])
VAL_END_TIME = float(test["time"].iloc[0])

print("=" * 70)
print("REFERENCE CONFIGURATION")
print("=" * 70)

print("Development end boundary:", DEV_END_TIME)
print("Validation end boundary:", VAL_END_TIME)

print("Reference sensors:", REFERENCE_SENSORS)
print("Reference alpha:", REFERENCE_ALPHA)
print("Reference threshold:", REFERENCE_THRESHOLD)

print("\nORIGINAL SPLIT VERIFICATION")

for name, frame in [
    ("Development", dev),
    ("Validation", val),
    ("Test", test)
]:

    print(
        name,
        "| Samples:", len(frame),
        "| Events:",
        int(frame["transition_event"].sum()),
        "| Start:", frame["time"].iloc[0],
        "| End:", frame["time"].iloc[-1]
    )

print("\nFREQUENCY-SPECIFIC EWMA PARAMETERS")

parameter_rows = []

for fs in SAMPLING_FREQUENCIES:

    alpha = 1 - (1 - REFERENCE_ALPHA)**(1/fs)

    parameter_rows.append({
        "Frequency_Hz": fs,
        "Row_Stride": 100 // fs,
        "Nominal_Interval_s": 1/fs,
        "EWMA_Alpha": alpha,
        "Detection_Window_s": REFERENCE_WINDOW
    })

frequency_parameters = pd.DataFrame(
    parameter_rows
)

display(frequency_parameters.round(8))

print("\nSTEP 19C.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 47
# =================================================================

# ============================================================
# STEP 19C.2: TRANSITION IDENTITY AND TIMESTAMP AUDIT
# ============================================================

raw_co_meta = pd.read_csv(
    "/content/dynamic_gas_data/ethylene_CO.txt",
    sep=r"\s+",
    skiprows=1,
    header=None,
    usecols=[0, 1, 2],
    dtype=np.float64
)

raw_co_meta.columns = [
    "time", "co", "ethylene"
]

def extract_transition_records(frame):

    gas = frame[
        ["co", "ethylene"]
    ].to_numpy()

    changed = np.any(
        np.diff(gas, axis=0) != 0,
        axis=1
    )

    positions = np.flatnonzero(changed) + 1

    records = pd.DataFrame({
        "Event_ID": np.arange(len(positions)),
        "Event_Time": frame["time"].to_numpy()[positions],
        "CO_Before": gas[positions-1, 0],
        "CO_After": gas[positions, 0],
        "Ethylene_Before": gas[positions-1, 1],
        "Ethylene_After": gas[positions, 1]
    })

    return records

# Native 100 Hz reference events

native_co_events = extract_transition_records(
    raw_co_meta
)

assert len(native_co_events) == 372

transition_audit_rows = []
frequency_event_records = {}

identity_columns = [
    "CO_Before",
    "CO_After",
    "Ethylene_Before",
    "Ethylene_After"
]

for fs in SAMPLING_FREQUENCIES:

    stride = 100 // fs

    sampled_meta = raw_co_meta.iloc[
        ::stride
    ].reset_index(drop=True)

    sampled_events = extract_transition_records(
        sampled_meta
    )

    frequency_event_records[fs] = sampled_events

    same_count = (
        len(sampled_events)
        == len(native_co_events)
    )

    same_sequence = (
        same_count
        and np.array_equal(
            sampled_events[identity_columns].to_numpy(),
            native_co_events[identity_columns].to_numpy()
        )
    )

    assert same_sequence, (
        f"Transition identity mismatch at {fs} Hz"
    )

    shifts = (
        sampled_events["Event_Time"].to_numpy()
        - native_co_events["Event_Time"].to_numpy()
    )

    transition_audit_rows.append({
        "Frequency_Hz": fs,
        "Events": len(sampled_events),
        "Identical_Transition_Sequence": same_sequence,
        "Mean_Shift_s": shifts.mean(),
        "Median_Shift_s": np.median(shifts),
        "Min_Shift_s": shifts.min(),
        "Max_Shift_s": shifts.max(),
        "Mean_Absolute_Shift_s": np.abs(shifts).mean()
    })

transition_identity_audit = pd.DataFrame(
    transition_audit_rows
)

print("=" * 70)
print("TRANSITION IDENTITY AND TIMESTAMP AUDIT")
print("=" * 70)

display(
    transition_identity_audit.round(6)
)

print("\nNATIVE REFERENCE TRANSITION RECORDS")

display(native_co_events.head(10))

OUTPUT_DIR = Path(
    "/content/Reviewer_Revision_Outputs"
)

transition_identity_audit.to_csv(
    OUTPUT_DIR /
    "23_Transition_Identity_Timestamp_Audit.csv",
    index=False
)

native_co_events.to_csv(
    OUTPUT_DIR /
    "24_Native_CO_Transition_Records.csv",
    index=False
)

print("\nSTEP 19C.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 48
# =================================================================

# ============================================================
# STEP 19C.3: ORIGINAL 1 Hz REFERENCE VERIFICATION
# ============================================================

co_reference_1hz = pd.concat(
    [dev, val, test],
    ignore_index=True
)

reconstructed_1hz = raw_co_meta.iloc[
    ::100
].reset_index(drop=True)

print("=" * 70)
print("1 Hz REFERENCE VERIFICATION")
print("=" * 70)

print("Original samples:", len(co_reference_1hz))
print("Reconstructed samples:", len(reconstructed_1hz))

assert len(co_reference_1hz) == len(reconstructed_1hz)

timestamp_difference = np.max(
    np.abs(
        co_reference_1hz["time"].to_numpy()
        - reconstructed_1hz["time"].to_numpy()
    )
)

print(
    "Maximum timestamp difference (s):",
    timestamp_difference
)

assert timestamp_difference < 1e-8

original_events = co_reference_1hz.loc[
    co_reference_1hz["transition_event"] == 1,
    "time"
].to_numpy()

reconstructed_events = frequency_event_records[1][
    "Event_Time"
].to_numpy()

assert np.array_equal(
    original_events,
    reconstructed_events
)

print("Original transition events:", len(original_events))

print(
    "Reconstructed transition events:",
    len(reconstructed_events)
)

print("\nPASS: Original 1 Hz reference timestamps reproduced.")
print("STEP 19C.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 49
# =================================================================

# ============================================================
# STEP 19D.1: LOAD NATIVE CO SENSOR DATA
# ============================================================

import numpy as np
import pandas as pd
import time
import gc

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from scipy.signal import lfilter

CO_RAW_PATH = Path(
    "/content/dynamic_gas_data/ethylene_CO.txt"
)

all_columns = [
    "time", "co", "ethylene"
] + [f"s{i}" for i in range(1, 17)]

selected_columns = [
    "time"
] + REFERENCE_SENSORS

selected_indices = sorted([
    all_columns.index(c)
    for c in selected_columns
])

start = time.perf_counter()

raw_co_sensors = pd.read_csv(
    CO_RAW_PATH,
    sep=r"\s+",
    skiprows=1,
    header=None,
    usecols=selected_indices,
    dtype=np.float64
)

raw_co_sensors.columns = [
    all_columns[i]
    for i in selected_indices
]

raw_co_sensors = raw_co_sensors[
    selected_columns
]

assert len(raw_co_sensors) == 4208261

assert raw_co_sensors.isna().sum().sum() == 0

assert raw_co_sensors[
    "time"
].is_monotonic_increasing

print("=" * 70)
print("NATIVE CO SENSOR DATA")
print("=" * 70)

print("Shape:", raw_co_sensors.shape)

print("Selected sensors:", REFERENCE_SENSORS)

print(
    "Memory usage (MB):",
    raw_co_sensors.memory_usage(
        deep=True
    ).sum() / 1e6
)

print(
    "Loading time (s):",
    time.perf_counter() - start
)

display(raw_co_sensors.head())

print("\nSTEP 19D.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 50
# =================================================================

# ============================================================
# STEP 19D.2: SENSOR-LEVEL REPRODUCIBILITY AUDIT
# ============================================================

native_sampled_1hz = raw_co_sensors.iloc[
    ::100
].reset_index(drop=True)

reference_sensor_data = co_reference_1hz[
    REFERENCE_SENSORS
].to_numpy()

reconstructed_sensor_data = native_sampled_1hz[
    REFERENCE_SENSORS
].to_numpy()

assert (
    reference_sensor_data.shape
    == reconstructed_sensor_data.shape
)

sensor_audit_rows = []

for i, sensor in enumerate(REFERENCE_SENSORS):

    difference = np.abs(
        reference_sensor_data[:, i]
        - reconstructed_sensor_data[:, i]
    )

    sensor_audit_rows.append({
        "Sensor": sensor,
        "Mean_Absolute_Difference": difference.mean(),
        "Maximum_Absolute_Difference": difference.max(),
        "Identical": np.allclose(
            reference_sensor_data[:, i],
            reconstructed_sensor_data[:, i],
            atol=1e-10,
            rtol=0
        )
    })

sensor_reproduction_audit = pd.DataFrame(
    sensor_audit_rows
)

display(sensor_reproduction_audit)

assert sensor_reproduction_audit[
    "Identical"
].all()

print("\nPASS: All 12 sensor channels reproduced.")

print("STEP 19D.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 51
# =================================================================

# ============================================================
# STEP 19D.3: FREQUENCY-SPECIFIC DETECTOR SCORING
# ============================================================

def fast_ewma(signal, alpha):

    signal = np.asarray(
        signal, dtype=np.float64
    )

    if len(signal) == 0:
        return signal.copy()

    filtered, _ = lfilter(
        [alpha],
        [1, -(1-alpha)],
        signal,
        zi=[(1-alpha)*signal[0]]
    )

    return filtered


# Verify fast EWMA against original implementation

probe = np.array([
    0.0, 0.1, 0.3, 0.2, 0.5, 0.1
])

assert np.allclose(
    fast_ewma(probe, 0.4),
    ewma(probe, alpha=0.4),
    atol=1e-12
)

print("PASS: Fast EWMA matches original implementation.")


def generate_frequency_scores(fs):

    stride = 100 // fs

    sampled = raw_co_sensors.iloc[
        ::stride
    ]

    timestamps = sampled[
        "time"
    ].to_numpy()

    sensor_values = sampled[
        REFERENCE_SENSORS
    ].to_numpy(dtype=np.float64)

    dev_end = np.searchsorted(
        timestamps,
        DEV_END_TIME,
        side="left"
    )

    val_end = np.searchsorted(
        timestamps,
        VAL_END_TIME,
        side="left"
    )

    alpha = 1 - (1 - REFERENCE_ALPHA)**(1/fs)

    # Development-only normalization

    scaler_f = StandardScaler()

    scaler_f.fit(
        sensor_values[:dev_end]
    )

    split_indices = {
        "Development": (0, dev_end),
        "Validation": (dev_end, val_end),
        "Test": (val_end, len(timestamps))
    }

    split_results = {}

    for split_name, (a, b) in split_indices.items():

        start = time.perf_counter()

        x = sensor_values[a:b]

        z = scaler_f.transform(x)

        delta = np.empty_like(z)

        delta[0, :] = 0.0

        np.subtract(
            z[1:],
            z[:-1],
            out=delta[1:]
        )

        np.abs(delta, out=delta)

        raw_score = np.median(
            delta, axis=1
        )

        scores_f = fast_ewma(
            raw_score, alpha
        )

        elapsed = (
            time.perf_counter() - start
        )

        split_results[split_name] = {
            "time": timestamps[a:b].copy(),
            "scores": scores_f,
            "samples": b-a,
            "scoring_time_s": elapsed
        }

        del z, delta, raw_score

        gc.collect()

    del sensor_values

    gc.collect()

    return {
        "frequency": fs,
        "alpha": alpha,
        "scaler": scaler_f,
        "splits": split_results
    }


frequency_score_results = {}

scoring_summary_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 60)
    print(f"PROCESSING {fs} Hz")
    print("=" * 60)

    result_f = generate_frequency_scores(fs)

    frequency_score_results[fs] = result_f

    for split_name, split in result_f[
        "splits"
    ].items():

        score = split["scores"]

        scoring_summary_rows.append({
            "Frequency_Hz": fs,
            "Split": split_name,
            "Samples": split["samples"],
            "EWMA_Alpha": result_f["alpha"],
            "Mean_Score": score.mean(),
            "Median_Score": np.median(score),
            "Maximum_Score": score.max(),
            "Scoring_Time_s": split["scoring_time_s"]
        })

        print(
            split_name,
            "| Samples:", split["samples"],
            "| Mean score:", round(score.mean(), 8),
            "| Time (s):",
            round(split["scoring_time_s"], 4)
        )

scoring_summary = pd.DataFrame(
    scoring_summary_rows
)

display(scoring_summary.round(8))

scoring_summary.to_csv(
    OUTPUT_DIR /
    "25_Frequency_Specific_Scoring_Summary.csv",
    index=False
)

print("\nSTEP 19D.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 52
# =================================================================

# ============================================================
# STEP 19D.4: ORIGINAL THRESHOLD REPRODUCIBILITY
# ============================================================

reference_dev_scores_19 = (
    frequency_score_results[1]
    ["splits"]["Development"]["scores"]
)

reconstructed_threshold_19 = float(
    np.percentile(
        reference_dev_scores_19,
        94
    )
)

threshold_difference = abs(
    reconstructed_threshold_19
    - REFERENCE_THRESHOLD
)

print("=" * 70)
print("1 Hz THRESHOLD REPRODUCIBILITY")
print("=" * 70)

print(
    "Original threshold:",
    REFERENCE_THRESHOLD
)

print(
    "Reconstructed threshold:",
    reconstructed_threshold_19
)

print(
    "Absolute difference:",
    threshold_difference
)

assert np.isclose(
    reconstructed_threshold_19,
    REFERENCE_THRESHOLD,
    atol=1e-10,
    rtol=0
)

print("\nPASS: Original 1 Hz threshold reproduced.")

print("STEP 19D.4 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 53
# =================================================================

# ============================================================
# STEP 19E.1: COMMON NATIVE EVENT GROUND TRUTH
# ============================================================

native_event_times = native_co_events[
    "Event_Time"
].to_numpy(dtype=float)

common_reference_events = {
    "Development": native_event_times[
        native_event_times < DEV_END_TIME
    ],

    "Validation": native_event_times[
        (native_event_times >= DEV_END_TIME)
        & (native_event_times < VAL_END_TIME)
    ],

    "Test": native_event_times[
        native_event_times >= VAL_END_TIME
    ]
}

print("=" * 70)
print("COMMON NATIVE EVENT GROUND TRUTH")
print("=" * 70)

for name, events in common_reference_events.items():

    print("\n", name)
    print("Number of events:", len(events))
    print("First event:", events[0])
    print("Last event:", events[-1])

assert sum(
    len(x)
    for x in common_reference_events.values()
) == 372

print("\nPASS: All native events accounted for.")

print("STEP 19E.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 54
# =================================================================

# ============================================================
# STEP 19E.2: TIME-BASED ALARM EPISODE EVALUATOR
# ============================================================

import numpy as np
import pandas as pd

def evaluate_frequency_alarms(
    timestamps,
    scores,
    event_times,
    threshold,
    frequency,
    detection_window=30.0
):

    timestamps = np.asarray(
        timestamps, dtype=float
    )

    scores = np.asarray(
        scores, dtype=float
    )

    event_times = np.sort(
        np.asarray(event_times, dtype=float)
    )

    assert len(timestamps) == len(scores)
    assert len(timestamps) > 1
    assert np.all(np.diff(timestamps) >= 0)

    # Threshold exceedances

    active = np.flatnonzero(
        scores >= threshold
    )

    if len(active) == 0:

        alarm_starts = np.array(
            [], dtype=float
        )

    else:

        # Consecutive positive observations form
        # one alarm episode.
        # Repeated timestamps remain in acquisition order.

        new_episode = np.r_[
            True,
            np.diff(active) > 1
        ]

        start_positions = active[
            new_episode
        ]

        alarm_starts = timestamps[
            start_positions
        ]

    # One-to-one chronological event-alarm matching

    used_alarms = np.zeros(
        len(alarm_starts),
        dtype=bool
    )

    delays = []
    matching_rows = []

    for event_id, event_time in enumerate(
        event_times
    ):

        left = np.searchsorted(
            alarm_starts,
            event_time,
            side="left"
        )

        right = np.searchsorted(
            alarm_starts,
            event_time + detection_window,
            side="right"
        )

        available = np.flatnonzero(
            ~used_alarms[left:right]
        )

        if len(available) > 0:

            alarm_id = left + available[0]

            used_alarms[alarm_id] = True

            delay = (
                alarm_starts[alarm_id]
                - event_time
            )

            delays.append(delay)

            matching_rows.append({
                "event_id": event_id,
                "event_time": event_time,
                "detected": True,
                "alarm_time": alarm_starts[alarm_id],
                "delay_s": delay
            })

        else:

            matching_rows.append({
                "event_id": event_id,
                "event_time": event_time,
                "detected": False,
                "alarm_time": np.nan,
                "delay_s": np.nan
            })

    n_events = len(event_times)
    n_alarms = len(alarm_starts)

    tp = int(used_alarms.sum())
    fn = n_events - tp
    fp = n_alarms - tp

    recall = tp / n_events if n_events else 0.0

    precision = tp / n_alarms if n_alarms else 0.0

    f1 = (
        2 * precision * recall /
        (precision + recall)
        if precision + recall > 0
        else 0.0
    )

    duration_h = (
        timestamps[-1] - timestamps[0]
    ) / 3600

    return {
        "Events": n_events,
        "Detected": tp,
        "Missed": fn,
        "Alarm_Episodes": n_alarms,
        "False_Alarm_Episodes": fp,
        "Recall": recall,
        "Precision": precision,
        "F1": f1,
        "False_Alarms_per_Hour": fp / duration_h,
        "Mean_Delay_s": (
            np.mean(delays) if delays else np.nan
        ),
        "Median_Delay_s": (
            np.median(delays) if delays else np.nan
        ),
        "Max_Delay_s": (
            np.max(delays) if delays else np.nan
        ),
        "matches": pd.DataFrame(matching_rows),
        "alarm_starts": alarm_starts
    }

print("STEP 19E.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 55
# =================================================================

# ============================================================
# STEP 19E.3: EVALUATOR REPRODUCIBILITY AUDIT
# ============================================================

original_test_events_19 = test.loc[
    test["transition_event"] == 1,
    "time"
].to_numpy()

reference_test_19 = (
    frequency_score_results[1]
    ["splits"]["Test"]
)

reference_eval_19 = evaluate_frequency_alarms(
    timestamps=reference_test_19["time"],
    scores=reference_test_19["scores"],
    event_times=original_test_events_19,
    threshold=REFERENCE_THRESHOLD,
    frequency=1,
    detection_window=30.0
)

expected_reference_19 = {
    "Events": 71,
    "Detected": 37,
    "Missed": 34,
    "Alarm_Episodes": 39,
    "False_Alarm_Episodes": 2,
    "Recall": 37/71,
    "Precision": 37/39,
    "F1": 74/110,
    "Median_Delay_s": 18.0,
    "Max_Delay_s": 30.0
}

evaluator_audit_rows = []

for metric, expected in expected_reference_19.items():

    reproduced = reference_eval_19[metric]

    passed = np.isclose(
        reproduced,
        expected,
        atol=1e-8,
        rtol=0
    )

    evaluator_audit_rows.append({
        "Metric": metric,
        "Expected": expected,
        "Reproduced": reproduced,
        "Status": "PASS" if passed else "FAIL"
    })

evaluator_audit_19 = pd.DataFrame(
    evaluator_audit_rows
)

print("=" * 70)
print("ORIGINAL 1 Hz EVALUATOR VERIFICATION")
print("=" * 70)

display(evaluator_audit_19)

assert (
    evaluator_audit_19["Status"] == "PASS"
).all(), "Evaluator mismatch: investigate before proceeding."

print("\nPASS: Original 1 Hz evaluation reproduced.")

print("STEP 19E.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 56
# =================================================================

# ============================================================
# STEP 19E.4: FREQUENCY-SPECIFIC VALIDATION SWEEP
# ============================================================

frequency_validation_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 60)
    print(f"VALIDATION AT {fs} Hz")
    print("=" * 60)

    result_f = frequency_score_results[fs]

    dev_scores_f = result_f[
        "splits"
    ]["Development"]["scores"]

    val_f = result_f[
        "splits"
    ]["Validation"]

    for percentile in REFERENCE_PERCENTILES:

        threshold = float(
            np.percentile(
                dev_scores_f,
                percentile
            )
        )

        metrics = evaluate_frequency_alarms(
            timestamps=val_f["time"],
            scores=val_f["scores"],
            event_times=common_reference_events[
                "Validation"
            ],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW
        )

        row = {
            "Frequency_Hz": fs,
            "Percentile": percentile,
            "Threshold": threshold,
            "EWMA_Alpha": result_f["alpha"]
        }

        row.update({
            k: v for k, v in metrics.items()
            if k not in ["matches", "alarm_starts"]
        })

        row["Eligible"] = (
            metrics["False_Alarms_per_Hour"]
            <= REFERENCE_FA_LIMIT
        )

        frequency_validation_rows.append(row)

        print(
            f"P={percentile:5.1f} | "
            f"Recall={metrics['Recall']:.4f} | "
            f"F1={metrics['F1']:.4f} | "
            f"FA/h={metrics['False_Alarms_per_Hour']:.4f} | "
            f"Eligible={row['Eligible']}"
        )

frequency_validation_df = pd.DataFrame(
    frequency_validation_rows
)

assert len(frequency_validation_df) == 60

frequency_validation_df.to_csv(
    OUTPUT_DIR /
    "26_Sampling_Frequency_Validation_Sweep.csv",
    index=False
)

print("\nSTEP 19E.4 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 57
# =================================================================

# ============================================================
# STEP 19E.5: SELECT FREQUENCY-SPECIFIC CONFIGURATIONS
# ============================================================

selected_frequency_rows = []

for fs in SAMPLING_FREQUENCIES:

    eligible = frequency_validation_df.loc[
        (frequency_validation_df["Frequency_Hz"] == fs)
        & frequency_validation_df["Eligible"]
    ].copy()

    if eligible.empty:

        print(
            f"WARNING: No eligible configuration "
            f"at {fs} Hz."
        )

        continue

    ranked = eligible.sort_values(
        by=[
            "F1",
            "False_Alarms_per_Hour",
            "Recall",
            "Percentile"
        ],
        ascending=[
            False,
            True,
            False,
            False
        ]
    )

    selected_frequency_rows.append(
        ranked.iloc[0].to_dict()
    )

selected_frequency_configs = pd.DataFrame(
    selected_frequency_rows
)

print("=" * 70)
print("SELECTED FREQUENCY-SPECIFIC CONFIGURATIONS")
print("=" * 70)

display(
    selected_frequency_configs[[
        "Frequency_Hz",
        "Percentile",
        "Threshold",
        "EWMA_Alpha",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s"
    ]].round(8)
)

selected_frequency_configs.to_csv(
    OUTPUT_DIR /
    "27_Selected_Sampling_Frequency_Configurations.csv",
    index=False
)

print(
    "\nEligible frequencies:",
    len(selected_frequency_configs),
    "out of 5"
)

print("STEP 19E.5 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 58
# =================================================================

# ============================================================
# STEP 19E.6: CONSOLIDATED VALIDATION RESULTS
# ============================================================

print("=" * 70)
print("VALIDATION SWEEP VERIFICATION")
print("=" * 70)

assert "frequency_validation_df" in globals(), (
    "Please execute Step 19E.4 first."
)

assert "selected_frequency_configs" in globals(), (
    "Please execute Step 19E.5 first."
)

print(
    "Total candidate operating points:",
    len(frequency_validation_df)
)

assert len(frequency_validation_df) == 60

print("\nELIGIBLE OPERATING POINTS BY FREQUENCY")

eligibility_summary = (
    frequency_validation_df
    .groupby("Frequency_Hz")
    .agg(
        Total_Candidates=("Eligible", "size"),
        Eligible_Candidates=("Eligible", "sum"),
        Maximum_F1=("F1", "max"),
        Minimum_FA_per_Hour=(
            "False_Alarms_per_Hour", "min"
        )
    )
    .reset_index()
)

display(eligibility_summary.round(6))

print("\n" + "=" * 70)
print("SELECTED FREQUENCY-SPECIFIC CONFIGURATIONS")
print("=" * 70)

display(
    selected_frequency_configs[[
        "Frequency_Hz",
        "Percentile",
        "Threshold",
        "EWMA_Alpha",
        "Events",
        "Detected",
        "Missed",
        "Alarm_Episodes",
        "False_Alarm_Episodes",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s"
    ]].round(8)
)

print("\nNumber of eligible frequencies:",
      len(selected_frequency_configs))

assert (
    selected_frequency_configs[
        "False_Alarms_per_Hour"
    ] <= REFERENCE_FA_LIMIT
).all()

print("\nPASS: All selected configurations satisfy")
print("the validation false-alarm constraint.")

print("\nSTEP 19E.6 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 59
# =================================================================

# ============================================================
# STEP 19E.7: EXTENDED VALIDATION THRESHOLD SEARCH
# ============================================================

EXTENDED_PERCENTILES = [
    99.95,
    99.97,
    99.98,
    99.99,
    99.995,
    99.999,
    100.0
]

extended_validation_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 65)
    print(f"EXTENDED VALIDATION AT {fs} Hz")
    print("=" * 65)

    result_f = frequency_score_results[fs]

    dev_scores_f = result_f[
        "splits"
    ]["Development"]["scores"]

    val_f = result_f[
        "splits"
    ]["Validation"]

    for percentile in EXTENDED_PERCENTILES:

        threshold = float(
            np.percentile(
                dev_scores_f,
                percentile
            )
        )

        metrics = evaluate_frequency_alarms(
            timestamps=val_f["time"],
            scores=val_f["scores"],
            event_times=common_reference_events[
                "Validation"
            ],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW
        )

        row = {
            "Frequency_Hz": fs,
            "Percentile": percentile,
            "Threshold": threshold,
            "EWMA_Alpha": result_f["alpha"]
        }

        row.update({
            k: v for k, v in metrics.items()
            if k not in ["matches", "alarm_starts"]
        })

        row["Eligible"] = (
            metrics["False_Alarms_per_Hour"]
            <= REFERENCE_FA_LIMIT
        )

        extended_validation_rows.append(row)

        print(
            f"P={percentile:7.3f} | "
            f"Detected={metrics['Detected']:3d} | "
            f"Recall={metrics['Recall']:.4f} | "
            f"F1={metrics['F1']:.4f} | "
            f"FA/h={metrics['False_Alarms_per_Hour']:.4f} | "
            f"Eligible={row['Eligible']}"
        )

extended_validation_df = pd.DataFrame(
    extended_validation_rows
)

combined_frequency_validation = pd.concat(
    [
        frequency_validation_df,
        extended_validation_df
    ],
    ignore_index=True
)

assert len(combined_frequency_validation) == 95

combined_frequency_validation.to_csv(
    OUTPUT_DIR /
    "28_Extended_Frequency_Validation_Sweep.csv",
    index=False
)

print("\nTOTAL CANDIDATE OPERATING POINTS:",
      len(combined_frequency_validation))

print("\nSTEP 19E.7 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 60
# =================================================================

# ============================================================
# STEP 19E.8: UPDATED VALIDATION CONFIGURATION SELECTION
# ============================================================

updated_selected_rows = []

for fs in SAMPLING_FREQUENCIES:

    subset = combined_frequency_validation.loc[
        combined_frequency_validation[
            "Frequency_Hz"
        ] == fs
    ].copy()

    eligible = subset.loc[
        subset["Eligible"]
    ].copy()

    print("\nFrequency:", fs, "Hz")
    print("Total candidates:", len(subset))
    print("Eligible candidates:", len(eligible))

    if eligible.empty:

        print("NO ELIGIBLE OPERATING POINT")

        print(
            "Minimum FA/h:",
            subset["False_Alarms_per_Hour"].min()
        )

        continue

    ranked = eligible.sort_values(
        by=[
            "F1",
            "False_Alarms_per_Hour",
            "Recall",
            "Percentile"
        ],
        ascending=[
            False,
            True,
            False,
            False
        ]
    )

    best = ranked.iloc[0]

    updated_selected_rows.append(
        best.to_dict()
    )

    print("Selected percentile:", best["Percentile"])
    print("Selected threshold:", best["Threshold"])
    print("Validation recall:", best["Recall"])
    print("Validation F1:", best["F1"])
    print("Validation FA/h:", best["False_Alarms_per_Hour"])

updated_frequency_configs = pd.DataFrame(
    updated_selected_rows
)

print("\n" + "=" * 70)
print("UPDATED FREQUENCY-SPECIFIC CONFIGURATIONS")
print("=" * 70)

display(
    updated_frequency_configs[[
        "Frequency_Hz",
        "Percentile",
        "Threshold",
        "Events",
        "Detected",
        "Missed",
        "Alarm_Episodes",
        "False_Alarm_Episodes",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s"
    ]].round(8)
)

updated_frequency_configs.to_csv(
    OUTPUT_DIR /
    "29_Extended_Selected_Frequency_Configurations.csv",
    index=False
)

print("\nEligible frequencies:",
      len(updated_frequency_configs),
      "out of 5")

print("\nSTEP 19E.8 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 61
# =================================================================

# ============================================================
# STEP 19E.9A: FIXED PHYSICAL DIFFERENCING INTERVAL
# ============================================================

import numpy as np
import pandas as pd
import time
import gc

from sklearn.preprocessing import StandardScaler

FIXED_LAG_SECONDS = 1.0

fixed_lag_results = {}
fixed_lag_summary_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 65)
    print(f"FIXED-LAG SCORING AT {fs} Hz")
    print("=" * 65)

    stride = 100 // fs
    lag_samples = int(fs * FIXED_LAG_SECONDS)

    sampled = raw_co_sensors.iloc[::stride]

    timestamps = sampled["time"].to_numpy()

    dev_end = np.searchsorted(
        timestamps, DEV_END_TIME, side="left"
    )

    val_end = np.searchsorted(
        timestamps, VAL_END_TIME, side="left"
    )

    alpha = 1 - (1 - REFERENCE_ALPHA)**(1/fs)

    scaler_f = frequency_score_results[fs]["scaler"]

    split_indices = {
        "Development": (0, dev_end),
        "Validation": (dev_end, val_end),
        "Test": (val_end, len(timestamps))
    }

    fixed_lag_results[fs] = {
        "alpha": alpha,
        "lag_samples": lag_samples,
        "splits": {}
    }

    for split_name, (a, b) in split_indices.items():

        start = time.perf_counter()

        x = sampled.iloc[a:b][
            REFERENCE_SENSORS
        ].to_numpy(dtype=np.float64)

        z = scaler_f.transform(x)

        delta = np.zeros_like(z)

        np.subtract(
            z[lag_samples:],
            z[:-lag_samples],
            out=delta[lag_samples:]
        )

        np.abs(delta, out=delta)

        raw_score = np.median(delta, axis=1)

        scores = fast_ewma(raw_score, alpha)

        elapsed = time.perf_counter() - start

        fixed_lag_results[fs]["splits"][split_name] = {
            "time": timestamps[a:b].copy(),
            "scores": scores,
            "samples": b-a,
            "scoring_time_s": elapsed
        }

        fixed_lag_summary_rows.append({
            "Frequency_Hz": fs,
            "Split": split_name,
            "Lag_Samples": lag_samples,
            "Nominal_Lag_s": FIXED_LAG_SECONDS,
            "EWMA_Alpha": alpha,
            "Mean_Score": scores.mean(),
            "Median_Score": np.median(scores),
            "Maximum_Score": scores.max(),
            "Scoring_Time_s": elapsed
        })

        print(
            split_name,
            "| Lag:", lag_samples,
            "| Mean score:", round(scores.mean(), 8),
            "| Time (s):", round(elapsed, 4)
        )

        del x, z, delta, raw_score
        gc.collect()

fixed_lag_summary = pd.DataFrame(
    fixed_lag_summary_rows
)

display(fixed_lag_summary.round(8))

fixed_lag_summary.to_csv(
    OUTPUT_DIR /
    "30_Fixed_Lag_Scoring_Summary.csv",
    index=False
)

print("\nSTEP 19E.9A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 62
# =================================================================

# ============================================================
# STEP 19E.9B: FIXED-LAG REPRODUCIBILITY CHECK
# ============================================================

print("=" * 70)
print("1 Hz FIXED-LAG EQUIVALENCE")
print("=" * 70)

for split_name in [
    "Development",
    "Validation",
    "Test"
]:

    original_scores = frequency_score_results[1][
        "splits"
    ][split_name]["scores"]

    fixed_scores = fixed_lag_results[1][
        "splits"
    ][split_name]["scores"]

    maximum_difference = np.max(
        np.abs(original_scores - fixed_scores)
    )

    print(
        split_name,
        "| Maximum difference:",
        maximum_difference
    )

    assert np.allclose(
        original_scores,
        fixed_scores,
        atol=1e-10,
        rtol=0
    )

print("\nPASS: Fixed-lag scoring reproduces 1 Hz scores.")

print("STEP 19E.9B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 63
# =================================================================

# ============================================================
# STEP 19E.9C: FIXED-LAG VALIDATION SWEEP
# ============================================================

ALL_PERCENTILES = sorted(set(
    REFERENCE_PERCENTILES +
    EXTENDED_PERCENTILES
))

fixed_lag_validation_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 65)
    print(f"FIXED-LAG VALIDATION AT {fs} Hz")
    print("=" * 65)

    result_f = fixed_lag_results[fs]

    dev_scores = result_f[
        "splits"
    ]["Development"]["scores"]

    val_f = result_f[
        "splits"
    ]["Validation"]

    for percentile in ALL_PERCENTILES:

        threshold = float(
            np.percentile(dev_scores, percentile)
        )

        metrics = evaluate_frequency_alarms(
            timestamps=val_f["time"],
            scores=val_f["scores"],
            event_times=common_reference_events[
                "Validation"
            ],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW
        )

        row = {
            "Frequency_Hz": fs,
            "Percentile": percentile,
            "Threshold": threshold,
            "EWMA_Alpha": result_f["alpha"],
            "Lag_Samples": result_f["lag_samples"]
        }

        row.update({
            k: v for k, v in metrics.items()
            if k not in ["matches", "alarm_starts"]
        })

        row["Eligible"] = (
            metrics["False_Alarms_per_Hour"]
            <= REFERENCE_FA_LIMIT
        )

        fixed_lag_validation_rows.append(row)

        print(
            f"P={percentile:7.3f} | "
            f"Recall={metrics['Recall']:.4f} | "
            f"F1={metrics['F1']:.4f} | "
            f"FA/h={metrics['False_Alarms_per_Hour']:.4f} | "
            f"Eligible={row['Eligible']}"
        )

fixed_lag_validation_df = pd.DataFrame(
    fixed_lag_validation_rows
)

assert len(fixed_lag_validation_df) == 95

fixed_lag_validation_df.to_csv(
    OUTPUT_DIR /
    "31_Fixed_Lag_Validation_Sweep.csv",
    index=False
)

print("\nSTEP 19E.9C COMPLETED.")

# =================================================================
# NOTEBOOK CELL 64
# =================================================================

# ============================================================
# STEP 19E.9D: COMPARATIVE VALIDATION ANALYSIS
# ============================================================

comparison_rows = []

for fs in SAMPLING_FREQUENCIES:

    for method, table in [
        (
            "A - Consecutive sample",
            combined_frequency_validation
        ),
        (
            "B - Fixed 1 s lag",
            fixed_lag_validation_df
        )
    ]:

        subset = table.loc[
            table["Frequency_Hz"] == fs
        ]

        eligible = subset.loc[
            subset["Eligible"]
        ]

        row = {
            "Frequency_Hz": fs,
            "Method": method,
            "Candidates": len(subset),
            "Eligible_Candidates": len(eligible),
            "Minimum_FA_per_Hour":
                subset["False_Alarms_per_Hour"].min()
        }

        if not eligible.empty:

            best = eligible.sort_values(
                by=[
                    "F1",
                    "False_Alarms_per_Hour",
                    "Recall",
                    "Percentile"
                ],
                ascending=[
                    False, True, False, False
                ]
            ).iloc[0]

            for metric in [
                "Percentile",
                "Threshold",
                "Detected",
                "Recall",
                "Precision",
                "F1",
                "False_Alarms_per_Hour",
                "Median_Delay_s"
            ]:

                row[metric] = best[metric]

        comparison_rows.append(row)

lag_comparison_df = pd.DataFrame(
    comparison_rows
)

print("=" * 70)
print("CONSECUTIVE-SAMPLE VS FIXED-LAG VALIDATION")
print("=" * 70)

display(lag_comparison_df.round(8))

lag_comparison_df.to_csv(
    OUTPUT_DIR /
    "32_Temporal_Lag_Validation_Comparison.csv",
    index=False
)

print("\nSTEP 19E.9D COMPLETED.")

# =================================================================
# NOTEBOOK CELL 65
# =================================================================

# ============================================================
# STEP 19E.10A: ALARM FRAGMENTATION SENSITIVITY
# ============================================================

MERGE_GAP_SECONDS = 0.5

def evaluate_merged_frequency_alarms(
    timestamps,
    scores,
    event_times,
    threshold,
    frequency,
    detection_window=30.0,
    merge_gap_seconds=0.5
):

    timestamps = np.asarray(
        timestamps, dtype=float
    )

    scores = np.asarray(
        scores, dtype=float
    )

    # Number of inactive samples that may be bridged
    # using the nominal sampling interval.

    allowed_inactive = int(
        np.floor(
            merge_gap_seconds * frequency + 1e-10
        )
    )

    active = np.flatnonzero(
        scores >= threshold
    )

    merged_active = np.zeros(
        len(scores), dtype=bool
    )

    merged_active[active] = True

    if len(active) > 1:

        gaps = np.diff(active) - 1

        bridge_positions = np.flatnonzero(
            (gaps > 0)
            & (gaps <= allowed_inactive)
        )

        for i in bridge_positions:

            merged_active[
                active[i]:active[i+1]+1
            ] = True

    # Reuse the verified event-matching evaluator

    metrics = evaluate_frequency_alarms(
        timestamps=timestamps,
        scores=merged_active.astype(float),
        event_times=event_times,
        threshold=0.5,
        frequency=frequency,
        detection_window=detection_window
    )

    metrics["Allowed_Inactive_Samples"] = (
        allowed_inactive
    )

    metrics["Bridged_Inactive_Samples"] = int(
        merged_active.sum() - len(active)
    )

    return metrics


print("=" * 70)
print("ALARM MERGING PARAMETERS")
print("=" * 70)

for fs in SAMPLING_FREQUENCIES:

    print(
        f"{fs:3d} Hz | "
        f"Allowed inactive samples: "
        f"{int(np.floor(MERGE_GAP_SECONDS * fs))}"
    )

print("\nSTEP 19E.10A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 66
# =================================================================

# ============================================================
# STEP 19E.10B: VERIFY ORIGINAL 1 Hz ALARM BEHAVIOUR
# ============================================================

val_1hz = fixed_lag_results[1][
    "splits"
]["Validation"]

original_metrics = evaluate_frequency_alarms(
    timestamps=val_1hz["time"],
    scores=val_1hz["scores"],
    event_times=common_reference_events["Validation"],
    threshold=REFERENCE_THRESHOLD,
    frequency=1,
    detection_window=REFERENCE_WINDOW
)

merged_metrics = evaluate_merged_frequency_alarms(
    timestamps=val_1hz["time"],
    scores=val_1hz["scores"],
    event_times=common_reference_events["Validation"],
    threshold=REFERENCE_THRESHOLD,
    frequency=1,
    detection_window=REFERENCE_WINDOW,
    merge_gap_seconds=MERGE_GAP_SECONDS
)

audit_rows = []

for metric in [
    "Detected",
    "Missed",
    "Alarm_Episodes",
    "False_Alarm_Episodes",
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]:

    passed = np.isclose(
        original_metrics[metric],
        merged_metrics[metric],
        atol=1e-10,
        rtol=0
    )

    audit_rows.append({
        "Metric": metric,
        "Original": original_metrics[metric],
        "Merged": merged_metrics[metric],
        "Status": "PASS" if passed else "FAIL"
    })

merge_audit_df = pd.DataFrame(audit_rows)

display(merge_audit_df)

assert (merge_audit_df["Status"] == "PASS").all()

assert np.array_equal(
    original_metrics["alarm_starts"],
    merged_metrics["alarm_starts"]
)

print("\nPASS: Original 1 Hz alarm behaviour preserved.")

print("STEP 19E.10B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 67
# =================================================================

# ============================================================
# STEP 19E.10C: FIXED-LAG AND MERGED-ALARM VALIDATION
# ============================================================

merged_validation_rows = []

for fs in SAMPLING_FREQUENCIES:

    print("\n" + "=" * 65)
    print(f"MERGED-ALARM VALIDATION AT {fs} Hz")
    print("=" * 65)

    result_f = fixed_lag_results[fs]

    dev_scores = result_f[
        "splits"
    ]["Development"]["scores"]

    val_f = result_f[
        "splits"
    ]["Validation"]

    for percentile in ALL_PERCENTILES:

        threshold = float(
            np.percentile(
                dev_scores, percentile
            )
        )

        metrics = evaluate_merged_frequency_alarms(
            timestamps=val_f["time"],
            scores=val_f["scores"],
            event_times=common_reference_events[
                "Validation"
            ],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW,
            merge_gap_seconds=MERGE_GAP_SECONDS
        )

        row = {
            "Frequency_Hz": fs,
            "Percentile": percentile,
            "Threshold": threshold,
            "EWMA_Alpha": result_f["alpha"],
            "Lag_Samples": result_f["lag_samples"],
            "Merge_Gap_s": MERGE_GAP_SECONDS
        }

        row.update({
            k: v for k, v in metrics.items()
            if k not in ["matches", "alarm_starts"]
        })

        row["Eligible"] = (
            metrics["False_Alarms_per_Hour"]
            <= REFERENCE_FA_LIMIT
        )

        merged_validation_rows.append(row)

        print(
            f"P={percentile:7.3f} | "
            f"Recall={metrics['Recall']:.4f} | "
            f"F1={metrics['F1']:.4f} | "
            f"FA/h={metrics['False_Alarms_per_Hour']:.4f} | "
            f"Eligible={row['Eligible']}"
        )

merged_validation_df = pd.DataFrame(
    merged_validation_rows
)

assert len(merged_validation_df) == 95

merged_validation_df.to_csv(
    OUTPUT_DIR /
    "33_Merged_Alarm_Validation_Sweep.csv",
    index=False
)

print("\nSTEP 19E.10C COMPLETED.")

# =================================================================
# NOTEBOOK CELL 68
# =================================================================

# ============================================================
# STEP 19E.10D: FINAL COMPARATIVE VALIDATION TABLE
# ============================================================

validation_methods = {
    "A - Consecutive sample":
        combined_frequency_validation,

    "B - Fixed 1 s lag":
        fixed_lag_validation_df,

    "C - Fixed lag + alarm merging":
        merged_validation_df
}

final_validation_rows = []

for fs in SAMPLING_FREQUENCIES:

    for method, table in validation_methods.items():

        subset = table.loc[
            table["Frequency_Hz"] == fs
        ].copy()

        eligible = subset.loc[
            subset["Eligible"]
        ].copy()

        row = {
            "Frequency_Hz": fs,
            "Method": method,
            "Candidates": len(subset),
            "Eligible_Candidates": len(eligible),
            "Minimum_FA_per_Hour":
                subset["False_Alarms_per_Hour"].min(),
            "Status": "No eligible threshold"
        }

        if not eligible.empty:

            best = eligible.sort_values(
                by=[
                    "F1",
                    "False_Alarms_per_Hour",
                    "Recall",
                    "Percentile"
                ],
                ascending=[
                    False,
                    True,
                    False,
                    False
                ]
            ).iloc[0]

            row.update(best.to_dict())

            row["Status"] = "Selected"

        final_validation_rows.append(row)

final_sampling_validation = pd.DataFrame(
    final_validation_rows
)

print("=" * 70)
print("FINAL SAMPLING FREQUENCY VALIDATION COMPARISON")
print("=" * 70)

display(
    final_sampling_validation[[
        "Frequency_Hz",
        "Method",
        "Eligible_Candidates",
        "Percentile",
        "Threshold",
        "Detected",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s",
        "Status"
    ]].round(8)
)

print("\nF1 COMPARISON")

display(
    final_sampling_validation.pivot(
        index="Frequency_Hz",
        columns="Method",
        values="F1"
    ).round(6)
)

print("\nFALSE-ALARM RATE COMPARISON")

display(
    final_sampling_validation.pivot(
        index="Frequency_Hz",
        columns="Method",
        values="False_Alarms_per_Hour"
    ).round(6)
)

final_sampling_validation.to_csv(
    OUTPUT_DIR /
    "34_Final_Sampling_Validation_Comparison.csv",
    index=False
)

frozen_sampling_configs = (
    final_sampling_validation.loc[
        final_sampling_validation["Status"]
        == "Selected"
    ].copy()
)

frozen_sampling_configs.to_csv(
    OUTPUT_DIR /
    "35_Frozen_Sampling_Configurations.csv",
    index=False
)

print(
    "\nTotal candidate evaluations:",
    sum(len(t) for t in validation_methods.values())
)

print(
    "Frozen configurations:",
    len(frozen_sampling_configs)
)

print("\nSTEP 19E.10D COMPLETED.")

# =================================================================
# NOTEBOOK CELL 69
# =================================================================

# ============================================================
# STEP 19F.1: VERIFY FROZEN CONFIGURATIONS
# ============================================================

print("=" * 70)
print("FROZEN SAMPLING CONFIGURATION AUDIT")
print("=" * 70)

assert len(final_sampling_validation) == 15
assert len(frozen_sampling_configs) == 14

assert not frozen_sampling_configs.duplicated(
    subset=["Frequency_Hz", "Method"]
).any()

assert (
    frozen_sampling_configs["False_Alarms_per_Hour"]
    <= REFERENCE_FA_LIMIT
).all()

assert frozen_sampling_configs[
    "Threshold"
].notna().all()

assert len(common_reference_events["Test"]) == 71

display(
    frozen_sampling_configs[[
        "Frequency_Hz",
        "Method",
        "Percentile",
        "Threshold",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour"
    ]].round(8)
)

print("\nFrozen configurations:",
      len(frozen_sampling_configs))

print("Test events:",
      len(common_reference_events["Test"]))

print("\nPASS: All configurations selected using validation.")

print("STEP 19F.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 70
# =================================================================

# ============================================================
# STEP 19F.2: HELD-OUT SAMPLING FREQUENCY EVALUATION
# ============================================================

import time

sampling_test_rows = []
sampling_test_details = {}

for _, config in frozen_sampling_configs.iterrows():

    fs = int(config["Frequency_Hz"])
    method = config["Method"]
    threshold = float(config["Threshold"])

    print("\n" + "=" * 65)
    print(f"TEST: {fs} Hz | {method}")
    print("=" * 65)

    if method.startswith("A"):

        test_f = frequency_score_results[fs][
            "splits"
        ]["Test"]

    else:

        test_f = fixed_lag_results[fs][
            "splits"
        ]["Test"]

    start_time = time.perf_counter()

    if method.startswith("C"):

        metrics = evaluate_merged_frequency_alarms(
            timestamps=test_f["time"],
            scores=test_f["scores"],
            event_times=common_reference_events["Test"],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW,
            merge_gap_seconds=MERGE_GAP_SECONDS
        )

    else:

        metrics = evaluate_frequency_alarms(
            timestamps=test_f["time"],
            scores=test_f["scores"],
            event_times=common_reference_events["Test"],
            threshold=threshold,
            frequency=fs,
            detection_window=REFERENCE_WINDOW
        )

    elapsed = time.perf_counter() - start_time

    row = {
        "Frequency_Hz": fs,
        "Method": method,
        "Percentile": config["Percentile"],
        "Threshold": threshold,
        "Test_Samples": len(test_f["time"]),
        "Validation_Recall": config["Recall"],
        "Validation_Precision": config["Precision"],
        "Validation_F1": config["F1"],
        "Validation_FA_per_Hour":
            config["False_Alarms_per_Hour"],
        "Evaluation_Time_s": elapsed
    }

    row.update({
        k: v for k, v in metrics.items()
        if k not in ["matches", "alarm_starts"]
    })

    row["Test_FA_Within_Budget"] = (
        metrics["False_Alarms_per_Hour"]
        <= REFERENCE_FA_LIMIT
    )

    sampling_test_rows.append(row)

    sampling_test_details[(fs, method)] = metrics

    print(f"Threshold: {threshold:.10f}")
    print(f"Detected: {metrics['Detected']}/71")
    print(f"Recall: {metrics['Recall']:.6f}")
    print(f"Precision: {metrics['Precision']:.6f}")
    print(f"F1: {metrics['F1']:.6f}")

    print(
        f"FA/h: "
        f"{metrics['False_Alarms_per_Hour']:.6f}"
    )

    print(
        f"Median delay: "
        f"{metrics['Median_Delay_s']:.4f} s"
    )

    print(f"Evaluation time: {elapsed:.4f} s")

sampling_test_df = pd.DataFrame(
    sampling_test_rows
)

assert len(sampling_test_df) == 14

sampling_test_df.to_csv(
    OUTPUT_DIR /
    "36_Sampling_Frequency_Heldout_Results.csv",
    index=False
)

print("\nSTEP 19F.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 71
# =================================================================

# ============================================================
# STEP 19F.3: ORIGINAL 1 Hz PERFORMANCE AUDIT
# ============================================================

expected_metrics = {
    "Detected": 37,
    "Missed": 34,
    "Alarm_Episodes": 39,
    "False_Alarm_Episodes": 2,
    "Recall": 37 / 71,
    "Precision": 37 / 39,
    "F1": 74 / 110
}

audit_rows = []

reference_test = sampling_test_df.loc[
    sampling_test_df["Frequency_Hz"] == 1
]

for _, row in reference_test.iterrows():

    for metric, expected in expected_metrics.items():

        observed = row[metric]

        passed = np.isclose(
            observed,
            expected,
            atol=1e-10,
            rtol=0
        )

        audit_rows.append({
            "Method": row["Method"],
            "Metric": metric,
            "Expected": expected,
            "Observed": observed,
            "Status": "PASS" if passed else "CHECK"
        })

sampling_reference_audit = pd.DataFrame(
    audit_rows
)

display(sampling_reference_audit.round(8))

sampling_reference_audit.to_csv(
    OUTPUT_DIR /
    "37_Sampling_Reference_Reproducibility.csv",
    index=False
)

if (
    sampling_reference_audit["Status"] == "PASS"
).all():

    print("\nPASS: Original 1 Hz classification metrics reproduced.")

else:

    print(
        "\nCHECK: Investigate differences arising from "
        "native event timestamps and matching boundaries."
    )

print("STEP 19F.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 72
# =================================================================

# ============================================================
# STEP 19F.4: CONSOLIDATED HELD-OUT COMPARISON
# ============================================================

print("=" * 70)
print("FINAL HELD-OUT SAMPLING FREQUENCY COMPARISON")
print("=" * 70)

display(
    sampling_test_df[[
        "Frequency_Hz",
        "Method",
        "Percentile",
        "Test_Samples",
        "Detected",
        "Missed",
        "Alarm_Episodes",
        "False_Alarm_Episodes",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s",
        "Test_FA_Within_Budget"
    ]].round(6)
)

comparison_metrics = [
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]

for metric in comparison_metrics:

    print("\n" + "=" * 65)
    print(metric.upper())
    print("=" * 65)

    comparison = sampling_test_df.pivot(
        index="Frequency_Hz",
        columns="Method",
        values=metric
    ).reindex(SAMPLING_FREQUENCIES)

    display(comparison.round(6))

    comparison.to_csv(
        OUTPUT_DIR /
        f"Sampling_Test_Comparison_{metric}.csv"
    )

print("\nVALIDATION VS TEST F1")

display(
    sampling_test_df[[
        "Frequency_Hz",
        "Method",
        "Validation_F1",
        "F1",
        "Validation_FA_per_Hour",
        "False_Alarms_per_Hour"
    ]].round(6)
)

print("\nSTEP 19F.4 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 73
# =================================================================

# ============================================================
# STEP 19F.3A.1: GROUND-TRUTH TIMESTAMP COMPARISON
# ============================================================

test_1hz = frequency_score_results[1]["splits"]["Test"]

original_event_times = test.loc[
    test["transition_event"] == 1,
    "time"
].to_numpy(dtype=float)

native_event_times = np.asarray(
    common_reference_events["Test"],
    dtype=float
)

assert len(original_event_times) == 71
assert len(native_event_times) == 71

assert np.allclose(
    test_1hz["time"],
    test["time"].to_numpy(dtype=float),
    atol=1e-10,
    rtol=0
)

timestamp_audit_df = pd.DataFrame({
    "Event_ID": np.arange(1, 72),
    "Original_Event_Time": original_event_times,
    "Native_Event_Time": native_event_times,
    "Timestamp_Shift_s":
        original_event_times - native_event_times
})

print("=" * 70)
print("TEST EVENT TIMESTAMP AUDIT")
print("=" * 70)

display(timestamp_audit_df.head(10))

display(
    timestamp_audit_df[
        "Timestamp_Shift_s"
    ].describe()
)

original_reference_metrics = evaluate_frequency_alarms(
    timestamps=test_1hz["time"],
    scores=test_1hz["scores"],
    event_times=original_event_times,
    threshold=REFERENCE_THRESHOLD,
    frequency=1,
    detection_window=REFERENCE_WINDOW
)

native_reference_metrics = evaluate_frequency_alarms(
    timestamps=test_1hz["time"],
    scores=test_1hz["scores"],
    event_times=native_event_times,
    threshold=REFERENCE_THRESHOLD,
    frequency=1,
    detection_window=REFERENCE_WINDOW
)

comparison_rows = []

for metric in [
    "Detected",
    "Missed",
    "Alarm_Episodes",
    "False_Alarm_Episodes",
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]:

    comparison_rows.append({
        "Metric": metric,
        "Original_1Hz_Ground_Truth":
            original_reference_metrics[metric],
        "Native_Ground_Truth":
            native_reference_metrics[metric]
    })

ground_truth_comparison = pd.DataFrame(
    comparison_rows
)

display(ground_truth_comparison.round(8))

assert np.array_equal(
    original_reference_metrics["alarm_starts"],
    native_reference_metrics["alarm_starts"]
)

print("\nPASS: Alarm start timestamps are identical.")

print("STEP 19F.3A.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 74
# =================================================================

# ============================================================
# STEP 19F.3A.2: IDENTIFY DETECTION-WINDOW BOUNDARY EVENT
# ============================================================

alarm_starts = np.asarray(
    original_reference_metrics["alarm_starts"],
    dtype=float
)

boundary_rows = []

for i, (original_time, native_time) in enumerate(
    zip(original_event_times, native_event_times)
):

    original_delays = alarm_starts - original_time
    native_delays = alarm_starts - native_time

    original_valid = (
        (original_delays >= 0)
        & (original_delays <= REFERENCE_WINDOW)
    )

    native_valid = (
        (native_delays >= 0)
        & (native_delays <= REFERENCE_WINDOW)
    )

    changed = np.flatnonzero(
        original_valid != native_valid
    )

    for j in changed:

        boundary_rows.append({
            "Event_ID": i + 1,
            "Original_Event_Time": original_time,
            "Native_Event_Time": native_time,
            "Alarm_Start_Time": alarm_starts[j],
            "Timestamp_Shift_s":
                original_time - native_time,
            "Original_Delay_s": original_delays[j],
            "Native_Delay_s": native_delays[j],
            "Within_Original_Window":
                bool(original_valid[j]),
            "Within_Native_Window":
                bool(native_valid[j])
        })

boundary_event_df = pd.DataFrame(boundary_rows)

print("=" * 70)
print("EVENTS AFFECTED BY TIMESTAMP QUANTIZATION")
print("=" * 70)

display(boundary_event_df.round(6))

print("\nOriginal matching records:")
display(original_reference_metrics["matches"])

print("\nNative matching records:")
display(native_reference_metrics["matches"])

print("\nSTEP 19F.3A.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 75
# =================================================================

# ============================================================
# STEP 19F.3A.3: SAVE TIMESTAMP REPRODUCIBILITY AUDIT
# ============================================================

timestamp_audit_df.to_csv(
    OUTPUT_DIR /
    "38_Test_Event_Timestamp_Audit.csv",
    index=False
)

ground_truth_comparison.to_csv(
    OUTPUT_DIR /
    "39_Ground_Truth_Definition_Comparison.csv",
    index=False
)

boundary_event_df.to_csv(
    OUTPUT_DIR /
    "40_Detection_Window_Boundary_Events.csv",
    index=False
)

expected_original = {
    "Detected": 37,
    "Missed": 34,
    "Alarm_Episodes": 39,
    "False_Alarm_Episodes": 2,
    "Recall": 37 / 71,
    "Precision": 37 / 39,
    "F1": 74 / 110
}

checks = []

for metric, expected in expected_original.items():

    observed = original_reference_metrics[metric]

    checks.append({
        "Metric": metric,
        "Expected": expected,
        "Observed": observed,
        "Status": "PASS" if np.isclose(
            observed,
            expected,
            atol=1e-10,
            rtol=0
        ) else "CHECK"
    })

final_reproduction_df = pd.DataFrame(checks)

display(final_reproduction_df.round(8))

final_reproduction_df.to_csv(
    OUTPUT_DIR /
    "41_Original_1Hz_Final_Reproducibility.csv",
    index=False
)

if (final_reproduction_df["Status"] == "PASS").all():

    print(
        "\nPASS: Original manuscript performance "
        "fully reproduced using original ground truth."
    )

else:

    print("\nFurther investigation required.")

print("\nSTEP 19F.3A.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 76
# =================================================================

# ============================================================
# STEP 19F.4A: CONSOLIDATED HELD-OUT PERFORMANCE
# ============================================================

from pathlib import Path
import numpy as np
import pandas as pd

# Previously verified held-out results
# Common native event ground truth

heldout_records = [
    # Frequency, Method, TP, FP, FA/h, Median delay

    (1, "A", 36, 3, 1.283271, 18.950),
    (1, "B", 36, 3, 1.283271, 18.950),
    (1, "C", 36, 3, 1.283271, 18.950),

    (2, "A", 10, 6, 2.566391, 18.690),
    (2, "B", 30, 3, 1.283195, 19.190),
    (2, "C", 30, 2, 0.855464, 19.190),

    (5, "A", 5, 3, 1.283180, 19.740),
    (5, "B", 22, 1, 0.427727, 20.645),
    (5, "C", 36, 3, 1.283180, 18.845),

    (10, "A", 0, 0, 0.000000, np.nan),
    (10, "B", 23, 0, 0.000000, 20.740),
    (10, "C", 42, 5, 2.138633, 18.105),

    (100, "A", np.nan, np.nan, np.nan, np.nan),
    (100, "B", 22, 4, 1.710907, 20.685),
    (100, "C", 48, 3, 1.283180, 18.065)
]

method_names = {
    "A": "Consecutive sample",
    "B": "Fixed 1 s lag",
    "C": "Fixed lag + alarm merging"
}

test_sample_counts = {
    1: 8417,
    2: 16834,
    5: 42084,
    10: 84167,
    100: 841661
}

TOTAL_TEST_EVENTS = 71

consolidated_rows = []

for fs, method, tp, fp, fa_rate, delay in heldout_records:

    eligible = not np.isnan(tp)

    if eligible:

        fn = TOTAL_TEST_EVENTS - tp
        alarms = tp + fp

        recall = tp / TOTAL_TEST_EVENTS

        precision = (
            tp / alarms if alarms > 0 else 0.0
        )

        f1 = (
            2 * tp / (2 * tp + fp + fn)
            if (2 * tp + fp + fn) > 0
            else 0.0
        )

    else:

        fn = np.nan
        alarms = np.nan
        recall = np.nan
        precision = np.nan
        f1 = np.nan

    consolidated_rows.append({
        "Frequency_Hz": fs,
        "Method_ID": method,
        "Method": method_names[method],
        "Test_Samples": test_sample_counts[fs],
        "Test_Events": TOTAL_TEST_EVENTS,
        "Validation_Eligible": eligible,
        "Detected": tp,
        "Missed": fn,
        "Alarm_Episodes": alarms,
        "False_Alarm_Episodes": fp,
        "Recall": recall,
        "Precision": precision,
        "F1": f1,
        "False_Alarms_per_Hour": fa_rate,
        "Median_Delay_s": delay,
        "Ground_Truth": "Native transition timestamps"
    })

sampling_test_summary = pd.DataFrame(
    consolidated_rows
)

assert len(sampling_test_summary) == 15

assert sampling_test_summary[
    "Validation_Eligible"
].sum() == 14

print("=" * 70)
print("CONSOLIDATED SAMPLING FREQUENCY RESULTS")
print("=" * 70)

display(sampling_test_summary.round(6))

sampling_test_summary.to_csv(
    OUTPUT_DIR /
    "42_Consolidated_Sampling_Frequency_Test_Results.csv",
    index=False
)

print("\nSTEP 19F.4A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 77
# =================================================================

# ============================================================
# STEP 19F.4B: METHOD-WISE PERFORMANCE COMPARISON
# ============================================================

comparison_metrics = [
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]

sampling_comparison_tables = {}

for metric in comparison_metrics:

    comparison = sampling_test_summary.pivot(
        index="Frequency_Hz",
        columns="Method_ID",
        values=metric
    )

    comparison = comparison.reindex(
        columns=["A", "B", "C"]
    )

    sampling_comparison_tables[metric] = comparison

    print("\n" + "=" * 60)
    print(metric.upper())
    print("=" * 60)

    display(comparison.round(6))

    comparison.to_csv(
        OUTPUT_DIR /
        f"43_Sampling_Comparison_{metric}.csv"
    )

print("\nSTEP 19F.4B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 78
# =================================================================

# ============================================================
# STEP 19F.4C: PERFORMANCE IMPROVEMENT ANALYSIS
# ============================================================

reference = sampling_test_summary.loc[
    (sampling_test_summary["Frequency_Hz"] == 1)
    & (sampling_test_summary["Method_ID"] == "C")
].iloc[0]

improvement_rows = []

for fs in [1, 2, 5, 10, 100]:

    current = sampling_test_summary.loc[
        (sampling_test_summary["Frequency_Hz"] == fs)
        & (sampling_test_summary["Method_ID"] == "C")
    ].iloc[0]

    improvement_rows.append({
        "Frequency_Hz": fs,

        "Sample_Count_Ratio":
            current["Test_Samples"]
            / reference["Test_Samples"],

        "Additional_Detected_Events":
            current["Detected"]
            - reference["Detected"],

        "Recall_Change_Percentage_Points":
            100 * (
                current["Recall"]
                - reference["Recall"]
            ),

        "Absolute_F1_Change":
            current["F1"]
            - reference["F1"],

        "Relative_F1_Change_pct":
            100 * (
                current["F1"]
                - reference["F1"]
            ) / reference["F1"],

        "False_Alarm_Count_Change":
            current["False_Alarm_Episodes"]
            - reference["False_Alarm_Episodes"],

        "Median_Delay_Change_s":
            current["Median_Delay_s"]
            - reference["Median_Delay_s"]
    })

sampling_improvement_df = pd.DataFrame(
    improvement_rows
)

print("=" * 70)
print("PERFORMANCE CHANGE RELATIVE TO 1 Hz")
print("METHOD C: FIXED LAG + ALARM MERGING")
print("=" * 70)

display(sampling_improvement_df.round(6))

sampling_improvement_df.to_csv(
    OUTPUT_DIR /
    "44_Sampling_Frequency_Performance_Improvement.csv",
    index=False
)

print("\nSTEP 19F.4C COMPLETED.")

# =================================================================
# NOTEBOOK CELL 79
# =================================================================

# ============================================================
# STEP 19G.1: COMPUTATIONAL ENVIRONMENT
# ============================================================

import platform
import sys
import os
import psutil
import numpy as np
import pandas as pd
import scipy
import sklearn
from pathlib import Path

cpu_model = platform.processor()

if Path("/proc/cpuinfo").exists():

    with open("/proc/cpuinfo", "r") as f:

        for line in f:

            if line.startswith("model name"):

                cpu_model = line.split(":", 1)[1].strip()
                break

environment_details = {
    "Operating_System": platform.platform(),
    "CPU_Model": cpu_model,
    "Physical_CPU_Cores": psutil.cpu_count(logical=False),
    "Logical_CPU_Cores": psutil.cpu_count(logical=True),
    "Total_RAM_GB": psutil.virtual_memory().total / 1e9,
    "Python_Version": platform.python_version(),
    "NumPy_Version": np.__version__,
    "Pandas_Version": pd.__version__,
    "SciPy_Version": scipy.__version__,
    "Scikit_Learn_Version": sklearn.__version__
}

environment_df = pd.DataFrame(
    environment_details.items(),
    columns=["Parameter", "Value"]
)

print("=" * 70)
print("COMPUTATIONAL ENVIRONMENT")
print("=" * 70)

display(environment_df)

environment_df.to_csv(
    OUTPUT_DIR /
    "45_Computational_Environment.csv",
    index=False
)

print("\nSTEP 19G.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 80
# =================================================================

# ============================================================
# STEP 19G.2: PRELIMINARY COMPUTATIONAL COST ANALYSIS
# ============================================================

# Previously measured scoring times from Step 19E.9A
# Fixed 1-second nominal differencing lag

scoring_time_records = [
    # Frequency, Development, Validation, Test

    (1,   0.095808, 0.025771, 0.034592),
    (2,   0.076295, 0.035796, 0.036419),
    (5,   0.094442, 0.033298, 0.039098),
    (10,  0.192234, 0.061393, 0.076503),
    (100, 2.238683, 0.641731, 0.566217)
]

computational_rows = []

for fs, dev_time, val_time, test_time in scoring_time_records:

    test_data = fixed_lag_results[fs]["splits"]["Test"]

    timestamps = np.asarray(
        test_data["time"],
        dtype=float
    )

    n_samples = len(timestamps)

    duration = timestamps[-1] - timestamps[0]

    input_memory_mb = (
        n_samples * 12 * 8 / 1e6
    )

    computational_rows.append({

        "Frequency_Hz": fs,

        "Test_Samples": n_samples,

        "Test_Duration_s": duration,

        "Development_Scoring_Time_s": dev_time,

        "Validation_Scoring_Time_s": val_time,

        "Test_Scoring_Time_s": test_time,

        "Total_Scoring_Time_s":
            dev_time + val_time + test_time,

        "Test_Throughput_Samples_per_s":
            n_samples / test_time,

        "Scoring_Time_per_Sample_us":
            test_time / n_samples * 1e6,

        "Recording_to_Scoring_Time_Ratio":
            duration / test_time,

        "Sensor_Input_Memory_MB":
            input_memory_mb
    })

computational_cost_df = pd.DataFrame(
    computational_rows
)

reference_time = computational_cost_df.loc[
    computational_cost_df["Frequency_Hz"] == 1,
    "Test_Scoring_Time_s"
].iloc[0]

computational_cost_df[
    "Relative_Test_Scoring_Time"
] = (
    computational_cost_df["Test_Scoring_Time_s"]
    / reference_time
)

print("=" * 70)
print("PRELIMINARY COMPUTATIONAL COST ANALYSIS")
print("=" * 70)

display(computational_cost_df.round(6))

computational_cost_df.to_csv(
    OUTPUT_DIR /
    "46_Preliminary_Computational_Cost.csv",
    index=False
)

print("\nSTEP 19G.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 81
# =================================================================

# ============================================================
# STEP 19G.3: PERFORMANCE-COST COMPARISON
# ============================================================

method_c_performance = sampling_test_summary.loc[
    sampling_test_summary["Method_ID"] == "C",
    [
        "Frequency_Hz",
        "Detected",
        "Recall",
        "Precision",
        "F1",
        "False_Alarms_per_Hour",
        "Median_Delay_s"
    ]
].copy()

performance_cost_df = method_c_performance.merge(

    computational_cost_df[
        [
            "Frequency_Hz",
            "Test_Samples",
            "Test_Scoring_Time_s",
            "Relative_Test_Scoring_Time",
            "Sensor_Input_Memory_MB",
            "Recording_to_Scoring_Time_Ratio"
        ]
    ],

    on="Frequency_Hz",
    how="inner"
)

reference_samples = performance_cost_df.loc[
    performance_cost_df["Frequency_Hz"] == 1,
    "Test_Samples"
].iloc[0]

performance_cost_df["Relative_Sample_Count"] = (
    performance_cost_df["Test_Samples"]
    / reference_samples
)

print("=" * 70)
print("PERFORMANCE-COMPUTATIONAL COST TRADE-OFF")
print("=" * 70)

display(performance_cost_df.round(6))

performance_cost_df.to_csv(
    OUTPUT_DIR /
    "47_Preliminary_Performance_Cost_Tradeoff.csv",
    index=False
)

print("\nSTEP 19G.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 82
# =================================================================

# ============================================================
# STEP 19G.4A: IDENTIFY EXISTING SCORING FUNCTIONS
# ============================================================

import inspect

print("=" * 70)
print("AVAILABLE SCORING FUNCTIONS")
print("=" * 70)

available_functions = []

for name, obj in list(globals().items()):

    if inspect.isfunction(obj):

        if any(
            keyword in name.lower()
            for keyword in [
                "score",
                "lag",
                "ewma",
                "frequency",
                "sampling"
            ]
        ):

            try:

                signature = str(inspect.signature(obj))

            except Exception:

                signature = "Unavailable"

            available_functions.append({
                "Function": name,
                "Signature": signature
            })

function_audit_df = pd.DataFrame(
    available_functions
)

display(function_audit_df)

print("\nSTEP 19G.4A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 83
# =================================================================

# ============================================================
# STEP 19G.4B: BENCHMARK DATA STRUCTURE AUDIT
# ============================================================

print("=" * 70)
print("FIXED-LAG DATA STRUCTURE")
print("=" * 70)

for fs in [1, 2, 5, 10, 100]:

    print(f"\nFrequency: {fs} Hz")

    result = fixed_lag_results[fs]

    print("Main keys:", list(result.keys()))

    test_data = result["splits"]["Test"]

    print("Test keys:", list(test_data.keys()))

    for key, value in test_data.items():

        print(
            key,
            "| Type:", type(value).__name__,
            "| Shape:", getattr(value, "shape", None)
        )

print("\n" + "=" * 70)
print("AVAILABLE SENSOR DATA ARRAYS")
print("=" * 70)

for name, obj in list(globals().items()):

    if isinstance(obj, (pd.DataFrame, np.ndarray)):

        shape = obj.shape

        if len(shape) == 2 and shape[0] >= 8000:

            print(
                name,
                "| Shape:", shape
            )

print("\nSTEP 19G.4B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 84
# =================================================================

# ============================================================
# STEP 19G.4C: PREPARE AND VERIFY BENCHMARK FUNCTION
# ============================================================

import numpy as np
import pandas as pd
import time
import gc

from sklearn.preprocessing import StandardScaler

BENCHMARK_FREQUENCIES = [1, 2, 5, 10, 100]

BENCHMARK_SENSORS = [
    "s6", "s5", "s14", "s16",
    "s8", "s7", "s13", "s12",
    "s3", "s15", "s4", "s11"
]

DEV_BOUNDARY = 25253.56
VAL_BOUNDARY = 33670.96

benchmark_inputs = {}

def benchmark_fixed_lag_scoring(
    X,
    fitted_scaler,
    lag,
    alpha
):

    Z = fitted_scaler.transform(X)

    delta = np.zeros_like(Z)

    delta[lag:] = np.abs(
        Z[lag:] - Z[:-lag]
    )

    fused = np.median(delta, axis=1)

    scores = fast_ewma(fused, alpha)

    return np.asarray(scores)


verification_rows = []

for fs in BENCHMARK_FREQUENCIES:

    print(f"\nPreparing {fs} Hz")

    stride = 100 // fs

    sampled_f = raw_co_sensors.iloc[::stride]

    timestamps = sampled_f["time"].to_numpy()

    dev_mask = timestamps < DEV_BOUNDARY

    test_mask = timestamps >= VAL_BOUNDARY

    X_dev = sampled_f.loc[
        dev_mask,
        BENCHMARK_SENSORS
    ].to_numpy(dtype=np.float64)

    X_test = sampled_f.loc[
        test_mask,
        BENCHMARK_SENSORS
    ].to_numpy(dtype=np.float64)

    test_times = timestamps[test_mask]

    fitted_scaler = StandardScaler()

    fitted_scaler.fit(X_dev)

    alpha = fixed_lag_results[fs]["alpha"]

    lag = int(
        fixed_lag_results[fs]["lag_samples"]
    )

    reference_scores = np.asarray(
        fixed_lag_results[fs]["splits"]["Test"]["scores"]
    )

    reference_times = np.asarray(
        fixed_lag_results[fs]["splits"]["Test"]["time"]
    )

    assert np.array_equal(
        test_times,
        reference_times
    ), f"Timestamp mismatch at {fs} Hz"

    reconstructed_scores = benchmark_fixed_lag_scoring(
        X_test,
        fitted_scaler,
        lag,
        alpha
    )

    max_difference = np.max(
        np.abs(
            reconstructed_scores - reference_scores
        )
    )

    equivalent = np.allclose(
        reconstructed_scores,
        reference_scores,
        atol=1e-10,
        rtol=0
    )

    verification_rows.append({

        "Frequency_Hz": fs,

        "Test_Samples": len(X_test),

        "Lag_Samples": lag,

        "EWMA_Alpha": alpha,

        "Maximum_Score_Difference": max_difference,

        "Equivalent": equivalent

    })

    benchmark_inputs[fs] = {

        "X_test": X_test,

        "scaler": fitted_scaler,

        "lag": lag,

        "alpha": alpha,

        "duration": test_times[-1] - test_times[0]

    }

    del X_dev, reconstructed_scores

    gc.collect()

benchmark_verification_df = pd.DataFrame(
    verification_rows
)

print("=" * 70)
print("BENCHMARK SCORING EQUIVALENCE")
print("=" * 70)

display(benchmark_verification_df)

benchmark_verification_df.to_csv(
    OUTPUT_DIR /
    "48_Benchmark_Scoring_Verification.csv",
    index=False
)

assert benchmark_verification_df[
    "Equivalent"
].all(), "Benchmark implementation mismatch"

print("\nPASS: All five scoring configurations reproduced.")

print("STEP 19G.4C COMPLETED.")

# =================================================================
# NOTEBOOK CELL 85
# =================================================================

# ============================================================
# STEP 19G.4D: REPEATED COMPUTATIONAL BENCHMARK
# ============================================================

WARMUP_RUNS = 3

TIMED_REPETITIONS = 20

benchmark_records = []

assert benchmark_verification_df[
    "Equivalent"
].all()

for fs in BENCHMARK_FREQUENCIES:

    print("\n" + "=" * 65)
    print(f"BENCHMARKING AT {fs} Hz")
    print("=" * 65)

    config = benchmark_inputs[fs]

    X = config["X_test"]

    fitted_scaler = config["scaler"]

    lag = config["lag"]

    alpha = config["alpha"]

    # Warm-up runs

    for _ in range(WARMUP_RUNS):

        scores = benchmark_fixed_lag_scoring(
            X,
            fitted_scaler,
            lag,
            alpha
        )

        del scores

    gc.collect()

    # Timed repetitions

    execution_times = []

    for repetition in range(
        1, TIMED_REPETITIONS + 1
    ):

        start = time.perf_counter()

        scores = benchmark_fixed_lag_scoring(
            X,
            fitted_scaler,
            lag,
            alpha
        )

        elapsed = time.perf_counter() - start

        execution_times.append(elapsed)

        benchmark_records.append({

            "Frequency_Hz": fs,

            "Repetition": repetition,

            "Test_Samples": len(X),

            "Execution_Time_s": elapsed,

            "Throughput_Samples_per_s":
                len(X) / elapsed

        })

        del scores

    execution_times = np.asarray(
        execution_times
    )

    print("Repetitions:", len(execution_times))

    print(
        "Median time (s):",
        round(np.median(execution_times), 6)
    )

    print(
        "Mean time (s):",
        round(np.mean(execution_times), 6)
    )

    print(
        "Standard deviation (s):",
        round(np.std(execution_times, ddof=1), 6)
    )

    print(
        "Minimum time (s):",
        round(np.min(execution_times), 6)
    )

    print(
        "Maximum time (s):",
        round(np.max(execution_times), 6)
    )

benchmark_repetitions_df = pd.DataFrame(
    benchmark_records
)

assert len(benchmark_repetitions_df) == 100

benchmark_repetitions_df.to_csv(
    OUTPUT_DIR /
    "49_Repeated_Computational_Benchmark.csv",
    index=False
)

print("\nTotal timed measurements:",
      len(benchmark_repetitions_df))

print("STEP 19G.4D COMPLETED.")

# =================================================================
# NOTEBOOK CELL 86
# =================================================================

# ============================================================
# STEP 19G.5: FINAL COMPUTATIONAL EFFICIENCY TABLE
# ============================================================

final_benchmark_rows = []

for fs in BENCHMARK_FREQUENCIES:

    subset = benchmark_repetitions_df.loc[
        benchmark_repetitions_df["Frequency_Hz"] == fs
    ]

    times = subset[
        "Execution_Time_s"
    ].to_numpy()

    n_samples = int(
        subset["Test_Samples"].iloc[0]
    )

    median_time = np.median(times)

    q1 = np.percentile(times, 25)

    q3 = np.percentile(times, 75)

    duration = benchmark_inputs[fs]["duration"]

    final_benchmark_rows.append({

        "Frequency_Hz": fs,

        "Test_Samples": n_samples,

        "Repetitions": len(times),

        "Median_Time_s": median_time,

        "Mean_Time_s": np.mean(times),

        "SD_Time_s": np.std(times, ddof=1),

        "Q1_Time_s": q1,

        "Q3_Time_s": q3,

        "IQR_Time_s": q3 - q1,

        "Minimum_Time_s": np.min(times),

        "Maximum_Time_s": np.max(times),

        "Median_Throughput_Samples_per_s":
            n_samples / median_time,

        "Time_per_Sample_us":
            median_time / n_samples * 1e6,

        "Recording_to_Scoring_Time_Ratio":
            duration / median_time,

        "Sensor_Input_Memory_MB":
            n_samples * 12 * 8 / 1e6

    })

final_benchmark_df = pd.DataFrame(
    final_benchmark_rows
)

reference_median = final_benchmark_df.loc[
    final_benchmark_df["Frequency_Hz"] == 1,
    "Median_Time_s"
].iloc[0]

final_benchmark_df["Relative_Scoring_Time"] = (
    final_benchmark_df["Median_Time_s"]
    / reference_median
)

print("=" * 70)
print("FINAL COMPUTATIONAL EFFICIENCY RESULTS")
print("=" * 70)

display(final_benchmark_df.round(6))

final_benchmark_df.to_csv(
    OUTPUT_DIR /
    "50_Final_Computational_Efficiency.csv",
    index=False
)

print("STEP 19G.5 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 87
# =================================================================

# ============================================================
# STEP 19H.1: FINAL PERFORMANCE-COST TRADE-OFF TABLE
# ============================================================

final_performance_cost_df = (
    sampling_test_summary.loc[
        sampling_test_summary["Method_ID"] == "C",
        [
            "Frequency_Hz",
            "Test_Samples",
            "Detected",
            "Recall",
            "Precision",
            "F1",
            "False_Alarm_Episodes",
            "False_Alarms_per_Hour",
            "Median_Delay_s"
        ]
    ].copy()
)

final_performance_cost_df = (
    final_performance_cost_df.merge(
        final_benchmark_df[
            [
                "Frequency_Hz",
                "Repetitions",
                "Median_Time_s",
                "Q1_Time_s",
                "Q3_Time_s",
                "IQR_Time_s",
                "Relative_Scoring_Time",
                "Median_Throughput_Samples_per_s",
                "Sensor_Input_Memory_MB"
            ]
        ],
        on="Frequency_Hz",
        how="inner",
        validate="one_to_one"
    )
)

final_performance_cost_df = (
    final_performance_cost_df
    .sort_values("Frequency_Hz")
    .reset_index(drop=True)
)

assert len(final_performance_cost_df) == 5

reference_samples = (
    final_performance_cost_df.loc[
        final_performance_cost_df["Frequency_Hz"] == 1,
        "Test_Samples"
    ].iloc[0]
)

final_performance_cost_df["Relative_Sample_Count"] = (
    final_performance_cost_df["Test_Samples"]
    / reference_samples
)

print("=" * 70)
print("FINAL PERFORMANCE-COMPUTATIONAL EFFICIENCY TABLE")
print("=" * 70)

display(final_performance_cost_df.round(6))

final_performance_cost_df.to_csv(
    OUTPUT_DIR /
    "51_Final_Performance_Computational_Tradeoff.csv",
    index=False
)

print("STEP 19H.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 88
# =================================================================

# ============================================================
# STEP 19H.2: FIGURE S6 - SAMPLING FREQUENCY SENSITIVITY
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "font.size": 11,
    "axes.labelsize": 11,
    "axes.titlesize": 12,
    "legend.fontsize": 9,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "axes.linewidth": 0.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42
})

method_styles = {
    "A": {
        "label": "Consecutive sample",
        "color": "#4477AA",
        "marker": "o",
        "linestyle": "--"
    },
    "B": {
        "label": "Fixed 1 s lag",
        "color": "#CC6677",
        "marker": "s",
        "linestyle": "-."
    },
    "C": {
        "label": "Fixed lag + alarm merging",
        "color": "#228833",
        "marker": "^",
        "linestyle": "-"
    }
}

metrics_to_plot = [
    ("Recall", "(a) Event recall"),
    ("Precision", "(b) Alarm precision"),
    ("F1", "(c) Event F1-score"),
    ("False_Alarms_per_Hour",
     "(d) False alarm episodes per hour")
]

fig, axes = plt.subplots(
    2, 2,
    figsize=(10, 7.5)
)

for ax, (metric, panel_title) in zip(
    axes.flat,
    metrics_to_plot
):

    for method_id, style in method_styles.items():

        subset = sampling_test_summary.loc[
            sampling_test_summary["Method_ID"]
            == method_id
        ].sort_values("Frequency_Hz")

        ax.plot(
            subset["Frequency_Hz"],
            subset[metric],
            linewidth=1.6,
            markersize=6,
            **style
        )

    ax.set_xscale("log")

    ax.set_xticks([1, 2, 5, 10, 100])

    ax.set_xticklabels(["1", "2", "5", "10", "100"])

    ax.set_xlabel("Sampling frequency (Hz)")

    ax.set_title(panel_title, loc="left")

    ax.grid(
        True,
        linestyle=":",
        alpha=0.35
    )

    if metric != "False_Alarms_per_Hour":

        ax.set_ylim(-0.03, 1.05)

    else:

        ax.axhline(
            3,
            color="black",
            linestyle=":",
            linewidth=1.2
        )

        ax.set_ylim(-0.1, 3.4)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

handles, labels = (
    axes[0, 0].get_legend_handles_labels()
)

fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=3,
    frameon=False,
    bbox_to_anchor=(0.5, 0.99)
)

fig.tight_layout(
    rect=[0, 0, 1, 0.93]
)

fig.savefig(
    OUTPUT_DIR / "Fig_S6_Sampling_Frequency_Sensitivity.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT_DIR / "Fig_S6_Sampling_Frequency_Sensitivity.pdf",
    bbox_inches="tight"
)

plt.show()

print("STEP 19H.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 89
# =================================================================

# ============================================================
# STEP 19H.3: FIGURE S7 - COMPUTATIONAL TRADE-OFF
# ============================================================

plot_df = final_performance_cost_df.copy()

frequencies = plot_df["Frequency_Hz"].to_numpy()

median_times = plot_df["Median_Time_s"].to_numpy()

lower_error = (
    median_times
    - plot_df["Q1_Time_s"].to_numpy()
)

upper_error = (
    plot_df["Q3_Time_s"].to_numpy()
    - median_times
)

fig, axes = plt.subplots(
    2, 2,
    figsize=(10, 7.5)
)

# ------------------------------------------------------------
# (a) Median scoring time with interquartile range
# ------------------------------------------------------------

ax = axes[0, 0]

ax.errorbar(
    frequencies,
    median_times,
    yerr=[lower_error, upper_error],
    fmt="o-",
    color="#4477AA",
    linewidth=1.6,
    markersize=6,
    capsize=4
)

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Sampling frequency (Hz)")
ax.set_ylabel("Median scoring time (s)")
ax.set_title("(a) Batch scoring time", loc="left")

# ------------------------------------------------------------
# (b) Sensor input storage
# ------------------------------------------------------------

ax = axes[0, 1]

ax.plot(
    frequencies,
    plot_df["Sensor_Input_Memory_MB"],
    "s-",
    color="#CC6677",
    linewidth=1.6,
    markersize=6
)

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Sampling frequency (Hz)")
ax.set_ylabel("Sensor input storage (MB)")
ax.set_title("(b) Input storage requirement", loc="left")

# ------------------------------------------------------------
# (c) Detection performance versus scoring time
# ------------------------------------------------------------

ax = axes[1, 0]

ax.scatter(
    median_times,
    plot_df["F1"],
    color="#228833",
    s=55,
    zorder=3
)

for _, row in plot_df.iterrows():

    offset = (
        (5, -13)
        if row["Frequency_Hz"] == 5
        else (5, 6)
    )

    ax.annotate(
        f"{int(row['Frequency_Hz'])} Hz",
        (
            row["Median_Time_s"],
            row["F1"]
        ),
        xytext=offset,
        textcoords="offset points",
        fontsize=9
    )

ax.set_xscale("log")
ax.set_xlim(
    median_times.min() * 0.7,
    median_times.max() * 2
)

ax.set_ylim(0.5, 0.85)
ax.set_xlabel("Median scoring time (s)")
ax.set_ylabel("Event F1-score")
ax.set_title("(c) Performance-time trade-off", loc="left")

# ------------------------------------------------------------
# (d) Detected events versus sample count
# ------------------------------------------------------------

ax = axes[1, 1]

ax.plot(
    plot_df["Relative_Sample_Count"],
    plot_df["Detected"],
    "^-",
    color="#AA4499",
    linewidth=1.6,
    markersize=7
)

ax.axhline(
    71,
    color="black",
    linestyle=":",
    linewidth=1.2,
    label="Total reference events"
)

ax.set_xscale("log")
ax.set_ylim(0, 76)
ax.set_xlabel("Relative sample count")
ax.set_ylabel("Detected transitions")
ax.set_title("(d) Detection-sample trade-off", loc="left")
ax.legend(frameon=False, loc="lower right")

# ------------------------------------------------------------
# Common formatting
# ------------------------------------------------------------

for ax in axes.flat:

    ax.grid(
        True,
        linestyle=":",
        alpha=0.35
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

for ax in axes[0, :]:

    ax.set_xticks([1, 2, 5, 10, 100])

    ax.set_xticklabels(["1", "2", "5", "10", "100"])

axes[1, 1].set_xticks([1, 2, 5, 10, 100])

axes[1, 1].set_xticklabels(
    ["1", "2", "5", "10", "100"]
)

fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "Fig_S7_Computational_Tradeoff.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    OUTPUT_DIR / "Fig_S7_Computational_Tradeoff.pdf",
    bbox_inches="tight"
)

plt.show()

print("STEP 19H.3 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 90
# =================================================================

# ============================================================
# STEP 19H.4A: TABLE S6 - HELD-OUT PERFORMANCE
# ============================================================

table_s6 = sampling_test_summary[[
    "Frequency_Hz",
    "Method_ID",
    "Validation_Eligible",
    "Detected",
    "Missed",
    "Alarm_Episodes",
    "False_Alarm_Episodes",
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]].copy()

table_s6 = table_s6.sort_values([
    "Frequency_Hz",
    "Method_ID"
]).reset_index(drop=True)

table_s6 = table_s6.round(4)

assert len(table_s6) == 15
assert table_s6["Validation_Eligible"].sum() == 14

table_s6.to_csv(
    OUTPUT_DIR /
    "Table_S6_Heldout_Sampling_Frequency_Performance.csv",
    index=False,
    na_rep="NA"
)

print("=" * 70)
print("TABLE S6: HELD-OUT SAMPLING FREQUENCY PERFORMANCE")
print("=" * 70)

display(table_s6)

print("STEP 19H.4A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 91
# =================================================================

# ============================================================
# STEP 19H.4B: TABLE S7 - COMPUTATIONAL EFFICIENCY
# ============================================================

table_s7 = final_performance_cost_df[[
    "Frequency_Hz",
    "Test_Samples",
    "Detected",
    "F1",
    "Repetitions",
    "Median_Time_s",
    "Q1_Time_s",
    "Q3_Time_s",
    "IQR_Time_s",
    "Relative_Scoring_Time",
    "Sensor_Input_Memory_MB"
]].copy()

table_s7 = table_s7.round({
    "F1": 4,
    "Median_Time_s": 6,
    "Q1_Time_s": 6,
    "Q3_Time_s": 6,
    "IQR_Time_s": 6,
    "Relative_Scoring_Time": 2,
    "Sensor_Input_Memory_MB": 3
})

assert len(table_s7) == 5
assert table_s7["Repetitions"].sum() == 100

table_s7.to_csv(
    OUTPUT_DIR /
    "Table_S7_Computational_Efficiency.csv",
    index=False
)

print("=" * 70)
print("TABLE S7: COMPUTATIONAL EFFICIENCY")
print("=" * 70)

display(table_s7)

print("STEP 19H.4B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 92
# =================================================================

# ============================================================
# STEP 19H.4C: IDENTIFY REMAINING TABLE SOURCES
# ============================================================

available_tables = []

for name, obj in list(globals().items()):

    if isinstance(obj, pd.DataFrame):

        available_tables.append({
            "Variable": name,
            "Rows": obj.shape[0],
            "Columns": obj.shape[1],
            "Column_Names": ", ".join(
                map(str, obj.columns)
            )
        })

available_tables_df = pd.DataFrame(available_tables)

keywords = (
    "frequency|sampling|audit|native|"
    "merged|validation|frozen|dataset"
)

relevant_tables = available_tables_df.loc[
    available_tables_df["Variable"].str.contains(
        keywords,
        case=False,
        regex=True
    )
]

display(relevant_tables)

print("STEP 19H.4C COMPLETED.")

# =================================================================
# NOTEBOOK CELL 93
# =================================================================

# ============================================================
# STEP 19H.5A: TABLE S4 - DATASET AND DOWNSAMPLING AUDIT
# ============================================================

table_s4 = sampling_audit_df[[
    "Dataset",
    "Nominal_Frequency_Hz",
    "Stride",
    "Samples",
    "Duration_s",
    "Median_Interval_s",
    "Repeated_Timestamps",
    "Backward_Timestamps",
    "Transition_Events",
    "Original_Transition_Events",
    "Transition_Count_Ratio_pct"
]].copy()

table_s4["Dataset"] = table_s4["Dataset"].replace({
    "ethylene_CO.txt": "Ethylene–CO",
    "ethylene_methane.txt": "Ethylene–Methane"
})

table_s4 = table_s4.sort_values([
    "Dataset",
    "Nominal_Frequency_Hz"
]).reset_index(drop=True)

table_s4 = table_s4.round({
    "Duration_s": 2,
    "Median_Interval_s": 2,
    "Transition_Count_Ratio_pct": 2
})

# Numerical verification

assert len(table_s4) == 10

assert (
    table_s4["Transition_Events"]
    == table_s4["Original_Transition_Events"]
).all()

assert (
    table_s4["Backward_Timestamps"] == 0
).all()

table_s4.to_csv(
    OUTPUT_DIR /
    "Table_S4_Dataset_and_Downsampling_Audit.csv",
    index=False
)

print("=" * 70)
print("TABLE S4: DATASET AND DOWNSAMPLING AUDIT")
print("=" * 70)

display(table_s4)

print("\nPASS: All transition counts preserved.")
print("STEP 19H.5A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 94
# =================================================================

# ============================================================
# STEP 19H.5B: TABLE S5 - VALIDATION CONFIGURATIONS
# ============================================================

table_s5 = final_sampling_validation[[
    "Frequency_Hz",
    "Method",
    "Candidates",
    "Eligible_Candidates",
    "Percentile",
    "Threshold",
    "Detected",
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]].copy()

# Assign short method identifiers

table_s5["Method_ID"] = (
    table_s5["Method"].str[0]
)

# Add frequency-adjusted EWMA parameters

table_s5 = table_s5.merge(
    frequency_parameters[[
        "Frequency_Hz",
        "EWMA_Alpha"
    ]],
    on="Frequency_Hz",
    how="left",
    validate="many_to_one"
)

table_s5 = table_s5[[
    "Frequency_Hz",
    "Method_ID",
    "Candidates",
    "Eligible_Candidates",
    "Percentile",
    "Threshold",
    "EWMA_Alpha",
    "Detected",
    "Recall",
    "Precision",
    "F1",
    "False_Alarms_per_Hour",
    "Median_Delay_s"
]]

table_s5 = table_s5.sort_values([
    "Frequency_Hz",
    "Method_ID"
]).reset_index(drop=True)

# Verification before rounding

assert len(table_s5) == 15

eligible_mask = (
    table_s5["Eligible_Candidates"] > 0
)

assert eligible_mask.sum() == 14

assert (
    table_s5.loc[
        eligible_mask,
        "False_Alarms_per_Hour"
    ] <= 3.0
).all()

assert table_s5["Candidates"].sum() == 285

table_s5 = table_s5.round({
    "Percentile": 3,
    "Threshold": 8,
    "EWMA_Alpha": 8,
    "Recall": 4,
    "Precision": 4,
    "F1": 4,
    "False_Alarms_per_Hour": 4,
    "Median_Delay_s": 3
})

table_s5.to_csv(
    OUTPUT_DIR /
    "Table_S5_Validation_Selected_Configurations.csv",
    index=False,
    na_rep="NA"
)

print("=" * 70)
print("TABLE S5: VALIDATION-SELECTED CONFIGURATIONS")
print("=" * 70)

display(table_s5)

print("\nTotal candidate operating points: 285")
print("Eligible configurations: 14 out of 15")

print("\nPASS: All selected configurations satisfy")
print("the validation false-alarm constraint.")

print("STEP 19H.5B COMPLETED.")

# =================================================================
# NOTEBOOK CELL 95
# =================================================================

# ============================================================
# STEP 19H.6: FINAL SUPPLEMENTARY TABLE VERIFICATION
# ============================================================

supplementary_tables_19 = {
    "Table S4":
        "Table_S4_Dataset_and_Downsampling_Audit.csv",

    "Table S5":
        "Table_S5_Validation_Selected_Configurations.csv",

    "Table S6":
        "Table_S6_Heldout_Sampling_Frequency_Performance.csv",

    "Table S7":
        "Table_S7_Computational_Efficiency.csv"
}

expected_rows = {
    "Table S4": 10,
    "Table S5": 15,
    "Table S6": 15,
    "Table S7": 5
}

verification_rows = []

for table_name, filename in supplementary_tables_19.items():

    path = OUTPUT_DIR / filename

    assert path.exists(), f"Missing file: {filename}"

    loaded_table = pd.read_csv(path)

    assert len(loaded_table) == expected_rows[table_name]

    verification_rows.append({
        "Table": table_name,
        "Filename": filename,
        "Rows": loaded_table.shape[0],
        "Columns": loaded_table.shape[1],
        "File_Size_KB": round(
            path.stat().st_size / 1024, 2
        ),
        "Status": "PASS"
    })

supplementary_verification_df = pd.DataFrame(
    verification_rows
)

print("=" * 70)
print("FINAL SUPPLEMENTARY TABLE VERIFICATION")
print("=" * 70)

display(supplementary_verification_df)

print("\nALL FOUR SUPPLEMENTARY TABLES VERIFIED.")
print("STEP 19H.6 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 96
# =================================================================

import numpy as np
import pandas as pd

print("=" * 70)
print("STEP 20A: SENSOR RESPONSE DATA AUDIT")
print("=" * 70)

required_variables = [
    "df_co_18",
    "df_methane",
    "dev",
    "methane_dev_18",
    "sensor_cols",
    "FROZEN_SENSORS"
]

audit_rows = []

for name in required_variables:
    if name in globals():
        obj = globals()[name]

        audit_rows.append({
            "Variable": name,
            "Available": True,
            "Type": type(obj).__name__,
            "Shape": str(getattr(obj, "shape", None))
        })
    else:
        audit_rows.append({
            "Variable": name,
            "Available": False,
            "Type": None,
            "Shape": None
        })

display(pd.DataFrame(audit_rows))

for name in ["df_co_18", "df_methane",
             "dev", "methane_dev_18"]:

    if name not in globals():
        continue

    frame = globals()[name]

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("Columns:", frame.columns.tolist())
    print("Samples:", len(frame))

    if "transition_event" in frame.columns:
        print("Transition events:",
              int(frame["transition_event"].sum()))

    print("Missing values:",
          int(frame.isna().sum().sum()))

    display(frame.head(3))

if "FROZEN_SENSORS" in globals():
    print("\nCO source selected sensors:")
    print(FROZEN_SENSORS)

if "sensor_cols" in globals():
    print("\nAll sensor channels:")
    print(sensor_cols)

print("\nSTEP 20A COMPLETED.")

# =================================================================
# NOTEBOOK CELL 97
# =================================================================

# ============================================================
# STEP 20B.1: STANDARDIZED SENSOR RESPONSE PREPARATION
# ============================================================

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

response_frames_20 = {
    "Ethylene–CO": dev.copy(),
    "Ethylene–Methane": methane_dev_18.copy()
}

response_data_20 = {}
response_audit_rows_20 = []

for mixture, frame in response_frames_20.items():

    frame = frame.reset_index(drop=True)

    # Verify sensor availability
    assert all(s in frame.columns for s in sensor_cols)

    # Extract sensor measurements
    X = frame[sensor_cols].to_numpy(dtype=float)

    assert np.isfinite(X).all()

    # Independent development-only standardization
    response_scaler = StandardScaler()
    Z = response_scaler.fit_transform(X)

    # Absolute consecutive-sample differences
    delta = np.abs(
        np.diff(Z, axis=0, prepend=Z[[0], :])
    )

    timestamps = frame["time"].to_numpy(dtype=float)

    event_indices = np.flatnonzero(
        frame["transition_event"].to_numpy() == 1
    )

    event_times = timestamps[event_indices]

    # Identify samples within 30 s after a transition
    transition_mask = np.zeros(len(frame), dtype=bool)

    for event_time in event_times:

        start = np.searchsorted(
            timestamps, event_time, side="left"
        )

        end = np.searchsorted(
            timestamps, event_time + 30.0, side="right"
        )

        transition_mask[start:end] = True

    # Background excludes transition windows
    background_mask = ~transition_mask

    # Exclude artificial first difference
    background_mask[0] = False

    response_data_20[mixture] = {
        "frame": frame,
        "timestamps": timestamps,
        "standardized": Z,
        "delta": delta,
        "event_indices": event_indices,
        "event_times": event_times,
        "transition_mask": transition_mask,
        "background_mask": background_mask,
        "scaler": response_scaler
    }

    response_audit_rows_20.append({
        "Mixture": mixture,
        "Development_Samples": len(frame),
        "Sensors": X.shape[1],
        "Transition_Events": len(event_times),
        "Transition_Window_Samples":
            int(transition_mask.sum()),
        "Background_Samples":
            int(background_mask.sum()),
        "Transition_Coverage_pct":
            100 * transition_mask.mean(),
        "Maximum_Absolute_Z_Mean":
            np.max(np.abs(Z.mean(axis=0))),
        "Missing_Values":
            int(np.isnan(delta).sum())
    })

    assert transition_mask.any()
    assert background_mask.any()
    assert np.isfinite(delta).all()

    print("=" * 65)
    print(mixture)
    print("=" * 65)

    print("Standardized data shape:", Z.shape)
    print("Temporal difference shape:", delta.shape)
    print("Transition events:", len(event_times))
    print("Transition window samples:",
          transition_mask.sum())
    print("Background samples:",
          background_mask.sum())

response_audit_20 = pd.DataFrame(
    response_audit_rows_20
)

print("\n" + "=" * 70)
print("SENSOR RESPONSE PREPARATION AUDIT")
print("=" * 70)

display(response_audit_20)

print("\nPASS: Both development datasets prepared.")
print("STEP 20B.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 98
# =================================================================

# ============================================================
# STEP 20B.2: INDIVIDUAL SENSOR RESPONSIVENESS METRICS
# ============================================================

import numpy as np
import pandas as pd

RESPONSE_WINDOW_20 = 30.0
EPSILON_20 = 1e-12

sensor_response_rows_20 = []
event_response_rows_20 = []

for mixture, data in response_data_20.items():

    timestamps = data["timestamps"]
    delta = data["delta"]

    transition_mask = data["transition_mask"]
    background_mask = data["background_mask"]

    event_times = data["event_times"]

    # --------------------------------------------------------
    # Event-level peak activity and time to peak
    # --------------------------------------------------------

    event_peaks = []
    event_peak_delays = []

    for event_id, event_time in enumerate(event_times):

        # Exclude incomplete windows at recording boundary
        if event_time + RESPONSE_WINDOW_20 > timestamps[-1]:
            continue

        # Exclude windows containing another transition
        if event_id + 1 < len(event_times):

            if event_times[event_id + 1] <= (
                event_time + RESPONSE_WINDOW_20
            ):
                continue

        start = np.searchsorted(
            timestamps, event_time, side="left"
        )

        end = np.searchsorted(
            timestamps,
            event_time + RESPONSE_WINDOW_20,
            side="right"
        )

        if end <= start:
            continue

        window_delta = delta[start:end, :]

        peak_indices = np.argmax(
            window_delta, axis=0
        )

        peak_values = np.max(
            window_delta, axis=0
        )

        peak_delays = (
            timestamps[start + peak_indices]
            - event_time
        )

        # Time to peak is undefined for zero-activity windows
        peak_delays[peak_values == 0] = np.nan

        event_peaks.append(peak_values)
        event_peak_delays.append(peak_delays)

        for j, sensor in enumerate(sensor_cols):

            event_response_rows_20.append({
                "Mixture": mixture,
                "Event_ID": event_id + 1,
                "Event_Time": event_time,
                "Sensor": sensor,
                "Peak_Activity": peak_values[j],
                "Time_to_Peak_s": peak_delays[j]
            })

    assert len(event_peaks) > 0

    event_peaks = np.asarray(event_peaks)
    event_peak_delays = np.asarray(event_peak_delays)

    # --------------------------------------------------------
    # Sensor-level response metrics
    # --------------------------------------------------------

    for j, sensor in enumerate(sensor_cols):

        transition_activity = np.median(
            delta[transition_mask, j]
        )

        background_activity = np.median(
            delta[background_mask, j]
        )

        response_contrast = (
            transition_activity - background_activity
        )

        response_ratio = (
            transition_activity /
            (background_activity + EPSILON_20)
        )

        sensor_response_rows_20.append({
            "Mixture": mixture,
            "Sensor": sensor,

            "Median_Transition_Activity":
                transition_activity,

            "Median_Background_Activity":
                background_activity,

            "Response_Contrast":
                response_contrast,

            "Response_Ratio":
                response_ratio,

            "Median_Peak_Activity":
                np.median(event_peaks[:, j]),

            "Median_Time_to_Peak_s":
                np.nanmedian(event_peak_delays[:, j]),

            "Total_Events":
                len(event_times),

            "Eligible_Peak_Events":
                len(event_peaks)
        })

    print("=" * 65)
    print(mixture)
    print("=" * 65)

    print("Total transition events:", len(event_times))

    print("Eligible isolated events:", len(event_peaks))

    print("Excluded events:",
          len(event_times) - len(event_peaks))

# ============================================================
# CONSOLIDATE RESULTS
# ============================================================

sensor_response_df_20 = pd.DataFrame(
    sensor_response_rows_20
)

event_response_df_20 = pd.DataFrame(
    event_response_rows_20
)

# Rank sensors independently within each mixture
sensor_response_df_20["Response_Rank"] = (
    sensor_response_df_20
    .groupby("Mixture")["Response_Contrast"]
    .rank(method="average", ascending=False)
)

sensor_response_df_20 = (
    sensor_response_df_20
    .sort_values(["Mixture", "Response_Rank"])
    .reset_index(drop=True)
)

# ============================================================
# DISPLAY RESULTS
# ============================================================

for mixture in response_data_20:

    print("\n" + "=" * 70)
    print("SENSOR RESPONSIVENESS:", mixture)
    print("=" * 70)

    result = sensor_response_df_20[
        sensor_response_df_20["Mixture"] == mixture
    ]

    display(result.round(6))

# ============================================================
# VERIFICATION
# ============================================================

assert len(sensor_response_df_20) == 32

assert sensor_response_df_20.groupby(
    "Mixture"
)["Sensor"].nunique().eq(16).all()

print("\n" + "=" * 70)
print("SENSOR RESPONSE VERIFICATION")
print("=" * 70)

print("Total sensor-level records:",
      len(sensor_response_df_20))

print("Total event-level records:",
      len(event_response_df_20))

print("Mixtures:",
      sensor_response_df_20["Mixture"].nunique())

print("Missing sensor-level values:",
      sensor_response_df_20.isna().sum().sum())

print("\nPASS: All 32 sensor-mixture combinations evaluated.")

print("STEP 20B.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 99
# =================================================================

# ============================================================
# STEP 20C.1: CROSS-MIXTURE SENSOR RANKING AGREEMENT
# ============================================================

import numpy as np
import pandas as pd

from scipy.stats import spearmanr, kendalltau

# ============================================================
# 1. PREPARE MIXTURE-SPECIFIC SENSOR RESULTS
# ============================================================

co_response_20 = sensor_response_df_20[
    sensor_response_df_20["Mixture"] == "Ethylene–CO"
].copy()

ch4_response_20 = sensor_response_df_20[
    sensor_response_df_20["Mixture"] == "Ethylene–Methane"
].copy()

assert len(co_response_20) == 16
assert len(ch4_response_20) == 16

# ============================================================
# 2. MERGE SENSOR-LEVEL METRICS
# ============================================================

comparison_columns_20 = [
    "Sensor",
    "Response_Rank",
    "Response_Contrast",
    "Response_Ratio",
    "Median_Peak_Activity",
    "Median_Time_to_Peak_s"
]

sensor_comparison_20 = pd.merge(
    co_response_20[comparison_columns_20],
    ch4_response_20[comparison_columns_20],
    on="Sensor",
    suffixes=("_CO", "_CH4"),
    validate="one_to_one"
)

sensor_comparison_20["Rank_Change"] = (
    sensor_comparison_20["Response_Rank_CH4"]
    - sensor_comparison_20["Response_Rank_CO"]
)

sensor_comparison_20["Absolute_Rank_Change"] = (
    sensor_comparison_20["Rank_Change"].abs()
)

sensor_comparison_20["Contrast_Difference_CH4_minus_CO"] = (
    sensor_comparison_20["Response_Contrast_CH4"]
    - sensor_comparison_20["Response_Contrast_CO"]
)

sensor_comparison_20 = (
    sensor_comparison_20
    .sort_values("Response_Rank_CO")
    .reset_index(drop=True)
)

print("=" * 70)
print("CROSS-MIXTURE SENSOR RESPONSE COMPARISON")
print("=" * 70)

display(sensor_comparison_20.round(6))

# ============================================================
# 3. RANK CORRELATION
# ============================================================

spearman_rho_20, _ = spearmanr(
    sensor_comparison_20["Response_Rank_CO"],
    sensor_comparison_20["Response_Rank_CH4"]
)

kendall_tau_20, _ = kendalltau(
    sensor_comparison_20["Response_Rank_CO"],
    sensor_comparison_20["Response_Rank_CH4"]
)

rank_agreement_20 = pd.DataFrame([{
    "Number_of_Sensors": len(sensor_comparison_20),

    "Spearman_Rho": spearman_rho_20,

    "Kendall_Tau": kendall_tau_20,

    "Mean_Absolute_Rank_Change":
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].mean(),

    "Median_Absolute_Rank_Change":
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].median(),

    "Maximum_Absolute_Rank_Change":
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].max()
}])

print("\n" + "=" * 70)
print("SENSOR RANKING AGREEMENT")
print("=" * 70)

display(rank_agreement_20.round(6))

# ============================================================
# 4. TOP-K SENSOR OVERLAP
# ============================================================

overlap_rows_20 = []

for k in [4, 8, 12, 16]:

    co_top_k = set(
        co_response_20
        .sort_values("Response_Rank")
        .head(k)["Sensor"]
    )

    ch4_top_k = set(
        ch4_response_20
        .sort_values("Response_Rank")
        .head(k)["Sensor"]
    )

    common = co_top_k & ch4_top_k
    union = co_top_k | ch4_top_k

    co_only = co_top_k - ch4_top_k
    ch4_only = ch4_top_k - co_top_k

    def sort_sensors(sensors):
        return ", ".join(
            sorted(sensors, key=lambda x: int(x[1:]))
        )

    overlap_rows_20.append({

        "Top_K": k,

        "Common_Sensors_Count": len(common),

        "Overlap_pct": 100 * len(common) / k,

        "Jaccard_Similarity": len(common) / len(union),

        "Common_Sensors": sort_sensors(common),

        "CO_Only": sort_sensors(co_only),

        "CH4_Only": sort_sensors(ch4_only)
    })

sensor_overlap_20 = pd.DataFrame(overlap_rows_20)

print("\n" + "=" * 70)
print("TOP-K SENSOR SUBSET OVERLAP")
print("=" * 70)

display(sensor_overlap_20.round(6))

# ============================================================
# 5. LARGEST SENSOR RANK DISPLACEMENTS
# ============================================================

print("\n" + "=" * 70)
print("SENSORS WITH LARGEST RANK DISPLACEMENTS")
print("=" * 70)

display(
    sensor_comparison_20[
        [
            "Sensor",
            "Response_Rank_CO",
            "Response_Rank_CH4",
            "Rank_Change",
            "Absolute_Rank_Change"
        ]
    ]
    .sort_values(
        "Absolute_Rank_Change",
        ascending=False
    )
    .head(8)
)

# ============================================================
# 6. VERIFICATION
# ============================================================

assert len(sensor_comparison_20) == 16

assert sensor_comparison_20["Sensor"].nunique() == 16

assert sensor_overlap_20[
    "Jaccard_Similarity"
].between(0, 1).all()

assert sensor_overlap_20.loc[
    sensor_overlap_20["Top_K"] == 16,
    "Common_Sensors_Count"
].iloc[0] == 16

print("\nPASS: Cross-mixture sensor ranking analysis completed.")

print("STEP 20C.1 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 100
# =================================================================

# ============================================================
# STEP 20C.2: PUBLICATION-QUALITY SENSOR RESPONSE FIGURES
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

# ============================================================
# 1. OUTPUT DIRECTORY
# ============================================================

output_dir_20 = Path(
    "/content/Reviewer_Revision_Outputs/Sensor_Response_Analysis"
)

output_dir_20.mkdir(parents=True, exist_ok=True)

# ============================================================
# 2. FIGURE SETTINGS
# ============================================================

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "font.size": 11,
    "axes.labelsize": 11,
    "axes.titlesize": 12,
    "legend.fontsize": 9,
    "xtick.labelsize": 9,
    "ytick.labelsize": 10,
    "axes.linewidth": 0.8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.dpi": 600
})

CO_COLOR = "#2166AC"
CH4_COLOR = "#B2182B"

plot_df_20 = (
    sensor_comparison_20
    .sort_values("Response_Rank_CO")
    .reset_index(drop=True)
)

x = np.arange(len(plot_df_20))
width = 0.38

# ============================================================
# 3. FIGURE S8: SENSOR RESPONSIVENESS
# ============================================================

fig, axes = plt.subplots(
    2, 2,
    figsize=(13, 9),
    constrained_layout=True
)

panel_configs = [
    (
        axes[0, 0],
        "Response_Contrast",
        "(a) Transition-to-background contrast",
        "Response contrast"
    ),
    (
        axes[0, 1],
        "Response_Ratio",
        "(b) Transition-to-background ratio",
        "Response ratio"
    ),
    (
        axes[1, 0],
        "Median_Peak_Activity",
        "(c) Median peak temporal activity",
        "Median peak activity"
    ),
    (
        axes[1, 1],
        "Median_Time_to_Peak_s",
        "(d) Median time to peak activity",
        "Time to peak activity (s)"
    )
]

for ax, metric, title, ylabel in panel_configs:

    ax.bar(
        x - width/2,
        plot_df_20[f"{metric}_CO"],
        width,
        color=CO_COLOR,
        label="Ethylene–CO",
        edgecolor="black",
        linewidth=0.3
    )

    ax.bar(
        x + width/2,
        plot_df_20[f"{metric}_CH4"],
        width,
        color=CH4_COLOR,
        label="Ethylene–Methane",
        edgecolor="black",
        linewidth=0.3
    )

    ax.set_xticks(x)
    ax.set_xticklabels(plot_df_20["Sensor"])

    ax.set_xlabel("Sensor channel")
    ax.set_ylabel(ylabel)
    ax.set_title(title, loc="left")

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    if metric == "Response_Contrast":
        ax.axhline(0, color="black", linewidth=0.8)

    if metric == "Response_Ratio":
        ax.axhline(
            1,
            color="black",
            linestyle="--",
            linewidth=0.8
        )

axes[0, 0].legend(frameon=False)

fig.savefig(
    output_dir_20 / "Fig_S8_Sensor_Responsiveness.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    output_dir_20 / "Fig_S8_Sensor_Responsiveness.pdf",
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# ============================================================
# 4. FIGURE S9: SENSOR RANKING AGREEMENT
# ============================================================

fig, axes = plt.subplots(
    2, 2,
    figsize=(12, 10),
    constrained_layout=True
)

# ------------------------------------------------------------
# PANEL A: RANK CORRELATION
# ------------------------------------------------------------

ax = axes[0, 0]

ax.scatter(
    plot_df_20["Response_Rank_CO"],
    plot_df_20["Response_Rank_CH4"],
    color=CO_COLOR,
    s=55,
    edgecolor="black",
    linewidth=0.5,
    zorder=3
)

ax.plot(
    [1, 16],
    [1, 16],
    linestyle="--",
    color="gray",
    linewidth=1,
    label="Identical ranking"
)

for _, row in plot_df_20.iterrows():

    ax.annotate(
        row["Sensor"],
        (
            row["Response_Rank_CO"],
            row["Response_Rank_CH4"]
        ),
        xytext=(4, 4),
        textcoords="offset points",
        fontsize=9
    )

ax.set_xlim(0, 17.5)
ax.set_ylim(0, 17.5)

ax.set_xticks([1, 4, 8, 12, 16])
ax.set_yticks([1, 4, 8, 12, 16])

ax.set_xlabel("Ethylene–CO rank")
ax.set_ylabel("Ethylene–Methane rank")
ax.set_title("(a) Cross-mixture rank agreement", loc="left")

ax.text(
    0.04, 0.96,
    f"Spearman ρ = {spearman_rho_20:.4f}\n"
    f"Kendall τ = {kendall_tau_20:.4f}",
    transform=ax.transAxes,
    va="top",
    fontsize=10,
    bbox=dict(
        facecolor="white",
        edgecolor="lightgray",
        alpha=0.9
    )
)

ax.legend(loc="lower right", frameon=False)
ax.grid(alpha=0.2)

# ------------------------------------------------------------
# PANEL B: RANK DISPLACEMENT
# ------------------------------------------------------------

ax = axes[0, 1]

rank_change = plot_df_20["Rank_Change"]

bar_colors = [
    CH4_COLOR if v > 0
    else CO_COLOR if v < 0
    else "gray"
    for v in rank_change
]

ax.bar(
    x,
    rank_change,
    color=bar_colors,
    edgecolor="black",
    linewidth=0.3
)

ax.axhline(0, color="black", linewidth=0.8)

ax.set_xticks(x)
ax.set_xticklabels(plot_df_20["Sensor"])

ax.set_xlabel("Sensor channel")
ax.set_ylabel("Rank change (CH₄ − CO)")
ax.set_title("(b) Individual sensor rank displacement", loc="left")

ax.grid(axis="y", alpha=0.2)

# ------------------------------------------------------------
# PANEL C: TOP-K OVERLAP
# ------------------------------------------------------------

ax = axes[1, 0]

overlap_labels = [
    f"Top-{k}"
    for k in sensor_overlap_20["Top_K"]
]

bars = ax.bar(
    overlap_labels,
    sensor_overlap_20["Overlap_pct"],
    color=CO_COLOR,
    edgecolor="black",
    linewidth=0.5,
    width=0.55
)

for bar, (_, row) in zip(
    bars,
    sensor_overlap_20.iterrows()
):

    ax.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 2,
        f'{row["Overlap_pct"]:.1f}%\n'
        f'({row["Common_Sensors_Count"]}/{row["Top_K"]})',
        ha="center",
        va="bottom",
        fontsize=10
    )

ax.set_ylim(0, 120)
ax.set_ylabel("Common sensors (%)")
ax.set_title("(c) Sensor subset overlap", loc="left")
ax.grid(axis="y", alpha=0.2)

# ------------------------------------------------------------
# PANEL D: JACCARD SIMILARITY
# ------------------------------------------------------------

ax = axes[1, 1]

ax.plot(
    sensor_overlap_20["Top_K"],
    sensor_overlap_20["Jaccard_Similarity"],
    color=CH4_COLOR,
    marker="o",
    markersize=7,
    linewidth=1.8
)

for _, row in sensor_overlap_20.iterrows():

    ax.annotate(
        f'{row["Jaccard_Similarity"]:.3f}',
        (
            row["Top_K"],
            row["Jaccard_Similarity"]
        ),
        xytext=(0, 9),
        textcoords="offset points",
        ha="center"
    )

ax.set_xticks([4, 8, 12, 16])
ax.set_xlim(3, 17)
ax.set_ylim(0, 1.12)

ax.set_xlabel("Number of selected sensors")
ax.set_ylabel("Jaccard similarity")
ax.set_title("(d) Sensor subset similarity", loc="left")
ax.grid(alpha=0.2)

# ============================================================
# 5. FINAL FORMATTING AND SAVING
# ============================================================

for ax in axes.flat:

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_axisbelow(True)

fig.savefig(
    output_dir_20 / "Fig_S9_Sensor_Ranking_Agreement.png",
    dpi=600,
    bbox_inches="tight"
)

fig.savefig(
    output_dir_20 / "Fig_S9_Sensor_Ranking_Agreement.pdf",
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

# ============================================================
# 6. VERIFY GENERATED FILES
# ============================================================

print("=" * 70)
print("SENSOR RESPONSE FIGURE VERIFICATION")
print("=" * 70)

for file in sorted(output_dir_20.glob("Fig_S*")):

    print(
        f"{file.name:45s} | "
        f"{file.stat().st_size/1024:.2f} KB"
    )

print("\nSTEP 20C.2 COMPLETED.")

# =================================================================
# NOTEBOOK CELL 101
# =================================================================

# ============================================================
# STEP 20D.1: SUPPLEMENTARY TABLES AND DATA EXPORT
# ============================================================

import numpy as np
import pandas as pd
from pathlib import Path

output_dir_20 = Path(
    "/content/Reviewer_Revision_Outputs/Sensor_Response_Analysis"
)

output_dir_20.mkdir(parents=True, exist_ok=True)

# ============================================================
# 1. TABLE S8: INDIVIDUAL SENSOR RESPONSIVENESS
# ============================================================

table_s8 = sensor_response_df_20[
    [
        "Mixture",
        "Sensor",
        "Median_Transition_Activity",
        "Median_Background_Activity",
        "Response_Contrast",
        "Response_Ratio",
        "Median_Peak_Activity",
        "Median_Time_to_Peak_s",
        "Response_Rank"
    ]
].copy()

table_s8 = table_s8.sort_values(
    ["Mixture", "Response_Rank"]
).reset_index(drop=True)

table_s8.to_csv(
    output_dir_20 /
    "Table_S8_Individual_Sensor_Responsiveness.csv",
    index=False,
    float_format="%.8f"
)

print("=" * 70)
print("TABLE S8: INDIVIDUAL SENSOR RESPONSIVENESS")
print("=" * 70)

display(table_s8.round(6))

# ============================================================
# 2. TABLE S9A: OVERALL RANK AGREEMENT
# ============================================================

table_s9a = pd.DataFrame({
    "Metric": [
        "Number of sensor channels",
        "Spearman rank correlation",
        "Kendall rank correlation",
        "Mean absolute rank displacement",
        "Median absolute rank displacement",
        "Maximum absolute rank displacement"
    ],
    "Value": [
        16,
        spearman_rho_20,
        kendall_tau_20,
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].mean(),
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].median(),
        sensor_comparison_20[
            "Absolute_Rank_Change"
        ].max()
    ]
})

table_s9a.to_csv(
    output_dir_20 /
    "Table_S9a_Sensor_Ranking_Agreement.csv",
    index=False,
    float_format="%.8f"
)

print("\n" + "=" * 70)
print("TABLE S9A: OVERALL RANKING AGREEMENT")
print("=" * 70)

display(table_s9a.round(6))

# ============================================================
# 3. TABLE S9B: SENSOR SUBSET OVERLAP
# ============================================================

table_s9b = sensor_overlap_20.copy()

table_s9b.to_csv(
    output_dir_20 /
    "Table_S9b_Sensor_Subset_Overlap.csv",
    index=False,
    float_format="%.8f"
)

print("\n" + "=" * 70)
print("TABLE S9B: SENSOR SUBSET OVERLAP")
print("=" * 70)

display(table_s9b.round(6))

# ============================================================
# 4. EXPORT SUPPORTING DATA FOR REPRODUCIBILITY
# ============================================================

supporting_data_20 = {
    "Sensor_Response_Preparation_Audit.csv":
        response_audit_20,

    "Complete_Sensor_Response_Metrics.csv":
        sensor_response_df_20,

    "Event_Level_Sensor_Response_Metrics.csv":
        event_response_df_20,

    "Cross_Mixture_Sensor_Comparison.csv":
        sensor_comparison_20
}

for filename, dataframe in supporting_data_20.items():

    dataframe.to_csv(
        output_dir_20 / filename,
        index=False,
        float_format="%.10f"
    )

# ============================================================
# 5. VERIFY TABLES AND NUMERICAL RESULTS
# ============================================================

assert len(table_s8) == 32
assert len(table_s9a) == 6
assert len(table_s9b) == 4

assert len(event_response_df_20) == 6800

assert np.isclose(
    spearman_rho_20, 0.7176470588
)

assert np.isclose(
    kendall_tau_20, 0.5166666667
)

assert table_s9b[
    "Common_Sensors_Count"
].tolist() == [2, 7, 11, 16]

assert np.allclose(
    table_s9b["Jaccard_Similarity"],
    [2/6, 7/9, 11/13, 1.0]
)

# ============================================================
# 6. OUTPUT FILE VERIFICATION
# ============================================================

print("\n" + "=" * 70)
print("FINAL OUTPUT FILE VERIFICATION")
print("=" * 70)

for file in sorted(output_dir_20.iterdir()):

    if file.is_file():

        print(
            f"{file.name:55s} | "
            f"{file.stat().st_size/1024:.2f} KB"
        )

print("\nPASS: All numerical verification checks completed.")

print("STEP 20D.1 COMPLETED.")