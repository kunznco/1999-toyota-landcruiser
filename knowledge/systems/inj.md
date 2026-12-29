# Air injection

After a cold start, the engine gets extra fuel, and the converters are still cold. An electric pump blows fresh air into the exhaust manifolds. The rest of the fuel burns there, and the converters get hot quickly. The pump runs for a short time only.

> The pump and driver carry high current. Never bridge the fuse or apply battery power to a sensor. Obey command time limits. Cool the exhaust and engine, release fuel pressure and isolate the battery before valley access.

## Where the values come from

Sources and limits
U.S. 2006 Land Cruiser, built in 2005. Toyota NCF275U pp. 70 to 73 describes cold operation. EM0011U Engine Control sheets 4 to 7 show A52 to A56, V10 and V11. The pump inspection confirms A55-1 is positive and A55-2 is ground. The P0418 ground line conflicts with both.
Toyota T-SB-0230-12 Rev1 covers 2006 to 07 U.S. trucks with P0412, P0418, P1440 to 45, P2440, P2441 or P2445. Its introduction and Toyota’s P2445 diagnostic branch agree on stuck OFF. Ignore the contradictory title in the reference list. The bulletin’s one-bolt torque cannot be transferred to the Land Cruiser two-bolt body installation.
Use the 2006 manifold air parts catalog and vacuum piping catalog as fitment leads. Confirm the installed hardware before ordering.
The intake and starter removal articles show six bolts and four nuts. Starter installation §6 gives four and two. Use the manifold drawing and the ten-position intake procedure. The purge VSV drawing and emissions table give 18 N·m despite the intake table’s 7.5 N·m. The air VSV pair uses 7.5 N·m. Match each fastener to its component.
IH8MUD shows the assembly in a 2006 starter valley and an air injection repair . The hose bends, fastener placement and animated movements are illustrations. Use Toyota’s component plates for service.
Early DTC chart and fail-safe · RM000000SXM005X, RM000000SXT007X
Electric valve, pump and driver · RM00000133U004X, RM0000013TK004X, RM0000013TL004X, RM000001BIU001X
Bank operation and VSVs · RM000001BRE001X, RM000001BRF001X, RM000001BRG001X
A54, vacuum tests and conflicting references · RM000001BIT001X, RM0000018KG000X, RM000000SXP005X, RM0000019V3000X
Air pump component tests and reassembly · RM0000017XM001X, RM0000017XD001X, RM0000017XN001X
Fuel release, fittings and leak test · RM0000018R6000X, RM0000018RB000X, RM0000018R8000X, RM0000018R7000X
Intake, purge and torque references · RM0000018IV000X, RM0000018IW000X, RM0000018IT000X, RM0000018RA000X, RM0000018C4000X, RM0000019V4000X, RM0000019V6000X
Air pump, valves, tubes and driver · RM0000018C2000X, RM0000017XF001X, RM0000017XC001X
Cold drain, refill and bleed · RM000001A4O000X
Starter access comparison · RM00000188K000X, RM00000188L000X, RM00000188I000X

## Operation

**Warm engine**  
Once injection has ended, the pump is off and the three air valves close. They isolate the pump from exhaust pulses. The air passage in the rear coolant joint is separate from the coolant itself.

**Cold start**  
On an eligible cold start, the driver powers the pump and electric valve. Two VSVs apply vacuum to open the rear valves. Air reaches both exhaust manifolds. Toyota gives coolant at 5 to 45 °C (41 to 113 °F) and intake air at least 5 °C (41 °F) as operating conditions.

**The ECU tests itself**  
The ECM compares pressure and exhaust pulsation during several phases. With the pump running and both rear valves shut, pressure builds with little pulsation. Opening the valves should change pressure and transmit exhaust pulses.

**Test 5 · left**  
Manual operation 5 on a warm engine. The left valve opens. Expect bank 1 A/F at least 18, bank 2 about 14.5. Observe the tester limits below.

**Test 6 · right**  
Manual operation 6 on a warm engine. The right valve opens. Expect bank 2 A/F at least 18, bank 1 about 14.5. Observe the tester limits below.

**A valve stays open**  
Example with the left valve and electric valve leaking. Exhaust pulses can reach the pump when air injection is off. Check P1441 and P2440, valve seating and vacuum controls. Check both banks if P2440 appears.

**The pump does not run**  
The pump is commanded but little pressure develops. Check the 50 A AIR PUMP fuse, pump, driver, sensor and hoses. P0418 identifies the control circuit. P2445 means stuck off or insufficient air.

## Checks, limits and tables

Secondary air checks
Check | 2006 U.S. reference
Manual tester limits | 5 seconds per command, at least 30 seconds between checks, at most four tests per trip. After battery reconnection wait 7 minutes with ignition ON or engine running. Obey WAIT. For ERROR or AI STATUS NG stop the engine for 10 minutes. Switch off at the end.
A54 pressure sensor | Ignition ON, engine stopped. AIR PMP PRS (A) should be 45 to 135 kPa absolute. Compare with local atmospheric pressure. Inspect the small hose, 5 V reference, signal and sensor ground.
P2445 manual check | Warm engine at idle. PRESSURE below 2.5 kPa for operation 1 and at least 5 kPa for operation 2. The tester uses a separate pressure-change display.
Pressure with exhaust pulses | Open valves transmit pulses to the sensor. In the pump-on test a closed exhaust path builds pressure with little pulsation. The ECM checks several phases to distinguish sticking valves.
Bank checks | Left is bank 1 and right is bank 2 as seated in the truck. Operation 5 opens bank 1, operation 6 opens bank 2. Expect A/F at least 18 open and about 14.5 closed.
A55 pump | Unplugged, across 1 to 2, 0.4 to 1.0 Ω. Account for meter lead resistance. Confirm pin 1 red power and pin 2 brown return before any circuit checks.
A56 electric valve | Unplugged, across 1 to 2, 4.5 to 5.5 Ω. Port A to B should be closed with power off.
V10 and V11 vacuum solenoids | Unplugged, across 1 to 2, 33 to 39 Ω at 20 °C (68 °F). Pin 1 of each harness plug has at least 9 V to body with ignition ON in the P1440/P1443 check.
Rear diaphragm valves | Each actuator hose should hold 30 kPa vacuum. On the bench that vacuum at A opens B to C. Test each side.
Do not mix voltage references | The on-vehicle article specifies AIP to E2 at 1.0 to 2.2 V. The ECM table specifies AIP to E1 at 3.0 to 3.6 V. Resolve the reference and use the dedicated P2430 to 33 scan test before judging the sensor.
VSV insulation discrepancy | Terminal to ground minimums differ. The P1440/P1443 procedure says 10 kΩ, air pump inspection 1 MΩ and early emissions data 10 MΩ. Keep the exact procedure and vehicle in view. Resolve borderline results before replacing parts.
Replacement references by VIN
Check | 2006 U.S. reference
Pump | 17600-0F010, one assembly. Inspect the two air hoses, bracket and three isolators before ordering.
Electric valve | 25710-50022. Check A56, the pressure sensor and its hose separately.
Two rear valves | Bulletin No. 1 is 25720-50011 and No. 2 is 25720-50020. The repair manual calls both rear valves “No. 2”. Confirm each side by VIN, flange and nipple.
Air tube seals | 17377-50010 × 4 at the two rear valves and 17376-50010 × 2 at the exhaust manifolds when all six joints are opened.
Intake gaskets | 17171-50030 × 2. Renew both and the two fuel damper gaskets whenever disturbed.
Air injection driver | T-SB-0230-12 Rev1 lists 89580-34012 for the earlier 89581-71010 and 89581-34041. Verify the module and mounting hardware by VIN.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Find an air injection fault

**A · 2006 U.S. Toyota reference**

RM0010U · Secondary air diagnostics and Toyota bulletin

Use the branch matching your stored codes. Active checks are for a trained operator with a compatible Toyota tester. A cold-start check and a warm manual test have different conditions.

> The pump and driver carry high current. Never bridge the fuse or apply battery power to a sensor. Obey command time limits. Cool the exhaust and engine, release fuel pressure and isolate the battery before valley access.

SFI DTC chart and fail-safe, P0412/P0418, P1440 to 45, P1613, P2430 to 33, P2440 to 45 articles as listed. Bulletin steps 1 to 10.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Park in P, apply the parking brake, chock the wheels and work outdoors. Save stored and pending codes, freeze-frame data, coolant and intake temperatures before clearing anything. Use the air code table to select the Toyota branch. · RM000000SXM005X SFI DTC table · select the stored codes
2. Resolve companion faults as the specified DTC chart directs. Address other faults first for P2444 or P2445. Pressure faults can imitate valve or pump faults. Power may be limited with P1441, P1444 or P2430 to P2433. Avoid driving with unsafe power loss. · RM000001BIU001X Step 1 · other DTCs first, see also fail-safe chart
3. Inspect the hoses, clamps and electrical plugs when cold. Inspect the 50 A AIR PUMP fuse and both driver connectors. Switch off, isolate the negative cable and wait 90 seconds before unplugging high-current circuits. Never bridge the fuse. · EW-ECS Sheet 4 · driver, fuse and feeds
4. For P0412, P0418 or P1613 use the driver circuit diagram. Verify its battery feed, switched supply and EE ground. Inspect ECM commands SIP and SIV and feedback DI using the DTC waveform test. A command alone cannot prove the pump ran. · RM0000013TL004X Steps 2 to 8 · commands, feedback and power
5. For P2430 to P2433 inspect the small A54 hose and harness. Verify VC, AIP and E2 continuity per the pressure-sensor branch first. With power restored, ignition ON and engine stopped, compare AIR PMP PRS (A) with local atmospheric pressure. Toyota’s test range is 45 to 135 kPa absolute. · RM000001BIT001X Steps 1 to 2 · data list, absolute pressure
6. For P1440 or P1443 check V10 for bank 1 or V11 for bank 2. In the disconnected harness test terminal 1 must have at least 9 V to body with ignition ON. Switch off and isolate power before resistance tests. Check the ECM control line and coil using the table below. · RM000001BRE001X Steps 1 to 3 · switch supply, wiring and coil
7. For a vacuum-operated rear valve, mark its hose at the VSV and disconnect it. Pull 30 kPa vacuum through that hose with a hand pump. It should hold and the valve should make a sound on release. Check for a leaking hose before condemning the valve. Repeat for the other bank. Restore all connections. · RM0000018KG000X Steps 3(a) to (d) · both banks
8. For component tests under the manifold, use the full fuel, cooling and intake access in “Replace the air pump and the valves”. With power isolated, unplug the devices. Zero the meter leads. Measure across pins 1 to 2 on each component. The A55 pump should read 0.4 to 1.0 Ω. The A56 electric valve should read 4.5 to 5.5 Ω. Do not run the engine with the intake removed. · RM0000013TK004X Step 1 · use P0412 step 1 for A56
9. A55-1 is the red driver feed. A55-2 is the brown return to EN, per EM0011U and the pump inspection. A P0418 ground test names terminal 1 in error. Confirm connector orientation and the actual circuit. Never ground or jump the feed. · EW-ECS Sheet 4 · A55, compare pump inspection 1 and P0418 step 2
10. Only if the selected article calls for a manual test, fully reassemble first. Secure all connections and confirm there are no leaks. Warm the engine, switch off, connect the tester at DLC3, then start and idle outdoors. Keep clear of the fan and belts. · RM000001BIU001X Steps 2(a) to (f) · manual test setup
11. Before any AIR INJ CHECK, limit each command to 5 seconds. Allow at least 30 seconds between tests, longer if hot, and no more than four tests per trip. After reconnecting the battery, wait 7 minutes with ignition ON or engine running first. · RM000001BIU001X Step 2(f) · time and repetition notices
12. Obey WAIT. For ERROR or AI STATUS NG, stop the engine for 10 minutes before retrying. Never force a test, repeat it to heat the pump or bypass a lockout. Switch the ignition OFF when the check ends. · RM000001BIU001X Step 2(f) · WAIT, ERROR and finish
13. P2445 alone uses System Check → AIR INJ CHECK → Manual. Select operation 1 with the pump off and all valves closed. Read PRESSURE below 2.5 kPa. Observe the wait, then use operation 2 with pump on and all valves open. Expect at least 5 kPa. These are pressure changes, not AIR PMP PRS (A). · RM000001BIU001X Step 2(f) · operations 1 and 2 for P2445 alone
14. In the bank test, operation 5 opens the electric and left bank valves only. Operation 6 swaps to the right bank. Follow the same limits. Each open bank should read A/F 18 or more and the closed bank about 14.5. Confirm vacuum routing, plugs and valve response before replacement. · RM000001BRF001X Step 7 · operations 5 and 6, also see RM000001BRG001X step 5
15. Turn the ignition OFF at the end of the active check. Use the results to follow the selected SFI decision tree, including the stuck-on branch for P2444. Complete the diagnosed repair. For the 11 bulletin codes continue with Toyota’s confirmation below. · RM000001BIU001X Step 1 · branch B to step 7, P2444
16. For the bulletin codes, finish the repair before clearing any remaining codes. In Techstream open Data List → All Data and select Secondary Air Control VSV, 2nd Air System Status and MIL. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 7 · steps 2 to 4
17. Start the cold engine outdoors. Watch for both secondary air items to switch ON. If they do not, allow the engine to cool and retry. An inhibited cycle cannot confirm success. Check the MIL and scan again. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · step 5
18. If the MIL lights or a code returns, read all codes first. At step 6 of T-SB-0230-12 Rev1, Toyota specifies a new driver if P0418 or P2445 is present at this recheck. Follow the individual diagnostic article for other faults. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · step 6
19. Inspect the inlet, short hose, electric valve, sensor hose, long hose and downstream passages as directed. Filter fragments or broken impeller material call for a new pump. Remove contamination from affected parts and replace parts that remain damaged or fail their tests. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 7 to 9
20. After any required debris inspection and repairs, clear the repaired faults. Road-test only when safe, then recheck pending and current codes. Confirm another eligible cold start. Stop for reduced power, leaks or abnormal noise. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 5 and 10

#### Related repairs

- [Air injection](inj.md) · Replace the air pump and the valves
- [Air injection](inj.md) · Replace the driver

#### Scope and references

Verified all 17 early-build air codes, bank assignments, command time limits, absolute and relative pressure displays, and bulletin retest. The P0418 ground line conflicts with the wiring diagram and pump bench polarity. Two voltage references and three VSV insulation thresholds also differ.

- RM000000SXM005X · SFI System • Diagnostic Trouble Code Chart
- RM000000SXT007X · SFI System • Fail-Safe Chart
- RM00000133U004X · SFI System • P0412
- RM0000013TK004X · SFI System • P0418
- RM000001BRE001X · SFI System • P1440,P1443
- RM000001BRF001X · SFI System • P1441,P1444,P2440
- RM000001BRG001X · SFI System • P1442,P1445,P2441
- RM0000013TL004X · SFI System • P1613
- RM000001BIT001X · SFI System • P2430-P2433
- RM000001BIU001X · SFI System • P2444,P2445
- RM0000018KG000X · AIR Pump • ON-Vehicle Inspection
- RM0000017XD001X · AIR Pump • Inspection
- RM000000SXP005X · SFI System • Terminals OF ECM
- RM0000019V3000X · 2UZ-FE Emission Control • Service Data
- [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) · Toyota • T-SB-0230-12 Rev1 • 2006 to 07 U.S. Land Cruiser • pp. 2, 7 to 8
- RM0000018C2000X · AIR Pump • Components
- RM0000017XF001X · AIR Pump • Removal
- RM0000018UQ000X · Repair Instruction • Initialization
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear

### Replace the air pump and the valves

**A · 2006 U.S. Toyota reference**

RM0010U · Air pump, electric valve, vacuum valves and tubes

Remove only the assemblies required by diagnosis. The rear air valves bolt to the rear water joint. The joint stays installed for this procedure. Keep the four tabbed valve gaskets and two manifold gaskets distinct.

> The pump and driver carry high current. Never bridge the fuse or apply battery power to a sensor. Obey command time limits. Cool the exhaust and engine, release fuel pressure and isolate the battery before valley access.

Air pump §§1 to 11, disassembly, inspection, reassembly and installation §§2 to 14. Intake VSV removal §8 and installation §2. Toyota bulletin steps 2 to 10.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Confirm the fault, parts and new seals before opening the engine. Work on a fully cold vehicle with no sparks or flame nearby. For the driver alone, use “Replace the driver” and leave the fuel system closed. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Pages 1 to 3 · applicability and diagnosis
2. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Step 1(a) to (g) · pressure release
3. Switch off, isolate the negative battery cable again and wait at least 90 seconds. Wear eye protection, keep ignition sources away and capture residual fuel. Shield each joint with a clean cloth as you open it. · RM0000018IW000X Step 2
4. Wait until the engine and radiator are fully cold. Follow the coolant change procedure for cover access and draining. Remove the cap, open the radiator drain and both block drains, and collect the coolant safely. · RM000001A4O000X Step 1 · cold drain
5. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a) · cover
6. At the upper end of the hose to the frame, take off the return pipe clamp. Clean the joint. Disconnect by hand. If stuck, pinch the connector and work the pipe gently in and out. Keep tools off. Check the sealing faces and bag both ends. Leave the pipe bolted to the manifold. · RM0000018RB000X Step 9(a) to (e) · disconnect hose only
7. Place an absorbent cloth beneath the left delivery pipe. Loosen the pulsation damper slowly and shield the fitting. Remove the damper, upper gasket, main hose eye and lower gasket. Discard both gaskets and protect open connections. · RM0000018RB000X Step 5(a) · main hose and damper
8. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Step 3 · intake connector
9. Unplug the purge VSV and disconnect its canister line. Detach the crankcase ventilation hose at the left PCV valve. Label both air VSV plugs and rear vacuum lines by bank, then disconnect them. · RM0000018IW000X Step 8 a to b
10. Disconnect the vacuum reference at the fuel pressure regulator. Mark the hose and free it from the lift path. Distinguish the small vacuum connection from the fuel return. · RM0000018IW000X Step 8 b
11. Label and unplug the throttle sensor and motor connector, all eight injector connectors, the coolant temperature sensor and the engine plug at the top of the ACIS lead (V9). Check for any other wires. Release locks by hand. · RM0000018IW000X Step 8 a
12. Mark both coolant bypass hoses at the throttle body, release their clamps and detach them. Catch coolant, close the hose ends and check the nipples for damage. · RM0000018IW000X Step 8 c
13. Release both clips on the right delivery pipe, then the wire bracket and No. 1 hanger clips. Record the routing. Tag the two head grounds and remove their bolts. Keep each ground with its hardware. · RM0000018IW000X Step 8 d to h
14. Release the wire protector at the intake and head. Record the throttle cover bracket, wire bracket and harness bolt locations against the intake drawing. Remove the brackets as needed and support the loom clear. · RM0000018IW000X Step 8 e to i
15. Verify both fuel connections, vacuum lines, grounds, harness retainers and throttle hoses are free. Remove the six manifold bolts and four nuts evenly over several passes. Save all ten fasteners. · RM0000018IW000X Step 8 j
16. Lift the manifold squarely with the throttle, rails, injectors and attached components as a unit. Stop at any resistance. Support it clear of the sealing faces and cover all eight intake ports immediately. · RM0000018IW000X Step 8 j
17. Discard both manifold gaskets. Account for every tool, nut and clip. Clean the mating surfaces without letting debris or liquid enter any port. · RM0000018IW000X Step 8 j
18. The manifold is now on the bench. If the air VSV set needs service, remove its two bolts and mark both vacuum connections. Inspect the small hoses and test each VSV. Keep the parts indexed by bank. · RM0000017XF001X Steps 9(a) to (b) · VSV set
19. With battery power isolated, release the No. 2 air hose at the electric valve. Free its clips, the pump lead A55, valve plug A56 and pressure sensor plug A54. Check that no harness crosses the bracket. · RM0000017XF001X Steps 10(a) to (c) · unplug and isolate
20. Remove the four bracket fasteners. The component plate shows two nuts and two bolts. Lift out the pump with its bracket, short hose, electric valve and sensor. Keep the rubber pump mounts intact. · RM0000018C2000X Plate 3 · see also pump removal 10(d)
21. Inspect the inlet, short hose, electric valve, sensor hose, long hose and downstream passages as directed. Filter fragments or broken impeller material call for a new pump. Remove contamination from affected parts and replace parts that remain damaged or fail their tests. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 7 to 9
22. For pump or electric valve service, place the bracket assembly securely on a clean bench. Leave the motor and impeller inside the pump. Replace the assembly if damaged. Skip separation of sound parts that will stay together. · RM0000018C2000X Plate 4 · pump subassemblies
23. For disassembly, release both ends of the short pressure pickoff hose. Remove the two small bolts and lift the pressure sensor off the electric valve. Protect the hose fittings. · RM0000017XM001X Steps 1(a) to (b)
24. Remove the two electric valve bolts from the bracket. Slide back the No. 1 hose clips and free the short air hose from the valve and pump. Inspect the hose bore, valve ports and clips. · RM0000017XM001X Steps 2(a) to (b)
25. If bench testing is needed, follow Toyota’s isolated component inspection with suitable protected equipment away from fuel. The electric valve should block A to B unpowered and pass air when energized. Do not apply battery voltage to the pressure sensor. · RM0000017XD001X Steps 1 to 2 · isolated pump and electric valve
26. For pump-only service with both rear valves, tubes and hoses confirmed clean and functional, leave their joints intact and resume at the No. 1 hose installation. Otherwise verify access behind the engine before releasing any exhaust joint. · RM0000017XF001X Steps 10 to 11 · check scope before removing tubes
27. With the exhaust cold, support the two curved No. 3 air tubes. Remove the four nuts at the two exhaust manifolds. Free each tube and discard both flat manifold gaskets. · RM0000017XF001X Step 11(a)
28. Remove both bolts at each rear switching valve, four total. Lift away both tubes and discard the two valve-end gaskets. Keep each tube indexed to its bank. Protect the ports and keep debris out. · RM0000017XF001X Step 11(b)
29. Label the vacuum lines by bank. Support each diaphragm valve, remove its two bolts and detach it from the rear joint. Remove both gaskets and the vacuum hoses. Keep the valves and hose routing identified. · RM0000017XF001X Steps 11(c) to (d)
30. On the bench, each rear valve must block B to C at rest. Apply 30 kPa vacuum to port A with a hand pump. Check for flow from B to C and closure on release. Use the port drawing, clean test air and the correct bank for each valve. · RM0000017XD001X Steps 3(a) to (b) · diaphragm valve
31. Reconnect the two vacuum hoses to the matching diaphragm valves. Fit each valve to the rear bypass joint with a new gasket and two bolts. Tighten all four bolts to 10 N·m (7 ft·lbf). · RM0000017XC001X Steps 2(a) to (b)
32. Set the two No. 3 air tubes against the switching valves with two new valve-end gaskets. Check the fit at both manifolds. Torque the four valve-end bolts to 10 N·m (7 ft·lbf). · RM0000017XC001X Step 2(c)
33. Fit two new flat manifold gaskets, one per tube. Secure the tubes without forcing them into alignment. Tighten the four manifold nuts to 10 N·m (7 ft·lbf). Verify six new seals total if both valves and tubes came off. · RM0000017XC001X Step 2(d)
34. Seat the short No. 1 air hose on the pump and electric valve. Position both clips. Bolt the valve to the bracket with two bolts at 16 N·m (12 ft·lbf). · RM0000017XN001X Steps 1(a) to (b)
35. Refit the pressure sensor with two bolts at 5.0 N·m. Reconnect the small pressure hose between sensor and electric valve without kinks. Use the metric value because Toyota’s secondary units differ. · RM0000017XN001X Steps 2(a) to (b)
36. Set the pump and bracket over their mounts without pinching the loom. Refit all four bracket fasteners in their original positions and tighten to 16 N·m (12 ft·lbf). · RM0000017XC001X Step 3(a) · see air pump plate 3
37. Seat the No. 2 air hose at the electric valve and rear gallery nipple. Restore its clamps and check clearance from the starter and coolant pipe. Lock A54, A55 and A56, then secure the leads. · RM0000017XC001X Steps 3(b) to (d) · reconnect leads and hose
38. If removed on the bench, mount the air VSV pair to the intake with both bolts at 7.5 N·m (66 in·lbf). Restore the marked hoses as you refit the manifold. Keep the rear vacuum lines distinct. · RM0000017XC001X Steps 4(a) to (b)
39. Clean and dry the mating surfaces. Account for and remove all intake port covers. Align two new intake gaskets with the heads and manifold. Keep wires and hoses out of the joint. · RM0000018IT000X Step 2 a
40. Lower the assembly squarely, keeping the seals in position. Start all six bolts and four nuts by hand. Tighten uniformly in several passes to 18 N·m (13 ft·lbf) using the intake installation article. · RM0000018IT000X Step 2 b to c
41. Refit the throttle cover bracket and separate single wire bracket at 7.5 N·m (66 in·lbf) each, per the intake drawing. Reattach the protector, both clean head grounds, loom clips and all wiring supports in their original locations. Confirm the individual protector and ground bolt settings separately. · RM0000018IT000X Step 2 d to h
42. Reconnect both throttle coolant hoses and seat their clamps. Restore both right-rail wire clips. Reconnect the throttle, coolant sensor, eight injectors, ACIS at V9 and any other marked plugs. Check the connector locks. · RM0000018IT000X Step 2 i to j and l
43. Connect the purge line to its original port and reconnect the purge VSV. Seat the ventilation hose at the PCV valve. Restore the two air VSV plugs and matching vacuum hoses to the correct banks and check the supply hose. Verify all vacuum connections against the as-found layout. · RM0000018IT000X Step 2 k to l
44. Reconnect the fuel pressure regulator vacuum hose at the correct port. Check it for damage and kinks. · RM0000018IT000X Step 2 k
45. Install the main hose eye on the left rail between two new gaskets. Start the pulsation damper by hand. Tighten to 39 N·m (29 ft·lbf) directly or 33 N·m (24 ft·lbf) with SST 09612-24014 and a 30 cm torque wrench as illustrated. Use only one setting. · RM0000018R8000X Step 6(a) to (c) · direct vs. SST
46. Check the upper return joint for dirt or damage. Align the pipe with the connector and push straight in until it clicks. If tight, use a trace of fresh engine oil on the pipe tip. Tug to verify, then install the pipe clamp. · RM0000018R8000X Step 2(c) to (g) · upper return joint only
47. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Step 3(a) to (b) · intake connector
48. With the engine cold, close the radiator drain by hand and tighten both block drain plugs to 12.7 N·m (9 ft·lbf). Follow “Change the coolant” through filling and cap installation. Do not start yet. · RM000001A4O000X Step 2(a) to (f) · before starting
49. Confirm all fuel joints, wiring and the filler cap are secure. Remove any spilled fuel and ventilate fully before restoring power. With ignition off, reconnect the negative battery cable. Keep the engine off for the leak check. Defer movement and calibration until checks and reassembly are complete. · RM0000018R7000X Step 2(f) to (g) · restore power for leak check
50. Connect a Toyota-capable tester to DLC3. With ignition ON and engine stopped, command Active Test → Fuel Pump → SPD. Look for the damper screw to rise and inspect every disturbed joint. If fuel leaks, stop the pump test and turn the ignition off immediately. Do not crank or restart. Keep fittings closed and arrange professional pressure relief and repair. · RM0000018R7000X Step 1(a) to (b) · leak check
51. End the fuel pump command, switch off and disconnect the tester. With the lines dry, refit the service cover, carpets, trim and second-row seats as in “Release the pressure”. Torque all four floor bolts per seat to 37 N·m (27 ft·lbf) and check belts and latches. · RM0000018Y5000X First plate · floor bolts, trim and covers
52. Keep clear of moving parts. Start outdoors, immediately recheck fuel and coolant joints, then finish the coolant bleed and cold recheck in “Change the coolant”. Stop immediately for leaks, fuel odor or overheating. Check for intake leaks and stored codes. · RM000001A4O000X Steps 2(g) to (i) and 3 · bleed and recheck
53. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). · RM0000017FJ001X Step 4(a) · engine cover
54. Restore settings and verify all required initializations. Confirm the engine starts and idles correctly, the gauges and warning lamps behave normally, and no line rubs or leaks. · RM0000018UQ000X Step 1 · applicable initialization
55. For the bulletin codes, finish the repair before clearing any remaining codes. In Techstream open Data List → All Data and select Secondary Air Control VSV, 2nd Air System Status and MIL. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 7 · steps 2 to 4
56. Start the cold engine outdoors. Watch for both secondary air items to switch ON. If they do not, allow the engine to cool and retry. An inhibited cycle cannot confirm success. Check the MIL and scan again. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · step 5
57. If the MIL lights or a code returns, read all codes first. At step 6 of T-SB-0230-12 Rev1, Toyota specifies a new driver if P0418 or P2445 is present at this recheck. Follow the individual diagnostic article for other faults. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · step 6
58. After any required debris inspection and repairs, clear the repaired faults. Road-test only when safe, then recheck pending and current codes. Confirm another eligible cold start. Stop for reduced power, leaks or abnormal noise. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 5 and 10

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure
- [Cooling](coo.md) · Change the coolant

#### Scope and references

Matched the two-bolt and two-nut pump mount to the plate. Traced the A54 hose, electric valve, two VSVs, two rear valves and paired No. 3 tubes. Verified six seals if all three joints on both banks are opened. Added fuel and coolant checks before running.

- RM0000018C2000X · AIR Pump • Components
- RM0000017XF001X · AIR Pump • Removal
- RM0000017XC001X · AIR Pump • Installation
- RM0000017XM001X · AIR Pump • Disassembly
- RM0000017XD001X · AIR Pump • Inspection
- RM0000017XN001X · AIR Pump • Reassembly
- RM0000018KG000X · AIR Pump • ON-Vehicle Inspection
- RM0000018IW000X · Vacuum Switching Valve • Removal
- RM0000018IT000X · Vacuum Switching Valve • Installation
- RM0000018IV000X · Vacuum Switching Valve • Components
- RM0000018RA000X · Fuel Injector • Components
- RM0000018C4000X · Vacuum Switching Valve • Components
- RM0000019V4000X · 2UZ-FE Emission Control • Torque Specifications
- RM0000019V6000X · 2UZ-FE Intake • Torque Specifications
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM000001A4O000X · Coolant • Replacement
- RM0000018UQ000X · Repair Instruction • Initialization
- RM00000188K000X · Starter • Components
- RM00000188L000X · Starter • Removal
- RM00000188I000X · Starter • Installation
- RM000001EYP000X · 2UZ-FE Starting • Torque Specifications
- RM0000018R6000X · Fuel System • Precaution
- RM0000018RB000X · Fuel Injector • Removal
- RM0000018R8000X · Fuel Injector • Installation
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018Y5000X · Fuel Pump • Components
- RM000001FZ6000X · Seat • Torque Specifications
- RM000001A8M000X · Rear NO. 1 Seat Assembly (for LH Side) • Installation
- RM000001A8R000X · Rear NO. 1 Seat Assembly (for RH Side) • Installation
- [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) · Toyota • T-SB-0230-12 Rev1 • 2006 to 07 U.S. Land Cruiser • pp. 2, 7 to 8
- [MUD-AI](<https://forum.ih8mud.com/threads/i-know-a-lot-of-06-07-owners-bypass-the-sai-system-when-it-starts-to-go-bad-im-going-to-try-to-fix-it.1325897/>) · IH8MUD • 2006 to 07 air injection access and hose photos
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6

### Replace the driver

**A · 2006 U.S. Toyota reference**

RM0010U · Two-connector driver and T-SB-0230-12 Rev1

Use the production-specific mounting illustration. Toyota specifies 19.5 N·m at the two Land Cruiser body fasteners and shows 7.5 N·m for a single driver fastener in the cross-model bulletin.

> The pump and driver carry high current. Never bridge the fuse or apply battery power to a sensor. Obey command time limits. Cool the exhaust and engine, release fuel pressure and isolate the battery before valley access.

Air pump removal §12 and installation §1, P0418, P1613, P2444/P2445 and bulletin pp. 2, 7 to 8.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Verify the driver diagnosis. The bulletin calls for replacement when P0418 or P2445 remains at step 6 after the initial repair and cold operating check. Check power, EE ground, connectors, control wiring and feedback first. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 5 to 6
2. Save codes, freeze-frame data and settings. Switch the ignition and lights off. Disconnect and isolate the negative battery cable, then wait at least 90 seconds for the SRS reserve power to discharge. · RM0000017XF001X Step 2 · battery and reserve power
3. Identify the finned module on the left inner apron. Compare its label, bracket, bolt arrangement and both plugs with the replacement and VIN. The bulletin lists 89580-34012 after 89581-34041 and 89581-71010. Resolve any mounting mismatch before removing it. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 2 · parts table
4. Release the locks on A52 and A53 and disconnect both plugs. Check for heat damage, corrosion or backed-out terminals. A52 has a direct battery supply through the AIR PUMP fuse. Keep it insulated. · RM0000017XF001X Step 12(a) · two connectors
5. Support the complete module and bracket. Remove the two mounting bolts shown in the Land Cruiser air pump drawing. Lift the assembly clear without pulling the harness. · RM0000017XF001X Step 12(b) · two body bolts
6. For that two-bolt body mount, refit both bolts at 19.5 N·m (14 ft·lbf). The bulletin’s one-bolt picture specifies 7.5 N·m (66 in·lbf). If the hardware differs, verify current Toyota instructions by VIN before tightening. · RM0000017XC001X Step 1(a) · confirm the two-bolt body mount
7. Seat and lock both plugs. Route the harness without chafing, refit the covers and confirm the AIR PUMP fuse and holder are sound. · RM0000017XC001X Step 1(b) · both plugs
8. With the ignition off, reconnect the negative battery cable. Perform the applicable initialization checks, restore settings and check warning lights. · RM0000017XC001X Steps 10 to 11 · power and initialization
9. For the bulletin codes, finish the repair before clearing any remaining codes. In Techstream open Data List → All Data and select Secondary Air Control VSV, 2nd Air System Status and MIL. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 7 · steps 2 to 4
10. Start the cold engine outdoors. Watch for both secondary air items to switch ON. If they do not, allow the engine to cool and retry. An inhibited cycle cannot confirm success. Check the MIL and scan again. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · step 5
11. Check for current and pending codes. If a fault returns with the new driver, resume the Toyota diagnostic branch, including debris checks when indicated. Confirm the repaired condition with a safe road test and another eligible cold start. · [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) Page 8 · steps 6 to 10

#### Scope and references

Verified apron location, live 50 A supply, two plugs, two body bolts and the P0418/P2445 retest. Flagged revised part and single-bolt illustration for a VIN and hardware check.

- RM0000017XF001X · AIR Pump • Removal
- RM0000017XC001X · AIR Pump • Installation
- RM0000018C2000X · AIR Pump • Components
- RM0000013TK004X · SFI System • P0418
- RM0000013TL004X · SFI System • P1613
- RM000001BIU001X · SFI System • P2444,P2445
- [T-SB-0230-12-R1](<https://static.nhtsa.gov/odi/tsbs/2012/SB-10061665-2280.pdf>) · Toyota • T-SB-0230-12 Rev1 • 2006 to 07 U.S. Land Cruiser • pp. 2, 7 to 8
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6

## Symptoms

### Check-engine light with little power

1. Save all codes and freeze frames. Restricted throttle can accompany pressure or stuck-open codes. Park safely if acceleration is impaired.
2. Use the fault procedure. Confirm the actual fault and repair it before clearing any codes.

### No pump sound after starting

1. Confirm coolant and intake conditions and check tester commands before deciding the pump is faulty.
2. Inspect the AIR PUMP fuse, driver power and ground, and pump feed. Use the P2445 branch for inadequate pressure.

### The pump keeps running or scrapes

1. Switch off and keep clear. A running pump can overheat. Avoid touching a live connector or hot fuse.
2. P2444 calls for the stuck-on branch. Check whether the signal and actual pressure agree. Inspect for debris when required.

### The fault returns after repair

1. Check hose routing, loose plugs, stuck valves, the sensor hose and remaining pump debris.
2. For bulletin codes, check both air status indicators during a cold start. Follow the P0418/P2445 recheck before replacing the driver.

## Trouble codes

- **P0412** · A56 electric switching valve circuit. Test the coil, EN return, driver wiring and command.
- **P0418** · Air pump control circuit. Check A55, its feed and return, and driver diagnostics. Use the bulletin recheck.
- **P1440** · Bank 1 (left) VSV circuit. Check supply, control wire and coil.
- **P1441** · Bank 1 (left) valve appears stuck open. Check for exhaust pulses, a stuck VSV or a leaking diaphragm valve.
- **P1442** · Bank 1 (left) valve appears stuck closed. Inspect vacuum supply, controls, diaphragm and blocked tubes.
- **P1443** · Bank 2 (right) VSV circuit. Check supply, control wire and coil.
- **P1444** · Bank 2 (right) valve appears stuck open. Check for exhaust pulses, a stuck VSV or a leaking diaphragm valve.
- **P1445** · Bank 2 (right) valve appears stuck closed. Inspect vacuum supply, controls, diaphragm and blocked tubes.
- **P1613** · Driver feedback or command disagreement. Verify EE ground, SIP and SIV commands and DI waveform before condemning the driver.
- **P2430** · A54 pressure signal out of range or unstable. Inspect the circuit before testing absolute pressure.
- **P2431** · Pressure reading implausible. Compare AIR PMP PRS (A) with local pressure after checking the circuit.
- **P2432** · AIP remains low, below 0.1 V while running. Check reference, signal and ground.
- **P2433** · AIP remains high, above 4.8 V while running. Check for opens or shorts.
- **P2440** · Pulsation while the system is off suggests an open electric valve and at least one open rear valve. Check both banks.
- **P2441** · Electric valve appears stuck closed. Check for inadequate flow, blocked hoses and rear-valve companion codes.
- **P2444** · Pump appears stuck on. Follow the stuck-on branch and check for a short, driver fault or misleading sensor reading.
- **P2445** · Pump appears stuck off or airflow is too low. Check the fuse, hoses, pump, driver and sensor. Use the bulletin recheck.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Driver, pump and electric valve

A52-1 stays live through AIR PUMP 50 A. A55-1 is the pump feed and A55-2 returns to EN per the wiring and pump test. The P0418 ground step conflicts. Never ground A55-1. Isolate power before unplugging. Use the shop scan routine only and respect cooling limits. EM0011U ECS 2, 4 to 5 · GP 5 · overall 4 sheet 3 · RM0010U RM000000SXP005X, RM00000133U004X, RM0000013TK004X, RM0000013TL004X, RM000001BIU001X, RM0000017XD001X.

From | signal | color | through | to

- Air pump fuse, No.8 box out | BATT | W → L | EG1-7 | Air injection driver A52-1 | Changes after EG1-7 → L | W from the 50 A fuse to EG1-7 changes to L on the A52-1 side.
- EFI relay 1 | +B | B-Y | direct | Air injection driver A53-5
- Ground EE EE | E | W-B | direct | Air injection driver A53-1
- Engine ECU E9-25 | AIRP | L | 5C-8 > 5D-9 | Air injection driver A53-4
- Engine ECU E9-4 | AIRV | R | 5C-7 > 5D-10 | Air injection driver A53-3
- Engine ECU E9-13 | AIDI | W | 5C-5 > 5D-12 | Air injection driver A53-2
- Air injection driver A52-2 | VP | R | ED2-1 | Air pump A55-1 | The red A55-1 feed uses ED2-1 per ECS 4 and overall 4. The starter uses ED2-2 per overall 2. Confirm both cavities before probing.
- Ground EN EN | - | BR | direct | Air pump A55-2
- Air injection driver A53-6 | VV | B-L | ED2-3 | Electric valve A56-1
- Ground EN EN | - | W-B | direct | Electric valve A56-2

Measure at | condition | correct value

- AIRP E9-25 and AIRV E9-4 to E1 E7-1 | Connected, ignition on, ECM terminal reference | 9 to 14 V. The commanded active-test limits use different conditions.
- A52-1 BATT and A53-5 +B to body | P2444/P2445 supply check. A52 and A53 unplugged, harness side, ignition on. | At least 10 V each
- A53-1 E to body | Power off, A53 disconnected, harness side | Below 1 Ω
- A55-1 to A55-2 | Pump unplugged, pump side, compensate for lead resistance | 0.4 to 1.0 Ω
- A56-1 to A56-2 | Electric valve unplugged, component side | 4.5 to 5.5 Ω
- AIR INJ CHECK limits | After battery reconnection allow 7 minutes with ignition on or engine running. Follow WAIT and ERROR prompts. | 5 seconds per check, at most four per trip. Allow several minutes to cool between tests and never less than 30 seconds.
- AIDI E9-13 to E1 E7-1 | Authorized scan check in progress, scope at the ECM | Duty pulses per waveform 16. With AI STATUS NG, stop the engine for 10 minutes before retrying.

### Air pressure sensor

A54 samples the secondary air passage through a small hose. The component and ECM tables give different voltage references and ranges. Use the P2430 to P2433 chart, inspect the hose and wiring and check absolute pressure before deciding whether the sensor is faulty. EM0011U ECS 7 · RM0010U RM000000SXP005X, RM000001BIT001X, RM000001BIU001X, RM0000018KG000X.

From | signal | color | through | to

- Engine ECU E5-23 | VC | L-R | J17-A > EC2-3 | Air pressure sensor A54-3
- Engine ECU E5-32 | AIP | W-L | EC2-1 | Air pressure sensor A54-2
- Engine ECU E5-28 | E2 | BR | J17-D > EC2-4 | Air pressure sensor A54-1

Measure at | condition | correct value

- AIR PMP PRS (A) | After harness checks, ignition ON, engine stopped | 45 to 135 kPa absolute
- E5-23 VC to E5-28 E2 | Ignition ON | 4.5 to 5.5 V
- E5-32 AIP to E5-28 E2 | Ignition ON, air pump inspection §1 | 1.0 to 2.2 V
- E5-32 AIP to E7-1 E1 | Ignition ON, ECM terminal table | 3.0 to 3.6 V

### Vacuum switching valves

V10 controls bank 1 and V11 bank 2. The bank follows the rear valve it operates. Both solenoids are on the right of the intake. This truck uses the pre-January 2006 resistance range. Do not use the later range or the purge valve specification. EM0011U ECS 4, 6 · RM0010U RM0000019V3000X, RM000000SXP005X, RM000001BRE001X, RM0000017S2001X, RM0000018KG000X.

From | signal | color | through | to

- Fuses, left side panel EFI2 | - | SB → B-Y | 2Q-45 > IX2-1 | Vacuum valve, left V10-1 | Changes after IX2-1 → B-Y | SB from 2Q-45 changes to B-Y at IX2-1 for the valve.
- Engine ECU E5-27 | AIV1 | W-G | direct | Vacuum valve, left V10-2
- Fuses, left side panel EFI2 | - | SB → B-Y | 2Q-45 > IX2-1 | Vacuum valve, right V11-1 | Changes after IX2-1 → B-Y | SB from 2Q-45 changes to B-Y at IX2-1 for the valve.
- Engine ECU E5-26 | AIV2 | W-R | direct | Vacuum valve, right V11-2

Measure at | condition | correct value

- V10-1 or V11-1 to body | Ignition ON, disconnected harness side | At least 9 V
- E5-27 AIV1 or E5-26 AIV2 to E7-1 E1 | Ignition ON, connected circuit | 9 to 14 V
- V10 or V11, terminals 1 to 2 | Valve unplugged, 20 °C (68 °F) | 33 to 39 Ω
- Each valve terminal to ground | Unplugged and isolated. Use the article for the branch under test. | P1440/43 minimum 10 kΩ. Air pump inspection 1 MΩ. Early service data 10 MΩ. Resolve conflicting limits before replacement.
