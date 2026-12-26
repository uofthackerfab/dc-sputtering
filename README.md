# DC sputtering tool

A small machine that puts a thin metal film on a chip by DC magnetron sputtering. It is designed from first principles for the Hacker Fab at the University of Toronto. The design uses no design of another university.

**Status: design only.** Nothing is ordered, built or tested. No safety office or inspection body has examined it. The machine must not operate before the approvals in [docs/02-safety.md](docs/02-safety.md), section 7.

The priorities are, in this sequence: safety, parts that can be used again, a simple design.

## Design A: steel chamber (recommended)

![](docs/img/design_a_front_left.png)
![](docs/img/design_a_front_right.png)
![](docs/img/design_a_rear_left.png)
![](docs/img/design_a_rear_right.png)
![](docs/img/design_a_cut.png)

## The cathode

![](docs/img/cathode_cut.png)

## Design B: glass bell jar (not recommended)

![](docs/img/design_b_front_left.png)
![](docs/img/design_b_front_right.png)
![](docs/img/design_b_rear_left.png)
![](docs/img/design_b_rear_right.png)
![](docs/img/design_b_cut.png)

## Custom parts

| | | |
|---|---|---|
| ![](docs/img/part_01_cathode_body.png) | ![](docs/img/part_02_clamp_ring.png) | ![](docs/img/part_03_magnet_rod.png) |
| ![](docs/img/part_04_magnet_carrier.png) | ![](docs/img/part_05_magnet_yoke.png) | ![](docs/img/part_06_ground_shield.png) |
| ![](docs/img/part_07_insulator.png) | ![](docs/img/part_08_cathode_cover.png) | ![](docs/img/part_09_contact_shroud.png) |
| ![](docs/img/part_10_base_plate.png) | ![](docs/img/part_11_lid.png) | ![](docs/img/part_12_chip_holder.png) |
| ![](docs/img/part_13_mask_frame.png) | ![](docs/img/part_14_leg.png) | ![](docs/img/part_b1_base_plate_design_b.png) |

## The safety concept in six rules

1. The high-voltage supply cannot give more than 30 mA, and it stores less than 0.25 J.
2. No high-voltage part can be touched: earthed chamber, earthed cover, coaxial cable.
3. The high voltage is possible only in a vacuum: a vacuum switch and a gauge relay are in the enable circuit of the supply.
4. The chamber cannot have a pressure above the atmosphere: the lid has no clamps.
5. There is no large glass part: a steel chamber with one window of 40 mm.
6. All mains-voltage equipment is bought and certified.

## Main numbers

| Quantity | Value |
|---|---|
| Target | 1.00 inch × 0.125 inch disc |
| Supply | 0 to −1 kV, 30 mA at most, current control |
| Largest power | 12 W at 400 V, 18 W at 600 V |
| Cooling | No water. The heat goes into 3.6 kg of aluminium: 6 K rise in 20 minutes |
| Argon pressure | 5 to 30 mTorr |
| Distance from the target to the chip | 60 mm, adjustable from 40 to 100 mm |
| Chip | Square, 32 mm at most |
| Rate, upper limit at 30 mA and 60 mm | Aluminium 12, copper 17, titanium 8, chromium 11, gold 24 nm/min |
| Rate, expected | About half of the upper limit |
| Magnetic field on the target | 480 to 555 G on a ring of 5.1 to 5.6 mm radius (model) |
| Chamber | ISO-K DN100 four-way cross, about 3 litres |
| Pump | Oil rotary pump for the first version. Clean aluminium needs a turbo pump later |
| Cost of the parts, without the supply and the pump | About CAN$11,000, with estimates for about a third of it |

## Documents

| File | Contents |
|---|---|
| [docs/01-physics.md](docs/01-physics.md) | How DC sputtering works, with the numbers of this design |
| [docs/02-safety.md](docs/02-safety.md) | Hazards, measures, enable circuit, rules, approvals, tests |
| [docs/03-design-a.md](docs/03-design-a.md) | Design A: layout, cathode, gas line, sequences, custom parts |
| [docs/04-design-b.md](docs/04-design-b.md) | Design B and the comparison of the two designs |
| [docs/05-parts.md](docs/05-parts.md) | Parts list with vendors that sell to Canada |
| [docs/06-open-items.md](docs/06-open-items.md) | What must be measured, asked, designed and tested |
| [docs/numbers.md](docs/numbers.md) | All calculated numbers (made by a script) |
| [docs/sources.md](docs/sources.md) | Sources with quotes, and what could not be read |

## Repository

| Path | Contents |
|---|---|
| `calc/physics.py` | Gas, breakdown, rate, heat, forces, pumping. Makes `docs/numbers.md` |
| `calc/magnets.py` | Field of the magnets at the target surface |
| `cad/params.py` | All dimensions, each with a status: verified, calculated, design choice or estimate |
| `cad/parts/` | The custom parts as code (build123d) |
| `cad/purchased.py` | Simple shapes of the bought parts |
| `cad/assembly.py`, `cad/assembly_b.py` | Both designs, with a collision check |
| `cad/build.py` | Makes the STEP and STL files |
| `cad/render.py` | Makes the pictures |
| `step/`, `stl/` | Files of the custom parts |
| `assembly/` | STEP and GLB files of both designs |

## Commands

```bash
uv sync
```

```bash
uv run python -m calc.physics
```

```bash
uv run python -m calc.magnets
```

```bash
uv run python -m cad.assembly
```

```bash
uv run python -m cad.assembly_b
```

```bash
uv run python -m cad.build
```

```bash
uv run --with pyvista python -m cad.render
```
