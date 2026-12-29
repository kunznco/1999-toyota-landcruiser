# Ignition and engine control

The engine control module (ECM) uses speed, position, temperature and air signals to control fuel, ignition and throttle angle. Each cylinder has its own coil and spark plug. Cylinder 1 is at the front of the driver’s bank.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

## Where the values come from

Sources and limits
U.S. 2006 VVT-i engine. Toyota NCF275U p. 42 gives the firing order. Wiring manual EM0011U, Ignition sheets 1 to 2 and Engine Control sheets 6 to 9, identifies the two shared IGF groups and the IG2 feeds. The moving dots show firing sequence only. One side of the 3D model selects four coils as a group.
The 2006 Land Cruiser Scheduled Maintenance Guide lists plug replacement at 120,000 miles or 144 months. The 2006 owner’s manual pp. 231 and 341 calls for iridium and no gap adjustment. Use the explicit new and used limits in the ignition inspection. For coil bolts use inch-pounds as printed in the installation procedure.
The ignition overview gives incompatible spark-test duration and pickup readings. The P0300 procedure independently confirms a two-second maximum. Use the specific NE, VVT and powered G2 tests and the cranking-hold warning on p. 252 of the owner’s manual. Check the VVT-i, cooling, air injection, exhaust, fuel and starting views for related codes.
Toyota EG052-06 calls P1340 Bank 1 Sensor 1. The 2006 diagnostic title calls it Sensor 2. Identify the powered C31 by the G2 circuit and LH pulley location. Use EM0011U Engine Control sheets 7, 9 and 10 to distinguish C3, C31, C34 and C35. A 2006 LX470 owner on IH8MUD traced P0345 to a loose RH VVT pickup plug after replacing the front sensor. That example illustrates why connector identification matters.
P0500 has a source conflict. Toyota EM0011U, ECT sheets 5 to 6, shows the speedometer sender V2 and combination meter on this U.S. truck. The diagnostic introduction describes a skid ECU source. Both agree on the meter-to-ECM SPD line.
Verify replacement fitment by VIN. Catalog cross-checks include the crank pickup , cam and VVT sensors , knock sensor , airflow meter and coils and plugs .
Early production DTC index and fail-safe chart · RM000000SXM005X, RM000000SXT007X
Spark plugs, coils, spark limits and service data · RM0000017P7001X, RM0000017P6001X, RM0000017P3001X, RM0000019ZO000X, RM0000019ZP000X, RM000001EXY000X, RM0000019V3000X
Power, ECM terminals, MIL and starter hold · RM000000SXP005X, RM000000TMR007X, RM000001D6V000X, RM000000TMT008X, RM000000WRO004X
Cylinder misfire and ignition feedback · RM000000TL0006X, RM000000TCY005X
Crank, VVT, cam and knock tests · RM0000019J3000X, RM0000017FS001X, RM000000TCW00GX, RM000000YE1005X, RM000000TMH005X, RM000000SVT007X, RM0000017G5001X, RM0000017G4001X
Airflow and intake temperature · RM000000YDP008X, RM000000UBW004X, RM000000UBX008X, RM0000017FG001X
Throttle, pedal and idle control · RM000000UII008X, RM000000UIH006X, RM000000T8M00HX, RM000000PFU00GX, RM000000PFV00HX, RM000000PFW00HX, RM000000PFX00HX, RM000000PFY00DX, RM000000PFZ00DX, RM0000017G0001X
Sensor heaters, air-fuel sensors and catalysts · RM000000WC100EX, RM000000PFA00EX, RM000000WBY00BX, RM000000WC400FX, RM000000XOK00FX, RM000000WC200EX, RM000000WC000CX
Speed, stop switch, memory and actuator supply · RM000000O66004X, RM000001ACC000X, RM000000T8O008X, RM000000T8P00HX, RM000002KQO02DX, RM000002I3S036X, RM000002I3T019X, RM000000TA000DX, RM000000TA1007X, RM000002I3U02UX

## Operation

**Ignition on**  
The ignition switch wakes the ECM. MREL closes the EFI relay for the main ECM feeds. IG2 supplies the coils and injectors. Look for a check-engine lamp test and check the MIL and power circuits if it stays dark.

**Starting**  
The ECM receives the start request. With the neutral-start circuit closed in P or N, the starter turns the engine. The ECM uses crank angle NE and cam signal G2 for timing. Releasing the key to ON can leave the starter engaged.

**Idle, warm**  
At warm idle, the upstream air-fuel sensors guide mixture correction. Downstream heated oxygen sensors help the ECM monitor the converters. Purge runs only under suitable conditions.

**You press the pedal**  
Two pedal signals request torque. The ECM powers a motor to move the throttle and compares both position signals. If combustion knock is detected, it retards ignition timing.

**Throttle fault**  
For the ETCS faults in Toyota’s fail-safe chart the ECM cuts motor current. A spring returns the plate to about 7°. Fuel cut and ignition timing limit output. Pedal sensor failures have separate responses. Stop safely and diagnose before driving.

## Checks, limits and tables

Ignition and sensor checks
Check | 2006 U.S. reference
Cylinders, front to rear | Left 1, 3, 5, 7 · Right 2, 4, 6, 8
Firing order | 1, 8, 4, 3, 6, 5, 7, 2
Iridium plugs, eight | DENSO SK20R11 or NGK IFR6A11
U.S. replacement interval | 120,000 miles or 144 months, whichever comes first
New gap | 1.0 to 1.1 mm (0.039 to 0.043 in) · Nominal 1.1 mm
Used gap limit | 1.3 mm (0.051 in) maximum. Do not regap.
Spark plug to ground | At least 10 MΩ with a plug insulation tester on a removed plug
Plug, 16 mm socket | 17.5 N·m (13 ft·lbf)
Coil bolt | 7.5 N·m (66 in·lbf)
IGF1 shared feedback | Cylinders 1, 4, 6, 7 · E5-24
IGF2 shared feedback | Cylinders 2, 3, 5, 8 · E5-25
Crank pickup NE, cold / hot | 1,630 to 2,740 Ω / 2,065 to 3,225 Ω
VVT pickups VV1, VV2, cold / hot | 835 to 1,400 Ω / 1,060 to 1,645 Ω
Cam sensor G2, powered | C31-3 to ground, unplugged harness with key ON · 4.5 to 5.0 V
Knock sensor | 120 to 280 kΩ at 20 °C (68 °F)
Air meter, THA 4 to E2 5 | 2.19 to 2.67 kΩ at 20 °C (68 °F)
Throttle motor 2 to 1 | 0.3 to 100 Ω at 20 °C (68 °F)
Throttle VC 5 to E2 3 | 1.2 to 3.2 kΩ at 20 °C (68 °F)
Upstream air-fuel heater 1 to 2 | 1.8 to 3.4 Ω at 20 °C (68 °F)
Downstream oxygen heater 1 to 2 | 11 to 16 Ω at 20 °C (68 °F)
Measure resistance only on isolated components with power off. Cold and hot refer to pickup temperature, about −10 to 50 °C and 50 to 100 °C. Test the powered cam sensor by its supply and waveform. Keep fingers out of the electronic throttle, including after key-off.
Hard to restart when hot
Save codes and freeze frames. Toyota EG052-06 covers P0335 or P1340 with hot restart difficulty. It identifies the single powered C31 sensor at the LH timing cover. If a code repeats after clearing and the hot no-start cannot be duplicated, compare the G2 waveform with the P1340 trace before replacing the sensor. See “Replace the camshaft position sensor”.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Replace the spark plugs

**A · 2006 U.S. Toyota reference**

RM0010U · Coil and plug service with the U.S. maintenance schedule

Replace at 120,000 miles or 144 months, whichever comes first. Use iridium plugs with dry threads. Never adjust the gap or wire-brush the tips.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

Ignition inspection §§1 to 2 and both coil articles. Access torques from OCV installation. Owner’s manual pp. 231, 311, 341. Schedule sheet 24, footnote 6.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Park in P with the parking brake set and let both aluminum heads cool completely. Gather eight matching iridium plugs and a torque wrench suitable for low settings. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Pages 231, 310 to 311 and 341 · iridium, no gap adjustment, hot parts and plug selection
2. Save codes, freeze-frame data and settings. Switch the ignition and lights off. Disconnect and isolate the negative battery cable, then wait at least 90 seconds for the SRS reserve power to discharge. · RM0000017P6001X Step 1 and caution · isolate and wait at least 90 seconds
3. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a) · cover fasteners
4. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Step 3(a) to (c) · hoses, bolts and clamps
5. Release both engine wire clamps from the left cylinder head cover. Label each coil and connector by cylinder. Pull connectors by the housing after releasing the latch. · RM0000017P6001X Step 4(a) · two LH wire clamps
6. Disconnect all eight coil plugs. Remove the single bolt from each coil. Lift each coil straight out and keep them in cylinder order. Replace any struck or dropped coil. · RM0000017P6001X Step 5(a) to (b) · dropped coil notice in RM0000017P7001X step 1(b)
7. Protect the open intake. Inspect the plug wells for oil and water. Clear all debris before loosening a plug. If a well is wet, find and address the source. · [DENSO-plugs](<https://am.denso.com/plug-global/precaution/>) Spark plug installation · keeping debris out of the cylinder
8. Use a 16 mm spark plug socket and extension. Remove each plug squarely, protecting the porcelain and stopping if it binds. Keep debris out of each open cylinder. · RM0000017P7001X Step 1(b)(2) and tool in step 1(d)
9. Compare the plugs by cylinder for fouling, cracks and damage. Replace a damaged plug or any used plug wider than 1.3 mm (0.051 in). Investigate recurring fouling before installing new parts. · RM0000017P7001X Step 2(c) to (d) · damage and used plug limit
10. Use DENSO SK20R11 or NGK IFR6A11. The new gap is 1.0 to 1.1 mm (0.039 to 0.043 in). Replace an out-of-range plug. Do not bend, file or brush the electrodes. Keep the threads dry and free of anti-seize. · RM0000017P7001X Step 2(c) to (d) · specified plugs and new gap
11. Start each plug straight by hand in the clean, cool head. Stop at any resistance and check the threads. Seat with a 16 mm plug socket and tighten to 17.5 N·m (13 ft·lbf). · RM0000017P7001X Step 1(d) · 16 mm wrench and spark plug torque
12. Check the boots for damage and seat each coil fully. Tighten its bolt to 7.5 N·m (66 in·lbf) and lock the connector. · RM0000017P3001X Step 1(a) to (b) · bolt torque and connector
13. Check all coil plugs are locked. Refit both wire clamps to the left head cover. Route the harness clear of hot or moving parts. · RM0000017P3001X Step 2(a) · two LH wire clamps
14. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Step 3(a) to (b) · clamps, mounting bolts and hoses
15. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). · RM0000017FJ001X Step 4(a) · cover nuts and bolts
16. With the ignition off, reconnect the negative battery cable. Perform the applicable initialization checks, restore settings and check warning lights. · RM0000017P3001X Steps 5 to 6 · reconnect and initialize
17. Before starting, count tools and covers and check the intake and wiring. Run only with effective exhaust extraction or outdoors. Check for an even idle, warning lights and returning codes. Shut off for rough running or a flashing check-engine light. · RM000000TL0006X Misfire description and confirmation pattern · monitor the idle

#### Scope and references

Checked the U.S. 2006 interval against the dated guide. Toyota gives a nominal 1.1 mm in the owner’s manual and a 1.0 to 1.1 mm new range in the inspection. The used limit is 1.3 mm. The coil bolt takes 66 inch-pounds.

- RM0000017P6001X · Ignition Coil • Removal
- RM0000017P3001X · Ignition Coil • Installation
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000017P7001X · Ignition System • ON-Vehicle Inspection
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000019ZO000X · 2UZ-FE Ignition • Service Data
- RM0000019ZP000X · 2UZ-FE Ignition • Torque Specifications
- RM000000TL0006X · SFI System • P0300-P0308
- SMG06-24 · 2006 Land Cruiser Scheduled Maintenance Guide • sheet 24 • 120,000 miles / 144 months
- [DENSO-plugs](<https://am.denso.com/plug-global/precaution/>) · DENSO • Spark plug installation precautions
- [NGK-plugs](<https://ngksparkplugs.com/en/resources/5-things-you-should-know-about-spark-plugs>) · NGK • Spark plug installation and threads
- [MUD-plugs](<https://forum.ih8mud.com/threads/when-to-change-spark-plugs.915754/>) · IH8MUD • Owner reports and the conflicting spark plug intervals
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear

### Test for a spark

**A · 2006 U.S. Toyota reference**

RM0010U · Grounded spark check and P0351 to P0358 diagnosis

Trained shop test. Secure a ground fixture, disable all eight injectors and control the key manually. Turn OFF within two seconds. Releasing to ON can leave the starter engaged.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

P0300 to P0308 steps 7 and 9, ignition §1, P0351 to P0358 steps 1 to 8, crank-hold circuit and owner’s manual p. 252.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Review all codes and freeze frames first. Use the relevant diagnostic branch. For an active fuel leak, fuel vapor, a flooded cylinder or damaged high-voltage insulation, stop. Never perform this test near a fuel-system repair. · RM0000017P7001X Step 1(a) and notice · read codes first
2. Work with a trained helper at the key. Outdoors or under effective extraction, chock the wheels, apply the parking brake and select P. Let the engine cool. If you cannot ground the plug securely and stop cranking within two seconds, do not test. · RM000000TL0006X Steps 7(c) to (d) and 9(b) · two-second maximum
3. Save codes, freeze-frame data and settings. Switch the ignition and lights off. Disconnect and isolate the negative battery cable, then wait at least 90 seconds for the SRS reserve power to discharge. · RM0000017P6001X Step 1 and caution · isolate and wait at least 90 seconds
4. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a) · cover fasteners
5. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Step 3(a) to (c) · hoses, bolts and clamps
6. Release both engine wire clamps from the left cylinder head cover. Label each coil and connector by cylinder. Pull connectors by the housing after releasing the latch. · RM0000017P6001X Step 4(a) · two LH wire clamps
7. Disconnect all eight fuel injector connectors. Count four per bank and secure the harness clear. Leave the fuel lines sealed. Do not rely on the fuel pump relay to disable injection. · RM0000017P7001X Step 1(b)(4) · all eight injector connectors
8. Unlock and disconnect the suspect coil. Remove its bolt and lift out the coil. Clean the well and remove the plug with a 16 mm socket. Check the electrodes, boot, insulator and connector. Keep all other coils installed. · RM0000017P7001X Steps 1(b)(1) to (2) and 2(c) to (d) · coil and plug
9. Seat the plug in its coil and lock the coil connector. Use an insulated fixture to secure the threaded metal shell to a clean engine ground on the head cover, away from the open cylinder and vapors. Never hold either part while energized. · RM000000TL0006X Steps 7(b) to (c) and 9(b)(1) to (3) · fixture and ground
10. Confirm all eight injectors remain unplugged, all grounds are sound and no loose object can enter the intake. Remove temporary intake covers and fit the intake connector and hoses before cranking. Keep everyone clear of the fan, belts and test leads. · RM000000TL0006X Steps 7(a) to (c) and 9(b) caution · pre-crank checks
11. With the key off reconnect the negative cable. From a safe position watch the gap as the helper cranks. Turn the key fully OFF within two seconds. The cranking hold can continue after key release. Never touch the assembly while powered. · RM000000TL0006X Steps 7(d) and 9(b) notice · two-second maximum
12. With the key off, disconnect the negative cable again and wait at least 90 seconds before moving parts. A spark in air confirms discharge only under these test conditions. With a misfire and spark present, proceed to compression and injector checks. · RM000000TL0006X Steps 7 to 8 and 10 · spark present branch
13. For no spark, first confirm the fixture and connector. Repeat the same isolated setup with a known-good plug, then a known-good coil as directed. Keep all eight injectors unplugged for every spark test. Observe the two-second limit on each attempt. · RM000000TL0006X Step 9 · known-good plug, then RM0000017P7001X step 1(c)(2)
14. If spark is still absent, follow P0351 to P0358 in Wiring. For the supply check disconnect all eight coil plugs with power isolated. With power restored and ignition ON, each harness terminal 1 to body ground should read 9 to 14 V. Switch off after testing. · RM000000TCY005X Step 7(a) to (d) · coil power at I1 to I8 terminal 1
15. Isolate power as before when changing connections. Check terminal 4 grounds and follow Toyota’s connected and disconnected IGT and IGF tests. While a plug is out, keep the fixture grounded and all injectors unplugged. Limit each crank to two seconds. If all cylinders are affected, check ECM power and scan RPM. · RM000000TCY005X Steps 2 to 6 · IGF and IGT tests · grounds in IS sheets 1 to 2
16. Switch off, isolate the negative cable and wait at least 90 seconds. Remove the test fixture. For access, disconnect the intake connector as before and protect openings. Account for all test leads and tools. · RM0000017FM001X Steps 1 and 3 · isolation and intake access
17. Start each plug straight by hand in the clean, cool head. Stop at any resistance and check the threads. Seat with a 16 mm plug socket and tighten to 17.5 N·m (13 ft·lbf). · RM0000017P7001X Step 1(d) · 16 mm wrench and spark plug torque
18. Check the boots for damage and seat each coil fully. Tighten its bolt to 7.5 N·m (66 in·lbf) and lock the connector. · RM0000017P3001X Step 1(a) to (b) · bolt torque and connector
19. Reconnect every injector and confirm that all eight injector latches and all eight coil latches hold. Ensure harnesses are in their clips. · RM0000018R8000X Step 1(l) · reconnect all eight injector connectors
20. Check all coil plugs are locked. Refit both wire clamps to the left head cover. Route the harness clear of hot or moving parts. · RM0000017P3001X Step 2(a) · two LH wire clamps
21. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Step 3(a) to (b) · clamps, mounting bolts and hoses
22. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). · RM0000017FJ001X Step 4(a) · cover nuts and bolts
23. With the ignition off, reconnect the negative battery cable. Perform the applicable initialization checks, restore settings and check warning lights. · RM0000017P3001X Steps 5 to 6 · reconnect and initialize
24. Record any test-induced codes and clear them only after restoring the circuits. Perform initialization and a controlled restart. Check for returning codes and misfire counts. Shut down for abnormal operation. · RM000000PDK00EX Steps 1 and 2 · record, clear and recheck DTCs

#### Scope and references

The ignition text gives conflicting cranking times. Its two-second limit agrees with both misfire spark tests, so the longer statement was rejected. Sensor values follow the individual DTC and inspection articles.

- RM000000TL0006X · SFI System • P0300-P0308
- RM0000017P7001X · Ignition System • ON-Vehicle Inspection
- RM000000TCY005X · SFI System • P0351-P0358
- RM000000TCW00GX · SFI System • P0335,P0339
- RM0000017FS001X · Crankshaft Position Sensor • Inspection
- RM000000YE1005X · SFI System • P0340,P0341,P0345,P0346
- RM000000TMH005X · SFI System • P1340,P1341
- RM000000SXP005X · SFI System • Terminals OF ECM
- RM000000WRO004X · SFI System • Cranking Holding Function Circuit
- RM0000017P6001X · Ignition Coil • Removal
- RM0000017P3001X · Ignition Coil • Installation
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- RM0000018R8000X · Fuel Injector • Installation
- EW-IS · EM0011U • Ignition (IS), sheets 1 to 2

### Find a misfire

**A · 2006 U.S. Toyota reference**

RM0010U · SFI misfire decision tree

A flashing check-engine light warns of catalyst damage. Get to safety and shut down. Never perform cylinder fuel cut while moving.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

P0300 to P0308 steps 1 to 18 and Confirmation Driving Pattern. Use the linked inspection procedures for setup and safety.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. If the check-engine light flashes or the engine shakes severely, stop safely, shut down and arrange service. Continued running can overheat the catalysts. Avoid parking over dry grass or other combustible material. · RM000000TL0006X Description and monitor strategy · flashing MIL
2. Record codes, pending codes, freeze frames and misfire counters before clearing anything. Diagnose codes outside P0300 to P0308 first. P0300 can be the only code at high speed even for a single cylinder. · RM000000TL0006X Inspection hints and step 1 · other codes first
3. Record MISFIRE RPM, MISFIRE LOAD, temperature and run time. Below 75 °C (167 °F) or within 120 seconds of startup, the fault may be cold-only. Check the PCV hose for damage or disconnection. · RM000000TL0006X Steps 2 to 3 and step 4 hints · freeze frame and ventilation hose
4. From front to rear, the driver’s side is Bank 1 with cylinders 1, 3, 5, 7. The passenger side is Bank 2 with 2, 4, 6, 8. P0301 to P0308 indicate the cylinder, independently of the firing order. · EW-2UZFEL-P2 Sheet 1 · coil locations I1 to I8 from the front
5. With a Toyota-capable tester clear recorded codes as directed. With ventilation, wheels chocked, brakes applied and the vehicle in P, examine each cylinder count at idle. Stop for a flashing light or severe misfire. Skip driving if the fault is already present. · RM000000TL0006X Step 4(c) to (f) · idle counts and confirmation pattern
6. For an intermittent fault use the cited professional confirmation procedure. A shift to D or a load test needs a controlled area, a driver at the controls and a second operator or unattended logging. Never watch a scanner while driving. MISFIRE MARGIN above 30% is generally normal. · RM000000TL0006X Step 4(f) to (h) and hints · intermittent miss
7. Branch on the counts. For one or two affected cylinders, continue with the stationary test. With three or more, skip to the shared checks for intake leakage and timing. Without counts, reproduce the recorded operating conditions only if safe. · RM000000TL0006X Step 4 result table · branches A and B
8. Stationary test only. In P at idle, a trained operator can briefly command FUEL CUT for the high-count cylinder. Similar counts suggest a persistent misfire. A rise during cut suggests an intermittent miss. End the command immediately. For intermittent misses Toyota proceeds to injector inspection. · RM000000TL0006X Step 5(a) to (e), table and notice · stationary fuel cut
9. Persistent miss. Switch off, isolate power, wait 90 seconds and let the heads cool. Use the plug removal procedure. Inspect for carbon, cracks and a used gap outside 1.0 to 1.3 mm. Replace a defective plug and retest. Do not regap. · RM000000TL0006X Step 6(a) to (d) · used gap and deposits
10. Follow “Test for a spark”. If absent, evaluate a known-good plug, coil, feed and its control circuit. If present, use “Measure the compression” in Engine. Diagnose mechanical leakage before continuing if pressure is low. · RM000000TL0006X Steps 7 to 9 · spark and compression branches
11. With normal compression, restore connectors before live checks. Use the cited terminal diagram and approved test leads. Key ON, engine stopped, expect 9 to 14 V on #10 through #80 relative to E01 (E5-7). A missing feed calls for wiring checks before replacing the injector. · RM000000TL0006X Steps 10 to 11 · injector drive voltage and wiring
12. Injector branch. Power off and connector removed, the winding is 13.4 to 14.2 Ω at 20 °C (68 °F). Resistance alone cannot confirm delivery. Have a fuel-injection shop assess volume, spray and leakage. See “Remove the injectors” for the published volume discrepancy. · RM000001EXY000X Injector resistance table · misfire step 12 for delivery
13. If the injector passes, follow Toyota’s cold clearance procedure on that cylinder. Intake is 0.15 to 0.25 mm and exhaust 0.25 to 0.35 mm. Correct mechanical faults before repeating the test. · RM000000SMC004X Step 13(a) to (c) · cold valve clearance
14. Shared checks. Inspect the duct, vacuum hoses and manifold for unmetered air. Verify mechanical timing by the service article with the timing belt installed. Stop if the crank and cam marks disagree. Do not rotate either cam independently. · RM000000TL0006X Steps 14 to 15 · vacuum leakage and timing marks
15. Check fuel pressure in Fuel and vapor. At cold soak, coolant temperature should match ambient. Warmed up, the diagnostic range is 75 to 95 °C (167 to 203 °F). Check the circuit and actual temperature if implausible. · RM000000TL0006X Steps 16 to 17 · fuel pressure and coolant temperature
16. Only if operation is safe, chock the wheels, apply both brakes and keep a driver at the controls. With the selector in N, A/C off and coolant at least 75 °C, read MAF. Expect 4 to 8 g/s at idle and 10 to 20 g/s at 2,500 rpm. Return to idle, then P. · RM000000TL0006X Step 18(d) to (e) · MAF conditions and readings
17. After repair, recheck cylinder counts and pending codes using the cited confirmation pattern. Save results before key-off or leaving Check Mode, which can erase data. Shut down and wait at least five seconds. Escalate any returning fault before normal use. · RM000000TL0006X Confirmation driving pattern · record results before key-off

#### Related repairs

- [Ignition and engine control](ign.md) · Replace the spark plugs
- [Ignition and engine control](ign.md) · Test for a spark
- [Engine, oil and timing belt](eng.md) · Measure the compression
- [Fuel and vapor](fue.md) · Measure the pressure

#### Scope and references

Replaced the coil-swap road test with freeze frames, cylinder counts and the two Toyota branches. Checked plug, compression, injector, valve, air, timing, pressure, coolant and MAF tests. The no-load MAF check has a specific selector position and temperature.

- RM000000TL0006X · SFI System • P0300-P0308
- RM000000PDK00EX · SFI System • DTC Check / Clear
- RM000000PDL00GX · SFI System • Check Mode Procedure
- RM000000SXS005X · SFI System • Data List / Active Test
- RM000000TCY005X · SFI System • P0351-P0358
- RM0000017P7001X · Ignition System • ON-Vehicle Inspection
- RM0000013K8001X · Engine • ON-Vehicle Inspection
- RM000000SMC004X · Valve Clearance • Adjustment
- RM000001F95000X · 2UZ-FE Engine Mechanical • Service Data
- RM000001EXY000X · 2UZ-FE Fuel • Service Data
- RM0000018R6000X · Fuel System • Precaution
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018R9000X · Fuel Injector • Inspection
- RM000000SXP005X · SFI System • Terminals OF ECM
- RM000000TMR007X · SFI System • ECM Power Source Circuit
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UO000X · Repair Instruction • Precaution
- EW-2UZFEL-P2 · EM0011U • Engine compartment positions (2UZFEL-P2)

### Replace the camshaft position sensor

**A · 2006 U.S. Toyota reference**

RM0010U · C31 at the LH cam pulley and Toyota EG052-06

Confirm the code, restart history and G2 circuit. Allow the engine and radiator to cool fully. Protect the belt from coolant. Never run the engine with the timing covers off.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

EG052-06 pp. 1 to 3. C31 removal §§1 to 7 and installation §§1 to 9. Timing §§18 to 19 and §§9 to 10. Coolant §§1 to 3. Cooling system §1.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Record all current and pending codes and freeze frames. Ask whether the engine is hard to restart after a hot shutdown. This job is for the powered C31 cam sensor, with its own lead through the driver-side No.3 cover. · EG052-06 Page 3, steps 1 to 2 · DTCs and hot restart history
2. Identify the signal before buying parts. P1340 and P1341 refer to C31. P0340 or P0341 concerns the LH VVT pickup C34. P0345 or P0346 concerns RH C35. Check the matching plug and latch before replacing a sensor. · EW-2UZFEL-P1 Sheet 1 · C31, C34 and C35 positions
3. Toyota EG052-06 applies to 2005 to 06 Land Cruisers. With P0335 or P1340 and a reported hot restart problem, Toyota directs replacement of C31. P0335 alone does not establish a failed crank pickup. · EG052-06 Page 1 and page 3, steps 2 to 3 · C31 replacement branch
4. If a code repeats after clearing but the hot no-start cannot be reproduced, the bulletin calls for a scope check against the P1340 trace. In this branch replace C31 only if the signal differs. Refer unsafe or intermittent operation to a shop. · EG052-06 Page 3, step 2 hint · repeat code without a hot no-start
5. For normal P1340/P1341 diagnosis use Wiring. With the key OFF, unplug C31. Switch ON and check harness VC at terminal 3 to body ground, 4.5 to 5.0 V. Switch OFF to reconnect. A trained technician can compare G2 at ECM E7-19 to E7-29 at idle using protected scope leads. Never resistance-test this powered sensor. · RM000000TMH005X Steps 1(a) to (d) and 2(a)(1) · supply and G2 trace
6. If the supply, waveform or installation is suspect, follow the cited circuit checks and inspect the LH timing pulley signal teeth as directed before choosing parts. Do not turn the engine with the starter for a visual inspection. · RM000000TMH005X Steps 3 to 5 · wiring, installation and LH signal teeth
7. For access below, unload the vehicle on firm level ground, chock the wheels and turn height control off if fitted. Use Toyota’s lifting and support procedure, including the parking brake and transmission instructions for your lifting method. Never rely on a jack or AHC for support. · RM0000018UP000X Steps 1 to 3 · loading, lift, jack and support points
8. Switch off the ignition and lights. Disconnect and isolate the negative battery cable. Wait at least 90 seconds for the SRS reserve power to discharge. · RM0000017FQ001X Step 1 and caution · disconnect and wait at least 90 seconds
9. Let the engine and radiator cool completely. With eye protection and a catch pan in place, remove the radiator cap only when cold and unpressurized. Loosen the radiator drain and both block plugs. Leave the larger block fittings installed. Contain all coolant away from people and animals. · RM000001A4O000X Step 1(a) to (b) and caution · cold cap and three drains
10. Close the radiator drain by hand. Tighten each block drain plug to 12.7 N·m (9 ft·lbf). Clean up spills and keep coolant off both belts. · RM000001A4O000X Step 2(a) to (b) · radiator and block plugs
11. Remove two nuts and two bolts. Lift the V-bank cover off. · RM0000017FM001X Step 2(a) · V-bank cover
12. Mark and disconnect all three hoses at the intake air connector. Remove the two bolts and loosen both clamp bolts. Lift the duct clear and cover both openings against dirt. · RM0000017FM001X Step 3(a) to (c) · hoses, bolts and clamps
13. Mark the spring clamp position. Disconnect the upper No.1 radiator hose for access. Catch residual coolant and keep the hose clear of the timing cover. · RM000000V2L003X Step 4(a) · No.1 radiator hose
14. Inspect the oil cooler pipe at the LH cover. If it retains or obstructs the cover, follow timing removal step 18. Remove its cap nut and bolt, then free the pipe and its three bypass hose connections as shown. Mark each hose first. Do not strain the pipe or pull against a fastener. · RM000000SLE004X Step 18(a) to (c) · pipe attachment and three hoses
15. Release both engine harness clips on the LH cover. Unlock C31 and pull the housings apart. Release the sensor lead from its own clip and work its grommet out of the cover without damaging the wire. · RM000000SLE004X Step 19(a) to (d) · two wire clamps, C31, lead and grommet
16. Remove the four LH cover bolts. Release the cover from the timing plate and cam bearing cap. Undo the sensor-wire clip and connector holder and feed the plug through the opening. Remove the cover and account for the gasket. Leave the belt and pulley installed. · RM000000SLE004X Step 19(e) to (i) · four bolts, clamp, holder and cover
17. Remove the mounting bolt and the separate hex-base stud bolt. Carefully withdraw C31 together with the lead and grommet. Protect the belt and keep foreign material out of the drive. · RM0000017FQ001X Step 7(a) · sensor bolt and stud bolt
18. Compare the replacement lead and connector. Seat the sensor squarely at the LH cam pulley. Tighten its mounting bolt and stud bolt to 7.5 N·m (66 in·lbf) each. Keep the lead away from the rotating parts. · RM0000017FN001X Step 1(a) · both mounting torques
19. Fit the gasket to the LH cover. Feed the C31 lead through its hole without twisting it. Engage the cover on the plate and bearing cap. Make sure the lead is clear, then tighten the four bolts to 7.5 N·m each. · RM000000SLB004X Step 9(a) to (c) · gasket, lead and four cover bolts
20. Seat the grommet fully, fit the plug in its holder and reconnect C31. Clip its lead to the cover. Return the engine harness to both clamps. Check the lower branch to C3 for clearance from every belt and pulley. · RM000000SLB004X Step 9(d) to (h) · grommet, holder, plug and clamps
21. If the oil cooler pipe was freed, match all three bypass hose connections to timing installation step 10 and restore their clamps. Secure the pipe with its cap nut and bolt at 7.5 N·m each. · RM000000SLB004X Step 10(a) to (b) · three hoses, cap nut and bolt
22. Reconnect the upper radiator hose fully and return the spring clamp to its original seat behind the pipe bead. Inspect both ends. · RM000000V2H003X Step 7(a) · No.1 radiator hose
23. Remove the temporary intake covers. Seat the intake connector. Tighten the two mounting bolts and both clamp bolts to 5.0 N·m (44 in·lbf) and reconnect the three hoses. · RM0000017FJ001X Step 3(a) to (b) · intake connector
24. Install the V-bank cover with its two nuts and two bolts at 7.5 N·m (66 in·lbf). Recheck hose and wire routing, guards and tools. · RM0000017FJ001X Step 4(a) · V-bank cover
25. Clear the underside and lower the truck safely if raised. Keep the engine off. With the ignition off, reconnect the negative cable and complete the applicable Toyota initialization checks. Restore settings and check the warning lamps. Restore normal height control at ground level as applicable. Do not start until filled. · RM0000017FN001X Steps 6 to 7 · reconnect and initialize
26. Use “Change the coolant” in Cooling to complete the fill and bleed. Start by filling the cold radiator with Toyota Super Long Life Coolant or equivalent and bring the reservoir to FULL. Recheck hose fill while cold. Install the pressure cap before the warm-up. · RM000001A4O000X Step 2(c) to (f) · cold fill and pressure cap
27. Complete the MAX HOT bleed and ambient-temperature recheck in Cooling. Use exhaust extraction or work outdoors. Stay clear of the fan and belts. Stop for steam, leaks or high temperature. Never open a hot cap. Follow “Find a leak with pressure” to verify the repair. · RM000001A4O000X Steps 2(g) to (i) and 3 · bleed, cool, recheck and inspect for leaks
28. After safe operation and leak checks, clear recorded fault codes. For EG052-06, road-test for at least 10 minutes if safe, then scan for pending codes. Recheck hot starting and the cold coolant level. Investigate any recurrence before normal use. · EG052-06 Page 3, steps 4 to 5 · ten-minute drive and pending DTCs

#### Related repairs

- [Engine, oil and timing belt](eng.md) · Replace the timing belt

#### Scope and references

Verified the bulletin’s diagnostic branches, the linked LH four-bolt cover, two engine-wire clips, sensor holder, separate sensor lead, bolt and stud. The sensor article jumps directly to the LH cover. The full timing service separately releases the oil cooler pipe first. Inspect that attachment before moving the cover. The IH8MUD LX470 report concerns the separate VVT pickup and its plug.

- RM0000018KC000X · Camshaft Position Sensor • Components
- RM0000017FQ001X · Camshaft Position Sensor • Removal
- RM0000017FN001X · Camshaft Position Sensor • Installation
- EG052-06 · Toyota • EG052-06 • P0335/P1340 and intermittent hot restart difficulty • 2005 to 06 U.S. Land Cruiser • pp. 1 to 3
- RM000000TMH005X · SFI System • P1340,P1341
- RM000000TCW00GX · SFI System • P0335,P0339
- RM000000YE1005X · SFI System • P0340,P0341,P0345,P0346
- RM000000SXP005X · SFI System • Terminals OF ECM
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM000000V2L003X · Radiator • Removal
- RM000000V2H003X · Radiator • Installation
- RM000000SLE004X · Timing Belt • Removal
- RM000000SLB004X · Timing Belt • Installation
- RM000001A4O000X · Coolant • Replacement
- RM000000V1Q009X · Cooling System • ON-Vehicle Inspection
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-C35](<https://forum.ih8mud.com/threads/p0345-camshaft-position-sensor-a-circuit-bank-2.1344099/>) · IH8MUD • 2006 LX470 owner follow-up on P0345 and a loose bank 2 sensor plug
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- EW-2UZFEL-P1 · EM0011U • Engine compartment positions (2UZFEL-P1)

### Replace the crankshaft position sensor

**A · 2006 U.S. Toyota reference**

RM0010U · C3 crank pickup at the oil pump

Save codes first. A hot restart complaint with P0335 or P1340 can direct service to C31. Use the Toyota lift and support diagram before going underneath.

> High voltage and automatic cranking. Never hold a plug or coil during a spark test. Secure the ground, disconnect all eight injectors and turn the key OFF within two seconds. Shut down for a flashing check-engine light.

C3 removal §§1 to 3, inspection §1 and installation §§1 to 4. Timing removal §3 and installation §28. Oil pump plate 1. EG052-06 pp. 1 to 3.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Save codes and freeze frames, including engine speed. P0335 or P0339 can involve the C3 pickup, wiring or NE plate. Zero or unusually low scan RPM while the engine turns is a clue. Check for the EG052-06 hot restart case with P0335 or P1340 first. · RM000000TCW00GX Inspection procedure hints · ENGINE SPD and freeze frame
2. For access below, unload the vehicle on firm level ground, chock the wheels and turn height control off if fitted. Use Toyota’s lifting and support procedure, including the parking brake and transmission instructions for your lifting method. Never rely on a jack or AHC for support. · RM0000018UP000X Steps 1 to 3 · loading, lift, jack and support points
3. Switch off the ignition and lights. Disconnect and isolate the negative battery cable. Wait at least 90 seconds for the SRS reserve power to discharge. · RM0000017FU001X Step 1 and caution · disconnect and wait at least 90 seconds
4. Let the exhaust and engine cool. The front jacking point is on this cover. Confirm the truck rests on stands or a lift at Toyota’s specified points and the jack is clear before loosening the cover. Support the No.1 cover while removing its five bolts. Lower it with the small service covers attached. Confirm any nonstandard armor separately. · RM0000018UP000X Step 3(g) · front jack point, then RM000000SLE004X step 3(a)
5. Find the pickup on the oil pump next to the crank pulley. Trace its harness up the LH front of the engine. Check clips, chafing and connector damage. Release the C3 lock and unplug by the housing. · RM0000017FU001X Step 3(a) · unplug C3, shown on 2UZFEL-P1 sheet 1
6. With C3 disconnected, measure across the two sensor terminals. The cold winding at approximately −10 to 50 °C should read 1,630 to 2,740 Ω. The hot range at approximately 50 to 100 °C is 2,065 to 3,225 Ω. Replace an out-of-range pickup. · RM0000017FS001X Step 1(a) and notice · cold and hot resistance
7. If it passes, follow P0335/P0339 through the harness and installation checks. The signal pair is C3-1 to E7-21 and C3-2 to E7-20. Preserve polarity and shielding. Check for damage to the 34-tooth plate as directed. Opening the timing drive is a separate procedure. · RM000000TCW00GX Wiring diagram and steps 2 to 4 · NE pair, mounting and signal plate
8. If replacement is indicated, clean away debris. Remove the single retaining bolt and withdraw the sensor without levering against the pulley or dropping dirt into the opening. · RM0000017FU001X Step 3(b) · bolt and sensor
9. Check that the bore, mounting face and seal are clean and intact. Seat the pickup fully without forcing it. Tighten its one bolt to 6.5 N·m (57 in·lbf). · RM0000017FR001X Step 1(a) · retaining bolt torque
10. Lock the C3 plug. Return the branch to its retainers and verify clearance from the crank pulley, drive belt, adjacent pipes and sharp edges. · RM0000017FR001X Step 1(b) · reconnect C3
11. Support the No.1 main guard while starting its five original bolts by hand. Tighten all five to 29 N·m (21 ft·lbf) per the crank sensor and oil pump drawings. This value excludes the small access doors. · RM0000018KE000X Component drawing · five No.1 under-cover bolts
12. Remove tools and clear everyone from underneath. Lower the truck safely. With the ignition off, reconnect the negative cable and complete the applicable Toyota initialization checks. Restore settings and check the warning lamps. Restore height control at ground level as applicable. · RM0000017FR001X Steps 2 to 4 · guard, battery and initialization
13. Secure the truck in P with the parking brake applied. Start outdoors or with exhaust extraction. Check for normal scan RPM, warning lights and leaks. After recording results, clear codes as directed, confirm the repair and check pending codes. Follow the diagnostic tree for any recurrence. · RM000000PDK00EX Steps 1 and 2 · record, clear and recheck codes

#### Scope and references

Checked the two C3 coil-temperature ranges, E7 signal pair, 34-tooth rotor, single 6.5 N·m sensor bolt and five No.1 under-cover bolts. The main guard value is shown on the crankshaft sensor and oil pump component plates. The two small access doors have different fasteners.

- RM0000018KE000X · Crankshaft Position Sensor • Components
- RM0000017FU001X · Crankshaft Position Sensor • Removal
- RM0000017FS001X · Crankshaft Position Sensor • Inspection
- RM0000017FR001X · Crankshaft Position Sensor • Installation
- RM000000TCW00GX · SFI System • P0335,P0339
- RM000000TMH005X · SFI System • P1340,P1341
- RM000000SXP005X · SFI System • Terminals OF ECM
- EG052-06 · Toyota • EG052-06 • P0335/P1340 and intermittent hot restart difficulty • 2005 to 06 U.S. Land Cruiser • pp. 1 to 3
- RM000000SLE004X · Timing Belt • Removal
- RM000000SLB004X · Timing Belt • Installation
- RM000000PXQ002X · OIL Pump • Components
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- EW-2UZFEL-P1 · EM0011U • Engine compartment positions (2UZFEL-P1)

## Symptoms

### The engine turns but does not start

1. First check for leaks and the immobilizer indicator. Do not keep cranking. Record all codes and freeze frames.
2. Check for an ignition-on lamp test and ECM communication. If either is missing, follow ECM and MIL power checks.
3. For P0335 or P1340 with hot restart difficulty, check Toyota EG052-06 and the C31 procedure. Look for cranking RPM and inspect NE, G2 and VVT signals where indicated. Verify spark only with the safety setup in “Test for a spark”.
4. Check pump command and injector feed. A silent pump with the key ON alone does not diagnose failure. Do not open a pressurized line on an engine that cannot run to a stall.

### The idle is rough

1. A flashing check-engine light or severe shaking calls for immediate shutdown once safe. Check misfire counts and other codes first.
2. Follow “Find a misfire”. Inspect the PCV hose and duct, then take the branch for the counted cylinders.

### The idle goes up and down

1. Read P0505, mixture, throttle, temperature and airflow codes. Look for air leaks, contamination and poor electrical connections.
2. The electronic throttle controls idle. Keep hands clear and follow Toyota’s throttle procedure without forcing the plate.

### The engine has little power and the check light is on

1. Stop safely and read codes. Check electronic throttle, pedal, air injection and ignition fail-safe conditions. The vehicle can lose throttle response.
2. Check both signal channels and their supplies. Never force a powered throttle or substitute a motor supply.

### It uses too much fuel

1. Stop immediately for fuel odor or leakage. Otherwise compare both banks’ fuel trims and check coolant temperature before and after warm-up.
2. Inspect airflow, upstream A/F and downstream oxygen data. Check for intake or exhaust leaks before replacing a sensor.

### The engine knocks when you accelerate

1. Back off the accelerator and stop safely if knocking persists or temperature rises. Check oil level, coolant condition and the owner’s fuel recommendation.
2. P0327, P0328, P0332 and P0333 identify knock sensor circuit faults. Inspect wiring and the valley sub-harness. A knock code alone cannot diagnose combustion knock.

## Trouble codes

- **P0031** · Bank 1 (left) upstream A/F heater circuit low. Check the relay, feed, heater and control.
- **P0032** · Bank 1 (left) upstream A/F heater circuit high. Check for excess current or a short.
- **P0037** · Bank 1 (left) downstream oxygen heater circuit low. Check power, heater and control wiring.
- **P0038** · Bank 1 (left) downstream oxygen heater circuit high. Check for excess current or a short.
- **P0051** · Bank 2 (right) upstream A/F heater circuit low. Check the relay, feed, heater and control.
- **P0052** · Bank 2 (right) upstream A/F heater circuit high. Check for excess current or a short.
- **P0057** · Bank 2 (right) downstream oxygen heater circuit low. Check power, heater and control wiring.
- **P0058** · Bank 2 (right) downstream oxygen heater circuit high. Check for excess current or a short.
- **P0100** · Airflow meter circuit. Test its +B supply, E2G ground and VG signal.
- **P0101** · Airflow performance disagrees with engine conditions. Check ducting, restrictions and live data.
- **P0102** · Low VG signal. Check meter power, ground, signal continuity and the connector.
- **P0103** · High VG signal. Check E2G continuity and the signal circuit for a short to power.
- **P0110** · Intake air temperature circuit in the airflow meter. Check THA and E2.
- **P0112** · Intake air temperature circuit low. Inspect for a short and compare cold readings.
- **P0113** · Intake air temperature circuit high. Check for an open or loose connector.
- **P0120** · Throttle sensor A circuit. Compare both throttle signals and the reference supply.
- **P0121** · Throttle sensor range or performance. Compare VTA1 and VTA2.
- **P0122** · Throttle sensor A low. Check VTA1, VC and E2.
- **P0123** · Throttle sensor A high. Check VTA1 and the return circuit.
- **P0136** · Bank 1 (left) downstream oxygen sensor circuit. Check response, leaks and associated codes.
- **P0137** · Bank 1 (left) downstream oxygen sensor voltage low. Confirm mixture and check signal and return.
- **P0138** · Bank 1 (left) downstream oxygen sensor voltage high. Confirm mixture and check signal and return.
- **P0156** · Bank 2 (right) downstream oxygen sensor circuit. Check response, leaks and associated codes.
- **P0157** · Bank 2 (right) downstream oxygen sensor voltage low. Confirm mixture and check signal and return.
- **P0158** · Bank 2 (right) downstream oxygen sensor voltage high. Confirm mixture and check signal and return.
- **P0220** · Throttle sensor B circuit. Compare VTA2 to VTA1.
- **P0222** · Throttle sensor B low. Check VTA2, VC and E2.
- **P0223** · Throttle sensor B high. Check VTA2 and the return circuit.
- **P0300** · Random or multiple misfire. Check counts, fuel and intake. High-speed misses may set only P0300.
- **P0301** · Cylinder 1 (left, position 1 from front) misfire. Follow the spark, compression and injector branch.
- **P0302** · Cylinder 2 (right, position 1 from front) misfire. Follow the spark, compression and injector branch.
- **P0303** · Cylinder 3 (left, position 2 from front) misfire. Follow the spark, compression and injector branch.
- **P0304** · Cylinder 4 (right, position 2 from front) misfire. Follow the spark, compression and injector branch.
- **P0305** · Cylinder 5 (left, position 3 from front) misfire. Follow the spark, compression and injector branch.
- **P0306** · Cylinder 6 (right, position 3 from front) misfire. Follow the spark, compression and injector branch.
- **P0307** · Cylinder 7 (left, position 4 from front) misfire. Follow the spark, compression and injector branch.
- **P0308** · Cylinder 8 (right, position 4 from front) misfire. Follow the spark, compression and injector branch.
- **P0327** · Bank 1 (left) knock sensor low input. Check connector, sub-harness and sensor.
- **P0328** · Bank 1 (left) knock sensor high input. Check connector, sub-harness and sensor.
- **P0332** · Bank 2 (right) knock sensor low input. Check connector, sub-harness and sensor.
- **P0333** · Bank 2 (right) knock sensor high input. Check connector, sub-harness and sensor.
- **P0335** · Crank signal NE missing or abnormal. With hot restart difficulty see EG052-06 and C31. Otherwise check scan RPM, pickup, rotor and wiring.
- **P0339** · Intermittent NE signal. Inspect the harness and confirm the waveform.
- **P0340** · Bank 1 (left) VVT pickup C34. Check the plug latch, signal, wiring and belt timing.
- **P0341** · Bank 1 (left) VVT pickup range or pulse-count fault. Inspect the circuit, rotor and timing.
- **P0345** · Bank 2 (right) VVT pickup C35. Check the plug latch, signal, wiring and belt timing.
- **P0346** · Bank 2 (right) VVT pickup range or pulse-count fault. Inspect the circuit, rotor and timing.
- **P0351** · Cylinder 1 (left, position 1 from front) ignition circuit. Check coil feed and ground, IGT1 and shared IGF1 feedback.
- **P0352** · Cylinder 2 (right, position 1 from front) ignition circuit. Check coil feed and ground, IGT2 and shared IGF2 feedback.
- **P0353** · Cylinder 3 (left, position 2 from front) ignition circuit. Check coil feed and ground, IGT3 and shared IGF2 feedback.
- **P0354** · Cylinder 4 (right, position 2 from front) ignition circuit. Check coil feed and ground, IGT4 and shared IGF1 feedback.
- **P0355** · Cylinder 5 (left, position 3 from front) ignition circuit. Check coil feed and ground, IGT5 and shared IGF2 feedback.
- **P0356** · Cylinder 6 (right, position 3 from front) ignition circuit. Check coil feed and ground, IGT6 and shared IGF1 feedback.
- **P0357** · Cylinder 7 (left, position 4 from front) ignition circuit. Check coil feed and ground, IGT7 and shared IGF1 feedback.
- **P0358** · Cylinder 8 (right, position 4 from front) ignition circuit. Check coil feed and ground, IGT8 and shared IGF2 feedback.
- **P0420** · Bank 1 (left) catalyst efficiency below threshold. Check misfire, exhaust leakage and both sensors using the Exhaust procedure.
- **P0430** · Bank 2 (right) catalyst efficiency below threshold. Check misfire, exhaust leakage and both sensors using the Exhaust procedure.
- **P0500** · Missing vehicle speed input. Compare meter and scan data. See Transmission wiring, V2 → C15-15 → C15-16 → ECM E8-8. The SFI description instead mentions wheel speed. Confirm the installed circuit before testing.
- **P0504** · Brake-switch signal disagreement. Check stop lamps, STOP fuse, switch adjustment and complementary STP and ST1− signals.
- **P0505** · Idle control malfunction. Inspect intake leaks, electronic throttle and PCV system.
- **P0560** · ECM backup power loss. Check battery, EFI OR ECD No. 1 fuse and unswitched BATT at E9-3.
- **P0604** · ECM RAM self-test fault. Save data, confirm power and follow the repeat-code test.
- **P0606** · ECM processor monitor. Resolve accompanying P0136 to P0138 or P0156 to P0158 by the oxygen-sensor branch before condemning the ECM.
- **P0607** · ECM performance self-test. The cruise cancel monitor can set this code without a warning lamp. Follow the repeat-code procedure.
- **P0617** · Starter relay circuit high. With normal cranking, compare STA and STSW. For no crank, use the starting circuit first.
- **P0630** · ECM VIN missing or incorrect. Verify vehicle identity and follow Toyota registration procedures.
- **P0657** · Actuator supply self-test. Verify the throttle actuator supply and repeat-code procedure.
- **P1340** · LH powered cam sensor C31. Check EG052-06 for hot restart trouble. Verify the supply and compare G2 to the P1340 trace.
- **P1341** · Left powered cam sensor G2 malfunction. Check C31 and the LH drive gear.
- **P2102** · Throttle actuator motor circuit low. Check for an open M+ or M− path.
- **P2103** · Throttle actuator motor circuit high. Inspect for a short or excessive current.
- **P2111** · Throttle appears stuck open. Test actuator, sensor data and obstruction with power isolated.
- **P2112** · Throttle appears stuck closed. Check movement by the service procedure and inspect the motor circuit.
- **P2118** · Throttle actuator supply or range fault. Check ETCS fuse and +BM voltage at the ECM.
- **P2119** · Actual throttle operation differs from the command. Check for sticking and signal faults.
- **P2120** · Pedal sensor D circuit. Check the VPA channel and supply.
- **P2121** · Pedal sensor D range or performance. Compare both pedal signals.
- **P2122** · Pedal sensor D input low. Check VPA and its reference feed.
- **P2123** · Pedal sensor D input high. Check VPA and its return path.
- **P2125** · Pedal sensor E circuit. Check the VPA2 channel and supply.
- **P2127** · Pedal sensor E input low. Check VPA2 and its reference feed.
- **P2128** · Pedal sensor E input high. Check VPA2 and its return path.
- **P2135** · Throttle readings A and B disagree. Check for coupled signals and reference faults.
- **P2138** · Pedal sensor channels D and E disagree. Check both circuits and their supplies.
- **P2195** · Bank 1 (left) upstream A/F indication stuck lean. Compare trims and downstream response before condemning the sensor.
- **P2196** · Bank 1 (left) upstream A/F indication stuck rich. Check actual mixture, injection and sensor response.
- **P2197** · Bank 2 (right) upstream A/F indication stuck lean. Compare trims and downstream response before condemning the sensor.
- **P2198** · Bank 2 (right) upstream A/F indication stuck rich. Check actual mixture, injection and sensor response.
- **P2238** · Bank 1 (left) upstream A/F pump-current circuit low. Check both signal wires.
- **P2239** · Bank 1 (left) upstream A/F pump-current circuit high. Check both signal wires.
- **P2241** · Bank 2 (right) upstream A/F pump-current circuit low. Check both signal wires.
- **P2242** · Bank 2 (right) upstream A/F pump-current circuit high. Check both signal wires.
- **P2252** · Bank 1 (left) upstream A/F reference ground circuit low. Check the paired wiring and connector.
- **P2253** · Bank 1 (left) upstream A/F reference ground circuit high. Check the paired wiring and connector.
- **P2255** · Bank 2 (right) upstream A/F reference ground circuit low. Check the paired wiring and connector.
- **P2256** · Bank 2 (right) upstream A/F reference ground circuit high. Check the paired wiring and connector.
- **P2A00** · Bank 1 (left) upstream A/F sensor responds slowly. Check mixture, leaks and response before replacement.
- **P2A03** · Bank 2 (right) upstream A/F sensor responds slowly. Check mixture, leaks and response before replacement.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### ECM power, grounds and MIL

EFI No. 1 powers BATT even with the key out. MREL operates the main relay. ETCS separately powers +BM. Use E1 at E7-1 unless otherwise stated. For P2610 this is supply context only. The soak timer is internal to the ECM and has no separate wire. EM0011U ECS 1 to 2, 4 to 6, 10 to 11 · ECT 1, 4 · GP 5 · RM0010U RM000000SXP005X, RM000000T8P00HX, RM000000T6X00DX, RM000000TMR007X, RM0000017RY001X.

From | signal | color | through | to

- Engine room fuses EFI1 | BATT | B-R | 1B-3 > IG1-1 > Id1-5 | Engine ECU E9-3
- Engine room fuses ETCS | +BM | Y-B | 1B-2 > IG1-2 > Id1-4 | Engine ECU E9-7
- Fuses, right side panel IGN | IGSW | B-R | 3E-8 > 4D-9 > 4E-14 | Engine ECU E9-9
- Engine ECU E9-8 | MREL | B-W | 5C-2 > 5D-15 | EFI relay 4
- EFI relay 2 | - | W-B | 1B-44 > 1B-39 | Ground EE EE | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- EFI relay 2 | - | W-B | 1B-44 > 1A-43 | Ground EA EA | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Engine room fuses EFI1 | - | B-Y | 1B-11 | EFI relay 3
- EFI relay 1 | +B | B-Y | 2A-5 > 2D-36 | Engine ECU E9-1
- EFI relay 1 | +B2 | B-Y | 2A-5 > 2D-34 | Engine ECU E9-2
- Engine ECU E5-7 | E01 | W-B | direct | Ground ED ED
- Engine ECU E5-6 | E02 | W-B | direct | Ground ED ED
- Engine ECU E7-1 | E1 | BR | direct | Ground ED ED
- Engine ECU E6-4 | E03 | W-B | direct | Ground EO EO
- Engine ECU E6-7 | E04 | W-B | direct | Ground EO EO
- Engine ECU E6-6 | E05 | W-B | direct | Ground EO EO
- Engine ECU E6-3 | ME01 | W-B | direct | Ground EO EO
- Engine ECU E7-9 | EC | W-B | direct | Ground EO EO
- Engine ECU E8-35 | EOM | W-B | 4C-11 > 4D-8 > 2D-22 | Ground IF IF
- Engine ECU E8-30 | W | W → SB | Id3-3 > 2D-32 > 2Q-78 | Combination meter C13-11 | Changes after 2Q-78 → SB | W from E8-30 through Id3-3 to 2D-32 changes to SB from 2Q-78 to C13-11.
- Fuses, right side panel MET-7.5A | MET | SB | 3Q-7 | Combination meter C12-10

Measure at | condition | correct value

- E9-3 BATT and E9-7 +BM | Key OFF or ON | 9 to 14 V
- E9-9 IGSW and E9-8 MREL | Ignition ON | 9 to 14 V
- E9-1 +B and E9-2 +B2 | Ignition ON | 9 to 14 V
- E8-30 W to E7-1 E1 | Ignition ON, engine stopped | Below 3.0 V
- E8-30 W to E7-1 E1 | Idling | 9 to 14 V
- EFI OR ECD No. 1 fuse | Removed and isolated | Below 1 Ω
- E7-1 E1 to body ground | Power off, E7 disconnected, harness side | Below 1 Ω

### Coils, power and grounds

IG2 at I18-6 supplies all eight coils and both noise filters through J4 and J27. Coil pin 4 and N1 return to EO. N5 returns to ED. Isolate power before disconnecting. Use only primary connectors and keep clear of the high-voltage secondary side. EM0011U IS 1 to 2 · ECS 1, 8 · GP 5 · RM0010U RM000000SXP005X, RM000000TL0006X, RM000000TCY005X, RM0000017P7001X.

From | signal | color | through | to

- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 1 I1-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 2 I2-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 3 I3-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 4 I4-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 5 I5-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 6 I6-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 7 I7-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Coil 8 I8-1
- Ground EO EO | - | W-B | direct | Coil 1 I1-4
- Ground EO EO | - | W-B | direct | Coil 2 I2-4
- Ground EO EO | - | W-B | direct | Coil 3 I3-4
- Ground EO EO | - | W-B | direct | Coil 4 I4-4
- Ground EO EO | - | W-B | direct | Coil 5 I5-4
- Ground EO EO | - | W-B | direct | Coil 6 I6-4
- Ground EO EO | - | W-B | direct | Coil 7 I7-4
- Ground EO EO | - | W-B | direct | Coil 8 I8-4
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Noise filter N1 N1-1
- Noise filter N1 N1-2 | - | W-B | direct | Ground EO EO
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-8 > IN2-11 > J27-A | Noise filter N5 N5-1
- Noise filter N5 N5-2 | - | W-B | direct | Ground ED ED
- Engine room fuses AM2 | AM2 | W-R | 1B-9 > 2A-10 > 2E-41 | Ignition switch I18-7

Measure at | condition | correct value

- I1 through I8, pin 1 to body | Ignition ON, coil plugs disconnected, harness side | 9 to 14 V
- I1 through I8, pin 4 | Power isolated, check the ground path in the harness diagram | EO, white/black

### Coils, left bank

Pin 3 receives IGT and pin 2 sends IGF. Coils 1, 4, 6 and 7 share IGF1. Coils 2, 3, 5 and 8 share IGF2. Use E1 at E7-1 as the ECM reference. Secure the vehicle in P with the brake applied. Connect test equipment with power off and keep clear of moving parts. EM0011U IS 1 to 2 · ECS 8 · RM0010U RM000000SXP005X, RM000000TL0006X, RM000000TCY005X.

From | signal | color | through | to

- Engine ECU E5-8 | IGT1 | B | direct | Coil 1 I1-3
- Engine ECU E5-11 | IGT3 | L | direct | Coil 3 I3-3
- Engine ECU E5-13 | IGT5 | Y | direct | Coil 5 I5-3
- Engine ECU E5-14 | IGT7 | B-L | direct | Coil 7 I7-3
- Engine ECU E5-24 | IGF1 | B-W | If1-6 | Coil 1 I1-2
- Engine ECU E5-25 | IGF2 | B-R | If1-7 | Coil 3 I3-2
- Engine ECU E5-25 | IGF2 | B-R | If1-7 | Coil 5 I5-2
- Engine ECU E5-24 | IGF1 | B-W | If1-6 | Coil 7 I7-2

Measure at | condition | correct value

- E5-8, E5-11, E5-13, E5-14 to E7-1 | Idling, waveform 9 | IGT pulses
- E5-8, E5-11, E5-13, E5-14 to E7-1 | Cranking with coil connected, P0351 to P0358 step 5 | 0.1 to 4.5 V
- E5-24 IGF1 and E5-25 IGF2 to E7-1 | Ignition ON, suspect coil unplugged | 4.5 to 5.5 V
- E5-24 IGF1 and E5-25 IGF2 to E7-1 | Idling, connected circuit, waveform 9 | Feedback pulses
- E5-8, E5-11, E5-13, E5-14 to E7-1 | Only if directed by step 6, selected coil unplugged, cranking | At least 4.5 V on the corresponding IGT line. Reconnect with ignition off.

### Coils, right bank

Pin 3 receives IGT and pin 2 sends IGF. Coils 1, 4, 6 and 7 share IGF1. Coils 2, 3, 5 and 8 share IGF2. Use E1 at E7-1 as the ECM reference. Secure the vehicle in P with the brake applied. Connect test equipment with power off and keep clear of moving parts. EM0011U IS 1 to 2 · ECS 8 · RM0010U RM000000SXP005X, RM000000TL0006X, RM000000TCY005X.

From | signal | color | through | to

- Engine ECU E5-15 | IGT2 | R | direct | Coil 2 I2-3
- Engine ECU E5-10 | IGT4 | G | direct | Coil 4 I4-3
- Engine ECU E5-12 | IGT6 | B-Y | direct | Coil 6 I6-3
- Engine ECU E5-9 | IGT8 | L-B | direct | Coil 8 I8-3
- Engine ECU E5-25 | IGF2 | B-R | If1-7 | Coil 2 I2-2
- Engine ECU E5-24 | IGF1 | B-W | If1-6 | Coil 4 I4-2
- Engine ECU E5-24 | IGF1 | B-W | If1-6 | Coil 6 I6-2
- Engine ECU E5-25 | IGF2 | B-R | If1-7 | Coil 8 I8-2

Measure at | condition | correct value

- E5-15, E5-10, E5-12, E5-9 to E7-1 | Idling, waveform 9 | IGT pulses
- E5-15, E5-10, E5-12, E5-9 to E7-1 | Cranking with coil connected, P0351 to P0358 step 5 | 0.1 to 4.5 V
- E5-24 IGF1 and E5-25 IGF2 to E7-1 | Ignition ON, suspect coil unplugged | 4.5 to 5.5 V
- E5-24 IGF1 and E5-25 IGF2 to E7-1 | Idling, connected circuit, waveform 9 | Feedback pulses
- E5-15, E5-10, E5-12, E5-9 to E7-1 | Only if directed by step 6, selected coil unplugged, cranking | At least 4.5 V on the corresponding IGT line. Reconnect with ignition off.

### Electronic throttle

The two signals follow the actual throttle plate. Pedal travel alone cannot confirm the endpoints. Keep fingers and tools out of the bore with power connected. Never force the plate. Preserve the motor shield to GE01. The separate ETCS supply appears on the ECM power circuit. EM0011U ECS 7 · ECT 1 · RM0010U RM000000SXP005X, RM000000UII008X, RM000000PFU00GX, RM000000PFW00HX, RM000001D6V000X, RM0000017G0001X.

From | signal | color | through | to

- Engine ECU E5-5 | M+ | R | direct | Throttle body T16-2 | The motor pair has a separate shield at GE01, E5-17. Keep it isolated from M+ and M−.
- Engine ECU E5-4 | M− | W | direct | Throttle body T16-1 | The motor pair has a separate shield at GE01, E5-17. Keep it isolated from M+ and M−.
- Engine ECU E5-23 | VC | L-R | J17-A | Throttle body T16-5
- Engine ECU E5-20 | VTA1 | R-Y | direct | Throttle body T16-6
- Engine ECU E5-19 | VTA2 | Y-B | direct | Throttle body T16-4
- Engine ECU E5-28 | E2 | BR | J17-D | Throttle body T16-3

Measure at | condition | correct value

- E5-23 VC to E5-28 E2 | Ignition ON | 4.5 to 5.5 V
- E5-20 VTA1 to E5-28 E2 | Ignition ON, fully closed / fully open | 0.5 to 1.2 V / 3.2 to 4.8 V
- E5-19 VTA2 to E5-28 E2 | Ignition ON, fully closed / fully open, ECM terminal table | 2.1 to 3.1 V / 4.5 to 5.5 V
- E5-5 M+ or E5-4 M− to E6-3 ME01 | Warm idle, waveforms 7 and 8 | Duty pulses
- T16-1 to T16-2 | Motor unplugged at 20 °C (68 °F) | 0.3 to 100 Ω
- T16-5 VC to T16-3 E2 | Throttle body disconnected, component at 20 °C | 1.2 to 3.2 kΩ

### Accelerator pedal sensor

The two pedal tracks have independent returns. Use VPA with EPA and VPA2 with EPA2. Keep the engine stopped for travel checks. Use the limits for the stated connector condition and instrument. Sensor and pedal are serviced together. EM0011U ECS 9 · ECT 2 · RM0010U RM000000SXP005X, RM000000PFY00DX, RM000000PFZ00DX, RM0000017HK001X.

From | signal | color | through | to

- Engine ECU E9-26 | VCPA | L-R | direct | Pedal sensor A14-6
- Engine ECU E9-18 | VPA | R | direct | Pedal sensor A14-5
- Engine ECU E9-20 | EPA | BR-W | direct | Pedal sensor A14-3
- Engine ECU E9-27 | VCP2 | W | direct | Pedal sensor A14-4
- Engine ECU E9-19 | VPA2 | R-B | direct | Pedal sensor A14-2
- Engine ECU E9-21 | EPA2 | W-R | direct | Pedal sensor A14-1

Measure at | condition | correct value

- E9-26 to E9-20 and E9-27 to E9-21 | Ignition on, A14 connected, ECM terminal table | 4.5 to 5.5 V
- Same ECM pairs | Ignition on, A14 disconnected, pedal DTC supply check | 4.5 to 5.0 V
- E9-18 VPA to E9-20 EPA | A14 connected, ignition on, released to fully depressed | 0.5 to 1.1 V to 2.6 to 4.5 V
- E9-19 VPA2 to E9-21 EPA2 | A14 connected, ignition on, direct ECM test, released to fully depressed | 1.2 to 2.0 V to 3.4 to 5.3 V
- ACCEL POS #2 on tester | On-vehicle data list, released to fully depressed | 1.2 to 2.0 V to 3.4 to 5.0 V. The direct ECM test has a higher upper limit.
- A14 pairs 3 to 6 and 1 to 4 | Sensor isolated, 20 °C (68 °F) | 1.5 to 6.0 kΩ each

### Air flow meter

M1 measures mass airflow and intake temperature. VG uses E2G while THA uses E2. Follow the correct return and check the shared E2 circuit if other sensor codes appear together. EM0011U ECS 4, 6 to 7 · RM0010U RM000000SXP005X, RM000000YDP008X, RM000000UBW004X, RM000000UBX008X, RM0000017FG001X.

From | signal | color | through | to

- Fuses, left side panel EFI2 | +B | B-Y | 2B-10 | Air flow meter M1-1
- Engine ECU E5-30 | VG | L-Y | IN2-8 > IW3-6 | Air flow meter M1-3
- Engine ECU E5-29 | E2G | G-W | IN2-2 > IW3-5 | Air flow meter M1-2
- Engine ECU E5-22 | THA | Y-B | IN2-10 > IW3-8 | Air flow meter M1-4
- Engine ECU E5-28 | E2 | BR | J17-D > IN2-7 > IW3-7 | Air flow meter M1-5

Measure at | condition | correct value

- M1-1 +B to body | Ignition ON, unplugged harness side | 9 to 14 V
- E5-30 VG to E5-29 E2G | Idle in P or N, A/C off | 0.5 to 3.0 V
- E5-22 THA to E5-28 E2 | Idle, intake air 20 °C (68 °F) | 0.5 to 3.4 V
- M1-4 THA to M1-5 E2 | Isolated meter at −20 °C (−4 °F) | 12.5 to 16.9 kΩ
- Same two pins | At 20 °C (68 °F) | 2.19 to 2.67 kΩ
- Same two pins | At 60 °C (140 °F) | 0.50 to 0.68 kΩ

### Crank, cam and VVT pickups

C3 is the crank pickup. C34 and C35 are the VVT pickups used for P0340/41/45/46. C31 is the powered G2 sensor used for P1340/41. Cold and hot refer to pickup temperature, about −10 to 50 °C and 50 to 100 °C. Do not apply pickup resistance values to C31. If P0335 or P1340 accompanies hot restart difficulty, check Toyota EG052-06 before condemning C3. EM0011U ECS 7, 9 to 10 · ECT 5 · RM0010U RM000000SXP005X, RM000000TCW00GX, RM000000YE1005X, RM000000TMH005X, RM0000017FS001X.

From | signal | color | through | to

- Engine ECU E7-21 | NE+ | L | direct | Crankshaft sensor C3-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-20 | NE− | G | direct | Crankshaft sensor C3-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E5-23 | VC | L-R | J17-A | Camshaft sensor C31-3
- Engine ECU E7-19 | G2+ | R | direct | Camshaft sensor C31-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-29 | G2− | G | direct | Camshaft sensor C31-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-25 | VV1+ | W | direct | VVT sensor, left C34-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-24 | VV1− | B | direct | VVT sensor, left C34-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-18 | VV2+ | W | direct | VVT sensor, right C35-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-28 | VV2− | B | direct | VVT sensor, right C35-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.

Measure at | condition | correct value

- C3-1 to C3-2 | Pickup disconnected, cold / hot | 1,630 to 2,740 Ω / 2,065 to 3,225 Ω
- C34 or C35, pin 1 to pin 2 | Pickup disconnected, cold / hot | 835 to 1,400 Ω / 1,060 to 1,645 Ω
- C31-3 to body ground | Ignition ON, connector unplugged, harness side | 4.5 to 5.0 V
- E7-21 to E7-20 NE, E7-25 to E7-24 VV1, E7-18 to E7-28 VV2 | Warm idle, waveform 4 | Pulses
- E7-19 to E7-29 G2 | Idling, waveform 5 | Pulses
- P0335 or P1340 · Toyota EG052-06 | A hot-start complaint with either code directs replacement of the C31 cam sensor. If the code repeats after clearing but the hot no-start cannot be reproduced, scope G2. | Replace C31 in the latter case only for a mismatch with the P1340 trace. See Ignition for verification.

### Knock sensors

Separate the harness at EC1. Measure voltage on the ECM side and resistance on the isolated sensor side. Retain the separate shield through EC1-2. The fault procedure and terminal table use a warm 4,000 rpm scope test, while waveform 2 cites 2,000 rpm. Use the specific diagnostic branch. EM0011U ECS 9 to 10 · RM0010U RM000000SXP005X, RM000000SVT007X, RM0000017G5001X.

From | signal | color | through | to

- Engine ECU E6-29 | KNK1 | G | EC1-4 | Knock sensor, left K1-1 | The brown wire at EC1-2 carries the shield drain. Each sensor has its own two signal contacts.
- Engine ECU E6-28 | EKNK | R | EC1-5 | Knock sensor, left K1-2 | The brown wire at EC1-2 carries the shield drain. Each sensor has its own two signal contacts.
- Engine ECU E6-21 | KNK2 | W | EC1-1 | Knock sensor, right K2-1 | The brown wire at EC1-2 carries the shield drain. Each sensor has its own two signal contacts.
- Engine ECU E6-20 | EKN2 | B | EC1-6 | Knock sensor, right K2-2 | The brown wire at EC1-2 carries the shield drain. Each sensor has its own two signal contacts.

Measure at | condition | correct value

- EC1 male, 4 to 5 and 1 to 6 | EC1 unplugged, ignition ON | 4.5 to 5.5 V
- EC1 female, 4 to 5 and 1 to 6 | Ignition OFF, EC1 unplugged | 120 to 280 kΩ
- E6-29 to E6-28 KNK1, E6-21 to E6-20 KNK2 | Warm engine, trained scope check in the DTC procedure | Pulses
- K1 or K2 pins 1 to 2 | Sensor alone at 20 °C (68 °F) | 120 to 280 kΩ

### Exhaust sensors, left bank

Bank 1 is left. The upstream A/F heater uses its own relay and the downstream oxygen heater uses EFI No. 2. Cool the exhaust before unplugging connectors. Compare live response on a tester. The fixed A/F biases alone cannot establish sensor or catalyst condition. EM0011U ECS 2, 4, 6 to 9 · RM0010U RM0000019V3000X, RM000000SXP005X, RM000000WC100EX, RM000000PFA00EX, RM000000WBY00BX, RM000000WC000CX, RM0000017SU001X, RM0000017SI001X.

From | signal | color | through | to

- EFI relay 1 | - | B-Y | EG1-2 | Sensor heater relay, No.8 box 2
- Ground EE EE | - | W-B | EG1-4 | Sensor heater relay, No.8 box 1
- A/F HTR fuse, No.8 box A/F-HTR-15A | - | B-W | direct | Sensor heater relay, No.8 box 5
- Sensor heater relay, No.8 box 3 | +B | B-R | EG1-1 > ED2-4 > EC2-2 | Air-fuel ratio sensor, left A50-2
- Engine ECU E6-2 | HA1A | R | direct | Air-fuel ratio sensor, left A50-1
- Engine ECU E6-22 | A1A+ | B | direct | Air-fuel ratio sensor, left A50-3 | Preserve the paired A/F sensor shield to J17.
- Engine ECU E6-30 | A1A− | W | direct | Air-fuel ratio sensor, left A50-4 | Preserve the paired A/F sensor shield to J17.
- Fuses, left side panel EFI2 | +B | SB → B-Y | 2Q-45 > IX2-1 > EB3-5 | Oxygen sensor, left H6-2 | Changes after IX2-1 → B-Y | SB from 2Q-45 changes to B-Y at IX2-1 and continues through EB3-5 to H6-2.
- Engine ECU E5-1 | HT1B | L | EB3-3 | Oxygen sensor, left H6-1
- Engine ECU E5-18 | OX1B | B | EB3-8 | Oxygen sensor, left H6-3 | The OX1B signal passes through EB3-8. The H6 shield drain passes through EB1-9.
- Engine ECU E5-28 | E2 | BR | J17-D > EB3-1 | Oxygen sensor, left H6-4 | H6 pin 4 is marked E1 on the sensor. The brown lead returns to E2 at E5-28.

Measure at | condition | correct value

- A50 heater, 1 to 2 | Unplugged sensor at 20 °C (68 °F) | 1.8 to 3.4 Ω
- H6 heater, 1 to 2 | Unplugged sensor at 20 °C (68 °F) | 11 to 16 Ω
- A50 or H6, 1 to 4 | Sensor unplugged, insulation check | At least 10 kΩ
- E6-22 and E6-30 to E7-1 E1 | Ignition ON, A/F sensor bias | 3.3 V and 3.0 V
- E6-2 to E6-7 E04 | Connected, ignition on, upstream heater DTC test | 9 to 14 V
- E6-2 to E6-7 E04 | Shop scope at idle, ECM waveform 12 | Duty pulses
- E5-1 to E7-1 E1 | Ignition ON, engine stopped / idling | 9 to 14 V / below 3.0 V
- E5-18 to E7-1 E1 | Downstream terminal table. Workshop recording after warm-up at 2,500 rpm for 2 minutes. | Pulse signal. Waveform 10 labels the OX1B reference E2. Confirm the test reference first.

### Exhaust sensors, right bank

Bank 2 is right. The upstream A/F heater uses its own relay and the downstream oxygen heater uses EFI No. 2. Cool the exhaust before unplugging connectors. Compare live response on a tester. The fixed A/F biases alone cannot establish sensor or catalyst condition. EM0011U ECS 2, 4, 6 to 9 · RM0010U RM0000019V3000X, RM000000SXP005X, RM000000WC100EX, RM000000PFA00EX, RM000000WBY00BX, RM000000WC000CX, RM0000017SU001X, RM0000017SI001X.

From | signal | color | through | to

- EFI relay 1 | - | B-Y | EG1-2 | Sensor heater relay, No.8 box 2
- Ground EE EE | - | W-B | EG1-4 | Sensor heater relay, No.8 box 1
- A/F HTR fuse, No.8 box A/F-HTR-15A | - | B-W | direct | Sensor heater relay, No.8 box 5
- Sensor heater relay, No.8 box 3 | +B | B-R | EG1-1 > ED2-4 > EC2-2 | Air-fuel ratio sensor, right A51-2
- Engine ECU E6-1 | HA2A | Y | direct | Air-fuel ratio sensor, right A51-1
- Engine ECU E6-23 | A2A+ | R | direct | Air-fuel ratio sensor, right A51-3 | Preserve the paired A/F sensor shield to J17.
- Engine ECU E6-31 | A2A− | G | direct | Air-fuel ratio sensor, right A51-4 | Preserve the paired A/F sensor shield to J17.
- Fuses, left side panel EFI2 | +B | SB → B-Y | 2Q-45 > IX2-1 | Oxygen sensor, right H12-2 | Changes after IX2-1 → B-Y | SB from 2Q-45 changes to B-Y at IX2-1 for the H12-2 feed.
- Engine ECU E6-5 | HT2B | R-B | direct | Oxygen sensor, right H12-1
- Engine ECU E6-33 | OX2B | W | direct | Oxygen sensor, right H12-3 | Keep the OX2B shield separate from the signal and sensor return.
- Engine ECU E5-28 | E2 | BR | J17-D | Oxygen sensor, right H12-4 | H12 pin 4 is marked E1 on the sensor. The brown lead returns to E2 at E5-28.

Measure at | condition | correct value

- A51 heater, 1 to 2 | Unplugged sensor at 20 °C (68 °F) | 1.8 to 3.4 Ω
- H12 heater, 1 to 2 | Unplugged sensor at 20 °C (68 °F) | 11 to 16 Ω
- A51 or H12, 1 to 4 | Sensor unplugged, insulation check | At least 10 kΩ
- E6-23 and E6-31 to E7-1 E1 | Ignition ON, A/F sensor bias | 3.3 V and 3.0 V
- E6-1 to E6-7 E04 | Connected, ignition on, upstream heater DTC test | 9 to 14 V
- E6-1 to E6-7 E04 | Shop scope at idle, ECM waveform 12 | Duty pulses. The HA2A terminal row lists ignition on. Use the dedicated heater chart for static testing.
- E6-5 to E7-1 E1 | Ignition ON, engine stopped / idling | 9 to 14 V / below 3.0 V
- E6-33 to E7-1 E1 | Downstream terminal table. Workshop recording after warm-up at 2,500 rpm for 2 minutes. | Pulse signal. Use the bank 2 terminal pair.

### DLC3 and underhood check connector

Use D7 below the dash with a compatible tester. The engine and gateway use CAN. D7 also carries the separate SIL line. Record codes and freeze frames first. D1 on the right apron shares TC and TS with D7 but has a different terminal layout and supply. These traces identify wiring only. Do not bridge pins. For resistance, follow the specified power-down procedure and confirm the circuit is de-energized. EM0011U ECS 2 to 5, ABS 5 to 6, MPX-CAN 1 and GP 1 to 5. RM0010U SFI Diagnosis System §5, VSC and AHC Diagnosis System, CAN Bus Line.

From | signal | color | through | to

- Fuses, left side panel OBD-2-7.5A | BAT | B-W | 2D-20 | Diagnostic connector D7-16
- Ground IF IF | CG | W-B | 2D-18 | Diagnostic connector D7-4
- Ground ED ED | SG | BR → SB → BR | IX1-9 > 3Q-53 > 3E-10 | Diagnostic connector D7-5 | Changes after IX1-9 → SB, 3E-10 → BR | SG runs brown to IX1-9, sky blue from IX1-9 to 3Q-53, then brown from 3E-10 to D7-5. CG uses a different terminal.
- CAN junction connector J32-1 | CANH | L | direct | Diagnostic connector D7-6
- CAN junction connector J32-2 | CANL | W | direct | Diagnostic connector D7-14
- Gateway ECU G4-7 | SIL | V-W | J28-75 > J28-55 > 4E-17 > 4D-18 > 7B-6 > 7B-8 | Diagnostic connector D7-7
- Engine ECU E8-1 | TAC | B | 4C-10 > 4D-5 | Diagnostic connector D7-9
- Engine ECU E9-23 | TC | P-B | 4E-21 > 4D-12 > 7B-3 > 7B-5 | Diagnostic connector D7-13
- Fuses, right side panel IGN-7.5A | +B | B-R | 3B-22 | Check connector D1-12
- Ground EB EB | E1 | W-B | direct | Check connector D1-3
- Ground II II | E1 | W-B | 3B-1 | Check connector D1-3
- Check connector D1-11 | TC | P-B | 7D-4 > 7B-5 | Diagnostic connector D7-13
- Check connector D1-16 | TS | W | 7D-6 > 7B-2 | Diagnostic connector D7-12

Measure at | condition | correct value

- D7-16 BAT to body | Supply present with key off. SFI §5 | 9 to 14 V at D7. Check battery separately at 11 to 14 V
- D7-16 BAT to body | VSC and AHC criteria | 11 to 14 V
- D7-16 BAT to body | A/C diagnosis | 10 to 14 V
- D7-4 CG and D7-5 SG, each to body | Isolated ground check | 1 Ω or less in SFI. Below 1 Ω for VSC, AHC and A/C
- D7-7 SIL to D7-5 SG | During SIL communication | Pulses. CAN uses pins 6 and 14
- D7-6 to D7-14 | SFI diagnosis, ignition OFF | 54 to 69 Ω
- D7-6 to D7-14 | VSC Diagnosis System §2, ignition OFF | 54 to 67 Ω. This table does not call for unplugging T29.
- D7-6 to D7-14 | CAN Bus Line step 1, ignition OFF with T29 disconnected | 54 to 67 Ω. Toyota also marks ≤54 and ≥67 Ω as failures. If the reading is exactly 54 or 67 Ω, recheck and confirm the diagnostic branch before proceeding.

### Starting circuit

STSW requests cranking. STAR passes through P1 and feeds back as STA. Overall p. 454 shows black/white at ED2-2. Starting says ED2-1, which Engine Control assigns to the red air pump feed. Check both cavity and color. Never bridge a relay or interlock. S2 stays live with the key out. Secure in P and keep clear of moving parts. EM0011U SS 1 · ECS 1 to 2, 4, 6 · overall 2 p. 454 · RM0010U RM000000SXP005X, RM000000TA000DX, RM000000WRO004X, RM00000188M000X, RM000001973000X, RM0000010NA003X.

From | signal | color | through | to

- Engine room fuses AM2 | - | W-R | 1B-9 > 2A-10 > 2E-41 | Ignition switch I18-7
- Engine room fuses STARTER | - | B-Y | 1D-2 | Starter relay 5
- Ignition switch I18-8 | STSW | B-W | 6B-1 > 6D-6 > If1-9 | Engine ECU E7-12
- Engine ECU E6-8 | STAR | B-W | direct | Neutral start switch P1-4
- Neutral start switch P1-5 | - | B-R | 6D-14 > 6C-3 > 5C-3 > 5D-14 | Starter relay 1
- Neutral start switch P1-5 | STA | B-R | 6D-14 > 6D-15 > If1-12 | Engine ECU E7-11
- Starter relay 2 | - | W-B | 1B-43 > 1B-39 | Ground EE EE | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Starter relay 2 | - | W-B | 1B-43 > 1A-43 | Ground EA EA | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Starter relay 3 | - | B-W | ED2-2 | Starter S1-1 | B-W is shown through ED2-2 in overall circuit 2. The Starting sheet has a conflicting ED2-1 callout. Verify before service.
- Battery + | - | B-R | direct | Starter terminal B S2-1 | Direct battery cable. The 30 A STARTER fuse protects the relay contact circuit only. Isolate battery power per the manual before touching S2.

Measure at | condition | correct value

- E7-12 STSW to E7-1 E1 | Key at START, selector P or N | 9 to 14 V
- E7-11 STA to E7-1 E1 | START, cranking diagnostic §3 | 9 to 14 V. The ECM reference has a separate 6 V minimum during cranking.
- E6-8 STAR NSW to E7-1 E1 | Ignition ON, no START request, P or N | Below 3.0 V
- E6-8 STAR NSW to E7-1 E1 | Ignition ON, no START request, outside P or N, wheels chocked and brake applied | 9 to 14 V
- P1 switch, 4 to 5 | Isolated, P or N | Below 1 Ω
- Starter relay socket 5 to body | Relay removed. Live socket. Use protected probes. | 9 to 14 V
- Starter relay, 3 to 5 | Isolated bench check. Coil 1 to 2 off / energized | At least 10 kΩ / below 1 Ω

### Stop signals and shift interlock

S5 sends STP to the ECM and shift lock control. Its opposite contact ST1− is on the cruise sheet. Use the component and P0504 tests for pins 3 to 4. P0724 repeats the 1 to 2 state in that row. STOP stays live with the key out. Secure the truck, verify brake lights and never bypass either interlock. EM0011U ECT 2 · CC 2 · SLS 1 · RM0010U RM000000SXP005X, RM000000T8O008X, RM000000W8800GX, RM000001F1J000X, RM0000010NH004X, RM0000014WI004X.

From | signal | color | through | to

- Fuses, left side panel STOP-15A | STOP | G-R | 2D-31 | Stop light switch S5-2
- Stop light switch S5-1 | STP | G-W | 2D-35 > 2E-26 > 3M-4 > 3M-5 > Id3-8 | Engine ECU E9-15
- Stop light switch S5-1 | STP | G-W | 2D-35 > 2E-26 > 3M-4 > 3P-11 | Shift lock ECU A48-11
- Fuses, left side panel ECU-IG1-10A | IG | B-W | 2D-16 > 4D-10 > 4D-1 | Shift lock ECU A48-4
- Ignition switch I18-3 | ACC | B | 7A-6 > 7C-1 | Shift lock ECU A48-3
- Ground IF IF | E | W-B | 2E-18 > 3P-1 > 3P-8 | Shift lock ECU A48-10
- Fuses, right side panel IGN-7.5A | IGN | B-R | 3E-8 > 4D-9 > 4E-15 | Stop light switch S5-3
- Stop light switch S5-4 | ST1− | R-G | direct | Engine ECU E9-16
- Shift lock ECU A48-9 | KLS+ | L-W | direct | Key interlock solenoid K3-2
- Ground IF IF | KLS− | W-B | 2E-18 > 3P-1 > 3P-9 | Key interlock solenoid K3-1

Measure at | condition | correct value

- STOP LIGHT SW data | Ignition on | ON pressed, OFF released
- S5 pins 1 to 2, STP | Isolated switch, ignition off. Pedal pressed means plunger out. | Below 1 Ω pressed. At least 10 kΩ released.
- S5 pins 3 to 4, ST1− | Isolated switch, same conditions | At least 10 kΩ pressed. Below 1 Ω released.
- E9-15 STP to E7-1 | Connected, brake pressed then released | 7.5 to 14 V pressed. Below 1.5 V released.
- E9-16 ST1− to E7-1 | Connected, ignition on, brake pressed then released | Below 1.5 V pressed. 7.5 to 14 V released.
- A48-11 to A48-10 | Connected, brake depressed | 10 to 14 V
- A48-3 to A48-10 | Connected, key in ACC | 10 to 14 V
- A48-4 to A48-10 | Connected, ignition on | 10 to 14 V
- A48-9 KLS+ to A48-10 | Connected, ACC, lever in P | Below 1 V
- K3 terminals 1 to 2 | Key interlock solenoid unplugged, power off | 12 to 17 Ω

### Speedometer sender V2 and SPD

Transfer sender V2 sends pulses to the combination meter. The meter shares SPD with the ECM and other units. Follow the 2006 diagram and verify equipment. The P0500 overview mentions wheel sensors. NT and SP2 are separate circuits. The US speedometer table mixes units. Confirm its units before using it to judge calibration. EM0011U ECT 4 to 6 · ECS 12 · CM 1, 4 to 5 · GP 5 · RM0010U RM000000SXP005X, RM000000O66004X, RM000001ACC000X.

From | signal | color | through | to

- Fuses, right side panel GAUGE2-10A | VCC | R-L | 3E-3 > Ia4-6 > IN2-14 > EB1-11 | Speedometer sender V2-1
- Ground ED ED | GND | BR | EB1-9 | Speedometer sender V2-2
- Speedometer sender V2-3 | OUT | R-G → SB | EB1-10 > IX1-6 | Combination meter C15-15 | Changes after IX1-6 → SB | R-G from V2-3 through EB1-10 changes to SB at IX1-6 for C15-15.
- Combination meter C15-16 | SPD | SB → V | J14-B > 2Q-70 > 2E-28 | Engine ECU E8-8 | Changes after 2E-28 → V | SB from C15-16 through J14 group B to 2Q-70. The branch leaves 2E-28 as V for E8-8.
- Ground ED ED | GND | BR → SB | IX1-8 | Combination meter C15-1 | Changes after IX1-8 → SB | BR from ED to IX1-8 changes to SB on the meter side to C15-1.

Measure at | condition | correct value

- Speedometer and ECM speed data | Compare using a safe workshop recording | Readings should follow the same speed changes. Use a calibrated tester for gauge accuracy.
- SPD E8-8 to E1 E7-1 | Ignition on, workshop recording | Repeating pulses with rotation. ECM waveform 6 uses 5 V/div and 20 ms/div at 40 km/h.
- Sender and meter ground | Power off, confirm both return paths to ED | V2-2 through EB1-9 and C15-1 through IX1-8
