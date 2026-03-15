from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from scnd_sphere.core.datatypes import NeuralStackState, ShellObservation


@dataclass(slots=True)
class RunRecorder:
    output_dir: Path
    times: list[float] = field(default_factory=list)
    pressure_dipole: list[list[float]] = field(default_factory=list)
    pressure_quadrupole: list[list[float]] = field(default_factory=list)
    ur_dipole: list[list[float]] = field(default_factory=list)
    tangential_ratio: list[list[float]] = field(default_factory=list)
    shell_mean_pressure: list[list[float]] = field(default_factory=list)
    shell_mean_current: list[list[float]] = field(default_factory=list)
    shell_spike_rate: list[list[float]] = field(default_factory=list)
    snapshot_shells: list[ShellObservation] | None = None

    def __post_init__(self) -> None:
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def append(
        self,
        t_sim: float,
        mode_stats: list[dict[str, float]] | None,
        shell_obs: list[ShellObservation] | None,
        neural_state: NeuralStackState | None,
    ) -> None:
        self.times.append(float(t_sim))
        if mode_stats is None:
            return
        self.pressure_dipole.append([float(m["pressure_dipole"]) for m in mode_stats])
        self.pressure_quadrupole.append([float(m["pressure_quadrupole"]) for m in mode_stats])
        self.ur_dipole.append([float(m["ur_dipole"]) for m in mode_stats])
        self.tangential_ratio.append([float(m["tangential_ratio"]) for m in mode_stats])
        if shell_obs is not None:
            self.shell_mean_pressure.append([float(obs.pressure.mean()) for obs in shell_obs])
            self.snapshot_shells = shell_obs
        if neural_state is not None:
            self.shell_mean_current.append([float(layer.input_current.mean()) for layer in neural_state.layers])
            self.shell_spike_rate.append([float(layer.spikes.mean()) for layer in neural_state.layers])

    def save_summary(self, extra: dict[str, Any] | None = None) -> None:
        summary = {
            "num_records": len(self.times),
            "final_time": float(self.times[-1]) if self.times else 0.0,
        }
        if self.pressure_dipole:
            arr = np.asarray(self.pressure_dipole, dtype=float)
            summary["peak_pressure_dipole_per_shell"] = arr.max(axis=0).tolist()
        if self.tangential_ratio:
            arr = np.asarray(self.tangential_ratio, dtype=float)
            summary["peak_tangential_ratio_per_shell"] = arr.max(axis=0).tolist()
        if extra:
            summary.update(extra)
        with (self.output_dir / "summary.json").open("w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

    def save_arrays(self) -> None:
        np.savez_compressed(
            self.output_dir / "arrays.npz",
            times=np.asarray(self.times, dtype=float),
            pressure_dipole=np.asarray(self.pressure_dipole, dtype=float),
            pressure_quadrupole=np.asarray(self.pressure_quadrupole, dtype=float),
            ur_dipole=np.asarray(self.ur_dipole, dtype=float),
            tangential_ratio=np.asarray(self.tangential_ratio, dtype=float),
            shell_mean_pressure=np.asarray(self.shell_mean_pressure, dtype=float),
            shell_mean_current=np.asarray(self.shell_mean_current, dtype=float),
            shell_spike_rate=np.asarray(self.shell_spike_rate, dtype=float),
        )
