"""Write a STEP file and an STL file of each custom part, and print its size.

Run from the repository root:  uv run python -m cad.build
STEP files are for the machine shop. Output folders: step/ and stl/.
"""
from pathlib import Path

from build123d import export_step, export_stl

from . import assembly as A
from .parts import base, base_b, cathode as C, chamber_c as K, substrate

ROOT = Path(__file__).resolve().parent.parent

# name: (builder, colour in the pictures, material, maker)
PARTS = {
    "01_cathode_body": (C.body, A.HV, "aluminium 6061"),
    "02_clamp_ring": (C.clamp_ring, A.HV, "aluminium 6061"),
    "03_magnet_rod": (C.rod, A.HV, "aluminium 6061"),
    "04_magnet_carrier": (C.carrier, A.METAL, "aluminium 6061"),
    "05_magnet_yoke": (C.yoke, A.STEEL, "steel Q235 or 1018"),
    "06_ground_shield": (C.ground_shield, A.EARTH, "aluminium 6061"),
    "07_insulator": (C.insulator, A.PEEK, "PEEK, natural"),
    "08_cathode_cover": (C.cover, A.EARTH, "aluminium 6061"),
    "09_contact_shroud": (C.shroud, A.PEEK, "PTFE"),
    "10_base_plate": (base.base_plate, A.METAL, "aluminium 6061"),
    "11_lid": (base.lid, A.METAL, "aluminium 6061"),
    "12_chip_holder": (substrate.holder, A.METAL, "aluminium 6061"),
    "13_mask_frame": (substrate.frame, A.EARTH, "aluminium 6061"),
    "14_leg": (lambda: base.legs().solids()[0], A.STEEL, "aluminium 6061"),
    "b1_base_plate_design_b": (base_b.plate, A.METAL, "aluminium 6061"),
    "c1_body": (K.body, A.METAL, "aluminium 6061-T6, wrought bar"),
    "c2_lid": (K.lid, A.METAL, "aluminium 6061"),
    "c3_shield_tube": (K.shield_tube, A.EARTH, "aluminium 6061"),
    "c4_shield_cap": (K.shield_cap, A.EARTH, "aluminium 6061"),
    "c5_base_ring": (K.base_ring, "#2b2f36", "PETG, printed; or aluminium 6061"),
    "c6_guard": (K.guard, A.GLASS, "polycarbonate, 5.6 mm sheet"),
    "c7_target_key": (K.target_key, "#2b2f36", "PETG, printed, with two steel pins of 2 mm"),
}


DENSITY = {"alu": 2.70, "ste": 7.85, "PEE": 1.30, "PTF": 2.20, "PET": 1.27, "pol": 1.20}     # g/cm3


def main():
    for folder in ("step", "stl"):
        (ROOT / folder).mkdir(exist_ok=True)
    for name, (builder, _, material) in PARTS.items():
        part = builder()
        b = part.bounding_box().size
        ok = part.is_valid and len(part.solids()) == 1
        export_step(part, str(ROOT / "step" / f"{name}.step"))
        export_stl(part, str(ROOT / "stl" / f"{name}.stl"), tolerance=0.02, angular_tolerance=0.2)
        print(f"{'OK  ' if ok else 'FAIL'} {name:24s} {b.X:6.1f} x {b.Y:6.1f} x {b.Z:6.1f} mm  {part.volume/1000:7.1f} cm3  {part.volume/1e6*DENSITY[material[:3]]:6.2f} kg  {material}")


if __name__ == "__main__":
    main()
