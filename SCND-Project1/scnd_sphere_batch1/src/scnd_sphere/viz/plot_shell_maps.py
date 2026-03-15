from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from scnd_sphere.core.datatypes import NeuralStackState, ShellObservation



def _scatter3(ax, xyz: np.ndarray, values: np.ndarray, title: str) -> None:
    sc = ax.scatter(xyz[:, 0], xyz[:, 1], xyz[:, 2], c=values, s=12)
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    plt.colorbar(sc, ax=ax, shrink=0.7)



def plot_shell_snapshot(shell_obs: list[ShellObservation], neural_state: NeuralStackState | None, output_path: str | Path) -> Path:
    output_path = Path(output_path)
    num_shells = len(shell_obs)
    fig = plt.figure(figsize=(10, 4 * num_shells))
    for i, obs in enumerate(shell_obs):
        ax1 = fig.add_subplot(num_shells, 3, 3 * i + 1, projection="3d")
        _scatter3(ax1, obs.xyz, obs.pressure, f"shell {i} pressure")
        ax2 = fig.add_subplot(num_shells, 3, 3 * i + 2, projection="3d")
        _scatter3(ax2, obs.xyz, obs.u_r, f"shell {i} u_r")
        ax3 = fig.add_subplot(num_shells, 3, 3 * i + 3, projection="3d")
        if neural_state is None:
            values = obs.tangential_speed
            title = f"shell {i} tangential_speed"
        else:
            values = neural_state.layers[i].input_current
            title = f"shell {i} input_current"
        _scatter3(ax3, obs.xyz, values, title)
    fig.tight_layout()
    fig.savefig(output_path, dpi=170)
    plt.close(fig)
    return output_path
