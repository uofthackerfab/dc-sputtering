# How DC sputtering works

This page gives the physics that the design uses. Each number comes from [numbers.md](numbers.md), which the script `calc/physics.py` makes. Each constant has a source in [sources.md](sources.md). A tag such as [S-MFP] points to a line in that file.

## 1. The process in five steps

1. A pump removes the air from a chamber.
2. A small flow of argon goes into the chamber. The pressure stays near 10 mTorr (1 Torr = 133 Pa; the atmosphere is 760 Torr).
3. A supply puts a negative voltage of some hundred volts on a metal disc, the **target**. The chamber is at earth potential.
4. The voltage makes a **plasma**: a gas in which some atoms have lost an electron. The argon ions are positive. The negative target pulls them in, and they hit it with an energy of some hundred electronvolts.
5. Each ion knocks about one metal atom out of the target. These atoms fly through the chamber and stay on the first surface that they hit. The chip is one of these surfaces.

Argon is the gas because it is inert (it makes no compounds with the metal), it is heavy enough to knock atoms out, and it has a low price.

"DC" means that the voltage is constant. This works only for a target that conducts. An insulating target collects charge and the plasma stops [S-INSULATOR].

## 2. Why a vacuum is necessary

A metal atom must get to the chip. In air at 1 atm, an atom hits a gas molecule after less than 0.1 µm. The **mean free path** is the mean distance between two collisions. For argon it is 5.1 mm at 10 mTorr and 51 mm at 1 mTorr [S-MFP]. The target and the chip are 60 mm apart, so at 5 mTorr an atom has about 6 collisions on the way. The atoms still arrive, but from many directions.

The second reason is purity. Water and oxygen molecules from the walls hit the chip all the time. At 1e-6 Torr, one layer of water molecules arrives in 2.1 s [S-MONO]. Aluminium reacts with water and oxygen, so a film that grows slowly in a bad vacuum contains oxide.

## 3. How the plasma starts

A free electron in the gas gets energy from the electric field. If it gets enough energy before its next collision, it knocks an electron out of an argon atom. Now there are two electrons, then four. The ions hit the target and free more electrons there (0.07 electrons for each ion on clean metal [S-GAMMA]). When each electron replaces itself, the gas conducts. This is **breakdown**.

**Paschen's law** gives the breakdown voltage as a function of pressure × gap [S-PASCHEN]:

- The lowest value for argon is 113 V to 250 V (the sources do not agree), near 0.6 to 0.9 Torr·cm.
- Below about 0.2 Torr·cm, breakdown is not possible at 1 kV with flat electrodes. The electrons hit a wall before they hit an atom.

Two results follow:

| Gap | Pressure × gap at 10 mTorr | Result |
|---|---|---|
| 60 mm, target to chip | 0.06 Torr·cm | no breakdown without magnets |
| 1.5 mm, target to an earthed shield | 0.0015 Torr·cm | no plasma can burn in this gap |

The first result is the reason for the magnets. The second result is the reason for the **dark-space shield** (section 6).

## 4. What the magnets do

Magnets behind the target make a field that is parallel to the target surface in a ring. Electrons cannot cross this field. They go around the ring many times and travel a long path before they are lost. They ionize much more gas. This arrangement is a **magnetron**.

- A magnetron operates at 0.2 to 4 Pa (1.5 to 30 mTorr) with 300 to 700 V [S-MAGNETRON]. Without magnets, the same plasma needs some kilovolts.
- The field parallel to the target is usually 20 to 50 mT (200 to 500 G) [S-MAGNETRON].
- The target wears where the field is parallel to it. This is the **erosion ring**.

The model in `calc/magnets.py` gives, for the magnets of this design and a new target: 480 to 555 G on a ring with a radius of 5.1 to 5.6 mm.

To start the plasma, a higher pressure helps: 20 to 200 mTorr [S-STRIKE]. After the start, the pressure can go down.

## 5. Voltage, current and heat

- The plasma has a steep current-voltage curve: I = k·Vⁿ with n from 3 to 15 [S-MAGNETRON]. A small change of voltage gives a large change of current. Thus the supply must control the **current**, not the voltage.
- Almost all of the voltage is across a thin layer in front of the target, the **sheath**. At 400 V and 30 mA it is about 1.1 mm thick. The remainder of the plasma is near earth potential.
- 75 to 90 % of the electrical power becomes heat in the target [S-HEAT]. At 30 mA and 600 V that is 16 W. The cathode must move this heat away.
- The plasma can change to an **arc**: a small bright spot with a low voltage and a high current. An oxide layer on an aluminium target causes arcs in the first minutes [S-ARC]. A supply that cannot give more than its current limit keeps an arc small.

## 6. The dark-space shield

Without a shield, the plasma covers all metal that is at the target voltage: the target, its clamp and its support. These parts would sputter also, and their metal would go into the film.

An earthed metal tube around these parts, with a gap of 0.75 to 2 mm, prevents this [S-DARK]. The gap of this design is 1.5 mm. That is about the thickness of the sheath (1.1 mm). At 30 mTorr its product of pressure and distance is 0.0045 Torr·cm, about 140 times below the Paschen minimum of 0.64 Torr·cm. No plasma can start in such a gap. The shield has an opening only above the target.

## 7. Deposition rate

The rate follows from three numbers:

1. Ions for each second = ion current ÷ charge of one electron. Electrons that leave the target carry 7 % of the current [S-GAMMA], so 30 mA is 1.75e17 ions/s.
2. **Sputter yield** = atoms out for each ion in. At 500 eV: aluminium 0.99, copper 1.75, titanium 0.58, chromium 1.13, gold 2.0 [S-YIELD].
3. Geometry: the atoms leave the erosion ring in all directions, mostly straight up.

Upper limit at 30 mA, 400 V and 60 mm (no collisions in the gas):

| Metal | Rate at the centre | Rate at the corner of a 32 mm chip |
|---|---|---|
| Aluminium | 12 nm/min | 77 % of the centre |
| Copper | 17 nm/min | 77 % |
| Titanium | 8 nm/min | 77 % |
| Chromium | 11 nm/min | 77 % |
| Gold | 24 nm/min | 77 % |

The real rate is lower, because of the collisions in the gas. Half of the limit is a sensible estimate until the first measurement: 100 nm of aluminium in 17 minutes.

Distance changes the rate and the uniformity in opposite directions: at 40 mm the limit is 27 nm/min with 59 % at the corner; at 80 mm it is 7 nm/min with 86 %.

## 8. Purity and the pump

| Pump | Pressure of water vapour [E] | Water layers that hit the film each second | Aluminium layers each second |
|---|---|---|---|
| Oil rotary pump only | 1e-4 Torr | 48 | 0.4 |
| With a turbo pump of 50 L/s | 4e-6 Torr | 1.9 | 0.4 |

The estimate uses 2e-4 Torr·L/s of gas from the walls after one hour. It is an estimate only.

Results:

- An oil rotary pump (Edwards RV8: 2e-3 mbar; Edwards E2M28: 1e-3 mbar [S-RV8] [S-E2M28]) can keep the argon pressure for the plasma.
- Copper and gold do not react much with water. A rotary pump alone can make useful films of these metals.
- Aluminium reacts with water and oxygen. With a rotary pump alone, the film contains much oxide and has a high resistance. Clean aluminium needs a turbo pump. Design A has a free port for it.
- Two steps help at no cost: flush the chamber with argon some times before the run, and keep the chamber closed when it is not in use.
- A third step needs a **shutter** (a plate that covers the chip): run the plasma for some minutes before the deposit. The fresh metal on the walls absorbs water, and the oxide layer of the target goes to the shutter and not to the chip. The first version of design A has no shutter ([open items](06-open-items.md)).
