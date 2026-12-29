# Automatic transmission

The A750F is a 5-speed automatic. The torque converter passes the engine power through fluid. Three planetary gear sets make the speeds. Clutches connect gears to the input shaft, and brakes hold gears still. The engine ECU chooses them with electric oil valves (solenoids).

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

## Where the values come from

Sources and limits
U.S. 2006 Land Cruiser. Use the links under each repair for 2006 RM0010U articles, fastener maps and limits. See the fluid procedure (RM0000013BU004X), temperature bulletin and owner’s manual pp. 130, 137 to 143 and 342. The archived 2006 level article stops before final closure. The refill plug reference comes from RM1071U AT-3-3 and the 2005 repair procedure.
For diagnostics use the symptom matrix (RM000000W7300GX), fail-safe chart (RM000000O8L00GX), DTC chart (RM000000W7100FX), shift conditions (RM000000W7900FX) and No. 2 temperature and lock-up article (RM0000012XR003X). Follow the individual code tests. The summary chart has conflicting entries for P0977, P0985 and P2743. The wiring reference is 2006 EM0011U.
NCF275U p. 89 supplies gear teeth, disc and sprag counts. Normal shift commands follow the 2006 fail-safe chart. Clutch application and P/N commands also use the earlier A750F chart in RM1071U AT-3. The animation simplifies free rotation, converter slip, shift transients and unloaded parts. The stator and clutch packs illustrate function. The front planets use 22 inner teeth and 21 outer teeth from the 2006 table. SP2 reads the parking gear. Its pockets, shaft splines and tooth profiles are visual estimates. Use Toyota drawings and gauges for actual fits.

## Operation

**P**  
A pawl holds the transmission output. If the transfer is in N the wheels can still turn. Keep the transfer fully engaged in H or L and set the parking brake before letting the truck rest in P.

**R**  
Clutch C3 turns the front sun gear. Brake B4 holds the center carrier, so the center gear set turns the sun shaft backward. The output shaft turns backward at about one third of the input speed.

**N**  
No drive clutch connects the input to the wheels. The truck can roll. The animation shows the free gear sets at rest.

**1**  
Clutch C1 turns the sun shaft. The one-way clutch F3 stops the center carrier from turning backward, so the rear gear set gives its lowest speed. When you lift your foot, F3 lets go. In range L, brake B4 also holds, and the engine slows the truck.

**2**  
Brake B3 now holds the outer ring of F2. F1 and F2 together stop the front ring gear. The center carrier starts to turn, and the output shaft turns faster than in 1st.

**3**  
Clutch C3 turns the front sun gear too. The front ring gear now turns slowly forward and speeds up the center carrier. Brake B3 is still on, but it carries no load.

**4**  
Clutches C1 and C2 tie the sun shaft and the center carrier to the input shaft. All gears turn as one block, so the output has the speed of the input. C3 and B3 are also on, but they carry no load.

**5**  
Clutch C2 turns the center carrier, and brake B1 holds the front carrier. The sun shaft and output now turn faster than the input. Try the lock-up button to see the converter couple the engine and input.

## Checks, limits and tables

Turn the gears
Choose a gear while the transmission turns. The converter shell follows the engine, the turbine drives the input shaft. Watch the two speeds match when you select 5th and switch on lock-up. Slip is exaggerated for visibility.
Turn slowly Show 5th lock-up
The converter hub turns the inner pump gear. In the front pump view, watch the offset outer gear follow it. In the planet view the rings and carriers are hidden so you can follow each pinion. Compare P and D to see the pawl release the parking gear next to sensor SP2.
Drive plate Converter internals Front pump Gear train Planets Park pawl Valve body Whole transmission
Power paths
Position | Ratio | Under load | Shift solenoids
P | - | Pawl | S1, SL2
R | 3.224 | C3, B1, B4, F1 | S1, SL2
N | - | - | S1, SL2
1 | 3.520 | C1, F3 | S1, SL2
2 | 2.042 | C1, B3, F1, F2 | S1, S2, SL2
3 | 1.400 | C1, C3, F1 | S2, SL2
4 | 1.000 | C1, C2 | SL2
5 | 0.716 | C2, C3, B1 | SR, SL1
D gears assume normal shifts and positive drive. B3 also applies without carrying torque in 3rd to 5th. C3 does the same in 4th. The manual valve changes the hydraulic path even when solenoid commands match.
SLT modulates line pressure. Its highlight represents continuous control. SLU controls converter lock-up. At normal fluid temperature this can occur in 5th in D and in 4th in range 4. The ECM may also permit controlled slip. The buttons illustrate separate conditions.
Drive plate, converter and front pump
Eight bolts clamp the drive plate between the spacers at the crankshaft. Six different bolts through its outer lands secure the converter. The removable cover below the engine exposes one setting bolt at a time. The dark head distinguishes the first bolt for illustration. Its clock position is arbitrary.
The turbine drives the input shaft through splines. The stator is shown at rest. Its one-way clutch allows it to overrun. The pump view hides the stator support, shaft and converter to expose both gears. In this model nine inner lobes drive ten outer pockets. Use the actual markings and Toyota’s pump inspection procedure (RM0000013F7005X) for clearances.
The engine axis continues through the pump. The illustration changes to the estimated gearbox slope inside the drum. A real input shaft runs straight. Never infer installation depths or angles from the model.
What is inside the A750F
Set | Sun | Planet teeth | Ring
Front | 40 | 22 inner, 21 outer | 91
Center | 31 | 23 | 77
Rear | 25 | 19 | 63
Friction discs by pack. C1, C2 and C3 use 7, 6 and 5. B1 to B4 use 4, 3, 4 and 8. The three one-way clutches F1, F2 and F3 have 18, 25 and 26 sprags.
These are the 2006 VVT-i counts in NCF275U p. 89. Toyota increased C1, C2 and B1 by one disc each. The brake stack (RM0000013F0002X) and clutch stack (RM0000013FE004X) articles in this copy of RM0010U still list the earlier counts. Before an overhaul, verify the installed unit, parts and clearance procedure with Toyota.
Checks and limits
Service | 2006 A750F
Fluid | Toyota Genuine ATF WS only
Dry capacity | 10.4 L (11.0 US qt)
Drain reference | Up to 3.0 L (3.2 US qt). Use the level check.
After filling the pan to the standpipe | Choose one addition per repair.
Pan or drain plug | +1.7 L (1.8 US qt)
Valve body | +4.3 L (4.54 US qt)
Torque converter | +5.4 L (5.71 US qt)
Factory-filled new unit | Confirm fill, circulate and adjust.
Level check | 36 to 46 °C (97 to 115 °F) in detection mode. A/T OIL TEMP steady. Idle in P.
Mean engagement delay | D under 1.2 s, R under 1.5 s. Workshop test at 50 to 80 °C.
Drive plate and converter runout | Maximum 0.20 and 0.30 mm respectively.
Use the cited fluid procedure for the sequence. A drain reference and a static addition are different quantities. Confirm the side refill plug torque before opening it.
Conflicting shop test limits
Use current Toyota service data for this VIN before testing or interpreting readings. Two articles disagree with the service table. Do not attempt a stall test from these values.
Test | Test article | Service table
Stall speed, rpm | D 2,050 to 2,350 | D and R 2,150 ± 150
Idle D, kPa | 361 to 421 | 362 to 420
Idle R, kPa | 495 to 576 | 500 to 580
Stall D, kPa | 1,236 to 1,332 | 1,360 to 1,460
Stall R, kPa | 1,229 to 1,349 | No value
Compare mechanical test RM000000W7A00FX and hydraulic test RM000000W7B00FX with service data RM000001EUG000X.
Use the driveline view for P0818 and P2772. Save codes and freeze frames before clearing anything. A code names a monitored fault and further tests are required before replacing parts.

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Look at the fluid level

**B · Earlier U.S. or related-model evidence**

RM0010U · A750F level and fill. B exception for final closure

With the truck secured and level, use Toyota Genuine ATF WS. Read the A/T OIL TEMP warning lamp in detection mode or confirm A/T OIL TEMP 1 with the Toyota tester in that mode. Check at idle in P, 36 to 46 °C. Verify the refill plug closure before starting.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

RM0000013BU004X steps 1 to 6 and T-SB-0129-08, Land Cruiser 2UZ-FE row, supersede older temperature data. OM60B63U p. 342 gives a drain reference. Toyota’s 2006 fluid article ends at step 6(c)(7). The final refill plug torque and closing sequence come from RM1071U AT-3-3 and the 2005 instructions. Confirm this B item against current Toyota information for the VIN before loosening a plug. Use the forum for access photos only.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

1. Park level with the transfer in H, selector in P, brake set and wheels secured. Disable AHC before lifting. Support the truck level for the entire check. Keep an operator at the controls. Use only Toyota Genuine ATF WS. · RM0000013BU004X Step 1
2. Confirm access to the WS plug on the left and verify final closure before draining. RM1071U AT-3-3 gives 39 N·m for the refill plug. This B value needs VIN-specific Toyota confirmation. The two plugs on the pan serve different purposes. The recessed hex checks overflow. The external hex on the bottom drains the pan. · AT05-fill AT-3-3 · verify before work
3. After a pan drain, valve-body job or converter removal, start with the static fill. For a level check or a confirmed factory-filled new transmission, skip to circulation. After hose or output seal work, use Toyota step 3 and confirm the required charge first. Stop if the initial charge is unknown. · RM0000013BU004X Step 1
4. Static fill only. Engine off. Open the refill and overflow plugs. Keep the drain plug installed. Pump WS through the side port until fluid trickles from the standpipe. Limit nozzle insertion to 30 mm (1.2 in) to protect moving parts. · RM0000013BU004X Steps 2(a) to (b)
5. Temporarily close the overflow. Add the one amount for the job through the side port. Use 1.7 L for pan or drain plug removal, 4.3 L for valve-body removal or 5.4 L for converter removal. These are additions after filling to the standpipe. Never add them together. · RM0000013BU004X Steps 2(c) and 3(a)
6. Reinstall the refill plug before starting. If the full addition would not fit, idle with A/C off, hold the brake, shift through every range and return to P. Idle 30 seconds. Stop the engine to add only the remainder, then replace the plug. · RM0000013BU004X Steps 3(b) to (c)
7. Circulation. With both plugs installed, start below 30 °C (86 °F) ATF temperature. Switch the A/C off. Apply the foot brake, idle through the ranges slowly and return to P. Follow Toyota’s circulation step toward 36 °C, then switch off to set up detection mode. · RM0000013BU004X Step 4
8. Use one detection method. With the Toyota tester, connect at DLC3 with ignition off. Switch ON and select TC/TE1 in Enhanced OBD II active tests. Read A/T OIL TEMP 1. Start preferably at or below 36 °C. At 46 °C or higher switch off and cool. Activate TC/TE1, then start with A/C, audio and lights off. · RM0000013BU004X Step 5(a)
9. Without the tester, verify the DLC3 face first. With power off use Toyota jumper 09843-18040 between 13 (TC) and 4 (CG) only. Start with electrical loads off. Other indicators can blink diagnostic codes. Stop if the connector or terminal numbering is uncertain. · RM0000013BU004X Step 5(b)
10. Either method. Hold the foot brake throughout. Move slowly from P to L and back to P. Select D and alternate N and D within 1.5 seconds per cycle for at least 6 seconds. Check for the A/T OIL TEMP lamp to light for two seconds and go out. · RM0000013BU004X Steps 5(c) to (d)
11. Return to P with the engine idling. Turn off the active test or remove the jumper. Keep everyone clear during shifts. If detection mode did not confirm, stop and repeat the setup. The D range indicator is not the level lamp. · RM0000013BU004X Steps 5(e) to (g)
12. Check with A/T OIL TEMP steadily lit in detection mode. The 2006 range is 36 to 46 °C (97 to 115 °F). Work inside that window. If the lamp blinks, the display reaches 46 °C or their readings disagree, stop, let it cool and recheck the setup. · T-SB-0129-08 p. 3
13. With engine idling in P, truck level and secure, remove only the overflow plug. Use a catch pan and eye protection. Allow excess to slow to a trickle in the temperature window. Ignore the small initial spill from the tube itself. If the temperature leaves range, close the plug before shutdown, cool and repeat the check. · RM0000013BU004X Steps 6(a) to (c)
14. If dry, reinstall the overflow plug and stop the engine. Through the side port, nozzle no deeper than 30 mm, add 0.4 L (400 mL, about 0.42 US qt) and refit the plug. The printed 0.21 US qt conflicts with the liters in Toyota’s line. Use the metric amount. Re-establish idle and detection mode, then recheck overflow in range. If it remains dry or leaks, investigate before driving. · RM0000013BU004X Step 6(c) · use liters
15. At a trickle, with the engine still idling, fit a new gasket and tighten the overflow plug to 20 N·m (15 ft·lbf). Stop the engine. · RM0000013CL002X Pan illustration
16. If the side plug was disturbed, fit its new O-ring and use the verified closure torque. The earlier U.S. manual gives 39 N·m (29 ft·lbf) here. Check for leaks. Lower safely and restore normal height control before driving. · AT05-fill AT-3-3 · verify by VIN

#### Scope and references

Replaced 2004 service amounts and the D-lamp test. Checked 2006 limits against the 2008 bulletin. Corrected the quart conversion and identified the WS plug O-ring. The pan plate confirms both bottom plugs at 20 N·m. Toyota’s 2006 fluid article ends at step 6(c)(7). The final refill plug torque and closing sequence come from RM1071U AT-3-3 and the 2005 instructions. Confirm this B item against current Toyota information for the VIN before loosening a plug.

- RM0000013BU004X · Automatic Transmission Fluid • Adjustment
- RM000001F8V000X · A750F Automatic Transmission • Lubricant
- RM0000013CL002X · Valve Body Assembly • Components
- RM000000U9U009X · Automatic Transmission System • Precaution
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- T-SB-0129-08 · ATF inspection temperature • Land Cruiser 2006 row, p. 3
- AT05-fill · 2005 Land Cruiser • Refill plug, O-ring and closure • B
- [MUD-AT06](<https://forum.ih8mud.com/threads/2006-transmission-fluid-service.986727/>) · 2006 fluid service • Access photographs only
- [MUD-A750](<https://forum.ih8mud.com/threads/ws-atf-flush-procedure.447398/>) · WS service • Access and plug identification only
- [AT-plug](<https://www.toyotapartsdeal.com/oem/toyota~plug~w~head~straight~screw~for~transmission~90341-18059.html>) · 90341-18059 • Refill plug and seal identification
- [AT-pan](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/transmission_case_oil_pan_atm.html>) · 2006 Land Cruiser • Case and oil pan catalog
- [AT-adapter](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/extension_housing_atm.html>) · 2006 Land Cruiser • Extension housing catalog

### Replace the oil strainer and clean the pan

**A · 2006 U.S. Toyota reference**

RM0010U · A750F oil pan and strainer

Catch the fluid still in the pan and strainer after draining. Keep lint and grit out. Prepare the A750F level check and verify the separate refill plug closure before starting.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

Removal 1 to 4, installation 3 to 8 and unit reassembly 48 to 50. Use the separate level check, including its B exception for the refill plug.

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Record DTCs, freeze frames and settings. Secure the truck in P and H, set the brake, chock the wheels and switch off AHC before lifting. Switch off the ignition, disconnect battery negative and wait at least 90 seconds. · RM0000013CM003X Step 1
2. Keep the truck level on a locked lift or correctly placed stands. Let the ATF and exhaust cool. Confirm access to the WS plug on the left and verify final closure before draining. RM1071U AT-3-3 gives 39 N·m for the refill plug. This B value needs VIN-specific Toyota confirmation. · RM0000013CL002X Pan illustration
3. Drain into a clean pan using the external hex on the bottom. Save a sample. Discard the gasket. Leave the recessed overflow plug in place. · RM0000013CM003X Step 2(a)
4. Fit a new gasket and reinstall the drain plug at 20 N·m (15 ft·lbf). · RM0000013CM003X Step 2(b)
5. Support the pan. Remove the 20 bolts and lower it with its four magnets. Expect residual fluid. Remove the old gasket without damaging either sealing surface. · RM0000013CM003X Step 3(a)
6. Record the four magnet locations before lifting them. Check the pan and use the magnets to identify wear. Steel may come from bearings, gears or clutch plates. Brass can indicate bushings. Investigate chips or heavy debris before proceeding. · RM0000013CM003X Step 3(b)
7. Catch more fluid. Remove the four bolts and lower the strainer. Account for its old O-ring so that a second seal cannot stack in the bore. · RM0000013CM003X Step 4
8. Lubricate a new strainer O-ring with clean ATF WS. Fit it to the strainer, seat the neck in the valve body and tighten the four bolts to 10 N·m (7 ft·lbf). · RM0000013CK003X Step 3
9. Clean the pan and magnets. Keep grit and lint out. Use the four original magnet positions shown in unit reassembly step 49. Check the standpipe. Leave both gasket faces clean, dry and undamaged. · RM0000013F0002X Step 49
10. Seat a new pan gasket without adhesive. Start all 20 bolts by hand and tighten evenly to 4.4 N·m (39 in·lbf). Use an inch-pound or suitable low-range torque wrench. · RM0000013CK003X Step 4
11. Reconnect battery negative. Keep the engine off until the static fill is complete. Follow Toyota’s initialization procedure, deferring movement until reassembly, level and leak checks are complete. A pan or valve-body service alone does not call for a transmission memory reset. · RM0000018UQ000X Step 1 · applicable settings after reconnection
12. Open “Look at the fluid level”. Fill to the overflow with the engine off, close it temporarily, then add 1.7 L of WS for this job. Complete circulation and the 36 to 46 °C level adjustment. Verify plug closures, leaks and operation before driving. · RM0000013BU004X Steps 1 to 6

#### Related repairs

- [Automatic transmission](trn.md) · Look at the fluid level

#### Scope and references

Verified drain torque, 20 pan bolts, four magnets and their layout, four strainer bolts, new gasket, O-ring lubrication, initialization and refill. Replaced the earlier 1.3 L instruction.

- RM0000013CL002X · Valve Body Assembly • Components
- RM0000013CM003X · Valve Body Assembly • Removal
- RM0000013CK003X · Valve Body Assembly • Installation
- RM0000013F0002X · Automatic Transmission Unit • Reassembly
- RM000000U9U009X · Automatic Transmission System • Precaution
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000013BU004X · Automatic Transmission Fluid • Adjustment
- T-SB-0129-08 · ATF inspection temperature • Land Cruiser 2006 row, p. 3
- [AT-pan](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/transmission_case_oil_pan_atm.html>) · 2006 Land Cruiser • Case and oil pan catalog

### Replace a solenoid

**A · 2006 U.S. Toyota reference**

RM0010U · A750F valve body and shift solenoids

Workshop bench work. Follow the 2006 valve-body removal route. Map the clamp bolts before removal. Two Toyota pages reverse their length key. S1 uses 6.4 N·m and S2 uses 10 N·m.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

Use RM0000013CO003X and RM0000013FH003X for S1. The individual row at the end of RM000001EUH000X agrees, despite a different grouped row. For the temperature leads use the valve body installation and unit reassembly drawings together. If positions were lost or lengths disagree, stop for current VIN-specific guidance. The linked level check has a B exception for closure.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Save codes and freeze frames before disconnecting power. Identify the solenoid with Toyota’s chart. A performance code can also indicate a sticking valve body, hydraulic loss or internal slip. Check the circuit, fluid condition and level first. · RM000000W7100FX Chart and diagnostic notes · select the actual code
2. Open the two valve body plates before starting. Prepare a clean bench and a bolt template. Photograph both clamp positions, colors and lengths as removed. The wire and valve-body chapters disagree on which length goes where. · RM0000013CL002X Plates 1 to 2 · wire clamp hardware
3. Record DTCs, freeze frames and settings. Secure the truck in P and H, set the brake, chock the wheels and switch off AHC before lifting. Switch off the ignition, disconnect battery negative and wait at least 90 seconds. · RM0000013CM003X Step 1
4. Keep the truck level on a locked lift or correctly placed stands. Let the ATF and exhaust cool. Confirm access to the WS plug on the left and verify final closure before draining. RM1071U AT-3-3 gives 39 N·m for the refill plug. This B value needs VIN-specific Toyota confirmation. · RM0000013CL002X Pan illustration
5. Drain into a clean pan using the external hex on the bottom. Save a sample. Discard the gasket. Leave the recessed overflow plug in place. · RM0000013CM003X Step 2(a)
6. Fit a new gasket and reinstall the drain plug at 20 N·m (15 ft·lbf). · RM0000013CM003X Step 2(b)
7. Support the pan. Remove the 20 bolts and lower it with its four magnets. Expect residual fluid. Remove the old gasket without damaging either sealing surface. · RM0000013CM003X Step 3(a)
8. Record the four magnet locations before lifting them. Check the pan and use the magnets to identify wear. Steel may come from bearings, gears or clutch plates. Brass can indicate bushings. Investigate chips or heavy debris before proceeding. · RM0000013CM003X Step 3(b)
9. Catch more fluid. Remove the four bolts and lower the strainer. Account for its old O-ring so that a second seal cannot stack in the bore. · RM0000013CM003X Step 4
10. Mark both temperature leads and remove the two clamp bolts. Release the temperature sensors. Label and unplug all seven solenoid connectors by their housings. Secure the inner harness clear. In this view it is moved aside for visibility. · RM0000013CM003X Step 5
11. Support the valve body. Mark all 19 bolts in place for the 25 and 36 mm lengths. The letters on Toyota’s two bolt diagrams change. Use each diagram only with its own key. · RM0000013CM003X Step 6
12. Remove the 19 bolts and lower the assembly, watching how the manual valve engages the selector pin. Remove and account for the three drum seal gaskets. Protect the open passages. · RM0000013CM003X Step 6
13. Bench view. Use the factory plate for each valve. Keep every clip, spring and pin with its bore. Keep solvent and residue out of electronics. Follow Toyota’s cleaning and ATF lubrication precautions. Replace used O-rings and gaskets. · RM0000013CN003X Step 1
14. For SLT and SL1, remove their one plate bolt, lock plate and two pins, then withdraw the valves. Do the same for the SLU and SL2 pair with its own plate and two pins. · RM0000013CN003X Steps 1(a) to (b)
15. Keep the linear valves indexed to their bores. To remove SR take out its two bolts. S1 and S2 have one bolt each. Preserve the original positions and lengths. · RM0000013CN003X Steps 1(c) to (e)
16. Fit the correct replacement O-rings on S2 and S1 and lubricate as specified. Seat S2 first and tighten its bolt to 10 N·m. Seat S1 next. Its bolt takes 6.4 N·m. · RM0000013CO003X Steps 1(a) to (b)
17. Seat SR and tighten its two bolts to 6.4 N·m each. Use a torque wrench suited to these low values. · RM0000013CO003X Step 1(c)
18. Fit SLU and SL2. Secure both with two straight pins and their lock plate. Tighten the plate bolt to 6.4 N·m. · RM0000013CO003X Step 1(d)
19. Fit SLT and SL1, both straight pins and their plate. Tighten the bolt to 6.4 N·m. · RM0000013CO003X Step 1(e)
20. Before seating the valve body, fit three new drum seals to the case. Engage the selector lever pin in the manual valve slot. Confirm the seals and pin stay in place. Never draw a misaligned assembly in with the bolts. · RM0000013CK003X Steps 1(a) to (b)
21. Use the 19-bolt diagram in RM0000013CK003X step 1 only with its key. A marks the three 36 mm bolts and B the sixteen 25 mm bolts. The unit reassembly plate swaps the letters. Return each bolt to its mapped hole. Tighten to 11 N·m. · RM0000013CK003X Step 1(c) · bolt diagram
22. Connect all seven solenoids, route the harness in its clips and seat both temperature sensors with their clamps. Check that wires cannot be pinched by the strainer. · RM0000013CK003X Step 2
23. Check the original clamp locations. Valve-body installation step 2 and unit reassembly step 47 show A by orange at 12 mm and 10 N·m, B by blue at 36 mm and 11 N·m. The wire chapter reverses the lengths. If uncertain, stop and verify with Toyota before tightening. · RM0000013F0002X Step 47 · clamp diagram
24. Lubricate a new strainer O-ring with clean ATF WS. Fit it to the strainer, seat the neck in the valve body and tighten the four bolts to 10 N·m (7 ft·lbf). · RM0000013CK003X Step 3
25. Clean the pan and magnets. Keep grit and lint out. Use the four original magnet positions shown in unit reassembly step 49. Check the standpipe. Leave both gasket faces clean, dry and undamaged. · RM0000013F0002X Step 49
26. Seat a new pan gasket without adhesive. Start all 20 bolts by hand and tighten evenly to 4.4 N·m (39 in·lbf). Use an inch-pound or suitable low-range torque wrench. · RM0000013CK003X Step 4
27. Reconnect battery negative. Keep the engine off until the static fill is complete. Follow Toyota’s initialization procedure, deferring movement until reassembly, level and leak checks are complete. A pan or valve-body service alone does not call for a transmission memory reset. · RM0000018UQ000X Step 1 · applicable settings after reconnection
28. Open “Look at the fluid level”. Fill to the overflow with the engine off, close it temporarily, then add 4.3 L of WS for this job. Complete circulation and the 36 to 46 °C level adjustment. Verify plug closures, leaks and operation before driving. · RM0000013BU004X Steps 1 to 6
29. Read fault codes again. Use the confirmation test for the repaired circuit at a suitable test facility only when safe. A recurring code requires diagnosis before further use. · RM000000W7100FX DTC table · follow the individual circuit link

#### Related repairs

- [Automatic transmission](trn.md) · Replace the oil strainer and clean the pan
- [Automatic transmission](trn.md) · Look at the fluid level

#### Scope and references

Removed the unsupported in-place shortcut. Cross-checked both disassembly routes, new seals, lock pins, manual valve engagement, fastener maps and torques. The A/B labels on the 19-bolt diagrams switch with the captions. The temperature clamp conflict remains.

- RM000000U9U009X · Automatic Transmission System • Precaution
- RM000000W7100FX · Automatic Transmission System • Diagnostic Trouble Code Chart
- RM0000013CL002X · Valve Body Assembly • Components
- RM0000013CM003X · Valve Body Assembly • Removal
- RM0000013CN003X · Valve Body Assembly • Disassembly
- RM0000013CO003X · Valve Body Assembly • Reassembly
- RM0000013CK003X · Valve Body Assembly • Installation
- RM0000013FF003X · Valve Body • Components
- RM0000013FH003X · Valve Body • Reassembly
- RM0000013F0002X · Automatic Transmission Unit • Reassembly
- RM0000013BZ003X · Transmission Wire • Installation
- RM000001EUH000X · A750F Automatic Transmission • Torque Specifications
- RM0000018UQ000X · Repair Instruction • Initialization
- RM0000013BU004X · Automatic Transmission Fluid • Adjustment
- T-SB-0129-08 · ATF inspection temperature • Land Cruiser 2006 row, p. 3

### Replace a speed sensor

**A · 2006 U.S. Toyota reference**

RM0010U · NT and SP2 speed sensors

Identify NT and SP2 before testing. The gear-driven speedometer sender on the transfer is a different part.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

Use the speed sensor plate with step 2 of removal and installation. Step 1 describes the separate gear-driven speedometer sender. Follow P0717 or P0722 for the affected circuit. For V2 stop and confirm current Toyota guidance for this VIN. Compare RM0000013BV002X step 1(d) at 16 N·m with RM0000018CZ000X step 27 at 11 N·m. Compare the live fields in RM000000W7E00IX step 1(g) with the applicable DTC article.

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Electrical tests**  
Follow the specified connector face, meter range, key position and disconnection state. Use appropriate protected leads. Never apply battery power to a signal pin or perform resistance tests on a live circuit. RM000000UZ300CX

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Record codes and freeze frames first. P0717 points to NT. P0722 points to SP2. Secure the truck, switch off and let the exhaust cool. Support the truck correctly if raised. · RM0000018N9003X NT circuit
2. NT uses T17 on the left toward the front. Check that the sensor sits flush and the connector is fully engaged before removal. · RM0000013BX002X NT location
3. SP2 uses V3 on the right toward the rear. Check seating and wiring here for output speed faults. SP2 reads the parking gear. The separate gear-driven V2 sender is on the transfer. · RM0000012TD004X SP2 circuit
4. With ignition off and the affected connector unplugged, measure the sensor across its own pins 1 and 2. Both NT and SP2 should read 560 to 680 Ω at 20 °C (68 °F). If in range, check the harness and ECM signal using the DTC procedure before buying parts. · RM0000013BW002X Steps 1 and 2
5. The illustration moves both units to show the two locations. Unplug and remove only the sensor being serviced. Remove its single bolt, pull the sensor straight out and discard its O-ring. Keep dirt out of the bore. · RM0000013BY002X Step 2
6. Coat the new O-ring with ATF, fit it and seat the sensor completely by hand. Torque the retaining bolt to 5.4 N·m (48 in·lbf). Reconnect the plug and verify the lead is secure. · RM0000013BV002X Step 2
7. Leave the separate V2 sender in place. If it needs service, first resolve a torque conflict with current Toyota information for the VIN. The speedometer procedure gives 16 N·m for its bolt and the transfer procedure gives 11 N·m. · RM0000018CZ000X Step 27 · compare torque
8. Check for leaks and restore normal height on the ground. Secure the truck with chocks and parking brake. With the wheels stopped, SPD (SP2) should read zero. At warm idle in N with lock-up off, SPD (NT) should be close to engine rpm. Check P0717 or P0722 for the circuit under test. For any road check, use a passenger or logger. · RM000000W7E00IX Step 1(g) · SPD (NT) and SPD (SP2)

#### Related repairs

- [Automatic transmission](trn.md) · Look at the fluid level

#### Scope and references

Checked IDs, resistance, sensor locations and O-rings. NT and SP2 use 5.4 N·m each. The speedometer and transfer procedures disagree on the separate V2 fastener. Verified SPD (NT) and SPD (SP2) against Data List step 1(g). The ECM terminal table applies to circuit checks.

- RM0000013BX002X · Speed Sensor • Components
- RM0000013BY002X · Speed Sensor • Removal
- RM0000013BW002X · Speed Sensor • Inspection
- RM0000013BV002X · Speed Sensor • Installation
- RM0000018N9003X · Automatic Transmission System • P0717
- RM0000012TD004X · Automatic Transmission System • P0722
- RM000000W7400FX · Automatic Transmission System • Terminals OF ECM
- RM0000018CX000X · Transfer Assembly • Components
- RM0000018CZ000X · Transfer Assembly • Reassembly
- RM000001EZC000X · HF2A Transfer • Torque Specifications
- RM000000W7E00IX · Automatic Transmission System • Data List / Active Test

### Review a shop stall test

**A · 2006 U.S. Toyota reference**

RM0010U · Workshop stall-test review. Conflicting published limits

Do not attempt a stall test from this walkthrough. The 2006 test page and service table disagree. The truck can surge forward or backward and the transmission can overheat. Use a qualified shop with current Toyota instructions.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

Compare RM000000W7A00FX step 1 with RM000001EUG000X and NCF275U p. 89. Separate hydraulic tests in RM000000W7B00FX do not define the stall-speed procedure.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Stop here for a workshop assessment. A loaded stall test can launch the truck and overheat the ATF. Save the symptoms, fluid level and condition, codes and freeze frames before deciding if testing is justified. · RM000000W7A00FX Step 1 · precautions
2. The 2006 mechanical test lists D and 2,050 to 2,350 rpm. The 2006 specification table lists D and R and 2,150 ± 150 rpm. The mechanical article also contradicts itself on test temperature. Do not combine these procedures. Require current Toyota instructions for this VIN. · RM000001EUG000X Stall speed · compare article
3. The shop needs open, level, high-traction ground, four wheels chocked, sound brakes, parking and service brakes applied, a tester and a second person watching from outside the vehicle path. Stop at once on any movement. The stall-speed article sets a five-second maximum. · RM000000W7A00FX Step 1
4. For a low reading, check engine output and converter stator operation. A reading at least 600 rpm below the confirmed standard warrants converter investigation. A high reading in D can reflect low line pressure, forward clutch slip or a one-way clutch fault. · RM000000W7A00FX Step 1
5. Do not order an F4 clutch from the generic fault list. The 2006 Land Cruiser clutch table lists F1, F2 and F3. Compare with the symptom, time-lag and hydraulic tests. A pressure test has separate tools and criteria. · RM000000W7300GX Diagnostic table

#### Scope and references

Removed the old full-throttle D and R drill. The test chapter and service table conflict on RPM and range. The test page contradicts itself on temperature and cites an F4 absent from the 2006 clutch list.

- RM000000W7A00FX · Automatic Transmission System • Mechanical System Tests
- RM000001EUG000X · A750F Automatic Transmission • Service Data
- RM000000W7B00FX · Automatic Transmission System • Hydraulic Test
- RM000000W6Z00FX · Automatic Transmission System • HOW TO Proceed With Troubleshooting
- RM000000W7300GX · Automatic Transmission System • Problem Symptoms Table
- RM0000013F2002X · Torque Converter Clutch AND Drive Plate • Inspection
- RM000000U9U009X · Automatic Transmission System • Precaution

### Remove the transmission

**A · 2006 U.S. Toyota reference**

RM0010U · Transmission and transfer removal and installation

Workshop lift and rated transmission jack required. Confirm the transfer rod nut torque before teardown. Secure the engine and assembly before unloading any mount. Keep the converter seated during removal and check both clearances before joining the transmission to the engine.

> Secure all wheels and support the truck level. Transfer N or a disconnected propeller shaft defeats Park. Disable height control and stop the engine before lifting. Keep clear of the exhaust, fan, belts, shafts and hot fluid.

Follow RM0000018ZD000X steps 1 to 21 and RM0000018ZB000X steps 1 to 24. For the shield use installation step 7 and plate 2. HF2A removal gives 28 N·m. For the engine covers use step 24. The plate gives 29 N·m. Both values round to 21 ft·lbf. For the reservoir use the dedicated fan installation step 3. The linked ATF check has a B exception for closure. Compare the single cover bolt and six setting bolts in A750F steps 13 and 10 with engine steps 29 to 30. Engine step 28 shows the spacer order. Transmission inspection step 2 gives a different crank bolt procedure. See assembly removal step 14, installation step 9 and unit reassembly step 56 for the distinct elbow joint.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Power and settings**  
Record codes, freeze-frame data and settings first. When a step calls for disconnection, switch off the ignition and lights, isolate the negative cable and wait at least 90 seconds for SRS reserve power. Do not use an external memory saver. Use the initialization instructions after final reconnection, when all required checks and reassembly are complete. Keep the vehicle stationary until it is safe to move. Check the compass if equipped, restore settings and check the moon roof if power was lost with it open. For the factory navigation display, cycle the ignition ON then OFF twice after reconnection. See RM0000018T2000X and owner’s manual p. 32. RM0000018UO000X · RM0000018UQ000X · RM0000018T2000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hot coolant**  
Let the engine and radiator cool completely. Never remove a cap from a hot pressurized cooling system. Collect coolant in a suitable container and keep it away from children and animals. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Engine running**  
Work outdoors away from doors, windows and vents, or use professional exhaust extraction. Keep loose clothing, hands, wires and tools away from the fan, belts and hot surfaces. Keep clear of the underside during any change in height. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Read the assembly, fan, transfer, exhaust and propeller-shaft instructions together. Arrange lifting equipment, engine support, a converter restraint and a helper. Confirm correct fluids, seals and ATF closure before draining. Record DTCs and settings. · RM0000018ZC000X Plates 1 to 3 · preparation
2. Park securely, disable AHC before lifting, switch off, disconnect the negative cable and wait at least 90 seconds. Use the factory lift points and support the truck against movement. Let the engine, transmission and exhaust cool. · RM0000018ZD000X Step 1
3. Remove the air cleaner cap. Release the MAF connection, its wire retainer, air hose and cap clips without straining the duct. Cover the opening and keep dirt out. · RM0000018ZD000X Step 2
4. Confirm the stands or lift carry the load and the jack is clear. Support and remove both main engine under covers. Keep their smaller service doors with them. · RM0000018ZD000X Step 6
5. Follow fan removal. Only when cold, remove the radiator cap and drain the radiator and both block drains. Use separate clean containers for coolant, ATF and transfer oil. Hand-close the radiator drain. Each block drain takes 12.7 N·m. · RM000001BL2000X Step 3
6. Confirm WS refill access. Drain ATF through the pan drain plug, retaining a sample. Keep the overflow plug installed. · RM000001BL2000X Step 4
7. Reinstall the drain plug with a new gasket at 20 N·m. Track fluid loss from the cooler lines separately. · RM000001BL2000X Step 4
8. Disconnect the upper radiator hose. Free the reservoir wire clamp, hose, two bolts, tank and grommet. · RM000001BL2000X Steps 5 to 6
9. Remove two nuts at the shroud clamps on the discharge line and two bolts at the wire brackets. Leave refrigerant lines sealed. Unclip both ATF hoses from the shroud. With the belt still on, loosen the four coupling-to-bracket nuts at the fan pulley. · RM000001BL2000X Step 7
10. Relieve the tensioner counterclockwise and slip off the drive belt. The tensioner pulley bolt is left-hand threaded. Keep clear of the spring-loaded arm. · RM000000W6S003X Step 1(a) and hint · left-hand pulley bolt
11. Remove the three shroud bolts and the four loosened fan pulley nuts. Lift the fan with its coupling, pulley and shroud together, protecting the radiator core. Keep the blade attached to the coupling. · RM000001BL2000X Step 7
12. At the upper harness connection in removal step 4, release the connector lock, disconnect that connector and both additional transmission wire plugs, then release the clamp. Mark each position. · RM0000018ZD000X Step 4
13. Remove the transfer knob. Use a protected trim tool to free the six upper console panel clips. Label and unplug any attached switch leads. Lift the panel, remove all four boot bolts and free the transfer boot. · RM0000018ZD000X Step 5
14. Follow the exhaust procedure. Let the exhaust cool. Unplug and remove the heated oxygen sensors between the catalyst bricks, right then left, with SST 09224-00010. Identify each bank. Support and release the tailpipe and center section, then the No. 2 crossover. Discard disturbed joint gaskets, nuts and tail clamp. · RM0000018YE000X Steps 1 to 5
15. Leave both upstream air-fuel ratio sensors on the manifolds and protect their leads. Support both front pipes. Remove three nuts per manifold, then lower the front pipes with their converters. Discard the gaskets and nuts. · RM0000018YE000X Steps 6 to 7
16. Prevent rolling independently of Park. Matchmark both ends of the front propeller shaft. Support the shaft as you undo four nuts and washers at each flange. Retain the loose bolts and preserve slip-joint phasing. · RM0000018QS000X Step 2
17. Mark and support the rear propeller shaft in the same manner. Remove the four fasteners at each end and lower the shaft. Keep the two sets of flange hardware separate. · RM000001AMB000X Step 1
18. Remove the clip and pin at the floor-shift control rod. Before removing the transfer shift rod nut, confirm its refit torque by VIN. The automatic and transfer chapters disagree. Then disconnect both rods and preserve the linkage settings. Treat the transmission as free to move. · RM0000018ZD000X Steps 10 to 11
19. At the transmission, unplug the three connectors and release all three harness clamps per step 12. Keep the leads clear of the supports, exhaust and shaft ends. · RM0000018ZD000X Step 12
20. Locate the small steel cover below the rear of the engine. Remove its single bolt and lift off the cover. Toyota also calls this piece the hole plug. Keep the bolt with it. · RM0000018ZD000X Step 13(a)
21. Turn the crankshaft by hand to bring one converter bolt at a time to the opening. Hold the crankshaft pulley bolt with a wrench to undo each one. Mark the distinct first bolt and retain all six spring washers. The cutaway shows all six positions. Never use the starter. · RM0000018ZD000X Step 13(b to c)
22. Mark the two cooler lines. Catch any ATF. Loosen the tube nuts with SST 09023-12701. Remove the shared clamp bolt and clamp, then disconnect both tubes. Cap the openings and support the tubes on the truck. The elbows stay in the case. The illustration hides the tubes after disconnection. · RM0000018ZD000X Step 14(a to c)
23. Unbolt the ground cable from the transfer extension. Keep its terminal and harness clear of the transmission jack and the descending assembly. · RM0000018ZD000X Step 15
24. Secure the engine against tilt and strap the transmission with transfer case to a rated transmission jack. Use Toyota’s illustrated support arrangement with a wood block to protect the pan. Keep the assembly balanced and supported independently of the crossmember. · RM0000018ZD000X Step 16
25. Unload the rear mount. Remove the three protector bolts and the transfer case protector. Verify filler access and drain the transfer as directed for separation. Use a separate container. · RM0000018CW000X Steps 3 to 4
26. Remove the eight crossmember bolts and two mount nuts. Support and lower the crossmember. · RM0000018ZD000X Step 16
27. Remove the four bolts retaining the rear mounting insulator. Record the location of its orientation mark. · RM0000018ZD000X Step 17
28. Lower the rear of the unit just enough for access. Watch the engine, mounts, firewall, hoses and leads. Remove the remaining wire clamp bolt. Verify that no lines or wiring still tie the assembly to the truck. · RM0000018ZD000X Step 18
29. Mark and remove all ten transmission-to-engine bolts. Maintain jack and engine support. Separate rearward without loading the input shaft. Restrain the converter in its housing and lower the complete assembly clear of the vehicle. · RM0000018ZD000X Step 18
30. With the unit stable on a rated fixture, label and remove the harness and hoses per step 19. Remove four bolts. Release one locking connector, five other connectors, six clamps and five hose connections or attachments. Account for the breather and switch leads. · RM0000018ZD000X Step 19
31. With the combined assembly out of the vehicle, support the transfer separately. With its oil drained and harness clear, remove six adapter bolts and separate it rearward and down. The exploded view does not show a removal path. Support the converter as it comes straight out of the transmission. Keep pump drive surfaces clean. · RM0000018ZD000X Steps 20 to 21
32. Inspect the converter on the bench. Use Toyota’s one-way clutch tool and orientation. Check noise history and wear debris. Clean the cooler and lines as specified and investigate contamination. If bolts bottomed against the converter, replace the affected bolt and converter. · RM0000013F2002X Step 1
33. Use a dial indicator. Maximum drive plate runout is 0.20 mm and maximum converter runout is 0.30 mm when temporarily mounted. Follow RM0000013F2002X for reindexing and replacement. Mark orientation and remove the converter from the drive plate. · RM0000013F2002X Steps 2 to 3
34. Leave the drive plate on the crankshaft. Its eight bolts are separate from the six converter bolts. If the plate must come off, stop for current Toyota guidance. The engine procedure gives 49 N·m plus 90°, while the transmission inspection page gives 178 N·m. · RM0000013F2002X Step 2 · torque conflict
35. Seat the converter fully in the transmission, engaging the pump drive. Measure with a straightedge and vernier caliper as illustrated. Drive plate dimension A is 22.28 mm. Converter mounting face recess from the housing face must exceed 17.1 mm. Measure the actual parts. Stop if either check fails. · RM0000018ZB000X Step 2
36. Apply multipurpose grease to the transfer adapter oil seal. Support and seat the transfer squarely without forcing the shafts. Tighten its six adapter bolts to 69 N·m (51 ft·lbf). · RM0000018ZB000X Step 3
37. Restore the five hose connections and harness. Fit six clamps, five connectors and the separate locking connector. Tighten the four attachment bolts to 8.0 N·m (71 in·lbf). Confirm breather routing against the transfer illustration. · RM0000018ZB000X Step 4
38. Raise and align the unit. Keep the converter seated until the mating faces meet. Never draw the case to the engine with bolts. Return all ten bolts to their original holes. Use the installation step 5 plate. The six A bolts take 71 N·m and the four lower B bolts take 37 N·m. · RM0000018ZB000X Step 5
39. Refit the wire clamp bolt. Fit the rear mount with its inscribed mark facing backward. Tighten the four mounting bolts to 59 N·m (43 ft·lbf). · RM0000018ZB000X Steps 5 to 6
40. Reinstall the crossmember. Tighten its eight bolts to 50 N·m (37 ft·lbf) and both nuts to 74 N·m (54 ft·lbf). Confirm the mount and frame support the assembly before withdrawing either support. · RM0000018ZB000X Step 7(a)
41. Close the transfer drain with a new gasket at 37 N·m. On level support refill the transfer slowly with SAE 75W-90 GL-4 or GL-5. Use the transfer oil job, including the five-minute level recheck, new filler gasket and 37 N·m closure. Keep WS separate. · RM0000018HG000X Step 2
42. Return the protector with three bolts. The transmission installation page gives 29 N·m (21 ft·lbf). The transfer chapter gives 28 N·m, also 21 ft·lbf. · RM0000018ZB000X Step 7(b)
43. Restore clean metal contact at the transfer ground cable. Tighten the bolt to 20 N·m. · RM0000018ZB000X Step 8
44. Match each tube to its elbow. Start both tube nuts by hand. Fit the shared clamp and tighten its bolt to 12 N·m. Tighten each tube nut to 34 N·m without SST or 31 N·m with SST 09023-12701 in the illustrated arrangement. These settings apply to tube nuts only. · RM0000018ZB000X Step 9(a to c)
45. Confirm all six converter bolts are the same length with spring washers. Identify the single 90119-09026 first. A750F calls it green, the engine page black. Both finishes appear in the catalog. Stop if uncertain. Hold the crank pulley bolt with a wrench. Install that bolt first, then the other five. Tighten each to 48 N·m. · RM0000018ZB000X Step 10(a) · compare engine 29(b)
46. Check the service opening for loose parts, then refit the flywheel housing under cover. Tighten its single bolt to 18 N·m. · RM0000018ZB000X Step 10(b)
47. Restore the transmission wire with its three clamps and three connectors. Restore the upper connection group and its clamp. Check that the lock is engaged. Check all leads against the removal diagrams. · RM0000018ZB000X Step 11
48. Refit the floor-shift control rod pin and clip. Use the confirmed torque on the transfer rod nut. The A750F chapter gives 12 N·m, the HF2A chart and lever drawing give 14 N·m. Stop if unresolved. Verify detents, indicated positions and wiring. · RM0000018ZB000X Steps 12 to 13
49. Align the rear propeller shaft marks. Reinstall the correct flange hardware and tighten the four nuts at each end to 106 N·m (78 ft·lbf). · RM000001AMC000X Step 1
50. Align the front propeller shaft marks. Tighten four nuts at each flange to 80 N·m (59 ft·lbf). Recheck all shaft attachments. · RM0000018QQ000X Step 1
51. Follow the exhaust installation, right front then left. Use a new gasket and three new nuts at each manifold. Tighten to 62 N·m. Confirm that the air-fuel sensor leads remain clear of the exhaust. · RM0000018YC000X Steps 1 to 2
52. Refit the No. 2 crossover on its ring and center pipe on three rings. Fit new flange gaskets and nuts at each two-bolt joint. Tighten to 40 N·m. · RM0000018YC000X Steps 3 to 4
53. Install the tailpipe with two rings, a new gasket and a new clamp in the illustrated position. Tighten the clamp bolt to 35 N·m. Refit heated oxygen sensors, right then left. Use 44 N·m without SST, or 40 N·m with SST 09224-00010 and a 30 cm wrench as shown. Reconnect. · RM0000018YC000X Steps 5 to 7
54. Fit the transfer boot using four bolts at 5.4 N·m (48 in·lbf). Reconnect the switches and seat all six console clips. Install the transfer knob. · RM0000018ZB000X Step 17
55. Protect the radiator. Set the fan with its coupling, pulley and shroud together. Start all four pulley nuts. Tighten the three shroud bolts to 5.0 N·m and clip both ATF hoses back into place. · RM000001BKZ000X Step 2
56. Route the belt per Toyota’s diagram with the No. 2 idler last. Release tension counterclockwise, fit the belt, seat all ribs and check the tensioner mark. Tighten the four fan pulley nuts to 29 N·m. Refit both wire brackets and discharge line clamps at 5.0 N·m each. · RM000000W6P003X Steps 1(a) to (d) · also see fan installation 2(f) to (h)
57. Seat the grommet and lower tank tab. Refit both tank bolts at 8.0 N·m per fan installation step 3. Restore the reservoir hose, wire clamp and upper radiator hose. Refit the air cleaner cap, hose, clips, harness and MAF plug. · RM000001BKZ000X Steps 3 to 4
58. Before starting, follow the coolant and WS refill jobs for the system actually opened. Distinguish a prefilled new transmission from a drained converter. Never run the engine or pump dry. Reconnect battery negative, then perform the specified initialization. · RM000001BKZ000X Steps 5 to 8
59. If replacing the transmission assembly, engine or ECM, follow RM000000W7F00EX using the Toyota tester’s RESET MEMORY operation and prescribed learning drive. Disconnecting the battery alone cannot do this. Never reset simply to mask a fault. · RM000000W7F00EX Reset memory
60. When safe to run, complete coolant bleeding and level checks. Check for exhaust, coolant, ATF and transfer leaks. Let ATF cool for the correct A750F level procedure if necessary. Check shifter and transfer operation before moving. · RM0000018ZB000X Steps 22 to 23
61. After static checks, refit both engine under covers. Transmission step 24 gives 28 N·m, the plate 29 N·m, both 21 ft·lbf. Lower safely. Restore AHC, verify brake and range operation, then perform the required road checks in a controlled setting. Recheck levels, leaks and codes. · RM0000018ZB000X Step 24

#### Related repairs

- [Automatic transmission](trn.md) · Look at the fluid level
- [4WD, shafts and axles](drv.md) · Remove a propeller shaft

#### Scope and references

Rebuilt in factory order. Added cooling and exhaust dependencies, support points, harness and breather counts, transfer oil, seal, converter checks, distinct bolt groups, unions, mount, initialization and road checks. The 2006 A750F chapter and the HF2A lever drawing disagree on the rod end nut. Hold for VIN confirmation. The converter setting bolts share one length. Toyota specifies the first one as green in A750F and black in the engine article. Catalog 32101A lists both finishes for 90119-09026. Verify by VIN. Leave the eight crank bolts in place until the conflicting settings are resolved. Cooler line nuts, retaining clamp and threaded elbows have three different tightening instructions. Keep both elbows in the case during tube service.

- RM0000018ZC000X · Automatic Transmission Assembly • Components
- RM0000018ZD000X · Automatic Transmission Assembly • Removal
- RM0000018ZB000X · Automatic Transmission Assembly • Installation
- RM0000013F2002X · Torque Converter Clutch AND Drive Plate • Inspection
- RM000001EUH000X · A750F Automatic Transmission • Torque Specifications
- RM000000U9U009X · Automatic Transmission System • Precaution
- RM0000018CW000X · Transfer Unit • Removal
- RM0000018CU000X · Transfer Unit • Installation
- RM0000018CV000X · Transfer Unit • Components
- RM000001EZC000X · HF2A Transfer • Torque Specifications
- RM0000018CR000X · Transfer Shift Lever Assembly • Components
- RM0000018HG000X · Transfer OIL • ON-Vehicle Inspection
- RM000001ATW001X · Instrument Panel Safety PAD • Removal
- RM000001ATU001X · Instrument Panel Safety PAD • Installation
- RM000001BL2000X · FAN • Removal
- RM000001BKZ000X · FAN • Installation
- RM000000W6S003X · Drive Belt • Removal
- RM000000W6P003X · Drive Belt • Installation
- RM000001A4O000X · Coolant • Replacement
- RM0000018YE000X · Exhaust Pipe • Removal
- RM0000018YC000X · Exhaust Pipe • Installation
- RM0000018QS000X · Front Propeller Shaft Assembly • Removal
- RM0000018QQ000X · Front Propeller Shaft Assembly • Installation
- RM000001AMB000X · Rear Propeller Shaft Assembly • Removal
- RM000001AMC000X · Rear Propeller Shaft Assembly • Installation
- RM0000018UQ000X · Repair Instruction • Initialization
- RM000000W7F00EX · Automatic Transmission System • Initialization
- RM000000W7900FX · Automatic Transmission System • Road Test
- RM0000013BU004X · Automatic Transmission Fluid • Adjustment
- T-SB-0129-08 · ATF inspection temperature • Land Cruiser 2006 row, p. 3
- RM000000W6V003X · Engine Assembly • Components
- RM000000W6T003X · Engine Assembly • Installation
- [EPC-3502](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/torque_converter_front_oil_pump_chain_atm.html>) · U.S. catalog • Drive plate, converter and front pump (3502)
- RM0000013F0002X · Automatic Transmission Unit • Reassembly
- [EPC-3514](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/oil_cooler_tube_atm.html>) · U.S. A750F oil cooler tubes • 3514, illustration 356482
- [Toyota90407](<https://autoparts.toyota.com/products/product/elbow-9040716037>) · 90407-16037 • Oil cooler elbow identification

## Symptoms

### No movement in any drive range

1. Secure the truck. Confirm that the transfer is engaged in H or L. In transfer N the wheels can roll even with the transmission in P.
2. Stop if fluid is leaking, there is a grinding sound or engagement is uncertain. Never add throttle to force movement.
3. Read DTCs and verify WS level. Follow the 2006 chart for control linkage, manual valve and parking pawl before internal tests.

### No movement in reverse only

1. Check the range indication, linkage and fluid level. A shop can isolate valve body or reverse pressure faults.
2. If inspection reaches the internal matrix, check B4, C3 and F1. Engine braking alone cannot clear any one part.

### Slips or shudders when pulling away

1. Avoid loading the transmission. Check for leaks, confirm WS level and note whether this occurs in one range, in both directions or only when warm.
2. For slip in both directions investigate the linkage, valve body and strainer. For confirmed first-gear slip the internal chart lists C1 and F3.

### No shift to 5th

1. Confirm D and the D/4 switch reading. Check coolant temperature and NT speed. Coolant at or below 55 °C combined with speed at or below 51 km/h can inhibit the upshift.
2. Check No. 1 ATF temperature and the SL1, SL2 and SR circuits. Some faults inhibit 5th as a protective measure.

### Converter does not lock

1. Read ATF temperature, L4 and brake switch states, NT speed and SLU operation. In 5th the brake, closed accelerator or coolant at or below 60 °C can inhibit lock-up.
2. Compare commanded and actual slip under Toyota test conditions. Investigate SLU and the valve body before the converter.

### Shifts feel harsh

1. Record the exact engagement or shift. A failed SLT circuit can disable normal pressure control. For harsh N to D check NT, SL1 and SLT.
2. For harsh lock-up check NT, SP2 and SLU. Follow the symptom chart for the affected shift before a hydraulic test.

### Engine braking is weak or absent

1. Verify the selected range, actual gear and cruise status. Consult the range-specific chart and check the valve body.
2. For 1st in L check B4, for 2nd in 2 check B2, for 3rd in 3 check B1. If all ranges are affected, include the converter clutch.

### A/T OIL TEMP comes on during driving

1. Slow down and stop safely. Apply the parking brake, shift to P with the transfer engaged and idle until the warning clears. If it stays on, call for service. Do not keep driving with this warning.
2. After safe cooling, check for leaks, correct fluid level and cooler airflow. Check the No. 2 ATF temperature circuit and DTCs. The lamp has a separate function during the level procedure.

### A/T P warning in Park

1. Keep the brake applied and set the parking brake. The transmission cannot secure the vehicle in transfer N. Fully engage H or L using the stopped-vehicle procedure in the owner’s manual.
2. If the warning persists, secure the vehicle against rolling and have the transfer neutral switch, indicator circuit and meter checked.

## Trouble codes

- **P0705** · Missing or conflicting range inputs. Check the selector readings, park/neutral switch and harness. See RM000000W8400IX.
- **P0710** · No. 1 ATF temperature circuit alternates between open and short indications. See RM000000W8500IX.
- **P0711** · No. 1 ATF reading stays too cold after the expected warm-up. Check live data against actual temperature. See RM000000W7Z00HX.
- **P0712** · No. 1 ATF temperature input low. Check for a short. See RM000000W8500IX.
- **P0713** · No. 1 ATF temperature input high. Check for an open circuit. See RM000000W8500IX.
- **P0717** · No NT input speed signal when expected. Check NT, wiring and the rotating target. See RM0000018N9003X.
- **P0722** · No SP2 output speed signal when expected. Check SP2, wiring and the rotating target. See RM0000012TD004X.
- **P0724** · The brake signal stays high. Compare stop lamps, switch adjustment, circuit and scan data. See RM000000W8800GX.
- **P0748** · SL1 electrical fault. Check the circuit for an open or short. See RM000000W8F00GX.
- **P0751** · S1 performance. Check ratio data, S1 movement, valve body and internal drive elements. See RM000000W8J00FX.
- **P0756** · S2 performance. Check ratio data, S2 movement, valve body and internal drive elements. See RM000000W8000FX.
- **P0771** · SR performance. Check both SR and SL1, the valve body and internal drive elements. See RM0000012US003X.
- **P0776** · SL2 performance. Check SL2, the valve body and internal drive elements. See RM0000012UR003X.
- **P0778** · SL2 electrical fault. Check the circuit for an open or short. See RM000000W8G00GX.
- **P0781** · First-to-second shift fault. Inspect the 1 to 2 shift valve and internal drive elements. See RM000000XP100FX.
- **P0973** · S1 control circuit low. Check for a short. See RM000000W8600GX.
- **P0974** · S1 control circuit high. Check for an open. See RM000000W8600GX.
- **P0976** · S2 control circuit low. Check for a short. See RM000000W8700FX.
- **P0977** · S2 control circuit high. Check for an open. See RM000000W8700FX.
- **P0985** · SR control circuit low. Check for a short. See RM000000W8H00FX.
- **P0986** · SR control circuit high. Check for an open. See RM000000W8H00FX.
- **P2714** · SLT performance. Check pressure control, valve body and internal slip. See RM000000W8300FX.
- **P2716** · SLT electrical fault. Check the circuit for an open or short. See RM000000W8A00HX.
- **P2740** · No. 2 ATF temperature circuit alternates between open and short indications. See RM0000012XR003X.
- **P2742** · No. 2 ATF temperature input low. Check for a short. See RM0000012XR003X.
- **P2743** · No. 2 ATF temperature input high. Check for an open. See RM0000012XR003X.
- **P2757** · Converter clutch control performance. Check SLU, valve body, pressure, converter clutch and internal slip. See RM000000W8D00FX.
- **P2759** · SLU electrical fault. Check the circuit for an open or short. See RM000000W8900FX.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Lever position

GAUGE2 feeds P1. A48 uses the D and 2 feeds to distinguish 4 and L. Secure the truck, hold the brake and use range data first. Lower-range labels in P0705 and the P1 bench table conflict with the gate and ECM voltage chart. Confirm the selector and vehicle before adjustment. EM0011U ECT 3 to 4 · RM0010U RM000000W7400FX, RM000000W8400IX, RM0000010ND003X, RM0000010NA003X.

From | signal | color | through | to

- Fuses, right side panel GAUGE2-10A | RB | R-L | 3E-3 > Ia4-6 > IN2-14 | Neutral start switch P1-2
- Neutral start switch P1-6 | P | G-W | 6D-13 > 6C-4 > Id3-1 | Engine ECU E8-23
- Neutral start switch P1-1 | R | R-B | If1-1 > 6D-34 > 6C-13 | Engine ECU E8-11
- Neutral start switch P1-9 | N | G-R | 6D-17 > 6C-1 > Id3-2 | Engine ECU E8-22
- Neutral start switch P1-7 | D | G-Y | 6D-27 > 6C-19 | Engine ECU E8-21
- Neutral start switch P1-3 | 3 | G | 6D-28 > 6C-18 | Engine ECU E8-19
- Neutral start switch P1-8 | 2 | G-B | 6D-30 > 6C-17 | Engine ECU E8-10
- Neutral start switch P1-7 | NSSD | G-Y | 6D-27 > 6C-20 > 3M-1 > 3P-12 | Shift lock ECU A48-1
- Neutral start switch P1-8 | NSSL | G-B | 6D-30 > 6C-16 > 3M-3 > 3P-10 | Shift lock ECU A48-6
- Shift lock ECU A48-8 | 4 | G-R | 3P-14 > 3M-6 | Engine ECU E8-20
- Shift lock ECU A48-12 | L | R-L | 3P-13 > 3M-2 | Engine ECU E8-9

Measure at | condition | correct value

- Range and meter | Ignition ON. Select each position safely. | Readout matches lever. Verify the P and N start interlock.
- P1 pins 4 to 5 | Ignition OFF, connector off. Measure on switch. | Below 1 Ω in P and N. Otherwise 10 kΩ or higher.
- E8-11 to E7-1 | Ignition ON, R | 9 to 14 V
- E8-21 to E7-1 | Ignition ON, D or 4 | 9 to 14 V
- E8-20 to E7-1 | Ignition ON, 4 | 9 to 14 V
- E8-19 to E7-1 | Ignition ON, 3 | 9 to 14 V
- E8-10 to E7-1 | Ignition ON, 2 or L | 9 to 14 V
- E8-9 to E7-1 | Ignition ON, L | 9 to 14 V
- Same six ECM signals | Ignition ON, outside the stated range | Below 1.5 V

### Shift valves S1, S2, SR and SL1

S1, S2 and SR return through the case. SL1 has a separate return. The chart shows external harness colors at the 15-way E1 connector. Measure resistance on the isolated transmission side with ignition off. Live gear and waveform data are shop references for normal shifts. EM0011U ECT 2 to 3 · RM0010U RM000000W7400FX, RM000000W8F00GX, RM000000W8600GX, RM000000W8700FX, RM000000W8H00FX.

From | signal | color | through | to

- Engine ECU E6-11 | S1 | R | EB2-8 | Transmission plug E1 E1-8 | R to E1-8. The internal S1 lead is W.
- Engine ECU E6-10 | S2 | W | EB2-9 | Transmission plug E1 E1-15 | W to E1-15. The internal S2 lead is B.
- Engine ECU E6-9 | SR | G | EB2-7 | Transmission plug E1 E1-7 | G to E1-7. The internal SR lead is SB.
- Engine ECU E6-19 | SL1+ | R-L | EB3-6 | Transmission plug E1 E1-12 | R-L to E1-12. Inside the transmission the SL1 positive lead is R.
- Engine ECU E6-18 | SL1− | R-W | EB3-10 | Transmission plug E1 E1-4 | R-W to E1-4. The internal SL1 return is L.

Measure at | condition | correct value

- E1-8, E1-15 and E1-7 to body ground | Isolated, 20 °C | 11 to 15 Ω each
- E1-12 to E1-4 | Isolated, 20 °C | 5.0 to 5.6 Ω
- E1-12 and E1-4 to body ground | Isolated, 20 °C | 10 kΩ or higher each
- E6-11 to E7-1, S1 | Normal commanded D gears | 9 to 14 V in 1st and 2nd. Below 1.5 V in 3rd to 5th.
- E6-10 to E7-1, S2 | Normal commanded D gears | 9 to 14 V in 2nd and 3rd. Below 1.5 V in 1st, 4th and 5th.
- E6-9 to E7-1, SR | 1st and 5th reference | Below 1 V in 1st, 9 to 14 V in 5th
- E6-19 to E6-18, SL1 | Shop scope at idle | Pulses at 5 V/div, 1 ms/div

### Pressure valves SLT, SL2 and SLU

SLT controls line pressure, SL2 clutch pressure and SLU converter lock-up. Use the transmission side of disconnected E1 with ignition off. The P0778 isolation table cites a nonexistent pin 23 on this 15-way connector. Its paired test and the diagram agree on E1-3 for SL2−. EM0011U ECT 2 to 3 · RM0010U RM000000W7400FX, RM000000W8G00GX, RM000000W8A00HX, RM000000W8900FX.

From | signal | color | through | to

- Engine ECU E6-13 | SLT+ | G-W | EB2-3 | Transmission plug E1 E1-14 | G-W to E1-14. Inside the transmission the SLT positive lead is G.
- Engine ECU E6-12 | SLT− | G-B | EB2-6 | Transmission plug E1 E1-6 | G-B to E1-6. The internal SLT return is GR.
- Engine ECU E6-17 | SL2+ | P-B | EB3-4 | Transmission plug E1 E1-11 | P-B to E1-11. The internal SL2 positive lead is Y.
- Engine ECU E6-16 | SL2− | P-L | EB3-7 | Transmission plug E1 E1-3 | P-L to E1-3. The internal SL2 return is V.
- Engine ECU E6-15 | SLU+ | P-G | EB2-2 | Transmission plug E1 E1-13 | P-G to E1-13. The internal SLU positive lead is LG.
- Engine ECU E6-14 | SLU− | B | EB3-2 | Transmission plug E1 E1-5 | B to E1-5. The internal SLU return is BR.

Measure at | condition | correct value

- SLT, E1-14 to E1-6 | Isolated, 20 °C | 5.0 to 5.6 Ω
- SL2, E1-11 to E1-3 | Isolated, 20 °C | 5.0 to 5.6 Ω
- SLU, E1-13 to E1-5 | Isolated, 20 °C | 5.0 to 5.6 Ω
- Each end of the three pairs to body ground | Isolated, 20 °C | 10 kΩ or higher
- SLT, E6-13 to E6-12 | Shop scope at idle | Pulses at 5 V/div, 1 ms/div
- SL2, E6-17 to E6-16 | Shop scope at idle | Pulses at 5 V/div, 1 ms/div
- SLU, E6-15 to E6-14 | Shop scope, confirmed lock-up in 4th or 5th | Pulses at 5 V/div, 1 ms/div

### Speed sensors NT and SP2

NT measures transmission input speed and SP2 measures output speed. V2 at the transfer case is the speedometer sender. Use secure workshop recording equipment and a second technician for any moving test. EM0011U ECT 3 · RM0010U RM000000W7400FX, RM0000018N9003X, RM0000012TD004X, RM0000013BW002X.

From | signal | color | through | to

- Engine ECU E6-35 | NT+ | L | EB2-10 | Input speed sensor NT T17-1
- Engine ECU E6-27 | NT− | W | EB2-5 | Input speed sensor NT T17-2
- Engine ECU E6-34 | SP2+ | R | direct | Output speed sensor SP2 V3-1
- Engine ECU E6-26 | SP2− | G | direct | Output speed sensor SP2 V3-2

Measure at | condition | correct value

- T17 pins 1 to 2, NT | Ignition OFF, disconnected sensor at 20 °C | 560 to 680 Ω
- V3 pins 1 to 2, SP2 | Ignition OFF, disconnected sensor at 20 °C | 560 to 680 Ω
- E6-35 to E6-27, NT | Shop scope at idle in P or N | Pulses at 1 V/div, 2 ms/div
- E6-34 to E6-26, SP2 | Shop recording at 20 km/h | Pulses at 2 V/div, 2 ms/div

### Fluid temperature sensors

THO1 supplies A/T OIL TEMP 1 for the WS level check. THO2 is near the cooler inlet. Use the isolated transmission side of E1 with ignition off. E5-28 is the shared E2 sensor return. Check the external leads and the internal wire separately. EM0011U ECT 1 to 2 · RM0010U RM000000W8500IX, RM000000W7Z00HX, RM0000012XR003X, RM0000013FS003X.

From | signal | color | through | to

- Engine ECU E6-24 | THO1 | G-Y | EB2-1 | Transmission plug E1 E1-10 | G-Y to E1-10, then O inside the transmission to No. 1.
- Engine ECU E5-28 | E2 | BR | J17-D > EB3-1 | Transmission plug E1 E1-2 | BR to E1-2 through J17 group D and EB3-1, then O inside the transmission.
- Engine ECU E6-32 | THO2 | L | EB2-4 | Transmission plug E1 E1-9 | L to E1-9, then Y inside the transmission to No. 2.
- Engine ECU E5-28 | E2 | BR | J17-D > EB3-1 | Transmission plug E1 E1-1 | BR to E1-1 through J17 group D and EB3-1, then Y inside the transmission.

Measure at | condition | correct value

- E1-10 to E1-2, No. 1 | Sensor at 20 °C | 3 to 4 kΩ
- E1-10 to E1-2, No. 1 | 110 °C reference only | 220 to 280 Ω
- E1-10 to E1-2 and E1-9 to E1-1 | Open or short screening range only | 79 Ω to 156 kΩ per pair
- E1-10 and E1-2 to body ground | No. 1 isolated | 1 MΩ or higher each
- E1-9 and E1-1 to body ground | No. 2 isolated | 10 kΩ or higher each
- Scanner, either temperature | Implausible extreme readings | −40 °C suggests an open. 150 °C or more may indicate a short. Rule out true overheating.

### PWR and 2nd start switches

E4 grounds PWR or SNWI through IF. SNWI reflects the momentary contact. The selected mode can remain active after release. EM0011U ECT 4 to 5 · GP 1 · RM0010U RM000000W7400FX, RM000000XP200CX, RM000001E4Q000X.

From | signal | color | through | to

- Pattern switch E4-5 | PWR | L-W | direct | Engine ECU E8-31
- Pattern switch E4-2 | SNWI | L-R | direct | Engine ECU E8-27
- Ground IF IF | E | W-B | 2E-18 > 3P-1 > 3M-10 | Pattern switch E4-3

Measure at | condition | correct value

- E4 pins 5 to 3 | Ignition OFF, switch disconnected | Below 1 Ω in PWR. At least 10 kΩ in NORM.
- E4 pins 2 to 3 | Ignition OFF, switch disconnected | Below 1 Ω held in 2nd start. At least 10 kΩ released.
- E8-31 to E7-1, PWR | Ignition ON, circuit connected | 9 to 14 V in NORM. Below 1 V in PWR.
- E8-27 to E7-1, SNWI | Ignition ON, circuit connected | 9 to 14 V released. Below 1 V held.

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

### Rear camera and reverse signal

Factory navigation with the camera ECU under the right front seat. It accepts the map and rear video, then sends RGB and sync to the display through Ig1. Diagnose power, reverse indication and AVC-LAN before replacing a unit. Chock the wheels, set the parking brake, keep the service brake held and the area clear for R checks. Do not drive with leads attached. For seat access disconnect battery negative, wait at least 90 seconds and follow Toyota SRS precautions. Never probe restraint circuits. Use only supported test access with the restraints safely connected for powered checks. EWD and RM disagree on several pins. Verify before testing. EM0011U NS 1 to 5, 7 and GP 4. RM0010U RM0000017KV001X, RM0000017CC001X, RM0000017CD001X, RM0000017KW001X, RM0000017CE001X, RM000001BUX000X, RM000001B5V000X, RM000001AM8000X and RM0000019Z6000X.

From | signal | color | through | to

- Fuses, right side panel RADIO-10A | +B | L-Y | 3K-8 > J25-A > J26-E | Camera ECU T22-1 | The permanent 10 A RADIO supply passes through J25 group A and J26 group E. Verify the vehicle has the navigation harness.
- Fuses, right side panel ECU-IG2-10A | IG | B-W | 3K-33 | Camera ECU T22-2
- Fuses, left side panel ACC-7.5A | ACC | SB → GR | 2Q-2 > 3Q-18 > 3K-17 > J25-F > J26-H | Camera ECU T22-5 | Changes after 3K-17 → GR | SB from 2Q-2 to 3Q-18 becomes GR at 3K-17. J25-F and J26-H are bridged internally.
- Camera ECU T22-8 | GND1 | W-B | direct | Ground BK BK
- Fuses, right side panel GAUGE2-10A | RB | R-L | 3E-3 > Ia4-6 > IN2-14 | Neutral start switch P1-2
- Neutral start switch P1-1 | REV | R-B | IN2-4 > Ia4-4 > 2E-38 > 2K-39 > BD2-12 > BL1-6 > J25-E > J26-A | Camera ECU T21-27 | R-B runs through the left junction block, the rear floor plugs and the J25/J26 bridge. NS 4 and RM0000017CD001X §1 show T21-27. Ignore the conflicting T21-11 label in §3 and the T21-6 ground label in RM0000017KV001X. GND1 is on T22-8.
- Neutral start switch P1-1 | REV | R-B | IN2-4 > Ia4-4 > 2E-38 > 2K-39 > BD2-12 > BL1-6 | Navigation ECU N2-14 | NS 1 to 2 and RM000001B5V000X show the R-B branch from P1-1 to N2-14. RM000001BUX000X lists N2-10 for REV as well as two audio signals. NS 2 assigns AUI− to N2-10 and AUO− to N2-11. Verify on the truck.
- Fuses, right side panel RADIO-10A | +B | L-Y | 3K-16 | Navigation ECU N2-9
- Fuses, left side panel ACC-7.5A | ACC | SB → GR | 2Q-2 > 3Q-18 > 3K-2 | Navigation ECU N2-18 | Changes after 3K-2 → GR | SB from 2Q-2 to 3Q-18 becomes GR at 3K-2.
- Navigation ECU N2-17 | GND | W-B | direct | Ground BK BK
- Camera ECU T21-20 | CB+ | B | BZ1-2 > BY1-4 > BH1-6 | Rear camera T20-4 | CB+ supplies the rear camera at about 6 V with reverse selected. Never apply 12 V. This black lead is the supply and the white lead is its return.
- Camera ECU T21-19 | CGND | W | BZ1-3 > BY1-1 > BH1-9 | Rear camera T20-3
- Rear camera T20-2 | CV+ | R | BH1-7 > BY1-3 > BZ1-4 | Camera ECU T21-40
- Rear camera T20-1 | CV− | BR | BH1-8 > BY1-2 > BZ1-1 | Camera ECU T21-39 | Shield return. NS 4 to 5 print BR at T20-1 and either side of BZ1-1. BH1-8, BY1-2 and T21-39 show the drain with no separate color. Short changes between shielding and BR inside a bundle are approximate.
- Navigation ECU N3-2 | R1 | Y | direct | Camera ECU T21-15
- Navigation ECU N3-7 | G1 | W | direct | Camera ECU T21-14
- Navigation ECU N3-3 | B1 | R | direct | Camera ECU T21-13
- Navigation ECU N3-8 | SYN1 | G | direct | Camera ECU T21-34 | RM0000017KV001X prints T221-8. Verify the reference as GND1 at T22-8 before testing.
- Navigation ECU N3-1 | VR1 | B | direct | Camera ECU T21-33
- Navigation ECU N3-6 | VG1 | not printed | direct | Camera ECU T21-16 | VG1 is the cable shield. RM0000017CE001X §1 checks its continuity separately from the insulation of the signal leads.
- Navigation ECU N3-5 | TX1+ | P | direct | Camera ECU T21-36
- Navigation ECU N3-10 | TX1− | L-B | direct | Camera ECU T21-35
- Camera ECU T21-10 | R | Y | Ig1-7 | Multi-display M6-24
- Camera ECU T21-11 | G | W | Ig1-8 | Multi-display M6-25
- Camera ECU T21-12 | B | R | Ig1-9 | Multi-display M6-26
- Camera ECU T21-31 | SYNC | G | Ig1-10 | Multi-display M6-27
- Camera ECU T21-32 | VR | B | Ig1-11 | Multi-display M6-23 | NS 4 and RM0000017CE001X §2 show T21-32. RM0000017KV001X instead prints T22-32 and T21-8. Verify VR at T21-32 and GND1 at T22-8 before using the table.
- Camera ECU T21-9 | VG | not printed | Ig1-12 | Multi-display M6-28 | VG is the cable shield. RM0000017CE001X §2 checks its continuity separately from the insulation of the signal leads.
- Camera ECU T21-29 | TX+ | P | Ig1-39 | Multi-display M5-4
- Camera ECU T21-30 | TX− | L-B | Ig1-40 | Multi-display M5-5

Measure at | condition | correct value

- T22 power, each to body | Unplug T22 with power off. Measure DC voltage at harness side. Keep the live +B feed clear of ground. | 10 to 14 V at 1 at all times, 5 in ACC and 2 with ignition ON.
- T22-8 GND1 to body | Ignition off, T22 disconnected and the ground circuit de-energized | Below 1 Ω. The BK return is shared with other equipment.
- T21-27 REV to P1-1 | Power isolated. Disconnect T21 and P1. | Below 1 Ω end to end and at least 10 kΩ from T21-27 to body.
- REV voltage, disputed test points | Ignition ON, engine stopped, brakes held in R. Verify connector IDs, signal pin and reference from current service data before any live test. | 10 to 14 V expected on REV. EM0011U NS 4 and RM0000017CD001X §1 identify T21-27. Its §3 calls T21-11 REV, but that is the green image channel. Do not apply power or follow that pin number.
- N2-14 REV on navigation ECU | Engine stopped, ignition ON, brakes held in R. Use verified pins. | 10 to 14 V to body. RM000001B5V000X and NS 2 identify N2-14. The general table also labels N2-10 REV, but that is an audio lead.
- N2-14 to P1-1 | Power isolated. Unplug N2 and P1. | Below 1 Ω end to end. At least 10 kΩ from N2-14 to body on the harness.
- N2 supply and ground | With N2 unplugged and de-energized, check 17 to body. For voltage restore power with N2 disconnected. Use 17 as reference. | Ground below 1 Ω. 10 to 14 V at 9 at all times and 18 in ACC. ACC and RADIO fuses each below 1 Ω when removed.
- CB+, T20-4 to T20-3 | After restoring connections as directed. Ignition ON, engine stopped, brakes held in R. | About 6 V. T21-20 is the ECU supply output. Do not feed this circuit battery voltage.
- T21 to rear camera T20 | Power isolated. Both plugs disconnected. Measure each lead on the harness. | 20 to 4, 19 to 3, 40 to 2 and 39 to 1 each below 1 Ω. Each of those four isolated T21 leads to body at least 10 kΩ, including both returns.
- Camera and camera ECU returns | Separate installed-circuit reference from RM0000017KV001X. Resistance only with power off and verified de-energized. | T20-1 to T20-3 and T20-3 to body below 1 Ω. At the ECU, T21-39 and T21-19 to T22-8 below 1 Ω each. These values require their return paths connected.
- T21 to navigation N3, image | Power isolated. Disconnect both units. | 15 to 2, 14 to 7, 13 to 3, 34 to 8, 33 to 1 and 16 to 6 each below 1 Ω. All five signal leads including VR1 to body at least 10 kΩ. Exclude shield VG1 from that isolation check.
- T21 to display M6, image | Power isolated. Disconnect both units. | 10 to 24, 11 to 25, 12 to 26, 31 to 27, 32 to 23 and 9 to 28 each below 1 Ω. All five signal leads including VR to body at least 10 kΩ. Exclude shield VG from that isolation check.
- AVC-LAN at T21 | Power isolated. Disconnect both ends of the branch being checked. | T21-36 to N3-5, T21-35 to N3-10, T21-29 to M5-4 and T21-30 to M5-5 each below 1 Ω. Each isolated T21 bus lead to body at least 10 kΩ.
- Composite video, scope | Connections restored. Ignition ON, engine stopped, brakes held in R. T20-2 to T20-3 or T21-40 to T22-8. | Compare waveform 1 in RM0000017KV001X. The article prints 0.2 V/div and 0.2 µs/div. Verify scope setup against the trace.
- Red, green, blue and sync, scope | With map displayed check inputs T21-15, 14, 13 and 34. With map or camera displayed check outputs T21-10, 11, 12 and 31. Use verified GND1. | Compare waveforms 2 and 3 at 10 µs/div. RGB uses 200 mV/div and sync uses 500 mV/div. Channel names and insulation colors differ.
