from __future__ import annotations

import numpy as np



def effective_acceleration(
    r: np.ndarray,
    v_rel: np.ndarray,
    gravity_body: np.ndarray,
    linear_accel_body: np.ndarray,
    angular_velocity_body: np.ndarray,
    angular_accel_body: np.ndarray,
) -> np.ndarray:
    gravity_body = np.asarray(gravity_body, dtype=float)
    linear_accel_body = np.asarray(linear_accel_body, dtype=float)
    angular_velocity_body = np.asarray(angular_velocity_body, dtype=float)
    angular_accel_body = np.asarray(angular_accel_body, dtype=float)

    euler_term = np.cross(angular_accel_body, r)
    centrifugal_term = np.cross(angular_velocity_body, np.cross(angular_velocity_body, r))
    coriolis_term = 2.0 * np.cross(angular_velocity_body, v_rel)
    return gravity_body - linear_accel_body - euler_term - centrifugal_term - coriolis_term



def effective_force(
    mass: np.ndarray,
    r: np.ndarray,
    v_rel: np.ndarray,
    gravity_body: np.ndarray,
    linear_accel_body: np.ndarray,
    angular_velocity_body: np.ndarray,
    angular_accel_body: np.ndarray,
) -> np.ndarray:
    return mass[:, None] * effective_acceleration(
        r=r,
        v_rel=v_rel,
        gravity_body=gravity_body,
        linear_accel_body=linear_accel_body,
        angular_velocity_body=angular_velocity_body,
        angular_accel_body=angular_accel_body,
    )
