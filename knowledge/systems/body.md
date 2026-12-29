# Body and door locks

The body ECU reads the door switches and controls the latches. The wireless receiver is behind the left rear trim. Choose a circuit in Wiring for connector views and test points.

> Park in P, apply the parking brake and keep the engine off. Keep a spare key outside. Keep fingers clear of the latches. Leave restraint and airbag wiring alone.

## Where the values come from

Sources and limits
Toyota RM0010U, power door lock and wireless control. EM0011U, DLC, WDLC and interior light diagrams. See the cited articles in the repair. Switch locations and harness bends are estimates.

## Operation

**Switches**  
P12 is the driver master switch. The passenger lock rocker D20 is separate from the window switch. D18 and D19 detect key operation at the cylinders.

**Latches**  
Each door latch has an electric actuator. Compare a single unresponsive door with the other three before tracing a shared feed.

**Door inputs**  
The instrument reads the rear doors together. Open each one separately with the opposite door shut.

**Receiver**  
Find D27 at the left rear pillar. Toyota’s test table and power diagram disagree on the supply. Do not apply voltage or use a guessed threshold.

## Checks, limits and tables



## Repairs

For a U.S. 2006 model built in 2005. Confirm the equipment, build date and VIN. Read the cited Toyota procedure and diagrams before starting. [Open issues](../OPEN-POINTS.md) · [Fastener notes](../TORQUE.md)

### Check door and hatch inputs

**A · 2006 U.S. Toyota reference**

RM0010U · Power door lock control · DTC check and Data List

Requires a Toyota-compatible tester with body ECU access. The two rear doors share a readout.

> Park in P, apply the parking brake and keep the engine off. Keep a spare key outside. Keep fingers clear of the latches. Leave restraint and airbag wiring alone.

DTC check §1 and Data List §1

1. With the ignition OFF, connect a Toyota-compatible tester at DLC3. Toyota specifies the intelligent tester with CAN VIM. Turn the ignition ON and record body codes before clearing anything. · RM0000018AR000X Step 1 · read codes
2. Open the door courtesy Data List. Watch D DOR CTY SW for the driver and P DOR CTY SW for the passenger. With the other doors shut, open and close each front door. Its input should read ON when open and OFF when shut. · RM0000018AV000X Step 1 · front courtesy switches
3. Close both rear doors. Rr DOR CTY SW should be OFF. Open only the left rear door and check for ON. Shut it, confirm OFF and repeat on the right. Use the scan reading because Toyota’s rear switch bench table conflicts with the wiring diagram. · RM0000018AV000X Step 1 · shared rear input
4. Monitor LUGG COURTSY SW. Expect ON with the back door open and OFF with it securely latched. Record the results, switch the ignition OFF and disconnect the tester. For an incorrect state, trace that input in Wiring before replacing a latch. · RM0000018AV000X Step 1 · luggage compartment

#### Scope and references

Compared the four Data List labels and states with the door-lock and lighting diagrams. The rear switch continuity table conflicts with the one-terminal layout. Use scan data.

- RM0000018AR000X · Power Door Lock Control System • DTC Check / Clear
- RM0000018AV000X · Power Door Lock Control System • Data List / Active Test
- RM000001AFU000X · Rear Door Courtesy Switch • ON-Vehicle Inspection
- RM0000018AH000X · Power Door Lock Control System • B1222
- RM0000017AL001X · Wireless Door Lock Control System • B1242
- RM000001DOH000X · Door Control Receiver • ON-Vehicle Inspection
- EW-DLC · EM0011U • Power door lock control
- EW-WDLC · EM0011U • Wireless door lock control
- EW-IL · EM0011U • Interior light, sheets 3, 4 and 6
- [MUD-rx06](<https://forum.ih8mud.com/threads/wireless-door-lock-ecu-location-resolved.1131817/>) · IH8MUD • Left rear pillar receiver installed, D27 housing and stamped foot

## Symptoms

### Door shown open when closed

1. Check each door separately in the Data List.
2. Follow the affected courtesy input in Wiring. The rear doors share one signal.

### Key works, remote does not

1. Compare both transmitters away from radio interference.
2. Check for B1242 and review the receiver circuit before replacing parts.

## Trouble codes

- **B1222** · Driver door lock switch circuit. Check P12 and the driver key switch. See Wiring for the input paths.
- **B1242** · Wireless door lock tuner circuit. Check the D27 signal path. The supply test is unresolved. Follow the Toyota diagnostic chart.

## Circuits in EM0011U

See the [wiring guide](../WIRING.md) for connector views, color changes, production variants and conflicting checks.

### Key cylinders and door lock switches

B1222 concerns the driver switch circuit. Check D18, P12 and their wiring. The passenger door has a separate rocker D20 and a cylinder switch D19. The lower tailgate has switch B3. Start with the doors closed to match the displayed harnesses. Isolate power before unplugging. Measure continuity only on disconnected parts. Use the switch side of the correct housing. EM0011U DLC 1 to 2, 5 to 6, PW 1 to 3, GP 1 and 3 to 4. RM0010U RM0000018AH000X, RM0000019PF000X, RM0000018AG000X, RM000001A0M000X and RM000001F1I000X.

From | signal | color | through | to

- Fuses, left side panel ECU-IG1-10A | SIG | B-W | 2I-1 | Master switch P12-20
- Fuses, right side panel P/W-FL-20A | BDR | L | 3E-1 > 2E-42 > 2I-7 | Master switch P12-10
- Fuses, left side panel 2I-2 | CPUB | L-W | direct | Master switch P12-9
- Body control unit B7-24 | MPX1 | B | IC2-11 | Master switch P12-7
- Master switch P12-2 | GND | W-B | 2I-8 | Ground IF IF
- Master switch P12-4 | KL | L-W | direct | Driver key D18-2
- Master switch P12-14 | KUL | G-B | direct | Driver key D18-1 | DLC sheet 2 identifies P12-3 as KEYE. RM0000018AG000X prints KEYE (P12-13) on the KUL row and SGND on 13 elsewhere. Use the isolated switch check in RM0000019PF000X §1. Never bridge 13 to ground.
- Master switch P12-3 | KEYE | W-B | direct | Driver key D18-3 | W-B joins the common door ground, including P12-2 and the cylinder switch. See GP sheet 1.
- Driver key D18-3 | KEYE | W-B | 2I-8 | Ground IF IF
- Fuses, left side panel 2Q-9 | L1 | SB → G-W | 3Q-35 > 3I-7 | RH lock switch D20-3 | Changes after 3I-7 → G-W | L1 at the internal body ECU contact. DLC sheet 5 connects this path to the separate passenger lock rocker D20.
- Fuses, left side panel 2Q-10 | UL1 | SB → G-O | 3Q-41 > 3J-13 | RH lock switch D20-1 | Changes after 3J-13 → G-O | UL1 from the internal body ECU contact to the passenger lock rocker. RM0000018AG000X §2 uses driver wording. See DLC sheet 5.
- Fuses, right side panel GAUGE2-10A | LAMP | L | 3I-1 | RH lock switch D20-4
- RH lock switch D20-2 | E | W-B | 3I-9 | Ground II II
- Fuses, left side panel 2Q-11 | L2 | SB → L-W | 3Q-30 > 3I-8 | Passenger key D19-2 | Changes after 3I-8 → L-W | L2 branches to D19 via the right cowl block and to B3 via 2K-29. The driver cylinder D18 leads to the master switch instead.
- Body control unit B7-22 | UL2 | G-B | 3E-40 > 3J-14 | Passenger key D19-1 | D19-1 is UNLOCK per DLC sheet 6. The UL2 condition in RM0000018AG000X §2 says LOCK. Check the actual switch and circuit. This view does not assign a UL2 pass voltage.
- Passenger key D19-3 | E | W-B | 3I-9 | Ground II II
- Fuses, left side panel 2K-29 | L2 | L-W | BQ2-1 | Tailgate key B3-2
- Body control unit B7-22 | UL2 | G-B → SB → G-B | 3E-40 > 3Q-42 > 2Q-12 > 2K-24 > BQ2-2 | Tailgate key B3-3 | Changes after 3Q-42 → SB, 2K-24 → G-B | Shared with passenger key switch D19. G-B changes to SB between 3Q-42 and 2Q-12. G-B continues to the tailgate.
- Tailgate key B3-1 | E | W-B | BQ2-10 | Ground BM BM

Measure at | condition | correct value

- B1222 | Driver lock circuit | Record codes and compare live data with each switch released and operated. Check the switch and wiring for a stuck input.
- P12 master switch | Unplugged switch, RM0000019PF000X §1 | 3 to 4 closed at LOCK, 3 to 14 closed at UNLOCK. Both open at rest.
- D20 passenger rocker | Unplugged switch, same article §2 | 2 to 3 closed at LOCK, 2 to 1 closed at UNLOCK. Both open at rest.
- D18 and D19 cylinder switches | DLC sheets 2 and 6, switches isolated | Terminal 3 is common. Terminal 2 is LOCK and 1 is UNLOCK. B3 has a different pinout.
- P12 supply | Meter on connected switch to P12-2, RM0000018AG000X §1 | P12-9 and P12-10 each 10 to 14 V. P12-20 also 10 to 14 V with ignition ON.
- Conflicting labels | Check the individual KL, KUL and UL2 rows | DLC shows KEYE on P12-3, SGND on P12-13 and D19-1 for unlock. Keep those distinctions when reading the terminal table.

### Door lock motors and latch feedback

Lock wiring follows the doors and hatch in their closed positions on the factory navigation layout. The front latches use separate short leads through BS1 and BT1. The driver motor uses ACTD. Both rear doors and the hatch share LSR. Check the 25 A DOOR fuse and ECU feeds before isolating a load. Leave airbag wiring alone. EM0011U DLC 3 to 5, GP 1, 3 to 4, BodyL-W1. RM0010U RM000001A0K000X, RM000001A0L000X, RM0000019OM000X, RM0000019OQ000X and RM0000019OU000X.

From | signal | color | through | to

- Fuses, left side panel 2I-3 | ACT+ | V | BS1-3 | LF latch D21-2
- Body control unit B7-10 | ACTD | L-B | IC2-13 > BS1-2 | LF latch D21-3 | The driver motor return uses ACTD, a dedicated L-B path. BS1-2 goes to motor terminal 3. BS1-8 has the same color and a different function.
- Master switch P12-16 | LSWD | L-B | BS1-8 | LF latch D21-4 | LSWD senses the latch through BS1-8. The ON/OFF voltage labels in RM0000018AG000X §1 conflict with the closure to ground at unlock shown by DLC sheet 5 and RM0000019OM000X §1. Use the isolated switch check.
- LF latch D21-1 | E | W-B | BS1-4 > 2I-8 | Ground IF IF
- Fuses, left side panel 2G-11 | ACT+ | V | 3E-39 > 3I-3 > BT1-3 | RF latch D22-2
- Fuses, left side panel 2G-3 | ACT− | L-B | 3E-42 > 3I-5 > BT1-2 | RF latch D22-3
- Body control unit B7-30 | LSWP | L-O | IY2-4 > BT1-8 | RF latch D22-4
- RF latch D22-1 | E | W-B | BT1-4 > 3I-9 | Ground II II
- Fuses, left side panel 2K-38 | ACT+ | V | BA3-8 | LR latch D23-2
- Fuses, left side panel 2K-42 | ACT− | L-B | BA3-9 | LR latch D23-3
- Fuses, left side panel 2K-25 | LSR | GR-L | BA4-13 | LR latch D23-4
- LR latch D23-1 | E | W-B | BA4-14 > J22-E | Ground BM BM
- Fuses, left side panel 2G-11 | ACT+ | V | 3E-39 > 3K-5 > BC3-8 | RR latch D24-2
- Fuses, left side panel 2G-3 | ACT− | L-B | 3E-42 > 3K-34 > BC3-9 | RR latch D24-3
- Fuses, left side panel 2K-25 | LSR | GR-L | BD4-9 > BL5-2 > BC4-13 | RR latch D24-4 | The GR-L right rear detection lead crosses the rear floor from BD4 to BL5. Both rear doors and the hatch report on LSR.
- RR latch D24-1 | E | W-B | BC4-14 | Ground BK BK
- Fuses, left side panel 2K-38 | ACT+ | V | BP3-2 > BH2-5 | Hatch actuator B4-2
- Fuses, left side panel 2K-42 | ACT− | L-B | BP3-1 > BH2-6 | Hatch actuator B4-3
- Fuses, left side panel 2K-25 | LSR | GR-L | BP3-7 > BH1-3 | Hatch actuator B4-4
- Hatch actuator B4-1 | E | W-B | BH2-3 > BP3-6 | Ground BM BM

Measure at | condition | correct value

- D21 to D24 and B4, pins 1 to 4 | Each latch disconnected, measure between 1 and 4 with mechanism at UNLOCK | Continuity. Repeat at LOCK and expect no continuity.
- Terminals 2 and 3 | Motor pair. Use the inspection for the disconnected latch | Keep test power off the vehicle harness. See the applicable lock inspection §2 for bench procedure and §3 for overload protection.
- BS1 driver harness | Two L-B leads | Pin 2 goes to D21-3 on the motor. Pin 8 goes to D21-4 on the detection switch.
- LSR | Rear latch detection | A closed contact at either rear door or B4 can pull the common line low. Check each latch separately.
- Dash block labels | DLC sheet 4 | ACT+ 23, ACT− 24 and LSR 5 are internal connections. Use the numbered cowl block outlets shown on the route.

### Door opening and key reminder inputs

D14 to D17 sense opening at the body. B2 is the upper hatch switch. RM000001AFU000X lists continuity in both switch positions across two pins, but D16 and D17 are single-terminal switches in EM0011U. Use the data list instead. Check the live data one opening at a time and close it again before testing the next. Trace positions assume closed doors and hatch. Keep the steering wheel centered. Avoid all airbag leads. EM0011U DLC 1 and 4 to 6, IL 4, GP 1 and 4. RM0010U RM0000018AG000X, RM0000018AV000X, RM00000184T000X and RM000001CHQ000X.

From | signal | color | through | to

- Body control unit B8-23 | DCTY | R-Y | 2E-8 > 2K-10 | LF opening D14-1
- Body control unit B8-24 | PCTY | R-B | 3E-15 > 3K-26 | RF opening D15-1
- Body control unit B8-11 | RLCY | R-L | ID4-15 | LR opening D16-1
- Body control unit B8-12 | RRCY | R-G | IV4-7 | RR opening D17-1
- Body control unit B8-7 | BCTY | R-L | ID4-16 > J22-C > BP4-11 > BH1-5 | Hatch switch B2-2 | Hatch courtesy input with navigation. D27 uses BP4-3 and BP4-8, separate from BP4-11 on this route.
- Hatch switch B2-1 | E | W-B | BH2-3 > BP3-6 | Ground BM BM
- Body control unit B9-14 | KSW | R-B | 3E-18 > 3E-23 | Key reminder U1-2
- Key reminder U1-1 | E | W-B | 3P-3 > 3P-1 > 2E-18 | Ground IF IF | The W-B route passes through the right cowl block 3P, then crosses to the left block at 2E-18 and grounds at IF. See GP sheet 1.

Measure at | condition | correct value

- D14 to D17 | Data list with switches connected. Open and close one door at a time. | D DOR CTY SW and P DOR CTY SW identify the front doors. Rr DOR CTY SW reads ON if either rear door is open. Close both before rechecking. See RM0000018AV000X.
- B8-23, 24, 11, 12 | Connected body ECU, to GND1 (4) or GND2 (16) per RM0000018AG000X §2 | Below 1 V with the corresponding door open. The order is left front, right front, left rear, right rear.
- B2 | Upper hatch | The switch uses BP4-11 and a separate W-B return via BP3-6. B4 is the actuator and unlock detector.
- U1 terminals 1 to 2 | Isolated switch with pin pressed / released | Below 1 Ω / 10 kΩ or more. On the vehicle the key activates this switch independently of door position. RM00000184T000X §1.

### Wireless door lock receiver

B1242 indicates a receiver data line short to ground. D27 is at the left rear pillar. The tire pressure receiver is behind the glove box. Check all remotes and the ordinary door switches. Keep body data and receiver measurements separate. D27-5 supply and B8-3 wire color conflict in Toyota documents. See the selected leads. EM0011U WDLC 6, IL 1 and 4, GP 4. RM0010U RM000001DOH000X, RM000001BHZ000X, RM0000017AL001X and RM00000189U000X.

From | signal | color | through | to

- Fuses, right side panel DOME-10A | +B | SB → L-Y | 3Q-17 > 2Q-79 > 2K-9 > BP4-1 | Lock receiver D27-5 | Changes after 2K-9 → L-Y | Source conflict. RM000001DOH000X §2(c) prints 4.6 to 5.4 V unplugged. EM0011U WDLC sheet 6 shows the battery feed before the DOME relay contact, no regulator. Confirm vehicle, connector and Toyota service data. Do not jumper this line or judge a receiver by that number.
- Body control unit B8-4 | RDA | L | ID4-17 > BP4-8 | Lock receiver D27-2 | B1242 concerns RDA shorted to ground. The two ends have different published idle voltage limits. Keep the location and test state with the reading.
- Body control unit B8-3 | PRG | V | ID4-18 > BP4-3 | Lock receiver D27-3 | PRG is V on WDLC sheet 6 and IL sheet 4. RM000001BHZ000X lists both V and R-B for B8-3 and gives no voltage threshold. Do not apply test power.
- Lock receiver D27-1 | E | W-B | BP4-9 > J22-E | Ground BM BM | The return is W-B through BP4-9 and junction J22 group E. GP sheet 4 identifies ground BM.

Measure at | condition | correct value

- D27-1 | Power isolated, receiver disconnected, harness side to body | Continuity. See RM000001DOH000X §2(b).
- D27-2 RDA | Receiver connected, ignition OFF, all doors and hatch closed | 10 to 14 V to body with no button pressed. Pulses when the remote is pressed. See RM000001DOH000X §2(e).
- B8-4 RDA | Body ECU connected, ignition OFF, all doors and hatch closed. Use the specified reference for each state. | Button released, 11 to 14 V to GND1 (4). Button pressed, pulses to GND2 (16). See RM000001BHZ000X §1.
- B1242 | Ignition OFF, power isolated, receiver and body ECU disconnected | The RDA lead must have no continuity to ground. Follow RM0000017AL001X §2 with only the ECU reconnected before assigning a cause.
- D27-5 and B8-3 | Resolve conflicting data before testing | Do not inject power or use those entries as pass or fail limits.
