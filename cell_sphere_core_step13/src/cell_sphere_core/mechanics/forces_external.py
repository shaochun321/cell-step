from __future__ import annotations

import numpy as np
from cell_sphere_core.core.datatypes import CellState


def gravity_forces(cells: CellState, gravity: np.ndarray) -> np.ndarray:
    return cells.m[:, None] * gravity[None, :]
