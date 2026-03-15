from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree
from cell_sphere_core.core.datatypes import CellState, NeighborGraph


def contact_repulsion_forces(
    cells: CellState,
    graph: NeighborGraph,
    repulsion_k: float = 700.0,
    search_factor: float = 1.0,
) -> np.ndarray:
    x = cells.x
    r = cells.r
    n = x.shape[0]
    tree = cKDTree(x)
    search_r = float(search_factor * 2.0 * np.max(r))
    pairs = tree.query_pairs(search_r)

    edge_set = {tuple(edge) for edge in graph.edges.tolist()}
    f = np.zeros_like(x)
    for i, j in pairs:
        a, b = (i, j) if i < j else (j, i)
        if (a, b) in edge_set:
            continue
        dvec = x[j] - x[i]
        d = np.linalg.norm(dvec)
        min_dist = float(r[i] + r[j])
        if d < 1e-12 or d >= min_dist:
            continue
        overlap = min_dist - d
        ehat = dvec / d
        fij = repulsion_k * overlap * ehat
        f[i] -= fij
        f[j] += fij
    return f
