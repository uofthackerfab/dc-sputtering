"""Small helpers. Every shape is given by its limits along an axis (mm)."""
from build123d import Box, Cone, Cylinder, Pos, Rot

_TURN = {"x": Rot(0, 90, 0), "y": Rot(-90, 0, 0), "z": Rot(0, 0, 0)}


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def _place(axis, a0, a1, u, v, solid):
    """Put a z-axis solid along `axis` from a0 to a1; (u, v) are the other two coordinates."""
    mid = (a0 + a1) / 2
    pos = {"x": (mid, u, v), "y": (u, mid, v), "z": (u, v, mid)}[axis]
    return Pos(*pos) * _TURN[axis] * solid


def cyl(axis, d, a0, a1, u=0, v=0):
    """Solid cylinder of diameter d along `axis` from a0 to a1."""
    return _place(axis, a0, a1, u, v, Cylinder(d / 2, a1 - a0))


def tube(axis, od, bore, a0, a1, u=0, v=0):
    return cyl(axis, od, a0, a1, u, v) - cyl(axis, bore, a0, a1, u, v)


def cone(axis, d0, d1, a0, a1, u=0, v=0):
    """Diameter d0 at a0, d1 at a1."""
    return _place(axis, a0, a1, u, v, Cone(d0 / 2, d1 / 2, a1 - a0))


def circle_points(pcd, count, start_deg=0.0):
    """Points on a pitch circle of diameter pcd."""
    from math import cos, radians, sin
    return [(pcd / 2 * cos(radians(start_deg + 360 * i / count)),
             pcd / 2 * sin(radians(start_deg + 360 * i / count))) for i in range(count)]
