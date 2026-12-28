"""First-principles numbers for the DC sputtering tool.

Run from the repository root:  uv run python -m calc.physics
Output: a table on the terminal, and docs/numbers.md.

Each constant has its source in docs/sources.md. SI units inside; the report uses practical units.
All dimensions come from cad/params.py and all masses from the CAD parts, so this file cannot disagree
with the model.
"""
from math import exp, log, pi, sqrt
from pathlib import Path

from cad import assembly as A, params as P, purchased as B
from cad.parts import base, base_b, cathode as C, substrate

ROOT = Path(__file__).resolve().parent.parent

# --- Physical constants ---
K_B = 1.380649e-23          # J/K
E = 1.602176634e-19         # C
EPS0 = 8.8541878128e-12     # F/m
AMU = 1.66053907e-27        # kg
N_A = 6.02214076e23
TORR = 133.322              # Pa
ATM = 101325.0              # Pa
T_ROOM = 293.0              # K
G = 9.81                    # m/s2

# --- Materials ---
RHO_AL, RHO_STEEL = 2700.0, 7850.0      # kg/m3
RHO_MAGNET = 7500.0         # kg/m3, sintered neodymium magnet [E]
K_AL = 167.0                # W/m K, aluminium 6061-T6 [S-AL]
C_AL = 900.0                # J/kg K, aluminium
YIELD_AL = 276e6            # Pa, aluminium 6061-T6 [S-AL]
K_PAD = 6.2                 # W/m K, thermal pad [S-PAD]
K_PEEK = 0.29               # W/m K [S-PEEK]
H_AIR = 8.0                 # W/m2 K: a surface in still air, convection and radiation [E]

# --- Argon ---
M_AR = 39.948 * AMU
LP_AR = 6.4e-5 * 100        # Pa m at 273.15 K: mean free path times pressure [S-MFP]
PASCHEN_A = 11.5            # 1/(cm Torr) [S-PASCHEN]
PASCHEN_B = 176.0           # V/(cm Torr) [S-PASCHEN]
GAMMA = 0.07                # secondary electrons per ion, clean metal, 400 eV argon ions [S-GAMMA]

# --- Target materials [S-YIELD] ---
# Sputter yield for argon ions, atoms per ion: (300 eV measured, 500 eV NPL table, 600 eV measured),
# then density in g/cm3 and molar mass.
TARGETS = {
    "aluminium": ((0.6, 0.992, 1.1), 2.70, 26.98),
    "copper":    ((1.5, 1.751, 2.1), 8.96, 63.55),
    "titanium":  ((0.4, 0.577, 0.7), 4.51, 47.87),
    "chromium":  ((0.8, 1.131, 1.2), 7.19, 52.00),
    "gold":      ((1.1, 2.008, 1.9), 19.3, 196.97),
}
ENERGIES = (300, 500, 600)
HEAT_FRACTION = 0.90        # part of the discharge power that heats the target: 75 to 90 % [S-HEAT]

# --- The design (see docs/03-design-a.md) ---
I_LIMIT = 0.040             # A: limit of the minimal-risk class for DC [S-DOE]
I_MAX = 0.030               # A: the largest current of the chosen supply
E_MAX = 0.25                # J: stored energy limit above 400 V [S-SLAC]
V_RUN = 400.0               # V: assumed discharge voltage [E]
V_SUPPLY = 1000.0           # V: maximum of the supply
V_HOT = 600.0               # V: the largest discharge voltage; the heat numbers use it
RUN_S = 20 * 60             # s: one run
TARGET_D = P.TARGET_D / 1000    # m: 1 inch target
TRACK_R = P.TRACK_R / 1000  # m: radius of the erosion ring [C] calc/magnets.py
THROW = P.THROW / 1000      # m: target to chip
CHIP = P.CHIP / 1000        # m: chip side


def mean_free_path(p_torr, t=T_ROOM):
    """Mean free path of argon in metres. The table value is for 273.15 K; the path is proportional to T."""
    return LP_AR * (t / 273.15) / (p_torr * TORR)


def impingement(p_torr, mass, t=T_ROOM):
    """Molecules that hit a surface, per m2 per second."""
    return p_torr * TORR / sqrt(2 * pi * mass * K_B * t)


def paschen(pd_torr_cm, a=PASCHEN_A, b=PASCHEN_B, gamma=GAMMA):
    """Breakdown voltage between flat electrodes. None if no breakdown is possible at this p*d."""
    denom = log(a * pd_torr_cm) - log(log(1 + 1 / gamma))
    return b * pd_torr_cm / denom if denom > 0 else None


def paschen_minimum(a=PASCHEN_A, b=PASCHEN_B, gamma=GAMMA):
    pd = exp(1) / a * log(1 + 1 / gamma)
    return pd, b * pd


def child_sheath(v, j, mass=M_AR):
    """Thickness (m) of the ion sheath in front of the cathode. j in A/m2. Child-Langmuir law."""
    return sqrt(4 * EPS0 / 9 * sqrt(2 * E / mass) * v ** 1.5 / j)


def interp(x, xs, ys):
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return ys[-1]


def atom_density(rho_g_cm3, molar):
    """Atoms per m3 in the solid film."""
    return rho_g_cm3 * 1e6 / molar * N_A


def ring_flux(n_per_s, a, h, x=0.0, steps=720):
    """Atoms per m2 per second on a plane at height h, at distance x from the axis.

    The source is a thin ring of radius a that emits with a cosine distribution.
    No gas collisions: this is the upper limit.
    """
    from math import cos, sin
    total = 0.0
    for i in range(steps):
        phi = 2 * pi * i / steps
        r2 = (x - a * cos(phi)) ** 2 + (a * sin(phi)) ** 2 + h ** 2
        total += h ** 2 / (pi * r2 ** 2)
    return n_per_s * total / steps


def rate_nm_min(material, current, volts, h=THROW, x=0.0):
    """Upper limit of the deposition rate in nm per minute."""
    yields, rho, molar = TARGETS[material]
    y = interp(volts, ENERGIES, yields)           # straight line between the table values [C]
    ions = current / (1 + GAMMA) / E
    return ring_flux(ions * y, TRACK_R, h, x) / atom_density(rho, molar) * 1e9 * 60


def pump_down_minutes(volume_l, speed_l_s, p0_torr, p1_torr):
    return volume_l / speed_l_s * log(p0_torr / p1_torr) / 60


def series(*conductances):
    return 1 / sum(1 / c for c in conductances)


def tube_conductance_molecular(d_cm, l_cm, molar=39.948):
    """Long tube, molecular flow, L/s. 12.1 d^3/l is for air at 20 C."""
    return 12.1 * d_cm ** 3 / l_cm * sqrt(28.96 / molar)


SCCM = 0.012667             # Torr L/s per sccm


def kg(solid, rho=RHO_AL):
    """Mass of a CAD solid. The CAD unit is the millimetre."""
    return solid.volume * 1e-9 * rho


def lid_group_kg(lid_solid, rod_mm):
    """Mass of a lid with its knob, the three rods, the chip holder and the mask frame."""
    rods = 3 * pi / 4 * (P.ROD_D / 1000) ** 2 * rod_mm / 1000 * RHO_STEEL
    return kg(lid_solid) + rods + kg(substrate.holder()) + kg(substrate.frame()) + P.KNOB_KG


def lift_pa(mass_kg, seal_d_m):
    """Pressure above the atmosphere that lifts a lid that lies on its seal by its weight only."""
    return mass_kg * G / (pi / 4 * seal_d_m ** 2)


def lid_a():
    """Design A: mass of the lid group (kg) and the pressure that lifts it (Pa)."""
    mass = lid_group_kg(base.lid(), A.Z_LID - A.Z_HOLDER + 8)
    return mass, lift_pa(mass, P.ISO100_SEAL_D / 1000)


def plate(radius_m, t_m, modulus=69e9, nu=0.33):
    """Round plate, simply supported at the radius, 1 atm on one side: centre sag (m) and largest stress (Pa)."""
    d = modulus * t_m ** 3 / (12 * (1 - nu ** 2))
    return ((5 + nu) / (64 * (1 + nu)) * ATM * radius_m ** 4 / d,
            3 * (3 + nu) / 8 * ATM * radius_m ** 2 / t_m ** 2)


def heat_w():
    return I_MAX * V_HOT * HEAT_FRACTION


def cathode_path(p_heat):
    """The cathode that all designs use: the way of the heat from the target to the plate below the insulator.

    The heat goes down the stem to the collar, through the pad into the floor of the cover, and through the
    wall of the cover into the plate. The three cover screws pull the rim of the cover on the plate, and the
    rim is the only stop, so it always touches. The resistance of this contact is not known [E]."""
    stem_area = pi / 4 * (P.STEM_D ** 2 - P.BORE_D ** 2) / 1e6
    stem_len = (C.Z_BORE - C.Z_INS) / 1000                      # from the end of the magnet bore to the collar
    pad_area = (pi / 4 * (P.COLLAR_D ** 2 - P.FOOT_THREAD_D ** 2) - 6 * pi / 4 * (P.M4_HEAD_D + 0.6) ** 2) / 1e6
    r_in = P.COVER_D / 2 - P.COVER_WALL
    wall_len = (C.Z_PLATE - C.Z_FLOOR) / 1000
    r_floor = log(r_in / (P.COLLAR_D / 2)) / (2 * pi * K_AL * P.COVER_FLOOR / 1000)
    r_wall = wall_len / (K_AL * pi * (P.COVER_D ** 2 / 4 - r_in ** 2) / 1e6)
    peek_area = pi / 4 * (P.COLLAR_D ** 2 - (P.STEM_D + 0.3) ** 2) / 1e6
    return {
        "stem_mm": stem_len * 1000,
        "stem": p_heat * stem_len / (K_AL * stem_area),
        "pad": p_heat * P.PAD_T / 1000 / (K_PAD * pad_area),
        "cover": p_heat * (r_floor + r_wall),
        "mass": kg(C.body()) + kg(C.rod()) + kg(C.cover()),
        "cover_area": (pi * P.COVER_D * (wall_len * 1000 + P.COVER_FLOOR) + pi / 4 * P.COVER_D ** 2) / 1e6,
        "r_peek": P.INS_T / 1000 / (K_PEEK * peek_area),
    }


def heat_rows(add, sink_kg, mass_text, sink_text, sink_m2, area_text, cover_in_air=True):
    """Rows for the heat. The cathode is the same in all designs; the metal behind it is different.
    sink_kg and sink_m2: the plate or the body that the cover touches, without the cathode.
    mass_text: the name of that part. sink_text: the name of the face that the rim of the cover touches.
    cover_in_air: the outside of the cover is in free air and is a part of the cooling area."""
    p = heat_w()
    c = cathode_path(p)
    area_m2 = sink_m2 + (c["cover_area"] if cover_in_air else 0)
    add(f"**Heat ({p:.0f} W into the cathode: {V_HOT:.0f} V, {I_MAX*1000:.0f} mA, {HEAT_FRACTION*100:.0f} %)**", "", "")
    add(f"Temperature drop along the cathode stem (aluminium 6061, {c['stem_mm']:.0f} mm)", f"{c['stem']:.0f} K")
    add(f"Temperature drop across the thermal pad ({P.PAD_T} mm, {K_PAD} W/m·K)", f"{c['pad']:.1f} K")
    add("Temperature drop in the cover, floor and wall", f"{c['cover']:.0f} K",
        f"the resistance of the contact between the rim of the cover and the {sink_text} is not in this number")
    mass = c["mass"] + sink_kg
    rise_run = p * RUN_S / (mass * C_AL)
    add(f"Rise in a 20 minute run with no heat loss ({mass:.1f} kg of aluminium: cathode body, rod, cover, {mass_text})",
        f"{rise_run:.1f} K", f"the cover screws pull the rim of the cover on the {sink_text}")
    rise = p / (H_AIR * area_m2)
    add(f"Rise in continuous operation, still air ({area_m2:.3f} m² of {area_text}, {H_AIR:.0f} W/m²·K)", f"{rise:.0f} K")
    add("Magnets in continuous operation, room at 20 °C: sum of the four numbers", f"{20 + rise + c['cover'] + c['pad'] + c['stem']:.0f} °C",
        "limit of the magnets: 150 °C [S-MAGNET]")
    add(f"**Heat in a fault: no contact between the rim of the cover and the {sink_text} [E]**", "", "")
    alone = p * RUN_S / (c["mass"] * C_AL)
    add(f"Rise of the cathode alone in a 20 minute run ({c['mass']:.2f} kg: body, rod, cover)", f"{alone:.0f} K",
        f"the cover is then at about {20 + alone:.0f} °C, the magnets at about {20 + alone + c['stem']:.0f} °C. "
        "The test of the cover temperature compares with this number")
    r_cover = 1 / (H_AIR * c["cover_area"])
    r_plate = c["r_peek"] + 1 / (H_AIR * sink_m2)
    hot = p * series(r_cover, r_plate)
    add(f"Rise in continuous operation: the cover to the air ({c['cover_area']:.3f} m²), and the insulator to the {sink_text}",
        f"{hot:.0f} K", f"the magnets are then at about {20 + hot + c['stem']:.0f} °C")
    return rise_run, rise


def report():
    rows = []
    add = lambda name, value, note="": rows.append((name, value, note))
    ma = f"{I_MAX*1000:.0f} mA"

    add("**Gas**", "", "")
    for p in (0.001, 0.005, 0.010, 0.050, 0.100):
        add(f"Mean free path of argon at {p*1000:.0f} mTorr", f"{mean_free_path(p)*1000:.1f} mm")
    water = impingement(1e-6, 18.015 * AMU)
    add("Water molecules that hit a surface at 1e-6 Torr", f"{water/1e4:.1e} per cm² per s",
        "one layer of molecules is about 1e15 per cm²")
    add("Time for one layer at 1e-6 Torr, if each molecule sticks", f"{1e19/water:.1f} s")

    add("**Breakdown (Paschen's law, argon, flat electrodes, no magnets)**", "", "")
    pd, v = paschen_minimum()
    add("Minimum breakdown voltage", f"{v:.0f} V at p·d = {pd:.2f} Torr·cm",
        "tables give 137 V at 0.9 Torr·cm; a measurement with aluminium gave about 250 V")
    gap, throw = P.SHIELD_GAP, P.THROW
    for p, d_mm in ((0.010, gap), (0.030, gap), (0.100, gap), (0.010, throw), (0.100, throw), (1.0, throw), (760, 2)):
        vb = paschen(p * d_mm / 10)
        add(f"Gap {d_mm:g} mm at {p*1000:.0f} mTorr" if p < 700 else f"Gap {d_mm:g} mm at 1 atm",
            "no breakdown" if vb is None else f"{vb:.0f} V",
            f"p·d = {p*d_mm/10:.4g} Torr·cm")
    area = pi * (TARGET_D / 2) ** 2
    add(f"Ion sheath at the target, {V_RUN:.0f} V, {ma} on a 1 inch target",
        f"{child_sheath(V_RUN, I_MAX/area)*1000:.1f} mm", "Child-Langmuir law")

    add("**Deposition rate: upper limit, no gas collisions**", "", "")
    for m in TARGETS:
        centre = rate_nm_min(m, I_MAX, V_RUN)
        corner = rate_nm_min(m, I_MAX, V_RUN, x=CHIP / 2 * sqrt(2))
        add(f"{m.capitalize()}, {ma}, {V_RUN:.0f} V, {P.THROW:.0f} mm", f"{centre:.0f} nm/min at the centre",
            f"{corner/centre*100:.0f} % of that at the corner of a {P.CHIP:.0f} mm chip")
    add(f"Aluminium, 20 mA, {V_RUN:.0f} V, {P.THROW:.0f} mm", f"{rate_nm_min('aluminium', 0.020, V_RUN):.0f} nm/min")
    for h in (0.040, 0.080):
        r0 = rate_nm_min('aluminium', I_MAX, V_RUN, h)
        add(f"Aluminium, {ma}, {V_RUN:.0f} V, {h*1000:.0f} mm", f"{r0:.0f} nm/min",
            f"corner {rate_nm_min('aluminium', I_MAX, V_RUN, h, CHIP/2*sqrt(2))/r0*100:.0f} %")
    add(f"Collisions on the way, {P.THROW:.0f} mm at 5 mTorr", f"{THROW/mean_free_path(0.005):.0f}",
        "the real rate is lower; measure it on the first runs")
    add("Time for 100 nm of aluminium at half of the upper limit",
        f"{100/(rate_nm_min('aluminium', I_MAX, V_RUN)/2):.0f} min")

    add("**Electrical limits**", "", "")
    add("Limit of the minimal-risk class for DC above 100 V", f"{I_LIMIT*1000:.0f} mA")
    add("Largest current of the chosen supply", ma)
    for volts in (V_SUPPLY, 1250.0, 2000.0):
        add(f"Largest output capacitance for 0.25 J at {volts:.0f} V", f"{2*E_MAX/volts**2*1e9:.0f} nF",
            "" if volts == V_SUPPLY else "the largest voltage of the supply counts")
    add("Energy in 2.5 m of coaxial cable (100 pF/m) at 1000 V", f"{0.5*250e-12*V_SUPPLY**2*1e6:.0f} µJ")
    add(f"Largest discharge power at {V_RUN:.0f} V", f"{I_MAX*V_RUN:.0f} W")
    add(f"Largest discharge power at {V_HOT:.0f} V", f"{I_MAX*V_HOT:.0f} W")
    add("Current density on the erosion ring (about 1 cm²)", f"{I_MAX*1000:.0f} mA/cm²", "usual range: 4 to 60 mA/cm²")

    plate_area = 2 * (P.BASE / 1000) ** 2
    heat_rows(add, kg(base.base_plate()), "base plate", "base plate", plate_area, "base plate, two faces, and cover")

    add("**Forces from the atmosphere**", "", "")
    for name, d in (("lid, seal", P.ISO100_SEAL_D), ("KF40 viewport,", P.KF40_PORT), ("insulator seal,", sum(P.PLATE_ORING)),
                    ("cathode body seal,", sum(P.STEM_ORING))):
        force = ATM * pi / 4 * (d / 1000) ** 2
        add(f"Force on the {name} {d:.0f} mm", f"{force:.0f} N", f"{force/G:.0f} kgf")
    lid_kg, lift = lid_a()
    add(f"Pressure above the atmosphere that lifts the lid ({lid_kg:.2f} kg with knob, rods, chip holder and frame; no clamps)",
        f"{lift/1000:.2f} kPa", f"the lid is the pressure relief; the knob is {P.KNOB_KG:.2f} kg [E]")

    out_kg = (sum(kg(part) for part in (C.body(), C.rod(), C.carrier(), C.clamp_ring())) + kg(C.yoke(), RHO_STEEL)
              + kg(C.magnets(), RHO_MAGNET) + kg(C.target(), 1000 * TARGETS["copper"][1]))
    add("Mass of the cathode body with rod, magnets, clamp ring and a copper target", f"{out_kg:.2f} kg",
        "this goes out through the floor at a target change of design A; magnets 7500 kg/m³ [E]")

    add("**Plates (aluminium 6061-T6, yield 276 MPa [S-AL])**", "", "")
    seal_r = P.ISO100_SEAL_D / 2000
    for name, r, t in ((f"Lid, {P.LID_T:.0f} mm, {P.LID_T - P.RECESS:.0f} mm at the recess, seal radius {seal_r*1000:.0f} mm",
                        seal_r, (P.LID_T - P.RECESS) / 1000),
                       (f"Base plate of design A, {P.PLATE_T:.0f} mm at the recess", seal_r, P.PLATE_T / 1000),
                       (f"Base plate of design B, {base_b.PLATE_T:.0f} mm, bell jar radius {B.JAR_OD/2:.0f} mm",
                        B.JAR_OD / 2000, base_b.PLATE_T / 1000)):
        w, stress = plate(r, t)
        add(f"{name}: sag, stress", f"{w*1e6:.0f} µm, {stress/1e6:.0f} MPa", f"safety factor {YIELD_AL/stress:.0f}")

    add("**Pumping**", "", "")
    for pump, s_pump in (("Edwards RV8, 10 m³/h", 10.0 / 3.6), ("Edwards E2M28, 33 m³/h", 33.0 / 3.6)):
        for name, d, l in (("KF25 hose, 1 m", 2.2, 100), ("KF40 hose, 0.5 m", 4.0, 50)):
            s = series(s_pump, tube_conductance_molecular(d, l))
            add(f"{pump}: speed at the chamber through a {name}", f"{s:.1f} L/s",
                f"argon flow for 10 mTorr: {s*0.010/SCCM:.1f} sccm")
    add("Time from 760 Torr to 0.1 Torr, 10 L, 2 L/s", f"{pump_down_minutes(10, 2.0, 760, 0.1):.1f} min")
    q_out = 2e-4
    add("Gas from the walls after 1 h of pumping [E]", f"{q_out:.0e} Torr·L/s", "about 3000 cm² of steel and ten O-rings")
    al_layers = rate_nm_min("aluminium", I_MAX, V_RUN) / 2 / 60 / 0.25
    add("Aluminium layers per second (0.25 nm each), half of the upper limit", f"{al_layers:.1f}")
    for s, name in ((2.0, "roughing pump only, 2 L/s"), (50.0, "turbo pump, 50 L/s")):
        layers = impingement(q_out / s, 18.015 * AMU) / 1e19
        add(f"Water pressure, {name}", f"{q_out/s:.0e} Torr", f"{layers:.1f} water layers hit the film per second")

    add("**Argon in the room**", "", "")
    for cyl_m3, room in ((2.3, 30.0), (2.3, 60.0), (8.5, 30.0)):
        add(f"Oxygen after a full release of {cyl_m3} m³ of argon in a closed {room:.0f} m³ room",
            f"{20.9*room/(room+cyl_m3):.1f} %", "19.5 % is the usual lower limit")
    return rows


def main():
    rows = report()
    out = ["# Numbers", "", "This file is made by `uv run python -m calc.physics`. Do not edit it by hand.", "",
           "[E] = estimate. The sources of the constants are in [sources.md](sources.md).", "",
           "| Quantity | Value | Note |", "|---|---|---|"]
    for name, value, note in rows:
        out.append(f"| {name} | {value} | {note} |")
        print(f"{name:72s} {value:28s} {note}")
    (ROOT / "docs" / "numbers.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
