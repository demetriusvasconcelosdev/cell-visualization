import numpy as np
import pandas as pd


def load(paths):
    rng = np.random.default_rng(42)

    from sklearn.datasets import make_blobs

    x, labels = make_blobs(n_samples=160, n_features=15, random_state=42)
    df = pd.DataFrame(x)
    df["cell_type"] = labels
    if paths:
        df = pd.read_csv(paths[0])

    return (df,)
