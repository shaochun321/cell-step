from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json
import numpy as np
import matplotlib.pyplot as plt

from cell_sphere_core.core.datatypes import BuildConfig, NeighborGraph, SphereAggregate
from cell_sphere_core.cells.state import make_cell_state
from cell_sphere_core.aggregate.seed import generate_sphere_points
from cell_sphere_core.aggregate.neighbors import build_neighbor_graph
from cell_sphere_core.aggregate.surface import classify_surface_cells
from cell_sphere_core.aggregate.topology import classify_edges
from cell_sphere_core.viz.plot_cells import plot_aggregate
from cell_sphere_core.mechanics.forces_external import gravity_forces
from cell_sphere_core.mechanics.forces_internal import spring_damper_forces
from cell_sphere_core.mechanics.contact import contact_repulsion_forces
from cell_sphere_core.mechanics.boundary import floor_forces
from cell_sphere_core.mechanics.integrator import semi_implicit_euler
from cell_sphere_core.tissue.surface_tension import surface_tension_forces
from cell_sphere_core.tissue.volume_pressure import volume_pressure_forces
from cell_sphere_core.tissue.reference_state import build_tissue_reference
from cell_sphere_core.tissue.foam_network import foam_network_forces
from cell_sphere_core.reference.sizing import ReferenceSphere, estimate_reference_sphere
from cell_sphere_core.analysis.metrics import compute_metrics
from cell_sphere_core.analysis.scoring import near_sphere_score


@dataclass
class GravityConfig:
    num_cells: int = 300
    sphere_radius: float | None = None
    cell_radius: float = 0.004
    packing_fraction: float = 0.68
    radius_safety_factor: float = 1.02
    rng_seed: int = 7
    t_end: float = 1.5
    dt: float = 5e-4
    gravity: tuple[float, float, float] = (0.0, 0.0, -9.81)
    initial_clearance_factor: float = 1.2
    k_bulk: float = 240.0
    c_bulk: float = 2.5
    repulsion_k: float = 900.0
    floor_k: float = 5000.0
    floor_c: float = 35.0
    global_damping: float = 0.8
    surface_radial_gain: float = 1.2
    surface_tangential_gain: float = 2.0
    mixed_surface_gain: float = 1.45
    record_every: int = 20

    enable_tissue: bool = True
    tissue_tension_k: float = 18.0
    tissue_target_shrink: float = 0.975
    tissue_mixed_gain: float = 0.5
    tissue_pressure_k: float = 900.0
    tissue_surface_only_pressure: bool = True

    enable_foam_tissue: bool = True
    tissue_radial_bands: int = 4
    tissue_local_pressure_k: float = 90.0
    tissue_shell_curvature_k: float = 55.0
    tissue_shell_radial_k: float = 65.0
    tissue_bulk_radial_k: float = 14.0
    tissue_band_interface_k: float = 24.0


@dataclass(frozen=True)
class GravityRunResult:
    summary: dict
    times: list[float]
    metrics: list[dict]
    reference: ReferenceSphere


def build_aggregate(num_cells: int, sphere_radius: float, cell_radius: float, rng_seed: int, tissue_radial_bands: int = 4) -> SphereAggregate:
    cfg = BuildConfig(sphere_radius=sphere_radius, cell_radius=cell_radius, rng_seed=rng_seed)
    x = generate_sphere_points(
        num_cells=num_cells,
        sphere_radius=cfg.sphere_radius,
        cell_radius=cfg.cell_radius,
        jitter=cfg.jitter,
        rng_seed=cfg.rng_seed,
    )
    cells = make_cell_state(x=x, cell_radius=cfg.cell_radius)
    center = np.zeros(3, dtype=np.float64)
    edges, degree = build_neighbor_graph(
        x=cells.x,
        cell_radius=cfg.cell_radius,
        neighbor_radius_factor=cfg.neighbor_radius_factor,
        k_min=cfg.k_min,
        k_max=cfg.k_max,
    )
    is_surface, _ = classify_surface_cells(
        x=cells.x,
        center=center,
        target_radius=cfg.sphere_radius,
        edges=edges,
        cell_radius=cfg.cell_radius,
        shell_thickness_factor=cfg.shell_thickness_factor,
        exposure_threshold=cfg.exposure_threshold,
        degree_factor=cfg.degree_factor,
    )
    cells.is_surface = is_surface
    edge_type = classify_edges(x=cells.x, center=center, edges=edges, is_surface=cells.is_surface)
    rest_length = np.linalg.norm(cells.x[edges[:, 1]] - cells.x[edges[:, 0]], axis=1)
    graph = NeighborGraph(edges=edges, rest_length=rest_length, edge_type=edge_type, degree=degree)
    tissue_reference = build_tissue_reference(cells.x, edges, cells.is_surface, center, num_radial_bands=tissue_radial_bands)
    return SphereAggregate(center=center, target_radius=cfg.sphere_radius, cells=cells, graph=graph, tissue_reference=tissue_reference)


def resolve_reference(cfg: GravityConfig) -> ReferenceSphere:
    ref = estimate_reference_sphere(
        num_cells=cfg.num_cells,
        cell_radius=cfg.cell_radius,
        packing_fraction=cfg.packing_fraction,
        safety_factor=cfg.radius_safety_factor,
    )
    if cfg.sphere_radius is not None:
        return ReferenceSphere(
            num_cells=ref.num_cells,
            cell_radius=ref.cell_radius,
            packing_fraction=ref.packing_fraction,
            safety_factor=ref.safety_factor,
            target_radius=cfg.sphere_radius,
            target_volume=(4.0 / 3.0) * np.pi * (cfg.sphere_radius ** 3),
            single_cell_volume=ref.single_cell_volume,
            total_cell_volume=ref.total_cell_volume,
        )
    return ref


def plot_metrics(times: list[float], metrics: list[dict], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sag = [m["sag_ratio"] for m in metrics]
    vol = [m["volume_ratio"] for m in metrics]
    shp = [m["shape_deviation"] for m in metrics]
    asph = [m["asphericity"] for m in metrics]
    fig, axs = plt.subplots(2, 2, figsize=(12, 8))
    axs = axs.ravel()
    axs[0].plot(times, sag)
    axs[0].set_title("Sag ratio")
    axs[0].set_xlabel("time")
    axs[1].plot(times, vol)
    axs[1].set_title("Volume ratio")
    axs[1].set_xlabel("time")
    axs[2].plot(times, shp)
    axs[2].set_title("Shape deviation")
    axs[2].set_xlabel("time")
    axs[3].plot(times, asph)
    axs[3].set_title("Asphericity")
    axs[3].set_xlabel("time")
    fig.tight_layout()
    fig.savefig(out_path, dpi=180)
    plt.close(fig)


def run_gravity(cfg: GravityConfig, outdir: str | Path | None = None, save_outputs: bool = True) -> GravityRunResult:
    outdir_path = Path(outdir) if outdir is not None else None
    if save_outputs and outdir_path is None:
        raise ValueError("outdir must be provided when save_outputs is True")
    if save_outputs and outdir_path is not None:
        outdir_path.mkdir(parents=True, exist_ok=True)

    reference = resolve_reference(cfg)
    aggregate = build_aggregate(cfg.num_cells, reference.target_radius, cfg.cell_radius, cfg.rng_seed, tissue_radial_bands=cfg.tissue_radial_bands)
    cells = aggregate.cells

    z0 = reference.target_radius + cfg.initial_clearance_factor * cfg.cell_radius
    cells.x[:, 2] += z0

    target_volume = reference.target_volume
    times: list[float] = []
    metrics: list[dict] = []
    gravity = np.asarray(cfg.gravity, dtype=np.float64)
    last_pressure_delta = 0.0
    last_current_volume = target_volume

    steps = int(cfg.t_end / cfg.dt)
    for step in range(steps + 1):
        t = step * cfg.dt
        if step % cfg.record_every == 0 or step == steps:
            current_metrics = compute_metrics(x=cells.x, v=cells.v, m=cells.m, r=cells.r, sphere_radius=reference.target_radius, target_volume=target_volume)
            times.append(t)
            metrics.append(current_metrics)

        f_ext = gravity_forces(cells, gravity)
        f_int = spring_damper_forces(cells, aggregate.graph, k_bulk=cfg.k_bulk, c_bulk=cfg.c_bulk, surface_radial_gain=cfg.surface_radial_gain, surface_tangential_gain=cfg.surface_tangential_gain, mixed_surface_gain=cfg.mixed_surface_gain)
        f_contact = contact_repulsion_forces(cells, aggregate.graph, repulsion_k=cfg.repulsion_k)
        f_floor = floor_forces(cells, floor_z=0.0, k_floor=cfg.floor_k, c_floor=cfg.floor_c)

        f_tissue = np.zeros_like(cells.x)
        if cfg.enable_tissue:
            f_tension = surface_tension_forces(cells, aggregate.graph, tension_k=cfg.tissue_tension_k, target_shrink=cfg.tissue_target_shrink, mixed_gain=cfg.tissue_mixed_gain)
            f_pressure, last_current_volume, last_pressure_delta = volume_pressure_forces(cells, target_volume=target_volume, pressure_k=cfg.tissue_pressure_k, surface_only=cfg.tissue_surface_only_pressure)
            f_tissue = f_tension + f_pressure
            if cfg.enable_foam_tissue:
                f_tissue += foam_network_forces(cells, aggregate.graph, aggregate.tissue_reference, local_pressure_k=cfg.tissue_local_pressure_k, shell_curvature_k=cfg.tissue_shell_curvature_k, shell_radial_k=cfg.tissue_shell_radial_k, bulk_radial_k=cfg.tissue_bulk_radial_k, band_interface_k=cfg.tissue_band_interface_k)

        forces = f_ext + f_int + f_contact + f_floor + f_tissue
        semi_implicit_euler(cells, forces, cfg.dt, global_damping=cfg.global_damping)

    final = metrics[-1]
    summary = {
        "experiment": "gravity",
        "num_cells": cfg.num_cells,
        "tissue_enabled": cfg.enable_tissue,
        "foam_tissue_enabled": cfg.enable_foam_tissue,
        "packing_fraction": cfg.packing_fraction,
        "target_radius": float(reference.target_radius),
        "target_volume": float(reference.target_volume),
        "final_metrics": final,
        "near_sphere_score": float(near_sphere_score(final)),
        "surface_cell_ratio": float(np.mean(cells.is_surface)),
        "num_edges": int(len(aggregate.graph.edges)),
        "current_volume": float(last_current_volume),
        "pressure_delta_ratio": float(last_pressure_delta),
        "tissue_config": {
            "tension_k": cfg.tissue_tension_k,
            "pressure_k": cfg.tissue_pressure_k,
            "radial_bands": cfg.tissue_radial_bands,
            "local_pressure_k": cfg.tissue_local_pressure_k,
            "shell_curvature_k": cfg.tissue_shell_curvature_k,
            "shell_radial_k": cfg.tissue_shell_radial_k,
            "bulk_radial_k": cfg.tissue_bulk_radial_k,
            "band_interface_k": cfg.tissue_band_interface_k,
        },
        "tissue_reference": {
            "effective_radial_bands": int(aggregate.tissue_reference.num_radial_bands),
            "radial_band_counts": aggregate.tissue_reference.radial_band_counts.tolist(),
            "radial_band_mean_rest_radius": aggregate.tissue_reference.radial_band_mean_rest_radius.tolist(),
            "radial_band_bounds": aggregate.tissue_reference.radial_band_bounds.tolist(),
        },
    }

    if save_outputs and outdir_path is not None:
        plot_metrics(times, metrics, outdir_path / "metrics.png")
        plot_aggregate(cells.x, cells.is_surface, outdir_path / "final_state.png", title="Final sphere state")
        with open(outdir_path / "summary.json", "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

    return GravityRunResult(summary=summary, times=times, metrics=metrics, reference=reference)
