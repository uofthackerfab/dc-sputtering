"""The cathode: the part that holds the target at high voltage.

Parts, from the chamber to the air side:
  ground_shield   earthed tube around the stem. No plasma can burn in the narrow gap.
  clamp_ring      screws on the stem and holds the target.
  target          the metal to deposit (bought).
  body            aluminium stem with a collar. It is the vacuum wall and the heat path.
  carrier, yoke   aluminium disc that holds seven magnets, and the steel disc behind it.
  rod             aluminium rod that holds the magnets up. Its foot screws into the body and has the contact pin.
  insulator       PEEK flange between the body (high voltage) and the plate (earth).
  pad             silicone thermal pad: lets heat through, insulates.
  cover           earthed aluminium cup. It carries the SHV jack. With the cover off, the body has no supply.
  shroud          PTFE tube around the spring contact in the cover. A finger cannot touch the contact.
"""
from build123d import Rot

from .. import params as P
from ..shapes import circle_points, cyl, tube

Z_PLATE = -P.PLATE_T                          # air face of the plate
Z_INS = Z_PLATE - P.INS_T                     # lower face of the insulator = upper face of the collar
Z_BODY = Z_INS - P.COLLAR_T                   # lower face of the body
Z_SEAT = P.TARGET_Z - P.TARGET_SEAT           # the target sits here
Z_TARGET = Z_SEAT + P.TARGET_T                # sputtered surface of a new target
Z_BORE = Z_SEAT - P.WALL                      # end of the magnet bore
Z_RING_TOP = Z_TARGET + P.LIP_T
Z_FLOOR = Z_BODY - P.PAD_T                    # inner face of the cover floor
Z_FOOT = Z_BODY + P.FOOT_DEPTH                # upper end of the M33 thread = shoulder for the rod
SHIELD_ID = P.RING_NUT_D + 2 * P.SHIELD_GAP
SHIELD_OD = SHIELD_ID + 2 * P.SHIELD_WALL
Z_SHIELD_LIP = Z_RING_TOP + P.SHIELD_GAP      # lower side of the shield lip
Z_MAGNET_TOP = Z_BORE - P.MAGNET_PLAY
Z_YOKE = Z_MAGNET_TOP - P.OUTER_H             # top of the yoke
SPACER_ANGLE, SCREW_ANGLE = 30, 90            # start angles of the cover spacers and the insulator screws


def _groove(z_face, oring, down=True):
    """Ring-shaped groove for an O-ring in a flat face at z_face."""
    inner, cs = oring
    depth, width = P.GROOVE_DEPTH[cs], P.GROOVE_WIDTH[cs]
    z0, z1 = (z_face - depth, z_face) if down else (z_face, z_face + depth)
    return tube("z", inner + 2 * width, inner, z0, z1)


def body():
    part = cyl("z", P.STEM_D, Z_BODY, P.TARGET_Z - P.THREAD_L)
    part += cyl("z", P.THREAD_D, P.TARGET_Z - P.THREAD_L, P.TARGET_Z)        # M36 x 1.5, thread not modelled
    part += cyl("z", P.COLLAR_D, Z_BODY, Z_INS)
    part -= cyl("z", P.TARGET_D + 0.2, Z_SEAT, P.TARGET_Z)                    # recess that centres the target
    part -= cyl("z", P.BORE_D, Z_BODY, Z_BORE)                                # bore for the magnets
    part -= cyl("z", P.FOOT_THREAD_D, Z_BODY, Z_FOOT)                         # M33 x 1.5, thread not modelled
    part -= _groove(Z_INS, P.STEM_ORING)
    for x, y in circle_points(P.COLLAR_PCD, 6):
        part -= cyl("z", P.M4_CLEAR, Z_BODY, Z_INS, x, y)
        part -= cyl("z", P.M4_HEAD_D + 0.6, Z_BODY, Z_BODY + P.M4_HEAD_H, x, y)   # screw heads below the pad face
    return part


def insulator():
    part = cyl("z", P.INS_D, Z_INS, Z_PLATE)
    part += cyl("z", P.INS_NECK_D, Z_PLATE, -P.INS_NECK_DROP)
    part -= cyl("z", P.STEM_D + 0.3, Z_INS, 0)
    part -= _groove(Z_PLATE, P.PLATE_ORING)
    for x, y in circle_points(P.COLLAR_PCD, 6):                               # blind threads for the collar screws
        part -= cyl("z", P.M4_TAP, Z_INS, Z_INS + P.BLIND_M4_PEEK, x, y)
    for x, y in circle_points(P.INS_PCD, 3, SCREW_ANGLE):                     # three screws hold it on the plate
        part -= cyl("z", P.M4_CLEAR, Z_INS, Z_PLATE, x, y)
        part -= cyl("z", P.M4_HEAD_D + 0.6, Z_INS, Z_INS + P.INS_HEAD_POCKET, x, y)
    for x, y in circle_points(P.INS_PCD, 3, SPACER_ANGLE):                    # the three cover screws go through
        part -= cyl("z", P.M4_CLEAR, Z_INS, Z_PLATE, x, y)
    return part


def clamp_ring():
    part = tube("z", P.RING_NUT_D, P.THREAD_D, P.TARGET_Z - P.THREAD_L + 1, Z_TARGET)
    part += tube("z", P.RING_NUT_D, P.EXPOSED_D, Z_TARGET, Z_RING_TOP)
    for x in (-15.5, 15.5):                                                   # holes for a face pin spanner
        part -= cyl("z", 2.2, Z_RING_TOP - 2.0, Z_RING_TOP, x, 0)
    return part


def target():
    return cyl("z", P.TARGET_D, Z_SEAT, Z_TARGET)


def ground_shield():
    part = tube("z", SHIELD_OD, SHIELD_ID, 0, Z_SHIELD_LIP)
    part += tube("z", SHIELD_OD, P.SHIELD_OPEN_D, Z_SHIELD_LIP, Z_SHIELD_LIP + P.SHIELD_WALL)
    part += tube("z", P.SHIELD_FOOT_D, SHIELD_ID, 0, P.SHIELD_FOOT_T)
    for x, y in circle_points(P.SHIELD_PCD, 3, 90):
        part -= cyl("z", P.M3_CLEAR, 0, P.SHIELD_FOOT_T, x, y)
    for i in range(3):                                                        # pump-out holes near the foot
        part -= Rot(0, 0, 30 + 120 * i) * cyl("x", 3.0, SHIELD_ID / 2 - 1, SHIELD_OD / 2 + 1, 0, 9.0)
    return part


def carrier():
    """Aluminium disc with one hole for the centre magnets and six holes for the outer magnets."""
    part = cyl("z", P.CARRIER_D, Z_YOKE, Z_MAGNET_TOP)
    part -= cyl("z", P.CENTRE_D + 0.1, Z_YOKE, Z_MAGNET_TOP)
    for x, y in circle_points(2 * P.OUTER_R, P.OUTER_N):
        part -= cyl("z", P.OUTER_D + 0.1, Z_YOKE, Z_MAGNET_TOP, x, y)
    return part


def magnets():
    part = cyl("z", P.CENTRE_D, Z_YOKE, Z_MAGNET_TOP)
    for x, y in circle_points(2 * P.OUTER_R, P.OUTER_N):
        part += cyl("z", P.OUTER_D, Z_YOKE, Z_MAGNET_TOP, x, y)
    return part


def yoke():
    return cyl("z", P.CARRIER_D, Z_YOKE - P.YOKE_T, Z_YOKE)


def rod():
    """Rod with a threaded foot. The shoulder of the foot stops on the end of the M33 thread in the body."""
    part = cyl("z", P.CARRIER_D, Z_FOOT, Z_YOKE - P.YOKE_T)
    part += cyl("z", P.FOOT_THREAD_D - 0.2, Z_FOOT - P.FOOT_L, Z_FOOT)
    part += cyl("z", P.PIN_D, Z_FOOT - P.FOOT_L - P.PIN_L, Z_FOOT - P.FOOT_L)
    for x in (-11.0, 11.0):                                                   # holes for a pin spanner
        part -= cyl("z", P.STUD_HOLE_SPANNER, Z_FOOT - P.FOOT_L, Z_FOOT - P.FOOT_L + 4, x, 0)
    return part


def pad():
    return tube("z", P.PAD_D, P.PAD_HOLE, Z_FLOOR, Z_BODY)


def spacers():
    """Three plain spacers between the insulator and the cover floor. The cover screws go through them."""
    out = None
    for x, y in circle_points(P.INS_PCD, 3, SPACER_ANGLE):
        s = tube("z", P.SPACER_D, P.M4_CLEAR, Z_FLOOR, Z_INS, x, y)
        out = s if out is None else out + s
    return out


def cover():
    z0 = Z_FLOOR - P.COVER_FLOOR
    part = cyl("z", P.COVER_D, z0, Z_FLOOR)
    part += tube("z", P.COVER_D, P.COVER_D - 2 * P.COVER_WALL, Z_FLOOR, Z_PLATE)
    for x, y in circle_points(P.INS_PCD, 3, SPACER_ANGLE):
        part -= cyl("z", P.M4_CLEAR, z0, Z_FLOOR, x, y)
    part -= cyl("z", P.SHV_THREAD, z0, Z_FLOOR)                               # thread for the SHV jack
    return part


def shroud():
    return tube("z", P.SHROUD_OD, P.SHROUD_ID, Z_FLOOR, Z_BODY + P.SHROUD_TOP)


def jack():
    """SHV jack in the cover floor, with its spring contact. Simple shape [E]."""
    z0 = Z_FLOOR - P.COVER_FLOOR
    part = cyl("z", P.SHV_THREAD, z0, Z_FLOOR)
    part += cyl("z", 19.0, z0 - 3.0, z0) + cyl("z", 14.0, z0 - 25.0, z0 - 3.0)   # outside: flange and connector
    part += cyl("z", 7.0, Z_FLOOR, Z_BODY + 2.0)                              # inside: insulator
    part += cyl("z", 2.5, Z_BODY + 2.0, Z_FOOT - P.FOOT_L - P.PIN_L)          # spring contact, compressed
    return part
