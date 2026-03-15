from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from scnd_sphere.bulk.forces_internal import boundary_forces, damping_forces, spring_forces
from scnd_sphere.bulk.forces_noninertial import effective_force
from scnd_sphere.bulk.integrator import semi_implicit_euler
from scnd_sphere.bulk.lattice import layered_volume_points
from scnd_sphere.bulk.mesh import knn_edges
from scnd_sphere.core.datatypes import BulkFields, BulkState, DriveSample
from scnd_sphere.core.frames import world_to_body


@dataclass(slots=True)
class BulkConfig:
    radius: float
    radial_layers: int
    base_points_per_layer: int
    k_neighbors: int
    spring_k: float
    damping: float
    node_mass: float
    shell_stiffness: float
    boundary_margin: float


class BulkSimulator:
    def __init__(self, cfg: BulkConfig):
        self.cfg = cfg
        x_rest = layered_volume_points(
            radius=cfg.radius,
            radial_layers=cfg.radial_layers,
            base_points_per_layer=cfg.base_points_per_layer,
            include_center=True,
        )
        edge_i, edge_j, rest_length = knn_edges(x_rest, k=cfg.k_neighbors)
        masses = np.full(len(x_rest), cfg.node_mass, dtype=float)
        self.state = BulkState(
            x=x_rest.copy(),
            v=np.zeros_like(x_rest),
            x_rest=x_rest.copy(),
            m=masses,
            edge_i=edge_i,
            edge_j=edge_j,
            rest_length=rest_length,
        )
        self._prev_pressure = np.zeros(len(x_rest), dtype=float)

    @classmethod
    def from_config(cls, cfg: dict) -> "BulkSimulator":
        return cls(
            BulkConfig(
                radius=float(cfg["radius"]),
                radial_layers=int(cfg["radial_layers"]),
                base_points_per_layer=int(cfg["base_points_per_layer"]),
                k_neighbors=int(cfg["k_neighbors"]),
                spring_k=float(cfg["spring_k"]),
                damping=float(cfg["damping"]),
                node_mass=float(cfg["node_mass"]),
                shell_stiffness=float(cfg["shell_stiffness"]),
                boundary_margin=float(cfg["boundary_margin"]),
            )
        )

    def step(self, dt: float, drive: DriveSample, gravity_world: np.ndarray) -> BulkState:
        gravity_body = world_to_body(np.asarray(gravity_world, dtype=float), drive.q_world_to_body)
        linear_accel_body = world_to_body(np.asarray(drive.a_origin_world, dtype=float), drive.q_world_to_body)

        f_spring, _ = spring_forces(
            self.state.x,
            self.state.edge_i,
            self.state.edge_j,
            self.state.rest_length,
            self.cfg.spring_k,
        )
        f_boundary = boundary_forces(
            self.state.x,
            radius=self.cfg.radius,
            shell_stiffness=self.cfg.shell_stiffness,
            margin=self.cfg.boundary_margin,
        )
        f_damping = damping_forces(self.state.v, self.cfg.damping)
        f_eff = effective_force(
            mass=self.state.m,
            r=self.state.x,
            v_rel=self.state.v,
            gravity_body=gravity_body,
            linear_accel_body=linear_accel_body,
            angular_velocity_body=np.asarray(drive.omega_body, dtype=float),
            angular_accel_body=np.asarray(drive.alpha_body, dtype=float),
        )

        total_force = f_spring + f_boundary + f_damping + f_eff
        a = total_force / self.state.m[:, None]
        new_x, new_v = semi_implicit_euler(self.state.x, self.state.v, a, dt)
        self.state = BulkState(
            x=new_x,
            v=new_v,
            x_rest=self.state.x_rest,
            m=self.state.m,
            edge_i=self.state.edge_i,
            edge_j=self.state.edge_j,
            rest_length=self.state.rest_length,
        )
        return self.state

    def compute_fields(self) -> BulkFields:
        x = self.state.x
        x0 = self.state.x_rest
        v = self.state.v
        disp = x - x0
        speed = np.linalg.norm(v, axis=1)

        r0_norm = np.linalg.norm(x0, axis=1)
        unit0 = np.divide(x0, np.where(r0_norm[:, None] > 1e-12, r0_norm[:, None], 1.0))
        u_r = np.sum(disp * unit0, axis=1)
        v_r = np.sum(v * unit0, axis=1)
        v_t = v - v_r[:, None] * unit0
        tangential_speed = np.linalg.norm(v_t, axis=1)

        _, strain = spring_forces(
            x,
            self.state.edge_i,
            self.state.edge_j,
            self.state.rest_length,
            self.cfg.spring_k,
        )

        n = len(x)
        degree = np.zeros(n, dtype=float)
        strain_sum = np.zeros(n, dtype=float)
        strain_abs_dev = np.zeros(n, dtype=float)
        energy = np.zeros(n, dtype=float)

        np.add.at(degree, self.state.edge_i, 1.0)
        np.add.at(degree, self.state.edge_j, 1.0)
        np.add.at(strain_sum, self.state.edge_i, strain)
        np.add.at(strain_sum, self.state.edge_j, strain)
        mean_strain = strain_sum / np.maximum(degree, 1.0)

        dev_i = np.abs(strain - mean_strain[self.state.edge_i])
        dev_j = np.abs(strain - mean_strain[self.state.edge_j])
        np.add.at(strain_abs_dev, self.state.edge_i, dev_i)
        np.add.at(strain_abs_dev, self.state.edge_j, dev_j)
        local_dev = strain_abs_dev / np.maximum(degree, 1.0)

        extension = strain * self.state.rest_length
        edge_energy = 0.5 * self.cfg.spring_k * extension * extension
        np.add.at(energy, self.state.edge_i, 0.5 * edge_energy)
        np.add.at(energy, self.state.edge_j, 0.5 * edge_energy)

        pressure_proxy = np.clip(-mean_strain, 0.0, None)
        shear_proxy = local_dev + 0.25 * np.linalg.norm(disp - u_r[:, None] * unit0, axis=1)
        div_u = mean_strain
        strain_energy = energy

        self._prev_pressure = pressure_proxy.copy()
        return BulkFields(
            displacement=disp,
            speed=speed,
            u_r=u_r,
            v_r=v_r,
            tangential_speed=tangential_speed,
            pressure_proxy=pressure_proxy,
            shear_proxy=shear_proxy,
            div_u=div_u,
            strain_energy=strain_energy,
        )
