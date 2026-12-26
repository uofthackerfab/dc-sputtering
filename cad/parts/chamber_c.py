"""Custom parts of design C: one aluminium body with a flat window face.

body          the chamber: wall and floor in one piece. The cathode is in the floor, as in design A.
lid           aluminium disc on the top rim. It carries the chip holder. It has no clamps.
shield_tube   lower part of the ground shield. It stays in the chamber.
shield_cap    upper part of the ground shield, with a chimney. It comes off for a target change.
base_ring     stand below the body. It hides the cathode cover and the cable.
guard         polycarbonate plate in front of the window.
target_key    tool that turns the clamp ring from above.

Coordinates: z = 0 is the vacuum face of the floor at the cathode. The window is at the front (-y).
"""
from build123d import Pos, Rot

from .. import params as P
from ..shapes import box, circle_points, cyl, tube
from . import cathode as C
from .base import cathode_holes

Z_BOTTOM = -P.PLATE_T                               # lower face of the body
Z_TOP = P.C_TOP                                     # top rim
Z_LID = Z_TOP - P.C_LID_BOSS                        # vacuum face of the lid (the lower face of its boss)
POCKET_Z0 = P.C_WINDOW_Z - P.C_POCKET_H / 2
POCKET_Z1 = P.C_WINDOW_Z + P.C_POCKET_H / 2
Z_TUBE_FLANGE = P.C_TUBE_TOP - P.C_SPIGOT           # top face of the tube flange = lower face of the cap
Z_CHIMNEY = C.Z_TARGET + P.CHIMNEY_H                # top of the chimney
EARTH_ANGLE, BRAID_ANGLE = 135, 90                  # earth stud at the rear left, braid stud at the rear
CAP_ANGLE, FOOT_ANGLE = 30, 90                      # start angles of the cap screws and of the foot screws


def claw_points():
    """Positions (x, z) of the four claw clamps, measured from the window axis."""
    return circle_points(P.CLAW_PCD, 4, P.CLAW_ANGLE)


def guard_points():
    return [(sx * P.GUARD_X, sz * P.GUARD_Z) for sx in (-1, 1) for sz in (-1, 1)]


def _radial_thread(angle, z, tap, depth, face):
    """Thread from the outside of the body to the axis, with a flat spot for a ring terminal."""
    r = P.C_OD / 2
    return Rot(0, 0, angle) * (cyl("x", tap, r - depth, r + 1, 0, z) + cyl("x", face, r - 1.0, r + 1, 0, z))


def body():
    lid_inner, cs = P.LID_ORING
    part = cyl("z", P.C_OD, Z_BOTTOM, Z_TOP) - cyl("z", P.C_BORE, 0, Z_TOP)
    # top rim: groove for the lid O-ring; the rim inside the groove is lower
    part -= tube("z", lid_inner + 2 * P.GROOVE_WIDTH[cs], lid_inner, Z_TOP - P.GROOVE_DEPTH[cs], Z_TOP)
    part -= tube("z", lid_inner, P.C_BORE, Z_TOP - P.C_RIM_RELIEF, Z_TOP)
    # front: pocket with a flat face for the window
    wz, y0 = P.C_WINDOW_Z, -P.C_POCKET_Y
    part -= box(-P.C_OD, P.C_OD, -P.C_OD, y0, POCKET_Z0, POCKET_Z1)
    part -= cyl("y", P.RECESS_D, y0, y0 + P.C_RECESS, 0, wz)              # recess: lip of the centering ring and glass disc
    part -= cyl("y", P.C_WINDOW_BORE, y0, 0, 0, wz)                        # hole through the wall
    for i in range(4):                                                     # slots: the space behind the disc can pump out
        part -= Pos(0, 0, wz) * Rot(0, 45 + 90 * i, 0) * box(P.C_WINDOW_BORE / 2 - 2, P.RECESS_D / 2,
                                                             y0 + P.C_RECESS, y0 + P.C_RECESS + 0.6, -1.5, 1.5)
    for x, z in claw_points():                                             # M8 threads for the single claw clamps
        part -= cyl("y", P.M8_TAP, y0, y0 + 16.0, x, wz + z)
    for x, z in guard_points():                                            # M4 threads for the standoffs of the guard
        part -= cyl("y", P.M4_TAP, y0, y0 + 8.0, x, wz + z)
    # rear: flat face and hole for the KF40 pump port
    part -= cyl("y", P.C_PORT_FLAT_D, P.C_PORT_FLAT_Y, P.C_OD, 0, P.C_PORT_Z)
    part -= cyl("y", P.KF40_PORT, 0, P.C_OD, 0, P.C_PORT_Z)
    for x, z in circle_points(P.KF40_BULKHEAD_PCD, 6, 30):                 # M5 threads for the bulkhead clamp
        part -= cyl("y", P.M5_TAP, P.C_PORT_FLAT_Y - 10.0, P.C_PORT_FLAT_Y, x, P.C_PORT_Z + z)
    # floor: the cathode, and the screws of the base ring
    part = cathode_holes(part)
    for x, y in circle_points(P.C_BASE_PCD, 4, 45):
        part -= cyl("z", P.M6_TAP, Z_BOTTOM, Z_BOTTOM + 15.0, x, y)        # below the wall, not below the floor
    # two M6 threads from the outside: earth wire (low) and lid braid (high)
    part -= _radial_thread(EARTH_ANGLE, 20.0, P.M6_TAP, 12.0, 16.0)
    part -= _radial_thread(BRAID_ANGLE, Z_TOP - 17.0, P.M6_TAP, 12.0, 16.0)
    return part


def lid():
    """Local z = 0 is the face that lies on the rim. The boss goes into the bore (-z)."""
    part = cyl("z", P.C_OD, 0, P.C_LID_T) + cyl("z", P.C_LID_BOSS_D, -P.C_LID_BOSS, 0)
    for x, y in circle_points(P.HOLDER_PCD, 3, 90):                        # M4 threads for the rods
        part -= cyl("z", P.M4_TAP, -P.C_LID_BOSS, -P.C_LID_BOSS + 8.0, x, y)
    part -= cyl("z", P.M5_TAP, P.C_LID_T - 6.0, P.C_LID_T)                 # M5 thread for the knob
    part -= cyl("z", P.M5_TAP, P.C_LID_T - 6.0, P.C_LID_T, 0, P.C_OD / 2 - 6.0)   # M5 thread for the earth braid
    return part


def shield_tube():
    part = tube("z", C.SHIELD_OD, C.SHIELD_ID, 0, P.C_TUBE_TOP)
    part += tube("z", P.SHIELD_FOOT_D, C.SHIELD_ID, 0, P.SHIELD_FOOT_T)
    part += tube("z", P.C_FLANGE_D, C.SHIELD_ID, Z_TUBE_FLANGE - P.C_TUBE_FLANGE_T, Z_TUBE_FLANGE)
    for x, y in circle_points(P.SHIELD_PCD, 3, FOOT_ANGLE):
        part -= cyl("z", P.M3_CLEAR, 0, P.SHIELD_FOOT_T, x, y)             # screws into the floor
        part -= cyl("z", 7.0, Z_TUBE_FLANGE - P.C_TUBE_FLANGE_T, Z_TUBE_FLANGE, x, y)   # a driver goes past the flange
    for x, y in circle_points(P.C_CAP_PCD, 3, CAP_ANGLE):                  # M3 threads for the cap, open at both ends
        part -= cyl("z", P.M3_TAP, Z_TUBE_FLANGE - P.C_TUBE_FLANGE_T, Z_TUBE_FLANGE, x, y)
    for i in range(3):                                                     # pump-out holes near the foot
        part -= Rot(0, 0, 30 + 120 * i) * cyl("x", 3.0, C.SHIELD_ID / 2 - 1, C.SHIELD_OD / 2 + 1, 0, 9.0)
    return part


def shield_cap():
    z0 = Z_TUBE_FLANGE
    lip0, lip1 = C.Z_SHIELD_LIP, C.Z_SHIELD_LIP + P.SHIELD_WALL
    part = tube("z", P.C_FLANGE_D, C.SHIELD_ID, z0, z0 + P.C_CAP_FLANGE_T)
    part -= cyl("z", C.SHIELD_OD + 0.2, z0, z0 + P.C_SPIGOT + 0.2)         # fits over the top of the tube
    part += tube("z", C.SHIELD_OD, C.SHIELD_ID, z0 + P.C_CAP_FLANGE_T, lip0)
    part += tube("z", C.SHIELD_OD, P.SHIELD_OPEN_D, lip0, lip1)            # lip: hides the clamp ring from the plasma
    part += tube("z", P.CHIMNEY_ID + 2 * P.CHIMNEY_WALL, P.CHIMNEY_ID, lip1, Z_CHIMNEY)
    for x, y in circle_points(P.C_CAP_PCD, 3, CAP_ANGLE):
        part -= cyl("z", P.M3_CLEAR, z0, z0 + P.C_CAP_FLANGE_T, x, y)
    return part


def base_ring():
    z1 = Z_BOTTOM
    z0 = z1 - P.C_BASE_H
    part = tube("z", P.C_BASE_D, P.C_BASE_D - 2 * P.C_BASE_WALL, z0, z1)
    part += tube("z", P.C_BASE_D, P.C_BASE_OPEN_D, z1 - P.C_BASE_FLANGE_T, z1)
    for x, y in circle_points(P.C_BASE_PCD, 4, 45):
        part -= cyl("z", P.M6_CLEAR, z1 - P.C_BASE_FLANGE_T, z1, x, y)
    w, h = P.C_DOOR_W / 2, P.C_DOOR_H - P.C_DOOR_W / 2                     # opening at the rear, with a round top
    part -= box(-w, w, 0, P.C_OD, z0, z0 + h)
    part -= cyl("y", P.C_DOOR_W, 0, P.C_OD, 0, z0 + h)
    return part


def guard():
    """Local: the plate is in the x-z plane, its centre on the window axis, y from 0 (back) to -GUARD_T (front)."""
    w, h = P.GUARD_W / 2, P.GUARD_H / 2
    part = box(-w, w, -P.GUARD_T, 0, -h, h)
    for x, z in guard_points():
        part -= cyl("y", P.M4_CLEAR, -P.GUARD_T, 0, x, z)
    return part


def target_key():
    """Local z = 0 is the face that lies on the clamp ring. Two steel pins of 2 mm go into the two holes."""
    part = cyl("z", P.RING_NUT_D, 0, 12.0) + cyl("z", 22.0, 12.0, P.KEY_L) + cyl("x", 14.0, -55.0, 55.0, 0, P.KEY_L - 7.0)
    for x in (-P.KEY_PIN_X, P.KEY_PIN_X):
        part -= cyl("z", 2.0, 0, 8.0, x, 0)
    return part
