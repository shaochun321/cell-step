from __future__ import annotations

import numpy as np

from scnd_sphere.core.datatypes import ShellObservation


FEATURE_NAMES = [
    "u_r",
    "v_r",
    "tangential_speed",
    "pressure",
    "shear",
    "div_u",
    "strain_energy",
    "d_pressure",
]



def _safe_standardize(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    mu = float(x.mean())
    sigma = float(x.std())
    if sigma <= 1e-9:
        return np.zeros_like(x)
    return (x - mu) / sigma



def feature_matrix(shell_obs: ShellObservation) -> tuple[np.ndarray, list[str]]:
    x = np.stack(
        [
            shell_obs.u_r,
            shell_obs.v_r,
            shell_obs.tangential_speed,
            shell_obs.pressure,
            shell_obs.shear,
            shell_obs.div_u,
            shell_obs.strain_energy,
            shell_obs.d_pressure,
        ],
        axis=1,
    )
    return x, FEATURE_NAMES.copy()



def current_from_observation(shell_obs: ShellObservation, feature_weights: dict[str, float], gain: float = 1.0, bias: float = 0.0) -> np.ndarray:
    x, names = feature_matrix(shell_obs)
    out = np.full(len(shell_obs.u_r), float(bias), dtype=float)
    for col, name in enumerate(names):
        w = float(feature_weights.get(name, 0.0))
        if abs(w) <= 1e-12:
            continue
        out += w * _safe_standardize(x[:, col])
    out = np.maximum(out, 0.0)
    return float(gain) * out
