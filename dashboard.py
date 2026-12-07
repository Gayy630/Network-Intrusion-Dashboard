import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from models import OOP

config=OOP()
chart_files = [
    "output/1_label_distribution.png",
    "output/2_mean_comparison.png",
    "output/3_all_attacks.png",
    "output/4_data_quality.png",
]
plt.style.use("dark_background")
fig = plt.figure(figsize=(20, 14))
fig.patch.set_facecolor(config.bg_color)

fig.text(
    0.5, 0.96,
    "CIC-IDS2017 NETWORK INTRUSION DASHBOARD",
    ha="center", va="center", fontsize=24, fontweight="bold", color="#3ad5f4"
)
for i in range(len(chart_files)):
    plt.subplot(2, 2, i + 1)
    img = mpimg.imread(chart_files[i])
    plt.imshow(img)
    plt.axis("off")

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig("output/dashboard.png", dpi=150, facecolor=config.bg_color)
plt.close()