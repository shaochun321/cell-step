from __future__ import annotations

import numpy as np
from scipy.spatial import ConvexHull
from cell_sphere_core.core.datatypes import CellState


def convex_hull_volume(x: np.ndarray) -> float:
    try:
        return float(ConvexHull(x).volume)
    except Exception:
        return float('nan')


def volume_pressure_forces(
    cells: CellState,
    target_volume: float,
    pressure_k: float = 1200.0,
    surface_only: bool = True,
    max_delta_ratio: float = 0.15,
) -> tuple[np.ndarray, float, float]:
    """
    A simple hydrostatic-like pressure term.
    If current volume is below target, it pushes outward.
    If current volume is above target, it pushes inward.
    Forces are distributed mainly to surface cells using radial directions from COM.
    """
    x = cells.x
    current_volume = convex_hull_volume(x)
    f = np.zeros_like(x)
    if not np.isfinite(current_volume) or target_volume <= 0:
        return f, current_volume, 0.0

    delta_ratio = (target_volume - current_volume) / target_volume
    delta_ratio = float(np.clip(delta_ratio, -max_delta_ratio, max_delta_ratio))
    if abs(delta_ratio) < 1e-12:
        return f, current_volume, delta_ratio

    com = np.mean(x, axis=0)
    mask = cells.is_surface if surface_only and np.any(cells.is_surface) else np.ones(len(x), dtype=bool)
    idx = np.where(mask)[0]
    if len(idx) == 0:
        return f, current_volume, delta_ratio

    dirs = x[idx] - com[None, :]
    norms = np.linalg.norm(dirs, axis=1, keepdims=True)
    norms = np.maximum(norms, 1e-12)
    dirs = dirs / norms

    # Scale with approximate surface load sharing
    mag = pressure_k * delta_ratio / max(1, len(idx))
    f[idx] += mag * dirs
    return f, current_volume, delta_ratio
