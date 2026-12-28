# Design B: glass bell jar (not recommended)

Design B uses the same cathode, the same chip holder, the same supply and the same enable circuit as design A. Only the chamber is different: a glass bell jar on a round base plate.

![Design B, front left](img/design_b_front_left.png)
![Design B, front right](img/design_b_front_right.png)
![Design B, rear left](img/design_b_rear_left.png)
![Design B, rear right](img/design_b_rear_right.png)

Cut through the middle:

![Design B, cut](img/design_b_cut.png)

## 1. Parts that are different from design A

| Part | Design B |
|---|---|
| Chamber | Pyrex bell jar, 260 mm outside diameter × 305 mm, with an L-shaped gasket on its rim |
| Guard | A cage around the jar. The vendor of the jar writes that its jars "must be used with a guard" [S-JAR] |
| Base plate | Aluminium disc, 340 × 16 mm. A pocket in its lower face makes it 13 mm thick at the cathode, so all cathode parts fit without a change |
| Ports | Two KF40 ports through the base plate, held by bulkhead clamps (six M5 screws on a 62 mm circle [S-BULKHEAD]): one for the pump, one for the gauge, the vacuum switch and the gas |
| Chip holder | On three threaded rods that stand on the base plate |
| Window | Not necessary |

File for the machine shop: `step/b1_base_plate_design_b.step`.

![](img/part_b1_base_plate_design_b.png)

## 2. Comparison

Each line compares the two designs from the data only.

| | Design A, steel cross | Design B, glass bell jar |
|---|---|---|
| Stored energy of the vacuum (pressure × volume) | 3 litres: 0.3 kJ | 14 litres: 1.4 kJ |
| Wall material | Stainless steel: bends, does not shatter | Glass: shatters. The maker rates it for vacuum, with the words "Do not use with heat or pressure applications" [S-PYREX] |
| Largest glass area | Window, 41 mm | Jar, 260 mm × 305 mm |
| Guard | Polycarbonate disc of 70 mm | Cage around the full jar; the operator must not run without it |
| Pressure above the atmosphere | The lid lifts at 0.61 kPa | The jar lifts at about 0.8 kPa (jar of about 4 kg, estimate). A jar that lifts can fall |
| Earthed wall around the plasma | Yes, all sides | No. Glass is an insulator. The earth is the base plate only |
| Light from the plasma | Through a small window | In all directions |
| Heat and thermal shock | Not a problem | Glass can crack when its temperature changes fast [S-WINDOW-IV] |
| Handling | The operator lifts a lid of 0.59 kg | The operator lifts a glass jar of about 4 kg for each chip, with the guard |
| View of the process | Small | Very good |
| Room inside | Diameter 97 mm | Diameter 248 mm: larger chips, more than one cathode |
| Volume to pump | 3 litres | 14 litres |
| Price of the chamber parts | Cross, two reducers, window, rings, clamps: about CAN$3,100 | Jar with guard and gasket: Can $2,936 [S-JAR]; base plate and bulkhead clamps in addition |
| Free port for a turbo pump | Yes: ISO100 | No. A new base plate is necessary |

## 3. Result

Design A is the safer design, and it is not more expensive. The bell jar has two real advantages: the view and the room inside. Neither is necessary for chips of 32 mm.

The glass is the largest hazard that design B adds, and a guard is the only measure against it. A guard is a measure of the second kind (a barrier), not of the first kind (no hazard). Thus design A is the better design of these two. Design C ([07-design-c.md](07-design-c.md)) came later; its page compares it with design A.

Design B stays in the repository for two reasons: it shows that the cathode is one module that fits both chambers, and it is a starting point if a later machine needs more room.

## 4. If design B is built

1. Buy the jar, the gasket and the guard as one package from one vendor. Do not use a jar without a vacuum rating, and do not use a jar with a scratch or a chip in the glass.
2. Fasten the guard to the base plate. The run must not start without it.
3. Keep the plasma away from the glass: the ground shield and a metal tube around the space between the target and the chip (a "chimney") keep the discharge in the centre.
4. All rules of [02-safety.md](02-safety.md) apply.
