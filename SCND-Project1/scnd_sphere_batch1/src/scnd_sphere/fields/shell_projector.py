from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from scnd_sphere.core.datatypes import BulkFields, BulkState, ShellGeometry, ShellObservation
from scnd_sphere.fields.interpolate import kernel_interpolate


@dataclass(slots=True)
class ProjectorConfig:
    k_neighbors: int
    sigma: float | None


class ShellProjector:
    def __init__(self, geometries: list[ShellGeometry], cfg: ProjectorConfig):
        self.geometries = geometries
        self.cfg = cfg
        self._prev_pressure_by_shell: list[np.ndarray | None] = [None for _ in geometries]

    @classmethod
    def from_config(cls, geometries: list[ShellGeometry], cfg: dict) -> "ShellProjector":
        sigma = cfg.get("sigma")
        return cls(
            geometries,
            ProjectorConfig(
                k_neighbors=int(cfg["k_neighbors"]),
                sigma=None if sigma is None else float(sigma),
            ),
        )

    def project(self, bulk_state: BulkState, bulk_fields: BulkFields, dt_project: float) -> list[ShellObservation]:
        feature_matrix = np.stack(
            [
                bulk_fields.u_r,
                bulk_fields.v_r,
                bulk_fields.tangential_speed,
                bulk_fields.pressure_proxy,
                bulk_fields.shear_proxy,
                bulk_fields.div_u,
                bulk_fields.strain_energy,
            ],
            axis=1,
        )
        out: list[ShellObservation] = []
        for shell_idx, geom in enumerate(self.geometries):
            proj = kernel_interpolate(
                src_xyz=bulk_state.x,
                src_values=feature_matrix,
                dst_xyz=geom.xyz,
                k=self.cfg.k_neighbors,
                sigma=self.cfg.sigma,
            )
            pressure = proj[:, 3]
            prev = self._prev_pressure_by_shell[shell_idx]
            if prev is None:
                d_pressure = np.zeros_like(pressure)
            else:
                d_pressure = (pressure - prev) / max(dt_project, 1e-12)
            self._prev_pressure_by_shell[shell_idx] = pressure.copy()
            out.append(
                ShellObservation(
                    radius=geom.radius,
                    xyz=geom.xyz,
                    unit_xyz=geom.unit_xyz,
                    theta=geom.theta,
                    phi=geom.phi,
                    u_r=proj[:, 0],
                    v_r=proj[:, 1],
                    tangential_speed=proj[:, 2],
                    pressure=pressure,
                    shear=proj[:, 4],
                    div_u=proj[:, 5],
                    strain_energy=proj[:, 6],
                    d_pressure=d_pressure,
                )
            )
        return out
