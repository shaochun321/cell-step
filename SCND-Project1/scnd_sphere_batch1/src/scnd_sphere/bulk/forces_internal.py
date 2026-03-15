from __future__ import annotations

import numpy as np



def spring_forces(x: np.ndarray, edge_i: np.ndarray, edge_j: np.ndarray, rest_length: np.ndarray, stiffness: float) -> tuple[np.ndarray, np.ndarray]:
    forces = np.zeros_like(x)
    d = x[edge_i] - x[edge_j]
    dist = np.linalg.norm(d, axis=1)
    safe_dist = np.where(dist > 1e-12, dist, 1.0)
    direction = d / safe_dist[:, None]
    extension = dist - rest_length
    f = -stiffness * extension[:, None] * direction
    np.add.at(forces, edge_i, f)
    np.add.at(forces, edge_j, -f)
    strain = extension / np.where(rest_length > 1e-12, rest_length, 1.0)
    return forces, strain



def boundary_forces(x: np.ndarray, radius: float, shell_stiffness: float, margin: float) -> np.ndarray:
    forces = np.zeros_like(x)
    norms = np.linalg.norm(x, axis=1)
    allowed = radius - margin
    penetration = norms - allowed
    mask = penetration > 0.0
    if np.any(mask):
        direction = x[mask] / np.where(norms[mask][:, None] > 1e-12, norms[mask][:, None], 1.0)
        forces[mask] += -shell_stiffness * penetration[mask][:, None] * direction
    return forces



def damping_forces(v: np.ndarray, damping: float) -> np.ndarray:
    return -damping * v
