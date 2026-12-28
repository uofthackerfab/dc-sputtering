# Numbers

This file is made by `uv run python -m calc.physics`. Do not edit it by hand.

[E] = estimate. The sources of the constants are in [sources.md](sources.md).

| Quantity | Value | Note |
|---|---|---|
| **Gas** |  |  |
| Mean free path of argon at 1 mTorr | 51.5 mm |  |
| Mean free path of argon at 5 mTorr | 10.3 mm |  |
| Mean free path of argon at 10 mTorr | 5.1 mm |  |
| Mean free path of argon at 50 mTorr | 1.0 mm |  |
| Mean free path of argon at 100 mTorr | 0.5 mm |  |
| Water molecules that hit a surface at 1e-6 Torr | 4.8e+14 per cm² per s | one layer of molecules is about 1e15 per cm² |
| Time for one layer at 1e-6 Torr, if each molecule sticks | 2.1 s |  |
| **Breakdown (Paschen's law, argon, flat electrodes, no magnets)** |  |  |
| Minimum breakdown voltage | 113 V at p·d = 0.64 Torr·cm | tables give 137 V at 0.9 Torr·cm; a measurement with aluminium gave about 250 V |
| Gap 1.5 mm at 10 mTorr | no breakdown | p·d = 0.0015 Torr·cm |
| Gap 1.5 mm at 30 mTorr | no breakdown | p·d = 0.0045 Torr·cm |
| Gap 1.5 mm at 100 mTorr | no breakdown | p·d = 0.015 Torr·cm |
| Gap 60 mm at 10 mTorr | no breakdown | p·d = 0.06 Torr·cm |
| Gap 60 mm at 100 mTorr | 114 V | p·d = 0.6 Torr·cm |
| Gap 60 mm at 1000 mTorr | 327 V | p·d = 6 Torr·cm |
| Gap 2 mm at 1 atm | 4139 V | p·d = 152 Torr·cm |
| Ion sheath at the target, 400 V, 30 mA on a 1 inch target | 1.1 mm | Child-Langmuir law |
| **Deposition rate: upper limit, no gas collisions** |  |  |
| Aluminium, 30 mA, 400 V, 60 mm | 12 nm/min at the centre | 77 % of that at the corner of a 32 mm chip |
| Copper, 30 mA, 400 V, 60 mm | 17 nm/min at the centre | 77 % of that at the corner of a 32 mm chip |
| Titanium, 30 mA, 400 V, 60 mm | 8 nm/min at the centre | 77 % of that at the corner of a 32 mm chip |
| Chromium, 30 mA, 400 V, 60 mm | 11 nm/min at the centre | 77 % of that at the corner of a 32 mm chip |
| Gold, 30 mA, 400 V, 60 mm | 24 nm/min at the centre | 77 % of that at the corner of a 32 mm chip |
| Aluminium, 20 mA, 400 V, 60 mm | 8 nm/min |  |
| Aluminium, 30 mA, 400 V, 40 mm | 27 nm/min | corner 59 % |
| Aluminium, 30 mA, 400 V, 80 mm | 7 nm/min | corner 86 % |
| Collisions on the way, 60 mm at 5 mTorr | 6 | the real rate is lower; measure it on the first runs |
| Time for 100 nm of aluminium at half of the upper limit | 17 min |  |
| **Electrical limits** |  |  |
| Limit of the minimal-risk class for DC above 100 V | 40 mA |  |
| Largest current of the chosen supply | 30 mA |  |
| Largest output capacitance for 0.25 J at 1000 V | 500 nF |  |
| Largest output capacitance for 0.25 J at 1250 V | 320 nF | the largest voltage of the supply counts |
| Largest output capacitance for 0.25 J at 2000 V | 125 nF | the largest voltage of the supply counts |
| Energy in 2.5 m of coaxial cable (100 pF/m) at 1000 V | 125 µJ |  |
| Largest discharge power at 400 V | 12 W |  |
| Largest discharge power at 600 V | 18 W |  |
| Current density on the erosion ring (about 1 cm²) | 30 mA/cm² | usual range: 4 to 60 mA/cm² |
| **Heat (16 W into the cathode: 600 V, 30 mA, 90 %)** |  |  |
| Temperature drop along the cathode stem (aluminium 6061, 97 mm) | 14 K |  |
| Temperature drop across the thermal pad (1.7 mm, 6.2 W/m·K) | 1.4 K |  |
| Temperature drop in the cover, floor and wall | 4 K | the resistance of the contact between the rim of the cover and the base plate is not in this number |
| Rise in a 20 minute run with no heat loss (2.9 kg of aluminium: cathode body, rod, cover, base plate) | 7.4 K | the cover screws pull the rim of the cover on the base plate |
| Rise in continuous operation, still air (0.135 m² of base plate, two faces, and cover, 8 W/m²·K) | 15 K |  |
| Magnets in continuous operation, room at 20 °C: sum of the four numbers | 55 °C | limit of the magnets: 150 °C [S-MAGNET] |
| **Heat in a fault: no contact between the rim of the cover and the base plate [E]** |  |  |
| Rise of the cathode alone in a 20 minute run (0.58 kg: body, rod, cover) | 37 K | the cover is then at about 57 °C, the magnets at about 71 °C. The test of the cover temperature compares with this number |
| Rise in continuous operation: the cover to the air (0.020 m²), and the insulator to the base plate | 71 K | the magnets are then at about 105 °C |
| **Forces from the atmosphere** |  |  |
| Force on the lid, seal 110 mm | 963 N | 98 kgf |
| Force on the KF40 viewport, 41 mm | 134 N | 14 kgf |
| Force on the insulator seal, 56 mm | 252 N | 26 kgf |
| Force on the cathode body seal, 45 mm | 162 N | 17 kgf |
| Pressure above the atmosphere that lifts the lid (0.59 kg with knob, rods, chip holder and frame; no clamps) | 0.61 kPa | the lid is the pressure relief; the knob is 0.10 kg [E] |
| Mass of the cathode body with rod, magnets, clamp ring and a copper target | 0.43 kg | this goes out through the floor at a target change of design A; magnets 7500 kg/m³ [E] |
| **Plates (aluminium 6061-T6, yield 276 MPa [S-AL])** |  |  |
| Lid, 12 mm, 9 mm at the recess, seal radius 55 mm: sag, stress | 12 µm, 5 MPa | safety factor 58 |
| Base plate of design A, 13 mm at the recess: sag, stress | 4 µm, 2 MPa | safety factor 122 |
| Base plate of design B, 16 mm, bell jar radius 130 mm: sag, stress | 69 µm, 8 MPa | safety factor 33 |
| **Pumping** |  |  |
| Edwards RV8, 10 m³/h: speed at the chamber through a KF25 hose, 1 m | 0.8 L/s | argon flow for 10 mTorr: 0.6 sccm |
| Edwards RV8, 10 m³/h: speed at the chamber through a KF40 hose, 0.5 m | 2.3 L/s | argon flow for 10 mTorr: 1.8 sccm |
| Edwards E2M28, 33 m³/h: speed at the chamber through a KF25 hose, 1 m | 1.0 L/s | argon flow for 10 mTorr: 0.8 sccm |
| Edwards E2M28, 33 m³/h: speed at the chamber through a KF40 hose, 0.5 m | 5.4 L/s | argon flow for 10 mTorr: 4.3 sccm |
| Time from 760 Torr to 0.1 Torr, 10 L, 2 L/s | 0.7 min |  |
| Gas from the walls after 1 h of pumping [E] | 2e-04 Torr·L/s | about 3000 cm² of steel and ten O-rings |
| Aluminium layers per second (0.25 nm each), half of the upper limit | 0.4 |  |
| Water pressure, roughing pump only, 2 L/s | 1e-04 Torr | 48.3 water layers hit the film per second |
| Water pressure, turbo pump, 50 L/s | 4e-06 Torr | 1.9 water layers hit the film per second |
| **Argon in the room** |  |  |
| Oxygen after a full release of 2.3 m³ of argon in a closed 30 m³ room | 19.4 % | 19.5 % is the usual lower limit |
| Oxygen after a full release of 2.3 m³ of argon in a closed 60 m³ room | 20.1 % | 19.5 % is the usual lower limit |
| Oxygen after a full release of 8.5 m³ of argon in a closed 30 m³ room | 16.3 % | 19.5 % is the usual lower limit |
