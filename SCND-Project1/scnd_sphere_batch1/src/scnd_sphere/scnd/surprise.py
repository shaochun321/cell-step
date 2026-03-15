from __future__ import annotations

import numpy as np



def gaussian_kl(mu_post: np.ndarray, mu_pred: np.ndarray, sigma2: float = 1.0) -> float:
    diff = np.asarray(mu_post) - np.asarray(mu_pred)
    return float(0.5 * np.sum(diff * diff) / max(float(sigma2), 1e-12))
