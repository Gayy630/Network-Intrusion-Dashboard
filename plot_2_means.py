import csv
import numpy as np
import matplotlib.pyplot as plt
from models import OOP

config=OOP()
benign_row=[]
attack_row=[]
with open(config.clean_csv, "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        values=[]
        for col in config.feature:
            values.append(float(row[col]))
        if row["label"]=="benign":
            benign_row.append(values)
        else:
            attack_row.append(values)
benign_means=np.mean(np.array(benign_row), axis=0)
attack_means=np.mean(np.array(attack_row), axis=0)
x= np.arange(len(config.feature))
width=0.35
plt.style.use("dark_background")
plt.figure(figsize=(13, 6))
plt.gcf().set_facecolor(config.bg_color)
plt.gca().set_facecolor(config.bg_color)

plt.bar(x-width/2, benign_means, width, label="Benign", color=config.benign_color)
plt.bar(x+width/2 ,attack_means, width, label="Attack", color=config.attack_color)
plt.yscale("log")
plt.title("Mean Feature Comparison: Benign vs Attack")
plt.ylabel("Average Value (Log Scale)")
plt.xticks(x, config.feature, rotation=45, ha="right")
plt.legend()
plt.tight_layout()
plt.savefig("output/2_mean_comparison.png")
plt.close()