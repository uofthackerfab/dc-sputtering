"""Pictures of the three designs and of the custom parts. All views are isometric: 45 degrees to the side,
35.3 degrees above the horizon. No labels in the pictures.

Run from the repository root:  uv run --with pyvista python -m cad.render
One design only, for example design C and its parts:  uv run --with pyvista python -m cad.render c cparts
"""
import tempfile
from pathlib import Path

import numpy as np
import pyvista as pv
from build123d import Pos, export_stl

from . import assembly as A
from .shapes import box

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "img"
BG = "#f4f3ef"


def mesh(solid):
    with tempfile.TemporaryDirectory() as d:
        export_stl(solid, f"{d}/a.stl", tolerance=0.05, angular_tolerance=0.3)
        return pv.read(f"{d}/a.stl")


def frame(points, side, size, margin=1.08):
    """Camera position, focus and scale of an isometric view that shows all the points."""
    out = np.array([side[0], side[1], 1.0]) / np.sqrt(3)
    right = np.cross(-out, (0, 0, 1))
    right /= np.linalg.norm(right)
    up = np.cross(right, -out)
    u, v, w = points @ right, points @ up, points @ out
    focus = (u.min() + u.max()) / 2 * right + (v.min() + v.max()) / 2 * up + w.mean() * out
    scale = max(np.ptp(v) / 2, np.ptp(u) / 2 * size[1] / size[0]) * margin
    return tuple(focus + 3000 * out), tuple(focus), scale


def picture(items, name, side, size=(1600, 1500)):
    """items: [(colour, mesh)]."""
    plotter = pv.Plotter(off_screen=True, window_size=size, lighting="three lights")
    plotter.set_background(BG)
    for colour, m in items:
        glass = colour == A.GLASS
        plotter.add_mesh(m.compute_normals(split_vertices=True, feature_angle=35), color=colour, smooth_shading=True,
                         specular=0.25, ambient=0.25, diffuse=0.8, opacity=0.45 if glass else 1.0)
        edges = m.extract_feature_edges(feature_angle=35, boundary_edges=True, non_manifold_edges=False,
                                        manifold_edges=False)
        if edges.n_points:
            plotter.add_mesh(edges, color="#15191f", line_width=1.2)
    points = np.vstack([m.points for _, m in items])
    position, focus, scale = frame(points, side, size)
    plotter.enable_parallel_projection()
    plotter.camera.position, plotter.camera.focal_point, plotter.camera.up = position, focus, (0, 0, 1)
    plotter.camera.parallel_scale = scale
    plotter.enable_anti_aliasing("ssaa")
    OUT.mkdir(parents=True, exist_ok=True)
    plotter.screenshot(OUT / f"{name}.png")
    plotter.close()


def cut(solid, keep):
    """Keep the part of the solid inside the box `keep` = (x0, x1, y0, y1, z0, z1)."""
    part = solid & box(*keep)
    return part if part and part.volume > 0.01 else None


def half(items, keep=(-400, 0, -500, 500, -400, 400)):
    out = []
    for _, colour, s in items:
        part = cut(s, keep)
        if part is not None:
            out.append((colour, mesh(part)))
    return out


CORNERS = (("front_left", (-1, -1)), ("front_right", (1, -1)), ("rear_left", (-1, 1)), ("rear_right", (1, 1)))


def main():
    """With no argument: all pictures. With arguments, only these groups: a, b, c, parts, cparts."""
    import sys

    from . import assembly_b, assembly_c
    from .build import PARTS
    from .parts import chamber_c as K
    from .shapes import cyl

    which = sys.argv[1:] or ["a", "b", "c", "parts"]

    if "a" in which:
        items = A.parts()
        whole = [(colour, mesh(s)) for _, colour, s in items]
        for tag, side in CORNERS:
            picture(whole, f"design_a_{tag}", side)
        picture(half(items), "design_a_cut", (1, -1))                   # the half behind the plane x = 0
        cathode = [("base plate", A.METAL, A.base.base_plate())] + A.cathode_parts()
        picture(half(cathode, (-70, 0, -70, 70, -400, 400)), "cathode_cut", (1, -1), size=(1500, 1500))

    if "b" in which:
        items_b = assembly_b.parts()
        whole_b = [(colour, mesh(s)) for _, colour, s in items_b]
        for tag, side in CORNERS:
            picture(whole_b, f"design_b_{tag}", side)
        picture(half(items_b), "design_b_cut", (1, -1))

    if "c" in which:
        items_c = assembly_c.parts()
        whole_c = [(colour, mesh(s)) for _, colour, s in items_c]
        for tag, side in CORNERS:
            picture(whole_c, f"design_c_{tag}", side)
        picture(half(items_c), "design_c_cut", (1, -1))
        floor = K.body() & cyl("z", 146.0, K.Z_BOTTOM, 0)               # the floor only, so the cathode is in view
        cathode_c = [("floor", A.METAL, floor)] + assembly_c.cathode_parts()
        picture(half(cathode_c, (-80, 0, -80, 80, -400, 400)), "cathode_c_cut", (1, -1), size=(1500, 1500))

    for name, (builder, colour, _) in PARTS.items():
        if "parts" in which or ("cparts" in which and name.startswith("c")):
            picture([(colour, mesh(builder()))], f"part_{name}", (1, -1), size=(1000, 800))


if __name__ == "__main__":
    main()
