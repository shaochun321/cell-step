from __future__ import annotations

import numpy as np

from scnd_sphere.core.datatypes import BulkFields, BulkState, ShellGeometry
from scnd_sphere.fields.shell_projector import ShellProjector



def test_shell_projection_preserves_constant_field() -> None:
    x = np.array([[0.0, 0.0, 0.0], [0.02, 0.0, 0.0], [0.0, 0.02, 0.0], [0.0, 0.0, 0.02]], dtype=float)
    state = BulkState(
        x=x,
        v=np.zeros_like(x),
        x_rest=x.copy(),
        m=np.ones(len(x)),
        edge_i=np.array([0, 1], dtype=np.int64),
        edge_j=np.array([1, 2], dtype=np.int64),
        rest_length=np.array([0.02, 0.02], dtype=float),
    )
    fields = BulkFields(
        displacement=np.zeros_like(x),
        speed=np.zeros(len(x)),
        u_r=np.ones(len(x)),
        v_r=2.0 * np.ones(len(x)),
        tangential_speed=3.0 * np.ones(len(x)),
        pressure_proxy=4.0 * np.ones(len(x)),
        shear_proxy=5.0 * np.ones(len(x)),
        div_u=6.0 * np.ones(len(x)),
        strain_energy=7.0 * np.ones(len(x)),
    )
    geom = ShellGeometry(
        radius=0.01,
        xyz=np.array([[0.01, 0.0, 0.0], [0.0, 0.01, 0.0]], dtype=float),
        unit_xyz=np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]], dtype=float),
        theta=np.array([0.0, np.pi / 2.0], dtype=float),
        phi=np.array([np.pi / 2.0, np.pi / 2.0], dtype=float),
    )
    projector = ShellProjector.from_config([geom], {"k_neighbors": 4, "sigma": 0.02})
    obs = projector.project(state, fields, dt_project=0.01)[0]
    assert np.allclose(obs.u_r, 1.0)
    assert np.allclose(obs.pressure, 4.0)
