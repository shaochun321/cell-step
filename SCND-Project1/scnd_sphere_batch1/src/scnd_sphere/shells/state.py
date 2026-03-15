from __future__ import annotations

from dataclasses import dataclass

from scnd_sphere.core.datatypes import ShellGeometry


@dataclass(slots=True)
class ConcentricShellSet:
    geometries: list[ShellGeometry]

    @classmethod
    def from_config(cls, radius: float, cfg: dict) -> "ConcentricShellSet":
        from scnd_sphere.shells.shell_geometry import make_concentric_shells

        return cls(
            geometries=make_concentric_shells(
                radius=float(radius),
                radii_frac=[float(x) for x in cfg["radii_frac"]],
                nodes_per_shell=[int(x) for x in cfg["nodes_per_shell"]],
            )
        )
