# Fuel and vapor

An electric pump in the tank sends fuel through a filter to 8 injectors on the engine. A regulator holds the pressure, and the fuel that is not used flows back to the tank. A second system catches the fuel vapor of the tank, so that it does not go into the air.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

## Where the values come from

Sources and limits
2006 U.S. Land Cruiser built in 2005. The January 2006 change affects the EVAP plumbing and test method. Follow the early SFI article for a check-engine light. Its external leak branch uses 3.2 to 3.7 kPa. The scheduled line inspection in RM0000017S2001X §5 is a different test with its own hose setup and limits.
Fuel flow paths and hose bends are illustrative. Filter access and late pump housing observations come from IH8MUD filter reports and the 2006 to 07 pump discussion . Check the VIN against Toyota’s front pipe and return pipe listings.
The fuel injection catalog includes parts from earlier production. The U.S. 23250C catalog entry ends grommet 90480-13005 at the May 2005 change. The 2006 injector drawing shows one O-ring and one lower insulator per injector. IH8MUD owners of the related LX 470 report the same for 23209-50080. Confirm the injector number before using a multi-year kit. For the purge VSV the two component drawings and emissions table give 18 N·m. The intake table lists 7.5 N·m. Identify the exact valve and check current Toyota guidance if the mount differs.
The injector volume differs between Toyota’s metric range and its inch conversion. The return-pipe torque table confirms 7.5 N·m (66 in·lbf). For canister mounting the installation step gives 14.7 N·m, consistent with the printed 150 kgf·cm, while the summary says 14 N·m.
Fuel inspection and connection precautions · RM0000018R6000X, RM0000018R7000X, RM000001EXY000X, RM000001EXZ000X
Pump control, resistor and pump · RM000000T8X00CX, RM000000TMK006X, RM0000018RL000X, RM00000197E000X, RM0000018Y4000X
Injector, regulator and purge VSV · RM0000018RA000X, RM000001ACQ000X, RM0000018R9000X, RM0000018R8000X, RM0000018RC000X, RM0000018C4000X, RM0000017S8001X, RM0000019V4000X, RM0000019V6000X
Early EVAP layout and checks · RM0000018C0000X, RM0000018C1000X, RM0000017S2001X, RM000000YEQ00CX, RM0000017S3001X
Fuel trims and DTC chart · RM000000TV8008X, RM000000SXM005X
EVAP diagnostic branches · RM000000YE4004X, RM000000SWF00DX, RM000000YE6004X, RM000000SWH00AX, RM000000YE9004X, RM000000YER004X, RM000000T6X00DX

## Operation

**Starting**  
Starting needs a start request and the engine speed signal. The ECM energizes C/OPN. The F/PUMP relay coil is off. Its resting contacts supply the pump directly for high speed.

**Idle or light load**  
The ECM keeps C/OPN energized while it receives the speed signal. At light load the F/PUMP relay coil energizes, routing current through the resistor to reduce pump speed.

**High load**  
At high load the F/PUMP relay selects the direct feed again. The pump runs at high speed. Injector open time and the pressure regulator control delivery to the engine.

**Vapor is burned**  
Under suitable closed-loop conditions the ECM pulses the purge valve. The manifold draws vapor out of the canister. Replacement air enters through the filter and vent path. Flow depends on manifold pressure and the duty cycle.

**You fill the tank**  
With the engine stopped, incoming fuel displaces vapor. The refueling valve at the canister admits vapor from the tank. Charcoal holds hydrocarbons while air exits through the vent path. Stop at the first automatic nozzle shutoff.

**Leak monitor after shutdown**  
This is the vacuum phase of a multi-stage check. After a typical five-hour soak, the canister pump creates a small vacuum. The ECM compares the result with a 0.02 in reference orifice. A short hum can be normal. Hot coolant can delay the test.

**Just switched off**  
The pump stops but the line stays pressurized. After shutdown it must hold at least 147 kPa (21 psi) for five minutes. Always discharge pressure before separating a fuel fitting.

## Checks, limits and tables

Test the fuel pressure
Use “Measure the pressure” for the tool stack and leak checks. Compare readings in the units printed on your gauge. Toyota rounds the psi values. Recheck a borderline reading in kPa.
Pressure unit psi kPa
Pressure at idle 5 minutes after you stop
Checks and limits
Check | 2006 U.S. reference
Pump command, engine stopped, and idle | 265 to 304 kPa (38 to 44 psi)
Residual after shutdown | At least 147 kPa (21 psi) for five minutes
Tank pump, unplugged, terminals 4 and 5 | 0.2 to 3.0 Ω at 20 °C (68 °F)
Pump resistor, disconnected | 0.94 to 1.0 Ω at 20 °C (68 °F). Compensate for test lead resistance.
Injector, disconnected | 13.4 to 14.2 Ω at 20 °C (68 °F)
Injector volume, workshop fixture | Toyota prints 56 to 59 cm³ per 15 s but the in³ conversion and 15 cm³ spread conflict with that narrow range. Verify the current specification before accepting or rejecting injectors.
Injector leakage, same fixture | At most one drop in 12 minutes
Purge VSV, disconnected | 26 to 30 Ω between 1 and 2 at 20 °C (68 °F). Each terminal to body ground at least 10 MΩ.
EVAP automated check | Engine stopped. Fuel below 35 °C (95 °F) and tank below 90% full.
Key-off confirmation | Coolant and intake air 4.4 to 35 °C (40 to 95 °F), altitude below 2,400 m (8,000 ft). See the complete prerequisites.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Release the pressure

**A · 2006 U.S. Toyota reference**

RM0010U · Fuel pressure release and seat access

Use the connector at the tank. The filler cap vents the tank only. If the engine will not run or fuel is already leaking, stop and use qualified fuel-system service.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Fuel precautions step 1 and injector removal steps 1 to 2. Pump component plate 1 and pump installation steps 8 to 12 cover the floor. See both rear No. 1 seat procedures and hinge torque rows.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Work outdoors away from buildings, flames, sparks and hot tools. Have eye protection and a suitable fuel container ready. Secure the vehicle in P with the parking brake set. Do not run the engine with a fuel leak. · RM0000018R6000X Opening cautions and step 1 • fuel safety
2. Save codes, freeze-frame data and settings. Switch the ignition and lights off. Disconnect and isolate the negative battery cable, then wait at least 90 seconds for the SRS reserve power to discharge. · RM0000018R6000X Step 1(a) • battery and 90-second wait
3. If access is still needed, fold both second-row seatbacks, release the locks and swing the seats up and forward. Protect trim when prying off the leg covers. Support each seat, remove the four hinge-to-floor bolts and lift the assembly out with help. Protect the belts. · RM000001A8O000X Step 1(a to d) • LH seat. RH has the same sequence
4. If still installed, remove both rear door scuff plates, step plates (two screws each) and rear seat lock covers. Move the front and rear floor carpets clear. Remove both screws and lift the floor access cover without pulling the wiring. · RM00000197E000X Step 1(a to d) • see pump plate 1 for step-plate screws
5. With the lines still connected and the tank plate sealed, disconnect only the pump and sender electrical plug. Secure the loose lead. Leave every fuel fitting closed. · RM0000018R6000X Step 1(b) • pump connector only
6. Keep everyone clear and remove loose tools. With ignition off, reconnect the negative cable. Start and let the engine stall on its own, then switch off. Lean codes P0171 or P0174 can appear. If the engine will not start or run to a stall, stop and arrange professional pressure relief. · RM0000018R6000X Step 1(c to d) • stall and lean-code hint
7. After a few seconds, crank briefly to verify no restart. Turn the key fully off. Releasing it to ON can leave the starter cranking. If it starts, switch off and check which plug you disconnected. A pre-existing no-start does not confirm pressure release. · RM0000018R6000X Step 1(e) • cranking hold in owner’s manual p. 252
8. Loosen the filler cap slowly and allow tank pressure to dissipate completely. Keep your face away. Refit the cap before any pump test. · RM0000018R6000X Step 1(f) • cap handling in owner’s manual p. 31
9. With ignition off, reconnect the pump plug as Toyota specifies. Before opening any joint, isolate the negative battery cable again and wait at least 90 seconds. Do not crank or command the pump again until all fittings are secure. · RM0000018RB000X Steps 1(g) and 2 • re-isolate before opening lines
10. Proceed to the selected repair. Shield each connection with a clean cloth, loosen it slowly over a suitable container and cover open ports. Residual fuel can still spray. Keep the floor accessible until leak checks pass. · RM0000018R6000X Step 1 caution and step 2(a) • spray precautions
11. After repairs, follow the reconnection and leak checks for the job. If pressure was restored for diagnosis and there is no leak, repeat the discharge sequence before opening another fitting. Leave any initialization that involves driving until after leak checks and full reassembly. · RM0000018R7000X Step 1 • leak test. Repeat pressure release before opening
12. Once leak checks pass, secure the floor cover with both screws. Refit the carpets, lock covers, step plates (two screws each) and scuff plates. Fit both seats with four hinge-to-floor bolts each at 37 N·m (27 ft·lbf), then refit the leg covers. Check latches, folding and belts before driving. · RM0000018Y4000X Steps 8 to 12 • see pump plate 1 for hinge-to-floor torque

#### Scope and references

Checked the pump connector, 90-second wait, stall and restart check, tank venting and seat hinge torque. Removed the relay shortcut and separated electrical isolation from the controlled stall. Pump inspection 1(k) says remove during refit. The installation sequence explicitly reinstalls the hardware. The 37 N·m floor bolts differ from the horizontal seat hardware.

- RM0000018R6000X · Fuel System • Precaution
- RM0000018RB000X · Fuel Injector • Removal
- RM0000018Y5000X · Fuel Pump • Components
- RM00000197E000X · Fuel Pump • ON-Vehicle Inspection
- RM000001A8O000X · Rear NO. 1 Seat Assembly (for LH Side) • Removal
- RM000001A8M000X · Rear NO. 1 Seat Assembly (for LH Side) • Installation
- RM000001A8T000X · Rear NO. 1 Seat Assembly (for RH Side) • Removal
- RM000001A8R000X · Rear NO. 1 Seat Assembly (for RH Side) • Installation
- RM000001FZ6000X · Seat • Torque Specifications
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018UQ000X · Repair Instruction • Initialization
- RM000000WRO004X · SFI System • Cranking Holding Function Circuit
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018Y4000X · Fuel Pump • Installation

### Measure the pressure

**A · 2006 U.S. Toyota reference**

RM0010U · Fuel pump command and rail pressure

Use the specified gauge stack at the left delivery pipe. Do not open a connection with the pump energized or before a fresh pressure release.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Fuel system on-vehicle inspection §§1 to 2 and diagram 2(e). Injector installation §1(h) for the normal pipe mount.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Check battery voltage first. Toyota specifies above 12 V. Obtain the gauge and adapters listed in the article before disturbing the fuel system. · RM0000018R7000X Step 2(a) and (e) • battery and gauge kit
2. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Step 1(a to g) • pressure release
3. Switch off, isolate the negative battery cable again and wait at least 90 seconds. Wear eye protection, keep ignition sources away and capture residual fuel. Shield each joint with a clean cloth as you open it. · RM0000018R7000X Step 2(c) • 90-second wait in fuel precautions step 1(a)
4. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a) • V-bank cover only
5. Shield the left rail union and collect residual fuel. Separate the front crossover pipe from the left delivery pipe as shown in the inspection drawing. Avoid bending the pipe. Distinguish this union from the pulsation damper at the other end of the rail. · RM0000018R7000X Step 2(d) • LH front pipe union
6. Use SST 09268-45014, 09268-41190 and 90405-06167. Follow the stack in step 2(e). From the left rail upward, fit a new gasket, pipe eye, new gasket, gauge union, new gasket and adapter. Tighten the adapter to 39 N·m (29 ft·lbf). Secure the gauge clear of heat and moving parts. · RM0000018R7000X Step 2(e) and drawing • gauge adapter and three gaskets
7. Check all fuel joints, wiring and the filler cap. Clean up spilled fuel and ventilate before restoring power. Reconnect the negative battery cable with ignition off. Leave the engine off for the leak check. Finish initialization after the final repair, leak checks and reassembly. · RM0000018R7000X Step 2(f to g) • spill cleanup and reconnection
8. Connect a Toyota-capable tester to DLC3. Ignition ON, engine off. Command Active Test → Fuel Pump → SPD. Check for leaks and verify the damper screw rises. If it stays down, stop and follow inspection 1(b). For leaks, stop the pump and switch off immediately. Keep fittings closed and do not crank. Arrange professional pressure relief. · RM0000018R7000X Steps 1(a to b) and 2(h) • engine off
9. Read the gauge with the pump commanded on and the engine stopped. Expect 265 to 304 kPa (38 to 44 psi). Stop for a leak or abnormal pressure. High pressure points to regulation. For low pressure check hoses, joints, pump, filter and regulator. · RM0000018R7000X Step 2(i) • pump running, engine stopped
10. End the pump command, switch off and disconnect the tester. Only with a dry, secure gauge setup and the intake fully assembled, start the engine. At idle expect 265 to 304 kPa (38 to 44 psi). Never drive with the gauge attached. · RM0000018R7000X Step 2(j to l) • idle pressure
11. Stop the engine. Check that pressure remains at least 147 kPa (21 psi) for five minutes. If it falls, check the pump, regulator and injectors. Do not open the gauge yet. · RM0000018R7000X Step 2(m to n) • five-minute residual pressure
12. Leave the gauge sealed and secured. If leak-free, repeat “Release the pressure” through pump plug reconnection. Switch off, isolate the negative cable and wait at least 90 seconds. Shield the joint, collect fuel and remove the gauge and adapters carefully. · RM0000018R7000X Step 2(o to p) • discharge before removing gauge
13. Restore the normal pipe. Use two new gaskets per disturbed union, one on each side of the eye. Tighten each union bolt to 39 N·m (29 ft·lbf). If disturbed, the separate support bolt takes 7.5 N·m (66 in·lbf). · RM0000018R8000X Step 1(h) • normal crossover joints and support
14. Check all fuel joints, wiring and the filler cap. Clean up spilled fuel and ventilate before restoring power. Reconnect the negative battery cable with ignition off. Leave the engine off for the leak check. Finish initialization after the final repair, leak checks and reassembly. · RM0000018R7000X Steps 3 to 4 • reconnection and initialization
15. Connect a Toyota-capable tester to DLC3. Ignition ON, engine off. Command Active Test → Fuel Pump → SPD. Check for leaks and verify the damper screw rises. If it stays down, stop and follow inspection 1(b). For leaks, stop the pump and switch off immediately. Keep fittings closed and do not crank. Arrange professional pressure relief. · RM0000018R7000X Step 1(a to b) • pump command and final leak check
16. End the pump command and switch off. Disconnect the tester. After confirming no leaks, refit the floor trim and seats as in “Release the pressure”. · RM0000018R7000X Step 1(b)(2) • dry check only. Refit per Release the pressure
17. Refit the V-bank cover with its two bolts and two nuts at 7.5 N·m (66 in·lbf). Complete applicable initialization after reassembly. · RM0000017FJ001X Step 4(a) • V-bank cover only

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure

#### Scope and references

Verified tool stack, 39 N·m test fitting, battery threshold, engine-off and idle checks, residual pressure, new gaskets and post-service leak check. The calculator honors Toyota’s rounded unit limits.

- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018R6000X · Fuel System • Precaution
- RM0000018RA000X · Fuel Injector • Components
- RM0000018R8000X · Fuel Injector • Installation
- RM000001EXY000X · 2UZ-FE Fuel • Service Data
- RM000001EXZ000X · 2UZ-FE Fuel • Torque Specifications
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000018UQ000X · Repair Instruction • Initialization

### Replace the fuel pump

**A · 2006 U.S. Toyota reference**

RM0010U · Tank pump, sender and floor access

The 2006 design uses four latches, a new pump O-ring and a new plate gasket. Confirm the replacement housing, strainer and cushion before opening the tank.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Pump plates 1 to 3, removal steps 1 to 12 and installation steps 1 to 13. The engine cover operation is supplemental access for the engine-off pump test.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Step 1(a to g) • pump removal step 1 refers here
2. Switch off, isolate the negative battery cable again and wait at least 90 seconds. For access to the damper during the leak check, remove the two nuts and two bolts and lift off the V-bank cover. Leave the intake connected. Wear eye protection and shield each fuel joint with a clean cloth to catch spray. · RM0000018Y6000X Step 2 • cover access in timing oil valve removal 2(a)
3. If access is still needed, fold both second-row seatbacks, release the locks and swing the seats up and forward. Protect trim when prying off the leg covers. Support each seat, remove the four hinge-to-floor bolts and lift the assembly out with help. Protect the belts. · RM000001A8O000X Step 1(a to d) • LH seat. RH also uses four floor bolts
4. If still installed, remove both rear door scuff plates, step plates (two screws each) and rear seat lock covers. Move the front and rear floor carpets clear. Remove both screws and lift the floor access cover without pulling the wiring. · RM0000018Y6000X Steps 4 to 7 • see plate 1 for step-plate screws
5. Unplug the pump and sender at the plate again with the battery isolated. Clean around the plate, tube clips and connections without making sparks. Keep ignition sources away from the entire work area. · RM00000197E000X Step 1(e) • plug. Removal step 8(a) covers cleaning
6. Shield both fuel tube joints. Spread and withdraw the clips by hand. Pull the main and return tubes free without tools, bending or forcing the nylon. Catch all spills. Protect both ports with clean fuel-safe caps and cover the disconnected ends with clean bags. · RM0000018Y6000X Step 8(a to d) • clips, tubes and protection
7. Remove the eight set-plate bolts and lift the retaining plate evenly. Prevent dirt and hardware from entering the tank. · RM0000018Y6000X Step 9(a) • eight retaining bolts
8. Lift and angle the pump and sender assembly out without bending the float arm or damaging the strainer. Discard the suction plate gasket. Secure the tank opening against dirt and vapors. Work on the drained assembly in a safe service area. · RM0000018Y6000X Step 9(b to c) • strainer, sender arm and gasket
9. Remove the internal lead from the pump. Release the lower end from its bracket, disconnect the outlet hose and remove the rubber cushion. · RM0000018Y6000X Steps 10 and 11(a to c) • lead, hose and cushion
10. Release all four housing claws with the tip of a protected tool, following the removal drawing. Separate the pump, remove the old O-ring and detach the strainer. Compare the housing, hose stem and strainer with the replacement. · RM0000018Y6000X Steps 11(d to e) and 12 • pump housing and strainer
11. Fit the correct pump filter. Lightly wet a new pump O-ring with clean gasoline. Install it without twisting. Engage all four claws and check that the housing is fully seated. · RM0000018Y4000X Steps 1 and 2(a to b) • filter, O-ring and four claws
12. Refit the rubber cushion. Connect the outlet hose with its clips, seat the lower pump in the bracket and reconnect the internal lead. Ensure the float moves freely. · RM0000018Y4000X Steps 2(c to e) and 3 • pump and internal lead
13. Clean the seating faces. Fit a new plate gasket, then lower the assembly into the tank in its original orientation. Keep the seal flat and protect the float arm and filter. · RM0000018Y4000X Step 4(a to b) • gasket and sender
14. Fit the retaining plate and all eight bolts. Tighten to 3.5 N·m (31 in·lbf). · RM0000018Y4000X Step 4(c) • eight set-plate bolts
15. Check clean, undamaged tube connections. Seat both tubes on the correct ports and insert the clips until they click. Pull each clip and check both connections are locked. Reconnect the pump and sender plug. · RM0000018Y4000X Step 5(a to c) • clips. Pump inspection 1(h) covers the plug
16. Check all fuel joints, wiring and the filler cap. Clean up spilled fuel and ventilate before restoring power. Reconnect the negative battery cable with ignition off. Leave the engine off for the leak check. Finish initialization after the final repair, leak checks and reassembly. · RM0000018Y4000X Step 6 • reconnect before testing
17. Connect a Toyota-capable tester to DLC3. Ignition ON, engine off. Command Active Test → Fuel Pump → SPD. Check for leaks and verify the damper screw rises. If it stays down, stop and follow inspection 1(b). For leaks, stop the pump and switch off immediately. Keep fittings closed and do not crank. Arrange professional pressure relief. · RM0000018R7000X Step 1(a to b) • command pump with engine off
18. Leave the floor open. Check the tube joints and plate for leaks. Stop the test, switch off and disconnect the tester. If wet, keep fittings closed and get professional help. If dry, refit the V-bank cover. Tighten its two bolts and two nuts to 7.5 N·m (66 in·lbf). · RM0000018Y4000X Steps 7 to 8 • cover refit in timing oil valve installation 4(a)
19. Once leak checks pass, secure the floor cover with both screws. Refit the carpets, lock covers, step plates (two screws each) and scuff plates. Fit both seats with four hinge-to-floor bolts each at 37 N·m (27 ft·lbf), then refit the leg covers. Check latches, folding and belts before driving. · RM0000018Y4000X Steps 8 to 12 • floor and seats. See plate 1 for torque
20. Verify fuel level and complete applicable initialization. Start only after the intake is secure, the lines are dry and sealed and the floor is closed. Stop at once for fuel odor or leakage. · RM0000018Y4000X Step 13 • initialization. Sender and restart are final checks

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure
- [Fuel and vapor](fue.md) · Measure the pressure

#### Scope and references

Checked fuel-level sender protection, hand-released tube clips, set plate, pump hose and cushion, four latches and O-ring. IH8MUD corroborates the late housing. Used both seat procedures for 37 N·m at the floor. For damper visibility the cover comes off using timing oil valve removal step 2 and goes back on per installation step 4. Leave the intake connected. Defer driving-based initialization until after the leak checks and full refit.

- RM0000018Y6000X · Fuel Pump • Removal
- RM0000018Y4000X · Fuel Pump • Installation
- RM0000018R6000X · Fuel System • Precaution
- RM0000018Y5000X · Fuel Pump • Components
- RM00000197E000X · Fuel Pump • ON-Vehicle Inspection
- RM000001A8O000X · Rear NO. 1 Seat Assembly (for LH Side) • Removal
- RM000001A8M000X · Rear NO. 1 Seat Assembly (for LH Side) • Installation
- RM000001A8T000X · Rear NO. 1 Seat Assembly (for RH Side) • Removal
- RM000001A8R000X · Rear NO. 1 Seat Assembly (for RH Side) • Installation
- RM000001FZ6000X · Seat • Torque Specifications
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018UQ000X · Repair Instruction • Initialization
- [MUD-pump](<https://forum.ih8mud.com/threads/2006-2007-fuel-pump-denso-950-0210-instead-of-23220-50160.1100698/>) · IH8MUD • 2006 to 07 fuel pump housing and strainer
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation

### Replace the fuel filter

**D · General guidance only**

IH8MUD access · RM0010U fuel connection requirements

The bracket access comes from owner reports. Toyota gives the line nut torque and Type B connector method. Confirm the bracket torque and correct retainer by VIN before starting.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Fuel precautions 2(c), (h) to (j) and injector inspection 2(a), (c) identify the line and Type B fitting. IH8MUD supplies access and alignment only. Follow Toyota for pressure release and retainer replacement.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Locate the filter at the left inner fender. Compare inlet, outlet, bracket and connector. Obtain a matching Type B retainer and the bracket specification by VIN before removal. Stop if either is unavailable or the fittings differ. Use field reports for access only. · [MUD-filter](<https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/>) Post #2 • location only. Verify hardware by VIN
2. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018R6000X Step 1(a to g) • pressure release
3. Switch off, isolate the negative battery cable again and wait at least 90 seconds. For access to the damper during the leak check, remove the two nuts and two bolts and lift off the V-bank cover. Leave the intake connected. Wear eye protection and shield each fuel joint with a clean cloth to catch spray. · RM0000018R6000X Step 1(a) • cover access in timing oil valve removal 2(a)
4. Place a fuel-safe container and clean cloth beneath the fittings. Mark the direction of flow from the tank hard line through the filter to the engine hose. Clean both ends. · RM0000018R6000X Step 2(a) and (h)(1) • spillage and cleaning only
5. Hold the filter hex with a backup wrench. Loosen and fully unthread the inlet flare nut with a flare-nut wrench. Owners report 19 mm and 14 mm respectively. Verify fit. Stop for twisting or rounding. Keep the pipe supported and protect its open end. · [MUD-flare](<https://forum.ih8mud.com/threads/fuel-filter-change-fail.1117451/>) Post #15 • wrench sizes and counterhold only
6. At the Type B outlet, press the retainer tabs and pull the connector straight off by hand. Do not use tools on the fitting. Check the sealing surfaces and bag both ends. Never twist the nylon or reuse a retainer removed from the pipe. · RM0000018R6000X Step 2(h) and (j) • Type B disconnect and nylon tube
7. Support the filter while removing both bracket bolts. Withdraw the filter without bending the inlet tube or spilling fuel. The reported 10 mm head size gives no tightening specification. · [MUD-filter](<https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/>) Posts #2 to 3 • bracket access only. No torque specified
8. Position the filter in its original flow direction. Start the two bracket bolts loosely so the inlet lines up without force. Leave the bracket loose until the flare nut starts cleanly by hand. · [MUD-filter](<https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/>) Post #4 • fit and alignment only. Verify bracket torque
9. Lightly oil the flare nut with engine oil and start it squarely by hand. Tighten the bracket to its verified specification. Hold the filter against rotation. For the flare nut only, use 38 N·m (28 ft·lbf) directly or 34 N·m (25 ft·lbf) with SST 09023-12701 and a 30 cm torque wrench in the illustrated setup. · RM0000018R6000X Step 2(c)(1 to 2) and drawing • flare only
10. Inspect the outlet sealing surfaces. Fit the correct new retainer if removed, align and push the connector straight on by hand until it clicks. Tug to confirm. Do not bend the hose or disturb its protective sleeve. · RM0000018R6000X Step 2(i to j) • Type B retainer and pull check
11. Check all fuel joints, wiring and the filler cap. Clean up spilled fuel and ventilate before restoring power. Reconnect the negative battery cable with ignition off. Leave the engine off for the leak check. Finish initialization after the final repair, leak checks and reassembly. · RM0000018R7000X Step 2(f to g) • general cleanup and reconnection
12. Connect a Toyota-capable tester to DLC3. Ignition ON, engine off. Command Active Test → Fuel Pump → SPD. Check for leaks and verify the damper screw rises. If it stays down, stop and follow inspection 1(b). For leaks, stop the pump and switch off immediately. Keep fittings closed and do not crank. Arrange professional pressure relief. · RM0000018R7000X Step 1(a to b) • engine-off leak test
13. Check both filter ends. End the test, switch off and unplug the tester. If dry, refit the V-bank cover with two bolts and two nuts at 7.5 N·m (66 in·lbf). Restore the floor and seats. Verify intake connections before checking for leaks at idle. Stop at once for any leak or odor. · RM0000018R7000X Step 1(b)(2) • cover refit in timing oil valve installation 4(a)

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure
- [Fuel and vapor](fue.md) · Measure the pressure

#### Scope and references

No standalone 2006 U.S. filter replacement or bracket torque found. Distinguished flare nut and support bolts, Type B outlet and retainer, tool-dependent torque and leak check. Tool sizes are field reports. A removed pipe retainer cannot be transferred despite the field suggestion. For damper visibility the cover comes off using timing oil valve removal step 2 and goes back on per installation step 4. Leave the intake connected. Defer driving-based initialization until after the leak checks and full refit.

- RM0000018R6000X · Fuel System • Precaution
- RM0000018R9000X · Fuel Injector • Inspection
- RM000001EXZ000X · 2UZ-FE Fuel • Torque Specifications
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM0000018UQ000X · Repair Instruction • Initialization
- [MUD-filter](<https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/>) · IH8MUD • Fuel filter location and bracket access, posts 2 to 4
- [MUD-flare](<https://forum.ih8mud.com/threads/fuel-filter-change-fail.1117451/>) · IH8MUD • Post 15, wrench sizes and alignment only
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation

### Find a leak in the vapor system

**A · 2006 U.S. Toyota reference**

RM0010U · Pre-January 2006 EVAP system

For the 2005 build with the green-capped purge-line service port. Check the equipment and follow the early SFI tree. Stop for current Toyota guidance if a branch is missing.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Early EVAP System steps 1 to 3, 10, 13, 27 to 29, 37 and both monitor confirmations. The emission inspection step 5 line test has different conditions. For a missing diagnostic path, check the current Toyota procedure.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. If liquid fuel is present or the odor is strong, shut down and have the leak handled safely. Otherwise inspect the cap seal and filler neck, purge and vent hoses, canister and tank for damage. Do not clear trouble codes yet. · RM0000017S2001X Steps 1, 3 and 4 • visual checks only
2. Confirm this is the early 2006 layout with an EVAP service port on the purge line. A truck built from January 2006 may have no such port. If equipment differs, use the applicable Toyota diagram and procedure. · RM0000018C1000X EVAP diagram • pre-January 2006 service port
3. For SFI diagnosis with a Toyota-capable tester, turn ignition OFF for 10 seconds, ON, then OFF for another 10 seconds. Connect to DLC3, switch ON without starting and save current and pending codes, monitor status and freeze-frame data. · RM000000YEQ00CX Step 1(a to g) • current codes and freeze frame
4. P0455 points to a gross leak and P0456 to a very small leak. Multiple reference-orifice or pump codes need the diagnostic tree. A code identifies a test result and cannot select a replacement part by itself. · RM000000SWH00AX DTC summary • gross and very small leak
5. Use the automated check only with the engine stopped, tank below 90% full and fuel below 35 °C (95 °F). Clear DTCs after recording them. Run Enhanced OBD II → System Check → EVAP SYS CHECK → Auto Operation. Allow up to about 18 minutes. Read pending codes. · RM000000YEQ00CX Step 2(a to c) and notices • automatic check
6. If no code is pending, go to monitor confirmation. Otherwise follow the five-stage manual check. In the early article step 10 lists C for P0456 but only routes A and B. Stop for current Toyota guidance if the branch is missing. Run the next tests only when the branch calls for them. · RM000000YEQ00CX Steps 2 to 10 • step 10 lacks a destination for C
7. At step 13 check the cap and tighten it through a few clicks. For a separate test, use the correct adapter and a regulated EVAP tester. Apply 3.2 to 3.7 kPa, seal and wait two minutes. The cap must retain at least 2 kPa. Refit a loose cap. Replace a missing or defective cap to the OEM specification. · RM000000YEQ00CX Steps 13(a to e), 27 and 28 • cap-only test
8. At step 29 for external leaks, refit the cap. Engine off, use the specified SST to close the atmospheric-side hose of the canister pump module. Use a dedicated low-pressure EVAP tester at the green-capped service port. Never use shop air or pinch a rigid tube. · RM000000YEQ00CX Step 29(a to c) • early-model hose and test port
9. Apply 3.2 to 3.7 kPa at that port. Check EVAP lines and connections with soapy water and look for bubbles. Release test pressure safely before opening a joint. Repair leaks. Remove equipment and the clamp, then restore every connection and the port cap. · RM000000YEQ00CX Step 29(d to f) • external leak test
10. Follow the SFI branch for the specific code. For purge faults inspect the manifold hose and electrical controls as directed. With the purge valve unpowered, port E should block flow to F. Reconnect hoses and wiring after testing. · RM0000017S8001X Step 1(b)(1) • unpowered purge valve only
11. After repair record any codes, clear them and repeat Auto Operation under the same conditions. Check pending codes. Any returning fault needs further diagnosis. Monitor confirmation is separate. · RM000000YEQ00CX Step 37(a to c) • repeat automatic check
12. For key-off confirmation, drive safely for at least ten minutes. The tank must be below 90%, altitude below 2,400 m (8,000 ft), and both coolant and intake air must meet the 4.4 to 35 °C (40 to 95 °F) window at the monitor. Altitude matters in mountain country. · RM000000YEQ00CX Confirmation driving pattern 1(a) • key-off conditions
13. Park securely outdoors. Idle at least five minutes, switch off and leave the key off for ten hours. Then connect the tester and check Monitor Status with ignition ON. If incomplete, verify conditions and repeat. Read stored and pending codes. · RM000000YEQ00CX Confirmation driving pattern 1(b to c) • ten-hour wait
14. For P0441, wait for key-off COMPL and meet purge confirmation 2(a). With the engine off, remove and refit the cap. Warm coolant above 75 °C (167 °F). Raise speed to 3,000 rpm once, then idle with A/C on for one minute. Switch off. Use 2(c) to check status and recheck codes. · RM000000YEQ00CX Confirmation driving pattern 2(a to c) • P0441 purge flow

#### Scope and references

Used pre-January articles. Corrected P2419/P2420, specified tester-only branch, fuel level, temperature, standalone cap and whole-system tests. Removed the older one-minute tank test and distinguished the routine emission inspection. In the early EVAP System manual check, step 10 result C for P0456 lacks a printed destination. Step 11 lists P043F and P2401. No continuation has been inferred.

- RM000000YEQ00CX · SFI System • EVAP System
- RM000000SWH00AX · SFI System • P0455,P0456
- RM000000SWF00DX · SFI System • P0441
- RM0000017S2001X · Emission Control System • ON-Vehicle Inspection
- RM0000018C0000X · Emission Control System • Parts Location
- RM0000018C1000X · Emission Control System • System Diagram
- RM0000017S8001X · Vacuum Switching Valve • Inspection
- RM000000SXM005X · SFI System • Diagnostic Trouble Code Chart

### Remove the injectors

**A · 2006 U.S. Toyota reference**

RM0010U · Injectors and delivery pipes

Use eight new O-rings and eight new lower insulators. Check rotation before tightening. Confirm the purge VSV mount and specification against current Toyota information. Test for leaks before starting.

> If fuel is leaking, do not crank, restart or use the normal pressure-release procedure. Stop and get professional help. Fuel can spray after shutdown. Keep all ignition sources away, work in a safe ventilated area and wear eye protection. Release pressure before opening the system and check for leaks before starting. Never work under a truck supported only by a jack.

Injector components plate 2 and installation steps 1 to 6. The return pipe takes 7.5 N·m (66 in·lbf). The 13 in·lbf conversion in step 2 conflicts with the fuel torque table. Confirm the purge VSV bolt before tightening.

**Fuel and vapor**  
Keep sparks, flames and hot tools away. Work with ventilation and eye protection. If fuel leaks, stop the pump test and switch off. Do not start or crank the engine. Keep fittings closed, move away and arrange professional pressure relief and repair. Use the normal pressure-release procedure only on a leak-free vehicle. Shield joints and capture residual fuel. RM0000018R6000X · RM0000018R7000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

1. Save codes and freeze-frame data. Follow “Release the pressure” in Fuel and vapor through the no-restart check, tank vent and pump plug reconnection. Leave the floor accessible. Keep all lines closed. Stop if the engine cannot run to a stall. · RM0000018RB000X Step 1(a to g) • pressure release
2. Switch off, isolate the negative battery cable again and wait at least 90 seconds. Wear eye protection, keep ignition sources away and capture residual fuel. Shield each joint with a clean cloth as you open it. · RM0000018RB000X Step 2 and initial cautions • battery and spray
3. Remove the two nuts and two bolts. Lift off the V-bank cover. · RM0000017FM001X Step 2(a) • V-bank cover only
4. Label and disconnect the three hoses at the intake connector. Remove both mounting bolts and loosen both clamps. Lift the assembly clear and protect the openings from debris. · RM0000017FM001X Step 3(a to c) • intake connector only
5. Place an absorbent cloth beneath the left delivery pipe. Loosen the pulsation damper slowly and shield the fitting. Remove the damper, upper gasket, main hose eye and lower gasket. Discard both gaskets and protect open connections. · RM0000018RB000X Step 5(a) • damper and gaskets
6. Disconnect the crankcase ventilation hose from the PCV valve on the left head cover. Leave the valve installed. · RM0000018RB000X Step 6(a) • ventilation hose
7. Unplug the purge VSV, mark and disconnect the canister purge hose, then remove the single mounting bolt. Move the valve aside without straining the attached hose. · RM0000018RB000X Step 7(a to c) • purge line and valve
8. Release the wiring clamps at the No. 1 engine hanger and harness bracket and both clamps at the right rail. Label the eight injector plugs before disconnecting them. · RM0000018RB000X Step 8(a to b) • harness clamps
9. At the upper end of the hose to the frame, take off the return pipe clamp. Clean the joint. Disconnect by hand. If stuck, pinch the connector and work the pipe gently in and out. Keep tools off. Check the sealing faces and bag both ends. · RM0000018RB000X Step 9(a to e) • return connector
10. Mark and disconnect the small vacuum sensing hose at the regulator. Shield the fuel joint and catch residual fuel. Release the spring clip on the short return hose. Remove all three pipe bolts and free the hose from the regulator. Move the pipe aside. Keep the regulator bolted to the right rail. · RM0000018RB000X Step 9(f) • regulator hose details in regulator removal 4(a to b)
11. Shield the unions. Remove the front pipe support bolt and both union bolts. Remove the front pipe and discard the four gaskets. Cap the openings. · RM0000018RB000X Step 10(a) • front crossover
12. Unplug all eight injectors. Support both rails as you remove their four mounting nuts, two per side. Keep side pressure off the injectors. · RM0000018RB000X Step 10(b to c) • plugs and pipe nuts
13. Lift each rail with its four injectors, keeping the regulator on the right rail. Keep the four spacers and account for the eight lower insulators. Retain the injectors until safely over a clean work surface. Cover every opening. · RM0000018RB000X Step 10(d) • retain injectors during removal
14. Identify the injector before separating it. Plate 2 shows one O-ring and one lower insulator per injector. For 23209-50080, leave out the earlier 90480-13005 upper grommet even if supplied in a multi-year kit. Confirm any different injector by VIN and installed markings. · RM0000018RA000X Plate 2 • seal stack. See U.S. 23250C for the grommet cutoff
15. Remove the injectors without side load. Discard old seals. Use one new lower insulator and one new O-ring per injector. Lightly wet the O-ring and its contact area in the delivery pipe with clean gasoline. Keep engine oil, gear oil and brake fluid off these seals. · RM0000018R8000X Step 1(a to b) • seal handling in fuel precautions 2(d to e)
16. Turn each injector gently back and forth while pushing it squarely into its pipe. Keep all eight connectors facing outward. If an O-ring catches, stop, remove it and start with a new one. · RM0000018R8000X Step 1(c to d) • seating and orientation
17. Remove the opening covers. Account for four spacers and the same eight new lower insulators at the manifold seats. Check that none are doubled. Lower both rails squarely with their injectors and regulator. Start all four nuts and leave them loose. · RM0000018R8000X Step 1(e to g) • four spacers, eight lower insulators
18. Install the front pipe with four new gaskets, one on each side of each union. Tighten both union bolts to 39 N·m (29 ft·lbf) and the support bolt to 7.5 N·m (66 in·lbf). · RM0000018R8000X Step 1(h) • new gaskets and both torques
19. Check every injector rotates freely. Binding requires a new O-ring and correct seating. With all connectors outward, tighten the four rail nuts to 21 N·m (15 ft·lbf) and reconnect all eight injectors. · RM0000018R8000X Step 1(i to l) • free rotation before tightening
20. Seat the short return hose on the regulator and refit its spring clip. Seat the return pipe with its three bolts at 7.5 N·m (66 in·lbf) per the fuel torque table. Reconnect the marked vacuum sensing hose at the regulator. Verify both hoses are secure and free of kinks. · RM000001EXZ000X Return pipe to manifold row • injector installation 2(a to b)
21. Check the upper return joint for dirt or damage. Align the pipe with the connector and push straight in until it clicks. If tight, use a trace of fresh engine oil on the pipe tip. Tug to verify, then install the pipe clamp. · RM0000018R8000X Step 2(c to g) • connector and clamp
22. Attach both right-rail harness clamps. Secure the harness at the engine hanger and its bracket. Check that no leads are trapped. · RM0000018R8000X Step 3(a to b) • harness retention
23. Stop before tightening the No. 1 purge VSV manifold bolt. Both component drawings and the emissions table show 18 N·m. The intake table says 7.5 N·m. Installation step 1(a) gives no value. Verify the mount and current Toyota setting by VIN before proceeding. After fastening, restore the hoses and connector. · RM0000018C4000X Plate 2 • check against conflicting intake torque table
24. Seat the crankcase ventilation hose fully on the left PCV valve and restore the clamp. · RM0000018R8000X Step 5(a) • ventilation hose
25. Install the main hose eye on the left rail between two new gaskets. Start the pulsation damper by hand. Tighten to 39 N·m (29 ft·lbf) directly or 33 N·m (24 ft·lbf) with SST 09612-24014 and a 30 cm torque wrench as illustrated. Use only one setting. · RM0000018R8000X Step 6(a to c) • damper, gaskets and adapter
26. Remove the opening covers. Seat the intake connector, tighten both clamp bolts and both mounting bolts to 5.0 N·m (44 in·lbf), then reconnect all three hoses. · RM0000017FJ001X Step 3(a to b) • intake connector and both clamp bolts
27. Check that all three intake hoses, both clamps and both mounts are secure. Keep the V-bank cover off for the damper and joint checks. Refit it after the engine-off leak test. Never start with the intake open or loose. · RM0000018RC000X Steps 2 to 3 • leak check before cover refit for visibility
28. Check all fuel joints, wiring and the filler cap. Clean up spilled fuel and ventilate before restoring power. Reconnect the negative battery cable with ignition off. Leave the engine off for the leak check. Finish initialization after the final repair, leak checks and reassembly. · RM0000018R8000X Steps 9 to 10 • reconnection and initialization
29. Connect a Toyota-capable tester to DLC3. Ignition ON, engine off. Command Active Test → Fuel Pump → SPD. Check for leaks and verify the damper screw rises. If it stays down, stop and follow inspection 1(b). For leaks, stop the pump and switch off immediately. Keep fittings closed and do not crank. Arrange professional pressure relief. · RM0000018R7000X Step 1(a to b) • engine-off pump and leak test
30. Check both rails, injectors, front pipe, damper and returns. End the test, switch off and remove the tester. If dry, fit the V-bank cover with two bolts and two nuts at 7.5 N·m (66 in·lbf). Restore the floor and seats. Verify the intake before starting. Stop at once for odor or leaks. · RM0000017FJ001X Step 4(a) • cover refit after the separate leak check

#### Related repairs

- [Fuel and vapor](fue.md) · Release the pressure
- [Fuel and vapor](fue.md) · Measure the pressure

#### Scope and references

Verified four spacers, eight seals and insulators, connector orientation, crossover before final rail torque, regulator return connection, tool-dependent damper torque and post-service leak check. The return-pipe N·m value matches the torque table despite the step’s inch-pound typo. Regulator remains on the right rail for injector service. Disconnect and restore its sensing line. Purge No. 1, illustrated with 91511-B0812, has 18 N·m in both plates and the emission table, 7.5 N·m in the intake table. Keep the intake secure and leave the cover off through the engine-off leak check for visibility. The cover goes on after that check, as in regulator installation steps 2 to 3.

- RM0000018RB000X · Fuel Injector • Removal
- RM0000018R8000X · Fuel Injector • Installation
- RM0000018RA000X · Fuel Injector • Components
- RM0000018R6000X · Fuel System • Precaution
- RM0000018R7000X · Fuel System • ON-Vehicle Inspection
- RM000001EXZ000X · 2UZ-FE Fuel • Torque Specifications
- RM0000017FM001X · Camshaft Timing OIL Control Valve Assembly • Removal
- RM0000017FJ001X · Camshaft Timing OIL Control Valve Assembly • Installation
- RM0000018C4000X · Vacuum Switching Valve • Components
- RM0000017S7001X · Vacuum Switching Valve • Installation
- RM0000019V4000X · 2UZ-FE Emission Control • Torque Specifications
- RM0000019V6000X · 2UZ-FE Intake • Torque Specifications
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000018RE000X · Fuel Pressure Regulator • Removal
- RM0000018RC000X · Fuel Pressure Regulator • Installation
- [US-23250C](<https://www.toylex.org/Parts_Number_Translation_Results.php?catalog=US&catalog_code=791450&model_code=UZJ100L-GNAEKA&sysopt=&compl_code=002&pnc=23250C&>) · U.S. 23250C • Upper grommet production break
- [US-1708-V4](<https://msk1.japancars.ru/index.php?area=US&blk_id=1708&cat=791450&pn=2586050160&route=catalog%2Ftoyota>) · U.S. 1708 • Plate 174462A, No. 1 purge valve mounting bolt

## Symptoms

### The engine cranks but will not start

1. Save DTCs and freeze-frame data. Rule out leakage before any test.
2. Use a Toyota-capable tester to command the pump and verify pressure safely. The key alone does not prove pump operation.
3. Check ECM power, C/OPN, F/PUMP, supply and ground using the 2006 circuit. Check for a speed signal during cranking.
4. If pressure is correct, check ignition and injection. Do not run an exposed spark test near gasoline.

### Warm restarts are slow

1. Use the residual pressure check. If pressure falls, check the pump, pressure regulator and injector sealing.
2. Inspect the regulator vacuum line. Liquid fuel is cause to stop. Avoid direct vapor exposure.

### Power falls under load

1. Read fuel trims and misfire counts. Check for intake leaks, a restricted filter and both pump speed paths.
2. Have load testing performed with a safe service setup. Never bring a fuel gauge line into the cabin.

### There is a fuel smell

1. Do not start or drive. Avoid electrical switches, keep everyone clear and seek assistance for any leak or pooled fuel.
2. Once safe, inspect the cap, tank, lines, filter, damper, rails and evaporative system.

### There is a brief hum several hours after parking

1. The key-off EVAP monitor can run after about five hours. If coolant remains too warm, it can retry after seven or nine and a half hours. Check codes for a persistent or abnormal noise.

### The check engine light came on after refueling

1. Check the cap, neck and seal and read codes before clearing. Stop at the first automatic nozzle shutoff.
2. For a leak code use the EVAP procedure matched to the 2005 build.

## Trouble codes

- **P0171** · Bank 1 (left) lean correction limit. Check unmetered air, pressure, injectors and A/F feedback. Compare both banks.
- **P0172** · Bank 1 (left) rich correction limit. Check metered airflow, pressure, injector leakage and A/F feedback. Compare both banks.
- **P0174** · Bank 2 (right) lean correction limit. Check unmetered air, pressure, injectors and A/F feedback. Compare both banks.
- **P0175** · Bank 2 (right) rich correction limit. Check metered airflow, pressure, injector leakage and A/F feedback. Compare both banks.
- **P0230** · Fuel pump relay primary circuit. Check F/PUMP, its wiring and ECM command. For a no-start use the fuel pump control circuit first.
- **P0441** · Unexpected purge flow. Check for a sticking purge VSV, wiring faults and blocked or leaking hoses.
- **P0455** · Gross EVAP leak. Start with the filler cap and leak test.
- **P0456** · Very small EVAP leak. Inspect the cap seal, neck, hoses and system connections.
- **P043E** · Low flow through the reference orifice. Check for obstruction and other module codes.
- **P043F** · Excessive reference-orifice flow. Check the canister pump module and associated codes.
- **P0450** · EVAP pressure signal fluctuates abnormally. Check module and circuit.
- **P0451** · EVAP pressure sensor range or performance. Check for a noisy or fixed signal.
- **P0452** · Canister pressure sensor signal low. Check the circuit.
- **P0453** · Canister pressure sensor signal high. Check the circuit.
- **P2401** · Leak detection pump appears stuck off. Check supply, control and pump module.
- **P2402** · Leak detection pump appears stuck on. Check wiring and module.
- **P2419** · Vent valve appears stuck closed (ON). Check reference pressure and the control circuit.
- **P2420** · Vent valve appears stuck open (OFF). Check vent control and module.
- **P2610** · Engine-off timer performance. Check ECM power and other DTCs first.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Fuel pump and its relays

FC closes C/OPN for cranking and running. The F/PUMP contact selects direct power at start and the F14 resistor at light load. F12 includes the sender. Keep vapors away from sparks, isolate power before unplugging and use the fuel procedure before opening any line. EM0011U ECS 2 to 3, 5 to 6 · GP 1 · RM0010U RM000000SXP005X, RM000000T8X00CX, RM000000TMK006X, RM0000017RW001X, RM0000017GD001X, RM00000197E000X, RM0000018RL000X.

From | signal | color | through | to

- EFI relay 1 | +B | B-Y | direct | C/OPN relay 5
- Fuses, right side panel IGN | - | B-R | 3B-22 | C/OPN relay 2
- Engine ECU E9-10 | FC | B-W | 5C-4 > 5D-13 | C/OPN relay 1
- C/OPN relay 3 | - | R-L | direct | Fuel pump relay 3
- C/OPN relay 3 | - | R-L | direct | Fuel pump relay 2
- Engine ECU E7-30 | FPR | G-W | If1-13 > 6D-10 > 6C-7 > 5C-1 > 5D-16 | Fuel pump relay 1
- Fuel pump relay 5 | - | L-B | direct | Pump resistor F14-1
- Fuel pump relay 4 | - | B | IA2-9 > BB1-2 | Fuel pump F12-4
- Pump resistor F14-2 | - | B | IA2-9 > BB1-2 | Fuel pump F12-4
- Fuel pump F12-5 | - | W-B | BB1-8 > 2K-33 | Ground IF IF
- Fuel pump F12-5 | - | W-B | BB1-8 | Ground BJ BJ | GP sheets 1, 3 and 4 show this shared floor ground and the branch to IF. ECS sheet 3 labels IF.

Measure at | condition | correct value

- FC E9-10 to E1 E7-1 | Connected, ignition on, engine stopped | 9 to 14 V
- FPR E7-30 to E1 E7-1 | P0230 check, starting signal on then off | 9 to 14 V with STA on, 0 to 3 V with STA off
- Pump F12-4 to F12-5 | Pump unplugged, component side at 20 °C (68 °F) | 0.2 to 3.0 Ω
- F14-1 to F14-2 | Resistor unplugged at 20 °C, compensate for lead resistance | 0.94 to 1.0 Ω
- C/OPN pins 3 to 5 | Relay removed, isolated and unpowered | At least 10 kΩ
- F/PUMP contacts 3 to 4 then 3 to 5 | Relay removed, isolated and unpowered | Below 1 Ω for 3 to 4 and at least 10 kΩ for 3 to 5. The states reverse when energized.

### Fuel level sender and meter

Visual trace only, key off. Keep the fuel system closed. F12 serves the pump at 4 and 5 and the sender at 1 through 3. Do not power, ground or bridge these pins. The EM0011U CM 2 connector letters place the sender on D (C15). RM0010U RM000001A4U000X lists C13-2 instead of C15-2 and C13-12 instead of C15-12. RM000001ACC000X also calls for battery connections including C15-16, the SPD output in CM 4. Obtain corrected Toyota test instructions and identify the fitted meter before any electrical test.

From | signal | color | through | to

- Combination meter C15-4 | - | SB → Y-B | 2Q-63 > 2K-19 > BB1-5 | Fuel level sender F12-2 | Changes after 2K-19 → Y-B | Y-B runs through BB1-5 to the upper middle terminal in F12. Compare EM0011U CM 2 with the terminal conflict described above.
- Combination meter C15-6 | - | SB → Y-R | 2Q-62 > 2K-21 > BB1-1 | Fuel level sender F12-1 | Changes after 2K-21 → Y-R | The wiper of the sender reaches C15-6 through BB1-1. The colors identify harness segments. The arrow does not indicate current flow.
- Combination meter C15-2 | - | SB → Y-G | 2Q-61 > 2K-13 > BB1-6 | Fuel level sender F12-3 | Changes after 2K-13 → Y-G | The diagram places F12-3 on C15-2. The terminal table reads C13-2. Check a corrected Toyota wiring publication before testing.

Measure at | condition | correct value

- Identify the connector | Ignition off. Leave all connectors seated | C15 is the white 20-way nearest the center stack. Confirm the stamped codes and numbered mating face.
- Sender inspection article | RM000001ANP000X | The supply voltage is missing. The half-mark figure in mm disagrees with its inch equivalent. Do not infer either value.

### Injectors, left bank

IG2 supplies injector terminal 1 for cylinders 1, 3, 5 and 7. The ECM pulses terminal 2 low. Use E01 at E5-7 as the voltage reference. Fuel trim codes have other possible causes. Check for leaks and follow the fuel trim chart before condemning an injector. EM0011U ECS 1, 6 to 7 · RM0010U RM000000SXP005X, RM000000TV8008X, RM000001ACQ000X.

From | signal | color | through | to

- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 1 I9-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 3 I11-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 5 I13-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 7 I15-1
- Engine ECU E7-2 | #10 | Y | direct | Injector 1 I9-2
- Engine ECU E7-4 | #30 | L | direct | Injector 3 I11-2
- Engine ECU E7-6 | #50 | G | direct | Injector 5 I13-2
- Engine ECU E5-3 | #70 | W | direct | Injector 7 I15-2

Measure at | condition | correct value

- E7-2, E7-4, E7-6, E5-3 to E5-7 E01 | Ignition ON | 9 to 14 V
- E7-2, E7-4, E7-6, E5-3 to E5-7 E01 | Idling, ECM waveform 1 | Pulses
- Injector 1 to 2 | Injector unplugged at 20 °C (68 °F) | 13.4 to 14.2 Ω

### Injectors, right bank

IG2 supplies injector terminal 1 for cylinders 2, 4, 6 and 8. The ECM pulses terminal 2 low. Use E01 at E5-7 as the voltage reference. Fuel trim codes have other possible causes. Check for leaks and follow the fuel trim chart before condemning an injector. EM0011U ECS 1, 6 to 7 · RM0010U RM000000SXP005X, RM000000TV8008X, RM000001ACQ000X.

From | signal | color | through | to

- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 2 I10-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 4 I12-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 6 I14-1
- Ignition switch I18-6 | IG2 | B-R | J4-A > Ia4-7 > IN2-12 | Injector 8 I16-1
- Engine ECU E7-3 | #20 | B | direct | Injector 2 I10-2
- Engine ECU E7-5 | #40 | R | direct | Injector 4 I12-2
- Engine ECU E7-7 | #60 | R-L | direct | Injector 6 I14-2
- Engine ECU E5-2 | #80 | B-W | direct | Injector 8 I16-2

Measure at | condition | correct value

- E7-3, E7-5, E7-7, E5-2 to E5-7 E01 | Ignition ON | 9 to 14 V
- E7-3, E7-5, E7-7, E5-2 to E5-7 E01 | Idling, ECM waveform 1 | Pulses
- Injector 1 to 2 | Injector unplugged at 20 °C (68 °F) | 13.4 to 14.2 Ω

### Purge valve

On this 2005 production truck the EFI No. 2 branch feeds V4-2. The ECM pulses PRG low at V4-1. Keep purge, ACIS and the air injection valves distinct. They share a feed but have separate controls. EM0011U ECS 4, 6 · RM0010U RM000000SXP005X, RM000000SWF00DX, RM000000YEQ00CX, RM0000017S8001X.

From | signal | color | through | to

- Fuses, left side panel EFI2 | - | SB → B-Y | 2Q-45 > IX2-1 | Purge valve V4-2 | Changes after IX2-1 → B-Y | SB from 2Q-45 changes to B-Y at IX2-1 for the valve.
- Engine ECU E5-34 | PRG | L-B | direct | Purge valve V4-1

Measure at | condition | correct value

- E5-34 PRG to E7-1 E1 | Ignition ON | 9 to 14 V
- E5-34 PRG to E7-1 E1 | Idling during purge, ECM waveform 13 | Pulses
- V4-1 to V4-2 | Purge VSV unplugged, 20 °C (68 °F) | 26 to 30 Ω
- V4-1 or V4-2 to body | VSV unplugged, isolated circuit | At least 10 MΩ
- V4-1 to E5-34 | Power off, both ends disconnected | Below 1 Ω end to end and at least 10 kΩ to body ground

### Canister pump module

The canister unit combines the vent valve, leak pump and pressure sensor. The valve uses the EFI No. 2 branch. The sensor shares VC and E2. The ECM can run the monitor 5 hours after key-off, delayed to 7 or 9½ hours by coolant temperature. Isolate the circuit before service. EM0011U ECS 4 to 7 · RM0010U RM000000SXP005X, RM000000YE4004X, RM000000YE6004X, RM000000SWH00AX, RM000000YE9004X, RM000000YER004X, RM000000YEQ00CX.

From | signal | color | through | to

- Fuses, left side panel EFI2 | +B | B-Y | 2K-16 > BD3-1 | Canister pump module L5-9
- Engine ECU E9-5 | VPMP | L | ID4-10 > BD3-20 | Canister pump module L5-8
- Engine ECU E9-6 | MPMP | B-R | ID4-11 > BD3-21 | Canister pump module L5-1
- Engine ECU E9-22 | PPMP | L-B | ID4-12 > BD3-22 | Canister pump module L5-3
- Engine ECU E5-23 | VC | L-R | J17-A > IN2-3 > Id1-1 > ID4-13 > BD3-23 | Canister pump module L5-4
- Engine ECU E5-28 | E2 | BR | J17-D > IN2-1 > Id1-2 > ID4-14 > BD3-24 | Canister pump module L5-2
- Ground BJ BJ | GND | W-B | J22-E > BD3-12 | Canister pump module L5-6
- Ground BM BM | GND | W-B | J22-E > BD3-12 | Canister pump module L5-6 | GP sheet 4 shows BJ and BM on the shared ground at J22 group E.

Measure at | condition | correct value

- E9-5 VPMP to E7-1 E1 | Ignition ON | 9 to 14 V
- E9-6 MPMP to E7-1 E1 | Leak detection pump OFF | 0 to 3 V
- E9-6 MPMP to E7-1 E1 | Leak detection pump ON | 9 to 14 V
- E9-22 PPMP to E5-28 E2 | Ignition ON | 3.0 to 3.6 V
- E5-23 VC to E5-28 E2 | Ignition ON | 4.5 to 5.5 V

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
