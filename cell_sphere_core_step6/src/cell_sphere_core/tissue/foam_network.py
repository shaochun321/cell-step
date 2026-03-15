from __future__ import annotations

import numpy as np

from cell_sphere_core.core.datatypes import CellState, NeighborGraph, TissueReference


def _safe_normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    if n < 1e-12:
        return np.zeros_like(v)
    return v / n


def _compute_current_band_means(rho: np.ndarray, band_index: np.ndarray, num_bands: int) -> np.ndarray:
    means = np.zeros(num_bands, dtype=np.float64)
    for b in range(num_bands):
        mask = band_index == b
        if np.any(mask):
            means[b] = float(np.mean(rho[mask]))
    return means


def foam_network_forces(
    cells: CellState,
    graph: NeighborGraph,
    tissue_reference: TissueReference,
    local_pressure_k: float = 90.0,
    shell_curvature_k: float = 55.0,
    shell_radial_k: float = 65.0,
    bulk_radial_k: float = 14.0,
    band_interface_k: float = 24.0,
    local_pressure_clip: float = 0.22,
    preserve_com: bool = True,
) -> np.ndarray:
    x = cells.x
    n = len(x)
    f = np.zeros_like(x)
    com = np.mean(x, axis=0)
    rho = np.linalg.norm(x - com[None, :], axis=1)

    shell_mask = cells.is_surface
    band_index = tissue_reference.radial_band_index
    num_bands = tissue_reference.num_radial_bands
    band_means_current = _compute_current_band_means(rho, band_index, num_bands)
    band_means_rest = tissue_reference.radial_band_mean_rest_radius

    rest_outer = float(np.max(band_means_rest)) if len(band_means_rest) else 1.0
    if rest_outer <= 1e-12:
        rest_outer = 1.0

    for i in range(n):
        nbrs = tissue_reference.neighbor_list[i]
        if not nbrs:
            continue
        local_centroid = np.mean(x[nbrs], axis=0)
        axis = x[i] - local_centroid
        axis_hat = _safe_normalize(axis)
        if np.allclose(axis_hat, 0.0):
            continue
        current_mean = float(np.mean(np.linalg.norm(x[nbrs] - x[i], axis=1)))
        rest_mean = float(tissue_reference.rest_mean_edge_length[i])
        if rest_mean <= 1e-12:
            continue
        delta = np.clip((rest_mean - current_mean) / rest_mean, -local_pressure_clip, local_pressure_clip)
        f[i] += local_pressure_k * delta * axis_hat

    surface_ids = np.where(shell_mask)[0]
    for i in surface_ids:
        surface_nbrs = tissue_reference.surface_neighbor_list[i]
        if len(surface_nbrs) < 2:
            continue
        shell_centroid = np.mean(x[surface_nbrs], axis=0)
        normal = _safe_normalize(x[i] - com)
        if np.allclose(normal, 0.0):
            continue
        lap = shell_centroid - x[i]
        radial_lap = float(np.dot(lap, normal))
        f[i] += shell_curvature_k * radial_lap * normal

    for i in range(n):
        normal = _safe_normalize(x[i] - com)
        if np.allclose(normal, 0.0):
            continue
        b = int(band_index[i])
        target_rho = band_means_current[b] + float(tissue_reference.radial_band_rest_offset[i])
        delta = rho[i] - target_rho
        rest_scale = band_means_rest[b] / rest_outer
        band_k = bulk_radial_k + (shell_radial_k - bulk_radial_k) * (rest_scale ** 1.5)
        f[i] += -band_k * delta * normal

    if num_bands >= 2 and band_interface_k > 0.0:
        for b in range(num_bands - 1):
            current_gap = band_means_current[b + 1] - band_means_current[b]
            rest_gap = band_means_rest[b + 1] - band_means_rest[b]
            delta_gap = current_gap - rest_gap
            if abs(delta_gap) < 1e-12:
                continue
            inner_mask = band_index == b
            outer_mask = band_index == (b + 1)
            if not np.any(inner_mask) or not np.any(outer_mask):
                continue
            inner_weight = 1.0 / max(int(np.sum(inner_mask)), 1)
            outer_weight = 1.0 / max(int(np.sum(outer_mask)), 1)
            for i in np.where(inner_mask)[0]:
                normal = _safe_normalize(x[i] - com)
                if np.allclose(normal, 0.0):
                    continue
                f[i] += band_interface_k * delta_gap * inner_weight * normal
            for i in np.where(outer_mask)[0]:
                normal = _safe_normalize(x[i] - com)
                if np.allclose(normal, 0.0):
                    continue
                f[i] += -band_interface_k * delta_gap * outer_weight * normal

    if preserve_com:
        f -= np.mean(f, axis=0, keepdims=True)
    return f
