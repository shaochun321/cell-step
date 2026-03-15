from __future__ import annotations

import numpy as np
from cell_sphere_core.core.datatypes import CellState, NeighborGraph
from cell_sphere_core.aggregate.topology import EDGE_SURFACE_TANGENTIAL, EDGE_MIXED_SURFACE


def surface_tension_forces(
    cells: CellState,
    graph: NeighborGraph,
    tension_k: float = 15.0,
    target_shrink: float = 0.97,
    mixed_gain: float = 0.5,
) -> np.ndarray:
    """
    A simple cortical-tension model:
    surface tangential edges prefer to be slightly shorter than their initial rest length,
    which creates a contractile shell-like tendency without introducing a rigid shell.
    """
    x = cells.x
    f = np.zeros_like(x)

    for e_idx, (i, j) in enumerate(graph.edges):
        et = int(graph.edge_type[e_idx])
        if et not in (EDGE_SURFACE_TANGENTIAL, EDGE_MIXED_SURFACE):
            continue
        gain = 1.0 if et == EDGE_SURFACE_TANGENTIAL else mixed_gain
        dvec = x[j] - x[i]
        d = np.linalg.norm(dvec)
        if d < 1e-12:
            continue
        ehat = dvec / d
        target = float(graph.rest_length[e_idx]) * target_shrink
        mag = tension_k * gain * (d - target)
        fij = mag * ehat
        f[i] += fij
        f[j] -= fij
    return f
