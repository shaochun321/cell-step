from __future__ import annotations

import numpy as np

from scnd_sphere.bulk.forces_noninertial import effective_acceleration



def test_effective_acceleration_reduces_to_gravity_minus_linear_accel() -> None:
    r = np.array([[0.1, 0.0, 0.0]], dtype=float)
    v = np.zeros_like(r)
    g = np.array([0.0, 0.0, -9.81])
    a = np.array([1.0, 2.0, 3.0])
    w = np.zeros(3)
    alpha = np.zeros(3)
    acc = effective_acceleration(r, v, g, a, w, alpha)
    assert np.allclose(acc[0], g - a)
