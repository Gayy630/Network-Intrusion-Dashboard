import csv
import matplotlib.pyplot as plt
from models import OOP

config=OOP()
label_count={}

with open(config.clean_csv, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader: 
        label=row["label"]
        if label in label_count:
            label_count[label]=label_count[label]+1
        else:
            label_count[label]=1
label_list=[]
count_list=[]

for label in label_count:
    label_list.append(label)
    count_list.append(label_count[label])

plt.style.use("dark_background")
plt.figure(figsize=(11, 6))
plt.gcf().set_facecolor(config.bg_color)
plt.gca().set_facecolor(config.bg_color)

plt.bar(label_list, count_list,color=config.benign_color)
for i in range(len(count_list)):
    plt.text(i, count_list[i], f"{count_list[i]:,}", ha="center", va="bottom", fontsize=7.0, color="white")
plt.title("Label Distribution (Traffic Counts)")
plt.xlabel("Traffic Label")
plt.ylabel("Number of Flows")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("output/1_label_distribution.png")
plt.close()