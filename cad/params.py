"""All dimensions of the custom parts, in millimetres. Change a value here, then build again.

Status of each value: [V] verified from a drawing or datasheet (see docs/sources.md), [C] calculated
(see calc/), [D] design choice, [E] estimate that must be checked before the part is ordered.

Cathode coordinates: the z axis is the cathode axis. z = 0 is the vacuum face of the base plate at
the cathode. +z points into the chamber, to the chip. The plate is from z = -PLATE_T to z = 0.
"""

# --- ISO-K DN100 [V] Kurt J. Lesker technical notes ---
ISO100_OD = 130.0           # flange outside diameter
ISO100_T = 12.0             # flange thickness (11.94)
ISO100_TUBE_OD = 101.6      # 4 inch tube
ISO100_TUBE_ID = 97.4       # [E] not in the tables; measure the cross
RING_LIP_OD = 102.0         # centering ring: lip outside diameter
RING_LIP_ID = 98.8
RING_T = 3.9                # the two sealing faces are this far apart
RING_LIP = 1.9              # [E] the lip of the centering ring stands out this far on each side; measure the ring
ISO100_SEAL_D = 110.0       # [E] diameter of the seal line of the O-ring on the centering ring; measure the ring
RECESS_D = 102.3            # [E] recess for the lip of the centering ring; measure the ring
RECESS = 3.0                # [E] deeper than the lip, so the lip cannot touch the bottom
CLAW_PCD = 145.0            # [V] bolt circle of ISO-F DN100: eight M8 on 145 mm
CROSS_A = 105.0             # [V] 4.13 inch: centre of the cross to each flange face (Lesker QF100-XK)

# --- Base plate of design A: it is also the flange that carries the cathode ---
BASE = 240.0                # [D] square
BASE_T = 16.0               # [D]
PLATE_T = BASE_T - RECESS   # 13.0: thickness at the cathode
LEG_D = 25.0
LEG = 180.0                 # [D] room for the SHV plug and the bend of the cable below the cover
LEG_POS = 100.0             # legs at (+-100, +-100)

# --- Lid ---
LID_T = 12.0
KNOB_KG = 0.10              # [E] mass of the bought knob on the lid, kg

# --- Target: a standard 1 inch disc ---
TARGET_D = 25.4             # [V]
TARGET_T = 3.175            # [V] 1/8 inch
TARGET_SEAT = 0.6           # [D] depth of the locating recess
EXPOSED_D = 22.0            # [D] opening of the clamp ring

# --- Magnets [C] calc/magnets.py; parts [V] K&J Magnetics D62SH and D44SH ---
CENTRE_D, CENTRE_H = 9.525, 6.35        # two 3/8 x 1/8 inch discs, one on the other
OUTER_D, OUTER_H = 6.35, 6.35           # 1/4 x 1/4 inch cylinders
OUTER_N, OUTER_R = 6, 9.4               # number, radius of the circle of their centres
TRACK_R = 5.6               # [C] radius of the erosion ring: calc/magnets.py gives 5.1 to 5.6 mm on a new target
CARRIER_D = 27.0            # aluminium disc with seven holes
YOKE_T = 3.0                # [D] steel disc behind the magnets
MAGNET_PLAY = 0.2

# --- Cathode body ---
STEM_D = 40.0               # [D]
BORE_D = 27.4               # [D] for the magnet carrier (27.0)
WALL = 2.5                  # [D] aluminium between the magnets and the target
THREAD_D = 36.0             # [D] M36 x 1.5 for the clamp ring
THREAD_L = 7.0
TARGET_Z = 75.0             # [D] height of the target seat above the plate
COLLAR_D = 74.0             # [D]
COLLAR_T = 8.3              # [D] the collar and the pad (1.7) are 10.0 mm together
COLLAR_PCD = 60.0           # [D] six M4 screws into the insulator
STEM_ORING = (42.52, 2.62)  # [V] AS568-131: inside diameter, cross-section
FOOT_THREAD_D = 33.0        # [D] M33 x 1.5 in the lower end of the bore, for the magnet rod
FOOT_DEPTH = 22.0           # depth of that thread from the lower face of the body
FOOT_L = 10.0               # length of the threaded foot of the rod
PIN_D, PIN_L = 8.0, 7.0     # contact pin below the foot
STUD_HOLE_SPANNER = 3.0     # two holes in the foot for a pin spanner

# --- Insulator (PEEK) ---
INS_D = 108.0               # [D]
INS_T = 12.0                # [D]
INS_NECK_D = 48.0           # [D] the part inside the plate hole
INS_NECK_DROP = 2.0         # [D] the neck ends this far below the vacuum face
INS_PCD = 96.0              # [D] three M4 screws and three M4 cover screws into the plate
INS_HEAD_POCKET = 4.0       # [D] pocket for the heads of the three insulator screws: a head (4.00 mm at most) does not stand out
PLATE_HOLE = 48.4           # [D]
PLATE_ORING = (53.64, 2.62) # [V] AS568-138
BLIND_M4_PEEK = 7.5         # depth of the M4 holes in the insulator
BLIND_M4 = 10.0             # depth of the M4 holes in the plate: 3 mm of plate stays

# --- O-ring grooves for static face seals [V] Parker handbook, Design Chart 4-2, see docs/sources.md ---
GROOVE_DEPTH = {1.78: 1.32, 2.62: 1.95, 3.53: 2.65}     # .050-.054, .074-.080, .101-.107 inch
GROOVE_WIDTH = {1.78: 2.20, 2.62: 3.10, 3.53: 4.10}     # .084-.089, .120-.125, .158-.164 inch (vacuum)

# --- Clamp ring and ground shield ---
RING_NUT_D = STEM_D         # [D] clamp ring: same diameter as the stem, so the body with its target goes out through the insulator
LIP_T = 2.5                 # [D] lip of the clamp ring on the target; it has two holes for a face pin spanner
KEY_PIN_X = 15.5            # [D] these two holes are at +-15.5 mm from the axis
SHIELD_GAP = 1.5            # [V] dark-space gap: 0.75 to 2 mm for 0.5 to 30 mTorr (maker of sputter sources)
SHIELD_WALL = 1.5
SHIELD_OPEN_D = 21.0        # [D] opening of the shield: hides the clamp ring from the plasma
SHIELD_FOOT_D = 68.0
SHIELD_FOOT_T = 3.0
SHIELD_PCD = 59.0           # three M3 screws into the plate

# --- Atmosphere side ---
PAD_T = 1.7                 # [D] thermal pad, 2.0 mm, compressed 15 %
PAD_D = 86.0
PAD_HOLE = 14.4             # for the shroud of the contact
COVER_D = 114.0             # [D]
COVER_WALL = 2.0            # the wall is INS_T + COLLAR_T + PAD_T long. No spacers: the three cover screws pull the
                            # rim of the cover on the plate. This contact is the heat path and an earth path
COVER_FLOOR = 6.0
SHV_THREAD = 12.7           # [E] thread of the SHV jack in the cover floor; see the datasheet of the jack
SHROUD_OD, SHROUD_ID = 14.0, 8.5        # [E] PTFE tube around the contact
SHROUD_TOP = 9.0            # the shroud ends this far above the lower face of the body
CONTACT_FREE = 6.0          # [E] tip of the spring contact, not compressed, above the lower face of the body

# --- Screws ---
M3_CLEAR, M3_TAP = 3.4, 2.5
M4_CLEAR, M4_TAP = 4.5, 3.3
M4_HEAD_D, M4_HEAD_H = 7.6, 4.4         # [D] space for the head of an M4 socket head cap screw, with clearance
M4_CAP_HEAD = (7.22, 4.00)              # [V] that head: largest diameter (grooved head) and height, ISO 4762 [S-SCREW]
M5_CLEAR, M5_TAP = 5.5, 4.2
M8_TAP = 6.8

# --- Chip holder: hangs from the lid on three M4 threaded rods ---
CHIP = 32.0                 # [E] largest square chip
CHIP_T = 0.525              # [V] silicon chip of the stepper
THROW = 60.0                # [C] target surface to chip; the nuts on the rods set it
HOLDER_D = 92.0
HOLDER_T = 5.0
HOLDER_PCD = 80.0           # three rods
ROD_D = 4.0
FRAME_D = 64.0              # mask frame
FRAME_T = 2.0
FRAME_WINDOW = 30.0         # the film covers this square
POCKET = 0.60               # depth of the chip pocket in the frame

# =====================================================================================
# Design C: one aluminium body with a flat window face. See docs/07-design-c.md.
# Same coordinates as design A. The window looks to the front (-y), the pump port to the rear (+y).
# =====================================================================================
M6_CLEAR, M6_TAP = 6.6, 5.0

# --- Body ---
C_OD = 220.0                # [D] outside diameter
C_H = 220.0                 # [D] height: the same as the diameter
C_BORE = 150.0              # [D] a hand goes in; the chip holder (92) has 29 mm of room around it
C_TOP = C_H - PLATE_T       # 207.0: z of the top rim. The floor is PLATE_T thick, so the cathode fits with no change
LID_ORING = (190.09, 3.53)  # [V] AS568-264: 7.484 x 0.139 inch
C_RIM_RELIEF = 0.5          # [D] the rim inside the O-ring is lower: no closed gap between the lid and the rim

# --- Window: Ideal Vacuum HALO ISO-100, part P1011601 ---
HALO_VIEW = 88.0            # [V] viewing diameter 3.4 inch (maker drawing ISO-01-330)
HALO_T = 26.0               # [V] total thickness 1.0 inch (same drawing)
HALO_GLASS_T = 9.525        # [V] 3/8 inch tempered glass (maker manual, table 1)
HALO_TRIM_D = 113.0         # [E] trim ring, scaled from the drawing; the drawing says "do not scale"
C_WINDOW_Z = 105.0          # [D] window axis: between the target (78) and the chip (138)
C_POCKET_Y = 83.0           # [D] distance from the chamber axis to the flat face that carries the window
C_POCKET_H = 144.0          # [D] height of the pocket: room for the flange (130) and four claws at 45 degrees
C_WINDOW_BORE = HALO_VIEW   # [D] hole through the wall: the same as the view
DISC_D, DISC_T = 100.0, 2.0 # [D] glass disc that takes the metal in place of the window
C_RECESS = RING_LIP + DISC_T + 0.2      # 4.1: the disc lies below the lip of the centering ring
CLAW_ANGLE = 45.0           # [D] four claws at 45, 135, 225 and 315 degrees: they fit inside the pocket
GUARD_W, GUARD_H, GUARD_T = 140.0, 144.0, 5.6      # [D] polycarbonate plate; 5.6 mm is a stock thickness
GUARD_X, GUARD_Z = 62.0, 66.0           # [D] four M4 standoffs at (+-62, +-66) from the window axis
STANDOFF = 35.0             # [E] stock length: 3.9 (ring) + 26 (window) + 5 (air)
STANDOFF_D = 7.0

# --- Pump port: KF40 with a bulkhead clamp ---
C_PORT_Z = 45.0             # [D] below the target, so the target cannot see into the port
C_PORT_FLAT_Y = 101.5       # [D] flat face for the clamp, 8.5 mm deep
C_PORT_FLAT_D = 85.0        # [E] larger than the bulkhead clamp; measure the clamp
KF40_PORT = 41.0            # [V] KF40 bore
KF40_BULKHEAD_PCD = 62.0    # [V] six M5 screws

# --- Lid ---
C_LID_T = 10.0              # [D]
C_LID_BOSS_D = 149.0        # [D] a boss on the lid goes 3 mm into the bore: the lid centres itself
C_LID_BOSS = 3.0

# --- Shield in two parts: a tube that stays, and a cap that comes off for a target change ---
C_TUBE_TOP = 70.0           # [D] top of the tube: 10 mm of the clamp ring are free when the cap is off
C_FLANGE_D = 60.0           # [D] flange of the tube and of the cap
C_TUBE_FLANGE_T = 4.0
C_CAP_FLANGE_T = 5.0
C_CAP_PCD = 53.0            # [D] three M3 screws hold the cap
C_SPIGOT = 2.0              # the tube stands 2 mm above its flange and centres the cap
CHIMNEY_ID = 32.0           # [D] inside diameter of the chimney
CHIMNEY_WALL = 1.5
CHIMNEY_H = 24.0            # [D] top of the chimney above the surface of a new target. calc/design_c.py makes sure
                            #     that this is more than the lowest height that puts all of the glass disc in shadow

# --- Base ring: printed (PETG) or machined (aluminium) ---
C_BASE_H = 140.0            # [E] room for the SHV plug and the bend of its cable; check with the real plug
C_BASE_D = 200.0            # [D] smaller than the body, so the body stays the main shape
C_BASE_WALL = 8.0
C_BASE_FLANGE_T = 10.0
C_BASE_OPEN_D = 130.0       # [D] the cathode cover (114) goes through
C_BASE_PCD = 160.0          # [D] four M6 screws into the body
C_DOOR_W, C_DOOR_H = 100.0, 110.0       # [D] opening at the rear for the SHV cable and a hand

# --- Tool for the clamp ring ---
KEY_L = 215.0               # [D] the handle stays above the rim
