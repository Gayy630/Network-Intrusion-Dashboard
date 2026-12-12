import csv
import math
import os
from models import OOP

config = OOP()
anomalies = []

def get_error(val):
    if val is None or not val.strip():
        return "Missing / Empty"
    try:
        num = float(val)
        if math.isnan(num):
            return "NaN"
        if math.isinf(num):
            return "Infinity"
    except ValueError:
        return "Non-numeric"
    return None

for root, _, files in os.walk("data"):
    for file in sorted(files):
        if not file.endswith(".csv"):
            continue
        path = os.path.join(root, file)
        src = os.path.relpath(path, "data")

        with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames:
                reader.fieldnames = [c.strip() for c in reader.fieldnames]

            for row in reader:
                label = (row.get("Label") or "").strip()
                if not label or label == "Label":
                    anomalies.append([src, "Label", "Empty or Repeated Header"])

                for col in config.feature:
                    err = get_error(row.get(col))
                    if err:
                        anomalies.append([src, col, err])

with open("output/data_anomalies.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["source", "column", "error_type"])
    writer.writerows(anomalies)