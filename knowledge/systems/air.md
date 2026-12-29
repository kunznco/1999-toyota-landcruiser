# Air conditioning and heater

The system moves heat from the cabin to the outside air. It uses R134a, a refrigerant (a fluid that boils at a low temperature). When it boils in the evaporator, it takes up heat. The compressor then raises its pressure, and it gives the heat away in the condenser.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

## Where the values come from

Sources and limits
The U.S. 2006 diagnostic and service data are from RM0010U. See each repair for article links. Use EM0011U, AC-FRO and AC-REA for wiring.
For A4, the code 23 text says 1 to 2. Its own diagram, the component check and the wiring book agree on 4 to 1. For B1, the five-terminal controller drawing and six-cavity harness plug apply to different test points.
The diagram shows representative modes with full heat or full bypass. Each expansion valve meters flow continuously when in service. The rear magnetic valve can shut off the rear branch. Pressure balance, automatic cycling and partial air mixing are simplified.
Core proportions use Toyota’s earlier NCF147E as background. Castings, tubes, ducts, intake doors, heater case, compressor internals and removal paths are illustrations. Check actual equipment and the underhood label. The U.S. catalog changes some tubes in August 2005. Confirm the production date or VIN before ordering.
For the two refrigerant branches, use RM0000018PJ000X and the U.S. cooler piping catalog , drawings 877602 and 877603. An IH8MUD owner’s account helps locate the shield and clamps on a 2004. Match the supports on your truck. Owner photos also help identify access and the condensate outlet. The external drain inspection is general guidance.

## Operation

**Cooling, front**  
The magnetic clutch connects the compressor to its pulley. Hot gas goes to the condenser and becomes liquid. The expansion valve lets a small amount through. The liquid boils in the evaporator and cools the cabin air. The gas goes back to the compressor.

**Cooling, front and rear**  
The magnetic valve also opens. Part of the liquid goes along the right side under the floor to the rear unit, behind the right quarter trim. The rear unit has its own expansion valve, evaporator and blower.

**Heating**  
In this example the clutch is released and the pulley turns freely. The mix door sends air through the heater core. Hot coolant from the engine flows in this core. The rear heater, under the console, has its own core and blower.

**Windshield clearing**  
When conditions allow, the compressor runs for dehumidification. The evaporator cools the incoming air and moisture condenses on it. The heater core then warms the dry air. Warm and dry air clears the windshield fast. The water runs out of the drain hose under the truck.

**Pressure switch opens**  
The switch cuts the clutch circuit at low or excessive line pressure. A wiring fault can also produce code 23. See Wiring for the opening and reset points. Never bridge the switch.

**Off**  
With the engine running and A/C off, the pulley turns but the plate and compressor shaft stop. Static pressure depends on temperature and cannot establish the amount of refrigerant.

## Checks, limits and tables

Turn the compressor
The belt drives the pulley. With the clutch engaged, the plate turns the shaft. The inclined disk moves five double-ended pistons back and forth. Each piston works at both ends. Select a cooling mode and choose Show the inside to see the stroke.
Turn slowly Show the inside
Compare operating pressures
Workshop comparison for R134a. Toyota specifies 30 to 35 °C (86 to 95 °F) inlet air, doors fully open, A/C on, blower HI, maximum cooling and 1,500 rpm. The figures are gauge pressures with the system operating.
Low side ·
High side ·
Use the sliders to compare recorded readings. Never force a pressure limit. Charge by mass only. RM000000VTF005X §2.
Checks and limits
Check | Reference
Low side at test conditions | 0.15 to 0.25 MPa (22 to 36 psi)
High side at test conditions | 1.37 to 1.57 MPa (199 to 228 psi)
Dual A/C charge | R134a · 1,050 ± 50 g (37.0 ± 1.8 oz)
Compressor oil | ND-OIL 8 or specified equivalent
New front evaporator | 40 cc of oil (1.4 fl oz)
New condenser | 40 cc of oil (1.4 fl oz)
Magnetic clutch travel | 0.35 to 0.65 mm (0.014 to 0.026 in)
Lock sensor, A5-1 to A5-2 | 570 to 1,050 Ω at 20 °C
Pressure switch opens | 196 kPa falling or 3,140 kPa rising
Pressure switch recloses | 225 kPa rising or 2,550 kPa falling
Postcharge warm-up | At least 2 minutes below 1,850 rpm
Leak check with compressor off | About 392 to 588 kPa (57 to 85 psi)
Confirm the vehicle label, system configuration and oil balance before service. Switch thresholds apply at the switch on the liquid line. The low-side gauge has its own range.
Climate control self-check
Hold AUTO and fresh/recirculate (R/F) while switching the ignition ON. After four light cycles, read the two-digit codes. Use DEF for one at a time. Record codes before clearing. OFF exits. A 00 display means no code was detected.
In a dark garage repeat a 21 with light on the solar sensor. A flashing A/C light calls for the compressor lock check. Code 22 is a current fault only. Do not run a seized, empty, noisy or leaking system.
Actuator check and code 22
With an intact system, a qualified operator can run the engine in a ventilated work area and enter diagnosis. Press R/F in the sensor check to cycle the actuators. DEF advances by a single step. Keep hands clear of moving parts.
Step | Panel | Blower | Outlet | Inlet | A/C | Heat | Rear heat
1 | 0 | Off | Face | Fresh | Off | Cool | Off
2 | 1 | Lo | Face | Fresh | Off | Cool | Off
3 | 2 | Med | Face | 50% | On | Cool | Lo
4 | 3 | Med | Bi-level | Recirc | On | 50% | Lo
5 | 4 | Med | Foot | Fresh | On | 50% | Lo
6 | 5 | Med | Foot | Fresh | On | Hot | Hi
7 | 6 | Med | Foot / DEF | Fresh | On | Hot | Hi
8 | 7 | Hi | DEF | Fresh | On | Hot | Hi
Toyota’s code 22 check uses step 3, the row marked 2 in the actuator table. Press AUTO to return to diagnosis and read the result after about three seconds. These are test steps, separate from fault codes.
After repair, use the recorded results before clearing memory. With ignition off remove ACC in the left cowl block for at least ten seconds. Reinstall, repeat the test and check settings. See RM0000018NT000X, RM0000018NP000X and RM000001CFW000X.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Find out why it does not cool

**A · 2006 U.S. Toyota reference**

RM0010U · Climate control, refrigerant and electrical diagnosis

Start with the engine off. Record the fault, the settings and the two-digit climate codes first. Leave sealed-system tests to an equipped A/C shop.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Climate control switch check and diagnostics. Use refrigerant inspection step 2 for pressures. See the code 23 diagram and pressure switch component test for A4.

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. With the truck secured and engine off, distinguish weak airflow from warm airflow. Record front and rear settings, vent behavior, noises and any flashing A/C light. Stop for belt damage, a locked pulley, refrigerant loss or a damaged pipe. Do not start a suspect compressor. · RM0000018NS000X Front and rear symptom tables
2. From ignition OFF, hold AUTO and fresh/recirculate (R/F) while switching ON. The indicators cycle four times. Record all two-digit codes. DEF steps through them, OFF exits. A 00 result does not establish correct refrigerant charge. · RM0000018NT000X Steps 2 to 3 · indicators and DTCs
3. Recheck code 21 with a light on the solar sensor. A flashing A/C lamp calls for compressor lock diagnosis, code 22. Code 23 is the pressure switch circuit. Do not clear the evidence or bypass a switch. · RM0000018NP000X Codes 21, 22 and 23
4. With no or low airflow, first check the heater relay and blower circuit. Use the diagrams with the contact warning in the front blower procedure. Compare fan speeds and outlets. Inspect the inlet path and identify the actual filter housing. If both panels are dead, start with power, grounds and control communication. · RM0000018NS000X Front controls and blower rows
5. Engine stopped and cool, check condenser fins, debris between heat exchangers and the engine fan and coupling. Use gentle water on dirty fins and protect the core. Keep hands clear of belts and fans. · RM0000018QN000X Steps 1(a) to (b) · fins
6. For warm air with normal airflow, have the shop verify refrigerant quantity and inspect for leaks. The sight glass can look clear when empty or overfilled. For a safe gauge test only, use 30 to 35 °C inlet air, all doors fully open, A/C on, maximum cooling, blower HI and 1,500 rpm. · RM000000VTF005X Steps 1 to 2(a) · test conditions
7. Compare stabilized gauge readings. Low side 0.15 to 0.25 MPa and high side 1.37 to 1.57 MPa are reference bands for those conditions. Use the pressure comparison on the Learn tab. Never add charge based on gauge readings alone. · RM000000VTF005X Step 2(a)(1) · normal system
8. On a safe operating system compare A/C request, clutch command and engagement visually from clear of the belt. The outside pulley runs with the engine. The plate is driven only when the clutch engages. Switch off before inspecting the belt. · RM0000018NH000X Compressor request and test branches
9. For code 22, check belt and compressor condition first. On the unplugged A5 component face at 20 °C, the lock sensor should measure 570 to 1,050 Ω between 1 and 2. Trace lock feedback and the command in Wiring. A5-3 is the clutch lead. · RM0000018QL000X Steps 1 to 2 · lock sensor and clutch
10. For code 23, compare measured pressure and PSW. The switch opens on falling pressure at 196 kPa or rising pressure at 3,140 kPa. It recloses at 225 kPa rising or 2,550 kPa falling. Do not force a limit. A4 uses 4 and 1 per the component test and both diagrams. · RM0000018SL000X Step 2(b) · switch terminals and pressure graph
11. If the clutch is not commanded, check A/C SIG and controller inputs. If commanded but inactive, check the A/C fuse, built-in MG CLT relay circuit and A5 supply. Use the terminal conditions in Wiring. Never bridge the pressure switch or relay. · RM0000018NH000X Compressor circuit and MG CLT relay
12. If pressures and clutch operation check out, verify the front air mix door, feedback and servo, then the room and ambient sensor circuits. Compare actual vent temperatures with commands. Inspect the amplifier and ECM only after circuit checks. · RM0000018NS000X Insufficient front cooling · air mix and sensor checks
13. If only the rear is warm, separate rear airflow from rear cooling. Inspect the right quarter inlet, rear blower control and rear magnetic valve circuit, then the rear evaporator sensor and amplifier. Leave line diagnosis to the shop. · RM0000018NS000X Rear cooling and blower rows
14. After repair, clear recorded codes only if appropriate. With ignition off, the Toyota procedure removes ACC in the left cowl fuse block for at least ten seconds. Refit it, restore affected settings and rerun diagnosis. Check front and rear performance under the original conditions. · RM0000018NT000X Steps 4(a) to (b) · ACC and recheck

#### Related repairs

- [Air conditioning and heater](air.md) · Replace the blower motor
- [Air conditioning and heater](air.md) · Clear the evaporator drain
- [Air conditioning and heater](air.md) · Check the A/C solar sensor

#### Scope and references

Verified operating conditions, switch hysteresis and stored versus present faults. A4 uses contacts 4 and 1 per the component test, diagram and EWD. The code 23 text says 1 and 2. The code 26 test concerns the rear inlet air sensor despite the unrelated title. No hot line touch test.

- RM000001CFX000X · AIR Conditioning System • HOW TO Proceed With Troubleshooting
- RM0000018NS000X · AIR Conditioning System • Problem Symptoms Table
- RM000001CFV000X · AIR Conditioning System • Diagnosis System
- RM0000018NT000X · AIR Conditioning System • DTC Check / Clear
- RM0000018NP000X · AIR Conditioning System • Diagnostic Trouble Code Chart
- RM000001CFW000X · AIR Conditioning System • Actuator Check
- RM000000VTF005X · Refrigerant • ON-Vehicle Inspection
- RM0000018QN000X · Condenser • ON-Vehicle Inspection
- RM0000018N1000X · AIR Conditioning System • 22
- RM0000018N2000X · AIR Conditioning System • 23
- RM0000018SL000X · Pressure Switch • ON-Vehicle Inspection
- RM0000018NH000X · AIR Conditioning System • Compressor Circuit
- RM0000018QL000X · Compressor AND Magnetic Clutch • ON-Vehicle Inspection
- RM0000018T1000X · Magnetic Clutch Relay • ON-Vehicle Inspection
- RM0000018NI000X · AIR Conditioning System • Blower Motor Circuit
- RM000001CFH000X · AIR Conditioning System • 26
- RM0000018NB000X · AIR Conditioning System • 41
- RM0000018NR000X · AIR Conditioning System • Terminals OF ECU
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- EW-AC-REA · EM0011U • Rear air conditioning (AC-REA)
- RM0000012HI002X · AIR Conditioning System • Precaution
- RM000000VTE005X · Refrigerant • Replacement
- [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>) · U.S. EPA • Motor vehicle A/C service, recovery and certification
- [IH8-RearAC](<https://forum.ih8mud.com/threads/replacing-rear-ac-lines-100-series-suggestions-and-observations.812405/>) · IH8MUD • Rear A/C lines, shield and retaining clips • 2004 owner
- [EPC-lines2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_cooler_piping.html>) · 2006 U.S. Toyota parts catalog • Heating and A/C cooler piping 87-18
- RM0000018PJ000X · Refrigerant Line • Components
- RM0000018PT000X · Rear Cooling Unit • Removal
- RM0000018N4000X · AIR Conditioning System • 21
- RM000001BL7000X · Solar Sensor • Components

### Replace the compressor

**A · 2006 U.S. Toyota reference**

RM0010U · Compressor assembly and left front drive shaft

Workshop job. This route requires left front CV shaft removal, approved recovery equipment and an oil balance for the actual replacement compressor. Read both procedures before work.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Compressor removal 1 to 7 and installation 1 to 9. See the component drawing for hose bolts. Read the whole left front shaft walkthrough. Follow the replacement manufacturer’s oil and commissioning instructions.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Verify the compressor, clutch, hose block, A5 plug, build applicability and oil specification. Identify the failure first. Debris, sealer, wrong oil or major loss require a contamination and oil plan before fitting new parts. · RM0000018QH000X Component plate · hoses, clutch and shaft
2. Secure and chock the truck. Plan recovery before isolating power. Only if the system is intact, adequately charged and operating normally, Toyota circulates the oil with A/C on at about 1,000 rpm for 5 to 6 minutes. Never run a seized, suspect or empty compressor. Have the shop account for oil separately if it cannot circulate. · RM000000VTE005X Steps 1(a) to (d) · only if still safe to operate
3. Before lifting, secure the unloaded truck at normal height and disable AHC. Stop the engine, save codes and settings, switch off, remove the key, isolate the battery negative cable and wait at least 90 seconds. Chock the wheels. · RM0000018QI000X Step 1 · isolate before disconnecting lines
4. Have the A/C shop recover the R134a with an approved unit and verify it is safe to disconnect the lines. Record recovered oil. Protect eyes and skin, ventilate and keep ignition sources away. Do not run the engine while the system is empty. · RM000000VTE005X Step 1(e) · recovery
5. Use Toyota’s support diagram. Confirm the stands or lift carry the load and the jack is clear. Support and remove the rear and front engine guards. Check the installed bolt pattern. Keep the oil access covers with the guards. · RM0000018QI000X Step 3 · supports in RM0000018UP000X
6. Record belt routing. Looking at the front of the engine, turn the tensioner counterclockwise to unload the belt. Slip it off and return the arm under control. Its pulley bolt has a left-hand thread. Leave the bolt fitted. · RM000000W6S003X Step 1(a)
7. Remove one bolt at each compressor port. Separate discharge and suction hoses, account for both old O-rings and immediately cap each hose and port. Keep the connected ends supported and avoid twisting the pipes. · RM0000018QI000X Step 5 · both hoses
8. Use Replace a front drive shaft, front left. Support the loaded lower arm separately, support the caliper, protect the speed sensor and keep the AHC lines sealed. Follow the shaft removal through withdrawal from the differential. Retain the rest of that procedure for refitting. · RM0000018QI000X Step 6 · front LH shaft, see related job
9. Unplug A5 and free its retainer. Support the compressor, remove all three mounting bolts and lower the compressor through the cleared opening. The illustration identifies the mounting faces. Check the actual extraction path. · RM0000018QI000X Step 7 · three mounting bolts
10. Check the old oil and the replacement label. Use the compressor maker’s balancing method for this exact part, system and failure. Account for factory prefill, recovered oil and all replaced components. Do not add the old quantity on top of prefill. Stop for contamination or uncertain oil type. · [DENSO-oil](<https://assets.denso-am.eu/production/attachments/AC-Compressor-Installation-Manual-multilingual.pdf#page=4>) Pages 4 to 6 · match the actual replacement
11. Check mounting seats and the original bolt positions. Seat the correct compressor without trapping the wiring. Install its three bolts at 49 N·m. Secure and connect A5. · RM0000018QG000X Steps 1(a) to (b)
12. Complete the left drive shaft installation using the shaft walkthrough. Use new rings, pins and the specified adhesive and torque values. Check front differential oil, seal seating, brakes and sensor routing. Defer powered checks until the A/C system is charged and the truck is secure. · RM0000018QG000X Step 2 · complete LH shaft procedure
13. Uncap one port at a time. Coat new O-rings and both fitting faces with ND-OIL 8 or the specified equivalent. Seat each hose immediately without pinching the seal. Tighten each of the two port bolts to 10 N·m. Leave the manifold attached. · RM0000018QH000X Plate · 10 N·m port bolts, seals per installation 3
14. Route the belt on all pulleys except the No. 2 idler. Rotate the tensioner counterclockwise, fit the idler last and release slowly. Inspect every rib and the indicator. A new belt must show in Toyota’s A range. · RM000000W6P003X Steps 1(a) to (d)
15. With all connections secure, reconnect battery negative. Keep the engine off until the refrigerant has been charged. Restore fitted systems per Toyota. Defer any moving calibration until reassembly, leak checks and fluid levels are complete. · RM0000018QG000X Steps 5 to 6 · power
16. Have the shop evacuate with a vacuum pump, verify integrity and charge by mass. Toyota specifies R134a, 1,050 ± 50 g (37.0 ± 1.8 oz). Check the vehicle label and configuration. Resolve any mismatch before charging. Sight glass bubbles cannot determine charge. · RM000000VTE005X Steps 2(a) to (b) · evacuation and charge
17. After charging, warm the compressor with A/C on for at least two minutes below 1,850 rpm. Follow the compressor maker’s run-in requirements too. Stop for abnormal noise, pressure or heat. · RM000000VTE005X Step 3(a) · compressor warm-up
18. Stop the engine and ventilate. Have the shop repeat electronic leak checks two or three times, including all disturbed seals and service valves. Toyota’s compressor-off reference for this check is about 392 to 588 kPa (57 to 85 psi). Restore the caps. Verify cooling and normal control. · RM000000VTE005X Steps 4(a) to (e) · detector conditions
19. Once safe to work below, refit the main guards and attached service doors. Confirm secure fasteners, all fluid levels, dry joints and safe operation before driving. · RM0000018QH000X Plate · guard locations
20. Before normal use check all wheel and brake fasteners, pedal feel, front axle level, ABS speed signal and warning lamps. On the ground, clear of people and obstacles, restore AHC and check height and cooling. · RM0000018RF000X LH shaft installation · final checks

#### Related repairs

- [4WD, shafts and axles](drv.md) · Replace a front drive shaft · front L
- [Air conditioning and heater](air.md) · Set the gap of the magnetic clutch

#### Scope and references

The compressor article starts by isolating the battery while the linked refrigerant procedure starts with a running engine. Any pre-recovery circulation takes place before isolation, only on an intact, charged, functioning system. Account for the replacement compressor prefill.

- RM0000018QH000X · Compressor AND Magnetic Clutch • Components
- RM0000018QI000X · Compressor AND Magnetic Clutch • Removal
- RM0000018QG000X · Compressor AND Magnetic Clutch • Installation
- RM0000018PJ000X · Refrigerant Line • Components
- RM000000W6S003X · Drive Belt • Removal
- RM000000W6P003X · Drive Belt • Installation
- RM000000SLE004X · Timing Belt • Removal
- RM0000018RG000X · Front Drive Shaft • Components
- RM0000018RH000X · Front Drive Shaft • Removal
- RM0000018RF000X · Front Drive Shaft • Installation
- RM0000018UQ000X · Repair Instruction • Initialization
- RM000000VTF005X · Refrigerant • ON-Vehicle Inspection
- [DENSO-oil](<https://assets.denso-am.eu/production/attachments/AC-Compressor-Installation-Manual-multilingual.pdf#page=4>) · DENSO • Compressor installation, contamination and oil balance • pp. 4 to 6
- [EPC-lines2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_cooler_piping.html>) · 2006 U.S. Toyota parts catalog • Heating and A/C cooler piping 87-18
- RM0000012HI002X · AIR Conditioning System • Precaution
- RM000000VTE005X · Refrigerant • Replacement
- [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>) · U.S. EPA • Motor vehicle A/C service, recovery and certification
- [EPC-magnet06](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_compressor.html>) · 2006 U.S. parts catalog • Compressor assembly, magnetic clutch and adjusting washer
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UO000X · Repair Instruction • Precaution

### Set the gap of the magnetic clutch

**A · 2006 U.S. Toyota reference**

RM0010U · Magnetic clutch on a removed compressor

Bench job. Start with the compressor removed as in the adjacent procedure. No part of this test requires the engine to run or a jumper at the vehicle harness.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Component and inspection drawings. Disassembly step 1 and the reassembly check. Rotor and stator removal are separate operations.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

1. Complete compressor removal and keep ports capped. Secure it on the bench. Compare the clutch and plug to Toyota’s component figure. Keep hands and leads out of the clutch gap. · RM0000018QH000X Component plate · clutch and seals
2. Mount a dial indicator on a fixed support with the tip on the pressure plate parallel to shaft travel. Zero it released. The assembled center bolt must be tight. The rotor is the pulley behind the plate. · RM0000018QK000X Step 1(a) · gauge placement
3. Use protected, switched test leads on the isolated compressor only. Confirm A5 terminal 3 for clutch positive and the compressor body for negative. Terminals 1 and 2 are the lock sensor. Never feed them battery voltage. Momentarily engage and release while reading travel. · RM0000018QL000X Step 2(b) · A5 polarity
4. Required travel is 0.50 ± 0.15 mm (0.35 to 0.65 mm). Remove test power. If correct, no shim change is needed. If the clutch did not engage, diagnose the circuit and coil first. · RM0000018QK000X Steps 1(b) to (c) · indicator travel
5. Out of range, use SST 07112-76060 and a socket for the shaft bolt. Pull the plate with SST 07112-66040 and the holding tool. Never pry against the pulley. Recover and measure all shims. · RM0000018QJ000X Steps 1(a) to (d) · tools and shims
6. Available shim thicknesses are 0.1, 0.3 and 0.5 mm. More total thickness increases clearance. Select by measured travel. The illustrated stack is an example. Leave rotor and stator in place for a gap adjustment. · RM0000018QK000X Step 1(c) · shim thicknesses
7. Fit the selected shims and plate. Hold with the specified tool and tighten the center bolt to 13.2 N·m. Repeat the dial check. Stop for a dragging, rough or out-of-range assembly. · RM0000018QJ000X Step 1(a) · bolt, reverse assembly and recheck
8. Remove test equipment. Use the compressor installation sequence including the drive shaft, belt, oil balance, evacuation, weighed recharge, warm-up, leak and function checks before returning the truck to service. · RM0000018QG000X Steps 1 to 9 · compressor refit

#### Related repairs

- [Air conditioning and heater](air.md) · Replace the compressor

#### Scope and references

Cross-checked positive terminal 3 and case ground against A5, indicator travel, tool numbers, torque and shim sizes. The illustration shows three shims but the reassembly text gives three thicknesses without a stated count limit.

- RM0000018QH000X · Compressor AND Magnetic Clutch • Components
- RM0000018QL000X · Compressor AND Magnetic Clutch • ON-Vehicle Inspection
- RM0000018QJ000X · Compressor AND Magnetic Clutch • Disassembly
- RM0000018QK000X · Compressor AND Magnetic Clutch • Reassembly
- RM0000018QI000X · Compressor AND Magnetic Clutch • Removal
- RM0000018QG000X · Compressor AND Magnetic Clutch • Installation
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- RM0000012HI002X · AIR Conditioning System • Precaution
- RM000000VTE005X · Refrigerant • Replacement
- [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>) · U.S. EPA • Motor vehicle A/C service, recovery and certification
- [EPC-magnet06](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_compressor.html>) · 2006 U.S. parts catalog • Compressor assembly, magnetic clutch and adjusting washer

### Clear the evaporator drain

**D · General guidance only**

Drain outlet inspection · Toyota hose reference and owner photos

General guidance for the exposed hose only. Toyota identifies the hose in cooling unit disassembly and reassembly. The photos show the installed outlet. Toyota gives no in-place cleaning procedure here.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Front cooling unit, disassembly step 4 and reassembly step 1. See the owner photos for the installed hose.

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

1. Dry the passenger footwell and note when water returns. Water during rain or a car wash can come from the cowl, roof drains or body seals. A coolant smell, colored fluid or falling coolant level needs a cold cooling-system check. Keep water away from electrical connectors. · [IH8-Drain](<https://forum.ih8mud.com/threads/a-c-drain-location-photo-request-drip-under-glovebox-at-carwash.678714/>) Owner observations · symptom comparison only
2. Park and secure the truck. Engine off, exhaust cool. Look first from above or beside the truck at the lower passenger-side firewall. Follow the rubber drain through the toe board. Keep clear of hot pipes. Use proper stands or a locked lift for any access below. · [IH8-Drain](<https://forum.ih8mud.com/threads/a-c-drain-location-photo-request-drip-under-glovebox-at-carwash.678714/>) Field photos · outlet location
3. Protect eyes and catch trapped water. Remove only visible loose debris at the exposed outlet by hand. Check for pinching, a split hose or a loose fit. Never force a tool, compressed air or cleaner up the hose. · RM0000018Q6000X Step 1 identifies the hose only · external inspection is general guidance
4. If the obstruction is inside the unit or the connection is inaccessible, stop. Toyota removes the hose during cooling-unit disassembly. That route requires refrigerant recovery and SRS precautions. Keep the case sealed here. · RM0000018Q5000X Step 4 · shop disassembly only
5. Back on the ground with no one under the truck, check the carpet and look from a safe distance for drainage during normal A/C operation. Low humidity may give little condensate. Stop for water near a harness or continued interior leakage. · [IH8-Drain](<https://forum.ih8mud.com/threads/a-c-drain-location-photo-request-drip-under-glovebox-at-carwash.678714/>) Owner observations only · check for recurrence

#### Scope and references

Separated external blockage, disconnection, leaks and water intrusion. Removed blind probing into the evaporator. No compressed air or refrigerant work.

- RM0000018Q3000X · Front Cooling Unit • Components
- RM0000018Q5000X · Front Cooling Unit • Disassembly
- RM0000018Q6000X · Front Cooling Unit • Reassembly
- RM000000VTE005X · Refrigerant • Replacement
- [IH8-Drain](<https://forum.ih8mud.com/threads/a-c-drain-location-photo-request-drip-under-glovebox-at-carwash.678714/>) · 100 Series • Front evaporator condensate drain photos
- [EPC-evap2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_cooler_unit.html>) · 2006 U.S. Toyota parts catalog • Cooler unit 87-14
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018Q4000X · Front Cooling Unit • Removal
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000V1Q009X · Cooling System • ON-Vehicle Inspection
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Check the A/C solar sensor

**A · 2006 U.S. Toyota reference**

RM0010U · Code 21 and the A18 component check

Covers identification, isolation, removal, the digital ohmmeter check and installation. A persistent 21 calls for the full factory diagnosis. The two dash sensors are not interchangeable.

> Confirm A18 on the driver side. No power on a resistance test. Observe SRS isolation precautions before opening the dash.

RM0000018N4000X DTC 21, step 2. RM000001BL8000X steps 1 and 2 and the reverse installation instruction.

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

1. A/C code 21 can appear in a dark garage. Record the codes and repeat the check with the driver-side sensor lit. If 21 clears and operation is normal, stop here. The passenger-side sensor A31 is for the lights. · RM0000018N4000X Description and code table
2. If 21 persists, follow the Toyota diagnostic chart. The amplifier check comes first. The terminal summary and the code 21 article name different returns for that test. Have a qualified technician verify the test points. The following steps cover the disconnected sensor check, not amplifier replacement. · RM0000018N4000X Steps 1 to 2, wiring diagram
3. Before lifting the sensor, save settings and fault data, switch off the ignition and isolate the negative battery cable. Wait at least 90 seconds for the restraint system. Leave all SRS wiring alone. · RM000001BL8000X Step 1 and cautions
4. Locate the small round sensor by the left end of the windshield outlet. Protect the trim. Wrap the tip of a flat screwdriver with tape and ease up the rim without marking the pad. · RM000001BL8000X Step 2(a) and illustration
5. Lift only as far as the wiring allows. Support the connector so it cannot fall below the pad. The illustration separates the pieces for clarity and does not indicate available wire slack. · RM000001BL8000X Step 2(a)
6. Release the latch and separate the white two-position A18 by its housing. Both wires are sky blue. Use the connector face to identify cavities. The following resistance check is on the loose sensor alone. · RM000001BL8000X Step 2(a)
7. Use a digital ohmmeter. Connect positive to sensor terminal 2 and negative to 1. Keep the disconnected harness out of this test. No external voltage is needed. · RM0000018N4000X Step 2(a) to (c) and terminal drawing
8. Expose the lens to an incandescent inspection lamp within 30 cm. Keep the hot lamp away from the pad. Expect a finite reading. Moving the lamp farther away should increase resistance. Avoid judging the sensor by a fixed resistance value. · RM0000018N4000X Step 2(c), resistance table and hints
9. Cover the lens completely with a cloth. The reading should go open. If the response fails, verify meter polarity and lighting before replacing the sensor. If it passes, the next branch checks the harness and connectors. · RM0000018N4000X Steps 2(c) to 3
10. Remove the meter leads. Reconnect A18 until locked. Guide the slack into the opening without trapping it and seat the sensor flush. Keep the lens clear of objects and dash covers. · RM000001BL8000X Step 2 in reverse per RM000001BL5000X
11. Reconnect the negative cable after all plugs are secure. Complete initialization for installed equipment. On this navigation system Toyota calls for two ignition ON and OFF cycles for display setup. Verify the SRS lamp check, then repeat the A/C check in light. · RM0000018T2000X Navigation initialization hint and solar sensor removal precautions, RM000001BL8000X §1

#### Related repairs

- [Air conditioning and heater](air.md) · Find out why it does not cool

#### Scope and references

Confirmed illumination conditions, sensor polarity, two sky blue leads, connector location and installation notes. The amplifier test is withheld here because the voltage references differ.

- RM0000018N4000X · AIR Conditioning System • 21
- RM000001BL7000X · Solar Sensor • Components
- RM000001BL8000X · Solar Sensor • Removal
- RM000001BL6000X · Solar Sensor • Inspection
- RM000001BL5000X · Solar Sensor • Installation
- RM0000018T2000X · AIR Conditioning Control Assembly • Installation
- RM0000018NR000X · AIR Conditioning System • Terminals OF ECU
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- EW-InpaneL-P1 · EM0011U • Instrument panel component positions
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018UO000X · Repair Instruction • Precaution
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U

### Replace the blower motor

**A · 2006 U.S. Toyota reference**

RM0010U · Front blower motor only

The three screws hold the fan and motor underneath the passenger side of the dash. The full blower unit, cooling unit, controller and glove box stay installed for the Toyota motor-only procedure.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Blower motor removal step 2. For the isolated motor use blower motor circuit step 2 and its two-terminal illustration. Identify the fitted motor and controller by the connectors.

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

1. Record intermittent operation and settings. For an electrical complaint check the heater relay, power, ground and the FRBLW pulse in Wiring first. Have live tests done by a qualified technician. A missing command or poor ground can mimic motor failure. · RM0000018NI000X Step 1 · FRBLW and blower circuit
2. Switch the ignition off, isolate battery negative and wait at least 90 seconds. Keep clear of airbag wiring. No refrigerant line needs to be opened. · RM000001BCK000X Step 1 · battery and SRS delay
3. If checking the relay, find HTR under the main engine-room relay cover. Use the lid legend. Lift the relay by its case with power isolated. The wiring diagram and the inspection table disagree on the rest contact. Do not jumper the socket or use an assumed pinout. · RM0000018SM000X Steps 1 to 3
4. The illustrated HTR has five blades. Verify the installed part, terminal view and contact diagram before testing. If unclear, stop for current Toyota information. Refit the checked relay fully and close the cover. Leave the battery disconnected for blower removal. · RM0000018SM000X Steps 3 to 4 and EM0011U AC-FRO p. 1
5. Look upward from the front passenger footwell. Locate the motor’s short two-wire connection. Release its latch, pull the connector body and tuck the lead clear of the fan and screws. The controller stays in place. · RM000001BCK000X Step 2(a) · motor plug
6. Support the motor. Remove its three lower screws and start lowering the motor with the wheel attached. Stop if the lead is taut or the wheel catches. · RM000001BCK000X Step 2(b) · three screws
7. Guide the rim clear of the housing. Keep the wheel off the floor and the motor supported. The drawing shows approximate clearance. · RM000001BCK000X Step 2(b) · illustrative clearance
8. Lift the assembly away into the footwell without pressing on the blades. Check for debris, cracks, rubbing, play and damaged terminals. · RM000001BCK000X Step 2(b) · remove the assembly
9. For the Toyota bench check, secure the isolated motor and guard the wheel. Verify the two-terminal motor drawing. Use a protected supply, positive to 2 and negative to 1. It should turn smoothly. Disconnect before handling. Never power a controller or B1 signal pin this way. · RM0000018NI000X Step 2(b) · test the disconnected motor only
10. If the motor runs smoothly, complete the controller and harness checks before ordering parts. The six-cavity B1 uses 1 for supply, 2 for ground and 3 for FRBLW. The separate five-position illustrated test uses a different face. Match the connector first. · RM0000018NI000X Step 3 · match connector face against AC-FRO
11. Remove loose debris from the housing. Match the replacement wheel, motor, mounting tabs and plug. Check that the impeller spins freely. Start with the motor lead held clear. · RM000001BCJ000X Blower motor component plate
12. Guide the fan under the housing. Protect the rim and any balance weights. · RM000001BCK000X Step 2 in reverse per RM000001BCH000X · position
13. Center the wheel in the opening and align all three screw holes without bending the impeller. · RM000001BCK000X Step 2(b) in reverse per RM000001BCH000X · align
14. Seat the flange evenly and secure the three screws. Do not overtighten the plastic housing. Reconnect and secure the lead away from moving parts. · RM000001BCK000X Step 2 in reverse per RM000001BCH000X · screws and plug
15. Check that all tools are clear. Reconnect battery negative, restore settings and perform initialization as applicable. Check the SRS lamp and try all blower speeds. Stop for scraping, vibration, excess heat or an electrical odor. · RM000001BCK000X Step 1 · installation note and initialization

#### Scope and references

Distinguished the two-terminal isolated motor, local controller connections and six-cavity B1 vehicle plug. Replaced automatic controller replacement with circuit checks. Motion illustrates an estimated withdrawal path. Confirm HTR blade count against RM0000018SM000X step 3. EM0011U AC-FRO p. 1 disagrees on the unpowered connection. Bench switching values withheld.

- RM000001BCJ000X · Blower Motor • Components
- RM000001BCK000X · Blower Motor • Removal
- RM000001BCI000X · Blower Motor • Inspection
- RM000001BCH000X · Blower Motor • Installation
- RM0000018NS000X · AIR Conditioning System • Problem Symptoms Table
- RM0000018NI000X · AIR Conditioning System • Blower Motor Circuit
- RM0000018NR000X · AIR Conditioning System • Terminals OF ECU
- RM000001BCR000X · Blower Motor Control Relay • ON-Vehicle Inspection
- RM0000018SM000X · Heater Relay • ON-Vehicle Inspection
- RM0000018QC000X · Blower Unit • Components
- RM0000018QD000X · Blower Unit • Removal
- RM0000018QE000X · Blower Unit • Disassembly
- RM0000018QF000X · Blower Unit • Reassembly
- RM0000018QA000X · Blower Unit • Installation
- RM0000018UQ000X · Repair Instruction • Initialization
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- [EPC-blower2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_heater_unit_blower.html>) · 2006 U.S. Toyota parts catalog • Heater and blower unit
- [IH8-Blower](<https://forum.ih8mud.com/threads/hvac-blower-motor-wheel-birdcage.1216164/>) · 100 Series • Blower wheel and retainer photos
- RM0000018UO000X · Repair Instruction • Precaution
- RM000000XFD00BX · Airbag System • Diagnosis System

### Replace the condenser

**A · 2006 U.S. Toyota reference**

RM0010U · Condenser, discharge tube and A/T oil cooler

Plan for refrigerant recovery and refill plus an A750F fluid-level check. Read the WS level procedure and confirm the final refill plug specification before disconnecting any hoses.

> Leave refrigerant work to an equipped A/C shop. Stop for a seized, leaking or empty system. Protect eyes and skin, ventilate and keep heat and flames away. Never vent R134a, bypass the pressure switch or open the high-side manifold valve with the compressor running.

Condenser removal 1 to 7 and reverse installation. Air-cooled transmission oil cooler removal through step 3 and corresponding installation. Use the transmission fluid job to complete the WS level check.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Clean and inspect the fins and have the shop confirm leakage at the core or joints before replacement. For the shop route through the A/T oil cooler, identify the two hoses, arrange fluid collection and have Toyota ATF WS on hand. · RM0000018QN000X Steps 1 to 2 · fins and joint leak check
2. Secure and chock the truck. Plan recovery before isolating power. Only if the system is intact, adequately charged and operating normally, Toyota circulates the oil with A/C on at about 1,000 rpm for 5 to 6 minutes. Never run a seized, suspect or empty compressor. Have the shop account for oil separately if it cannot circulate. · RM000000VTE005X Steps 1(a) to (d) · only if still safe to operate
3. Before lifting, secure the unloaded truck at normal height and disable AHC. Stop the engine, save codes and settings, switch off, remove the key, isolate the battery negative cable and wait at least 90 seconds. Chock the wheels. · RM0000018QW000X Step 1 · power and SRS wait
4. Have the A/C shop recover the R134a with an approved unit and verify it is safe to disconnect the lines. Record recovered oil. Protect eyes and skin, ventilate and keep ignition sources away. Do not run the engine while the system is empty. · RM000000VTE005X Step 1(e) · recovery
5. With power isolated, remove three screws and release the two grille clips. Set the grille and emblem aside together. · RM000001BZD000X Steps 1(a) to (b) · grille
6. Release the two power steering cooler bolts for access. Secure the cooler without straining its hoses. Leave the power steering circuit sealed. · RM000001BZD000X Step 2(a) · steering cooler
7. Catch the transmission fluid. Identify the two A/T cooler hoses, slide back both clips, disconnect the hoses and keep ends clean and capped. Do not start the engine. · RM000001BZD000X Step 3(a) · cooler hoses
8. Support and remove the four A/T cooler bolts and lift the cooler away. Follow the cited cooler article for the two brackets and two stays, eight bolts if separated. Keep the pipe bracket on the vehicle for this job. · RM000001BZD000X Steps 3(b) to (c) · cooler and brackets
9. Use Toyota’s support diagram. Confirm the stands or lift carry the load and the jack is clear. Support and remove the rear and front engine guards. Check the installed bolt pattern. Keep the oil access covers with the guards. · RM0000018QW000X Step 4 · supports in RM0000018UP000X
10. Remove the discharge tube bolt at the condenser. Support the tube while loosening its union nut. Remove the tube and both old O-rings. Cap every open joint immediately. · RM0000018QW000X Steps 5(a) to (b)
11. Undo the single liquid tube bolt, remove its O-ring and immediately close both openings. Support the tube clear of the core without bending it. · RM0000018QW000X Step 6(a)
12. Support the condenser. Remove all four upper bolts and the two upper brackets. · RM0000018QW000X Step 7(a) · upper
13. Lift and support the condenser enough to reach the lower hardware. Remove the four bolts and two lower brackets. Protect the fins and radiator. · RM0000018QW000X Step 7(b) · lower
14. Remove both center brackets, one bolt on each side. Keep each bracket and insulator marked by location. · RM0000018QW000X Step 7(c) · center
15. Withdraw the condenser carefully. Match the fittings, integrated receiver, insulators and all six bracket locations. Verify the installed version before transferring hardware. · RM0000018QW000X Step 7(d)
16. For a new condenser Toyota specifies 40 cc of ND-OIL 8 or equivalent. Have the shop account for any prefill in the system oil balance. Keep ports closed. Set the condenser into position. · RM0000018QW000X Step 7(d) · replacement oil allowance
17. Fit the two center brackets with one bolt each. Confirm that each pad seats correctly. · RM0000018QW000X Step 7(c) in reverse per RM0000018QV000X · center
18. Lift and support the core. Reinstall both lower brackets with four bolts. Seat the lower mounts before releasing support. · RM0000018QW000X Step 7(b) in reverse per RM0000018QV000X · lower
19. Fit the upper pair with four bolts. Use the applicable bracket specifications. Do not use the tube bolt torque for bracket hardware. · RM0000018QW000X Step 7(a) in reverse per RM0000018QV000X · upper
20. Lubricate one new liquid tube O-ring with the correct compressor oil. Uncap only when ready to seat the tube. Secure its condenser bolt at 10 N·m. · RM0000018QW000X Step 6(a) · installation hint and torque
21. Install two new oil-lubricated discharge tube O-rings. Align both ends without strain. Counterhold the union and tighten its nut to 22 N·m. The bolt at the condenser takes 10 N·m. · RM0000018QW000X Step 5 · union, bolt and new seals
22. Replace the main guards and access covers in their original locations. Maintain service access as required for the transmission fluid check. · RM0000018QW000X Step 4 in reverse per RM0000018QV000X · under covers
23. If separated, refit the two A/T cooler brackets and two stays with eight bolts at 4.9 N·m. Fasten the cooler with its four mounting bolts at 12 N·m. · RM000001BZB000X Steps 2(a) to (b) · cooler mounting
24. Reconnect both marked A/T hoses and seat the two clips. Verify hose engagement, no kinks and clearance from sharp edges. Secure the power steering cooler with two bolts at 7.5 N·m. · RM000001BZB000X Step 2(c) and 3 · hoses and steering cooler
25. Engage both grille clips and restore the three screws. Prepare the initial Toyota ATF WS refill per the transmission fluid procedure. Do not start with the transmission low or the A/C empty. · RM000001BZB000X Steps 4 to 6 · grille and fluid
26. With all connections secure, reconnect battery negative. Keep the engine off until the refrigerant has been charged. Restore fitted systems per Toyota. Defer any moving calibration until reassembly, leak checks and fluid levels are complete. · RM0000018QW000X Step 1 · initialization note
27. Have the shop evacuate with a vacuum pump, verify integrity and charge by mass. Toyota specifies R134a, 1,050 ± 50 g (37.0 ± 1.8 oz). Check the vehicle label and configuration. Resolve any mismatch before charging. Sight glass bubbles cannot determine charge. · RM000000VTE005X Steps 2(a) to (b) · charge by mass
28. Before the engine runs, confirm initial ATF fill, closed plugs, vehicle support and level. Follow Look at the fluid level in Transmission. Complete the A750F detection-mode check at idle, A/C off, 36 to 46 °C. Inspect both cooler connections. Keep the initial run at idle. · RM0000013BU004X Steps 1 to 6 · follow the ATF level procedure
29. After charging, warm the compressor with A/C on for at least two minutes below 1,850 rpm. Follow the compressor maker’s run-in requirements too. Stop for abnormal noise, pressure or heat. · RM000000VTE005X Step 3(a) · compressor warm-up
30. Stop the engine and ventilate. Have the shop repeat electronic leak checks two or three times, including all disturbed seals and service valves. Toyota’s compressor-off reference for this check is about 392 to 588 kPa (57 to 85 psi). Restore the caps. Verify cooling and normal control. · RM000000VTE005X Steps 4(a) to (e) · detector conditions
31. Check for fluid leaks again. Restore access covers, confirm that both coolers and the grille are secure and return the truck to the ground. Restore height control when clear. Verify front and rear cooling before driving. · RM0000018NR000X Steps 1 to 2 · front and rear operation

#### Related repairs

- [Automatic transmission](trn.md) · Look at the fluid level

#### Scope and references

Four upper, four lower and two center bracket bolts. Distinguished the two tube bolts from the discharge union and from the bracket hardware. Accounted for three line seals and the replacement-only condenser oil allowance. No battery removal is called out.

- RM0000018QM000X · Condenser • Components
- RM0000018QN000X · Condenser • ON-Vehicle Inspection
- RM0000018QW000X · Condenser • Removal
- RM0000018QV000X · Condenser • Installation
- RM0000018PJ000X · Refrigerant Line • Components
- RM000001BZD000X · AIR Cooled OIL Cooler • Removal
- RM000001BZB000X · AIR Cooled OIL Cooler • Installation
- RM000000SLE004X · Timing Belt • Removal
- RM0000018UQ000X · Repair Instruction • Initialization
- RM000000VTF005X · Refrigerant • ON-Vehicle Inspection
- RM0000013BU004X · Automatic Transmission Fluid • Adjustment
- T-SB-0129-08 · ATF inspection temperature • Land Cruiser 2006 row, p. 3
- [EPC-lines2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_cooler_piping.html>) · 2006 U.S. Toyota parts catalog • Heating and A/C cooler piping 87-18
- RM0000012HI002X · AIR Conditioning System • Precaution
- RM000000VTE005X · Refrigerant • Replacement
- [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>) · U.S. EPA • Motor vehicle A/C service, recovery and certification
- RM0000018NR000X · AIR Conditioning System • Terminals OF ECU
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UO000X · Repair Instruction • Precaution

### Replace the heater core on the bench

**A · 2006 U.S. Toyota reference**

RM0010U · Front heater radiator and packing

The removed unit stays assembled except for the core, supports and new packing. The drawings show fastener counts. Do not assume a torque for the plastic mounting points.

> Removed front heater only. Have an equipped shop handle the refrigerant circuits. Complete the SRS, cold coolant and dash removal procedures before bench work.

Front heater disassembly §1 and reassembly §5. Part reference numbers differ with cold-area equipment.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

1. Begin with the heater on the bench, drained, disconnected and supported. If it is still in the truck, stop here. Removing the unit involves SRS precautions, a cold cooling system, instrument panel and reinforcement removal, and professional refrigerant recovery and front cooling unit removal. Use the complete vehicle procedures. · RM0000018PN000X Steps 1 to 7 · prerequisite
2. Compare the removed unit with the drawing. Note where the two pipes turn toward the firewall. Record hose, wiring and linkage positions. Leave the motors and ducts installed. · RM0000018PM000X Component drawing · heater case and ducts
3. Ease the two-hole packing off the pipes and discard it. Protect both beads on each pipe. The illustration gives the rigid ring clearance to slide over the ridges. The actual packing flexes. · RM0000018PO000X Step 1(a) · packing
4. Remove the single screw and lift off the bracket at the bend. Keep the pipes supported. Keep this bracket and screw separate from the clamp. · RM0000018PO000X Step 1(b) · bracket
5. Remove the single screw and the clamp near the top of the core. Check that the pipes are free before lifting. · RM0000018PO000X Step 1(c) · clamp
6. Support the tanks and guide the radiator out with the pipes attached. Do not lift by the pipes or crush the fins. · RM0000018PO000X Step 1(d) · heater radiator
7. Compare the replacement core, pipe bends and hose beads with the original. Verify the standard or cold-area version by VIN. Slide the core into the guides and seat it without loading the tubes. · RM0000018PP000X Step 5(a) · heater radiator
8. Fit the pipe clamp first, with its single screw. Keep both pipes in their natural positions. Stop if the clamp does not line up. · RM0000018PP000X Step 5(b) · clamp
9. Install the bracket and its single screw. Verify that the bracket supports the tubes without twisting the header. · RM0000018PP000X Step 5(c) · bracket
10. Guide a new two-hole packing over the pipes. Seat it evenly and check for tearing. Leave both hose ends protected until the assembly is fitted. · RM0000018PP000X Step 5(d) and components · new packing
11. The bench work ends here. Return to the complete heater and cooling unit installation procedures. Follow the hose ridge and clip drawings. Complete SRS and initialization checks, coolant refill and leak checks, and professional A/C evacuation, charging and leak testing before returning the vehicle to use. · RM0000018PK000X Steps 1 to 10 · handoff to vehicle installation

#### Related repairs

- [Cooling](coo.md) · Change the coolant
- [Cooling](coo.md) · Find a leak with pressure

#### Scope and references

Checked the one-piece packing, bracket before clamp on removal, new packing last on installation and all motor and duct attachments. Earlier dimensional and owner photos guide the illustration only.

- RM0000018PM000X · Front Heater Unit • Components
- RM0000018PN000X · Front Heater Unit • Removal
- RM0000018PO000X · Front Heater Unit • Disassembly
- RM0000018PP000X · Front Heater Unit • Reassembly
- RM0000018PK000X · Front Heater Unit • Installation
- RM0000018Q3000X · Front Cooling Unit • Components
- RM0000018Q4000X · Front Cooling Unit • Removal
- RM0000018Q2000X · Front Cooling Unit • Installation
- RM000001ATV001X · Instrument Panel Safety PAD • Components
- RM000001ATW001X · Instrument Panel Safety PAD • Removal
- RM000001ATU001X · Instrument Panel Safety PAD • Installation
- RM0000018UO000X · Repair Instruction • Precaution
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018T2000X · AIR Conditioning Control Assembly • Installation
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- [EPC-blower2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_heater_unit_blower.html>) · 2006 U.S. Toyota parts catalog • Heater and blower unit
- [EPC-heatpack](<https://www.toyotapartsdeal.com/oem/toyota~grommet~heater~87128-60030.html>) · Front heater • grommet heater 87128-60030
- [EPC-asp](<https://www.toyotapartsdeal.com/oem/toyota~aspirator~88897-60130.html>) · Front heater • aspirator 88897-60130
- [EPC-samplehose](<https://www.toyotapartsdeal.com/oem/toyota~hose~air~88669-60030.html>) · Front heater • hose air 88669-60030
- [MUD-heatmix](<https://forum.ih8mud.com/threads/2006-uzj100-hvac-gets-stuck-in-hot-or-cold-until-restart.1355417/>) · IH8MUD • 2006 driver observations and air mix arm photos
- [MUD-heatmode](<https://forum.ih8mud.com/threads/servomotor-repair-air-inlet-air-outlet-and-air-mix-servomotors.1375753/>) · IH8MUD • 2005 outlet motor appearance and location
- [Used-heater-box](<https://www.ebay.com/itm/940171937547>) · Earlier LHD 100 Series • Removed heater housing and tubes. Shape reference only.
- NCF147E-AC · Toyota NCF147E • Earlier 100 series • Air conditioning, pp. 256 to 260 • Dimensional background only
- [EPC-glove2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/body/instrument_panel_glove_compartment.html>) · 2006 U.S. Toyota parts catalog • Instrument panel and glove compartment
- [EPC-floor06](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/body/front_floor_panel_front_floor_member.html>) · 2006 US parts catalog • Front floor and instrument panel brace bracket, 58193
- [MUD-brace06](<https://forum.ih8mud.com/threads/what-have-you-done-to-your-100-series-this-week.609679/page-1401#post-13656564>) · IH8MUD • Passenger-side brace by the front cooler
- [MUD-dash06](<https://forum.ih8mud.com/threads/dashboard-removal-and-install.1225839/>) · IH8MUD • Access around the glove box. Use the 2006 manual for SRS and torque.
- RM000001BGL001X · Front Passenger Airbag Assembly • Installation

### Service the front heater on the bench

**A · 2006 U.S. Toyota reference**

RM0010U · Front heater, dampers, motors and ducts

Includes full disassembly and reassembly of the removed heater. For the radiator alone choose the shorter core procedure. The drawings show fastener counts. Do not assume a torque for the plastic mounting points.

> Removed front heater only. Have an equipped shop handle the refrigerant circuits. Complete the SRS, cold coolant and dash removal procedures before bench work.

Front heater disassembly and reassembly, §§1 to 5. Removal and refit in the vehicle require separate dash and cooling unit procedures.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Airbags and pretensioners**  
Follow Toyota’s SRS precautions. Read and record DTCs first. Switch the ignition off, isolate the negative battery cable and wait at least 90 seconds. Do not connect a memory saver. Do not probe, apply voltage or measure resistance across an airbag or pretensioner. Check the SRS warning system after service. RM0000018UO000X

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Refrigerant service**  
Only trained personnel with approved recovery, evacuation and charging equipment should open the refrigerant circuit. Recover the refrigerant first. Protect eyes and skin and keep the work area ventilated. U.S. Section 609 certification applies to service for payment or barter. Never vent R134a. Keep heat and flames away. RM0000012HI002X · RM000000VTE005X · [EPA-609](<https://www.epa.gov/mvac/regulatory-requirements-mvac-system-servicing>)

1. Begin with the heater on the bench, drained, disconnected and supported. If it is still in the truck, stop here. Removing the unit involves SRS precautions, a cold cooling system, instrument panel and reinforcement removal, and professional refrigerant recovery and front cooling unit removal. Use the complete vehicle procedures. · RM0000018PN000X Steps 1 to 7 · prerequisite
2. Compare the removed unit with the drawing. Note where the two pipes turn toward the firewall. Record hose, wiring and linkage positions. The full bench sequence continues through both motors and both ducts. · RM0000018PM000X Component drawing · heater case and ducts
3. Ease the two-hole packing off the pipes and discard it. Protect both beads on each pipe. The illustration gives the rigid ring clearance to slide over the ridges. The actual packing flexes. · RM0000018PO000X Step 1(a) · packing
4. Remove the single screw and lift off the bracket at the bend. Keep the pipes supported. Keep this bracket and screw separate from the clamp. · RM0000018PO000X Step 1(b) · bracket
5. Remove the single screw and the clamp near the top of the core. Check that the pipes are free before lifting. · RM0000018PO000X Step 1(c) · clamp
6. Support the tanks and guide the radiator out with the pipes attached. Do not lift by the pipes or crush the fins. · RM0000018PO000X Step 1(d) · heater radiator
7. For complete strip-down, note the position of the output lever on the driver end. Remove the three screws and separate the outlet motor from the case. Keep the link with the dampers at this stage. · RM0000018PO000X Step 2(a) · air outlet servo
8. Find the lower motor. Release the latch and disconnect A25 by its housing. Inspect the small drive arm and record its position before separating the motor. · RM0000018PO000X Step 3(a) · air mix servo
9. Remove the three air mix motor screws. Ease the motor clear of the lever without turning the drive by force. · RM0000018PO000X Step 3(b) · motor screws
10. Free the motor wiring from the retaining claw. Note the path back to the connector. Keep the harness away from the moving damper and linkage. · RM0000018PO000X Step 3(c) · harness retention
11. Remove the two underside screws. Separate the foot duct from the case, noting the offset ends and the inlet lip. · RM0000018PO000X Step 4(a) · foot duct
12. Disconnect the mode damper link at the vent duct. Protect the pivot and retainer. The drawing separates the link for visibility. Leave the other joint attached if it can stay on the lever. · RM0000018PO000X Step 5(a) · mode link
13. Remove the two vent duct screws and lift the duct away. Inspect the mating edges and the damper pivots. Keep debris out of the heater case. · RM0000018PO000X Step 5(b) · vent duct
14. Seat the vent duct and fit its two screws. Check the outlet openings and make sure the damper and the link are clear. · RM0000018PP000X Step 1(a) · vent duct
15. Engage the mode damper control link in its original position. Check the retainer and free movement without forcing the mechanism. · RM0000018PP000X Step 1(b) · mode link
16. Align the inlet lip under the case. Seat the foot duct without pinching the edges and install the two screws. · RM0000018PP000X Step 2(a) · foot duct
17. Route the air mix harness in its original path. Secure the claw before installing the motor. Keep the connector accessible. · RM0000018PP000X Step 3(a) · harness claw
18. Engage the air mix output with the lever in its recorded position. The mounting face should lie flat without pulling it down with the screws. Install all three screws and lock the connector. · RM0000018PP000X Step 3(b) to (c) · air mix servo
19. Match the outlet motor to the damper drive, check linkage engagement and seat the motor on all three mounts. Fit the three screws. · RM0000018PP000X Step 4(a) · air outlet servo
20. Compare the replacement core, pipe bends and hose beads with the original. Verify the standard or cold-area version by VIN. Slide the core into the guides and seat it without loading the tubes. · RM0000018PP000X Step 5(a) · heater radiator
21. Fit the pipe clamp first, with its single screw. Keep both pipes in their natural positions. Stop if the clamp does not line up. · RM0000018PP000X Step 5(b) · clamp
22. Install the bracket and its single screw. Verify that the bracket supports the tubes without twisting the header. · RM0000018PP000X Step 5(c) · bracket
23. Guide a new two-hole packing over the pipes. Seat it evenly and check for tearing. Leave both hose ends protected until the assembly is fitted. · RM0000018PP000X Step 5(d) and components · new packing
24. The bench work ends here. Return to the complete heater and cooling unit installation procedures. Follow the hose ridge and clip drawings. Complete SRS and initialization checks, coolant refill and leak checks, and professional A/C evacuation, charging and leak testing before returning the vehicle to use. · RM0000018PK000X Steps 1 to 10 · handoff to vehicle installation

#### Related repairs

- [Cooling](coo.md) · Change the coolant
- [Cooling](coo.md) · Find a leak with pressure

#### Scope and references

Checked the one-piece packing, bracket before clamp on removal, new packing last on installation and all motor and duct attachments. Earlier dimensional and owner photos guide the illustration only.

- RM0000018PM000X · Front Heater Unit • Components
- RM0000018PN000X · Front Heater Unit • Removal
- RM0000018PO000X · Front Heater Unit • Disassembly
- RM0000018PP000X · Front Heater Unit • Reassembly
- RM0000018PK000X · Front Heater Unit • Installation
- RM0000018Q3000X · Front Cooling Unit • Components
- RM0000018Q4000X · Front Cooling Unit • Removal
- RM0000018Q2000X · Front Cooling Unit • Installation
- RM000001ATV001X · Instrument Panel Safety PAD • Components
- RM000001ATW001X · Instrument Panel Safety PAD • Removal
- RM000001ATU001X · Instrument Panel Safety PAD • Installation
- RM0000018UO000X · Repair Instruction • Precaution
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018T2000X · AIR Conditioning Control Assembly • Installation
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- EW-AC-FRO · EM0011U • Front air conditioning (AC-FRO)
- [EPC-blower2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/heating_air_conditioning_heater_unit_blower.html>) · 2006 U.S. Toyota parts catalog • Heater and blower unit
- [EPC-heatpack](<https://www.toyotapartsdeal.com/oem/toyota~grommet~heater~87128-60030.html>) · Front heater • grommet heater 87128-60030
- [EPC-asp](<https://www.toyotapartsdeal.com/oem/toyota~aspirator~88897-60130.html>) · Front heater • aspirator 88897-60130
- [EPC-samplehose](<https://www.toyotapartsdeal.com/oem/toyota~hose~air~88669-60030.html>) · Front heater • hose air 88669-60030
- [MUD-heatmix](<https://forum.ih8mud.com/threads/2006-uzj100-hvac-gets-stuck-in-hot-or-cold-until-restart.1355417/>) · IH8MUD • 2006 driver observations and air mix arm photos
- [MUD-heatmode](<https://forum.ih8mud.com/threads/servomotor-repair-air-inlet-air-outlet-and-air-mix-servomotors.1375753/>) · IH8MUD • 2005 outlet motor appearance and location
- [Used-heater-box](<https://www.ebay.com/itm/940171937547>) · Earlier LHD 100 Series • Removed heater housing and tubes. Shape reference only.
- NCF147E-AC · Toyota NCF147E • Earlier 100 series • Air conditioning, pp. 256 to 260 • Dimensional background only
- [EPC-glove2006](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/body/instrument_panel_glove_compartment.html>) · 2006 U.S. Toyota parts catalog • Instrument panel and glove compartment
- [EPC-floor06](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/body/front_floor_panel_front_floor_member.html>) · 2006 US parts catalog • Front floor and instrument panel brace bracket, 58193
- [MUD-brace06](<https://forum.ih8mud.com/threads/what-have-you-done-to-your-100-series-this-week.609679/page-1401#post-13656564>) · IH8MUD • Passenger-side brace by the front cooler
- [MUD-dash06](<https://forum.ih8mud.com/threads/dashboard-removal-and-install.1225839/>) · IH8MUD • Access around the glove box. Use the 2006 manual for SRS and torque.
- RM000001BGL001X · Front Passenger Airbag Assembly • Installation

## Symptoms

### No cooling and no clutch engagement

1. Check refrigerant condition, controls and codes with the system intact. A flashing indicator points to the lock check. Never force engagement.
2. Ask an A/C technician to compare operating pressures, then check A/C SIG, control inputs, fuse, relay and A5. MG CLT is internal to the engine room junction block.
3. Code 23 can reflect abnormal pressure or an open circuit. A4 uses 4 and 1 in the component check and diagram. Trace both wires before replacing any part.

### Airflow is good but the air is warm

1. First check refrigerant quantity and leaks professionally. Use the gauge comparison only at the specified conditions.
2. Inspect condenser fins and engine cooling fan with the engine stopped. Check clutch control and the pressure switch.
3. Check mix-door position and motion. Compare room, ambient and evaporator temperature signals to actual conditions. Check solar input if response is slow.

### It is cold at first and then warm

1. Compare evaporator temperature and airflow as the fault occurs. Keep any flashing-light or code information.
2. If the low side cycles into vacuum and recovers, the shop should check for moisture or a restriction at the expansion valve. Inspect the evaporator sensor too.

### The rear stays warm and the front is cold

1. Check rear inlet airflow, RR A/C 30 A, rear cooler relay, blower, power transistor and control panel.
2. Use the rear cooler circuit and code 17 checks. Check the valve command and rear evaporator signal. A click alone cannot confirm refrigerant flow.
3. Have the shop inspect charge, the underfloor pipes and rear expansion valve. The heater underneath the console is a separate unit.

### Front blower stops or speed is wrong

1. Check the HTR feed and heater relay, then B1 supply, ground and FRBLW. The amplifier controls speed by a pulse signal.
2. Use the blower job for motor-only checks. Match the installed connectors before testing the controller. A supply reading alone cannot identify a bad motor.

### No warm air

1. Check coolant only with the engine cold. Stop for coolant loss, overheating or a leak. Use a non-contact temperature check for circulation.
2. Check the front mix servo and position circuit, room, outside and evaporator inputs.
3. For the rear heater check RR HTR 10 A, its relay, air mix control and rear inlet sensor. Use the rear heater circuit, separate from the rear cooler.

### The compressor makes noise

1. Switch off and stop the engine. Do not run a seized or undercharged unit.
2. Have the belt, driven accessories, engagement, plate clearance and compressor condition checked before replacing parts.

### Damp carpet or odor

1. Check the exposed drain and the fitted housing. The solid U.S. cover may have no serviceable filter. Do not pry or cut it.
2. Check for coolant leaks and rainwater separately. Dry the area and investigate the source. Keep liquids out of the motor, connectors and SRS wiring.

## Trouble codes

- **11** · The room temperature sensor circuit is open or shorted. Use R7. The code 11 text misidentifies the plug as R27 and reverses the amplifier terminals. Check the diagram and terminal table for FRTR at A46-17 and FRSG at A46-18. Below −20 °C (−4 °F) this code can show without a fault.
- **12** · The circuit of the ambient temperature sensor is open or has a short. Below −50 °C (−58 °F) this code can show without a fault.
- **13** · The circuit of the front evaporator sensor is open or has a short.
- **14** · The control unit does not get the coolant temperature signal.
- **17** · The circuit of the rear evaporator sensor is open or has a short.
- **19** · The circuit of the rear room temperature sensor is open or has a short. Below −20 °C (−4 °F) this code can show without a fault.
- **21** · The circuit of the solar sensor is open or has a short. In the dark this code can show without a fault.
- **22** · A speed-ratio error of at least 20% for three seconds or longer at 450 rpm or more. Current fault only. Check belt, lock sensor, compressor, wiring and control signals.
- **23** · Pressure switch circuit open. Refrigerant pressure may be outside limits, or there may be a switch or wiring fault. Compare PSW with actual pressure.
- **26** · Check the rear inlet air temperature sensor and its harness to the rear amplifier. Use the test body of RM000001CFH000X despite the unrelated title.
- **31** · The position signal of the front air mix motor is wrong.
- **32** · The position signal of the air inlet motor is wrong.
- **37** · The position signal of the rear air mix motor is wrong.
- **41** · The front air mix motor does not move when it must.
- **42** · The air inlet motor does not move when it must.
- **47** · The rear air mix motor does not move when it must.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Power and grounds of the control unit

Front A/C power comes from ECU-B2 for memory and A/C via IG1 No. 2 for ignition. Test the 15 A A/C and 7.5 A AM1 fuses before the relay. DEFC goes to C28-2 on navigation trucks. A45-27 is the alternative without navigation. Verify VER4 fitment before probing it. EM0011U AC-FRO 1, 3, 6 · CJB-LH inner 3 · RM0010U RM0000018NR000X, RM0000018NG000X, RM0000018ND000X.

From | signal | color | through | to

- Fuses, right side panel ECU-B2-10A | +B | SB → L-W | 3Q-71 > 2Q-22 > 2E-19 > 4A-9 > 4A-18 | Front A/C amplifier A47-11 | Changes after 2E-19 → L-W | SB runs from 3Q-71 to 2Q-22. The feed leaves 2E-19 as L-W through junction block No. 4 to A47-11.
- Fuses, left side panel A/C-15A | IG | R-L | 2D-6 | Front A/C amplifier A47-22
- Fuses, left side panel GAUGE1-10A | DEFC* | R-L | 2D-19 > 4D-17 > 4C-5 | Front A/C amplifier A45-27 | Without navigation only. For navigation use C28-2 on the separate center cluster panel.
- Ground IF IF | GND | W-B | 2D-2 > J11-A | Front A/C amplifier A47-12
- Ground IF IF | VER2 | W-B | 2D-2 > J11-A | Front A/C amplifier A47-17
- Ground IF IF | VER4 | W-B | 2D-2 > J11-A | Front A/C amplifier A47-15 | The amplifier table flags VER4 for trucks without navigation. Check the cavity before testing.
- Ground IF IF | VER5 | W-B | 2D-2 > J11-A | Front A/C amplifier A47-14
- Ground BK BK | VER1 | W-B | J25-H > IV4-18 > 4C-2 > 4F-10 | Front A/C amplifier A47-18 | J25 group H with navigation. Without navigation the same W-B path uses J23 group F.

Measure at | condition | correct value

- A47-11 +B to A47-12 GND | A47 unplugged, harness side, always | 10 to 14 V
- A47-22 IG to A47-12 GND | A47 unplugged, harness side, ignition on | 10 to 14 V
- A47-12 GND to body | Ignition off, A47 unplugged, harness side | Below 1 Ω
- VER5 A47-14 and VER2 A47-17 to A47-12 | Power off. Include A47-15 VER4 only if equipped. | Continuity
- VER1 A47-18 to body | Power off. J25 group H with navigation, J23 group F without. | Continuity

### Magnetic clutch and lock sensor

On this model the A/C amplifier drives MGC and receives LOCK. AC1 and ACT connect it to the ECM. The clutch relay is integral to the engine-room junction block. A flashing A/C indicator calls for a lock check. Code 22 is current only. Check belt and compressor condition before running a test. EM0011U AC-FRO 1 to 2 · ECS 3, 5, 10 · GP 5 · EJB inner 2 · RM0010U RM0000018NR000X, RM0000018NP000X, RM0000018N1000X, RM0000018NH000X, RM0000018T1000X, RM000000SXP005X.

From | signal | color | through | to

- Front A/C amplifier A45-7 | MGC | L | 5A-10 > 5D-39 > 1B-8 | Magnetic clutch relay coil
- Fuses, left side panel A/C-15A | - | R-L | 2A-7 > 1B-16 | Magnetic clutch relay in
- Magnetic clutch relay out | - | B-Y | 1B-26 > IG1-4 > IN2-6 | Compressor clutch coil A5-3
- Compressor lock sensor A5-1 | LOCK | L | 6D-25 > 6B-10 | Front A/C amplifier A47-21 | The engine wire enters 6D-25. The dash wire leaves 6B-10 for A47-21. See AC-FRO sheet 2 and J/B No.6.
- Compressor lock sensor A5-2 | GND | BR | direct | Ground ED ED | EM0011U AC-FRO 2 and GP 5 show ED. The code 22 illustration labels this point EC. Confirm the actual ground before disturbing it.
- Engine ECU E8-24 | AC1 | W-G | 3M-7 > 3N-12 | Front A/C amplifier A45-11
- Engine ECU E8-25 | ACT | L-B | 3M-8 > 3N-14 | Front A/C amplifier A47-4
- Engine ECU E8-1 | TACH | B → V-W | 4C-10 > 4E-7 | Front A/C amplifier A47-13 | Changes after 4E-7 → V-W | B from the ECM to 4C-10. The lead leaves 4E-7 as V-W to IGN A47-13. The other branch is black to DLC3 pin 9.
- Engine ECU E8-1 | TAC | B | 4C-10 > 4D-5 | Diagnostic connector D7-9

Measure at | condition | correct value

- A45-7 MGC and A45-11 AC1 to A47-12 | Ignition on, clutch disengaged | Battery voltage
- MGC A45-7 and AC1 A45-11 to A47-12 | Engine idling, compressor operating. Keep clear of belt and fan. | Below 1.0 V each
- A47-4 ACT | ECM interface. The compressor chart and amplifier table disagree on voltage states. | Verify against the correct diagram and scan data. Do not diagnose from ACT level alone.
- A5-1 to A5-2 | Lock sensor unplugged, 20 °C (68 °F) | 570 to 1,050 Ω
- TACH E8-1 to E1 E7-1 | Connected, idling | Pulse train. Compare ECM waveform 11.
- A45-7 to 1B-8 and 1B-26 to A5-3 | Power isolated, 1B, A45, A47 and A5 unplugged. Follow Toyota’s battery and SRS precautions. | Below 1 Ω end to end, at least 10 kΩ from each isolated lead to body
- A45-11 to E8-24 and A47-4 to E8-25 | Power isolated, A45, A47 and E8 disconnected | Below 1 Ω end to end, at least 10 kΩ from each isolated lead to body

### Front blower motor

The HTR relay switches the 50 A feed to the front blower. Its control coil uses the 15 A A/C feed. The controller at B1 receives FRBLW pulses from the amplifier. EM0011U and RM0000018NI000X fig. 0 identify vehicle plug B1 by six cavities with two large contacts. B1-1 is supply, B1-2 ground and B1-3 FRBLW. RM000001BCR000X shows a five-position motor pigtail with power at 3. The five-terminal controller test in RM0000018NI000X fig. 3 uses M+, M−, +B, SI and GND. Never feed power into FRBLW. HTR has five terminals. AC-FRO 1 shows ground at 4, supply at 5 and blower output at 3. RM0000018SM000X §3 and its relay sketch put 3 to 5 closed at rest and 3 to 4 closed with the coil powered. This conflicts with the switching expected for those vehicle leads. Confirm the fitted relay, socket and current service data before testing. Never bridge the socket. EM0011U AC-FRO 1 to 2, 7 · PS 1 · RM0010U RM0000018NR000X, RM0000018NI000X, RM000001BCR000X, RM0000018SM000X.

From | signal | color | through | to

- Fusible link block F18-1 | HTR-50A | L-B | direct | Heater relay 5
- Fuses, left side panel A/C-15A | - | R-L | 2A-7 | Heater relay 1
- Heater relay 2 | FRHR | Y-R | 2A-15 > 2D-29 | Front A/C amplifier A45-9
- Heater relay 4 | - | W-B | 1B-56 > 1A-43 | Ground EA EA | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Heater relay 4 | - | W-B | 1B-56 > 1B-39 | Ground EE EE | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Heater relay 3 | - | L-R | IG5-2 | Blower motor B1-1
- Front A/C amplifier A45-23 | FRBLW | W-R | 4C-1 > 4F-9 | Blower motor B1-3
- Ground II II | - | W-B | 3H-2 | Blower motor B1-2

Measure at | condition | correct value

- A45-9 FRHR to A47-12 | Ignition on, blower off then operating | Battery voltage, then below 1.0 V
- A45-23 FRBLW to A47-12 | Ignition on, blower off then operating. Use a scope. | Battery voltage, then a pulse train. The generic 10 to 14 V blower check is insufficient to judge pulse control.
- B1-1 to body ground | Harness connected, ignition and blower on | Battery supply via HTR and IG5-2
- B1-2 to body ground | Power off, B1 disconnected, harness side | Continuity to II via 3H-2
- B1-3 control lead | Compare with A45-23 through 4C-1 and 4F-9 | Same pulse signal. Do not power the controller directly for a bare motor test.

### Pressure switch

The dual switch opens at either pressure limit. Reset pressures differ from cutout pressures. Code 23 can indicate pressure or wiring trouble. Use qualified A/C service and approved gauges. Never bypass the switch, force pressure to a limit or vent refrigerant. EM0011U AC-FRO 1, 3, 7 · RM0010U RM0000018N2000X, RM0000018SL000X, RM0000018NR000X.

From | signal | color | through | to

- Pressure switch A4-1 | PSW | L-W | 1A-46 > 1B-46 > 5D-18 > 5A-5 | Front A/C amplifier A47-8
- Ground EA EA | - | W-B | 1A-43 > 1A-34 | Pressure switch A4-4 | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- Ground EE EE | - | W-B | 1B-39 > 1A-34 | Pressure switch A4-4 | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.

Measure at | condition | correct value

- A47-8 PSW to A47-12 GND | Ignition on, switch closed | About 0 V
- PSW with switch open | Observe pressure and voltage together | About 12 V
- Low-pressure action | Pressure falling then rising | Opens at 196 kPa and closes again at 225 kPa
- High-pressure action | Pressure rising then falling | Opens at 3,140 kPa and closes again at 2,550 kPa
- A4 switch terminals 4 (+) and 1 (−) | Disconnected switch side. Match the four-cavity face to the component illustration. | Continuity when closed. The code text says 1 to 2, but the diagram and component test use 1 to 4.

### A31 automatic lights and the AUTO switch

Use this circuit to distinguish the two dash sensors. A31 is the passenger-side sensor for automatic lighting. A/C code 21 concerns the driver-side A18 under Temperature and solar sensors. In bright surroundings set the light switch to AUTO for the voltage checks. Observe SRS precautions near the column. Never probe yellow plugs. EM0011U ALC 1, InpaneL-W1 4 and InpaneL-W2 2 · RM0010U RM000001AFB000X step 1.

From | signal | color | through | to

- Body control unit B9-6 | CLTB | R → SB → R | IU3-18 > IM2-1 | Automatic light sensor A31-3 | Changes after IU3-18 → SB, IM2-1 → R | CLTB is red at the body ECU and again at A31. The intermediate run is sky blue. Use different checks with A31 connected and disconnected.
- Body control unit B9-4 | CLTS | Y → SB → Y | J28-28 > J28-18 > IU3-17 > IM2-2 | Automatic light sensor A31-4 | Changes after IU3-17 → SB, IM2-2 → Y | The CLTS pulse crosses the internal J28 link between positions 28 and 18. The sky blue section is between IU3-17 and IM2-2.
- Body control unit B9-21 | CLTE | BR → SB → BR | IU3-16 > IM2-3 | Automatic light sensor A31-6 | Changes after IU3-16 → SB, IM2-3 → BR | Brown at both ends. The sky blue section is between IU3-16 and IM2-3. Use cavity numbers to distinguish the three sky blue leads.
- Body control unit B9-3 | AUTO | G-O | II5-1 | Light control switch C16-12 | G-O from the AUTO contact through II5-1 to the body ECU. C16 is the combination switch on the column.
- Light control switch C16-16 | E | W-B | II3-3 > J3-A > 3E-35 | Ground II II | The W-B return runs through II3-3 and group A of J3 to 3E-35. Group A has several equivalent positions.

Measure at | condition | correct value

- A31-3 to body ground | Plug removed, harness side. Bright light, AUTO and ignition on. | 5.2 to 9.0 V. With ignition off and driver’s door closed again expect below 1 V.
- A31-6 to body ground | Harness side unplugged. Verify circuit de-energized before measuring continuity. | Continuity
- A31-3 to body ground | Sensor reconnected, bright light, AUTO and ignition on. Use appropriate back-probe equipment. | 10 to 14 V
- A31-4 to body ground | Sensor connected, same test conditions. Use a scope. | Pulse signal. No voltage or duty-cycle threshold is specified here.

### Temperature and solar sensors

For code 11 use R7. The procedure text mentions R27 (rear interior lamp) and reverses FRTR and FRSG. Its drawing, the terminal table and AC-FRO 4 agree on R7-2 to A46-17 FRTR and R7-1 to A46-18 FRSG through 5B. Confirm the connector and colors before testing. The room, ambient and evaporator thermistors share FRSG. Solar sensor A18 instead connects TS to FRS5. The table and code 21 name different solar voltage references, so verify the sensor separately. Cold conditions can set codes 11 or 12. Repeat code 21 with a light on the sensor. EM0011U AC-FRO 4 to 5 · RM0010U RM0000018NR000X, RM0000018NP000X, RM0000018MW000X, RM0000018MX000X, RM0000018MY000X, RM0000018N4000X.

From | signal | color | through | to

- Front A/C amplifier A46-17 | FRTR | B | direct | Room sensor, front R7-2
- Front A/C amplifier A46-18 | FRSG | Y-G | 5B-16 > 5B-13 | Room sensor, front R7-1
- Front A/C amplifier A46-7 | TAM | L-Y | 5B-12 > 5D-23 > 1B-32 > 1A-13 | Ambient sensor A1-2
- Front A/C amplifier A46-18 | FRSG | Y-G | 5B-16 > 5D-22 > 1B-31 > 1A-25 | Ambient sensor A1-1
- Front A/C amplifier A46-16 | FRTE | GR-B | direct | Evaporator sensor A19-2
- Front A/C amplifier A46-18 | FRSG | Y-G | 5B-16 > 5B-14 > 3N-3 > 3N-1 | Evaporator sensor A19-1
- Front A/C amplifier A46-8 | TS | B-Y → SB | 3D-28 > 3Q-83 | Solar sensor A18-2 | Changes after 3Q-83 → SB | B-Y leaves A46-8 for 3D-28. The run from 3Q-83 to solar sensor pin 2 is SB.
- Front A/C amplifier A46-9 | FRS5 | G-R → SB | 3N-5 > 3P-7 > 3E-30 > 3Q-81 | Solar sensor A18-1 | Changes after 3Q-81 → SB | G-R runs from A46-9 to 3E-30 through 3N-5 and 3P-7. The run from 3Q-81 to solar sensor pin 1 is SB.

Measure at | condition | correct value

- A46-17 FRTR to A46-18 FRSG | Connected, ignition on. Cabin at 25 °C then 40 °C. | 1.8 to 2.2 V then 1.2 to 1.6 V
- Front room sensor R7 pins 1 to 2 | Unplugged. At 25 °C then 50 °C. | 1.65 to 1.75 kΩ then 0.55 to 0.65 kΩ
- A46-7 TAM to A46-18 FRSG | Connected, ignition on. Ambient at 25 °C then 40 °C. | 1.35 to 1.75 V then 0.85 to 1.25 V
- Ambient sensor A1 pins 1 to 2 | Unplugged. At 25 °C then 40 °C. | 1.6 to 1.8 kΩ then 0.5 to 0.7 kΩ. Reconnect A1 before reconnecting the battery.
- A46-16 FRTE to A46-18 FRSG | Connected, ignition on. Evaporator at 0 °C then 15 °C. | 2.0 to 2.4 V then 1.4 to 1.8 V
- Evaporator sensor A19 pins 1 to 2 | Disconnected. At 0 °C then 15 °C. | 4.5 to 5.2 kΩ then 2.0 to 2.7 kΩ
- A46-9 FRS5 to A46-18 FRSG | Connected, ignition on then off | 5 V then no voltage
- A18-2 (+) to A18-1 (−) | Sensor disconnected. Light on, then fully covered. | Finite resistance in light, open when covered
- Solar voltage reference | Code 21 uses FRS5 and TS. The terminal table uses TS and FRSG. | Verify the reference pair against the vehicle before using any voltage limit.

### Air mix motor

A25-2 and A25-3 drive the air mix motor. The position sensor has its own 5 V feed, signal and return. Code 31 concerns the signal. For 41 also check actual movement, linkage and a binding damper. EM0011U AC-FRO 4 to 5 · RM0010U RM0000018NR000X, RM0000018N5000X, RM0000018NB000X, RM000001CFW000X.

From | signal | color | through | to

- Front A/C amplifier A45-22 | FRAMC | P-G | direct | Air mix motor A25-2
- Front A/C amplifier A45-21 | FRAMH | P-B | direct | Air mix motor A25-3
- Front A/C amplifier A46-9 | FRS5 | G-R | 3N-5 > 3N-4 | Air mix motor A25-5
- Front A/C amplifier A46-5 | FRTP | B-Y | direct | Air mix motor A25-4
- Front A/C amplifier A46-18 | FRSG | Y-G | 5B-16 > 5B-14 > 3N-3 > 3N-2 | Air mix motor A25-6

Measure at | condition | correct value

- A46-5 FRTP to A46-18 FRSG | Connected, ignition on, maximum cool to maximum warm | 3.5 to 4.5 V down to 0.5 to 1.5 V
- A45-22 FRAMC and A45-21 FRAMH to A47-12 | Ignition on, maximum cool then maximum warm | Cool drive at battery voltage and warm below 1 V for maximum cool. Opposite at maximum warm.
- A25-4 PT to A25-6 GND | Isolated sensor at full cool then full warm | 3.6 to 6.8 kΩ then 0.5 to 1.1 kΩ
- Actuator check | Use the displayed codes, distinct from the step numbers | 0 to 2 cool, 3 to 4 halfway, 5 to 7 warm

### Air inlet motor

A24 selects fresh or recirculated air. AIF and AIR drive the motor in opposite directions. Check position feedback for 32 and commanded movement for 42. Check the door for binding before replacing a motor. EM0011U AC-FRO 4 to 5 · RM0010U RM0000018NR000X, RM0000018NA000X, RM0000018NC000X, RM000001CFW000X.

From | signal | color | through | to

- Front A/C amplifier A45-1 | AIF | G-W | direct | Air inlet motor A24-4
- Front A/C amplifier A45-2 | AIR | LG-B | direct | Air inlet motor A24-5
- Front A/C amplifier A46-14 | TPI | L-R | 3N-8 > 3N-19 | Air inlet motor A24-3
- Front A/C amplifier A46-9 | FRS5 | G-R | 3N-5 > 3N-15 | Air inlet motor A24-2
- Front A/C amplifier A46-18 | FRSG | Y-G | 5B-16 > 5B-14 > 3N-3 > 3N-13 | Air inlet motor A24-1

Measure at | condition | correct value

- TPI A46-14 to FRSG A46-18 | Connected, ignition on, fresh then recirculation | 0.5 to 1.5 V then 3.5 to 4.5 V
- A45-1 AIF and A45-2 AIR to A47-12 | Ignition on, fresh then recirculation | Fresh gives battery voltage on AIF and below 1 V on AIR. Opposite on recirculation.
- A24-1 GND to A24-3 PT | Isolated sensor at fresh then recirculation | 0.8 to 1.6 kΩ then 3.1 to 5.8 kΩ
- Actuator check | Watch the display code | 0 to 1 fresh, 2 halfway, 3 recirculation, 4 to 7 fresh

### Air outlet motor

A26 has a common feed and return plus five selected ground paths. The feed uses the common 3N junction. Pin 3 selects FOOT, pin 4 selects FOOT/DEF. The terminal table duplicates the FOOT/DEF wording. Use the motor diagram for these positions. EM0011U AC-FRO 1, 3 · SBW 2 · CJB-RH inner 3 · RM0010U RM0000018NR000X, RM000001CFW000X, RM000001DSI000X.

From | signal | color | through | to

- Fuses, left side panel A/C-15A | - | R-L | 2D-25 > 3N-21 > 3N-22 | Air outlet motor A26-6
- Ground IF IF | - | W-B | 2D-23 | Air outlet motor A26-7
- Front A/C amplifier A45-16 | FACE | GR | direct | Air outlet motor A26-1
- Front A/C amplifier A45-15 | B/L | BR-W | direct | Air outlet motor A26-2
- Front A/C amplifier A45-14 | FOOT | W | direct | Air outlet motor A26-3
- Front A/C amplifier A45-13 | F/D | P-L | direct | Air outlet motor A26-4
- Front A/C amplifier A45-12 | DEF | B-W | direct | Air outlet motor A26-5

Measure at | condition | correct value

- A26-6 and A26-7 | Ignition on, connected | Ignition supply on 6 through the A/C fuse. Ground at 7 through 2D-23 to IF.
- A45-16 FACE, A45-15 B/L, A45-13 F/D or A45-12 DEF to A47-12 | Ignition on, select each matching outlet | Below 0.7 V when selected. Battery voltage in other modes.
- Actuator display code | Check the actual air outlet at each display code | 0 to 2 face, 3 bi-level, 4 to 5 foot, 6 foot and defrost, 7 defrost
- Isolated A26 position inputs | Use the component test with the servo disconnected from the vehicle | 1 face, 2 bi-level, 3 foot, 4 foot and defrost, 5 defrost. Never ground the amplifier outputs.

### Rear amplifier power and data

The rear amplifier exchanges signals with the front control over three shielded wires. Keep the shield intact through IV4-19. It is separate from the three signals. J25 group H applies with navigation. Without navigation use J23 group F. EM0011U AC-FRO 6 · AC-REA 2 to 3 · RM0010U RM0000018NR000X, RM0000018NP000X.

From | signal | color | through | to

- Front A/C amplifier A46-10 | FRCID | B | IV4-15 | Rear A/C amplifier A32-18
- Front A/C amplifier A46-1 | FRCLK | W | IV4-16 | Rear A/C amplifier A32-20
- Front A/C amplifier A46-2 | FRCSD | R | IV4-17 | Rear A/C amplifier A32-19
- Fuses, right side panel ECU-B2-10A | +B | L-W | 3K-19 | Rear A/C amplifier A32-1
- Fuses, right side panel ECU-IG2-10A | IG | B-W | 3K-35 | Rear A/C amplifier A32-2
- Ground BK BK | GND | W-B | J25-H | Rear A/C amplifier A32-22 | J25 group H with navigation. The alternative W-B path uses J23 group F.

Measure at | condition | correct value

- A32-1 +B to A32-22 | Connected, always | Battery voltage
- A32-2 IG1 to A32-22 | Connected, ignition on | Battery voltage
- A32-22 to body ground | Power off, resistance check | Continuity
- A32-18 CID, A32-19 CSD and A32-20 CLK to A32-22 | Connected, ignition on, check each wire with a scope | Pulse generation on all three

### Rear cooler, blower and magnetic valve

The rear amplifier controls R17 and the R16 blower transistor. The front amplifier controls R15. They share the ignition feed through BW1-1. A32-9 SG1 uses J25 group C with navigation or J23 group C without. EM0011U AC-REA 1 to 5 · AC-FRO 5 · RM0010U RM0000018NR000X, RM0000018N0000X, RM0000018PR000X, RM000001DSM000X.

From | signal | color | through | to

- Fuses, right side panel RR-A/C-30A | - | LG | 3K-42 > BW1-7 | Rear cooler relay R17-4
- Rear A/C amplifier A32-13 | HRRC | R-Y | BW1-10 | Rear cooler relay R17-1
- Fuses, right side panel ECU-IG2-10A | - | B-W → R-L | 3K-39 > BW1-1 | Rear cooler relay R17-3 | Changes after BW1-1 → R-L | B-W from 3K-39 to BW1-1 changes to R-L for the relay coil and magnetic valve.
- Rear cooler relay R17-2 | - | L | direct | Rear blower motor R14-1
- Rear blower motor R14-2 | - | W | direct | Rear power transistor R16-4
- Rear A/C amplifier A32-4 | BLWRC | R | BW1-6 | Rear power transistor R16-2
- Rear A/C amplifier A32-3 | VMRC | W-L | BW1-5 | Rear power transistor R16-3
- Ground BK BK | - | W-B | BW1-8 | Rear power transistor R16-1
- Fuses, right side panel ECU-IG2-10A | - | B-W → R-L | 3K-39 > BW1-1 | Rear magnetic valve R15-1 | Changes after BW1-1 → R-L | B-W from 3K-39 to BW1-1 changes to R-L for the relay coil and magnetic valve.
- Front A/C amplifier A45-40 | RRMGV | LG-R | IV4-22 > BW1-2 | Rear magnetic valve R15-2
- Rear A/C amplifier A32-7 | TER | Y | BW1-3 | Rear evaporator sensor R21-1
- Rear A/C amplifier A32-9 | SG1 | Y-G | J25-C > BW1-4 | Rear evaporator sensor R21-2 | J25 group C with navigation. Without navigation use J23 group C.

Measure at | condition | correct value

- A32-13 HRRC to A32-22 | Rear FACE, blower off to low | Battery voltage to below 1.0 V
- A32-3 VMRC to A32-22 | Rear FACE, blower low to medium to high | 7.2 V, 4.2 V, 0.5 V
- A32-4 BLWRC to A32-22 | Rear FACE, blower off to low | Below 1.0 V to 1.5 to 3.0 V
- A45-40 RRMGV to A47-12 | Ignition on, rear cooler off to on | Battery voltage to below 1.0 V
- A32-7 TER to A32-9 SG1 | Connected, ignition on. Evaporator at 0 °C then 15 °C. | 2.0 to 2.4 V then 1.4 to 1.8 V per code 17. The terminal table repeats the 0 °C range at 15 °C.
- R21-1 to R21-2 | Evaporator sensor disconnected at 0 °C then 15 °C | 4.5 to 5.2 kΩ then 2.0 to 2.7 kΩ
- R16-3 to R16-4 | Power transistor disconnected | 2.0 to 2.4 kΩ

### Rear heater

The rear heater has its own blower, transistor, inlet sensor and mix servo. RR HTR is integral to the engine-room junction block. Code 26 checks R26 and its wires despite an incorrect heading. Confirm fitment before testing. The rear sensor return uses J25 group C with navigation or J23 group C without. EM0011U AC-REA 1 to 3, 5 · EJB inner 1 · RM0010U RM0000018NR000X, RM000001CFH000X, RM0000018NE000X, RM0000018NF000X, RM0000018SN000X, RM000001DSQ000X.

From | signal | color | through | to

- Engine room fuses RR-HTR-10A | - | L | 1B-71 > IA2-18 | Rear heater motor R22-1 | The 10 A RR HTR fuse feeds the relay inside the engine-room junction block. L leaves its switched contact at 1B-71.
- Rear A/C amplifier A32-14 | HRRH | L-B | 3K-18 > 3B-10 | Rear heater relay 1B-52
- Rear heater relay 1B-50 | - | L-B | 2B-3 > 2E-37 | Ignition switch I18-4
- Rear heater motor R22-2 | - | L-B | J22-F | Heater power transistor R25-4
- Rear A/C amplifier A32-15 | VMRH | R-W | BL4-1 > BD3-19 | Heater power transistor R25-3
- Rear A/C amplifier A32-16 | BLWRH | R-G | BL4-2 > BD3-18 | Heater power transistor R25-2
- Ground BJ BJ | - | W-B | direct | Heater power transistor R25-1
- Rear A/C amplifier A32-12 | MHR | Y | BL4-4 > BD3-14 | Rear air mix motor R9-1
- Rear A/C amplifier A32-11 | MCR | W-L | BL4-3 > BD3-13 | Rear air mix motor R9-2
- Rear A/C amplifier A32-5 | S51 | R-Y | BL4-5 > BD3-15 | Rear air mix motor R9-5
- Rear A/C amplifier A32-6 | TPR | GR-R | BL4-7 > BD3-16 | Rear air mix motor R9-3
- Rear A/C amplifier A32-9 | SG1 | Y-G | J25-C > BL1-7 > BD3-2 > J22-D | Rear air mix motor R9-4 | J25 group C with navigation or J23 group C without, then J22 group D.
- Rear A/C amplifier A32-8 | TINR | GR-G | BL4-6 > BD3-17 | Rear inlet sensor R26-1
- Rear A/C amplifier A32-9 | SG1 | Y-G | J25-C > BL1-7 > BD3-2 > J22-D | Rear inlet sensor R26-2 | J25 group C with navigation or J23 group C without, then J22 group D.

Measure at | condition | correct value

- A32-14 HRRH to A32-22 | Rear FOOT, blower off to low | Battery voltage to below 1.0 V
- A32-15 VMRH to A32-22 | Rear FOOT, blower low to medium to high | 7.2 V, 4.2 V, 0.5 V
- A32-16 BLWRH to A32-22 | Rear FOOT, blower off to low | Below 1.0 V to 1.5 to 3.0 V
- A32-5 S51 to A32-9 SG1 | Connected, ignition on | 4.5 to 5.5 V
- A32-6 TPR to A32-9 SG1 | Maximum cool then maximum warm | 3.5 to 4.5 V then 0.5 to 1.5 V
- R9-3 PT to R9-4 GND | Sensor isolated, maximum cool then maximum warm | 3.6 to 6.8 kΩ then 0.5 to 1.1 kΩ
- A32-8 TINR to A32-9 SG1 | Connected, ignition on, at 40 °C (104 °F) | 1.2 to 1.6 V
- TINR at 25 °C (77 °F) | Code 26 gives 1.8 to 2.2 V. The terminal table gives 1.5 to 1.9 V. | Do not combine the ranges. Confirm with the isolated sensor test.
- R26-1 to R26-2 | Unplugged, at 25 °C then 50 °C | 1.65 to 1.75 kΩ then 0.55 to 0.65 kΩ
- R25-3 to R25-4 | Power transistor disconnected | 2.0 to 2.4 kΩ

### Rear switch and rear room sensor

The roof switch has individual button and lamp circuits. R8 numbers shown here identify the harness face in the wiring diagram. The component bench illustration numbers the panel differently. Use the rear amplifier for live checks. TRR is the rear cabin sensor. TINR is a separate heater inlet sensor. EM0011U AC-REA 6 to 8 · RM0010U RM0000018NR000X, RM0000018N3000X, RM0000018SV000X.

From | signal | color | through | to

- Rear control switch R8-19 | AUTO-S | W-G | direct | Rear A/C amplifier A34-1
- Rear control switch R8-18 | OFF-S | Y-B | direct | Rear A/C amplifier A34-2
- Rear control switch R8-17 | LO-S | GR | direct | Rear A/C amplifier A34-3
- Rear control switch R8-16 | ME-S | L-Y | direct | Rear A/C amplifier A34-4
- Rear control switch R8-15 | HI-S | GR-R | direct | Rear A/C amplifier A34-9
- Rear control switch R8-14 | FACE-S | R-L | direct | Rear A/C amplifier A34-10
- Rear control switch R8-13 | B/L-S | R-Y | direct | Rear A/C amplifier A34-11
- Rear control switch R8-12 | FOOT-S | R-G | direct | Rear A/C amplifier A34-12
- Rear control switch R8-10 | SRG | G-W | direct | Rear A/C amplifier A34-8
- Rear control switch R8-11 | RG | G-W | direct | Rear A/C amplifier A34-8
- Rear control switch R8-7 | AUTO-I | L-R | direct | Rear A/C amplifier A34-5
- Rear control switch R8-6 | LO-I | L-W | direct | Rear A/C amplifier A34-6
- Rear control switch R8-5 | ME-I | L | direct | Rear A/C amplifier A34-7
- Rear control switch R8-4 | HI-I | L | direct | Rear A/C amplifier A34-18
- Rear control switch R8-3 | FACE-I | G | direct | Rear A/C amplifier A34-15
- Rear control switch R8-2 | B/L-I | W-G | direct | Rear A/C amplifier A34-16
- Rear control switch R8-1 | FOOT-I | W-R | direct | Rear A/C amplifier A34-17
- Rear control switch R8-21 | T-SET | L-O | direct | Rear A/C amplifier A33-8
- Rear control switch R8-22 | S5 | Y-R | direct | Rear A/C amplifier A33-4
- Rear control switch R8-20 | SG | G-Y | direct | Rear A/C amplifier A33-12
- Rear control switch R8-9 | IG | L-R | direct | Rear A/C amplifier A33-1
- Rear control switch R8-8 | ILL | G | direct | Rear A/C amplifier A33-5
- Room sensor, rear R34-1 | TRR | B | direct | Rear A/C amplifier A33-7
- Room sensor, rear R34-2 | SG2 | G-Y | direct | Rear A/C amplifier A33-12

Measure at | condition | correct value

- A33-7 TRR to A33-12 SG2 | Connected, ignition on. Cabin at 25 °C then 40 °C. | 1.8 to 2.2 V then 1.2 to 1.6 V
- R34-1 to R34-2 | Room sensor disconnected at 25 °C then 50 °C | 1.65 to 1.75 kΩ then 0.55 to 0.65 kΩ
- A33-1 IG2 to A34-8 RG | Connected, ignition on | 10 to 14 V
- A33-4 S52 to A33-12 SG2 | Connected, ignition on | 4.5 to 5.5 V
- A33-8 TSETR to A33-12 SG2 | Connected, move slider from maximum cool to maximum warm | 5 V down to 0 V
- A34-1 through A34-4 to A34-8 | Press AUTO, OFF, LO and ME one at a time | Corresponding input drops from battery voltage to below 1.0 V while pressed.
- A34-9 through A34-12 to A32-22 | Press HI, FACE, B/L and FOOT one at a time | Corresponding input drops from battery voltage to below 1.0 V while pressed.
- A34 lamp outputs to A32-22 | 5 AUTO, 6 LO, 7 ME, 18 HI, 15 FACE, 16 B/L, 17 FOOT | Selected output drops from battery voltage to below 1.0 V.

### Coolant temperature to A/C

For A/C code 14 the ECM reads THW and sends a separate pulse signal from THWO to TW on the A/C amplifier. The two-wire engine thermistor has no direct connection to TW. EM0011U ECS 7, 10 · AC-FRO 2 · RM0010U RM0000018NR000X, RM0000018MZ000X, RM000000UCS008X, RM0000017FW001X.

From | signal | color | through | to

- Engine ECU E5-21 | THW | G-B | direct | Coolant temperature sensor E2-2
- Coolant temperature sensor E2-1 | E2 | BR | J17-D | Engine ECU E5-28
- Engine ECU E8-14 | THWO | Y-B | 3M-9 > 3N-16 | Front A/C amplifier A47-5

Measure at | condition | correct value

- ECM codes and coolant temperature | Ignition on, read the engine ECU first | Diagnose P0115, P0117 or P0118 before testing the A/C link.
- TW A47-5 to GND A47-12 | Connected, ignition on | Pulses
- THWO E8-14 to TW A47-5 | No engine coolant circuit codes, ignition off, isolate both ends | Check for an open or short through 3M-9 and 3N-16 before blaming the amplifier.

### Center cluster controls with navigation

The factory navigation system uses the white 24-way C28 panel connector for the lower controls. The A/C control assembly has its own A45, A46 and A47 connectors. DEFC is shared with the center differential lock switch. Confirm your equipment before following these terminals. EM0011U AC-FRO 1, 3, 7 · SBW 2 · CJB-RH inner 3 · RM0010U RM0000018NR000X, RM0000018NT000X, RM0000018T3000X.

From | signal | color | through | to

- Fuses, left side panel GAUGE1-10A | DEFC | R-L | 2D-19 > 4D-17 > 4C-5 | Integration control board C28-2
- Fuses, left side panel A/C-15A | IG | R-L | 2D-25 > 3N-21 > 3N-11 | Integration control board C28-8
- Ground IF IF | GND | W-B | 2E-18 > 3P-1 > 3N-7 | Integration control board C28-16
- Front A/C amplifier A45-38 | BLK | L | direct | Integration control board C28-5
- Front A/C amplifier A45-37 | STX | L-B | direct | Integration control board C28-6
- Front A/C amplifier A45-36 | CLK | L-R | direct | Integration control board C28-7
- Front A/C amplifier A45-35 | DPD | L-Y | direct | Integration control board C28-18
- Front A/C amplifier A45-34 | SWD | L-O | direct | Integration control board C28-19
- Integration control board C28-10 | TCOL | W-L | Ia3-7 > 4B-7 > 4A-8 > 3E-26 > 3E-21 | Body control unit B9-5
- Front A/C amplifier A47-3 | TC | W-L | 4A-17 > 4A-8 > 3E-26 > 3E-21 | Body control unit B9-5

Measure at | condition | correct value

- Control panel | Hold AUTO and R/F together while switching the ignition on | Indicators cycle four times at one-second intervals. The sensor check follows. OFF exits.
- C28-8 IG and C28-16 ground | Confirm the navigation panel connector against the indicator illustration | These are A8 and A16 in the panel inspection. Do not supply voltage to signal pins.
- C28-10 TCOL and A47-3 TC | Follow the two W-L leads to their junction at block No. 4 | Shared path to ACAN B9-5 at the body ECU

### Navigation display and speed signal

With factory navigation, the A/C control talks to the combination meter and gateway on the body network. The gateway links to the display over AVC-LAN. Follow the 24-way G4 wiring diagram here. The navigation terminal table gives different G4 numbers. Confirm connector and equipment before probing. The SPD pulse is separate. EM0011U AC-FRO 5 · MPX-BEA 18 · MPX-AVC 1 · CM 4 to 5 · RM0010U RM0000018NR000X, RM000001BUX000X.

From | signal | color | through | to

- Front A/C amplifier A45-19 | MPX+ | B → SB | 4A-10 > 4F-3 > IU1-9 | Combination meter C15-19 | Changes after IU1-9 → SB | B at A45-19 and through block No. 4 changes to SB at IU1-9 for C15-19.
- Combination meter C15-20 | MPD1 | SB → B | 2Q-66 > 2E-24 > 4C-12 > 4E-6 | Gateway ECU G4-3 | Changes after 2E-24 → B | SB from C15-20 to 2Q-66. The lead leaves 2E-24 as B through junction block No. 4 to G4-3.
- Front A/C amplifier A45-39 | MPX− | P-B | 4C-3 > 4E-4 | Gateway ECU G4-12
- Gateway ECU G4-6 | GTX+ | P-L | Ic2-5 | Multi-display M6-11
- Gateway ECU G4-21 | GTX− | P-B | Ic2-4 | Multi-display M6-12
- Combination meter C15-16 | SPD | SB → V | J14-B > 2Q-70 > 2D-30 | Front A/C amplifier A47-6 | Changes after 2D-30 → V | SB from C15-16 through J14 group B to 2Q-70. The branch leaves 2D-30 as V to A47-6.

Measure at | condition | correct value

- A47-6 SPD to A47-12 GND | Connected. Compare vehicle speed and the signal using safe workshop test equipment. | Pulses as the driveline turns
- MPX and AVC-LAN | Identify the 24-way G4 face and scan network faults first | Use the communication diagnostic chart. Never apply battery voltage or a test lamp to a data pin.
