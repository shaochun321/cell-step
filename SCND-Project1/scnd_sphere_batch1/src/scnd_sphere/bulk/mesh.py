from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree



def knn_edges(points: np.ndarray, k: int = 8) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    tree = cKDTree(points)
    _, idxs = tree.query(points, k=min(k + 1, len(points)))
    edges: set[tuple[int, int]] = set()
    out_i: list[int] = []
    out_j: list[int] = []
    out_rest: list[float] = []
    for i, neigh in enumerate(np.atleast_2d(idxs)):
        for j in neigh[1:]:
            a, b = sorted((int(i), int(j)))
            if a == b or (a, b) in edges:
                continue
            edges.add((a, b))
            out_i.append(a)
            out_j.append(b)
            out_rest.append(float(np.linalg.norm(points[a] - points[b])))
    return (
        np.asarray(out_i, dtype=np.int64),
        np.asarray(out_j, dtype=np.int64),
        np.asarray(out_rest, dtype=float),
    )
