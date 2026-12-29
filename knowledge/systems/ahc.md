# AHC height control

AHC (active height control) lifts and lowers the truck with fluid. At each wheel, a spring and the fluid carry the weight together. Gas in four globes makes the fluid springy, so the globes set how soft the ride is.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

## Where the values come from

Sources and limits
2006 U.S. NCF275U , pp. 90 to 111, covers AHC operation. The charge table uses pp. 100, 101 and 103. The diagram uses examples from pp. 108 to 111.
Use the 2006 owner’s manual OM60B63U , pp. 158 to 166, for speed, loading and safety limits. The service inspection may specify a different test speed.
2006 U.S. RM0010U gives the procedures. Open Sources & precautions in each repair for links. Use the article illustrations to identify the fittings.
For symptoms, codes and switch checks see RM000001CTJ000X, RM000001CTG000X, RM000001CU3000X and RM000001DW8002X. Test-mode codes require the complete input test before diagnosis.
IH8MUD owner reports include a change of about 14 marks with new globes. Use Toyota’s seven-mark inspection limit. A mark count cannot predict remaining life.
The component positions and fluid paths are estimates. Hose and tube names use the U.S. parts listing , the 2006 left-hand-drive European EPC plate 480651M and owner follow-up on the accumulator tubes . Verify current replacements by VIN and both endpoints.
AHC was optional. This guide assumes the height and damping switches in front of the shifter.

## Operation

**Drive straight**  
The leveling valves are closed, so the fluid stays in the globes and shock absorbers. The gate valves are open, so the left and right sides share pressure. The pump is off.

**Turn**  
The gate valves close. Fluid cannot move from the outer side to the inner side, so the body leans less. The leveling valves stay closed.

**Raise to Hi**  
Below about 25 km/h (16 mph), a charged accumulator can help the pump raise all four corners together. When stored fluid runs out, the axles rise in turn. Above that speed or with too little stored pressure, only the pump supplies fluid. In high range, select Hi below about 30 km/h (19 mph).

**Refill accumulator**  
After a raise, the leveling valves close and hold the height. The pump keeps running and fills the accumulator for the next raise.

**Lower to Lo**  
The pump is off and the accumulator is closed. The leveling valves open, and the weight of the truck pushes fluid back to the reservoir. The level rises. Select Lo only when stopped. During lowering, the controller can pause the rear if it drops too quickly.

## Checks, limits and tables

Pressure in the globes and the reservoir
Compare the gas space at Lo, N and Hi. Move the slider to explore why a truck can hold its height yet ride harshly.
Gas remaining in each globe 100%
Illustrative calculation at N with constant temperature and equal gas loss. It uses absolute pressure for the gas law and displays gauge pressure. The front example uses 5.7 MPa and the rear 4.95 MPa, the midpoint of the direct-gauge range. Lo and Hi illustrate the direction of change only.
More about the pressures
What sets the pressure
The steel springs and hydraulic cylinders share the load. A higher body or a weaker spring shifts more of that load to the hydraulic system.
The fluid compresses the nitrogen behind a diaphragm. At fixed height and load, less nitrogen means a smaller gas space and a stiffer ride, even at the expected fluid pressure.
What the reservoir shows
The level normally falls from Lo to Hi as fluid moves into the suspension. Low gas charge can reduce that change. Check both axle pressures first. The reservoir cannot measure the remaining charge of any one globe.
Gas charge when new, with no fluid pressure
Unit | Volume | MPa | psi
Front globe | 400 cc | 2.26 | 327
Rear globe | 500 cc | 2.65 | 384
Accumulator | 945 cc | 5.9 | 853
Pump attenuator | 2 cc | 1.96 | 284
Check your truck
Use a tester that can read both AHC cylinder estimates. Record existing codes. The test below uses scan data only. The direct hydraulic gauge uses different limits.
Use level ground, parking brake applied, transmission in P, tires correctly inflated, tank full, no cargo or occupants. Work in the open. Keep everyone clear of the vehicle during each height change. Shut all doors and the tailgate. Confirm AHC is enabled.
Connect the tester at DLC3. With the engine running, establish N, select Lo, then return to N. Stop the engine and read the front value. Restart, confirm N and check the reservoir level with the engine running. Stop the engine.
For the rear , disconnect the AHC fluid temperature sensor at the pump with the ignition off. Restart, cycle N to Lo to N again, stop the engine and read the rear value. Reconnect the sensor with the ignition off. Record and resolve any codes, clearing those caused by the test. Restart, select Lo then N and confirm all four corners rise together.
Proceed only when both readings meet the inspection limits. With the engine running, select Lo and note the reservoir graduation. Select Hi. Wait 30 seconds after the Hi lamp stops blinking and stays on, then record the graduation. Count up from the same reference for both readings.
For frequent height changes, wait a minute between selections to protect the pump. Return to N and check for leaks. Use the fill band at N, unloaded and running, at about 20 °C.
Pressure unit MPa psi
Front pressure
Rear pressure
Reservoir mark at Lo
Reservoir mark at Hi
RM0010U, RM000001DW8002X steps 1 and 7 to 10, RM000001DUI000X step 1 and RM000001DWA000X step 3. Toyota’s tester estimates run about 1.2 MPa above line pressure. The direct gauge limits are front 5.7 ± 0.3 MPa and rear 4.4 to 5.5 MPa. Use the MPa limits for borderline results. The psi display converts from MPa.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Release the pressure

**A · 2006 U.S. Toyota reference**

RM0010U · Damping actuator and height control accumulator drains

Choose the branch for the component being serviced. Opening one bleeder cannot make every circuit safe. Gas stays charged when hydraulic pressure is released.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Use the component removal article for your job. The pump and attenuator each refer to the accumulator drain. Use the suspension fluid article for bleeding afterward.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

#### Front left · Front right · Rear left · Rear right

1. Identify the unit in Toyota’s removal article. Choose either the corner drain or the central accumulator drain below. Opening one plug leaves pressure elsewhere. The damping actuators are on the frame rails, away from the wheels. · RM000001FX3000X Height control accumulator and damping actuator, separate bleeder plugs
2. On firm level ground chock the wheels. Switch AHC off, stop the engine and prevent restart. Wait for all movement to stop. Support the frame securely before reaching underneath. Keep clear of pinch points and wear eye protection. AHC OFF leaves the fluid pressurized. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, turning AHC off before jacking
3. Corner branch for the shock or damping actuator. Lift the cap, leaving its tether attached. Secure a drain hose to the nipple and lead it to a container. Crack the plug carefully. Fluid can jet out and the body can drop suddenly. Do not remove the plug. · RM000001DUH000X Step 1(a), actuator bleeder and sudden lowering caution
4. When pressure has fallen and flow ends, tighten this actuator bleeder to 8.3 N·m, remove the hose and refit the cap. If no fluid comes out or the plug is damaged, stop. A blockage can trap pressure. For corner service skip the central drain. · RM000001DUH000X Step 1(b), drain completion and actuator plug
5. Central branch for pump, attenuator or height control accumulator removal. With the frame supported and power off, lift the central cap and secure a hose and container. Open the plug carefully without removing it. After pressure falls and flow stops, tighten to 6.9 N·m. Remove the hose and refit the cap. · RM000001DU1000X Step 1(a to b), accumulator bleeder
6. If the accumulator bleeder will not drain, stop and seek specialist service. Never loosen a pipe to test for pressure. Removing the central accumulator also requires the actuator removal sequence with its own drain. Gas stays pressurized inside the components. · RM000001DU1000X Steps 1 to 2, accumulator drain and separate actuator removal
7. Continue only with the matching removal article. After refitting, fill before starting, bleed the AHC system, verify the running level at N and check for leaks before returning to service. · RM000001DW9001X Steps 1 to 2, refill and bleed

#### Scope and references

Separated the selected corner and central accumulator, which have different bleeders. Verified each component’s drain and plug torque. Accumulator removal also requires actuator removal.

- RM000001DUH000X · Damping Force Control Actuator • Removal
- RM000001DU1000X · Height Control Accumulator • Removal
- RM000001DU9000X · Active Height Control Pump AND Motor • Removal
- RM000001DU5000X · Pump Attenuator • Removal
- RM000001ADW000X · Front Shock Absorber • Removal
- RM000001AEI000X · Rear Shock Absorber • Removal
- RM000001DUG000X · Damping Force Control Actuator • Components
- RM000001DU0000X · Height Control Accumulator • Components
- RM000001FX3000X · Suspension Control • Torque Specifications
- RM000001DW9001X · Suspension Fluid • Bleeding
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-HCA](<https://forum.ih8mud.com/threads/removal-of-height-control-accumulator.1243255/>) · IH8MUD • Accumulator pipes and field corrections
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Replace a globe

**A · 2006 U.S. Toyota reference**

RM0010U · Gas chamber and damping actuator

Each globe contains pressurized nitrogen. Use a properly equipped shop. The Toyota tool and specified wrench geometry are essential to the 25 N·m setting.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Use the damping actuator components plate for the ring order and the second replacement illustration for the wrench setup. The gas chamber and central height control accumulator are different assemblies.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Front left · Front right · Rear left · Rear right

1. Verify both neutral pressures first. Test unloaded with a full fuel tank, engine running and everyone clear. Record the reservoir at Lo, then 30 seconds after Hi stays lit. A valid drop below seven graduations calls for all four gas chambers. Front and rear differ. · RM000001DUI000X Step 1(a to d), conditions and 30-second Hi delay
2. Chock the wheels on level ground. Switch AHC off, stop the engine and prevent restart. Wait for motion to end. Support the frame on stands and stay out of the drop path. Use eye protection and a catch container. · RM000001DUH000X Step 1(a), sudden lowering caution
3. Lift the cap, secure a hose to the actuator bleeder and slowly loosen it. Expect high pressure and sudden lowering. Once pressure falls and draining ends, tighten to 8.3 N·m, remove the hose and refit the cap. If flow is blocked or pressure is uncertain, stop. · RM000001DUH000X Step 1(a to b), actuator drain
4. Remove the two guard bolts and the actuator cover. · RM000001DUH000X Step 2(a), cover
5. Unplug the electrical connector and identify the inlet tube and the outlet hose to the shock. Keep both clean. · RM000001DUH000X Step 3, actuator connector
6. Disconnect the two lines at the actuator and protect their openings from dirt. The hose flange at the shock can stay assembled. · RM000001DUH000X Step 4(a), two lines
7. Support the unit and remove one nut and two bolts. Take the actuator and globe to the bench as one assembly. · RM000001DUH000X Step 4(b), actuator mounting
8. Secure the actuator in a vise as shown. Use SST 09922-10010 to remove the globe. The nitrogen side remains charged. Keep away from heat and do not open or puncture the shell. · RM000001DUE000X Step 1(a to b), vise and special tool
9. Discard the old seals. Fit a new backup ring toward the globe shoulder and a new O-ring toward the actuator. Check for factory-installed seals first. Protect the O-ring from cuts and coat it with suspension fluid AHC. · RM000001DUE000X Steps 1(c) and 2(a to b), two new seals
10. Install the globe with SST 09922-10010 in the direction shown in the replacement article. With the specified 345 mm torque wrench, set 25 N·m. The parts plate lists 90 N·m at the joint. Never apply that setting through this SST. Stop if the setup differs. · RM000001DUE000X Step 2(c), SST direction and 345 mm wrench
11. Refit the assembly with its nut and two bolts. Tighten to 29 N·m. · RM000001DUH000X Step 4(b), mounting torque on refit
12. Reconnect the inlet tube at 15 N·m and the outlet hose to the shock at 44 N·m, both at the actuator. Ensure both seat correctly and reconnect the electrical plug. · RM000001DUH000X Steps 3 and 4(a), inlet and outlet torques
13. Reinstall the guard with its two bolts at 28 N·m. Repeat for each required corner with its own pressure drain. · RM000001DUH000X Steps 1 and 2(a), drain and cover torque
14. Once all lines are secured, fill the reservoir with suspension fluid AHC before starting. Complete Bleed the system. Check for leakage, normal travel and the running level at N before driving. · RM000001DUD000X Installation hint, refill, bleed and leak check

#### Related repairs

- [AHC height control](ahc.md) · Release the pressure
- [AHC height control](ahc.md) · Bleed the system

#### Scope and references

Replaced the older special-tool setting with 25 N·m for SST 09922-10010 and the illustrated 345 mm wrench. The parts plate and torque table distinguish the bare joint at 90 N·m. Confirmed both new seals, four-chamber replacement on a failed valid test and the bleed.

- RM000001DUI000X · Damping Force Control Actuator • ON-Vehicle Inspection
- RM000001DUG000X · Damping Force Control Actuator • Components
- RM000001DUH000X · Damping Force Control Actuator • Removal
- RM000001DUE000X · Damping Force Control Actuator • Replacement
- RM000001DUD000X · Damping Force Control Actuator • Installation
- RM000001FX3000X · Suspension Control • Torque Specifications
- RM000001DW9001X · Suspension Fluid • Bleeding
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- [EPC-AHC](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/height_control_auto_leveler.html>) · U.S. parts listing • Height control hardware
- [MUD-globes](<https://forum.ih8mud.com/threads/replacing-ahc-globes-accumulators.716383/page-25>) · IH8MUD • Gas chamber tooling and torque comparison, p. 25
- [MUD-AHC-seal](<https://forum.ih8mud.com/threads/the-abcs-of-ahc-how-to-measure-flush-and-adjust-all-in-one-place.1211999/page-22>) · IH8MUD • AHC seal order and photographs, p. 22
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Bleed the system

**A · 2006 U.S. Toyota reference**

RM0010U · Suspension fluid, bleeding and final level

Only use Toyota suspension fluid AHC. Keep everyone clear during each height cycle. Fit a hose and support the frame against a sudden drop before opening a bleeder.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Use the first inspection illustration for the standard level band. Capacity is a reference for the system, never a measured top-up.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Front left · Front right

1. Secure the truck unloaded on level ground. Keep everyone clear of the suspension. With the engine stopped, fill the reservoir with Toyota suspension fluid AHC 08886-01805 before startup. Never run the pump dry. · RM000001DW9001X Step 1(a), fluid and no-start notice
2. With the truck back on its wheels, all doors and tailgate closed and AHC enabled, start the engine and select N. Wait for adjustment to finish and the pump to stop. · RM000001DW9001X Opening notice and step 2(a to b), select N
3. Only if an empty reservoir or pump removal has allowed air in and operation fails after filling, use the Toyota tester raise-front or raise-rear active test for about 10 seconds per the bleed article. Keep clear of sudden motion. Stop if control fails to recover. · RM000001DW9001X Step 2(a), notice for air in the pump
4. At N with the pump stopped, disable height control and stop the engine. Secure the frame against a sudden drop. Wear eye protection. At the selected front actuator, lift the cap and secure a hose and catch container. Leave the central accumulator bleeder closed. · RM000001DW9001X Step 2(b to c), stop engine and connect hose
5. Keep clear of the drop path. Loosen the plug carefully without removing it. When the aerated fluid has discharged, tighten to 8.3 N·m. Remove the hose and refit the cap. Keep the reservoir supplied. · RM000001DW9001X Step 2(d to e), lowering caution and plug torque
6. With the engine still stopped and the frame secured, repeat at the rear actuator on the same side. Use the same hose precautions and 8.3 N·m closing torque. Remove the hose and refit the cap. · RM000001DW9001X Step 2(f), repeat at the rear
7. Replenish the reservoir. Restore the vehicle to its wheels safely before each restart. Enable AHC, return to N and wait for the pump to stop. With height control disabled and engine off, secure the frame again and bleed front then rear on the other side. Alternate sides until clear. · RM000001DW9001X Step 2(g), alternate sides
8. Close all bleeders and secure the caps. With everyone clear, return the vehicle to level ground. Start the engine, enable AHC and select N, unloaded. Near 20 °C check the reservoir against Toyota’s standard band with the engine still running. · RM000001DW8002X Step 1(a to b), running level and reservoir diagram
9. Inspect connections for leakage without touching a pressurized line. Check height response and warning lamps. Resolve any leak, fault, low level or abnormal movement before driving. · RM000001DW8002X Steps 2 and 11(a), height response and leak check

#### Scope and references

Verified fill before startup, the limited active-test recovery case, engine-off front then rear bleed on alternating sides, 8.3 N·m plugs, and running, unloaded, N level check at 20 °C.

- RM000001DW9001X · Suspension Fluid • Bleeding
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- RM000001FZ2000X · Suspension Control • Lubricant
- RM000001DUG000X · Damping Force Control Actuator • Components
- RM000001FX3000X · Suspension Control • Torque Specifications
- RM000001CU2000X · Active Height Control Suspension • DTC Check / Clear
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U

### Adjust the front pressure

**A · 2006 U.S. Toyota reference**

RM0010U · Neutral pressure and height sensor setup

This method uses AHC scan data. Use 6.4 to 7.4 MPa for front inspection and 6.6 to 7.2 MPa after adjustment. The gauge at a bleeder has a different specification.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Height sensor adjustment step 3 has inconsistent first pressure and inch conversions. Use the metric end target and confirm any borderline result in current Toyota service information before changing preload. RM000001DWA000X mentions the rear lower arm twice. Removal RM000001DUL000X step 2(c) and the component diagram identify the upper arm as the rear sensor attachment. Use the lower arm front bolt as height datum D.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Use a shop with an AHC-capable tester. Work level, with correct tire pressures, full fuel, no cargo or occupants and engine compartment at 10 to 50 °C. Note equipment changes over 15 kg. Connect at DLC3 and save fault codes before adjustment. · RM000001DWA000X Step 3, setup notice and DLC3
2. Close the doors and tailgate, ensure AHC is enabled, clear the vehicle and run the engine. Select Lo then N. Allow the body to settle. Disable automatic movement, switch off the ignition and secure the vehicle before touching any link or adjuster. · RM000001DWA000X Step 1(a to b), Lo to N
3. Use the height diagram. Subtract the front lower arm front bolt center height from spindle center height. Nominal A minus B is 82.7 mm. Rear axle center minus the rear lower control arm front bolt center is 71.2 mm. Use the same ground plane throughout. · RM000001DWA000X Step 1(c), A to D measuring points
4. Compare tester sensor data to the signed height error. For example, 85.0 mm front corresponds to −2.3 mm on the tester. Allow ±5 mm from the expected value. Correct sensor errors before changing preload. · RM000001DWA000X Step 1(d)(1), signed reading example
5. If needed, adjust the link at the slotted attachment as illustrated and tighten its nut to 5.6 N·m. Use the front upper arms and LH rear upper arm. Toyota’s removal step 2(c) and its drawing identify the rear upper arm. Both adjustment passages say rear lower arm in error. Its front bolt is the D height datum. Verify the bracket on the vehicle before loosening. · RM000001DUL000X Steps 1(c) and 2(c), upper-arm links and mounting nuts
6. If the slot cannot give enough correction, use the adjustable threaded link where fitted. Clockwise raises and counterclockwise lowers in Toyota’s view. Tighten both locknuts to 5.4 N·m, then coat the threads with Toyota or Three Bond 1324 adhesive or equivalent. Recheck neutral height. · RM000001DWA000X Step 1(d)(4 to 6), threaded link and adhesive
7. Set N again, then turn the ignition off. With the truck secured, check left and right heights. Correct any difference to under 10 mm using the torsion bar arms. Balance changes side to side as shown. The bars store energy. Never remove the loaded adjusting bolts. · RM000001DWA000X Step 3(a to c), use the metric side difference
8. Keep everyone clear. Restore normal controls and run the engine through N to Lo to N. Stop the engine and read the front cylinder estimate. Inspection range is 6.4 to 7.4 MPa. A line gauge uses a different procedure and range. · RM000001DW8002X Step 7(a to e), tester inspection range
9. If adjustment is required, work only with ignition off and the truck secured. Tighten both bolts equally to lower front pressure or loosen equally to raise it. A turn on each changes pressure by about 0.2 MPa. Make small changes and remeasure. · RM000001DWA000X Step 3(f), ignition-off adjustment and direction
10. Repeat the N to Lo to N cycle and engine-off reading after each correction. The adjustment target is 6.9 ± 0.3 MPa on the tester. Confirm side-to-side difference is still under 10 mm. If the setting cannot be reached, diagnose before proceeding. · RM000001DWA000X Step 3(c to f), final tester target after adjustment
11. Return to level ground, restart and select N. Check fluid level with engine running and vehicle unloaded. Verify height response, no leaks or faults, rear pressure by the separate rear test and front alignment. · RM000001DW8002X Steps 1 to 2, 7(f to g), 9 and 11, final checks

#### Scope and references

Used inspection step 7 and the final target in adjustment step 3. Its first line says 6.5 ± 0.5 MPa beside 70 ± 5 kgf/cm², a unit conflict. The dedicated inspection lists 6.9 ± 0.5. Corrected the height sign, condition, threaded-link nuts and sealer. Verified 10 mm by the parallel gauge method.

- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- RM000001DWA000X · Height Control Sensor • Adjustment
- RM000001DUK000X · Height Control Sensor • Components
- RM000001DUL000X · Height Control Sensor • Removal
- RM000001DUJ000X · Height Control Sensor • Installation
- RM000004NU4000X · Suspension Control • SSM
- RM000001ADP000X · Front Wheel Alignment • Adjustment
- RM000001DUI000X · Damping Force Control Actuator • ON-Vehicle Inspection
- RM000001CTJ000X · Active Height Control Suspension • Problem Symptoms Table
- RM000001CU2000X · Active Height Control Suspension • DTC Check / Clear
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-AHC-tank](<https://forum.ih8mud.com/threads/ahc-actual-height-pressures-lc100.1197187/>) · IH8MUD • Observed reservoir changes

### Replace a front shock absorber

**A · 2006 U.S. Toyota reference**

RM0010U · Front AHC shock, cushions, seals and bleeding

Drain the selected damping actuator before removing the wheel. The apron is a removable shield. Leave the welded front apron in place.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Suspension • Front shock absorber. See the component plate for retainers and non-reusable items. Follow the separate press article for an eye bush only.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Front left · Front right

1. Confirm the truck has hydraulic AHC. On firm level ground, unload and chock it. With everyone clear select N, let it settle, switch height control OFF and stop the engine. Prevent restart. Wait for all movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
2. If using a shop jack, follow Toyota’s chock, parking brake and selector instructions. Secure the frame on stands at the specified points before touching the hydraulics. The body can drop suddenly. Keep clear of all pinch points. Wear eye protection and use a drain hose and catch container. · RM000001ADW000X Step 1(a), sudden lowering caution
3. Lift the cap from this corner’s damping actuator bleeder, leaving the tether attached. Secure the hose and slowly loosen the plug without removing it. Keep out of the fluid stream. The central accumulator can remain charged. · RM000001ADW000X Step 1(a), actuator hose and plug
4. After the pressure falls and fluid stops draining, torque the bleeder to 8.3 N·m (73 in·lbf). Remove the hose and refit the cap. Stop if the plug is blocked or pressure release is uncertain. Never loosen a line to test it. · RM000001ADW000X Step 1(b), closing torque
5. With the frame secure, remove the wheel on the repair side. · RM000001ADW000X Step 2, front wheel
6. Remove the clips securing the splash apron at the shock opening. Note their positions. Replace missing or damaged clips. Toyota’s illustration shows a removable cover here. Leave the welded fender apron in place. · RM000001ADV000X Component plate, clipped front fender apron
7. Move the inner wheelhouse shields clear as needed for access. Keep the upper arm, height link and brake hose free. Support the lower arm separately without taking weight off the frame stands. · RM000001ADW000X Steps 3 to 4(a), apron and lower arm access
8. Support the front shock and the lower arm. Hold the lower bolt head and remove its nut. Leave the arm pivots, torsion bar and stabilizer link installed. · RM000001ADW000X Step 4(a), lower nut
9. Withdraw the through-bolt and washer. Free the lower eye from the arm while keeping the shock supported. Ease the support only enough to take the load off the bolt. · RM000001ADW000X Step 4(a), lower bolt and eye
10. Clean the upper fitting. Only after the corner is drained, remove the two flange bolts and lift the pressure hose off the stem. Keep the other end attached at the actuator. Support the hose without straining or twisting it. · RM000001ADW000X Step 4(b), pressure hose
11. Remove and discard the O-ring and backup ring from the hose end without scratching the gland. Cap both openings to keep out dirt. Keep steering, brake and other fluids away from AHC components. · RM000001ADW000X Step 4(c), discard both seals
12. Support the shock. Hold the cushion as shown in the removal figure, then remove the top nut. · RM000001ADW000X Step 4(d), cushion counterhold
13. Lift off the upper cushion and retainer. Record the tab and dish orientation. The model groups the retainer with its cushion. · RM000001ADV000X Component plate, upper cushion and retainer
14. Lower the shock clear of its mount with the lower cushion and retainer still on the stem. Do not let the suspension drop. · RM000001ADW000X Step 4(d to e), withdraw the shock
15. Remove the lower cushion and retainer. Check the rubber, seats, rod and eye. On the bench, compress and extend the rod. Replace the shock for abnormal resistance or noise. Use qualified disposal for removed components. · RM000001ADU000X Step 1(a), resistance and noise
16. If the replacement shock comes with its bush installed, skip both press operations. For a separate bush replacement, support the eye as shown in Toyota’s front bush illustration. Press the old bush out using SST 09710-14013 (09710-00061), 09710-28012 (09710-07031) and 09950-70010 (09951-07100). · RM000001DT1000X Step 1(a), optional bushing removal SSTs
17. For a separate bush replacement only, use the installation arrangement of the same press tools to seat a NEW bush. Check that it is straight and the eye is undamaged. Keep press loads off the shock rod. · RM000001DT1000X Step 2(a), new bushing and press setup
18. Fit the lower retainer and cushion to the stem below the tower. Support the shock in the mount without trapping the rubber. · RM000001ADV000X Component plate, lower cushion and retainer
19. Locate the upper retainer and cushion over the mount, respecting the tab and flats. Hold the cushion and tighten the stem nut to 78 N·m. · RM000001ADW000X Step 4(d), counterhold and stem nut torque
20. Remove the protective caps and verify clean sealing faces. Fit a fresh O-ring above a fresh backup ring inside the pressure hose end. Check for seals already fitted. Keep the rings untwisted and free of cuts. · RM000001ADV000X Component plate, new pressure hose seals
21. Seat the hose flange squarely without pinching the seals. Start both bolts, then tighten to 18 N·m (13 ft·lbf). Verify the hose is clear through suspension travel. · RM000001ADW000X Step 4(b), two hose bolts and torque
22. Align the lower eye with the arm and seat the through-bolt with its washer. Keep the height link and brake hose clear. Match the removed hardware and confirm any factory thread treatment. · RM000001ADV000X Component plate, lower eye and through-bolt
23. Fit the lower nut. Counterhold the bolt and tighten the nut to 135 N·m. Verify the eye is seated. Release the extra arm support carefully. · RM000001ADW000X Step 4(a), lower mounting torque
24. Refit the splash shields in their original positions. Reinstall all retainers. Verify clearance to the shock hose and moving parts. · RM000001ADW000X Step 3, refit the apron in reverse order
25. Install the wheel and snug the nuts in a star. Lower safely, secure the vehicle and tighten in a star to 131 N·m (97 ft·lbf). With the engine still stopped, fill the AHC reservoir with Toyota suspension fluid AHC 08886-01805 before startup. Keep the pump supplied throughout bleeding. · RM000001ADW000X Step 2, wheel torque
26. With the truck on its wheels, doors closed and people clear, complete Bleed the system. Wait for the pump to stop at N before each shutdown. Secure the frame again before opening any actuator bleeder. Verify the running level at normal temperature, unloaded at N. · RM000001DW9001X Steps 1 to 2, fill before starting and bleed
27. Clear the vehicle and restore normal AHC operation. Inspect all opened connections for leaks without touching a pressurized line. Recheck hose routing, ride height, running level, warning lamps and all fasteners. Resolve any fault before driving. · RM000001ADT000X Installation hint, bleed and leak check

#### Related repairs

- [AHC height control](ahc.md) · Release the pressure
- [AHC height control](ahc.md) · Bleed the system

#### Scope and references

Checked pressure release before wheel removal, cushion counterhold, new hose seal pair, flange tightening, separate bushing press tools, fill before startup, air removal and leak inspection. The lower eye takes 135 N·m and the top stem 78 N·m.

- RM000001ADV000X · Front Shock Absorber • Components
- RM000001ADW000X · Front Shock Absorber • Removal
- RM000001ADU000X · Front Shock Absorber • Inspection
- RM000001DT1000X · Front Shock Absorber • Replacement
- RM000001ADT000X · Front Shock Absorber • Installation
- RM000001EH4000X · Suspension • Torque Specifications
- RM000001DW9001X · Suspension Fluid • Bleeding
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [EPC-front-shock](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/front_spring_shock_absorber.html>) · U.S. parts listing • Front shock absorber and cushions
- [MUD-AHC-hose](<https://forum.ih8mud.com/threads/info-on-experience-with-replacing-o-rings-and-back-up-rings-for-ahc-shocks-and-globes.1179774/>) · IH8MUD • Shock port seal location and photographs
- [MUD-AHC-front](<https://forum.ih8mud.com/threads/successful-ahc-refresh-my-experience-and-quick-writeup.1279980/>) · IH8MUD • Front shock eye and cushion identification
- [MUD-AHC-shocks](<https://forum.ih8mud.com/threads/front-ahc-shock-replacement-procedure.1291669/>) · IH8MUD • Front shock, height control and loss of pump prime
- [EPC-apron-seals](<https://parts.americantoyota.com/v/2006/toyota/land-cruiser/body--fenders>) · American Toyota • 2006 front wheelhouse seals and retaining clip
- [EPC-apron](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/body/front_fender_apron_dash_panel.html>) · U.S. parts listing • Fender apron and frame seals
- [MUD-apron](<https://forum.ih8mud.com/threads/driver-wheel-well-splash-guard.1213998/>) · IH8MUD • Driver wheel well splash seal and photos
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Replace a rear shock absorber

**A · 2006 U.S. Toyota reference**

RM0010U · Rear AHC shock, cushions, seals and bleeding

Support the axle independently after draining the corner and removing the wheel. Fit a new upper nut and lower bolt. Torque the lower bolt only after stabilizing the suspension.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Suspension • Rear shock absorber. See the component plate for retainers and non-reusable items. Follow the separate press article for an eye bush only.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Rear left · Rear right

1. Confirm the truck has hydraulic AHC. On firm level ground, unload and chock it. With everyone clear select N, let it settle, switch height control OFF and stop the engine. Prevent restart. Wait for all movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
2. If using a shop jack, follow Toyota’s chock, parking brake and selector instructions. Secure the frame on stands at the specified points before touching the hydraulics. The body can drop suddenly. Keep clear of all pinch points. Wear eye protection and use a drain hose and catch container. · RM000001AEI000X Step 1(a), sudden lowering caution
3. Lift the cap from this corner’s damping actuator bleeder, leaving the tether attached. Secure the hose and slowly loosen the plug without removing it. Keep out of the fluid stream. The central accumulator can remain charged. · RM000001AEI000X Step 1(a), actuator hose and plug
4. After the pressure falls and fluid stops draining, torque the bleeder to 8.3 N·m (73 in·lbf). Remove the hose and refit the cap. Stop if the plug is blocked or pressure release is uncertain. Never loosen a line to test it. · RM000001AEI000X Step 1(b), closing torque
5. With the frame secure, remove the wheel on the repair side. · RM000001AEI000X Step 2, rear wheel
6. Use a separate jack to support the rear axle housing while the frame stays on stands. Control axle travel. Protect the left rear height sensor link, brake hoses and ABS leads from overextension. · RM000001AEI000X Step 3, rear axle support
7. Support the shock, remove the lower bolt and washer and slip the eye off the axle pin. Discard the bolt. Leave the adjacent suspension link bolt in place. The 150 N·m label on the drawing applies to the link. · RM000001AEI000X Step 4(a), discard the shock bolt
8. Clean the upper fitting. Only after the corner is drained, remove the two flange bolts and lift the pressure hose off the stem. Keep the other end attached at the actuator. Support the hose without straining or twisting it. · RM000001AEI000X Step 4(b), pressure hose
9. Remove and discard the O-ring and backup ring from the hose end without scratching the gland. Cap both openings to keep out dirt. Keep steering, brake and other fluids away from AHC components. · RM000001AEI000X Step 4(c), replace both seals
10. Support the shock. Hold the cushion as shown in the removal figure, then remove the top nut. Discard the rear nut. · RM000001AEH000X Component plate, non-reusable stem nut
11. Lift off the upper cushion and retainer. Record the tab and dish orientation. The model groups the retainer with its cushion. · RM000001AEH000X Component plate, upper cushion and retainer
12. Lower the shock clear of its mount with the lower cushion and retainers still on the stem. Do not let the suspension drop. · RM000001AEI000X Step 4(d to e), withdraw the shock
13. Remove the lower cushion and both lower retainers. Check the rubber, seats, rod and eye. On the bench, compress and extend the rod. Replace the shock for abnormal resistance or noise. Use qualified disposal for removed components. · RM000001AEG000X Step 1(a), resistance and noise
14. If the replacement shock comes with its bush installed, skip both press operations. For a separate bush replacement, support the eye as shown in Toyota’s rear bush illustration. Press the old bush out using SST 09710-14013 (09710-00061), 09710-28012 (09710-07031) and 09950-70010 (09951-07100). · RM000001AEF000X Step 1(a), optional bushing removal SSTs
15. For a separate bush replacement only, use the installation arrangement of the same press tools to seat a NEW bush. Check that it is straight and the eye is undamaged. Keep press loads off the shock rod. · RM000001AEF000X Step 2(a), new bushing and press setup
16. Below the frame mount, fit the lower retainer, cushion and second retainer on the stem in the illustrated order. Support the shock in the mount without trapping the rubber. · RM000001AEH000X Component plate, lower cushion between two retainers
17. Locate the upper retainer and cushion over the mount, respecting the tab and flats. Hold the cushion and tighten a new stem nut to 68 N·m. · RM000001AEH000X Component plate, new upper nut and torque
18. Remove the protective caps and verify clean sealing faces. Fit a fresh O-ring above a fresh backup ring inside the pressure hose end. Check for seals already fitted. Keep the rings untwisted and free of cuts. · RM000001AEH000X Component plate, new pressure hose seals
19. Seat the hose flange squarely without pinching the seals. Start both bolts, then tighten to 18 N·m (13 ft·lbf). Verify the hose is clear through suspension travel. · RM000001AEI000X Step 4(b), two hose bolts and torque
20. Guide the eye onto the axle mounting pin. Adjust the axle support for alignment. Start a NEW bolt with washer. Leave final tightening until the suspension is stabilized. Clear the brake hoses, wiring and rear height link before unloading the jack. · RM000001AEI000X Step 4(a), new bolt and delayed tightening
21. Install the wheel and snug the nuts in a star. Lower safely, secure the vehicle and tighten in a star to 131 N·m (97 ft·lbf). With the engine still stopped, fill the AHC reservoir with Toyota suspension fluid AHC 08886-01805 before startup. Keep the pump supplied throughout bleeding. · RM000001AEI000X Step 2, wheel torque
22. With the truck on its wheels, doors closed and people clear, complete Bleed the system. Wait for the pump to stop at N before each shutdown. Secure the frame again before opening any actuator bleeder. Verify the running level at normal temperature, unloaded at N. · RM000001DW9001X Steps 1 to 2, fill before starting and bleed
23. Once the suspension is stabilized at normal ride height, secure the vehicle on a wheel-supported lift, disable AHC and stop the engine. Keep the suspension loaded. Torque the new lower bolt to 98 N·m (72 ft·lbf). Do this before driving. · RM000001AEI000X Step 4(a), lower bolt after stabilization
24. Clear the vehicle and restore normal AHC operation. Inspect all opened connections for leaks without touching a pressurized line. Recheck hose routing, ride height, running level, warning lamps and all fasteners. Resolve any fault before driving. · RM000001AEE000X Installation hint, bleed and leak check

#### Related repairs

- [AHC height control](ahc.md) · Release the pressure
- [AHC height control](ahc.md) · Bleed the system

#### Scope and references

Checked pressure release before wheel removal, cushion counterhold, new hose seal pair, flange tightening, separate bushing press tools, fill before startup, air removal and leak inspection. The 150 N·m label nearby belongs to a suspension link. The shock lower bolt takes 98 N·m and the stem nut 68 N·m.

- RM000001AEH000X · Rear Shock Absorber • Components
- RM000001AEI000X · Rear Shock Absorber • Removal
- RM000001AEG000X · Rear Shock Absorber • Inspection
- RM000001AEF000X · Rear Shock Absorber • Replacement
- RM000001AEE000X · Rear Shock Absorber • Installation
- RM000001EH4000X · Suspension • Torque Specifications
- RM000001DW9001X · Suspension Fluid • Bleeding
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [EPC-rear-shock](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/rear_spring_shock_absorber.html>) · U.S. parts listing • Rear shock absorber and cushions
- [MUD-AHC-hose](<https://forum.ih8mud.com/threads/info-on-experience-with-replacing-o-rings-and-back-up-rings-for-ahc-shocks-and-globes.1179774/>) · IH8MUD • Shock port seal location and photographs
- [MUD-AHC-rear](<https://forum.ih8mud.com/threads/definitive-list-of-ahc-maintenance-items.604577/page-46>) · IH8MUD • Rear axle droop and sensor linkage
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Replace a front torsion bar

**A · 2006 U.S. Toyota reference**

RM0010U · Front torsion bar, torque arm and AHC setup

Use on an otherwise stock AHC truck. Confirm spring and side by VIN. Both spline joints must be marked before unloading. If the bar is broken, the baseline is lost or the bolt binds, stop for specialist service. Never force, heat or cut loaded hardware.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Suspension • Torsion bar spring. Removal step 3 illustrates A on the loaded adjuster and B when unloaded. Installation step 2 separates new and reused parts. The model shows installed geometry and separated parts, never the actual release angle. Follow the drawing and measure on the vehicle.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Front left · Front right

1. For a stock AHC truck, verify the correct bar by VIN, equipment and side. A loaded spring can turn the rear anchor arm violently. Use a shop with frame stands, an AHC-capable tester and alignment equipment. Keep the hydraulic system closed. · RM000001ADY000X Component plate
2. Unload and chock on firm level ground. Clear the truck, settle the suspension at N, disable height control and stop the engine. Prevent restart and wait for all motion to stop. Neither the OFF switch nor a hydraulic jack can support the truck safely. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Active height control, pp. 158 to 165
3. Chock both sides of the rear wheels. Use the illustrated front jack and stand points. Observe Toyota’s N and parking brake release directions during jacking. Secure the frame on stands and verify stability before working underneath. Keep the lower arms clear to droop. · RM0000018UP000X Steps 1 and 3, support diagram
4. Remove the selected front wheel. Control access to the work area and leave the suspension links and shocks connected. · RM000001ADZ000X Step 1
5. Match the rear engine guard to the component drawing. With the frame supported independently, support the guard, remove its fasteners and lower it. The drain door can stay attached. Keep the front jack point intact. · RM000001ADZ000X Step 2
6. Mark each spline joint before loosening anything. Mark the bar to the forward torque arm and to the rear anchor arm. Preserve side and orientation. If the bar is broken, seized or already displaced, stop for a specialist assessment. · RM000001ADZ000X Step 3(a), both spline joints
7. Record loaded dimension A on the selected side, from the end of the adjusting bolt head to the frame datum exactly as shown. Do not measure exposed threads or scale the model. Wear eye protection and stay out of the swing path. · RM000001ADZ000X Step 3(b), dimension A
8. Control the anchor and stay out of its path. Gradually back off the adjusting bolt until all spring load is gone. Record B in the released position using Toyota’s drawing. The model shows the installed angle. If load remains or is uncertain, stop. Never force or cut the bolt. · RM000001ADZ000X Step 3(c), dimension B
9. Only after complete unloading, support the loose pieces and remove the adjusting bolt. Preserve the direction of the swivel and curved lower seat. Leave the transverse support bolted in place. · RM000001ADZ000X Step 3(d)
10. Remove the threaded swivel and the lower adjusting seat. Note how the end grooves seat in the support and the curved face engages the arm. Keep these pieces with their own side. · RM000001ADZ000X Step 3(d), swivel and seat
11. Support the length of the unloaded bar and withdraw it with the rear anchor arm. Protect the splines and nearby pipes. The installed view does not show the change in arm angle as spring load comes off. · RM000001ADZ000X Step 3(e)
12. Separate the rear anchor from the bar on the bench. Preserve both marks for reuse. Check the splines, arms and adjuster hardware for damage. Resolve wear, corrosion or damaged threads before refitting. · RM000001ADZ000X Step 3(f)
13. To remove the forward torque arm, take off both nuts and withdraw the long through-bolt. The short bolt stays captured in the lower arm. Leave the larger lower-arm pivot bolt alone. · RM000001ADZ000X Step 4(a)
14. Remove the torque arm from the lower arm. Note which ear accepts the long bolt and which fits on the retained short bolt. Keep the ball joint and lower-arm pivots assembled. · RM000001ADZ000X Step 4(a), torque arm
15. Fit the torque arm over the retained bolt and install the long bolt and both nuts. Tighten both nuts to 225 N·m (166 ft·lbf). This setting applies only to this joint. The rear adjusting bolt is set by measurement. · RM000001ADX000X Step 1(a)
16. Locate the L or R and arrow on the rear end. Confirm the vehicle side before assembly. Lightly coat the splines with multipurpose grease. The letters identify sides. They do not replace the matchmarks for a reused spring. · RM000001ADX000X Step 2, side marks and grease
17. For a new bar fit its anchor. For a reused bar restore the exact marks at both ends. Fit the bar and rear anchor together into the front torque arm. Confirm full engagement at both ends before loading. · RM000001ADX000X Step 2(a)(1 to 3) or 2(b)(1 to 3)
18. Seat the adjuster under the anchor arm and locate the swivel in the support. Start the bolt by hand with the spring unloaded. For a new bar, check the bolt end is close to the recorded B. If the index or baseline cannot be established, stop and verify with Toyota. · RM000001ADX000X Step 2(a)(4 to 5) and 2(b)
19. Load gradually with everyone clear. Restore the recorded A on a reused bar. On a new bar Toyota gives initial reference A of 8 to 25 mm on the left and 2 to 18 mm on the right. Use the drawing and check final ride height and pressure after settling. · RM000001ADX000X Step 2(a)(6) and 2(b)(4)
20. Refit the guard. The illustrated eight original rear-cover bolts take 29 N·m (21 ft·lbf). Confirm the mounting pattern. This value does not apply to the small drain door or aftermarket plates. · RM000000PXQ002X First plate, rear engine under cover
21. Seat the wheel, start the nuts by hand and snug in a cross pattern. Clear the area. Keep rear wheels chocked front and back. Lower safely and secure in P with parking brake applied. Tighten in a cross pattern to 131 N·m (97 ft·lbf). Refit the center cap. · RM000001ADX000X Steps 3 to 4
22. Clear the truck. Restore AHC and let the suspension settle. Use Adjust the front pressure on level ground, full fuel, no occupants or cargo, engine bay 10 to 50 °C. Check sensor height first. At N with ignition OFF, the left-right height difference must be under 10 mm. · RM000001DWA000X Steps 1 and 3(a to c)
23. Use the tester method in Adjust the front pressure. Cycle N to Lo to N, stop the engine and read the estimate. After adjustment the target is 6.9 ± 0.3 MPa. Adjust only with ignition OFF, recheck side balance and verify the running fluid level at N. · RM000001DWA000X Step 3(d to h), final adjustment
24. Have a shop verify and adjust front alignment after ride height stabilizes. Toyota’s general alignment setup and AHC neutral setup use different height values. Confirm the applicable setup before adjusting the cams or tie rods. · RM000001ADP000X Steps 1 to 7, front alignment
25. If alignment was adjusted, clear the VSC zero point with the Toyota tester. With the steering straight, selector in P, engine stopped and ignition ON, enter test mode. Hold stationary on a surface sloping less than 1° for at least two seconds. · RM000001A55000X Steps 1, 4 and 5
26. For that calibration verify VSC TRAC blinks, then turn the ignition off. If it fails, diagnose and repeat from clearing. In all cases verify normal warning lights, steering, height control and all fasteners before driving. · RM000001A55000X Step 5(e to f)

#### Scope and references

The height adjuster uses measured dimensions. Only the two nuts at the forward torque arm take 225 N·m. Keep both lower-arm pivots assembled. Toyota’s lower-arm drawing and text disagree on their torque. Confirm those separately before any pivot work. Field photographs help identify the retained short bolt.

- RM000001ADY000X · Torsion BAR Spring • Components
- RM000001ADZ000X · Torsion BAR Spring • Removal
- RM000001ADX000X · Torsion BAR Spring • Installation
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM000000PXQ002X · OIL Pump • Components
- RM000001DWA000X · Height Control Sensor • Adjustment
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- RM000001ADP000X · Front Wheel Alignment • Adjustment
- RM000001A55000X · Vehicle Stability Control System • Calibration
- RM000001EH4000X · Suspension • Torque Specifications
- RM000001AE8000X · Front Lower Suspension ARM • Components
- RM000001AE9000X · Front Lower Suspension ARM • Removal
- RM000001AE5000X · Front Lower Suspension ARM • Installation
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [EPC-front-shock](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/front_spring_shock_absorber.html>) · U.S. parts listing • Front shock absorber and cushions
- [EPC-lower-arm](<https://msk1.japancars.ru/index.php?area=US&blk_id=4802&cat=791450&pn=4816760020&route=catalog%2Ftoyota>) · U.S. parts plate • Front suspension arm and torque arm, 480625G
- [EPC-torsion](<https://msk1.japancars.ru/index.php?area=US&blk_id=4803&cat=791450&pn=4817760010&route=catalog%2Ftoyota>) · U.S. parts plate • Torsion bars, seats and transverse support, 482090A
- [MUD-lower-arm](<https://forum.ih8mud.com/threads/the-lower-control-arm-removal-and-replacement.1298941/>) · IH8MUD • Torque arm bolt positions and lower arm photographs, posts 1 to 4
- [MUD-torsion](<https://forum.ih8mud.com/threads/100-series-torsion-bar-options-definitive-table-w-part-nos-and-custom-pre-order-interest.1363376/>) · IH8MUD • Torsion bar options, diameter and spring rate comparison

### Replace the AHC reservoir

**A · 2006 U.S. Toyota reference**

RM0010U · Active height control pump and motor, reservoir and upper bracket

AHC-equipped trucks only. Follow “Release the pressure” for the central accumulator first. The pump removal article and the forum post use different drain and removal sequences. Use Toyota’s sequence. Use the field photographs for identifying the three plugs, fore and aft tank bolts and concealed bracket.

> The system can retain high pressure after shutdown. Before jacking, switch height control OFF and stop the engine. Lowering may continue for up to 12 seconds. Support the frame on stands. The truck can drop suddenly when a bleeder opens. Keep clear of the body and wheels.

Plate 1 covers vehicle removal and lower supports. Plate 2 shows the tank, grommet and three-cushion reservoir bracket. Use removal §1 through §4 and disassembly §1 to 2. Refit using reassembly §8 to 9, reverse vehicle installation and the separate fluid bleeding article.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. For trucks with factory AHC. Identify the reservoir on the right inner fender above the pump and motor. Verify the fault, replacement tank and new grommet. Have clean plugs, drain equipment, Toyota suspension fluid AHC and a Toyota-capable tester ready. · RM000001DU8000X Plate 2, reservoir and new grommet
2. Record codes and settings. On firm level ground secure in P with parking brake applied. Chock, disable height control and switch off. Wait for movement to stop. For a shop jack use step 3 of the lift article, including chocks before parking brake release and transmission N. Secure the frame before reaching underneath. · RM0000018UP000X Step 3, separate transmission and parking brake setup for jacking
3. Isolate battery negative and wait at least 90 seconds before disassembly. Wear eye protection. In “Release the pressure” follow the central accumulator branch for the pump. AHC OFF and battery isolation leave stored pressure in the system. · RM0000018UO000X Step 2, negative cable and 90-second wait
4. Confirm that the central accumulator drained through its hose and flow stopped. Tighten that bleeder to 6.9 N·m (61 in·lbf) and restore its cap. If it did not drain, stop and get specialist help. Never open a line to check for pressure. The corners and gas chambers can remain charged. · RM000001DU9000X Step 1(a to b), accumulator drain and closing torque
5. Clean around the pump and set up a catch pan. Identify and unplug the pump motor A49, pressure sensor F20 and temperature sensor T24. Release the harness retainers and protect the plugs from fluid. · RM000001DU9000X Step 2, connectors
6. Only after successful pressure release, support the rigid line, free its support as required and disconnect the pump flare with SST 09023-00100. Stop for any sign of residual pressure. Plug the open line and port immediately and keep the metal tube in shape. · RM000001DU9000X Step 3(a), pump line and flare SST
7. Support the complete unit upright. Remove the body mounting bolt and three nuts and lift the pump, reservoir and lower bracket together. Catch residual fluid. Secure the assembly on a clean bench. The next views retain its installed orientation. · RM000001DU9000X Step 4(a), complete assembly
8. Mark the lower mounts. Remove the single bolt, collar, cushion and two nuts to separate the pump from its lower bracket. Retain the hardware by position. Use plate 1 for the cushions and separate support stay. · RM000001DU9000X Step 4(b), pump-to-bracket hardware
9. Remove both holders, cushions and cushion bolts from the pump as shown. Remove the remaining bolt and support bracket. Keep these parts separate from the thin reservoir bracket directly under the tank. · RM000001DU9000X Step 4(c to d), holders and support
10. Support the tank. Remove its two horizontal bolts, one at each end of the base. Pull the reservoir straight off the housing. Catch the remaining fluid and protect the pump intake. Check whether the grommet stayed in the tank or on the housing. · RM000001DUA000X Step 1(a), two tank bolts
11. Insert a flat screwdriver into the cover slit only far enough to engage the cap. Turn the cover and cap together in the removal direction shown in §1. Lift them out and separate the cover from the cap. · RM000001DUA000X Step 1(b to c), cap and cover
12. Remove the strainer and the old grommet. Discard the grommet. Inspect the screen, outlet, cap and tank for contamination or damage. Do not let dirt enter the pump. Investigate any debris before refilling. · RM000001DUA000X Step 1(d), strainer and grommet
13. Remove the two vertical bolts of the upper reservoir bracket and lift it from the housing. Remove and inspect all three cushions. Stop here for reservoir service. Leave the pump, cover and sensors assembled. · RM000001DUA000X Step 2(a to b), tank bracket and cushions
14. Fit three serviceable cushions to the upper reservoir bracket. Orient it over the housing as shown on plate 2. Tighten its two bolts to 12 N·m. This is the bracket setting. · RM000001DUB000X Step 8(a to b), bracket bolts and torque
15. Seat one new grommet in the clean reservoir outlet. Fit the strainer at the neck. Join the cover to the cap, engage both through the slit and turn them together to install. Keep the tank upright. · RM000001DUB000X Step 9(a to d), new grommet, strainer, cap and cover
16. Uncover the pump intake and check the seal position. Lower the tank squarely onto its cushions, seating the grommet without folding it. Install the two side bolts and tighten to 6.9 N·m (61 in·lbf). · RM000001DUB000X Step 9(e), tank bolt torque
17. Refit the single support bracket and bolt at 5.5 N·m (48 in·lbf). Refit both holders, cushions and cushion bolts in their marked positions. Tighten the cushion bolts to 6.9 N·m (61 in·lbf). · RM000001DU9000X Step 4(c to d), cushion bolts and stay torque
18. Align the pump with the lower mounting bracket. Refit the cushion and collar, single mounting bolt and two nuts in the original positions. Tighten these pump-to-bracket fasteners to 5.5 N·m (48 in·lbf). · RM000001DU9000X Step 4(b), bracket torque
19. Lower the complete assembly into its body mounts. Start the one bolt and three nuts by hand, then tighten them to 18 N·m (13 ft·lbf). Check that no line or harness is trapped. · RM000001DU9000X Step 4(a), body fastener torque
20. Remove the plugs, align the flare without bending the pipe and start the nut by hand. Use SST 09023-00100 as illustrated at 15 N·m (11 ft·lbf). Restore the line support and verify clearance. Reconnect all three electrical plugs and secure the harness. · RM000001DU9000X Steps 2 to 3(a), flare SST, torque and connectors
21. With the engine stopped, fill with Toyota suspension fluid AHC 08886-01805 through the strainer and secure the cap. Never start with the reservoir empty. Account for all covers, tools and plugs, then safely return the truck to its wheels. · RM000001DW9001X Step 1(a), refill before starting
22. With ignition off reconnect battery negative. Perform the required initialization. Keep the suspension clear, close all doors and the tailgate, enable AHC and complete “Bleed the system”. Follow its limited tester recovery only if air prevents operation after filling. · RM000001DW9001X Step 2(a to i), pump recovery notice and bleed
23. Verify the running level with the unloaded truck level at N near 20 °C. Check normal height response, warning lamps and codes. Inspect all disturbed joints from a safe distance. Stop for leaks, pump noise, falling level or a fault. Release pressure again before any hydraulic correction. · RM000001DW8002X Steps 1 to 2 and 11(a), running level, operation and leaks

#### Related repairs

- [AHC height control](ahc.md) · Release the pressure
- [AHC height control](ahc.md) · Bleed the system

#### Scope and references

Checked central accumulator drain and bleeder at 6.9 N·m, one bolt and three nuts to the body at 18, lower support hardware at 5.5, cushion bolts at 6.9, upper bracket at 12 and two tank bolts at 6.9. Fit a new grommet and restore the strainer, cap and cover. Refill before starting and perform the full bleed. Pump cover torque conflicts between the table and procedure. Leave this cover installed.

- RM000001DU8000X · Active Height Control Pump AND Motor • Components
- RM000001DU9000X · Active Height Control Pump AND Motor • Removal
- RM000001DUA000X · Active Height Control Pump AND Motor • Disassembly
- RM000001DUB000X · Active Height Control Pump AND Motor • Reassembly
- RM000001DU6000X · Active Height Control Pump AND Motor • Installation
- RM000001FX3000X · Suspension Control • Torque Specifications
- RM000001DU0000X · Height Control Accumulator • Components
- RM000001DU1000X · Height Control Accumulator • Removal
- RM000001CX1000X · Active Height Control Suspension • Precaution
- RM0000018UO000X · Repair Instruction • Precaution
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018UQ000X · Repair Instruction • Initialization
- RM000001DW9001X · Suspension Fluid • Bleeding
- RM000001DW8002X · Active Height Control Suspension • ON-Vehicle Inspection
- RM000001CU2000X · Active Height Control Suspension • DTC Check / Clear
- RM000001FZ2000X · Suspension Control • Lubricant
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-AHC-pump](<https://forum.ih8mud.com/threads/ahc-pump-removal-with-pics.1227554/>) · IH8MUD • 100-series pump, tank and connector photographs • posts 1 and 2

## Symptoms

### The truck does not rise

1. Check load and added equipment. The U.S. owner’s manual allows height changes with up to four 75 kg occupants plus about 280 kg at N or 150 kg at Hi. Observe the vehicle load label as well.
2. Check reservoir level, fault codes and input signals. Compare both neutral pressures. Inspect the height links and measure actual height before changing preload. Equipment changes over 15 kg call for a front torsion bar check.
3. If height control never operates, check ECU power, inhibition conditions and lights first. Use the operation and input tests. RM000001CTJ000X · RM000001DW8002X · RM000001CU3000X

### The height switch does nothing

1. Secure the truck on level ground with everyone clear. To change height the engine must run, doors and tailgate must be closed and the height control OFF lamp must be out. Lo requires the truck to be stopped.
2. Adjustment can pause for a brake application longer than about 5 seconds at rest, fluid below −30 °C, rough terrain or an abrupt steering input over ¾ turn with the center differential locked. The truck may move when the condition clears.
3. OFF is remembered at shutdown. Toyota checks automatic reactivation above 80 km/h at N and above 30 km/h at Lo or Hi. Never rely on OFF to support the truck. For a failed command, read codes and check inputs. RM000001DW8002X · RM000001CU3000X

### The truck changes height by itself

1. Allow overhead clearance. Lo returns to N as the truck starts moving. Toyota verifies the change by about 10 km/h. In high range, Hi returns to N at about 30 km/h.
2. In low range, Hi changes to about 25 mm above N at about 50 km/h and can resume below about 20 km/h. A stuck vehicle in low range can rise from Hi to extra high.
3. Lowering can continue up to 12 seconds after shutdown. Cold or long parking can lower the body. Check unexplained movement for fault codes, sensor errors and leaks. See U.S. owner’s manual pp. 158 to 165.

### The truck rises slowly

1. Check load, temperature, codes and accumulator recharge. Fluid below about −15 °C can slow movement. Avoid repeated cycles that overheat the pump.
2. Unloaded with correct tire pressure, Toyota allows 15 seconds from N to Hi. About 5 seconds after settling, expect a rise of 30 to 45 mm at the front and 40 to 55 mm at the rear.
3. Check both neutral pressures, heights, links and accumulator performance before diagnosing the pump. The C1751 relay timeout is much longer than this operation check. RM000001CTJ000X · RM000001DW8002X

### The truck will not lower, or lowers slowly

1. Check that the truck is stopped and clear of obstacles. Ground contact, very low vehicle weight or an obstruction at the spring or shock can prevent lowering. Never reach under an unsupported truck.
2. Verify codes, input signals, both neutral pressures and height. Under Toyota’s test conditions N to Lo takes up to 10 seconds. Allow about 5 seconds to settle. Expect a drop of 40 to 55 mm at the front and 30 to 45 mm at the rear.
3. If the truck tilts while descending, check the gas chambers and damping operation. Test the control valve if the other checks pass. RM000001CTJ000X · RM000001DW8002X · RM000001DUI000X

### The ride is hard

1. Very cold fluid or low range can stiffen the ride. Check ECU power and codes. Main relay and valve faults can hold firm damping. Verify damping response, inputs and each actuator winding.
2. Check both neutral pressures before testing gas chambers. With valid pressures and a full tank, unloaded, the reservoir reading at Lo minus the reading 30 seconds after Hi steadies must be at least seven graduations. Inspect shocks if other checks pass. RM000001CTJ000X · RM000001DUI000X · RM000001DUF000X

### The ride is too soft, or the body rolls and dives

1. Check load distribution, ECU power, codes, damping response, inputs and actuator resistance. If left and right turns feel different, check the gas chambers as well.
2. After ruling out power, wiring and input faults, inspect the damping actuators and shocks. RM000001CTJ000X · RM000001DUF000X

### The truck is very low after it is parked

1. Some settling with time or temperature change is expected. For a large drop inspect the gas chambers, shocks and pipes for leakage. Never use a hand to find a pressurized leak.
2. If no external leak is found, check the control valve assembly for internal leakage. RM000001CTJ000X

### The truck leans to one side

1. Even out the load. Read codes and measure height, link position and neutral pressures with the truck unloaded.
2. If the lean persists, inspect the front and rear gate valves. Look for restrictions in lines or shocks. RM000001CTJ000X · RM000001DWA000X

### The front or rear is too low or too high

1. Check that AHC is enabled and inspect for leaks. Read fault codes, verify heights and inspect sensor links. The single rear sensor connects to the left upper arm. The lower arm bolt is a measurement datum.
2. If the links and heights have been checked and corrected, inspect the control valve assembly. RM000001CTJ000X · RM000001DUL000X · RM000001DWA000X

### The pump is noisy

1. Check clearances at the pipes, pump, motor and their mounts. If nothing contacts the body or nearby parts, inspect the pump attenuator.
2. Keep the system sealed. Pressure can remain after shutdown. RM000001CTJ000X

### The height lights flash, stay on or fail to light

1. At key-on the height indicators and OFF should illuminate for about 2 seconds. A blinking target height can mean movement or a queued request. Steady OFF means height control is disabled.
2. A flashing OFF lamp outside test mode signals a fault. The system may change height before it stops adjusting. Keep clear, record codes and restart only when safe. Seek service promptly if it flashes again or the lamp never lights.
3. If a lamp fails its check, inspect the meter, connectors and related circuit. RM000001CU1000X · RM000001CTT000X · RM000001CTU000X

### The scanner cannot read AHC codes or input tests fail to start

1. Use a Toyota-capable tester. Check communication on another vehicle and verify DLC3 power, grounds and the SIL line. For blink-code problems check the OFF lamp, TC and ECU power. For input checks inspect TS and power. RM000001CU1000X · RM000001CTO000X · RM000001CTZ000X · RM000001CU0000X
2. Use the signal-check table to establish each starting state before testing changes. A missed input can leave a test code. Use a controlled test area and follow the transfer and center lock precautions. RM000001CU3000X
3. Record all AHC and brake codes and freeze frames before clearing anything. Use the tester to clear the intended system. The manual AHC pedal sequence can also erase ABS codes. RM000001CU2000X · RM000001A5O000X

## Trouble codes

- **C1711** · AHC 11. Right front height signal repeatedly at or below 0.3 V or at or above 4.7 V. Check live movement, the shared 5 V supply, sensor and harness. Front supply is pin 2, signal pin 1. Verify the connector face. RM000001CTY000X
- **C1712** · AHC 12. Left front height signal repeatedly at or below 0.3 V or at or above 4.7 V. Check live movement, the shared 5 V supply, sensor and harness. Front supply is pin 2, signal pin 1. Verify the connector face. RM000001CTY000X
- **C1713** · AHC 13. Rear height signal repeatedly at or below 0.3 V or at or above 4.7 V. Check live movement, the shared 5 V supply, sensor and harness. Rear supply is pin 1, signal pin 2. Verify the connector face. RM000001CTY000X
- **C1718** · AHC 18. Pump pressure signal out of range or above 1 MPa for 10 s with the relay off. Check F20 wiring and the shared 5 V reference before testing sensor voltage at N. A valid reading leads to the ECU branch. RM000001CU4000X
- **C1719** · AHC 19. Repeated fluid temperature signal fault. The rear pressure scan test disconnects T24. Reconnect and recheck. Compare live and actual temperature, test the isolated sensor at 20 °C, then check wiring. RM000001CU5000X
- **C1721** · AHC 21. Front damping actuator overcurrent. The ECU can suspend damping control. If the factory damping test fails, check shared wiring and both motors on this axle. A bad winding points to that actuator. If tests pass, check the ECU. RM000001CU6000X
- **C1723** · AHC 23. Rear damping actuator overcurrent. The ECU can suspend damping control. If the factory damping test fails, check shared wiring and both motors on this axle. A bad winding points to that actuator. If tests pass, check the ECU. RM000001CU6000X
- **C1731** · AHC 31. Front gate solenoid circuit. The ECU sees voltage inconsistent with its command. Keep clear during the shop active test. If it fails, test wiring and the isolated coil. A failed C36 coil points to the control valve assembly. RM000001CU7000X
- **C1732** · AHC 32. Front leveling solenoid circuit. The ECU sees voltage inconsistent with its command. Keep clear during the shop active test. If it fails, test wiring and the isolated coil. A failed C36 coil points to the control valve assembly. RM000001CU7000X
- **C1733** · AHC 33. Rear gate solenoid circuit. The ECU sees voltage inconsistent with its command. Keep clear during the shop active test. If it fails, test wiring and the isolated coil. A failed C36 coil points to the control valve assembly. RM000001CU7000X
- **C1734** · AHC 34. Rear leveling solenoid circuit. The ECU sees voltage inconsistent with its command. Keep clear during the shop active test. If it fails, test wiring and the isolated coil. A failed C36 coil points to the control valve assembly. RM000001CU7000X
- **C1736** · AHC 36. Accumulator solenoid circuit. The ECU sees voltage inconsistent with its command. Keep clear during the shop active test. If it fails, test wiring and the isolated coil. A failed A58 coil points to the accumulator solenoid. RM000001CU7000X
- **C1741** · AHC 41. Pump relay coil drive fault. Height changes can stop after an automatic adjustment. If the relay active test fails, check the engine room socket ground, AHC relay and pump wiring before the ECU. RM000001CTP000X
- **C1743** · AHC 43. Main relay or B feed disagrees with command. Height control can stop and damping can stay firm. Check the command and ground, A57 relay, battery feed and harness before the ECU. RM000001CU8000X
- **C1751** · AHC 51. Raise timeout with relay energized. Limits are 85 s Lo to N and 100 s N to Hi. Check level, leaks and links before pump delivery, relay and wiring. Inspect restrictions and front preload. Never force a sustained pump run. RM000001CTQ000X
- **C1761** · AHC 61. Suspension ECU memory fault. Save codes, clear with the tester and recheck. The article’s final check says C1767/67, conflicting with its heading and chart. Confirm a recurring memory fault with Toyota before replacing the ECU. RM000001CTW000X
- **C1762** · AHC 62. Pump pressure below 0.5 MPa for 0.6 s with relay on, or little pressure change during delivery. Check level and pump operation. A shop should follow the specific air purge before checking relay, wiring and pressure sensor. Keep clear. RM000001CU9000X
- **C1763** · AHC 63. Leveling valve may not open. Pump pressure exceeded 15.8 MPa for 0.3 s. Check solenoids, obstructions, wiring and pressure signal. The resistance table conflicts with C1731 to 36 step 4. Confirm the coil test before replacing parts. RM000001CUA000X
- **C1764** · AHC 64. Accumulator valve may not open. Pump pressure exceeded 15.8 MPa for 0.3 s. Check solenoids, obstructions, wiring and pressure signal. The resistance table conflicts with C1731 to 36 step 4. Confirm the coil test before replacing parts. RM000001CUA000X
- **C1776** · AHC 76. Speed and height signals disagree at rest. Diagnose skid control codes first. Verify the front speed inputs and check live movement, supply and wiring for all three height sensors before the suspension ECU. RM000001CTX000X
- **C1777** · AHC 77. Abnormal steering angle input. Check live angle, then C17 power and ground and the SS2 pair to S20. If the data fails with those circuits intact, check the sensor. Stay clear of SRS connectors. RM000001CTN006X
- **C1781** · Input test only, AHC 81. No steering input of at least 36°. Confirm the test began straight ahead. Verify live angle, C17 supplies and the SS2 pair before the sensor. Avoid SRS circuits. RM000001CTN006X
- **C1782** · Input test only, AHC 82. Stop light input did not change. Confirm the pedal went from released to depressed in the test. Check the brake lamps and stop switch, then compare live STP with S20-1 and inspect the harness. RM000001CTK000X
- **C1783** · Input test only, AHC 83. Door input did not change. Check the open-door lamp for each door, then close all doors. Compare live data with S20-15. If wrong, inspect the signal from the body ECU before the suspension ECU. RM000001CTR000X
- **C1786** · Input test only, AHC 86. Height selection did not change. Confirm N as the starting condition and both Hi and Lo requests. Check live UP and DOWN, the D28 switch and wiring. Keep everyone clear of the truck. RM000001CTV000X
- **C1787** · Input test only, AHC 87. Damping selector inputs did not change. Start at Normal and verify the full Comfort to Sport 2 sweep both ways. Compare TSW1 and TSW2 with the table. Check D28 and its wiring if wrong. RM000001CTL000X
- **C1788** · Input test only, AHC 88. Height control OFF input missing. Confirm press and release in the test. Compare switch status with S21-6, then inspect D28 and harness before any ECU decision. RM000001CTS000X
- **C1789** · Input test only, AHC 89. Low-range input did not change. The scan tool should show ON in L4 and OFF in H4. Check D5 and the harness. The AHC voltage table and transfer diagram disagree on polarity. Verify the circuit on the truck. RM000001CUB000X
- **C1794** · Input test only, AHC 94. Right front speed check did not reach 20 km/h. Confirm the test was completed safely. Diagnose ABS C0200 or C0205 first. If neither is present, inspect FRO from the skid ECU to the suspension ECU. RM000001CTM000X
- **C1795** · Input test only, AHC 95. Left front speed check did not reach 20 km/h. Confirm the test was completed safely. Diagnose ABS C0200 or C0205 first. If neither is present, inspect FLO from the skid ECU to the suspension ECU. RM000001CTM000X
- **C1796** · Input test only, AHC 96. Center differential lock input did not change. Confirm the test sequence and actual lock state. Compare live data with EXI at S20-18. Check the transfer indicator switch and wiring before the ECU. RM000001CUC000X

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Power and grounds

IG uses the 20 A AHC-IG fuse. MRLY commands A57. Its contacts pass the 15 A AHC-B feed to B. Both feeds originate at the left cowl junction block. Use S20-26 or S22-7 for ECU voltage reference. EM0011U PS 1 to 2 and AHCS 1 to 2 · RM0010U AHC terminals, C1743 and IG.

From | signal | color | through | to

- Fusible link block F16-1 | - | B-G | 2C-1 | Fuses, left side panel AHC-B
- Fuses, left side panel AHC-B | - | W-R | 2E-32 | AHC main relay A57-2
- AHC control unit S20-25 | MRLY | W | direct | AHC main relay A57-3
- AHC control unit S20-13 | B | W-L | direct | AHC main relay A57-4
- AHC main relay A57-1 | - | W-B | J8-D > 3D-18 | Ground II II
- AHC control unit S22-1 | IG | B-Y | 2E-3 | Fuses, left side panel AHC-IG
- AHC control unit S20-22 | MOD2 | W-B | J8-D > 3D-18 | Ground II II
- AHC control unit S22-7 | GND | W-B | J3-A > 3E-35 | Ground II II
- AHC control unit S20-26 | GND | W-B | J8-B > 2E-34 | Ground IF IF

Measure at | condition | correct value

- S22-1 IG | Ignition ON | 9 to 14 V
- S20-13 B, S20-25 MRLY | Each with ignition ON | 9 to 14 V
- S20-26 and S22-7 | Each to body, ignition OFF, circuit de-energized | Below 1 Ω
- A57 pins 1 to 3 / 2 to 4 | Removed relay, unpowered | About 62 Ω / ≥10 kΩ

### Pump motor

On trucks with factory AHC, F15-1 feeds the 50 A AHC fuse through 1C-2. Verify the fuse and socket against the EWD and vehicle. The owner’s p. 345 list says “No circuit”. RC commands the engine room AHC relay and branches to the body ECU. A49-1 shares EB and 3B-1 to II. Check the relay block returns to EE and EA. See Ground Point sheets 2 and 3. Use S20-26 or S22-7 for ECU voltage reference. Keep clear of the suspension during any powered test. EM0011U PS 1 and AHCS 1 · RM0010U AHC terminals and C1741.

From | signal | color | through | to

- Fusible link block F15-1 | - | B-G | 1C-2 | Fuse AHC 50 A in
- Fuse AHC 50 A out | - | B-W | direct | AHC relay 1
- AHC control unit S20-5 | RC | G-Y | 2E-33 > 2B-1 > 5D-6 > 5D-5 | AHC relay 3
- AHC control unit S20-5 | RC | G-Y | 2E-33 > 2B-1 > 5D-6 > 5B-2 | Body control unit B7-17
- AHC relay 4 | - | W-B | 1B-42 > 1B-39 | Ground EE EE | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- AHC relay 4 | - | W-B | 1B-42 > 1A-43 | Ground EA EA | GP sheet 2 shows two branches from the same relay block bus. Check 1B-39 to EE and 1A-43 to EA.
- AHC relay 2 | - | L | direct | AHC pump motor A49-2
- AHC pump motor A49-1 | - | W-B | 3B-1 | Ground II II
- AHC pump motor A49-1 | - | W-B | direct | Ground EB EB

Measure at | condition | correct value

- AHC relay socket 1 to body | Relay out, battery connected. Protect against a short | 10 to 14 V
- AHC relay pins 3 to 4 / 1 to 2 | Removed relay, unpowered | About 62 Ω / ≥10 kΩ
- S20-5 RC | Doors closed, engine idling, request UP or DOWN from N | 9 to 14 V

### Height valves

SLB feeds four coils on C36 and one on A58. Test each isolated coil with ignition OFF. Use the C1731 to 36 electrical test for resistance. C1763/64 gives conflicting continuity values. Verify before condemning a valve. Use S20-26 or S22-7 for ECU voltage reference. Keep clear of the suspension during any powered test. EM0011U AHCS 2 · RM0010U AHC terminals and C1731 to 36 step 4.

From | signal | color | through | to

- AHC control unit S20-6 | SLAC | L-R | ID5-1 > BD4-17 > BF3-7 > Bb1-12 | Accumulator A58-2
- AHC control unit S20-24 | SLB | L-Y | ID5-2 > BD4-16 > BF4-8 > Bb2-5 | Accumulator A58-1
- AHC control unit S20-24 | SLB | L-Y | ID5-2 > BD4-16 > BF4-8 > Bb1-11 | Control valve C36-2
- AHC control unit S20-7 | SLFG | V | ID5-3 > BD4-12 > BF4-1 > Bb2-2 | Control valve C36-1
- AHC control unit S20-20 | SLFL | B-Y | ID5-4 > BD4-13 > BF4-4 > Bb2-1 | Control valve C36-4
- AHC control unit S20-8 | SLRG | B-R | ID5-5 > BD4-14 > BF4-7 > Bb2-4 | Control valve C36-3
- AHC control unit S20-21 | SLRL | B-L | ID5-6 > BD4-15 > BF4-9 > Bb2-3 | Control valve C36-5

Measure at | condition | correct value

- C36 pin 2 to 1, 3, 4 and 5 | Disconnected, valve side | 3.0 to 3.8 Ω each
- A58 pins 1 to 2 | Disconnected, valve side | 3.0 to 3.6 Ω
- S20-7 SLFG and S20-8 SLRG | Idling | 9 to 14 V each
- S20-24 SLB | Idling, UP or DOWN from N | 9 to 14 V
- S20-6 SLAC, S20-20 SLFL, S20-21 SLRL | Idling, UP or DOWN from N | 5 to 14 V each

### Damping actuators, front

Front stepper motors share four outputs and ground at BM. Check each motor separately. To test wiring, turn the ignition OFF and isolate the ECU and both motors on this axle. Keep clear of the suspension during any powered test. EM0011U AHCS 2 to 3 · RM0010U C1721/23 and damping actuator inspection.

From | signal | color | through | to

- AHC control unit S22-4 | FB+ | Y | ID5-18 > BD4-3 > BF4-6 > Bb1-3 | Actuator, front left D29-5
- AHC control unit S22-10 | FB− | R | ID5-16 > BD4-4 > BF4-10 > Bb1-4 | Actuator, front left D29-3
- AHC control unit S22-5 | FA+ | B | ID5-19 > BD4-1 > BF4-2 > Bb1-1 | Actuator, front left D29-1
- AHC control unit S22-11 | FA− | L | ID5-17 > BD4-2 > BF3-8 > Bb1-2 | Actuator, front left D29-4
- Ground BM BM | - | W-B | BD2-1 > BF2-4 > Bb1-9 | Actuator, front left D29-2
- AHC control unit S22-4 | FB+ | Y | ID5-18 > BD4-3 > BF4-6 > Bc1-7 | Actuator, front right D30-5
- AHC control unit S22-10 | FB− | R | ID5-16 > BD4-4 > BF4-10 > Bc1-8 | Actuator, front right D30-3
- AHC control unit S22-5 | FA+ | B | ID5-19 > BD4-1 > BF4-2 > Bc2-2 | Actuator, front right D30-1
- AHC control unit S22-11 | FA− | L | ID5-17 > BD4-2 > BF3-8 > Bc1-6 | Actuator, front right D30-4
- Ground BM BM | - | W-B | BD2-1 > BF2-4 > Bc2-4 | Actuator, front right D30-2

Measure at | condition | correct value

- D29 left · D30 right | Each unplugged motor, pin 2 to 1, 3, 4 and 5 | 12.0 to 13.6 Ω each
- S22-4 to motor plug pin 5 | Isolated harness, each side | Continuity
- S22-10 to motor plug pin 3 | Isolated harness, each side | Continuity
- S22-5 to motor plug pin 1 | Isolated harness, each side | Continuity
- S22-11 to motor plug pin 4 | Isolated harness, each side | Continuity
- Motor harness pin 2 to BM | Isolated harness, each side | Continuity

### Damping actuators, rear

Rear stepper motors share four outputs and ground at BM. Check each motor separately. To test wiring, turn the ignition OFF and isolate the ECU and both motors on this axle. Keep clear of the suspension during any powered test. EM0011U AHCS 2 to 3 · RM0010U C1721/23 and damping actuator inspection.

From | signal | color | through | to

- AHC control unit S22-2 | RB+ | G-W | ID5-14 > BD4-7 > BF3-10 > Bb1-7 | Actuator, rear left D31-5
- AHC control unit S22-8 | RB− | LG | ID5-12 > BD4-8 > BF3-12 > Bb1-8 | Actuator, rear left D31-3
- AHC control unit S22-3 | RA+ | W | ID5-15 > BD4-5 > BF3-9 > Bb1-5 | Actuator, rear left D31-1
- AHC control unit S22-9 | RA− | GR | ID5-13 > BD4-6 > BF3-11 > Bb1-6 | Actuator, rear left D31-4
- Ground BM BM | - | W-B | BD2-1 > BF2-4 > Bb1-10 | Actuator, rear left D31-2
- AHC control unit S22-2 | RB+ | G-W | ID5-14 > BD4-7 > BF3-10 > Bc1-3 | Actuator, rear right D32-5
- AHC control unit S22-8 | RB− | LG | ID5-12 > BD4-8 > BF3-12 > Bc1-4 | Actuator, rear right D32-3
- AHC control unit S22-3 | RA+ | W | ID5-15 > BD4-5 > BF3-9 > Bc2-3 | Actuator, rear right D32-1
- AHC control unit S22-9 | RA− | GR | ID5-13 > BD4-6 > BF3-11 > Bc1-2 | Actuator, rear right D32-4
- Ground BM BM | - | W-B | BD2-1 > BF2-4 > Bc2-1 | Actuator, rear right D32-2

Measure at | condition | correct value

- D31 left · D32 right | Each unplugged motor, pin 2 to 1, 3, 4 and 5 | 12.0 to 13.6 Ω each
- S22-2 to motor plug pin 5 | Isolated harness, each side | Continuity
- S22-8 to motor plug pin 3 | Isolated harness, each side | Continuity
- S22-3 to motor plug pin 1 | Isolated harness, each side | Continuity
- S22-9 to motor plug pin 4 | Isolated harness, each side | Continuity
- Motor harness pin 2 to BM | Isolated harness, each side | Continuity

### Height sensors

All three sensors share SHB and SHG with the pressure sensor. The single rear sensor uses pin 1 for supply and pin 2 for signal. These two pins are reversed at the fronts. Use S20-26 or S22-7 for ECU voltage reference. Keep clear of the suspension during any powered test. EM0011U AHCS 3 · RM0010U AHC terminals and C1711 to 13.

From | signal | color | through | to

- AHC control unit S21-1 | SHB | R-B | 7C-18 > 7D-29 | Height sensor, front left H13-2
- AHC control unit S21-10 | SHFL | R-L | 7C-17 > 7D-30 | Height sensor, front left H13-1
- AHC control unit S21-9 | SHG | G-Y | 7C-12 > 7D-35 | Height sensor, front left H13-3
- AHC control unit S21-1 | SHB | R-B | 7C-18 > 7D-27 | Height sensor, front right H14-2
- AHC control unit S21-11 | SHFR | R-Y | 7C-16 > 7D-31 | Height sensor, front right H14-1
- AHC control unit S21-9 | SHG | G-Y | 7C-12 > 7D-37 | Height sensor, front right H14-3
- AHC control unit S21-1 | SHB | R-B | 7C-18 > 7C-19 > ID3-6 > BD4-19 > BF4-5 | Height sensor, rear H15-1
- AHC control unit S21-2 | SHRR | W | ID3-5 > BD4-18 > BF4-3 | Height sensor, rear H15-2
- AHC control unit S21-9 | SHG | G-Y | 7C-12 > 7C-13 > ID3-4 > BD4-20 > BF4-11 | Height sensor, rear H15-3

Measure at | condition | correct value

- S21-1 SHB | Ignition ON | About 5 V
- S21-9 SHG to ECU ground | Ignition OFF, de-energized | Below 1 Ω
- S21-10 SHFL, S21-11 SHFR | Idling, select N and let the truck settle | About 2.5 V each
- S21-2 SHRR | Idling, select N and let the truck settle | About 2.5 V

### Fluid pressure and temperature

F20 measures pump discharge pressure. T24 shares SHG with F20. Use the disconnected sensor resistance test to avoid the overlapping TOIL temperature ranges in the terminal table. Leave the hydraulic circuit sealed. Keep clear of the suspension during any powered test. EM0011U AHCS 3 · RM0010U AHC pump inspection and ECU terminals.

From | signal | color | through | to

- AHC control unit S21-1 | SHB | R-B | 7C-18 > 7D-28 | Fluid pressure sensor F20-1
- AHC control unit S21-4 | PACC | R-W | 7C-14 > 7D-33 | Fluid pressure sensor F20-2
- AHC control unit S21-9 | SHG | G-Y | 7C-12 > 7D-34 | Fluid pressure sensor F20-3
- AHC control unit S21-3 | TOIL | G-R | 7C-15 > 7D-32 | Fluid temp. sensor T24-2
- AHC control unit S21-9 | SHG | G-Y | 7C-12 > 7D-36 | Fluid temp. sensor T24-1

Measure at | condition | correct value

- F20-2 PACC to F20-3 SHG | Connected, engine running at N height | 1.48 to 1.85 V
- S21-4 PACC to S20-26 or S22-7 | Idling at 6 MPa, reference only | 1.7 V
- T24 pins 1 to 2 | Ignition OFF, disconnected sensor at 20 °C (68 °F) | 2.45 ± 0.45 kΩ

### Switches

D28 grounds its inputs through pin 4. L4SW and EXI both use SB between 3Q and IX1. D5 switches the GAUGE2 feed. Toyota’s AHC voltage table conflicts with the transfer diagram on L4 polarity. Use the L4 data list and verify D5 before replacing parts. Use S20-26 or S22-7 for ECU voltage reference. Keep clear of the suspension during any powered test. EM0011U AHCS 1/4 and CDL 1 · RM0010U AHC terminals, switch inspection and C1789 step 1.

From | signal | color | through | to

- AHC control unit S21-8 | UPSW | R-Y | direct | Height and ride switches D28-6
- AHC control unit S21-7 | DNSW | L-B | direct | Height and ride switches D28-10
- AHC control unit S21-6 | NSW | LG-R | direct | Height and ride switches D28-9
- AHC control unit S21-5 | TSW1 | L-W | direct | Height and ride switches D28-2
- AHC control unit S21-13 | TSW2 | L-Y | direct | Height and ride switches D28-7
- Ground IF IF | - | W-B | 2D-22 > 4D-8 > 4B-3 | Height and ride switches D28-4
- AHC control unit S20-1 | STP | G-W | 2E-35 > 2D-35 | Stop light switch S5-1
- AHC control unit S20-15 | DOOR | G-Y | 3D-21 > 3E-19 | Body control unit B9-12
- AHC control unit S21-12 | L4SW | B-L → SB → B-L | 3D-6 > 3Q-54 > IX1-5 > 6D-32 > 6D-31 > EB1-3 | Transfer L4 switch D5-1 | Changes after 3Q-54 → SB, IX1-5 → B-L | B-L at both ends. SB from 3Q-54 to IX1-5. D5 closes to the GAUGE2 supply in low range.
- AHC control unit S20-18 | EXI | P-B → SB → P-B | 3D-17 > 3Q-56 > IX1-2 | Center diff. lock indicator D4-2 | Changes after 3Q-56 → SB, IX1-2 → P-B | P-B at both ends. SB from 3Q-56 to IX1-2. D4 closes to ground with the center differential locked.

Measure at | condition | correct value

- S21-8 UPSW / S21-7 DNSW | Ignition ON, press corresponding button | Below 1.5 V
- S21-6 NSW | Ignition ON, OFF switch pressed / released | Below 1.5 V / 9 to 14 V
- S21-5 TSW1 | Ignition ON, Comfort or Normal / Sport 1 or 2 | Below 1.5 V / 9 to 14 V
- S21-13 TSW2 | Ignition ON, Normal or Sport 1 / Comfort or Sport 2 | Below 1.5 V / 9 to 14 V
- S20-1 STP | Ignition ON, brake pedal down / released | 9 to 14 V / below 1.5 V
- S20-15 DOOR | Ignition ON, a door open / all closed | Below 1.5 V / 9 to 14 V
- S21-12 L4SW | AHC data list, L4 / H4 | ON / OFF
- S20-18 EXI | Ignition ON, center lock indicator on / off | Below 1.5 V / 9 to 14 V

### Speed, steering and lights

The skid control ECU sends front speed pulses. The combination switch supplies SS2. At the meter, HI, NR and LO change to SB after IU2 and VN after 3Q. Keep probes away from the SRS and secure a recorder before any road test. Use S20-26 or S22-7 for ECU voltage reference. EM0011U AHCS 4 to 5 · RM0010U AHC terminals.

From | signal | color | through | to

- AHC control unit S20-3 | SS2+ | R | J8-C > II3-8 | Steering angle sensor C17-4
- AHC control unit S20-16 | SS2− | G-W | J8-A > II3-9 | Steering angle sensor C17-12
- AHC control unit S20-4 | FRO | R-W | 5C-17 > 5D-30 | Skid control ECU A43-24
- AHC control unit S20-17 | FLO | R-Y | 5C-11 > 5D-35 | Skid control ECU A43-25
- AHC control unit S20-12 | MOD4 | R | 5C-20 > 5D-27 | Skid control ECU A43-8
- AHC control unit S20-23 | VN | B-R | 3D-15 > 3B-16 | Skid control ECU A44-12
- AHC control unit S20-2 | REG | B | 2E-36 > 2B-6 > 1B-38 > 1A-40 > EE2-2 | Alternator G1-4
- AHC control unit S20-11 | HI | Y → SB | IU2-5 | Combination meter C13-4 | Changes after IU2-5 → SB | Y to IU2-5. SB from IU2-5 to the combination meter.
- AHC control unit S20-10 | NR | Y-B → SB | IU2-4 | Combination meter C13-5 | Changes after IU2-4 → SB | Y-B to IU2-4. SB from IU2-4 to the combination meter.
- AHC control unit S20-9 | LO | Y-R → SB | IU2-3 | Combination meter C13-6 | Changes after IU2-3 → SB | Y-R to IU2-3. SB from IU2-3 to the combination meter.
- AHC control unit S20-23 | VN | B-R → SB | 3D-15 > 3Q-22 | Combination meter C13-7 | Changes after 3Q-22 → SB | B-R to 3D-15. SB from 3Q-22 to the combination meter.
- AHC control unit S21-14 | TS | W | 3D-4 > 3E-9 > 7B-1 > 7B-2 | Diagnostic connector D7-12
- AHC control unit S21-15 | TC | P-B | 4B-2 > 4D-12 > 7B-3 > 7B-5 | Diagnostic connector D7-13
- AHC control unit S21-16 | SIL | V-W | 4B-1 > 4D-18 > 7B-6 > 7B-8 | Diagnostic connector D7-7

Measure at | condition | correct value

- S20-3 SS2+, S20-16 SS2− | Ignition ON, slowly turn wheel | 0 to about 5 V pulses
- S20-4 FRO, S20-17 FLO | Record at about 20 km/h (12 mph) in a safe area | Pulses
- S20-12 MOD4 | Ignition ON | 0 to about 5 V pulses
- S20-2 REG | Ignition ON, engine off / idling | Below 1.5 V / 9 to 14 V
- S20-11 HI, S20-10 NR, S20-9 LO, S20-23 VN | Ignition ON, respective light on / off. VN drives OFF | 9 to 14 V / below 1.5 V
- S21-15 TC, S21-14 TS, S21-16 SIL | Ignition ON, no tester or jumper | 9 to 14 V each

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
