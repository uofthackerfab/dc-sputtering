"""Put the parts of design A in position. Check for collisions. Write STEP and GLB files.

Run from the repository root:  uv run python -m cad.assembly
Axes: x = right, y = rear, z = up. z = 0 is the vacuum face of the base plate at the cathode.
"""
from itertools import combinations
from pathlib import Path

from build123d import Color, Compound, Pos, Rot, export_gltf, export_step

from . import params as P
from . import purchased as B
from .parts import base, cathode as C, substrate
from .shapes import circle_points

ROOT = Path(__file__).resolve().parent.parent

# --- Heights ---
Z_SEAL = P.RECESS                                   # sealing face of the base plate
Z_CROSS = Z_SEAL + P.RING_T + P.CROSS_A             # centre of the cross
Z_LID_SEAL = Z_CROSS + P.CROSS_A + P.RING_T         # sealing face of the lid
Z_LID = Z_LID_SEAL + P.RECESS                       # vacuum face of the lid
Z_CHIP = C.Z_TARGET + P.THROW                       # the surface that gets the film
Z_HOLDER = Z_CHIP + P.CHIP_T                        # the face of the holder that the chip touches
Y_FRONT = -(P.CROSS_A + P.RING_T)                   # sealing face of the front port
Y_REAR = P.CROSS_A + P.RING_T

METAL, STEEL, HV, PEEK, PADC, GLASS, TARGETC, CHIPC, EARTH, MAGNET = (
    "#c9ccd1", "#9aa1ab", "#c2452d", "#d8c9a3", "#5aa7c7", "#9fd6e8", "#e0a020", "#44506a", "#6f7d8c", "#3d4654")


def cathode_parts():
    return [
        ("ground shield", EARTH, C.ground_shield()),
        ("clamp ring", HV, C.clamp_ring()),
        ("target", TARGETC, C.target()),
        ("cathode body", HV, C.body()),
        ("magnets", MAGNET, C.magnets()),
        ("magnet carrier", METAL, C.carrier()),
        ("magnet yoke", STEEL, C.yoke()),
        ("magnet rod", HV, C.rod()),
        ("insulator", PEEK, C.insulator()),
        ("thermal pad", PADC, C.pad()),
        ("earth screws", STEEL, C.earth_screws()),
        ("cathode cover", EARTH, C.cover()),
        ("contact shroud", PEEK, C.shroud()),
        ("SHV jack", STEEL, C.jack()),
    ]


def parts():
    """Return [(name, colour, solid)] with each solid in its final position."""
    front, rear = Rot(90, 0, 0), Rot(-90, 0, 0)     # turn +z to the front (-y) / to the rear (+y)
    out = [("base plate", METAL, base.base_plate()), ("legs", STEEL, base.legs())] + cathode_parts()
    for i, (x, y) in enumerate(circle_points(P.CLAW_PCD, 4, 0)):
        out.append((f"claw {i+1}", STEEL, Pos(x, y, Z_SEAL) * Rot(0, 0, 90 * i) * B.claw()))
    out += [
        ("ring bottom", STEEL, Pos(0, 0, Z_SEAL + P.RING_T / 2) * B.centering_ring()),
        ("cross", METAL, Pos(0, 0, Z_CROSS) * B.cross()),
        ("ring top", STEEL, Pos(0, 0, Z_LID_SEAL - P.RING_T / 2) * B.centering_ring()),
        ("lid", METAL, Pos(0, 0, Z_LID) * base.lid()),
        ("lid knob", STEEL, Pos(0, 0, Z_LID + P.LID_T - P.RECESS) * B.knob()),
        ("holder rods", STEEL, Pos(0, 0, Z_HOLDER) * substrate.rods(-8.0, Z_LID - Z_HOLDER)),
        ("chip holder", METAL, Pos(0, 0, Z_HOLDER) * substrate.holder()),
        ("chip", CHIPC, Pos(0, 0, Z_HOLDER) * substrate.chip()),
        ("mask frame", EARTH, Pos(0, 0, Z_HOLDER) * substrate.frame()),
        # front port: window
        ("ring front", STEEL, Pos(0, Y_FRONT + P.RING_T / 2, Z_CROSS) * front * B.centering_ring()),
        ("front reducer", METAL, Pos(0, Y_FRONT, Z_CROSS) * front * B.reducer_kf40()),
        ("viewport", GLASS, Pos(0, Y_FRONT - 40 - 2, Z_CROSS) * front * B.viewport_kf40()),
        ("window cover", GLASS, Pos(0, Y_FRONT - 40 - 2 - 13 - 4, Z_CROSS) * front * B.window_cover()),
        # rear port: pump and small parts
        ("ring rear", STEEL, Pos(0, Y_REAR - P.RING_T / 2, Z_CROSS) * rear * B.centering_ring()),
        ("rear reducer", METAL, Pos(0, Y_REAR, Z_CROSS) * rear * B.reducer_kf40()),
        ("service tee", METAL, Pos(0, Y_REAR + 40 + 2 + 65, Z_CROSS) * rear * B.kf40_tee()),
        ("pump valve", STEEL, Pos(0, Y_REAR + 40 + 2 + 130 + 2, Z_CROSS) * rear * B.valve_kf40()),
        ("small-part cross", METAL, Pos(65 + 2 + 30 + 40, Y_REAR + 40 + 2 + 65, Z_CROSS) * B.small_cross()),
        ("gauge", EARTH, Pos(65 + 2 + 30 + 40, Y_REAR + 40 + 2 + 65, Z_CROSS + 42) * B.gauge()),
    ]
    return out


# Pairs that thread into each other or touch by design.
ALLOWED = [{"cathode body", "clamp ring"}, {"cathode body", "magnet rod"}, {"cathode cover", "SHV jack"},
           {"holder rods", "lid"}, {"holder rods", "chip holder"}, {"magnets", "magnet carrier"}]


def collisions(items, limit=1.0, allowed=ALLOWED):
    """Return [(name, name, volume)] for each pair that overlaps by more than `limit` mm3."""
    boxes = [s.bounding_box() for _, _, s in items]
    bad = []
    for i, j in combinations(range(len(items)), 2):
        a, b = boxes[i], boxes[j]
        if {items[i][0], items[j][0]} in allowed:
            continue
        if (a.min.X > b.max.X or b.min.X > a.max.X or a.min.Y > b.max.Y or b.min.Y > a.max.Y
                or a.min.Z > b.max.Z or b.min.Z > a.max.Z):
            continue
        common = items[i][2] & items[j][2]
        vol = common.volume if common else 0
        if vol > limit:
            bad.append((items[i][0], items[j][0], vol))
    return bad


def gaps():
    """Smallest distances between high-voltage metal and earthed metal, in millimetres."""
    hv = C.body() + C.clamp_ring() + C.rod()
    rows = []
    for name, solid in (("ground shield", C.ground_shield()), ("base plate", base.base_plate()),
                        ("cathode cover", C.cover()), ("earth screws", C.earth_screws())):
        rows.append((name, hv.distance_to(solid)))
    return rows


def write(items, out, name):
    solids = []
    for label, colour, s in items:
        s.label, s.color = label, Color(colour)
        solids.append(s)
    out.mkdir(parents=True, exist_ok=True)
    asm = Compound(label=name, children=solids)
    export_step(asm, str(out / f"{name}.step"))
    export_gltf(asm, str(out / f"{name}.glb"), binary=True, linear_deflection=0.1, angular_deflection=0.5)


def main():
    items = parts()
    print(f"{'part':20s} {'x':>15s} {'y':>15s} {'z':>15s}")
    for name, _, s in items:
        b = s.bounding_box()
        print(f"{name:20s} {b.min.X:7.1f}..{b.max.X:6.1f} {b.min.Y:7.1f}..{b.max.Y:6.1f} {b.min.Z:7.1f}..{b.max.Z:6.1f}")
    print(f"\ntarget surface z = {C.Z_TARGET:.1f}   chip surface z = {Z_CHIP:.1f}   distance = {Z_CHIP - C.Z_TARGET:.1f} mm"
          f"   window axis z = {Z_CROSS:.1f}   lid vacuum face z = {Z_LID:.1f}")
    print("\nSmallest distance from high-voltage metal to earthed metal:")
    for name, d in gaps():
        print(f"  {name:16s} {d:5.1f} mm")
    bad = collisions(items)
    for a, b, v in bad:
        print(f"COLLISION  {a}  /  {b}  {v:.0f} mm3")
    print("no collisions" if not bad else f"{len(bad)} collisions")
    write(items, ROOT / "assembly", "design_a")


if __name__ == "__main__":
    main()
