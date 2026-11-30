import json
import os
import sys
from pathlib import Path

# TODO 1:
# Read the metrics file path from the METRICS_FILE environment variable.
# Use "artifacts/monitor_metrics.json" as the default path.
metrics_file = Path(os.environ.get("METRICS_FILE", "artifacts/monitor_metrics.json"))

# TODO 2:
# Read BASELINE_ACCURACY from the environment.
# Use 0.892 as the default.
baseline_accuracy = float(os.environ.get("BASELINE_ACCURACY", "0.892"))

# TODO 3:
# Read ALLOWED_ACCURACY_DROP from the environment.
# Use 0.10 as the default.
allowed_drop = float(os.environ.get("ALLOWED_ACCURACY_DROP", "0.10"))

if not metrics_file.exists():
    print(f"ERROR: Metrics file not found: {metrics_file}")
    sys.exit(2)

metrics = json.loads(metrics_file.read_text())

# TODO 4:
# Read the current accuracy from the metrics dictionary.
current_accuracy = float(metrics["accuracy"])

# TODO 5:
# Calculate the drift threshold.
# threshold = baseline_accuracy - allowed_drop
threshold = baseline_accuracy - allowed_drop

print(f"Baseline accuracy: {baseline_accuracy:.4f}")
print(f"Current accuracy:  {current_accuracy:.4f}")
print(f"Allowed drop:     {allowed_drop:.4f}")
print(f"Drift threshold:   {threshold:.4f}")

# TODO 6:
# If current accuracy is below the threshold:
#   print "DRIFT DETECTED"
#   print "Retraining is required."
#   exit with code 10
#
# Otherwise:
#   print "NO DRIFT"
#   print "Model remains within the accepted performance range."
#   exit with code 0
#
# Strictly "below": an accuracy exactly equal to the threshold is NOT drift.
# Floating-point note: 0.892 - 0.10 is not exactly 0.792 in binary, so the
# comparison is made on values rounded to 6 decimals to keep "exactly equal"
# behaving as the assignment describes.
if round(current_accuracy, 6) < round(threshold, 6):
    print("")
    print("DRIFT DETECTED")
    print("Retraining is required.")
    sys.exit(10)

print("")
print("NO DRIFT")
print("Model remains within the accepted performance range.")
sys.exit(0)
