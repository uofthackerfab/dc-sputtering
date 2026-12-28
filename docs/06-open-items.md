# Open items

Nothing is ordered and nothing is built. This page lists what is not yet known or not yet done, in the sequence in which it must be done.

## 1. Before any order

| # | Item | Why |
|---|---|---|
| 1 | Show [02-safety.md](02-safety.md) to the safety office of the institution and to the owner of the laboratory | They decide if the machine can operate, and where |
| 2 | Ask the Electrical Safety Authority, or an inspection body that it names, if this machine needs a field evaluation | Ontario asks for an approval of electrical equipment before use [S-ESA]. It is not certain that bought, certified instruments with a contact loop between them need no evaluation |
| 3 | Ask for quotes for the supply: Matsusada EQ-1N30 and XP Power MK2N37.5L. Ask each maker for: the certification mark for Canada, the output capacitance, the voltage and current of the interlock input, the output connector and a matching cable | The supply is the centre of the safety concept. Its numbers must come from the maker in writing |
| 4 | Confirm the largest chip size | The chip holder is made for a square chip of 32 mm. This value is an estimate |

## 2. Before the custom parts are ordered

The custom parts must fit the bought parts. Four dimensions of the bought parts are not in any table that could be read. Buy the chamber parts first and measure them.

| # | Measure on the bought part | Value in the model | Custom part that depends on it |
|---|---|---|---|
| 1 | Centering ring ISO100: outside diameter of its lip, and how far the lip stands out on each side | 102.0 mm [V], 1.9 mm [E] | Recess in the base plate and in the lid: 102.3 mm wide, 3.0 mm deep. The recess must be deeper than the lip |
| 2 | Cross: inside diameter of its tube | 97.4 mm [E] | Chip holder, 92 mm |
| 3 | Single claw clamp: height, and the distance from its screw to the flange | 145 mm bolt circle [V], shape [E] | Position of the eight M8 threads in the base plate |
| 4 | SHV jack: mounting thread or hole, length of the part behind the panel | 12.7 mm thread [E] | Cover floor, shroud, length of the contact pin |
| 5 | Convection gauge and vacuum switch: size | [E] | None; the pictures only |

Then:

| # | Item |
|---|---|
| 6 | Make the 2D drawings for the machine shops: threads, seal faces (Ra 0.4 µm), tolerances. The STEP files have no threads |
| 7 | Ask ProtoShop and PCBWay for a quote for the PEEK insulator. JLCCNC does not offer PEEK |
| 8 | Read the price and the stock of the magnets K&J D62SH and D44SH. If one is not available: a samarium-cobalt ring of 25.4 × 15.88 × 6.35 mm (SuperMagnetMan R1060) with the same centre magnet gives 540 to 620 G on a ring of 6 mm radius in the same model; the carrier is then not necessary |
| 9 | Design the contact in the cover with the real SHV jack: how the jack is fastened, how the spring pin is fastened on its centre pin, and the test that a test finger cannot touch it |

## 3. Not designed yet

| # | Item | Notes |
|---|---|---|
| 1 | Shutter in front of the chip | Without it, the first metal of each run goes on the chip. A simple version: a steel flag on one of the holder rods, moved by a magnet from the outside. It needs no feedthrough. In design A the magnet acts through the steel wall of the cross (about 2 mm). In design C the wall is 35 mm thick, so the magnet must act through the lid (10 mm of aluminium). No design has a shutter now, and no version is designed or tested |
| 2 | Turbo pump | Necessary for clean aluminium. Port and reducer are known; valve sequence, throttle and interlock are not designed |
| 3 | Thickness measurement | Version 1 uses time only. Measure the first films with a profilometer or by sheet resistance and make a table of rate against current |
| 4 | Small box for the emergency stop and the key switch | Two holes of 22 mm in a plastic box |
| 5 | Frames for other chip sizes | One frame for each size |

## 4. Physics that only a test can answer

| # | Question | Estimate now |
|---|---|---|
| 1 | Does the plasma start and stay stable at 30 mA or less on a 1 inch target? | The current density on the erosion ring is 30 mA/cm², inside the usual range of 4 to 60 mA/cm² [S-MAGNETRON]. Not tested |
| 2 | Real deposition rate | Half of the upper limit: 6 nm/min for aluminium at 30 mA and 60 mm |
| 3 | Real field of the magnets | 480 to 555 G in the model. Measure with a gaussmeter before the first run |
| 4 | Pressure for a stable plasma | 5 to 30 mTorr. A weak magnetron can need more |
| 5 | Temperature of the cathode and of the chip | Cathode cover: 15 K rise in continuous operation (design A), 13 K (design C); magnets at 55 °C (design A) or 53 °C (design C). The thermal resistance of the contact between the cover and the plate is not in these numbers. Chip: not calculated |
| 6 | Quality of aluminium films with a rotary pump only | Expected to be bad ([01-physics.md](01-physics.md), section 8) |

## 5. Design C

These items are for design C only ([07-design-c.md](07-design-c.md)). The items of sections 1 to 4 apply to design C also, except the dimensions of the cross.

Before any order:

| # | Item | Why |
|---|---|---|
| 1 | Send the question to the window maker ([08-requests.md](08-requests.md)) | The maker forbids all pressure above the atmosphere behind the window [S-HALO]. The lid lifts at 0.46 kPa |
| 2 | Send the quote request for the body ([08-requests.md](08-requests.md)) | The price and the time decide between design A and design C |
| 3 | Find a vendor for the glass disc of 100 × 2 mm | No vendor page was read |

Buy the window, the centering ring, one claw clamp and the bulkhead clamp first, and measure them before the body is ordered:

| # | Measure on the bought part | Value in the model | What depends on it |
|---|---|---|---|
| 4 | Centering ring ISO100: outside and inside diameter of its lip, and how far the lip stands out | 102.0 mm, 98.8 mm [V], 1.9 mm [E] | Recess in the body: 102.3 mm wide, 4.1 mm deep (lip + disc of 2 mm + 0.2 mm) |
| 5 | Window: flange diameter and thickness, bore of the flange, diameter of the trim ring | 130 × 12 mm, 113 mm (scaled from the drawing; the drawing says not to scale) | Depth of the pocket, position of the guard |
| 6 | Single claw clamp: height, and the distance from its screw to the flange | Circle of 145 mm [V], shape [E] | Position of the four M8 threads |
| 7 | Bulkhead clamp: one piece or two halves, outside diameter, height | 78 × 10 mm [E] | Diameter of the flat port face (85 mm). A clamp in one piece must go on the tee before the tee is installed |
| 8 | SHV plug with its cable: height below the cathode cover | Base ring of 140 mm [E] | Height of the base ring |

Not designed yet:

| # | Item | Notes |
|---|---|---|
| 9 | 2D drawings of the body and the lid | Threads, the five seal faces (four on the body, one on the lid), tolerances |
| 10 | Shutter in front of the window | Only if the glass disc gets dark too fast. A steel flag that a magnet moves from the outside. The shutter in front of the chip is item 1 of section 3 |
| 11 | Cap with a sight slot | Only if the view of the plasma above the chimney is not sufficient |
| 12 | Turbo pump on the KF40 port | About 38 L/s at the chamber with a pump of 66 L/s (estimate) |

Only a test can answer:

| # | Question | Estimate now |
|---|---|---|
| 13 | Leak rate of the custom body | Not known |
| 14 | Does the plasma start and stay stable with the chimney? | Not known. Commercial sources have chimneys [S-CHIMNEY] |
| 15 | Film on the glass disc for each run | 0 nm on straight paths; 13 nm of copper as the upper limit with gas collisions |
| 16 | Film thickness at which the chimney loses flakes | Not known. The film grows by 0.9 µm of copper each run |

## 6. Sources that could not be read

See the end of [sources.md](sources.md).
