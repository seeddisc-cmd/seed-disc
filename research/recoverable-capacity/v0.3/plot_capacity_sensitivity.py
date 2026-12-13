#!/usr/bin/env python3
"""Rebuild the figure for the modeled finer scenario (requires matplotlib)."""

from dataclasses import replace
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from capacity_reproduce import COPIES, FIXTURES_MM, SCENARIOS, evaluate, shares_with_entry

finer = SCENARIOS[1]
base = evaluate(finer)
feature_samples = [10, 25, 35, 50, 75, 100]
entry_samples = [20, 28, 35, 44, 50]

def cells(feature):
    return evaluate(replace(finer, stroke_um=feature, gap_um=feature))['captions'][2]

def calendar(share_pct):
    return evaluate(finer, shares_with_entry(share_pct / 100))['sets']['calendar']

entry_w, entry_h = FIXTURES_MM['calendar'][0]
entry_step = 100 * COPIES[0] * entry_w * entry_h / base['area']
assert all(calendar(s) == min(int(s / entry_step), 2) for s in range(20, 51))
crossover_um = finer.readout_floors_mm[2] / 7 * 1000

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9.8, "axes.titlesize": 12,
    "axes.labelcolor": "#24354a", "axes.edgecolor": "#8392a1",
    "xtick.color": "#24354a", "ytick.color": "#24354a",
})
fig, (a, b) = plt.subplots(1, 2, figsize=(9.1, 3.38), layout="constrained")
for ax in (a,b):
    ax.spines[["right","top"]].set_visible(False)
    ax.grid(axis="y", color="#dbe3e8", linewidth=0.75)
    ax.set_axisbelow(True)

w = [x / 4 for x in range(40, 401)]
a.plot(w, [cells(x) for x in w], color="#176489", linewidth=2)
a.scatter(feature_samples, [cells(x) for x in feature_samples], s=29,
          color="#176489", edgecolor="white", linewidth=0.6, zorder=3)
a.axvline(crossover_um, color="#7c8995", linestyle="--", linewidth=0.85)
a.annotate("35 µm crossover", (crossover_um, 60000), xytext=(45, 62800),
           arrowprops={"arrowstyle":"-", "color":"#7c8995", "lw":0.85},
           fontsize=9.5, color="#24354a")
a.set(title="A   Finer marks reach a readout floor", xlabel="Stroke and gap minimum (µm)",
      ylabel="Nominal cells in extended tier", xlim=(6,103), ylim=(0,68000),
      xticks=[10,25,35,50,75,100], yticks=[0,15000,30000,45000,60000])
a.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))

b.step([20, entry_step, 2 * entry_step, 50], [0,1,2,2],
       where="post", color="#906026", linewidth=2)
b.scatter(entry_samples, [calendar(x) for x in entry_samples], s=29,
          color="#906026", edgecolor="white", linewidth=0.6, zorder=3)
b.axvline(2 * entry_step, color="#7c8995", linestyle="--", linewidth=0.85)
b.annotate(f"{2 * entry_step:.2f}% for two sets", (2 * entry_step, 1.88),
           xytext=(24, 1.55), arrowprops={"arrowstyle":"-", "color":"#7c8995", "lw":0.85},
           fontsize=9.5, color="#24354a")
b.set(title="B   Entry space limits complete sets", xlabel="Entry share of usable area (%)",
      ylabel="Calendar sets, area bound", xlim=(18.5,51.5), ylim=(-0.16,2.35),
      xticks=[20,28,35,44,50], yticks=[0,1,2])
fig.savefig(Path(__file__).with_name("capacity_sensitivity.png"), dpi=260, facecolor="white")
