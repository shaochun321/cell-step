from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from scnd_sphere.core.datatypes import NeuralLayerState, NeuralStackState, ShellObservation
from scnd_sphere.neural.lif import LIFParams, lif_step
from scnd_sphere.neural.transduction import current_from_observation


@dataclass(slots=True)
class NeuralConfig:
    tau_m: float
    v_rest: float
    v_reset: float
    v_threshold: float
    membrane_resistance: float
    current_gain: float
    current_bias: float
    feature_weights: dict[str, float]


class NeuralStack:
    def __init__(self, num_nodes_per_layer: list[int], cfg: NeuralConfig):
        self.cfg = cfg
        self.params = LIFParams(
            tau_m=cfg.tau_m,
            v_rest=cfg.v_rest,
            v_reset=cfg.v_reset,
            v_threshold=cfg.v_threshold,
            membrane_resistance=cfg.membrane_resistance,
        )
        self.layers = [
            NeuralLayerState(
                voltage=np.full(n, cfg.v_rest, dtype=float),
                spikes=np.zeros(n, dtype=float),
                input_current=np.zeros(n, dtype=float),
            )
            for n in num_nodes_per_layer
        ]

    @classmethod
    def from_config(cls, num_nodes_per_layer: list[int], cfg: dict) -> "NeuralStack":
        return cls(
            num_nodes_per_layer,
            NeuralConfig(
                tau_m=float(cfg["tau_m"]),
                v_rest=float(cfg["v_rest"]),
                v_reset=float(cfg["v_reset"]),
                v_threshold=float(cfg["v_threshold"]),
                membrane_resistance=float(cfg["membrane_resistance"]),
                current_gain=float(cfg.get("current_gain", 1.0)),
                current_bias=float(cfg.get("current_bias", 0.0)),
                feature_weights={str(k): float(v) for k, v in cfg["feature_weights"].items()},
            ),
        )

    def step(self, dt: float, shell_obs: list[ShellObservation]) -> NeuralStackState:
        new_layers: list[NeuralLayerState] = []
        for layer_state, obs in zip(self.layers, shell_obs):
            current = current_from_observation(
                obs,
                feature_weights=self.cfg.feature_weights,
                gain=self.cfg.current_gain,
                bias=self.cfg.current_bias,
            )
            voltage, spikes = lif_step(layer_state.voltage, current, self.params, dt)
            new_layers.append(
                NeuralLayerState(
                    voltage=voltage,
                    spikes=spikes,
                    input_current=current,
                )
            )
        self.layers = new_layers
        return NeuralStackState(layers=[x for x in self.layers])
