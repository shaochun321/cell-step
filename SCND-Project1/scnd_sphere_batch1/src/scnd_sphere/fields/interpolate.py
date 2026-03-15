from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree



def kernel_interpolate(
    src_xyz: np.ndarray,
    src_values: np.ndarray,
    dst_xyz: np.ndarray,
    k: int = 12,
    sigma: float | None = None,
) -> np.ndarray:
    if src_values.ndim == 1:
        src_values = src_values[:, None]
    tree = cKDTree(src_xyz)
    k_eff = max(1, min(k, len(src_xyz)))
    dists, idxs = tree.query(dst_xyz, k=k_eff)
    dists = np.atleast_2d(dists)
    idxs = np.atleast_2d(idxs)
    if sigma is None:
        positive = dists[dists > 1e-12]
        sigma = float(np.median(positive)) if positive.size else 1.0
    sigma = max(float(sigma), 1e-9)
    weights = np.exp(-(dists * dists) / (2.0 * sigma * sigma))
    exact = dists <= 1e-12
    if np.any(exact):
        weights[exact] = 1.0
        row_has_exact = exact.any(axis=1)
        for i, has in enumerate(row_has_exact):
            if has:
                weights[i, ~exact[i]] = 0.0
    weights = weights / np.maximum(weights.sum(axis=1, keepdims=True), 1e-12)
    gathered = src_values[idxs]
    out = np.einsum("qk,qkf->qf", weights, gathered)
    return out
