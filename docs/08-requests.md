# Requests to send

**These are drafts. Neither is sent.** The project owner sends them. Text in square brackets must be filled in.

## 1. Question to the maker of the window

To: Ideal Vacuum Products, technical support. Subject: HALO ISO-100 window P1011601 on a chamber with a loose lid.

> Hello,
>
> We design a small sputtering chamber for a university student lab in Canada and plan to use your HALO ISO-100 window, P1011601 (tempered glass). We have read the HALO manual, version 1.3.2. We have four questions before we order.
>
> 1. The manual says that a chamber with a viewing window must never have a positive internal pressure. Our chamber has no vent valve to the air. We vent it with argon through a fixed orifice of about 1 litre per minute from a regulator at 0.3 bar. The lid lies on its O-ring by its weight only and has no clamps, so it lifts when the chamber is about 0.5 kPa (0.07 psi) above the atmosphere. This is the only pressure relief. Is a pressure of 0.5 kPa above the atmosphere, for some seconds at the end of each vent, acceptable for this window? If not, what is the limit?
> 2. We plan to fasten the window on a flat aluminium face with one ISO100 centering ring and four single claw clamps (M8 threads on a 145 mm circle). The manual gives four clamps as the minimum for ISO-100. Is this mounting acceptable?
> 3. We want to put a loose glass disc of 100 mm × 2 mm in a recess behind the centering ring, on the vacuum side, to take the sputtered metal. The disc does not touch your window. Do you see a problem with this?
> 4. Please send a drawing or a STEP file with these dimensions: the outside diameter and the thickness of the ISO-K flange, the bore of the flange, and the outside diameter of the trim ring. Your drawing ISO-01-330 gives the view diameter (3.4 inch) and the total height (1.0 inch) only.
>
> Please also give the delivery time to Toronto, Canada.
>
> Thank you,
> [name, University of Toronto Hacker Fab]

## 2. Quote request for the body and the lid

To: JLCCNC (upload on the web page, with this text as the note) and ProtoShop, Toronto (e-mail). Files: `step/c1_body.step`, `step/c2_lid.step`, `step/c3_shield_tube.step`, `step/c4_shield_cap.step`.

> Hello,
>
> Please quote these four parts for a vacuum chamber. The 3D files are attached. The threads are not in the files; the table below gives them. A 2D drawing follows before the order.
>
> | Part | Quantity | Material | Size |
> |---|---|---|---|
> | c1_body | 1 | Aluminium 6061-T6, from wrought bar or plate. No casting | 220 mm diameter × 220 mm, bore 150 mm × 207 mm deep |
> | c2_lid | 1 | Aluminium 6061 | 220 mm diameter × 13 mm |
> | c3_shield_tube | 1 | Aluminium 6061 | 68 mm diameter × 70 mm, wall 1.5 mm |
> | c4_shield_cap | 3 | Aluminium 6061 | 60 mm diameter × 33.6 mm, wall 1.5 mm |
>
> Seal faces. These faces seal against O-rings in a vacuum. They need Ra 0.4 µm, with tool marks that go around the axis of the seal as circles. A scratch across the seal is a leak.
>
> 1. Body: the floor of the groove in the top rim (groove 190.09 mm inside diameter, 4.10 mm wide, 2.65 mm deep).
> 2. Body: the flat window face, from 102.3 mm to 130 mm diameter around the window axis.
> 3. Body: the flat port face at the rear, from 41 mm to 60 mm diameter around the port axis.
> 4. Body: the lower face of the floor, from 48.4 mm to 62 mm diameter.
> 5. Lid: the lower face, from 180 mm to 205 mm diameter.
>
> Threads in the body: 4 × M8, 16 mm deep, on the window face. 4 × M4, 8 mm deep, on the window face. 6 × M5, 10 mm deep, on the port face. 6 × M4, 10 mm deep, blind, in the lower face of the floor (they must not go through the floor, which is 13 mm thick). 3 × M3, 6 mm deep, blind, in the upper face of the floor. 4 × M6, 15 mm deep, in the lower face. 2 × M6, 12 mm deep, in the outside of the wall. Threads in the lid: 3 × M4, 8 mm deep; 2 × M5, 6 mm deep. Threads in the shield tube: 3 × M3 through its upper flange.
>
> Other faces: as machined, no anodizing, no coating, no bead blast. Clean with no oil in the bore.
>
> Questions: Can you make the body from one piece? Can you give Ra 0.4 µm on the five seal faces (four on the body, one on the lid), and how do you measure it? What are the price and the time to make the parts, and the cost of transport to Toronto, Canada?
>
> Thank you,
> [name]

Before this request is sent:

- Make the 2D drawing of the body and the lid, or tell the shop that the drawing follows. The thread table is from `cad/parts/chamber_c.py` and `cad/parts/base.py`.
- Measure the bought window, centering ring and clamps first if the order follows the quote directly ([06-open-items.md](06-open-items.md), section 5). A quote alone does not need these values.
