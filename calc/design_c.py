"""Numbers for design C: the shadow of the chimney, the lid as a pressure relief, stress, heat.

Run from the repository root:  uv run python -m calc.design_c
Output: a table on the terminal, and docs/numbers-c.md.

All dimensions come from cad/params.py and all masses from the CAD parts, so this file cannot
disagree with the model. The physics functions, the constants and the numbers of design A come from
calc/physics.py.
"""
from math import pi, sqrt
from pathlib import Path

import numpy as np

from cad import params as P
from cad.parts import cathode as C, chamber_c as K

from . import physics as F

ROOT = Path(__file__).resolve().parent.parent
RUN_S, G, kg, plate = F.RUN_S, F.G, F.kg, F.plate

# --- Shadow geometry, heights above the surface of a new target (mm) ---
LIP0 = C.Z_SHIELD_LIP - C.Z_TARGET                  # lower side of the shield lip
LIP1 = LIP0 + P.SHIELD_WALL                         # upper side of the lip = foot of the chimney
R_LIP = P.SHIELD_OPEN_D / 2                         # opening of the lip
R_CHIMNEY = P.CHIMNEY_ID / 2
R_TARGET = P.EXPOSED_D / 2                          # the part of the target that the clamp ring leaves free
Y_DISC = P.C_POCKET_Y - P.C_RECESS                  # inner face of the glass disc, from the chamber axis
H_WINDOW = P.C_WINDOW_Z - C.Z_TARGET                # window axis above the target surface


def target_points(n_r=14, n_phi=36):
    """Points on the free target surface, each for the same area."""
    r = R_TARGET * np.sqrt((np.arange(n_r) + 0.5) / n_r)
    phi = 2 * pi * (np.arange(n_phi) + 0.5) / n_phi
    rr, pp = np.meshgrid(r, phi)
    return np.column_stack((rr.ravel() * np.cos(pp.ravel()), rr.ravel() * np.sin(pp.ravel())))


def passes(t_xy, w_xyz, h_chimney):
    """True for each ray from a target point (x, y, 0) to a point (x, y, h) that the cap does not stop.

    A ray is a straight line, so its distance from the axis is largest at the ends of each interval.
    It must pass the lip opening at both faces of the lip, and the chimney opening at its top.
    """
    h = w_xyz[:, 2]
    ok = h > h_chimney
    for level, radius in ((LIP0, R_LIP), (LIP1, R_LIP), (h_chimney, R_CHIMNEY)):
        with np.errstate(divide="ignore", invalid="ignore"):
            t = level / h
        x = t_xy[:, 0] + t * (w_xyz[:, 0] - t_xy[:, 0])
        y = t_xy[:, 1] + t * (w_xyz[:, 1] - t_xy[:, 1])
        ok &= x * x + y * y < radius * radius
    return ok


def window_points(n=40):
    """Points on the glass disc: x across, height above the target surface."""
    r = P.C_WINDOW_BORE / 2
    xs = np.linspace(-r, r, n)
    xx, zz = np.meshgrid(xs, xs)
    keep = xx ** 2 + zz ** 2 <= r * r
    return np.column_stack((xx[keep], np.full(keep.sum(), -Y_DISC), zz[keep] + H_WINDOW))


def seen_fraction(points, h_chimney):
    """For each point: the part of the free target surface that it can see."""
    t = target_points()
    out = np.empty(len(points))
    for i, w in enumerate(points):
        out[i] = passes(t, np.tile(w, (len(t), 1)), h_chimney).mean()
    return out


def film_ratio(point, normal, h_chimney):
    """Film at a point, as a part of the film at the chip centre. Straight paths, the same emission from all
    of the free target surface, cosine law. normal = the direction that the surface looks to."""
    t = target_points()
    def flux(pt, n, visible):
        d = np.column_stack((t[:, 0] - pt[0], t[:, 1] - pt[1], np.full(len(t), -pt[2])))    # from the point to the target
        r = np.linalg.norm(d, axis=1)
        return (visible * (pt[2] / r) * np.clip(d @ np.array(n), 0, None) / r / r ** 2).mean()
    seen = passes(t, np.tile(point, (len(t), 1)), h_chimney)
    chip = np.array([0.0, 0.0, P.THROW])
    return flux(np.array(point), normal, seen) / flux(chip, (0, 0, -1), np.ones(len(t), bool))


def in_view(rho, h, h_chimney):
    """Exact test, with no grid on the target: does a point at the distance rho from the axis and at the
    height h see a part of the target?

    Seen from the point, each round opening shows a disc of the target plane. The centres of these discs and
    of the target are on one line. Discs with their centres on one line have a common point if and only if
    their intervals on that line have a common point. The line goes from the axis to the point (+ = to the point).
    """
    lo, hi = np.full_like(rho, -R_TARGET), np.full_like(rho, R_TARGET)
    for level, radius in ((LIP0, R_LIP), (LIP1, R_LIP), (h_chimney, R_CHIMNEY)):
        with np.errstate(divide="ignore", invalid="ignore"):
            lo = np.maximum(lo, (-rho * level - radius * h) / (h - level))
            hi = np.minimum(hi, (-rho * level + radius * h) / (h - level))
    return (h > h_chimney) & (lo < hi)


def disc_points(n_rim=3600, n=201):
    """Points on the glass disc as (distance from the axis, height above the target): the rim and a grid."""
    r = P.C_WINDOW_BORE / 2
    a = 2 * pi * np.arange(n_rim) / n_rim
    x, z = r * np.cos(a), r * np.sin(a)
    xs = np.linspace(-r, r, n)
    xx, zz = np.meshgrid(xs, xs)
    keep = xx ** 2 + zz ** 2 <= r * r
    x, z = np.concatenate((x, xx[keep])), np.concatenate((z, zz[keep]))
    return np.hypot(x, Y_DISC), z + H_WINDOW


def lowest_chimney():
    """Smallest chimney height for which no point of the glass disc sees the target. Exact test, bisection."""
    rho, h = disc_points()
    lo, hi = LIP1, float(h.max())                   # at hi the chimney is as high as the top of the disc
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if in_view(rho, h, mid).any() else (lo, mid)
    return hi


def escape(h_chimney, ring=F.TRACK_R * 1000, n_u=200, n_phi=180):
    """Atoms that leave the erosion ring with a cosine distribution: the parts that the lip stops,
    that the chimney stops, and that go out. Pass h_chimney = None for a shield with no chimney."""
    u = (np.arange(n_u) + 0.5) / n_u                    # u = sin^2 of the angle from the normal: equal weights
    phi = 2 * pi * (np.arange(n_phi) + 0.5) / n_phi
    uu, pp = np.meshgrid(u, phi)
    tan = np.sqrt(uu / (1 - uu))

    def radius(level):
        return np.hypot(ring + level * tan * np.cos(pp), level * tan * np.sin(pp))

    at_lip = (radius(LIP0) < R_LIP) & (radius(LIP1) < R_LIP)
    out = at_lip if h_chimney is None else at_lip & (radius(h_chimney) < R_CHIMNEY)
    return 1 - at_lip.mean(), at_lip.mean() - out.mean(), out.mean()


def sputtered_mm3(material, current=F.I_MAX, volts=F.V_RUN, seconds=RUN_S):
    yields, rho, molar = F.TARGETS[material]
    atoms = current / (1 + F.GAMMA) / F.E * F.interp(volts, F.ENERGIES, yields) * seconds
    return atoms / F.atom_density(rho, molar) * 1e9


def report():
    rows = []
    add = lambda name, value, note="": rows.append((name, value, note))

    # ---------------------------------------------------------------- size and mass
    add("**Size and mass**", "", "")
    m_body, m_lid = kg(K.body()), kg(K.lid())
    m_lid_group = F.lid_group_kg(K.lid(), K.Z_LID - (P.THROW + C.Z_TARGET) + 8)
    m_lid_a, lift_a = F.lid_a()
    add("Body, aluminium", f"{m_body:.1f} kg", f"{P.C_OD:.0f} mm diameter × {P.C_H:.0f} mm, bore {P.C_BORE:.0f} mm")
    add("Lid alone", f"{m_lid:.2f} kg")
    add("Lid with knob, rods, chip holder and frame", f"{m_lid_group:.2f} kg",
        f"the knob is {P.KNOB_KG:.2f} kg [E]; design A: {m_lid_a:.2f} kg")
    volume = (pi / 4 * P.C_BORE ** 2 * K.Z_LID + pi / 4 * P.C_WINDOW_BORE ** 2 * (P.C_POCKET_Y - P.C_BORE / 2 + 10)
              + pi / 4 * P.KF40_PORT ** 2 * (P.C_PORT_FLAT_Y - P.C_BORE / 2)) / 1e6
    add("Volume of the chamber, parts inside not subtracted", f"{volume:.1f} L", "design A: about 3 L")
    add("Time from 760 Torr to 0.1 Torr, chamber and 1 L of pump line, 2.3 L/s",
        f"{F.pump_down_minutes(volume + 1, 2.3, 760, 0.1):.1f} min")

    # ---------------------------------------------------------------- forces
    add("**Forces from the atmosphere**", "", "")
    d_seal = (P.LID_ORING[0] + P.LID_ORING[1]) / 1000
    a_seal = pi / 4 * d_seal ** 2
    add(f"Force on the lid (seal {d_seal*1000:.1f} mm)", f"{F.ATM*a_seal:.0f} N", f"{F.ATM*a_seal/G:.0f} kgf")
    lift = F.lift_pa(m_lid_group, d_seal)
    add("Pressure above the atmosphere that lifts the lid (no clamps)", f"{lift/1000:.2f} kPa",
        f"the lid is the pressure relief; design A: {lift_a/1000:.2f} kPa")
    a_view = pi / 4 * (P.HALO_VIEW / 1000) ** 2
    add(f"Force on the window glass (view {P.HALO_VIEW:.0f} mm)", f"{F.ATM*a_view:.0f} N", f"{F.ATM*a_view/G:.0f} kgf")
    add("Force on the window glass to the outside, at the pressure that lifts the lid", f"{lift*a_view:.1f} N",
        f"the glass pane weighs about {pi/4*0.1**2*P.HALO_GLASS_T/1000*2500*G:.1f} N")
    for r_mm in (P.HALO_VIEW / 2, 50.0):
        s = 3 * (3 + 0.22) / 8 * F.ATM * r_mm ** 2 / P.HALO_GLASS_T ** 2
        add(f"Stress in the window glass, {P.HALO_GLASS_T:.1f} mm thick, supported at a radius of {r_mm:.0f} mm",
            f"{s/1e6:.1f} MPa", f"tempered glass has 69 MPa or more of compression in its surface [S-TEMPER]: factor {69e6/s:.0f}")

    # ---------------------------------------------------------------- plates and wall
    add("**Plates and wall (aluminium 6061-T6, yield 276 MPa [S-AL])**", "", "")
    for name, r, t in ((f"Lid, {P.C_LID_T:.0f} mm, seal radius {d_seal*500:.0f} mm", d_seal / 2, P.C_LID_T / 1000),
                       (f"Floor, {P.PLATE_T:.0f} mm, radius {P.C_BORE/2:.0f} mm", P.C_BORE / 2000, P.PLATE_T / 1000)):
        w, s = plate(r, t)
        add(f"{name}: sag, stress", f"{w*1e6:.0f} µm, {s/1e6:.0f} MPa", f"safety factor {276e6/s:.0f}")
    thin = P.C_POCKET_Y - P.C_BORE / 2
    hoop = F.ATM * P.C_POCKET_Y / thin
    add(f"Thinnest wall: {thin:.0f} mm behind the window pocket, on the centre line", f"{hoop/1e6:.1f} MPa",
        f"safety factor {276e6/hoop:.0f}; the wall is {(P.C_OD-P.C_BORE)/2:.0f} mm at all other places")

    # ---------------------------------------------------------------- shadow
    add("**Chimney: straight-line paths from the target (no gas collisions)**", "", "")
    w = window_points()
    h_min = lowest_chimney()
    assert P.CHIMNEY_H > h_min, "the chimney of the model is too low: a part of the glass disc sees the target"
    assert not in_view(*disc_points(), P.CHIMNEY_H).any()
    add("Lowest chimney that puts all of the glass disc in shadow", f"{h_min:.1f} mm above the target",
        f"exact, from the ray between the far edge of the target and the top of the disc; opening {P.CHIMNEY_ID:.0f} mm; "
        f"glass disc {Y_DISC:.1f} mm from the axis, {P.C_WINDOW_BORE:.0f} mm wide")
    add("Chimney in the model", f"{P.CHIMNEY_H:.0f} mm above the target", f"{P.CHIMNEY_H - h_min:.1f} mm more than the lowest")
    add("Part of the target that the glass disc sees, with the chimney", f"{seen_fraction(w, P.CHIMNEY_H).max()*100:.0f} %",
        "the exact test gives the same result for the rim of the disc and for a grid of points on it")
    no = seen_fraction(w, LIP1 + 0.01)
    add("Part of the target that the glass disc sees, with the lip only", f"up to {no.max()*100:.0f} %",
        f"{(no > 0).mean()*100:.0f} % of the disc area sees the target")
    for throw in (40.0, 60.0, 100.0):
        corner = P.CHIP / 2
        pts = np.array([[0.0, 0.0, throw], [corner, corner, throw]])
        seen, lip = seen_fraction(pts, P.CHIMNEY_H), seen_fraction(pts, LIP1 + 0.01)
        add(f"Part of the target that the chip sees, at {throw:.0f} mm", f"centre {seen[0]*100:.0f} %, corner {seen[1]*100:.0f} %",
            f"with the lip only (design A): centre {lip[0]*100:.0f} %, corner {lip[1]*100:.0f} %")
    lip_a, _, out_a = escape(None)
    lip_c, chim_c, out_c = escape(P.CHIMNEY_H)
    add("Sputtered atoms, shield with the lip only: on the lip, out", f"{lip_a*100:.0f} %, {out_a*100:.0f} %", "design A")
    add("Sputtered atoms, cap with chimney: on the lip, on the chimney, out",
        f"{lip_c*100:.0f} %, {chim_c*100:.0f} %, {out_c*100:.0f} %", "the cap takes the metal that would go on the walls")
    wall_mm2 = pi * P.CHIMNEY_ID * (P.CHIMNEY_H - LIP1)
    for m in ("copper", "aluminium"):
        v = sputtered_mm3(m)
        add(f"{m.capitalize()}: sputtered in one run of 20 min at 30 mA", f"{v:.1f} mm³",
            f"film on the chip centre: {F.rate_nm_min(m, F.I_MAX, F.V_RUN)*20:.0f} nm (upper limit)")
        add(f"{m.capitalize()}: mean film on the inside of the chimney, each run", f"{v*chim_c/wall_mm2*1000:.1f} µm",
            f"{50/(v*chim_c/wall_mm2*1000):.0f} runs for 50 µm")

    # ---------------------------------------------------------------- film on the glass disc
    add("**Metal on the glass disc of the window (copper, one run of 20 min at 30 mA) [E]**", "", "")
    chip_nm = F.rate_nm_min("copper", F.I_MAX, F.V_RUN) * 20
    lip_only = max(film_ratio(pt, (0, 1, 0), LIP1 + 0.01) for pt in w[::7])
    add("Straight paths, shield with the lip only: largest film on the disc", f"{lip_only*chip_nm:.0f} nm",
        f"{lip_only*100:.0f} % of the film on the chip centre; the disc is dark after some runs")
    add("Straight paths, cap with chimney", "0 nm", "no point of the disc sees the target")
    path_mm = F.mean_free_path(0.010) * 1000
    reach = sqrt(Y_DISC ** 2 + H_WINDOW ** 2)
    add("Mean free path at 10 mTorr; distance from the target to the centre of the disc", f"{path_mm:.0f} mm; {reach:.0f} mm",
        "an atom has many collisions on this distance, so some metal goes around the chimney")
    above = (pi * P.C_BORE * (K.Z_LID - C.Z_TARGET) + pi / 4 * P.C_BORE ** 2 + 2 * pi / 4 * P.HOLDER_D ** 2) / 1e6
    even = sputtered_mm3("copper") * out_c / above
    add(f"Upper limit with collisions: the metal that leaves the chimney, spread evenly on the {above:.2f} m² of surface above the target",
        f"{even:.0f} nm", "the disc is at the side and partly below the chimney top, so the real film is thinner; a test must measure it")

    # ---------------------------------------------------------------- gas
    add("**Gas flow: does the position of the gas inlet matter?**", "", "")
    speed = 2.3e-3 / (pi / 4 * (P.C_BORE / 1000) ** 2)
    v_water = sqrt(8 * F.K_B * F.T_ROOM / (pi * 18.015 * F.AMU))
    diff = F.mean_free_path(0.010) * v_water / 3
    add("Gas speed through the chamber at 10 mTorr, 2.3 L/s", f"{speed*100:.0f} cm/s")
    add("Diffusion of water vapour in argon at 10 mTorr [E]", f"{diff*1e4:.0f} cm²/s", "one third of mean free path × molecule speed")
    add("Flow ÷ diffusion over the chamber height (Péclet number)", f"{speed*K.Z_LID/1000/diff:.2f}",
        "far below 1: diffusion mixes the gas; one port for pump and gas is sufficient")

    # ---------------------------------------------------------------- later: a turbo pump on the KF40 port
    add("**Later: a turbo pump on the KF40 port [E]**", "", "")
    v_ar = sqrt(8 * F.K_B * F.T_ROOM / (pi * F.M_AR))
    length = P.C_PORT_FLAT_Y - P.C_BORE / 2
    hole = pi / 4 * (P.KF40_PORT / 1000) ** 2 * v_ar / 4 * 1000 / (1 + 0.75 * length / P.KF40_PORT)
    add(f"Flow that the port lets through, argon, molecular flow (hole {P.KF40_PORT:.0f} mm × {length:.1f} mm)", f"{hole:.0f} L/s",
        "area × molecule speed ÷ 4, with the usual correction for a short tube")
    add("Speed at the chamber with a turbo pump of 66 L/s for argon [S-TURBO] on this port", f"{F.series(hole, 66.0):.0f} L/s",
        "design A with its ISO100 port: 50 L/s in the estimate of numbers.md")

    # ---------------------------------------------------------------- heat
    area = pi * P.C_OD * P.C_H / 1e6
    F.heat_rows(add, m_body, "body", "floor of the body", area, "body wall", cover_in_air=False)

    # ---------------------------------------------------------------- stability
    add("**Stability on the bench [E: masses of the bought parts]**", "", "")
    loads = ((m_body + 1.0 + 0.5, 0.0), (m_lid_group, 0.0), (1.3, -(P.C_POCKET_Y + 15) / 1000), (2.5, 0.22))
    total = sum(m for m, _ in loads)
    y_com = sum(m * y for m, y in loads) / total
    edge = P.C_BASE_D / 2000
    add("Mass on the bench, pump line parts included", f"{total:.0f} kg")
    add("Centre of mass, to the rear of the axis", f"{y_com*1000:.0f} mm", f"the base ring carries to {edge*1000:.0f} mm")
    add("Force down on the end of the pump valve that tips the tool", f"{total*G*(edge-y_com)/(0.327-edge):.0f} N")
    return rows


def main():
    rows = report()
    out = ["# Numbers of design C", "", "This file is made by `uv run python -m calc.design_c`. Do not edit it by hand.", "",
           "[E] = estimate. The dimensions come from `cad/params.py`. The sources are in [sources.md](sources.md).", "",
           "| Quantity | Value | Note |", "|---|---|---|"]
    for name, value, note in rows:
        out.append(f"| {name} | {value} | {note} |")
        print(f"{name:86s} {value:32s} {note}")
    (ROOT / "docs" / "numbers-c.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
