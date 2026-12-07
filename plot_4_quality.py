import matplotlib.pyplot as plt
from models import OOP
config=OOP()
clean_rows = 2827876
bad_rows = 2867
total_rows=clean_rows+bad_rows
clean_percentage=(clean_rows / total_rows)*100
bad_percentage=(bad_rows/total_rows)*100
labels = [
    f"Clean Rows: {clean_rows:,} ({clean_percentage:.2f}%)",
    f"Dropped / Corrupted: {bad_rows:,} ({bad_percentage:.2f}%)"
]
categories = ["Dropped / Corrupted", "Clean Rows"]
values = [bad_rows, clean_rows]
colors = [config.attack_color, config.benign_color]
text_colors = ["white", "#12161f"]
plt.style.use("dark_background")

plt.figure(figsize=(10, 4.5))
plt.gcf().set_facecolor(config.bg_color)
plt.gca().set_facecolor(config.bg_color)

plt.barh(categories, values, height=0.45, color=colors)

plt.xscale("log")
plt.xlim(1, total_rows * 100)

plt.grid(axis="x", linestyle="--", alpha=0.2)
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
plt.text(bad_rows ** 0.5, 0, f"{bad_rows:,} ({bad_percentage:.2f}%)", ha="center", va="center", fontweight="bold", color="white", fontsize=10.5)
plt.text(clean_rows ** 0.5, 1, f"{clean_rows:,} ({clean_percentage:.2f}%)", ha="center", va="center", fontweight="bold", color="#12161f", fontsize=10.5)
plt.title(f"Data Quality Overview (Total Raw Flows: {total_rows:,})", fontsize=13, fontweight="bold", pad=15)
plt.xlabel("Number of Flows (Log Scale)")
plt.tight_layout()
plt.savefig("output/4_data_quality.png", dpi=150)
plt.close()