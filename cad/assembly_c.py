"""Put the parts of design C in position. Check for collisions, part paths and tool access.

Run from the repository root:  uv run python -m cad.assembly_c
Axes: x = right, y = rear, z = up. z = 0 is the vacuum face of the floor at the cathode.
"""
from pathlib import Path

from build123d import Pos, Rot

from . import assembly as A
from . import params as P
from . import purchased as B
from .parts import cathode as C, chamber_c as K, substrate
from .shapes import box, circle_points, cyl

ROOT = Path(__file__).resolve().parent.parent
Z_CHIP = C.Z_TARGET + P.THROW
Z_HOLDER = Z_CHIP + P.CHIP_T
Y_FLAT = -P.C_POCKET_Y                               # flat face of the window pocket
Y_WINDOW = Y_FLAT - P.RING_T                         # sealing face of the window
Y_GUARD = Y_FLAT - P.STANDOFF                        # back face of the guard
Y_PORT = P.C_PORT_FLAT_Y + P.RING_T                  # sealing face of the tee at the pump port
TRIM, PLASTIC = "#2f55b5", "#2b2f36"
FRONT, REAR = Rot(90, 0, 0), Rot(-90, 0, 0)          # turn +z to the front (-y) / to the rear (+y)
LID_GROUP = ("lid", "lid knob", "holder rods", "chip holder", "chip", "mask frame")
WINDOW_GROUP = ("ring front", "window flange", "window trim", "window glass")


def on_flat(x, z):
    """Position on the flat face of the window pocket; x and z from the window axis."""
    return Pos(x, Y_FLAT, P.C_WINDOW_Z + z) * FRONT


def cathode_parts():
    """The cathode of design A. Only the ground shield is different: it is in two parts."""
    out = [item for item in A.cathode_parts() if item[0] != "ground shield"]
    return [("shield tube", A.EARTH, K.shield_tube()), ("shield cap", A.EARTH, K.shield_cap())] + out


def parts():
    out = [("body", A.METAL, K.body()), ("base ring", PLASTIC, K.base_ring())] + cathode_parts()
    out += [
        ("lid", A.METAL, Pos(0, 0, K.Z_TOP) * K.lid()),
        ("lid knob", A.STEEL, Pos(0, 0, K.Z_TOP + P.C_LID_T) * B.knob()),
        ("holder rods", A.STEEL, Pos(0, 0, Z_HOLDER) * substrate.rods(-8.0, K.Z_LID - Z_HOLDER)),
        ("chip holder", A.METAL, Pos(0, 0, Z_HOLDER) * substrate.holder()),
        ("chip", A.CHIPC, Pos(0, 0, Z_HOLDER) * substrate.chip()),
        ("mask frame", A.EARTH, Pos(0, 0, Z_HOLDER) * substrate.frame()),
        # front: window
        ("glass disc", A.GLASS, Pos(0, Y_FLAT + P.C_RECESS, P.C_WINDOW_Z) * FRONT * B.glass_disc()),
        ("ring front", A.STEEL, Pos(0, Y_FLAT - P.RING_T / 2, P.C_WINDOW_Z) * FRONT * B.centering_ring()),
        ("window flange", A.STEEL, Pos(0, Y_WINDOW, P.C_WINDOW_Z) * FRONT * B.halo_flange()),
        ("window trim", TRIM, Pos(0, Y_WINDOW, P.C_WINDOW_Z) * FRONT * B.halo_trim()),
        ("window glass", A.GLASS, Pos(0, Y_WINDOW, P.C_WINDOW_Z) * FRONT * B.halo_glass()),
        ("guard", A.GLASS, Pos(0, Y_GUARD, P.C_WINDOW_Z) * K.guard()),
    ]
    for i, (x, z) in enumerate(K.claw_points()):
        out.append((f"claw {i+1}", A.STEEL, on_flat(x, z) * Rot(0, 0, P.CLAW_ANGLE + 90 * i) * B.claw()))
    for i, (x, z) in enumerate(K.guard_points()):
        out.append((f"standoff {i+1}", A.STEEL, on_flat(x, z) * B.standoff()))
    out += [
        # rear: pump and small parts, the same parts as in design A
        ("bulkhead clamp", A.STEEL, Pos(0, P.C_PORT_FLAT_Y, P.C_PORT_Z) * REAR * B.bulkhead_clamp()),
        ("service tee", A.METAL, Pos(0, Y_PORT + 65, P.C_PORT_Z) * REAR * B.kf40_tee()),
        ("pump valve", A.STEEL, Pos(0, Y_PORT + 130 + 2, P.C_PORT_Z) * REAR * B.valve_kf40()),
        ("small-part cross", A.METAL, Pos(65 + 2 + 30 + 40, Y_PORT + 65, P.C_PORT_Z) * B.small_cross()),
        ("gauge", A.EARTH, Pos(65 + 2 + 30 + 40, Y_PORT + 65, P.C_PORT_Z + 42) * B.gauge()),
    ]
    return out


# Pairs that thread into each other or touch by design.
ALLOWED = A.ALLOWED + [{"bulkhead clamp", "service tee"}]


def gaps():
    """Smallest distances between high-voltage metal and earthed metal, in millimetres."""
    hv = C.body() + C.clamp_ring() + C.rod()
    return [(name, hv.distance_to(solid)) for name, solid in (
        ("shield tube", K.shield_tube()), ("shield cap", K.shield_cap()), ("body (floor)", K.body()),
        ("cathode cover", C.cover()), ("earth screws", C.earth_screws()))]


def path(items, moving, step, count, skip=(), start=0):
    """Move the parts in `moving` by `step` (x, y, z), `count` times. Return the first overlap, or None."""
    fixed = [(n, s) for n, _, s in items if n not in moving and n not in skip]
    for n, _, s in items:
        if n not in moving:
            continue
        for k in range(start, count + 1):
            moved = Pos(step[0] * k, step[1] * k, step[2] * k) * s
            mb = moved.bounding_box()
            for fn, fs in fixed:
                fb = fs.bounding_box()
                if (mb.min.X > fb.max.X or fb.min.X > mb.max.X or mb.min.Y > fb.max.Y or fb.min.Y > mb.max.Y
                        or mb.min.Z > fb.max.Z or fb.min.Z > mb.max.Z):
                    continue
                common = moved & fs
                if common and common.volume > 1.0:
                    return f"{n} touches {fn} after {k * max(abs(c) for c in step):.0f} mm"
    return None


def tool(items, solid, skip=()):
    """Return the names of the parts that a tool (a solid in its position) touches."""
    hit = []
    tb = solid.bounding_box()
    for n, _, s in items:
        if n in skip:
            continue
        fb = s.bounding_box()
        if (tb.min.X > fb.max.X or fb.min.X > tb.max.X or tb.min.Y > fb.max.Y or fb.min.Y > tb.max.Y
                or tb.min.Z > fb.max.Z or fb.min.Z > tb.max.Z):
            continue
        common = solid & s
        if common and common.volume > 0.5:
            hit.append(n)
    return hit


def l_key_free(items, x, z, y_head, hexagon, short, long, skip, side=-1):
    """An L-shaped hex key in a screw whose axis is along y, with its head at y_head.
    side = -1: the head looks to the front; +1: to the rear. Return the largest free swing in degrees (steps of 15)."""
    free = []
    y_arm = y_head + side * short
    for k in range(24):
        key = cyl("y", hexagon, min(y_head, y_arm), max(y_head, y_arm), 0, 0) + cyl("x", hexagon, 0, long, y_arm, 0)
        placed = Pos(x, 0, z) * Rot(0, 15 * k, 0) * key
        free.append(not tool(items, placed, skip))
    best = run = 0
    for ok in free + free:
        run = run + 1 if ok else 0
        best = max(best, run)
    return min(best, 24) * 15


def checks(items):
    """Part paths and tool access. Return [(text, result)]; result is None when the check is passed."""
    rows = []
    add = lambda text, result: rows.append((text, result))
    wz = P.C_WINDOW_Z
    # 1. the lid with the chip holder lifts off
    add("Lid with chip holder: 260 mm up", path(items, LID_GROUP, (0, 0, 5), 52))
    # 2. target change from above, with the lid off
    add("Shield cap: 160 mm up", path(items, ("shield cap",), (0, 0, 5), 32, skip=LID_GROUP))
    add("Clamp ring: 160 mm up, with the cap off",
        path(items, ("clamp ring",), (0, 0, 5), 32, skip=LID_GROUP + ("shield cap", "cathode body"), start=0))
    add("Target: 160 mm up, with the cap and the clamp ring off",
        path(items, ("target",), (0, 0, 5), 32, skip=LID_GROUP + ("shield cap", "clamp ring")))
    add("Shield tube: 220 mm up, with the cap off",
        path(items, ("shield tube",), (0, 0, 5), 44, skip=LID_GROUP + ("shield cap",)))
    # 3. the window comes off to the front, with the guard, the standoffs and the claws off
    off = ("guard",) + tuple(f"claw {i}" for i in range(1, 5))
    add("Window with its ring: 80 mm to the front", path(items, WINDOW_GROUP, (0, -5, 0), 16, skip=off))
    add("Glass disc: 80 mm to the front, with the window off",
        path(items, ("glass disc",), (0, -5, 0), 16, skip=off + WINDOW_GROUP))
    # 4. straight drivers from above (hex 2.5 mm, shaft 6 mm), with the lid off
    for i, (x, y) in enumerate(circle_points(P.C_CAP_PCD, 3, K.CAP_ANGLE)):
        hit = tool(items, cyl("z", 6.0, K.Z_TUBE_FLANGE + P.C_CAP_FLANGE_T + 3, 300, x, y), LID_GROUP)
        add(f"Driver on cap screw {i+1}, from above", ", ".join(hit) or None)
    for i, (x, y) in enumerate(circle_points(P.SHIELD_PCD, 3, K.FOOT_ANGLE)):
        hit = tool(items, cyl("z", 6.0, P.SHIELD_FOOT_T + 3, 300, x, y), LID_GROUP + ("shield cap",))
        add(f"Driver on tube foot screw {i+1}, from above, cap off", ", ".join(hit) or None)
    # 5. the target key from above, with the cap off
    key = Pos(0, 0, C.Z_RING_TOP) * K.target_key()
    hit = tool(items, key, LID_GROUP + ("shield cap",))
    add("Target key on the clamp ring", ", ".join(hit) or None)
    # 6. L key on the claw screws (M8, hex 6 mm), guard off; and on the guard screws (M4, hex 3 mm)
    for i, (x, z) in enumerate(K.claw_points()):
        swing = l_key_free(items, x, wz + z, Y_FLAT - 24.0, 6.0, 32.0, 96.0, ("guard",))
        add(f"L key on claw screw {i+1}: free swing {swing} degrees", None if swing >= 60 else "less than 60 degrees")
    for i, (x, z) in enumerate(K.guard_points()):
        swing = l_key_free(items, x, wz + z, Y_GUARD - P.GUARD_T - 2.5, 3.0, 20.0, 63.0, ())
        add(f"L key on guard screw {i+1}: free swing {swing} degrees", None if swing >= 60 else "less than 60 degrees")
    # 7. L key on the six screws of the bulkhead clamp at the rear (M5, hex 4 mm), with the pump line parts in position
    for i, (x, z) in enumerate(circle_points(P.KF40_BULKHEAD_PCD, 6, 30)):
        swing = l_key_free(items, x, P.C_PORT_Z + z, P.C_PORT_FLAT_Y + 15.0, 4.0, 25.0, 70.0, (), side=1)
        add(f"L key on bulkhead screw {i+1}: free swing {swing} degrees", None if swing >= 60 else "less than 60 degrees")
    # 8. long hex key from below on the base ring screws (M6, hex 5 mm)
    for i, (x, y) in enumerate(circle_points(P.C_BASE_PCD, 4, 45)):
        hit = tool(items, cyl("z", 6.0, K.Z_BOTTOM - P.C_BASE_H - 60, K.Z_BOTTOM - P.C_BASE_FLANGE_T - 6, x, y))
        add(f"Hex key on base screw {i+1}, from below", ", ".join(hit) or None)
    # 9. a hand from above, with the lid and the cap off: a box of 100 x 45 mm that ends 5 mm above the clamp ring,
    #    and a finger of 18 mm on each side of the clamp ring, down to the top of the shield tube
    z_hand = C.Z_RING_TOP + 5
    hand = box(-50, 50, -22.5, 22.5, z_hand, 300)
    for x in (-30.0, 30.0):
        hand += cyl("z", 18.0, P.C_TUBE_TOP + 1, z_hand, x, 0)
    hit = tool(items, hand, LID_GROUP + ("shield cap",))
    add("Hand of 100 x 45 mm from above, two fingers at the clamp ring", ", ".join(hit) or None)
    return rows


def main():
    items = parts()
    print(f"{'part':20s} {'x':>15s} {'y':>15s} {'z':>15s}")
    lo, hi = [1e9] * 3, [-1e9] * 3
    for name, _, s in items:
        b = s.bounding_box()
        print(f"{name:20s} {b.min.X:7.1f}..{b.max.X:6.1f} {b.min.Y:7.1f}..{b.max.Y:6.1f} {b.min.Z:7.1f}..{b.max.Z:6.1f}")
        lo = [min(a, c) for a, c in zip(lo, (b.min.X, b.min.Y, b.min.Z))]
        hi = [max(a, c) for a, c in zip(hi, (b.max.X, b.max.Y, b.max.Z))]
    print(f"\nsize: {hi[0]-lo[0]:.0f} wide x {hi[1]-lo[1]:.0f} deep x {hi[2]-lo[2]:.0f} high mm")
    print(f"target surface z = {C.Z_TARGET:.1f}   chimney top z = {K.Z_CHIMNEY:.1f}   chip surface z = {Z_CHIP:.1f}"
          f"   window axis z = {P.C_WINDOW_Z:.1f}   lid vacuum face z = {K.Z_LID:.1f}")
    print(f"front of the window trim ring y = {Y_WINDOW - P.HALO_T:.1f}   front of the guard y = {Y_GUARD - P.GUARD_T:.1f}"
          f"   body radius = {P.C_OD/2:.1f}")
    print("\nSmallest distance from high-voltage metal to earthed metal:")
    for name, d in gaps():
        print(f"  {name:16s} {d:5.1f} mm")
    bad = A.collisions(items, allowed=ALLOWED)
    for a, b, v in bad:
        print(f"COLLISION  {a}  /  {b}  {v:.0f} mm3")
    print("no collisions" if not bad else f"{len(bad)} collisions")
    print("\nPart paths and tool access:")
    failed = 0
    for text, result in checks(items):
        print(f"  {'OK  ' if result is None else 'FAIL'} {text}{'' if result is None else ': ' + result}")
        failed += result is not None
    print("all paths and tools are free" if not failed else f"{failed} checks failed")
    A.write(items, ROOT / "assembly", "design_c")


if __name__ == "__main__":
    main()
