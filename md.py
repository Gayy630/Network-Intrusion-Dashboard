import csv
import numpy as np
from models import OOP

config = OOP()
by_label = {}

# 1. Đọc dữ liệu từ cleaned_data.csv và gom theo từng nhãn
with open(config.clean_csv, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        label = row["label"]
        values = [float(row[col]) for col in config.feature]
        if label not in by_label:
            by_label[label] = []
        by_label[label].append(values)

total_flows = sum(len(rows) for rows in by_label.values())
# Sắp xếp các nhãn theo số lượng giảm dần
sorted_labels = sorted(by_label.items(), key=lambda item: len(item[1]), reverse=True)

# Tách nhóm Benign và nhóm Attack
benign_matrix = np.array(by_label.get("benign", []))
attack_rows = []
for label, rows in sorted_labels:
    if label != "benign":
        attack_rows.extend(rows)
attack_matrix = np.array(attack_rows)

def build_stats_table(matrix):
    n = matrix.shape[0]
    means = np.mean(matrix, axis=0)
    medians = np.median(matrix, axis=0)
    stds = np.std(matrix, axis=0)  # Population SD (mặc định của NumPy)
    mins = np.min(matrix, axis=0)
    p25 = np.percentile(matrix, 25, axis=0)
    p75 = np.percentile(matrix, 75, axis=0)
    p95 = np.percentile(matrix, 95, axis=0)
    maxs = np.max(matrix, axis=0)

    table_lines = [
        "| Feature | N | Mean | Median | Std | Min | P25 | P75 | P95 | Max |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for i, feat in enumerate(config.feature):
        table_lines.append(
            f"| {feat} | {n} | {means[i]:.6f} | {medians[i]:.6f} | {stds[i]:.6f} | "
            f"{mins[i]:.6f} | {p25[i]:.6f} | {p75[i]:.6f} | {p95[i]:.6f} | {maxs[i]:.6f} |"
        )
    return "\n".join(table_lines)

# 2. Lắp ráp nội dung Markdown
lines = [
    "# Network Intrusion Flow Dashboard",
    "",
    "Offline descriptive analysis of labeled CIC-IDS2017 flow CSVs. These summaries describe observed associations and do not establish causes.",
    "",
    "## Class distribution",
    "",
    "| Label | Flows | Percent |",
    "| :--- | ---: | ---: |"
]

for label, rows in sorted_labels:
    count = len(rows)
    pct = (count / total_flows) * 100
    lines.append(f"| {label} | {count} | {pct:.3f}% |")

lines.extend([
    "",
    "## Benign vs attack-labeled statistics",
    "",
    "Statistics exclude records with an invalid required analysis feature. Standard deviation is population SD. Percentiles are NumPy percentiles.",
    "",
    "### Benign",
    "",
    build_stats_table(benign_matrix),
    "",
    "### Attack-labeled",
    "",
    build_stats_table(attack_matrix),
    "",
    "## Top attack categories comparison",
    "",
    "| Feature | Category | N | Median | P95 |",
    "| :--- | :--- | ---: | ---: | ---: |"
])

# Lấy 2 loại tấn công có số lượng lớn nhất (bỏ qua benign)
top_attacks = [item for item in sorted_labels if item[0] != "benign"][:2]
for label, rows in top_attacks:
    mat = np.array(rows)
    n = mat.shape[0]
    medians = np.median(mat, axis=0)
    p95 = np.percentile(mat, 95, axis=0)
    for i, feat in enumerate(config.feature):
        lines.append(f"| {feat} | {label} | {n} | {medians[i]:.6g} | {p95[i]:.6g} |")

lines.extend([
    "",
    f"The table and plot compare observed distributions for {top_attacks[0][0]} and {top_attacks[1][0]}. Differences are descriptive and do not imply causal relationships."
])

# 3. Xuất ra file output/dashboard.md
with open("output/dashboard.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Đã xuất xong output/dashboard.md!")