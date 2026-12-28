# Design C: aluminium cylinder with a flat window

Design C is one aluminium cylinder with a large window in its front. It uses the cathode, the chip holder, the supply, the gas line and the enable circuit of design A without a change. Only the chamber, the lid and the upper part of the ground shield are new.

Design C is the design that the project develops now. Its body is a custom part that is not quoted, not made and not leak-tested. Design A stays valid as the design with the lowest build risk (section 12).

![Design C, front left](img/design_c_front_left.png)
![Design C, front right](img/design_c_front_right.png)
![Design C, rear left](img/design_c_rear_left.png)
![Design C, rear right](img/design_c_rear_right.png)

Cut through the middle:

![Design C, cut](img/design_c_cut.png)

## 1. Aims, in the sequence of their priority

1. **Safety.** All rules of [02-safety.md](02-safety.md) apply. Section 10 of that page gives what is different for design C.
2. **A long life with few problems.** The aim is 1000 runs with no repair. The known problems are: arcs, metal on the window, hot magnets, and unwanted material in the film.
3. **Looks.** A cylinder with the same height and diameter. A window that shows the plasma clearly and stands out as little as possible.
4. **With no loss on 1 to 3:** a simple construction with few parts, a small chamber, a low cost, a fast build, and parts that are easy to buy.

## 2. Layout

| Part | Position | Function |
|---|---|---|
| Body: aluminium 6061-T6, 220 mm diameter × 220 mm, bore 150 mm, 11.1 kg | Centre | Wall and floor in one piece. It is the chamber and the earth point. The cathode is in its floor, which is 13 mm thick, as the base plate of design A |
| Window: Ideal Vacuum HALO ISO-100, view 88 mm | Front, in a flat pocket | The operator sees the space between the target and the chip |
| Glass disc, 100 × 2 mm | In the window recess, on the vacuum side | Takes the metal in place of the window. It is a wear part |
| Guard: polycarbonate plate, 140 × 144 × 5.6 mm | 35 mm in front of the flat face | Stops pieces of glass, and keeps hard objects away from the window |
| Lid: aluminium disc, 220 × 10 mm, with a centring boss of 3 mm and the chip holder | Top | The chip hangs with its face down, 60 mm above the target. The lid has no clamps |
| Shield tube and shield cap | Around the cathode stem | The earthed shield, now in two parts. The cap has a chimney and comes off from above |
| Pump port, KF40 | Rear, 45 mm above the floor | Tee, valve, gauge, vacuum switch and gas inlet, as in design A |
| Base ring, 200 mm diameter × 140 mm | Below the body | Carries the body. It encloses the cathode cover and the cable. An opening at the rear lets the cable out |

Size with the pump line parts: 287 mm wide, 454 mm deep, 398 mm high. Design A is 297 × 547 × 454 mm. The chamber volume is 3.7 litres (design A: about 3 litres).

## 3. Reasons for the main choices

- **One body with no welds.** A chamber from sheet or tube needs welds that must be leak-tight. A body from one bar needs only turning and milling, and it has no joint between wall and floor. The material must be wrought bar or plate, not a casting: a casting can have pores that leak.
- **Bore of 150 mm.** A hand goes in from the top and gets to the target (CAD check: a hand of 100 × 45 mm with two fingers at the clamp ring). All service is then from the top, with the high-voltage cover closed.
- **Thick wall (35 mm).** The wall holds the window pocket, the port face and all threads, so the body needs no flanges and no inserts. It is also the heat sink: 11.7 kg of aluminium get 1.8 K warmer in a run of 20 minutes. The cover screws pull the rim of the cathode cover on the floor of the body; this contact carries the heat.
- **A bought, rated window.** The maker gives its limits in writing [S-HALO]. A custom glass window would have no rating.
- **A flat pocket for the window.** The pocket is 27 mm deep at its centre and stops 30 mm below the rim, so the rim stays a full ring for the lid seal. The window is 26 mm thick [S-HALO]. Its trim ring ends 2.9 mm outside the round outline; the guard ends 13.6 mm outside. The window cannot be fully inside the outline: a deeper pocket would cut into the bore.
- **One port, at the rear and low.** The shield tube is between the port and the target, so no metal goes into the pump line. The position of the gas inlet does not matter: at 10 mTorr, diffusion mixes the gas much faster than the flow moves it (Péclet number 0.03, [numbers-c.md](numbers-c.md)).
- **A lid with no clamps.** As in design A, the lid is the pressure relief. It lifts at 0.46 kPa above the atmosphere (design A: 0.61 kPa). During a run, the atmosphere holds it with 2,980 N.
- **A base ring, not legs.** The ring closes the space around the cathode cover and the high-voltage cable. The tool cannot fall over easily: a force of 59 N down on the end of the pump valve is necessary (estimate).

## 4. The window

| Property | Value | Source |
|---|---|---|
| Part | Ideal Vacuum HALO ISO-100, P1011601 | [S-HALO] |
| View diameter, total thickness | 88 mm, 26 mm | Maker drawing ISO-01-330 [S-HALO] |
| Glass | Tempered glass, 3/8 inch (9.5 mm) | Maker manual [S-HALO] |
| Rating | Vacuum only. Temperature −20 to 150 °C. Temperature change below 10 °C for each minute | Maker manual [S-HALO] |
| Force from the atmosphere | 616 N | Calculated |
| Stress in the glass | 2.6 to 3.4 MPa. Tempered glass has 69 MPa or more of compression in its surface [S-TEMPER]: a factor of 20 or more | Calculated |
| Fastening | ISO100 centering ring and four single claw clamps (M8) into the body. The maker gives four clamps as the minimum and eight as the best number [S-HALO] | |

The maker writes: "NEVER subject a viewing window equipped chamber to positive internal pressure" [S-HALO]. The measures against pressure are the same as in design A: the lid with no clamps, the regulator at 0.3 bar and the fixed orifice. At the pressure that lifts the lid, the force on the glass to the outside is 2.8 N. This is a small force, but the rule of the maker has no lower limit. Thus the maker must confirm this in writing before the window is ordered ([08-requests.md](08-requests.md)).

The glass disc lies in the recess behind the centering ring. The lip of the ring keeps it in the recess with a play of 0.2 mm, so the disc cannot touch the window and scratch it. Four slots in the ledge let the gas out from behind the disc. The disc carries no pressure: it has vacuum on both sides.

To change the disc: remove the guard (four M4 screws), the four claw screws (M8) and the window with its ring. The CAD check moves the window 80 mm to the front; nothing touches. An L key has a free swing of 360° on each of these screws.

## 5. The shield cap and its chimney

![Cathode of design C, cut](img/cathode_c_cut.png)

The ground shield of design A is one tube. The clamp ring of the target cannot go past its lip, so design A takes the cathode body out through the floor for each target change. Design C cuts the shield in two:

- The **shield tube** stays in the chamber. Three vented M3 screws hold its foot on the floor.
- The **shield cap** sits on the tube and has the lip that covers the clamp ring. Three M3 screws from above hold it. The gap to the high-voltage parts stays 1.5 mm at all places (CAD check), as in design A [S-DARK].

The cap has a **chimney**: a tube of 32 mm inside diameter that stands 24 mm above the target surface. Commercial sputter sources have such chimneys [S-CHIMNEY]. Its functions:

1. **No straight path from the target to the window.** The calculation makes an exact test of the rays from the target to the glass disc. The lowest chimney that puts all of the disc in shadow is 21.5 mm: the ray from the far edge of the target to the top of the disc decides it. The design uses 24 mm, so the margin is 2.5 mm. With the lip only, 55 % of the disc area sees the target, and the largest film on the disc is 36 nm of copper in one run.
2. **The cap takes the metal that would go on the walls.** Of all sputtered atoms, 31 % stop on the lip (as in design A), 40 % stop in the chimney and 29 % go out to the chip, the holder and the lid.
3. **No loss at the chip.** At 60 mm and at 100 mm, each point of the chip sees the same part of the target as with the lip only. At 40 mm, a corner of the chip sees 81 % in place of 88 %.

Two limits of the chimney:

- **Collisions.** At 10 mTorr, an atom goes about 5 mm between two collisions, and the window is 84 mm from the target. Thus some metal goes around the chimney. An upper limit is 13 nm of copper on the disc in one run: the metal that leaves the chimney, spread evenly on all surfaces above the target. The disc is at the side, so the real value is lower. A test must measure it. This is the reason for the glass disc.
- **The view.** The operator cannot see the target surface: a point that sees the target also gets its metal. The operator sees the plasma between the top of the chimney and the chip. This space is in the centre of the window. If this view is not sufficient, a later cap can have a narrow slot that shows the target to one small area of the disc.

The film on the inside of the chimney grows by about 0.9 µm of copper in each run (mean value). A thick film can come off in flakes, and the chimney is above the target. A flake on the target or in the gap of 1.5 mm can cause an arc or a short circuit. Thus the cap is a wear part: section 8 gives the interval.

## 6. How the design handles each known problem

| Problem | Cause | Measure in design C | What stays |
|---|---|---|---|
| Arcs | Oxide on a new target [S-ARC]; flakes; a wrong gap | Gap of 1.5 mm at all places; current limit of the supply; cap changed before its film is thick | Flakes from the chimney (section 5) |
| Short circuit of the cathode | Metal film across the insulator | The insulator is below the floor, in air. No sputtered metal gets to it | — |
| Metal on the window | Straight paths from the target; atoms that the gas scatters | Chimney for the straight paths; glass disc for the scattered atoms | The disc is a wear part. Its interval is not known |
| Hot magnets | Heat from the target | Magnets in air, in the cathode of design A; 11.7 kg of aluminium as the heat sink; magnets of the SH grade, good to 150 °C [S-MAGNET] | Calculated only: 53 °C in continuous operation. The thermal resistance of the contact between the cathode cover and the floor is not in this number (section 13, item 9) |
| Air and water in the film | Leaks; water on the walls; trapped volumes | One body with no welds; three seals on the chamber in place of five; vented screws; slots behind the disc; the rim inside the lid seal is 0.5 mm lower, so no closed gap; argon vent | A rotary pump alone gives bad aluminium films ([01-physics.md](01-physics.md), section 8) |
| Pump oil in the film | Oil vapour from the pump | Foreline trap and pump valve, as in design A | — |
| Metal of an earlier run in the film | Old film on parts near the target | One cap for each metal. The cap holds 71 % of the metal | Film on the chip holder and the lid |
| Plastic in the vacuum | Printed parts give off gas | No printed part is in the vacuum. The base ring and the target key are in air | — |
| Wear of threads | Screws that the operator opens often | A target change opens three M3 screws in the shield tube, which is a small part that can be made again. No thread in the body is opened in normal service, except for a disc change | — |
| Wear of the lid seal | The lid opens for each run | Standard O-ring AS568-264 in a groove in the body. The lid has a flat face only | Examine the O-ring for each run; a spare costs little |

## 7. How a target is changed

All steps are from the top. The cathode cover stays closed, and no vacuum seal of the cathode is opened. Each step was examined in the CAD model (`uv run python -m cad.assembly_c`).

1. Vent the chamber. Take the key out. Remove the SHV cable from the supply. Wait 5 minutes.
2. Lift the lid with the chip holder and put it on the bench with the holder up. Its earth braid stays connected.
3. Remove the three cap screws (M3, hex 2.5 mm) with a straight driver from above. Lift the cap out.
4. Put the target key on the clamp ring: its two pins go into the two holes. Unscrew the clamp ring and lift it out.
5. Lift the target out with gloves. It stands 2.6 mm above its seat.
6. Put the new target in the seat. Screw the clamp ring on with the key. Hand force is sufficient.
7. Put a clean cap on. Tighten the three screws.
8. Examine the lid O-ring. Put the lid on.

The CAD check gives a free path of 160 mm up for the cap, the clamp ring and the target, and of 260 mm for the lid with the holder.

## 8. Service plan for 1000 runs

One run is 20 minutes at 30 mA. The numbers are estimates until the first runs give data.

| Part | Interval | Reason |
|---|---|---|
| Target | Copper: 80 to 120 runs. Aluminium: 116 to 174 runs | 20 to 30 % of the target can be used (assumption) |
| Shield cap | Examine it with a lamp each 25 runs. Clean or change it at each target change, and at once when a flake is visible | Copper film in the chimney: 0.9 µm each run. No source gives the thickness at which a film comes off |
| Glass disc | When the view is dim | Upper limit 13 nm of copper each run (section 5). The first runs must measure the real value |
| Lid O-ring | Wipe and examine at each run. Change it when it has a cut or a flat face | It is the only seal that opens in normal operation |
| Shield tube, chip holder, lid | Clean when a film comes off | Far from the target; thin film |
| Window, its O-ring, port seals, cathode seals | No service | They stay closed |

A cap is cleaned by glass beads [S-CHIMNEY] or is made again; it is a turned part of 0.03 kg. Two or three caps for each metal are a good stock.

## 9. Sequence of one run

The sequence of design A applies ([03-design-a.md](03-design-a.md), section 5), with these differences:

- The earth braid of the lid is never removed.
- Before the run: examine the window for scratches, and make sure that the guard is in position.
- The operator stays at the tool during the vent, until the lid is loose.

## 10. Assembly sequence

1. Put the body on the bench with its top down, on a clean soft cloth. The lid O-ring is not in its groove.
2. Insulator with its O-ring: three M4 × 16 screws. Cathode body with target, clamp ring, magnets and rod: six M4 × 10 screws. Pad and cover: three M4 × 35 screws, tightened in turns until the rim of the cover is on the floor all around. These are the steps of design A.
3. Base ring: four M6 × 20 screws with washers. A long hex key goes in through the open end of the ring (CAD check).
4. Turn the tool over. It weighs about 13 kg; two hands on the body, not on the base ring.
5. Shield tube from above: three vented M3 × 10 screws. Shield cap: three M3 × 8 screws.
6. Glass disc in the recess. Centering ring. Window. Four single claw clamps with their M8 screws; tighten them in a cross sequence until the centering ring touches both faces [S-HALO]. Four standoffs and the guard.
7. Rear port: KF40 centering ring, tee and bulkhead clamp with six M5 × 16 screws. An L key has a free swing of 180° or more on each screw. Then the valve, the small cross, the gauge, the vacuum switch and the gas line, as in design A.
8. Lid O-ring in its groove. Chip holder on the lid. Lid on the body.
9. Earth wire from the M6 stud at the rear left of the body to the supply. Braid from the lid to the M6 stud at the rear top of the body.
10. Tests of [02-safety.md](02-safety.md), section 8.

## 11. Custom parts

The STEP files are in `step/`. The cathode parts 01 to 05, 07 to 09, 12 and 13 of design A are used with no change. Parts 06, 10, 11 and 14 of design A are not used.

| File | Part | Material | Size (mm) | Mass | Notes for the machine shop |
|---|---|---|---|---|---|
| `c1_body` | Body | Aluminium 6061-T6, wrought bar or plate, no casting | 220 × 220 | 11.1 kg | Four seal faces with Ra 0.4 µm: the floor of the O-ring groove in the top rim; the flat window face from 102.3 to 130 mm; the flat port face from 41 to 60 mm; the lower face of the floor from 48.4 to 62 mm. The tool marks must follow each seal as circles around its axis, and must not cross it |
| `c2_lid` | Lid | Aluminium 6061 | 220 × 13 (disc of 10 mm and boss of 3 mm) | 1.17 kg | Lower face from 180 to 205 mm: Ra 0.4 µm, turned |
| `c3_shield_tube` | Shield tube | Aluminium 6061 | 68 × 70 | 0.07 kg | Bore 43 mm, wall 1.5 mm |
| `c4_shield_cap` | Shield cap, 3 pieces or more | Aluminium 6061 | 60 × 33.6 | 0.03 kg | Inside of the chimney: rough finish (glass beads) so that the film holds |
| `c5_base_ring` | Base ring | PETG, printed; or aluminium 6061 | 200 × 140 | 0.92 kg in PETG | Not in the vacuum |
| `c6_guard` | Guard | Polycarbonate sheet, 5.6 mm | 140 × 144 | 0.14 kg | Four holes of 4.5 mm. Cut from the sheet of the parts list |
| `c7_target_key` | Target key | PETG, printed, with two steel pins of 2 mm | 110 × 40 × 215 | 0.13 kg | A tool. Not in the vacuum during a run |

Threads in the body. They are not in the model:

| Thread | Number | Position | Depth |
|---|---|---|---|
| M8 | 4 | Window face, circle of 145 mm, at 45° | 16 mm |
| M4 | 4 | Window face, at ±62 mm and ±66 mm from the window axis | 8 mm |
| M5 | 6 | Port face, circle of 62 mm [S-BULKHEAD] | 10 mm |
| M4 | 6 | Lower face of the floor, circle of 96 mm, for the insulator and the cover. Blind: they must not go through the floor | 10 mm |
| M3 | 3 | Upper face of the floor, circle of 59 mm, for the shield tube. Blind | 6 mm |
| M6 | 4 | Lower face of the body, circle of 160 mm | 15 mm |
| M6 | 2 | Outside of the wall: rear left, 20 mm above the floor; rear, 190 mm above the floor | 12 mm |

| | | |
|---|---|---|
| ![](img/part_c1_body.png) | ![](img/part_c2_lid.png) | ![](img/part_c3_shield_tube.png) |
| ![](img/part_c4_shield_cap.png) | ![](img/part_c5_base_ring.png) | ![](img/part_c6_guard.png) |
| ![](img/part_c7_target_key.png) | | |

## 12. Comparison with design A

Each line compares the two designs from the data only.

| | Design A, steel cross | Design C, aluminium cylinder |
|---|---|---|
| High voltage | Same cathode, supply and enable circuit | Same |
| Opening of the high-voltage cover in normal service | At each target change: cover off, cathode body out | Never. The target comes out from the top |
| Glass | Window of 41 mm, 134 N | Window of 88 mm, 616 N. Tempered glass of 9.5 mm with a stress factor of 20 or more |
| Guard in front of the glass | Polycarbonate disc of 70 mm | Polycarbonate plate of 140 × 144 mm |
| Pressure that lifts the lid | 0.61 kPa | 0.46 kPa |
| Stored energy of the vacuum | 3 litres: 0.3 kJ | 3.7 litres: 0.37 kJ |
| Chamber wall | Catalogue part from stainless steel, made and tested for vacuum | Custom part from aluminium. Its leak rate is not known before a test |
| Seals on the chamber, without the cathode | Five: base, lid, two reducers, window | Three: lid, window, port |
| Seals that open at a target change | Lid and the O-ring of the cathode body | Lid only |
| Metal on the window | No chimney and no disc. Not calculated | Chimney and glass disc |
| View | 41 mm | 88 mm |
| Mass of the lid with knob, rods and holder | 0.59 kg | 1.39 kg |
| Size | 297 × 547 × 454 mm | 287 × 454 × 398 mm |
| Chamber parts | About CAN$3,100, all from stock | Bought parts about CAN$930. Body and lid: not quoted |
| Time to get the parts | Days | The machine shop and its transport decide |
| Port for a turbo pump later | ISO100: about 50 L/s at the chamber | KF40: about 38 L/s at the chamber |

Result:

- **Safety.** The two designs have the same electrical concept and the same kind of pressure relief; the lid of design C lifts at a lower pressure. Design C has more glass. Design A opens the high-voltage cover about ten times in 1000 runs, and a rule for the operator (remove the cable) is then the measure. Design C removes this work. Neither design is clearly safer than the other from these data; the remaining risks are of different kinds.
- **Long life.** Design C is better: service from the top, wear parts that are small and cheap, fewer seals, no cathode seal that opens.
- **Build risk.** Design A is better: its chamber is a catalogue part. Design C depends on one custom part and on its seal faces.
- **Cost and time.** Not decided before the quote for the body.

## 13. What is not known

| # | Item | Effect |
|---|---|---|
| 1 | Price and delivery time of the body | Decides if design C is cheaper than design A |
| 2 | Leak rate of the body and of its four seal faces (the fifth seal face is on the lid) | A rate-of-rise test after the build gives it. JLCCNC writes that its finish "can reach Ra 0.8" [S-JLC]; the seals need Ra 0.4 µm |
| 3 | Answer of the window maker about 0.46 kPa above the atmosphere | Without it, the window is not ordered |
| 4 | Dimensions of the bought window and of the centering ring that are estimates in the model | Recess depth, clamp position ([06-open-items.md](06-open-items.md)) |
| 5 | Does the plasma start with the chimney? | Not tested. If not, the chimney is made shorter on a lathe; the disc then gets more metal |
| 6 | Film on the glass disc for each run | Decides how often the disc is changed |
| 7 | Thickness at which the film in the chimney comes off | Decides the interval of the cap |
| 8 | The CAD check does not model the groove in which a claw clamp holds the window flange | The check of the window path is valid only with the claws removed, which is the real sequence |
| 9 | Thermal resistance of the contact between the rim of the cathode cover and the floor of the body | Not known. The three cover screws close this contact, and the heat numbers use it. With a bad contact, the cathode alone takes the heat: 37 K rise in one run ([numbers-c.md](numbers-c.md)). Test 7 of [02-safety.md](02-safety.md), section 8, measures the cover temperature |
| 10 | Shutter in front of the chip | Design C has none, as design A. The first metal of each run goes on the chip ([06-open-items.md](06-open-items.md), section 3) |
| 11 | Ultraviolet light through the window of 88 mm | No source was read for the light that the window glass and the polycarbonate plate let through ([02-safety.md](02-safety.md), section 9) |
