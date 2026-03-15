from __future__ import annotations

import numpy as np



def semi_implicit_euler(x: np.ndarray, v: np.ndarray, a: np.ndarray, dt: float) -> tuple[np.ndarray, np.ndarray]:
    new_v = v + dt * a
    new_x = x + dt * new_v
    return new_x, new_v
