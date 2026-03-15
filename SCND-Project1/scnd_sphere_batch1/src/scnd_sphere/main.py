from __future__ import annotations

from pathlib import Path

import numpy as np

from scnd_sphere.bulk.simulator import BulkSimulator
from scnd_sphere.core.clock import MultiRateScheduler, SimClock
from scnd_sphere.core.config import load_yaml_config
from scnd_sphere.drives.timeline import ReplayTimeline
from scnd_sphere.fields.harmonics import summarize_all_shells
from scnd_sphere.fields.shell_projector import ShellProjector
from scnd_sphere.io.recorder import RunRecorder
from scnd_sphere.neural.stack import NeuralStack
from scnd_sphere.shells.state import ConcentricShellSet
from scnd_sphere.viz.plot_shell_maps import plot_shell_snapshot
from scnd_sphere.viz.plot_timeseries import plot_mode_timeseries



def run_from_config(config_path: str | Path) -> Path:
    cfg = load_yaml_config(config_path)
    np.random.seed(int(cfg.get("seed", 0)))

    output_dir = Path(cfg["output"]["dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    clock = SimClock(
        dt_phys=float(cfg["clock"]["dt_phys"]),
        t_end=float(cfg["clock"]["t_end"]),
    )
    scheduler = MultiRateScheduler(
        dt_project=float(cfg["clock"]["dt_project"]),
        dt_neural=float(cfg["clock"]["dt_neural"]),
        dt_record=float(cfg["clock"]["dt_record"]),
    )

    replay = ReplayTimeline.from_file(cfg["drive"]["path"])
    bulk = BulkSimulator.from_config(cfg["bulk"])
    shells = ConcentricShellSet.from_config(radius=float(cfg["bulk"]["radius"]), cfg=cfg["shells"])
    projector = ShellProjector.from_config(shells.geometries, cfg["fields"])
    neural = NeuralStack.from_config([len(g.xyz) for g in shells.geometries], cfg["neural"])
    recorder = RunRecorder(output_dir)

    shell_obs = None
    neural_state = None
    mode_stats = None

    while not clock.done():
        t_sim = clock.t
        drive = replay.sample(t_sim)
        bulk_state = bulk.step(
            dt=clock.dt_phys,
            drive=drive,
            gravity_world=np.asarray(cfg["world"]["gravity_world"], dtype=float),
        )
        bulk_fields = bulk.compute_fields()

        if scheduler.project_due(t_sim):
            shell_obs = projector.project(
                bulk_state=bulk_state,
                bulk_fields=bulk_fields,
                dt_project=float(cfg["clock"]["dt_project"]),
            )
            mode_stats = summarize_all_shells(shell_obs, l_max=int(cfg["fields"].get("harmonic_lmax", 4)))

        if scheduler.neural_due(t_sim) and shell_obs is not None:
            neural_state = neural.step(float(cfg["clock"]["dt_neural"]), shell_obs)

        if scheduler.record_due(t_sim):
            recorder.append(t_sim=t_sim, mode_stats=mode_stats, shell_obs=shell_obs, neural_state=neural_state)

        clock.tick()

    recorder.save_arrays()
    recorder.save_summary(extra={"config_path": str(config_path)})

    arrays = np.load(output_dir / "arrays.npz")
    plot_mode_timeseries(
        times=arrays["times"],
        pressure_dipole=arrays["pressure_dipole"],
        pressure_quadrupole=arrays["pressure_quadrupole"],
        tangential_ratio=arrays["tangential_ratio"],
        shell_spike_rate=arrays["shell_spike_rate"],
        output_path=output_dir / "mode_timeseries.png",
    )
    if recorder.snapshot_shells is not None:
        plot_shell_snapshot(recorder.snapshot_shells, neural_state, output_dir / "shell_feature_snapshot.png")
    return output_dir
