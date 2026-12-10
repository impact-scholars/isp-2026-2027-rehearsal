import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(0)
rewards = (rng.random(100) < 0.7).astype(float)

fig, ax = plt.subplots(figsize=(6, 3.5))
for alpha in (0.05, 0.2, 0.6):
    v, values = 0.0, []
    for r in rewards:
        values.append(v)
        v += alpha * (r - v)
    ax.plot(values, label=f"α = {alpha}")
ax.axhline(0.7, color="grey", linestyle="--", linewidth=1)
ax.set_xlabel("trial")
ax.set_ylabel("V")
ax.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1))
fig.tight_layout()
fig.savefig("learning-curves.png", dpi=200)
