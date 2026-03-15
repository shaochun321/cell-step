from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from scnd_sphere.core.datatypes import ShellGeometry


@dataclass(slots=True)
class ShellSet:
    geometries: list[ShellGeometry]



def _normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v, axis=1, keepdims=True)
    return v / np.where(n > 1e-12, n, 1.0)



def _icosahedron() -> tuple[np.ndarray, np.ndarray]:
    t = (1.0 + 5.0**0.5) / 2.0
    verts = np.array(
        [
            (-1, t, 0),
            (1, t, 0),
            (-1, -t, 0),
            (1, -t, 0),
            (0, -1, t),
            (0, 1, t),
            (0, -1, -t),
            (0, 1, -t),
            (t, 0, -1),
            (t, 0, 1),
            (-t, 0, -1),
            (-t, 0, 1),
        ],
        dtype=float,
    )
    faces = np.array(
        [
            (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
            (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
            (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
            (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
        ],
        dtype=np.int64,
    )
    return _normalize(verts), faces



def _subdivide(vertices: np.ndarray, faces: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    midpoint_cache: dict[tuple[int, int], int] = {}
    verts = vertices.tolist()

    def midpoint(i: int, j: int) -> int:
        key = (min(i, j), max(i, j))
        if key in midpoint_cache:
            return midpoint_cache[key]
        v = (vertices[i] + vertices[j]) / 2.0
        v = v / np.linalg.norm(v)
        verts.append(v.tolist())
        idx = len(verts) - 1
        midpoint_cache[key] = idx
        return idx

    new_faces = []
    for tri in faces:
        a, b, c = map(int, tri)
        ab = midpoint(a, b)
        bc = midpoint(b, c)
        ca = midpoint(c, a)
        new_faces.extend(
            [
                (a, ab, ca),
                (b, bc, ab),
                (c, ca, bc),
                (ab, bc, ca),
            ]
        )
    return np.asarray(verts, dtype=float), np.asarray(new_faces, dtype=np.int64)



def icosphere(subdivisions: int) -> np.ndarray:
    vertices, faces = _icosahedron()
    for _ in range(subdivisions):
        vertices, faces = _subdivide(vertices, faces)
    return _normalize(vertices)



def supported_vertex_counts(max_subdivisions: int = 5) -> dict[int, int]:
    out: dict[int, int] = {}
    for sub in range(max_subdivisions + 1):
        out[len(icosphere(sub))] = sub
    return out



def nearest_supported_subdivision(target_vertices: int) -> int:
    supported = supported_vertex_counts()
    counts = np.array(sorted(supported.keys()), dtype=int)
    idx = int(np.argmin(np.abs(counts - int(target_vertices))))
    return supported[int(counts[idx])]



def xyz_to_angles(unit_xyz: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    x = unit_xyz[:, 0]
    y = unit_xyz[:, 1]
    z = np.clip(unit_xyz[:, 2], -1.0, 1.0)
    theta = np.mod(np.arctan2(y, x), 2.0 * np.pi)
    phi = np.arccos(z)
    return theta, phi



def make_concentric_shells(radius: float, radii_frac: list[float], nodes_per_shell: list[int]) -> list[ShellGeometry]:
    if len(radii_frac) != len(nodes_per_shell):
        raise ValueError("radii_frac and nodes_per_shell must have the same length")
    out: list[ShellGeometry] = []
    for frac, target_nodes in zip(radii_frac, nodes_per_shell):
        sub = nearest_supported_subdivision(int(target_nodes))
        unit_xyz = icosphere(sub)
        xyz = float(frac) * float(radius) * unit_xyz
        theta, phi = xyz_to_angles(unit_xyz)
        out.append(
            ShellGeometry(
                radius=float(frac) * float(radius),
                xyz=xyz,
                unit_xyz=unit_xyz,
                theta=theta,
                phi=phi,
            )
        )
    return out
