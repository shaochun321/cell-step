from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from scnd_sphere.core.datatypes import DriveSample
from scnd_sphere.drives.loaders import load_replay_table


@dataclass(slots=True)
class ReplayTimeline:
    t_data: np.ndarray
    a_origin_world: np.ndarray
    omega_body: np.ndarray
    alpha_body: np.ndarray
    q_world_to_body: np.ndarray

    @classmethod
    def from_file(cls, path: str | Path) -> "ReplayTimeline":
        df = load_replay_table(path)
        return cls(
            t_data=df["t_data"].to_numpy(dtype=float),
            a_origin_world=df[["a_origin_world_x", "a_origin_world_y", "a_origin_world_z"]].to_numpy(dtype=float),
            omega_body=df[["omega_body_x", "omega_body_y", "omega_body_z"]].to_numpy(dtype=float),
            alpha_body=df[["alpha_body_x", "alpha_body_y", "alpha_body_z"]].to_numpy(dtype=float),
            q_world_to_body=df[["q_wb_w", "q_wb_x", "q_wb_y", "q_wb_z"]].to_numpy(dtype=float),
        )

    def _clip_index(self, idx: int) -> int:
        return max(0, min(idx, len(self.t_data) - 1))

    def _interp_vec(self, arr: np.ndarray, t: float, i0: int, i1: int, w: float) -> np.ndarray:
        return (1.0 - w) * arr[i0] + w * arr[i1]

    def _interp_quat(self, arr: np.ndarray, t: float, i0: int, i1: int, w: float) -> np.ndarray:
        q0 = arr[i0].astype(float)
        q1 = arr[i1].astype(float)
        if float(np.dot(q0, q1)) < 0.0:
            q1 = -q1
        q = (1.0 - w) * q0 + w * q1
        n = np.linalg.norm(q)
        if n <= 1e-12:
            return np.array([1.0, 0.0, 0.0, 0.0], dtype=float)
        return q / n

    def sample(self, t_sim: float) -> DriveSample:
        if t_sim <= self.t_data[0]:
            return DriveSample(
                t_data=float(self.t_data[0]),
                a_origin_world=self.a_origin_world[0].copy(),
                omega_body=self.omega_body[0].copy(),
                alpha_body=self.alpha_body[0].copy(),
                q_world_to_body=self.q_world_to_body[0].copy(),
            )
        if t_sim >= self.t_data[-1]:
            return DriveSample(
                t_data=float(self.t_data[-1]),
                a_origin_world=self.a_origin_world[-1].copy(),
                omega_body=self.omega_body[-1].copy(),
                alpha_body=self.alpha_body[-1].copy(),
                q_world_to_body=self.q_world_to_body[-1].copy(),
            )

        i1 = int(np.searchsorted(self.t_data, t_sim, side="right"))
        i0 = self._clip_index(i1 - 1)
        i1 = self._clip_index(i1)
        t0 = float(self.t_data[i0])
        t1 = float(self.t_data[i1])
        if abs(t1 - t0) <= 1e-12:
            w = 0.0
        else:
            w = (t_sim - t0) / (t1 - t0)

        return DriveSample(
            t_data=float((1.0 - w) * t0 + w * t1),
            a_origin_world=self._interp_vec(self.a_origin_world, t_sim, i0, i1, w),
            omega_body=self._interp_vec(self.omega_body, t_sim, i0, i1, w),
            alpha_body=self._interp_vec(self.alpha_body, t_sim, i0, i1, w),
            q_world_to_body=self._interp_quat(self.q_world_to_body, t_sim, i0, i1, w),
        )
