from __future__ import annotations

import argparse
from pathlib import Path
from cell_sphere_core.engine.main_loop import GravityConfig, run_gravity


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--num-cells", type=int, default=None)
    p.add_argument("--radius", type=float, default=None, help="固定球半径；不传则按 cell 数量自动估计")
    p.add_argument("--cell-radius", type=float, default=0.004)
    p.add_argument("--packing-fraction", type=float, default=0.68)
    p.add_argument("--radius-safety-factor", type=float, default=1.02)
    p.add_argument("--t-end", type=float, default=1.5)
    p.add_argument("--dt", type=float, default=5e-4)
    p.add_argument("--outdir", type=str, default="outputs/gravity")
    p.add_argument("--disable-tissue", action="store_true")
    p.add_argument("--disable-foam-tissue", action="store_true")
    p.add_argument("--tissue-tension-k", type=float, default=18.0)
    p.add_argument("--tissue-pressure-k", type=float, default=900.0)
    p.add_argument("--tissue-radial-bands", type=int, default=4)
    p.add_argument("--tissue-local-pressure-k", type=float, default=90.0)
    p.add_argument("--tissue-shell-curvature-k", type=float, default=55.0)
    p.add_argument("--tissue-shell-radial-k", type=float, default=65.0)
    p.add_argument("--tissue-bulk-radial-k", type=float, default=14.0)
    p.add_argument("--tissue-band-interface-k", type=float, default=24.0)
    return p.parse_args()


def get_num_cells(value: int | None) -> int:
    if value is not None:
        return value
    while True:
        raw = input("请输入细胞数量 num_cells: ").strip()
        try:
            x = int(raw)
            if x > 0:
                return x
        except ValueError:
            pass
        print("请输入一个正整数。")


def main() -> None:
    args = parse_args()
    num_cells = get_num_cells(args.num_cells)
    outdir = Path(args.outdir) / f"gravity_N{num_cells}"
    cfg = GravityConfig(
        num_cells=num_cells,
        sphere_radius=args.radius,
        cell_radius=args.cell_radius,
        packing_fraction=args.packing_fraction,
        radius_safety_factor=args.radius_safety_factor,
        t_end=args.t_end,
        dt=args.dt,
        enable_tissue=not args.disable_tissue,
        enable_foam_tissue=not args.disable_foam_tissue,
        tissue_tension_k=args.tissue_tension_k,
        tissue_pressure_k=args.tissue_pressure_k,
        tissue_radial_bands=args.tissue_radial_bands,
        tissue_local_pressure_k=args.tissue_local_pressure_k,
        tissue_shell_curvature_k=args.tissue_shell_curvature_k,
        tissue_shell_radial_k=args.tissue_shell_radial_k,
        tissue_bulk_radial_k=args.tissue_bulk_radial_k,
        tissue_band_interface_k=args.tissue_band_interface_k,
    )
    result = run_gravity(cfg, outdir)
    print(f"输出目录: {outdir}")
    print(result.summary)


if __name__ == "__main__":
    main()
