from __future__ import annotations

import math

import numpy as np



def fibonacci_sphere_points(n: int, radius: float) -> np.ndarray:
    idx = np.arange(n, dtype=float) + 0.5
    phi = np.arccos(1.0 - 2.0 * idx / n)
    theta = math.pi * (1.0 + 5.0**0.5) * idx
    x = radius * np.cos(theta) * np.sin(phi)
    y = radius * np.sin(theta) * np.sin(phi)
    z = radius * np.cos(phi)
    return np.stack([x, y, z], axis=1)



def layered_volume_points(radius: float, radial_layers: int, base_points_per_layer: int, include_center: bool = True) -> np.ndarray:
    """Toy volume lattice built from concentric shells.

    This is not a true tetrahedral volume mesh. It is a practical first batch lattice that keeps the code simple.
    """
    shells: list[np.ndarray] = []
    if include_center:
        shells.append(np.zeros((1, 3), dtype=float))

    for layer in range(1, radial_layers + 1):
        frac = layer / radial_layers
        r = radius * frac
        n = max(12, int(round(base_points_per_layer * (0.30 + 1.8 * frac * frac))))
        shells.append(fibonacci_sphere_points(n, r))
    return np.concatenate(shells, axis=0)
