# Numbers of design C

This file is made by `uv run python -m calc.design_c`. Do not edit it by hand.

[E] = estimate. The dimensions come from `cad/params.py`. The sources are in [sources.md](sources.md).

| Quantity | Value | Note |
|---|---|---|
| **Size and mass** |  |  |
| Body, aluminium | 11.1 kg | 220 mm diameter × 220 mm, bore 150 mm |
| Lid alone | 1.17 kg |  |
| Lid with knob, rods, chip holder and frame | 1.39 kg | the knob is 0.10 kg [E]; design A: 0.59 kg |
| Volume of the chamber, parts inside not subtracted | 3.7 L | design A: about 3 L |
| Time from 760 Torr to 0.1 Torr, chamber and 1 L of pump line, 2.3 L/s | 0.3 min |  |
| **Forces from the atmosphere** |  |  |
| Force on the lid (seal 193.6 mm) | 2983 N | 304 kgf |
| Pressure above the atmosphere that lifts the lid (no clamps) | 0.46 kPa | the lid is the pressure relief; design A: 0.61 kPa |
| Force on the window glass (view 88 mm) | 616 N | 63 kgf |
| Force on the window glass to the outside, at the pressure that lifts the lid | 2.8 N | the glass pane weighs about 1.8 N |
| Stress in the window glass, 9.5 mm thick, supported at a radius of 44 mm | 2.6 MPa | tempered glass has 69 MPa or more of compression in its surface [S-TEMPER]: factor 26 |
| Stress in the window glass, 9.5 mm thick, supported at a radius of 50 mm | 3.4 MPa | tempered glass has 69 MPa or more of compression in its surface [S-TEMPER]: factor 20 |
| **Plates and wall (aluminium 6061-T6, yield 276 MPa [S-AL])** |  |  |
| Lid, 10 mm, seal radius 97 mm: sag, stress | 86 µm, 12 MPa | safety factor 23 |
| Floor, 13 mm, radius 75 mm: sag, stress | 14 µm, 4 MPa | safety factor 66 |
| Thinnest wall: 8 mm behind the window pocket, on the centre line | 1.1 MPa | safety factor 263; the wall is 35 mm at all other places |
| **Chimney: straight-line paths from the target (no gas collisions)** |  |  |
| Lowest chimney that puts all of the glass disc in shadow | 21.5 mm above the target | exact, from the ray between the far edge of the target and the top of the disc; opening 32 mm; glass disc 78.9 mm from the axis, 88 mm wide |
| Chimney in the model | 24 mm above the target | 2.5 mm more than the lowest |
| Part of the target that the glass disc sees, with the chimney | 0 % | the exact test gives the same result for the rim of the disc and for a grid of points on it |
| Part of the target that the glass disc sees, with the lip only | up to 64 % | 55 % of the disc area sees the target |
| Part of the target that the chip sees, at 40 mm | centre 100 %, corner 81 % | with the lip only (design A): centre 100 %, corner 88 % |
| Part of the target that the chip sees, at 60 mm | centre 100 %, corner 91 % | with the lip only (design A): centre 100 %, corner 91 % |
| Part of the target that the chip sees, at 100 mm | centre 100 %, corner 93 % | with the lip only (design A): centre 100 %, corner 93 % |
| Sputtered atoms, shield with the lip only: on the lip, out | 31 %, 69 % | design A |
| Sputtered atoms, cap with chimney: on the lip, on the chimney, out | 31 %, 40 %, 29 % | the cap takes the metal that would go on the walls |
| Copper: sputtered in one run of 20 min at 30 mA | 4.0 mm³ | film on the chip centre: 349 nm (upper limit) |
| Copper: mean film on the inside of the chimney, each run | 0.9 µm | 58 runs for 50 µm |
| Aluminium: sputtered in one run of 20 min at 30 mA | 2.8 mm³ | film on the chip centre: 241 nm (upper limit) |
| Aluminium: mean film on the inside of the chimney, each run | 0.6 µm | 83 runs for 50 µm |
| **Metal on the glass disc of the window (copper, one run of 20 min at 30 mA) [E]** |  |  |
| Straight paths, shield with the lip only: largest film on the disc | 36 nm | 10 % of the film on the chip centre; the disc is dark after some runs |
| Straight paths, cap with chimney | 0 nm | no point of the disc sees the target |
| Mean free path at 10 mTorr; distance from the target to the centre of the disc | 5 mm; 84 mm | an atom has many collisions on this distance, so some metal goes around the chimney |
| Upper limit with collisions: the metal that leaves the chimney, spread evenly on the 0.09 m² of surface above the target | 13 nm | the disc is at the side and partly below the chimney top, so the real film is thinner; a test must measure it |
| **Gas flow: does the position of the gas inlet matter?** |  |  |
| Gas speed through the chamber at 10 mTorr, 2.3 L/s | 13 cm/s |  |
| Diffusion of water vapour in argon at 10 mTorr [E] | 10072 cm²/s | one third of mean free path × molecule speed |
| Flow ÷ diffusion over the chamber height (Péclet number) | 0.03 | far below 1: diffusion mixes the gas; one port for pump and gas is sufficient |
| **Later: a turbo pump on the KF40 port [E]** |  |  |
| Flow that the port lets through, argon, molecular flow (hole 41 mm × 26.5 mm) | 88 L/s | area × molecule speed ÷ 4, with the usual correction for a short tube |
| Speed at the chamber with a turbo pump of 66 L/s for argon [S-TURBO] on this port | 38 L/s | design A with its ISO100 port: 50 L/s in the estimate of numbers.md |
| **Heat (16 W into the cathode: 600 V, 30 mA, 90 %)** |  |  |
| Temperature drop along the cathode stem (aluminium 6061, 97 mm) | 14 K |  |
| Temperature drop across the thermal pad (1.7 mm, 6.2 W/m·K) | 1.4 K |  |
| Temperature drop in the cover, floor and wall | 4 K | the resistance of the contact between the rim of the cover and the floor of the body is not in this number |
| Rise in a 20 minute run with no heat loss (11.7 kg of aluminium: cathode body, rod, cover, body) | 1.8 K | the cover screws pull the rim of the cover on the floor of the body |
| Rise in continuous operation, still air (0.152 m² of body wall, 8 W/m²·K) | 13 K |  |
| Magnets in continuous operation, room at 20 °C: sum of the four numbers | 53 °C | limit of the magnets: 150 °C [S-MAGNET] |
| **Heat in a fault: no contact between the rim of the cover and the floor of the body [E]** |  |  |
| Rise of the cathode alone in a 20 minute run (0.58 kg: body, rod, cover) | 37 K | the cover is then at about 57 °C, the magnets at about 71 °C. The test of the cover temperature compares with this number |
| Rise in continuous operation: the cover to the air (0.020 m²), and the insulator to the floor of the body | 70 K | the magnets are then at about 104 °C |
| **Stability on the bench [E: masses of the bought parts]** |  |  |
| Mass on the bench, pump line parts included | 18 kg |  |
| Centre of mass, to the rear of the axis | 24 mm | the base ring carries to 100 mm |
| Force down on the end of the pump valve that tips the tool | 59 N |  |
