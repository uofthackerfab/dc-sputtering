# Design A: steel chamber from catalogue parts

Design A is the design with the lowest build risk: its chamber is a catalogue part. Design C ([07-design-c.md](07-design-c.md)) came later and is the design that the project develops now; section 12 of its page compares the two.

Design A has no large glass part. The chamber is a catalogue part from stainless steel. Four of its dimensions are estimates that must be measured before the custom parts are ordered ([open items](06-open-items.md)).

![Design A, front left](img/design_a_front_left.png)
![Design A, front right](img/design_a_front_right.png)
![Design A, rear left](img/design_a_rear_left.png)
![Design A, rear right](img/design_a_rear_right.png)

Cut through the middle:

![Design A, cut](img/design_a_cut.png)

## 1. Layout

| Part | Position | Function |
|---|---|---|
| Base plate, 240 × 240 × 16 mm, on four legs | Bottom | Carries all parts. It is the earth point. The cathode goes through its centre. |
| ISO-K DN100 four-way cross | On the base plate, held by four claw clamps | The chamber. Inside diameter about 97 mm, volume about 3 litres. |
| Cathode | Centre of the base plate, target 78 mm above the plate | Holds the target at high voltage. The target looks up. |
| Lid with the chip holder | Top port | The chip hangs with its face down, 60 mm above the target. The lid has no clamps. |
| Window, KF40 | Front port | The operator sees the plasma. |
| Pump line, KF40 | Rear port | Tee, valve and hose to the pump. A cross with small ports carries the gauge, the vacuum switch and the gas inlet. |

"ISO-K" and "KF" are standard types of vacuum flange. Two flanges press an O-ring on a metal centering ring between them. Clamps hold them together; no welding or thread sealant is necessary.

Why the target looks up: flakes of metal from the walls fall down, away from the chip. The high-voltage parts are at the bottom and never move. The operator touches only the lid.

## 2. The cathode

![Cathode, cut](img/cathode_cut.png)

Colours: red = high voltage, dark grey = earthed shield and cover, light grey = base plate, beige = insulator (PEEK, PTFE), blue = thermal pad, yellow = target.

| Part | Material | Function |
|---|---|---|
| Body | Aluminium 6061 | A stem of 40 mm with a collar. The target sits on its top end. The stem is the vacuum wall and the heat path. The magnets are in its bore, in air. |
| Clamp ring | Aluminium 6061 | Thread M36 × 1.5. It presses the edge of the target on the body. |
| Target | The metal to deposit | Standard disc: 1.00 inch × 0.125 inch. |
| Magnet carrier, yoke, magnets | Aluminium, steel, N42SH | One centre magnet (two discs of 3/8 × 1/8 inch) and six magnets of 1/4 × 1/4 inch around it, with opposite poles up. The steel yoke closes the field below. |
| Magnet rod | Aluminium 6061 | Holds the magnets against the end of the bore. Its foot (M33 × 1.5) screws into the body. A pin below the foot is the high-voltage contact. |
| Insulator | PEEK | A flange of 12 mm with a neck. It is between the body and the base plate. It has an O-ring groove on its top face. |
| Ground shield | Aluminium 6061 | An earthed tube around the stem and the clamp ring, with a gap of 1.5 mm. Its lip covers the clamp ring; only the target sees the plasma. |
| Thermal pad | Silicone, 2 mm | Between the body and the cover. Heat goes through it; current does not. |
| Cover | Aluminium 6061 | An earthed cup below the base plate. It closes the air side of the cathode. It carries the SHV jack and the spring contact. Three screws pull its rim on the base plate; this contact carries the heat and is an earth path. |
| Contact shroud | PTFE tube | Around the spring contact. A finger cannot touch the contact when the cover is off. |

Why these choices:

- **No water cooling.** The largest heat is 16 W. It goes down the stem (14 K), through the pad (1.4 K), through the cover (4 K) and into the base plate. The 2.9 kg of aluminium get 7.4 K warmer in a run of 20 minutes. The three cover screws pull the rim of the cover on the plate. The rim is the only stop, so this contact is always closed. Its thermal resistance is not known; the first run at full current measures the cover temperature ([02-safety.md](02-safety.md), section 8). A water circuit at high voltage is a hazard and a source of leaks; this design does not need it.
- **Magnets in air.** They do not gas out into the vacuum, they can be changed without a vent, and they stay at about 55 °C in continuous operation (calculated; the resistance of the contact between the cover and the plate is not in this number). The magnets are the SH grade, good to 150 °C [S-MAGNET].
- **Two O-rings only.** Both are flat face seals with standard sizes (AS568-131 and AS568-138) and groove sizes from the maker's handbook [S-ORING]. The atmosphere presses both seals together (162 N and 252 N).
- **One standard target size.** A disc of 1 inch × 1/8 inch is a stock size for all common metals.
- **The same cathode fits design B** and any other chamber with a flat plate of 13 mm: one hole of 48.4 mm, six M4 threads and three M3 threads.

### How a target is changed

The body, the target and the clamp ring have the same diameter (40 mm). They go out through the insulator, down. The shield in the chamber stays in its position. The CAD check moves the body 120 mm down in steps of 5 mm; nothing touches. 50 mm stay free above the bench.

1. Vent the chamber. Take the key out. Remove the SHV cable from the supply.
2. Remove the three cover screws (M4 × 35) and the cover. A 3 mm hex key has free access from below.
3. Remove the six collar screws (M4 × 10). Hold the body; with the rod, the magnets, the clamp ring and a copper target it weighs 0.43 kg ([numbers.md](numbers.md)).
4. Pull the body down and out.
5. On the bench: unscrew the clamp ring with a face pin spanner, change the target, tighten the clamp ring.
6. Examine the O-ring on the collar. Put the body back in the opposite sequence.

## 3. The lid and the chip holder

- The lid is an aluminium disc of 130 × 12 mm. It lies on the top O-ring. It has no clamps (see [02-safety.md](02-safety.md), rule 4). A knob in its centre lifts it. A flexible earth wire connects it to the base plate.
- Three M4 threaded rods hang from the lid. Nuts on the rods hold the chip holder, so the distance to the target is adjustable from 40 to 100 mm.
- The chip lies in the pocket of a thin frame, on a ledge of 1 mm. Nothing clamps it. The frame has a window of 30 × 30 mm for a chip of 32 mm. Other chip sizes need other frames.
- To load a chip: put the lid on the bench with the holder up, put the chip on the holder with its face up, put the frame on it, tighten the two screws, turn the lid over and put it on the chamber.

## 4. Vacuum and gas line

```mermaid
flowchart LR
    CYL["Argon cylinder<br/>with strap"] --> REG["Two-stage regulator<br/>0 to 1 bar, set to 0.3 bar"]
    REG --> ORI["Orifice 0.25 mm<br/>fixed flow limit"]
    ORI --> SHUT["Shut-off valve"]
    SHUT --> MET["Metering valve"]
    MET --> CH["Chamber"]
    CH --> G["Gauge with relay"]
    CH --> VS["Vacuum switch"]
    CH --> W["Window"]
    CH --> PV["Pump valve"]
    PV --> TRAP["Foreline trap"]
    TRAP --> PUMP["Oil rotary pump<br/>on the floor"]
    PUMP --> EXH["Mist filter or<br/>exhaust line"]
```

- **Pressure control.** The pump runs at full speed. The metering valve sets the argon flow, and the flow sets the pressure. With 2.3 L/s at the chamber, 10 mTorr needs 1.8 cm³/min of argon.
- **Flow limit.** The orifice cannot be adjusted. With 0.3 bar before it, it lets through about 1 litre per minute at most. With the pump on, the chamber then stays below 5 Torr. With the pump off, the chamber fills in about 4 minutes and the lid lifts.
- **Vent.** There is no air valve. The operator closes the pump valve and lets argon in until the lid is loose. Dry argon keeps water out of the chamber.
- **Gauge.** The gauge measures heat loss from a wire. Its display is correct for air only. For argon, a true pressure of 10 mTorr shows as 6.6 mTorr, and 760 Torr shows as 23.7 Torr [S-GAUGE]. A table next to the gauge gives the true values. A gauge that does not depend on the gas (a capacitance manometer) is the better instrument; it costs about three times as much.
- **Later: a turbo pump.** Clean aluminium needs a lower water pressure ([01-physics.md](01-physics.md), section 8). A turbo pump station of 60 to 80 L/s goes on the rear port with an ISO100 to ISO63 reducer. The service parts then move to the front port, and the window moves to a KF40 port of the reducing cross. This step is not designed in detail.

## 5. Sequence of one run

1. Load the chip. Put the lid on. Connect the earth wire of the lid.
2. Open the pump valve. Wait until the gauge shows less than 30 mTorr.
3. Flush: let argon in to 1 Torr, pump again. Do this three times.
4. Set the argon flow for 20 to 30 mTorr on the display.
5. Turn the key. Set the current limit to 10 mA. Switch the high voltage on and increase the voltage until the plasma starts.
6. Decrease the pressure and increase the current to the values of the recipe.
7. After the time of the recipe: high voltage off, key out.
8. Wait 5 minutes. Close the pump valve. Let argon in until the lid is loose. Close the argon.
9. Lift the lid and remove the chip.

## 6. Assembly sequence

Each step was examined in the CAD model for the path of the part and for tool access.

1. Legs on the base plate: four M8 screws from above.
2. Insulator on the base plate from below, with its O-ring in the groove on top: three M4 × 16 screws from below. The legs are 100 mm from the centre; the screws are 48 mm from the centre; a hex key has free access.
3. Ground shield on the base plate from above: three vented M3 × 10 screws. Do this before the cross is on the plate.
4. Body with target, clamp ring, magnets and rod from below: six M4 × 10 screws.
5. Pad and cover: three M4 × 35 screws from below. Tighten them in turns until the rim of the cover is on the base plate all around. There are no spacers: the rim is the only stop.
6. Centering ring and cross on the base plate. Four single claw clamps on M8 studs with nuts. A 13 mm open wrench turns the nuts from the side; the two clamps below the side ports have 58 mm between the plate and the tube of the side port.
7. Reducers, window, tee, valve, gauge, vacuum switch, gas line.
8. Earth wire from the base plate to the supply. Earth wire from the lid to the base plate.
9. Tests of [02-safety.md](02-safety.md), section 8.

## 7. Custom parts

The STEP files are in `step/`. `uv run python -m cad.build` makes them again.

| File | Part | Material | Size (mm) | Notes for the machine shop |
|---|---|---|---|---|
| `01_cathode_body` | Body | Aluminium 6061 | 74 × 108 | Thread M36 × 1.5 outside, M33 × 1.5 inside. O-ring groove and target seat: Ra 0.4 µm. |
| `02_clamp_ring` | Clamp ring | Aluminium 6061 | 40 × 10 | Thread M36 × 1.5. Make it with the body. |
| `03_magnet_rod` | Magnet rod | Aluminium 6061 | 33 × 91 | Thread M33 × 1.5 on the foot. |
| `04_magnet_carrier` | Magnet carrier | Aluminium 6061 | 27 × 6.3 | Seven holes for the magnets. |
| `05_magnet_yoke` | Yoke | Mild steel | 27 × 3 | Must be magnetic. Nickel plate or oil against rust. |
| `06_ground_shield` | Ground shield | Aluminium 6061 | 68 × 83 | Bore 43 mm, wall 1.5 mm. |
| `07_insulator` | Insulator | PEEK, natural | 108 × 23 | O-ring groove and both seal faces: Ra 0.4 µm. Six M4 threads. |
| `08_cathode_cover` | Cover | Aluminium 6061 | 114 × 28 | Thread for the SHV jack: see open items. |
| `09_contact_shroud` | Shroud | PTFE | 14 × 10.7 | A cut piece of tube. |
| `10_base_plate` | Base plate | Aluminium 6061 | 240 × 240 × 16 | Recess 102.3 × 3 mm and the seal face around it: Ra 0.4 µm, no scratches across the seal. Eight M8 threads on 145 mm. |
| `11_lid` | Lid | Aluminium 6061 | 130 × 12 | Seal face: Ra 0.4 µm. |
| `12_chip_holder` | Chip holder | Aluminium 6061 | 92 × 5 | |
| `13_mask_frame` | Mask frame | Aluminium 6061 | 64 × 2 | Pocket 32.4 × 32.4 × 0.6 mm. |
| `14_leg` | Leg, 4 pieces | Aluminium 6061 | 25 × 180 | M8 thread in each end (not in the model). |

Pictures of each part are in `docs/img/part_*.png`.

| | | |
|---|---|---|
| ![](img/part_01_cathode_body.png) | ![](img/part_02_clamp_ring.png) | ![](img/part_03_magnet_rod.png) |
| ![](img/part_04_magnet_carrier.png) | ![](img/part_05_magnet_yoke.png) | ![](img/part_06_ground_shield.png) |
| ![](img/part_07_insulator.png) | ![](img/part_08_cathode_cover.png) | ![](img/part_09_contact_shroud.png) |
| ![](img/part_10_base_plate.png) | ![](img/part_11_lid.png) | ![](img/part_12_chip_holder.png) |
| ![](img/part_13_mask_frame.png) | ![](img/part_14_leg.png) | |

Seal faces: the maker of the O-rings gives a finish of 16 microinch for vacuum, which is Ra 0.4 µm [S-ORING]. JLCCNC writes that its finish "can reach Ra 0.8" [S-JLC]. Thus the order must ask for Ra 0.4 µm on each seal face, with tool marks that follow the seal and do not cross it. If the shop cannot do this, the seal faces must be polished by hand after delivery.

Threads are not in the models. Each order needs a 2D drawing with the threads, the seal faces and the tolerances. These drawings are not made yet.
