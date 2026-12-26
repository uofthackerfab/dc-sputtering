"""Chip holder. It hangs from the lid on three threaded rods, and the chip looks down at the target.

holder   aluminium disc. The back of the chip lies on it.
frame    aluminium frame with a pocket for the chip and a window. Two screws hold it on the holder.
Local z = 0 is the face of the holder that the chip touches. The target is below (-z).
"""
from .. import params as P
from ..shapes import box, circle_points, cyl

FRAME_SCREWS = [(-P.CHIP / 2 - 9, 0), (P.CHIP / 2 + 9, 0)]


def holder():
    part = cyl("z", P.HOLDER_D, 0, P.HOLDER_T)
    for x, y in circle_points(P.HOLDER_PCD, 3, 90):
        part -= cyl("z", P.M4_CLEAR, 0, P.HOLDER_T, x, y)
    for x, y in circle_points(P.HOLDER_PCD, 3, 30):               # gas can pass
        part -= cyl("z", 10.0, 0, P.HOLDER_T, x, y)
    for x, y in FRAME_SCREWS:
        part -= cyl("z", P.M3_TAP, 0, P.HOLDER_T, x, y)
    return part


def frame():
    h = P.CHIP / 2 + 0.2
    w = P.FRAME_WINDOW / 2
    part = cyl("z", P.FRAME_D, -P.FRAME_T, 0)
    part -= box(-h, h, -h, h, -P.POCKET, 0)                       # pocket: the chip is loose, not clamped
    part -= box(-w, w, -w, w, -P.FRAME_T, 0)                      # window
    for x, y in FRAME_SCREWS:
        part -= cyl("z", P.M3_CLEAR, -P.FRAME_T, 0, x, y)
    return part


def chip():
    h = P.CHIP / 2
    return box(-h, h, -h, h, -P.CHIP_T, 0)


def rods(z_from, z_to):
    """Three M4 threaded rods between two heights (local z)."""
    out = None
    for x, y in circle_points(P.HOLDER_PCD, 3, 90):
        s = cyl("z", P.ROD_D, z_from, z_to, x, y)
        out = s if out is None else out + s
    return out
