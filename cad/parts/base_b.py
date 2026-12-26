"""Design B only: the base plate below a glass bell jar.

The cathode goes through the centre, with the same parts as in design A. A pocket in the lower
face makes the plate 13 mm thick at the cathode, the same as the base plate of design A.
Local z = 0 is the top (vacuum) face of the plate.
"""
from .. import params as P
from ..shapes import circle_points, cyl
from .base import cathode_holes

PLATE_D = 340.0             # [D] larger than the bell jar (260) and its guard
PLATE_T = 16.0              # [C] calc/physics.py
POCKET_D = 120.0
PORT_R = 95.0               # two KF40 ports at this radius
PORT_HOLE = 41.0            # [V] KF40 bore
LEG_PCD = 300.0


def plate():
    part = cyl("z", PLATE_D, -PLATE_T, 0)
    part -= cyl("z", POCKET_D, -PLATE_T, -P.PLATE_T)              # pocket for the insulator and the cover
    part = cathode_holes(part)
    for x, y in circle_points(P.HOLDER_PCD, 3, 90):               # M4 threads for the rods of the chip holder
        part -= cyl("z", P.M4_TAP, -6.0, 0, x, y)
    for y in (-PORT_R, PORT_R):                                   # KF40 ports with bulkhead clamps below
        part -= cyl("z", PORT_HOLE, -PLATE_T, 0, 0, y)
        for px, py in circle_points(62.0, 6):                     # [V] six M5 on a 62 mm circle
            part -= cyl("z", P.M5_TAP, -PLATE_T, -PLATE_T + 10.0, px, y + py)
    for x, y in circle_points(LEG_PCD, 4, 45):
        part -= cyl("z", 9.0, -PLATE_T, 0, x, y)
    return part


def legs():
    out = None
    for x, y in circle_points(LEG_PCD, 4, 45):
        leg = cyl("z", P.LEG_D, -PLATE_T - P.LEG, -PLATE_T, x, y)
        out = leg if out is None else out + leg
    return out
