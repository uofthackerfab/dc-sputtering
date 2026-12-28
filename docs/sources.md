# Sources

Each line gives the tag that the other pages use, the statement, and where it comes from. Text in quotation marks is copied from the source. Research passes read the pages and saved their text; the quotes were checked against that text.

No design of a university or of another Hacker Fab group was used. University lecture notes are used for physics only. One accident report of a university safety office is used as evidence for the pressure rule.

Rules for the reader:

- "Secondary" means that the page reports a value from an older work that was not read.
- A statement in the other pages with no tag is a design decision or a calculation of this project, not a fact from a source.
- The last section lists what could not be read.

## Physics

| Tag | Statement | Source |
|---|---|---|
| S-MFP | Mean free path: argon, "6.4·10-5 [m hPa]" at 273.15 K | Pfeiffer Vacuum, Fundamentals: https://www.pfeiffervacuum.com/global/en/knowledge/vacuum-technology/introduction/fundamentals |
| S-MONO | One layer is "around 1 × 10^15 molecules.cm-2"; rate of molecules on a wall Z = 2.635·10²²·p/√(T·M) per cm² per s (p in mbar) | Vacuum fundamentals, https://arxiv.org/pdf/2006.01464 |
| S-PASCHEN | "A = 11.5 cm−1 Torr−1, B = 176 V cm−1 Torr−1, and γse = 0.07 taken from Lieberman and Lichtenberg" (secondary) | Theis and others, Physics of Plasmas 2021, https://arxiv.org/pdf/2103.12194 |
| | Second set: minimum "Argon 137 [V] 0.9 [Torr-cm]" | Thesis, Auburn University, https://etd.auburn.edu/bitstream/handle/10415/5207/Chen_Thesis%205.13.2016.pdf?sequence=2 |
| | Measured with aluminium electrodes: "∼250 V" | Preprint, https://arxiv.org/pdf/2511.23108 |
| S-GAMMA | "For Ar+ ions bombarding at 400 eV their fit gives 0.07 for a clean metal surface and 0.16 for contaminated metal surface" | Gudmundsson, Plasma Sources Science and Technology 2020, https://iopscience.iop.org/article/10.1088/1361-6595/abb7bd/pdf |
| S-MAGNETRON | Field "often in the range ∼20–50 mTesla", "parallel to the cathode surface"; "pressure range 0.2–4 Pa with cathode voltage in the range of 300–700 V"; "4–60 mA cm−2"; "ID = kVDn … the exponent n is in the range between 3 and 15" | Gudmundsson 2020, same URL |
| S-HEAT | "a substantial fraction of the energy (75%–90%) of the primary bombarding ions is dissipated in the target as heat" | Gudmundsson 2020, same URL |
| S-STRIKE | "To strike a DC plasma the process pressure must be a minimum of 20 - 200 mTorr." | AJA International, system manual, https://www.nanophys.kth.se/nanolab/aja/manuals-pdf/ATC_and_ATC_ORION_MANUAL_-_NOV_2005.pdf |
| S-ARC | "native oxide on a target's surface (common with Al sputtering)"; "this situation will stabilize within about two minutes" | Same AJA manual |
| S-DARK | Dark-space gap "0.75 - 2 mm (for operation at 0.5 to 30 mT)" (mT = mTorr here) | AJA International, A300 source manual, https://www.nanophys.kth.se/nanolab/aja/manuals-pdf/A300-MANUAL-12-04.pdf |
| S-YIELD | Argon ions at 500 eV, atoms for each ion: Al 0.992, Cu 1.751, Ti 0.577, Cr 1.131, Au 2.008 | National Physical Laboratory, arsputtertable.pdf in https://www.npl.co.uk/getmedia/34c40b1c-bdaa-4cfb-8f5c-4af802a2daf7/Sputtering-yields.zip |
| | At 300 eV, measured: 0.6, 1.5, 0.4, 0.8, 1.1. At 600 eV: 1.1, 2.1, 0.7, 1.2, 1.9 | Table S1 of https://www.mdpi.com/article/10.3390/coatings12101541/s1 |
| S-INSULATOR | "DC magnetrons will not work if an insulating target is used, because no current can flow through it." | Swann, Physics in Technology 1988, https://www.engineering.upenn.edu/~nanosop/documents/magnetronsputtering.pdf |
| S-INDIRECT | A commercial 1 inch magnetron without water in the cathode: "Indirect Cooled Mode, DC 75 Watts", "Operating Pressure 2 – 50 mTorr" | Angstrom Sciences data sheet, https://angstromsciences.com/wp-content/uploads/2024/10/ONYX-1-IC-Mag-II-US.pdf |

## Electrical safety

| Tag | Statement | Source |
|---|---|---|
| S-DOE | Table D-1: "DC \| All \| >100 V and >40 mA"; "Capacitors \| All \| >100 V and >1 J, or >400 V and >0.25 J". Table D-7: Class 2.1 "≤100 V, ≤1 kW or >100 V, ≤40 mA", work control "None", protective equipment "None" | DOE-HDBK-1092-2013, Electrical Safety, https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1092-2013.pdf |
| S-SLAC | "DC: >= 100 volts and >= 40 milliamperes"; "hazard thresholds of 100/1.0/0.25 joules for voltages up to 100/400/beyond 400 volts"; "Exposure to current pulses as small as 0.25 joule may result in a hazardous startle reaction." | SLAC, https://www-group.slac.stanford.edu/esh/eshmanual/references/electricalReqHazEnergyThresholds.pdf |
| S-FISH | "The threshold for ventricular fibrillation for direct current shocks longer than 2 seconds is 150 mA as compared with 50 mA for 60-Hz shocks"; "Below 300 mA DC rms, there is no let-go phenomenon because the hand is not involuntarily clamped." | Fish and Geddes 2009, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2763825/fullTextXML |
| S-COATER | "Sputter supply: Adjustable analog control, 5 - 45 mA, Constant current control, Safety interlocked"; output "cannot be energized until the vacuum is better than 0.4mb" | Cressington 108 sputter coater manual, https://www.mccrone.com/wp-content/uploads/2018/11/6002_6006_Cressington_Sputter_Coater_108_MNL_V4_03042010.pdf |
| S-ESA | "Before an electrical product or piece of electrical equipment is used, sold, displayed or advertised for sale in Ontario, it must be approved by an accredited certification or evaluation agency." | Electrical Safety Authority, https://esasafe.com/electrical-products/recognized-certification-marks/ |
| S-IPC | External conductors without coating: "Greater than 500 \| 0.005 mm/volt": 5.0 mm at 1000 V (secondary: a summary of IPC-2221) | https://www.protoexpress.com/blog/ipc-2221-circuit-board-design/ |
| S-XRAY-UOFT | "X-rays can also be emitted as a secondary effect in instruments that use high voltages (on the order of tens of kV)" | University of Toronto, https://ehs.utoronto.ca/x-ray-safety-program/ |
| S-XRAY-UK | "components operating at a potential difference of more than 5kV" | Ionising Radiations Regulations 2017, https://www.legislation.gov.uk/uksi/2017/1075/regulation/2/made |
| S-XRAY-NIST | Mass attenuation coefficient at 1 keV: aluminium 1.185E+03 cm²/g; borosilicate glass 3.164E+03 cm²/g | NIST, X-Ray Mass Attenuation Coefficients, https://physics.nist.gov/PhysRefData/XrayMassCoef/ElemTab/z13.html and https://physics.nist.gov/PhysRefData/XrayMassCoef/ComTab/pyrex.html , read on 2026-12-26 |
| S-SUPPLY | Data of the supply candidates (Matsusada EQ, XP MK, SRS PS300, Keithley 2410, Spellman UM, XP HRL30, Advanced Energy AA) | Maker pages and data sheets: https://www.matsusada.com/product/high-voltage-power-supplies/benchtop/eq/ ; https://www.xppower.com/portals/0/pdfs/SF_MK.pdf ; https://www.thinksrs.com/downloads/pdfs/catalog/PS300c.pdf ; https://www.tek.com/en/documents/specification/models-2410-and-2410-c-sourcemeter-specifications ; https://www.spellmanhv.com/en/high-voltage-power-supplies/UM ; https://www.xppower.com/portals/0/pdfs/SF_HRL30.pdf |

## Vacuum, gas and pump

| Tag | Statement | Source |
|---|---|---|
| S-PRESSURE | "Positive pressures are inherently dangerous and failure comes without warning. … The only safe answer is the internal absolute pressure cannot exceed the external absolute pressure." | Kurt J. Lesker, technical notes on viewports, https://www.lesker.com/newweb/feedthroughs/feedthroughs_technicalnotes_optical.cfm?pgid=0 |
| S-WINDOW | "Never scratch the viewing area—a weakened viewport may implode"; "cover it externally with a thick Lexan disk"; "Any chamber equipped with a viewport must not be subject to a positive internal pressure." | Same Lesker page |
| S-WINDOW-IV | Windows "can be susceptible to thermal shock if exposed to rapid temperature changes (>10° C /min)" | Ideal Vacuum, page of part P1011601 |
| S-HALO | Window HALO ISO-100, P1011601. Drawing ISO-01-330: view diameter 3.4 inch (88 mm), total height 1.0 inch (26 mm). Manual, version 1.3.2: "NEVER subject a viewing window equipped chamber to positive internal pressure"; inspect for scratches; glass 3/8 inch, tempered; −20 to 150 °C; ISO-100: 4 clamps as the minimum, 8 as the best number; claw bolts 7 to 10 lb-ft, or until the centering ring touches the flanges | Ideal Vacuum, product page https://www.idealvac.com/en-us/vacuum-product/pp/P1011601 (the drawing is a link on this page); manual https://www.idealvac.com/files/manuals/HALO_View_Non-Illuminated_Window_Manual.pdf ; read on 2026-12-26 |
| S-BERKELEY | A chamber was vented with nitrogen from a cylinder with no person near it: "the chamber had over-pressurized and the view window shattered". The researcher had cuts in the face. The system had no pressure relief | University of California, Berkeley, Office of Environment, Health & Safety, lessons learned of 2019-10, https://ehs.berkeley.edu/vacuum-chamber-over-pressurization |
| S-CHIMNEY | Commercial sputter sources: "Typical sputter targets have grounded shields / chimneys around them". Parts with deposits are cleaned with glass beads | Two messages of laboratory staff about commercial systems, labnetwork mailing list, 2026-08-11: https://mtl.mit.edu/pipermail/labnetwork/2026-August/007806.html ; https://mtl.mit.edu/pipermail/labnetwork/2026-August/007815.html |
| S-KF | KF parts are "primarily designed for use at subatmospheric pressure" | MKS, https://www.mks.com/mam/celum/celum_assets/resources/isokf.pdf |
| S-JAR | A guard "should be purchased and used with all Pyrex bell jars"; the same page says that the jars "must be used with a guard"; package BJS10X12, Can $2,936.00 | Kurt J. Lesker, https://www.lesker.com/newweb/chambers/pyrex-bell-jars.cfm |
| S-PYREX | Bell jars: "Rated 1-Atmosphere Vacuum. Do not use with heat or pressure applications" | Corning PYREX 6885 product page |
| S-ISO | ISO100: tube 4 inch, flange 130 mm × 11.94 mm, clamps 4 minimal and 8 optimal; centering ring lip 102 mm outside, 98.8 mm inside, 3.9 mm thick. ISO100-F: 8 holes of 9 mm on 145 mm | Kurt J. Lesker, https://www.lesker.com/newweb/flanges/flanges_technicalnotes_iso_1.cfm |
| | "Use single claw clamps on ISO-K to ISO-F (bolted) connections." | Ideal Vacuum, page of part P1011601 |
| S-BULKHEAD | KF40 bulkhead clamp: six M5 threads, 10 mm deep at least, on a 62 mm circle | Pfeiffer data sheet 110BUH040 |
| S-RV8 | RV8: 60 Hz displacement 11.7 m³/h, pumping speed 10.0 m³/h; ultimate 2 × 10⁻³ mbar; code "903 = 220-240V, 50/60Hz, Single phase"; "Ensure that the voltage shown on the voltage indicator (4) in the motor-cover corresponds with your electrical supply voltage."; thermal overload: "when the motor cools down, the device resets and … the motor will restart"; "Make sure that the exhaust pipeline cannot become blocked."; "we recommend that you fit an oil mist filter to the pump outlet"; pump body "may exceed 70 oC" | Edwards instruction manual A652-01-880, RV3 to RV12, https://www.idealvac.com/files/cataloghelpfiles/A65201880_-_Instruction_Manual.pdf |
| S-E2M28 | E2M28: "60 Hz electrical supply 33.0 m3 h-1"; ultimate 1 × 10⁻³ mbar; "Approximate pump mass 44 kg"; "Pump inlet port NW25" | Edwards instruction manual A373-10-880, E2M28 and E2M30 (a reseller copy: https://www.lesker.com/NewWeb/vacuum_pumps/pdf/manuals/E2M28%20TO%20E2M30%20MANUAL.pdf) |
| S-GAUGE | "calibrated for direct readout of nitrogen or air. Do not attempt to use with other gases such as argon (Ar) … unless accurate conversion data for N2 to other gas is properly used."; argon true → displayed: 10 mTorr → 6.6 mTorr, 760 Torr → 23.7 Torr | KJLC 275i manual, https://www.lesker.com/NewWeb/Gauges/pdf/manuals/275iusermanual_Torr.pdf |
| S-VS16K | "This switch should not be used for safety critical applications. For many interlock applications the Edwards IS16K may be more suitable." | Edwards VS16K manual (a reseller copy), https://docs.chemtechsci.com/Edwards/Gauges/ED_VS16K_VAR_Switch_1_5_2.pdf |
| S-ARGON | "MAY DISPLACE OXYGEN AND CAUSE RAPID SUFFOCATION"; "CONTAINS GAS UNDER PRESSURE; MAY EXPLODE IF HEATED"; "Store and use with adequate ventilation."; "Firmly secure containers upright to keep them from falling or being knocked over." | Linde Canada, safety data sheet for argon, https://static.prd.echannel.linde.com/wcsstore/CA_LINDE_Store/datasheets/E-4563-Argon-SDS%20CA-EN-1.0.pdf |
| S-TURBO | Pfeiffer HiPace 80: argon "66 l/s"; 'gas mode "0" (gases with molecular mass > 39, e.g. Argon)'; "Turbopump destruction due to gases with too high molecular masses". Leybold: "Please contact us when using Argon or other "heavy" gases as process gas." | https://www.ajvs.com/library/Pfeiffer_HiPace80_Manuals.pdf ; https://www.ajvs.com/library/Pfeiffer_TC_110_Controller.pdf ; https://www.vacuumpumpsupply.com/content/300554863_002_C0_TURBOVAC_i_X_EN.pdf |

## Materials and parts

| Tag | Statement | Source |
|---|---|---|
| S-AL | Aluminium 6061-T6: "167 W/m-ºK"; yield stress 276 MPa | https://www.protolabs.com/media/h54d0gnp/2026-026-cnc-material-data-sheet_aluminum-6061-t651_t6.pdf |
| S-PEEK | PEEK 450G: 23 kV/mm at 2 mm; 0.29 W/m·K; 10^16 Ω cm. Loss of mass in vacuum 0.26 %, condensed 0.00 % | https://www.protolabs.com/media/n3vggz1p/victrex_tds_450g.pdf ; https://outgassing.nasa.gov/ |
| S-PAD | t-Global TG-A6200: 6.2 W/m·K; "Dielectric Breakdown Voltage ≥10 kV/mm"; −50 to +180 °C | https://www.tglobalcorp.com/downloads-detail/tg-a6200-en/ |
| S-MAGNET | N42SH: remanence 1310 mT, to 150 °C. N42: 1315 mT, to 80 °C | Arnold Magnetic Technologies catalogue, https://www.arnoldmagnetics.com/wp-content/uploads/2019/06/Arnold-Neo-Catalog.pdf |
| S-ORING | Face seal glands, vacuum: cross-section .103 inch: depth .074–.080, width .120–.125 inch; cross-section .139 inch (sizes 201 to 284): depth .101–.107, width .158–.164 inch, radius .010–.025 inch; for external pressure, the groove is dimensioned by its inside diameter, which is the mean inside diameter of the O-ring; finish "16 for vacuum and gases" (microinch) | Parker O-Ring Handbook ORD 5700, Design Chart 4-2, page 4-14, read from https://wp.optics.arizona.edu/optomech/wp-content/uploads/sites/53/2016/10/Parker-O-ring-handbook.pdf |
| S-AS568 | O-ring sizes: the numbers 201 to 264 have a cross-section of 0.139 inch and inside diameters to 7.484 inch; number 265 starts at 7.734 inch. Thus AS568-264 is 190.09 × 3.53 mm | eFunda, index of AS568 sizes, https://www.efunda.com/designstandards/oring/oring_as568.cfm |
| S-SCREW | Socket head cap screw M4, table "according to ISO 4762": head diameter 7.00 mm at most (7.22 mm for a grooved head), head height 3.82 to 4.00 mm. The page is a trade portal, not the standard, and gives no edition | https://www.fasteners.eu/standards/ISO/4762/ , read on 2026-12-26 |
| S-TEMPER | Fully tempered glass: surface compression of 10,000 psi (69 MPa) or more; it breaks into small pieces (secondary: a search summary of ASTM C1048; the standard was not read) | Web search, 2026-12-26 |
| S-TARGET | Targets of 1.00 inch × 0.125 inch in aluminium and copper, 99.99 % | https://www.lesker.com/newweb/deposition_materials/depositionmaterials_sputtertargets_1.cfm?pgid=al1 (and pgid=cu1) |
| S-JLC | JLCCNC: aluminium 6061, steel, no PEEK; "General tolerances follow ISO 2768-m"; "Surface finish can reach Ra 0.8"; turning to "Ø230, length 300" | https://jlccnc.com/capabilities/cnc-machining-service ; https://jlccnc.com/cnc-machining-service/cnc-turning |
| S-PROTO | ProtoShop: "professional CNC machining and custom parts prototyping services in Toronto"; "stainless steel, various steels, aluminum, and engineering plastics" | https://protoshopservice.github.io/Website/ |
| S-MCM | McMaster-Carr: "Our standard delivery to Canada … includes customs clearance and covers surtaxes."; outside the United States the products are "purchased only for professional or commercial use" | https://www.mcmaster.com/info/delivery/ ; https://www.mcmaster.com/termsandconditions/ |

Prices and stock in [05-parts.md](05-parts.md) are from the product pages of the vendors on 2026-12-25. The window of design C was read on 2026-12-26.

## Could not be read

| What | Result |
|---|---|
| Amazon.ca | Blocked for all tools. No Amazon part is in the list |
| IEC 60479 (effects of current on the body), IEC 61010 (safety of laboratory equipment) | Paid standards. The distances and the current limit could not be checked against them |
| Canada, Radiation Emitting Devices Regulations; Ontario Regulation 861 | The pages refused automatic reading |
| Matsusada EQ data sheet | Needs a login. Certification, output capacitance and price are unknown |
| Edwards IS16K manual | Refused. Set point and contact rating are unknown |
| Pfeiffer, MDC, Nor-Cal product pages; Mouser | Refused or not found |
| Ideal Vacuum drawings for the cross and the single claw clamp | Refused. The tube inside diameter and the clamp shape are estimates |
| ISO-K flange drawing with the depth of the recess for the centering ring | Not found. The value in the model is an estimate |
| Original books: Lieberman and Lichtenberg; Raizer | Not read. The Paschen constants are quoted from a paper that cites them |
| K&J Magnetics product pages for D62SH and D44SH | Only the list of high-temperature parts was read, not the prices |
| Prices for argon | The gas vendors show prices only after a login |
| Ideal Vacuum CAD file of the HALO window | Needs a login. Not downloaded. The dimensions come from the public drawing, and three of them are scaled from it |
| ASTM C1048 (tempered glass) | Paid standard. The value of 69 MPa is from a search summary |
| eFunda table with the full dimensions of AS568-264 | The page gave an error. The size comes from the index page |

## Where the sources disagree

- Paschen minimum for argon: 113 V (calculated from the constants), 137 V (table), 170 V (simulation), about 250 V (measured with aluminium). The design does not depend on the exact value.
- Sputter yield of gold at 600 eV: 1.9 and 2.8.
- Thermal conductivity of aluminium 6061-T6: 167 and 155 W/m·K.
- The fibrillation threshold for 60 Hz in one paper: 50 mA in the text and 100 mA in a table. The DC value of 150 mA comes from one paper.
