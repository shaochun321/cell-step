from __future__ import annotations

import numpy as np
import pandas as pd

from scnd_sphere.drives.timeline import ReplayTimeline



def test_replay_timeline_linear_interpolation(tmp_path) -> None:
    path = tmp_path / "tiny.csv"
    df = pd.DataFrame(
        {
            "t_data": [0.0, 1.0],
            "a_origin_world_x": [0.0, 2.0],
            "a_origin_world_y": [0.0, 0.0],
            "a_origin_world_z": [0.0, 0.0],
            "omega_body_x": [0.0, 0.0],
            "omega_body_y": [0.0, 0.0],
            "omega_body_z": [0.0, 0.0],
            "alpha_body_x": [0.0, 0.0],
            "alpha_body_y": [0.0, 0.0],
            "alpha_body_z": [0.0, 0.0],
            "q_wb_w": [1.0, 1.0],
            "q_wb_x": [0.0, 0.0],
            "q_wb_y": [0.0, 0.0],
            "q_wb_z": [0.0, 0.0],
        }
    )
    df.to_csv(path, index=False)
    tl = ReplayTimeline.from_file(path)
    sample = tl.sample(0.25)
    assert np.isclose(sample.a_origin_world[0], 0.5)
