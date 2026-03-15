from __future__ import annotations

import numpy as np



def temporal_pool(x: np.ndarray, window: int) -> np.ndarray:
    if window <= 1:
        return x.copy()
    n = len(x) // window
    if n == 0:
        return x.mean(axis=0, keepdims=True)
    trimmed = x[: n * window]
    return trimmed.reshape(n, window, *x.shape[1:]).mean(axis=1)
