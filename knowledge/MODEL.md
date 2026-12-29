# Using the 2006 Land Cruiser model

Run **Open manual.cmd** in the project folder. It opens a local page. Leave the console open until you finish. The viewer includes its own Three.js files. The source links in these notes require a connection.

## Identify the truck first

This model represents a U.S. left-hand-drive 2006 UZJ100 with the 4.7 L VVT-i 2UZ-FE, A750F, a two-speed transfer case and AHC. The model assumes a 2005 production date. That selects the **before January 2006** diagrams for the front seats, belt reminder and restraints. It does not identify an October or November 2005 parts split. Check the driver's door certification label, VIN, installed equipment and connector keys before ordering or disconnecting anything.

The model shows factory navigation, a roof rack, running boards, side airbags and curtains. These illustrate the equipment in a comparable U.S. truck. The actual navigation and side-airbag options are unconfirmed. Compare the center stack, RSCA OFF switch, airbag labels and build data. The wiring index covers more configurations than the one drawn in 3D.

## Find an area

Press **Browse** and choose **Areas of the truck**, or type the name of the area in the search box. Click **Whole truck** in the breadcrumbs to clear a cutaway. The toolbar on the picture has the work light. The fuse map and the pin locator are in the **Wiring** tabs, in the search and in the area **Fuses, computers and wiring**. A local URL ending in `?view=columnplugs`, `?pin=A14` or `?fuse=45` goes directly to the corresponding area, connector or fuse.

| What to look for | Views to try | What the model shows |
|---|---|---|
| Instrument panel and controls | `cabin`, `gauges`, `stack`, `shifters`, `leftcontrols` | U.S. scales, wood and leather trim, navigation and climate controls, range selector, transfer lever and AHC switches |
| Footwell and column | `footwell`, `pedal`, `column`, `columnplugs`, `dlc3` | Pedal and position sensor as one service assembly, A14, column covers, switches and D7 |
| Front seats and doors | `row1`, `seatL`, `seatsocket`, `driver`, `latch`, `doorfront`, `doorrear` | Cushions, controls, tracks, seat leads, switches, regulator arms, glass channels and latch cables |
| Cabin roof and cargo | `overhead`, `vents`, `roofwire`, `cargo`, `seatfold`, `stowed`, `seatlegs`, `jack` | Overhead console, rear A/C, floor locks, folding rear seats, retaining straps and jack storage |
| Back doors and lights | `gateopen`, `liftgate`, `hatchlock`, `lowergate`, `taillamp` | Split gate, latch and cables, harness breaks, rear wiper and lamp sockets |
| Harnesses and junctions | `harness`, `floor`, `dlc`, `ecmwire`, `stackplugs`, `eb`, `dashblocks` | Trunks, branches and couplers at the floor, doors, dash, roof, engine and gearbox |
| Power and protection | `mainfuses`, `auxfuses`, `leftfuses`, `rightfuses`, `leftrelays` | Main junction block, auxiliary box, cowl blocks and relays |
| Tire pressure and restraints | `tpselect`, `tpws`, `tpvalve`, `restraints`, `srscenter` | Glove compartment selector, mirror antennas, transmitters and optional SRS locations. Identification only |
| Engine compartment | `bay`, `battery`, `coils`, `plugs`, `timing`, `idlers`, `hyd`, `ahcpump` | Ignition, cam drive, brake booster, reservoir, hydraulic pump and connectors |
| Lamps, washer and wipers | `lamps`, `sockets`, `wash`, `washerplug`, `washroute`, `wipers`, `horns` | Front bulbs, dual pumps, common lead, washer tubes and linkage |
| Transmission and transfer | `atf`, `atlevel`, `atpan`, `atfilter`, `atsols`, `atswitch`, `hf2`, `hfcontrols` | Refill on the driver side, separate drain and overflow, strainer, valve body, selector shaft, range switch and center-lock actuator |
| Underside | `under`, `shields`, `oilports`, `oilfilter`, `drain`, `oilpan`, `pickup`, `fueltank`, `spare` | Under covers and access plates, sump, filter, pickup, tank bands, fuel lines and spare carrier |

## How to read the geometry

**Location and function.** This is an illustrated service locator. Toyota's component drawings establish part identities, order and relative locations. Photo comparisons inform the shapes, materials and orientation. Dimensions, bend radii, hidden brackets, small hardware, hose lengths, battery size, exact clip locations and moving clearances remain estimates unless separately dimensioned in a cited source. Do not fabricate from the model or select lift points, fasteners or tool access by scale. Parts may be grouped for selection. Count the fasteners in the applicable service procedure.

**Wiring.** Cable trunks represent looms. Colored circuit lines show selected connections, with estimated paths where a routing plate lacks detail. Flexible branches do not simulate strain or travel. Use the labeled terminal face in the pin finder for cavity positions. A rear terminal view in a diagnostic chart may be mirrored. Match the physical key, latch, code and variant first. Empty illustrated positions do not mean a wire is installed. Identifiers are case-sensitive, including the distinction between `ID3` and `Id3`. SRS connectors are location references only. Do not probe an airbag or pretensioner circuit.

**Motion and disassembly.** The belt, doors, seats and suspension illustrate how components relate. The belt pitch animation is not a timing procedure. The model's Remove action suggests access and visibility. It does not depressurize systems, support the vehicle, discharge the airbag reserve, protect setting data, recover refrigerant or control installation order. Use the applicable repair and safety instructions before touching the truck.

## Source register

The reference truck is a [2006 U.S. AHC and navigation example, lot 74073](https://bringatrailer.com/listing/2006-toyota-land-cruiser-37/). Its photos provided comparisons for switches, seats, dash, rear trim, lamps and engine bay. Equipment combinations are in the [U.S. 2006 brochure](https://cdn.dealereprocess.org/cdn/brochures/toyota/2006-landcruiser.pdf), pp. 4 to 5. Printed page numbers below refer to [Toyota OM60B63U](https://assets.sia.toyota.com/publications/en/om-s/OM60B63U/pdf/OM60B63U.pdf). The cited factory service documents are from the 2006 U.S. RM0010U collection hosted by a third party. Toyota's [Technical Information System](https://techinfo.toyota.com/) is the place to check current revisions and superseding bulletins.

### Interior and doors

- OM60B63U pp. 2 to 6, 44 to 48 and 198. Compare pedal assembly (RM000001961000X), column parts (RM000001BYC002X), light switch (RM000001A40000X), climate control (RM0000018T4000X) and amplifier terminals (RM0000018NR000X). The display arrangement represents the navigation model. The accelerator sensor is integral to the pedal.
- See the local RM0010U Vehicle Interior front-seat plates for production **before** January 2006. Compare second row LH (RM000001A8N000X), second row RH (RM000001A8S000X), third row (RM000001BSE000X), seat locks and legs (RM000001BSF000X) and headlining (RM000001CM3000X). The alternate cargo poses approximate the rear stop and stowed positions.
- Front door (RM0000018PC000X), rear door (RM0000018PG000X), back door (RM000001BLG000X), back door support (RM0000018Q7000X) and [IH8MUD's actuator discussion](https://forum.ih8mud.com/threads/door-lock-actuator-replacement.237827/). The crossed front regulator and single rear lift arm differ. The upper hatch opens first. The striker and number plate stay on the lower gate.
- SRS locations (RM000000XF8008X), curtain (RM000001BGX001X), center sensor (RM000001BH1002X), front sensors (RM000001BH5001X), pillar sensors (RM000001BH9001X), rear sensors (RM000001BHD001X), driver position sensor (RM000001CDJ001X) and Toyota precautions (RM000001BCS001X). The early driver sensor is S17. Later occupant-classification wiring does not describe the illustrated truck.

### Electrical layout

The local wiring collection is named **EM0010U** on disk. The overall and relay PDFs in that collection print **EM0011U**, consistent with the RM foreword (RM0000010EW00GX). Keep the original folder name for file references. System and routing sheets are identified by their own filenames.

- Under `ewd/contents`, compare the engine, instrument panel and body routing drawings with the circuit and connector figures. In particular use `BodyL-P1`, `BodyL-P2`, `BodyL-W1` and `SRS-BE` for the roof, early restraint and door branches. The navigation version uses BH1 and BH2 at the upper back door. Select the correct variant in the diagram before comparing a plug.
- Relay section F includes EJB pp. 22 to 23, CJB-LH pp. 28 to 32, CJB-RH pp. 40 to 45, junction blocks 4 to 7 pp. 52, 56, 60 and 64, and box 8 p. 68. Compare OM60B63U pp. 345 to 347. Position 3 is shown for AHC per AHCS and EJB on this equipped truck despite the owner's table calling it unused. Empty positions can vary with equipment.
- Tire-pressure locations (RM0000018KY000X), registration (RM0000018LG000X), valve (RM000001BJ9000X) and ECU (RM000001BJB000X). OM60B63U p. 149 excludes the spare. Toyota NCF275U p. 115, the five-ID registration routine and [2006 Techstream observations on IH8MUD](https://forum.ih8mud.com/threads/another-tpms-thread-sorry.1323935/) support five sensors. This model includes one in the spare. Check the actual IDs, wheels and selected set. Wheel and tire basis is OM60B63U p. 344.
- OM60B63U pp. 334 to 336, wiper locations (RM000001906000X), front linkage (RM000001A02000X), front motor (RM000001BA1000X), rear motor (RM0000019VY000X), horns (RM0000013O6002X), FWW and RWW. The common three-way W1 lead feeds two two-way motors. Compare the [front](https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/windshield_washer.html) and [rear](https://www.toyotapartsdeal.com/parts-list/2006-toyota-land_cruiser/electrical/rear_washer.html) catalog drawings. An [earlier LX example](https://forum.ih8mud.com/threads/rear-wiper-fluid.1121844/) is useful for orientation only.

### Engine and underside

- Mass airflow meter (RM0000017FF001X), valve train (RM000000SMC004X), timing drive (RM000000SLB004X), water pump (RM000000V27003X) and [IH8MUD's V8 belt photos](https://forum.ih8mud.com/threads/2uz-fe-4-7-liter-v8-timing-belt-replacement.1251775/). The two idlers differ. The visible belt uses 211 pitches at 8 mm, 34 mm wide. Its solved path and roller centers are modeling choices using [belt dimensions](https://www.jikiu.jp/catalogue/557455), [Aisin cross-reference](https://aisinlatinamerica.com/uploads/6on370gk_TKT-001_04-29-09_V2.0_NORTH_AMERICA.pdf), [pivot roller](https://www.kmotorshop.com/en/article-detail/view/366834/tensioner-pulley-timing-belt-fe26894-febi-bilstein-13505-0f010-13505-50022-13505-50030) and [fixed roller](https://www.kmotorshop.com/en/article-detail/view/366835/deflection-pulley-guide-pulley-timing-belt-fe26895-febi-bilstein-13503-0f010-13503-50010-13503-50011) data. Use the Toyota marks and installation sequence for service.
- Brake booster installation (RM0000019ZA000X), solenoids (RM000001A5H000X) and motor circuit (RM000001A6O000X) distinguish A37 to A40 and M4. The AHC hydraulic unit and its electrical connections are separate from the brake system.
- Transmission case (RM0000013EY002X), switch (RM0000013CS002X), internal harness (RM0000013C0002X), valve body (RM0000013CL002X), solenoid plate (RM0000013FF003X) and fluid adjustment (RM0000013BU004X). The manual lever and fill plug are on the left and the switch on the right. See [refill access](https://forum.ih8mud.com/threads/lazy-man-ws-atf-filler.905640/) and [2006 pan and plug photos](https://forum.ih8mud.com/threads/2006-transmission-fluid-service.986727/). Compare transfer unit (RM0000018CV000X), rear housing (RM0000018DC000X) and [IH8MUD center-lock actuator photos](https://forum.ih8mud.com/threads/center-lock-actuator.1349817/).
- Oil filter access (RM000000VF2002X), filter service (RM000000PXT002X), under covers and pump (RM000000PXQ002X), lower pan (RM000000SJW002X) and fuel tank (RM0000018Y9000X). Main cover counts differ between Toyota chapters. The illustration follows the pump plate. Check installed hardware, especially replacement guards. See [small access panels](https://forum.ih8mud.com/threads/replacement-part-for-oil-filter-cover-oil-drain-plug-cover.957029/), [factory guard photos](https://forum.ih8mud.com/threads/skid-plate-bolt-size-the-big-one-in-the-middle.1342230/) and [No. 2 under cover](https://forum.ih8mud.com/threads/part-number-needed-plastic-guard-mounts-under-driver-and-passenger-seats-found-51420-60010-cover-engine-under-no-2.1223506/).

No comparison photo, copied factory plate or complete manual is embedded in the 3D viewer. The model, reference notes and pin layouts use independently drawn geometry and extracted identifiers.

## Model review notes

Use the current viewer to inspect the battery fusible link assembly, rear cooler valve, door lock receiver, transmission and engine wiring. In the cabin, R8 is the overhead rear air conditioning control. Compare EM0011U BodyL-P2, AC-REA sheets 6 to 8 and OM60B63U page 198. For the front passenger airbag brace, consult the cited Toyota dashboard and airbag procedures. The frequently quoted forum torque for these two fasteners conflicts with both factory procedures.

The driveline model shows the converter, front pump, transfer pipes and separate drive plate joints. The gearbox transition angle and internal running clearances are illustrative. For the 2006-specific source register and review outstanding items, see [the repair index](OPEN-POINTS.md) and [parts table](parts.csv). Use [Wiring](WIRING.md) for cable routing limitations.

## Checks on the delivered model

- All 2,124 selectable parts carry identifiers. The shape-source tags identify 1,797 estimates, 297 traced shapes, 15 Toyota references and 15 other published references. See [the 107 reference points](../model/measured_points.csv) for coordinates and tolerances. An exact fastener specification does not guarantee an exact shape.
- All 942 tested joints remained connected. Height and articulation samples retained some existing intersections, including at the rear lower arm and axle housing. Do not infer suspension travel limits from this model.
- The fit check reduced intersecting pairs from 1,339 to 691. Of these, 44 were estimated at 4 mm or more, including 12 at 12 mm or more. These include simplified seals, stacked trim, upholstery, body panels and lamp housings. See [each pair and location](../model/clashes.csv). The values estimate mesh overlap and do not measure actual interference on the vehicle.
- Browser files are split into two compressed GLBs. For a general 3D editor use [the full GLB](../model/land_cruiser_100_2006_us.glb) or [Blender model](../model/land_cruiser_100_2006_us.blend). The interactive functions are in the viewer.
