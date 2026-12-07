import csv
import numpy as np
import matplotlib.pyplot as plt
from models import OOP

config=OOP()
with open(config.clean_csv, "r", encoding="utf-8", newline="") as f:
    reader= csv.DictReader(f)
    feature_names = list(reader.fieldnames)
    feature_names.remove("label")

    data_rows=[]
    for row in reader:
        values=[]
        for col in feature_names:
            values.append(float(row[col]))
        data_rows.append(values)
data_matrix = np.array(data_rows)
corr_matrix = np.corrcoef(data_matrix, rowvar=False)
corr_matrix = np.nan_to_num(corr_matrix, nan=0.0)   

plt.style.use("dark_background")

plt.figure(figsize=(12, 10))
plt.gcf().set_facecolor(config.bg_color)
plt.gca().set_facecolor(config.bg_color)

im = plt.imshow(corr_matrix, cmap="coolwarm", vmin=-1, vmax=1)

cbar = plt.colorbar(im, fraction=0.046, pad=0.04)
cbar.set_label("Correlation Coefficient", fontsize=11, fontweight="bold")

#apply 14 features name on two axis
plt.xticks(range(len(feature_names)), feature_names, rotation=45, ha="right", fontsize=9)
plt.yticks(range(len(feature_names)), feature_names, fontsize=9)

for i in range(len(feature_names)):
    for j in range(len(feature_names)):
        val = corr_matrix[i, j]
        text_color = "black" if abs(val) < 0.5 else "white"
        plt.text(j, i, f"{val:.2f}", ha="center", va="center", color=text_color, fontsize=7.5, fontweight="bold")
plt.title("Feature Correlation Matrix (14 Quantitative Features)", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig("output/5_correlation_heatmap.png", dpi=150)
plt.close()