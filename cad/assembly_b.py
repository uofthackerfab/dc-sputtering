"""Design B: the same cathode below a glass bell jar with a guard. For comparison with design A.

Run from the repository root:  uv run python -m cad.assembly_b
Axes: x = right, y = rear, z = up. z = 0 is the top face of the base plate.
"""
from pathlib import Path

from build123d import Pos, Rot

from . import assembly as A
from . import params as P
from . import purchased as B
from .parts import base_b, cathode as C, substrate

ROOT = Path(__file__).resolve().parent.parent
Z_CHIP = C.Z_TARGET + P.THROW
Z_HOLDER = Z_CHIP + P.CHIP_T
ALLOWED = A.ALLOWED + [{"holder rods", "base plate"}]


def parts():
    flip = Rot(180, 0, 0)
    out = [("base plate", A.METAL, base_b.plate()), ("legs", A.STEEL, base_b.legs())] + A.cathode_parts()
    out += [
        ("holder rods", A.STEEL, substrate.rods(-5.0, Z_HOLDER + P.HOLDER_T + 6)),
        ("chip holder", A.METAL, Pos(0, 0, Z_HOLDER) * substrate.holder()),
        ("chip", A.CHIPC, Pos(0, 0, Z_HOLDER) * substrate.chip()),
        ("mask frame", A.EARTH, Pos(0, 0, Z_HOLDER) * substrate.frame()),
        ("bell jar", A.GLASS, B.bell_jar()),
        ("guard", A.GLASS, B.guard()),
        ("pump port", A.METAL, Pos(0, base_b.PORT_R, -base_b.PLATE_T) * flip * B.kf40_stub()),
        ("service port", A.METAL, Pos(0, -base_b.PORT_R, -base_b.PLATE_T) * flip * B.kf40_stub()),
    ]
    return out


def main():
    items = parts()
    for name, _, s in items:
        b = s.bounding_box()
        print(f"{name:16s} {b.min.X:7.1f}..{b.max.X:6.1f} {b.min.Y:7.1f}..{b.max.Y:6.1f} {b.min.Z:7.1f}..{b.max.Z:6.1f}")
    bad = A.collisions(items, allowed=ALLOWED)
    for a, b, v in bad:
        print(f"COLLISION  {a}  /  {b}  {v:.0f} mm3")
    print("no collisions" if not bad else f"{len(bad)} collisions")
    A.write(items, ROOT / "assembly", "design_b")


if __name__ == "__main__":
    main()
