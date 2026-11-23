from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
out = Path("output")
out.mkdir(exist_ok=True)
from sklearn.datasets import make_blobs

x, labels = make_blobs(n_samples=160, n_features=15, random_state=42)
df = pd.DataFrame(x)
df["cell_type"] = labels
if len(sys.argv) > 1:
    df = pd.read_csv(sys.argv[1])
df.describe(include="all").to_csv(out / "summary.csv")
from sklearn.preprocessing import StandardScaler

features = df.drop(
    columns=["cell_type", "target_class", "price", "species"], errors="ignore"
)
features = pd.get_dummies(features).astype(float)
z = StandardScaler().fit_transform(features.fillna(features.median()))
from sklearn.manifold import TSNE

for d in (2, 3):
    coords = TSNE(
        n_components=d, random_state=42, perplexity=min(30, len(df) - 1)
    ).fit_transform(z)
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d" if d == 3 else None)
    for label in df.cell_type.unique():
        ax.scatter(*coords[df.cell_type == label].T, label=label, s=9)
    ax.legend()
    fig.savefig(out / f"projection-{d}.png")
    pd.DataFrame(coords).to_csv(out / f"embedding-{d}.csv", index=False)
df.to_csv(out / "results.csv", index=False)
plt.savefig(out / "chart.png", bbox_inches="tight")
