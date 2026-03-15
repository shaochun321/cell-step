from __future__ import annotations

import numpy as np



def stack_bulk_features(
    u_r: np.ndarray,
    v_r: np.ndarray,
    tangential_speed: np.ndarray,
    pressure: np.ndarray,
    shear: np.ndarray,
    div_u: np.ndarray,
    strain_energy: np.ndarray,
) -> tuple[np.ndarray, list[str]]:
    names = [
        "u_r",
        "v_r",
        "tangential_speed",
        "pressure",
        "shear",
        "div_u",
        "strain_energy",
    ]
    x = np.stack(
        [u_r, v_r, tangential_speed, pressure, shear, div_u, strain_energy],
        axis=1,
    )
    return x, names
