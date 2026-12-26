"""Simple shapes of the bought parts, for the layout and the collision check. Not for manufacture.

Dimensions: [V] from the vendor tables in docs/sources.md, [E] estimate for the picture only.
"""
from build123d import Pos, Rot

from . import params as P
from .shapes import box, cyl, tube

KF40_OD, KF40_BORE, KF40_TUBE = 55.0, 41.0, 44.5      # [V] flange and bore; [E] tube
KF16_OD, KF16_BORE, KF16_TUBE = 30.0, 17.0, 19.0


def cross():
    """ISO-K DN100 4-way cross. Origin at its centre. The run is along z, the branches along y."""
    a, od, bore, t = P.CROSS_A, P.ISO100_TUBE_OD, P.ISO100_TUBE_ID, P.ISO100_T
    part = cyl("z", od, -a, a) + cyl("y", od, -a, a)
    for axis in ("z", "y"):
        for s in (-1, 1):
            lo, hi = sorted((s * (a - t), s * a))
            part += cyl(axis, P.ISO100_OD, lo, hi)
    part = part - cyl("z", bore, -a, a) - cyl("y", bore, -a, a)
    for axis in ("z", "y"):                                   # recess for the lip of the centering ring
        for s in (-1, 1):
            lo, hi = sorted((s * (a - P.RECESS), s * a))
            part -= cyl(axis, P.RECESS_D, lo, hi)
    return part


def centering_ring():
    """Centering ring with its O-ring, as one body. z = 0 is the middle of the ring."""
    lip = tube("z", P.RING_LIP_OD, P.RING_LIP_ID, -P.RING_T / 2 - P.RING_LIP, P.RING_T / 2 + P.RING_LIP)
    return lip + tube("z", 118.0, P.RING_LIP_OD, -P.RING_T / 2, P.RING_T / 2)


def reducer_kf40(length=40.0):
    """ISO100 flange with a KF40 port. z = 0 is the sealing face; the port points to +z."""
    part = cyl("z", P.ISO100_OD, 0, P.ISO100_T) + cyl("z", KF40_TUBE, P.ISO100_T, length - 5)
    part += cyl("z", KF40_OD, length - 5, length)
    return part - cyl("z", KF40_BORE, 0, length) - cyl("z", P.RECESS_D, 0, P.RECESS)


def viewport_kf40():
    """KF40 viewport. z = 0 is the sealing face; the glass is at +z."""
    return tube("z", KF40_OD, 32.0, 0, 13.0) + cyl("z", 32.0, 5.0, 9.0)


def window_cover():
    """Polycarbonate disc in front of the viewport [S-WINDOW]."""
    return cyl("z", 70.0, 0, 6.0)


def kf40_tee():
    """KF40 tee. Origin at the centre. Run along z, branch along +x. Each arm is 65 long [E]."""
    arm = 65.0
    part = cyl("z", KF40_TUBE, -arm, arm) + cyl("x", KF40_TUBE, 0, arm)
    for s in (-1, 1):
        lo, hi = sorted((s * (arm - 5), s * arm))
        part += cyl("z", KF40_OD, lo, hi)
    part += cyl("x", KF40_OD, arm - 5, arm)
    return part - cyl("z", KF40_BORE, -arm, arm) - cyl("x", KF40_BORE, 0, arm)


def valve_kf40():
    """Manual KF40 shut-off valve, as a block [E]. z = 0 is the inlet face."""
    return cyl("z", KF40_OD, 0, 5) + box(-32, 32, -32, 32, 5, 85) + cyl("z", KF40_OD, 85, 90) + cyl("x", 40, 32, 90, 0, 45)


def small_cross():
    """KF16 6-way cross for the small parts [E]. Origin at the centre. Arms 40 long."""
    arm = 40.0
    part = None
    for axis in ("x", "y", "z"):
        for s in (-1, 1):
            lo, hi = sorted((0, s * arm))
            piece = cyl(axis, KF16_TUBE, lo, hi)
            flo, fhi = sorted((s * (arm - 4), s * arm))
            piece += cyl(axis, KF16_OD, flo, fhi)
            part = piece if part is None else part + piece
    return part


def gauge():
    """Vacuum gauge on a KF16 port [E]. z = 0 is the flange face."""
    return cyl("z", KF16_OD, 0, 4) + cyl("z", 26, 4, 30) + box(-22, 22, -22, 22, 30, 95)


def knob():
    return cyl("z", 12, 0, 6) + cyl("z", 40, 6, 28)


def claw():
    """Single claw clamp with its M8 screw [E]. Origin on the plate, at the screw. The flange is at -x.
    The real claw goes into the groove in the rim of the flange; that groove is not in this model."""
    return box(-7.3, 10, -10, 10, 0, 16) + cyl("z", 13, 16, 24)


JAR_OD = 260.0              # [V] bell jar, 10.25 inch


def bell_jar(od=JAR_OD, height=305.0, wall=6.0):
    """Glass bell jar, 10.25 x 12 inch [V]. z = 0 is the rim. Design B only."""
    part = cyl("z", od, 0, height - od / 4) + cyl("z", od * 0.8, height - od / 4, height)
    return part - cyl("z", od - 2 * wall, 0, height - od / 4 - wall)


def guard(od=300.0, height=340.0):
    """Guard around the bell jar: a cage [E]. Design B only."""
    return tube("z", od, od - 4.0, 0, height) + cyl("z", od, height - 3, height)


def kf40_stub(length=40.0):
    """KF40 half nipple below a plate. z = 0 is the plate face; the flange is at +z."""
    part = cyl("z", 75.0, 0, 8.0) + cyl("z", KF40_TUBE, 8.0, length - 5) + cyl("z", KF40_OD, length - 5, length)
    return part - cyl("z", KF40_BORE, 0, length)


# --- Design C ---

def halo_flange():
    """HALO ISO-100 window, stainless ISO-K flange [V outside size; E inside]. z = 0 is the sealing face."""
    return tube("z", P.ISO100_OD, 92.0, 0, P.ISO100_T) - cyl("z", P.RECESS_D, 0, P.RECESS)


def halo_trim():
    """Aluminium trim ring that holds the glass [E]."""
    part = tube("z", P.HALO_TRIM_D, P.HALO_VIEW, P.ISO100_T, P.HALO_T)
    return part - cyl("z", 100.6, P.ISO100_T, P.ISO100_T + P.HALO_GLASS_T + 0.2)


def halo_glass():
    """Tempered glass pane, 3/8 inch [V thickness; E diameter]."""
    return cyl("z", 100.0, P.ISO100_T, P.ISO100_T + P.HALO_GLASS_T)


def glass_disc():
    """Glass disc that takes the metal in place of the window. z = 0 is the face on the ledge; the disc is at +z."""
    return cyl("z", P.DISC_D, 0, P.DISC_T)


def bulkhead_clamp():
    """KF40 bulkhead clamp [E]. z = 0 is the flat face of the chamber; the clamp is at +z."""
    return tube("z", 78.0, KF40_OD + 0.6, 0, 4.0) + tube("z", 78.0, KF40_TUBE + 1.5, 4.0, 10.0)


def standoff(length=P.STANDOFF):
    """M4 standoff with the head of its screw [E]. z = 0 is the face of the chamber."""
    return cyl("z", P.STANDOFF_D, 0, length) + cyl("z", 7.0, length + P.GUARD_T, length + P.GUARD_T + 2.5)
