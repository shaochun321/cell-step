from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from cell_sphere_core.core.datatypes import CellState, TissueReference
from cell_sphere_core.tissue.local_volume import compute_local_volume_density_proxies


@dataclass(frozen=True)
class MechanicalSensorSnapshot:
    global_accel_norm: float
    global_contact_ratio: float
    band_compression: np.ndarray
    band_sag: np.ndarray
    band_radial_speed: np.ndarray
    band_tangential_speed: np.ndarray
    band_force_density: np.ndarray
    band_contact_ratio: np.ndarray

    def to_dict(self) -> dict:
        return {
            "global_accel_norm": float(self.global_accel_norm),
            "global_contact_ratio": float(self.global_contact_ratio),
            "band_compression": self.band_compression.tolist(),
            "band_sag": self.band_sag.tolist(),
            "band_radial_speed": self.band_radial_speed.tolist(),
            "band_tangential_speed": self.band_tangential_speed.tolist(),
            "band_force_density": self.band_force_density.tolist(),
            "band_contact_ratio": self.band_contact_ratio.tolist(),
        }


def _band_mean(values: np.ndarray, band_index: np.ndarray, num_bands: int) -> np.ndarray:
    sums = np.bincount(band_index, weights=values, minlength=num_bands).astype(np.float64)
    counts = np.bincount(band_index, minlength=num_bands).astype(np.float64)
    out = np.zeros(num_bands, dtype=np.float64)
    mask = counts > 0
    out[mask] = sums[mask] / counts[mask]
    return out


def sample_mechanical_sensors(
    cells: CellState,
    tissue_reference: TissueReference,
    total_forces: np.ndarray,
    *,
    floor_z: float = 0.0,
) -> MechanicalSensorSnapshot:
    num_bands = int(tissue_reference.num_radial_bands)
    band_index = tissue_reference.radial_band_index.astype(np.int64)

    current_local_volume, _ = compute_local_volume_density_proxies(
        cells.x,
        tissue_reference.neighbor_list,
        flat_neighbor_index=tissue_reference.neighbor_flat_index,
        flat_neighbor_owner=tissue_reference.neighbor_owner_index,
        neighbor_counts=tissue_reference.neighbor_counts,
    )
    volume_ratio = current_local_volume / np.maximum(tissue_reference.rest_local_volume_proxy, 1e-12)

    com = np.mean(cells.x, axis=0)
    centered = cells.x - com[None, :]
    radius = np.linalg.norm(centered, axis=1)
    radial_dir = np.zeros_like(cells.x)
    nz = radius > 1e-12
    radial_dir[nz] = centered[nz] / radius[nz, None]
    radial_speed = np.abs(np.sum(cells.v * radial_dir, axis=1))
    tangential_v = cells.v - radial_dir * np.sum(cells.v * radial_dir, axis=1, keepdims=True)
    tangential_speed = np.linalg.norm(tangential_v, axis=1)
    rest_radius = np.maximum(tissue_reference.rest_radius, 1e-12)
    radius_ratio = radius / rest_radius

    force_density = np.linalg.norm(total_forces / np.maximum(cells.m[:, None], 1e-12), axis=1)
    contact_mask = (cells.x[:, 2] - cells.r) <= (floor_z + 1e-9)

    band_compression = _band_mean(np.clip(1.0 - volume_ratio, 0.0, None), band_index, num_bands)
    band_sag = _band_mean(np.clip(1.0 - radius_ratio, 0.0, None), band_index, num_bands)
    band_radial_speed = _band_mean(radial_speed, band_index, num_bands)
    band_tangential_speed = _band_mean(tangential_speed, band_index, num_bands)
    band_force_density = _band_mean(force_density, band_index, num_bands)
    band_contact_ratio = _band_mean(contact_mask.astype(np.float64), band_index, num_bands)

    total_mass = float(np.sum(cells.m))
    global_accel_norm = float(np.linalg.norm(np.sum(total_forces, axis=0) / max(total_mass, 1e-12)))
    global_contact_ratio = float(np.mean(contact_mask))
    return MechanicalSensorSnapshot(
        global_accel_norm=global_accel_norm,
        global_contact_ratio=global_contact_ratio,
        band_compression=band_compression,
        band_sag=band_sag,
        band_radial_speed=band_radial_speed,
        band_tangential_speed=band_tangential_speed,
        band_force_density=band_force_density,
        band_contact_ratio=band_contact_ratio,
    )
