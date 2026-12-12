import csv, os
from models import OOP

config = OOP()
counts = {}
with open(config.clean_csv, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        counts[r["label"]] = counts.get(r["label"], 0) + 1

clean = sum(counts.values())
benign = counts.get("benign", 0)
attack = clean - benign
dropped = 2867

nan = inf = 0
if os.path.exists("output/data_anomalies.csv"):
    with open("output/data_anomalies.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            nan += "NaN" in r["error_type"]
            inf += "Infinity" in r["error_type"]

rows_html = "".join(
    f"<tr><td>{k}</td><td>{v:,}</td><td>{v/(clean or 1)*100:.2f}%</td></tr>"
    for k, v in sorted(counts.items(), key=lambda x: -x[1])
)

charts = [
    ("Traffic by label", "1_label_distribution.png"),
    ("Benign vs Attack", "2_mean_comparison.png"),
    ("Attack categories", "3_all_attacks.png"),
    ("Data quality", "4_data_quality.png"),
]
charts_html = "".join(
    f'<div class="card"><h3>{t}</h3><img src="{img}" onclick="z.src=this.src;d.showModal()"></div>'
    for t, img in charts
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Network Flow Security Overview</title>
<style>
  body {{ font-family: system-ui, sans-serif; margin: 0; background: #f1f5f9; color: #0f172a; }}
  .hero {{ background: #0d212d; color: #fff; padding: 36px 48px; }}
  .wrap {{ max-width: 1200px; margin: auto; padding: 28px 48px; }}
  .grid4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }}
  .grid2 {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 20px; }}
  .kpi {{ font-size: 28px; font-weight: 700; margin: 6px 0; }}
  .alert {{ background: #fdf6e7; border-left: 4px solid #b45309; padding: 14px 18px; margin: 22px 0; border-radius: 6px; color: #78350f; }}
  .card img {{ width: 100%; border-radius: 6px; cursor: zoom-in; }}
  table {{ width: 100%; border-collapse: collapse; }}
  th, td {{ padding: 10px; border-bottom: 1px solid #e2e8f0; text-align: right; }}
  th:first-child, td:first-child {{ text-align: left; }}
  dialog {{ border: none; padding: 0; background: transparent; max-width: 92vw; margin: auto; }}
  dialog::backdrop {{ background: rgba(15, 23, 42, .85); }}
  dialog img {{ width: 100%; border-radius: 8px; display: block; }}
</style>
</head>
<body>
  <div class="hero">
    <h1>Network Flow Security Overview</h1>
    <p>Descriptive summary of labeled CIC-IDS2017 network-flow records.</p>
  </div>
  <div class="wrap">
    <div class="grid4">
      <div class="card"><div>Clean flows</div><div class="kpi">{clean:,}</div><div>Out of {clean+dropped:,} raw</div></div>
      <div class="card"><div>Benign flows</div><div class="kpi">{benign:,}</div><div>{benign/(clean or 1)*100:.1f}% of clean</div></div>
      <div class="card"><div>Attack flows</div><div class="kpi">{attack:,}</div><div>{attack/(clean or 1)*100:.1f}% of clean</div></div>
      <div class="card"><div>Rows excluded</div><div class="kpi">{dropped:,}</div><div>NaN / Infinity values</div></div>
    </div>
    <div class="alert"><b>Data quality:</b> {nan+inf:,} anomaly cells ({nan:,} NaN, {inf:,} Infinity). See <code>data_quality_anomalies.csv</code>.</div>
    <h2>Charts <small style="font-weight:400;color:#64748b">(click to zoom)</small></h2>
    <div class="grid2">{charts_html}</div>
    <h2>Traffic Summary</h2>
    <div class="card"><table><tr><th>Label</th><th>Flows</th><th>Share</th></tr>{rows_html}</table></div>
  </div>
  <dialog id="d" onclick="this.close()"><img id="z"></dialog>
</body>
</html>"""

with open("output/dashboard.html", "w", encoding="utf-8") as f:
    f.write(html)
