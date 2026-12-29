# Brakes

A pump stores brake fluid under high pressure in an accumulator. When you press the pedal, the booster lets some of this pressure in to help your foot. The master cylinder feeds the front brakes. The booster pressure goes directly to the rear brakes.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

## Where the values come from

Where the values come from
2006 U.S. RM0010U supplies the service limits and steps. See RM000001EZD000X, RM000001EZF000X, RM0000018DJ000X, RM0000019ZG000X and RM0000018DF000X. Use the diagrams cited in each repair. For warnings, see the U.S. owner’s manual , pages 126, 231 to 234 and 319.
Wheel nuts are 131 N·m (97 ft·lbf) for this U.S. vehicle. Follow the owner’s manual and the 2006 tire and wheel specifications. Use the metric dimensions where printed equivalents differ. In particular, 16.0 mm is about 0.630 in and the switch clearance is 1.9 mm (0.075 in).
Read the VSC precautions (RM0000019JX000X), DTC and reset procedure (RM000001A5O000X), ordinary codes (RM000001A5E000X), test mode checks (RM000001A5P000X), terminal table (RM000001A5F000X), fail-safe chart (RM000001A5R000X) and zero point calibration (RM000001A55000X). Record codes and freeze frames from every system before disturbing connections. Use the named warning lamp to interpret each blink number. The test mode codes belong to the sensor check. Complete the specified check before diagnosing those results as faults.
After changing the skid ECU, combined yaw and deceleration sensor, master cylinder or front alignment, follow the applicable calibration steps. Fit all parts, verify P and straight-ahead steering and keep the truck stationary on a surface less than 1° from level with the engine off. Clearing codes does not perform calibration.
The 2006 VSC diagnostics, EM0011U electrical diagram and NCF275U explain the skid control ECU and its connections. The fluid diagram is a teaching example. Valve placement and timing are approximate. Use the factory wiring and hydraulic tests for diagnosis.
Caliper casting and piston shapes, hub internals, brake lines, cable routes and bracket locations are approximate. Production changes affect parts listings, including discs in December 2005. Check the vehicle identification number and installed hardware.

## Operation

**Pedal released**  
The accumulator is full and the pump is off. The wheel lines have an open path back to the reservoir, so there is no pressure at the calipers.

**Fill accumulator**  
The electric pump draws fluid from the reservoir when accumulator pressure drops. It stops after the accumulator recharges. If the pump runs continuously or the warning stays on, stop safely and have the system checked.

**Normal braking**  
Your foot opens a valve in the booster. Accumulator pressure enters, pushes the master cylinder and goes to the rear brakes. The master cylinder pushes fluid to the front brakes. All solenoid valves are off.

**ABS intervention**  
The control unit changes the pressure at each wheel that starts to lock. In this example, the pressure falls at the rear left, holds at the front left and rises at the two right wheels. Pedal pulsation and pump noise can be normal. Hold firm pressure. Do not pump the pedal. The ABS warning lamp is a fault indicator.

**Traction control**  
Here the rear left wheel spins with your foot off the brake. The controller closes SA3, opens STR and closes the rear right holding valve. Accumulator pressure brakes the spinning wheel. The slip indicator flashes. The system can also limit engine torque.

**Stability control**  
The rear slides out in a left turn. The control unit brakes the front right wheel, which is on the outer side. This turns the truck back toward its path. The accumulator supplies pressure. The slip indicator flashes and a buzzer can sound.

**No booster pressure**  
Example of exhausted assist. Pedal force alone can still operate the front brakes. Stopping takes much more effort and distance. If BRAKE and the buzzer occur together, press firmly, stop safely immediately and arrange recovery. Repeated pumping can use up any remaining assist.

**Parking brake**  
A cable from the hand lever acts through an adjustable linkage and equalizer. Each rear bellcrank pulls a short wire to apply shoes inside the disc hat. The BRAKE lamp indicates application with the ignition ON.

## Checks, limits and tables

Pedal force and brake pressure
Factory pedal load
Charged, pump stopped Pressure released
Factory test points from RM0000019ZG000X, step 1. Use the exact loads. Bars show allowed ranges and dots show minima or zero. The pressure conversions below use the factory metric values.
Pressure test conditions
Shop test only. Secure the truck, check for 10 to 14 V battery voltage, turn the ignition OFF and discharge the booster with more than 40 pedal strokes. Use SST 09709-29018 and a pedal effort gauge. Bleed before measurement. Step 1(d) follows release and precedes switching ON, despite its ambiguous heading. For 1(e), turn the ignition ON and wait for the pump to stop. After removing the gauges restore the closed system, bleed, check for leaks and verify braking.
Check measured values
Use the thinnest lining or disc reading. Enter lining only, excluding backing plates. Leave unmeasured fields empty. A measurement within limits cannot establish that the brakes are safe.
Unit Millimeters Inches
Front pad lining Rear pad lining Front disc thickness Rear disc thickness Front disc runout Rear disc runout Parking shoe lining Parking drum inside diameter Shoe to lever clearance Pedal height Pedal free play Pedal reserve at 490 N Lever clicks at 196 N
Measurement conditions
Check hub play before measuring runout. Read the disc with a dial indicator 10 mm from its outer edge. Secure the rear disc with the two nuts specified in the rear runout check. For shoe adjustment use the separate three-nut setup.
Measure pedal height from the asphalt sheet. For free play use ignition OFF, engine stopped and more than 40 strokes to release stored pressure. Push by hand to the second resistance point. For reserve secure the truck against movement, remove the floor carpet, release the parking brake and measure with the engine running at 490 N (110 lbf) pedal force.
Toyota sizes
Part | New | Limit
Front pad lining | 11.5 mm | 1.0 mm
Rear pad lining | 12.0 mm | 1.0 mm
Front disc | 32.0 mm | 30.0 mm
Rear disc | 18.0 mm | 16.0 mm
Front disc runout | | 0.07 mm
Rear disc runout | | 0.10 mm
Parking brake lining | 4.0 mm | 1.0 mm
Parking brake drum | 230 mm | 231 mm
Shoe to lever | | <0.25 mm
Pedal height | | 183.7 to 193.7 mm
Pedal free play | | 1.0 to 6.0 mm
Pedal reserve | | >116 mm

## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Replace the front pads

**A · 2006 U.S. Toyota reference**

RM0010U · Front pad removal, inspection and installation

Pad-only sequence with the hose connected. Toyota places the pad steps inside full caliper service. A leaking or sticking caliper needs separate repair. Confirm the correct pad and hardware kit by VIN.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Use Front Brake components and installation step 3 for pad stack and spring orientation. Full cylinder removal also involves draining fluid, hose removal and two new gaskets on installation. The line and conditional booster bleed are separate.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Stored brake pressure**  
The hydraulic brake booster can retain pressure with the ignition off. Use the specified depressurization sequence before opening a pressurized circuit. Do not drive until bleeding and all functional checks pass. 

#### Front left · Front right

1. Replace both sides as an axle set, one wheel at a time to contain the other pistons. These are pad-only steps. Keep the hose connected. For cylinder or hose work follow the complete removal and installation articles. · RM0000018DS000X Step 3(a) hint, one wheel at a time
2. Initially secure in P on firm level ground. Chock both sides of the wheels that stay down. If fitted, select AHC height N, switch height control OFF and confirm its lamp. Switch ignition OFF, prevent restart and wait for movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
3. With the truck stationary, ignition OFF and reservoir capped, press the brake pedal more than 40 times. Effort should fall and travel increase. If this does not happen stop and diagnose the booster and lines. · RM0000018DF000X Step 5(a) and hint, release pressure
4. Before retracting pistons check the reservoir. Allow for fluid returning as each piston moves. If necessary remove excess with a dedicated clean tool, keep above MIN and discard the removed fluid. Refit the cap. · RM0000018DF000X Opening fluid limits and cap warning
5. Loosen wheel nuts on the ground. For a shop jack follow Toyota’s lift article, including chocks before parking brake release and transmission N. Secure on stands and remove the wheel. Keep feet off the pedal with pads or calipers out. · RM0000018UP000X Steps 1 and 3, jack and stands
6. Wear eye protection and gloves. Control brake dust with approved wet methods or an enclosed HEPA system. Avoid compressed air and dry brushing. Keep dirt, fluid and grease off friction faces. · [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) Work Practices to Follow, brake dust
7. Check through the caliper window, then measure the lining alone after removal. Replace at 1.0 mm or less or if contaminated or damaged. New lining is 11.5 mm. Investigate uneven wear. · RM0000018DT000X Step 2(a), front lining thickness
8. Record the installed orientation. Remove the wire clip, withdraw the two pad pins and release the two pad retainer clips. · RM0000018DV000X Step 4(a to b), clip, pins and retainer clips
9. Lift out both pads, both anti-squeal shims and the two piston retainers. Keep track of the two retainer clips. Clean the clips and inspect for wear, cracks, corrosion, distortion and spring tension. Replace any suspect hardware. · RM0000018DV000X Step 4(c) and notice, pad hardware
10. Micrometer the disc on the swept surface at several positions. New is 32.0 mm, minimum 30.0 mm. A thin or damaged disc requires separate front hub service. This disc bolts behind the hub. · RM0000018DT000X Step 3(a), front disc thickness
11. To check runout follow the hub procedure first. Limits for hub axial play and face deviation are each 0.05 mm. With the hub and disc secured, dial-indicate 10 mm in from the outer rim. Maximum disc runout is 0.07 mm. · RM0000018DX000X Step 1(a to b), hub checks and disc runout
12. Inspect pistons, boots and hose for damage or leaks. Using a suitable pad spreader, press all four pistons back evenly while restraining opposing pistons. Monitor reservoir rise. Avoid pinching boots. · RM0000018DS000X Step 3(a), front piston control
13. Never force a sticking piston. If needed, remove the caliper bleeder cap, attach a hose and open the plug to release fluid while retracting. Close before relaxing the tool. Tighten to 11 N·m and refit the cap. Repair any restriction and complete brake bleeding afterward. · RM0000018DS000X Step 3(a) hint, bleeder if difficult
14. Fit the two retainers to the pistons as illustrated. Fit new anti-squeal shims with new pads. Apply disc brake grease sparingly to both sides of each shim at the marked contacts. Keep disc and lining dry. · RM0000018DS000X Step 3(b to c), retainers, shims and grease
15. Apply disc brake grease sparingly at the pad contacts marked by the open arrows on the components plate. Install both pads with the dry linings toward the disc. Check the retainers sit against the pistons. · RM0000018DU000X Figure 1, pad orientation and grease arrows
16. Refit both retainer clips and the two pad pins. Engage the wire clip in both pins and check that the hardware is captured and clear of the disc. · RM0000018DS000X Step 3(e), springs, clip and pins
17. Check the assembled hardware and hose routing. If the union was opened, follow the hose article, renew both gaskets and torque to 30 N·m. Repeat on the opposite side only after reassembly. Avoid moving the pedal until all pad sets and calipers are secure. · RM0000018DS000X Steps 2 and 3(a), hose and pad sequence
18. Seat pads with gentle pedal strokes, reservoir capped. Follow “Bleed the brakes” for line bleeding, final pressure release and fluid level. Booster bleeding is conditional. Check for leakage and drag before fitting wheels. · RM0000018DS000X Steps 4 to 8, fluid, bleeding and leak test
19. Remove any temporary nuts. Clean the mating faces. Start the wheel nuts by hand on clean dry threads. Snug in a star, lower safely, secure in P and tighten progressively in a star to 131 N·m (97 ft·lbf). Refit the center cap. · RM000001EH6000X Hub nut torque
20. Check for leaks, firm pedal, normal pump and lamps. Secure against rolling. With carpet removed, parking brake released and engine running in a ventilated area, reserve must exceed 116 mm at 490 N. Stop for any fault. Verify braking at walking speed in a clear, closed area. · RM0000018DJ000X Step 4(a to c), pedal reserve distance

#### Scope and references

Replaced older procedure. Corrected the 1.0 mm inclusive pad limit, four-piston control, hardware replacement, shim grease contacts, hub and dial test, bleeder torque, fluid level and post-service checks. December 2005 is a catalog transition.

- RM0000018DU000X · Front Brake • Components
- RM0000018DV000X · Front Brake • Removal
- RM0000018DT000X · Front Brake • Inspection
- RM0000018DX000X · Front Brake • Reassembly
- RM0000018DS000X · Front Brake • Installation
- RM0000018RU000X · Front Axle HUB • ON-Vehicle Inspection
- RM0000018RT000X · Front Axle HUB • Reassembly
- RM0000018RP000X · Front Axle HUB • Installation
- RM0000018DF000X · Brake Fluid • Bleeding
- RM0000018DK000X · Brake System • Precaution
- RM000001EH6000X · Tire AND Wheel • Torque Specifications
- RM000001EZD000X · Brake • Service Data
- RM000001EZE000X · Brake • Torque Specifications
- [EPC-brake-front](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/front_disc_brake_caliper_dust_cover.html>) · U.S. parts listing • Front caliper, pads and hardware
- [MUD-brake-front](<https://forum.ih8mud.com/threads/100-series-brakes.1269145/page-3>) · IH8MUD • Front pad hardware and shim seating
- [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) · EPA • Safe cleanup during brake work
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018DJ000X · Brake Pedal • ON-Vehicle Inspection

### Replace the rear pads

**A · 2006 U.S. Toyota reference**

RM0010U · Rear pads, sliding caliper and disc checks

Pad-only sequence with the hose connected. Have a hanger ready. Keep the slide fasteners separate from the torque plate fasteners. Confirm the shim and fitting kits by VIN.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Use Rear Brake components for the shim stack, installation steps 2 to 5 for pad work and step 6 if the union is opened. Seat the hose lock and use two new gaskets in that case. For rear disc removal use Parking Brake Assembly.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Stored brake pressure**  
The hydraulic brake booster can retain pressure with the ignition off. Use the specified depressurization sequence before opening a pressurized circuit. Do not drive until bleeding and all functional checks pass. 

#### Rear left · Rear right

1. Replace both sides as an axle set, one wheel at a time to contain the other pistons. These are pad-only steps. Keep the hose connected. For cylinder or hose work follow the complete removal and installation articles. · RM0000018DM000X Step 5(a) hint, one wheel at a time
2. Initially secure in P on firm level ground. Chock both sides of the wheels that stay down. If fitted, select AHC height N, switch height control OFF and confirm its lamp. Switch ignition OFF, prevent restart and wait for movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
3. With the truck stationary, ignition OFF and reservoir capped, press the brake pedal more than 40 times. Effort should fall and travel increase. If this does not happen stop and diagnose the booster and lines. · RM0000018DF000X Step 5(a) and hint, release pressure
4. Before retracting pistons check the reservoir. Allow for fluid returning as each piston moves. If necessary remove excess with a dedicated clean tool, keep above MIN and discard the removed fluid. Refit the cap. · RM0000018DF000X Opening fluid limits and cap warning
5. Loosen wheel nuts on the ground. For a shop jack follow Toyota’s lift article, including chocks before parking brake release and transmission N. Secure on stands and remove the wheel. Keep feet off the pedal with pads or calipers out. · RM0000018UP000X Steps 1 and 3, jack and stands
6. Wear eye protection and gloves. Control brake dust with approved wet methods or an enclosed HEPA system. Avoid compressed air and dry brushing. Keep dirt, fluid and grease off friction faces. · [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) Work Practices to Follow, brake dust
7. Check through the caliper window, then measure the lining alone after removal. Replace at 1.0 mm or less or if contaminated or damaged. New lining is 12.0 mm. Investigate uneven wear. · RM0000018DN000X Step 2(a), rear lining thickness
8. Hold each sliding pin while removing its bolt. Lift off the caliper and suspend it securely without twisting or loading the hose. Leave the torque plate in place. · RM0000018DP000X Step 5(a to c), hold the sliding pin
9. Remove both pads, the inner and outer shim on each pad and all four support plates. Preserve orientation. Clean and check plates. Replace any bent, cracked, worn, corroded or weak plate. · RM0000018DP000X Steps 6 to 8, pads, shims and four plates
10. Verify free sliding pins, intact boots and a sound mounting. Correct any sticking or damage before assembly. Separate the torque plate only for disc or mounting service. · RM0000018DO000X Figure 2, guide hardware and mounting
11. Measure on the swept faces with a micrometer. New thickness is 18.0 mm. Replace below 16.0 mm. Before a runout test, follow Rear Axle Shaft for the disc-off checks. Maximums are 0.06 mm play and 0.05 mm flange deviation. · RM0000018DN000X Step 4(a), rear disc metric limit
12. Use two temporary hub nuts to seat the disc for this test. Dial-indicate 10 mm from the outer rim. Limit 0.10 mm. Reindex on clean faces to minimize runout. Remove the nuts. Correct excessive runout or replace the disc before continuing. Keep at least 16.0 mm. · RM0000018DR000X Steps 1 and 2(a to d), disc seating and runout
13. Install the four support plates. Use new shims with new pads. Apply disc brake grease sparingly to both faces of each inner shim only and fit inner then outer shim to each pad. Match Toyota’s orientation. · RM0000018DM000X Steps 2 to 3, supports and inner shim grease
14. Fit the two pads to the mounting, linings toward the disc. Keep grease and oil off the swept and friction surfaces. · RM0000018DM000X Step 4(a) and notice, facing surfaces
15. Inspect pistons, boots and hose for damage or leaks. Using a suitable pad spreader, press the piston straight back. Monitor reservoir rise. Avoid pinching boots. · RM0000018DM000X Step 5(a), press in the piston
16. Never force a sticking piston. If needed, remove the caliper bleeder cap, attach a hose and open the plug to release fluid while retracting. Close before relaxing the tool. Tighten to 11 N·m and refit the cap. Repair any restriction and complete brake bleeding afterward. · RM0000018DM000X Step 5(a) hint, bleeder if difficult
17. Lay the caliper over the pads without trapping boots. Hold each sliding pin and tighten the two caliper bolts to 26 N·m. The larger torque plate bolts have a separate specification. · RM0000018DM000X Step 5(b), two slide bolts
18. Check hose routing. If the union was opened, seat the hose lock in its hole, use two new gaskets and torque to 30 N·m. Repeat on the opposite side after reassembly. Keep off the pedal until all pads and calipers are secure. · RM0000018DM000X Step 6(a) and hint, hose lock and gaskets
19. Seat pads with gentle pedal strokes, reservoir capped. Follow “Bleed the brakes” for line bleeding, final pressure release and fluid level. Booster bleeding is conditional. Check for leakage and drag before fitting wheels. · RM0000018DM000X Steps 7 to 11, fluid, bleeding and leak test
20. Remove any temporary nuts. Clean the mating faces. Start the wheel nuts by hand on clean dry threads. Snug in a star, lower safely, secure in P and tighten progressively in a star to 131 N·m (97 ft·lbf). Refit the center cap. · RM000001EH6000X Hub nut torque
21. Check for leaks, firm pedal, normal pump and lamps. Secure against rolling. With carpet removed, parking brake released and engine running in a ventilated area, reserve must exceed 116 mm at 490 N. Stop for any fault. Verify braking at walking speed in a clear, closed area. · RM0000018DJ000X Step 4(a to c), pedal reserve distance

#### Scope and references

Separated 26 N·m slide bolts from 103 N·m mounting bolts and 30 N·m hose union. Added pin counterhold, four supports, new inner and outer shims, inner shim grease only, 10 mm runout position, level and bleed. Use 16.0 mm as the disc minimum. The printed 0.611 in. conversion is inconsistent.

- RM0000018DO000X · Rear Brake • Components
- RM0000018DP000X · Rear Brake • Removal
- RM0000018DN000X · Rear Brake • Inspection
- RM0000018DR000X · Rear Brake • Reassembly
- RM0000018DM000X · Rear Brake • Installation
- RM0000018S7000X · Rear Axle Shaft • ON-Vehicle Inspection
- RM0000018DF000X · Brake Fluid • Bleeding
- RM0000018DK000X · Brake System • Precaution
- RM000001EH6000X · Tire AND Wheel • Torque Specifications
- RM000001EZD000X · Brake • Service Data
- RM000001EZE000X · Brake • Torque Specifications
- [EPC-brake-rear](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/rear_disc_brake_caliper_dust_cover.html>) · U.S. parts listing • Rear caliper, pads and hardware
- [EPC-brake-tubes](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/brake_tube_clamp.html>) · U.S. parts listing • Brake tubes and hose supersessions
- [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) · EPA • Safe cleanup during brake work
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations
- RM0000018DJ000X · Brake Pedal • ON-Vehicle Inspection

### Rear disc and parking brake shoes

**A · 2006 U.S. Toyota reference**

RM0010U · Rear disc, parking shoes and linkage

Chock both front wheels before releasing the lever. Spring tools and the Toyota plate are essential for hardware orientation. The settling test requires a qualified driver on a closed course.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Use the Parking Brake Assembly plate for the spring, clip and lubricant markings. The 13 N·m bolts locate the bellcrank bracket. The 5.4 N·m locknut sets its stop. Inspect for a seized pivot before forcing off the disc.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Stored brake pressure**  
The hydraulic brake booster can retain pressure with the ignition off. Use the specified depressurization sequence before opening a pressurized circuit. Do not drive until bleeding and all functional checks pass. 

#### Rear left · Rear right

1. Initially secure in P on firm level ground. Chock both sides of the wheels that stay down. If fitted, select AHC height N, switch height control OFF and confirm its lamp. Switch ignition OFF, prevent restart and wait for movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
2. Before lifting, secure the front wheels with chocks in both directions. Only then release the parking brake. Plan to support both sides of the rear for adjustment. Work one side at a time and record hardware positions on both sides. · RM0000018UP000X Step 3(c to f), chocks and parking brake
3. Loosen wheel nuts on the ground. For a shop jack follow Toyota’s lift article, including chocks before parking brake release and transmission N. Secure on stands and remove the wheel. Keep feet off the pedal with pads or calipers out. · RM0000018UP000X Steps 1 and 3, jack and stands
4. Wear eye protection and gloves. Control brake dust with approved wet methods or an enclosed HEPA system. Avoid compressed air and dry brushing. Keep dirt, fluid and grease off friction faces. · [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) Work Practices to Follow, brake dust
5. Remove the two torque plate bolts and washers. Hang the caliper and torque plate together from a secure support. Leave the hose connected and free of tension or twists. · RM0000018E0000X Step 2(a to b), suspend complete caliper
6. Mark the disc to the hub. If it binds, back off the shoe adjuster through the access hole until free. Check for seized linkage. Forcing against the shoes can break hold-downs. · RM0000018E0000X Step 3(a to b) and hint, binding disc
7. Pull off the disc and inspect the inner drum. To change only the disc, retain sound shoe hardware and go to the drum measurements, then refit the disc and set clearances. · RM0000018E0000X Step 3(b), remove rear disc
8. For shoe work, use eye protection and control spring energy. Follow the side-specific layout. With needle-nose pliers remove the spring and tension spring, then remove both shoe return springs with Toyota tool 09717-20010. · RM0000018E0000X Steps 4 to 5, tension and return springs
9. Take out the shoe strut and its spring. Slide the rear shoe out enough to remove the adjuster and remaining tension spring. Keep the adjusting mechanism oriented for this side. · RM0000018E0000X Steps 6 and 7(a to b), strut and adjuster
10. Remove the two hold-down cups, spring and pin at the rear shoe. Slide the front shoe out, disconnect the short No. 2 cable from its lever and release its hold-down assembly. · RM0000018E0000X Steps 7(c) and 8, hold-downs and cable
11. Measure each lining alone. New is 4.0 mm. Replace at 1.0 mm or less or for severe or uneven wear. Inspect all hardware, the boot and both cables for wear, binding, rust or damage. · RM0000019XF000X Steps 1 to 2, wear and lining thickness
12. Gauge the drum bore in the disc. New is 230 mm, maximum 231 mm. Replace an oversize disc. Check full shoe contact with chalk and remove the chalk afterward. Use replacement shoes or specialist service if contact is poor. · RM0000019XF000X Steps 3 to 4, drum bore and chalk contact
13. For shoe renewal, remove the C-washer and transfer the shim and lever. Use a new C-washer. Measure lever clearance with a feeler gauge. It must be below 0.25 mm. Select a 0.3, 0.4, 0.5, 0.6 or 0.9 mm shim as required and recheck. · RM0000019XF000X Step 5(a to b), lever clearance and shims
14. If the bellcrank binds, stop and service it per the removal diagram before adjusting. Use new C-washers wherever removed. Its two bracket bolts tighten to 13 N·m. The stopper locknut uses a different torque. · RM0000018DZ000X Component plate, bellcrank bolts and clips
15. Use high-temperature grease only at the indicated backing plate contact pads. Apply lithium soap base glycol grease to the specified lever pivot and bellcrank pin and boot contacts. Refer to the two arrow types on the components drawing. Keep linings and drum clean. · RM0000018DZ000X Component plate, two grease symbols
16. Fit the front shoe and hold-down hardware, hook up the short cable and seat the shoe. Refit rear hold-down hardware, the lower tension spring and adjuster with the star wheel aligned to its access hole. Seat the rear shoe. · RM0000018E0000X Steps 7 to 8 in reverse, both shoes
17. Install the strut and spring as recorded. Verify all notches engage the webs and lever as shown. Check that the adjuster operates freely. · RM0000018E0000X Step 6 in reverse, strut and spring
18. Use the return spring tool to install both upper return springs. Restore the spring and tension spring removed first. Check all hooks, cups, pins and clips against the drawing and verify nothing projects into the drum. · RM0000018E0000X Steps 4 to 5 in reverse, return springs
19. With the disc off, confirm bearing play up to 0.06 mm and flange deviation up to 0.05 mm per Rear Axle Shaft. Repair any fault first. Refit the disc on clean faces at the matchmarks or choose the lowest runout for a new disc. Keep the parking brake released. · RM0000018S7000X Step 1(c to e), checks before disc refit
20. Measure on the swept faces with a micrometer. New thickness is 18.0 mm. Replace below 16.0 mm. Use the metric minimum. The printed 0.611 in conversion is inconsistent. Check for scoring and surface damage. · RM0000018DN000X Step 4(a), rear disc metric limit
21. Use two temporary hub nuts to seat the disc for this test. Dial-indicate 10 mm from the outer rim. Limit 0.10 mm. Reindex on clean faces to minimize runout. Remove the nuts. Correct excessive runout or replace the disc before continuing. Keep at least 16.0 mm. · RM0000018DR000X Steps 1 and 2(a to d), disc seating and runout
22. Fit the caliper and torque plate with both washers and bolts. Tighten the mounting bolts to 103 N·m. Check the hose route. If the caliper itself was separated, its two slide bolts take 26 N·m with the pins held. · RM0000018DM000X Steps 1 and 5(b), mounting and slide bolts
23. With the parking lever fully released and truck secured, disconnect the external parking cable from the bellcrank. Remove the bellcrank spring hardware and loosen the stopper bolt. Verify free movement of the cable, equalizer and pivots. · RM0000018E1000X Step 1(a to c), release bellcrank
24. Temporarily hold the disc with three hub nuts. Remove the access plug. Turn the shoe adjuster through the hole until the disc locks, then back off eight notches. Verify release and refit the plug. · RM0000018E1000X Step 1(d to h), three nuts and eight notches
25. Pull the bellcrank to take up all internal play. Turn its adjusting bolt in to touch the dust seal, back it out one full turn, hold there and tighten the locknut to 5.4 N·m (48 in·lbf). · RM0000018E1000X Step 2(a to c), stopper and locknut
26. Restore the springs, reconnect the cable and secure its pin and clips. Remove the three temporary nuts. Repeat at the other rear wheel. Verify full release and no drag on both sides. · RM0000018E1000X Step 2(d to f), spring, cable and nuts
27. Finish the opposite side. With both sides assembled, seat the pads. Perform the brake line bleed and check fluid level, pedal, leaks, both brake functions and warning lights before moving the truck. · RM0000018DF000X Opening hint and steps 4 to 5, all four lines
28. Remove any temporary nuts. Clean the mating faces. Start the wheel nuts by hand on clean dry threads. Snug in a star, lower safely, secure in P and tighten progressively in a star to 131 N·m (97 ft·lbf). Refit the center cap. · RM000001EH6000X Hub nut torque
29. After both sides are set, pull the lever with about 196 N (44 lbf). Target four to six clicks. If outside range, release, loosen the turnbuckle locknut, adjust the cable and secure the nut at 5.4 N·m. Recheck travel. · RM0000018E2000X Steps 1 to 2, travel and turnbuckle
30. Confirm both wheels release without drag and the brake holds the secured truck. A binding cable, bellcrank or shoe needs repair. Do not mask it by tightening the cable. · RM0000018E2000X Step 2 hint, verify shoe clearance first
31. Only after shoe or disc installation, verify both brakes, absence of leaks and normal warnings first. Have a qualified technician settle the shoes on a level, dry, closed course with ample stopping and cooling space. Never attempt this in traffic. · RM0000018E1000X Step 3(a), safe settling conditions
32. Toyota’s settling test is about 50 km/h (31 mph), release button held in and 88 N (19.8 lbf) pull for about 400 m (¼ mile). Release fully. Toyota specifies two or three repeats. Stop for instability, drag or overheating. Recheck after cooling. · RM0000018E1000X Step 3(a to d), speed, force and distance
33. After both sides are set, pull the lever with about 196 N (44 lbf). Target four to six clicks. If outside range, release, loosen the turnbuckle locknut, adjust the cable and secure the nut at 5.4 N·m. Recheck travel. · RM0000018E2000X Steps 1 to 2, recheck after settling
34. Confirm both wheels release without drag and the brake holds the secured truck. A binding cable, bellcrank or shoe needs repair. Do not mask it by tightening the cable. · RM0000018E1000X Steps 4 to 5, final lever check

#### Related repairs

- [Brakes](brk.md) · Replace the rear pads
- [Brakes](brk.md) · Adjust the parking brake

#### Scope and references

Separated the disc-only branch. Verified minimum lining, maximum bore, shoe contact, under 0.25 mm lever clearance, shim choices, new C-washers, distinct greases, two runout nuts versus three adjustment nuts and 13 N·m bracket versus 5.4 N·m stopper locknut. Added post-settling recheck.

- RM0000018DZ000X · Parking Brake Assembly • Components
- RM0000018E0000X · Parking Brake Assembly • Disassembly
- RM0000019XF000X · Parking Brake Assembly • Inspection
- RM0000018E1000X · Parking Brake Assembly • Reassembly
- RM0000018E2000X · Parking Brake Lever • ON-Vehicle Inspection
- RM0000018DN000X · Rear Brake • Inspection
- RM0000018DR000X · Rear Brake • Reassembly
- RM0000018DM000X · Rear Brake • Installation
- RM0000018S7000X · Rear Axle Shaft • ON-Vehicle Inspection
- RM000001EH6000X · Tire AND Wheel • Torque Specifications
- RM000001EZF000X · Parking Brake • Service Data
- RM000001EZG000X · Parking Brake • Torque Specifications
- RM0000018DF000X · Brake Fluid • Bleeding
- RM0000018DK000X · Brake System • Precaution
- [EPC-brake-parking](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/parking_brake_cable.html>) · U.S. parts listing • Parking brake and cables
- [MUD-brake-shoes](<https://forum.ih8mud.com/threads/rth-rear-brakes-parking-brake.886254/>) · IH8MUD • Parking brake drag and binding bellcranks
- [MUD-brake-stuck](<https://forum.ih8mud.com/threads/help-i-broke-something-in-the-rear-parking-brake.654888/>) · IH8MUD • Damage from forcing a stuck rear disc
- [EPA-brakes](<https://www.epa.gov/asbestos/current-best-practices-preventing-asbestos-exposure-among-brake-and-clutch-repair-0>) · EPA • Safe cleanup during brake work
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Adjust the parking brake

**A · 2006 U.S. Toyota reference**

RM0010U · Shoe, bellcrank and parking lever adjustment

Secure the truck independently before releasing the parking brake. A tight cable can conceal seized linkage or incorrect shoe clearance.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Use Parking Brake Assembly reassembly steps 1 to 2 and Parking Brake Lever inspection steps 1 to 2. New shoes or discs require the additional settling operation in reassembly step 3.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Returning to service**  
Before moving the vehicle, confirm the wheel and brake fasteners, pedal feel and all system checks. Restore normal height control on the ground with everyone clear. [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

#### Rear left · Rear right

1. On level ground, secure the truck against rolling. Pull the parking brake lever upward with about 196 N (44 lbf). Expect four to six clicks. Check for uneven holding and drag even if the count is correct. · RM0000018E2000X Step 1(a), lever force and clicks
2. Initially secure in P on firm level ground. Chock both sides of the wheels that stay down. If fitted, select AHC height N, switch height control OFF and confirm its lamp. Switch ignition OFF, prevent restart and wait for movement to stop. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Page 162, disable AHC before jacking
3. Secure the front wheels with chocks in both directions. Release the lever fully. Plan to support both sides of the rear for adjustment. Set shoe clearance and linkage at both drums before changing cable length. · RM0000018UP000X Step 3(c to f), front wheel chocks
4. Loosen wheel nuts on the ground. For a shop jack follow Toyota’s lift article, including chocks before parking brake release and transmission N. Secure on stands and remove the wheel. Keep feet off the pedal with pads or calipers out. · RM0000018UP000X Steps 1 and 3, jack and stands
5. With the parking lever fully released and truck secured, disconnect the external parking cable from the bellcrank. Remove the bellcrank spring hardware and loosen the stopper bolt. Verify free movement of the cable, equalizer and pivots. · RM0000018E1000X Step 1(a to c), release bellcrank
6. Temporarily hold the disc with three hub nuts. Remove the access plug. Turn the shoe adjuster through the hole until the disc locks, then back off eight notches. Verify release and refit the plug. · RM0000018E1000X Step 1(d to h), three nuts and eight notches
7. Pull the bellcrank to take up all internal play. Turn its adjusting bolt in to touch the dust seal, back it out one full turn, hold there and tighten the locknut to 5.4 N·m (48 in·lbf). · RM0000018E1000X Step 2(a to c), stopper and locknut
8. Restore the springs, reconnect the cable and secure its pin and clips. Remove the three temporary nuts. Repeat at the other rear wheel. Verify full release and no drag on both sides. · RM0000018E1000X Step 2(d to f), spring, cable and nuts
9. Remove any temporary nuts. Clean the mating faces. Start the wheel nuts by hand on clean dry threads. Snug in a star, lower safely, secure in P and tighten progressively in a star to 131 N·m (97 ft·lbf). Refit the center cap. · RM000001EH6000X Hub nut torque
10. After both sides are set, pull the lever with about 196 N (44 lbf). Target four to six clicks. If outside range, release, loosen the turnbuckle locknut, adjust the cable and secure the nut at 5.4 N·m. Recheck travel. · RM0000018E2000X Steps 1 to 2, travel and turnbuckle
11. Confirm both wheels release without drag and the brake holds the secured truck. A binding cable, bellcrank or shoe needs repair. Do not mask it by tightening the cable. · RM0000018E2000X Step 2 hint, verify shoe clearance first
12. After new shoes or a disc, also follow the controlled settling and final lever checks in “Rear disc and parking brake shoes”. · RM0000018E1000X Steps 3 to 5, settling and recheck

#### Scope and references

Verified the three-nut hold, eight notches, one turn from contact, 5.4 N·m locknuts and four to six clicks at 196 N. Cable adjustment follows both drums.

- RM0000018E2000X · Parking Brake Lever • ON-Vehicle Inspection
- RM0000018DZ000X · Parking Brake Assembly • Components
- RM0000018E1000X · Parking Brake Assembly • Reassembly
- RM000001EZF000X · Parking Brake • Service Data
- RM000001EZG000X · Parking Brake • Torque Specifications
- RM000001EH6000X · Tire AND Wheel • Torque Specifications
- RM0000018DK000X · Brake System • Precaution
- [EPC-brake-parking](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/parking_brake_cable.html>) · U.S. parts listing • Parking brake and cables
- [MUD-brake-cable](<https://forum.ih8mud.com/threads/parking-brake-wont-budge.1260944/>) · IH8MUD • No. 1 cable removal and axle routing
- [EPC-brake-axle-cable](<https://dream-fontanilles.com/en/handbrake-system/10211-handbrake-cable-for-toyota-land-cruiser-j10-n-2-original-toyota-land-cruiser.html>) · Cable position cross-check • No. 2 rear right
- [MUD-brake-shoes](<https://forum.ih8mud.com/threads/rth-rear-brakes-parking-brake.886254/>) · IH8MUD • Parking brake drag and binding bellcranks
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

### Release the stored pressure

**A · 2006 U.S. Toyota reference**

RM0010U · Release booster hydraulic pressure

Stationary service only. In motion, use firm continuous pedal force to stop safely. Repeated presses use up the remaining assist. The accumulator retains its gas charge.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Use the booster removal notice and Brake Fluid step 5. For a reservoir refill, compare the owner’s instructions on printed pages 318 to 319. Releasing hydraulic pressure leaves the nitrogen chamber charged.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Stored brake pressure**  
The hydraulic brake booster can retain pressure with the ignition off. Use the specified depressurization sequence before opening a pressurized circuit. Do not drive until bleeding and all functional checks pass. 

1. Stationary service only. While driving with a brake warning or loss of assist, apply steady firm pedal pressure and stop safely. Pumping the pedal consumes remaining assist. Arrange recovery if a warning or fault persists. · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) Pages 231 to 232, loss of brake assist
2. Secure in P with wheels chocked. Record diagnostic codes and freeze frame data before disturbing parts. Stop the engine, switch ignition OFF and prevent restart. Wear eye protection and gloves. Keep the reservoir cap on to contain spray. · RM0000019JX000X Caution, record DTCs and freeze frames
3. With the truck stationary, ignition OFF and reservoir capped, press the brake pedal more than 40 times. Effort should fall and travel increase. If this does not happen stop and diagnose the booster and lines. · RM0000018DF000X Step 5(a) and hint, pressure release
4. The pump can recharge the system at key ON. Keep ignition OFF until the work is complete. Never loosen a tube to test for pressure. The accumulator retains nitrogen pressure. Leave its shell intact and use professional disposal. · RM0000019ZD000X Opening notice, keep ignition off
5. For booster removal, next disconnect the negative battery cable and wait at least 90 seconds for SRS backup power to discharge. Follow the full removal article. Never bend the high-pressure No. 1 actuator tube. Pressure release alone is not a removal procedure. · RM0000019ZD000X Opening notice and step 1, SRS wait
6. For a level check alone, after release stop pedaling, remove the cap and fill only to MAX with newly opened SAE J1703 or FMVSS 116 DOT 3 brake fluid. Refit the cap. A low or falling level requires diagnosis. · RM0000018DF000X Step 5(b), DOT 3 and MAX level
7. After repairs, secure all lines and connectors, perform required bleeding and initialization, then confirm no leaks, normal pump shutoff, a firm pedal and normal warnings. Do not drive with a fault. · RM0000019ZA000X Steps 9 to 16, bleed, inspection and reset

#### Scope and references

Required cap on through pedal movement, ignition OFF, more than 40 strokes plus tactile confirmation, no reactivation during removal, 90-second SRS precaution for booster work and no pressure test by opening a tube.

- RM0000019ZD000X · Hydraulic Brake Booster • Removal
- RM0000018DF000X · Brake Fluid • Bleeding
- RM0000019ZG000X · Hydraulic Brake Booster • ON-Vehicle Inspection
- RM0000018DJ000X · Brake Pedal • ON-Vehicle Inspection
- RM0000019ZA000X · Hydraulic Brake Booster • Installation
- RM0000019Z9000X · Hydraulic Brake Booster • Disposal
- RM0000019JX000X · Vehicle Stability Control System • Precaution
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [EPC-brake-booster](<https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/power_train_chassis/brake_master_cylinder.html>) · U.S. parts listing • Master cylinder and booster

### Bleed the brakes

**A · 2006 U.S. Toyota reference**

RM0010U · Brake fluid and hydraulic booster bleed

Use a trained helper and newly opened DOT 3. If the booster was disassembled, a line opened at the booster or the reservoir ran dry, a booster bleed with suitable equipment is required. Keep the cap on for pedal strokes.

> If BRAKE stays on after releasing the parking brake with the engine running, comes on with the buzzer or stays on with ABS, press firmly, stop safely at once and arrange recovery. The booster retains high pressure after shutdown. Keep the reservoir capped during pedal strokes. For service park level, chock the wheels and support the truck securely.

Read Brake Fluid steps 1 and 4 to 5 for wheel lines and level. Use either step 2 or 3 for the booster. Keep the checker diagram and tool instructions open for that branch. For ordinary lines the powered rear sequence is taken from step 2, where pump pressure can maintain flow.

**Workshop procedure**  
The steps describe the service sequence. Read the cited instructions for tool setups, diagrams, test branches and prerequisites before starting. Use qualified service when the specified equipment or training is unavailable. 

**Stored brake pressure**  
The hydraulic brake booster can retain pressure with the ignition off. Use the specified depressurization sequence before opening a pressurized circuit. Do not drive until bleeding and all functional checks pass. 

**Hydraulic suspension**  
Support the frame before releasing any pressure. Keep clear of the body, axles and wheels. The vehicle can drop abruptly. AHC OFF stops automatic adjustment but does not depressurize the hydraulic system. 

**Lifting a truck with AHC**  
Unload it on firm level ground. Switch height control off and stop the engine before jacking. Use Toyota’s support diagram for your lift type. Never use a plate lift. For a shop jack and stands, chock as shown in §3 before releasing the parking brake and selecting N. When raising just one end, block both sides of the wheels staying on the ground. Follow the separate chocking directions for lifting both ends and for lowering. For an emergency wheel change, follow the owner’s manual instead. Confirm stable support on the prescribed stands or a locked lift. The front jack point is on the under cover. Transfer the load completely to the prescribed supports and clear the jack before disturbing any guard. Never go under a jack-supported truck. AHC OFF does not release hydraulic pressure. See the owner’s manual, p. 162. RM0000018UP000X · [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>)

1. Read all branches first. Use a trained helper. Secure in P, chock and disable AHC if fitted. If lifting, follow Toyota’s chock, parking brake, selector and support instructions for your lift method. Keep the engine stopped. Ensure calipers, pads and discs are secure and lines and wiring complete. Record DTCs and freeze frames. · RM0000019JX000X Caution, DTCs and freeze frames
2. Wear gloves and eye protection. Keep the reservoir capped whenever the pedal moves. Ignition OFF, press more than 40 times until effort drops and travel increases. Stop if it does not. With feet off the pedal fill with fresh SAE J1703 or FMVSS 116 DOT 3 and recap. · RM0000018DF000X Opening notices, steps 1 and 5(a)
3. Maintain MIN to MAX throughout. Close the bleeder before releasing the pedal or pausing to top up. Collect fluid through a clear hose into a suitable container. Never reuse fluid. Wash spills off paint promptly. Stop for absent flow or leaks. If the reservoir runs dry, restart with booster bleeding. · RM0000018DF000X Opening hint and step 4(a to d), fluid and hose
4. Booster bleed applies after booster disassembly, a line disconnected at the booster or an empty reservoir. Choose one tool path. Without those conditions go to step 14 for the wheel line bleed. Do not proceed without the required tool for booster work. · RM0000018DF000X Steps 2 to 3, when to bleed the booster
5. Tester path goes to step 6. For the ABS actuator checker only, ignition OFF, disconnect the two booster plugs shown in Toyota’s step 3 figure. Fit 09990-00150 and sub-harness 09990-00480 using AIR BLEED exactly as drawn. Red lead to battery positive, black to negative. · RM0000018DF000X Step 3(a to c), AIR BLEED connection diagram
6. Both booster paths. Cap on, ignition OFF, press the pedal more than 40 times. Key ON, confirm the pump stops after about 30 to 40 seconds. If it does not, switch OFF and repeat this release and charge check. Stop for diagnosis if unsuccessful. Avoid continuous pump operation. · RM0000018DF000X Steps 2(a to c) and 3(d to f), pump stop
7. Keep ignition ON. Press the pedal more than 20 times. Watch the reservoir. Bleed right front, then left front. Remove each bleeder cap and secure a hose. With the hose in place, press several times, hold down, open plug, then close when flow stops before pedal release. Repeat until clear of air. · RM0000018DF000X Steps 2(d to e), 3(g to h) and 4, fronts
8. Bleed right and left rear in turn. With each bleeder cap removed and hose secured, hold the pedal down and open briefly. Pump pressure can maintain continuous flow. Close before release. Avoid repeated pumping and stop before MIN. For checker go to step 11. For tester continue. · RM0000018DF000X Steps 2(f) and 3(i), powered rear bleed
9. Tester only. Key OFF, connect Toyota Intelligent Tester with CAN VIM or a verified equivalent to DLC3. Key ON, select AIR BLEEDING. Choose FR LINE. With it active, press and hold to bleed right front. Close before release. Repeat until bubble-free. · RM0000018DF000X Step 2(g to h), tester and FR LINE
10. Repeat using FL LINE for left front. Select RR LINE and bleed both rear calipers under tester control. Follow the tester prompts and limits. Close each bleeder before release. End the utility and disconnect per the tool instructions. Go to step 13. · RM0000018DF000X Step 2(i to k), FL LINE and RR LINE
11. ABS actuator checker only. Select FRONT RH. Hold MAIN, press and hold the pedal and bleed the right front. Repeat until no air. Repeat at FRONT LH for left front. Limit MAIN to 10 seconds per operation and wait more than 20 seconds between activations. · RM0000018DF000X Step 3(j to k) and notices, MAIN limits
12. Checker only. Hold SUB LH and SUB RH together for right rear, repeat until clear, then left rear. Use short cycles with more than 20 seconds rest. Key OFF. Disconnect checker and sub-harness as directed and reconnect both booster plugs. · RM0000018DF000X Step 3(l to o), SUB switches and reconnection
13. After either booster method, clear service-related codes per the VSC procedure with an appropriate tester and check for returns. A persistent warning, pump fault or code needs diagnosis. Continue with the wheel line bleed. · RM000001A5O000X Steps 2 and 4 to 5, tester and lamps
14. Wheel lines, all four. Toyota step 4 gives the pedal method without a fixed corner order. Here the fronts precede the rears as in Toyota’s booster sequence. Check fluid and cap, ignition ON with engine stopped for pump assist. Wait for normal pump shutoff. · RM0000018DF000X Step 4, all wheels, with step 2(d to f)
15. Remove the caliper bleeder cap. With a clear hose secured, have the helper press several times then hold down. Open the right front bleeder. As flow stops close it before pedal release. Repeat until free of air. Repeat at the left front. Finish each plug at 11 N·m and refit caps. · RM0000018DF000X Step 4(a to e), pedal sequence and torque
16. At each rear remove the bleeder cap and secure a hose. Hold the pedal down. Pump pressure can sustain flow after one press. Open briefly, close before releasing and repeat until bubble-free. Keep above MIN and avoid running the pump continuously. Tighten every plug to 11 N·m and refit caps. · RM0000018DF000X Steps 2(f) and 4, rear flow and torque
17. With all plugs closed, reservoir capped and ignition OFF, press the pedal more than 40 times. Confirm reduced effort and longer travel. Stop pedaling. Only then remove the reservoir cap, fill to MAX with newly opened specified fluid and recap. Never set the final level under accumulator pressure. · RM0000018DF000X Step 5(a to b), pressure release before MAX
18. Ignition ON, verify normal pump stop, check bleeders, fittings and hoses for leaks under pedal pressure and scan for faults. After booster work complete Toyota’s booster inspection and required initialization. Refit removed wheels and torque to 131 N·m. · RM0000019ZA000X Steps 14 to 16, leak test and booster checks
19. Check for leaks, firm pedal, normal pump and lamps. Secure against rolling. With carpet removed, parking brake released and engine running in a ventilated area, reserve must exceed 116 mm at 490 N. Stop for any fault. Verify braking at walking speed in a clear, closed area. · RM0000018DJ000X Step 4(a to c), pedal reserve distance

#### Related repairs

- [Brakes](brk.md) · Release the stored pressure

#### Scope and references

Separated ordinary wheel bleeding from both tool procedures. Verified pump and pedal cycles, FR then FL and both wheels under RR, checker cable and selector limits, 11 N·m bleeders, DTC clear, final ignition-off pressure release and level check. Step 4 specifies no fixed corner order or new ignition state. The powered rear example follows step 2.

- RM0000018DF000X · Brake Fluid • Bleeding
- RM0000019ZG000X · Hydraulic Brake Booster • ON-Vehicle Inspection
- RM0000019ZA000X · Hydraulic Brake Booster • Installation
- RM000001A5O000X · Vehicle Stability Control System • DTC Check / Clear
- RM0000019JX000X · Vehicle Stability Control System • Precaution
- RM0000018DJ000X · Brake Pedal • ON-Vehicle Inspection
- RM0000018DK000X · Brake System • Precaution
- RM000001EH6000X · Tire AND Wheel • Torque Specifications
- RM0000018DS000X · Front Brake • Installation
- RM0000018DM000X · Rear Brake • Installation
- [OM60B63U](<https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf>) · 2006 Land Cruiser owner’s manual • OM60B63U
- [MUD-brake-flow](<https://forum.ih8mud.com/threads/good-brake-bleeder-for-100-going-to-do-my-rear-brakes.1239422/page-2>) · IH8MUD • Powered rear bleeders and reservoir drawdown
- RM0000018UP000X · Repair Instruction • Vehicle Lift AND Support Locations

## Symptoms

### The pedal is low or feels soft

1. Stop safely and arrange recovery. Look for fluid loss at the pipes, hoses, unions, calipers and booster. Repair leaks first.
2. Check for air in the system and damaged piston seals at both axles. If the system was opened, use the applicable bleed sequence.
3. Have the hydraulic booster tested if the fault persists. Verify pedal reserve, pressure retention and warning lamps before driving. RM0000018DL000X · RM0000019ZG000X

### The brakes drag

1. Stop driving if a wheel overheats or the truck pulls. Secure the truck. Measure pedal free play with booster pressure released as specified.
2. Check parking lever travel, sticking cables, bellcranks and shoe clearance before adjusting the cable. Check both axles for damaged pads or seized pistons and inspect rear slide pins and return springs.
3. If drag persists, check for residual hydraulic pressure and test the booster. RM0000018DL000X · RM0000018DJ000X

### The truck pulls to one side

1. Stop safely. Check the front and rear caliper pistons for sticking. Inspect both sides for contaminated, cracked or distorted pads and scored discs.
2. Correct the cause of contamination. Have the booster tested if mechanical and friction parts pass inspection. RM0000018DL000X

### The pedal is hard, but the brakes are weak

1. Press firmly and stop immediately in a safe place. Do not pump the pedal. Arrange recovery. Loss of assist can greatly increase stopping distance.
2. Record lamps, buzzer and brake codes. Check for leaks or trapped air, worn or contaminated pads, scored discs and loss of hydraulic assist.
3. Test the booster and its power supply using the factory procedures. RM0000018DL000X · RM0000019ZG000X

### The brakes make noise

1. Stop for grinding or any change in braking. Inspect both axles for cracked, dirty, distorted or glazed pads, loose bolts and scored discs.
2. Inspect the support plates, rear slide pins, springs, shims and parking shoe hold-down hardware. RM0000018DL000X

### The pump is noisy

1. A brief pulse after starting or using the pedal can be normal. For prolonged or repeated runs, warnings or poor braking, stop safely and arrange recovery.
2. Inspect for fluid loss and save the codes. Check pressure retention and pump operation. Inspect the bracket and isolators for contact. Toyota requires both gaps A and B to exceed 0.3 mm at assembly. RM0000018DL000X · RM0000019ZF000X

### The BRAKE light is on

1. If BRAKE stays on with the engine running and parking brake released, comes on with a buzzer or stays on with ABS, press firmly, stop immediately in a safe place and arrange recovery.
2. At startup the lamp may take about 60 seconds to go out. A brief warning after repeated pedal use should clear within seconds. Do not dismiss a warning in motion.
3. With the truck secured, check parking brake release, fluid level, leaks, wear, booster supply and assist. For a lamp fault, test the parking and fluid-level switches, then read ABS codes before checking the meter circuit. RM000001BTP000X · RM0000018DL000X

### The ABS light is on

1. If BRAKE is also on, stop immediately in a safe place and arrange recovery. Braking may become unstable.
2. The startup lamp check normally takes a few seconds. Toyota allows about 60 seconds if it then goes out. A persistent ABS lamp alone can mean loss of ABS, brake assist, traction and stability control. Have it serviced promptly.
3. Save fault data before touching connectors. Check skid ECU connector seating and codes. If the lamp stays on without a code, check battery voltage and use the lamp circuit test. RM000001A6D000X · RM000001BTQ000X

### ABS does not work

1. Avoid deliberate skid tests. Confirm warning lamp operation and codes. Check related fuses, relays and ignition feeds.
2. Compare tire sizes, inflation and wheel speeds. Inspect sensor mounting and rotors. If response is weak or brake assist is absent, also verify the stop light input.
3. Have a shop test the hydraulic booster with Toyota equipment and check for leakage. The skid ECU is a final possibility after these tests pass. RM000001A5G000X · RM0000019ZG000X

### Stability control does not work

1. Check the selected mode and center differential indication. A locked center differential disables VSC. Record all codes and freeze frames, including network faults.
2. Check the fuses, relays, ignition supply, hydraulic leakage and wheel speeds. For VSC, continue with deceleration, yaw and steering angle. Confirm calibration after relevant repairs.
3. If TRAC alone is in question, start with codes, ignition feeds, leakage and wheel speed signals. Avoid deliberate wheelspin. RM000001A5G000X · RM000001A55000X

### The parking brake slips or the lever travels too far

1. Secure the truck in P on level ground with chocks. Inspect the cables, shoe condition and bellcranks. The shoes must be set before the cable.
2. With the shoes set and no drag, the lever should move 4 to 6 clicks at about 196 N. Check both rear wheels again after adjustment. Arrange professional bedding after shoe or drum replacement. RM0000018E1000X · RM0000018E2000X

### Several warning lights come on together

1. A BRAKE warning with ABS, a buzzer or reduced assist requires an immediate safe stop and recovery. A single ABS or brake assist fault can also disable traction and stability control.
2. Preserve codes and freeze frames before disconnecting or clearing anything. Record the system state, wheel speed, stop switch, pressure signal, yaw and steering. Check battery voltage first. Toyota’s preliminary range is 11 to 14 V.
3. Check body multiplex communication and CAN before local faults. Diagnose the indicated systems. A VSC report of an engine or ABS fault directs you back to that system. RM000001A53000X · RM000001A5S000X · RM000001A5R000X

### A warning lamp or the VSC buzzer fails its check

1. In P with wheels chocked and parking brake released, check the key-on sequence. ABS, BRAKE, VSC TRAC, VSC OFF, slip and TRAC should light for about 3 s. A missing lamp needs diagnosis even if there is no stored code.
2. Check fuses, relays, ECU plugs, codes, indicator command, combination meter and wiring for that lamp. Include the center lock input for VSC OFF. RM000001A5P000X · RM000001A5G000X · RM000001BU6000X
3. For a silent buzzer, use the skid ECU active test. If silent on command, inspect the buzzer and harness before the ECU. RM000001BU3000X

### The scanner cannot read codes or sensor checks will not start

1. Use a Toyota-capable tool with the correct CAN interface. Verify the tool on another vehicle and check DLC3 power and grounds. Preserve stored data. Never bypass CAN wiring.
2. For missing blink codes, verify the ABS and VSC TRAC lamps, center lock indication and TC circuit. For sensor test mode, check TS. At DLC3 with ignition ON and no jumper, expect 10 to 14 V from pin 13 TC or pin 12 TS to pin 4 CG. Identify the connector face first. RM000001A5N000X · RM000001BU4000X · RM000001BU5000X
3. Use the factory test area and equipment. Steering input or slip can invalidate the straight-line wheel check. Read both lamp groups. Ordinary code clearing, test mode and zero-point calibration are separate procedures. RM000001A5P000X · RM000001A5O000X · RM000001A55000X

## Trouble codes

- **C0200** · ABS 31. Right front speed pulses missing, interrupted or noisy. Compare live speeds. Check the sensor, harness, seating and waveform. Inspect the tip and 48 teeth if the trace is noisy. Clear and recheck the code after repair. RM000001A5T000X
- **C0205** · ABS 32. Left front speed pulses missing, interrupted or noisy. Compare live speeds. Check the sensor, harness, seating and waveform. Inspect the tip and 48 teeth if the trace is noisy. Clear and recheck the code after repair. RM000001A5T000X
- **C0210** · ABS 33. Right rear speed pulses missing, interrupted or noisy. Compare live speeds. Check the sensor, harness, seating and waveform. Inspect the tip and 48 teeth if the trace is noisy. Clear and recheck the code after repair. RM000001A5T000X
- **C0215** · ABS 34. Left rear speed pulses missing, interrupted or noisy. Compare live speeds. Check the sensor, harness, seating and waveform. Inspect the tip and 48 teeth if the trace is noisy. Clear and recheck the code after repair. RM000001A5T000X
- **C0226** · ABS 21. Right front hold or release circuit open or shorted. Use the wiring diagram for SFRH and SFRR. Test the isolated coils, then wiring to the skid ECU. An out-of-spec coil points to the actuator. Check connections if the code returns. RM000001A5H000X
- **C0236** · ABS 22. Left front hold or release circuit open or shorted. Use the wiring diagram for SFLH and SFLR. Test the isolated coils, then wiring to the skid ECU. An out-of-spec coil points to the actuator. Check connections if the code returns. RM000001A5H000X
- **C0246** · ABS 23. Right rear hold or release circuit open or shorted. Use the wiring diagram for SRRH and SRRR. Test the isolated coils, then wiring to the skid ECU. An out-of-spec coil points to the actuator. Check connections if the code returns. RM000001A5H000X
- **C0256** · ABS 24. Left rear hold or release circuit open or shorted. Use the wiring diagram for SRLH and SRLR. Test the isolated coils, then wiring to the skid ECU. An out-of-spec coil points to the actuator. Check connections if the code returns. RM000001A5H000X
- **C0278** · ABS 11. ABS SOL contacts fail to close on command. Use the relay active test. If it fails, check the relay block to BS, relay, actuator and control circuit. If it passes, check the skid ECU to actuator wiring before the factory substitution test. RM000001A5M000X
- **C0279** · ABS 12. ABS SOL contacts appear closed with the relay commanded off. Check for a short to battery voltage. Use the relay active test. If it fails, check the relay block to BS, relay, actuator and control circuit. If it passes, check the skid ECU to actuator wiring before the factory substitution test. RM000001A5M000X
- **C0371** · Test mode only, VSC TRAC 71. Yaw output check. The buzzer should sound for 3 s after the prescribed turn, stop and shift to P. If silent, check the buzzer and repeat the test before diagnosing the yaw sensor and circuit. RM000001A5P000X
- **C1201** · VSC TRAC 51. VSC received an engine fault signal for 5 s at 500 rpm or more. Read the engine ECU and diagnose its codes first. If none return, the chart ends here. RM000001A5I000X
- **C1203** · ABS 59 or VSC TRAC 53. Lost communication with the translate ECU. Check all four ENG and TRC wires between A42 and T29. With wiring proved, Toyota’s scope test points to the skid ECU if the waveform fails or the translate ECU if it passes. RM000001A5J000X
- **C1210** · VSC TRAC 36. Yaw zero point missing. Leaving P in the first 15 s after key-on following battery reconnection can set this. Verify calibration first. If it fails, check the P signal, sensor wiring and yaw sensor before the skid ECU. RM000001A5K000X
- **C1223** · VSC TRAC 43. VSC reports an ABS fault. Read and repair the accompanying ABS codes, then recheck. This code alone does not identify a failed pump or skid ECU. RM000001A5L000X
- **C1225** · ABS 25. SA1 switching solenoid circuit open or shorted for at least 15 ms. Check the isolated coil before the skid ECU harness. A failed coil points to the actuator. If the code returns with both tests normal, recheck connectors before the ECU. RM000001CFG000X
- **C1226** · ABS 26. SA2 switching solenoid circuit open or shorted for at least 15 ms. Check the isolated coil before the skid ECU harness. A failed coil points to the actuator. If the code returns with both tests normal, recheck connectors before the ECU. RM000001CFG000X
- **C1227** · ABS 27. SA3 switching solenoid circuit open or shorted for at least 15 ms. Check the isolated coil before the skid ECU harness. A failed coil points to the actuator. If the code returns with both tests normal, recheck connectors before the ECU. RM000001CFG000X
- **C1228** · ABS 28. STR switching solenoid circuit open or shorted for at least 15 ms. Check the isolated coil before the skid ECU harness. A failed coil points to the actuator. If the code returns with both tests normal, recheck connectors before the ECU. RM000001CFG000X
- **C1231** · VSC TRAC 31. Steering angle data missing or the index signal disagrees with rotation. Check live angle. If abnormal, verify C17 feeds, sensor output and disc. If normal, test the SS1 pair to the skid ECU. Keep clear of SRS connectors. RM000001A6E000X
- **C1232** · VSC TRAC 32. One deceleration channel stays nearly fixed while the other varies. Compare live GL1 and GL2. Check the combined sensor, then its harness. If those tests pass, follow the skid ECU branch. RM000001A6F000X
- **C1233** · VSC TRAC 33. Yaw circuit open or shorted, supply out of range or intermittent dropout. Follow the yaw zero-point procedure and recheck codes. Diagnose any returning code. Compare live yaw and test sensor output, YD and the harness as directed. RM000001A6G000X
- **C1234** · VSC TRAC 34. Yaw sensor self-diagnosis or zero-point plausibility fault. Follow the yaw zero-point procedure and recheck codes. Diagnose any returning code. Compare live yaw and test sensor output, YD and the harness as directed. RM000001A6G000X
- **C1235** · ABS 35. Right front speed signal noisy for at least 5 s at 20 km/h or more. Check sensor fit, tip and rotor. Remove debris and recheck the waveform. Inspect for damage or missing teeth before replacing parts. RM000001A5T000X
- **C1236** · ABS 36. Left front speed signal noisy for at least 5 s at 20 km/h or more. Check sensor fit, tip and rotor. Remove debris and recheck the waveform. Inspect for damage or missing teeth before replacing parts. RM000001A5T000X
- **C1238** · ABS 38. Right rear speed signal noisy for at least 5 s at 20 km/h or more. Check sensor fit, tip and rotor. Remove debris and recheck the waveform. Inspect for damage or missing teeth before replacing parts. RM000001A5T000X
- **C1239** · ABS 39. Left rear speed signal noisy for at least 5 s at 20 km/h or more. Check sensor fit, tip and rotor. Remove debris and recheck the waveform. Inspect for damage or missing teeth before replacing parts. RM000001A5T000X
- **C1241** · ABS 41. Ignition voltage low or high. Check ECU-IG1, battery and charging, then compare skid ECU voltage data with the feed and all four grounds. Repair power or ground faults before suspecting the ECU. RM000001A66000X
- **C1242** · ABS 42. IG2 open for over 7 s while driving. Check IGN, battery and charging. The fault tree tests IG1 at A42-6. Also verify the IG2 feed at A44-22 in the terminal table and all four skid ECU grounds. RM000001A6M000X
- **C1243** · ABS 43. Both deceleration channels fail to change normally over repeated stops. Compare live GL1 and GL2. Check the combined sensor, then its harness. If those tests pass, follow the skid ECU branch. RM000001A67000X
- **C1244** · ABS 44. Deceleration circuit fault. Check for a supply fault, intermittent open or excessive channel disagreement. Compare live GL1 and GL2. Check the combined sensor, then its harness. If those tests pass, follow the skid ECU branch. RM000001A68000X
- **C1245** · ABS 45. Deceleration and wheel-speed estimates differ by over 0.35 g for at least 60 s at 30 km/h or more. Compare live GL1 and GL2. Check the combined sensor, then its harness. If those tests pass, follow the skid ECU branch. RM000001A67000X
- **C1246** · ABS 46. Master cylinder pressure signal fault. If live pressure responds normally, verify STP changes with pedal movement. If pressure data fails, check VCM, E2 and PMC with Toyota’s gauge test, then the harness. RM000001A6C000X
- **C1249** · ABS 49. Stop light circuit open. Verify the brake lamps first. If dark, check bulbs, STOP fuse, switch and wiring. With lamps working, expect 10 to 14 V at skid STP with the pedal depressed. A failed check calls for a harness test. RM000001A69000X
- **C1251** · ABS 51. Pump motor current too high or too little change on startup. A shop should check motor operation first. If silent, test actuator resistance and MT wiring. If it runs, test wiring and motor separately before the actuator. RM000001A6A000X
- **C1252** · ABS 52. Brake pump powered for over 5 min. Do not run it to reproduce this. If the motor runs in the factory test, check its wiring and the motor separately. If silent, follow the relay wiring, PH and PL switches and relay checks. RM000001A6O000X
- **C1253** · ABS 53. ABS motor relay control fault. If the shop active test passes, check skid ECU to actuator wiring. If it fails, test both relay feeds and relays, then the actuator and wiring. Do not jumper relays. RM000001A6P000X
- **C1254** · ABS 54. PL open or shorted, or PH open. Follow the pressure-release and isolated resistance tests for PL, then PH. A failed switch points to the actuator. If both pass, test the harness before the skid ECU. RM000001A6N000X
- **C1256** · ABS 56. Low accumulator pressure. For a BRAKE warning, buzzer or poor assist, stop safely and arrange recovery. Have a shop gauge-test the accumulator and repeat abnormal readings cool. If it passes, test pump operation. If the pump runs, check PH and PL. If silent, check the pump wire and motor. RM000001A6Q000X
- **C1257** · ABS 57. Skid ECU supply or internal drive fault. Check battery and live ignition voltage, harness feeds, grounds and ECU-IG1. Repair any supply problem before considering the skid ECU. RM000001A6R000X
- **C1268** · ABS 68. Low-range signal open or shorted. Check EXI2 first. In L4 this test expects 10 to 14 V. If it fails, check D5, the signal harness and the ECM branch before the skid ECU. RM000001A6U000X
- **C1271** · Test mode only, ABS 71. Right front speed signal low. Confirm the straight-line check completed without wheel slip or steering input. If still present, check sensor seating, output and rotor condition. RM000001A5P000X
- **C1272** · Test mode only, ABS 72. Left front speed signal low. Confirm the straight-line check completed without wheel slip or steering input. If still present, check sensor seating, output and rotor condition. RM000001A5P000X
- **C1273** · Test mode only, ABS 73. Right rear speed signal low. Confirm the straight-line check completed without wheel slip or steering input. If still present, check sensor seating, output and rotor condition. RM000001A5P000X
- **C1274** · Test mode only, ABS 74. Left rear speed signal low. Confirm the straight-line check completed without wheel slip or steering input. If still present, check sensor seating, output and rotor condition. RM000001A5P000X
- **C1275** · Test mode only, ABS 75. Right front rotor signal varies unexpectedly. Confirm a valid straight-line check. Look for a damaged, dirty or loose rotor and verify the waveform. RM000001A5P000X
- **C1276** · Test mode only, ABS 76. Left front rotor signal varies unexpectedly. Confirm a valid straight-line check. Look for a damaged, dirty or loose rotor and verify the waveform. RM000001A5P000X
- **C1277** · Test mode only, ABS 77. Right rear rotor signal varies unexpectedly. Toyota repeats “left front” in the description. The trouble-area column identifies this rear rotor. Verify the corner from all four live speeds. RM000001A5P000X
- **C1278** · Test mode only, ABS 78. Left rear rotor signal varies unexpectedly. Toyota repeats “left front” in the description. The trouble-area column identifies this rear rotor. Verify the corner from all four live speeds. RM000001A5P000X
- **C1279** · Test mode only, ABS 79. Deceleration check. At 0.2 g or more in Toyota’s controlled test the ABS lamp should light. If the check still fails, inspect sensor mounting and both channels. RM000001A5P000X
- **C1281** · Test mode only, ABS 81. Master cylinder pressure response. The ABS lamp should light for 3 s after the specified stationary pedal input. Confirm timing and force, then check pressure data and the sensor circuit. RM000001A5P000X
- **C1282** · Test mode only, ABS 82. Center differential lock indication. Verify actual lock state against the indicator, switch and skid ECU EXI signal. Use C1340 if that code is also stored. RM000001A5P000X
- **C1283** · Test mode only, ABS 83. Transfer L4 input. Compare selected range, D5 and EXI2. Use C1268 if that code is also stored. RM000001A5P000X
- **C1290** · VSC TRAC 66. Steering zero differs markedly from stored data. Verify straight-ahead alignment. Follow Toyota’s zero-data clearing and calibration steps for steering and yaw, including the combined deceleration sensor. Clear DTCs separately and diagnose any return. RM000001A70000X
- **C1335** · VSC TRAC 35. Steering angle sensor communication lost. Check live angle. If abnormal, verify C17 feeds, sensor output and disc. If normal, test the SS1 pair to the skid ECU. Keep clear of SRS connectors. RM000001A6E000X
- **C1336** · VSC TRAC 39. Deceleration zero point incomplete. Confirm P and perform yaw and deceleration calibration. Verify the VSC TRAC indication. If unsuccessful, check other VSC codes, P input, wiring and the combined sensor. RM000001A6H000X
- **C1340** · VSC TRAC 47. Center lock circuit open or shorted. Verify lock operation and recheck the code. If it returns, check the lamp, meter wiring and grounds, then the transfer indicator switch and EXI signal. RM000001A6V000X
- **C1369** · VSC TRAC 26. Translate ECU reports a fault despite valid serial data. The detection table includes IG1 at 10 V or less. Restore correct supply voltage and diagnose other codes first. If C1369 alone is confirmed, Toyota directs replacement of the translate ECU. RM000001C88000X
- **U0073** · VSC TRAC 94. CAN bus off. After recording all codes, follow the controlled confirmation test. Returning CAN codes take priority. Otherwise follow the ABS or VSC codes that return. If none recur, the chart ends here. RM000001A6Z000X
- **U0100** · VSC TRAC 65. CAN communication lost between the engine and translate ECUs. After recording all codes, follow the controlled confirmation test. Returning CAN codes take priority. Otherwise follow the ABS or VSC codes that return. If none recur, the chart ends here. RM000001A6Z000X

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Power and grounds

ABS No. 1 feeds ABS SOL and the BS terminal. The 10 A ECU-B2 fuse supplies A44-15 even with the key out. Check all four grounds, including the link between GND3 and GND4. Record all codes and freeze frames before disconnecting parts. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 1 to 2, 4 and PS 1 to 3 · RM0010U skid terminals, C0278/79, C1241/42 and C1257.

From | signal | color | through | to

- Fuse ABS No.1 50 A 2 | - | B-R | direct | ABS solenoid relay 1
- ABS solenoid relay 3 | BS | L-B | direct | Booster unit A37-4
- Skid control ECU A41-19 | SR | G-Y | direct | ABS solenoid relay 6
- Skid control ECU A41-1 | R1+ | P | direct | ABS solenoid relay 4
- Skid control ECU A44-15 | +BI | L-W | 3A-8 | Fuses, right side panel ECU-B2-10A
- Skid control ECU A42-6 | IG1 | B-W | 2B-18 | Fuses, left side panel ECU-IG1-10A
- Skid control ECU A44-22 | IG2 | B-R | 3B-22 | Fuses, right side panel IGN-7.5A
- Fuses, right side panel IGN-7.5A | - | B-R | 3E-4 > J4-A | Ignition switch I18-6
- Ignition switch I18-7 | - | W-R | 2E-41 > 2A-10 > 1B-9 | Engine room fuses AM2-15A
- Skid control ECU A41-31 | GND1 | W-B | 2B-13 | Ground IF IF
- Skid control ECU A41-6 | GND2 | W-B | 2B-13 | Ground IF IF
- Skid control ECU A42-8 | GND3 | W-B | 2A-3 | Ground IF IF | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Skid control ECU A42-17 | GND4 | W-B | direct | Ground EE EE | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Skid control ECU A42-8 | GND3 | W-B | direct | Ground EE EE | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Skid control ECU A42-17 | GND4 | W-B | 2A-3 | Ground IF IF | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Booster unit A40-1 | GND | W-B | direct | Ground EE EE

Measure at | condition | correct value

- Battery | C1241 or C1242 preliminary check | 11 to 14 V
- ECU-IG1 and IGN | Removed fuse, each | Below 1 Ω
- A42-6 IG1 and A44-22 IG2 | Ignition ON | 10 to 14 V each
- A41-6, A41-31, A42-8, A42-17 | Isolated harness, each to body | Below 1 Ω
- A41-19 SR across A41-1 R1+ | Ignition ON, ABS lamp off. Read magnitude | 10 to 14 V
- ABS SOL contact terminals 1 to 3 | Removed relay, coil unpowered | At least 10 kΩ
- ABS SOL socket 3 to A37-4 BS | Isolated harness, relay out | Below 1 Ω
- A37-4 BS to A38-1 AST | Actuator side, both plugs disconnected | 30 to 36 Ω

### Booster pump motor

The 40 A ABS No. 2 bus feeds both motor relays within the relay block. MR1 and MR2 command the two paths. The table lists MR2 as the pump stops, so verify operation with the C1253 test before judging that output. Do not jumper the motor, force a long run or open a hydraulic fitting. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 1 to 2 · RM0010U skid terminals, C1251 to 53.

From | signal | color | through | to

- Fuse ABS No.2 40 A 2 | - | not printed | direct | ABS motor relay 1 1 | Connection inside relay block No. 1. ABS sheet 1 gives no wire color for this link.
- Fuse ABS No.2 40 A 2 | - | not printed | direct | ABS motor relay 2 1 | Connection inside relay block No. 1. ABS sheet 1 gives no wire color for this link.
- Skid control ECU A41-1 | R1+ | P | direct | ABS motor relay 1 3
- Skid control ECU A41-29 | MR1 | R | direct | ABS motor relay 1 4
- ABS motor relay 1 2 | BM1 | R | direct | Booster pump motor A37-2
- Skid control ECU A44-3 | R2+ | W-L | direct | ABS motor relay 2 3
- Skid control ECU A44-2 | MR2 | Y-B | direct | ABS motor relay 2 4
- ABS motor relay 2 2 | BM2 | L-R | direct | Booster pump motor A38-3
- Skid control ECU A41-27 | MTT | B-R | direct | Booster pump motor A38-7
- Skid control ECU A41-28 | MT+ | L | direct | Booster pump motor A38-5
- Skid control ECU A41-18 | MT− | GR | direct | Booster pump motor A38-8
- Booster pump motor A37-1 | GND1 | W-B | direct | Ground EE EE | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Booster pump motor A37-1 | GND1 | W-B | 2A-3 | Ground IF IF | ABS sheet 2 and GP sheets 1 and 2 show this shared splice. Check EE and the 2A-3 branch to IF. GND1 at A41-31 is a different lead.
- Booster pump motor A38-6 | GND2 | W-B | direct | Ground EE EE

Measure at | condition | correct value

- ABS MTR 1 and 2 socket pin 1 to body | Both relays out. Protect the live feed | 10 to 14 V each
- ABS MTR 1 and 2 contacts 1 to 2 | Removed relay, coil unpowered | At least 10 kΩ each
- A41-29 MR1 across A41-1 R1+ | Ignition ON, pump running. Read magnitude | 10 to 14 V
- A44-2 MR2 across A44-3 R2+ | Ignition ON, pump stops per terminal table. Read magnitude | 10 to 14 V
- A41-27 MTT | Ignition ON, motor relay off | Below 1.5 V
- A41-28 MT+ to A41-18 MT− | Ignition ON | Below 1.5 V
- A38-5 to A38-8 | Actuator side, A37 and A38 disconnected | 30 to 36 Ω
- A37-2 and A38-3 to A38-7 | Actuator side, A37 and A38 disconnected | 30 to 36 Ω each
- A37-1 and A38-6 to A38-5 | Actuator side, A37 and A38 disconnected | 30 to 36 Ω each

### Control valves

The coils share BS. Each wheel has hold and release valves. SA1 switches front right, SA2 front left, SA3 rear and STR stability control. The C0226 table repeats A39-1 for both right-front coils. Use EM0011U ABS 1 for pins 9 and 10. The repair figure also repeats the SRLR label. Confirm the connector face first. Never energize the valves directly. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 1 to 2 · RM0010U C0226 to 56 and C1225 to 28.

From | signal | color | through | to

- ABS solenoid relay 3 | BS | L-B | direct | Booster unit A37-4
- Skid control ECU A41-21 | SFLH | Y | direct | Booster unit A39-8
- Skid control ECU A41-7 | SFLR | B-Y | direct | Booster unit A39-7
- Skid control ECU A44-16 | SFRH | LG | direct | Booster unit A39-10
- Skid control ECU A44-8 | SFRR | B-W | direct | Booster unit A39-9
- Skid control ECU A44-7 | SRLH | R-W | direct | Booster unit A39-4
- Skid control ECU A44-1 | SRLR | R-G | direct | Booster unit A39-3
- Skid control ECU A41-8 | SRRH | W | direct | Booster unit A39-2
- Skid control ECU A41-9 | SRRR | B-O | direct | Booster unit A39-1
- Skid control ECU A41-2 | SA1 | G | direct | Booster unit A39-12
- Skid control ECU A41-3 | SA2 | B | direct | Booster unit A39-11
- Skid control ECU A41-4 | SA3 | G-W | direct | Booster unit A39-5
- Skid control ECU A41-5 | STR | G-Y | direct | Booster unit A39-6

Measure at | condition | correct value

- All 12 outputs shown at A41 and A44 | Connected, ignition ON, ABS lamp off | 10 to 14 V each
- A37-4 BS to A39-1, 3, 7, 9 | Actuator side at 20 °C, A37 and A39 off, release coils | 2.00 to 2.40 Ω each
- A37-4 BS to A39-2, 4, 8, 10 | Same setup, hold coils | 6.95 to 7.45 Ω each
- A37-4 BS to A39-5 | Same setup, SA3 | 6.95 to 7.45 Ω
- A37-4 BS to A39-6, 11, 12 | Same setup, STR, SA2 and SA1 | 4.05 to 4.55 Ω each

### Pressure switches and sensor

PH and PL are accumulator switches. PMC is the separate master cylinder signal. M4 uses a shield at A41-23. Keep the hydraulic circuit closed. Use C1252 steps 5 and 6 for the individual disconnected tests. For the released readings turn ignition OFF, cap the reservoir and make more than 40 pedal strokes with the specified plug off. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 2 to 3 · RM0010U skid terminals and C1246, C1252, C1254.

From | signal | color | through | to

- Skid control ECU A41-11 | PH | O | direct | Booster unit A37-3
- Skid control ECU A44-9 | PL | W | direct | Booster unit A38-4
- Skid control ECU A44-6 | AST | R-Y | direct | Booster unit A38-1
- Booster unit A37-5 | PHG | W-B | 2B-13 | Ground IF IF
- Booster unit A38-2 | PLG | W-B | direct | Ground EE EE
- Skid control ECU A41-10 | VCM | B | direct | Master cylinder pressure sensor M4-1
- Skid control ECU A41-22 | PMC | R | direct | Master cylinder pressure sensor M4-2
- Skid control ECU A41-12 | E2 | W | direct | Master cylinder pressure sensor M4-3

Measure at | condition | correct value

- A41-11 PH | Ignition ON, switch on / off | Below 1 V / 5 to 8 V
- A44-9 PL | Ignition ON, switch on / off | 3 to 5 V / 7 to 11 V
- A44-6 AST | Ignition ON, ABS lamp off | 10 to 14 V
- A41-10 VCM to A41-12 E2 | Ignition ON, terminal check | 4.5 to 5.5 V
- A41-22 PMC to A41-12 E2 | Ignition ON, stop light switch off | 0.3 to 0.7 V
- A41-12 E2 to skid ground | Ignition OFF, de-energized | Below 1 Ω
- A37-3 PH to A37-5 PHG | Isolated actuator, pressure released | 0.9 to 1.1 kΩ
- A38-4 PL to A38-2 PLG | Isolated actuator, pressure released | 5.1 to 6.3 kΩ
- A37-3 to 5 / A38-4 to 2 | Isolated actuator after charge and pump stop, C1252 procedure only | Below 1 Ω / 1.0 kΩ

### Speed sensors, front

Front pairs use a common shield return through J2 group B to A41-25 FSS. Each sensor produces an AC signal from 48 teeth. Check seating, debris and damage. Disable height control before lifting and support securely. Turn a wheel only under the factory test conditions. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 4 · RM0010U skid terminals and C0200 group.

From | signal | color | through | to

- Skid control ECU A41-16 | FL+ | R | direct | Speed sensor, front left A12-2
- Skid control ECU A41-15 | FL− | G | direct | Speed sensor, front left A12-4
- Skid control ECU A41-14 | FR+ | L | direct | Speed sensor, front right A13-1
- Skid control ECU A41-13 | FR− | P | direct | Speed sensor, front right A13-2

Measure at | condition | correct value

- A12-2 to 4 left | Unplugged sensor | 0.92 to 1.22 kΩ
- A13-1 to 2 right | Unplugged sensor | 0.92 to 1.22 kΩ
- Each signal pin to body | Unplugged sensor | At least 10 kΩ
- A41-16 to 15 left, A41-14 to 13 right | Connected, ignition ON, respective wheel turning slowly | Pulses on each pair

### Speed sensors, rear

Rear pairs use a common shield return through J2 group A to A42-9 RSS. BF2 is on the axle branch. Each sensor produces an AC signal from 48 teeth. Check seating, debris and damage. Disable height control before lifting and support securely. Turn a wheel only under the factory test conditions. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 3 · RM0010U skid terminals and C0200 group.

From | signal | color | through | to

- Skid control ECU A42-18 | RL+ | R | IA2-15 > BD3-6 > BF2-5 | Speed sensor, rear left A35-1
- Skid control ECU A42-19 | RL− | G | IA2-14 > BD3-7 > BF2-6 | Speed sensor, rear left A35-2
- Skid control ECU A42-20 | RR+ | B | IA2-6 > BD3-9 > BF2-1 | Speed sensor, rear right A36-1
- Skid control ECU A42-21 | RR− | W | IA2-5 > BD3-10 > BF2-2 | Speed sensor, rear right A36-2

Measure at | condition | correct value

- A35-1 to 2 left | Unplugged sensor | 1.0 to 1.4 kΩ
- A36-1 to 2 right | Unplugged sensor | 1.0 to 1.4 kΩ
- Each signal pin to body | Unplugged sensor | At least 10 kΩ
- A42-18 to 19 left, A42-20 to 21 right | Connected, ignition ON, respective wheel turning slowly | Pulses on each pair

### Yaw rate and deceleration sensor

One Y1 sensor provides yaw and deceleration signals. The shield runs through IG4-22 to A43-18 YSS. Check installation and zero point requirements after service. Secure the truck on level ground. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 3 · RM0010U skid terminals, C1210, C1232 to 34, C1243 to 45 and C1336.

From | signal | color | through | to

- Skid control ECU A43-28 | YAW | W | IG4-20 | Yaw and decel. sensor Y1-1
- Skid control ECU A43-10 | GL2 | Y | IG4-17 | Yaw and decel. sensor Y1-2
- Skid control ECU A43-22 | GL1 | G | IG4-16 | Yaw and decel. sensor Y1-4
- Skid control ECU A43-27 | GYAW | R | IG4-18 | Yaw and decel. sensor Y1-5
- Skid control ECU A43-19 | YD | L | IG4-21 | Yaw and decel. sensor Y1-6
- Skid control ECU A43-9 | VYS | B | IG4-19 | Yaw and decel. sensor Y1-8

Measure at | condition | correct value

- A43-9 VYS to A43-27 GYAW | Ignition ON | 4.5 to 5.5 V
- A43-28 YAW to A43-27 | Ignition ON, stationary | 2.0 to 3.0 V
- A43-22 GL1 and A43-10 GL2 to A43-27 | Ignition ON, level | 2.0 to 3.0 V each
- A43-19 YD to skid ground | About 1 second after ignition ON | 4.5 to 5.3 V
- A43-27 GYAW to skid ground | Ignition OFF, de-energized | Below 1 Ω

### Steering angle sensor

C17 is at the combination switch. Skid control uses SS1 at pins 3 and 11. The separate AHC pair uses 4 and 12. For installed checks use the signal pair in EM0011U. Do not apply power to the column or probe SRS leads. The +BO lead changes from LG to L-W at junction block 5 and the IG1 and ESS leads include SB sections. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. EM0011U ABS 4, 6 · RM0010U skid terminals and C1231/C1335.

From | signal | color | through | to

- Skid control ECU A43-14 | SS1+ | W | IG1-15 > II3-27 | Steering angle sensor C17-3
- Skid control ECU A43-23 | SS1− | G | IG1-16 > II3-26 | Steering angle sensor C17-11
- Skid control ECU A44-20 | TRIG | L-R | IG1-14 > II3-28 | Steering angle sensor C17-10
- Skid control ECU A44-21 | +BO | LG → L-W | 5D-32 > 5C-15 > II3-7 | Steering angle sensor C17-9 | Changes after 5C-15 → L-W | LG to 5D-32. L-W from 5C-15 through II3-7 to C17-9.
- Fuses, left side panel ECU-IG1-10A | IG1 | SB → B-W | 2Q-16 > IH2-6 | Steering angle sensor C17-1 | Changes after IH2-6 → B-W | SB from 2Q-16 to IH2-6. B-W from IH2-6 to C17-1.
- Steering angle sensor C17-2 | ESS | W-B → SB | IH2-9 > 2Q-23 | Ground IF IF | Changes after IH2-9 → SB | W-B to IH2-9. SB from IH2-9 to 2Q-23.

Measure at | condition | correct value

- C17-1 IG1 to C17-2 ESS | Ignition ON | 10 to 14 V
- C17-9 BAT to C17-2 ESS | Always, protect the live feed | 10 to 14 V
- A43-14 SS1+ to A43-23 SS1− | Vehicle secured, ventilated, engine idling, turn steering slowly | Data pulses
- A44-20 TRIG and A44-21 +BO | Ignition ON, ABS lamp off | 10 to 14 V each

### Lights, buzzer and switches

P8 grounds through its mount. D4 grounds to EO, D5 switches GAUGE2 voltage in low range. A43-2 uses 8 to 14 V ON in the terminal table and 10 to 14 V in C1268. Meter runs change to SB beyond the intermediate connectors, as do the EXI and EXI2 runs between 3Q and IX1. STOP stays live with the key out. SK TC and TS also branch to DLC1. Identify DLC3 terminals by face diagram. Reference skid ECU voltages to A41-6 or 31 or A42-8 or 17 unless a pair is given. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 2 to 7 and CDL 1 · RM0010U skid terminals, C1249, C1268 and RM000001F1J000X.

From | signal | color | through | to

- Skid control ECU A42-1 | WA | R-L → SB | 3A-4 > 3Q-5 | Combination meter C12-12 | Changes after 3Q-5 → SB | R-L to 3A-4. SB from 3Q-5 to the combination meter.
- Skid control ECU A43-5 | BRL | Y-G → SB | 3A-11 > 3Q-6 | Combination meter C14-19 | Changes after 3Q-6 → SB | Y-G to 3A-11. SB from 3Q-6 to the combination meter.
- Skid control ECU A43-4 | VSCW | L-W → SB | 3B-18 > 3Q-27 | Combination meter C13-16 | Changes after 3Q-27 → SB | L-W to 3B-18. SB from 3Q-27 to the combination meter.
- Skid control ECU A43-6 | IND | L-B → SB | IG1-12 > IU4-12 | Combination meter C13-15 | Changes after IU4-12 → SB | L-B to IG1-12. SB from IU4-12 to the combination meter.
- Skid control ECU A43-7 | WT | L-R → SB | 3B-14 > 3Q-26 | Combination meter C13-17 | Changes after 3Q-26 → SB | L-R to 3B-14. SB from 3Q-26 to the combination meter.
- Skid control ECU A43-15 | INFR | B-R → SB | IG1-13 > IU4-13 | Combination meter C13-18 | Changes after IU4-13 → SB | B-R to IG1-13. SB from IU4-13 to the combination meter.
- Booster unit A40-2 | LBL | Y-G → SB | 2B-20 > 2Q-36 | Combination meter C14-20 | Changes after 2Q-36 → SB | Y-G to 2B-20. SB from 2Q-36 to the combination meter.
- Skid control ECU A42-2 | BZ | L | direct | VSC warning buzzer V8-1
- Fuses, left side panel ECU-IG1-10A | - | B-W | 2B-18 | VSC warning buzzer V8-2
- Fuses, left side panel STOP-15A | STOP | G-R | 2D-31 | Stop light switch S5-2
- Skid control ECU A42-10 | STP | G-W | 2B-23 > 2D-35 | Stop light switch S5-1
- Skid control ECU A42-13 | PKB | R-W | 2B-4 > 2K-27 | Parking brake switch P8-1
- Fuses, right side panel GAUGE2-10A | RB | R-L | 3E-3 > Ia4-6 > IN2-14 | Neutral start switch P1-2
- Skid control ECU A42-5 | P | G-W | 5D-11 > 5C-6 > 6C-5 > 6D-13 | Neutral start switch P1-6
- Skid control ECU A43-3 | EXI | P-B → SB → P-B | 3B-3 > 3Q-56 > IX1-2 | Center diff. lock indicator D4-2 | Changes after 3Q-56 → SB, IX1-2 → P-B | P-B at both ends. SB from 3Q-56 to IX1-2. D4 closes to ground with the center differential locked.
- Fuses, right side panel GAUGE2-10A | IG | R-L | 3E-3 > Ia4-6 > IN2-14 > EB1-11 | Transfer L4 switch D5-2
- Skid control ECU A43-2 | EXI2 | B-L → SB → B-L | 3B-20 > 3Q-54 > IX1-5 > 6D-32 > 6D-31 > EB1-3 | Transfer L4 switch D5-1 | Changes after 3Q-54 → SB, IX1-5 → B-L | B-L at both ends. SB from 3Q-54 to IX1-5. D5 closes to the GAUGE2 supply in low range.
- Skid control ECU A42-3 | D/G | V-W | 7D-1 > 7B-8 | Diagnostic connector D7-7
- Skid control ECU A42-11 | TC | P-B | 7D-3 > 7B-5 | Diagnostic connector D7-13
- Skid control ECU A42-12 | TS | W | 7D-5 > 7B-2 | Diagnostic connector D7-12

Measure at | condition | correct value

- A42-1 WA | Ignition ON, ABS warning off | Below 2 V
- A43-5 BRL | Ignition ON, BRAKE on / off | 10 to 14 V / below 2 V
- A43-4 VSCW, 6 IND, 7 WT | Ignition ON, VSC TRAC, slip, VSC OFF respectively on / off | Below 2 V / 10 to 14 V
- A43-15 INFR | Ignition ON, TRAC on / off | Below 1.5 V / 10 to 14 V
- A42-2 BZ | Ignition ON, buzzer sounding | Below 1.5 V
- A42-10 STP | Brake pedal depressed / released | 10 to 14 V / below 1.5 V
- S5 pins 1 to 2 / 3 to 4 | Disconnected switch, pin out as with pedal depressed | Continuity / open
- S5 pins 1 to 2 / 3 to 4 | Disconnected switch, pin pushed as with pedal released | Open / continuity
- A42-13 PKB | Ignition ON, parking brake set / released, vehicle secured | Below 1.5 V / 10 to 14 V
- A42-5 P | Ignition ON, selector P | 10 to 14 V
- A43-2 EXI2 to body | Ignition ON, L4 per C1268 / H4 per terminals | 10 to 14 V / below 1.5 V
- A43-3 EXI | Ignition ON, center lock indicator on / off | Below 1.5 V / 10 to 14 V
- A42-11 TC and A42-12 TS | No jumper, ignition ON / OFF | 10 to 14 V / below 1 V
- A42-3 D/G | Ignition ON, no tester | 10 to 14 V

### Links to other control units

These are dedicated pairs. TRC carries skid control data to T29. ENG returns engine information from T29. C1203 directs a harness check here before the CAN network. A separate group carries speeds and mode signals to the suspension ECU if equipped. Ignition OFF for disconnection. Check resistance only on isolated, de-energized circuits. EM0011U ABS 5 to 6 · RM0010U skid terminals, C1203 and AHC terminals.

From | signal | color | through | to

- Skid control ECU A42-14 | ENG+ | R | IG4-12 | Translate ECU T29-14
- Skid control ECU A42-22 | ENG− | G | IG4-13 | Translate ECU T29-15
- Skid control ECU A42-24 | TRC+ | Y | IG4-1 | Translate ECU T29-16
- Skid control ECU A42-16 | TRC− | L | IG4-2 | Translate ECU T29-17
- Skid control ECU A43-24 | FRO | R-W | 5D-30 > 5C-17 | AHC control unit S20-4
- Skid control ECU A43-25 | FLO | R-Y | 5D-35 > 5C-11 | AHC control unit S20-17
- Skid control ECU A43-8 | AHCO | R | 5D-27 > 5C-20 | AHC control unit S20-12
- Skid control ECU A44-12 | WAHC | B-R | 3B-16 > 3D-15 | AHC control unit S20-23

Measure at | condition | correct value

- A42-14 to 22 and A42-24 to 16 | Ignition ON, connected, scope differential ENG and TRC | Pulses on each pair
- A42-14 to T29-14, A42-22 to T29-15 | Both ends disconnected, harness side | Below 1 Ω per leg
- A42-24 to T29-16, A42-16 to T29-17 | Both ends disconnected, harness side | Below 1 Ω per leg
- S20-4 FRO and S20-17 FLO | AHC, reference S20-26. Secure recorder before safe 20 km/h check | Pulses
- S20-12 MOD4 to S20-26 | AHC ignition ON | About 0 to 5 V pulses

### CAN data line

The engine, gateway, translate ECU and DLC3 connect to the CAN junction. The skid ECU communicates through T29. MPD1 goes to the meter on BEAN. SIL goes to the tester. Use the CAN Bus Line procedure RM000000WIO005X. Its 3 kΩ ground check differs from 3 MΩ in the VSC diagnosis table RM000001A5N000X. Confirm test setup and resolve borderline readings with the dedicated fault tree. Preserve twisted pairs. Never bypass the bus. Record codes before tests. Switch OFF, follow the isolation instructions and verify no live voltage before resistance checks, especially at battery feed D7-16. EM0011U ABS 5 to 6, MPX-CAN 1 and MPX-BEA 18.

From | signal | color | through | to

- Engine ECU E8-33 | CANH | B | direct | CAN junction connector J29-1
- Engine ECU E8-34 | CANL | W | direct | CAN junction connector J29-2
- Gateway ECU G4-17 | CA1H | B | direct | CAN junction connector J30-1
- Gateway ECU G4-18 | CA1L | W | direct | CAN junction connector J30-2
- Translate ECU T29-7 | CANH | R | direct | CAN junction connector J31-1
- Translate ECU T29-10 | CANL | W | direct | CAN junction connector J31-2
- CAN junction connector J32-1 | CANH | L | direct | Diagnostic connector D7-6
- CAN junction connector J32-2 | CANL | W | direct | Diagnostic connector D7-14
- Gateway ECU G4-3 | MPD1 | B → SB | 4E-6 > 4C-12 > 2E-24 > 2Q-66 | Combination meter C15-20 | Changes after 2Q-66 → SB | B from the gateway to 2E-24. SB from 2Q-66 to C15-20.
- Fuses, right side panel ECU-B2-10A | BATT | SB → L-W | 3Q-71 > 2Q-22 > 2E-19 > 4A-9 > 4E-5 | Gateway ECU G4-10 | Changes after 2E-19 → L-W | SB from 3Q-71 to 2Q-22. L-W from 2E-19 to G4-10.
- Fuses, left side panel ACC-7.5A | ACC | SB → GR | 2Q-2 > 3Q-18 > 3D-33 > J28-91 > J28-72 | Gateway ECU G4-2 | Changes after 3D-33 → GR | SB from 2Q-2 to 3Q-18. GR from 3D-33 through J28 to G4-2.
- Fuses, left side panel ECU-IG1-10A | IG | B-W | 2D-16 > 4D-10 > 4E-2 > J28-84 > J28-74 | Gateway ECU G4-1
- Ground II II | GND | W-B | 3D-8 > J28-89 > J28-80 | Gateway ECU G4-24
- Ground II II | GND | W-B | 3D-10 > J28-90 > J28-80 | Gateway ECU G4-24
- Gateway ECU G4-7 | SIL | V-W | J28-75 > J28-55 > 4E-17 > 4D-18 > 7B-6 > 7B-8 | Diagnostic connector D7-7
- Fuses, left side panel ECU-IG1-10A | IG1 | B-W | 2B-18 > IG4-3 | Translate ECU T29-1
- Ground IF IF | GND | W-B | 2B-13 > IG4-7 | Translate ECU T29-40

Measure at | condition | correct value

- T29-1 to body | Harness side, ignition ON | 10 to 14 V
- T29-40 to body | Isolated harness, ignition OFF | Below 1 Ω
- T29-7 to 10 | Connected, ignition ON, differential scope | CAN pulses
- D7-6 to 14 | CAN Bus Line step 1, ignition OFF, T29 unplugged | 54 to 67 Ω
- D7-6 and 14 to D7-16 | Step 3, T29 reconnected, ignition OFF, isolate battery and verify no voltage | At least 1 MΩ each
- D7-6 and 14 to D7-4 CG | Step 4, T29 reconnected, ignition OFF, isolated | At least 3 kΩ each per CAN article
- T29-7 to 10 | Translate stop mode only, isolated harness, ignition OFF | 54 to 67 Ω

### Tire pressure warning, switches and mirror antennas

The receiver is behind the glove compartment. T27 is SET on the driver side. T28 selects the registered MAIN or 2nd wheel set. Check pressures cold against the vehicle label and verify the spare. Read codes before resetting anything. SET cannot register transmitter IDs. For removal, disconnect the negative battery cable and wait at least 90 seconds for SRS. Keep probes away from airbag connectors. Check resistance only on de-energized, isolated circuits. EM0011U TPWS 1 to 2 and GP 1, 3. RM0010U Tire Pressure Warning System, terminals, power source, reset, warning light and C2191, C2192 and C2195 test mode checks.

From | signal | color | through | to

- Fuses, left side panel ECU-IG1-10A | IG | B-W | 2D-16 > 4D-10 > 4E-2 > J28-84 > J28-64 | Tire pressure ECU T25-1 | T25 is the 12-position main plug. The replacement article refers to a single connector. EM0011U and C2195 also identify T26, the three-position antenna plug. Verify the fitted pair.
- Tire pressure ECU T25-9 | GND | W-B | 3G-6 | Ground II II
- Tire pressure ECU T25-4 | SIL | V-W | J28-65 > J28-55 > 4E-17 > 4D-18 > 7B-6 > 7B-8 | Diagnostic connector D7-7
- Tire pressure ECU T25-10 | TC | P-B | J28-67 > J28-57 > 4E-18 > 4D-12 > 7B-3 > 7B-5 | Diagnostic connector D7-13 | D1-11 shares this TC line. See the DLC3 and check connector diagram. Never jumper terminals from this diagram.
- Tire pressure ECU T25-8 | CALSW | G-W → SB → G-W | Id4-1 > IU1-15 > IF2-12 | SET switch T27-3 | Changes after IU1-15 → SB, IF2-12 → G-W | Id4 is the small dash joint, with a lowercase d. ID4 at the left kick panel is different. The SB section runs from IU1 to IF2. Use the tester test mode for the reset switch check to avoid starting initialization.
- Tire pressure ECU T25-7 | IDSW | G → SB → G | Id4-2 > IU1-14 > IQ2-4 | MAIN / 2nd T28-2 | Changes after IU1-14 → SB, IQ2-4 → G | G at both ends with SB between IU1 and IQ2. The glove compartment selector chooses the registered transmitter set. Confirm that it matches the wheels actually installed.
- SET switch T27-4 | GND | W-B → SB | IF2-11 > J12-A > 2Q-43 | Ground IF IF | Changes after IF2-11 → SB | J12 group A shares returns to IF and II. The instrument panel wire at IF2 is grouped with the dash loom in this view.
- SET switch T27-4 | GND | W-B → SB | IF2-11 > J12-A > 3Q-58 | Ground II II | Changes after IF2-11 → SB
- MAIN / 2nd T28-1 | GND | W-B → SB | IQ2-3 > J12-A > 2Q-43 | Ground IF IF | Changes after IQ2-3 → SB
- MAIN / 2nd T28-1 | GND | W-B → SB | IQ2-3 > J12-A > 3Q-58 | Ground II II | Changes after IQ2-3 → SB | J12 group A has two ground paths through 2Q-43 and 3Q-58. IQ2 also serves the glove compartment lamp.
- Tire pressure ECU T26-3 | ANTL | GR | Ii1-1 | LH antenna T30-1 | Left mirror. The gray monitor wire has its own Ii1 joint at the left kick panel. The model groups it with adjacent looms through the door sleeve.
- Tire pressure ECU T26-2 | ANTR | GR | Ij1-1 | RH antenna T31-1 | Right mirror via Ij1 at the right kick panel. The transmitter in each wheel sends a radio signal. Register IDs after receiver or transmitter replacement.
- Tire pressure ECU T25-5 | IND | G-R → SB | 3G-2 > 3Q-24 | Combination meter C13-13 | Changes after 3Q-24 → SB | An open light circuit can also illuminate the lamp. Check all five tires. Owner manual p. 149 says the spare lacks a sensor, while pp. 150 to 151, RM0010U and the U.S. catalog support a monitored spare. Confirm your spare valve and the five registered IDs.
- Tire pressure ECU T25-3 | SPD | V-W → SB | 3G-10 > 3Q-43 > J14-B | Combination meter C15-16 | Changes after 3Q-43 → SB | The meter sends speed through J14 group B. C2191 step 3 prints Z34, while the preceding step, the ECU terminal table and EM0011U identify T25. Verify the fitted plug before testing. For the V2 input see the transmission speedometer sender circuit.
- Fuses, right side panel MET-7.5A | MET | SB | 3Q-7 | Combination meter C12-10
- Fuses, right side panel ECU-B2-10A | +B | SB | 3Q-44 | Combination meter C15-12 | EM0011U CM 2 shows a constant feed on C15-12. RM000001A4U000X and RM000001ACC000X give C13-12. Verify fitted wiring and corrected Toyota data. Do not apply battery power to either terminal.
- Fuses, left side panel GAUGE1-10A | IG | SB | 2Q-65 > J14-A | Combination meter C15-11
- Ground ED ED | GND | BR → SB | IX1-8 | Combination meter C15-1 | Changes after IX1-8 → SB | BR from ED to IX1-8 changes to SB on the meter side to C15-1.

Measure at | condition | correct value

- T25-1 IG | Ignition ON. Power source step 3, unplugged harness to body | 10 to 14 V. Terminals table instead lists 10 to 16 for the connected check to T25-9.
- T25-9 GND to body | Power OFF, T25 unplugged | Below 1 Ω
- T25-4 SIL to T25-9 | Connected, ignition ON, no tester traffic | 8 to 15 V
- T25-8 CALSW and T25-7 IDSW | Each to T25-9, connected, ignition ON. Check SET function in tester test mode. | 8 to 15 V with respective switch OFF, below 1.5 V ON
- T27-3 to 4, removed | SET released / pressed | At least 10 kΩ / below 1 Ω
- T28-2 to 1, removed | MAIN / 2nd | At least 10 kΩ / below 1 Ω
- T25-8 to T27-3 and T25-7 to T28-2 | Harness only, both ends unplugged | Below 1 Ω each. Each signal to body at least 10 kΩ. T27-4 and T28-1 to body below 1 Ω each.
- T26-3 to T30-1 left, T26-2 to T31-1 right | C2195/95 test mode. Unplug T26 and both antenna plugs. Test harness only. | Below 1 Ω each
- T25-5 IND to T25-9 | Connected, ignition ON, warning lamp lit | Below 0.5 V
- T25-5 to C13-13 and T25-3 to C15-16 | Harness only, respective connectors unplugged | Below 1 Ω each. Each signal to body at least 10 kΩ.
- T25-3 SPD to T25-9 | Connected, vehicle moving. Record with secured equipment. Keep the driver focused on the road. | Pulses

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
