from __future__ import annotations

import argparse
from pathlib import Path
import csv
import json

from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity


DEFAULT_COUNTS = [100, 300, 500, 800]


def parse_float_grid(raw: str) -> list[float]:
    values = [float(x.strip()) for x in raw.split(",") if x.strip()]
    if not values:
        raise ValueError("grid must not be empty")
    return values


def parse_int_grid(raw: str) -> list[int]:
    values = [int(x.strip()) for x in raw.split(",") if x.strip()]
    if not values:
        raise ValueError("grid must not be empty")
    return values


def parse_counts(raw: str) -> list[int]:
    values = [int(x.strip()) for x in raw.split(",") if x.strip()]
    if not values or any(v <= 0 for v in values):
        raise ValueError("counts must be a comma separated list of positive integers")
    return values


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--counts", type=str, default=",".join(str(x) for x in DEFAULT_COUNTS))
    p.add_argument("--tension-grid", type=str, default="14,18,22")
    p.add_argument("--pressure-grid", type=str, default="700,900,1100")
    p.add_argument("--radial-bands-grid", type=str, default="3,4,5")
    p.add_argument("--local-pressure-grid", type=str, default="70,90")
    p.add_argument("--shell-curvature-grid", type=str, default="40,55")
    p.add_argument("--band-interface-grid", type=str, default="16,24,32")
    p.add_argument("--cell-radius", type=float, default=0.004)
    p.add_argument("--packing-fraction", type=float, default=0.68)
    p.add_argument("--radius-safety-factor", type=float, default=1.02)
    p.add_argument("--t-end", type=float, default=0.6)
    p.add_argument("--dt", type=float, default=0.001)
    p.add_argument("--disable-foam-tissue", action="store_true")
    p.add_argument("--outdir", type=str, default="outputs/calibration")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    counts = parse_counts(args.counts)
    tension_grid = parse_float_grid(args.tension_grid)
    pressure_grid = parse_float_grid(args.pressure_grid)
    radial_bands_grid = parse_int_grid(args.radial_bands_grid)
    local_pressure_grid = parse_float_grid(args.local_pressure_grid)
    shell_curvature_grid = parse_float_grid(args.shell_curvature_grid)
    band_interface_grid = parse_float_grid(args.band_interface_grid)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    best_row: dict | None = None

    radial_bands_values = [1] if args.disable_foam_tissue else radial_bands_grid
    local_grid = [0.0] if args.disable_foam_tissue else local_pressure_grid
    curvature_grid = [0.0] if args.disable_foam_tissue else shell_curvature_grid
    interface_grid = [0.0] if args.disable_foam_tissue else band_interface_grid

    for tension_k in tension_grid:
        for pressure_k in pressure_grid:
            for radial_bands in radial_bands_values:
                for local_pressure_k in local_grid:
                    for shell_curvature_k in curvature_grid:
                        for band_interface_k in interface_grid:
                            scores: list[float] = []
                            per_count: list[dict] = []
                            for n in counts:
                                cfg = GravityConfig(
                                    num_cells=n,
                                    cell_radius=args.cell_radius,
                                    packing_fraction=args.packing_fraction,
                                    radius_safety_factor=args.radius_safety_factor,
                                    t_end=args.t_end,
                                    dt=args.dt,
                                    tissue_tension_k=tension_k,
                                    tissue_pressure_k=pressure_k,
                                    enable_foam_tissue=not args.disable_foam_tissue,
                                    tissue_radial_bands=radial_bands,
                                    tissue_local_pressure_k=local_pressure_k,
                                    tissue_shell_curvature_k=shell_curvature_k,
                                    tissue_band_interface_k=band_interface_k,
                                )
                                result = run_gravity(cfg, save_outputs=False)
                                final = result.summary["final_metrics"]
                                score = result.summary["near_sphere_score"]
                                scores.append(score)
                                per_count.append(
                                    {
                                        "num_cells": n,
                                        "sag_ratio": final["sag_ratio"],
                                        "volume_ratio": final["volume_ratio"],
                                        "shape_deviation": final["shape_deviation"],
                                        "near_sphere_score": score,
                                        "effective_radial_bands": result.summary["tissue_reference"]["effective_radial_bands"],
                                    }
                                )

                            mean_score = sum(scores) / len(scores)
                            row = {
                                "tension_k": tension_k,
                                "pressure_k": pressure_k,
                                "radial_bands": radial_bands,
                                "local_pressure_k": local_pressure_k,
                                "shell_curvature_k": shell_curvature_k,
                                "band_interface_k": band_interface_k,
                                "mean_score": mean_score,
                                "max_score": max(scores),
                                "counts": counts,
                                "per_count": per_count,
                            }
                            rows.append(row)
                            if best_row is None or mean_score < best_row["mean_score"]:
                                best_row = row
                            print(
                                "[scan] "
                                f"tension={tension_k:.3f} pressure={pressure_k:.3f} bands={radial_bands} "
                                f"local_pressure={local_pressure_k:.3f} shell_curvature={shell_curvature_k:.3f} "
                                f"band_interface={band_interface_k:.3f} mean_score={mean_score:.6f}"
                            )

    rows_sorted = sorted(rows, key=lambda item: (item["mean_score"], item["max_score"]))
    with open(outdir / "calibration_results.json", "w", encoding="utf-8") as f:
        json.dump(rows_sorted, f, ensure_ascii=False, indent=2)

    with open(outdir / "calibration_results.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "tension_k",
                "pressure_k",
                "radial_bands",
                "local_pressure_k",
                "shell_curvature_k",
                "band_interface_k",
                "mean_score",
                "max_score",
            ],
        )
        writer.writeheader()
        writer.writerows(
            {
                "tension_k": row["tension_k"],
                "pressure_k": row["pressure_k"],
                "radial_bands": row["radial_bands"],
                "local_pressure_k": row["local_pressure_k"],
                "shell_curvature_k": row["shell_curvature_k"],
                "band_interface_k": row["band_interface_k"],
                "mean_score": row["mean_score"],
                "max_score": row["max_score"],
            }
            for row in rows_sorted
        )

    assert best_row is not None
    with open(outdir / "best_config.json", "w", encoding="utf-8") as f:
        json.dump(best_row, f, ensure_ascii=False, indent=2)

    print(
        "最佳参数: "
        f"tension_k={best_row['tension_k']}, pressure_k={best_row['pressure_k']}, "
        f"radial_bands={best_row['radial_bands']}, local_pressure_k={best_row['local_pressure_k']}, "
        f"shell_curvature_k={best_row['shell_curvature_k']}, band_interface_k={best_row['band_interface_k']}, "
        f"mean_score={best_row['mean_score']:.6f}"
    )
    print(f"输出目录: {outdir}")


if __name__ == "__main__":
    main()
