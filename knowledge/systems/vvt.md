# VVT-i valve timing and ACIS

Oil pressure moves four vanes inside each timing tube. The intake shaft turns relative to its pulley. Exhaust timing stays fixed because the housing drives the exhaust gear. Choose a bank, then open the cutaway to see the moving parts.

> Keep clothing and tools clear of moving drive belts and the fan. Stop the engine before touching a valve, connector or hose.

## Where the values come from

Sources and limits
Toyota’s U.S. 2006 New Car Features book NCF275U, pp. 42 and 64 to 69, covers valve events, the controller and ACIS. Only the endpoints describe the published range. Intermediate angles, chambers, spring shapes, lobe lift and oil paths are illustrations.
See the repair steps for individual RM0010U links. The camshaft procedure uses head removal and installation, disassembly, inspection and reassembly. Bank 1 is the left side. Bank 2 is the right. The lock pin and rotor are visible for explanation only.
ACIS has a separate short lead between V9 and the valve. RM0010U component drawing 3 shows the two fasteners. Disc travel, hose routing and rod stroke illustrate the mechanism. Use the inspection illustration to identify E and F and terminal polarity.
Sensor labels follow EM0011U and the U.S. engine diagnostics. Suggestions for a noise or a loss of power are starting points. Follow the diagnostic chart for the actual code.

## Operation

**Engine off, start**  
At rest a spring seats the lock pin at full retard, limiting movement before oil pressure builds. The pin releases as oil pressure rises. A noise alone cannot identify a faulty controller.

**Idle**  
The valve sends oil to the retard side. The intake valves open late, so almost no exhaust gas flows back into the intake. The idle stays even.

**You accelerate**  
The ECU sends more current to the valve. The oil goes to the advance side and pushes the vanes forward. The oil on the other side runs back to the pan. The intake valves now close earlier, so more air stays in the cylinder, and the torque rises.

**Hold the angle**  
The camshaft has the angle that the ECU wants. The valve closes both sides. The oil cannot leave, so the vanes stay in their place. The VVT sensor measures the angle, and the ECU corrects it again and again.

**High engine speed**  
At high speed and full load, the air still flows in after the piston turns around. The ECU moves the camshaft back, so the intake valves close later and more air gets in.

**Oil control valve stuck**  
Dirt holds the valve open to the advance side, so the camshaft stays forward at idle. The idle is rough, and the engine can stall. The ECU stores a code, for example P0011 for the left side or P0021 for the right side.

## Checks, limits and tables

Turn the camshaft
Bank in diagram and cutaway
Bank 1 · Left Bank 2 · Right
Advance in crank degrees 0°
Turn the engine slowly Look inside the housing
At maximum advance the intake cam moves 22.5° relative to the pulley, equivalent to 45° at the crank. Exhaust opens 46° before bottom dead center and closes 3° after top dead center. The cutaway hides the pulley and front face for study. Never open the real timing tube.
Driving | Intake camshaft
Start, cold engine and idle | Most retarded
Light load | Retarded
Middle load | Advanced. Some exhaust gas stays in the cylinder, and the engine uses less fuel.
High load, low and middle speed | Advanced, for more torque
High load, high speed | Retarded, for more power
ACIS intake paths
The intake has eight short passages on a single shaft. The vacuum switching valve (VSV) under the manifold controls the actuator at the rear. Choose a view to expose the linkage.
Eight valves Actuator VSV & hoses
Long path Short path
Return to valve timing
The chart shows the approximate changeover in NCF275U, p. 69. Watch the rod at idle using the repair procedure. Do not use high engine speed to test the linkage.
Engine speed | Throttle | Path
Below 4,200 rpm | Any | Long
4,200 rpm or more | Open less than 60° | Long
4,200 rpm or more | Open 60° or more | Short
Torques
Joint | Toyota value
Timing tube to camshaft | 78 N·m (58 ft·lbf)
Screw plug of the timing tube | 15 N·m (11 ft·lbf)
Pulley ring, 4 bolts | 8.1 N·m (72 in·lbf)
Camshaft drive gear, 4 bolts | 7.5 N·m (66 in·lbf)
Camshaft bearing caps, 1 to 20 | 16 N·m (12 ft·lbf)
Cap bolts 21 and 22 | 7.5 N·m (66 in·lbf)
Head cover, 9 bolts each side | 6.0 N·m (53 in·lbf)
VVT sensor or oil control valve, one bolt each | 7.5 N·m (66 in·lbf)
Camshaft position sensor, bolt and stud | 7.5 N·m (66 in·lbf)
Use each bank’s bolt positions and order in RM000000SMR003X. The cap removal sequence differs. The two small cap bolts and the four rear drive gear bolts share a torque value. The front housing screws must stay untouched.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Test an oil control valve

**A · 2006 U.S. Toyota reference**

RM0010U · VVT diagnostics and oil control valve

The filter sits under a camshaft bearing cap. Its inspection requires cylinder head work.

> Only use the tester with the engine running as specified. Keep clear of the fan and belts. Switch the ignition off before changing connections.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Bank 1 (left) · Bank 2 (right)

1. Record codes, pending codes and freeze-frame data before disconnecting power. Bank 1 is left (C32), bank 2 right (C33). P0010 and P0020 are circuit faults. Use the corresponding RM000000USA007X wiring checks. Use the following timing checks for P0011, P0012, P0021 or P0022. · RM000000USA007X Codes and inspection · P0010 and P0020
2. Check engine oil level and condition. Secure the truck in P with the parking brake applied. In a ventilated work area, connect a Toyota-capable tester to DLC3 before starting. Keep tools and hands away from the fan and belts. · RM000000TSG008X Step 1(a) · oil checks in lubrication inspection 1 to 2
3. Warm the engine and let it idle. Select the VVT CTRL active test for bank 1 or 2. Command one bank at a time. Expect a normal idle with control off and rough running or a stall with it on. End the test. A stall is possible even with a good valve. · RM000000TSG008X Steps 1(b) to (d) · VVT CTRL
4. If the response is normal, follow Toyota step 2 to check for prompt, linear cam-angle changes. A pass leads to the recurrence test in step 3. Stop here if it passes. With an abnormal response or recurring code, switch off, let it cool and follow step 4. Correct any loose belt or timing error before proceeding. · RM000000TSG008X Steps 2 to 4 · follow the result arrows
5. For component inspection, switch off and unplug the valve. Measure across the two valve terminals. The specification is 6.9 to 7.9 Ω at 20 °C (68 °F). Replace a valve that fails. For removal, follow Replace a camshaft oil control valve. · RM000000TSG008X Steps 5(a) to (c)
6. With the valve removed and away from fuel or vapors, apply battery positive to valve terminal 1 and negative to terminal 2 using protected test leads. Never energize the harness. Check for quick spool travel and return on release, then remove power. Replace a valve that sticks or fails to return. · RM0000017FK001X Step 1(b) · terminal polarity and movement
7. Only if the timing diagnostic reaches step 6, inspect the screen for blockage. Access requires the head cover and camshaft bearing cap. Use Toyota’s cam support, timing, loosening, resealing and tightening instructions before disturbing a cap. The screen is not accessed through a plug by the valve. Step 7 addresses the timing tube if the screen is clear. · RM000000TSG008X Steps 6 to 7 · screen and timing tube

#### Related repairs

- [VVT-i valve timing and ACIS](vvt.md) · Replace a camshaft oil control valve
- [Engine, oil and timing belt](eng.md) · Measure the oil pressure
- [VVT-i valve timing and ACIS](vvt.md) · Remove a camshaft timing tube
- [Engine, oil and timing belt](eng.md) · Replace the timing belt

#### Scope and references

Separated circuit and timing codes. Confirmed bank assignment, resistance, bench polarity and access in the 2006 test and cylinder head illustrations.

- RM000000TSG008X · SFI System • P0011,P0012,P0021,P0022
- RM0000017FK001X · Camshaft Timing OIL Control Valve Assembly • Inspection
- RM000000USA007X · SFI System • P0010,P0020
- RM000000SMU003X · Cylinder Head • Components
- RM000000SMV003X · Cylinder Head • Removal
- RM000000SMR003X · Cylinder Head • Installation
- RM000000USU008X · SFI System • P0016,P0018
- RM000000YE1005X · SFI System • P0340,P0341,P0345,P0346
- RM000000TMH005X · SFI System • P1340,P1341
- RM0000018H6000X · VVT Sensor • Installation
- RM0000017FN001X · Camshaft Position Sensor • Installation
- RM000000PX6002X · Lubrication System • ON-Vehicle Inspection
- RM000000PDK00EX · SFI System • DTC Check / Clear
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation

### Replace a camshaft oil control valve

**A · 2006 U.S. Toyota reference**

RM0010U · Oil control valve

The external valve is separate from the internal screen. Check which bank needs attention.

> Let the engine cool. Keep dirt out of the oil passage. Never turn the engine or energize the valve during removal.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Bank 1 (left) · Bank 2 (right)

1. Choose the affected bank. Bank 1 is the left side, bank 2 the right. Keep the filter in place. Valve replacement does not open the cylinder head. Let the engine cool, record diagnostics and settings, switch the ignition off and disconnect the negative battery cable. Wait at least 90 seconds for SRS reserve power. · RM0000017FM001X Step 1 · battery
2. Remove the two nuts and two bolts from the V-bank cover. Lift the cover off. · RM0000017FM001X Step 2(a)
3. Identify and disconnect the three hoses on the intake air connector. Remove the two mounting bolts and loosen both clamps. Remove the pipe and protect the open intake from dirt. · RM0000017FM001X Steps 3(a) to (c)
4. Disconnect C32 for the left bank or C33 for the right. Clean around the seat. Remove the single bolt and withdraw the valve. Remove its old O-ring and check that none remains in the bore. · RM0000017FM001X Steps 4 to 5 · selected bank only
5. Install a new O-ring. Toyota specifies a light coat of engine oil on the bank 1 ring. Seat the valve squarely, tighten its bolt to 7.5 N·m (66 in·lbf) and reconnect it. Both banks use the same bolt torque. · RM0000017FJ001X Steps 1 to 2 · selected bank only
6. Refit the intake connector with its two mounting bolts and two clamp bolts. Toyota lists 5.0 N·m (44 in·lbf) for this step. Reconnect all three hoses. · RM0000017FJ001X Steps 3(a) to (b)
7. Refit the V-bank cover with its two nuts and two bolts at 7.5 N·m (66 in·lbf). Reconnect the negative cable, perform required initialization and check for leaks and recurring codes. · RM0000017FJ001X Steps 4 to 6

#### Related repairs

- [VVT-i valve timing and ACIS](vvt.md) · Test an oil control valve

#### Scope and references

Confirmed one seal per valve, both bank torques and the intake air connector sequence. Removed the unrelated filter operation.

- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FK001X · Camshaft Timing OIL Control Valve Assembly • Inspection
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018UO000X · Repair Instruction • Precaution

### Remove a camshaft timing tube

**A · 2006 U.S. Toyota reference**

RM0010U · VVT-i timing tube and drive gear

Workshop reference. The tube comes off a removed intake camshaft. Use the Toyota illustrations at each stage. The model cannot establish timing, torque order or seal orientation.

> Before releasing the belt verify No. 1 on compression, then turn the engaged engine by hand about 45° counterclockwise from TDC to 45° BTDC. Never repeat that offset after belt removal. Keep the four timing tube housing screws in place.

Head removal 1 to 37, disassembly 5, inspection 12 to 15, reassembly 1 to 2 and installation 9 to 46. See belt removal 27 and installation 1. The camshaft steps assume access under the full Toyota teardown. Use component drawing 8 and the installation drawings together. The two rear stampings and the pulley bolt circle are selectable separately.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Bank 1 (left)

1. Choose the bank. LH bank 1 uses intake cam No. 3 and exhaust cam No. 4. Record diagnostics first. Work cold. Stop if you cannot follow the complete cylinder head access procedure. Do not undo the housing screws. · RM000000SMV003X Steps 1 to 28
2. Discharge fuel pressure by Toyota’s procedure before isolating the negative battery cable. Wait at least 90 seconds. Drain the engine oil. Follow the timing belt removal instructions, including the indexed crank position before releasing tension. · RM000000SMV003X Steps 1 to 4
3. With the belt still engaged, confirm No. 1 compression TDC. Check the crank mark at the oil pump and both cam pulley marks against the rear plates. If a mark disagrees, stop and establish timing by the manual. · RM000000SLE004X Step 27(a)
4. From verified compression TDC, turn the crank by hand about 45° counterclockwise to 45° BTDC. Confirm the illustrated cutout before releasing the belt. Finish belt removal as directed. Do not use the starter or rotate free shafts independently. · RM000000SLE004X Step 27(a)
5. Continue the head-removal chapter through step 28. Account for fuel pipes, front exhaust, intake, secondary air, sensors, starter, water piping, dipstick, coils and plugs. Keep dirt out. Save each bank’s nine cover bolts and washers in order. · RM000000SMV003X Steps 5 to 28
6. Verify No. 1 at the same 45° BTDC position before camshaft work. Do not add another 45°. If the belt is off and crank position is uncertain, stop. Turning a shaft to hunt for a mark can bend valves. · RM000000SMV003X Step 29
7. Hold the selected pulley with SST 09960-10010, 09962-01000 and 09963-01000. Remove the four outer pulley bolts. The four dark screws on the inner circle set the controller backlash. Leave them in place. · RM000000SMV003X Steps 30 to 31
8. Draw the pulley forward off the locating pin. Keep LH and RH separate and protect the signal target on the back of the LH pulley. Never use the belt as a holding tool. · RM000000SMV003X Steps 30 to 31
9. Remove the two bolts and lift the narrow No. 2 rear plate clear. Record its position over the larger rear plate. · RM000000SMV003X Steps 32 and 34
10. Remove the main LH rear plate bolt and take off the plate. The camshaft position sensor and its own stud came off in step 12. · RM000000SMV003X Steps 33 and 35
11. Keep the cams level throughout. Use the wrench flats of exhaust cam No. 4 to bring the service hole upward. Install the M6 × 1.0 service bolt, length 16 to 20 mm, to secure the sub-gear to the main gear. Verify the spring load is trapped before loosening caps. · RM000000SMV003X Steps 36 to 37, a to b
12. Use the No. 4 cam flats to align the double dots on the LH drive gear and driven main gear. Compare directly with step 36(c). Marks here are for gear identification only. · RM000000SMV003X Steps 36 to 37, c
13. Open the bank-specific loosening picture for LH bank 1. Loosen all 22 cap bolts evenly in several passes following that sequence. Protect the thrust surfaces. Never pry on a shaft or allow valve force to cock it. · RM000000SMV003X Steps 36 to 37, d
14. Keep parts in order by bank and position. Collect 22 bolts, four seal washers, the oil feed pipe, nine caps, housing plug and oil control valve filter. Record filter orientation. Keep each cap matched to its original bore. · RM000000SMV003X Steps 36 to 37, e
15. Lift the supported camshafts level and parallel to the head. Protect the journals. The exhaust sub-gear stays secured. The next steps are on the removed intake camshaft. · RM000000SMV003X Steps 36 to 37, e
16. Support the removed intake camshaft by its hex flats in a vise. Protect machined surfaces. Never grip a lobe or the tube. If anyone removed one of the four housing screws that set backlash, replace the timing tube assembly. · RM000000SM0004X Step 5(a)
17. Locate the center screw plug and the washer below it. Remove both. Leave all four surrounding screws in place. The pulley bolts have already been removed. · RM000000SM0004X Step 5(b)
18. Use a 10 mm hexagon wrench in the recessed center bolt. Remove that bolt while supporting the camshaft at its hex. · RM000000SM0004X Step 5(c)
19. Withdraw the timing tube and drive gear together from the intake camshaft. Support the gear and keep the locating features free of damage. · RM000000SM0004X Step 5(d)
20. Turn to the rear face of the removed assembly. Hold it with 09960-10010, 09962-01000 and 09963-00500. Use a 5 mm hexagon wrench on the four drive gear screws. Protect the tube. · RM000000SM0004X Step 5(e)
21. Slide the drive gear off its locating pin, then remove the camshaft setting oil seal. Note which way the seal faces. Keep metal tools away from the journal and lip surfaces. · RM000000SM0004X Step 5(e)
22. Inspect intake cam No. 3. Use V-blocks and a dial indicator on the middle journal. Maximum runout is 0.03 mm. Micrometer lobe height is normally 42.61 to 42.71 mm, minimum 42.46. Replace a cam outside the service limits. · RM000000SLX004X Steps 12 and 14, a to d
23. Measure diameters with a micrometer. Main cam journals are 26.954 to 26.970 mm, cam to tube 30.984 to 31.000 mm, outer tube journal 39.955 to 39.964 mm. Check oil clearance if outside these ranges. · RM000000SLX004X Steps 12 and 14, c to d
24. For inspection, temporarily refit the drive gear and place the tube on the intake cam. Check for smooth rotation as shown. Toyota calls for replacement of the tube and camshaft as necessary. Do not blow air into the tube or open the sealed housing. · RM000000SLX004X Steps 12 and 14, d to e
25. Clean journals and caps and look for scoring or flaking. A damaged bearing requires a matched head and cap set. Under the inspection setup only, place Plastigage across each journal, install the caps as directed and keep the cam still. Measure the widest strip after lifting each cap. · RM000000SLX004X Steps 12 and 14, f
26. Cam oil clearance is normally 0.030 to 0.071 mm, maximum 0.100. The tube journal is 0.036 to 0.057 mm, maximum 0.075. Remove all gauge material. Excess clearance calls for a camshaft and tube, and the head with its matched caps if required. · RM000000SLX004X Steps 12 and 14, f
27. Use a dial indicator in the specified reinstalled test setup. Move the intake cam axially. Normal end play is 0 to 0.040 mm, maximum 0.12. Replace the cam if over the limit and the head and cap set if necessary. · RM000000SLX004X Steps 12 and 14, g
28. Backlash inspection requires the controlled sub-gear disassembly in SM0004X step 6. Use the specified holder to unload it. Never remove the service bolt under spring load. Follow the picture with the sub-gear and front bearing cap absent. · RM000000SLX004X Steps 12 and 14, h to k
29. Measure gear backlash with a dial indicator. Standard is 0.020 to 0.200 mm, maximum 0.30. If over, replace the drive gear and exhaust cam No. 4. Complete the inspection and remove the trial assembly per steps i to k. Check the exhaust cam under step 13 or 15 for its bank. · RM000000SLX004X Steps 12 and 14, h to k
30. If disturbed, reassemble the exhaust gear exactly as shown. Engage the pins with the spring, install the sub-gear, wave washer and retaining ring. With the prescribed tool align the holes and teeth, and secure the preload with the service bolt. Keep it secured through cap tightening. · RM000000SM1004X Step 1
31. Install a new oil seal onto the timing tube. Confirm front direction in the figure. Slide it fully to the stop without folding the lip. This is a different seal from the center plug washer. · RM000000SM1004X Step 2(a)
32. Align the knock pin on the tube with the drive gear groove. Start the four rear bolts by hand. Use 09960-10010 with 09962-01000 and 09963-00500 and a 5 mm hex. Tighten evenly in stages to 7.5 N·m (66 in·lbf). · RM000000SM1004X Steps 2(b) to (c)
33. Secure the intake cam by its hex flats without damaging it. Match its locating pin to the groove in the tube. Slide the assembly home by hand. Do not draw it in using the bolt. · RM000000SM1004X Steps 2(d) to (e)
34. With the tube fully seated, torque the central bolt to 78 N·m (58 ft·lbf) using the 10 mm hex. Leave the four housing screws alone. · RM000000SM1004X Step 2(f)
35. Place the seal washer under the screw plug. Install the plug at 15 N·m (11 ft·lbf). Never use the plug as a turning point for a camshaft. · RM000000SM1004X Step 2(g)
36. Before refitting cams, verify the safe crank position and the state of the head and lifters. If the head came off, complete the preceding head installation procedure. Clean and oil the cam surfaces, gears and head journals as directed. Keep shafts level. · RM000000SMR003X Steps 9 and 13
37. Place the No. 3 and No. 4 shafts with the double marks aligned as in step 9(b). Keep the exhaust service bolt in place. · RM000000SMR003X Steps 9(b) and 13(b) to (c)
38. Remove old sealant from the cam housing plug. Apply Toyota black seal packing or ThreeBond 1207B equivalent in the illustrated locations and seat the plug. Install the oil control valve screen in the correct direction. · RM000000SMR003X Steps 9(c) to (e) and 13(d) to (f)
39. Clean the front cap. Lay a 1.5 to 2.0 mm bead of the specified sealant along Toyota’s pattern. Keep the grooves clear. Fit the front cap to locate thrust, then the other caps in order with arrows forward. Press in the camshaft oil seal. · RM000000SMR003X Steps 9(f) to (i) and 13(g) to (j)
40. Use four new seal washers under bolt heads 1 to 4. Keep oil off the undersides of those heads. Lightly oil threads and head contact faces on bolts 5 to 22. Install the oil feed pipe and all 22 bolts per head. · RM000000SMR003X Steps 9(j) to (l) and 13(k) to (m)
41. Use the installation sequence in the drawing for LH bank 1. Tighten evenly in several passes. Bolts 1 to 20 take 16 N·m (12 ft·lbf). Positions 21 and 22 take 7.5 N·m (66 in·lbf). Only then remove the service bolt. Check that none remain. · RM000000SMR003X Steps 9(m) to (n) and 13(n) to (o)
42. Fit the LH rear plate. Tighten its bolt to 7.5 N·m (66 in·lbf). Leave the camshaft position sensor for step 36. · RM000000SMR003X Steps 10 and 14 · see component drawing 8
43. Install the No. 2 rear plate on the main stamping. Tighten the two bolts to 7.5 N·m (66 in·lbf). · RM000000SMR003X Steps 11 and 15
44. Locate the pin on the controller flange. Align it with the open groove inside the timing pulley. Slide the pulley on without forcing it. · RM000000SMR003X Steps 12 and 16
45. Start all four outer bolts. Hold the pulley with 09960-10010, 09962-01000 and 09963-01000. Tighten the bolts to 8.1 N·m (72 in·lbf). Account for all tools and service bolts on both banks. · RM000000SMR003X Steps 12 and 16
46. Use the belt installation procedure. With the crank still at the protected position, return the cams to their marks under control. Then bring the crank to its oil pump mark and verify timing before fitting the belt. Never restrain shafts with the belt. · RM000000SLB004X Step 1
47. Complete belt installation and tensioning. Turn the crank slowly by hand two full revolutions clockwise and recheck the fixed marks at No. 1 compression TDC. Stop at any hard resistance. No starter use. · RM000000SLB004X Step 1
48. Check cold valve clearance at the listed positions. Intake 0.15 to 0.25 mm. Exhaust 0.25 to 0.35 mm. Follow Toyota’s shim procedure where required. Confirm the result before closing the heads. · RM000000SMC004X Steps 13 to 17
49. Remove old sealant. Clean and degrease the illustrated head joints. Apply 1207B or the specified equivalent. Use new cover gaskets and install the nine seal washers per side. Fit promptly within five minutes. Tighten the nine bolts evenly in passes to 6.0 N·m (53 in·lbf). · RM000000SMR003X Steps 19 to 20
50. If removed, install the LH oil filler housing with a new gasket and two nuts at 7.5 N·m (66 in·lbf). Complete the cited installation sequence. Check fluids including fresh engine oil, fuel fittings and every connector. Restore power and initialization per Toyota. · RM000000SMR003X Steps 19 to 46
51. Wait at least two hours after applying cover seal packing before starting. Verify oil and coolant levels and a dry fuel system. Stop immediately for oil warning, fuel or coolant leakage, abnormal noise or overheating. Recheck codes and leaks. · RM000000SMR003X Steps 19 to 20 and 44 to 46

#### Bank 2 (right)

1. Choose the bank. RH bank 2 uses intake cam No. 1 and exhaust cam No. 2. Record diagnostics first. Work cold. Stop if you cannot follow the complete cylinder head access procedure. Do not undo the housing screws. · RM000000SMV003X Steps 1 to 28
2. Discharge fuel pressure by Toyota’s procedure before isolating the negative battery cable. Wait at least 90 seconds. Drain the engine oil. Follow the timing belt removal instructions, including the indexed crank position before releasing tension. · RM000000SMV003X Steps 1 to 4
3. With the belt still engaged, confirm No. 1 compression TDC. Check the crank mark at the oil pump and both cam pulley marks against the rear plates. If a mark disagrees, stop and establish timing by the manual. · RM000000SLE004X Step 27(a)
4. From verified compression TDC, turn the crank by hand about 45° counterclockwise to 45° BTDC. Confirm the illustrated cutout before releasing the belt. Finish belt removal as directed. Do not use the starter or rotate free shafts independently. · RM000000SLE004X Step 27(a)
5. Continue the head-removal chapter through step 28. Account for fuel pipes, front exhaust, intake, secondary air, sensors, starter, water piping, dipstick, coils and plugs. Keep dirt out. Save each bank’s nine cover bolts and washers in order. · RM000000SMV003X Steps 5 to 28
6. Verify No. 1 at the same 45° BTDC position before camshaft work. Do not add another 45°. If the belt is off and crank position is uncertain, stop. Turning a shaft to hunt for a mark can bend valves. · RM000000SMV003X Step 29
7. Hold the selected pulley with SST 09960-10010, 09962-01000 and 09963-01000. Remove the four outer pulley bolts. The four dark screws on the inner circle set the controller backlash. Leave them in place. · RM000000SMV003X Steps 30 to 31
8. Draw the pulley forward off the locating pin. Keep LH and RH separate and protect the signal target on the back of the LH pulley. Never use the belt as a holding tool. · RM000000SMV003X Steps 30 to 31
9. Remove the two bolts and lift the narrow No. 2 rear plate clear. Record its position over the larger rear plate. · RM000000SMV003X Steps 32 and 34
10. Remove the bolt and stud bolt from the RH rear plate. Keep the stud identified for this bank. Lift the plate off. · RM000000SMV003X Steps 33 and 35
11. Keep the cams level throughout. Use the wrench flats of exhaust cam No. 2 to bring the service hole upward. Install the M6 × 1.0 service bolt, length 16 to 20 mm, to secure the sub-gear to the main gear. Verify the spring load is trapped before loosening caps. · RM000000SMV003X Steps 36 to 37, a to b
12. Use the No. 2 cam flats to move the single mark on the RH main gear by about 10° exactly as in step 37(c). Use the factory picture to determine direction. · RM000000SMV003X Steps 36 to 37, c
13. Open the bank-specific loosening picture for RH bank 2. Loosen all 22 cap bolts evenly in several passes following that sequence. Protect the thrust surfaces. Never pry on a shaft or allow valve force to cock it. · RM000000SMV003X Steps 36 to 37, d
14. Keep parts in order by bank and position. Collect 22 bolts, four seal washers, the oil feed pipe, nine caps, housing plug and oil control valve filter. Record filter orientation. Keep each cap matched to its original bore. · RM000000SMV003X Steps 36 to 37, e
15. Lift the supported camshafts level and parallel to the head. Protect the journals. The exhaust sub-gear stays secured. The next steps are on the removed intake camshaft. · RM000000SMV003X Steps 36 to 37, e
16. Support the removed intake camshaft by its hex flats in a vise. Protect machined surfaces. Never grip a lobe or the tube. If anyone removed one of the four housing screws that set backlash, replace the timing tube assembly. · RM000000SM0004X Step 5(a)
17. Locate the center screw plug and the washer below it. Remove both. Leave all four surrounding screws in place. The pulley bolts have already been removed. · RM000000SM0004X Step 5(b)
18. Use a 10 mm hexagon wrench in the recessed center bolt. Remove that bolt while supporting the camshaft at its hex. · RM000000SM0004X Step 5(c)
19. Withdraw the timing tube and drive gear together from the intake camshaft. Support the gear and keep the locating features free of damage. · RM000000SM0004X Step 5(d)
20. Turn to the rear face of the removed assembly. Hold it with 09960-10010, 09962-01000 and 09963-00500. Use a 5 mm hexagon wrench on the four drive gear screws. Protect the tube. · RM000000SM0004X Step 5(e)
21. Slide the drive gear off its locating pin, then remove the camshaft setting oil seal. Note which way the seal faces. Keep metal tools away from the journal and lip surfaces. · RM000000SM0004X Step 5(e)
22. Inspect intake cam No. 1. Use V-blocks and a dial indicator on the middle journal. Maximum runout is 0.03 mm. Micrometer lobe height is normally 42.61 to 42.71 mm, minimum 42.46. Replace a cam outside the service limits. · RM000000SLX004X Steps 12 and 14, a to d
23. Measure diameters with a micrometer. Main cam journals are 26.954 to 26.970 mm, cam to tube 30.984 to 31.000 mm, outer tube journal 39.955 to 39.964 mm. Check oil clearance if outside these ranges. · RM000000SLX004X Steps 12 and 14, c to d
24. For inspection, temporarily refit the drive gear and place the tube on the intake cam. Check for smooth rotation as shown. Toyota calls for replacement of the tube and camshaft as necessary. Do not blow air into the tube or open the sealed housing. · RM000000SLX004X Steps 12 and 14, d to e
25. Clean journals and caps and look for scoring or flaking. A damaged bearing requires a matched head and cap set. Under the inspection setup only, place Plastigage across each journal, install the caps as directed and keep the cam still. Measure the widest strip after lifting each cap. · RM000000SLX004X Steps 12 and 14, f
26. Cam oil clearance is normally 0.030 to 0.071 mm, maximum 0.100. The tube journal is 0.036 to 0.057 mm, maximum 0.075. Remove all gauge material. Excess clearance calls for a camshaft and tube, and the head with its matched caps if required. · RM000000SLX004X Steps 12 and 14, f
27. Use a dial indicator in the specified reinstalled test setup. Move the intake cam axially. Normal end play is 0 to 0.040 mm, maximum 0.12. Replace the cam if over the limit and the head and cap set if necessary. · RM000000SLX004X Steps 12 and 14, g
28. Backlash inspection requires the controlled sub-gear disassembly in SM0004X step 6. Use the specified holder to unload it. Never remove the service bolt under spring load. Follow the picture with the sub-gear and front bearing cap absent. · RM000000SLX004X Steps 12 and 14, h to k
29. Measure gear backlash with a dial indicator. Standard is 0.020 to 0.200 mm, maximum 0.30. If over, replace the drive gear and exhaust cam No. 2. Complete the inspection and remove the trial assembly per steps i to k. Check the exhaust cam under step 13 or 15 for its bank. · RM000000SLX004X Steps 12 and 14, h to k
30. If disturbed, reassemble the exhaust gear exactly as shown. Engage the pins with the spring, install the sub-gear, wave washer and retaining ring. With the prescribed tool align the holes and teeth, and secure the preload with the service bolt. Keep it secured through cap tightening. · RM000000SM1004X Step 1
31. Install a new oil seal onto the timing tube. Confirm front direction in the figure. Slide it fully to the stop without folding the lip. This is a different seal from the center plug washer. · RM000000SM1004X Step 2(a)
32. Align the knock pin on the tube with the drive gear groove. Start the four rear bolts by hand. Use 09960-10010 with 09962-01000 and 09963-00500 and a 5 mm hex. Tighten evenly in stages to 7.5 N·m (66 in·lbf). · RM000000SM1004X Steps 2(b) to (c)
33. Secure the intake cam by its hex flats without damaging it. Match its locating pin to the groove in the tube. Slide the assembly home by hand. Do not draw it in using the bolt. · RM000000SM1004X Steps 2(d) to (e)
34. With the tube fully seated, torque the central bolt to 78 N·m (58 ft·lbf) using the 10 mm hex. Leave the four housing screws alone. · RM000000SM1004X Step 2(f)
35. Place the seal washer under the screw plug. Install the plug at 15 N·m (11 ft·lbf). Never use the plug as a turning point for a camshaft. · RM000000SM1004X Step 2(g)
36. Before refitting cams, verify the safe crank position and the state of the head and lifters. If the head came off, complete the preceding head installation procedure. Clean and oil the cam surfaces, gears and head journals as directed. Keep shafts level. · RM000000SMR003X Steps 9 and 13
37. Place No. 1 and No. 2 shafts with the single marks aligned, then set them to the illustrated angle of about 10° per step 13(c). Keep the service bolt in place. · RM000000SMR003X Steps 9(b) and 13(b) to (c)
38. Remove old sealant from the cam housing plug. Apply Toyota black seal packing or ThreeBond 1207B equivalent in the illustrated locations and seat the plug. Install the oil control valve screen in the correct direction. · RM000000SMR003X Steps 9(c) to (e) and 13(d) to (f)
39. Clean the front cap. Lay a 1.5 to 2.0 mm bead of the specified sealant along Toyota’s pattern. Keep the grooves clear. Fit the front cap to locate thrust, then the other caps in order with arrows forward. Press in the camshaft oil seal. · RM000000SMR003X Steps 9(f) to (i) and 13(g) to (j)
40. Use four new seal washers under bolt heads 1 to 4. Keep oil off the undersides of those heads. Lightly oil threads and head contact faces on bolts 5 to 22. Install the oil feed pipe and all 22 bolts per head. · RM000000SMR003X Steps 9(j) to (l) and 13(k) to (m)
41. Use the installation sequence in the drawing for RH bank 2. Tighten evenly in several passes. Bolts 1 to 20 take 16 N·m (12 ft·lbf). Positions 21 and 22 take 7.5 N·m (66 in·lbf). Only then remove the service bolt. Check that none remain. · RM000000SMR003X Steps 9(m) to (n) and 13(n) to (o)
42. Fit the RH rear plate. Tighten the bolt to 7.5 N·m (66 in·lbf). The component drawing also calls out the RH stud, omitted from the installation text. Verify its position and value on the drawing. · RM000000SMR003X Steps 10 and 14 · see component drawing 8
43. Install the No. 2 rear plate on the main stamping. Tighten the two bolts to 7.5 N·m (66 in·lbf). · RM000000SMR003X Steps 11 and 15
44. Locate the pin on the controller flange. Align it with the open groove inside the timing pulley. Slide the pulley on without forcing it. · RM000000SMR003X Steps 12 and 16
45. Start all four outer bolts. Hold the pulley with 09960-10010, 09962-01000 and 09963-01000. Tighten the bolts to 8.1 N·m (72 in·lbf). Account for all tools and service bolts on both banks. · RM000000SMR003X Steps 12 and 16
46. Use the belt installation procedure. With the crank still at the protected position, return the cams to their marks under control. Then bring the crank to its oil pump mark and verify timing before fitting the belt. Never restrain shafts with the belt. · RM000000SLB004X Step 1
47. Complete belt installation and tensioning. Turn the crank slowly by hand two full revolutions clockwise and recheck the fixed marks at No. 1 compression TDC. Stop at any hard resistance. No starter use. · RM000000SLB004X Step 1
48. Check cold valve clearance at the listed positions. Intake 0.15 to 0.25 mm. Exhaust 0.25 to 0.35 mm. Follow Toyota’s shim procedure where required. Confirm the result before closing the heads. · RM000000SMC004X Steps 13 to 17
49. Remove old sealant. Clean and degrease the illustrated head joints. Apply 1207B or the specified equivalent. Use new cover gaskets and install the nine seal washers per side. Fit promptly within five minutes. Tighten the nine bolts evenly in passes to 6.0 N·m (53 in·lbf). · RM000000SMR003X Steps 19 to 20
50. If removed, install the LH oil filler housing with a new gasket and two nuts at 7.5 N·m (66 in·lbf). Complete the cited installation sequence. Check fluids including fresh engine oil, fuel fittings and every connector. Restore power and initialization per Toyota. · RM000000SMR003X Steps 19 to 46
51. Wait at least two hours after applying cover seal packing before starting. Verify oil and coolant levels and a dry fuel system. Stop immediately for oil warning, fuel or coolant leakage, abnormal noise or overheating. Recheck codes and leaks. · RM000000SMR003X Steps 19 to 20 and 44 to 46

#### Related repairs

- [Engine, oil and timing belt](eng.md) · Replace the timing belt
- [VVT-i valve timing and ACIS](vvt.md) · Test an oil control valve

#### Scope and references

Verified both bank sequences, the single 45° BTDC position, backlash restraint, inspection data, seal direction, tools and torques. Removed the earlier in-car shortcut and compressed-air test.

- RM000000SMU003X · Cylinder Head • Components
- RM000000SMV003X · Cylinder Head • Removal
- RM000000SM0004X · Cylinder Head • Disassembly
- RM000000SLX004X · Cylinder Head • Inspection
- RM000000SM1004X · Cylinder Head • Reassembly
- RM000000SMR003X · Cylinder Head • Installation
- RM000000SMC004X · Valve Clearance • Adjustment
- RM000000SLE004X · Timing Belt • Removal
- RM000000SLB004X · Timing Belt • Installation
- [EPC-cam2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/camshaft_valve.html>) · 2006 U.S. Toyota parts catalog • Camshaft and valve • 130850C
- [EPC-head2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/cylinder_head.html>) · 2006 U.S. Toyota parts catalog • Cylinder head and seals
- [Musashi-T1349](<https://www.musashi-os.co.jp/wordpress/wp-content/themes/musashioil_site/news_pdf/T1349.pdf#page=1>) · Musashi • T1349 dimensions and cross-reference 90311-71002
- [IH8-CamSeals](<https://forum.ih8mud.com/threads/cam-shaft-seals.860196/>) · IH8MUD • Camshaft seals and applicability by engine
- [EPC-plates2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/engine_fuel_tool/timing_gear_cover_rear_end_plate.html>) · US parts catalog • Rear timing plates and covers (05/2005 on)

### Test the ACIS valves

**A · 2006 U.S. Toyota reference**

RM0010U · ACIS on-vehicle and bench tests

Steps 1 to 5 are the in-vehicle test. Stop there if it passes. Further access requires fuel pressure relief and manifold removal. The wire support and switching valve have separate bolts.

> Keep clear of the running engine and linkage. Disconnect V9 at idle only if the upper plug is safely accessible. Never reach under the manifold with the engine running. Switch off before bench work.

Idle check §1, component plate 3, removal §§1 to 9, inspection §§1 to 2, installation §§1 to 11, ACIS at ECM E5.

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Work outdoors on level ground in Park, parking brake on and wheels chocked. Save fault codes and freeze-frame data. Leave fuel and coolant sealed for the idle check. With the engine off and cool, remove the two V-bank cover nuts and two bolts, then lift the cover. · RM0000018IV000X Drawing 1
2. From above, locate the actuator at the rear of the manifold. Trace the ACIS wire to the two-pin V9 connection at its upper support. The valve itself sits underneath. Plan a safe view of the rod and access to the connector before starting. · RM0000018IV000X Drawing 3
3. Stand clear of the fan, belts and exhaust. Have a helper start the engine and leave it idling. Watch the rod retract toward the vacuum housing. If access or visibility is unsafe, shut down and use a qualified shop. · RM0000018IX000X Step 1 a to b
4. At idle, release the accessible ACIS connector at V9 by its housing. The rod should return as the valve loses power. Keep well away from moving and hot parts. Never reach under the intake with the engine running. · RM0000018IX000X Step 1 c
5. Switch off and wait for all motion to stop. Reconnect V9 and check its lock. Record any test-induced codes. If both checks passed, refit the cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf) and finish here. · RM0000018IX000X Step 1 c
6. If the test failed, inspect the lead, hose ends and vacuum supply first. Check the ECM circuit in Wiring → ACIS. The EFI No. 2 feed goes to V9-1. V9-2 runs to E5-33. Keep battery jumpers off the loom. Diagnose faults before removing parts. · RM000000SXP005X ACIS and E1
7. Continue only for bench diagnosis. The engine must be off and the truck fully cool. Review fuel precautions, obtain new intake and fuel seals and arrange suitable testing equipment before opening any line. Leave the cover off. · RM0000018IW000X Steps 1 to 9
8. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Step 1(a) to (g) · pressure release
9. Switch off, isolate the negative battery cable again and wait at least 90 seconds. Wear eye protection, keep ignition sources away and capture residual fuel. Shield each joint with a clean cloth as you open it. · RM0000018IW000X Step 2
10. Wait until the engine and radiator are fully cold. Follow the coolant change procedure for cover access and draining. Remove the cap, open the radiator drain and both block drains, and collect the coolant safely. · RM000001A4O000X Step 1 · cold drain
11. At the upper end of the hose to the frame, take off the return pipe clamp. Clean the joint. Disconnect by hand. If stuck, pinch the connector and work the pipe gently in and out. Keep tools off. Check the sealing faces and bag both ends. Leave the pipe bolted to the manifold. · RM0000018RB000X Step 9(a) to (e) · disconnect hose only
12. Place an absorbent cloth beneath the left delivery pipe. Loosen the pulsation damper slowly and shield the fitting. Remove the damper, upper gasket, main hose eye and lower gasket. Discard both gaskets and protect open connections. · RM0000018RB000X Step 5(a) · main hose and damper
13. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Step 3 · intake connector
14. Unplug the purge VSV and disconnect its canister line. Detach the crankcase ventilation hose at the left PCV valve. Label both air VSV plugs and rear vacuum lines by bank, then disconnect them. · RM0000018IW000X Step 8 a to b
15. Disconnect the vacuum reference at the fuel pressure regulator. Mark the hose and free it from the lift path. Distinguish the small vacuum connection from the fuel return. · RM0000018IW000X Step 8 b
16. Label and unplug the throttle sensor and motor connector, all eight injector connectors, the coolant temperature sensor and the engine plug at the top of the ACIS lead (V9). Check for any other wires. Release locks by hand. · RM0000018IW000X Step 8 a
17. Mark both coolant bypass hoses at the throttle body, release their clamps and detach them. Catch coolant, close the hose ends and check the nipples for damage. · RM0000018IW000X Step 8 c
18. Release both clips on the right delivery pipe, then the wire bracket and No. 1 hanger clips. Record the routing. Tag the two head grounds and remove their bolts. Keep each ground with its hardware. · RM0000018IW000X Step 8 d to h
19. Release the wire protector at the intake and head. Record the throttle cover bracket, wire bracket and harness bolt locations against the intake drawing. Remove the brackets as needed and support the loom clear. · RM0000018IW000X Step 8 e to i
20. Verify both fuel connections, vacuum lines, grounds, harness retainers and throttle hoses are free. Remove the six manifold bolts and four nuts evenly over several passes. Save all ten fasteners. · RM0000018IW000X Step 8 j
21. Lift the manifold squarely with the throttle, rails, injectors and attached components as a unit. Stop at any resistance. Support it clear of the sealing faces and cover all eight intake ports immediately. · RM0000018IW000X Step 8 j
22. Discard both manifold gaskets. Account for every tool, nut and clip. Clean the mating surfaces without letting debris or liquid enter any port. · RM0000018IW000X Step 8 j
23. On a clean support, protect the throttle, rails, injectors and mating faces from load and debris. Photograph and tag both hoses. Disconnect the actuator hose and fit a leak-free hand vacuum pump directly to the actuator. · RM0000018IV000X Drawing 3
24. Apply 39.9 kPa (300 mmHg or 11.8 inHg) of vacuum. Verify rod movement. Isolate the pump and check again after one minute. The rod must stay displaced. Rule out a test hose leak. Toyota specifies replacing the intake manifold if the actuator test fails. · RM0000018IU000X Step 1 a to b
25. Release the vacuum. To test the switching valve, unplug the short lead at the valve itself. Label and detach both hoses at the valve. Leave the vent filter in place. Do not mix this lower valve with the purge or air injection valves. · RM0000018IW000X Step 9 and component drawing 3
26. Support the valve. Remove its single underside bolt and lift it clear. If the lead also needs service, release the separate upper support bolt. Keep both fasteners identified. · RM0000018IW000X Step 9
27. On the isolated, unpowered valve, measure between terminals 1 and 2. Expect 26 to 30 Ω at 20 °C (68 °F). Measure each pin separately to the valve body. Each must read at least 10 MΩ. Replace the valve if it fails either check. · RM0000018IU000X Step 2 a
28. Identify E and F using Toyota’s drawing. With the valve unpowered, introduce clean air gently at E. It must not pass to F. Keep the vent clear. Do not use shop line pressure. · RM0000018IU000X Step 2 b · no power
29. Only on the disconnected valve, well away from fuel or fumes, apply battery voltage briefly using protected fused leads as illustrated. Positive goes to 1 and negative to 2. Air should flow from E to F. Remove power. Replace a valve that fails either flow check. · RM0000018IU000X Step 2 b · powered
30. Mount the ACIS valve under the intake. Tighten its one bolt to 7.5 N·m (66 in·lbf). Seat the two hoses exactly as tagged. Reconnect the actuator hose and the valve plug. Keep the vent unobstructed. · RM0000018IT000X Step 1
31. If you removed the wire support, refit its separate bolt at 7.5 N·m (66 in·lbf). Keep the lead clear of runners, sealing surfaces and linkage. Check hose routing, wire locks and rod clearance. · RM0000018IV000X Drawing 3
32. Clean and dry the mating surfaces. Account for and remove all intake port covers. Align two new intake gaskets with the heads and manifold. Keep wires and hoses out of the joint. · RM0000018IT000X Step 2 a
33. Lower the assembly squarely, keeping the seals in position. Start all six bolts and four nuts by hand. Tighten uniformly in several passes to 18 N·m (13 ft·lbf) using the intake installation article. · RM0000018IT000X Step 2 b to c
34. Refit the throttle cover bracket and separate single wire bracket at 7.5 N·m (66 in·lbf) each, per the intake drawing. Reattach the protector, both clean head grounds, loom clips and all wiring supports in their original locations. Confirm the individual protector and ground bolt settings separately. · RM0000018IT000X Step 2 d to h
35. Reconnect both throttle coolant hoses and seat their clamps. Restore both right-rail wire clips. Reconnect the throttle, coolant sensor, eight injectors, ACIS at V9 and any other marked plugs. Check the connector locks. · RM0000018IT000X Step 2 i to j and l
36. Connect the purge line to its original port and reconnect the purge VSV. Seat the ventilation hose at the PCV valve. Restore the two air VSV plugs and matching vacuum hoses to the correct banks and check the supply hose. Verify all vacuum connections against the as-found layout. · RM0000018IT000X Step 2 k to l
37. Reconnect the fuel pressure regulator vacuum hose at the correct port. Check it for damage and kinks. · RM0000018IT000X Step 2 k
38. Install the main hose eye on the left rail between two new gaskets. Start the pulsation damper by hand. Tighten to 39 N·m (29 ft·lbf) directly or 33 N·m (24 ft·lbf) with SST 09612-24014 and a 30 cm torque wrench as illustrated. Use only one setting. · RM0000018R8000X Step 6(a) to (c) · direct vs. SST
39. Check the upper return joint for dirt or damage. Align the pipe with the connector and push straight in until it clicks. If tight, use a trace of fresh engine oil on the pipe tip. Tug to verify, then install the pipe clamp. · RM0000018R8000X Step 2(c) to (g) · upper return joint only
40. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Step 3(a) to (b) · intake connector
41. With the engine cold, close the radiator drain by hand and tighten both block drain plugs to 12.7 N·m (9 ft·lbf). Follow “Change the coolant” through filling and cap installation. Do not start yet. · RM000001A4O000X Step 2(a) to (f) · before starting
42. Confirm all fuel joints, wiring and the filler cap are secure. Remove any spilled fuel and ventilate fully before restoring power. With ignition off, reconnect the negative battery cable. Keep the engine off for the leak check. Defer movement and calibration until checks and reassembly are complete. · RM0000018R7000X Step 2(f) to (g) · restore power for leak check
43. Connect a Toyota-capable tester to DLC3. With ignition ON and engine stopped, command Active Test → Fuel Pump → SPD. Look for the damper screw to rise and inspect every disturbed joint. If fuel leaks, stop the pump test and turn the ignition off immediately. Do not crank or restart. Keep fittings closed and arrange professional pressure relief and repair. · RM0000018R7000X Step 1(a) to (b) · leak check
44. End the fuel pump command, switch off and disconnect the tester. With the lines dry, refit the service cover, carpets, trim and second-row seats as in “Release the pressure”. Torque all four floor bolts per seat to 37 N·m (27 ft·lbf) and check belts and latches. · RM0000018Y5000X First plate · floor bolts, trim and covers
45. Keep clear of moving parts. Start outdoors, immediately recheck fuel and coolant joints, then finish the coolant bleed and cold recheck in “Change the coolant”. Stop immediately for leaks, fuel odor or overheating. Check for intake leaks and stored codes. · RM000001A4O000X Steps 2(g) to (i) and 3 · bleed and recheck
46. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). · RM0000017FJ001X Step 4(a) · engine cover
47. Restore settings and verify all required initializations. Confirm the engine starts and idles correctly, the gauges and warning lamps behave normally, and no line rubs or leaks. · RM0000018UQ000X Step 1 · applicable initialization
48. For an ACIS repair, repeat steps 1 to 5 on the cool vehicle, including cover removal and installation. Check for leaks and fault codes. If movement is still wrong with good vacuum, linkage and valve, diagnose the circuit and ECM using the Toyota test points. · RM0000018IX000X Step 1

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure
- [Cooling](coo.md) · Change the coolant

#### Scope and references

Matched both rod positions, the timed vacuum hold, isolated resistance, terminal polarity, E to F flow and two 7.5 N·m fasteners. The hydraulic brake booster has no manifold vacuum hose to add. Follow the actual marked connections.

- RM0000018IX000X · Intake AIR Control System • ON-Vehicle Inspection
- RM0000018IV000X · Vacuum Switching Valve • Components
- RM0000018IU000X · Vacuum Switching Valve • Inspection
- RM0000018IW000X · Vacuum Switching Valve • Removal
- RM0000018IT000X · Vacuum Switching Valve • Installation
- RM0000019V6000X · 2UZ-FE Intake • Torque Specifications
- RM000000SXP005X · SFI System • Terminals OF ECM
- EW-ECS · EM0011U • Engine control (ECS), pp. 4 and 6
- RM0000018R6000X · Fuel System • Precaution
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018RB000X · Fuel Injector • Removal
- RM0000018R8000X · Fuel Injector • Installation
- RM000001A4O000X · Coolant • Replacement
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018Y5000X · Fuel Pump • Components
- RM000001FZ6000X · Seat • Torque Specifications
- RM000001A8M000X · Rear NO. 1 Seat Assembly (for LH Side) • Installation
- RM000001A8R000X · Rear NO. 1 Seat Assembly (for RH Side) • Installation
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal

## Symptoms

### The idle is rough or stalls

1. Save freeze-frame data. Check oil level and condition.
2. For P0010 or P0020, follow the electrical branch. For P0011, P0012, P0021 or P0022, follow the bank-specific timing and control checks.
3. Check for other codes before replacing hardware.

### There is a short rattle at a cold start

1. Check oil level and the warning light. Stop the engine for persistent mechanical noise or low oil pressure.
2. Check the service history, oil and filter specification. Inspect the accessory and timing drives when safe.
3. A noise alone cannot identify a cam timing tube fault. Use measured oil pressure and the Toyota diagnostic path.

### The engine has little power at low speed

1. Record codes and check oil level. Follow the VVT timing diagnostic for the affected bank.
2. Test ACIS operation. Verify the actuator moves at idle and returns when commanded.
3. If needed follow the oil pressure check.

### The engine has little power at high speed

1. Check intake ducting and vacuum hose routing. Use the ACIS test.
2. Check fuel supply and other recorded faults. Do not try to reproduce full-load switching by free-revving.

### A code came after belt work

1. Stop and verify timing if there is any doubt. P0016 and P0018 report cam-to-crank correlation.
2. Use the mechanical belt check in RM000000USU008X first. If timing is correct, follow Toyota’s ECM branch.

## Trouble codes

- **P0010** · Bank 1 oil control circuit. Check C32 and its wiring under RM000000USA007X.
- **P0020** · Bank 2 oil control circuit. Check C33 and its wiring under RM000000USA007X.
- **P0011** · Left intake timing too advanced or performance fault. Follow RM000000TSG008X for bank 1.
- **P0012** · Left intake timing too retarded. Follow RM000000TSG008X for bank 1.
- **P0021** · Right intake timing too advanced or performance fault. Follow RM000000TSG008X for bank 2.
- **P0022** · Right intake timing too retarded. Follow RM000000TSG008X for bank 2.
- **P0016** · Bank 1 cam-to-crank correlation. Check belt installation first under RM000000USU008X.
- **P0018** · Bank 2 cam-to-crank correlation. Check belt installation first under RM000000USU008X.
- **P0340** · Left VVT sensor signal fault, C34. Follow RM000000YE1005X.
- **P0341** · Left VVT sensor range or performance, C34. Compare to the crank signal.
- **P0345** · Right VVT sensor signal fault, C35. Follow RM000000YE1005X.
- **P0346** · Right VVT sensor range or performance, C35. Compare to the crank signal.
- **P1340** · G2 signal range or alignment, powered camshaft position sensor C31 on the left. See RM000000TMH005X and the hot restart bulletin EG052-06.
- **P1341** · Missing or abnormal G2 signal at C31. Check the powered pickup, wiring and left pulley target per RM000000TMH005X.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Oil control valves

The ECM drives each oil control valve through a pair of wires. Bank 1 is the left bank with cylinders 1, 3, 5 and 7. Check both sides of each coil. For timing codes check the active test, mechanical timing, valve and oil filter in Toyota’s diagnostic order. EM0011U ECS 11 · RM0010U RM000000SXP005X, RM000000USA007X, RM000000TSG008X, RM000000UZ300CX.

From | signal | color | through | to

- Engine ECU E7-17 | OC1+ | R | direct | Oil control valve, left C32-1
- Engine ECU E7-16 | OC1− | W | direct | Oil control valve, left C32-2
- Engine ECU E7-15 | OC2+ | R-B | direct | Oil control valve, right C33-1
- Engine ECU E7-14 | OC2− | R-W | direct | Oil control valve, right C33-2

Measure at | condition | correct value

- C32 or C33 terminals 1 to 2 | Valve disconnected, 20 °C (68 °F) | 6.9 to 7.9 Ω
- Valve plug to ECM, each matching pin | Ignition off, both ends unplugged, general harness check | Below 1 Ω
- Each isolated conductor to body | Ignition off, both ends unplugged, general harness check | At least 10 kΩ
- E7-17 to E7-16, E7-15 to E7-14 | Connected, engine idling | Pulse train on each pair. Compare ECM waveform 3.

### VVT sensors and camshaft position sensor

C34 and C35 are paired VVT pickups. Each intake cam rotor has three teeth. The separate powered cam sensor C31 reads the left pulley and uses the shared VC supply through J17 group A. Preserve shielding and polarity. For P0016 or P0018 check mechanical timing first. Toyota EG052-06 applies to hot restart trouble with P0335 or P1340 at C31. See Ignition. EM0011U ECS 7, 9 to 10 · RM0010U RM000000SXP005X, RM000000YE1005X, RM000000TMH005X, RM000000USU008X.

From | signal | color | through | to

- Engine ECU E7-25 | VV1+ | W | direct | VVT sensor, left C34-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-24 | VV1− | B | direct | VVT sensor, left C34-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-18 | VV2+ | W | direct | VVT sensor, right C35-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-28 | VV2− | B | direct | VVT sensor, right C35-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E5-23 | VC | L-R | J17-A | Camshaft sensor C31-3
- Engine ECU E7-19 | G2+ | R | direct | Camshaft sensor C31-2 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.
- Engine ECU E7-29 | G2− | G | direct | Camshaft sensor C31-1 | The pair has a separate shield drain at J17. Preserve polarity. Use the paired signal return for scope checks.

Measure at | condition | correct value

- C34 or C35 pins 1 to 2 | Sensor disconnected, coil at about −10 to 50 °C (14 to 122 °F) | 835 to 1,400 Ω
- C34 or C35 pins 1 to 2 | Sensor disconnected, coil at about 50 to 100 °C (122 to 212 °F) | 1,060 to 1,645 Ω
- VV1 E7-25 to E7-24, VV2 E7-18 to E7-28 | Connected, idling | Compare both pairs with ECM waveform 4.
- C31-3 VC to body ground | C31 disconnected, harness side, ignition on | 4.5 to 5.0 V
- G2 E7-19 to E7-29 | Reconnect C31, scope at idle | Compare with ECM waveform 5 and the P1340/P1341 trace.

### ACIS vacuum valve

The EFI No. 2 fuse feeds the ACIS vacuum switching valve. At V9 the engine loom meets the short wire to the valve below the intake. The ECM switches terminal 2 to ground. Check the isolated valve at its own pins and inspect the lead separately. Keep clear of the fan and belt when observing the actuator. EM0011U ECS 4, 6 · RM0010U RM000000SXP005X, RM0000018IU000X, RM0000018IX000X.

From | signal | color | through | to

- Fuses, left side panel EFI2 | - | SB → B-Y | 2Q-45 > IX2-1 | ACIS vacuum valve V9-1 | Changes after IX2-1 → B-Y | The feed is SB from 2Q-45 to IX2-1 and B-Y from IX2-1 to the valve.
- Engine ECU E5-33 | ACIS | W | direct | ACIS vacuum valve V9-2

Measure at | condition | correct value

- ACIS E5-33 to E1 E7-1 | Connected, ignition on | 9 to 14 V
- VSV terminals 1 to 2 | Valve disconnected, 20 °C (68 °F) | 26 to 30 Ω
- VSV terminals 1 and 2 to body | Test separately with valve unplugged | At least 10 MΩ each
- Intake actuator rod | Apply 39.9 kPa (11.8 inHg) vacuum | Moves and stays displaced after one minute
- ACIS rod | Engine idling | Moves at idle and returns when the ACIS valve is disconnected
