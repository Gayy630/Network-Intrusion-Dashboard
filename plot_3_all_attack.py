import csv
import matplotlib.pyplot as plt
from models import OOP

config=OOP()
attack_counts={}
with open(config.clean_csv, "r", encoding="utf-8", newline="") as f:
    reader= csv.DictReader(f)
    for row in reader:
        label=row["label"]
        if label !="benign":
            if label in attack_counts:
                attack_counts[label]=attack_counts[label]+1
            else:
                attack_counts[label]=1
names=[]
counts=[]
for label in attack_counts:
    names.append(label)
    counts.append(attack_counts[label])
plt.style.use("dark_background")
plt.figure(figsize=(13, 6))
plt.gcf().set_facecolor(config.bg_color)
plt.gca().set_facecolor(config.bg_color)

plt.bar(names, counts, color=config.attack_color)
plt.yscale("log")
for i in range(len(counts)):
    plt.text(i, counts[i] * 1.15, f"{counts[i]:,}", ha="center", fontsize=8, color="white")
    
plt.title("All Attack Types Distribution (Excluding Benign)")
plt.xlabel("Traffic Label")
plt.ylabel("Number of Flows (Log Scale)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("output/3_all_attacks.png")
plt.close()