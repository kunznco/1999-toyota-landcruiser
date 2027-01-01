# What differs on a 1999

This edition starts from a manual for the 2006 US Land Cruiser 100. A 1999 is the same truck family, but Toyota changed a lot between the two years. This list says what is known about a 1999 US truck (UZJ100), with the source of each fact.

> **Warning:** A mark of "not checked" means that nobody compared the 2006 value with a 1999 source yet. Before you work on a 1999 truck, use the Toyota repair manual for 1999 (RM661U) and the parts catalog for your VIN.

This file is made from `src/page/y1999.json`. Change the data there, then run `python3 -X utf8 src/knowledge/y1999_md.py`.

## A 1999 at a glance

| Item | 1999 US truck | Note |
|---|---|---|
| Truck | US Land Cruiser 100, UZJ100. The VIN starts with JT3HT05J, and its 10th character is X for 1999. | NHTSA VIN decoder |
| Engine | 4.7 L 2UZ-FE V8 without VVT-i. 230 hp at 4,800 rpm, 320 lb-ft at 3,400 rpm. | The 2006 engine has VVT-i and 275 hp. Sources print the torque speed as 3,200, 3,400 or 3,600 rpm, and most say 3,400. |
| Throttle | Electronic throttle control. Owners report a cable from the pedal to a sensor at the throttle body. | The owner's manual names the electronic throttle and its THROTTLE 15 A fuse. The 2006 has the sensor on the pedal and no cable. |
| Transmission | 4-speed automatic with a second start mode. Fluid: ATF D-II or Dexron III. Drain and refill: up to 3.5 L (3.7 qt). | Owner guides name it A343F. Owners report a dipstick on it. The 5-speed came in 2003. The 2006 uses Toyota ATF WS. |
| 4WD | Full-time 4WD with a 2-speed transfer. Transfer oil: 1.3 L of 75W-90, GL-4 or GL-5. The dash button locks the center differential. | The transfer oil is the same in the 2006 owner's manual. |
| Differentials | Front 1.7 L. Rear 3.3 L, or 3.2 L with the rear differential lock. Gear oil GL-5. | A rear differential lock was a factory option in 1998 and 1999. The 2006 front differential takes 1.6 L. |
| Suspension | Torsion bars in front, coil springs and a solid axle at the rear. No AHC. | The 1999 fuse list shows the AHC fuses as "No circuit". |
| Brakes | Hydraulic booster with a pump and an accumulator, and ABS. Fluid: DOT 3. | No stability control (VSC), traction control (A-TRAC) or Brake Assist. Toyota added them for 2000. |
| Steering | Power rack and pinion. Fluid: ATF Dexron II or III. Manual tilt wheel, or a power tilt and telescopic wheel. | Same fluid in the 2006 owner's manual. An owner guide says that the rack changed for 2003. |
| Wheels and tires | P275/70R16 on 16x8JJ wheels. 32 psi front and rear. Wheel nuts: 131 N·m (96.6 ft·lbf). | The 2006 has P275/60R18 tires at 29 psi front and 32 psi rear. The wheel nut torque is the same. |
| Engine oil | 6.8 L (7.2 qt) with the filter, 6.4 L without. | Same in the 2006 owner's manual. |
| Coolant | 14.8 L (15.6 qt), or 15.3 L (16.2 qt) with the rear heater. Toyota Long Life Coolant. Replace every 30,000 miles. | The 2006 takes 14.7 L or 15.4 L of Super Long Life Coolant, first replaced at 100,000 miles. |
| Cooling fans | A fan on the engine, and an electric fan in front with its own fuse, CDS FAN 20 A. | The 2006 owner's manual lists no such fuse. The 3D model does not draw the electric fan. |
| Spark plugs | Denso SK20R11 or NGK IFR6A11. Gap 1.1 mm (0.043 in). | Same in the 2006 owner's manual. |
| Fuel | 96 L (25.4 gal) tank. Toyota asks for 91 octane for best performance. | Same tank size in 2006. The 2006 owner's manual allows 87 octane. |
| Timing belt | Replace every 90,000 miles. | Toyota 1999 scheduled maintenance guide |
| Air conditioning | Three dials with AUTO positions. Rear air conditioning was an option. R-134a: 39 oz with the rear system, 28 oz without. | The amounts come from an aftermarket guide. Use the amount on the label under your hood. |
| Airbags | Driver and front passenger airbags, and seat belt pretensioners. | Side and curtain airbags came in 2003. |
| Electrical | Engine immobilizer with transponder keys. OBD-II. Fuses in two blocks in the engine compartment and at the left kick panel. | The fuse map and the fuse list show the 1999 fuses. The wiring in this manual is still 2006 data. |
| Not on a 1999 | VVT-i, the 5-speed transmission, AHC, stability and traction control, tire pressure warning, navigation, side and curtain airbags, the cranking hold. | The 1999 owner's manual (OM60850U) names none of them. The whole truck in the 3D model leaves out most of these parts. The case of the 5-speed is still drawn. |
| Toyota books | Owner's manual OM60811U (built through September 1998) or OM60850U (October 1998 through April 1999). Repair manual RM661U1 and RM661U2. Wiring diagram EWD353U. New Car Features NCF160U. | The repair, wiring and features numbers come from book dealers' listings. Toyota TIS has the service books by paid subscription. Toyota's file for OM60850U prints the number OM60811U on its last page. Its file for OM60811U prints OM60793U. The fuse list and the specifications are the same in both files. |
| Recalls | NHTSA lists no safety recall for the 1999 Land Cruiser. | Checked 2026-12-29. Search your own VIN, because the list can change. |

## 1999 fuses

A 1999 has its fuses in three places. This list gives the number, the name and the rating of each fuse, and what it feeds, from the 1999 owner's manual. The lid of each box has the map for your truck, and the lid comes first.

### Engine compartment, small block

On the driver's side of the engine compartment, next to the main block. It holds one small fuse and three large ones.

| No. | Fuse | Rating | What it feeds |
|---|---|---|---|
| 1 | ALT-S | 7.5 A | Charging system |
| 48 | MAIN | 100 A | No circuit on a US 1999 truck |
| 49 | ALT | 140 A | The fuses J/B NO.2, MIR HTR, AM1 NO.1, ACC, CDS FAN, HTR and ABS NO.1 |
| 50 | J/B NO.2 | 100 A | The fuses ECU-B, FR FOG, DEFOG, AHC-B, TAIL, STOP, DOME, POWER, OBD, RR A.C and RR HTR |

### Engine compartment, main block

On the driver's side of the engine compartment, under a lid. The spare fuses are in the lid. The relays sit in the middle of the block.

| No. | Fuse | Rating | What it feeds |
|---|---|---|---|
| 2 | AM1 NO.2 | 20 A | Starting system, turn signals, hazard flashers, and the fuses CIGAR, ECU-IG, MIRR and SRS |
| 3 | A.C | 20 A | Air conditioning |
| 4 | POWER HTR | 10 A | No circuit on a US 1999 truck |
| 5 | SEAT HTR | 15 A | Seat heaters |
| 6 | FUEL HTR | 20 A | No circuit on a US 1999 truck |
| 7 | MIR HTR | 15 A | Heaters of the outside mirrors |
| 8 | HEAD CLNER | 20 A | No circuit on a US 1999 truck |
| 9 | CDS FAN | 20 A | Electric cooling fan |
| 10 | EFI or ECD | 20 A | Fuel injection, emission control, fuel pump |
| 11 | HORN | 10 A | Horns |
| 12 | THROTTLE | 15 A | Electronic throttle control |
| 13 | RADIO | 20 A | Audio system |
| 14 | HAZ-TRN | 15 A | Hazard flashers, turn signals |
| 15 | AM2 | 30 A | Starting system, fuel injection, and the fuse IGN |
| 16 | ECU-B1 | 10 A | Door locks, power windows, rear wiper and washer, illuminated entry, remote control, power mirrors, gauges, air conditioning, automatic lights, theft deterrent |
| 17 | HEAD (LH-UPR) | 20 A | Left headlight, high beam |
| 18 | HEAD (RH-UPR) | 20 A | Right headlight, high beam |
| 19 | HEAD (LH-LWR) | 10 A | Left headlight, low beam, and the front fog lights |
| 20 | HEAD (RH-LWR) | 10 A | Right headlight, low beam |
| 42 | ABS NO.1 | 40 A | ABS |
| 43 | AHC | 50 A | No circuit on a US 1999 truck |
| 44 | ACC | 50 A | The fuse PWR OUTLET |
| 45 | ABS NO.2 | 40 A | ABS |
| 46 | STARTER | 30 A | Starting system |
| 51 | AM1 NO.1 | 80 A | Charging system, and the fuses AM1 NO.2, GAUGE, WIPER, DIFF, A.C and SEAT HTR |
| 52 | HTR | 60 A | Air conditioning |
| 53 | GLOW | 80 A | No circuit on a US 1999 truck |

### Left kick panel

Inside the truck, low on the driver's side by the door, behind a cover.

| No. | Fuse | Rating | What it feeds |
|---|---|---|---|
| 21 | MIRR | 10 A | Power mirrors |
| 22 | SRS | 15 A | Airbags, seat belt pretensioners |
| 23 | CIGAR | 15 A | Cigarette lighter, audio system, power antenna |
| 24 | IGN | 10 A | Fuel injection, ABS, airbags, seat belt pretensioners, discharge warning light |
| 25 | DOME | 10 A | Interior lights, personal lights |
| 26 | AHC-IG | 20 A | No circuit on a US 1999 truck |
| 27 | DIFF | 20 A | Rear differential lock |
| 28 | GAUGE | 15 A | Gauges, warning lights and buzzer (not the discharge, open door and SRS lights), back-up lights, air conditioning, automatic transmission control, remote control, daytime running lights |
| 29 | WIPER | 20 A | Windshield wipers and washer, rear wiper and washer |
| 30 | I/UP | 7.5 A | Engine idle-up |
| 31 | FR FOG | 15 A | Front fog lights |
| 32 | STOP | 15 A | Stop lights, high mounted stop light |
| 33 | RR A.C | 30 A | Air conditioning |
| 34 | DEFOG | 20 A | Rear window defogger |
| 35 | ECU-B | 15 A | Power tilt and telescopic steering, daytime running lights, theft deterrent |
| 36 | TAIL | 15 A | Tail lights, license plate lights, parking lights, instrument panel lights |
| 37 | AHC-B | 15 A | No circuit on a US 1999 truck |
| 38 | OBD | 10 A | On-board diagnosis |
| 39 | RR HTR | 10 A | Air conditioning |
| 40 | ECU-IG | 15 A | ABS, shift lock, power seats, power antenna, power tilt and telescopic steering |
| 41 | PWR OUTLET | 15 A | Power outlets |
| 47 | POWER | 40 A | Door locks, power windows, moon roof, power seat, power tilt and telescopic steering |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, pages 215 and 244 to 246](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

## 1999 specifications

These values come from the 1999 owner's manual. They are owner values. A repair value, such as a torque inside the engine, still needs the 1999 repair manual.

### Bulbs

| Item | 1999 US truck |
|---|---|
| Headlights, high beam | 9005 (HB3), 60 W |
| Headlights, low beam | 9006 (HB4), 51 W |
| Front fog lights | 9006 (HB4), 51 W |
| Front turn signal and front side marker | 1157NA, 27/8 W, amber |
| Parking lights | Wedge base, 5 W |
| Rear turn signal | 7440, 21 W |
| Stop and tail lights | 7443, 21/5 W |
| Back-up lights | 7440, 21 W |
| License plate lights | Wedge base, 5 W |
| Interior lights | Double end, 8 W |
| Personal lights | Single end 5 W, or double end 8 W, by type |
| Glove box light | Wedge base, 1.4 W |
| Door courtesy lights | Wedge base, 3 W |
| Vanity lights | Double end, 1.5 W |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, page 233](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Tires and loads

| Item | 1999 US truck |
|---|---|
| Tire pressure, normal driving | 220 kPa (32 psi) front and rear |
| Tire pressure, trailer towing | 220 kPa (32 psi) front, 240 kPa (35 psi) rear |
| Tire and wheel | P275/70R16 114S on 16 x 8JJ |
| Wheel nuts | 131 N·m (96.6 ft·lbf) |
| Occupants and luggage, most | 590 kg (1,300 lb), or 562 kg (1,240 lb) with the third seats |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, pages 241 and 244](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Trailer towing

| Item | 1999 US truck |
|---|---|
| Trailer with cargo, most | 2,948 kg (6,500 lb) |
| Sway control device | Needed over 907 kg (2,000 lb) |
| Truck, load and trailer together, most | 5,625 kg (12,400 lb) |
| Tongue load, weight carrying hitch | 9 to 11 % of the trailer weight, at most 295 kg (650 lb) |
| Tongue load, weight distributing hitch | 15 % of the trailer weight, at most 442 kg (975 lb) |
| Other limits | The hitch maker's rating, and the GVWR and GAWR on the label of the truck |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, pages 172 and 173](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Fluids and greases

| Item | 1999 US truck |
|---|---|
| Engine oil | API SJ "Energy-Conserving" or ILSAC multigrade. 6.8 L (7.2 qt) with the filter, 6.4 L (6.8 qt) without |
| Engine oil viscosity | SAE 5W-30 preferred. 10W-30 above -18 °C (0 °F) |
| Coolant | Toyota Long Life Coolant or an equal ethylene glycol coolant. 14.8 L (15.6 qt), or 15.3 L (16.2 qt) with the rear heater |
| Automatic transmission | ATF D-II or Dexron III (Dexron II). Drain and refill: up to 3.5 L (3.7 qt) |
| Transfer | Gear oil GL-4 or GL-5, SAE 75W-90. 1.3 L (1.4 qt) |
| Front differential | Hypoid gear oil GL-5. 1.7 L (1.8 qt) |
| Rear differential | Hypoid gear oil GL-5. 3.3 L (3.5 qt), or 3.2 L (3.4 qt) with the rear differential lock |
| Differential oil viscosity | SAE 90 above -18 °C (0 °F). SAE 80W or 80W-90 below |
| Limited slip differential | Hypoid gear oil for limited slip differentials, GL-5 |
| Brake fluid | DOT 3 (SAE J1703 or FMVSS No. 116) |
| Power steering fluid | ATF Dexron II or III |
| Wheel bearings and propeller shafts | Lithium base wheel bearing grease, NLGI No. 2 |
| Front drive shaft thrust bushings | Synthetic oil and lithium soap base chassis grease, NLGI No. 1 |
| Fuel | Premium unleaded, 91 octane or higher. 87 octane for a short time if there is no premium. Tank: 96 L (25.4 gal) |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, pages 242 and 243](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Engine and battery

| Item | 1999 US truck |
|---|---|
| Engine | 2UZ-FE, V8, 4,664 cm³ (284.5 cu in). Bore and stroke 94.0 x 84.0 mm |
| Valve clearance, engine cold | Intake 0.15 to 0.25 mm (0.006 to 0.010 in). Exhaust 0.25 to 0.35 mm (0.010 to 0.014 in) |
| Spark plugs | Denso SK20R11 or NGK IFR6A11. Gap 1.1 mm (0.043 in) |
| Battery, open voltage at 20 °C (68 °F) | 12.6 to 12.8 V fully charged. 12.2 to 12.4 V half charged. 11.8 to 12.0 V discharged. Measure 20 minutes after you take out the key, with all lights off |
| Battery charging rate | 5 A at most |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, pages 241 and 242](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Brakes and steering

| Item | 1999 US truck |
|---|---|
| Brake pad wear limit | 1.0 mm (0.04 in) |
| Lining wear limit | 1.0 mm (0.04 in) |
| Brake pedal free play | 1 to 6 mm (0.04 to 0.24 in) |
| Brake pedal clearance when pressed with 490 N (110 lbf), engine running | At least 116 mm (4.6 in) |
| Parking brake lever | 4 to 6 clicks with a pull of 196 N (44 lbf) |
| Steering wheel free play | Less than 40 mm (1.6 in) |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, page 243](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

### Size

| Item | 1999 US truck |
|---|---|
| Length | 4,890 mm (192.5 in) |
| Width | 1,940 mm (76.4 in) |
| Height, empty truck | 1,875 mm (73.8 in) |
| Wheelbase | 2,850 mm (112.2 in) |
| Front tread | 1,620 mm (63.8 in) |
| Rear tread | 1,615 mm (63.6 in) |

Source: [Toyota 1999 Land Cruiser owner's manual, OM60850U, page 241](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)

## 1999 trouble codes

The trouble codes of this manual come from the 2006 truck. A mark shows a code that a 1999 does not have, or a code that means something else on a 1999. With no mark, nobody compared the code with a 1999 source yet. The codes marked "1999 code" are not in the 2006 data.

- **C0371, C1201, C1210, C1223, C1231, C1232, C1233, C1234, C1290, C1335, C1336, C1340, C1369, U0073, U0100.** Not on a 1999. This code belongs to the stability and traction control (VSC and TRAC). A 1999 does not have them. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- **P0705, P0710, P0711, P0712, P0713, P0717, P0722, P0724, P0748, P0751, P0756, P0771, P0776, P0778, P0781, P0973, P0974, P0976, P0977, P0985, P0986, P2714, P2716, P2740, P2742, P2743, P2757, P2759.** Differs on a 1999. This code is for the 5-speed A750F. A 1999 has the 4-speed A343F, with other solenoids and sensors. The codes of the A343F are not known here yet. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)
- **P1340.** Differs on a 1999. On a 1999 this number means something else. A general list of Toyota codes gives it to igniter No. 8 on a 1998 to 2000 Land Cruiser. The camshaft sensor text here is for a 2006. Not checked in a 1999 book. Sources: [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/)
- **P0351, P0352, P0353, P0354, P0355, P0356, P0357, P0358.** Differs on a 1999. A general list of Toyota codes gives the 1998 to 2000 Land Cruiser its own igniter codes: P1300, P1305, P1310, P1315, P1320, P1325, P1330 and P1340. Look for those on a 1999. Not checked in a 1999 book. Sources: [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, igniter codes on a 1999 LX 470 (owner report)](https://forum.ih8mud.com/threads/lx470-1999-cel-codes-p1300-p1315-p1325-p1330.1377272/)
- **P0340, P0341, P0345, P0346.** Differs on a 1999. The text here is about the camshaft sensors of the VVT-i engine. A 1999 engine has no VVT-i. What this number means on a 1999 is not known here yet. Sources: [Cars.com, what is new for the 2006 Land Cruiser](https://www.cars.com/articles/2006-toyota-land-cruiser-whats-new-1420687155770) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)
- **P2102, P2103, P2111, P2112, P2118, P2119.** Differs on a 1999. Owners of 1999 trucks report P1125, P1126, P1128 and P1129 for the electronic throttle. Look for those on a 1999. Not checked in a 1999 book. Sources: [IH8MUD, limp mode on a 1999 (owner report)](https://forum.ih8mud.com/threads/limp-mode-issues-1999-land-cruiser.1371264/) · [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/) · [IH8MUD, P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/p1128-help-needed.1254174/)
- **P2120, P2121, P2122, P2123, P2125, P2127, P2128, P2138.** Differs on a 1999. The text here is about the sensor on the 2006 pedal. Owners report that a 1999 has a cable from the pedal to a sensor at the throttle body, and they report P1120 and P1121 for it. Not checked in a 1999 book. Sources: [IH8MUD, 2UZ throttle body with a cable (owner reports)](https://forum.ih8mud.com/threads/2uz-hybrid-throttle-body-to-full-cable.1232485/) · [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/) · [IH8MUD, P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/p1128-help-needed.1254174/)
- **P0120.** 2006 data, not checked for 1999. An owner reports this code on a 1999. The steps and the pins here are 2006 data. Sources: [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/)
- **P0125.** 2006 data, not checked for 1999. An owner reports this code on a 1999. The steps and the pins here are 2006 data. Sources: [IH8MUD, loss of power on a 1999 (owner report)](https://forum.ih8mud.com/threads/complete-power-failure-while-driving-in-my-new-land-cruiser-100.1330956/)
- **C1252, C1256.** 2006 data, not checked for 1999. A shop reports this code on a 1999 that lost its brakes. Do not drive the truck with this code. The steps and the pins here are 2006 data. Sources: [iATN, loss of brakes on a 1999 Land Cruiser (shop report)](https://www.iatn.net/techhelp/27/1858/item)

| 1999 code | Meaning | Sources |
|---|---|---|
| P1120 | The circuit of the accelerator pedal sensor has a fault. An owner reports it on a 1999. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/) |
| P1121 | The signal of the accelerator pedal sensor is out of range or not plausible. An owner reports it on a 1999. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/p1128-help-needed.1254174/) |
| P1125 | The circuit of the throttle motor has a fault. An owner reports it on a 1999. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/) |
| P1126 | The circuit of the magnetic clutch of the throttle has a fault. An owner reports it on a 1999 with limp mode. One shop database gives another meaning, a thermostat that stays open, so confirm the meaning first. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, limp mode on a 1999 (owner report)](https://forum.ih8mud.com/threads/limp-mode-issues-1999-land-cruiser.1371264/) · [iATN, P1126 on a 1999 Land Cruiser (shop report)](https://www.iatn.net/techhelp/29/8528/item) |
| P1128 | The throttle motor is locked. Three owners report it on a 1999. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, limp mode on a 1999 (owner report)](https://forum.ih8mud.com/threads/limp-mode-issues-1999-land-cruiser.1371264/) · [IH8MUD, P1125 and P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/my-journey-to-codes-p1125-and-p1128.822297/) · [IH8MUD, P1128 on a 1999 (owner report)](https://forum.ih8mud.com/threads/p1128-help-needed.1254174/) |
| P1129 | The electronic throttle system has a fault. An owner reports it on a 1999 with limp mode. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, limp mode on a 1999 (owner report)](https://forum.ih8mud.com/threads/limp-mode-issues-1999-land-cruiser.1371264/) |
| P1300 | The circuit of igniter No. 1 has a fault. The list does not say which cylinder that is. An owner reports it on a 1999 LX 470, which has the same engine. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, igniter codes on a 1999 LX 470 (owner report)](https://forum.ih8mud.com/threads/lx470-1999-cel-codes-p1300-p1315-p1325-p1330.1377272/) |
| P1305 | The circuit of igniter No. 2 has a fault. The list does not say which cylinder that is. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) |
| P1310 | The circuit of igniter No. 3 has a fault. The list does not say which cylinder that is. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) |
| P1315 | The circuit of igniter No. 4 has a fault. The list does not say which cylinder that is. An owner reports it on a 1999 LX 470, which has the same engine. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, igniter codes on a 1999 LX 470 (owner report)](https://forum.ih8mud.com/threads/lx470-1999-cel-codes-p1300-p1315-p1325-p1330.1377272/) |
| P1320 | The circuit of igniter No. 5 has a fault. The list does not say which cylinder that is. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) |
| P1325 | The circuit of igniter No. 6 has a fault. The list does not say which cylinder that is. An owner reports it on a 1999 LX 470, which has the same engine. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, igniter codes on a 1999 LX 470 (owner report)](https://forum.ih8mud.com/threads/lx470-1999-cel-codes-p1300-p1315-p1325-p1330.1377272/) |
| P1330 | The circuit of igniter No. 7 has a fault. The list does not say which cylinder that is. An owner reports it on a 1999 LX 470, which has the same engine. | [IH8MUD, a general list of Toyota codes that names the 1998 to 2000 Land Cruiser](https://forum.ih8mud.com/threads/200-series-error-codes.259012/) · [IH8MUD, igniter codes on a 1999 LX 470 (owner report)](https://forum.ih8mud.com/threads/lx470-1999-cel-codes-p1300-p1315-p1325-p1330.1377272/) |

This is a code of an earlier truck. It is not in the 2006 data, so this manual has no steps and no wires for it. Not checked in a 1999 book.

## System by system

### Suspension view

**Differs on a 1999.** The height buttons Lo, N and Hi show AHC, which a 1999 US truck does not have. A 1999 has one fixed height, with torsion bars at the front and coil springs at the rear. Dealer catalogs list different shock absorbers for the two years. Nobody compared the arms or the ball joints here with a 1999 source yet.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota dealer parts catalog, 1999 shock absorbers](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-shock_absorber.html) · [Toyota dealer parts catalog, 2006 shock absorbers](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-shock_absorber.html)

### Brakes

**Differs on a 1999.** A 1999 has the same kind of hydraulic booster, with a pump and an accumulator, and ABS. It has no stability control (VSC), traction control (A-TRAC) or Brake Assist. Toyota added them for 2000. The parts, codes and wiring for them here do not apply. Owners report one rear brake line and 5 hoses on a 1999, and two rear lines and 6 hoses from 2000. The fluid is DOT 3 in both years.

- **Replace the front pads.** Differs on a 1999. Dealer catalogs list different front pads: 04465-60220 is the present number for a 1999, and 04465-60230 for a 2006. The wear limit, 1.0 mm, is the same in both owner's manuals. The disc sizes and the torques are 2006 values.
- **Replace the rear pads.** 2006 data, not checked for 1999. Dealer catalogs list rear pads 04466-60070 for both years. The wear limit, 1.0 mm, is the same in both owner's manuals. The disc sizes and the torques are not checked.
- **Adjust the parking brake.** 2006 data, not checked for 1999. The lever travel is the same in both owner's manuals: 4 to 6 clicks with a pull of 196 N (44 lbf). The torques of the locknuts are not checked.
- **Release the stored pressure.** Same on a 1999. Both owner's manuals give the same way before you fill the reservoir: ignition off, then press the pedal more than 40 times. The fluid is DOT 3 in both (1999: page 223, 2006: page 319).
- **Bleed the brakes.** Differs on a 1999. The steps with the Toyota tester and the VSC codes are for the 2006 system. A 1999 has no VSC, and dealer catalogs list a different booster and master cylinder. The fluid is DOT 3 in both years. Use the 1999 repair manual for the order of the steps.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2000 Land Cruiser owner's manual, OM60866U](https://assets.sipb.toyota.com/publications/en/om-s/OM60866U/pdf/OM60866U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [IH8MUD, brakes write-up (owner reports)](https://forum.ih8mud.com/threads/brakes-overdue-write-up.1230968/) · [Toyota dealer parts catalog, 1999 brake pads](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-brake_pad_set.html) · [Toyota dealer parts catalog, 2006 brake pads](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-brake_pad_set.html) · [Toyota dealer parts catalog, 1999 brake booster and master cylinder](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-brake_master_cylinder.html) · [Toyota dealer parts catalog, 2006 brake booster and master cylinder](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-brake_master_cylinder.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Power steering

**Differs on a 1999.** Both years have a power rack and pinion and the same fluid, ATF Dexron II or III. An owner guide says that the rack got a variable gear for 2003. Dealer catalogs list a different rack, pump and tie rod ends for each year. A 1999 has no stability control (VSC), so the steps that reset VSC after an alignment do not apply. The 1999 owner's manual describes a manual tilt wheel and a power tilt and telescopic wheel (page 76). The 2006 describes the power one only. Toyota issued a repair manual correction for the 1998 and 1999 power steering gear (bulletin 5167B).

- **Bleed the system.** 2006 data, not checked for 1999. The fluid is the same in both owner's manuals, ATF Dexron II or III, and so is the way to read the level hot or cold. The limit for the level rise is a 2006 value.
- **Replace a tie rod end.** Differs on a 1999. The tie rod ends have different numbers: 45046-69195 and 45047-69100 for 1999, 45046-69205 and 45047-69115 for 2006. Leave out the VSC reset at the end. The torques and the toe are 2006 values.
- **Replace a rack boot.** Differs on a 1999. The rack is a different one on a 1999. Leave out the VSC reset at the end. The torques and the toe are 2006 values.
- **Replace the pump.** Differs on a 1999. A dealer catalog lists pump 44320-60310 for 1999 and 44310-60390 for 2006. Nobody compared the torques with a 1999 book.
- **Remove the steering gear.** Differs on a 1999. A dealer catalog lists rack 44250-60050 for 1999 and 44200-60100 for 2006. Leave out the VSC reset at the end. Ask for bulletin 5167B, which corrects the 1999 repair manual for this gear.
- **Center the steering wheel.** Differs on a 1999. Leave out the VSC reset at the end: a 1999 has no VSC. The free play of the wheel, less than 40 mm, is the same in both owner's manuals. The turn of the wheel for each turn of the rack end can differ, because the rack is a different one.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota dealer parts catalog, 1999 steering rack](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-rack_and_pinion.html) · [Toyota dealer parts catalog, 2006 steering rack](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-rack_and_pinion.html) · [Toyota dealer parts catalog, 1999 power steering pump](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-power_steering_pump.html) · [Toyota dealer parts catalog, 2006 power steering pump](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-power_steering_pump.html) · [Toyota dealer parts catalog, 1999 tie rod ends](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-tie_rod_end.html) · [Toyota dealer parts catalog, 2006 tie rod ends](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-tie_rod_end.html) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [Index of Toyota service bulletins for the 1999 Land Cruiser](https://m.carcomplaints.com/Toyota/Land_Cruiser/1999/tsbs/) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Cooling

**Differs on a 1999.** A 1999 has an electric cooling fan in front, in addition to the fan on the engine. The 1999 owner's manual shows it in the drawing of the engine compartment (page 214) and gives it a fuse of its own, CDS FAN 20 A (page 244). Dealer catalogs name it the fan for the condenser. The 3D model does not draw this fan. Keep your hands clear of both fans. The coolant also differs: Toyota Long Life Coolant, which Toyota's 1999 guide replaces every 30,000 miles. The 2006 takes Super Long Life Coolant, first replaced at 100,000 miles.

- **Change the coolant.** Differs on a 1999. 1999: 14.8 L, or 15.3 L with the rear heater, of Toyota Long Life Coolant. The owner's manual says to mix it with water, 50 % coolant, and never more than 70 %. Toyota's 1999 guide says to replace it every 30,000 miles or 24 months. The 2006 steps here use Super Long Life Coolant, which comes mixed.
- **Replace the thermostat.** Differs on a 1999. Dealer catalogs list thermostat 90916-03100 for both years. The coolant in these steps is the 2006 coolant: a 1999 takes Toyota Long Life Coolant. Nobody compared the torques with a 1999 book.
- **Replace the water pump.** Differs on a 1999. Dealer catalogs list water pump 16100-59275 for both years. The steps here are for the VVT-i engine with the 5-speed: the way to hold the camshafts, the coolant and the transmission fluid differ on a 1999.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota 1999 scheduled maintenance guide](https://assets.sipb.toyota.com/publications/en/omms-s/99ALLMS_MS0001/pdf/1999%20Toyota%20SMG.pdf) · Toyota 2006 Land Cruiser scheduled maintenance guide · [Toyota dealer parts catalog, 1999 fan motor](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-fan_motor.html) · [Toyota dealer parts catalog, 1999 fan](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-cooling_fan_assembly.html) · [Toyota dealer parts catalog, 2006 fan](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-cooling_fan_assembly.html) · [Toyota dealer parts catalog, 1999 thermostat](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-thermostat.html) · [Toyota dealer parts catalog, 2006 thermostat](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-thermostat.html) · [Toyota dealer parts catalog, 1999 water pump](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-water_pump.html) · [Toyota dealer parts catalog, 2006 water pump](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-water_pump.html) · [Toyota dealer parts catalog, 1999 radiator](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-radiator.html) · [Toyota dealer parts catalog, 2006 radiator](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-radiator.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Fuel and vapor

**Differs on a 1999.** The tank holds 96 L in both years. The fuel vapor system differs: dealer catalogs list a different charcoal canister for each year, and an owner guide says that Toyota moved the canister to above the spare tire for 2003. The same guide says that the fuel cutoff after an airbag opens came in 2003, so a 1999 does not have it. Toyota asks for 91 octane on a 1999, and 87 octane only for a short time. The 2006 owner's manual allows 87 octane.

- **Replace the fuel pump.** Differs on a 1999. The steps here are for the late pump housing with four latches. A dealer catalog lists the pump with its filter as one unit (23220-50160) for 2006 only. For 1999 it lists the pump alone, 23221-74110. Compare your parts before you open the tank.
- **Replace the fuel filter.** 2006 data, not checked for 1999. Dealer catalogs list filter 23300-50090 for both years. Owners of 1998 to 2006 trucks write in one thread about this filter on the driver's side wheel well, and the four pages read for this note name no difference by year. The torques are not checked.
- **Find a leak in the vapor system.** Differs on a 1999. The canister has a different number and sits in a different place: 77740-60390 for 1999, and 77740-60440 or 77740-60450 for 2006. The test with the canister pump and the key off is a 2006 test. Use the 1999 repair manual for the test.
- **Remove the injectors.** 2006 data, not checked for 1999. A dealer catalog lists injector 23209-50040 for 1999. For 2006 it lists this one and a newer one, 23209-50080. Compare the seals and the plugs with your parts. The torques are not checked.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota dealer parts catalog, 1999 charcoal canister](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-vapor_canister.html) · [Toyota dealer parts catalog, 2006 charcoal canister](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-vapor_canister.html) · [Toyota dealer parts catalog, 1999 fuel pump](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-fuel_pump.html) · [Toyota dealer parts catalog, 2006 fuel pump](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-fuel_pump.html) · [Toyota dealer parts catalog, fuel filter 23300-50090](https://www.toyotapartsdeal.com/oem-1998-toyota-land_cruiser-fuel_filter.html) · [Toyota dealer parts catalog, 1999 fuel filter](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-fuel_filter.html) · [Toyota dealer parts catalog, 2006 fuel filter](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-fuel_filter.html) · [Toyota dealer parts catalog, 1999 fuel injector](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-fuel_injector.html) · [Toyota dealer parts catalog, 2006 fuel injector](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-fuel_injector.html) · [IH8MUD, fuel filter of the 100 Series (owner reports)](https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Ignition and engine control

**Differs on a 1999.** A 1999 has electronic throttle control, but owners report a cable from the pedal to a sensor at the throttle body. The 2006 has the sensor on the pedal and no cable. The spark plugs are the same in both owner's manuals: Denso SK20R11 or NGK IFR6A11, gap 1.1 mm. The sensors, the codes and the engine ECU pins here are for the VVT-i engine.

- **Replace the spark plugs.** 2006 data, not checked for 1999. The plugs and the gap of 1.1 mm are the same in both owner's manuals. The ignition coils differ: 90919-02230 for 1999 and 90919-02249 for 2006. The torques are not checked.
- **Replace the crankshaft position sensor.** 2006 data, not checked for 1999. Dealer catalogs list sensor 90919-05035 for both years. The steps and the torques are not checked.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [IH8MUD, 2UZ throttle body with a cable (owner reports)](https://forum.ih8mud.com/threads/2uz-hybrid-throttle-body-to-full-cable.1232485/) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [Toyota dealer parts catalog, 1999 ignition coil](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-ignition_coil.html) · [Toyota dealer parts catalog, 2006 ignition coil](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-ignition_coil.html) · [Toyota dealer parts catalog, 1999 crankshaft position sensor](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-crankshaft_position_sensor.html) · [Toyota dealer parts catalog, 2006 crankshaft position sensor](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-crankshaft_position_sensor.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Starting and charging

**Differs on a 1999.** The starter, the alternator and the start control differ. A 1999 cranks only while you hold the key at START. The 2006 has a cranking hold: the starter keeps turning after you release the key. Dealer catalogs list a different starter and a different alternator for each year. The battery voltages are the same in both owner's manuals.

- **Replace the starter.** Differs on a 1999. The starter sits under the intake manifold on these engines. The steps here take off air injection parts and the intake of the VVT-i engine, which a 1999 does not have. A dealer catalog lists starter 28100-50070 (12 V, 2.0 kW) for 1999 and 28100-50101 for 2006. Nobody compared the torques with a 1999 book.
- **Replace the alternator.** Differs on a 1999. A dealer catalog lists an 80 A or a 100 A alternator for 1999 (27060-50250 or 27060-50260) and a 130 A unit for 2006. Order by VIN.
- **Find out why it does not turn.** Differs on a 1999. A 1999 has no cranking hold, so the tests of the hold do not apply. The 1999 owner's manual says to hold the key at START until the engine starts, and for 30 seconds at most (page 168). The AM2 fuse is 30 A on a 1999 and 15 A here. The STARTER fuse is 30 A in both years. The pins are those of the 2006.
- **Service the starter on the bench.** 2006 data, not checked for 1999. The 1999 starter has a different number, 28100-50070, but the same power as the one here, 2.0 kW. Nobody compared the limits with a 1999 book.
- **Service the alternator on the bench.** Differs on a 1999. The 1999 alternator is a different unit: 80 A or 100 A, not 130 A.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota dealer parts catalog, 1999 starter](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-starter_motor.html) · [Toyota dealer parts catalog, 2006 starter](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-starter_motor.html) · [Toyota dealer parts catalog, 1999 alternator](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-alternator.html) · [Toyota dealer parts catalog, 2006 alternator](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-alternator.html) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Engine, oil and timing belt

**Differs on a 1999.** Same 4.7 L 2UZ-FE V8, but without VVT-i: 230 hp in 1999 and 275 hp in 2006. The oil amount is the same, 6.8 L with the filter. Toyota's 1999 maintenance guide says to replace the timing belt every 90,000 miles.

- **Change the oil and the filter.** 2006 data, not checked for 1999. The oil amount and SAE 5W-30 are the same in both owner's manuals: 6.8 L with the filter, 6.4 L without. Dealer catalogs list the same oil filter for both years, now 90915-YZZD3. The torques are not checked.
- **Replace the timing belt.** Differs on a 1999. The steps are for the VVT-i engine. The camshaft parts of a 1999 engine differ. Not checked in a 1999 book.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota 1999 scheduled maintenance guide](https://assets.sipb.toyota.com/publications/en/omms-s/99ALLMS_MS0001/pdf/1999%20Toyota%20SMG.pdf) · [Toyota pressroom, Land Cruiser history](https://pressroom.toyota.com/after-seven-decades-toyotas-legendary-land-cruiser-keeps-rolling-along/) · [Toyota dealer parts catalog, 1999 oil filter](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-oil_filter.html) · [Toyota dealer parts catalog, 2006 oil filter](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-oil_filter.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Automatic transmission

**Differs on a 1999.** A 1999 has a 4-speed automatic, which owner guides name A343F. The 5-speed A750F in this view came in 2003. The gear diagram, the solenoids, the codes and every repair here are for the A750F. The fluid differs too: a 1999 uses ATF D-II or Dexron III and takes up to 3.5 L at a drain and refill. The 2006 uses Toyota ATF WS.

Each repair of this system: Differs on a 1999.

- **Look at the fluid level.** Differs on a 1999. These steps are for the A750F, which has no dipstick. Owners report a dipstick on the A343F of a 1999, and an owner guide says that Toyota removed the dipstick for 2004. Not checked in a 1999 book. The fluid of a 1999 is ATF D-II or Dexron III, not WS.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Toyota press release for the 2003 model, August 2002](https://www.theautochannel.com/news/2002/08/16/145840.html) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [IH8MUD forum, no transmission dipstick (owner source)](https://forum.ih8mud.com/threads/no-transmission-dipstick.713949/) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### 4WD, shafts and axles

**Differs on a 1999.** Same full-time 4WD with a 2-speed transfer, and the same transfer oil: 1.3 L of 75W-90. The differences: a 1999 could have a factory rear differential lock with a rotary dash switch. Owners report a 2-pinion front differential through 1999 and a 4-pinion from 2000. The front differential takes 1.7 L (2006: 1.6 L). The axle ratio is 4.30 on Toyota's 2000 sheet and 4.10 from 2003.

- **Change the transfer case oil.** 2006 data, not checked for 1999. The oil and the amount are the same in both owner's manuals: 1.3 L of SAE 75W-90, GL-4 or GL-5. The torques of the plugs are not checked.
- **Change the oil of both differentials.** Differs on a 1999. The amounts differ. 1999: front 1.7 L, rear 3.3 L, or 3.2 L with the rear differential lock. Gear oil GL-5.
- **Grease the propeller shafts.** Differs on a 1999. The grease differs. The 1999 owner's manual asks for lithium base wheel bearing grease, NLGI No. 2 (page 243). The 2006 asks for chassis grease, NLGI No. 2. The torques of the flange nuts are not checked.
- **Replace the front hub bearings and seal.** 2006 data, not checked for 1999. Dealer catalogs list the same front wheel bearings for both years. The torques and the preload are not checked.
- **Test the center differential lock.** Differs on a 1999. On a 1999, the dash button locks the center differential in H, and the owner's manual says that the L position locks it. The test here uses the VSC OFF light and 2006 plug pins, which a 1999 does not have.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [IH8MUD, drivetrain difference between 1999 and 2000 (owner reports)](https://forum.ih8mud.com/threads/drivetrain-difference-between-99-and-00-100-series.812361/) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · Toyota 2000 Land Cruiser brochure, specifications (axle ratio 4.30) · Toyota 2003 Land Cruiser specification sheet (axle ratio 4.10) · [Toyota dealer parts catalog, 1999 wheel bearings](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-wheel_bearing.html) · [Toyota dealer parts catalog, 2006 wheel bearings](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-wheel_bearing.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Air conditioning and heater

**Differs on a 1999.** The controls differ. A 1999 has three dials with AUTO positions and no display (owner's manual, pages 124 and 125). The 2006 has buttons and a display. The rear air conditioning was an option on a 1999, so a truck can have the front system only. An electric fan cools the condenser of a 1999, and the 3D model does not draw it. For 1998 to 2000, an aftermarket guide gives 39 oz (about 1,106 g) of R-134a with rear air conditioning and 28 oz (about 794 g) without. The 2006 value here is 1,050 g, with rear air conditioning. Use the amount on the label under your hood. Toyota bulletins for 1999 cover expansion valve noise and the blower motor.

- **Find out why it does not cool.** Differs on a 1999. The way to read the fault codes here uses the buttons and the display of the 2006 panel. A 1999 has dials, and this manual does not have its way to read the codes yet. In both years a flashing A/C light means a fault. Also look at the electric fan at the condenser and at its fuse, CDS FAN 20 A.
- **Replace the compressor.** 2006 data, not checked for 1999. A dealer catalog lists compressor 88320-60680 for both years. The refrigerant amount here is for a 2006 with rear air conditioning. Use the amount on the label under your hood. The torques are not checked.
- **Replace the blower motor.** 2006 data, not checked for 1999. Dealer catalogs list front blower motor 87103-60250 for both years. Nobody compared the steps with a 1999 book.
- **Replace the condenser.** Differs on a 1999. A dealer catalog lists one condenser for a 1999 with front air conditioning only and one for a 1999 with rear air conditioning. The electric fan of a 1999 is not in these steps. The transmission fluid also differs: a 1999 takes ATF D-II or Dexron III, not WS. Use the refrigerant amount on the label under your hood.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Four Seasons refrigerant capacity guide, page 151 (aftermarket source)](https://www.4s.com/media/9782/fourseasonscapacityguide_22.pdf) · [Toyota dealer parts catalog, 1999 condenser](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-a_c_condenser.html) · [Toyota dealer parts catalog, 2006 condenser](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-a_c_condenser.html) · [Toyota dealer parts catalog, 1999 fan motor](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-fan_motor.html) · [Toyota dealer parts catalog, 1999 compressor](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-a_c_compressor.html) · [Toyota dealer parts catalog, 2006 compressor](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-a_c_compressor.html) · [Toyota dealer parts catalog, 1999 blower motor](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-blower_motor.html) · [Toyota dealer parts catalog, 2006 blower motor](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-blower_motor.html) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [Index of Toyota service bulletins for the 1999 Land Cruiser](https://m.carcomplaints.com/Toyota/Land_Cruiser/1999/tsbs/) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Exhaust

**Differs on a 1999.** The sensors and the converters differ. Dealer catalogs list oxygen sensors in front of the converters for a 1999, and air-fuel ratio sensors for a 2006. They also list different front pipes. An owner guide says that the converters changed for 2003. The tail pipe has the same number in both years. The codes and the sensor pins here are for the 2006 engine.

- **Replace the tail pipe or the muffler.** 2006 data, not checked for 1999. Dealer catalogs list tail pipe 17405-50030 for both years. The torques are not checked.
- **Replace a front pipe with its converter.** Differs on a 1999. A dealer catalog lists front pipe 17410-50250 for 1999 and 17410-50370 for 2006. Nobody compared the torques with a 1999 book.
- **Check or replace an air-fuel ratio sensor.** Differs on a 1999. A dealer catalog lists an oxygen sensor here on a 1999, 89465-50060, and no air-fuel ratio sensor. Do not use the resistance of this test on a 1999, and do not fit a 2006 sensor.
- **Check or replace a heated oxygen sensor.** Differs on a 1999. The sensor has a different number: 89465-80011 for a 1999. The resistance and the pins here are 2006 values.

Sources: [Toyota dealer parts catalog, 1999 oxygen sensors](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-oxygen_sensor.html) · [Toyota dealer parts catalog, 2006 oxygen sensors](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-oxygen_sensor.html) · [Toyota dealer parts catalog, 1999 front pipe and converter](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-catalytic_converter.html) · [Toyota dealer parts catalog, 2006 front pipe and converter](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-catalytic_converter.html) · [Toyota dealer parts catalog, 1999 tail pipe](https://www.toyotapartsdeal.com/oem-1999-toyota-land_cruiser-muffler.html) · [Toyota dealer parts catalog, 2006 tail pipe](https://www.toyotapartsdeal.com/oem-2006-toyota-land_cruiser-muffler.html) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Front seats

**Differs on a 1999.** A 1999 has front airbags and seat belt pretensioners only. Side airbags in the seats and curtain airbags came in 2003, so the side airbag parts and plugs in these seat steps are not on a 1999. The seat wiring is 2006 wiring.

- **Replace the power and lumbar switches.** 2006 data, not checked for 1999. Both owner's manuals show the same three controls on the seat: one for position and cushion, one for the seatback, and one for the lumbar support. An owner guide says that the passenger's seat got a power lumbar support for 2004. The plugs and the torques are not checked.
- **Test a front seat heater.** 2006 data, not checked for 1999. Both owner's manuals describe a switch for each front seat with HI and LO. The fuse is SEAT HTR 15 A in both years. The pins and the resistances are not checked.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota press release for the 2003 model, August 2002](https://www.theautochannel.com/news/2002/08/16/145840.html) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)

### Body and door locks

**2006 data, not checked for 1999.** Nobody compared this system with a 1999 source yet. Use every value here as a 2006 value.

### AHC height control

**Not on a 1999.** A 1999 US Land Cruiser has no AHC. The 1999 owner's manual shows the AHC fuses as "No circuit" and names no height control. The 2006 owner's manual describes AHC. A 1999 has plain torsion bars, coil springs and shock absorbers, so the shock absorber and torsion bar steps here, which are for AHC parts, do not apply.

Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)

### VVT-i valve timing and ACIS

**Not on a 1999.** A 1999 engine has no VVT-i. Toyota added it for 2006. One owner guide says that ACIS, the two-path intake, was also new for 2006.

Sources: [Cars.com, what is new for the 2006 Land Cruiser](https://www.cars.com/articles/2006-toyota-land-cruiser-whats-new-1420687155770) · [Toyota pressroom, Land Cruiser history](https://pressroom.toyota.com/after-seven-decades-toyotas-legendary-land-cruiser-keeps-rolling-along/) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)

### Air injection

**Not on a 1999.** A 1999 has no air injection pump. An owner guide says Toyota added it for 2006, and a dealer catalog also lists a pump for 2005.

Sources: [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [Toyota dealer parts catalog, 2005 air injection pump](https://www.toyotapartsdeal.com/oem-2005-toyota-land_cruiser-air_injection_pump.html)

## Left out of the 1999 truck

The 3D model started as the 2006 truck. The whole truck leaves out these parts. A 1999 does not have them, or it has them only with an option. You still see them in a repair, in a system that a 1999 does not have, and when you search for the part. A removal plan does not list them as parts to remove first.

- **Not on a 1999.** A 1999 US truck has no AHC. Its owner's manual shows the AHC fuses as "No circuit". Parts: group Height control (AHC), AHC main relay, Fuse AHC-B 15 A, Fuse AHC-IG 20 A. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)
- **Not on a 1999.** A 1999 has no air injection pump. Toyota added it later. Parts: group Air injection, Air injection control driver, Air injection rail on exhaust manifold, Fuse AIR PUMP 50 A. Sources: [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm) · [Toyota dealer parts catalog, 2005 air injection pump](https://www.toyotapartsdeal.com/oem-2005-toyota-land_cruiser-air_injection_pump.html)
- **Not on a 1999.** A 1999 engine has no VVT-i. Toyota added it for 2006. Parts: Camshaft timing oil control valve, Oil control valve filter, VVT sensor, VVT-i lock pin, VVT-i vane rotor. Sources: [Cars.com, what is new for the 2006 Land Cruiser](https://www.cars.com/articles/2006-toyota-land-cruiser-whats-new-1420687155770) · [Toyota pressroom, Land Cruiser history](https://pressroom.toyota.com/after-seven-decades-toyotas-legendary-land-cruiser-keeps-rolling-along/) · [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)
- **Not on a 1999.** A 1999 has no tire pressure warning system. Its owner's manual names none. The 2006 owner's manual describes it. Parts: Front tire pressure valve and transmitter, Rear tire pressure valve and transmitter, Spare tire pressure valve and transmitter, Tire pressure antenna, Tire pressure monitor ECU, Tire pressure warning reset switch, Tire pressure warning select switch. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- **Not on a 1999.** The 1999 owner's manual names no navigation system, no rear view monitor, no microphone and no rear seat audio. The 2006 owner's manual describes them. Parts: Multi-display (navigation), Navigation ECU, Navigation ECU brackets, Navigation disc cover, GPS antenna, GPS antenna cable, Television camera (rear), Television camera ECU, Overhead microphone, Microphone amplifier, Microphone amplifier cover, Microphone bracket, Rear seat audio controls. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- **Not on a 1999.** A 1999 has front airbags only. Side airbags in the seats and curtain airbags came in 2003. Parts: Curtain shield airbag (if equipped), Seat side airbag (if equipped), Side airbag sensor (if equipped), Rear airbag sensor (if equipped), Roll sensing curtain switch (if equipped). Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota press release for the 2003 model, August 2002](https://www.theautochannel.com/news/2002/08/16/145840.html) · Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)
- **Not on a 1999.** A 1999 has no stability control (VSC). Toyota added it for 2000. Parts: VSC warning buzzer, Steering angle sensor. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2000 Land Cruiser owner's manual, OM60866U](https://assets.sipb.toyota.com/publications/en/om-s/OM60866U/pdf/OM60866U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- **Only with the option.** Toyota's 1999 brochure shows a roof rack as an available accessory, so only a truck with the accessory has one. Toyota's press photos of 1998 to 2001 trucks show none, and the 1999 owner's manual names no roof luggage carrier. The whole truck leaves it out. Parts: group Roof rack. Sources: Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN · [Toyota Newsroom, photos of the 1998 to 2002 Land Cruiser](https://pressroom.toyota.com/album/1998-2002-toyota-land-cruiser/) · [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- **Only with the option.** Toyota's 1999 brochure shows running boards as an available accessory, so only a truck with the accessory has side steps. Toyota's press photos of 1998 to 2001 trucks show none. The whole truck leaves them out. Parts: Side step. Sources: Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN · [Toyota Newsroom, photos of the 1998 to 2002 Land Cruiser](https://pressroom.toyota.com/album/1998-2002-toyota-land-cruiser/)

## Drawn as the 1999 part

The 3D model draws these parts as the 1999 part, an estimate. The part number and the steps are still those of the 2006 part.

- **Differs on a 1999.** The 1999 owner's manual shows six selector lamps (P, R, N, D, 2, L) between the dials, a strip of warning lamps under the dials and no height control lamps. The part number here is for the 2006 meter with AHC. Parts: Combination meter. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- **Differs on a 1999.** The 1999 owner's manual shows a radio with a cassette player and a compact disc player between the center vents, and no navigation display. The strip below the radio has one display for the clock and the outside temperature. The model draws the strip as a part of the radio. The part number and the steps here are for the 2006 radio with navigation. Parts: Radio receiver. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- **Differs on a 1999.** The 1999 owner's manual shows an air conditioning panel with three dials. The part number here is for the 2006 panel, which goes with navigation. Parts: A/C control assembly. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- **Differs on a 1999.** The photo of the dash in the 1999 brochure shows a black center panel with round corners. The 1999 owner's manual names no lamp for the passenger airbag beside the right vent. The model draws the panel so. Its outline is an estimate from the brochure and from photos of a 1998 truck. The part number here is for the 2006 part. Parts: Center register. Sources: Photos of a US truck of the 1998 model year in a dealer listing, seen in December 2026 · Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN · [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- **Differs on a 1999.** The photos in the 1999 brochure show a black panel around the shift lever, where the 2006 truck has a silver plate. The model draws the panel black. The part number here is for the 2006 panel. Parts: Front console panel. Sources: Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN
- **Differs on a 1999.** The 1999 owner's manual names no audio switches on the steering wheel. The photo of the dash in the 1999 brochure shows a wide pad with the Toyota mark pressed into it and a line across it, open spaces between the spokes, and lower spokes that stand far apart. The model draws the wheel so. Its shape is an estimate from the brochure and from photos of a 1998 truck. The part numbers here are those of the 2006 truck. Parts: Steering wheel, Steering wheel pad (airbag). Sources: Photos of a US truck of the 1998 model year in a dealer listing, seen in December 2026 · [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN
- **Differs on a 1999.** The 1999 owner's manual shows the power antenna switch in the strip below the radio, at the left of the clock. On the 2006 truck it is below the left center vent. The model draws it as on a 1999. The part number here is for the 2006 key. Parts: Antenna switch knob. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN
- **Differs on a 1999.** The 1999 owner's manual shows two switches below the left center vent: the emergency flasher switch, and the center differential lock switch below it. The model draws them so. Their shape is an estimate from the 1999 brochure and from photos of a 1998 truck. The part numbers here are those of the 2006 truck. Parts: Hazard warning switch knob, Center differential lock switch. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN · Photos of a US truck of the 1998 model year in a dealer listing, seen in December 2026
- **Differs on a 1999.** The 1999 owner's manual shows two buttons on the driver's side of the knob: the lock release button at the top and the overdrive switch below it. The model draws the knob so. Its shape is an estimate from photos of a 1998 truck. The part number here is for the 2006 knob. Parts: Shift lever knob. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · Photos of a US truck of the 1998 model year in a dealer listing, seen in December 2026
- **Differs on a 1999.** The 1999 owner's manual names no rear seat audio. Its drawing of the cup holder for the second seats shows a plain panel above the cup holder, where the 2006 truck has the rear seat audio controls. A photo in the 1999 brochure shows a dark rectangle in that panel. The model draws the panel so. Its sizes are estimates, and the sources do not say what the dark rectangle is. The part number here is for the 2006 panel. Parts: Console rear end panel. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN
- **Differs on a 1999.** The 1999 owner's manual gives automatic operation for the driver's window only (pages 19 and 20). The passengers' windows move as long as you hold the switch. On the 2006 truck all four windows open and close by themselves, and the switch on the driver's door has the words ALL AUTO. The model leaves these words off. The sources do not show the words on the 1999 switch. The part number here is for the 2006 switch. Parts: Front door power window switch. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- **Differs on a 1999.** Photos of a 1999 truck show short slots across each black band of the engine cover, in two columns. The 2006 model of the first project has long ribs along each band. The model draws the slots. Their number and their size are estimates from the photos. The rest of the cover agrees with the photos: the silver cap, the V8 and 4700 marks, the Toyota mark and the oil filler at the driver's side. Parts: V-bank cover. Sources: Photos of a US truck of the 1999 model year in an auction listing, seen in December 2026
- **Differs on a 1999.** Only a truck with the 4-speed A343F has this part. Photos of a 1999 truck show an orange pull ring behind the driver's side rear corner of the engine cover. Owners say that it is the dipstick of the transmission, that its tube goes down to the front of the oil pan on the driver's side, and that the fluid goes in through this tube. The 2006 A750F has no dipstick. The model draws the ring and the tube. The path of the tube and all sizes are estimates. There is no part number here, because nobody looked it up yet. Parts: Transmission dipstick, Transmission dipstick guide. Sources: Photos of a US truck of the 1999 model year in an auction listing, seen in December 2026 · [IH8MUD forum, 1998 transmission question (owner source)](https://forum.ih8mud.com/threads/1998-transmission-question.886685/) · [IH8MUD forum, A343F fill procedure (owner source)](https://forum.ih8mud.com/threads/a343f-fill-procedure.509458/) · [IH8MUD forum, no transmission dipstick (owner source)](https://forum.ih8mud.com/threads/no-transmission-dipstick.713949/)
- **Differs on a 1999.** A 1999 has the 4-speed A343F. The model still draws the case, the oil pan and the inner parts of the 5-speed A750F, because no source on hand shows the A343F. Two things are drawn as 1999: the dipstick with its tube, and a refill plug with no WS mark, because a 1999 uses ATF D-II or Dexron III (owner's manual, part 8). Owners say that the fluid of an A343F goes in through the dipstick tube. Nobody checked if the A343F has a refill plug in this place. The part numbers here are for the 2006 parts. Parts: Automatic transmission (A750F), Transmission refill plug. Sources: [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf) · [IH8MUD forum, A343F fill procedure (owner source)](https://forum.ih8mud.com/threads/a343f-fill-procedure.509458/) · [IH8MUD forum, no transmission dipstick (owner source)](https://forum.ih8mud.com/threads/no-transmission-dipstick.713949/)

## 1999 part numbers

Toyota's parts site lists these numbers for a 1999 Land Cruiser. A number can be newer than the one in the 1999 parts catalog, because Toyota replaces old numbers with new ones. Each other part shows the number of the 2006 truck, which nobody compared with a 1999 catalog yet. Check the VIN and the fitted equipment before you order.

Seen on 2027-01-01. Source: [Toyota Parts Center Online, with the vehicle set to the 1999 Land Cruiser](https://autoparts.toyota.com/)

| Part | 1999 | 2006 |
|---|---|---|
| A/C clutch armature | 88410-60410 | 88410-60410 |
| A/C clutch coil (stator) | 88410-60410 | 88410-60410 |
| A/C clutch pressure plate | 88410-60410 | 88410-60410 |
| A/C clutch shims | 88335-14020 | 88335-14020 |
| A/C compressor pulley (rotor) | 88410-60410 | 88410-60410 |
| A/C condenser | 88460-60903 | 88460-60903 |
| A/C condenser core, lower: super cooling part | 88460-60903 | 88461-60052 |
| A/C condenser core, middle: more turns to liquid | 88460-60903 | 88461-60052 |
| A/C condenser core, upper: gas turns to liquid | 88460-60903 | 88461-60052 |
| A/C condenser dryer | 88474-47010 | 88474-17010 |
| A/C discharge hose | 88711-60470 | 88711-60471 |
| A/C liquid tube clamps | 88718-6A280 | 88718-6A280 |
| A/C liquid tube, condenser to pressure switch | 88726-60462 | 88726-60462 |
| A/C liquid tube, front feed | 88726-60530 | 88726-60531 |
| A/C liquid tube, rear, across the dash | 88726-60580 | 88726-60580 |
| A/C liquid tube, rear, beyond the condenser | 88726-60520 | 88726-60521 |
| A/C liquid tube, rear, by the right sill | 88726-60630 | 88726-60630 |
| A/C liquid tube, rear, in the engine bay | 88726-60620 | 88726-60620 |
| A/C liquid tube, rear, under the floor | 88726-60650 | 88726-60650 |
| A/C liquid tube, to the cooling unit | 88726-60740 | 88726-60740 |
| A/C service valve, high pressure | 88374-30010 | 88374-30010 |
| A/C service valve, low pressure | 88374-30010 | 88374-30010 |
| A/C suction hose | 88712-60850 | 88712-60851 |
| A/C suction hose, rear | 88704-60230 | 88704-60230 |
| A/C suction tube, rear, by the right sill | 88717-6A200 | 88717-6A200 |
| A/C suction tube, rear, in the engine bay | 88717-6A270 | 88717-6A270 |
| A/C suction tube, rear, under the floor | 88717-6A220 | 88717-6A220 |
| ABS solenoid relay | 88263-24030 | 88263-24030 |
| Air cleaner case | 17700-50170 | 17700-50310 |
| Air cleaner element | 17801-50040 | 17801-50040 |
| Air duct (vent) | 87150-60672 | no number |
| Air flow meter | 22204-75020 | 22204-75030 |
| Air mix damper | 87150-60672 | 87150-60664 |
| Air outlet damper | 87150-60672 | 87150-60664 |
| Alternator | 27060-50250 | 27060-50360 |
| Alternator brush holder | 27370-75060 | 27370-58460 |
| Alternator coil | 27060-50250 | 27360-50410 |
| Alternator pulley | 27411-50190 | 27411-46080 |
| Alternator rear end cover | 27060-50250 | 27039-50370 |
| Alternator rotor | 27060-50250 | 27330-33090 |
| Ambient temperature sensor | 88625-32171 | 88625-32171 |
| Antenna switch knob | 84761-60010 | 84761-60020 |
| Assist grip, third row | 74610-60080-B2 | 74610-60080-B2 |
| Automatic antenna relay | 85914-60070 | 85914-60070 |
| Back door emblem | 75471-24131 | 75471-24131 |
| Back door inside handle | 69209-60040-B0 | 69209-60040-B1 |
| Back door lock | 69350-60120 | 69350-60120 |
| Back door opening trim (seal) | 67881-60111 | 67881-60111 |
| Back door outside handle | 69090-60020 | 69090-60020 |
| Back door striker | left 69460-60021, right 69450-60021 | left 69460-60021, right 69450-60021 |
| Battery hold-down clamp | 74404-60130 | 74404-60130 |
| Battery tray | 74431-0C020 | 74431-35040 |
| Blower motor controller | 87165-22050 | 87165-22050 |
| Body mount bracket 1 | 51701-60090 | left 51701-60090, right 51701-60090 |
| Body mount cushion 1 | 52201-60050 | 52201-60050 |
| Body mount cushion 2 | 52203-60060 | 52203-60060 |
| Body mount cushion 3 | 52205-60020 | 52205-60020 |
| Body mount cushion 4 | 52207-60080 | 52207-60080 |
| Body mount cushion 5 | 52209-60071 | 52209-60071 |
| Body mount seat 1 | right 57211-60010 | left 57212-60010, right 57211-60010 |
| Body mount stopper | 52216-60030 | 52216-60030 |
| Brake booster accumulator | 47950-60010 | 47950-60010 |
| Brake booster pump brackets | 47967-60010 | no number |
| Brake booster pump hose and tube | 44571-60010 | no number |
| Brake booster pump motor | 47960-60010 | 47960-60010 |
| Brake booster pump wire | 89639-30100 | 89639-30100 |
| Brake fluid reservoir | 47220-60130 | 47220-60130 |
| Brake fluid reservoir cap | 47230-47090 | 47230-47090 |
| Brake master cylinder and booster | 47050-60010 | 47050-60043 |
| Brake pedal | 47110-60070 | 47110-60070 |
| Brake pedal bracket | 47110-60070 | 47110-60070 |
| Brake pedal lever and link | 47110-60070 | 47110-60070 |
| Brake tube junction | left 47392-60040 | left 47392-60040, right 47391-60090 |
| Brake tube, front left | 47312-6A160 | no number |
| Brake tube, front right | 47313-60242 | no number |
| Camshaft bearing cap seal washers | 90210-07003 | 90210-07003 |
| Camshaft bearing caps | left 11102-59095, right 11101-59235 | no number |
| Camshaft housing plug | 11188-50010 | 11188-50010 |
| Camshaft oil feed pipe | 15044-50020 | 15044-50020 |
| Camshaft position sensor | 19300-50020 | 19300-50010 |
| Camshaft sub gear | 13529-50900 | 13529-50900 |
| Camshaft timing pulley | left 13056-50030, right 13523-50040 | left 13056-50050, right 13523-50060 |
| Camshaft, exhaust | left 13054-50030, right 13502-50030 | left 13054-50020, right 13502-50020 |
| Camshaft, intake | left 13053-50050, right 13501-50050 | left 13053-50060, right 13501-50060 |
| Cargo tie-down hook | 58460-35012 | 58460-35012 |
| Center back door garnish | 67939-60070-B0 | 67939-60070-B0 |
| Center differential case | 41301-60032 | 41301-60032 |
| Center differential lock motor | 36410-60061 | 36410-60061 |
| Center differential lock relay | 89531-60050 | 89531-60050 |
| Center differential lock sleeve | 36236-60060 | 36236-60060 |
| Center differential pinion 1 | 41341-30011 | 41341-30011 |
| Center differential pinion 2 | 41341-30011 | 41341-30011 |
| Center differential pinion shaft | 41342-60030 | 41342-60030 |
| Center differential side gear, front | 41331-60031 | 41331-60031 |
| Center differential side gear, rear | 41331-60031 | 41331-60031 |
| Center pillar garnish, upper | left 62420-60010-B0, right 62410-60010-A0 | left 62420-60011-B2, right 62410-60011-B2 |
| Center room lamp bulbs | 90981-14004 | 90981-14004 |
| Connecting rod 1 | 13201-50032 | 13201-50032 |
| Connecting rod 2 | 13201-50032 | 13201-50032 |
| Connecting rod 3 | 13201-50032 | 13201-50032 |
| Connecting rod 4 | 13201-50032 | 13201-50032 |
| Connecting rod 5 | 13201-50032 | 13201-50032 |
| Connecting rod 6 | 13201-50032 | 13201-50032 |
| Connecting rod 7 | 13201-50032 | 13201-50032 |
| Connecting rod 8 | 13201-50032 | 13201-50032 |
| Console box lock | 58908-32050 | 58908-32050 |
| Cowl side junction block, right | 82731-60030 | 82731-60061 |
| Cowl side trim | left 62112-60112-B1 | left 62112-60112-B1, right 62111-60073-B1 |
| Cowl top ventilator louver | 55781-60130 | 55781-60110 |
| Crankshaft | 13411-50070 | 13411-50070 |
| Crankshaft position sensor | 90919-A5001 | 90919-05035 |
| Crankshaft position sensor rotor | 19315-50020 | 19315-50020 |
| Crankshaft pulley | 13407-50090 | 13407-50091 |
| Crankshaft timing pulley | 13521-0F010 | 13521-50022 |
| Cylinder head | left 11102-59095, right 11101-59235 | left 11102-59055, right 11101-59195 |
| Cylinder head cover | left 11202-0F020, right 11201-50041 | left 11202-50041, right 11201-50031 |
| Cylinder head cover fasteners | 90080-10330 | 90109-06163 |
| Cylinder head cover gasket | left 11214-50011, right 11213-50031 | left 11214-50011, right 11213-50031 |
| Cylinder head gasket | left 11116-50070, right 11115-50080 | left 11116-50070, right 11115-50080 |
| Dipstick guide O-ring | 96721-19010 | 96721-19010 |
| Drive belt | 90916-02586 | 90916-02585 |
| Drive belt idler cover plate | 16659-50022 | 16659-50022 |
| Drive belt idler pulley | 16604-0F010 | 16604-50030 |
| Drive belt tensioner | 16620-0W101 | 16620-0W101 |
| Drive plate and ring gear | 32101-0C010 | 32101-50010 |
| Drive plate front spacer | 32116-50010 | 32116-50010 |
| Drive plate rear spacer | 32117-50010 | 32117-50010 |
| EFI relay | 85915-30050 | 85915-30050 |
| EVAP hose, purge valve to manifold | 23829-50070 | no number |
| EVAP line, canister to purge valve | 77747-60031 | no number |
| EVAP line, tank to canister | 77261-60310 | no number |
| Engine coolant temperature sensor | 89422-20010 | 89422-33030 |
| Engine drain cock | 90910-09095 | 90910-09095 |
| Engine drain plug | 90910-09087 | 90910-09087 |
| Engine mount | 12361-50121 | 12361-50121 |
| Engine mount bracket | 12311-50090 | 12311-50090 |
| Engine oil cooler | 15710-50020 | 15710-50020 |
| Engine oil dipstick | 15301-50080 | 15301-50080 |
| Engine oil drain plug gasket | 90430-12031 | 90430-12031 |
| Engine room relay block (R/B) | 82720-60023 | 82720-60081 |
| Engine under cover | 51410-60020 | 51410-60020 |
| Engine under cover No.2 | 51420-60010 | 51420-60010 |
| Engine under cover No.3 | 51443-60170 | 51443-60170 |
| Evaporator drain hose | 88539-60080 | 88539-60080 |
| Evaporator drain hose grommet | 87128-08030 | 90480-26022 |
| Evaporator tubes | 88710-6A210 | 88710-6A210 |
| Exhaust center pipe | 17403-50151 | 17403-50151 |
| Exhaust front pipe No.2 | 17450-50070 | 17450-50070 |
| Exhaust hanger 1 | 17565-46040 | 17565-46040 |
| Exhaust hanger 2 | 17565-74280 | 17565-74280 |
| Exhaust hanger 3 | 17565-74280 | 17565-74280 |
| Exhaust hanger 4 | 17565-74280 | 17565-74280 |
| Exhaust hanger 5 | 17565-13030 | 17565-13030 |
| Exhaust hanger 6 | 17565-13030 | 17565-13030 |
| Exhaust manifold | left 17105-50121, right 17104-50121 | left 17105-50200, right 17104-50210 |
| Exhaust manifold gasket | 17173-50021 | left 17198-50010, right 17173-50030 |
| Exhaust manifold heat insulator | left 17168-50090, right 17167-50100 | left 17168-50180, right 17167-50190 |
| Exhaust muffler | 17403-50151 | 17403-50151 |
| Exhaust pipe clamp | 17452-50050 | 17452-50050 |
| Exhaust pipe gasket, crossover | 90080-43028 | 90917-06045 |
| Exhaust pipe gasket, front | 90080-43036 | 90917-06065 |
| Exhaust pipe gasket, rear | 90080-43028 | 90917-06045 |
| Exhaust pipe gasket, tail | 17451-50050 | 17451-50050 |
| Exhaust resonator | 17405-50030 | 17405-50040 |
| Exhaust support heat insulator | 17551-50091 | 17551-50091 |
| Exhaust tail pipe | 17405-50030 | 17405-50040 |
| Fan | 16361-50040 | 16361-50170 |
| Fan bracket | 16307-0F010 | 16307-50012 |
| Fan pulley | 16371-0F010 | 16371-50040 |
| Fan shroud | 16711-50090 | 16711-50090 |
| Fender to hood bumper | 53384-35010 | 53384-35010 |
| First-aid compartment cover | 64716-60040-B1 | 64716-60040-B1 |
| Fluid coupling | 16210-50051 | 16210-50102 |
| Flywheel housing under cover | 11361-50030 | 11361-50030 |
| Fog lamp bulb (9006) | 90981-13047 | 90981-13047 |
| Fog light | left 81221-60042, right 81211-60122 | left 81221-60041, right 81211-60121 |
| Front airbag sensor | left 89174-69035, right 89173-69045 | left 89174-69105, right 89173-69105 |
| Front axle hub | 43503-69035 | 43503-69015 |
| Front blower motor | 87103-60250 | 87103-60250 |
| Front brake bleeder cap | 31478-30010 | 31478-30010 |
| Front brake caliper | left 47750-60080, right 47730-60080 | left 47750-60090, right 47730-60090 |
| Front brake disc | 43512-60171 | 43512-60171 |
| Front brake dust cover | left 47782-60110, right 47781-60110 | left 47782-60110, right 47781-60110 |
| Front brake pads | 04465-60220 | 04465-60230 |
| Front brake pistons | 47732-60020 | 47732-60010 |
| Front bump stopper | 48304-60100 | 48304-60100 |
| Front bumper cover | 52119-6B920 | 52119-60918 |
| Front bumper energy absorber | 52611-60010 | 52611-60020 |
| Front bumper reinforcement | 52110-60010 | 52021-60120 |
| Front crankshaft oil seal | 90311-A0001 | 90311-43006 |
| Front differential axle tube | 41320-60010 | 41320-60010 |
| Front differential carrier cover | 41108-60011 | 41108-60011 |
| Front differential drain plug | 90341-18035 | 90341-18035 |
| Front differential filler plug | 90341-18032 | 90341-18032 |
| Front differential intermediate shaft | 41337-60010 | 41337-60010 |
| Front differential side gear oil seal | left 90311-47013, right 90311-47027 | left 90311-47013, right 90311-47012 |
| Front differential spider | 41371-60040 | 41371-60040 |
| Front differential support, left | 52380-60040 | 52380-60040 |
| Front differential support, right | 52380-60030 | 52380-60030 |
| Front door belt moulding | left 75720-60061, right 75710-60061 | left 75720-60061, right 75710-60061 |
| Front door check | left 68620-60050, right 68610-60051 | left 68620-60080, right 68610-60090 |
| Front door check bracket | left 68620-60050, right 68610-60051 | left 68620-60080, right 68610-60090 |
| Front door check guide | left 68620-60050, right 68610-60051 | left 68620-60080, right 68610-60090 |
| Front door courtesy lamp | left 81310-33010, right 81230-33010 | left 81310-33010, right 81230-33010 |
| Front door courtesy switch | 84231-60070 | 84231-60070 |
| Front door frame bracket garnish, lower | left 67492-60070, right 67491-60070 | left 67492-60070, right 67491-60070 |
| Front door glass | left 68102-60241, right 68101-60241 | left 68102-60231, right 68101-60231 |
| Front door hinge leaf, upper | left 68720-22071, right 68710-22081 | left 68720-22071, right 68710-22081 |
| Front door hinge, upper | left 68720-22071, right 68710-22081 | left 68720-22071, right 68710-22081 |
| Front door inside handle | left 69206-30150-B2, right 69205-30150-B2 | left 69206-60110-B0, right 69205-60110-B0 |
| Front door latch cables | left 69040-60081 | left 69040-60191, right 69030-60221 |
| Front door lock | left 69040-60081 | left 69040-60191, right 69030-60221 |
| Front door lock striker | 69410-20110 | 69410-20110 |
| Front door opening trim (seal) | left 62312-60090-B0, right 62311-60090-B0 | left 62312-60131-B1, right 62311-60131-B1 |
| Front door outside handle | left 69220-60071-A0, right 69210-60071-A0 | left 69220-60071, right 69210-60071 |
| Front door panel | left 67002-60591, right 67001-60591 | left 67002-60591, right 67001-60591 |
| Front door service hole cover | left 67802-60011, right 67801-60011 | left 67802-60011, right 67801-60011 |
| Front door trim screw caps | 90950-01800-P0 | 90950-01800 |
| Front door weatherstrip | left 67862-60101, right 67861-60101 | left 67862-60101, right 67861-60101 |
| Front door window regulator | left 69802-60070, right 69801-60070 | left 69802-60070, right 69801-60070 |
| Front drive flange | 43421-60060 | 43421-60030 |
| Front drive flange cap | 43423-35010 | 43423-35010 |
| Front drive shaft | 43430-60040 | 43430-60040 |
| Front drive shaft balls | 43403-60010 | no number |
| Front drive shaft cage | 43403-60010 | no number |
| Front drive shaft dust cover | 41336-35020 | 41336-35020 |
| Front drive shaft inboard boot | right 04437-60081 | 04437-60080 |
| Front drive shaft inboard joint | 43403-60010 | 43403-60010 |
| Front drive shaft inner race | 43403-60010 | no number |
| Front drive shaft inner race snap ring | 43425-60010 | 43425-60010 |
| Front drive shaft outboard boot | right 04427-60121 | 04427-60120 |
| Front drive shaft outboard joint | right 43460-69146 | 43460-69036 |
| Front drive shaft setting ring | 90521-34003 | 90521-34003 |
| Front drive shaft tulip snap ring | 43425-60020 | 43425-60020 |
| Front evaporator | 88501-60190 | 88501-60190 |
| Front fender outside moulding | left 75612-60120-E1, right 75611-60120-E1 | left 75612-60120, right 75611-60120 |
| Front heater unit case | 87150-60672 | 87150-60664 |
| Front hub adjusting nut | 43521-60011 | 43521-60011 |
| Front hub claw washer | 90214-42030 | 90214-42030 |
| Front hub inner bearing | 90080-36098 | 90080-36098 |
| Front hub inner bearing cup | 90080-36098 | 90080-36098 |
| Front hub lock nut | 43521-60011 | 43521-60011 |
| Front hub lock washer | 90215-42025 | 90215-42025 |
| Front hub nuts | 90942-01103 | 90942-01103 |
| Front hub oil seal | 90311-70011 | 90311-70011 |
| Front hub outer bearing | 90368-45087 | 90080-36067 |
| Front hub outer bearing cup | 90368-45087 | 90080-36067 |
| Front lower arm bushing No.1 | 48654-60010 | 48654-60010 |
| Front lower arm bushing No.2 | 48655-60010 | 48655-60010 |
| Front lower ball joint dust cover | 43345-69015 | 43345-69045 |
| Front lower ball joint stud | left 48640-60010, right 48620-60010 | left 48640-60010, right 48620-60010 |
| Front lower suspension arm | left 48640-60010, right 48620-60010 | left 48640-60010, right 48620-60010 |
| Front mud guard | left 76622-60060, right 76621-60070 | left 76622-60060, right 76621-60070 |
| Front pad pins and clip | 90240-06024 | 90240-06024 |
| Front pad shims and retainers | 04945-60020 | 04945-60010 |
| Front planet gear 1, inner | 35720-30100 | 35720-60080 |
| Front planet gear 1, outer | 35720-30100 | 35720-60080 |
| Front planet gear 2, inner | 35720-30100 | 35720-60080 |
| Front planet gear 2, outer | 35720-30100 | 35720-60080 |
| Front planet gear 3, inner | 35720-30100 | 35720-60080 |
| Front planet gear 3, outer | 35720-30100 | 35720-60080 |
| Front planetary carrier | 35720-30100 | 35720-60080 |
| Front propeller shaft | 37140-60370 | 37140-60520 |
| Front propeller shaft flange yoke, front | 37315-60050 | 37315-35070 |
| Front propeller shaft flange yoke, rear | 37315-60050 | 37315-35070 |
| Front seat cushion shield | right 71811-60130-B1 | left 71812-60150-B0, right 71811-60160-B0 |
| Front seat inner shields | left 71862-60090-B1, right 71861-60090-B1 | left 71862-60090-B1, right 71861-60090-B1 |
| Front seat outer belt | left 73220-60322-B0, right 73210-60451-B0 | left 73220-60323-B1, right 73210-60453-B1 |
| Front seat track covers | left 72124-60050-B1, right 72123-60060-B1 | no number |
| Front shock absorber | 48511-69585 | 48510-69127 |
| Front shock lower bolt | 90119-14093 | 90119-14093 |
| Front shock lower bush | 90903-89016 | 90903-89016 |
| Front speed sensor | left 89543-60010, right 89542-60040 | left 89543-60010, right 89542-60040 |
| Front stabilizer bar | 48811-60180 | 48811-60180 |
| Front stabilizer bar bracket | left 48824-60110, right 48824-60100 | left 48824-60110, right 48824-60100 |
| Front stabilizer link | 48820-60032 | 48820-60032 |
| Front turn signal socket | 90075-99106 | 90075-99106 |
| Front upper ball joint dust cover | 43324-69085 | 43324-69035 |
| Front upper ball joint nut and cotter pin | 90171-14010 | 90171-14010 |
| Front upper ball joint stud | left 48630-60010, right 48610-60030 | left 48630-60010, right 48610-60030 |
| Front upper suspension arm | left 48630-60010, right 48610-60030 | left 48630-60010, right 48610-60030 |
| Front washer motor | 85330-35070 | 85330-35070 |
| Front water bypass joint gaskets | 16341-50020 | 16341-50020 |
| Front wheel and tire | 42611-60182 | 42611-60540 |
| Front wheel center cap | 42603-60250 | 42603-60671 |
| Front wheelhouse shield, aft | left 53739-60041, right 53738-60051 | left 53739-60040, right 53738-60050 |
| Front wheelhouse shield, forward | left 53737-60070, right 53736-60081 | left 53737-60070, right 53736-60080 |
| Front wiper, driver | 85221-60210 | 85221-60210 |
| Front wiper, passenger | 85211-60200 | 85211-60200 |
| Fuel filler door | 77350-60061 | 77350-60061 |
| Fuel filter | 23300-50090 | 23300-50090 |
| Fuel lid release lever | 77051-30060-A0 | 77051-30060-B4 |
| Fuel main tube | 77251-60690 | 77251-60890 |
| Fuel pressure pulsation damper | 23270-50012 | 23270-50010 |
| Fuel pressure regulator | 23280-50050 | 23280-50050 |
| Fuel pump | 23221-66040 | 23220-50160 |
| Fuel pump filter | 23217-74021 | no number |
| Fuel pump gasket | 77169-33020 | 77169-33020 |
| Fuel pump hose | 23239-11010 | 23239-11010 |
| Fuel pump plate and sender gauge | 77024-60160 | 77024-60180 |
| Fuel return hose, to the frame | 23273-50020 | 23273-50050 |
| Fuel return pipe | 23803-50120 | 23803-50130 |
| Fuel return tube | 77255-60610 | 77255-6A060 |
| Fuel tank | 77001-60880 | 77001-60720 |
| Fuel tank protector | 77606-60120 | no number |
| Fuel tank vent assembly | 77018-60060 | no number |
| Fuel tank vent tube set plate | 77168-33050 | 77168-33050 |
| Fuse ABS No.2 40 A | 90982-08284 | 90982-08284 |
| Fuse ALT-S 7.5 A | 90080-82020 | 90982-09008 |
| Fuse DEFOG 20 A | 90080-82023 | 90982-09011 |
| Fuse DOME 10 A | 90080-82021 | 90982-09009 |
| Fuse FR FOG 15 A | 90080-82022 | 90982-09010 |
| Fuse HAZ-TRN 15 A | 90080-82022 | 90982-09010 |
| Fuse HEAD LH-LWR 10 A | 90080-82021 | 90982-09009 |
| Fuse HEAD LH-UPR 20 A | 90080-82023 | 90982-09011 |
| Fuse HEAD RH-LWR 10 A | 90080-82021 | 90982-09009 |
| Fuse HEAD RH-UPR 20 A | 90080-82023 | 90982-09011 |
| Fuse HORN 10 A | 90080-82021 | 90982-09009 |
| Fuse MIR HTR 15 A | 90080-82022 | 90982-09010 |
| Fuse PWR OUTLET 15 A | 90080-82022 | 90982-09010 |
| Fuse RR A/C 30 A | 90080-82024 | 90982-09013 |
| Fuse RR HTR 10 A | 90080-82021 | 90982-09009 |
| Fuse SEAT HTR 15 A | 90080-82022 | 90982-09010 |
| Fuse STARTER 30 A | 90982-08283 | 90982-08283 |
| Fuse STOP 15 A | 90080-82022 | 90982-09010 |
| Fuse TAIL 15 A | 90080-82022 | 90982-09010 |
| Fusible link block | 82620-60010 | 82620-60030 |
| Fusible link block cover | 82620-60010 | 82620-60030 |
| Hatch hinge | left 68820-95J02, right 68810-95J02 | left 68820-95J02, right 68810-95J02 |
| Hatch lower stopper | 67281-60030 | 67281-60030 |
| Hatch support (damper stay) | left 68960-69017, right 68950-69057 | left 68960-69017, right 68950-69057 |
| Hatch trim panel | 67935-60061-A1 | 67935-60061-B1 |
| Headlamp cover to hood seal | 53183-60071 | 53183-60071 |
| Headlight assembly | left 81050-60072, right 81010-60072 | left 81170-60B10, right 81130-60B20 |
| Headlight dimmer switch | 84140-33020 | 84140-33020 |
| Headlight filler | right 53903-60040 | left 53904-60010, right 53903-60080 |
| Heater inlet tee | 87248-60460 | 87248-60460 |
| Heater outlet tee | 87248-60460 | 87248-60460 |
| Heater radiator (heater core) | 87107-60350 | 87107-60351 |
| High and low clutch sleeve | 36235-60040 | 36235-60040 |
| High beam bulb (9005) | 90981-13046 | 90981-13046 |
| High mounted stop light | 81570-60062 | 81570-60062 |
| Hood cushion | 53382-60020 | 53382-60020 |
| Hood hinge | left 53420-60040, right 53410-60050 | left 53420-60040, right 53410-60050 |
| Hood hinge leaf | left 53420-60040, right 53410-60050 | left 53420-60040, right 53410-60050 |
| Hood inner panel | 53301-60510 | 53301-60510 |
| Hood insulator | 53341-60180 | 53341-60180 |
| Hood latch loop | 53301-60510 | 53301-60510 |
| Hood lock | 53510-60130 | 53510-60210 |
| Hood lock release lever | 53601-20060-C0 | 53601-20060-B6 |
| Hood lock support | 53209-60051 | 53209-60091 |
| Hood panel | 53301-60510 | 53301-60510 |
| Hood release cable | 53630-60060 | 53630-60110 |
| Hood support | left 53450-69026, right 53440-69026 | left 53450-69025, right 53440-69025 |
| Hood support rod | left 53450-69026, right 53440-69026 | left 53450-69025, right 53440-69025 |
| Hood to cowl top seal | 53383-60031 | 53383-60031 |
| Hood to radiator support seal | 53381-60041 | 53381-60041 |
| Horn relay | 86530-20070 | 82720-60081 |
| Ignition coils | 90919-02230 | 90919-02249 |
| Injector insulators | 23291-41010 | 23291-41010 |
| Inner rear view mirror | 87810-60140-B1 | 87810-60170-B1 |
| Input shaft and clutch drum | 35701-22050 | 35701-60080 |
| Instrument panel under cover No.1 | 55606-60010 | 55606-60050 |
| Intake manifold gasket | 17171-50020 | 17171-50030 |
| Intake valves, cylinder 1 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 2 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 3 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 4 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 5 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 6 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 7 | 13711-50060 | 13711-50060 |
| Intake valves, cylinder 8 | 13711-50060 | 13711-50060 |
| Jack storage cover | 64766-60052-B1 | 64766-60052-B1 |
| Knock sensor | 89615-22030 | 89615-20090 |
| Lock-up clutch piston | 32000-60120 | 32000-60280 |
| Low beam bulb (9006) | 90981-13047 | 90981-13047 |
| Lower No.1 panel | 55302-60031-B2 | 55302-60031-B2 |
| Lower arm pivot bolt, front | 90119-18004 | 90119-18004 |
| Lower arm pivot bolt, rear | 90119-18004 | 90119-18004 |
| Meter lens | 83852-6A840 | 83852-6D870 |
| Mode damper control link | 87150-60672 | no number |
| Moon roof switch | 84862-60021-B0 | no number |
| Muffler control valve | 17403-50151 | 17403-50151 |
| Muffler inner pipes and walls | 17403-50151 | 17403-50151 |
| No.1 oil pan | 12111-50092 | 12111-50092 |
| No.1 register | 55650-60120-B0 | 55650-60120-B0 |
| No.1 vehicle speed sensor | 83181-12020 | 83181-12020 |
| No.2 oil pan | 12102-50090 | 12102-50090 |
| Oil cooler O-ring | 90301-67004 | 90301-67004 |
| Oil cooler hose, block side | 15777-50030 | 15777-50030 |
| Oil cooler hose, lower | 16282-50040 | 16282-50040 |
| Oil cooler hose, upper | 16281-50030 | 16281-50030 |
| Oil cooler union bolt | 15695-50010 | 15695-50010 |
| Oil dipstick guide | 11452-50121 | 11452-50121 |
| Oil filler cap | 12180-50031 | 12180-50031 |
| Oil filler cap housing | 12185-50020 | 12185-50020 |
| Oil filler housing gasket | 12196-50010 | 12196-50010 |
| Oil filter | 90915-YZZD3 | 90915-YZZD3 |
| Oil filter bracket | 15609-50100 | 15609-50100 |
| Oil filter service cover | 51456-60060 | 51456-60060 |
| Oil pan baffle plate | 12121-50100 | 12121-50100 |
| Oil pan drain plug | 90341-12023 | 90341-12023 |
| Oil pressure sender | 83520-60051 | 83520-60050 |
| Oil pump | 15100-50050 | 15100-50040 |
| Oil pump O-ring | 96721-24025 | 96721-24025 |
| Oil pump body cover | 15115-50050 | 15100-50040 |
| Oil pump drive rotor | 15103-50020 | 15100-50040 |
| Oil pump driven rotor | 15103-50020 | 15100-50040 |
| Oil pump relief plug | 15100-50050 | 15133-17010 |
| Oil pump relief spring | 15132-62010 | 15132-46020 |
| Oil pump relief valve | 15131-03010 | 15131-46040 |
| Oil strainer | 15104-50160 | 15104-50160 |
| Oil strainer gasket | 15147-50011 | 15147-50011 |
| Outer rear view mirror | left 87940-60840-G0, right 87910-60801-C0 | left 87940-60A40, right 87910-60A40 |
| Parking brake bellcrank | left 47625-60022, right 47624-60022 | left 47625-60022, right 47624-60022 |
| Parking brake cable | left 46410-60711 | left 46410-60711, right 46420-60011 |
| Parking brake cable, front | 46410-60711 | 46410-60711 |
| Parking brake equalizer | 46341-35030 | 46341-35030 |
| Parking brake lever | 46210-60212-C0 | 46210-60212-C0 |
| Parking brake shoe lever | left 47612-60030, right 47611-60030 | left 47612-60030, right 47611-60030 |
| Parking brake shoe strut and adjuster | 47613-60020 | 47613-60020 |
| Parking brake shoes | left 46580-60050, right 46540-60050 | left 46580-60050, right 46540-60050 |
| Parking lock pawl | 35557-60020 | 35557-60040 |
| Pattern select switch (PWR, 2nd) | 84720-60120 | 84720-60120 |
| Pillar assist grip | 74610-60070-A1 | 74610-60070-B2 |
| Piston 1 | 13301-50040-03 | no number |
| Piston 3 | 13301-50040-03 | no number |
| Piston 5 | 13301-50040-03 | no number |
| Piston 7 | 13301-50040-03 | no number |
| Positive terminal cover | 82620-60010 | 82620-60030 |
| Power seat switch | left 84922-60100, right 84922-60090 | left 84922-60100, right 84922-60090 |
| Power seat switch knobs | right 84921-60051-B1 | left 84921-60061-B1, right 84921-60051-B1 |
| Power steering air control valve | 17630-16040 | 17630-16040 |
| Power steering flow control valve | 44320-60310 | no number |
| Power steering port O-ring | 44320-60310 | no number |
| Power steering pressure hose | 44410-60510 | 44410-60593 |
| Power steering pressure port union | 44320-60310 | no number |
| Power steering pump | 44320-60310 | 44310-60390 |
| Power steering pump cam ring | 44320-60310 | 44310-60390 |
| Power steering pump pulley | 44311-60090 | 44303-60010 |
| Power steering pump rear housing | 44320-60310 | 44310-60390 |
| Power steering pump rotor and vanes | 44320-60310 | 44303-60010 |
| Power steering pump shaft seal | 44320-60310 | no number |
| Power steering pump side plate | 44320-60310 | 44310-60390 |
| Power steering reservoir | 44360-60210 | 44360-60210 |
| Power steering reservoir cap | 44305-32040 | 44305-32020 |
| Power steering suction hose | 44348-60240 | 44348-60320 |
| Power steering suction port union | 44320-60310 | 44337-60140 |
| Power steering valve spring | 44320-60310 | no number |
| Quarter outside moulding | left 75652-60170-E1, right 75651-60180-E1 | left 75652-60170, right 75651-60180 |
| Quarter trim pocket No.1, right | 62594-60040-B1 | 62594-60050-B1 |
| Quarter trim pocket No.2, right | 62595-60030-B1 | 62595-60040-B1 |
| Quarter vent louver | left 62906-60050, right 62905-60050 | left 62906-60050, right 62905-60050 |
| Radiator | 16400-50360 | 16400-50290 |
| Radiator cap | 16401-67150 | 16401-67150 |
| Radiator drain cock | 16417-15210 | 16417-15210 |
| Radiator drain cock packing | 16418-15520 | 16418-15520 |
| Radiator grille emblem | 75311-60090 | 90975-02076 |
| Radiator hose, lower | 16572-50150 | 16572-50150 |
| Radiator hose, upper | 16571-50150 | 16571-50150 |
| Radiator lower body stay | 16582-50010 | 16582-50010 |
| Radiator lower bracket | 16585-61020 | 16585-61020 |
| Radiator lower collar | 16549-61010 | 16549-61010 |
| Radiator lower insulator | 16584-61020 | 16584-61020 |
| Radiator reserve tank | 16470-50100 | 16470-50100 |
| Radiator reserve tank grommet | 90480-25025 | 90480-25025 |
| Radiator support | right 53202-60062 | 53201-60180, left 53203-60092, right 53202-60062 |
| Radiator upper collar | 16549-50010 | 16549-50010 |
| Radiator upper insulator | 16584-66010 | 16584-66010 |
| Rear A/C duct and registers | 88570-60090-B0 | no number |
| Rear A/C pipe protector | 88688-6A130 | 88688-6A130 |
| Rear A/C side register | 88570-60090-B0 | 88570-60130-B0 |
| Rear No.1 seat armrest bushings | 90080-38034 | 90386-11015 |
| Rear No.1 seat hinge | left 71301-60020 | left 71301-60020, right 71301-60030 |
| Rear No.1 seat hook cover inner | 72615-60040-B1 | 72615-60040-B1 |
| Rear No.1 seat hook cover outer | 72615-60040-B1 | 72615-60040-B1 |
| Rear No.1 seat inner belt | left 73380-60170-B1, right 73380-60180-B1 | left 73380-60170-B1, right 73380-60180-B1 |
| Rear No.1 seat leg cover | right 71691-60020-B1 | left 71692-60020-B1, right 71691-60020-B1 |
| Rear No.1 seat lock cover | right 71696-60050-B1 | left 71695-60030-B1, right 71696-60050-B1 |
| Rear No.2 seat hook covers | 72918-60010-B1 | 72918-60010-B1 |
| Rear No.2 seat inner belt | 73580-60090-A1 | 73580-60090-B1 |
| Rear No.2 seat outer belt | right 73560-60121-B0 | no number |
| Rear No.2 seat outer leg | left 78920-60071, right 78910-60061 | left 78920-60071, right 78910-60061 |
| Rear No.2 seat release handle | 74610-17020-A1 | 74610-17020-B2 |
| Rear No.2 seat stopper strap | 78960-60070-B1 | 78960-60070-B1 |
| Rear air mix damper | 87110-60221 | 87110-60221 |
| Rear axle brake tube | left 47325-60180, right 47324-60240 | left 47325-60252, right 47324-60322 |
| Rear axle housing | 42110-60731 | 42110-60731 |
| Rear brake backing plate | left 46504-60060, right 46503-60100 | left 46504-60060, right 46503-60100 |
| Rear brake bleeder cap | 31478-30010 | 31478-30010 |
| Rear brake caliper | left 47750-60101, right 47730-60101 | left 47750-60101, right 47730-60101 |
| Rear brake disc | 42431-60281 | 42431-60281 |
| Rear brake pads | 04466-60070 | 04466-60070 |
| Rear brake piston | 47731-60070 | 47731-60070 |
| Rear bump stopper | 48306-60140 | 48306-60140 |
| Rear bumper cover | 52159-6A914 | 52159-60907 |
| Rear bumper reinforcement | 52171-60010 | no number |
| Rear caliper hose | left 90947-02F26, right 90947-02F25 | left 90947-02A10, right 90947-02A09 |
| Rear caliper sliding pins | 47715-60010 | 47715-60010 |
| Rear caliper torque plate | right 47721-60031 | 47721-60031 |
| Rear console cup holder | 58803-60012-B1 | 58803-60012-B1 |
| Rear cooler drain hose No.1 | 88539-60080 | 88539-60080 |
| Rear cooler floor tubes | 88710-60860 | 88710-60860 |
| Rear crankshaft oil seal | 90311-95013 | 90311-95012 |
| Rear crossmember | 51290-60010 | 51290-60010 |
| Rear differential drain plug | 90341-18040 | 90341-18040 |
| Rear differential filler plug | 90341-A0002 | 90341-18006 |
| Rear differential spider | 41371-36011 | 41371-36011 |
| Rear door belt moulding | left 75740-60041, right 75730-60041 | left 75740-60041, right 75730-60041 |
| Rear door check | left 68640-60050, right 68630-60051 | left 68640-60081, right 68630-60091 |
| Rear door check bracket | left 68640-60050, right 68630-60051 | left 68640-60081, right 68630-60091 |
| Rear door check guide | left 68640-60050, right 68630-60051 | left 68640-60081, right 68630-60091 |
| Rear door courtesy lamp | left 81310-33010, right 81230-33010 | left 81310-33010, right 81230-33010 |
| Rear door courtesy switch | 84231-60070 | 84231-60070 |
| Rear door glass channel | left 69906-60040, right 69905-60050 | left 69906-60040, right 69905-60050 |
| Rear door hinge leaf, lower | left 68780-60031, right 68770-60031 | left 68780-60031, right 68770-60031 |
| Rear door hinge leaf, upper | left 68760-60071, right 68750-60071 | left 68760-60071, right 68750-60071 |
| Rear door hinge, lower | left 68780-60031, right 68770-60031 | left 68780-60031, right 68770-60031 |
| Rear door hinge, upper | left 68760-60071, right 68750-60071 | left 68760-60071, right 68750-60071 |
| Rear door inside handle | left 69206-30150-B2, right 69205-30150-B2 | left 69206-60110-B0, right 69205-60110-B0 |
| Rear door latch cables | left 69060-60062, right 69050-60062 | left 69060-60062, right 69050-60062 |
| Rear door lock | left 69060-60062, right 69050-60062 | left 69060-60062, right 69050-60062 |
| Rear door lock striker | 69410-20110 | 69410-20110 |
| Rear door opening trim (seal) | left 62332-60031-B0, right 62331-60031-B0 | left 62332-60071-B1, right 62331-60071-B1 |
| Rear door outside handle | left 69240-60081-A0, right 69230-60081-A0 | left 69240-60081, right 69230-60081 |
| Rear door panel | right 67003-60290 | left 67004-60400, right 67003-60400 |
| Rear door scuff plate | left 67918-60141-B0, right 67917-60151-B0 | left 67918-60141-B0, right 67917-60151-B0 |
| Rear door service hole cover | left 67842-60040, right 67841-60090 | left 67842-60040, right 67841-60090 |
| Rear door weatherstrip | left 67872-60070, right 67871-60070 | left 67872-60080, right 67871-60080 |
| Rear door window regulator | left 69804-60060, right 69803-60060 | left 69804-60060, right 69803-60060 |
| Rear evaporator | 88501-60150 | 88501-60150 |
| Rear evaporator pipes | 88710-60850 | 88710-60850 |
| Rear follow spring | 48313-60010 | 48313-60050 |
| Rear heater inlet cover | 87110-60221 | no number |
| Rear heater radiator | 87107-35040 | 87107-35040 |
| Rear heater unit case | 87110-60221 | 87110-60221 |
| Rear hub nuts | 90942-01103 | 90942-01103 |
| Rear lateral control rod | 48740-60080 | 48740-60080 |
| Rear lower control arm | 48720-60040 | 48720-60040 |
| Rear mud guard | left 76626-60150, right 76625-60150 | left 76626-60150, right 76625-60150 |
| Rear oil seal retainer | 11381-50021 | 11381-50021 |
| Rear oil seal retainer O-ring | 96721-24025 | 96721-24025 |
| Rear pad shims and support plates | 04946-60031 | 04946-60031 |
| Rear power outlet | 85530-60010 | 85530-60010 |
| Rear propeller shaft | 37110-6A610 | 37110-6A650 |
| Rear propeller shaft flange yoke, front | 37315-35060 | 37315-35060 |
| Rear propeller shaft flange yoke, rear | 37315-35060 | 37315-35060 |
| Rear reflex reflector | left 81920-60051, right 81910-60111 | left 81920-60050, right 81910-60110 |
| Rear room lamp bulb | 90981-14004 | 90981-14004 |
| Rear seat lock striker | left 78904-60090, right 78903-60090 | no number |
| Rear shock absorber | 48531-69835 | 48530-69145 |
| Rear shock lower bush | 90385-19010 | 90385-19010 |
| Rear speed sensor | left 89546-60030, right 89545-60030 | left 89546-60030, right 89545-60030 |
| Rear spring insulator | 48257-60020 | 48257-60020 |
| Rear stabilizer bar | 48805-60060 | 48805-60090 |
| Rear stabilizer bar bracket | 48824-06020 | 48824-26210 |
| Rear stabilizer link bracket | left 48826-60010, right 48825-60050 | left 48826-60010, right 48825-60050 |
| Rear turn signal bulb (7440) | 90981-13043 | 90981-13043 |
| Rear upper control arm | left 48710-60080, right 48710-60070 | left 48710-60080, right 48710-60070 |
| Rear washer hose, hatch | 90099-33080 | 90099-33080 |
| Rear washer nozzle | 85391-60060 | 85391-60090 |
| Rear water bypass joint gaskets | 16341-50020 | 16341-50020 |
| Rear wheel and tire | 42611-60182 | 42611-60540 |
| Rear wheel center cap | 42603-60250 | 42603-60671 |
| Rear wiper | 85241-60070 | 85241-60070 |
| Rear wiper motor and link | 85080-60170 | 85080-60170 |
| Remote control mirror switch | 84870-60030 | 84870-60030 |
| Roof drip moulding clips | 75562-60020 | 75562-60020 |
| Seat belt lap anchor cover | 73233-33010-B5 | 73233-33010-B6 |
| Seat belt shoulder cover | 73135-22020-B3 | 73135-60030-B0 |
| Seat heater switch | left 84751-60100, right 84751-60090 | left 84751-60100, right 84751-60090 |
| Shift lock control ECU | 85933-60070 | 85933-60080 |
| Side step | left 51782-60141, right 51781-60171 | no number |
| Sliding roof cable guide casing | 63221-60030 | no number |
| Sliding roof drain hose, front | right 63249-60122 | left 63249-60152, right 63249-60122 |
| Sliding roof drive cable | left 63224-60030, right 63223-60030 | no number |
| Sliding roof glass | 63201-60063 | 63201-60063 |
| Sliding roof guide rail stopper | 63239-60010 | no number |
| Sliding roof panel stopper | 63239-60010 | 63239-60010 |
| Sliding roof side garnish | left 63218-60040, right 63217-60040 | left 63218-60040, right 63217-60040 |
| Sliding roof wind deflector | 63209-60031 | no number |
| Solar sensor | 88625-47031 | 88625-47031 |
| Spare tire | 42611-60182 | 42611-60540 |
| Spare tire carrier | 51900-60194 | 51900-60194 |
| Spark plugs | 90080-91180 | 90919-01210 |
| Starter armature | 28160-75120 | 28160-75120 |
| Starter brush holder | 28140-54380 | 28140-54380 |
| Starter drive housing | 28110-50070 | no number |
| Starter end cover | 28100-50070-84 | no number |
| Starter idler gear | 28100-50070-84 | no number |
| Starter magnetic switch | 28150-50071 | 28150-50110 |
| Starter motor | 28100-50070-84 | 28100-50101 |
| Starter pinion | 28011-50060 | 28011-50100 |
| Steering column | 45250-6A691 | no number |
| Steering control valve | 44250-60050 | 44200-60100 |
| Steering control valve housing | 44250-60050 | 44200-60100 |
| Steering gear | 44250-60050 | 44200-60100 |
| Steering gear bushings | 44250-60050 | 44200-60100 |
| Steering intermediate shaft | 45203-60090 | 45203-60090 |
| Steering knuckle | left 43202-60020, right 43201-60020 | left 43202-60020, right 43201-60020 |
| Steering knuckle arm | left 45612-60120, right 45611-60120 | left 45612-60120, right 45611-60120 |
| Steering knuckle bush | 90381-35001 | 90381-35001 |
| Steering knuckle needle bearing | 90364-33011 | 90364-33011 |
| Steering knuckle oil seal | 90316-72001 | 90316-72001 |
| Steering lock and ignition switch | 84450-12200 | 84450-12200 |
| Steering lower joint cross | 45203-60090 | 45203-60090 |
| Steering rack | 44250-60050 | 44200-60100 |
| Steering rack boot | 45535-60010 | 45535-60010 |
| Steering rack end | 45503-69015 | 45503-69025 |
| Steering rack guide | 44250-60050 | 44200-60100 |
| Steering shaft lower joint | 45203-60090 | 45203-60090 |
| Steering sliding yoke | 45219-60080 | 45219-60080 |
| Steering telescopic motor | 89232-60022 | 89232-60021 |
| Steering tilt motor | 89231-60022 | 89231-60021 |
| Steering turn pressure tubes | 44250-60050 | 44200-60100 |
| Steering upper intermediate shaft | 45220-60110 | 45220-60110 |
| Steering upper joint cross | 45220-60110 | 45220-60110 |
| Steering wheel lower cover No.3 | 45187-50030-C0 | 45187-58010-B0 |
| Steering wheel nut | 90179-12071 | 90179-12071 |
| Steering wheel pad screw | 45188-60010 | 45188-60010 |
| Stop light switch | 84340-06010 | 84340-47020 |
| Tail gate hinge | left 66120-60010, right 66110-60020 | left 66120-60010, right 66110-60020 |
| Tail gate inside handle | 69212-60030 | 69212-60030-C0 |
| Tail gate lock | left 69390-60040, right 69380-60040 | left 69390-60040, right 69380-60040 |
| Tail gate lock cable | left 69390-60040, right 69380-60040 | left 69390-60040, right 69380-60040 |
| Tail gate lock control | 69690-60030 | 69690-60030 |
| Tail gate lower torsion bar | 68870-60010 | 68870-60010 |
| Tail gate panel | 65061-60231 | 65061-60231 |
| Tail gate stay | right 65706-60021 | 65706-60021 |
| Tail gate trim panel | 64780-60261-A0 | 64780-60250-B0 |
| Thermostat | 90916-03100 | 90916-03100 |
| Thermostat gasket | 16346-50010 | 16346-50010 |
| Throttle body | 22030-50142 | 22030-50200 |
| Throttle body gasket | 22271-50042 | 22271-50050 |
| Throttle body water hose, joint | 16261-50090 | 16261-50140 |
| Throttle body water hose, pipe | 16295-50060 | 16295-50110 |
| Throttle valve | 22030-50142 | 22030-50200 |
| Tie rod end | left 45047-69100, right 45046-69195 | left 45047-69115, right 45046-69205 |
| Tilt and telescopic switch | 89235-50070 | 89235-60010 |
| Timing belt | 13568-09070 | 13568-09070 |
| Timing belt cover No.1 | 11302-50040 | 11302-50040 |
| Timing belt cover No.2 | 11303-50030 | 11303-50030 |
| Timing belt cover No.3 | left 11308-AC010, right 11304-50020 | left 11308-50030, right 11304-50020 |
| Timing belt idler No.1 | 13505-0F010 | 13505-50030 |
| Timing belt idler No.2 | 13503-0F010 | 13503-50011 |
| Timing belt tensioner | 13540-50030 | 13540-50030 |
| Torque converter | 32000-60120 | 32000-60280 |
| Torque converter setting bolts | 90080-11739 | no number |
| Torque converter stator | 32000-60120 | 32000-60280 |
| Torque converter turbine | 32000-60120 | 32000-60280 |
| Torsion bar adjusting bolt | 90101-18010 | 90101-18010 |
| Torsion bar adjusting seat | 48173-60010 | 48173-60010 |
| Torsion bar anchor arm | left 48108-60010, right 48107-60010 | left 48108-60010, right 48107-60010 |
| Torsion bar anchor bracket | 48680-60010 | 48680-60010 |
| Torsion bar anchor bracket bolt | 90119-16005 | 90119-16005 |
| Torsion bar anchor bushing | 48177-60010 | 48177-60010 |
| Torsion bar anchor swivel | 48169-60010 | 48169-60010 |
| Torsion bar spring | left 48162-60030, right 48161-60030 | left 48162-60040, right 48161-60040 |
| Torsion bar torque arm | left 48167-60020, right 48167-60010 | left 48167-60020, right 48167-60010 |
| Torsion bar torque arm bolt | 90105-16061 | 90105-16061 |
| Torsion bar torque arm nuts | 94130-01601 | 94130-01601 |
| Transfer case (HF2A) | 36130-6A221 | 36130-6A490 |
| Transfer case cover | 36122-36010 | 36122-36010 |
| Transfer drain plug | 90341-18057 | 90341-18057 |
| Transfer filler plug | 90341-A0002 | 90341-18006 |
| Transfer front extension housing | 36105-60010 | 36105-60010 |
| Transfer front output shaft | 36209-60020 | 36209-60020 |
| Transfer high gear | 36203-60100 | 36203-60100 |
| Transfer idler clutch sleeve | 36235-60050 | 36235-60050 |
| Transfer idler gear | 36221-60140 | 36221-60140 |
| Transfer idler low gear | 36224-60020 | 36224-60020 |
| Transfer input shaft and gear | 36212-60120 | 36212-60120 |
| Transfer low gear | 36242-60170 | 36242-60170 |
| Transfer oil pump cover | 36182-60011 | 36182-60011 |
| Transfer oil pump plate | 36183-60012 | 36183-60012 |
| Transfer oil pump relief plug | 90341-18039 | 90341-18039 |
| Transfer oil strainer | 36187-60010 | 36187-60010 |
| Transfer rear extension housing | 36109-60061 | 36109-60061 |
| Transfer shift fork No.1 | 36311-60120 | 36311-60120 |
| Transfer shift fork No.2 | 36312-60050 | 36312-60050 |
| Transfer shift lever | 36360-60640 | 36360-60730 |
| Transfer shift lever knob | 36303-60240-C0 | 36303-60240-C0 |
| Transfer shift lever rod | 36308-60240 | 36308-60270 |
| Transfer speedometer driven gear | 33403-69305 | 33403-19595 |
| Transmission crossmember | 51204-60150 | 51204-60150 |
| Transmission inner wire | 82125-60310 | 82125-35150 |
| Transmission input shaft | 35701-22050 | 35701-60080 |
| Transmission oil cooler | 32910-60130 | 32910-60130 |
| Transmission oil cooler hose, from radiator | 32943-60210 | 32943-60210 |
| Transmission oil cooler hose, return | 32942-60290 | 32942-60290 |
| Transmission oil cooler pipe bracket | 32906-60150 | 32906-60150 |
| Transmission oil cooler tube union O-rings | 90301-11006 | 90301-11006 |
| Transmission oil pan | 35106-60110 | 35106-60180 |
| Transmission oil pan magnets | 35394-08010 | 35394-30011 |
| Transmission oil strainer | 35330-60030 | 35330-60050 |
| Transmission pump seal rings | 35617-30020 | 35617-60020 |
| Transmission pump stator shaft | 35370-50010 | 35370-50030 |
| Transmission solenoid plug (E1) | 82125-60310 | 82125-35150 |
| Unlock warning switch | 84052-33040 | 84052-33040 |
| Upper steering column cover | 45286-60340-B1 | 45286-60340-B1 |
| V-bank cover | 11209-50080 | 11209-50210 |
| V-bank cover bracket No.1 | 11254-50030 | 11254-50060 |
| V-bank cover bracket No.2 | 11256-50020 | 11256-50050 |
| V-bank cover bracket No.3 | 11257-50020 | 11257-50070 |
| V8 emblem | 75445-60010 | 75445-60010 |
| Valve springs, exhaust 1 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 2 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 3 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 4 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 5 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 6 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 7 | 90501-29059 | 90501-29059 |
| Valve springs, exhaust 8 | 90501-29059 | 90501-29059 |
| Valve springs, intake 1 | 90501-29059 | 90501-29059 |
| Valve springs, intake 2 | 90501-29059 | 90501-29059 |
| Valve springs, intake 3 | 90501-29059 | 90501-29059 |
| Valve springs, intake 4 | 90501-29059 | 90501-29059 |
| Valve springs, intake 5 | 90501-29059 | 90501-29059 |
| Valve springs, intake 6 | 90501-29059 | 90501-29059 |
| Valve springs, intake 7 | 90501-29059 | 90501-29059 |
| Valve springs, intake 8 | 90501-29059 | 90501-29059 |
| Vehicle jack | 09111-60084 | 09111-60084 |
| Ventilation hose | 12261-50050 | 12261-50070 |
| Visor holder | 74348-50020-A1 | 74348-50020-A1 |
| Washer jar bolts | 90119-06818 | 90119-06818 |
| Washer jar cap | 85316-42011 | 85386-60070 |
| Washer jar filler | 85301-60070 | 85301-60070 |
| Washer jar protector | 85336-60280 | 85336-60280 |
| Washer nozzles | 85382-60050 | 85382-60050 |
| Washer wiring (W1) | 85327-60100 | 85327-60100 |
| Water bypass joint, front | 16355-50080 | 16355-50110 |
| Water bypass joint, rear | 16356-50120 | 16356-50130 |
| Water bypass pipe | 16206-50120 | 16206-50170 |
| Water inlet | 16321-0F010 | 16321-50020 |
| Water inlet housing | 16032-50110 | 16032-50110 |
| Water inlet housing O-ring | 96761-35035 | 96761-35035 |
| Water pump | 16100-09201 | 16100-09201 |
| Water pump gasket | 16271-0F010 | 16271-50010 |
| Water pump rotor | 16100-09201 | 16100-09201 |
| Windshield | 56111-60292-8N | 56111-60292-8N |
| Windshield washer hose, hood | 90099-33080 | 90099-33080 |
| Windshield washer hose, supply | 90099-33080 | no number |
| Windshield washer jar | 85325-60100 | 85325-60140 |
| Windshield wiper link | 85150-60240 | 85150-60240 |
| Wiper and washer switch | 84652-60840 | 84652-35522 |

## Not settled yet

- No repair step or torque was compared with the 1999 repair manual (RM661U). Where a note says that a part has the same number in both years, that does not prove the torque.
- No circuit, pin or wire color was compared with the 1999 wiring diagram (EWD353U). The 1999 fuse map comes from the owner's manual, which gives the order of the fuses and names no relay and no wire.
- The 3D model shows the 1999 wheels, grille, lamps, front bumper, radio, air conditioning controls, instrument cluster, steering wheel and shift gate as estimates from Toyota's photos and from the drawings in the owner's manual. Nobody measured a 1999 truck. The numbers on the speedometer and on the tachometer are those of the 2006 meter. The engine, the transmission and the parts under the truck are still drawn as the 2006 parts.
- The transmission and transfer codes (A343F, HF2A) come from owner guides, not from a Toyota document.
- Whether the 1999 transmission has a dipstick is not confirmed in a Toyota book.
- The refrigerant amounts of a 1999 come from an aftermarket guide, not from Toyota. The battery size and the OBD protocol are not confirmed.
- That a 1999 has no cranking hold comes from its owner's manual, which says to hold the key at START and names no hold. No 1999 wiring diagram was read for it.
- What turns on the electric cooling fan of a 1999, its size and its exact place are not confirmed. A 2006 book also warns of an electric cooling fan, but its drawing and its fuse list show none.
- This manual does not have the way to read the air conditioning fault codes on a 1999 panel with dials.
- The place of the charcoal canister on a 1999 is not confirmed. An owner guide says only that Toyota moved it for 2003. The place of the fuel filter comes from owner reports.
- Which owner's manual covers a 1999 truck built after April 1999 is not known.

## Where the 1999 facts come from

- [Toyota 1999 Land Cruiser owner's manual, OM60850U](https://assets.sipb.toyota.com/publications/en/om-s/OM60850U/pdf/OM60850U_edited.pdf)
- Toyota 1999 Land Cruiser owner's manual for trucks built through September 1998, OM60811U
- [Toyota 2000 Land Cruiser owner's manual, OM60866U](https://assets.sipb.toyota.com/publications/en/om-s/OM60866U/pdf/OM60866U_edited.pdf)
- [Toyota 2006 Land Cruiser owner's manual, OM60B63U](https://assets.sipb.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U_edited.pdf)
- [Toyota 1999 scheduled maintenance guide](https://assets.sipb.toyota.com/publications/en/omms-s/99ALLMS_MS0001/pdf/1999%20Toyota%20SMG.pdf)
- Toyota 1999 Land Cruiser brochure, PT9-011 (9/98), 00617-99LAN
- Toyota 1999 Land Cruiser repair manual, RM661U1 and RM661U2 (not read for this edition)
- Toyota 1999 Land Cruiser wiring diagram, EWD353U (not read for this edition)
- Toyota 1999 New Car Features, NCF160U (not read for this edition)
- [Toyota press release for the 2003 model, August 2002](https://www.theautochannel.com/news/2002/08/16/145840.html)
- Toyota 2000 Land Cruiser brochure, specifications (axle ratio 4.30)
- Toyota 2003 Land Cruiser specification sheet (axle ratio 4.10)
- [Toyota pressroom, Land Cruiser history](https://pressroom.toyota.com/after-seven-decades-toyotas-legendary-land-cruiser-keeps-rolling-along/)
- [NHTSA recall search](https://www.nhtsa.gov/recalls)
- [NHTSA VIN decoder](https://vpic.nhtsa.dot.gov/decoder/)
- [Index of Toyota service bulletins for the 1999 Land Cruiser](https://m.carcomplaints.com/Toyota/Land_Cruiser/1999/tsbs/)
- [Slee Off Road, 100 Series guide (owner source)](https://www.sleeoffroad.com/newbie/newbieUZJ100.htm)
- [IH8MUD, drivetrain difference between 1999 and 2000 (owner reports)](https://forum.ih8mud.com/threads/drivetrain-difference-between-99-and-00-100-series.812361/)
- [IH8MUD, brakes write-up (owner reports)](https://forum.ih8mud.com/threads/brakes-overdue-write-up.1230968/)
- [IH8MUD, 2UZ throttle body with a cable (owner reports)](https://forum.ih8mud.com/threads/2uz-hybrid-throttle-body-to-full-cable.1232485/)
- Toyota 2006 Land Cruiser scheduled maintenance guide
- [Toyota dealer parts catalog, 1999 and 2006 Land Cruiser pages, seen on 2027-01-01](https://www.toyotapartsdeal.com/)
- [Four Seasons refrigerant capacity guide, page 151 (aftermarket source)](https://www.4s.com/media/9782/fourseasonscapacityguide_22.pdf)
- [IH8MUD, fuel filter of the 100 Series (owner reports)](https://forum.ih8mud.com/threads/how-to-fuel-filter-100-series.965608/)
- [IH8MUD forum, no transmission dipstick (owner source)](https://forum.ih8mud.com/threads/no-transmission-dipstick.713949/)
- [Toyota Newsroom, photos of the 1998 to 2002 Land Cruiser](https://pressroom.toyota.com/album/1998-2002-toyota-land-cruiser/)
- [Toyota Parts Center Online, with the vehicle set to the 1999 Land Cruiser](https://autoparts.toyota.com/)

Can you confirm a value for a 1999 truck? Open an issue on GitHub. Give the value and its source: the book, the page and the year.
