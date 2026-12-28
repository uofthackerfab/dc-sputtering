# Safety concept

Safety has the highest priority in this design. This page gives each hazard, the measure against it, and the evidence. A tag such as [S-DOE] points to a quote in [sources.md](sources.md).

**This page is a design document. It is not an approval.** Before the first operation, the persons in section 7 must examine the machine.

## 1. The concept in six rules

The measures have this order: first remove the hazard by design, then add a guard, then add a rule for the operator.

1. **The high-voltage supply cannot give a dangerous current.** Its largest current is 30 mA or less, and its stored energy is less than 0.25 J. This is true if all other measures fail.
2. **No high-voltage part can be touched.** The high voltage is only in the supply, in a coaxial cable with an earthed screen, in an earthed metal cover and in the earthed metal chamber.
3. **The high voltage is possible only in a vacuum.** A vacuum switch opens the enable circuit of the supply when the chamber contains air. The atmosphere holds the lid with 960 N (design A) or 2,980 N (design C) during a run, so no person can open the chamber while the high voltage is on.
4. **The chamber cannot have a pressure above the atmosphere.** The lid has no clamps. It lifts at 0.61 kPa (design A) or 0.46 kPa (design C) above the atmosphere.
5. **There is no large glass part.** The chamber is metal. The only glass that holds the vacuum is one rated window behind a polycarbonate guard: 41 mm in design A, 88 mm in design C (section 10).
6. **All mains-voltage equipment is bought and certified.** The custom parts have no mains wiring.

## 2. Hazards and measures

| # | Hazard | What can happen | Measure in the design | Guard or interlock | Rule for the operator |
|---|---|---|---|---|---|
| 1 | High voltage, up to 1 kV DC | Electric shock | Supply limit 30 mA, energy below 0.25 J (section 3) | Earthed chamber, cover and cable screen; vacuum switch; key switch; emergency stop | No work on the cathode before the SHV cable is removed from the supply |
| 2 | Mains voltage | Electric shock, fire | Only certified equipment with its own cord; no custom mains wiring | Earthed socket with a ground-fault breaker | Examine the cords before each session |
| 3 | Vacuum | A glass part breaks and its pieces fly | Metal chamber; one rated window only: 41 mm (design A) or 88 mm (design C, section 10) | Polycarbonate guard in front of the window | Do not use a window with a scratch |
| 4 | Gas pressure | A window or a lid flies off | Lid without clamps lifts at 0.61 kPa (design A) or 0.46 kPa (design C); regulator set to 0.3 bar; fixed orifice | — | Close the cylinder valve after each session |
| 5 | Argon in the room | Not enough oxygen | Small cylinder; fixed orifice in the gas line | — | Room with ventilation; pump exhaust to the outside or to a fume hood |
| 6 | Gas cylinder at high pressure | The cylinder falls, its valve breaks | — | Cylinder strap or stand [S-ARGON] | Cap on the valve during transport |
| 7 | Pump | Oil mist in the air; hot surface; the pump starts again by itself; mass of 27 to 44 kg | Pump on the floor, not on the bench | Mist filter or hose on the exhaust | Do not touch the pump body; disconnect the mains plug before work on the pump; two persons lift the pump |
| 8 | Magnets | Fingers between two magnets; effect on a heart implant | Small magnets (6 to 10 mm) in a closed carrier | — | A person with a heart implant must ask a doctor before work near the open cathode |
| 9 | Heat | Burn on the cathode cover | 16 W into the metal behind the cathode: 7.4 K rise in a 20 minute run (design A), 1.8 K (design C). Three screws pull the rim of the cover on the plate (design A) or on the floor of the body (design C), and this contact carries the heat. With a bad contact, the cover gets to about 57 °C in one run (section 9) | — | Measure the temperature of the cover in the first runs (section 8). Do not touch the cover before that |
| 10 | Light from the plasma | Eye strain; ultraviolet light | Design A: small window. Design C: window of 88 mm; the light goes through the glass disc, the window glass and the polycarbonate plate. No source was read for the ultraviolet light that these let through (section 9) | Window glass and polycarbonate guard | Do not remove the guard |
| 11 | X-rays | — | Not applicable below 5 kV (section 6) | — | Do not connect a supply that can give more than 1.25 kV |
| 12 | Metal film and flakes | Dust in the lungs or eyes | Shields that come out for cleaning | — | Gloves, safety glasses and a dust mask for cleaning; wet wipe, no compressed air |
| 13 | Target material | Poison | — | — | Aluminium, copper, titanium, chromium, gold and silver only. No lead, cadmium, beryllium, arsenic or nickel without a new risk assessment |
| 14 | Arc in the chamber | Damage to the target and the chip | Current limit of the supply; no added capacitor on the output | — | Stop if the arcs do not go away after some minutes |

## 3. High voltage in detail

### 3.1 The limit values and their evidence

| Value | Limit used | Evidence |
|---|---|---|
| Direct current | 40 mA; the design uses 30 mA or less | The United States Department of Energy puts DC equipment above 100 V in the lowest class when it cannot give more than 40 mA. That class needs no work control and no protective equipment [S-DOE]. SLAC uses the same threshold: "DC: >= 100 volts and >= 40 milliamperes" [S-SLAC]. |
| Stored energy above 400 V | 0.25 J | Same handbook: capacitors above 400 V are a hazard above 0.25 J [S-DOE]. "Exposure to current pulses as small as 0.25 joule may result in a hazardous startle reaction" [S-SLAC]. |
| Voltage | 1.25 kV | Below the level where X-rays start to matter (section 6). |

How far is 30 mA from a dangerous value? A medical review gives 150 mA as the threshold for heart fibrillation with direct current for more than 2 seconds, and says that below 300 mA a hand does not clamp on a DC conductor [S-FISH]. So the margin is a factor of 5. A shock of 30 mA is still painful and can cause a fall or a sudden movement. Thus the design does not rely on the limit alone: rule 2 and rule 3 stay necessary.

A commercial desktop coater uses the same principle: "5 - 45 mA, constant current control, safety interlocked", and its supply "cannot be energized until the vacuum is better than 0.4mb" [S-COATER].

### 3.2 Requirements for the supply

The supply is a bought, certified instrument. It must have:

1. Negative output, 0 to 1 kV. The largest voltage that the supply can give must be 1.25 kV or less. A supply with a larger range is acceptable only if its maker locks the voltage limit at 1.25 kV or less, in a way that the user cannot change.
2. A current limit of 30 mA or less that the user cannot increase above 40 mA. The limit must hold in a short circuit and in an arc.
3. Stored energy below 0.25 J at the largest voltage that the supply can give, with the cable included. The largest voltage counts, not the voltage that the operator sets. The output capacitance must thus be below 0.5 µF for a 1 kV supply and below 0.32 µF for a 1.25 kV supply. For a supply with a larger range and a locked limit (requirement 1), the full range counts, because a lock can fail: below 0.125 µF for a range of 2 kV. The maker must give this number.
4. An output connector with a screen: SHV. "SHV" means safe high voltage: the centre contact is deep in the connector.
5. An interlock input that switches the output off when its two pins are **open**. A broken wire then gives a safe state.
6. A certification mark that Ontario accepts (section 7).
7. An output that has its negative pole on the centre contact and its return on earth.

The candidates are in [05-parts.md](05-parts.md).

### 3.3 The path of the high voltage

```mermaid
flowchart LR
    S["HV supply<br/>0 to -1 kV, 30 mA max<br/>certified, earthed case"] -- "SHV coaxial cable<br/>screen = earth" --> J["SHV jack in the<br/>earthed cover"]
    J -- "spring contact in a<br/>PTFE shroud" --> B["Cathode body<br/>and target"]
    B -- "plasma" --> C["Chamber, shield,<br/>chip holder = earth"]
    C -- "earth wire, 2.5 mm²" --> S
```

- The cathode body is the only custom part at high voltage. A PEEK insulator of 12 mm and a silicone pad of 2 mm are between it and the earthed parts. Both have a breakdown voltage above 10 kV at this thickness [S-PEEK] [S-PAD].
- The smallest distance along a surface in air between a high-voltage part and an earthed part is 7 mm. A printed-circuit standard asks for 5 mm at 1000 V [S-IPC]. This comparison is weak: the certifier must check the distances against the standard that applies.
- The earthed cover closes the air side fully. It has no openings.
- The spring contact that feeds the cathode is in the cover. When the cover comes off, the cathode has no connection. The contact itself is 3 mm inside a PTFE tube with a bore of 8.5 mm, so a finger cannot touch it.
- The cover needs a tool to remove.

### 3.4 Earth

- One M6 earth stud on the base plate. A green-yellow wire of 2.5 mm² goes from the stud to the earth terminal of the supply.
- The cross and the shield touch the base plate through metal joints. The centering rings are metal, and the clamps are metal.
- The cathode cover is earthed through its three screws and through its rim, which the screws pull on the base plate.
- The lid lies loose on its seal. Thus it has its own flexible earth wire to the base plate. The chip holder hangs on the lid by metal rods.
- The cable screen gives a second earth path.
- Test before the first use and after each change: less than 0.1 Ω from each touchable metal part to the earth pin of the mains plug of the supply.

### 3.5 The enable circuit

The interlock input of the supply is one loop. Four contacts are in series in this loop. All four must be closed for the output to switch on.

```mermaid
flowchart LR
    A["Supply interlock pin 1"] --> E["Emergency stop<br/>opens when pushed"]
    E --> K["Key switch<br/>key comes out only in OFF"]
    K --> V["Vacuum switch<br/>closed only below its set point"]
    V --> G["Gauge relay<br/>closed only below 0.3 Torr"]
    G --> Z["Supply interlock pin 2"]
```

- The loop has no power source of its own and no electronics. It uses the low voltage of the interlock input of the supply.
- The vacuum switch is mechanical. It does not need the gauge or any software.
- The gauge relay gives the lower threshold. It prevents a plasma at a pressure where a discharge can burn at unwanted places.
- Each function has one contact. If a contact fails closed, that function is lost and the other three stay. The current limit of rule 1 does not depend on this circuit.
- The contacts must be made for small signals (gold contacts). A contact for 120 V loads can fail to conduct at 5 V.

### 3.6 States

| State | Chamber | Key | HV possible | Safe to touch |
|---|---|---|---|---|
| Open for loading | Air, lid off | Out, with the operator | No: vacuum switch open, key out | Lid, chip holder, target (after 5 minutes of cooling) |
| Pump-down | Below the set point of the switch, above 0.3 Torr | In | No: gauge relay open | All outer surfaces |
| Run | 5 to 30 mTorr of argon | In, ON | Yes | All outer surfaces. The lid cannot move: the atmosphere holds it with 960 N (design A) or 2,980 N (design C) |
| Service of the cathode | Air | Out | No | Cover and cathode, after the SHV cable is removed from the supply |

## 4. Vacuum and gas in detail

- **Steel, not glass.** A vendor of glass bell jars writes that its jars "must be used with a guard" [S-JAR]. Design A has no bell jar. Design B has one, with a guard, and is not the recommended design ([04-design-b.md](04-design-b.md)).
- **Window.** The KF40 window of design A has a view diameter of 41 mm or less. The force on 41 mm is 134 N. The maker gives these rules: a scratched window can implode; no pressure above the atmosphere in a chamber with a window; cover the window with a thick polycarbonate disc [S-WINDOW].
- **No pressure above the atmosphere.** Vacuum flanges of the KF and ISO types are made for pressures below the atmosphere [S-KF]. A vendor of vacuum parts writes: "The only safe answer is the internal absolute pressure cannot exceed the external absolute pressure" [S-PRESSURE]. Three things keep the pressure down:
  1. The lid lies on its seal by its weight only. In design A it weighs 0.59 kg with the knob, the rods and the chip holder, and it lifts at 0.61 kPa above the atmosphere. This is the relief.
  2. The regulator on the cylinder is set to 0.3 bar or less.
  3. A fixed orifice in the gas line lets through about 1 litre per minute at most. This is much less than the pump removes.
- **Argon.** Argon is not poisonous, but it replaces the air: "MAY DISPLACE OXYGEN AND CAUSE RAPID SUFFOCATION" [S-ARGON]. The usual lower limit for oxygen is 19.5 %. A full small cylinder (2.3 m³ of gas) that empties into a closed room of 30 m³ gives 19.4 %; in a room of 60 m³ it gives 20.1 %. A large cylinder (8.5 m³) gives 16.3 % in 30 m³. Thus: use a small cylinder, and a room with ventilation. The orifice limits a leak after the regulator to about 1 litre per minute; a small cylinder then needs more than 30 hours to become empty. The flow in normal operation is some cm³ per minute.
- **Pump exhaust.** The exhaust of an oil rotary pump contains oil mist. The maker asks for a mist filter or an exhaust line, and the exhaust must never be blocked [S-RV8].
- **Pump restart.** The motor of the Edwards RV pump has a thermal protector that resets by itself: "the pump will restart" [S-RV8]. Disconnect the mains plug before any work on the pump.
- **Oil in the chamber.** Oil vapour can go from the pump back to the chamber when the pressure is low and no gas flows. The maker recommends a foreline trap [S-RV8]. A valve between the pump and the chamber stays closed when the pump is off.

## 5. Rules for operation

1. Two persons are in the room during a run.
2. The operator has had the vacuum, gas-cylinder and electrical training that the institution asks for.
3. The key of the key switch stays with the operator when the chamber is open.
4. Before each session: examine the window, the cords, the earth wire and the cylinder strap.
5. No change to the enable circuit. A bridge across a contact is not permitted, also not for a test.
6. No supply other than the one in the parts list without a new risk assessment.
7. Before work on the cathode: key out, supply off, SHV cable removed from the supply, mains plug of the supply out.
8. Stop and ask if something is not as this document says.

## 6. X-rays

Electrons that hit metal with an energy of some kilovolts make X-rays. The electrons in this machine have at most the supply voltage: 1 kV. X-rays of 1 keV do not go through the metal wall or the window glass: in aluminium, their intensity falls by a factor of e (2.7) in each 3 µm, and glass absorbs more for each gram than aluminium [S-XRAY-NIST]. The thinnest wall is 8 mm of aluminium (design C).

- University of Toronto: X-rays are a secondary effect in instruments "that use high voltages (on the order of tens of kV)" [S-XRAY-UOFT].
- United Kingdom regulations start at "a potential difference of more than 5kV" [S-XRAY-UK].

The Canadian regulation text could not be read during this work ([sources.md](sources.md)). The institution's radiation safety officer can confirm that 1 kV is below the limit.

## 7. Approvals before the first operation

| Who | What | Why |
|---|---|---|
| The institution's safety office (at the University of Toronto: EHS) | Review of this document and of the machine; rules for gas cylinders and for the room | The institution is responsible for the laboratory |
| An electrical inspection body | A field evaluation, if a part of the machine is not a certified product | Ontario: "Before an electrical product or piece of electrical equipment is used, sold, displayed or advertised for sale in Ontario, it must be approved by an accredited certification or evaluation agency" [S-ESA] |
| The laboratory owner | Space, ventilation, exhaust, cylinder position | — |

The design keeps the custom electrical part as small as possible: the supply, the gauge and the pump are bought products with their own marks, and the enable circuit has only contacts in the interlock loop of the supply. It is not certain that this needs no field evaluation. The inspection body decides.

## 8. Tests before the first run

1. Earth: less than 0.1 Ω from each touchable metal part to the earth pin (section 3.4).
2. Insulation: 1 kV DC insulation tester between the cathode body and the base plate (design A) or the chamber body (design C), in air, with the supply disconnected. More than 100 MΩ.
3. Enable circuit, with the SHV cable **not** connected: for each of the four contacts in turn, show that the supply output stays off when only that contact is open.
4. Vacuum: the chamber gets to the base pressure of the pump, and the pressure rise with the pump valve closed is slow (leak test).
5. Lid relief: with the chamber at atmospheric pressure, a small argon flow lifts the lid.
6. First plasma: low current (5 mA), copper target, two persons, 10 minutes. Then examine the cathode cover temperature by hand: it must be near room temperature.
7. First run at full current (30 mA, 20 minutes): measure the temperature of the cathode cover with a contact thermometer, not by hand. With a good contact between the cover and the plate (design A) or the floor of the body (design C), the rise is below 10 K. A rise of 30 K or more shows a bad contact at the rim of the cover ([numbers.md](numbers.md), [numbers-c.md](numbers-c.md)): examine the rim and the face that it touches for burrs, dirt or a coating.

## 9. What stays as a risk

- A shock of 30 mA is possible if a person removes the cover with a tool, leaves the cable connected, defeats the shroud, and the chamber is in vacuum. It is painful and not expected to be dangerous for a healthy person [S-FISH] [S-DOE]. No source gives a guarantee for persons with a heart condition or an implant.
- The values for the supply (output capacitance, behaviour in an arc) are from datasheets. They are not measured.
- The distances in air are from the CAD model. No high-voltage test of the real parts is done yet.
- The estimate for argon in the room assumes full mixing. Argon is heavier than air and can collect near the floor.
- The heat goes from the cathode cover into the plate (design A) or into the floor of the body (design C) through the rim of the cover. Three screws pull the rim on this face, and the rim is the only stop, so the contact is always closed. Its thermal resistance is not known. With no contact at all, the calculation gives about 57 °C on the cover after one run of 20 minutes at 30 mA, and a rise of 71 K (design A) or 70 K (design C) in continuous operation ([numbers.md](numbers.md), [numbers-c.md](numbers-c.md)). Test 7 of section 8 measures the real value.
- No source was read for the ultraviolet light that the window glass and the polycarbonate guard let through. Design C has a window of 88 mm, so this matters more than in design A. The safety office must examine it.

## 10. Design C: what is different

Design C ([07-design-c.md](07-design-c.md)) uses the same cathode, supply, enable circuit, gas line and rules. This section gives the differences only.

| Subject | Design A | Design C | Effect on safety |
|---|---|---|---|
| Work on the cathode | The cover comes off and the cathode body comes out at each target change. Rule 7 of section 5 is then the measure | The target comes out from the top. The cover stays closed in normal service | Better: a rule for the operator is replaced by the design |
| Window | 41 mm, 134 N | 88 mm, 616 N | More glass. Measures below |
| Lid with knob, rods and chip holder | 0.59 kg, lifts at 0.61 kPa, held with 960 N in a run | 1.39 kg, lifts at 0.46 kPa, held with 2,980 N in a run | The lid of design C lifts at a lower pressure |
| Earth of the lid | Wire that the operator connects | Braid that is never removed | Better: the operator cannot forget it |
| Chamber | Catalogue part, steel | Custom part, aluminium, 11 kg | A leak is possible; a leak is not a hazard, because the vacuum switch then keeps the high voltage off |
| Parts in the vacuum that can break | None | A glass disc of 2 mm behind the window. It has vacuum on both sides and carries no load | Small: a broken disc stays in the chamber |

**Window of design C.** The window is a bought part with a rating for vacuum [S-HALO].

- Its glass is tempered, 9.5 mm thick. The stress from the atmosphere is 2.6 to 3.4 MPa. Tempered glass has a compression of 69 MPa or more in its surface [S-TEMPER], so the factor is 20 or more. The value of 69 MPa is from a summary of a standard that was not read.
- The maker writes: "NEVER subject a viewing window equipped chamber to positive internal pressure" [S-HALO]. The maker also asks for an inspection for scratches and for a temperature change below 10 °C for each minute.
- A polycarbonate plate of 5.6 mm is 35 mm in front of the flat face. It covers the full window. It is open at its sides, so it is a guard against pieces that fly to the front, not a closed box.
- The window is in a pocket of the body. Only its trim ring is outside the round outline, by 2.9 mm. A hard object that hits the tool from the side hits the aluminium first.

**Pressure.** A report of an accident shows what the rule of the maker prevents: a chamber was filled with nitrogen from a cylinder with no person near it, "the chamber had over-pressurized and the view window shattered", and the researcher had cuts in the face [S-BERKELEY]. That system had no relief. This design has three measures (section 4): the lid with no clamps, the regulator at 0.3 bar, and the fixed orifice of about 1 litre per minute. Two rules are added for design C:

1. The operator stays at the tool during the vent, until the lid is loose.
2. The first test of each session after a long stop: lift the lid by hand at atmospheric pressure. An O-ring can stick to its faces after a long time in vacuum.

A vent with room air through a small valve on a free KF16 port removes the gas cylinder as a pressure source during the vent. It brings water into the chamber. The design keeps the argon vent; the safety office can ask for the air vent.

At the pressure that lifts the lid (0.46 kPa), the force on the glass to the outside is 2.8 N. The rule of the maker has no lower limit, so the maker must confirm in writing that this is acceptable. The window is not ordered before this answer ([08-requests.md](08-requests.md)).

**Earth of design C.** The body is the earth point. An M6 stud at its rear left carries the green-yellow wire to the supply. The shield, the window flange, the claw clamps and the port parts touch the body through metal joints. The lid has a braid to a second M6 stud. The cathode cover is earthed through its three screws and through its rim, which the screws pull on the floor of the body. The base ring can be printed plastic: it is not a part of the earthed enclosure. The cathode cover inside it is the enclosure, as in design A.

**Mass.** The assembled chamber weighs about 13 kg without the pump line parts. It is lifted with two hands on the body.

**Tests for design C, in addition to section 8.** A leak test of the body before the cathode is installed: all ports closed with blank flanges, pump to the base pressure, close the valve, read the pressure rise for 10 minutes.
