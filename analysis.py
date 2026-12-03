"""
Load the simulated event log into SQLite, run the KPI queries in sql/kpis.sql,
save each result to outputs/*.csv and draw three plain charts.

Run:  python data/generate_events.py && python analysis.py
"""
import sqlite3
from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
STEPS = ["option_chain_view", "builder_open", "leg_added", "payoff_viewed", "order_review", "order_placed"]

con = sqlite3.connect(":memory:")
pd.read_csv(ROOT / "data/users.csv").to_sql("users", con, index=False)
pd.read_csv(ROOT / "data/events.csv").to_sql("events", con, index=False)

# split the SQL file on "-- name:" markers
sql = (ROOT / "sql/kpis.sql").read_text()
results = {}
for block in sql.split("-- name:")[1:]:
    name, query = block.split("\n", 1)
    name = name.strip()
    results[name] = pd.read_sql(query, con)
    results[name].to_csv(OUT / f"{name}.csv", index=False)
    print(f"\n== {name} ==\n{results[name].to_string(index=False)}")

# Chart 1: overall funnel
f = results["funnel_overall"].set_index("event_name").loc[STEPS]
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(f.index[::-1], f["sessions"][::-1], color="#4a4a4a")
for i, (s, p) in enumerate(zip(f["sessions"][::-1], f["of_top_pct"][::-1])):
    ax.text(s, i, f"  {s:,} ({p}%)", va="center", fontsize=9)
ax.set_xlabel("Sessions"); ax.set_title("Strategy Builder funnel (simulated data)")
ax.set_xlim(0, f["sessions"].max() * 1.25)
fig.tight_layout(); fig.savefig(OUT / "funnel_overall.png", dpi=150); plt.close(fig)

# Chart 2: step conversion by segment
seg = results["funnel_by_segment"].pivot(index="event_name", columns="segment", values="sessions").loc[STEPS]
conv = (seg / seg.shift(1) * 100).iloc[1:]
fig, ax = plt.subplots(figsize=(8, 4))
conv.plot(kind="bar", ax=ax, color=["#222222", "#777777", "#bbbbbb"], width=0.8)
ax.set_ylabel("Step conversion (%)"); ax.set_xlabel("")
ax.legend(title="", ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.12), frameon=False)
ax.set_title("Step-to-step conversion by trader segment (simulated data)")
ax.set_xticklabels([s.replace("_", " ") for s in conv.index], rotation=0, fontsize=8)
fig.tight_layout(); fig.savefig(OUT / "conversion_by_segment.png", dpi=150); plt.close(fig)

# Chart 3: margin timing
m = results["margin_timing"].pivot(index="segment", columns="margin_timing", values="review_to_order_pct")
fig, ax = plt.subplots(figsize=(7, 3.5))
m.plot(kind="bar", ax=ax, color=["#333333", "#aaaaaa"], width=0.7)
ax.set_ylabel("Review -> order (%)"); ax.set_xlabel("")
ax.set_title("Order completion when margin is seen late (simulated data)")
ax.set_xticklabels(m.index, rotation=0)
fig.tight_layout(); fig.savefig(OUT / "margin_timing.png", dpi=150); plt.close(fig)
print("\nSaved CSVs and charts to outputs/")
