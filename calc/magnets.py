"""Magnetic field of the cathode magnets at the target surface.

Run from the repository root:  uv run python -m calc.magnets

A magnetron needs a field parallel to the target surface. The electrons stay where the field
lines are parallel to the surface, and the target erodes there (the erosion ring).

Model: one cylinder magnet in the centre and six small cylinder magnets on a circle around it, with
opposite poles up. The steel plate behind the magnets (the yoke) is not in the model. Two cases give
the limits:
  no yoke          the magnets alone: lower limit
  perfect yoke     each magnet with its mirror image below the plate: upper limit
"""
import magpylib as magpy
import numpy as np

from cad import params as P

# Magnet set [mm]. Remanence in mT. See docs/05-parts.md for the parts.
BR = 1310.0                     # N42SH, typical remanence [S-MAGNET]
# The dimensions have one place only: cad/params.py.
CENTRE_D, CENTRE_H = P.CENTRE_D, P.CENTRE_H     # two 3/8 x 1/8 inch discs, one on the other
OUTER_D, OUTER_H = P.OUTER_D, P.OUTER_H         # 1/4 x 1/4 inch cylinders
OUTER_N, OUTER_R = P.OUTER_N, P.OUTER_R         # number, and radius of the circle of their centres
WALL = P.WALL                   # aluminium wall between the magnets and the target
TARGET_T = P.TARGET_T           # 1/8 inch target
GAP = P.MAGNET_PLAY             # play between the magnets and the wall


def magnets(mirror):
    """Magnet tops at z = 0. With mirror=True each magnet has twice the height (image in the yoke)."""
    k = 2 if mirror else 1
    items = [magpy.magnet.Cylinder(polarization=(0, 0, BR / 1000), dimension=(CENTRE_D, CENTRE_H * k),
                                   position=(0, 0, -CENTRE_H * k / 2))]
    for i in range(OUTER_N):
        a = 2 * np.pi * i / OUTER_N
        items.append(magpy.magnet.Cylinder(polarization=(0, 0, -BR / 1000), dimension=(OUTER_D, OUTER_H * k),
                                           position=(OUTER_R * np.cos(a), OUTER_R * np.sin(a), -OUTER_H * k / 2)))
    return magpy.Collection(*items)


def field(z, mirror, angle=0.0, r=np.linspace(0.0, 14.0, 141)):
    """Return r, B parallel (gauss), B normal (gauss) at height z above the magnet tops, along one radius."""
    points = np.column_stack((r * np.cos(angle), r * np.sin(angle), np.full_like(r, z)))
    b = magnets(mirror).getB(points) * 1e4            # tesla to gauss
    return r, b[:, 0] * np.cos(angle) + b[:, 1] * np.sin(angle), b[:, 2]


def summary(z, mirror, angle=0.0):
    """Radius of the erosion ring (where the field is parallel to the surface) and the field there."""
    r, bpar, bz = field(z, mirror, angle)
    cross = np.where(np.diff(np.sign(bz)) != 0)[0]
    if len(cross) == 0:
        return None, 0.0
    i = cross[0]
    return r[i], abs(bpar[i])


def main():
    print(f"Magnets: centre {CENTRE_D} x {CENTRE_H} mm, {OUTER_N} x {OUTER_D} x {OUTER_H} mm on a {2*OUTER_R} mm circle, Br {BR:.0f} mT")
    print(f"{'surface':28s} {'yoke':8s} {'radius through a magnet':>24s} {'radius between two magnets':>28s}")
    new = []                                        # ring radii on a new target
    for name, z in (("new target (3.2 mm thick)", GAP + WALL + TARGET_T), ("target worn to 1 mm", GAP + WALL + 1.0)):
        for mirror in (False, True):
            cells = []
            for angle in (0.0, np.pi / OUTER_N):
                radius, b_ring = summary(z, mirror, angle)
                cells.append("none" if radius is None else f"{radius:.1f} mm, {b_ring:.0f} G")
                if z == GAP + WALL + TARGET_T and radius is not None:
                    new.append(radius)
            print(f"{name:28s} {'perfect' if mirror else 'none':8s} {cells[0]:>24s} {cells[1]:>28s}")
    # calc/physics.py and calc/design_c.py use P.TRACK_R as the radius of the erosion ring. Stop if it is not a result of this file.
    assert min(new) - 0.05 <= P.TRACK_R <= max(new) + 0.05, f"TRACK_R = {P.TRACK_R} mm is not in {min(new):.1f} to {max(new):.1f} mm"
    print(f"Erosion ring on a new target: {min(new):.1f} to {max(new):.1f} mm. cad/params.py uses TRACK_R = {P.TRACK_R} mm.")
    print("A magnetron usually has 200 to 500 G (20 to 50 mT) parallel to the target [S-MAGNETRON].")


if __name__ == "__main__":
    main()
