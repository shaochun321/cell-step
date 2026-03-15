from __future__ import annotations

import numpy as np
from cell_sphere_core.core.datatypes import CellState, NeighborGraph
from cell_sphere_core.aggregate.topology import (
    EDGE_BULK,
    EDGE_SURFACE_RADIAL,
    EDGE_SURFACE_TANGENTIAL,
    EDGE_MIXED_SURFACE,
)


def spring_damper_forces(
    cells: CellState,
    graph: NeighborGraph,
    k_bulk: float,
    c_bulk: float,
    surface_radial_gain: float = 1.15,
    surface_tangential_gain: float = 1.8,
    mixed_surface_gain: float = 1.35,
) -> np.ndarray:
    x = cells.x
    v = cells.v
    f = np.zeros_like(x)

    for e_idx, (i, j) in enumerate(graph.edges):
        dvec = x[j] - x[i]
        d = np.linalg.norm(dvec)
        if d < 1e-12:
            continue
        ehat = dvec / d
        rel_v = np.dot(v[j] - v[i], ehat)

        edge_type = int(graph.edge_type[e_idx])
        gain = 1.0
        if edge_type == EDGE_SURFACE_RADIAL:
            gain = surface_radial_gain
        elif edge_type == EDGE_SURFACE_TANGENTIAL:
            gain = surface_tangential_gain
        elif edge_type == EDGE_MIXED_SURFACE:
            gain = mixed_surface_gain

        k = k_bulk * gain
        c = c_bulk * gain
        rest = float(graph.rest_length[e_idx])
        mag = k * (d - rest) + c * rel_v
        fij = mag * ehat
        f[i] += fij
        f[j] -= fij

    return f
