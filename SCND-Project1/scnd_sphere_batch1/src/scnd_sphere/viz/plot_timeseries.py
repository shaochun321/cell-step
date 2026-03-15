from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np



def plot_mode_timeseries(
    times: np.ndarray,
    pressure_dipole: np.ndarray,
    pressure_quadrupole: np.ndarray,
    tangential_ratio: np.ndarray,
    shell_spike_rate: np.ndarray,
    output_path: str | Path,
) -> Path:
    output_path = Path(output_path)
    fig = plt.figure(figsize=(10, 9))

    ax1 = fig.add_subplot(4, 1, 1)
    for i in range(pressure_dipole.shape[1]):
        ax1.plot(times, pressure_dipole[:, i], label=f"shell {i}")
    ax1.set_ylabel("pressure dipole")
    ax1.legend(loc="upper right", fontsize=8)

    ax2 = fig.add_subplot(4, 1, 2)
    for i in range(pressure_quadrupole.shape[1]):
        ax2.plot(times, pressure_quadrupole[:, i], label=f"shell {i}")
    ax2.set_ylabel("pressure quadrupole")

    ax3 = fig.add_subplot(4, 1, 3)
    for i in range(tangential_ratio.shape[1]):
        ax3.plot(times, tangential_ratio[:, i], label=f"shell {i}")
    ax3.set_ylabel("tangential ratio")

    ax4 = fig.add_subplot(4, 1, 4)
    if shell_spike_rate.size > 0:
        for i in range(shell_spike_rate.shape[1]):
            ax4.plot(times[: shell_spike_rate.shape[0]], shell_spike_rate[:, i], label=f"shell {i}")
    ax4.set_ylabel("mean spike rate")
    ax4.set_xlabel("t_sim (s)")

    fig.tight_layout()
    fig.savefig(output_path, dpi=170)
    plt.close(fig)
    return output_path
