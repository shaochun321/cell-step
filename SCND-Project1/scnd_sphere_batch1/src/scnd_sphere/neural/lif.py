from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(slots=True)
class LIFParams:
    tau_m: float
    v_rest: float
    v_reset: float
    v_threshold: float
    membrane_resistance: float



def lif_step(voltage: np.ndarray, input_current: np.ndarray, params: LIFParams, dt: float) -> tuple[np.ndarray, np.ndarray]:
    dv = (
        -(voltage - params.v_rest) + params.membrane_resistance * input_current
    ) * (dt / params.tau_m)
    new_voltage = voltage + dv
    spikes = new_voltage >= params.v_threshold
    new_voltage = np.where(spikes, params.v_reset, new_voltage)
    return new_voltage, spikes.astype(float)
