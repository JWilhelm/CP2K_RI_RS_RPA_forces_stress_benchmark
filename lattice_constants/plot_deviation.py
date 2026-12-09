"""Deviation of the RPA lattice parameters (cell optimisation) from experiment without zero-point and thermal expansion."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "mathtext.fontset": "custom",
                     "mathtext.it": "Liberation Sans:italic", "mathtext.rm": "Liberation Sans"})
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
rows = [r for r in csv.DictReader(open("converged_crystals.csv")) if r["deviation_percent"] not in ("", "-")]
rows.sort(key=lambda r: float(r["deviation_percent"]))
labels = [r["crystal"].replace("_", " ").translate(SUB).replace("black p", "black P").replace("h bn", "h-BN")
          .replace("PbO litharge", "PbO") + ("" if r["label"] == "a" else f"  ({r['label']})") for r in rows]
dev = [float(r["deviation_percent"]) for r in rows]
mad = sum(abs(d) for d in dev) / len(dev)
fig, ax = plt.subplots(figsize=(6.5, 8.5))
y = range(len(dev))
ax.barh(y, dev, color="#3b6ea8", height=0.7)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=7)
ax.set_ylim(-0.7, len(dev) - 0.3)
ax.axvline(0, color="black", lw=0.8)
ax.xaxis.set_major_locator(MultipleLocator(1))
ax.xaxis.set_minor_locator(MultipleLocator(0.2))
ax.grid(axis="x", which="major", color="0.85", lw=0.6)
ax.set_axisbelow(True)
ax.set_xlabel("RPA lattice parameter − experiment (%)")
ax.text(0.03, 0.97, f"{len(dev)} lattice parameters of {len(set(r['crystal'] for r in rows))} crystals\n"
        f"mean absolute deviation {mad:.2f} %", transform=ax.transAxes, va="top", ha="left",
        bbox=dict(boxstyle="square", fc="white", ec="black", lw=0.8))
fig.tight_layout()
fig.savefig("rpa_lattice_constants_vs_experiment.png", dpi=200)
print(len(dev), round(mad, 2), min(dev), max(dev))
