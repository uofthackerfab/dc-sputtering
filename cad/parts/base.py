"""Base plate, legs and lid of design A.

base_plate   aluminium plate. The cross is clamped on it, and the cathode is in its centre.
legs         four round posts.
lid          aluminium disc on top of the cross. It carries the chip holder. It has no clamps.

Coordinates: z = 0 is the vacuum face of the plate at the cathode (the bottom of the recess).
"""
from .. import params as P
from ..shapes import box, circle_points, cyl
from . import cathode as C


def cathode_holes(part):
    """Cut the holes for the cathode in a plate whose vacuum face is at z = 0 and air face at z = -PLATE_T."""
    part -= cyl("z", P.PLATE_HOLE, -P.PLATE_T, 0)
    for x, y in circle_points(P.INS_PCD, 6, C.SPACER_ANGLE):      # M4 threads from the air side
        part -= cyl("z", P.M4_TAP, -P.PLATE_T, -P.PLATE_T + P.BLIND_M4, x, y)
    for x, y in circle_points(P.SHIELD_PCD, 3, 90):               # M3 threads from the vacuum side
        part -= cyl("z", P.M3_TAP, -6.0, 0, x, y)
    return part


def base_plate():
    h = P.BASE / 2
    part = box(-h, h, -h, h, -P.PLATE_T, P.RECESS)
    part -= cyl("z", P.RECESS_D, 0, P.RECESS)                     # recess for the lip of the centering ring
    part = cathode_holes(part)
    for x, y in circle_points(P.CLAW_PCD, 8, 0):                  # M8 threads for the single claw clamps
        part -= cyl("z", P.M8_TAP, -P.PLATE_T, P.RECESS, x, y)
    for sx in (-1, 1):
        for sy in (-1, 1):                                        # M8 screws into the legs
            part -= cyl("z", 9.0, -P.PLATE_T, P.RECESS, sx * P.LEG_POS, sy * P.LEG_POS)
    part -= cyl("z", 5.0, -P.PLATE_T, P.RECESS, h - 12, 0)        # M6 thread for the earth wire
    return part


def legs():
    out = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = cyl("z", P.LEG_D, -P.PLATE_T - P.LEG, -P.PLATE_T, sx * P.LEG_POS, sy * P.LEG_POS)
            out = leg if out is None else out + leg
    return out


def lid():
    """Vacuum face down. Local z = 0 is the vacuum face (the bottom of the recess); the body is above it."""
    part = cyl("z", P.ISO100_OD, -P.RECESS, P.LID_T - P.RECESS) - cyl("z", P.RECESS_D, -P.RECESS, 0)
    for x, y in circle_points(P.HOLDER_PCD, 3, 90):               # M4 threads for the rods
        part -= cyl("z", P.M4_TAP, 0, 6.0, x, y)
    part -= cyl("z", P.M5_TAP, P.LID_T - P.RECESS - 6.0, P.LID_T - P.RECESS)   # M5 thread for a knob
    return part
