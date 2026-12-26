# DC sputtering tool

This repository holds the design of a DC magnetron sputtering tool for the Hacker Fab at the University of Toronto. The tool puts a thin metal film on a chip. The design starts from first principles and uses no design of another university.

**Status: design only.** No part is ordered, built or tested. No safety office or inspection body has examined the design. The tool must not operate before the approvals in [docs/02-safety.md](docs/02-safety.md), section 7, are given.

The design has these priorities, in this sequence:

1. Safety.
2. A long life with few problems: no arcs, no metal on the window, no hot magnets, no unwanted material in the film. The aim is 1000 runs with no repair.
3. Looks.
4. With no loss on 1 to 3: a simple construction, a small chamber, a low cost, a fast build, and parts that are easy to buy.

## How the tool works

A pump removes the air from a chamber. Argon gas then flows into the chamber at a low pressure. A supply puts a negative voltage of some hundred volts on the target, which is a disc of the metal to deposit. The voltage makes a plasma: argon atoms lose an electron and become positive ions. The ions hit the target and knock metal atoms out of it. The metal atoms fly to the chip and make a film on it. Magnets behind the target hold the electrons near the target surface, so the plasma stays stable at a low pressure and a low voltage.

[docs/01-physics.md](docs/01-physics.md) gives the full explanation with the numbers of this design.

## Design C: aluminium cylinder with a flat window (current design)

Design C is one aluminium cylinder of 220 mm diameter and 220 mm height. A bought, rated window of 88 mm is in a flat pocket in its front. The target comes out from the top, so the high-voltage cover stays closed in normal service. A cap with a chimney on the ground shield keeps the straight paths of the metal away from the window. The body is a custom part: it is not quoted, not made and not tested. [docs/07-design-c.md](docs/07-design-c.md) gives the design and compares it with design A.

<p><img src="docs/img/design_c_front_left.png" alt="Design C from the front left" width="49%"> <img src="docs/img/design_c_front_right.png" alt="Design C from the front right" width="49%"></p>
<p><img src="docs/img/design_c_rear_left.png" alt="Design C from the rear left" width="49%"> <img src="docs/img/design_c_rear_right.png" alt="Design C from the rear right" width="49%"></p>
<p><img src="docs/img/design_c_cut.png" alt="Design C, cut through the middle" width="49%"> <img src="docs/img/cathode_c_cut.png" alt="Cathode of design C with the shield cap and its chimney, cut through the middle" width="49%"></p>

## Design A: steel chamber from catalogue parts

Design A is the design with the lowest build risk, because its chamber is a catalogue part. Design A uses a stainless steel ISO-K DN100 cross as the chamber. The cathode sits in the base plate, and the target looks up. The chip hangs below the lid with its face down. The lid has no clamps; the atmosphere holds it on its seal.

<p><img src="docs/img/design_a_front_left.png" alt="Design A from the front left" width="49%"> <img src="docs/img/design_a_front_right.png" alt="Design A from the front right" width="49%"></p>
<p><img src="docs/img/design_a_rear_left.png" alt="Design A from the rear left" width="49%"> <img src="docs/img/design_a_rear_right.png" alt="Design A from the rear right" width="49%"></p>
<p><img src="docs/img/design_a_cut.png" alt="Design A, cut through the middle" width="49%"></p>

## The cathode

The cathode holds the target at high voltage. Its aluminium body is the vacuum wall and the heat path, and the magnets sit in air inside the body. An earthed shield in the chamber and an earthed cover below the base plate enclose the body. The cathode needs no water cooling. The same cathode fits all three designs. In design C, the ground shield is in two parts.

<p><img src="docs/img/cathode_cut.png" alt="Cathode, cut through the middle" width="49%"></p>

## Design B: glass bell jar (not recommended)

Design B puts the same cathode below a glass bell jar with a guard. The comparison in [docs/04-design-b.md](docs/04-design-b.md) shows that design B is less safe than design A and not cheaper. The repository keeps design B as a second iteration.

<p><img src="docs/img/design_b_front_left.png" alt="Design B from the front left" width="49%"> <img src="docs/img/design_b_front_right.png" alt="Design B from the front right" width="49%"></p>
<p><img src="docs/img/design_b_rear_left.png" alt="Design B from the rear left" width="49%"> <img src="docs/img/design_b_rear_right.png" alt="Design B from the rear right" width="49%"></p>
<p><img src="docs/img/design_b_cut.png" alt="Design B, cut through the middle" width="49%"></p>

## Custom parts

A machine shop makes these parts. All other parts are catalogue parts; [docs/05-parts.md](docs/05-parts.md) lists them.

| Picture | Part | File | Qty | Material |
|---|---|---|---|---|
| <img src="docs/img/part_01_cathode_body.png" alt="Cathode body" width="160"> | Cathode body. Holds the target and carries the heat away. | [`step/01_cathode_body.step`](step/01_cathode_body.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_02_clamp_ring.png" alt="Clamp ring" width="160"> | Clamp ring. Presses the target on the body. | [`step/02_clamp_ring.step`](step/02_clamp_ring.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_03_magnet_rod.png" alt="Magnet rod" width="160"> | Magnet rod. Holds the magnets and is the high-voltage contact. | [`step/03_magnet_rod.step`](step/03_magnet_rod.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_04_magnet_carrier.png" alt="Magnet carrier" width="160"> | Magnet carrier. Holds the magnets in position. | [`step/04_magnet_carrier.step`](step/04_magnet_carrier.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_05_magnet_yoke.png" alt="Magnet yoke" width="160"> | Magnet yoke. Closes the magnetic field below the magnets. | [`step/05_magnet_yoke.step`](step/05_magnet_yoke.step) | 1 | Mild steel |
| <img src="docs/img/part_06_ground_shield.png" alt="Ground shield" width="160"> | Ground shield. Keeps the plasma on the target only. | [`step/06_ground_shield.step`](step/06_ground_shield.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_07_insulator.png" alt="Insulator" width="160"> | Insulator. Isolates the body from the base plate. | [`step/07_insulator.step`](step/07_insulator.step) | 1 | PEEK |
| <img src="docs/img/part_08_cathode_cover.png" alt="Cathode cover" width="160"> | Cathode cover. Closes the air side and carries the high-voltage jack. | [`step/08_cathode_cover.step`](step/08_cathode_cover.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_09_contact_shroud.png" alt="Contact shroud" width="160"> | Contact shroud. Keeps fingers away from the spring contact. | [`step/09_contact_shroud.step`](step/09_contact_shroud.step) | 1 | PTFE |
| <img src="docs/img/part_10_base_plate.png" alt="Base plate" width="160"> | Base plate. Carries the chamber and the cathode. | [`step/10_base_plate.step`](step/10_base_plate.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_11_lid.png" alt="Lid" width="160"> | Lid. Closes the top port and carries the chip holder. | [`step/11_lid.step`](step/11_lid.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_12_chip_holder.png" alt="Chip holder" width="160"> | Chip holder. Holds the chip above the target. | [`step/12_chip_holder.step`](step/12_chip_holder.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_13_mask_frame.png" alt="Mask frame" width="160"> | Mask frame. Keeps the chip in its pocket. | [`step/13_mask_frame.step`](step/13_mask_frame.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_14_leg.png" alt="Leg" width="160"> | Leg. | [`step/14_leg.step`](step/14_leg.step) | 4 | Aluminium 6061 |
| <img src="docs/img/part_b1_base_plate_design_b.png" alt="Base plate of design B" width="160"> | Base plate of design B. | [`step/b1_base_plate_design_b.step`](step/b1_base_plate_design_b.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_c1_body.png" alt="Body of design C" width="160"> | Body of design C. Wall and floor of the chamber in one piece. | [`step/c1_body.step`](step/c1_body.step) | 1 | Aluminium 6061-T6, wrought |
| <img src="docs/img/part_c2_lid.png" alt="Lid of design C" width="160"> | Lid of design C. Carries the chip holder. No clamps. | [`step/c2_lid.step`](step/c2_lid.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_c3_shield_tube.png" alt="Shield tube" width="160"> | Shield tube. Lower part of the ground shield; it stays in the chamber. | [`step/c3_shield_tube.step`](step/c3_shield_tube.step) | 1 | Aluminium 6061 |
| <img src="docs/img/part_c4_shield_cap.png" alt="Shield cap" width="160"> | Shield cap with chimney. Comes off from above; takes most of the stray metal. | [`step/c4_shield_cap.step`](step/c4_shield_cap.step) | 3 | Aluminium 6061 |
| <img src="docs/img/part_c5_base_ring.png" alt="Base ring" width="160"> | Base ring. Carries the body and encloses the cathode cover. | [`step/c5_base_ring.step`](step/c5_base_ring.step) | 1 | PETG, printed |
| <img src="docs/img/part_c6_guard.png" alt="Guard" width="160"> | Guard in front of the window. | [`step/c6_guard.step`](step/c6_guard.step) | 1 | Polycarbonate, 5.6 mm |
| <img src="docs/img/part_c7_target_key.png" alt="Target key" width="160"> | Target key. Turns the clamp ring from above. | [`step/c7_target_key.step`](step/c7_target_key.step) | 1 | PETG, printed |

## Safety concept

The design follows six rules. [docs/02-safety.md](docs/02-safety.md) gives the evidence for each rule.

1. The high-voltage supply cannot give more than 30 mA, and it stores less than 0.25 J.
2. An earthed chamber, an earthed cover and a coaxial cable enclose all high-voltage parts. No person can touch them.
3. The supply can give high voltage only when the chamber is in a vacuum. A vacuum switch and a gauge relay are in the enable circuit of the supply.
4. The chamber cannot hold a pressure above the atmosphere, because the lid has no clamps.
5. The design has no large glass part. The chamber is metal and has one rated window behind a polycarbonate guard: 41 mm in design A, 88 mm in design C.
6. All mains-voltage equipment is bought and certified. The design has no custom mains wiring.

## Main numbers

| Quantity | Value |
|---|---|
| Target | Disc of 1.00 inch × 0.125 inch |
| Supply | 0 to −1 kV, 30 mA at most, current control |
| Largest power | 12 W at 400 V, 18 W at 600 V |
| Cooling | No water. Design A: the heat goes into 2.9 kg of aluminium, 7.4 K rise in 20 minutes. Design C: 11.7 kg, 1.8 K. Three screws pull the rim of the cathode cover on the plate; this contact carries the heat |
| Argon pressure | 5 to 30 mTorr |
| Distance from the target to the chip | 60 mm, adjustable from 40 to 100 mm |
| Chip | Square, 32 mm at most |
| Rate, upper limit at 30 mA and 60 mm | Aluminium 12, copper 17, titanium 8, chromium 11, gold 24 nm/min |
| Rate, expected | About half of the upper limit |
| Magnetic field on the target | 480 to 555 G on a ring of 5.1 to 5.6 mm radius (model) |
| Chamber | Design A: ISO-K DN100 four-way cross, about 3 litres. Design C: aluminium body, bore 150 mm, 3.7 litres |
| Size with the pump line parts | Design A: 297 × 547 × 454 mm. Design C: 287 × 454 × 398 mm |
| Pressure that lifts the lid | Design A: 0.61 kPa above the atmosphere. Design C: 0.46 kPa |
| Pump | Oil rotary pump for the first version. Clean aluminium needs a turbo pump later |
| Cost of the parts, without the supply and the pump | Design A: about CAN$11,000. About a third of this sum is estimates. Design C: about CAN$2,200 less for bought chamber parts; its body is not quoted |

## Documents

| File | Contents |
|---|---|
| [docs/01-physics.md](docs/01-physics.md) | How DC sputtering works, with the numbers of this design |
| [docs/02-safety.md](docs/02-safety.md) | Hazards, measures, enable circuit, rules, approvals, tests |
| [docs/03-design-a.md](docs/03-design-a.md) | Design A: layout, cathode, gas line, sequences, custom parts |
| [docs/04-design-b.md](docs/04-design-b.md) | Design B and the comparison of the two designs |
| [docs/05-parts.md](docs/05-parts.md) | Parts list with vendors that sell to Canada |
| [docs/06-open-items.md](docs/06-open-items.md) | Items that are not yet measured, asked, designed or tested |
| [docs/07-design-c.md](docs/07-design-c.md) | Design C: layout, window, shield cap, service plan, custom parts, comparison with design A |
| [docs/08-requests.md](docs/08-requests.md) | Drafts of the question to the window maker and of the quote request for the body. Not sent |
| [docs/numbers.md](docs/numbers.md) | All calculated numbers. A script makes this file |
| [docs/numbers-c.md](docs/numbers-c.md) | The calculated numbers of design C. A script makes this file |
| [docs/sources.md](docs/sources.md) | Sources with quotes, and the sources that could not be read |

## Repository

| Path | Contents |
|---|---|
| `calc/physics.py` | Calculates gas, breakdown, rate, heat, forces and pumping. Makes `docs/numbers.md` |
| `calc/magnets.py` | Calculates the field of the magnets at the target surface |
| `calc/design_c.py` | Calculates the shadow of the chimney, the lid relief, stress and heat of design C. Makes `docs/numbers-c.md` |
| `cad/params.py` | All dimensions. Each has a status: verified, calculated, design choice or estimate |
| `cad/parts/` | The custom parts as code (build123d) |
| `cad/purchased.py` | Simple shapes of the bought parts |
| `cad/assembly.py`, `cad/assembly_b.py` | Designs A and B, each with a collision check |
| `cad/assembly_c.py` | Design C, with a collision check and checks of part paths, tool access and hand access |
| `cad/build.py` | Makes the STEP and STL files |
| `cad/render.py` | Makes the pictures |
| `step/`, `stl/` | Files of the custom parts |
| `assembly/` | STEP and GLB files of the designs |

## Commands

The project uses `uv` for the Python environment. All commands run from the root of the repository.

| Command | Result |
|---|---|
| `uv sync` | Installs the Python packages |
| `uv run python -m calc.physics` | Prints the numbers and writes `docs/numbers.md` |
| `uv run python -m calc.magnets` | Prints the magnetic field at the target |
| `uv run python -m cad.assembly` | Checks design A for collisions and writes its assembly files |
| `uv run python -m cad.assembly_b` | Does the same for design B |
| `uv run python -m cad.assembly_c` | Does the same for design C, and checks part paths and tool access |
| `uv run python -m calc.design_c` | Prints the numbers of design C and writes `docs/numbers-c.md` |
| `uv run python -m cad.build` | Writes the STEP and STL files of the custom parts |
| `uv run --with pyvista python -m cad.render` | Writes the pictures in `docs/img/`. With `c cparts` at the end: design C only |
