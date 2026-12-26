"""First-principles numbers for the DC sputtering tool.

Run from the repository root:  uv run python -m calc.physics
Output: a table on the terminal, and docs/numbers.md.

Each constant has its source in docs/sources.md. SI units inside; the report uses practical units.
"""
from math import exp, log, pi, sqrt
from pathlib import Path

from cad import params as P    # the dimensions have one place only: cad/params.py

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
TARGET_D = P.TARGET_D / 1000    # m: 1 inch target
TRACK_R = 0.0056            # m: radius of the erosion ring [C] calc/magnets.py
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
    for p, d_mm in ((0.010, 1.5), (0.030, 1.5), (0.100, 1.5), (0.010, 60), (0.100, 60), (1.0, 60), (760, 2)):
        vb = paschen(p * d_mm / 10)
        add(f"Gap {d_mm} mm at {p*1000:.0f} mTorr" if p < 700 else f"Gap {d_mm} mm at 1 atm",
            "no breakdown" if vb is None else f"{vb:.0f} V",
            f"p·d = {p*d_mm/10:.4g} Torr·cm")
    area = pi * (TARGET_D / 2) ** 2
    add(f"Ion sheath at the target, {V_RUN:.0f} V, {ma} on a 1 inch target",
        f"{child_sheath(V_RUN, I_MAX/area)*1000:.1f} mm", "Child-Langmuir law")

    add("**Deposition rate: upper limit, no gas collisions**", "", "")
    for m in TARGETS:
        centre = rate_nm_min(m, I_MAX, V_RUN)
        corner = rate_nm_min(m, I_MAX, V_RUN, x=CHIP / 2 * sqrt(2))
        add(f"{m.capitalize()}, {ma}, {V_RUN:.0f} V, 60 mm", f"{centre:.0f} nm/min at the centre",
            f"{corner/centre*100:.0f} % of that at the corner of a 32 mm chip")
    add(f"Aluminium, 20 mA, {V_RUN:.0f} V, 60 mm", f"{rate_nm_min('aluminium', 0.020, V_RUN):.0f} nm/min")
    for h in (0.040, 0.080):
        r0 = rate_nm_min('aluminium', I_MAX, V_RUN, h)
        add(f"Aluminium, {ma}, {V_RUN:.0f} V, {h*1000:.0f} mm", f"{r0:.0f} nm/min",
            f"corner {rate_nm_min('aluminium', I_MAX, V_RUN, h, CHIP/2*sqrt(2))/r0*100:.0f} %")
    add("Collisions on the way, 60 mm at 5 mTorr", f"{THROW/mean_free_path(0.005):.0f}",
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
    add("Largest discharge power at 600 V", f"{I_MAX*600:.0f} W")
    add("Current density on the erosion ring (about 1 cm²)", f"{I_MAX*1000:.0f} mA/cm²", "usual range: 4 to 60 mA/cm²")

    p_heat = I_MAX * 600 * HEAT_FRACTION
    add(f"**Heat ({p_heat:.0f} W into the cathode: 600 V, {ma}, 90 %)**", "", "")
    stem_area = pi / 4 * (0.040 ** 2 - 0.0274 ** 2)
    add("Temperature drop along the cathode stem (aluminium 6061, 75 mm)", f"{p_heat*0.075/(167*stem_area):.0f} K")
    pad_area = pi / 4 * (0.074 ** 2 - 0.033 ** 2)
    add("Temperature drop across the thermal pad (1.7 mm, 6.2 W/m·K)", f"{p_heat*0.0017/(6.2*pad_area):.1f} K")
    mass = 3.6                                          # kg of aluminium: body, cover, base plate
    add("Rise in a 20 minute run with no heat loss (3.6 kg of aluminium)", f"{p_heat*1200/(mass*900):.0f} K",
        "the metal mass stores the heat of one run")
    add("Rise in continuous operation, still air (0.14 m² of plate and cover, 8 W/m²·K)", f"{p_heat/(8*0.14):.0f} K")

    add("**Forces from the atmosphere**", "", "")
    for name, d in (("lid (seal 110 mm)", 0.110), ("KF40 viewport (41 mm)", 0.041), ("insulator seal (56 mm)", 0.0563),
                    ("cathode body seal (45 mm)", 0.0451)):
        add(f"Force on the {name}", f"{ATM*pi/4*d**2:.0f} N", f"{ATM*pi/4*d**2/9.81:.0f} kgf")
    lid_kg = 0.45
    add("Pressure above the atmosphere that lifts the lid (0.45 kg, no clamps)", f"{lid_kg*9.81/(pi/4*0.110**2)/1000:.2f} kPa",
        "the lid is the pressure relief")

    def sag(radius_m, t_m, modulus=69e9, nu=0.33):
        """Centre deflection of a round plate, simply supported at the radius, 1 atm on one side."""
        d = modulus * t_m ** 3 / (12 * (1 - nu ** 2))
        return (5 + nu) / (64 * (1 + nu)) * ATM * radius_m ** 4 / d

    def stress(radius_m, t_m, nu=0.33):
        return 3 * (3 + nu) / 8 * ATM * radius_m ** 2 / t_m ** 2

    add("**Plates (aluminium 6061-T6, yield 276 MPa [S-AL])**", "", "")
    for name, r, t in (("Lid, 12 mm, seal radius 55 mm", 0.055, 0.009), ("Base plate of design A, 13 mm at the recess", 0.055, 0.013),
                       ("Base plate of design B, 16 mm, bell jar radius 130 mm", 0.130, 0.016)):
        add(f"{name}: sag, stress", f"{sag(r, t)*1e6:.0f} µm, {stress(r, t)/1e6:.0f} MPa",
            f"safety factor {276e6/stress(r, t):.0f}")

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
