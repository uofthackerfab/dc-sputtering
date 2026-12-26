# Parts list

All vendors in this list sell to Canada. Prices are from the vendor pages on 2026-12-25, without tax, duty and shipping. "CAN$" and "Can $" are Canadian dollars as the page shows them. "US$" is United States dollars. "[E]" is an estimate: no page was read for this price. Stock numbers change; check them again before an order.

No order is placed yet. Read [06-open-items.md](06-open-items.md) first: some dimensions must be measured on the bought parts before the custom parts are ordered.

## 1. Vendors

| Vendor | Place | What | Notes |
|---|---|---|---|
| Kurt J. Lesker (KJL) | Office at 553 Basaltic Road, Concord, Ontario | Vacuum parts, gauges, targets | Prices in Canadian dollars. The stock on the page is the United States stock |
| Ideal Vacuum (IV) | Albuquerque, United States; Canadian web store | Vacuum parts | Prices in Canadian dollars, stock shown for each part |
| JLCCNC | China | Custom parts in aluminium and steel | 3 to 11 days to make; UPS or DHL to Canada in 2 to 5 business days. No PEEK and no PTFE |
| ProtoShop | Toronto | Custom parts: metals and engineering plastics | Quote by e-mail. The page gives no prices, times or tolerances |
| PCBWay | China | Custom parts, PEEK and PTFE included | Alternative for the insulator |
| McMaster-Carr (McM) | United States | Gas line parts, screws | Delivery to Canada includes customs clearance. Its terms ask for professional or commercial use: order through the university |
| DigiKey Canada | — | Connectors, switches, thermal pad | |
| K&J Magnetics | United States | Magnets | Ships to Canada by DHL Express |
| The O-Ring Store | United States | O-rings | US$10 minimum, shipping from US$14.95 |
| Linde, Messer, Airgas | Toronto, Concord, Vaughan | Argon | Prices need an account. A university usually has a contract with one of them |
| Plastic World | 111 Millwick Drive, Toronto | Polycarbonate sheet | Pickup or delivery |

Amazon.ca could not be read by any tool during this work, so no part in this list is from Amazon.

## 2. Chamber of design A

| # | Part | Quantity | Vendor, part number | Price each | Stock |
|---|---|---|---|---|---|
| 1 | ISO-K DN100 four-way cross, stainless steel 304 | 1 | IV P104016 | CAN$1,418.00 | 10 |
| | alternative | | KJL QF100-XK | Can $1,687.60 | in stock |
| 2 | ISO100 centering ring, aluminium, with FKM O-ring | 4 | KJL QF100-AAVR | Can $62.24 | in stock |
| 3 | Single claw clamp, ISO63 to 100, M8 | 4 | KJL QF-SSC-ALM | Can $8.40 | in stock |
| 4 | Double claw clamp, ISO63 to 100 | 8 | KJL QF-SDC-AL1 | Can $11.68 | in stock |
| 5 | Reducer ISO100 to KF40 | 2 | IV P101365 | CAN$483.81 | 39 |
| 6 | KF40 window, borosilicate glass | 1 | IV P108417 | CAN$322.08 | 4 |
| 7 | Polycarbonate sheet, 5.6 mm, 12 × 12 inch, for the window disc | 1 | Plastic World LEX.220"-12x12 | CAD $12.00 | in stock |
| 8 | KF40 tee | 1 | KJL or IV | CAN$150 [E] | |
| 9 | KF40 manual valve | 1 | KJL or IV | CAN$650 [E] | |
| 10 | KF40 to KF16 reducer | 1 | KJL or IV | CAN$60 [E] | |
| 11 | KF16 four-way cross | 1 | KJL or IV | CAN$150 [E] | |
| 12 | KF40 to KF25 reducer, at the pump | 1 | KJL or IV | CAN$60 [E] | |
| 13 | KF40 flexible metal hose, 0.5 m | 1 | KJL or IV | CAN$200 [E] | |
| 14 | KF40 clamps and centering rings | 6 sets | KJL or IV | CAN$30 [E] | |
| 15 | KF16 clamps and centering rings | 4 sets | KJL or IV | CAN$20 [E] | |
| 16 | KF25 foreline trap | 1 | KJL or IV | CAN$400 [E] | |
| | Sum, lines 1 to 7 | | | about CAN$3,100 | |
| | Sum, lines 8 to 16 | | | about CAN$2,000 [E] | |

A lower-cost variant: an ISO100 tee (IV P101688, CAN$610.25, 41 in stock) in place of the cross. Then there is no free port for a turbo pump.

## 3. Pump

The pumps in the photographs are sufficient for the first version:

| Pump | Speed at 60 Hz | Lowest pressure | Inlet | Notes |
|---|---|---|---|---|
| Edwards RV8, code A654-01-903 | 10 m³/h | 2 × 10⁻³ mbar | NW25 | The code -903 is in the maker's table as 220-240 V. Table 9 of the manual shows that the motor can be set to a second voltage. **Read the voltage indicator on the motor before the pump is connected to 120 V** [S-RV8] |
| Large Edwards pump with a 1.5 hp motor | 33 m³/h, if it is an E2M28 | 1 × 10⁻³ mbar | NW25 | The type is not confirmed. Read its label [S-E2M28] |
| Vacuum Research 200-CE-115 | not found | not found | KF | No data sheet was found |

Add for each pump: a mist filter or a hose on the exhaust, the correct oil, and a foreline trap.

A diaphragm pump such as the Gast DOA-V722-AA (25.5 inches of mercury, about 112 Torr) cannot do this work.

Later, for clean aluminium: a turbo pump station of 60 to 80 L/s. Examples: Pfeiffer HiCube 80 Eco, $12,200 at A&J Vacuum (currency not named); Leybold TURBOLAB 90i, CAN$18,072.95 at IV. For argon, the pump makers give special limits and settings [S-TURBO].

## 4. Gauge and vacuum switch

| # | Part | Quantity | Vendor, part number | Price | Notes |
|---|---|---|---|---|---|
| 1 | Convection gauge with display and one relay, KF16 | 1 | KJL KJL275806 (KJLC 275i) | Can $892.80, in stock | 12 to 28 V DC, 2 W. The relay is the fourth contact of the enable circuit. The display is correct for air only [S-GAUGE] |
| 2 | 24 V DC adapter with a Canadian certification mark, Class 2 | 1 | DigiKey | CAN$30 [E] | For the gauge |
| 3 | Vacuum switch, mechanical | 1 | McM 4779K11 | $244.00 | 1/4 NPT, adjustable 0 to 30 inches of mercury below the atmosphere, 1 A at 30 V DC. Set it to 25 inches |
| | alternative, made for interlocks | | IV P107161 (Edwards IS16K) | CAN$2,264.26, 1 in stock | Fixed set point that cannot be changed. Its set point and contact rating were not read |
| 4 | KF16 to 1/4 NPT adapter, for the switch | 1 | KJL or IV | CAN$60 [E] | |

The Edwards VS16K switch is **not** in this list. Its manual says: "This switch should not be used for safety critical applications" [S-VS16K].

Better gauge, optional: a capacitance manometer of 1 Torr with a display (KJL ACG-KT-1-1, Can $2,919.12, and KJL-SPARC-3.0, Can $1,748.80). It shows the true pressure of any gas.

## 5. Argon line

| # | Part | Quantity | Vendor, part number | Price | Notes |
|---|---|---|---|---|---|
| 1 | Argon 5.0 (99.999 %), small cylinder | 1 | Linde, Messer or Airgas | account | Cylinder outlet CGA 580 |
| 2 | Two-stage regulator, CGA 580, outlet 0 to 15 psi | 1 | McM 7951A25 | $844.93 | Set to 4 psi (0.3 bar) |
| 3 | Orifice, 0.010 inch, compression fittings | 1 | McM 2275N31 | $100.60 | The fixed flow limit: "0.1 scfm @ 40 psi" |
| 4 | Shut-off valve, 1/4 inch tube fittings | 1 | Swagelok or McM | CAN$150 [E] | The metering valve is not a shut-off valve |
| 5 | Metering valve, Swagelok SS-SS4 | 1 | KJL | Can $487.18 | Cv 0.004 |
| 6 | Stainless tube, 1/4 inch, 6 ft | 1 | McM 89785K824 | $27.60 | |
| 7 | KF16 to 1/4 inch tube adapter | 1 | KJL QF16X4SWG | Can $121.44, in stock | |
| 8 | Cylinder strap or stand | 1 | McM or the gas vendor | CAN$60 [E] | |

Option in place of lines 4 and 5: a mass flow controller of 20 cm³/min with a display (Omega FMA5504A, C$1,957.71, 11 in stock; calibrated for nitrogen).

## 6. High-voltage supply and cable

The supply must meet the seven requirements of [02-safety.md](02-safety.md), section 3.2. No supply is chosen yet, because the two best candidates have no public price.

| Candidate | Output | Interlock input | Certification | Price | Result |
|---|---|---|---|---|---|
| Matsusada EQ-1N30 | 0 to −1 kV, 30 mA | "EXTERNAL OUTPUT ON/OFF", open = off | not read | quote | **First choice, if the quote confirms the certification mark and the output capacitance** |
| XP Power (Glassman) MK2N37.5L | 0 to 2 kV, 37.5 mA | "External interlock: Open = OFF, closed = ON" | EN/IEC 61010 | quote | Second choice. Its largest voltage is 2 kV, which is above the limit of 1.25 kV in [02-safety.md](02-safety.md). It is possible only if the maker can lock the voltage limit at 1 kV, and if its output capacitance is below 0.125 µF |
| Stanford Research PS310 | ±1.25 kV, 20 mA, limit 21 mA | none found | not read | US$2,650; sells direct to all countries | Good protection against arcs; the price is public. But it has no interlock input, so the enable circuit cannot stop it without custom mains wiring |
| Keithley 2410 | ±1100 V, 21 mA | output enable input | not read | not read | Possible; also common on the used market |
| Spellman UM1N30, XP HRL30, Advanced Energy 1AA24-N30 | 1 kV, 30 mA | — | component marks only | CA$1,155 to 1,690 | **Not for this machine.** These are modules that need a custom box and custom wiring |

| # | Part | Quantity | Vendor, part number | Price | Notes |
|---|---|---|---|---|---|
| 1 | SHV cable, plug to plug | 1 | The maker of the supply | — | Preferred. An alternative is Pasternack PE3895-48 (DigiKey, CA$309.66), but its drawing gives no voltage rating |
| 2 | SHV panel jack, 5 kV | 1 | DigiKey, TE 5051494-1 | CA$80.99, 295 in stock | In the cathode cover |
| 3 | Spring contact pin, 2 A | 2 | DigiKey, Mill-Max 0906-0-15-20-76-14-11-0 | $1.25 | On the centre pin of the jack |
| 4 | Emergency stop, opens when pushed | 1 | DigiKey, Omron A22NE-M-P202-N-B | CA$243.72 | |
| 5 | Key switch, 2 positions | 1 | DigiKey, Schneider XB4BG21 | CA$136.09 | Check: the key must come out in the OFF position only |
| 6 | Plastic box for the two switches, terminal block, cable | 1 set | DigiKey | CAN$60 [E] | |
| 7 | Earth wire 2.5 mm², green-yellow, with M6 ring terminals | 3 m | any | CAN$15 [E] | |

## 7. Cathode and small parts

| # | Part | Quantity | Vendor, part number | Price | Notes |
|---|---|---|---|---|---|
| 1 | Custom parts in aluminium and steel (files 01 to 06, 08, 10 to 14) | 1 set | JLCCNC | quote | Upload the STEP files and the 2D drawings |
| 2 | Insulator in PEEK (file 07) and shroud in PTFE (file 09) | 1 each | ProtoShop or PCBWay | quote | |
| 3 | Magnet, N42SH, 3/8 × 1/8 inch | 2 (buy 4) | K&J D62SH | not read | Listed as a high-temperature part; price and stock not read |
| 4 | Magnet, N42SH, 1/4 × 1/4 inch | 6 (buy 10) | K&J D44SH | not read | Same |
| 5 | O-ring AS568-131, FKM 75 | 1 (buy 10) | The O-Ring Store | about US$1 | 42.52 × 2.62 mm |
| 6 | O-ring AS568-138, FKM 75 | 1 (buy 10) | The O-Ring Store | about US$1 | 53.64 × 2.62 mm |
| 7 | Thermal pad, silicone, 150 × 150 × 2.0 mm, 6.2 W/m·K | 1 | DigiKey, t-Global TG-A6200-150-150-2.0 | US$42.86, 544 in stock | Breakdown 10 kV/mm or more [S-PAD] |
| 8 | Vented screw M3 × 10, stainless, pack of 5 | 1 | McM 93235A313 | $12.18 | For the ground shield. A vented screw lets the air out of its blind hole |
| 9 | Screws M4 × 10 (6), M4 × 16 (3), M4 × 35 (3), M8 studs and nuts (4), threaded rod M4 (3 × 100 mm) with nuts, stainless | 1 set | McM or any | CAN$40 [E] | |
| 10 | Target, aluminium 99.99 %, 1.00 × 0.125 inch | 1 | KJL EJTALXX401A2 | Can $136.00 | |
| 11 | Target, copper 99.99 %, 1.00 × 0.125 inch | 1 | KJL EJTCUXX401A2 | Can $113.60 | The first runs use copper |
| 12 | Face pin spanner, adjustable | 1 | any | CAN$30 [E] | For the clamp ring and the magnet rod |

## 8. Cost summary

| Group | About |
|---|---|
| Chamber and vacuum parts | CAN$5,100 |
| Gauge and vacuum switch | CAN$1,300 |
| Argon line, without the gas | CAN$2,300 |
| Switches, connectors, small parts, targets | CAN$1,000 |
| Custom parts | not quoted; estimate CAN$800 to 1,500 |
| High-voltage supply and cable | not quoted; the public price of a comparable instrument is US$2,650 |
| Pump | on hand |
| **Sum without the supply and the pump** | **about CAN$11,000** |

The sum contains estimates for about CAN$3,500 of parts. It is a guide only.

## 9. Design B, parts that are different

| Part | Vendor, part number | Price |
|---|---|---|
| Pyrex bell jar 10.25 × 12 inch with guard and L-gasket | KJL BJS10X12 | Can $2,936.00, contact for availability |
| KF40 bulkhead clamp, 2 pieces | KJL QF40-150-BC | Can $62.16 |
| Base plate (file b1) | JLCCNC: the plate is larger than its turning limit of 230 mm, so it is a milled part | quote |

## 10. Design C, parts that are different

Design C does not need lines 1, 4, 5 and 6 of section 2 (cross, double claw clamps, reducers, KF40 window), and it needs one centering ring in place of four. Lines 8 to 16 of section 2 and all of sections 3 to 7 stay, except the custom parts 06, 10, 11 and 14.

The window price is from the maker page on 2026-12-26.

| # | Part | Quantity | Vendor, part number | Price each | Notes |
|---|---|---|---|---|---|
| 1 | Window HALO ISO-100, tempered glass, view 88 mm | 1 | IV P1011601 | US$447.54, 23 in stock | Rated for vacuum only [S-HALO]. Do not order before the maker answers the question in [08-requests.md](08-requests.md) |
| 2 | Spare glass for the window | 0 | IV P1011885 | US$52.08 (not checked) | Only if the window gets a scratch |
| 3 | ISO100 centering ring, aluminium, with FKM O-ring | 1 | KJL QF100-AAVR | Can $62.24 | Line 2 of section 2 |
| 4 | Single claw clamp, M8 | 4 | KJL QF-SSC-ALM | Can $8.40 | Line 3 of section 2. The window maker sells IV P108058 (US$14.09) |
| 5 | KF40 bulkhead clamp | 1 | KJL QF40-150-BC | Can $62.16 | Six M5 screws on a 62 mm circle [S-BULKHEAD] |
| 6 | O-ring AS568-264, FKM 75 | 1 (buy 5) | The O-Ring Store | about US$5 [E] | 190.09 × 3.53 mm [S-AS568]. Lid seal |
| 7 | Glass disc, 100 × 2 mm, borosilicate | 1 (buy 10) | not found yet | CAN$10 [E] | Wear part. No vendor page was read |
| 8 | Polycarbonate sheet, 5.6 mm, 12 × 12 inch | 1 | Plastic World LEX.220"-12x12 | CAD $12.00 | Line 7 of section 2. For the guard |
| 9 | Standoff M4, 35 mm, stainless, with M4 × 12 screws | 4 | McM or any | CAN$20 [E] | For the guard |
| 10 | Earth braid, 300 mm, with ring terminals M5 and M6 | 1 | DigiKey or any | CAN$15 [E] | Lid to body |
| 11 | Screws: M3 × 8 (3), M5 × 16 (6), M6 × 20 with washers (4), M6 studs and nuts (2), stainless | 1 set | McM or any | CAN$20 [E] | |
| 12 | Body, lid, shield tube, shield caps (files c1 to c4) | 1 set | JLCCNC or ProtoShop | quote | The body is 220 mm; the turning limit of JLCCNC is 230 mm [S-JLC] |
| 13 | Base ring and target key (files c5, c7) | 1 each | printed | about 1.1 kg of PETG | Two steel pins of 2 × 10 mm for the key |

| Group | Design A | Design C |
|---|---|---|
| Chamber parts from vendors (design A: section 2, lines 1 to 7. Design C: this section, lines 1 and 3 to 8, with the quantities to buy) | about CAN$3,100 | about CAN$930 (prices in US$ converted at 1.4 [E]) |
| Other vacuum parts (section 2, lines 8 to 16) | about CAN$2,000 [E] | the same |
| Custom parts | not quoted; estimate CAN$800 to 1,500 | not quoted. The body is one part of 11 kg from a bar of about 25 kg; no estimate is given |
