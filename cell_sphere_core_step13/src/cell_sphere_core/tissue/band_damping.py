from __future__ import annotations

import numpy as np

from cell_sphere_core.core.datatypes import CellState, TissueReference



def band_viscous_damping_forces(
    cells: CellState,
    tissue_reference: TissueReference,
    damping_scale_by_cell: np.ndarray,
    base_damping_c: float = 5.0,
) -> np.ndarray:
    """
    Apply internal viscous damping within each radial band.

    Each cell is damped relative to the mean velocity of its own radial band,
    so the force mostly suppresses internal sloshing instead of damping whole-body
    translation of the aggregate.
    """
    if base_damping_c <= 0.0:
        return np.zeros_like(cells.x)

    v = cells.v
    band_index = tissue_reference.radial_band_index
    num_bands = tissue_reference.num_radial_bands
    f = np.zeros_like(v)

    for b in range(num_bands):
        mask = band_index == b
        if not np.any(mask):
            continue
        band_mean_v = np.mean(v[mask], axis=0, keepdims=True)
        rel_v = v[mask] - band_mean_v
        coeff = (base_damping_c * damping_scale_by_cell[mask])[:, None]
        f[mask] = -coeff * rel_v

    return f
