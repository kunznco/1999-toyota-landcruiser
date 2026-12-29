# Wiring reference for the 2006 U.S. Land Cruiser

Use the **2006 U.S. UZJ100 with a 2005 production date** for this model. Check the certification label and installed options before selecting a connector. The model assumes a left-hand-drive 2UZ-FE VVT-i, A750F, AHC, navigation, front and rear A/C, rear heat, powered heated seats and tire pressure monitoring. Use the pre-January 2006 seat and restraint drawings. Check the month, VIN and options of your truck.

The local electrical book has an older directory name. The printed identification on the overall diagram and relay sheets is **EM0011U**. Page references below use individual system sheet numbers. Numbered repair links identify 2006 U.S. Toyota RM0010U articles. Check the truck and [current Toyota service information](https://techinfo.toyota.com/) when a variant, change or discrepancy matters.

## Reading the viewer

Choose the circuit for the symptom, then select one lead. Follow the circuit row from the named terminal, through the indicated connectors and junctions, to the receiving terminal. The order helps trace the drawing in either direction. Some paths carry bidirectional data or a shared return. It is unsafe to infer polarity from row order.

- **Terminal orientation** comes from the labeled connector view. A harness face, wire-entry side and mating component can have reversed views. Compare latch, key, connector ID, cavity and actual wire. The [parts register](PARTS.md) links cavity drawings for the modeled intermediate connectors.
- **Color** describes insulation. L is blue, B black, BR brown, GR gray, SB sky blue and LG light green. W, R, Y, G, O, P and V mean white, red, yellow, green, orange, pink and violet. W-B is a white lead with a black stripe. B-W is the opposite. An arrow separates successive color sections.
- **Junctions** can join conductors inside a block. A number such as 3Q-43 identifies a cavity. A letter such as J14-B identifies a bridge group and can occur on more than one cavity. No external wire color is implied for an internal bus. The two ABS motor relay links inside the engine-room block have no printed conductor color.
- **Route** shows the approximate loom and branch. Selecting a lead can separate overlaid colors by up to 8 mm to each side for visibility. The display tapers to the original centerline at both ends of each shared span. The model does not resolve every splice, shield drain, individual wire under wrapping, conductor gauge, terminal occupancy, clip spacing or service loop.
- **Testing** requires the setup in the named procedure. Save trouble codes and freeze frames first. Before a resistance check, isolate the stated circuit and verify it is de-energized. A battery feed can remain live with the key out. Keep test leads off SRS connectors. Follow RM0000018UO000X step 2 for SRS precautions. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds before work near airbags or pretensioners. Do not use a memory saver. RM000001BCS001X covers initialization after reconnection.

Use [wires.csv](wires.csv) for endpoint names, signals, the complete color sequence, intermediate connectors, changes after particular pins and lead notes. [circuit_tests.csv](circuit_tests.csv) keeps each reading with its test condition. A row applies to one defined check.

## Drawing guide

The counts below group each distinct circuit once. There are 92 circuits with 780 rows, including 78 rows with a color transition, and 513 checks. Shared circuit views for the diagnostic sockets, engine power, starting, brake switch, vehicle speed and oxygen sensors appear in additional systems. With those links the export contains 101 views, 893 rows and 579 checks. These are selected service circuits. Use the complete book for unlisted equipment.

| Circuit group | Circuits | Rows | Tests | Main EM0011U system drawings |
| --- | ---: | ---: | ---: | --- |
| Active height control | 10 | 96 | 53 | AHCS MPX-CAN GP |
| Brakes, VSC and tire pressure | 12 | 134 | 85 | ABS MPX-CAN MPX-BEA TPWS GP |
| Tilt and telescopic steering | 4 | 21 | 14 | PTPT |
| Coolant temperature | 1 | 2 | 6 | ECS |
| Fuel, evaporative control and ECM supply | 7 | 60 | 31 | ECS PS GP |
| VVT-i and intake control | 3 | 13 | 14 | ECS ECT |
| Secondary air injection | 3 | 17 | 15 | ECS GP |
| Ignition, sensors, starting and pedal signals | 13 | 114 | 76 | IS ECS SS SL CM ECT |
| Charging | 1 | 7 | 5 | CS PS |
| Rear camera and reverse signal | 1 | 30 | 15 | NS GP |
| Transmission | 6 | 33 | 37 | ECT SL SLS |
| Center differential and range | 4 | 21 | 18 | CDL ECT GP |
| Automatic lights and AUTO switch | 1 | 5 | 4 | ALC GP |
| Front and rear climate control | 15 | 128 | 80 | AC-FRO AC-REA ILL |
| Power seats, heaters and lighting | 7 | 48 | 40 | PST SH ILL SBW |
| Locks, door inputs and wireless receiver | 4 | 51 | 20 | DLC WDLC IL |

For the physical route use engine bay, dash, passenger-side junctions, body and seats. Match engine-room block pins in EJB and relay block No.8, cabin 2-series pins on the left and 3-series on the right. Follow No.4, No.5, No.6 or No.7 as indicated.

## Diagnostics and common junctions

D7 is DLC3 under the dash. D1 is the covered engine-bay check connector. D1-11 and D1-16 are TC and TS on this drawing. The shared TC/TS branches pass through junction block No.7. D7 carries SIL as well. D7-4 CG is the chassis return at IF. D7-5 SG is the separate signal return to ED through IX1-9. Compare ECS, ABS, MPX-CAN and GP. **Do not bridge pins using this guide.**

Three diagnostic articles use different setups for D7-6 to D7-14. Keep the full test tree with the reading.

| Article | Setup and printed resistance | Qualification |
| --- | --- | --- |
| RM000000PDJ00EX §5, SFI | Ignition off, 54 to 69 Ω | General SFI diagnosis. |
| RM000001A5N000X §2, VSC | Ignition off, 54 to 67 Ω | This table does not call for disconnecting T29. Its line-to-ground entries show 3 MΩ minimum. |
| RM000000WIO005X §1, CAN bus line | Disconnect T29 as directed, 54 to 67 Ω | Its fault branches also include readings of 54 Ω or less and 67 Ω or more. Resolve the overlap at the limits using the full procedure. This fault tree prints 3 kΩ for the separate ground checks. |

A D7 check alone cannot identify a failed module. The skid ECU communicates through the translate ECU T29. Preserve the pair twist and distinguish CAN, BEAN and SIL in the wiring book.

J22 is on Floor No.1 wire behind the left second-row seat. Its 22-position face has groups A to F. A and B serve the rear wiper, C the lock circuit, D the rear climate sensor return, E a common ground, F the heater motor return. Check RWW, DLC, AC-REA and GP for the actual branches. The model shows representative group members. Never use a shared housing number as evidence of identical internal bridging.

Check the letter case on dash and floor plugs. The instrument panel locator distinguishes Id3 from ID3. Ia3, Ia4, Ic2, Id1 and Id3 are dash pairs. IA2, ID3, ID4 and ID5 are in the left kick-panel area. IV3 and IV4 are on the right. The dash harness drawing also locates junctions J18/J19 and J20/J21. Different letters at paired junctions can represent a single internal connection. J28 has ten banks. Trace the indicated bank and circuit instead of jumping across the connector.

## Engine, charging, transmission and transfer

- The power source drawing distinguishes the fusible links at F15 to F19 from the direct positive cable to S2. The starter lead nut at terminal 30 takes 9.8 N·m per RM00000188I000X §1(c). That value does not apply to the battery post clamps. The positive feed stays live with the key out.
- In addition to the negative post clamp and body ground, identify the separate transfer ground cable. RM0000018CV000X places it on the rear case. The 20 N·m requirement in RM0000018ZC000X applies at the transfer. Confirm the body attachment on the truck.

- At the ECM connector bank, E5, E6 and E7 terminate the engine wire. E8 and E9 terminate the dash wire. Use RM000000SXP005X and the specific system drawing to determine the test state and reference return. Preserve shields for the crank, cam, knock and transmission pickup circuits.
- Overall diagram 2, p. 454 shows the B-W starter relay output on ED2-2 toward S1. SS labels it ED2-1, which ECS and overall diagram 4 assign to the red air pump lead. Confirm both cavity and conductor on the vehicle. The direct battery connection at S2 is separate. CS distinguishes the G2 output stud at the generator from G1, whose three used leads travel through EE2. G1-4 reaches the meter through 2Q-38 and changes from B to SB. Other branches retain B.
- ECS and GP show F12-5 through BB1-8 on a shared return to BJ. GP sheets 3 to 4 distinguish BB1-8 from Bb1-9 and Bb1-10 on the suspension actuators. The return at canister pump module L5-6 uses BD3-12 and J22-E. The rear harness layout and ECS route the module on Floor No.3 wire, separate from the BF2, BF3 and BF4 connections to Frame wire. Ignition noise filter N1 uses EO and N5 uses ED. Trace the reference ground for the actual device.
- ECT and CM show V2 feeding the meter at C15-15. SPD leaves C15-16 for the ECM and other loads. The description in RM000000O66004X also mentions wheel sensors. Check RM000001ACC000X and the installed sender. Do not substitute the transmission turbine speed, output speed or individual ABS pickup readings for SPD.
- The center-lock and low-range leads at IX1 can change color twice. The D4-2 branch to A43-3 in CDL and ABS uses P-B to IX1-2, SB to 3Q-56 and P-B from 3B-3 to the skid ECU. In a row traced from the other end the displayed change order is reversed. D5-1 reaches IX1-5 on B-L and continues on SB to 3Q-54. At D4-1, CDL sheet 1 shows W-B to a splice and BR onward to EO. GP sheet 5 shows W-B to EO. Verify the ground end on the vehicle.

## Rear camera and reverse signal

Select the rear camera circuit in **Transmission** on a factory navigation truck. Start with the symptom. A missing reverse request, a blank display in reverse and a camera image with a bad map display lead to different checks. The navigation ECU, television camera ECU and amplifier are under the right front seat. The navigation location drawing (RM000001AI5000X) and rear monitor locations (RM0000017C8001X) identify them. Owners also show the [navigation drive and trim](https://forum.ih8mud.com/threads/2007-lc-navigation-dvd-drive-location.876207/) and discuss [rear monitor faults](https://forum.ih8mud.com/threads/oem-back-up-camera-display-issues-lc100.1190668/).

Use NS sheets 1 to 5 and 7 with the matching test. Confirm fitted equipment. The rear camera takes **about 6 V** in reverse. Never feed it battery voltage. For reverse checks keep the engine stopped, parking brake set, wheels chocked, service brake held and the area clear. Isolate the stated connectors and verify power is off for resistance checks. Do not disturb live restraint wiring under the seat.

| Check | Route and setup | Toyota article |
| --- | --- | --- |
| Camera ECU supply | T22-1 on RADIO, T22-5 on ACC, T22-2 on ECU-IG2 and T22-8 to BK. Confirm W-B ground using GP sheet 4. | Power source (RM0000017CC001X) |
| Reverse input | R-B from P1-1 via IN2, Ia4, left cowl junction block, BD2 and BL1. One leg goes to N2-14. The other goes through J25-E/J26-A to T21-27. Verify connector identifiers before testing. | Reverse signal (RM0000017CD001X) |
| Camera video and supply | Trace from T20 in the upper hatch via BH1, BY1 and BZ1 to T21. The drawing marks BR only on portions of CV−. At BH1-8, BY1-2 and T21-39 the shield drain has no separately specified color. | Display signal §3 to 4 (RM0000017CE001X) |
| RGB and sync | N3 feeds T21 under the seat. T21 sends the selected image to M6 through gray 42-position Ig1 on the right of the console. RGB signal wires are yellow, white and red respectively. SYNC is green. VR is black. VG is the shield. | Display signal §1 to 2 (RM0000017CE001X) |
| AVC-LAN | T21-36/35 to N3-5/10 and T21-29/30 through Ig1-39/40 to M5-4/5. Match TX+ and TX− at both ends. | Communication circuit (RM0000017KW001X) |

**Resolve the terminal conflicts before probing.** The reverse signal procedure (RM0000017CD001X) §1 identifies T21-27 for REV. Its §3 calls out T21-11, which carries the green image signal. The rear monitor terminal table (RM0000017KV001X) gives inconsistent references T21-6, T21-8, T221-8 and T22-32. The wiring and individual checks identify GND1 on T22-8 and VR on T21-32. The navigation table (RM000001BUX000X) assigns N2-10 to three signals. The dedicated navigation reverse test (RM000001B5V000X) confirms N2-14 and the navigation power test (RM000001AM8000X) uses N2-17 for ground. NS sheet 2 puts AUI− at N2-10, AUO− at N2-11 and REV at N2-14. Confirm each terminal at the vehicle. Never use resistance limits for an isolated lead to interpret an installed return path.

## Tire pressure monitoring, mirror and key switches

The receiver behind the glove compartment has a main connector T25 and a separate T26 for the mirror antenna leads. The removal text in RM000001BJA000X uses the singular. Identify both connectors from TPWS and the placement drawing. Check each installed lock before moving the receiver.

| Device | Route and check | Toyota reference |
| --- | --- | --- |
| T27 SET | T25-8 to T27-3 starts G-W. It becomes SB after IU1-15 and G-W again after IF2-12. This switch is on the lower driver panel. | RM0000018LY000X |
| T28 MAIN/2nd | T25-7 to T28-2 starts G. It changes to SB at IU1-14 and to G again at IQ2-4. This selector is in the glove box and shares a branch with the lamp. | RM0000018LF000X |
| T30 and T31 | T26-3 to left mirror T30-1 via Ii1-1. T26-2 to right mirror T31-1 via Ij1-1. Both are GR. | RM000001CF6000X |
| IG | The unplugged T25-1 to body check is 10 to 14 V. The connected terminal table uses 10 to 16 V between T25-1 and T25-9. Both require ignition on. | RM0000018LV000X and RM0000018KZ000X |
| SPD | The meter sends speed through J14-B. Step 3 of the C2191 article prints Z34. Step 2, the terminal table and TPWS identify T25-3 and T25-9. Verify the installed connector. | RM0000018LD000X and RM0000018KZ000X |
| Warning lamp | T25-5 leads to meter C13-13. G-R changes to SB after 3Q-24. The warning can result from an open circuit. | RM0000018LW000X |

The [owner’s manual, p. 149](https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf#page=159) says the spare lacks a sensor. Pages 125 and [150 to 151](https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf#page=160) address all five tires and reception from the spare. For the illustrated U.S. setup, Toyota’s RM0000018KW000X, RM0000018LG000X and RM0000018L8000X and NCF275U pp. 114 to 115 support **five monitored wheels including the spare**. Verify all five cold pressures against the placard and inspect registered IDs. An [IH8MUD owner report](https://forum.ih8mud.com/threads/another-tpms-thread-sorry.1323935/) illustrates the value of checking sensor data. A reset cannot register replacement transmitter IDs.

For mirrors with tire pressure monitoring, RCM and MH use variant A on R32 and R33. The motor terminals are 6, 4, 5 and the heater uses 3 and 12. The mirror procedure RM000001909002X step 2 illustrates motor terminals 8, 6, 7 from the other version. Confirm the housing and correct service drawing before testing. DLC sheets 2 and 6 identify key switches D18 LH and D19 RH at the front cylinders. Both use G-B cavity 1 for unlock, L-W cavity 2 for lock and W-B cavity 3 for ground. See RM000001A0M000X and RM0000018PD000X.

## Front doors and kick panels

Use **Driver door connections** or **Passenger door connections** with the cowl trim hidden. Follow the door harness to the body, then use the individual terminal views. The gray TPWS antenna line bypasses the larger plug on both sides. The fixed bundles up to the hinge boots share the viewer’s **Dash wire** selection. Toyota lists the front door harnesses separately. Confirm the letters and their case on InpaneL-W1 and InpaneL-W2.

| U.S. truck | Door to dash | Directly to cowl block | Antenna | Door controls |
| --- | --- | --- | --- | --- |
| Driver | IC2, 20 positions. Lowercase Ic2 is a different pair in the dash. | 2I and 2J | Ii1 to T30 | P12 master switch |
| Passenger | IY2, 20 positions | 3I and 3J | Ij1 to T31 | P18 window and D20 lock switches |

The displayed tails show selected conductors. On PW sheets 1 to 4, the left and right front window feeds use 2I-7 and 3I-2, both L. The body network goes through IC2-11 B and IY2-11 W. On AS-NS sheets 3 to 4, the front speakers use IC2-1 V and IC2-2 P on the left, IY2-1 L and IY2-2 LG on the right. Read switch and lamp cavities from IL sheets 2 to 5. D10 through D13 are the lamps on the moving doors. D14 through D17 are the switches at the body openings.

The **door lock wiring** views show the short latch harnesses on BodyL-G and their separate eight-position connections on BodyL-W1. Select **Front door wire** for both harness sections. DLC sheet 5 gives the following assignments.

| Short harness | Motor leads | Unlock detection |
| --- | --- | --- |
| Driver | BS1-3 V to D21-2 and BS1-2 L-B to D21-3 | BS1-4 W-B to D21-1 and BS1-8 L-B to D21-4 |
| Passenger | BT1-3 V to D22-2 and BT1-2 L-B to D22-3 | BT1-4 W-B to D22-1 and BT1-8 L-O to D22-4 |

**Two left latch leads are L-B.** Identify them by cavity. One runs the motor and one reports the latch state. The D18 and D19 key cylinder switches branch off upstream of the latch harnesses. Housing shapes, clip sites and orientation on the truck are approximate.

## Climate control

- **At the front blower**, AC-FRO sheet 7 and RM0000018NI000X figure 0 identify vehicle connector B1 with six cavities. B1-1 is supply, B1-2 ground and B1-3 FRBLW. Do not apply battery voltage to FRBLW. The five-contact motor illustration in RM000001BCR000X labels supply at 3. The controller test in RM0000018NI000X figure 3 uses M+, M−, +B, SI and GND. Verify which interface is in front of you. The HTR relay uses a separate five-terminal socket.
- **Check the HTR contacts before testing.** On AC-FRO sheet 1, HTR contact 5 receives the L-B feed from F18-1, contact 4 connects to W-B ground and contact 3 feeds B1-1 via IG5-2. RM0000018SM000X §3 and its relay sketch give 3 to 5 closed at rest and 3 to 4 closed when the coil is powered. This conflicts with the switching expected from the wired contacts and the FRHR control table. Confirm the markings and applicable service data. Never jumper the socket. The MG CLT relay in RM0000018T1000X is built into the junction block.
- **For the compressor lock signal**, A5-1 passes through 6D-25 and 6B-10 to A47-21. A5-2 returns to ED on AC-FRO sheet 2 and GP sheet 5. The code 22 illustration in RM0000018N1000X labels it EC. Identify the physical ground first.
- **On the rear cooler**, the rear amplifier is on Floor No.2 wire. The roof control R8 and rear cabin sensor R34 connect directly to the amplifier. The A/C sub wire carries the branches at BW1 for the rear cooling unit. The EWD R34 label conflicts with R27 in the sensor article RM0000018MW000X. Confirm the connector drawing against AC-REA. R8 harness numbering can differ from the panel bench view.
- **On the rear heater**, the R-W lead from A32-15 to R25-3 crosses BL4-1 and BD3-19. R22-2 reaches R25-4 via J22-F. Use J25 group C for the illustrated navigation return and J23 group C for the alternative. R26 senses heater inlet temperature. The RM0000018NR000X table gives 1.5 to 1.9 V at 25 °C while the code 26 article RM000001CFH000X gives 1.8 to 2.2 V. The article heading also misidentifies that circuit. Check the isolated sensor as directed before drawing conclusions.

## Overhead lights, moon roof and rear quarter windows

Follow IL sheets 1 to 2. Roof No.1 reaches the overhead junction O5, front map lamps F11 and BR1. The roof harness on the other side of BR1 is **Roof No.3**. It serves the center room and personal lamp F10 and the cargo lamp R27. RM000001CM4000X steps 33 to 35 show the lens access points and the overhead console bolt. Each room lamp has four screws behind the lens. The front map lamp is a different assembly.

- Roof No.1 also reaches the sliding roof drive M2 and control M3 on MR. Check the actual switch before ordering, as the U.S. catalog changes in October 2005. For drive removal, RM000001BG6001X requires the roof fully closed and gives the cam timing marks. Follow the full headlining and isolation sequence.
- At the left-hand-drive overhead console check the garage door transmitter on GDO, mirror I22 on AGRM and the microphone circuit on NS sheets 2 and 5. The microphone leads and shield meet the dash harness through IE2. Check for a phone adapter or relocated microphone before comparing wires with the original harness.
- The rear vent window motors use different routes. On PRQW, **P10 left** connects by BP4 and Pillar No.1. **P11 right** connects by BI1 and Roof No.2. See RM00000195D001X for the lock, motor and glass attachments. Protect the antenna lead where fitted.

## Console and instrument panel

The original navigation console has the D26 six-disc changer. AS-NS shows D26 on the dash harness and R39 on the rear console harness through IP3. The center power outlet P5 shares IP3 per POS. The navigation map drive is under the right front seat and has its own GPS antenna lead from above the left instrument cluster.

The two sensors near the windshield serve different systems. A18 at the left provides the climate-control solar signal. A31 at the right controls automatic lighting. On ALC, A31-3 red, A31-4 yellow and A31-6 brown pass through IM2 cavities 1, 2 and 3 respectively. The section between IM2 and IU3 uses sky blue for all three. The original colors resume at IU3-18, IU3-17 and IU3-16 respectively. RM000001AFB000X step 1 distinguishes a disconnected harness test from a connected measurement. Select **A31 automatic lights and the AUTO switch** under climate control for the comparison with A18. Check the connector state and specified lighting condition before interpreting a reading. The AUTO position of C16 uses terminal 12 through II5-1 and the return at terminal 16 through II3-3. Avoid adjacent SRS connectors.

## Seats and column

The early SRS wiring and RM000000XF9008X identify three plugs at the center airbag sensor. C25 connects to Floor No.1 wire, C26 to Dash wire and C27 to Floor No.2 wire. The model groups the wrapped runs by location. Keep clear of all restraint circuits. Follow RM0000019Z6000X for front seat removal, including isolating battery negative and waiting at least 90 seconds before touching the seat connections.

Use PST, SH, ILL and the dated SBW branches. On the early passenger seat, BO3-10 supplies the switches and BO3-8 is the return. For the left seat, PST sheet 1 prints BM3-3 for the Y-R feed but overall diagram 24 prints BM3-10. **Do not probe or repin that cavity on the basis of either illustration alone.** Confirm the fitted connector and switch terminals. Power can remain available with the key out.

The heater-switch illumination return at S3-2 and S4-2 changes W-G to SB at IU1-13, goes through J6 group A and changes to W-R at IF2-8. Follow PTPT sheet 1 at the tilt motor. At II3-16, -17 and -18 the T8 leads change R to P, W to L and G to Y respectively. The Y section reaches the shield junction. The dashed connection to T9-5 has no independent insulation color on the sheet. The ECU table RM0000018A5000X and the motor drawing use different color descriptions. Verify the terminal and shield before testing. Allow for steering column movement with the ignition off.

The column's II3 and II5 go to the dash harness. IH2 goes to the instrument panel integration wire. Steering sensor C17 has different leads through II3 and IH2 on ABS sheet 6. **II4 is a separate restraint connector.** SRS-BE sheet 2 shows the spiral cable branch. The plug model is for identification only. Do not jumper or probe these terminals.

### Geometry checks for maintainers

After syncing the harness data, run `python src/tools/check_dash_leads.py`. It uses NumPy to sample nine named harness groups every 2 mm or less along the modeled centerlines. It compares different groups, allowing 20 mm at a shared endpoint. The output reports the two branches, coordinates and clearance in millimeters. The check excludes connectors, exposed tails, moving parts and other vehicle geometry. `node src/tests/wire_routes.cjs` separately exercises the viewer's circuit paths and selected lead meshes.


## Door inputs and receiver

Select **Body and door locks** for four circuit views. The driver and passenger courtesy inputs are separate. Both rear switches share a signal, so operate them separately with the opposite door closed. The 2006 rear switch bench chart RM000001AFU000X shows two terminals with conflicting conditions. Follow the Data List check in RM0000018AV000X. For D27 see the [left pillar photograph on IH8MUD](https://forum.ih8mud.com/threads/wireless-door-lock-ecu-location-resolved.1131817/). The D27-5 supply test in RM000001DOH000X conflicts with the power feed on the wiring diagram. Leave that voltage test on hold.

The harness visualization includes 608 branches. The tilt ECU spur intersects the cowl trim in the model. Closely spaced leads may overlap at shared junctions. Use the wiring book for circuit identity and the truck for routing, clip placement and clearances.
