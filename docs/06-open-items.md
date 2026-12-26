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
| 6 | Make the 2D drawings for the machine shops: threads, seal faces (Ra 0.8 µm), tolerances. The STEP files have no threads |
| 7 | Ask ProtoShop and PCBWay for a quote for the PEEK insulator. JLCCNC does not offer PEEK |
| 8 | Read the price and the stock of the magnets K&J D62SH and D44SH. If one is not available: a samarium-cobalt ring of 25.4 × 15.88 × 6.35 mm (SuperMagnetMan R1060) with the same centre magnet gives 540 to 620 G on a ring of 6 mm radius in the same model; the carrier is then not necessary |
| 9 | Design the contact in the cover with the real SHV jack: how the jack is fastened, how the spring pin is fastened on its centre pin, and the test that a test finger cannot touch it |

## 3. Not designed yet

| # | Item | Notes |
|---|---|---|
| 1 | Shutter in front of the chip | Without it, the first metal of each run goes on the chip. A simple version: a steel flag on one of the holder rods, moved by a magnet from the outside of the steel wall. It needs no feedthrough |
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
| 5 | Temperature of the cathode and of the chip | Cathode: 14 K rise in continuous operation. Chip: not calculated |
| 6 | Quality of aluminium films with a rotary pump only | Expected to be bad ([01-physics.md](01-physics.md), section 8) |

## 5. Sources that could not be read

See the end of [sources.md](sources.md).
