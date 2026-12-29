# Starting and charging

The battery turns the starter motor, and the starter turns the engine. When the engine runs, the drive belt turns the alternator. The alternator powers the truck and charges the battery through the 140 A ALT link. The starter cable connects directly to the positive clamp. Never bridge a blown link.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

## Where the values come from

Sources and limits
U.S. 2006 Land Cruiser built in 2005. See the Toyota owner’s manual pp. 127, 252, 270 to 271 and 341 for charge-lamp action, automatic cranking, starting faults and resting battery voltage.
Toyota EM0011U overall circuit 2 shows the black/white starter feed at ED2-2. The separate Starting sheet labels it ED2-1. Engine Control sheet 4 and overall circuit 4 assign ED2-1 to the red secondary air pump feed. Verify cavity and color on the truck. The live paths show approximate cable and harness routes.
The 9 to 14 V STA test is in the cranking procedure. The ECM terminal reference lists a 6 V minimum. Use the specific test conditions. The starter installation specifies 9.8 N·m for the battery nut despite inconsistent conversions in the component drawing.
Bench reference conflicts. The starting data identifies 35.0 and 34.0 mm as commutator diameters. The armature inspection labels them as undercut. Its separate undercut check gives 0.7 and 0.2 mm. The brush spring is measured by pull scale. Use force units for the 12.7 N minimum, consistent with Toyota’s 1.3 kgf and 2.9 lbf. For alternator brush screws, reassembly §4 gives 1.8 N·m (16 in·lbf). The summary table shows an inconsistent 18 in·lbf.
The generator procedure calls for the steering pump mounting step alone. The radiator article supplies details for removing and replacing the shroud hardware. IH8MUD owners also describe alternate access. This guide follows the factory fan and shroud route.
Check parts by VIN in the 2006 starter , alternator and water outlet catalogs.
The intake and starter removal articles show six bolts and four nuts. Starter installation §6 gives four and two. Use the manifold drawing and the ten-position intake procedure. The purge VSV drawing and emissions table give 18 N·m despite the intake table’s 7.5 N·m. The air VSV pair uses 7.5 N·m. Match each fastener to its component.
IH8MUD shows the assembly in a 2006 starter valley and an air injection repair . The hose bends, fastener placement and animated movements are illustrations. Use Toyota’s component plates for service.
Cranking hold, relay, key and diagnostic signals · RM000000WRO004X, RM00000188M000X, RM000001973000X, RM000000SXP005X, RM000000TA000DX, RM000000T8P00HX
Starter access and installation · RM00000188K000X, RM00000188L000X, RM00000188I000X, RM000001EYP000X
Bench starter tests and assembly · RM0000013XJ003X, RM0000018AT000X, RM00000188J000X, RM0000018AU000X, RM000001EYO000X
Battery, warning lamp and alternator tests · RM00000188S000X, RM00000188V000X, RM000001EYQ000X
Alternator fasteners and access · RM00000188Y000X, RM00000188Z000X, RM00000188W000X, RM000001EYR000X
Alternator workshop parts · RM000001890000X, RM00000188X000X, RM0000018Z4000X, RM000001891000X
Belt, fan shroud and steering pump mounting · RM000000W6S003X, RM000000W6Q003X, RM000000W6P003X, RM000000V2L003X, RM000000V2H003X, RM0000018NZ000X, RM0000018NW000X
Fuel release, fittings and leak test · RM0000018R6000X, RM0000018RB000X, RM0000018R8000X, RM0000018R7000X
Intake, purge and torque references · RM0000018IV000X, RM0000018IW000X, RM0000018IT000X, RM0000018RA000X, RM0000018C4000X, RM0000019V4000X, RM0000019V6000X
Air pump, valves, tubes and driver · RM0000018C2000X, RM0000017XF001X, RM0000017XC001X
Cold drain, refill and bleed · RM000001A4O000X

## Operation

**Off**  
Check open voltage at 20 °C (68 °F) after 20 minutes with the key removed and lights off. The starter battery stud and alternator output remain live even with the key out.

**Start**  
START sends STSW to the ECM. The ECM command passes through the park/neutral switch to the relay and returns as STA. The relay feeds the magnetic switch. Its contacts connect the heavy battery cable to the motor as the pinion engages.

**Key released**  
After you release the key, the ECM can keep cranking until it detects about 500 rpm or the hold expires. The owner’s manual gives about 25 seconds maximum after release and about 30 seconds if held. Turn fully OFF to interrupt cranking.

**In gear**  
Interlock illustration. Outside P or N, the switch opens the relay path. Never test by starting in gear or bridging the switch.

**Engine runs**  
The belt drives the alternator. The no-load charging check applies from idle to 2,000 rpm. The charge lamp should be out. The ECM inhibits starter operation once it detects a running engine.

**Charge warning**  
If the charge warning comes on while driving, stop immediately in a safe place and switch off. The belt may have failed. Get service before continuing. Never remove a battery lead to test the alternator.

## Checks, limits and tables

Battery and charging voltage
Use a DC voltmeter across the battery posts. Keep leads clear of the belt and fan. Enter any readings in volts. Only record a cranking value if the starter actually turns the engine.
After 20 minutes with key out, lights off, 20 °C
While cranking, accessories off
Running, idle to 2,000 rpm, loads off
Battery and charging tests
Check | 2006 U.S. reference
Battery at rest | At 20 °C (68 °F) with the key out and lights off for 20 minutes, 12.6 to 12.8 V indicates fully charged, 12.2 to 12.4 V half charged, 11.8 to 12.0 V discharged. These are reference bands.
Battery under load | Below 9.6 V when the starter actually cranks, recharge and retest or replace as necessary. Check cables and connections first. Never charge a damaged or frozen battery.
Lamp check | Charge indicator on with key ON, out once running. Stop safely at once if it illuminates while driving.
Output with loads off | Idle to 2,000 rpm. Target 13.2 to 14.8 V and no more than 10 A. Use a suitable battery and generator tester for current readings. Never connect an ammeter across the battery or remove a cable while running.
Loaded at 2,000 rpm | High beams on and heater blower on high, expect at least 30 A. Toyota notes a fully charged battery may draw less. Do not condemn the alternator on this reading alone.
Belt and wiring | Engine off, inspect all ribs, cords, pulley seating, output nut and fuse box connection. Replace a belt with missing rib material or frayed cords. Do not test terminal F in the vehicle or use a high-voltage insulation tester.
Starter workshop references
Check | 2006 U.S. reference
Relay removed | Between 3 and 5, at least 10 kΩ at rest and below 1 Ω with battery voltage across 1 and 2. Do not jump the vehicle socket.
Starter bench test | Use a clamped starter, protected high-current fixture and factory diagrams. Limit tests to 3 to 5 seconds to protect the coil. For the 2.0 kW type, maximum no-load current is 100 A at 11.5 V.
Magnetic switch | Pull-in coil 50 to C below 2 Ω. Holding coil 50 to case below 1 Ω. Use the isolated switch inspection.
Commutator | Runout at most 0.05 mm. Diameter 35.0 mm standard and 34.0 mm minimum. Undercut 0.7 mm standard and 0.2 mm minimum.
Brushes | 15.0 mm new, 9.0 mm minimum. Inspect both holder and yoke. Check insulation and routing. Keep positive leads clear of ground.
Starter housing and yoke | Follow the exploded view for the steel ball, spring, grease points and new O-rings. Two drive-housing screws and two through-bolts at 9.3 N·m. Two end-cover screws at 3.8 N·m.
Terminal identification | Internal motor lead C at 5.9 N·m. External terminal 30 battery lead at 9.8 N·m. Mounting bolts at 39 N·m.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Replace the starter

**A · 2006 U.S. Toyota reference**

RM0010U · 2.0 kW starter under the VVT-i intake

Start with a verified fuel pressure release. A disabled starter can prevent the stall and restart check. Keep all fuel joints closed until a qualified shop can depressurize the system safely.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

Starter removal §§1 to 19 and installation §§1 to 20, with intake §8/§2 and air pump §§10 to 11/§2 to 3. Bench assembly §§1 to 4. The starter refit text at step 6(b) undercounts intake fasteners. Use the six bolts and four nuts shown in starter removal 14(a) and intake installation 2(c). The pump plate shows two nuts and two bolts where the text says four bolts.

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

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

1. Verify a starter fault before dismantling the intake. For a no-crank condition use “Find out why it does not turn” first. Secure the truck in P with brake set and wheels chocked. Obtain new fuel, intake, air tube and coolant seals. · RM000000WRO004X Steps 1 to 8 · confirm the cause
2. The factory pressure release relies on running the engine to a stall. If the starter cannot crank or the engine cannot run, leave the fuel lines sealed. Have a qualified shop depressurize the system before continuing. Loosening the filler cap only vents the tank. · RM0000018R6000X Steps 1(d) to (e) · stall and no-restart prerequisites
3. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Steps 1(a) to (g) · pressure release
4. Switch off, isolate the negative battery cable again and wait at least 90 seconds. Wear eye protection, keep ignition sources away and capture residual fuel. Shield each joint with a clean cloth as you open it. · RM00000188L000X Step 3 · isolate after pressure release
5. Wait until the engine and radiator are fully cold. Follow the coolant change procedure for cover access and draining. Remove the cap, open the radiator drain and both block drains, and collect the coolant safely. · RM000001A4O000X Steps 1(a) to (b) · cold drain
6. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a)
7. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Steps 3(a) to (c)
8. Place an absorbent cloth beneath the left delivery pipe. Loosen the pulsation damper slowly and shield the fitting. Remove the damper, upper gasket, main hose eye and lower gasket. Discard both gaskets and protect open connections. · RM0000018RB000X Step 5(a) · damper union
9. At the upper end of the hose to the frame, take off the return pipe clamp. Clean the joint. Disconnect by hand. If stuck, pinch the connector and work the pipe gently in and out. Keep tools off. Check the sealing faces and bag both ends. Leave the pipe bolted to the manifold. · RM0000018RB000X Steps 9(a) to (e) only · upper connection
10. Disconnect the crankcase ventilation hose from the PCV valve on the left head cover. Leave the valve installed. · RM0000018IW000X Step 8(b)(2)
11. Disconnect the vacuum reference at the fuel pressure regulator. Mark the hose and free it from the lift path. Distinguish the small vacuum connection from the fuel return. · RM0000018IW000X Step 8(b)(1)
12. Unplug the purge VSV. Label and release the canister line, unbolt the valve and support it clear. Leave its short manifold hose on its ports unless it needs to be detached for clearance. · RM0000018RB000X Steps 7(a) to (c)
13. Label both air VSV plugs and rear vacuum lines by bank. Disconnect them, release the vacuum supply and remove the right-side VSV set with two bolts. Protect the small nipples. · RM0000017XF001X Steps 9(a) to (b) · vacuum set
14. Label and unplug the throttle sensor and motor connector, all eight injector connectors, the coolant temperature sensor and the V9 connector on the ACIS lead. Check for any other wires. Release locks by hand. · RM0000018IW000X Step 8(a) · plugs
15. At the throttle body, mark the coolant hoses from the bypass joint and pipe. Release the clamps and detach both hoses. Catch coolant, close the hose ends and check the nipples for damage. · RM0000018IW000X Step 8(c) · throttle hoses
16. Release both clips on the right delivery pipe, then the wire bracket and No. 1 hanger clips. Record the routing. Tag the two head grounds and remove their bolts. Keep each ground with its hardware. · RM0000018IW000X Step 8(d), (f) and (h)
17. Release the wire protector at the intake and head. Record the throttle cover bracket, wire bracket and harness bolt locations against the intake drawing. Remove the brackets as needed and support the loom clear. · RM0000018IW000X Step 8(e), (g) and (i)
18. Before loosening the intake, check both fuel connections, vacuum lines, grounds and harness retainers. Confirm the throttle connector and both coolant hoses are clear, including the pipe branch hidden under the throttle. Remove the six manifold bolts and four nuts evenly over several passes. Save all ten fasteners. · RM00000188L000X Steps 11 to 14 · intake and connections
19. Lift the manifold squarely with the throttle, rails, injectors and attached components as a unit. Stop at any resistance. Support it clear of the sealing faces and cover all eight intake ports immediately. · RM0000018IW000X Step 8(j)
20. Discard both manifold gaskets. Account for every tool, nut and clip. Clean the mating surfaces without letting debris or liquid enter any port. · RM00000188L000X Step 14(b)
21. Identify the water bypass pipe beside the starter, the rear water joint, its separate air gallery and both diaphragm valves. The exhaust tubes, No. 2 air hose and heater connections must be free before lifting the joint. · RM00000188K000X Plate 3 · pump, air valves and crossover
22. With battery power isolated, release the No. 2 air hose at the electric valve. Free its clips, the pump lead A55, valve plug A56 and pressure sensor plug A54. Check that no harness crosses the bracket. · RM0000017XF001X Steps 10(a) to (c) · see also EM0011U ECS
23. Remove the four bracket fasteners. The component plate shows two nuts and two bolts. Lift out the pump with its bracket, short hose, electric valve and sensor. Keep the rubber pump mounts intact. · RM0000018C2000X Plate 3 · compare removal step 10(d)
24. Release the No. 2 engine wire clamp from the bypass pipe bracket. Mark the heater hose connection at the pipe and release its clamp. Ease the hose off and collect residual coolant. Protect the wire and hose ends. · RM00000188L000X Step 15(a)
25. Remove the one pipe mounting nut. Withdraw the pipe squarely from the water pump and discard the O-ring. Keep coolant and dirt out of the starter and intake ports. · RM00000188L000X Step 15(b) · see installation 5(a)
26. With the exhaust cold, support the two curved No. 3 air tubes. Remove the four nuts at the two exhaust manifolds. Free each tube and discard both flat manifold gaskets. · RM0000017XF001X Step 11(a) · manifold ends
27. Remove both bolts at each rear switching valve, four total. Lift away both tubes and discard the two valve-end gaskets. Keep each tube indexed to its bank. Protect the ports and keep debris out. · RM0000017XF001X Step 11(b) · valve ends
28. Release the long air hose at the rear joint and free the heater supply hose. Check both cylinder head connections and confirm no ground wire, loom or vacuum line is still secured to the body or manifold. · RM00000188K000X Plates 2 to 3 · connected assemblies
29. Support the crossover with both valves. Remove the four nuts and lift the joint squarely off the heads, watching clearance at the firewall. Discard both coolant gaskets. Keep the air and coolant ports clean and separate. · RM00000188L000X Step 16(a) · lift only with connected parts clear
30. On the bench, mark the two vacuum hoses. Remove both switching valves from the crossover per the air pump drawing, two bolts each. Remove the hoses and discard both valve-to-joint seals. · RM0000017XF001X Steps 11(c) to (d)
31. Confirm battery negative is still isolated. Unplug S1 at the magnetic switch. Open the insulating cover carefully, remove the terminal 30 nut and lift the heavy S2 lead clear. Insulate and support the cable. Leave terminal C connected. · RM00000188L000X Steps 19(a) to (b) · S1 and S2
32. Remove the separate wire protector bolt. Support the protector and harness away from the starter. Inspect for brittle plastic or damaged cable insulation. · RM00000188L000X Step 19(c)
33. Support the starter, remove both rear mounting bolts and withdraw the unit from the transmission housing. Keep the drive opening covered and inspect the accessible ring gear teeth. Remove loose debris without pushing it into the housing. · RM00000188L000X Step 19(d)
34. Compare the replacement 12 V, 2.0 kW unit, pinion and terminals. For bench repair use the starter inspection, disassembly and assembly drawings. Do not substitute the 5.9 N·m terminal C value for the battery stud. · [EPC-start](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/starter.html>) 28100 · 12 V 2.0 kW
35. Remove the drive opening cover. Seat the starter flush on the housing without drawing it in with the bolts. Start both mounting bolts by hand and tighten to 39 N·m (29 ft·lbf). · RM00000188I000X Step 1(a)
36. Reattach the wire protector with its bolt and restore the harness routing. The starter article gives no separate torque for this bolt. Replace a broken protector before restoring power. · RM00000188I000X Step 1(b) · protector
37. Connect the S2 battery lead to terminal 30. Tighten the nut to 9.8 N·m (86 in·lbf). Use the installation text. The exploded drawing pairs 9.8 with incorrect conversion figures. Seat the insulating cover, reconnect S1 and check that the cable cannot contact bare metal or be pinched by the crossover. · RM00000188I000X Steps 1(c) to (d)
38. Restore each vacuum hose to its matching valve. Secure the two switching valves to the rear water joint with two new valve gaskets and two bolts per valve. Tighten to 10 N·m (7 ft·lbf). · RM0000017XC001X Steps 2(a) to (b) · joint gaskets and bolts
39. Clean the coolant faces. Fit two new joint gaskets on the heads and lower the crossover assembly without trapping wires. Start all four nuts by hand and tighten alternately to 18 N·m (13 ft·lbf). Restore the heater supply hose and clamp. · RM00000188I000X Steps 4(a) to (b) · rear coolant joint
40. Set the two No. 3 air tubes against the switching valves with two new valve-end gaskets. Check the fit at both manifolds. Torque the four valve-end bolts to 10 N·m (7 ft·lbf). · RM0000017XC001X Step 2(c) · valve ends
41. Fit two new flat manifold gaskets, one per tube. Secure the tubes without forcing them into alignment. Tighten the four manifold nuts to 10 N·m (7 ft·lbf). Verify six new seals total if both valves and tubes came off. · RM0000017XC001X Step 2(d) · manifold ends
42. Fit a new O-ring to the pipe, wet it with soapy water and push the pipe straight into the water pump. Tighten the mounting nut to 18 N·m (13 ft·lbf). Avoid cutting or rolling the seal. · RM00000188I000X Steps 5(a) to (d) · bypass pipe
43. Restore the heater connection and clamp on the bypass pipe. Refit the No. 2 engine wire clamp to the pipe bracket. Verify the route and confirm both heater hoses are seated. · RM00000188I000X Step 5(e) · wire clamp
44. Set the pump and bracket over their mounts without pinching the loom. Refit all four bracket fasteners in their original positions and tighten to 16 N·m (12 ft·lbf). · RM0000017XC001X Step 3(a) · fasteners on air pump plate 3
45. Seat the No. 2 air hose at the electric valve and rear gallery nipple. Restore its clamps and check clearance from the starter and coolant pipe. Lock A54, A55 and A56, then secure the leads. · RM0000017XC001X Steps 3(b) to (d) · see also EM0011U ECS
46. Clean and dry the mating surfaces. Account for and remove all intake port covers. Align two new intake gaskets with the heads and manifold. Keep wires and hoses out of the joint. · RM0000018IT000X Step 2(a) · two new gaskets
47. Lower the assembly squarely, keeping the seals in position. Start all six bolts and four nuts by hand. Tighten uniformly in several passes to 18 N·m (13 ft·lbf) using the intake installation article. · RM0000018IT000X Steps 2(b) to (c) · six bolts and four nuts
48. Refit the throttle cover bracket and separate single wire bracket at 7.5 N·m (66 in·lbf) each, per the intake drawing. Reattach the protector, both clean head grounds, loom clips and all wiring supports in their original locations. · RM0000018IT000X Steps 2(d) to (h) · individual attachments
49. Starter installation §9 lists 8.2 N·m (72 in·lbf) for the three-bolt engine wire attachment. Verify the exact attachment against the drawing. Do not transfer that setting to grounds or the separate single bracket. Resolve any mismatch before proceeding. · RM00000188I000X Step 9(a) · three-bolt attachment only
50. Reconnect the joint and pipe hoses to their marked throttle ports and seat both clamps. Restore both right-rail wire clips. Reconnect the throttle, coolant sensor, eight injectors, ACIS at V9 and any other marked plugs. Check the connector locks. · RM0000018IT000X Steps 2(i) to (l)
51. Install the air VSV set with two bolts at 7.5 N·m (66 in·lbf). Restore the common vacuum supply and connect each vacuum hose and plug to its own bank. · RM0000017XC001X Steps 4(a) to (b) · air-injection VSVs
52. Stop before tightening the No. 1 purge VSV manifold bolt. Both component drawings and the emissions table show 18 N·m. The intake table says 7.5 N·m. Installation step 1(a) gives no value. Verify the mount and current Toyota setting by VIN before proceeding. After fastening, restore the hoses and connector. · RM0000018C4000X Plate 2 · confirm the No. 1 purge VSV
53. Seat the crankcase ventilation hose fully on the left PCV valve and restore the clamp. · RM0000018IT000X Step 2(k)(2)
54. Reconnect the fuel pressure regulator vacuum hose at the correct port. Check it for damage and kinks. · RM0000018IT000X Step 2(k)(1)
55. Check the upper return joint for dirt or damage. Align the pipe with the connector and push straight in until it clicks. If tight, use a trace of fresh engine oil on the pipe tip. Tug to verify, then install the pipe clamp. · RM0000018R8000X Steps 2(c) to (g) · hose joint only
56. Install the main hose eye on the left rail between two new gaskets. Start the pulsation damper by hand. Tighten to 39 N·m (29 ft·lbf) directly or 33 N·m (24 ft·lbf) with SST 09612-24014 and a 30 cm torque wrench as illustrated. Use only one setting. · RM0000018R8000X Steps 6(a) to (c) · select direct or SST setup
57. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Steps 3(a) to (b)
58. With the engine cold, close the radiator drain by hand and tighten both block drain plugs to 12.7 N·m (9 ft·lbf). Follow “Change the coolant” through filling and cap installation. Do not start yet. · RM000001A4O000X Steps 2(a) to (f) · static fill
59. Confirm all fuel joints, wiring and the filler cap are secure. Remove any spilled fuel and ventilate fully before restoring power. With ignition off, reconnect the negative battery cable. Keep the engine off for the leak check. Defer movement and calibration until checks and reassembly are complete. · RM0000018R7000X Steps 2(f) to (g) · clean up and restore power
60. Connect a Toyota-capable tester to DLC3. With ignition ON and engine stopped, command Active Test → Fuel Pump → SPD. Look for the damper screw to rise and inspect every disturbed joint. If fuel leaks, stop the pump test and turn the ignition off immediately. Do not crank or restart. Keep fittings closed and arrange professional pressure relief and repair. · RM0000018R7000X Steps 1(a) to (b) · engine-off leak check
61. End the fuel pump command, switch off and disconnect the tester. With the lines dry, refit the service cover, carpets, trim and second-row seats as in “Release the pressure”. Torque all four floor bolts per seat to 37 N·m (27 ft·lbf) and check belts and latches. · RM0000018Y5000X First plate · floor bolts, covers and trim
62. Keep clear of moving parts. Start outdoors, immediately recheck fuel and coolant joints, then finish the coolant bleed and cold recheck in “Change the coolant”. Stop immediately for leaks, fuel odor or overheating. Check for intake leaks and stored codes. · RM000001A4O000X Steps 2(g) to (i) and 3 · starter installation 17 to 18
63. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). · RM0000017FJ001X Step 4(a)
64. Restore settings and verify all required initializations. Confirm the engine starts and idles correctly, the gauges and warning lamps behave normally, and no line rubs or leaks. · RM00000188I000X Step 20 · initialization after final checks
65. Verify normal cranking and immediate disengagement on start. If the starter continues to run after the engine starts, switch off immediately and diagnose the hold circuit. Check the cold coolant level again after the engine cools. · RM000000WRO004X Description · starter cutoff behavior

#### Related repairs

- [Starting and charging](sta.md) · Service the starter on the bench
- [Fuel and vapor](fue.md) · Release the pressure
- [Cooling](coo.md) · Change the coolant

#### Scope and references

Checked the fuel and coolant prerequisites, air gallery attachments, bypass seals, ten intake fasteners, starter terminal and mounting torques. Moved the pump and exhaust tube disconnections ahead of lifting the joint. Retained the air valves on the joint until clear and separated the single bracket value from the three-bolt reference.

- RM00000188K000X · Starter • Components
- RM00000188L000X · Starter • Removal
- RM00000188I000X · Starter • Installation
- RM000001EYP000X · 2UZ-FE Starting • Torque Specifications
- RM0000013XJ003X · Starting System • Inspection
- RM0000018AT000X · Starter • Disassembly
- RM00000188J000X · Starter • Inspection
- RM0000018AU000X · Starter • Reassembly
- RM000001EYO000X · 2UZ-FE Starting • Service Data
- RM000000WRO004X · SFI System • Cranking Holding Function Circuit
- RM0000018C2000X · AIR Pump • Components
- RM0000017XF001X · AIR Pump • Removal
- RM0000017XC001X · AIR Pump • Installation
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
- RM0000018R6000X · Fuel System • Precaution
- RM0000018RB000X · Fuel Injector • Removal
- RM0000018R8000X · Fuel Injector • Installation
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018Y5000X · Fuel Pump • Components
- RM000001FZ6000X · Seat • Torque Specifications
- RM000001A8M000X · Rear NO. 1 Seat Assembly (for LH Side) • Installation
- RM000001A8R000X · Rear NO. 1 Seat Assembly (for RH Side) • Installation
- [MUD-starter](<https://forum.ih8mud.com/threads/scored-2006-lc-w-194k-ahc-untouched-jewell-restoration.992253/page-12>) · IH8MUD • 2006 Land Cruiser starter access photos
- [EPC-start](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/starter.html>) · U.S. catalog • Starter 28100-50101, 12 V 2.0 kW
- [US-1708-V4](<https://msk1.japancars.ru/index.php?area=US&blk_id=1708&cat=791450&pn=2586050160&route=catalog%2Ftoyota>) · U.S. 1708 • Plate 174462A, No. 1 purge valve mounting bolt
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6
- EW-2UZFEL-P1 · EM0011U • Engine compartment positions (2UZFEL-P1)
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UO000X · Repair Instruction • Precaution
- RM0000018Y4000X · Fuel Pump • Installation
- RM000000V1Q009X · Cooling System • ON-Vehicle Inspection
- RM0000017S7001X · Vacuum Switching Valve • Installation
- EW-PS · EM0011U • Power source • PS 1, fusible link block and battery leads
- [PHOTO-FL06](<https://www.ebay.com/itm/356303526769>) · 82620-60030 • Stock shroud, cap, clips and case
- [MUD-FL03](<https://forum.ih8mud.com/threads/lx470-fusible-link-box-and-wiring.1201776/#post-13007452>) · IH8MUD • 2003 LX 470 • Connector housing references. Verify with the 2006 EWD.
- [MUD-FL06](<https://forum.ih8mud.com/threads/help-2006-lx470-starts-but-wont-shift-from-park-gauges-head-unit-dead-as-well.1155929/page-2#post-12553677>) · IH8MUD • 2006 LX 470 • Modified block interior only. Never copy the jumper.
- EW-EJB · EM0011U • EJB • Harness assignments, sheet 4
- EW-CJB-LH · EM0011U • CJB-LH • Harness assignments, sheet 4
- EW-CJB-RH · EM0011U • CJB-RH • Harness assignments, sheet 5

### Replace the alternator

**A · 2006 U.S. Toyota reference**

RM0010U · Alternator with the steering lines attached

Release cooler line supports at the shroud and set the steering pump aside on its lines. The alternator has two different mounting nut torques. Use the A and B illustration.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

Generator removal and installation, vane pump removal §8 and installation §1 only. Radiator §§8 to 9 and §§2 to 3 supply shroud details. Charging inspection §§1 to 8.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Confirm the charging fault with the tests below. Work with the engine cold, parking brake applied, selector in P and wheels chocked. Protect the radiator fins and record the belt and harness routes. · RM00000188V000X Steps 1 to 8 · charging checks
2. Save codes, freeze-frame data and settings. Switch the ignition and lights off. Disconnect and isolate the negative battery cable, then wait at least 90 seconds for the SRS reserve power to discharge. · RM00000188Z000X Step 1 · battery
3. Release the wire clamp at the radiator. Disconnect the small reservoir hose and plug the end. Remove the two reservoir bolts, recover the lower grommet and lift the tank out upright. Contain any spill. · RM000000V2L003X Steps 8(a) to (c) · reservoir and grommet
4. Remove the two nuts securing the A/C discharge pipe clamps to the wire brackets. Remove the two bracket bolts at the radiator. Support the line and harness clear. Leave the refrigerant circuit sealed. Check that the upper hose will clear without strain. · RM000000V2L003X Steps 9(a) to (b) · brackets
5. Unclip both ATF cooler lines from the shroud support. Keep all ATF connections closed. Loosen the four fan pulley nuts while holding the pulley safely. Do not lever against the fan blades. · RM000000V2L003X Steps 9(c) to (d)
6. Viewed from the front, turn the automatic tensioner counterclockwise under control. Slip the belt off, then let the arm return slowly. Keep fingers clear. The pulley bolt has a left-hand thread and stays installed. · RM000000W6S003X Step 1(a) and hint
7. Support the fan, coupling and pulley. Remove the three shroud bolts and four pulley nuts. Lift the fan, coupling, pulley and shroud out together without scraping the radiator. If a hose blocks access, stop and use the cold cooling-system procedure before opening it. · RM000000V2L003X Steps 9(f) to (h) · fan and shroud
8. Remove the three power steering pump mounting bolts. Support the pump to the side with the pulley attached. Keep hydraulic lines and vacuum hoses connected, clear of strain and free of kinks. · RM0000018NZ000X Step 8 · mounting only
9. Verify battery isolation. Release the G1 plug, lift the terminal cover and remove the G2 output nut. Insulate the lead. Release its clamp from the alternator cord clip. · RM00000188Z000X Steps 5(a) to (c) · power and plug
10. Support the alternator. Remove its mounting bolt and two nuts, labeling nut A and nut B from the installation drawing. Keep their positions distinct from the output nut. Lift the unit free. · RM00000188Z000X Step 5(d) · mounting
11. Compare the plug, pulley, electrical label, ear spacing and cable stud. The U.S. catalog lists a 12 V, 130 A alternator. Check the actual unit before reusing any hardware. · [EPC-charge](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/alternator.html>) 27020 · confirm label and plug
12. Seat the alternator and start the mounting bolt and both nuts by hand. Use Toyota’s generator installation figure. Tighten the bolt and nut A to 39 N·m (29 ft·lbf), nut B to 16 N·m (12 ft·lbf). · RM00000188W000X Step 1(a) · A and B
13. Lock G1, seat the G2 output cable and tighten its nut to 9.8 N·m (86 in·lbf). Restore the insulating cap and wire clamp. Verify clearance to the belt and fan. · RM00000188W000X Steps 1(b) to (d)
14. Refit the intact power steering pump with its three bolts at 17 N·m (13 ft·lbf). Check hose and wire routing before removing its support. · RM0000018NW000X Step 1 · mounting only
15. Lower the fan, coupling, pulley and shroud together. Start all four pulley nuts. Tighten the three shroud bolts to 5.0 N·m (44 in·lbf). Seat both ATF cooler lines in their support. · RM000000V2H003X Steps 2(a) to (d)
16. Follow the belt drawing, leaving the external No. 2 idler for last. Rotate the tensioner counterclockwise, slide the belt over the idler and ease the tensioner back. Check every rib, including beneath the crank pulley. For a new belt check the pointer in range A. · RM000000W6P003X Steps 1(a) to (d) · belt routing
17. Tighten the four fan pulley nuts to 29 N·m (21 ft·lbf). Tighten both wire bracket bolts at the radiator to 5.0 N·m (44 in·lbf), then both A/C discharge pipe clamp nuts to the same torque. With power isolated check fan clearance and the belt path. · RM000001BKZ000X Steps 2(f) to (h) · fan pulley, brackets and clamps
18. Refit the reservoir grommet and engage the tank in the shroud. Tighten the two bolts to 8.0 N·m (71 in·lbf). Reconnect the reservoir hose and secure the radiator wire clamp. Restore the cold coolant level and any removed covers. · RM000000V2H003X Steps 3(a) to (e)
19. With the ignition off, reconnect the negative battery cable. Perform the applicable initialization checks, restore settings and check warning lights. · RM00000188W000X Steps 5 to 6 · power and initialization
20. Turn the key ON and check the charge warning lamp. Start outdoors and confirm the lamp goes out, the belt tracks correctly and the alternator runs quietly. Stop for any leak, warning or interference. Keep tools and hands clear of moving parts. · RM00000188V000X Steps 3 to 6 · belt and warning lamp
21. Use the no-load and loaded charging checks below. Never disconnect the battery with the engine running. If the charge lamp comes on while driving, stop immediately in a safe place and obtain service. · RM00000188V000X Steps 7 to 8 · no load and loaded

#### Related repairs

- [Starting and charging](sta.md) · Service the alternator on the bench

#### Scope and references

Checked the belt direction, shroud and reservoir support details, three pump bolts, one generator bolt and two nuts, output cable cap and warning light. Removed radiator removal, open ATF lines and unnecessary power steering fluid service from this path.

- RM00000188Z000X · Generator • Removal
- RM00000188W000X · Generator • Installation
- RM00000188Y000X · Generator • Components
- RM00000188S000X · Charging System • Precaution
- RM00000188V000X · Charging System • ON-Vehicle Inspection
- RM000001EYQ000X · 2UZ-FE Charging • Service Data
- RM000001EYR000X · 2UZ-FE Charging • Torque Specifications
- RM000000W6S003X · Drive Belt • Removal
- RM000000W6Q003X · Drive Belt • Inspection
- RM000000W6P003X · Drive Belt • Installation
- RM000000V2L003X · Radiator • Removal
- RM000000V2H003X · Radiator • Installation
- RM0000018NZ000X · Vane Pump • Removal
- RM0000018NW000X · Vane Pump • Installation
- RM000001890000X · Generator • Disassembly
- RM00000188X000X · Generator • Inspection
- RM0000018Z4000X · Generator • Replacement
- RM000001891000X · Generator • Reassembly
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-alternator](<https://forum.ih8mud.com/threads/alternator-replacement.409471/page-14>) · IH8MUD • Owner alternator access experience and variations
- [EPC-charge](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/alternator.html>) · U.S. catalog • Alternator 27060-50360, 12 V 130 A
- RM000001BKZ000X · FAN • Installation
- EW-PS · EM0011U • Power source • PS 1, fusible link block and battery leads
- EW-2UZFEL-P1 · EM0011U • Engine compartment positions (2UZFEL-P1)
- [PHOTO-FL06](<https://www.ebay.com/itm/356303526769>) · 82620-60030 • Stock shroud, cap, clips and case
- [MUD-FL03](<https://forum.ih8mud.com/threads/lx470-fusible-link-box-and-wiring.1201776/#post-13007452>) · IH8MUD • 2003 LX 470 • Connector housing references. Verify with the 2006 EWD.
- [MUD-FL06](<https://forum.ih8mud.com/threads/help-2006-lx470-starts-but-wont-shift-from-park-gauges-head-unit-dead-as-well.1155929/page-2#post-12553677>) · IH8MUD • 2006 LX 470 • Modified block interior only. Never copy the jumper.
- EW-EJB · EM0011U • EJB • Harness assignments, sheet 4
- EW-CJB-LH · EM0011U • CJB-LH • Harness assignments, sheet 4
- EW-CJB-RH · EM0011U • CJB-RH • Harness assignments, sheet 5

### Find out why it does not turn

**A · 2006 U.S. Toyota reference**

RM0010U · Cranking hold, battery, relay and interlock

Keep the shift interlock intact. Turning the key back to ON can leave the starter running. Only the fully secured and assembled truck may be cranked.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

Cranking Holding Function Circuit §§1 to 9, ECM terminals and P0617. Owner’s manual pp. 127, 252, 270 and 341.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Does the engine rotate normally? If so, use the ignition, fuel and immobilizer checks for a crank-without-start condition. Save all codes and freeze frames. If it starts intermittently, keep checking the connections and starter signal. · RM000000WRO004X Step 1 and description · starting vs. running
2. Work outdoors with everyone clear. Apply the parking brake firmly, chock the wheels, select P and hold the foot brake. Switch off accessories. If the battery is cracked, swollen, frozen or leaking, stop. Avoid sparks. Never try to bypass the relay or P/N interlock. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 252 · before cranking
3. Check both terminals, engine and body grounds, cable condition and secure mounting. With ignition off, isolate negative and wait 90 seconds before disturbing a connection. Restore and secure the circuit before powered tests. Check battery voltage using the conditions below. · RM00000188V000X Steps 1 to 2(a) · condition and terminals
4. Test the AM2 15 A and STARTER 30 A circuits, battery links and cable feeds. Check for voltage drop under load with suitable protected equipment. For resistance checks isolate power and remove the fuse first. Toyota’s fuse limit is below 1 Ω. · RM00000188V000X Step 2(b) · fuse limits
5. Connect a compatible tester. Watch STARTER SIG. With key ON and no cranking it should read OFF. Request START briefly in P, brake held. It should read ON. Release can leave it cranking up to about 25 seconds. Turn fully OFF to interrupt it. Keep people and tools clear. · RM000000WRO004X Steps 2(a) to (c) · STARTER SIG
6. A battery reading below 9.6 V while actually cranking calls for recharge and retest or replacement per the charging inspection. A quiet starter may place no load on the battery. A high reading then cannot establish available cranking current. · RM00000188V000X Steps 1(b)(1) to (2) · while cranking
7. When STARTER SIG responds normally, go to the relay checks. Otherwise use the ECM signal tests in the cited cranking article. Live measurements require a trained operator with safe probes and a helper at the controls. · RM000000WRO004X Steps 2 to 3 · signal branch
8. Compare E7-12 STSW and E7-11 STA to E7-1 E1 during START. The cranking diagnostic gives 9 to 14 V for each. The ECM reference lists a separate 6 V minimum for STA during cranking. If STSW is 9 to 14 V and STA is zero, follow ECM branch B of §3. Verify power, grounds and wiring before any module replacement. · RM000000WRO004X Step 3 · voltage table and branch B
9. If both signals are zero, use branch C to check AM2 and the I18 switch circuit. Isolate battery negative, wait at least 90 seconds and observe SRS precautions before access. At the disconnected switch, 7 to 8 in START should be below 1 Ω. Restore the switch and covers before powered checks. · RM000000WRO004X Step 9 · I18 from branch C
10. If STARTER SIG was wrong but both signals measure 9 to 14 V, follow branch A. Chock the wheels and support the truck correctly for underbody access. With power isolated, P1 switch terminals 4 to 5 in P or N should measure below 1 Ω. Check adjustment and the harness between P1 and the ECM. Trace STAR NSW from E6-8 through P1 to the relay and STA return. · RM000000WRO004X Step 4 · P1 from branch A
11. For the relay branch, turn off, isolate negative and wait 90 seconds. Open the engine room relay block and remove STARTER. Identify its terminals from the drawing. On the isolated relay, 3 to 5 should be at least 10 kΩ. · RM00000188M000X Steps 1 to 2 · coil off
12. On a protected bench fixture, energize only the relay coil at 1 to 2 per the drawing. Contacts 3 to 5 should then measure below 1 Ω. Never bridge the relay socket. Inspect the P1 feed to coil terminal 1 and EE ground at terminal 2. · RM000000WRO004X Steps 5 to 6 · relay test and harness
13. With protected meter leads and power restored, socket terminal 5 to body should read 9 to 14 V. This feed can be live with the key out. Switch off and isolate power again before servicing the socket. If missing, trace the 30 A STARTER feed and battery links. · RM000000WRO004X Steps 7(a) to (c) · supply at socket
14. Reinstall the relay and cover. Trace output 3 to S1 and the direct battery feed to S2. EM0011U overall sheet 2 shows ED2-2 for the black/white S1 lead. Starting shows ED2-1, which Engine Control gives to the red air-pump lead. Stop and identify both wire and cavity on the truck before any test. · EW-M2 Starting, p. 454 · compare SS and overall p. 456
15. If both circuits check out, follow the starter article for removal and professional bench inspection. The starter and its battery stud are under the intake. Never jump the stud or use a hand-held meter in series with the starter. · RM000000WRO004X Step 8 · motor and harness
16. Restore the harness, covers and battery, and complete applicable initialization. Confirm normal starting and disengagement in P. Investigate any P0617 with its own test. Do not drive if the interlock is faulty or the starter stays engaged. · RM000000TA000DX P0617 · diagnostic procedure

#### Scope and references

Traced the ECM request and feedback, relay feed, P/N contacts and automatic cranking. Checked the battery thresholds, removed the generic 9 V rule and flagged the ED2 cavity and STA voltage discrepancies.

- RM000000WRO004X · SFI System • Cranking Holding Function Circuit
- RM000000TA000DX · SFI System • P0617
- RM000000T8P00HX · SFI System • P0560
- RM000000SXP005X · SFI System • Terminals OF ECM
- RM00000188M000X · Starter Relay • ON-Vehicle Inspection
- RM000001973000X · Ignition Switch • ON-Vehicle Inspection
- RM0000013XJ003X · Starting System • Inspection
- RM000001EYO000X · 2UZ-FE Starting • Service Data
- RM00000188V000X · Charging System • ON-Vehicle Inspection
- RM00000188S000X · Charging System • Precaution
- RM0000018UQ000X · Repair Instruction • Initialization
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- EW-M2 · EM0011U • Overall wiring, p. 454 • starting feed through ED2
- EW-M4 · EM0011U • Overall wiring, p. 456 • engine control through ED2
- EW-SS · EM0011U • Starting • SS • ED2 callout differs from overall p. 454
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000PDK00EX · SFI System • DTC Check / Clear
- EW-PS · EM0011U • Power source • PS 1, fusible link block and battery leads
- EW-2UZFEL-P1 · EM0011U • Engine compartment positions (2UZFEL-P1)
- [PHOTO-FL06](<https://www.ebay.com/itm/356303526769>) · 82620-60030 • Stock shroud, cap, clips and case
- [MUD-FL03](<https://forum.ih8mud.com/threads/lx470-fusible-link-box-and-wiring.1201776/#post-13007452>) · IH8MUD • 2003 LX 470 • Connector housing references. Verify with the 2006 EWD.
- [MUD-FL06](<https://forum.ih8mud.com/threads/help-2006-lx470-starts-but-wont-shift-from-park-gauges-head-unit-dead-as-well.1155929/page-2#post-12553677>) · IH8MUD • 2006 LX 470 • Modified block interior only. Never copy the jumper.
- EW-EJB · EM0011U • EJB • Harness assignments, sheet 4
- EW-CJB-LH · EM0011U • CJB-LH • Harness assignments, sheet 4
- EW-CJB-RH · EM0011U • CJB-RH • Harness assignments, sheet 5

### Service the starter on the bench

**A · 2006 U.S. Toyota reference**

RM0010U · 2.0 kW starter inspection and overhaul

Removed starter only. Guard the pinion, clamp the unit and use a rated, remotely switched starter tester. The powered tests have a 3 to 5 second limit. Never jump the vehicle terminals.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

Starting System inspection §1, Starter plate 4, disassembly §§1 to 4, inspection §§1 to 6 and reassembly §§1 to 4. Starting service and torque data.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Start with the complete starter off the truck. Use the removal job first and keep the truck battery isolated. Confirm 12 V, 2.0 kW. Photograph lead routing and alignments. The model keeps small pieces with their assemblies. Use Toyota plate 4 to account for them. · RM00000188K000X Fourth plate · motor and drive components
2. For a functional check, secure the unit in a guarded starter tester. Wear eye protection and keep hands, leads and loose items clear. Use the Toyota test figures with rated cables, remote switching and high-current measurement. A handheld meter in series can fail dangerously. · RM0000013XJ003X Step 1 · read all safety limits and connection figures
3. Read the whole test before energizing. With power isolated, remove the field lead from C. Use the pull-in diagram with positive at 50 and separate negative paths at C and the case. Leave 30 isolated. Complete the next sequence within 3 to 5 seconds to protect the coil. · RM0000013XJ003X Steps 1(a)(1) to (2) · pull-in
4. Use the fixture controls. Energize briefly and check for extension. Open the C return and check that the pinion holds out. Open the case return and check that it retracts. Switch off immediately. If movement is wrong, verify the setup and follow the magnetic switch replacement instruction. · RM0000013XJ003X Steps 1(a)(2) to (4) · hold and release
5. Isolate power. For the no-load test refit the field lead to C at 5.9 N·m. Configure the guarded tester per figure 4, including the terminal 30 supply and 50 command. Check for smooth steady rotation and extension within 3 to 5 seconds. At 11.5 V the limit is 100 A. Isolate the tester again. · RM0000013XJ003X Steps 1(b)(1) to (4) · 2.0 kW no-load test
6. Disconnect all test leads before disassembly. Label terminal C and remove its nut and field lead. Remove both long through-bolts. Withdraw the yoke and armature together from the magnetic switch assembly. Discard the yoke seal. · RM0000018AT000X Steps 1(a) to (d)
7. Remove the two end-cover screws, their two O-rings and the cover. Remove the end seal from the field frame. Keep the old seals separate from the new set. · RM0000018AT000X Steps 2(a) to (b)
8. Support each of the two yoke brush springs with a screwdriver. Withdraw the brushes without bending their leads. Lift out the holder and note its locating claw. · RM0000018AT000X Steps 2(c) to (d)
9. Withdraw the armature from the yoke. Support the shaft, protect the commutator bars and keep grit off the bearings. Lay out the motor parts in order. · RM0000018AT000X Step 3(a)
10. Restrain the return spring. Remove both drive-housing screws and separate the housing from the magnetic switch. Capture the small rollers and spring as the parts come apart. · RM0000018AT000X Step 4(a)
11. Remove the return spring, idler gear, rollers, retainer and clutch. Recover the steel ball from the clutch shaft bore with a magnetic pickup. Keep the ball and each roller accounted for. Discard the housing seal. · RM0000018AT000X Steps 4(b) to (c)
12. On the isolated armature check continuity across commutator segments. Expect below 1 Ω. From a segment to the core expect at least 10 kΩ. Replace the armature if it fails either check. · RM00000188J000X Step 1(a) · segment and ground tests
13. Support the armature on V-blocks. Check commutator runout with a dial indicator. Maximum is 0.05 mm. Diameter is 35.0 mm standard and 34.0 mm minimum. Replace below minimum. Excess runout requires workshop correction and a fresh diameter check. · RM00000188J000X Steps 1(b) to (c) · runout and diameter
14. Check insulating undercut between the bars. Standard is 0.7 mm, minimum 0.2 mm. Correct a shallow undercut per the inspection article and remove debris. Verify smooth bearing rotation. Resolve any roughness before reuse. · RM00000188J000X Steps 1(d) to (e) · undercut and bearings
15. Check the yoke field lead to the field brush lead for less than 1 Ω. Across the shunt coil terminals expect 1.5 to 1.9 Ω at 20 °C (68 °F). Replace the yoke assembly if out of range. · RM00000188J000X Steps 2(a) to (b)
16. Measure the brush lengths on the holder and yoke. Standard is 15.0 mm and minimum is 9.0 mm. If below minimum, Toyota specifies replacing both assemblies. Between positive and negative holders expect at least 10 kΩ. Replace a holder that fails isolation. · RM00000188J000X Step 3(a) and 4(a)
17. Read the pull scale when the brush spring just lifts from the brush. Standard installed force is 21.5 to 27.5 N (4.8 to 6.2 lbf). Replace a spring below 12.7 N (2.9 lbf). This is a force reading despite the unit misprint in the summary. · RM00000188J000X Step 4(b) · spring force, compare starting service data
18. Hold the clutch as shown in inspection §5 and look at the pinion end. It should turn freely clockwise and lock counterclockwise. Replace a faulty clutch. Inspect the mating teeth and idler for damage. · RM00000188J000X Step 5(a) · view from pinion
19. With the field lead off, measure the isolated magnetic switch. Terminal 50 to C should be below 2 Ω and 50 to the switch body below 1 Ω. Replace the switch if either coil fails. Keep the external battery stud 30 distinct from C. · RM00000188J000X Steps 6(a) to (b)
20. Grease the steel ball, return spring, clutch rollers and idler pinions as shown in reassembly §1. Fit the ball in the clutch shaft, a new O-ring in the housing and the spring in the magnetic switch bore. Keep grease off the contacts and commutator. · RM0000018AU000X Steps 1(a) to (d)
21. Install the clutch, idler gear, retainer and rollers in the orientation shown. Check that the ball and spring remain seated. Join the housing to the magnetic switch and tighten its two screws to 9.3 N·m (82 in·lbf). · RM0000018AU000X Steps 1(e) to (f)
22. Install the armature in the yoke. Register the brush holder claw in its groove. Retract the springs, fit both yoke brushes and seat each spring. Verify that the positive leads cannot touch ground. · RM0000018AU000X Step 2 and 3(a) to (c)
23. Fit a new O-ring in the end groove of the yoke and a new seal at each end-cover screw. Seat the cover and tighten both screws to 3.8 N·m (34 in·lbf). · RM0000018AU000X Steps 3(d) to (e)
24. Fit the other new yoke O-ring. Align the protrusion on the yoke with the magnetic switch groove, seat the assembly and tighten both through-bolts to 9.3 N·m (82 in·lbf). Restore the field lead to terminal C at 5.9 N·m (52 in·lbf). · RM0000018AU000X Steps 4(a) to (d)
25. Check free movement, lead separation and all seals. Repeat the guarded tests above before reinstalling. Return to the starter replacement job for the 39 N·m mounting bolts and 9.8 N·m external terminal 30 nut. · RM00000188I000X Steps 1(a) to (d) · after guarded retest

#### Related repairs

- [Starting and charging](sta.md) · Replace the starter

#### Scope and references

Checked terminal IDs, no-load current, resistance and dimensional limits, pinion direction and all seal and fastener steps. Cross-checked the diameter heading and brush spring units in the service data. Used force for the pull-scale test.

- RM0000013XJ003X · Starting System • Inspection
- RM00000188K000X · Starter • Components
- RM0000018AT000X · Starter • Disassembly
- RM00000188J000X · Starter • Inspection
- RM0000018AU000X · Starter • Reassembly
- RM000001EYO000X · 2UZ-FE Starting • Service Data
- RM000001EYP000X · 2UZ-FE Starting • Torque Specifications
- RM00000188L000X · Starter • Removal
- RM00000188I000X · Starter • Installation
- [EPC-start](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/starter.html>) · U.S. catalog • Starter 28100-50101, 12 V 2.0 kW

### Service the alternator on the bench

**A · 2006 U.S. Toyota reference**

RM0010U · Generator internals and special tools

Removed generator only. Use the specified pulley fixture, puller, press and bearing tools. Follow the illustrated directions. The 39 N·m fixture setting is separate from final pulley torque.

> Starter terminal 30 and alternator B stay live with the key out. Isolate battery negative and wait at least 90 seconds before disassembly. The starter can keep cranking when you release the key. Stay clear of the belt and fan.

Generator plate 2, disassembly §§1 to 5, inspection §§1 to 4, drive-end bearing replacement §1, reassembly §§1 to 5. Charging service and torque data.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Start with the alternator removed and battery isolated per the replacement job. Match the 130 A unit and connector layout. Clear the bench, wear eye protection and have the factory tool illustrations open. The model keeps its vehicle orientation as the groups separate. · [EPC-charge](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/alternator.html>) 27020 · verify the label and connector
2. Mark the rear cover and insulator orientation. Remove the three cover nuts and lift off the cover. Slide off the terminal insulator. Keep the insulated terminal parts in order. · RM000001890000X Steps 1(a) to (b)
3. Remove both brush holder screws and withdraw the holder without scoring the slip rings. Protect the springs, carbon brushes and regulator from debris. · RM000001890000X Step 2(a)
4. Set up Toyota pulley tool 09820-63011 exactly as in disassembly §3. Hold piece A with a torque wrench and tighten B clockwise to 39 N·m. Confirm that A grips the rotor shaft securely. Stop if the tool cannot seat fully. · RM000001890000X Steps 3(a) to (b) · SST preload
5. Secure tool C in the vise. Insert B into C and engage the pulley nut. Turn A in the loosening direction in figure 3(e). Loosen the nut no more than half a turn in the fixture to protect the shaft. · RM000001890000X Steps 3(c) to (e) · fixture and direction
6. Lift the alternator clear of C. Turn B to release the fixture and remove A and B. Remove the nut and pulley by hand. Check the pulley ribs, seating faces and shaft threads. · RM000001890000X Steps 3(f) to (h)
7. Remove the four coil assembly bolts. Fit puller 09950-40011 with the pieces and supports shown in §4(b). Hold the crossbar as illustrated and pull the coil assembly straight off. Keep puller loads away from the windings and regulator. · RM000001890000X Steps 4(a) to (b)
8. Recover the generator washer from the rear rotor bearing. Withdraw the rotor from the drive-end frame. Keep the washer with the rotor and protect the slip rings. · RM000001890000X Step 4(c) and 5
9. With the rotor isolated, check across the slip rings for 2.3 to 2.7 Ω at 20 °C (68 °F). Check ring to rotor core for at least 10 kΩ. Replace the rotor if either test fails. · RM00000188X000X Steps 1(a) to (b)
10. Inspect both slip rings for scoring and roughness. Measure their diameters. Standard is 14.2 to 14.4 mm and minimum is 14.0 mm. Replace a damaged or undersize rotor. Check the rear bearing and replace the rotor assembly if that bearing is rough or worn. · RM00000188X000X Steps 1(c) to (d) and 4
11. Measure each brush projecting from its guide, as shown in inspection §2. Standard exposed length is 10.5 mm, minimum 4.5 mm. Replace the brush holder assembly if below the limit. · RM00000188X000X Step 2(a)
12. Check the drive-end bearing for wear or roughness. If good, leave it installed and skip the next two replacement steps. The rear bearing belongs to the rotor assembly. · RM00000188X000X Steps 3 to 4 · different bearing repairs
13. Bearing replacement only. Remove the four retainer screws and the retainer. Support the frame. Use tools 09950-60010 and 09950-70010 with adapters 09951-00250 and 09951-07100 to tap out the old bearing from the side shown in replacement §1(b). · RM0000018Z4000X Steps 1(a) to (b) · tools and support
14. Press a new bearing in squarely with the same tools and support shown in §1(c). Apply force at the outer race. Seat the retainer and tighten its four screws to 2.3 N·m (20 in·lbf). Check that the bearing turns smoothly. · RM0000018Z4000X Steps 1(c) to (d)
15. For assembly, rest the drive-end frame on the pulley as in Toyota §1. Seat the rotor in the frame. Refit the generator washer on the rear bearing in the illustrated position. Confirm that no part is cocked or trapped. · RM000001891000X Step 1 and 2(a) · washer
16. Align the coil assembly and use tool 09285-76010 with a press as shown in §2(b). Press slowly and squarely. Install all four housing bolts and tighten to 5.8 N·m (51 in·lbf). Do not use the bolts to draw the assembly together. · RM000001891000X Steps 2(b) to (c) · press and bolts
17. Fit the pulley and start its nut by hand. Hold tool A with a torque wrench and tighten B clockwise to 39 N·m. Confirm A is secured to the rotor shaft. Secure C in the vise, insert B and engage the pulley nut. · RM000001891000X Steps 3(a) to (e) · tool setting
18. Turn A in the tightening direction in reassembly §3(f) and torque the pulley nut to 111 N·m (81 ft·lbf). Remove the unit from C. Turn B and release both A and B. Check for free rotation. · RM000001891000X Steps 3(f) to (h) · pulley nut
19. Compress both brushes into the holder. Insert a 1.0 mm retaining pin through the hole. Seat the holder squarely, tighten both screws to 1.8 N·m (16 in·lbf) and withdraw the pin. Confirm the brushes contact the slip rings. · RM000001891000X Steps 4(a) to (c)
20. Refit the terminal insulator to the rectifier frame in the orientation shown in §5(a). Fit the rear end cover and tighten all three nuts to 4.6 N·m (41 in·lbf). Keep the stud insulated. · RM000001891000X Steps 5(a) to (b)
21. Check the pulley seating, quiet rotation, insulator, guard clearance and tool count. Return to the alternator replacement job for mounting, cable torque, belt routing and the loaded and no-load charging tests. · RM00000188W000X Steps 1 to 6 · installation on the engine

#### Related repairs

- [Starting and charging](sta.md) · Replace the alternator

#### Scope and references

Checked brush and slip-ring measurements, rotor isolation, puller and press sequence, holding tool setup and pulley half-turn limit. Resolved the brush screw conversion against reassembly §4 and the 1.8 N·m specification.

- RM00000188S000X · Charging System • Precaution
- RM00000188Y000X · Generator • Components
- RM000001890000X · Generator • Disassembly
- RM00000188X000X · Generator • Inspection
- RM0000018Z4000X · Generator • Replacement
- RM000001891000X · Generator • Reassembly
- RM000001EYQ000X · 2UZ-FE Charging • Service Data
- RM000001EYR000X · 2UZ-FE Charging • Torque Specifications
- RM00000188Z000X · Generator • Removal
- RM00000188W000X · Generator • Installation
- [EPC-charge](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/alternator.html>) · U.S. catalog • Alternator 27060-50360, 12 V 130 A

## Symptoms

### Nothing happens at START

1. Confirm the brake is applied and the selector is in P. Try another registered key. Check the security indicator and save all codes.
2. Use “Find out why it does not turn”. Never bridge the relay or P/N switch.

### One click or repeated clicks

1. Inspect terminals, cable drops and the battery under load. A resting reading alone cannot prove capacity.
2. A single click can also come from worn magnetic-switch contacts or a binding starter. Confirm the feeds and circuit before removing the intake.

### The starter spins without turning the engine

1. Switch off. Inspect the overrunning clutch, pinion and ring gear after safe removal.

### The engine turns but does not start

1. Check immobilizer indications, fuel level and codes. Use the ignition and fuel diagnostic procedures.
2. Avoid repeated cranking. See the owner’s manual pp. 270 to 271 before any further attempt.

### Starter stays on after you release the key

1. The ECM can continue cranking in ON. Turn fully OFF to interrupt the hold.
2. If cranking continues after the engine fires, shut down immediately. Check the relay, switch, P/N circuit and STA signal before operating the truck again.

### Charge warning while driving

1. Stop safely at once and switch off. Arrange service. A failed belt can stop the water pump and power steering.
2. With the engine stopped check belt routing, G1 and G2, the 140 A ALT link and FR-IG, ALT-S and MET fuses.

### Battery goes flat when parked

1. Check battery condition, charging, lamps and accessories. Use a qualified key-off draw test after modules sleep. A generic current threshold can miss normal timed loads such as the fuel vapor monitor.

## Trouble codes

- **P0617** · STA signal high while driving. Toyota’s detection conditions include over 20 km/h (12 mph), over 1,000 rpm and STA for 20 seconds. Check P1, the key switch, relay and signal wiring.
- **P0560** · ECM backup supply interruption. Check the battery, EFI OR ECD No. 1 fuse and E9-3 BATT feed. This code alone does not identify an alternator fault.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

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

### Charging circuit

B feeds the 140 A ALT link. S senses battery voltage, IG powers the regulator and L feeds the warning lamp, body ECU and AHC controller. Use a suitable charging tester. Never disconnect the battery while running, place an ammeter across it or use a high-voltage insulation tester. EM0011U CS 1 · overall 2 p. 454 · RM0010U RM000001EYQ000X, RM00000188S000X, RM00000188V000X.

From | signal | color | through | to

- Fusible link block F19-1 | B | B | direct | Alternator G2-1
- Engine room fuses ALT-S | S | W-L | 1A-39 > EE2-3 | Alternator G1-1
- Engine room fuses FR-IG | IG | B-W | 1A-60 > EE2-1 | Alternator G1-2
- Alternator G1-4 | L | B → SB | EE2-2 > 1A-40 > 1B-38 > 2B-6 > 2Q-38 | Combination meter C14-14 | Changes after 2Q-38 → SB | B from G1-4 through EE2-2 and 2B-6. This branch leaves 2Q-38 as SB for C14-14.
- Alternator G1-4 | L | B | EE2-2 > 1A-40 > 1B-38 > 2B-6 > 2G-8 | Body control unit B7-14
- Alternator G1-4 | L | B | EE2-2 > 1A-40 > 1B-38 > 2B-6 > 2E-36 | AHC control unit S20-2
- Fuses, right side panel MET-7.5A | - | SB | 3Q-7 | Combination meter C12-10

Measure at | condition | correct value

- Charge lamp | Key ON before starting / engine running | On / off
- Battery posts | Idle to 2,000 rpm, loads off | 13.2 to 14.8 V
- Alternator output, suitable tester | Idle to 2,000 rpm, loads off | At most 10 A
- Alternator output, suitable tester | 2,000 rpm, high beams and blower on high | At least 30 A. A full battery can draw less.
- Fuses and high-current fuses | Isolated with power disconnected | Below 1 Ω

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
