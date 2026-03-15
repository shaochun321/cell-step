from __future__ import annotations

import numpy as np
from cell_sphere_core.core.datatypes import CellState


def floor_forces(
    cells: CellState,
    floor_z: float = 0.0,
    k_floor: float = 4000.0,
    c_floor: float = 25.0,
) -> np.ndarray:
    f = np.zeros_like(cells.x)
    z = cells.x[:, 2]
    vz = cells.v[:, 2]
    penetration = floor_z - (z - cells.r)
    mask = penetration > 0.0
    if np.any(mask):
        f[mask, 2] += k_floor * penetration[mask] - c_floor * np.minimum(vz[mask], 0.0)
    return f
