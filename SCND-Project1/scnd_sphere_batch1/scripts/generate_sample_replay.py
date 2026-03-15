from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd



def smooth_pulse(t: np.ndarray, t0: float, t1: float, amp: float) -> np.ndarray:
    out = np.zeros_like(t)
    ramp = 0.2 * (t1 - t0)
    rise = (t >= t0) & (t < t0 + ramp)
    hold = (t >= t0 + ramp) & (t <= t1 - ramp)
    fall = (t > t1 - ramp) & (t <= t1)
    out[rise] = amp * (t[rise] - t0) / max(ramp, 1e-9)
    out[hold] = amp
    out[fall] = amp * (1.0 - (t[fall] - (t1 - ramp)) / max(ramp, 1e-9))
    return out



def build_sample(t_end: float = 12.0, dt: float = 0.01) -> pd.DataFrame:
    t = np.arange(0.0, t_end + 1e-12, dt)
    ax = smooth_pulse(t, 1.0, 2.4, 2.0) - smooth_pulse(t, 5.5, 6.5, 1.2)
    ay = 0.6 * np.sin(2.0 * np.pi * 0.45 * t) * ((t > 8.0) & (t < 10.5))
    az = 0.0 * t

    wz = smooth_pulse(t, 3.0, 4.5, 2.2)
    wy = 0.8 * np.sin(2.0 * np.pi * 0.35 * t) * ((t > 7.0) & (t < 11.0))
    wx = 0.0 * t

    alpha_x = np.gradient(wx, dt)
    alpha_y = np.gradient(wy, dt)
    alpha_z = np.gradient(wz, dt)

    # Keep orientation identity in batch 1; extend later if you want world/body attitude changes from data.
    q = np.tile(np.array([1.0, 0.0, 0.0, 0.0], dtype=float), (len(t), 1))

    df = pd.DataFrame(
        {
            "t_data": t,
            "a_origin_world_x": ax,
            "a_origin_world_y": ay,
            "a_origin_world_z": az,
            "omega_body_x": wx,
            "omega_body_y": wy,
            "omega_body_z": wz,
            "alpha_body_x": alpha_x,
            "alpha_body_y": alpha_y,
            "alpha_body_z": alpha_z,
            "q_wb_w": q[:, 0],
            "q_wb_x": q[:, 1],
            "q_wb_y": q[:, 2],
            "q_wb_z": q[:, 3],
        }
    )
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=str, default="data/replay/sample_mixed.csv")
    parser.add_argument("--t_end", type=float, default=12.0)
    parser.add_argument("--dt", type=float, default=0.01)
    args = parser.parse_args()

    df = build_sample(args.t_end, args.dt)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"[OK] wrote replay file to {out}")
