from __future__ import annotations

import numpy as np
from scipy.special import sph_harm_y

from scnd_sphere.core.datatypes import ShellObservation



def spherical_mode_energies(values: np.ndarray, theta: np.ndarray, phi: np.ndarray, l_max: int = 4) -> dict[int, float]:
    values = np.asarray(values, dtype=float)
    values = values - values.mean()
    weights = np.full_like(values, 4.0 * np.pi / max(len(values), 1), dtype=float)
    energies: dict[int, float] = {}
    for l in range(l_max + 1):
        e = 0.0
        for m in range(-l, l + 1):
            y = sph_harm_y(l, m, phi, theta)
            coeff = np.sum(weights * values * np.conjugate(y))
            e += float(np.abs(coeff) ** 2)
        energies[l] = e
    return energies



def normalized_mode_scores(energies: dict[int, float]) -> dict[str, float]:
    total = float(sum(energies.values())) + 1e-12
    return {f"l{l}_score": float(e / total) for l, e in energies.items()}



def antipodal_correlation(values: np.ndarray, unit_xyz: np.ndarray) -> float:
    x = values - values.mean()
    if len(values) < 4:
        return 0.0
    dots = unit_xyz @ unit_xyz.T
    np.fill_diagonal(dots, -np.inf)
    pair_idx = np.argmax(-dots, axis=1)
    y = x[pair_idx]
    denom = float(np.linalg.norm(x) * np.linalg.norm(y))
    if denom <= 1e-12:
        return 0.0
    return float(np.dot(x, y) / denom)



def summarize_shell_modes(shell_obs: ShellObservation, l_max: int = 4) -> dict[str, float]:
    p_energies = spherical_mode_energies(shell_obs.pressure, shell_obs.theta, shell_obs.phi, l_max=l_max)
    ur_energies = spherical_mode_energies(shell_obs.u_r, shell_obs.theta, shell_obs.phi, l_max=l_max)
    p_scores = normalized_mode_scores(p_energies)
    ur_scores = normalized_mode_scores(ur_energies)
    tangential_ratio = float(
        np.mean(shell_obs.tangential_speed * shell_obs.tangential_speed)
        / (
            np.mean(shell_obs.tangential_speed * shell_obs.tangential_speed)
            + np.mean(shell_obs.v_r * shell_obs.v_r)
            + 1e-12
        )
    )
    out = {
        "pressure_dipole": p_scores.get("l1_score", 0.0),
        "pressure_quadrupole": p_scores.get("l2_score", 0.0),
        "ur_dipole": ur_scores.get("l1_score", 0.0),
        "ur_quadrupole": ur_scores.get("l2_score", 0.0),
        "tangential_ratio": tangential_ratio,
        "pressure_antipodal_corr": antipodal_correlation(shell_obs.pressure, shell_obs.unit_xyz),
        "ur_antipodal_corr": antipodal_correlation(shell_obs.u_r, shell_obs.unit_xyz),
    }
    return out



def summarize_all_shells(shell_obs_list: list[ShellObservation], l_max: int = 4) -> list[dict[str, float]]:
    return [summarize_shell_modes(obs, l_max=l_max) for obs in shell_obs_list]
