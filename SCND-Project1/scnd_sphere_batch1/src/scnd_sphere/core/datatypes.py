from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
IntArray = NDArray[np.int64]


@dataclass(slots=True)
class DriveSample:
    t_data: float
    a_origin_world: FloatArray
    omega_body: FloatArray
    alpha_body: FloatArray
    q_world_to_body: FloatArray


@dataclass(slots=True)
class BulkState:
    x: FloatArray
    v: FloatArray
    x_rest: FloatArray
    m: FloatArray
    edge_i: IntArray
    edge_j: IntArray
    rest_length: FloatArray


@dataclass(slots=True)
class BulkFields:
    displacement: FloatArray
    speed: FloatArray
    u_r: FloatArray
    v_r: FloatArray
    tangential_speed: FloatArray
    pressure_proxy: FloatArray
    shear_proxy: FloatArray
    div_u: FloatArray
    strain_energy: FloatArray


@dataclass(slots=True)
class ShellGeometry:
    radius: float
    xyz: FloatArray
    unit_xyz: FloatArray
    theta: FloatArray
    phi: FloatArray


@dataclass(slots=True)
class ShellObservation:
    radius: float
    xyz: FloatArray
    unit_xyz: FloatArray
    theta: FloatArray
    phi: FloatArray
    u_r: FloatArray
    v_r: FloatArray
    tangential_speed: FloatArray
    pressure: FloatArray
    shear: FloatArray
    div_u: FloatArray
    strain_energy: FloatArray
    d_pressure: FloatArray


@dataclass(slots=True)
class NeuralLayerState:
    voltage: FloatArray
    spikes: FloatArray
    input_current: FloatArray


@dataclass(slots=True)
class NeuralStackState:
    layers: list[NeuralLayerState]
