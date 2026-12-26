"""Compare only the experiments whose energy figure covers all of the training."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open("results/experiments.csv") as f:
    rows = [r for r in csv.DictReader(f) if r["Category"] in ("Baseline", "Lightweight")]
rows.sort(key=lambda r: float(r["Energy (kWh)"]))
top = max(float(r["Energy (kWh)"]) for r in rows)
print(f"{'Model':20}{'Accuracy':>9}{'Wh':>8}{'Saved vs largest':>18}")
fig, ax = plt.subplots(figsize=(8, 4.6))
for r in rows:
    wh, acc = float(r["Energy (kWh)"]) * 1000, float(r["Accuracy (%)"])
    print(f"{r['Model']:20}{acc:8.1f}%{wh:8.1f}{1 - wh / 1000 / top:18.0%}")
    ax.scatter(wh, acc, s=70, color="#0b7f8a" if r["Category"] == "Lightweight" else "#2b5fd0")
    ax.annotate(r["Model"], (wh, acc), xytext=(8, {"MobileViT-S": -16, "ResNet50": -5}.get(r["Model"], 6)), textcoords="offset points", ha="right" if wh > 50 else "left")
ax.set(xlabel="Training energy (watt-hours)", ylabel="Accuracy (%)", ylim=(86, 98), xlim=(0, 64), title="Large models in blue, small models in teal")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("results/accuracy-vs-energy.png", dpi=160)
