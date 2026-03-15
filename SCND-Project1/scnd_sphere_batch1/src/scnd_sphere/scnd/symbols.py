from __future__ import annotations

import numpy as np



def nearest_code(x: np.ndarray, codebook: np.ndarray) -> tuple[int, float]:
    dists = np.linalg.norm(codebook - x[None, :], axis=1)
    idx = int(np.argmin(dists))
    return idx, float(dists[idx])
