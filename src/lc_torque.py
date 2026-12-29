"""Fasteners and torques (N.m) that were read on a Toyota page. A part that is not listed has no torque on file, and none is guessed.
RM1071U: 2004 US repair manual, SS = service specifications (engine before VVT-i). RM1165U: VVT-i engine. RM630E, RM616E, RM793E, RM970E, RM1072E: manuals for other markets, for what the US pages do not have. The 2006 US repair manual is RM0010U. Where available, its component sheets and installation text take precedence."""
T = {
 'Timing belt cover No.3': ('bolts and nut', '7.5', 'RM630E EM-14'), 'Timing belt cover No.2': ('2 bolts', '16', 'RM630E EM-14'), 'Timing belt cover No.1': ('4 bolts', '', 'RM630E EM-15'),
 'Drive belt idler pulley': ('1 bolt', '37', 'RM630E CO-3'), 'Crankshaft pulley': ('1 bolt', '245', 'RM630E EM-14'), 'Camshaft bearing caps': ('22 bolts per head. See the illustrated sequence', '16, except 21 and 22 at 7.5', 'RM0010U RM000000SMR003X'), 'Air injection control driver': ('1 bolt', '7.5', 'T-SB-0230-12'),
 'Fan bracket': ('2 bolts, 2 nuts', '16 and 32, see the page', 'RM630E EM-14'), 'Timing belt tensioner': ('2 bolts', '26', 'RM630E EM-14'), 'Timing belt idler': ('1 bolt each', '34.5', 'RM630E EM-15'),
 'Alternator': ('bolt and nut', '39', 'RM630E EM-15'), 'Drive belt tensioner': ('1 bolt, 2 nuts', '', 'RM630E EM-15'), 'Water pump': ('5 bolts, 2 stud bolts, 1 nut', 'bolts 21, stud bolts and nut 18', 'RM630E CO-4'),
 'Water inlet housing': ('2 bolts, 76 and 22 mm long', '18', 'RM630E CO-8'), 'Water inlet': ('3 nuts', '19', 'RM630E CO-9'), 'Engine drain cock': ('plug', '12.7', 'RM630E CO-2'), 'Cylinder head': ('bolts', '32, then 90 degrees, then 90 degrees', 'RM630E EM-31'), 'Ignition coils': ('1 bolt each', '7.5', 'RM630E IG'),
 'Throttle body': ('2 bolts, 2 nuts, new gasket', '18', 'RM630E FI-42'), 'V-bank cover': ('2 bolts, 2 cap nuts', '', 'RM630E FI-42'), 'Intake air connector': ('2 bolts, clamp', '', 'RM630E FI-42'),
 'Brake master cylinder and booster': ('4 nuts, pin and clip', '15', 'RM793E BR-25'), 'Brake booster accumulator': ('thread, with a new O-ring', '54', 'RM793E BR-26'), 'Master cylinder pressure sensor': ('thread', '81', 'RM793E BR-26'), 'Brake fluid reservoir': ('2 set screws', '1.7', 'RM793E BR-26'),
 'Rear door window regulator': ('4 bolts', '8.0', 'RM970E BO-15'), 'Rear door hinge, upper': ('2 bolts, 2 nuts', '26 and 23, see the page', 'RM970E BO-15'), 'Rear door hinge, lower': ('4 bolts', '26 and 23, see the page', 'RM970E BO-15'),
 'Rear door outside handle': ('2 bolts', '5.0', 'RM970E BO-15'), 'Rear door lock': ('3 screws', '5.0', 'RM970E BO-15'),
 'Front bumper reinforcement': ('8 bolts', '58', 'RM970E BO-2'), 'Front bumper cover': ('bolts, nuts, screws and clips', '3.0, 4.9 and 8.5, see the page', 'RM970E BO-2'), 'Radiator grille': ('3 screws and clips', '', 'RM970E BO-2'),
 'Rear bumper cover': ('bolts, nuts, screws and clips', '20 and 4.9, see the page', 'RM970E BO-4'),
 'Front seat cushion': ('4 bolts', '21', 'RM970E BO-99'), 'Front seat adjuster': ('4 bolts to the floor', '42', 'RM970E BO-99'), 'Front seat back': ('4 bolts to the adjuster', '43', 'RM970E BO-99'), 'Front seat inner belt': ('1 bolt', '42', 'RM970E BO-99'),
 'Rear No.1 seat back': ('bolts at the reclining adjusters', '41', 'RM970E BO-191'), 'Rear No.1 seat inner belt': ('1 bolt each', '41', 'RM970E BO-191'),
 'Rear No.2 seat back': ('bolts at the reclining adjusters', '41', 'RM793E BO-58'), 'Rear No.2 seat leg': ('bolts', '37 and 18, see the page', 'RM793E BO-58'),
 'Front seat outer belt': ('adjustable anchor: 2 bolts', '42', 'RM970E BO-91'), 'Instrument panel': ('bolts, and 2 airbag bolts', 'airbag bolts 20', 'RM970E BO-76'), 'Front passenger airbag': ('bolts and nuts', '6.0', 'RM970E BO-77'),
 'Steering wheel': ('1 nut', '50', 'RM793E SR'), 'Steering wheel pad (airbag)': ('2 Torx screws', '8.8', 'RM793E SR'), 'Steering column': ('4 nuts', '24.5', 'RM1072E SR-17'), 'Steering intermediate shaft': ('2 pinch bolts', '34', 'RM1072E SR-3'),
 # height control: 1998 on manuals for other markets
 'AHC globe, front': ('threads into the actuator, new O-ring and backup ring', '90 (65 with the special tool)', 'RM616E SA-339'), 'AHC globe, rear': ('threads into the actuator, new O-ring and backup ring', '90 (65 with the special tool)', 'RM616E SA-339'),
 'AHC damping actuator, front': ('1 nut, 2 bolts', '29', 'RM616E SA-339'), 'AHC damping actuator, rear': ('1 nut, 2 bolts', '29', 'RM616E SA-339'), 'AHC bleeder plug, front': ('bleeder plug', '8.3', 'RM616E SA-339'), 'AHC bleeder plug, rear': ('bleeder plug', '8.3', 'RM616E SA-339'),
 'AHC actuator cover, front': ('2 bolts', '28', 'RM616E SA-340'), 'AHC actuator cover, rear': ('2 bolts', '28', 'RM616E SA-340'), 'AHC bleeder plug, accumulator': ('bleeder plug', '6.9', 'RM616E SA-331'),
 'AHC height control accumulator': ('1 nut, 3 bolts', '29', 'RM616E'), 'AHC control valve assembly': ('3 nuts', '5.5', 'RM616E SA-327'), 'AHC pump and motor': ('cushion nuts and bolt', '5.5', 'RM793E SA-3'), 'AHC pump bracket': ('bolts and nuts', '18', 'RM793E SA-3'),
 'AHC fluid pressure sensor': ('thread', '44', 'RM793E SA-5'), 'AHC fluid temperature sensor': ('thread', '22', 'RM793E SA-5'), 'AHC fluid reservoir': ('2 bolts', '6.9', 'RM793E SA-5'), 'AHC height sensor, front': ('2 bolts, 1 link nut', 'bolts 28, link nut 5.6', 'RM616E SA-344'), 'AHC height sensor, rear': ('2 bolts, 1 link nut', 'bolts 28, link nut 5.6', 'RM616E SA-344'),
 'AHC line, front': ('flare nut each end', '15', 'RM616E SA-327, SA-339'), 'AHC line, rear': ('flare nut each end', '15', 'RM616E SA-327, SA-339'), 'AHC pressure hose, front': ('flare nut at the actuator, 2 bolts at the shock absorber', 'flare nut 44, bolts 18', 'RM616E SA-112, SA-339'), 'AHC pressure hose, rear': ('flare nut at the actuator, 2 bolts at the shock absorber', 'flare nut 44, bolts 18', 'RM616E SA-275, SA-339'),
 'AHC line, attenuator to accumulator': ('flare nut each end', 'accumulator end 30', 'RM616E'), 'AHC line, accumulator to control valve': ('flare nut each end', '15', 'RM616E SA-327'), 'AHC line, pump to attenuator': ('flare nut each end', 'pump end 15', 'RM793E SA-3'),
 'Front shock absorber': ('nut above, nut and bolt below', 'top 68, bottom 135', 'RM616E SA-112'), 'Rear shock absorber': ('nut above, bolt below', 'top 68, bottom 98', 'RM616E SA-275'),
}
T.update({
 'Front lower suspension arm': ('2 pivot bolts, ball joint nut with cotter pin', 'pivots 230, ball joint 159', 'RM616E SA-134'), 'Front upper suspension arm': ('2 camber adjusting cams with nuts, ball joint nut with cotter pin', 'cams 98, ball joint 110', 'RM616E SA-129'),
 'Torsion bar torque arm': ('2 bolts and nuts', '225', 'RM616E SA-125, SA-134'), 'Front stabilizer bar bracket': ('2 bolts', '18', 'RM616E SA-151'), 'Front stabilizer link': ('nut above, bolt below', 'nut 25, bolt 52', 'RM616E SA-151'),
 'Steering knuckle': ('2 ball joint nuts with cotter pins', 'upper 110, lower 159', 'RM616E SA-33'), 'Steering knuckle arm': ('2 bolts, precoated', '147', 'RM616E SA-33, SA-48'), 'Tie rod end': ('castle nut with cotter pin, lock nut', 'castle nut 72, lock nut 55', 'RM970E SR-51, 52'), 'Steering rack end': ('thread, with a new claw washer', '132', 'RM970E SR-52'), 'Steering gear bolts': ('2 bolts and nuts', '120', 'RM970E SR-51'), 'Steering control valve housing': ('2 bolts', '18', 'RM970E SR-53'), 'Steering turn pressure tubes': ('4 flare nuts', '24.5', 'RM970E SR-53'), 'Steering rack guide': ('spring cap and lock nut', 'cap 25, lock nut 70', 'RM970E SR-53'), 'Power steering pump': ('3 bolts', '17', 'RM970E SR-32'), 'Power steering pump pulley': ('1 nut', '43', 'RM616E SR'), 'Power steering flow control valve': ('pressure port union', '69', 'RM970E SR-33'), 'Power steering pressure hose': ('union bolt at the pump, bolt at the gear', 'pump 50, gear 42', 'RM970E SR-32, 51'), 'Power steering return hose': ('clip and flare nut', 'gear 44', 'RM970E SR-51'), 'Steering shaft lower joint': ('1 pinch bolt', '34', 'RM1072E SR-3'), 'Steering sliding yoke': ('2 pinch bolts', '34', 'RM1072E SR-3'), 'Steering column hole cover': ('4 bolts', '13', 'RM1072E SR-17'),
 'Steering gear': ('2 bolts and nuts', '120', 'RM970E SR-51'), 'Front brake caliper': ('2 bolts', '123', 'RM616E SA-20'), 'Front brake disc': ('5 bolts to the hub', '74', 'RM616E SA-20'), 'Front axle hub': ('lock nut, 6 flange nuts', 'lock nut 64, flange nuts 33', 'RM616E SA-20'),
 'Rear upper control arm': ('bolt and nut at each end', '150', 'RM616E SA-294'), 'Rear lower control arm': ('bolt and nut at each end', '150', 'RM616E SA-294'), 'Rear lateral control rod': ('bolt and nut at the frame, bolt at the axle', 'frame 150, axle 149', 'RM616E SA-287'),
 'Rear stabilizer bar bracket': ('2 bolts', '18', 'RM616E SA-300'), 'Rear stabilizer link': ('nut above, bolt and nut below', 'above 15, below 26', 'RM616E SA-300'), 'Rear stabilizer link bracket': ('2 bolts', '18', 'RM616E SA-300'), 'Rear follow spring': ('1 bolt', '28', 'RM616E SA-275'),
 'Front propeller shaft': ('4 bolts and nuts at each end', '80', 'RM616E PR-2'), 'Rear propeller shaft': ('4 bolts and nuts at each end', '106', 'RM616E PR-2')})
BR = ('15', 'RM793E BR-25'); T.update({n: ('flare nut at each end', *BR) for n in ('Brake tube, front left', 'Brake tube, front right', 'Brake tube, rear left', 'Brake tube, rear right', 'Rear axle brake tube')})
T.update({'Front brake flexible hose': ('union bolt at the caliper', '30', 'RM616E BR-37'), 'Rear caliper hose': ('union bolt at the caliper', '30', 'RM616E BR-51'), 'Rear brake flexible hose': ('flare nuts', *BR), 'Rear brake caliper': ('2 bolts to the sliding pins', '26', 'RM616E BR-51'), 'Rear caliper torque plate': ('2 bolts to the axle', '103', 'RM793E BR-1'),
 'Front drive flange': ('6 nuts with cone washers', '33', 'RM616E BR-37'), 'Parking brake bellcrank': ('bracket bolts, and lock nut of the stopper bolt', 'bolts 13, lock nut 5.4', 'RM793E BR-1'),
 'Front speed sensor': ('sensor bolt, and harness clamp bolts', 'sensor 8.0, clamps 13', 'RM616E BR-88'), 'Rear speed sensor': ('sensor bolt, and harness clamp bolt', 'sensor 8.0, clamp 13', 'RM616E BR-91'), 'Skid control ECU': ('2 nuts', '5.0', 'RM793E BR-25')})
D_, X_ = 'RM970E AT', 'RM616E'
T.update({'Automatic transmission (A750F)': ('10 bolts to the engine', '6 bolts 71, 4 bolts 37', D_), 'Torque converter': ('6 bolts to the drive plate', '48', D_), 'Transmission oil pan': ('20 bolts, new gasket', '4.4', D_), 'Transmission drain plug': ('1 plug, new gasket', '20', D_), 'Transmission overflow plug': ('1 plug, new gasket', '20', D_), 'Transmission valve body': ('bolts', '11', D_), 'Transmission oil strainer': ('bolts', '10', D_), 'Input speed sensor (NT)': ('1 bolt', '5.4', D_), 'Output speed sensor (SP2)': ('1 bolt', '5.4', D_), 'Transmission oil cooler': ('bolts', '12', D_),
 'Transfer case (HF2A)': ('8 bolts to the transmission', '69', X_+' TR'), 'Transfer filler plug': ('1 plug', '37', X_+' TR'), 'Transfer drain plug': ('1 plug', '37', X_+' TR'), 'Center differential lock motor': ('3 bolts', '18', X_+' TR'), 'Transfer L position switch': ('thread', '37', X_+' TR'), 'Transfer neutral position switch': ('thread', '37', X_+' TR'), 'Center differential lock indicator switch': ('thread', '37', X_+' TR'), 'No.1 vehicle speed sensor': ('1 bolt', '16', X_+' TR')})
F_ = 'RM630E FI'
T.update({'Fuel tank vent tube set plate': ('8 bolts', '3.5', F_+'-15'), 'Fuel pressure regulator': ('2 bolts', '7.5', F_), 'Fuel delivery pipe and injectors': ('2 nuts each side', '18', F_+'-27'), 'Fuel pressure pulsation damper': ('thread, 2 gaskets', '39 (33 with the special tool)', F_), 'Front fuel pipe': ('2 union bolts, 4 gaskets', '39', F_),
 'Knock sensor': ('thread', '45', F_), 'Crankshaft position sensor': ('1 bolt', '6.5', 'RM630E IG'), 'Ignition coils': ('1 bolt each', '7.5', 'RM630E IG-7'), 'Spark plugs': ('thread', '17.5', 'RM630E IG-2'), 'Starter motor': ('2 bolts', '39, wire terminal 17', 'RM630E ST'),
 'Oil pump': ('7 bolts and 1 nut, new O-ring', '15.5 and 30.5, see the page', 'RM630E LU'), 'Oil strainer': ('1 bolt, 2 nuts, new gasket', '7.5', 'RM630E LU'), 'Oil pan baffle plate': ('4 bolts, 2 nuts', '7.5', 'RM630E LU'), 'No.1 oil pan': ('bolts and nuts', '7.5 and 28, see the page', 'RM630E LU'), 'No.2 oil pan': ('bolts and nuts', '7.5', 'RM630E LU'), 'Oil filter bracket': ('1 stud bolt, 1 bolt, 1 nut', '18', 'RM630E LU'), 'Engine oil cooler': ('union bolt', '68.6', 'RM630E LU'), 'Oil filter': ('thread', 'by hand until the seal touches, then 3/4 turn', 'RM630E LU-3')})
# ---- 2004 US manual: value and page code; None keeps the value above, which is the same there
_us = {
 'SS-8': {'Timing belt cover No.3': None, 'Timing belt cover No.2': None, 'Crankshaft pulley': None, 'Fan bracket': ('2 bolts, 2 nuts', '12 mm head 16, 14 mm head 32'), 'Timing belt tensioner': None, 'Timing belt idler': None, 'Drive belt idler pulley': ('1 bolt', '39'), 'Drive belt tensioner': ('1 bolt, 2 nuts', '16'), 'Cylinder head': None, 'Alternator': ('bolt and nuts', '39, 8 mm nut 15.5'),
   'Fluid coupling': ('4 nuts', '21'), 'Exhaust manifold': ('nuts, new gasket', '44'), 'Cylinder head cover': ('bolts and nuts, new gasket', '6.0'), 'Drive plate and ring gear': ('bolts to the crankshaft', '49, then 90 degrees'), 'A/C compressor': ('bolts and nut', '49'), 'Water bypass joint, front': ('nuts, new gaskets', '18'), 'Water bypass joint, rear': ('nuts, new gaskets', '18'), 'Crankshaft': ('main bearing caps, bolts', '27, then 90 degrees')},
 'SS-9': {'Engine mount': ('nuts and bolts', 'engine bracket 36, frame bracket 30'), 'Water bypass pipe': ('2 bolts', '18'), 'Exhaust front pipe': ('nuts, new gaskets', 'at the manifold 62 to 63, at the center pipe 40'), 'Shift lever': ('bolts of the lever unit, nut of the rod', 'bolts 8.3, nut 13'), 'Transmission shift control rod': ('nut', '13')},
 'SS-10': {'Oxygen sensor, between catalyst bricks': ('2 nuts or thread', '20'), 'Exhaust center pipe': ('bolts and nuts, new gasket', '40')},
 'SS-12': {'Fuel tank vent tube set plate': None, 'Fuel pressure regulator': None, 'Fuel delivery pipe and injectors': None, 'Fuel pressure pulsation damper': None, 'Front fuel pipe': None, 'Throttle body': None, 'Fuel filter': ('union bolt or flare nut', 'union bolt 39, flare nut 38 (34 with the special tool)'), 'Fuel tank': ('bolts to the body', '39, drain plug 6.5'), 'Accelerator pedal position sensor': ('bolts', '5.0'), 'Engine coolant temperature sensor': ('thread', '20.4'), 'Air flow meter': ('2 screws', '1.68'), 'Fuel pump resistor': ('bolt', '12'), 'Fuel pump plate and sender gauge': ('sender gauge screws', '1.5'), 'Fuel filler pipe': ('bolts at the tank', '3.5')},
 'SS-14': {'Water pump': None, 'Water inlet housing': None, 'Water inlet': None},
 'SS-16': {'Oil pump': ('7 bolts and 1 nut, new O-ring', '14 mm head 30.5, 12 mm head and 6 mm hexagon 15.5'), 'Oil strainer': None, 'Oil pan baffle plate': None, 'No.1 oil pan': ('bolts and nuts', '10 mm head 7.5, 12 mm head 28'), 'No.2 oil pan': None, 'Oil filter bracket': None, 'Engine oil cooler': None, 'Oil pan drain plug': ('1 plug, new gasket', '39')},
 'SS-18': {'Spark plugs': None, 'Ignition coils': None, 'Crankshaft position sensor': None},
 'SS-20': {'Starter motor': None},
 'SS-24': {'Automatic transmission (A750F)': None, 'Torque converter': None, 'Transmission oil pan': None, 'Transmission drain plug': None, 'Transmission valve body': None, 'Transmission oil strainer': None, 'Input speed sensor (NT)': None, 'Output speed sensor (SP2)': None, 'Transmission oil cooler': ('bolts of the bracket', 'at the body 12, at the cooler 4.9'), 'No.1 vehicle speed sensor': None, 'Neutral start switch': ('bolt and nut', 'bolt 13, nut 3.9'), 'Parking lock pawl': ('bracket bolts', '7.4'), 'Transfer shift lever': ('bolts at the lever rod', '12'),
   'Transmission crossmember': ('bolts to the frame, nuts to the mount', 'bolts 50, nuts 74'), 'Transmission mount': ('bolts to the transmission', '59'), 'Transmission oil cooler pipe, from the cooler': ('union nut', '34'), 'Transmission oil cooler pipe, to the cooler': ('union nut', '34'), 'Transmission solenoid SR': ('bolt of the lock plate', '6.4'), 'Transmission solenoid S1': ('1 bolt', '10'), 'Transmission solenoid S2': ('1 bolt', '10')},
 'SS-27': {'Transfer case (HF2A)': None, 'Transfer filler plug': None, 'Transfer drain plug': None, 'Center differential lock motor': None, 'Transfer L position switch': None, 'Transfer neutral position switch': None, 'Center differential lock indicator switch': None, 'Transfer case protector': ('bolts to the crossmember', '28')},
 'SS-29': {'Front propeller shaft': None, 'Rear propeller shaft': None},
 'SS-38': {'Front lower suspension arm': None, 'Front upper suspension arm': None, 'Torsion bar torque arm': None, 'Front stabilizer bar bracket': None, 'Front stabilizer link': None, 'Steering knuckle': None, 'Steering knuckle arm': None, 'Front brake disc': None, 'Front axle hub': None, 'Front drive flange': None, 'Front shock absorber': None, 'Front hub nuts': ('hub bolts in the hub', '131'), 'Front differential': ('support bolts, and tube to carrier', 'supports 186, support to carrier 78, tube to carrier 105'), 'Front differential drain plug': ('1 plug, new gasket', '49'), 'Front differential filler plug': ('1 plug, new gasket', '49')},
 'SS-39': {'Rear shock absorber': ('nut above, bolt below', 'top 69, bottom 98'), 'Rear upper control arm': None, 'Rear lower control arm': None, 'Rear lateral control rod': None, 'Rear stabilizer bar bracket': None, 'Rear stabilizer link': None, 'Rear stabilizer link bracket': None, 'Rear follow spring': None, 'Rear hub nuts': ('hub bolts in the hub', '131'), 'Rear brake backing plate': ('nuts to the axle housing', '123'), 'Rear differential carrier': ('10 nuts, new gasket', '72'), 'Rear differential drain plug': ('1 plug, new gasket', '49'), 'Rear differential filler plug': ('1 plug, new gasket', '49')},
 'SS-41': {'Brake master cylinder and booster': ('4 nuts, pin and clip', 'nuts 15, clevis lock nut 25'), 'Brake booster accumulator': None, 'Master cylinder pressure sensor': None, 'Brake fluid reservoir': None, 'Skid control ECU': None, 'Front brake caliper': ('2 bolts, bleeder plug', 'bolts 123, bleeder plug 11'), 'Rear brake caliper': ('2 bolts to the sliding pins, bleeder plug', 'bolts 26, bleeder plug 11'), 'Rear caliper torque plate': None, 'Front brake flexible hose': ('union bolt at the caliper, bracket bolt', 'union bolt 30, bracket 28'), 'Rear caliper hose': None, 'Front speed sensor': None, 'Rear speed sensor': None, 'Parking brake bellcrank': None, 'Brake pedal bracket': ('bolts', '20'), 'Brake tube, front left': None, 'Brake tube, front right': None, 'Brake tube, rear left': None, 'Brake tube, rear right': None, 'Rear axle brake tube': None, 'Rear brake flexible hose': None},
 'SS-43': {'Steering wheel': None, 'Steering wheel pad (airbag)': None, 'Steering column': ('4 nuts', '25'), 'Steering intermediate shaft': None, 'Steering shaft lower joint': None, 'Steering sliding yoke': None, 'Steering column hole cover': None, 'Steering tilt motor': ('bolts', '20'), 'Steering telescopic motor': ('bolts', '8.8'), 'Power steering pump': None, 'Power steering flow control valve': None, 'Power steering pressure hose': ('union bolt at the pump, bolt at the gear', 'pump 56, gear 42'), 'Power steering return hose': ('clip and flare nut', 'gear 44 (50 with the special tool)'), 'Steering gear': None, 'Steering gear bolts': None, 'Steering control valve housing': None, 'Steering turn pressure tubes': ('4 flare nuts', '24.5 (23 with the special tool)'), 'Steering rack guide': ('spring cap and lock nut', 'cap 25, lock nut 70 (51 with the special tool)'), 'Steering rack end': ('thread, with a new claw washer', '132 (99 with the special tool)')},
 'SS-38, SS-44': {'Tie rod end': ('castle nut with cotter pin, lock nut', 'castle nut 72 in the steering chapter and 122 in the axle chapter, lock nut 55')},
 'SS-49': {'Front bumper reinforcement': None, 'Fog light': ('screws', '4.9'), 'Rear bumper reinforcement': ('bolts to the body', '20'), 'Rear reflex reflector': ('nuts', '4.9'), 'Hood hinge': ('bolts to the hood', '18'), 'Front door window regulator': ('bolts', '8.0'), 'Front door lock': ('3 screws', '5.0'), 'Front door outside handle': ('bolts', '5.0'), 'Front door hinge, upper': ('bolts', 'at the body 23, at the door 26'), 'Front door hinge, lower': ('bolts', 'at the body 23, at the door 26'), 'Rear door hinge, upper': ('2 bolts, 2 nuts', 'at the body 23, at the door 26'), 'Rear door hinge, lower': ('4 bolts', 'at the body 23, at the door 26'), 'Rear door window regulator': None, 'Rear door outside handle': None, 'Rear door lock': None, 'Front door lock striker': ('2 screws', '11'), 'Rear door lock striker': ('2 screws', '11'), 'Hatch hinge': ('bolts', 'at the body 28, at the hatch 31')},
 'SS-50': {'Tail gate stay': ('bolts', '18.5'), 'Tail gate hinge': ('bolts', 'at the body 28, at the gate 31'), 'Back door striker': ('bolts', '11.5'), 'Hatch support (damper stay)': ('bolts', 'at the body 17.5, at the hatch 13'), 'Front wiper, driver': ('1 nut', '20'), 'Front wiper, passenger': ('1 nut', '20'), 'Windshield wiper motor': ('bolts of the link', '5.4'), 'Rear wiper': ('1 nut', '5.4'), 'Instrument panel': None, 'Front passenger airbag': None, 'Side step': ('bolts and nut', 'at the body 18, nut 12, at the step 5.0'), 'Front seat cushion': None, 'Front seat adjuster': None, 'Front seat back': None, 'Rear No.1 seat hinge': ('bolts to the body', '37'), 'Rear No.1 seat back': ('bolts at the reclining adjusters', 'left 41, right 37'), 'Rear No.2 seat back': None},
 'SS-51': {'Front seat outer belt': ('anchors and lower retractor bolt', '42, upper retractor bolt 5.0 to 8.0'), 'Front seat inner belt': None, 'Rear No.1 seat outer belt': ('anchor bolts', '42'), 'Rear No.2 seat outer belt': ('anchor bolts', '42'), 'Rear No.1 seat inner belt': ('1 bolt each', '42'), 'Rear No.2 seat leg': ('bolts A and B', 'A 18, B 37')},
 'SS-53': {'A/C condenser': ('2 bolts for the tubes', 'discharge tube 5.4, liquid tube 10'), 'A/C discharge hose': ('1 bolt at the compressor', '10'), 'A/C suction hose': ('1 bolt at the compressor', '10'), 'Front expansion valve': ('2 bolts', '3.4')},
}
NEW = {}
for _p, _d in _us.items():
    for _n, _v in _d.items(): _o = T.get(_n); T[_n] = (*(_v or _o[:2]), 'RM1071U '+_p); NEW[_n] = _o
# ---- 2006 US manual, volume Vehicle Interior (RM0010U)
for _n, _v in {'A/C compressor': ('3 bolts', '49'), 'A/C clutch pressure plate': ('1 center bolt', '13.2'), 'A/C discharge hose': ('1 bolt at the compressor', '10'), 'A/C suction hose': ('1 bolt at the compressor', '10'), 'A/C condenser': ('2 bolts for the tubes', '10'), 'A/C discharge tube': ('1 bolt at the condenser, 1 union nut', 'bolt 10, union nut 22'),
   'A/C pressure switch': ('thread', '10'), 'Front expansion valve': ('2 bolts', '3.5'), 'Rear expansion valve with magnetic valve': ('2 bolts', '5.4'), 'Front passenger airbag': ('3 nuts, 2 bolts', 'nuts 6.0, bolts to the panel 20'), 'Hood lock': ('2 bolts, 1 nut', '8.0'), 'Front seat adjuster': ('4 bolts to the floor', '42'), 'Front seat back': ('4 bolts to the adjuster', '43'), 'Front seat cushion': ('4 bolts', '21'),
   'Front seat inner belt': ('1 bolt', '42'), 'Front seat outer belt': ('anchor bolt, 2 retractor bolts', 'anchor and lower retractor bolt 42, upper retractor bolt 5'), 'Rear No.1 seat inner belt': ('1 bolt each', 'left 42, right 43'), 'Rear No.1 seat outer belt': ('anchor and retractor', '42'), 'Rear No.1 seat hinge': ('4 bolts to the body', '37'), 'Rear No.1 seat back': ('bolts at the reclining adjusters', 'left 41, right 37'),
   'Rear No.2 seat back': ('bolts at the reclining adjusters', '41'), 'Rear No.2 seat leg': ('bolts A and B', 'A 18, B 37'), 'Steering wheel pad (airbag)': ('2 Torx screws', '8.8')}.items(): T[_n] = (*_v, 'RM0010U')
# ---- values that stand on two pages of the 2004 US manual
T.update({'Alternator': ('bolt and nuts', '39, 8 mm nut 15.5', 'RM1071U SS-8, SS-22'), 'Engine drain cock': ('plug, union in the block', 'plug 12.7, union 49', 'RM1071U SS-14, SS-8'), 'Exhaust front pipe': ('nuts, new gaskets', 'at the manifold 63, at the center pipe 40', 'RM1071U SS-9'), 'Front brake flexible hose': ('union bolt at the caliper, bracket bolt', 'union bolt 30, bracket 28', 'RM1071U SS-41, SS-38')})
T.update({'Knock sensor': ('1 nut on a stud bolt', '', 'NCF275aUa'), 'Canister pump module': ('clips, new O-ring', '', 'NCF275aUa')})
T.update({'Exhaust pipe clamp': ('1 bolt, new clamp', '85', 'RM1071U EM-115'), 'Transmission overflow plug': ('1 plug, new gasket', '20', 'RM1071U AT-3'), 'Transmission refill plug': ('Hold for confirmation. The 2006 fluid article stops before final closure. Verify by VIN before opening the plug. The seal and torque in the earlier U.S. procedure are for comparison only.', '', 'RM0010U RM0000013BU004X · AT05-fill · RM1071U AT-3')})
T.update({'Tie rod end': ('castle nut with cotter pin, lock nut', 'castle nut 122, lock nut 55', 'RM1071U SS-38, SS-44'), 'Starter motor': ('2 bolts, cable nut', 'bolts 39, cable nut 9.81', 'RM1071U ST-17'), 'Fuel delivery pipe and injectors': ('2 nuts each side', '21', 'RM1071U SF-27')})

# RM0010U (2006 US) distinguishes the tensioner arm from the fixed idler.
T.pop('Timing belt idler',None)
T.update({
   'Timing belt idler No.1':('10 mm hex pivot bolt and plate washer. Adhesive 1344 on 2 to 3 threads. Check bracket travel.','34.5','RM0010U RM000000SMJ003X'),
   'Timing belt idler No.2':('Idler bolt. Check for smooth rotation.','34.5','RM0010U RM000000SMJ003X'),
   'Timing belt tensioner':('2 bolts, tighten evenly','26','RM0010U RM000000SLB004X'),
   'Rear timing belt plate':('bolt','7.5','RM0010U RM000000SMR003X'),
   'Crankshaft position sensor rotor':('position sensor plate, ahead of belt','','RM0010U RM000000SLB004X'),
   'Front A/C amplifier':('2 screws, with navigation','','RM0010U RM0000018T5000X'),
   'Radio receiver bracket':('LH 3 screws and 4 bolts, RH 1 screw and 2 bolts at integration panel','','RM0010U RM0000018T5000X')
})


# US 2006 RM0010U installation references. Exploded geometry is illustrative.
T.update({
   'Center airbag sensor assembly': ('3 bolts', '17.5', 'RM0010U RM000001BGZ002X'),
   'Front airbag sensor': ('2 bolts', '7.5', 'RM0010U RM000001BH3001X'),
   'Side airbag sensor (if equipped)': ('2 bolts', '20', 'RM0010U RM000001BH7001X'),
   'Rear airbag sensor (if equipped)': ('2 bolts', '17.5', 'RM0010U RM000001BHB001X'),
   'Seat position sensor': ('1 new bolt', '8.0', 'RM0010U RM000001CDI001X'),
   'Curtain shield airbag (if equipped)': ('8 new bolts', '9.8', 'RM0010U RM000001BGV001X'),
   'Tire pressure monitor ECU': ('2 bolts', '', 'RM0010U RM000001BJA000X'),
})
for _loc in ('Front','Rear','Spare'):
    T[_loc+' tire pressure valve and transmitter']=('valve stem nut, recheck after inflation','4.0','RM0010U RM000001BJ8000X')

# RM0010U 2006 U.S. split back door. The two lock controls and the
# two types of strikers are separate entries. Fasteners are per side.
for _n,_f,_v in (
    ('Hatch assist grip','2 screws, 2 plugs',''),
    ('Back door inside handle','2 bolts',''),
    ('Back door lock control','3 bolts','5.0'),
    ('Back door outside handle','3 bolts','5.0'),
    ('Back door lock','4 bolts','7.0'),
    ('Tail gate lock control','2 screws','5.0'),
    ('Tail gate key cylinder','2 bolts','5.0'),
    ('Tail gate lock','3 Torx screws','5.0'),
    ('Tail gate stay','2 Torx screws','18.5'),
    ('Tail gate lower torsion bar','4 bolts, spring loaded',''),
    ('Rear combination light, tail gate','2 nuts and retainers',''),
    ('Rear wiper relay','1 bolt',''),
):T[_n]=(_f,_v,'RM0010U RM000001BLH000X')
for _n,_f,_v in (
    ('Upper back door striker','2 bolts','11.5'),
    ('Back door striker','2 bolts','11.5'),
    ('Hatch hinge','bolts','at body 28, at hatch 31'),
    ('Tail gate hinge','bolts','at body 28, at gate 31'),
):T[_n]=(_f,_v,'RM0010U RM000001BLG000X')
T.update({
   'Rear wiper':('1 arm nut','5.4','RM0010U RM000001A04000X'),
   'Rear wiper motor and link':('5 bolts','5.4','RM0010U RM000001A04000X'),
   'Hatch support (damper stay)':('1 body bolt and 2 door bolts','at body 17.5, at hatch 13','RM0010U RM0000018Q7000X'),
})

# 2006 US A750F and HF2A. Use the installation steps for the particular
# joint. The opening SS table groups S1 with S2 and gives a different
# P/N nut. RM0000013CO003X and RM0000013FH003X agree on S1 = 6.4.
def _specs(document, *rows):
    for name,fix,tq in rows:T[name]=(fix,tq,'RM0010U '+document)
_specs('RM0000013F0002X',
    ('Transmission control shaft lever', 'LH shaft nut and washer', '16'),
    ('Parking lock pawl', '3 bracket bolts', '7.4'),
    ('Transmission drain plug', 'new gasket', '20'))
_specs('RM0000010N9003X',('Neutral start switch','adjusting bolt and nut with new lock washer','bolt 13, nut 7.0'))
_specs('RM0000013BZ003X',('Transmission solenoid plug (E1)','transmission wire retaining bolt, new O-ring','5.4'))
_specs('RM0000013CK003X',
    ('Transmission valve body','19 bolts in specific positions, 3 new drum seals','11'),
    ('Transmission oil strainer','4 bolts, new O-ring','10'),
    ('Transmission oil pan','20 bolts, new gasket','4.4'))
_specs('RM0000013FH003X',
    ('Transmission solenoid S1','1 bolt','6.4'),('Transmission solenoid S2','1 bolt','10'),
    ('Transmission solenoid SR','2 bolts','6.4'),
    ('Solenoid lock plate, SL1 and SLT','2 pins and 1 bolt','6.4'),
    ('Solenoid lock plate, SL2 and SLU','2 pins and 1 bolt','6.4'))
_specs('RM0000013BV002X',
    ('Input speed sensor (NT)','1 bolt, new O-ring','5.4'),
    ('Output speed sensor (SP2)','1 bolt, new O-ring','5.4'))
_specs('RM0000013BV002X · RM0000018CZ000X',
    ('No.1 vehicle speed sensor','Hold for confirmation. The speedometer sensor bolt differs between RM0000013BV002X (16 N·m) and the transfer section RM0000018CZ000X (11 N·m).',''))
_specs('RM0000018Z6000X',('Transmission shift control rod','nut at floor shift lever','13'))
_specs('RM000001BZB000X',('Transmission oil cooler','4 body bolts, 8 bracket and stay bolts','body 12, bracket and stay 4.9'))
_specs('RM0000018ZB000X',
    ('Automatic transmission (A750F)', 'to engine, identify A and B on plate', 'A 71, B 37'),
    ('Transmission crossmember', '8 bolts to frame and 2 nuts to mount', 'bolts 50, nuts 74'),
    ('Transmission mount', '4 insulator bolts', '59'))
_specs('RM0000018CW000X',
    ('Transfer case (HF2A)','6 bolts to adapter','69'),
    ('Transfer case protector','3 bolts at crossmember','28'))
_specs('RM0000018CZ000X',
    ('Transfer case cover', '5 bolts, specified sealer', '37'),
    ('Transfer front extension housing', '6 bolts', '37'),
    ('Center differential lock motor', '4 bolts', '18'),
    ('Center differential lock indicator switch', 'new gasket', '37'),
    ('Transfer L position switch', 'new gasket', '37'),
    ('Transfer neutral position switch', 'new gasket', '37'))
_specs('RM0000018HG000X',('Transfer filler plug','new gasket','37'))
_specs('RM000001EZC000X',('Transfer drain plug','case plug, replace gasket','37'))

_specs('RM0000019ZA000X',('Brake master cylinder and booster','4 mounting nuts','15'))

T.pop('Hood hinge',None)
_specs('RM0000018O8000X',('Hood hinge leaf','2 hood-side bolts','18'))

# RM0010U. PXT002X identifies the two service doors, not the larger
# guards. The torque listed for a main guard does not apply to its doors.
_specs('RM000000PXQ002X',
    ('Engine under cover','No.1 main cover, check mounting pattern on vehicle','29'),
    ('Engine under cover No.2','rear main guard, check mounting pattern on vehicle','29'))
_specs('RM000000PXT002X',
    ('Engine under cover No.3','2 bolts at drain access door',''),
    ('Oil filter service cover','2 bolts under filter',''),
    ('Oil filter','clean and oil gasket, spin on to contact','17.2, or 3/4 turn after contact if the torque wrench will not fit'),
    ('Oil pan drain plug','new gasket','39'))
_specs('RM0000018Y9000X',
    ('Fuel tank','support before releasing both bands',''),
    ('Fuel tank band, forward','band bolt','40'),
    ('Fuel tank band, aft','band bolt','40'),
    ('Parking brake cable bracket at fuel tank','bolt to band','15'))

_specs('RM000000SJW002X',
    ('Oil pump','8 fasteners. Step 1 shows locations. C is the stud. E uses a 6 mm hex key. Use seal packing and a new O-ring.','A / B / C / E 15.5, D 30.5'),
    ('Oil pump O-ring','Replace when pump is removed. Seat it in the cylinder block.',''),
    ('Oil strainer gasket','Replace the seal between the pickup flange and pump.',''),
    ('Oil pan baffle plate','4 bolts and 2 nuts','7.5'),
    ('No.1 oil pan','Use step 3 for bolt types, lengths and sealant. Rear flushness within 0.2 mm. Tighten evenly in several passes.','A / D 7.5, B / C and nuts 28'),
    ('No.2 oil pan','20 bolts and 2 nuts, seal packing','7.5 in several passes'),
    ('Oil strainer','2 bolts and 2 nuts, new gasket','7.5'))
_specs('RM000000PXT002X',
    ('Engine oil drain plug gasket','replace when the plug is removed',''))

T.pop('Accelerator pedal position sensor',None)
_specs('RM0000017GH001X',
    ('Accelerator pedal with position sensor','2 bolts, do not disassemble pedal','5.0'))
_specs('RM0000018NJ004X',
    ('Steering column cover','lower, 3 screws',''),
    ('Combination switch','mounting body, 3 screws',''))
_specs('RM000001A40000X',
    ('Headlight dimmer switch','2 screws',''),
    ('Wiper and washer switch','2 screws',''),
    ('Tilt and telescopic switch','1 screw',''))

_specs('RM0000017FN001X',('Camshaft position sensor','bolt and stud bolt','7.5'))
_specs('RM0000017FR001X',('Crankshaft position sensor','1 bolt','6.5'))
_specs('RM00000110F001X',
    ('Engine oil cooler','held by the union bolt and plate washer',''),
    ('Oil cooler union bolt','oil the threads and underside of head','68.6'),
    ('Oil cooler plate washer','under union bolt head',''),
    ('Oil cooler O-ring','fit a new O-ring',''))
_specs('RM000000PX6002X',
    ('Oil pressure sender','check sender type, RM calls it a switch. 1344 on 2 or 3 threads','15'))

_specs('RM0000017FJ001X',
    ('Camshaft timing oil control valve', '1 bolt, new O-ring', '7.5'),
    ('Intake air connector', '2 clamp bolts and 2 mounting bolts, 3 hoses', '5.0'))
_specs('RM000000TSG008X',('Oil control valve filter','beneath camshaft bearing cap, see step 6',''))

_specs('RM0000018O1000X',
    ('Power steering pressure port union','seat the spring and valve first, new lubricated O-ring','69'),
    ('Power steering valve spring','under the control valve',''),
    ('Power steering port O-ring','new, coat with power steering fluid',''),
    ('Power steering flow control valve','spring and valve retained by the pressure port union',''))
_specs('RM0000018NW000X',('Power steering pump','3 bolts','17'))

_specs('RM000000SMR003X',
    ('Cylinder head','10 bolts and plate washers. Use the correct bank sequence','oiled 40, then 90°, then 90°'),
    ('Cylinder head bolt set','10 bolts and plate washers. See RM step 6 or 8','oiled 40, then 90°, then 90°'),
    ('Cylinder head gasket','new gasket, L for bank 1 and R for bank 2',''),
    ('Cylinder head cover','9 bolts with seal washers, tighten evenly in several passes','6.0'),
    ('Cylinder head cover fasteners','9 bolts and 9 seal washers, tighten evenly in several passes','6.0'),
    ('Cylinder head cover gasket','see Toyota seal packing locations before fitting',''),
    ('Oil filler cap housing','2 nuts, new gasket','7.5'),
    ('Oil filler housing gasket','new at housing base',''))

_specs('RM000000SMR003X',
    ('Exhaust manifold','8 new nuts, in the illustrated order for that bank','44'),
    ('Exhaust manifold gasket','new gasket. Check orientation',''),
    ('Exhaust manifold heat insulator','4 bolts, in illustrated order','7.5'))

_specs('RM0000018YC000X',
    ('Exhaust front pipe','3 new nuts and new gasket at manifold, 2 bolts and 2 new nuts at outlet','manifold 62, outlet 40'),
    ('Exhaust catalytic converter','integral to front pipe. No separate flange here',''),
    ('Exhaust front pipe No.2','1 hanger and 2 bolts with new gasket and new nuts at each end','40'),
    ('Exhaust center pipe','3 rings. 2 gaskets, 4 bolts and 4 new nuts at the two inlets','40'),
    ('Exhaust tail pipe','2 rings, new gasket and new clamp','clamp 35'),
    ('Exhaust resonator','integral to tailpipe',''),
    ('Exhaust muffler','integral to center pipe',''),
    ('Exhaust pipe clamp','1 bolt. Always renew clamp and gasket','35'),
    *[('Exhaust pipe gasket, '+q,'new at each assembly','') for q in ('front','rear','crossover','tail')],
    *[('Exhaust hanger '+str(i+1),'rubber support ring','') for i in range(6)])
_specs('RM0000018YD000X',
    *[('Exhaust heat insulator, '+q,'new body mounting nuts','5.0') for q in ('front','center','rear')])
for _sensor,_doc in [('Air-fuel ratio sensor','RM0000017SR001X'),
        ('Oxygen sensor, between catalyst bricks','RM0000017SF001X')]:
    _place='manifold' if _sensor.startswith('Air-fuel') else 'converter between the two cores'
    _specs(_doc,(_sensor,'threads into '+_place+'. SST 09224-00010 with 30 cm torque wrench',
                 '44 without SST, 40 with specified SST setup'))

# 2006 timing drive, cooling fan and compression-test access.
_specs('RM000000SLB004X',
    ('Crankshaft pulley','damper bolt, use specified holder','245'),
    ('Fan bracket','2 bolts and 2 nuts','12 mm head 16, 14 mm head 32'),
    ('Drive belt tensioner','106 mm bolt and 2 nuts','16'),
    ('Drive belt idler pulley','external No.2 idler, bolt with cover plate','39'),
    ('Drive belt idler cover plate','retained by the No.2 idler bolt',''),
    ('Timing belt cover No.1','4 bolts','7.5'),
    ('Timing belt cover No.2','2 bolts, 106 mm','16'),
    ('Timing belt cover No.3','LH 4 bolts, RH cap nut and 3 bolts. Fit gaskets','7.5'),
    ('Oil cooler pipe','3 water bypass hoses. Cap nut and bolt to cover','7.5'),
    ('Air cleaner case','3 bolts','5.0'))
_specs('RM000000W6P003X',('Drive belt','external No.2 idler last, check indicator',''))
_specs('RM000001BKZ000X',
    ('Fluid coupling','4 nuts to fan pulley','29'),
    ('Fan pulley','4 mounting nuts shared with coupling','29'),
    ('Fan','4 nuts to coupling','8.5'),
    ('Fan shroud','3 shroud bolts','5.0'),
    ('A/C discharge pipe clamps','Two nuts on the wire brackets, one at each clamp. Keep the discharge line sealed and supported.','5.0'),
    ('Radiator wire brackets','Two bolts to the radiator. Disconnect the discharge line clamps first.','5.0'))
_specs('RM000000V2H003X',
    ('Radiator','Upper collar nuts and lower collar bolts, two of each. See steps 1 and 2 for the separate side plates and brackets.','upper nuts 20, lower bolts 12'),
    ('Radiator upper collar','Nut at the upper insulator, one per side','20'),
    ('Radiator lower collar','Vertical bolt through lower mount, one per side','12'),
    ('Radiator side plate','Four bolts per side. Toyota calls these side supports. The welded body support is separate.','12.7'),
    ('Radiator lower bracket','No.3 bracket to radiator side plate, 2 nuts per side','20'),
    ('Radiator reserve tank','2 bolts and grommet','8.0'))
_specs('RM000001A4O000X',
    ('Engine drain cock','Drain fitting on the block. Loosen only its plug for a coolant change. The plug setting does not apply to the stationary fitting.',''),
    ('Engine drain plug','Inner cylinder block drain plug, one per side. Do not turn the complete drain fitting.','12.7'),
    ('Radiator drain cock','close by hand',''))
_specs('RM00000188W000X',
    ('Alternator','bolt and nuts A and B. See figure 1','bolt and nut A 39, nut B 16, cable nut 9.8'),
    ('Alternator wire','terminal nut and insulating cap','9.8'))
_specs('RM0000018QG000X',('A/C compressor','3 bolts at cylinder block','49'))
_specs('RM000000SMR003X',
    ('Oil dipstick guide','new O-ring, retaining bolt','15'),
    ('Dipstick guide O-ring','replace on removal',''),
    ('Engine oil dipstick','withdraw by the handle',''),
    ('Spark plugs','8 plugs, use 16 mm socket','17.5'))
_specs('RM0000017P3001X',('Ignition coils','one bolt for each coil','7.5'))

_specs('RM0000017FZ001X',
    ('Throttle body','3 bolts and 1 nut, new gasket','14'),
    ('Throttle body gasket','replace when throttle body comes off',''))
_specs('RM0000017G0001X',('Throttle valve','integral to throttle body. Do not disassemble',''))
_specs('RM0000017FF001X',('Air flow meter','2 screws',''))

_specs('RM0000017SB001X',
    ('Ventilation valve','1324 on 2 or 3 threads. Then clock the port clockwise per step 1','27'),
    ('Ventilation hose','spring clips',''))
_specs('RM0000017G1001X',('Ventilation hose No.2','clipped between RH cover and connector',''))
_specs('RM0000018NY000X',('Power steering air control valve','mounted on pressure feed tube. Verify fitting on installed tube',''))
_specs('RM0000018NW000X',('Power steering idle-up hoses','two vacuum hoses at pressure feed',''))
_specs('RM0000018RC000X',('Fuel pressure regulator vacuum hose','pressure reference hose',''))
_specs('RM0000018Y4000X',
    ('Rear step plate','2 screws per plate',''),
    ('Rear floor service hole cover','2 screws',''))
_specs('RM0000018Y5000X',
    ('Rear No.1 seat lock cover','floor surround, release after seat removal',''),
    ('Rear No.1 seat hook cover inner','stored under cushion, fit over exposed floor hook',''),
    ('Rear No.1 seat hook cover outer','stored under cushion, fit over exposed floor hook',''),
    ('Rear No.1 seat hinge','4 bolts per seat section, two each side','37'))
_specs('RM000001A8O000X',
    ('Rear No.1 seat leg cover','release with protected screwdriver tip',''))

_specs('RM000001BZB000X',
    ('Power steering oil cooler','2 body bolts','7.5'),
    ('Transmission oil cooler pipe bracket','2 bolts, 2 hose clips each side','4.9'),
    ('Transmission oil cooler inlet hose','2 clips',''),
    ('Transmission oil cooler outlet hose','2 clips',''))
_specs('RM000000V2H003X',
    ('Transmission oil cooler hose, to radiator','hose clips',''),
    ('Transmission oil cooler hose, from radiator','hose clips',''))

# US 2006 Toyota repair manual. The number following RM0010U opens the illustrated article.
_specs('RM0000018Y4000X',
    ('Fuel tank vent tube set plate', '8 set-plate bolts', '3.5'),
    ('Fuel pump', '4 housing latches, new pump O-ring and hose clips', ''),
    ('Fuel pump filter', 'intake strainer, verify the 2006 housing before ordering', ''),
    ('Fuel pump lead wire', 'internal pump lead', ''),
    ('Fuel pump O-ring', 'replace, lubricate with clean gasoline', ''),
    ('Fuel pump housing', 'engage all 4 claws', ''),
    ('Fuel pump cushion', 'fit under pump', ''),
    ('Fuel pump hose', 'fit to pump outlet, restore clips', ''),
    ('Fuel pump gasket', 'replace the suction plate gasket', ''),
    ('Rear floor service hole cover', '2 screws', ''))
_specs('RM0000018RK000X',
    ('Fuel pump resistor', '1 bolt to body', '12'))
_specs('RM0000018R6000X',
    ('Fuel filter', 'line flare nut only, SST 09023-12701 with 30 cm wrench. Bracket torque unconfirmed', '38 direct, 34 with SST'),
    ('Fuel main tube', 'Filter flare nut. SST 09023-12701 with 30 cm wrench', '38 direct, 34 with SST'))
_specs('RM0000018R8000X',
    ('Fuel main hose', 'main hose eye with 2 new gaskets, SST 09612-24014 with 30 cm wrench', '39 direct, 33 with SST'),
    ('Fuel pressure pulsation damper', '2 new gaskets, SST 09612-24014 with 30 cm wrench', '39 direct, 33 with SST'),
    ('Front fuel pipe', '2 union bolts and 4 new gaskets plus 1 support bolt', 'union bolts 39, support 7.5'),
    ('Fuel delivery pipe and injectors', '2 nuts per rail after checking injector rotation', '21'),
    ('Injector insulators', 'renew 8 insulators with the injector O-rings', ''))
_specs('RM000001EXZ000X',
    ('Fuel return pipe', '3 bolts. Use metric value, see fuel torque table', '7.5'))
_specs('RM0000018RC000X',
    ('Fuel pressure regulator', '2 bolts and a new O-ring', '7.5'))
_specs('RM0000017S3001X',
    ('Charcoal canister', '3 bolts to body, installation step 1', '14.7'))
_specs('RM0000018Y5000X',
    ('Rear step plate', '2 screws per plate', ''))
_specs('RM0000017G4001X',
    ('Knock sensor', '1 nut on stud per sensor. Face LH plug rearward and RH forward, within 10°', '20'))
_specs('RM0000017GE001X',
    ('Engine ECU', '3 mounting screws', '5.5'))
_specs('RM0000018H6000X',
    ('VVT sensor', '1 bolt per bank', '7.5'))
_specs('RM0000017P3001X',
    ('Ignition coils', '1 bolt per coil', '7.5'))
_specs('RM0000017P7001X',
    ('Spark plugs', 'dry threads, 16 mm socket', '17.5'))
_specs('RM0000017FN001X',
    ('Camshaft position sensor', 'bolt and stud bolt', '7.5'))
_specs('RM0000017FR001X',
    ('Crankshaft position sensor', '1 mounting bolt', '6.5'))
_specs('RM0000017XC001X',
    ('Air pump bracket', 'bracket to block, 2 nuts and 2 bolts shown', '16'),
    ('Air injection control driver', '2 Land Cruiser body bolts only. Check bulletin for single fastener', '19.5'),
    ('Air injection vacuum valve (VSV)', '2 bolts for the valve set to intake manifold', '7.5'),
    ('Air injection pipe', '2 bolts at valve and 2 nuts at exhaust manifold per bank', '10'),
    ('Air switching valve', '2 bolts to rear joint per bank. Use a new gasket', '10'),
    ('Air tube gaskets', '3 new gaskets per bank if all joints opened', ''))
_specs('RM0000018C2000X',
    ('Air injection pump', '3 rubber mounts. Bracket-to-block value is separate', ''),
    ('Air pump motor and impeller', 'part of the pump assembly', ''))
_specs('RM0000017XN001X',
    ('Air pressure sensor (air injection)', '2 bolts on the electric valve. Use the metric specification', '5.0'),
    ('Air pressure sensor hose', 'both ends seated, sensor to electric valve', ''),
    ('Air injection control valve, electric', '2 bolts to the air pump bracket', '16'))
_specs('RM00000188I000X',
    ('Starter motor', '2 mounting bolts. Battery cable at terminal 30', 'bolts 39, cable nut 9.8'),
    ('Starter wire protector', '1 bolt. No separate torque in the starter procedure', ''),
    ('Water bypass joint, rear', '4 nuts to heads, alternate, 2 new gaskets', '18'),
    ('Rear water bypass joint gaskets', 'renew both rear joint gaskets', ''),
    ('Water bypass pipe', '1 nut and wire clamp. New lubricated O-ring', '18'),
    ('Water bypass pipe O-ring', 'renew and apply soapy water to the O-ring', ''))
_specs('RM000001EYP000X',
    ('Starter magnetic switch', 'battery stud 30 and separate motor strap C', '30 nut 9.8, C nut 5.9'))
_specs('RM0000018AU000X',
    ('Starter armature', 'seat inside the starter yoke', ''),
    ('Starter end cover', '2 screws with new O-rings. Through-bolts separate', 'screws 3.8, through-bolts 9.3'),
    ('Starter brush holder', 'align holder claw and protect positive brush leads', ''),
    ('Starter drive housing', '2 screws to magnetic switch and new O-ring', '9.3'),
    ('Starter idler gear', 'lubricate pinions at assembly', ''),
    ('Starter pinion', 'clutch assembly. Fit ball, spring and retainer per drawing', ''))
_specs('RM00000188W000X',
    ('Alternator', 'identify nut A and nut B in the installation picture', 'bolt and nut A 39, nut B 16, output nut 9.8'),
    ('Alternator wire', 'G2 output nut and insulating cap', '9.8'))
_specs('RM000001891000X',
    ('Alternator rotor', 'fit shaft washer. Pulley torque applies at separate step', ''),
    ('Alternator pulley', 'pulley nut, SST 09820-63011 step 3(f)', '111'),
    ('Alternator rear end cover', '3 rear cover nuts. Orient terminal insulator as drawn', '4.6'),
    ('Alternator brush holder', '2 screws, remove retaining pin after installation', '1.8'),
    ('Alternator coil', '4 bolts after pressing coil assembly into position', '5.8'))
_specs('RM0000018Z4000X',
    ('Alternator drive bearing', '4 retainer screws. New press-fit bearing', '2.3'))
_specs('RM0000017S4001X',
    ('Canister air hose', 'Short air hose between ports A and B', ''),
    ('Refueling valve (ORVR)', 'On the canister, vent fitting to tank', ''))
_specs('RM0000018YB000X',
    ('Fuel tank vent assembly', 'Vent line tube at the fuel tank, separate from the pump plate', ''))
_specs('RM0000017S6001X',
    ('Canister pump module', 'Connector and clamp at L5, service unit on the canister', ''))
_specs('RM0000018YA000X',
    ('Fuel filler pipe', '3 inlet pipe bolts and 2 inlet hose clamps, plate 3', 'bolts 20, clamps 7.5'))
_specs('RM0000018C1000X',
    ('EVAP line, tank to canister', 'Vent line tube from the tank to the refueling valve', ''),
    ('EVAP fresh air line', 'Fresh air enters near the filler, passing through the canister filter', ''),
    ('EVAP hose, purge valve to manifold', 'Purge VSV outlet to intake manifold', ''))
_specs('RM0000018C3000X',
    ('EVAP vent hose, pump module to filter', 'Air inlet at leak detection pump, captive retainer', ''))
_specs('RM0000018C0000X',
    ('EVAP line, canister to purge valve', 'Purge hose and spring clamp, see early layout', ''),
    ('EVAP service port', 'Test fitting on the early purge line', ''))
_specs('RM0000013CL002X',
    ('Transmission overflow plug', 'overflow plug with new gasket', '20'))
_specs('RM0000013F0002X',
    ('Transmission breather tube', '3 bolts, new O-ring', '5.4'))
_specs('RM000001EZC000X · RM0000018ZB000X',
    ('Transfer shift lever rod', 'Hold for confirmation. Nut to outer lever differs between RM0000018ZB000X (12 N·m) and the transfer chart (14 N·m).', ''))
_specs('RM0000018CR000X',
    ('Transfer shift lever', '4 retainer bolts, new gaskets', '19'))
_specs('RM0000018Z6000X',
    ('Shift lever', '6 bolts to body, swivel nut in N', 'bolts 8.3, nut 13'))
_specs('RM000000W6T003X · RM0000013F2002X',
    ('Drive plate and ring gear', 'Hold for confirmation. Leave the eight crankshaft bolts in place. Engine installation step 28 and transmission inspection step 2 disagree. Confirm the current Toyota procedure by VIN before removal. The six converter bolts are a separate joint.', ''))
_specs('RM0000018D8000X',
    ('Center differential case', '12 case bolts. Turn the pinion gear after the first torque, then loosen all 12 and retorque.', '88, then loosen, then 98'))
_specs('RM000001EH2000X',
    ('Front differential', 'Mounts. Identify the joint before tightening.', 'to body 186, support to carrier 78, tube to carrier 105'),
    ('Front differential filler plug', 'New gasket', '49'),
    ('Front differential drain plug', 'New gasket', '49'),
    ('Rear differential filler plug', 'New gasket', '49'),
    ('Rear differential drain plug', 'New gasket', '49'))
_specs('RM000001ADE000X',
    ('Front differential axle tube', '4 bolts to carrier, specified seal packing', '105'),
    ('Front differential carrier cover', '9 cover bolts, specified seal packing. Excludes the mount.', '47'),
    ('Front differential drive pinion', 'Set bearing preload by measurement. The chart gives a ceiling. See steps 23 to 24 before touching the nut.', ''),
    ('Front differential ring gear and case', '10 ring bolts and 5 new lock plates, 8 case bolts. Follow heat, cooling and staking instructions.', 'ring 97, case 47'))
_specs('RM000001ADB000X',
    ('Front differential support, left', '2 bolts at tube and 1 horizontal bolt at No. 3 crossmember', '186'),
    ('Front differential support, right', 'Vertical mount and 2 support bolts to carrier', 'mount 186, carrier 78'),
    ('Front differential mount cushion', 'Vertical bolt at carrier cover mount', '186'))
_specs('RM000001AD8000X',
    ('Front differential side gear oil seal', 'Press with SST. Check seat and grease the lip.', ''))
_specs('RM000001ACY000X',
    ('Rear differential drive pinion', 'Set bearing preload by measurement. The chart gives a ceiling. See steps 24 to 25 before touching the nut.', ''),
    ('Rear differential ring gear and case', '12 ring bolts, 8 case bolts. Follow heating, cooling and 1360K thread locking instructions.', 'ring 137, case 47'))
_specs('RM000001ACW000X',
    ('Rear differential carrier', '10 nuts to axle housing, new gasket', '72'))
_specs('RM0000018RH000X',
    ('Front drive shaft', 'New inboard retaining ring with gap down. Fit a new selective ring at the outer end.', ''))
_specs('RM0000018RP000X',
    ('Front drive shaft snap ring', 'Fit a new selective snap ring with under 0.2 mm clearance.', ''),
    ('Front drive flange cap', 'New grease cap, press fit', ''))
_specs('RM0000018S4000X',
    ('Rear axle hub', '4 bearing case nuts at the axle housing. Use a new O-ring.', '123'),
    ('Rear axle shaft', '4 nuts hold the complete shaft and bearing case to the housing.', '123'))
_specs('RM000001EQF000X',
    ('Front propeller shaft', '4 flange nuts at each end. Leave the center nut alone.', '80'),
    ('Front propeller shaft flange yoke, front', '4 flange nuts. Leave the center nut alone.', '80'),
    ('Front propeller shaft flange yoke, rear', '4 flange nuts. Leave the center nut alone.', '80'),
    ('Rear propeller shaft', '4 flange nuts at each end. Leave the center nut alone.', '106'),
    ('Rear propeller shaft flange yoke, front', '4 flange nuts. Leave the center nut alone.', '106'),
    ('Rear propeller shaft flange yoke, rear', '4 flange nuts. Leave the center nut alone.', '106'))
_specs('RM000001DUE000X · RM000001DUG000X · RM000001FX3000X',
    ('AHC globe, front', 'Threaded chamber with new O-ring and backup ring. Use SST 09922-10010 as shown, 345 mm wrench.', '25 with specified SST setup, 90 at joint'),
    ('AHC globe, rear', 'Threaded chamber with new O-ring and backup ring. Use SST 09922-10010 as shown, 345 mm wrench.', '25 with specified SST setup, 90 at joint'))
_specs('RM000001DUH000X',
    ('AHC damping actuator, front', 'Two bolts and one nut', '29'),
    ('AHC actuator cover, front', 'Two bolts', '28'),
    ('AHC damping actuator, rear', 'Two bolts and one nut', '29'),
    ('AHC actuator cover, rear', 'Two bolts', '28'))
_specs('RM000001DUH000X · RM000001DW9001X',
    ('AHC bleeder plug, front', 'Actuator bleeder', '8.3'),
    ('AHC bleeder plug, rear', 'Actuator bleeder', '8.3'))
_specs('RM000001DTW000X · RM000001DUH000X',
    ('AHC line, front', 'Fittings at control valve and actuator', '15 each'),
    ('AHC line, rear', 'Fittings at control valve and actuator', '15 each'))
_specs('RM000001ADW000X · RM000001DUH000X',
    ('AHC pressure hose, front', 'Use new seals at shock. Two flange bolts and actuator outlet union.', '18 each at shock, 44 at actuator'))
_specs('RM000001AEI000X · RM000001DUH000X',
    ('AHC pressure hose, rear', 'Use new seals at shock. Two flange bolts and actuator outlet union.', '18 each at shock, 44 at actuator'))
_specs('RM000001DU1000X',
    ('AHC bleeder plug, accumulator', 'Central accumulator bleeder', '6.9'),
    ('AHC height control accumulator', 'One nut and three bolts', '29'))
_specs('RM000001DTW000X',
    ('AHC control valve assembly', 'Three nuts over the isolators. Use a new gasket at the cover.', 'nuts 5.5, cushion bolts 7.8, cover bolts 4.4'))
_specs('RM000001DU9000X',
    ('AHC pump and motor', 'Bracket seat with two nuts, one bolt and cushions', 'seat 5.5, cushion bolts 6.9'),
    ('AHC pump bracket', 'One bolt and three nuts to body', '18'))
_specs('RM000001DU5000X',
    ('AHC pump attenuator', 'Two bolts with collars and cushions', '18'))
_specs('RM000001DUB000X',
    ('AHC fluid pressure sensor', 'Threaded into pump housing', '44'),
    ('AHC fluid temperature sensor', 'Threaded into pump cover', '22'),
    ('AHC fluid reservoir', 'Two side bolts and a new grommet. Keep dirt and moisture out.', '6.9'),
    ('AHC reservoir bracket', 'Two bolts to pump housing and three cushions', '12'),
    ('AHC reservoir cap and cover', 'Turn cover and cap together with the blade through the cover slit to the cap. Protect both surfaces.', ''),
    ('AHC reservoir strainer', 'Inside the tank, below the filler cap. Keep the fluid circuit clean.', ''),
    ('AHC reservoir grommet', 'Fit a new grommet to the outlet on reassembly.', ''))
_specs('RM000001DUL000X · RM000001DWA000X',
    ('AHC height sensor, front', 'Two mounting bolts and one slotted link nut. Two locknuts on threaded link.', 'bolts 28, arm nut 5.6, link locknuts 5.4'))
_specs('RM000001DUK000X · RM000001DUL000X',
    ('AHC height sensor, rear', 'Two mounting bolts and one slotted link nut on the LH rear upper arm. See removal step 2(c).', 'bolts 28, link nut 5.6'))
_specs('RM000001DU9000X · RM000001DU5000X',
    ('AHC line, pump to attenuator', 'Line nuts at pump and attenuator', '15 each'))
_specs('RM000001DU4000X · RM000001DU5000X · RM000001DU0000X · RM000001DU1000X · RM000001FX3000X',
    ('AHC line, attenuator to accumulator', 'Larger line. Use the component plates for port identification. The summary table reverses the accumulator labels.', '30 each at joint. Verify adapter correction for the actual tool before tightening'))
_specs('RM000001DU0000X · RM000001DU1000X · RM000001DTW000X · RM000001FX3000X',
    ('AHC line, accumulator to control valve', 'Smaller line. Use the component plates for port identification. The summary table reverses the accumulator labels.', '15 each'))
_specs('RM000001ADV000X · RM000001ADW000X · RM000001ADT000X',
    ('Front shock absorber', 'Hold cushion at upper nut. Lower through-bolt and nut at arm.', 'top 78, bottom 135'),
    ('Front shock top nut', 'Support the shock and hold the cushion.', '78'),
    ('Front shock upper cushion', 'Under top nut, above the upper mount. Keep retainer orientation as illustrated.', ''),
    ('Front shock lower cushion', 'Under upper mount, above shock body. Follow the retainer profile in the component plate.', ''),
    ('AHC hose O-ring, front', 'New O-ring inside the pressure hose end above the backup ring. Two flange bolts at shock.', ''),
    ('AHC hose backup ring, front', 'New backup ring below the O-ring inside the hose end. Keep gland and shock port clean.', ''))
_specs('RM000001AEH000X · RM000001AEI000X · RM000001AEE000X',
    ('Rear shock absorber', 'New upper nut and new lower bolt. Tighten lower bolt only after suspension has stabilized.', 'top 68, bottom 98'),
    ('Rear shock top nut', 'Fit a new nut. Hold the cushion and support the shock.', '68'),
    ('Rear shock upper cushion', 'Under top nut, above the upper mount. Keep retainer orientation as illustrated.', ''),
    ('Rear shock lower cushion', 'Under upper mount, above shock body. Follow the retainer profile in the component plate.', ''),
    ('AHC hose O-ring, rear', 'New O-ring inside the pressure hose end above the backup ring. Two flange bolts at shock.', ''),
    ('AHC hose backup ring, rear', 'New backup ring below the O-ring inside the hose end. Keep gland and shock port clean.', ''))
_specs('RM0000018DS000X · RM0000018RP000X · RM0000018DF000X',
    ('Front brake caliper', 'Two mounting bolts with washers. Each caliper also has a separate bleed screw.', 'bolts 123, bleeder 11'))
_specs('RM0000018RT000X',
    ('Front brake disc', 'Five disc-to-hub bolts', '74'))
_specs('RM0000018RX000X',
    ('Front brake dust cover', 'Four bolts through the dust cover, new gasket and seal', '18'))
_specs('RM0000018DS000X · RM0000018RP000X',
    ('Front brake flexible hose', 'Union bolt with two new gaskets and a separate bolt at the knuckle', 'caliper union 30, knuckle bracket 28'))
_specs('RM0000018DM000X · RM0000018DF000X',
    ('Rear brake caliper', 'Hold each slide while tightening the two mounting bolts. Bleed screw has its own torque.', 'bolts 26, bleeder 11'))
_specs('RM0000018DM000X',
    ('Rear caliper sliding pins', 'Counterhold sliding pins for the two caliper bolts', '26 for each bolt'),
    ('Rear caliper hose', 'Union bolt with two new gaskets. Seat lock in caliper.', '30 at caliper'))
_specs('RM0000018DM000X · RM0000018DZ000X',
    ('Rear caliper torque plate', 'Two mounting bolts with washers at the backing plate', '103'))
_specs('RM0000018S4000X · RM0000018S5000X · RM0000018S6000X',
    ('Rear brake backing plate', 'Pressed onto the bearing case with four serrated studs. Axle shaft service is required.', 'axle shaft assembly nuts 123'))
_specs('RM0000018DZ000X · RM0000018E1000X',
    ('Parking brake bellcrank', 'Two bracket bolts and a separate adjuster with locknut. Replace disturbed C-washers.', 'bracket 13, stopper locknut 5.4'))
_specs('RM0000018E2000X',
    ('Parking brake lever', 'Three mounting bolts. Adjust only after setting both shoe clearances.', '5.4 for turnbuckle locknut only'),
    ('Parking brake cable, front', 'Turnbuckle immediately ahead of the equalizer. Adjust after the shoes and bellcranks.', '5.4 for turnbuckle locknut'))
_specs('RM0000019ZA000X · RM0000019ZF000X',
    ('Brake master cylinder and booster', 'Four nuts with new gasket, separate clevis pin and clip', 'nuts 15, clevis locknut 25'))
_specs('RM0000019ZE000X · RM0000019ZF000X',
    ('Brake fluid reservoir', 'Three screws. Verify all three grommets.', '1.7'))
_specs('RM0000019ZF000X · RM0000019ZC000X',
    ('Master cylinder pressure sensor', 'Non-reusable sensor. Toyota specifies 30 mm deep socket and replacement part 89637-30050.', '81'))
_specs('RM0000019ZF000X · RM000001EZE000X',
    ('Brake booster accumulator', 'Use SST 09318-12010 and a new O-ring. Confirm silencer and spring. Use metric value. Printed imperial conversion conflicts.', '54'))
_specs('RM0000019ZF000X',
    ('Brake booster pump hose and tube', 'No. 1 actuator tube nuts. With SST 09023-00101 use a 300 mm effective-length wrench as specified. Separate hose uses clamps.', '15 without SST, 14 with specified tool setup'))
_specs('RM0000018DH000X · RM0000018DG000X · RM0000019ZA000X',
    ('Brake pedal bracket', 'Two upper bolts plus the separate booster mounting nuts', 'bracket bolts 20, booster nuts 15'))
_specs('RM0000018DJ000X · RM0000019ZF000X',
    ('Brake pedal lever and link', 'Clevis pin and clip. Locknut secures master cylinder pushrod adjustment.', '25 for pushrod locknut only'))
_specs('RM0000019ZA000X',
    ('Skid control ECU', 'Two nuts', '5.0'),
    ('Brake tube, front left', 'At the booster only. For SST 09023-00101 use a 300 mm effective-length wrench as specified.', '15 without SST, 14 with specified tool setup'),
    ('Brake tube, front right', 'At the booster only. For SST 09023-00101 use a 300 mm effective-length wrench as specified.', '15 without SST, 14 with specified tool setup'),
    ('Brake tube, rear left', 'At the booster only. For SST 09023-00101 use a 300 mm effective-length wrench as specified.', '15 without SST, 14 with specified tool setup'),
    ('Brake tube, rear right', 'At the booster only. For SST 09023-00101 use a 300 mm effective-length wrench as specified.', '15 without SST, 14 with specified tool setup'))
_specs('RM000001B2H000X · RM0000018RX000X',
    ('Front speed sensor', 'Sensor bolt and dedicated harness clamps. Follow knuckle drawing separately for joint clip C.', 'sensor 8.0, harness clamps 13, bolt C in knuckle diagram 28'))
_specs('RM000001B2E000X',
    ('Rear speed sensor', 'Sensor bolt, harness clips and upper control bracket clamp bolt', 'sensor 8.0, clamp bolt 13'))
_specs('RM0000018S4000X',
    ('Rear axle brake tube L', 'Brake line at the rear caliper hose bracket. Adapter setting only for the specified tool.', '15 without SST, 14 with SST 09023-00101'),
    ('Rear brake flexible hose L', 'Flare fittings at the frame-to-axle hose. Confirm the exact joint before applying a torque value.', ''),
    ('Rear axle brake tube R', 'Brake line at the rear caliper hose bracket. Adapter setting only for the specified tool.', '15 without SST, 14 with SST 09023-00101'),
    ('Rear brake flexible hose R', 'Flare fittings at the frame-to-axle hose. Confirm the exact joint before applying a torque value.', ''))
_specs('RM0000018NY000X · RM0000018NW000X',
    ('Power steering pump', 'Three through-bolts. Remove with pulley. Check rotating torque separately.', '17'))
_specs('RM0000018NY000X · RM0000018O0000X',
    ('Power steering pump pulley', 'Shaft with pulley. Center bolt is temporary for the test only. Do not remove the pulley to unbolt the pump.', ''))
_specs('RM0000018NY000X · RM0000018O1000X',
    ('Power steering suction port union', 'One bolt. Fit a fresh O-ring lubricated with power steering fluid.', '12'),
    ('Power steering pump cam ring', 'Seat to aligned index holes with inscribed mark outward, toward the rear housing.', ''),
    ('Power steering pump side plate', 'Replace both front housing and side plate O-rings. Align side plate hole to front housing.', ''))
_specs('RM000001902000X',
    ('Power steering pump shaft seal', 'Press in the correct direction per the illustration with SST 09950-60010 and 09950-70010. Lubricate new lip with steering fluid.', ''))
_specs('RM0000018NY000X · RM0000018NX000X · RM0000018O1000X',
    ('Power steering pump rotor and vanes', 'Inscribed face outward. Use new snap ring and fit ten plates with rounded ends outward.', ''))
_specs('RM0000018O0000X · RM0000018O1000X · RM000001F8W000X',
    ('Power steering pump rear housing', 'Four bolts. Coat fresh gasket in steering fluid. For rotating torque the bench text gives 0.3 N·m maximum, the table 0.28 N·m. Confirm before judging the pump.', '22'))
_specs('RM0000018MT000X · RM0000018NY000X · RM0000018NZ000X',
    ('Power steering air control valve', 'On the pressure tube at the pump. No separate valve torque confirmed. Check Toyota data for the installed fitting.', ''))
_specs('RM0000018NY000X · RM0000018NZ000X · RM0000018NW000X',
    ('Power steering idle-up hoses', 'Two vacuum hoses at the pressure tube valve. Label both before releasing clips.', ''),
    ('Power steering suction hose', 'Reservoir to suction port. Spring clips. See pump diagram for correct identification.', ''))
_specs('RM0000018NW000X · RM0000018NY000X · RM000001F8X000X · RM0000018O2000X',
    ('Power steering pressure hose', 'Fresh seals. Seat stopper against pump body before tightening. Step 2 and pump diagram specify 50 at pump. Summary lists 56. Verify the installed tube before assembly.', 'pump bolt 50, gear bolt 42'))
_specs('RM0000018O4000X · RM0000018O2000X · RM000001F8X000X',
    ('Power steering return hose', 'Rack to cooler section. Stop and confirm Toyota SST setup before installation. Gear plate lists 44 direct and 40 with SST. Installation step 4 lists 50 with SST.', ''))
_specs('RM000001BZB000X · RM0000018MT000X',
    ('Power steering oil cooler return hose', 'Cooler outlet to reservoir inlet. Secure both spring clips.', ''))
_specs('RM0000018RX000X · RM000001ADP000X · RM0000018O4000X · RM0000018O2000X',
    ('Tie rod end', 'Castle nut at knuckle arm. Advance up to 60° to align new cotter pin. Locknut after toe adjustment.', 'castle nut 122, locknut 55'))
_specs('RM0000018O4000X · RM0000018O2000X',
    ('Steering gear', 'Two new bolt, nut and washer sets. Tube clamp separately.', 'gear mounts 120, tube clamp 18'),
    ('Steering gear bolts', 'Replace both mounting bolts, nuts and washers.', '120'))
_specs('RM0000018O4000X · RM0000018O7000X',
    ('Steering rack boot', 'New inner clamp tightened with pliers. Fit outer clip. Keep vent clear and boot untwisted.', ''),
    ('Steering rack end', 'Counterhold rack. Align and stake a new claw washer. Step 12 pairs 380 mm with an incorrect inch conversion. Confirm tool length and orientation before using SST 09922-10010.', '132 direct, 99 with specified SST setup'),
    ('Steering turn pressure tubes', 'Two crossover tubes. Four unions, new seals. SST 09023-38201 parallel to a 300 mm wrench for the reduced value.', '24.5 direct, 23 with specified SST setup'))
_specs('RM0000018O4000X · RM0000018O7000X · RM000001F8X000X',
    ('Steering rack guide', 'Bench preload procedure only. 25 is initial, then return 19° and adjust by measured turning preload. Plate says 70 direct, 51 with SST. Step 11 says 52 and disagrees on wrench length. Confirm setup with Toyota.', ''))
_specs('RM0000018O7000X',
    ('Steering control valve', 'Bearing guide nut with SST 09631-20060 and a new lubricated O-ring.', '24.5'),
    ('Steering control valve housing', 'Two bolts. Align matchmarks and renew lubricated O-ring.', '18'))
_specs('RM0000018NJ004X · RM0000018O2000X',
    ('Steering wheel', 'Set nut with wheel and shaft marks aligned and spiral cable centered. Follow SRS precautions.', '50'))
_specs('RM000001BGJ001X · RM000001BGG001X',
    ('Steering wheel pad (airbag)', 'Two captive T30 screws. Use SRS procedures before any work on the pad.', '8.8'))
_specs('RM000001BYF002X',
    ('Steering main shaft', 'Upper intermediate shaft pinch bolt at the main shaft. Retain matchmarks.', '34'),
    ('Steering lock and ignition switch', 'Upper bracket and clamp use two new tapered-head bolts tightened until heads break off. See step 11 for separate lock bolts.', ''))
_specs('RM0000018NM004X · RM0000018NJ004X',
    ('Steering shaft lower joint', 'No.2 intermediate shaft to valve shaft, pinch bolt B. Align marks.', '34'),
    ('Steering intermediate shaft', 'No.2 shaft. Bolts C at yoke, B at valve, then A at yoke in Toyota’s illustration.', '34 each'))
_specs('RM0000018NJ004X',
    ('Steering sliding yoke', 'Pinch bolts C and A in Toyota’s No.2 shaft illustration.', '34 each'),
    ('Steering column', 'Four retaining nuts. Follow SRS precautions.', '25'))
_specs('RM000001BYC002X · RM0000018NJ004X',
    ('Steering column hole cover', 'Four bolts', '13'))
_specs('RM000001BYF002X · RM000001BYC002X · RM000001F82000X',
    ('Steering telescopic motor', 'Two bolts. Reassembly step 12 and component sheet 4 list 9.0, summary 8.8. Both show 78 in·lbf.', '9.0'))
_specs('RM000001BYF002X · RM000001BYC002X',
    ('Steering tilt motor', 'Fit new support bushes and E-rings. Two tilt steering bolts.', '20'))
_specs('RM000001ADV000X · RM000001ADW000X',
    ('Front wheelhouse shield, forward', 'Removable forward splash seal. Retain its clips.', ''),
    ('Front wheelhouse shield, aft', 'Removable rear section of the front wheelhouse splash seal.', ''),
    ('Front wheelhouse shield clips', 'Release from the apron without tearing the seal. Replace damaged clips.', ''))
_specs('RM000001AE9000X · RM000001AE8000X · RM000001EH4000X · RM0000018RX000X',
    ('Front lower suspension arm', 'Pivot torque on hold. Verify the 167 versus 230 N·m conflict before loosening the arm. New cotter pin at lower ball joint.', 'ball-joint nut only 159'))
_specs('RM000001AE4000X · RM000001AE3000X · RM0000018RX000X · RM000001AE0000X',
    ('Front upper suspension arm', 'Mark both cams. Torque their nuts after the suspension settles. Use a new cotter pin at the upper ball joint.', 'cam nuts 98, ball-joint nut 110'))
_specs('RM000001ADX000X · RM000001ADY000X',
    ('Torsion bar torque arm', 'Front torque arm hardware, one bolt and two nuts. The height adjuster is a separate setting.', '225'))
_specs('RM000001AEC000X · RM000001AEB000X',
    ('Front stabilizer bar bracket', 'Use two new bolts per bracket. Toyota marks the bracket bolts non-reusable.', '18'))
_specs('RM000001AEC000X · RM000001AEB000X · RM000001EH4000X',
    ('Front stabilizer link', 'Nut through the front cushions and bolt into lower arm.', 'nut 25, lower bolt 52'),
    ('Front stabilizer bar', 'Two clamps to frame, two new bolts each. Link hardware has separate settings.', 'brackets 18'))
_specs('RM0000018RX000X · RM0000018RH000X',
    ('Steering knuckle', 'Ball-joint nuts with new cotter pins. Confirm joint seating before tightening.', 'upper 110, lower 159'),
    ('Steering knuckle arm', 'Clean both bolts and holes, apply Toyota or ThreeBond 1324 as specified.', '147'))
_specs('RM000001AEO000X · RM000001AEN000X',
    ('Rear upper control arm', 'Two new nuts at frame and axle. Torque after the suspension settles.', 'both 150'))
_specs('RM000001AER000X · RM000001AEQ000X',
    ('Rear lower control arm', 'Two new nuts at frame and axle. Torque after the suspension settles.', 'both 150'))
_specs('RM000001AEK000X · RM000001AEL000X · RM000001EH4000X',
    ('Rear lateral control rod', 'The plate marks the frame nut and axle bolt for replacement. Torque with suspension settled.', 'frame nut 150, axle bolt 149'))
_specs('RM000001AEU000X · RM000001AET000X',
    ('Rear stabilizer bar bracket', 'Two bolts per rear bar bushing bracket, four total.', '18'))
_specs('RM000001AET000X · RM000001AEU000X · RM000001EH4000X',
    ('Rear stabilizer link', 'Upper cushion and retainer stack and lower pivot through the bar. Fit new nuts as specified.', 'upper 15, lower 26'))
_specs('RM000001AET000X · RM000001AEU000X',
    ('Rear stabilizer link bracket', 'Rear link support on the body, two bolts each side.', '18'))
_specs('RM000001BI2000X · RM000001BI0000X',
    ('Rear follow spring', 'Follow spring bolt at the frame. Support the axle and follow the AHC procedure.', '28'))
_specs('RM0000018S4000X · RM0000018S3000X',
    ('Rear axle brake tube', 'Brake line flare at the rear caliper hose bracket only. The adapter setting is specific to the illustrated tool.', '15 direct, 14 with SST 09023-00101'))
_specs('RM0000018S4000X · RM000001EZE000X',
    ('Rear brake flexible hose', 'Confirm the frame-to-axle hose flare torque. The cited rear shaft and brake values cover other joints.', ''))
_specs('RM000001EH6000X · RM000001ADX000X',
    ('Front hub nuts', 'Five wheel nuts per wheel, clean and dry. Tighten in a star pattern with a torque wrench.', '131'))
_specs('RM000001EH6000X · RM000001BI2000X',
    ('Rear hub nuts', 'Five wheel nuts per wheel, clean and dry. Tighten in a star pattern with a torque wrench.', '131'))
_specs('RM000001ADB000X · RM000001ADC000X · RM000001EH2000X',
    ('Front suspension crossmember', 'No. 3 frame beam. Support the differential independently. Four nuts to frame and one transverse bolt through support.', 'frame nuts 68, support bolt 186'))
_specs('RM0000018QQ000X · RM000001EQF000X',
    ('Transfer front output shaft', 'Four nuts securing front propeller shaft at transfer, with washers. Align matchmarks. No central fastener setting here.', 'flange nuts 80'))
_specs('RM000001AMC000X · RM000001EQF000X',
    ('Transfer rear output flange', 'Four nuts securing rear propeller shaft at transfer, with washers. Align matchmarks. No central fastener setting here.', 'flange nuts 106'))
_specs('RM000001ADZ000X · RM000001ADX000X · RM000001DWA000X · RM000001A55000X',
    ('Torsion bar spring', 'Loaded splines. Mark both ends and side, record A and unload the adjuster fully before removal. Restore index, check ride height and alignment.', ''))
_specs('RM000001ADZ000X · RM000001ADX000X · RM000001DWA000X',
    ('Torsion bar anchor arm', 'Align matchmarks on a reused bar. A new bar uses the illustrated A and B dimensions. Set ride height after the suspension settles.', ''),
    ('Torsion bar adjusting bolt', 'Set by measurement. Record A before unloading, B after unloading. See step 2 for new or reused bar, then check AHC neutral pressure where fitted.', ''))
_specs('RM000001AEU000X · RM000001EH4000X',
    ('Rear stabilizer bar', 'Two clamps to axle, two bolts each. Link hardware has separate settings.', 'brackets 18'))
_specs('RM000001BI2000X · RM000001BI0000X · RM000001BI1000X',
    ('Rear coil spring', 'Seated. Support frame and axle, release AHC pressure as directed, control spring load and check the end position against the plate.', ''),
    ('Rear spring insulator', 'Seated. Support frame and axle, release AHC pressure as directed, control spring load and check the end position against the plate.', ''))
_specs('RM000001ADP000X · RM000001EH4000X',
    ('Front bump stopper', 'Suspension stop. No value confirmed. The steering stop in the alignment article is a different fastener.', ''))
_specs('RM000001BI1000X · RM000001BI2000X · RM000001EH4000X',
    ('Rear bump stopper', 'Separate from the follow spring inside the coil. Confirm the stopper nut with Toyota before service.', ''))
_specs('RM0000019ZD000X · RM0000019ZC000X · RM0000019ZF000X',
    ('Brake booster pump motor', 'Depressurize as directed before work. Two pump bolts plus separate brackets. No pump mounting torque confirmed.', ''))
_specs('RM0000019ZF000X · RM0000019ZC000X',
    ('Brake booster pump brackets', 'No. 1 pump bracket uses one bolt and No. 2 uses two. Stop before setting the separate accumulator bracket. RM0010U step 4(f) gives an A + B metric limit below either required gap and inconsistent with the inch limit. Confirm corrected joint clearances and torque with Toyota for this VIN.', ''))
_specs('RM0000018DJ000X · RM0000018DG000X · RM000001F1J000X',
    ('Stop light switch', 'Adjust at pedal, secure locknut and check stop lights. Switch clearance 1.9 mm. The pushrod locknut is a separate joint.', ''))
_specs('RM0000019JX000X · RM000001A55000X · RM000001A6G000X',
    ('Yaw rate and deceleration sensor', 'Confirm mounting orientation and fastener setting before service. Clear and calibrate the yaw and deceleration zero points after replacement.', ''))
_specs('RM000000SJW002X · RM000001F9W000X',
    ('Oil filter bracket', 'Fit a new gasket. Two bolts and one nut carry the filter bracket, cooler and compressor stay. Cooler center union is separate.', '18'))
_specs('RM000000SMJ003X · RM000000SMG003X · RM000000SMF003X · RM000001F96000X',
    ('Crankshaft', 'Match five caps. Inspect all ten bolts before reuse. Lightly oil threads and under heads. Follow the sequence in step 8, mark and check rotation.', 'main cap bolts 27 then 90°'))
_specs('RM0000017FV001X · RM0000018KD000X · RM0000019J4000X',
    ('Engine coolant temperature sensor', 'New gasket. Install in a cool, drained system. Refill and check for coolant leaks.', '20'))
_specs('RM000001ANQ000X · RM000001ANO000X · RM0000018Y4000X · RM0000018Y5000X',
    ('Fuel pump plate and sender gauge', 'New gasket under the suction plate. See Fuel tank vent tube set plate for its eight bolts. No separate sender screw torque shown.', ''))
_specs('RM000000SJY002X · RM000000PXS002X',
    ('Oil pump drive rotor', 'Matched rotor set. Both marks face the pump cover. Check tip, side and body clearances before installation.', ''),
    ('Oil pump driven rotor', 'Matched rotor set. Both marks face the pump cover. Check tip, side and body clearances before installation.', ''))
_specs('RM000000SJY002X · RM000000PXS002X · RM000000PXQ002X',
    ('Oil pump relief valve', 'Oil the valve and check free movement in its bore. Fit valve, spring and plug in that order.', ''))
_specs('RM000000PXR002X · RM000000PXS002X · RM000000PXQ002X',
    ('Oil pump relief spring', 'Control spring load when removing the plug. Fit spring between the relief valve and threaded plug.', ''))
_specs('RM000000PXS002X · RM000000PXQ002X · RM000001F9W000X',
    ('Oil pump relief plug', 'Threaded plug retaining the relief valve spring in the engine oil pump.', '49'))
_specs('RM000000SMJ003X · RM000000SMG003X · RM000000SMF003X',
    ('Connecting rod 1', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 2', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 3', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 4', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 5', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 6', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 7', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'),
    ('Connecting rod 8', 'Match the cap, confirm direction and inspect both bolts before reuse. Lightly oil threads and under heads. Alternate in passes, mark and check rotation.', 'cap bolts 24.5 then 90°'))
_specs('RM000000SMJ003X · RM000000SMG003X',
    ('Piston 1', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 2', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 3', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 4', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 5', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 6', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 7', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''),
    ('Piston 8', 'Oil the pin and use two new snap rings. Check the bank and piston front mark against the rod mark in step 4 before assembly.', ''))
_specs('RM000001A8Y000X · RM000001AAA000X · RM0000019Z6000X · RM000001FZ6000X',
    ('Front seat cushion frame', 'Four bolts to the adjuster plus wire clamps. These are separate from the four floor bolts.', '21'),
    ('Front seat cushion', 'Four cushion-to-adjuster bolts. Follow SRS precautions and protect seat wiring. Use the pre-January 2006 seat article.', '21'))
_specs('RM0000019Z4006X · RM0000019Z6000X · RM000001FZ6000X · RM0000018UO000X',
    ('Front seat track covers', 'Four claw-retained covers per seat. Protect the trim with a taped screwdriver.', ''),
    ('Front seat mounting bolts', 'Four bolts into the floor. Connect all seat harnesses before tightening. Observe the SRS precautions.', '42'),
    ('Front seat adjuster', 'Four seat-to-floor bolts. Ignition off, disconnect battery negative and wait at least 90 seconds before unplugging the seat. Protect SRS wiring.', '42'))
_specs('RM000001A8Y000X · RM000001AAA000X · RM000001FZ6000X · RM0000019Z6000X',
    ('Front seatback frame', 'Four bolts secure the complete seatback to the adjuster. Maintain the original restraint wiring path.', '43'),
    ('Front seat back', 'Four bolts to the adjuster. Where fitted, keep the airbag lead in the specified path and use the separate cover clamp setting.', '43'))
_specs('RM0000018ZT001X · RM0000018ZV003X · RM000001A8Y000X · RM000001FDL000X',
    ('Front seat inner belt', 'Buckle bolt to front seat. Isolate SRS before removal. Refit the wire clamp and connector.', '42'))
_specs('RM0000018ZX001X · RM000001B22001X · RM0000018ZV002X · RM000001FDL000X',
    ('Front seat outer belt', 'SRS pretensioner. Isolate battery negative and wait at least 90 seconds. Never install a used or dropped unit. Keep wiring clear.', 'upper retractor 5, lower retractor and shoulder anchor 42'))
_specs('RM000001A8Y000X · RM000001AAA000X · RM000001FZ6000X',
    ('Front seat armrest', 'Single pivot bolt with bushing at the front seatback.', '37'))
_specs('RM000001A8Y000X · RM000000VPS008X · RM0000019Z6000X · RM0000018UO000X',
    ('Seat side airbag (if equipped)', 'Seatback module. Isolate SRS before work. The two 4.7 N·m bolts in step 5 secure the cover clamps only. Never probe the inflator.', ''))
_specs('RM000001B22001X · RM0000018ZX001X · RM000001FDL000X · RM0000018ZV002X',
    ('Center pillar garnish, upper', 'Trim retainers. For the shoulder anchor and adjuster-to-body bolts, use the front belt illustration. Isolate SRS before belt service.', 'belt anchors only 42'))
_specs('RM000001ATU001X · RM000001ATW001X · RM000001BGL001X · RM000001FPC000X',
    ('Instrument panel', 'Six bolts and two nuts for the safety pad. Two separate bolts secure the passenger airbag to the beam. Follow the SRS isolation and warning light checks.', 'airbag-to-beam bolts only 20'))
_specs('RM000001BGL001X · RM000001FPC000X · RM000001BGO001X · RM0000018UO000X',
    ('Front passenger airbag', 'SRS precautions required. Three nuts to panel, two bolts to reinforcement. Protect the strap and wiring. Check SRS lamp after installation.', 'panel nuts 6.0, reinforcement bolts 20'))
_specs('RM000001FZ6000X · RM000001A8U001X · RM000001A8U000X',
    ('Rear No.1 seat back', 'Four bolts to the reclining adjusters per seat section. Verify side before tightening.', 'left 41, right 37'))
_specs('RM000001FZ6000X · RM000001A8N000X · RM000001A8S000X · RM000001A8U001X · RM000001A8U000X',
    ('Rear No.1 seat cushion', 'Two fasteners per reclining adjuster at the cushion frame. Hinge-to-floor bolts have their own specification.', 'adjusters left 41, right 37'))
_specs('RM000001A8U001X · RM000001904001X · RM000001FDL000X',
    ('Rear No.1 seat inner belt', 'Second-row left section, buckle and anchor at seat lock. Verify the separate right-section bolt before service.', 'left section only 42'))
_specs('RM000001A8S000X · RM000001A8U000X · RM000001FDL000X · RM000001904001X',
    ('Rear No.1 seat inner belt R', 'Hold for confirmation. RH seat plate and step 19 show 43 N·m. The general belt page lists 42 without identifying this RH seat fastener.', ''))
_specs('RM000001905001X · RM000001FDL000X · RM0000018ZZ002X · RM00000195D001X',
    ('Rear No.1 seat outer belt', 'Second-row outboard belt. Check the reel, shoulder and floor anchors and the shoulder height adjuster. Verify locking after assembly.', 'each 42'),
    ('Rear No.2 seat outer belt', 'Third-row outboard belt. Check locking after installation.', 'retractor, shoulder and floor anchors 42'))
_specs('RM000001A8U001X · RM000001904001X · RM000001DGU000X · RM000001A8N000X',
    ('Rear No.1 seat center belt', 'Integrated in LH seatback. Use step 11 for recline detector alignment. Confirm locking upright and folded as directed.', 'reel nuts and guide bolts 42, detector screws 3.9'))
_specs('RM000001A8U001X · RM000001A8N000X',
    ('Rear No.1 seat center armrest', 'Two armrest nuts, two hinge-cover screws and two hinge bolts. No armrest setting confirmed for this row.', ''))
_specs('RM000001904001X · RM000001FDL000X',
    ('Child restraint tether bracket', 'Three separate top tether locations on the floor behind row two. One bolt per bracket. Lower anchors are separate.', '27'))
_specs('RM000001BSF000X · RM000001BSE000X · RM000001FZ6000X',
    ('Rear No.2 seat back', 'Four bolts at the seatback reclining adjusters per third-row section.', '41'),
    ('Rear No.2 seat leg', 'See step 10 illustration. Two bolts A and two B at the leg adjuster. The three adjacent nuts have no setting here.', 'A 18, B 37'),
    ('Rear No.2 seat outer leg', 'See step 10 illustration. Two bolts A and two B at the leg adjuster. The three adjacent nuts have no setting here.', 'A 18, B 37'),
    ('Rear No.2 seat reclining adjuster', 'Two bolts per reclining adjuster at the cushion frame. The leg adjuster uses separate A and B values.', 'reclining adjuster bolts 41'),
    ('Rear No.2 seat cushion', 'Two bolts per reclining adjuster at the cushion frame. The leg adjuster uses separate A and B values.', 'reclining adjuster bolts 41'))
_specs('RM000001904001X · RM000001FDL000X · RM000001BSF000X',
    ('Rear No.2 seat inner belt', 'Shared anchorage. One retaining nut at each third-row inner and center belt assembly.', '42'),
    ('Rear No.2 lap belt', 'Shared anchorage. One retaining nut at each third-row inner and center belt assembly.', '42'))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · RM000001F8Y000X',
    ('Front door window regulator', 'One A and 5 B mounting bolts. Support the glass and control spring load. Apply MP grease to the mechanism and keep the spring dry.', '8.0'))
_specs('RM0000018PB000X · RM000001F8Y000X · RM0000018UT000X',
    ('Front door lock striker', 'Check door fit and linkages first. Adjust the striker and secure both screws. Verify the latch.', '11'))
_specs('RM0000018PD000X · RM0000018PE000X',
    ('Front door service hole cover', 'Pass both control cables and the harness through the cover. Preserve the water barrier and confirm fit before replacing the trim.', ''))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X · RM000001F8Y000X',
    ('Rear door window regulator', 'One A and 3 B mounting bolts. Support the glass and control spring load. Apply MP grease to the mechanism and keep the spring dry.', '8.0'))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X',
    ('Rear door outside handle', 'Two bolts at the outer handle.', '5.0'),
    ('Rear door quarter window', 'Weatherstrip and division bar. Two bolts and one screw secure the division bar. No specific value confirmed.', ''))
_specs('RM0000018PF000X · RM000001F8Y000X · RM0000018UT000X',
    ('Rear door lock striker', 'Check door fit and linkages first. Adjust the striker and secure both screws. Verify the latch.', '11'))
_specs('RM0000018PH000X · RM0000018PI000X',
    ('Rear door service hole cover', 'Pass both control cables and the harness through the cover. Preserve the water barrier and confirm fit before replacing the trim.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM000001F8Y000X',
    ('Front door glass', 'Two bolts to the regulator. Support the glass before disconnecting and lift it out through the belt opening.', '8.0'))
_specs('RM0000018PH000X · RM0000018PG000X · RM000001F8Y000X',
    ('Rear door glass', 'Support glass and disengage the regulator arm from the channel as in step 13. No glass bolt setting confirmed for this design.', ''),
    ('Rear door glass channel', 'Support glass and disengage the regulator arm from the channel as in step 13. No glass bolt setting confirmed for this design.', ''))
_specs('RM00000195D001X · RM00000195E001X',
    ('Quarter window', 'Rear body side glass. Two bolts and two nuts hold the glass. The floor anchor setting in the same article applies only to seat belts.', ''))
_specs('RM000001BG6001X · RM000001BG3001X · RM000001BG9001X',
    ('Sliding roof glass', 'Support the glass while removing four nuts. Align the drive and check glass height and water sealing after assembly. Torque unconfirmed.', ''))
_specs('RM00000195J000X · RM0000008XN005X · RM0000008XM004X',
    ('Front door outside moulding', 'Check the retaining points on the plate. Use fresh double-sided tape in the indicated locations when reusing the moulding.', ''),
    ('Rear door outside moulding', 'Check the retaining points on the plate. Use fresh double-sided tape in the indicated locations when reusing the moulding.', ''))
_specs('RM0000018IK001X · RM0000018IM001X · RM000001FUZ000X · RM0000018UT000X',
    ('Hood lock', 'Two bolts and one nut. Grease the sliding contact with MP grease. Check hood fit, latch and safety catch before driving.', '8.0'))
_specs('RM0000018IM001X · RM0000018IK001X',
    ('Hood lock support', 'The latch has its own two bolts and one nut. No separate support-to-body setting confirmed.', ''))
_specs('RM0000018IN001X · RM0000018IK001X · RM0000018UT000X',
    ('Hood release cable', 'Detach at the lock. Confirm full latch engagement and operation of both release and safety catch after assembly.', ''))
_specs('RM000001ATW001X · RM000001ATU001X',
    ('Hood lock release lever', 'Two screws with the release cable attached. Isolate SRS before instrument panel work.', ''))
_specs('RM0000018W8000X · RM0000018W9000X · RM000001FUG000X',
    ('Rear bumper cover', 'Four side bolts at the extension brackets, then four lower bolts. Locate each group in installation step 1. Rear lamp nuts and receiver hardware are separate.', 'side bolts 19, lower bolts 20'))
_specs('RM0000018WC000X · RM0000018W9000X · RM000001FUG000X',
    ('Rear bumper reinforcement', 'Two bolts at the reinforcement inside the cover. The step reinforcement and extension brackets use separate hardware.', '20'))
_specs('RM0000018WC000X · RM0000018W9000X',
    ('Rear reflex reflector', 'One nut each side securing the reflector to the cover.', '4.9'))
_specs('RM0000018W8000X · RM0000018W9000X',
    ('Rear mud guard', 'Each rear mudguard uses one claw, six screws and one clip. No torque specified in the bumper article.', ''))
_specs('RM0000018W9000X · RM0000018W8000X',
    ('Tow hitch receiver', 'The model shows an accessory below the bumper. Match its label and fitting instructions. The Toyota article shows a different receiver through the cover.', ''))
_specs('RM000001B6T000X',
    ('Side step', 'Full-cover type, plate 2. Four brackets per side. Identify body bolts, body nuts and step bolts before tightening.', 'body bolts 18, body nuts 12, step bolts 5.0'))
_specs('RM000001B6U000X · RM000001FUG000X',
    ('Roof rack side rail', 'Factory three-foot rail. Two front bolts, one center and two rear on each side. Preserve cushions and the center seal.', 'carrier to body 18'),
    ('Roof rack mounting bolts', 'Factory carrier to roof only. On the illustrated rail, fit two bolts at each end and one through the center foot. Check cushions and seal.', '18'))
_specs('RM0000018O8000X · RM000001F8Y000X · RM000000W6T003X · RM000001F96000X',
    ('Hood hinge leaf', 'Hold for confirmation. The hood chapter gives 18 N·m on the hood side. The engine installation procedure gives 13 for those four bolts. Support the hood.', ''))
_specs('RM0000018O8000X · RM000001F8Y000X · RM000000W6T003X',
    ('Hood hinge', 'Body-side hinge. Confirm setting before removal. The hood-side hinge and damper have separate entries.', ''))
_specs('RM0000018ZB000X · RM000001EUH000X · RM000000W6T003X',
    ('Automatic transmission (A750F)', 'Use A750F step 5. Six A bolts and four B bolts at engine. Engine chapter rounds the larger setting differently, to 72 N·m.', 'A 71, B 37'))
_specs('RM0000018ZB000X · RM0000018CW000X · RM000000W6T003X',
    ('Transmission crossmember', 'Support the transmission first. Eight frame bolts and two mount nuts per A750F and HF2A articles. Engine page lists four nuts. Check installed hardware.', 'bolts 50, nuts 74'))
_specs('RM0000018CW000X · RM000001EZC000X · RM0000018ZB000X',
    ('Transfer case protector', 'Three bolts to crossmember. HF2A gives 28 N·m and the transmission article 29. Both print 21 ft·lbf.', 'HF2A 28'))
_specs('RM000001B6U000X',
    ('Roof rack leg cover, front', 'Match the side and position of the cover. Confirm the clips on the fitted rail before removal.', ''),
    ('Roof rack leg cushion, front', 'Match the side and position of the cushion. Inspect for water entry around the mounting locations.', ''),
    ('Roof rack leg cover, center', 'Match the side and position of the cover. Confirm the clips on the fitted rail before removal.', ''),
    ('Roof rack leg cushion, center', 'Match the side and position of the cushion. Inspect for water entry around the mounting locations.', ''),
    ('Roof rack leg cover, rear', 'Match the side and position of the cover. Confirm the clips on the fitted rail before removal.', ''),
    ('Roof rack leg cushion, rear', 'Match the side and position of the cushion. Inspect for water entry around the mounting locations.', ''),
    ('Roof carrier seal', 'Separate seal at the center mounting point under the center leg cushion. Keep the unused opening sealed.', ''))
_specs('RM0000018DV000X · RM0000018DS000X',
    ('Front brake pads', 'Two pins and a clip, plus two pad retainer clips. Renew shims with worn pads. Service one wheel at a time and keep the friction faces clean.', ''))
_specs('RM0000018DP000X · RM0000018DM000X',
    ('Rear brake pads', 'Four pad support plates in the caliper mounting. Renew shims with worn pads. Service one wheel at a time and keep the friction faces clean.', ''))
_specs('RM0000018E0000X · RM0000018E1000X',
    ('Rear brake disc', 'Support the caliper and its mounting together without straining the hose. Matchmark disc to hub. If the parking shoes catch, back off the shoe adjuster and restore the specified clearance afterward.', ''))
_specs('RM000001BCK000X · RM000001BCH000X · RM0000018QE000X',
    ('Front blower motor', 'Three screws and an electrical connector. Disconnect battery negative and wait at least 90 seconds for SRS safety. Check initialization after reconnection.', ''))
_specs('RM0000018QE000X · RM0000018QD000X · RM000001BCR000X',
    ('Blower motor controller', 'One screw and an electrical connector on the blower unit. Toyota calls this the blower motor control relay. Follow the unit access procedure and SRS precautions.', ''))
_specs('RM000000SMR003X',
    ('Camshaft bearing caps', '22 bolts per head. Four new seal washers at positions 1 to 4. Use the illustrated sequence and lubrication instructions.', 'bolts 1 to 20 16, bolts 21 and 22 7.5'),
    ('Camshaft oil feed pipe', 'Fit the oil feed pipe with the bearing caps. Use Toyota’s bolt diagram, locations 1 to 22.', ''),
    ('Camshaft bearing cap seal washers', '4 new per head on cap bolts 1 to 4. Do not oil under those heads. Oil the threads and head seats for 5 to 22.', ''))
_specs('RM0000018T5000X',
    ('Radio receiver bracket L', 'Release connector clamp, 3 screws, 4 bolts. Remove the bracket before the front A/C amplifier.', ''),
    ('Radio receiver bracket R', 'Release connector clamps, 1 screw, 2 bolts. Remove after the display.', ''),
    ('Radio receiver', 'Navigation. Pull the stack as a unit after removing the registers, 4 bolts and 7 clips. Disconnect the connectors, then separate the brackets, amplifier, display and control panel on the bench.', ''),
    ('Front A/C amplifier', '2 screws on back of navigation display after LH bracket.', ''),
    ('A/C control assembly', 'Lower integration panel, navigation. Disconnect the harness and remove the stack before separating this panel from the radio.', ''))
_specs('RM0000018T5000X / RM0000018T2000X',
    ('Multi-display (navigation)', '2 screws and 2 bolts after the amplifier. Cycle ignition ON then OFF twice after reconnection for display initialization.', ''))
_specs('RM0000018T6000X',
    ('Integration control board', 'See the illustrated separation order for screws and connector clamps. Use the navigation version.', ''),
    ('Integration control housing', 'Release connector clamps. 2 screws at the board. See the navigation illustration for the additional hardware.', ''),
    ('Integration control knobs', 'Lower panel, navigation. Protect trim and switches with a taped tool.', ''))
_specs('RM000000PXS002X',
    ('Oil pump body cover', '10 screws. Fit the rotor set with both marks facing the cover.', '10'))
_specs('RM000000SJX002X',
    ('Front crankshaft oil seal', 'New seal. Grease the lip with MP grease and fit flush to the pump body using the specified driver. Protect the crankshaft surface.', ''))
_specs('RM0000018RX000X',
    ('Front upper ball joint nut and cotter pin', 'Castellated nut. Use a new cotter pin. If the holes do not align, tighten up to 60° further.', '110'),
    ('Front lower ball joint nut and cotter pin', 'Castellated nut. Use a new cotter pin.', '159'))
_specs('RM000001AE1000X',
    ('Front upper ball joint dust cover', 'Lubricate with the boot kit grease. Fit a new dust cover and retaining wire.', ''))
_specs('RM000001AE2000X',
    ('Front upper ball joint stud', 'Integral to the arm. Shown separately so the joint can pivot. Inspect per the arm procedure.', ''))
_specs('RM000001AE6000X',
    ('Front lower ball joint dust cover', 'Lubricate with the boot kit grease. Fit a new dust cover and retaining wire.', ''))
_specs('RM000001AE7000X',
    ('Front lower ball joint stud', 'Integral to the arm. Shown separately so the joint can pivot. Inspect per the arm procedure.', ''))
_specs('RM0000018S1000X',
    ('Steering knuckle oil seal', 'Press in a new seal with the specified SST. Apply MP grease to its lip.', ''),
    ('Steering knuckle bush', 'Install a new bearing and bush using the illustrated drivers. Use the specified synthetic oil and lithium soap base chassis grease, NLGI No. 1.', ''))
_specs('RM000001DTW000X',
    ('AHC control valve cover', '4 bolts. Replace the cover gasket.', '4.4'),
    ('AHC control valve gasket', 'Replace after removing the cover.', ''))
# End of service article references.
_specs('RM0000019ZC000X · RM0000019ZE000X · RM0000019ZF000X',
    ('Brake booster pump wire','4 screws. Replace the wire after removal.',''))
_specs('RM0000018PB000X · RM0000018PC000X · RM000001F8Y000X',
    ('Front door hinge, upper', 'Two bolts on the body side. Support and align the door. Use the separate door-side specification for the leaf.', 'body 23'),
    ('Front door hinge leaf, upper', 'Two door-side hinge bolts. Support and align the door and verify the latch. The body attachment has a separate setting.', 'door 26'),
    ('Front door hinge, lower', 'Two bolts on the body side. Support and align the door. Use the separate door-side specification for the leaf.', 'body 23'),
    ('Front door hinge leaf, lower', 'Two door-side hinge bolts. Support and align the door and verify the latch. The body attachment has a separate setting.', 'door 26'))
_specs('RM0000018PF000X · RM0000018PG000X · RM000001F8Y000X',
    ('Rear door hinge, upper', 'Two nuts on the body side. Support and align the door. Use the separate door-side specification for the leaf.', 'body 23'),
    ('Rear door hinge leaf, upper', 'Two door-side hinge bolts. Support and align the door and verify the latch. The body attachment has a separate setting.', 'door 26'),
    ('Rear door hinge, lower', 'Two bolts on the body side. Support and align the door. Use the separate door-side specification for the leaf.', 'body 23'),
    ('Rear door hinge leaf, lower', 'Two door-side hinge bolts. Support and align the door and verify the latch. The body attachment has a separate setting.', 'door 26'))
_specs('RM000001ATW001X · RM000001ATU001X · RM0000018UO000X',
    ('Pillar assist grip', 'Two screws under two plugs on the A-pillar. Ignition OFF, disconnect battery negative and wait at least 90 s for SRS before work.', ''))
_specs('RM000001ATW001X · RM000001ATU001X · RM000001CM4000X · RM0000018UO000X',
    ('Front pillar garnish', 'Remove the assist grip first. Protect the trim with a taped tool and keep the curtain deployment path clear. Follow SRS precautions.', ''))
_specs('RM0000018PC000X · RM000001F8Y000X',
    ('Front door check', 'Arm with sliding check mechanism. Support the door and control its travel while the check is disconnected.', 'door nuts 5.0, body bolt 27'),
    ('Front door check bracket', 'Pivot attachment at body pillar. Keep the door supported. The two smaller nuts at the door are separate.', 'body bolt 27'),
    ('Front door check guide', 'Two flange nuts secure the sliding guide to the door. Inspect the panel around the studs for cracks. The single pillar bolt is separate.', 'door nuts 5.0'))
_specs('RM0000018PC000X',
    ('Front door check cover', 'Clip-on cover over the body attachment. Support the door if detaching the check. Match the cover to the correct side.', ''))
_specs('RM0000018PG000X · RM000001F8Y000X',
    ('Rear door check', 'Arm with sliding check mechanism. Support the door and control its travel while the check is disconnected.', 'door nuts 5.0, body bolt 27'),
    ('Rear door check bracket', 'Pivot attachment at body pillar. Keep the door supported. The two smaller nuts at the door are separate.', 'body bolt 27'),
    ('Rear door check guide', 'Two flange nuts secure the sliding guide to the door. Inspect the panel around the studs for cracks. The single pillar bolt is separate.', 'door nuts 5.0'))
_specs('RM0000018PG000X',
    ('Rear door check cover', 'Clip-on cover over the body attachment. Support the door if detaching the check. Match the cover to the correct side.', ''))
_specs('RM0000019Z7000X · RM000001A8Y000X · RM000001AAA000X · RM000001BCS001X',
    ('Front seat back board', 'Remove the head restraint. Release both upper claws, then lift the board off its two lower hooks. See step 2.', ''),
    ('Front seat cushion shield', 'Remove the two knobs and four screws. Support the panel to disconnect both switches.', ''),
    ('Front seat inner shields', 'Buckle first. Inner trim uses three screws. Rail protector and No.1 inner shield each have a screw. Release protector claws.', ''),
    ('Power seat switch knobs', 'Two push-fit knobs. Use a taped screwdriver after removing the seatback board.', ''),
    ('Power seat switch', 'Three screws from the back of the outer cushion shield.', ''),
    ('Lumbar support switch', 'Two screws from the back of the outer cushion shield.', ''),
    ('Front seat lumbar adjuster', 'Two bolts and a spacer at the seatback frame. Take care around the airbag module and harness.', ''),
    ('Front seat heater mat', 'Secured to cushion cover. Use the illustrated attachment method. Metal substitute fasteners can damage the heater.', ''),
    ('Front seatback heater', 'Secured to seatback cover. Follow the separate SRS cover procedure. Do not substitute metal fasteners.', ''),
    ('Front seat wire', 'Seat harness and clamps. Isolate battery negative and wait at least 90 s. Protect all restraint connectors.', ''),
    ('Seat No.2 wire', 'Separate lead to the lumbar adjuster. Use the pre-January 2006 routing. Observe SRS precautions.', ''))

_specs('RM000001CM3000X · RM000001CM4000X · RM000001CM2000X',
    ('Tail gate scuff plate', 'Rear mat set plate at the cargo sill. Five screws and retainers. Protect the surface with a taped trim tool.', ''),
    ('Center assist grip', 'Over rear door. On curtain-equipped trucks the adjustable anchor comes off before this grip. Follow the illustrated headliner and SRS sequence.', ''),
    ('Seat belt shoulder adjuster', 'Adjustable anchor behind upper center garnish. Two body bolts. Isolate SRS. Inspect belt and lock operation when complete.', 'each 42'))
_specs('RM0000018ZV002X · RM0000018ZX001X · RM000001B22001X',
    ('Seat belt shoulder cover', 'Cap over the turning loop fastener. Follow the SRS precautions before belt work.', ''),
    ('Seat belt lap anchor cover', 'Cap at the outer anchor. See the belt components diagram. Do not disassemble the retractor.', ''),
    ('Center pillar lower cover', 'Release with a taped screwdriver. Ignition off, isolate battery negative and wait at least 90 seconds before SRS work.', ''),
    ('Center pillar garnish, lower', 'Release the front and rear scuff plates and opening weatherstrips, then the lower cover and garnish. Follow SRS precautions first.', ''))

_specs('RM0000018PY000X · RM0000018PZ000X · RM0000018Q0000X · RM0000018Q1000X',
    ('Rear heater radiator', 'Withdraw the radiator from the case. The two separate extension pipes have clamps, screws and non-reusable O-rings.', ''),
    ('Rear heater duct', 'One bolt and one screw under the carpet. Isolate SRS before removing seats or trim.', ''),
    ('Rear heater inlet cover','Three screws after the inlet sensor is removed. The separate heater case halves use four screws and three holding springs.',''),
    ('Rear heater power transistor','Two screws after disconnecting the lead.',''),
    ('Rear heater inlet temperature sensor','One screw on the intake cover.',''),
    ('Rear heater blower motor','Separate the cases, remove the fan nut, then the motor screws.',''),
    ('Rear air mix servomotor','Three screws. Separate the linkage carefully.',''),
    ('Rear heater unit case', 'Rear heater assembly held by three bolts. Isolate SRS before seat removal. Follow the complete disassembly sequence for the housing halves.', ''))
_specs('RM000001B6U000X · RM000001FUG000X · OM60B63U',
    ('Roof rack cross bars', 'Factory rack. Keep both moonroof stops in place. Loosen the upper and side knobs to slide. Tighten side knobs first, then upper knobs. Push and pull to verify. Owner’s manual pp. 218 to 220.', ''))
_specs('RM000001B6U000X · RM000001FUG000X',
    ('Roof rack reinforcement, front', 'The front pad sits on the No.2 reinforcement. Keep the shorter reinforcing plate at the front. Torque applies only to the carrier bolts.', ''))
_specs('RM000001B6U000X',
    ('Roof rack reinforcements, center and rear', 'No.1 reinforcements below the center and rear cushions. The forward center hole receives a seal. Check the actual mounting pattern.', ''))
_specs('RM00000196Z000X · RM000001971000X · RM000001970000X',
    ('Roof drip side finish moulding', 'Use the moulding tool to release the claws. Leave the bonded No.2 clips on the roof. The three blank inserts in the drip trim drawing cover openings without carrier feet.', ''),
    ('Roof drip moulding clips', 'Eight No.2 clips per side in the figure. Replace any clip detached from the body. Follow the adhesive removal, cleaning and temperature limits in step 1.', ''))
_specs('RM0000018PS000X · RM0000018PT000X · RM000001CM4000X · RM0000018UO000X',
    ('Rear cooler air duct', 'No.1 duct at right rear. Follow the cooling unit procedure. Step 9 separates three roof lining clips from five duct clips. Use the SRS precautions before disturbing pillar trim.', ''))
_specs('RM000001CM3000X · RM000001CM4000X · RM0000018UO000X',
    ('Rear A/C duct and registers', 'No.2 transverse assembly and three rear grilles. Four screws per grille. Follow roof lining removal before releasing registers. Follow SRS precautions.', ''),
    ('Rear A/C side register', 'Four screws per register above a rear side door. Follow roof lining removal before releasing registers. Follow SRS precautions.', ''),
    ('Rear cooler air duct, roof branch', 'No.3 RH and No.4 LH feed the side registers above the liner. Match duct shape to the installed side. Observe SRS precautions around curtain units.', ''),
    ('Assist grip, front', 'Roof grip above the door. Attachment under the two covers depends on curtain airbag fit. Check the correct inset and follow SRS precautions before disturbing trim.', ''),
    ('Assist grip, rear', 'Roof grip above the door. Attachment under the two covers depends on curtain airbag fit. Check the correct inset and follow SRS precautions before disturbing trim.', ''),
    ('Assist grip, third row', 'Rear roof grip. Two plugs and two screws in the garnish removal step. Use a taped tool and follow the SRS precautions.', ''))
_specs('RM000001BG5001X · RM000001BG6001X · RM000001BG7001X · RM000001BG3001X',
    ('Sliding roof sunshade', 'Inside the sliding roof housing. Remove the rear drip channel and the two stoppers before withdrawing the shade. Protect the guide surfaces and follow the roof procedure.', ''))

T['Brake tube junction'] = ('One bolt and two independent pipe passages. Confirm all fitting specifications on the truck.', '', 'Toyota U.S. EPC 4708 · 473124B')
T['Front brake hose bracket'] = ('Clip and bolt at the frame end. The 28 N·m setting applies only to the hose bracket at the knuckle.', '', 'RM0010U RM0000018RP000X · Toyota U.S. EPC 4708 · 473124B')
T['Rear axle brake hose bracket'] = ('Two clips on the axle support. Verify the stay bolt torque for this specific attachment.', '', 'Toyota U.S. EPC 4708 · 473124B')
T['Rear caliper hose bracket'] = ('Retaining clip at the wheel end of the axle pipe. Refer to the rear axle pipe for its flare torque.', '', 'RM0010U RM0000018S4000X')
_specs('RM000001CM3000X · RM000001CM4000X · RM0000018PT000X · RM0000018UO000X',
    ('Roof headlining', 'Support the lining. Observe SRS precautions around the pillars and curtain shields. Follow the full sequence before releasing the three clips behind the rear trim at step 40.', ''))
_specs('RM000001CM3000X · RM000001CM4000X · RM0000018PT000X',
    ('Roof headlining rear trim', 'Five catches shown at step 1. Protect the trim with a taped tool. The three separate lining clips behind it retain the headlining.', ''))
_specs('RM000001CM3000X · RM000001CM4000X · OM60B63U',
    ('Sun visor', 'Protect the cap with a taped tool. Remove two screws and disconnect the vanity connector. Slide the main visor only when swung to the side.', ''),
    ('Double visor', 'Two screws per side. Remove the main sun visor first. This second blade stays forward when the main visor swings to the side.', ''))
_specs('RM000001CM3000X · RM000001CM4000X',
    ('Visor holder', 'One screw per holder. See the roof lining drawing and removal steps 28 to 32 for the visor order.', ''))
_specs('RM000000V25003X · RM000000V27003X',
    ('Water pump', '5 bolts (35 mm), 2 stud bolts and 1 nut. Tighten in several passes. Use SI values on components plate 5. The alternate units at installation step 1 conflict with that plate.', 'bolts 21, stud bolts and nut 18'),
    ('Water pump gasket', 'New gasket between the casting and the block. Also renew the small O-ring at the bypass pipe.', ''),
    ('Water inlet housing', 'Tighten alternately. Bolt A is 76 mm and B is 22 mm. Check their positions in installation step 2(f).', '18'),
    ('Water inlet housing seal packing', '1282B or equivalent. Follow the pump flange groove drawing. Apply a 2 to 3 mm bead and assemble within 5 minutes. If exceeded, remove and reapply.', ''),
    ('Water inlet housing O-ring', 'Fit a new ring at the round end of the housing. Apply soapy water before seating in the front bypass joint.', ''))
_specs('RM000000V26003X · RM000000V27003X',
    ('Water pump rotor', 'Part of the pump. Replace the assembly if it leaks at the drain hole or the bearing runs roughly or noisily.', ''))
_specs('RM000000V29003X · RM000000V2A003X',
    ('Thermostat', 'Renew the gasket. Set the jiggle valve straight up, within 30° either way.', ''),
    ('Thermostat gasket', 'New around thermostat rim. The inlet is retained by three nuts.', ''),
    ('Water inlet', '3 nuts over the thermostat and new gasket.', '19'))
_specs('RM000000SMR003X',
    ('Water bypass joint, front', '4 nuts, tighten alternately. Fit two new gaskets and reconnect the coolant sensor.', '18'),
    ('Front water bypass joint gaskets', 'Renew both gaskets under the front bypass joint.', ''))
_specs('RM0000017FV001X · RM0000018KD000X',
    ('Coolant temperature sensor gasket', 'Replace with the sensor. Keep clear of hot coolant.', ''))
_specs('RM0000018Q0000X · RM0000018PY000X · RM0000018PZ000X',
    ('Rear heater radiator pipes', 'Two screws and two clamps at the heater core. Replace both O-rings. Slide each hose to the second ridge and refit the retaining clip between the ridges.', ''),
    ('Rear heater pipe O-rings', 'Two new seals at the heater core, each secured with a separate pipe clamp and screw.', ''),
    ('Rear heater pipe grommet', 'Illustrative floor pass-through. Match the boot and seal to the truck.', ''))
_specs('RM000001F96000X · RM000001BPU000X · RM000001BPT000X',
    ('Hood support', 'Upper hood attachment. Secure the hood independently before detaching the support. Match the installed bolt to the standard bolt chart. The body-end torque applies only to the rod end.', ''),
    ('Hood support rod', 'Lower body attachment only. Secure the hood independently. Install the body end before the hood end. Replace the complete support as a unit.', '18'))
_specs('RM0000018O8000X · RM0000018UT000X',
    ('Hood cushion', 'Turn the two adjustable hood cushions to set front-edge height. Verify primary latch and auxiliary catch operation before driving.', ''),
    ('Fender to hood bumper', 'Fixed rubber stop on the fender. Use the separate hood cushions for front-edge height. Check both latches before driving.', ''))
_specs('RM000001A01000X · RM0000019ZZ000X',
    ('Hood to cowl top seal', 'Remove the wiper arms first, then release the seal. Install both louver halves before refitting it.', ''),
    ('Cowl top ventilator louver', 'Remove after the wiper arms and top seal. Remove the left half first and refit the right half first.', ''))
_specs('RM0000019ZZ000X · RM000001A02000X',
    ('Windshield wiper link', 'Six bolts. Engage the linkage claw at the panel. Keep hands clear of the linkage whenever power is connected.', '5.4'))
_specs('RM000001A02000X · RM000001A01000X',
    ('Windshield wiper motor', 'Four motor bolts. Isolate battery negative and wait at least 90 seconds before removal. Keep clear of linkage during powered checks.', '5.4'))
_specs('RM0000019ZZ000X · RM000001A01000X',
    ('Front wiper, driver', 'One arm nut. Keep clear of the mechanism and confirm motor park before fitting arms. Use the step 6 diagram for A (about 40 mm) and B (16 to 26 mm). Resolve the power sequence first. The article lists reconnection after the powered check.', '20'),
    ('Front wiper, passenger', 'One arm nut. Keep clear of the mechanism and confirm motor park before fitting arms. Use the step 6 diagram for A (about 40 mm) and B (16 to 26 mm). Resolve the power sequence first. The article lists reconnection after the powered check.', '20'))
_specs('RM000001AEO000X',
    ('Rear upper control arm heat insulator', 'One bolt to RH upper arm frame bracket', '18'))
_specs('RM0000018PT000X',
    ('Rear cooling unit case', 'Three bolts. Isolate SRS before trim removal. Recover refrigerant before disconnecting lines.', ''),
    ('Rear cooler tube plate', 'At the floor below the rear unit. Slide the plate off both pipes after recovery. Lubricate and install new O-rings.', '10'),
    ('A/C liquid tube, rear, under the floor', 'Underfloor line. The plate under the rear cooler secures both lines with one bolt. The internal union is a different connection.', 'plate bolt 10'),
    ('A/C suction tube, rear, under the floor', 'Underfloor return. The shared plate at the rear cooler has one bolt. Use the specified seals.', 'plate bolt 10'),
    ('Rear cooler floor tube seals', 'Use new O-rings, lubricated with compressor oil.', ''))
_specs('RM0000018PU000X',
    ('Rear cooler blower housing', 'Eleven screws and three holding springs at the upper case. Motor attachment is separate.', ''),
    ('Rear cooler blower motor', 'Three screws. Separate cooler case first.', ''),
    ('Rear cooler power transistor', 'Disconnect its plug and remove two screws.', ''),
    ('Rear evaporator', 'Separate lower case with ten screws and two holding springs. Remove pipe clamp screw. Recover refrigerant before disconnecting any pipes.', ''),
    ('Rear expansion valve with magnetic valve', 'Two bolts securing the valve. Four new lubricated O-rings.', '5.4'),
    ('Rear cooler floor tubes', 'Internal union nuts inside rear unit. Hold the mating fitting with a second wrench. Two new lubricated O-rings.', 'liquid 14, suction 32'),
    ('Rear evaporator pipes', 'Pair between expansion valve and internal union nuts. Recover refrigerant before opening. See the two mating joints.', ''),
    ('Rear evaporator pipe seals', 'Use new O-rings, lubricated with compressor oil.', ''),
    ('Rear expansion valve seals', 'Use new O-rings, lubricated with compressor oil.', ''))
_specs('RM0000018T0000X',
    ('Rear A/C amplifier', 'Three connectors, two screws. Observe SRS precautions before removing trim.', ''))
_specs('RM000000X29003X · RM000000X2A003X · RM000000X3S003X',
    ('Radiator grille emblem', 'Adhesive mount. Protect the surrounding finish. Follow the Toyota removal, cleaning and heating procedure. Fit fresh double-sided tape whenever reusing the emblem.', ''),
    ('Radiator grille', 'Three upper screws. Check the two lower retainers before pulling on the grille. The emblem has a separate adhesive attachment.', ''))
_specs('RM0000018QW000X',
    ('A/C condenser', 'Two tube bolts only. Six brackets are separate. Use qualified A/C service and recover refrigerant first.', 'tube bolts 10 each'),
    ('A/C condenser upper bracket', 'Two upper brackets, four bolts total. The tube-bolt specification does not apply to these bolts.', ''),
    ('A/C condenser lower bracket', 'Lift the condenser, then remove the four bolts for the two lower brackets. No torque specified in step 7.', ''),
    ('A/C condenser center bracket', 'Last pair, one bolt per bracket. No torque specified in step 7.', ''),
    ('A/C liquid tube, condenser to pressure switch', 'One bolt at condenser. Recover refrigerant first. Cap openings immediately and fit a new O-ring lubricated with compressor oil.', '10'))
_specs('RM0000018QM000X',
    ('A/C condenser dryer', 'Inside the receiver. Use the installed unit specification. Recover refrigerant before opening the system.', ''))
_specs('RM0000018SK000X',
    ('A/C pressure switch', 'Recover refrigerant first. Disconnect A4 and counterhold the tube mount with an open-end wrench. Fit a new O-ring lubricated with compressor oil.', '10'),
    ('A/C pressure switch O-ring', 'New O-ring at the switch. Lubricate with compressor oil.', ''))
_specs('RM000001ADW000X',
    ('Front shock lower bolt', 'Shock eye to lower arm, bolt and nut. One joint.', '135'),
    ('Front shock lower nut', 'Shock eye to lower arm. Tighten this nut while holding the bolt.', '135'))
_specs('RM000001DT1000X',
    ('Front shock lower bush', 'Press fit. Use Toyota’s illustrated adapters and a new bush.', ''))
_specs('RM000001AEI000X',
    ('Rear shock lower bolt', 'New bolt and washer on the axle mounting pin. Final tightening after stabilizing the suspension.', '98'))
_specs('RM000001AEF000X',
    ('Rear shock lower bush', 'Press fit. Use Toyota’s illustrated adapters and a new bush.', ''))
_specs('RM0000018QY000X · RM0000018QZ000X · RM0000018R0000X · RM000001FUG000X',
    ('Front bumper reinforcement', 'Confirm the stock mounting pattern before work. Toyota RM0010U depicts eight bolts. U.S. plate 520905-A and the illustrated two-nut frame ends use four bolts total in the outer openings. Stop and check by VIN if the hardware differs.', '58'))
_specs('RM0000018QY000X · RM0000018QZ000X · RM0000018R0000X',
    ('Front bumper energy absorber', 'Lift away the separate insert after removing the cover. Install on the reinforcement before refitting the cover. No separate torque specified.', ''),
    ('Front bumper cover', 'Disconnect battery negative and wait at least 90 seconds. Remove grille. Free three clips, two screws and four bolts. Support the cover while disconnecting both fog lamps. Reconnect and initialize affected systems after refitting.', 'screws 3.0, bolts 8.5'))
_specs('RM0000018QY000X · RM0000018QZ000X · RM0000018R0000X · RM000001AFP000X · RM000001B7Y000X',
    ('Fog light', 'One retaining nut per fog lamp. Use the metric value on both sides. Connect the harness before securing the cover. Confirm aim after installation.', '5.0'))
_specs('RM0000018Q4000X · RM0000018Q2000X',
    ('Front cooling unit case', 'Four screws and two nuts. Recover refrigerant first. Follow the safety pad, SRS, beam and antenna relay steps.', ''),
    ('Automatic antenna relay', 'Disconnect A30 and remove two screws from the front cooling unit.', ''),
    ('Evaporator tube seals', 'Four new O-rings at the two firewall connections. Use ND-OIL 8 or equivalent on the seals.', ''),
    ('A/C liquid tube, to the cooling unit', 'Recover refrigerant. Use SST 09870-00025 on the liquid clamp. Replace the seals, engage the locking claw and check for leaks.', ''),
    ('Evaporator tube clamps', 'Recover refrigerant. Use SST 09870-00025 for liquid, 09870-00015 for suction. Check the claw engagement on reassembly.', ''))
_specs('RM0000018Q5000X · RM0000018Q6000X',
    ('Front cooler cover No.1', 'Free the connector clamp. Eight screws retain the cover. Check for a separate filter door before attempting filter service.', ''),
    ('Front evaporator', 'Lift out of the opened cooling unit. For a replacement front core Toyota specifies 40 mL of ND-OIL 8 or equivalent. Account for it in the system oil balance.', ''),
    ('Evaporator drain hose', 'Seats on the drain spigot. Check the toe-board seal and make sure the outlet is free and unkinked.', ''),
    ('Evaporator temperature sensor', 'Separate A19 and free the connector clamp. Note sensor position and depth at the fins before removing it.', ''),
    ('Front expansion valve', 'Two hexagon-socket bolts, 5 mm hex bit. Recover refrigerant. Renew all four O-rings at the valve, lubricated with ND-OIL 8 or equivalent.', '3.5'),
    ('Evaporator tubes', 'The valve and tube share the same pair of 5 mm hexagon-socket bolts. The firewall connections use clamps.', 'valve bolts only 3.5'),
    ('Evaporator tube grommet', 'Remove to reach both valve bolts. Refit after the tube and expansion valve are seated.', ''),
    ('Front expansion valve seals', 'Four new O-rings on the valve and tube. Lubricate seals and mating faces with ND-OIL 8 or equivalent.', ''))
_specs('RM0000018Q3000X · RM0000018Q6000X',
    ('Evaporator drain hose grommet', 'Drain hose seat at the passenger toe board. Keep the outlet unobstructed.', ''))
_specs('RM0000018QD000X · RM0000018QE000X · RM0000018QF000X',
    ('Blower unit case', 'One bolt, two nuts and the connectors. Whole-unit removal follows cooling-unit removal. Motor-only access is from below.', ''),
    ('Air inlet servomotor', 'Three screws on the blower case. Observe the drive engagement and A24 connection.', ''))
_specs('RM0000018QE000X · RM000001BCK000X',
    ('Blower motor wire', 'One retaining screw on the blower unit. Unplug the short lead at the motor for motor-only service.', ''))
_specs('RM000001ATV001X · RM000001ATW001X · RM000001ATU001X',
    ('Glove compartment door', 'Support the bin. Remove two screws, free the door and release the damper clip. Reattach the cord when installing.', ''),
    ('Glove compartment door damper', 'Two screws secure the cylinder to the panel. Release only the clip when removing the door.', ''),
    ('Glove compartment damper cord', 'Damper clip at the door. Control the clip and cord while freeing the door.', ''),
    ('Glove box lamp', 'G3 plug in the finish panel above the glove opening. Identify before disconnecting.', ''),
    ('Lamp wire', 'IQ2 connects the lamp and tire pressure selector to the instrument panel integration wire. Keep clear of the damper and hinge.', ''),
    ('Lower No.2 panel', 'Three screws for the finish panel. Follow the SRS precautions and No.1 cover sequence before removal.', ''),
    ('Instrument panel under cover No.1', 'A27 slides off the back of this cover. Follow the Toyota SRS isolation instructions. Never probe or energize the squib.', ''))
_specs('RM0000018QH000X · RM0000018QJ000X · RM0000018QK000X',
    ('A/C clutch pressure plate','Center bolt. Hold with SST 07112-76060. Check travel after tightening.','13.2'),
    ('A/C clutch shims','0.1, 0.3 and 0.5 mm shims. Select to achieve 0.35 to 0.65 mm travel. Verify with a dial indicator.',''),
    ('A/C clutch armature','Part of the pressure plate. Shown separately for the gap animation. No separate fasteners.',''),
    ('A/C compressor pulley (rotor)','Use SST 95994-10020. Use a new snap ring with the bevel facing up as illustrated. Protect the pulley.',''),
    ('A/C clutch coil (stator)','Release the lead clamp and use SST 95994-10020. Use a new snap ring with the bevel up as illustrated.',''))
_specs('RM0000018QH000X · RM0000018QI000X · RM0000018QG000X',
    ('A/C discharge hose','One bolt at compressor. Recover refrigerant first. Cap both ends once disconnected. Use a new lubricated O-ring.','10'),
    ('A/C suction hose','One bolt at compressor. Recover refrigerant first. Cap both ends once disconnected. Use a new lubricated O-ring.','10'))
_specs('RM0000018QW000X · RM0000018QM000X',
    ('A/C discharge tube','Discharge tube only. One bolt at condenser and one union nut. Recover first. Fit two new lubricated O-rings.','bolt 10, union nut 22'))
_specs('RM0000018QL000X · RM0000018N1000X',
    ('A/C compressor lock sensor','At A5 use 1 and 2 only for resistance, isolated at 20 °C. Never feed voltage to the sensor.',''))
_specs('RM0000018T1000X',
    ('A/C magnetic clutch relay','MG CLT is internal to the engine room junction block. Follow the assembly test procedure.',''))
_specs('RM0000018PJ000X',
    ('A/C liquid tube, rear, beyond the condenser', 'Liquid line. The value applies to the liquid tube union nuts shown in the diagram. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 14'),
    ('A/C liquid tube, front feed', 'Liquid line. The value applies to the liquid tube union nuts shown in the diagram. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 14'),
    ('A/C liquid tube, rear, across the dash', 'Liquid line. The value applies to the liquid tube union nuts shown in the diagram. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 14'),
    ('A/C liquid tube, rear, in the engine bay', 'Liquid line. The value applies to the liquid tube union nuts shown in the diagram. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 14'),
    ('A/C liquid tube, rear, by the right sill', 'Liquid line. The value applies to the liquid tube union nuts shown in the diagram. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 14'),
    ('A/C suction tube, rear, in the engine bay', 'Suction line. The value applies only to the depicted suction tube unions. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 32'),
    ('A/C suction tube, rear, by the right sill', 'Suction line. The value applies only to the depicted suction tube unions. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 32'),
    ('A/C suction hose, rear', 'Suction line. The value applies only to the depicted suction tube unions. Recover refrigerant first. Counterhold the fitting and fit new lubricated O-rings. Match each connection to the indicated joint.', 'union nut 32'))
_specs('RM000001DUH000X',
    ('AHC bleeder cap, front', 'Push-on cap. Leave the tether attached. Torque applies to the bleed screw only.', ''),
    ('AHC bleeder cap, rear', 'Push-on cap. Leave the tether attached. Torque applies to the bleed screw only.', ''))
_specs('RM000001DU1000X',
    ('AHC bleeder cap, accumulator', 'Push-on cap at the central accumulator. The 6.9 N·m specification is for the bleed screw only.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X',
    ('Front door trim board', 'Disconnect battery negative and wait at least 90 seconds. Remove the lower frame garnish, switch unit, handle bezels and courtesy lamp. Remove two caps, seven screws including the one under the switch, and three clips. Protect the trim, release it and lift upward.', ''),
    ('Front door wire', 'Disconnect battery negative and wait at least 90 seconds. Release the harness clamps and connectors without pulling on the wires. Route the harness and two control cables through the service cover. Keep the glass and regulator travel clear. Inspect the water seal.', ''),
    ('Front door courtesy lamp', 'Protect the trim before releasing the lamp. Unplug the two-way connector. Route the wire back above the lamp so it cannot be caught behind the trim.', ''),
    ('Front door speaker', 'Disconnect battery negative and wait at least 90 seconds before door disassembly. Release the three screws, support the speaker and unplug its connector. Inspect the mounting surface before refitting.', ''),
    ('Front door latch cables', 'Two control cables couple the inside handle to the latch. Release both ends as shown. Restore each cable to its own socket and route both through the service cover. Check for free movement.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · RM000001B6A001X',
    ('Front door power window switch', 'Use a protected tool at the illustrated release point. The driver master switch uses P12. The passenger side has P18 for the window and D20 for the lock. Release connector locks before pulling the switch free. Follow the applicable battery reconnection checks.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · RM0000018UO000X',
    ('Front door lock', 'Release the link protector clip, connector and two links. Torque applies to the three T30 screws only. Follow the precoated fastener instructions with Toyota or ThreeBond 1324. Use MP grease on sliding and rotating parts.', '5.0'))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X',
    ('Rear door trim board', 'Disconnect battery negative and wait at least 90 seconds. Remove the handle bezels, window switch and courtesy lamp. Remove three screws including the one under the switch, and four clips. Protect the trim, release it and lift upward.', ''),
    ('Rear door wire', 'Disconnect battery negative and wait at least 90 seconds. Release the harness clamps and connectors without pulling on the wires. Route the harness and two control cables through the service cover. Keep the glass and regulator travel clear. Inspect the water seal.', ''),
    ('Rear door courtesy lamp', 'Protect the trim before releasing the lamp. Unplug the two-way connector. Route the wire back above the lamp so it cannot be caught behind the trim.', ''),
    ('Rear door speaker', 'Disconnect battery negative and wait at least 90 seconds before door disassembly. Release the three screws, support the speaker and unplug its connector. Inspect the mounting surface before refitting.', ''),
    ('Rear door latch cables', 'Two control cables couple the inside handle to the latch. Step 16(a) identifies a separate support screw with no torque given. Keep it separate from the three T30 lock screws. Restore each cable to its own socket and route both through the service cover. Check for free movement.', ''))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X · RM000001B6A001X',
    ('Rear door power window switch', 'Use a protected tool at the illustrated release point. Use P19 at the left rear and P20 at the right rear. Release connector locks before pulling the switch free. Follow the applicable battery reconnection checks.', ''))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X · RM0000018UO000X',
    ('Rear door lock', 'The cable support has a separate screw. Release that screw, the connector and the outside handle link. Torque applies to the three T30 screws only. Follow the precoated fastener instructions with Toyota or ThreeBond 1324. Use MP grease on sliding and rotating parts.', '5.0'))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · RM000001F8Y000X',
    ('Front door outside handle', 'Support the handle with its lock cylinder. Make sure the two links and electrical connections are free. Remove two handle bolts. The separate cylinder bolt comes out after removal of the handle assembly.', '5.0'))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · RM000001F8Y000X · RM000001A0M000X',
    ('Front door lock cylinder', 'Both front doors have key cylinders. Remove the outside handle assembly first. One bolt secures the cylinder to the handle. Protect the key switch and rod retainer. Verify mechanical operation and both electrical commands before closing the door.', '5.0'))
_specs('RM000001A0M000X · RM0000018AH000X · RM000001A0K000X',
    ('Front door unlock switch', 'Key switch on the front cylinder. EM0011U D18 left and D19 right use terminal 1 for unlock, 2 for lock and 3 for ground. Check tester data and connector orientation. B1222 alone does not isolate this switch. The actuator and its detection switch use a different connector.', ''))
_specs('RM00000190B001X · RM00000190C001X · RM00000190A001X · RM000001909002X · RM000001FGB000X',
    ('Outer rear view mirror', 'Support the mirror. On this TPWS vehicle disconnect both connectors and remove three bolts. EM0011U RCM variant A uses motor terminals 6, 4 and 5. Confirm the variant before testing. The illustrated 16-cavity motor test in the inspection section uses a different pin arrangement.', '4.4'))
_specs('RM00000190C001X · RM00000190A001X · RM0000018PD000X',
    ('Front door tweeter', 'After trim removal, disconnect the tweeter and remove its one fastener. Mirror removal and installation call it a screw. Front Door step 9 calls it a bolt. No dedicated torque confirmed. The mirror mounting value applies only to the three separate bolts.', ''))
_specs('RM00000190C001X · RM00000190A001X',
    ('Front door frame bracket garnish, lower', 'Disconnect battery negative and wait at least 90 seconds. Protect the tip of the trim tool and release the garnish from the door. The tweeter and mirror are separate. Follow the applicable initialization checks on reconnection.', ''))
_specs('RM00000188I000X',
    ('Positive battery cable', 'Starter S2 cable nut at terminal 30 only. The battery-post clamp and fusible-link stud are separate.', 'S2 nut 9.8'))
_specs('RM00000188V000X',
    ('Negative battery cable', 'Negative post clamp and body bond. Disconnect negative first and reconnect it last. No clamp torque specified in the inspection.', ''),
    ('Positive terminal cover', 'Insulating flap on the positive terminal. Inspect the clamp underneath and refit the flap. No torque for the flap.', ''))
_specs('RM0000018ZC000X',
    ('Transfer ground cable', 'One eyelet bolt on the transfer. The body-side attachment is not illustrated.', 'transfer side only 20'))
_specs('RM000000SMR003X',
    ('Camshaft timing pulley', '4 outer pulley bolts. Hold with the specified pulley SST. Never disturb the 4 screws in the timing tube housing.', '8.1'),
    ('Camshaft housing plug', 'Place with seal packing at the illustrated points per the correct bank drawing.', ''))
_specs('RM000000SM1004X',
    ('Camshaft timing tube', 'If a housing setting screw is removed, replace the tube assembly. Service the center fastener only on the removed intake camshaft.', 'center bolt 78, screw plug 15'),
    ('Camshaft timing tube bolt', 'Center bolt with 10 mm hex recess. Hold the removed intake camshaft by the wrench flats.', '78'),
    ('Camshaft timing tube screw plug', 'Install the center screw plug and its seal washer after tightening the bolt beneath them.', '15'),
    ('Camshaft timing tube seal washer', 'Under the screw plug. The torque belongs to the plug.', ''),
    ('Camshaft oil seal', 'Fit a new seal to the stop in the direction shown. Protect the sealing lip. See step 2.', ''),
    ('Camshaft drive gear', 'Use the gear holder SST. Tighten 4 bolts evenly in passes using a 5 mm hex.', '7.5'),
    ('Camshaft drive gear screws', '4 screws on rear face of the gear. Use a 5 mm hex and the specified gear holder SST. Tighten evenly in passes.', '7.5'))
_specs('RM000000SMV003X',
    ('Camshaft sub gear', 'Trap the preload with a service bolt before loosening any caps. Keep the matched set together. See the bank-specific sequence.', ''))
_specs('RM000000SM0004X',
    ('VVT-i lock pin', 'Illustration only. The pin belongs to the sealed timing tube. Leave its four setting screws in place.', ''),
    ('VVT-i vane rotor', 'Internal to the timing tube. The four housing screws set gear backlash. Never remove them.', ''))
_specs('RM0000018CX000X · RM0000018CZ000X',
    ('Transfer rear extension housing', '9 bolts. On the bench select the rear idler and output taper bearing shims by the two separate Toyota measurements before applying Toyota or Three Bond 1281 seal packing. Follow Transfer Assembly steps 15 to 17. The exploded view only illustrates access.', '37'))
_specs('RM0000018CX000X · RM0000018CY000X · RM0000018CZ000X',
    ('Transfer oil strainer', '2 bolts to the rear case below the output bore. This is the HF2A transfer strainer. Use the transfer case assembly illustration to identify it.', '4.9'))
_specs('RM0000018DC000X · RM0000018DD000X · RM0000018DE000X',
    ('Transfer oil pump plate', '3 bolts at the larger annular plate around the output shaft. Follow Rear Extension Housing reassembly through the bearing, snap rings, seals and speedometer drive gear before fitting this plate. The nearby rotor cover uses three separate screws.', '4.9'),
    ('Transfer oil pump relief plug', 'Hex socket on the rear extension. Control the spring when removing the plug. Recover the spring, ball and seat. On reassembly oil the ball, install seat, ball and spring in that order, and seal the screw plug threads with Toyota or Three Bond 1344. Distinguish this plug from the shift detent and oil service plugs.', '29'))
_specs('RM0000018DC000X · RM0000018DD000X · RM0000018WU000X · RM0000018DE000X',
    ('Transfer oil pump cover', '3 T30 screws. With the extension on the bench, remove the pump drive shaft and screws. Use the separate pair of removal holes as illustrated. Check body, tip and side clearances to the factory limits. Oil the rotors and align their marks. Align the housing oil hole with the end of the cover groove. Fit the drive shaft last. Cover, rotors and shaft are grouped in the model.', '4.9'))
_specs('RM000000SMR003X',
    ('Camshaft timing pulley bolts', '4 outer bolts. Use the specified holder. Never release the housing setting screws.', '8.1'),
    ('Rear No.2 timing belt plate', '2 bolts per side on the smaller plate. It comes off before the main rear plate.', '7.5'))
_specs('RM000000SMR003X RM000000SMU003X',
    ('Rear timing belt plate', '1 bolt per side on the main stamping. See component drawing 8 for the separate RH stud. Keep the LH pickup stud with the sensor.', 'bolt 7.5'))
_specs('RM0000018IV000X',
    ('ACIS VSV wire', '1 upper support bolt for the short V9 lead. See drawing 3.', '7.5'),
    ('ACIS vacuum hose, supply', 'Mark and push onto the two original ports.', ''),
    ('ACIS vacuum hose, to the actuator', 'Connect diaphragm to switching valve at marked ends.', ''),
    ('Intake air control valve seats (ACIS)', 'Intake manifold passage. No separate service action.', ''))
_specs('RM0000018IT000X RM0000018IU000X',
    ('ACIS vacuum valve (VSV)', '1 bolt under the manifold. Unplug the lower lead and mark both hoses.', '7.5'))
_specs('RM0000018IU000X',
    ('ACIS actuator', 'Manifold actuator. Hold 39.9 kPa vacuum for one minute.', ''),
    ('Intake air control valves (ACIS)', 'Common spindle in the manifold. Check the actuator before replacement.', ''))
_specs('RM0000018IX000X RM0000018IU000X',
    ('ACIS actuator rod', 'Watch for movement at idle and return with V9 unplugged. Do not force the rod.', ''))
_specs('RM0000018RT000X · RM0000018RP000X',
    ('Front hub inner bearing', 'Use a new bearing and matching cup. Pack fresh multipurpose grease through the rollers all around. Install before the new hub oil seal.', ''),
    ('Front hub outer bearing', 'Use a new bearing and matching cup. Pack fresh multipurpose grease through the rollers all around. Install after placing the hub on the spindle, before the claw washer.', ''),
    ('Front axle hub', 'Five disc bolts on the inside. Six drive flange nuts on the outside. The wheel nuts and the two spindle nuts are separate joints.', 'disc 74, flange 33'))
_specs('RM0000018RT000X',
    ('Front hub inner bearing cup', 'Seat the new cup with SST 09950-60020, driver 09951-00890 and handle 09950-70010 with 09951-07100. Keep the load on the cup.', ''),
    ('Front hub outer bearing cup', 'Seat the new cup with SST 09950-60020, driver 09951-00730 and handle 09950-70010 with 09951-07100. Keep the load on the cup.', ''),
    ('Front hub oil seal', 'Drive in a new seal with 09950-60020, 09951-01030 and 09950-70010 with 09951-07100. Coat its lip with multipurpose grease.', ''))
_specs('RM0000018RP000X · RM0000018RY000X',
    ('Front hub adjusting nut', 'Use SST 09607-60020. Seat, rotate the hub, loosen to hand-turnable and reset. Verify no play and 42 to 67 N tangential starting pull at a wheel stud. Repeat after the lock nut. Renew if removed per the knuckle plate.', 'seat 59, reset 4.3 to 6.5'),
    ('Front hub lock nut', 'Use a new outer nut per the knuckle plate. Torque over a new tab washer. Check free rotation, no play and 42 to 67 N starting pull again before securing the tabs.', '64'),
    ('Front hub claw washer', 'Key to the spindle against the outer cone. The knuckle plate marks it for renewal on removal.', ''))
_specs('RM0000018RP000X',
    ('Front hub lock washer', 'Use a new washer. After the second pull check, bend a tooth inward against the adjusting nut and another outward against the lock nut.', ''),
    ('Front drive flange', 'Seat on both dowels with a new gasket. Fit all six cone washers, flat washers and new nuts.', '33'))
_specs('RM0000018RY000X · RM0000018S1000X',
    ('Steering knuckle needle bearing', 'Press in a new bearing and thrust bush with 09950-60010, 09951-00540 and 09950-70010 with 09951-07100. See reassembly step 1 for bushing lubrication.', ''))
_specs('RM0000018RH000X · RM0000018RJ000X',
    ('Front drive shaft inboard joint', 'New setting ring at the differential with the opening down. Confirm engagement by hand. The separate bench rebuild uses new race and tulip rings and two new boot clamps.', ''))
_specs('RM0000018RI000X · RM0000018RP000X',
    ('Front drive shaft outboard joint', 'Keep the outboard joint and shaft together. Use a new outer snap ring selected for less than 0.2 mm clearance. Fit a new grease cap.', ''))
_specs('RM0000018RG000X · RM0000018RJ000X',
    ('Front drive shaft inboard boot', 'Two new bands. Set A per 8RJ step 5, check both boots and fold the inboard bands closed.', ''),
    ('Front drive shaft outboard boot', 'Two new bands. Pinch with SST 09521-24010. Check both gaps with SST 09240-00020 at 0.8 mm.', ''),
    ('Front drive shaft balls', 'Six balls in the cage. Use the supplied inboard grease to hold them during assembly.', ''),
    ('Front drive shaft tulip snap ring', 'New internal ring in the tulip mouth. Verify full seating before securing the boot.', ''),
    ('Front drive shaft inner race snap ring', 'New shaft ring. Use a snap-ring expander.', ''),
    ('Front drive shaft dust cover', 'Press on a new cover with SST 09316-20011 and a steel plate. See support direction in 8RJ step 2.', ''),
    ('Front drive shaft hub dust seal', 'Press on a new dust seal with SST 09950-00020 as shown in 8RJ step 1.', ''))
_specs('RM0000018RI000X · RM0000018RJ000X',
    ('Front drive shaft inner race', 'Align the paint marks and fit a new small shaft ring with a snap-ring expander.', ''),
    ('Front drive shaft cage', 'Smaller inside diameter faces the outboard joint. Align the matchmarks.', ''))
_specs('RM0000018RH000X',
    ('Front drive shaft setting ring', 'New setting ring on the differential stub with the gap down. Verify engagement by hand.', ''))
_specs('RM000000W6T003X · RM000000W6W003X',
    ('Engine mount', 'Support the engine and transmission using Toyota’s procedure. Two nuts and four bolts total at the frame attachments. Keep the hoist attached through tightening.', 'frame 30'),
    ('Engine mount bracket', 'Four block bolts per side. Confirm L or R mark. Secure the engine assembly before removing a bracket. The center nut belongs to the frame attachment step.', 'block 36, frame 30'))
_specs('RM000000W6T003X · RM000000W6V003X',
    ('Engine mount stabilizer', 'Captured between bracket and mount. Keep the powertrain independently supported. See Engine mount for the hardware.', ''))
_specs('RM0000018RB000X · RM0000018R8000X',
    ('Fuel return hose', 'Relieve fuel pressure first. Restore both spring clips to their original seats. Test for leakage before starting.', ''),
    ('Fuel return hose, to the frame', 'Relieve fuel pressure first. Release the return connector by hand. Align, click, tug to verify and refit the clamp. Check for leaks.', ''),
    ('Fuel return pipe clamp', 'Remove before releasing the upper connector by hand. After reconnection and a pull check, refit the clamp. Check for leaks.', ''))
_specs('RM0000018SM000X',
    ('Heater relay', 'HTR in engine room block. Five blades. Confirm the fitted contact diagram. Avoid socket jumpers.', ''))
T['Television camera (rear)'] = ('Two 90166-60003 fasteners on the camera base. Support the camera and unplug T20. RM0010U omits these from the garnish torque callouts.', '', 'EPC-avcam')
T['Television camera ECU'] = ('Three 90119-06915 bolts at the camera ECU mounting ears. Confirm under-seat equipment and seat removal precautions.', '', 'EPC-avcam')
T['Navigation ECU'] = ('Retained by the two brackets. Confirm the rear-facing disc slot and the N2, N3 and N4 plugs. The bolts are shown with the brackets.', '', 'EPC-avnav')
T['Navigation ECU brackets'] = ('Four 90119-06915 bolts across the two navigation drive brackets. Keep the left and right brackets with their originals.', '', 'EPC-avnav')
T['Navigation disc cover'] = ('Two push retainers on a photographed US 2007 installation. Access from the rear of the passenger seat. Check the original trim before lifting.', '', 'MUD-navcover')
T['Stereo component amplifier'] = ('Two 90119-06915 fasteners at the amplifier. The support bracket has separate hardware. Verify the gray S6 and S7 plugs.', '', 'EPC-avamp')
T['Stereo amplifier bracket'] = ('Two 90119-06915 fasteners shown at the amplifier support, separate from the amplifier case hardware.', '', 'EPC-avamp')
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X',
    ('Front door inside handle', 'Step 8. After the trim board is off, remove the single handle screw. Release both control cables and keep their fittings distinct. Verify the latch and lock before closing the door.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · EPC-D-FH',
    ('Front door inside handle bezel', 'Step 5. Under the No. 2 cap, remove the one screw holding the No. 1 bezel. Free the bezel with a protected tool at the point shown. The separate handle stays on the door.', ''),
    ('Front door bezel cap', 'Disconnect battery negative and wait at least 90 seconds before door disassembly. At step 4, use a tape-protected tool to release the small No. 2 bezel above the inside lever.', ''))
_specs('EPC-D-FP',
    ('Front door weatherstrip', 'Retainers hold the seal on the moving door. Check the molded corners and clips for damage. The catalog identifies the assembly. Exact clip positions and a weatherstrip replacement sequence remain unverified.', ''))
_specs('RM000001AFT000X · EW-IL · EW-BodyL-P1 · EPC-D-SW',
    ('Front door courtesy switch', 'One bolt on the front jamb. D14 left and D15 right each have one wire. For the isolated, unpowered switch, step 1 checks terminal 1 to body ground. Expect continuity with the pin released and an open circuit with it pressed. No bolt torque verified.', ''))
_specs('RM0000018PD000X · RM0000018PC000X · RM0000018PE000X · EPC-D-FP',
    ('Front door trim screw caps', 'Front trim step 7. Two push-in caps on the hinge side cover two of the seven screws. The upper cap matches the dark rail. Keep the third hidden screw under the window switch in the count.', ''))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X',
    ('Rear door inside handle', 'Step 7. After the trim board is off, remove the single handle screw. Release both control cables and keep their fittings distinct. Verify the latch and lock before closing the door.', ''))
_specs('RM0000018PH000X · RM0000018PG000X · RM0000018PI000X · EPC-D-RH',
    ('Rear door inside handle bezel', 'Step 3. Under the No. 2 cap, remove the one screw holding the No. 1 bezel. Free the bezel with a protected tool at the point shown. The separate handle stays on the door.', ''),
    ('Rear door bezel cap', 'Disconnect battery negative and wait at least 90 seconds before door disassembly. At step 2, use a tape-protected tool to release the small No. 2 bezel above the inside lever.', ''))
_specs('EPC-D-RP',
    ('Rear door weatherstrip', 'Retainers hold the seal on the moving door. Check the molded corners and clips for damage. The catalog identifies the assembly. Exact clip positions and a weatherstrip replacement sequence remain unverified.', ''))
_specs('RM000001AFU000X · EW-IL · EW-BodyL-P1 · EPC-D-SW',
    ('Rear door courtesy switch', 'One bolt on the rear jamb. D16 left and D17 right each have one wire. Toyota’s rear inspection table lists terminals 1 and 2 and continuity in both positions, conflicting with EM0011U. Confirm the connector and current Toyota test before judging a switch. No bolt torque verified.', ''))
_specs('RM000001AE6000X',
    ('Front lower arm bushing No.1', 'Install a new bushing with SST 09726-36010. Follow the flange and removal instructions in step 1.', ''),
    ('Front lower arm bushing No.2', 'Use the removal tools in step 2 and install new with SST 09830-36010 and 09631-32020.', ''))
_specs('RM000001AE8000X · RM000001AE9000X · RM000001AE5000X · RM000001EH4000X',
    ('Lower arm pivot bolt, front', 'Stop and verify by VIN. The drawing shows 167 N·m and step 7(a) and the table give 230 N·m. No pivot setting is selected here.', ''),
    ('Lower arm pivot bolt, rear', 'Stop and verify by VIN. The drawing shows 167 N·m and step 7(a) and the table give 230 N·m. No pivot setting is selected here.', ''))
_specs('RM000001ADZ000X · RM000001ADX000X',
    ('Torsion bar torque arm bolt', 'Unload and remove the torsion bar before the two nuts and long bolt. Tighten at the nuts.', 'nuts 225'))
_specs('RM000001ADX000X · RM000001EH4000X',
    ('Torsion bar torque arm nuts', 'Install the long bolt, torque arm and both nuts. The short bolt stays in the lower arm. Tighten both nuts.', '225'))
_specs('RM000001ADY000X · RM000001ADZ000X · RM000001ADX000X',
    ('Torsion bar adjusting seat', 'Captured below the anchor arm. Keep the curved face against the arm. Unload the bar before disassembly.', ''))
_specs('RM000001ADY000X · RM000001ADX000X',
    ('Torsion bar anchor swivel', 'Seat the swivel in the support before loading. Set preload by the illustrated dimensions.', ''))
_specs('RM000001ADY000X · RM000001ADZ000X',
    ('Torsion bar anchor bracket', 'Never remove with either bar loaded. Leave installed for bar replacement. Confirm support bolt torque separately before disturbing it.', ''),
    ('Torsion bar anchor bushing', 'Support bushing. Unload both torsion bars before work on the common support.', ''),
    ('Torsion bar anchor bracket bolt', 'Unload both sides before support work. Verify the support specification by VIN. Do not use the torque arm setting.', ''))
_specs('RM0000018DF000X · RM0000018DU000X · RM0000018DW000X · RM0000018DX000X',
    ('Front brake bleeder plug', 'Brake line bleed screw. Seat temporarily during caliper assembly. After bleeding, torque the screw and refit the cap.', '11'))
_specs('RM0000018DU000X · RM0000018DW000X · RM0000018DF000X',
    ('Front brake bleeder cap', 'Push-on cap. Torque only the separate bleed screw.', ''))
_specs('RM0000018DF000X · RM0000018DO000X · RM0000018DQ000X · RM0000018DR000X',
    ('Rear brake bleeder plug', 'Brake line bleed screw. Seat temporarily during caliper assembly. After bleeding, torque the screw and refit the cap.', '11'))
_specs('RM0000018DO000X · RM0000018DQ000X · RM0000018DF000X',
    ('Rear brake bleeder cap', 'Push-on cap. Torque only the separate bleed screw.', ''))
_specs('RM000001CM4000X',
    ('Room lamp, center', 'Step 34. Release the lens with a taped screwdriver. Remove four screws, lower the shared room and personal lamp, then disconnect F10.', ''),
    ('Room lamp, rear', 'Step 33. Release the lens with a taped screwdriver. Remove four screws, lower the cargo lamp, then disconnect R27.', ''),
    ('Overhead console', 'Step 35. Remove one bolt, release the box with a taped screwdriver, then disconnect the wiring. Follow the complete headlining procedure and SRS precautions for roof access.', ''),
    ('Center room lamp lens', 'Step 34. Release the center lens with a taped screwdriver at the side shown to access the mounting screws. Leave the switch housing in place.', ''),
    ('Rear room lamp lens', 'Step 33. Release the rear lens with a taped screwdriver at the end shown. Four screws are behind it.', ''))
_specs('RM000001BG6001X',
    ('Sliding roof drive gear', 'Step 6. The sliding roof must be fully closed. Unplug the drive and remove two bolts. Align the drive gear marks under the cam cover per the figure. The drive and roof must agree at fully closed.', ''),
    ('Sliding roof housing', 'Step 7 after the glass and drive. Detach four drains and the room light harness. Support the housing before removing eight bolts and two nuts. Follow the SRS, headlining and electrical sequence in steps 1 to 6.', ''))
_specs('RM00000195D001X',
    ('Rear quarter window motor', 'Installation steps 1 to 2 distinguish the window lock screw, motor screw and additional screw. See the article for placement. Step 5 uses two bolts and two nuts for the glass.', ''))
_specs('RM000001ATX001X · RM000001ATV001X',
    ('Side defroster duct No.1', 'On the removed safety pad. Release No.2, then No.1 before the main nozzle. Check both ends of the duct for distortion.', ''),
    ('Side defroster duct No.2', 'On the removed safety pad. Release No.2, then No.1 before the main nozzle. Check both ends of the duct for distortion.', ''))
_specs('RM000001ATV001X · RM000001ATX001X · RM000001ATY001X',
    ('No.1 register', 'Two G screws from behind the removed pad. Keep the side-window and face outlets separate. See hardware table and nozzle drawing.', ''),
    ('No.4 register', 'Two G screws from behind the removed pad. Keep the side-window and face outlets separate. See hardware table and nozzle drawing.', ''))
_specs('RM000001ATV001X · RM000001ATX001X',
    ('Defroster nozzle', 'Five G screws behind the removed pad. Release both side defroster ducts first. See the nozzle drawing and screw table.', ''))
_specs('RM0000018PN000X · RM0000018PK000X · RM0000018PM000X',
    ('Air duct (defroster)', 'Lower nozzle on the front heater. In the heater-unit procedure it comes off after the cooling unit. Seat before replacing the cooling unit.', ''),
    ('Front heater unit case', 'Four nuts and an electrical connector. Follow SRS, refrigerant and coolant precautions. Restore the lower nozzle and perform initialization and SRS lamp checks.', ''))
_specs('RM0000018PO000X · RM0000018PP000X · RM0000018PM000X',
    ('Air duct (vent)', 'Unhook the mode damper link and remove two screws on the heater assembly. Reattach the link on installation.', ''),
    ('Air duct (foot)', 'Two screws to the base of the front heater. Remove the outlet and air mix servos first.', ''),
    ('Air mix servomotor', 'Three screws on the heater unit. Release connector and wiring claw. Engage the harness claw on reassembly.', ''),
    ('Air outlet servomotor', 'Three screws to the heater case. Preserve linkage position when separating the servo.', ''))
_specs('RM0000018PM000X · RM0000018PO000X · RM0000018PP000X · RM0000018PK000X',
    ('Heater radiator (heater core)', 'One bracket screw and one clamp screw. Use new packing. Check both hose seats, refill, warm up and check for leaks.', ''))
_specs('RM0000018T5000X · RM000001ATW001X · RM000001ATU001X',
    ('Center register', 'Release the connectors. The A/C removal drawing shows six clips per register. Panel removal states eight total and panel installation states three per register. Inspect each attachment before pulling. Ignition off, isolate the negative battery lead and wait at least 90 seconds for SRS.', ''))
_specs('RM000001BL8000X · RM000001BL5000X · RM000001BL7000X · RM0000018N4000X',
    ('Solar sensor', 'A18 by the driver’s windshield pillar. Follow the negative-terminal and 90-second SRS wait instructions. Protect the pad, lift the sensor with a taped tool and disconnect it. A dark garage can set code 21.', ''))
_specs('RM000001AFB000X',
    ('Automatic light control sensor', 'Passenger end of the dash. Connector A31. Step 1 specifies different checks with the sensor unplugged and connected. Do not apply the A/C solar test here.', ''))
_specs('RM000001ATV001X · RM000001ATX001X · RM000001ATU001X',
    ('Heater to register duct No.1', 'Pad-mounted elbow in step 5. Match the end register and No.2 branch, then check the screw at the joint.', ''),
    ('Heater to register duct No.5', 'G screw behind the pad. Protect the front passenger airbag connector and follow the temporary routing in the pad installation article.', ''))
_specs('RM000001ATV001X · RM000001ATW001X · RM000001ATU001X',
    ('Heater to register duct No.2', 'One screw, removed before the meter at step 23. Restore after installing the meter.', ''),
    ('Heater to register duct No.3', 'One screw. Verify the molded number. Toyota’s parts and service illustrations reverse the middle pair.', ''),
    ('Heater to register duct No.4', 'One screw. Verify the molded number. Toyota’s parts and service illustrations reverse the middle pair.', ''))
T['GPS antenna'] = ('Two 90159-50098 mounting screws at the antenna above the combination meter. Protect the attached lead.', '', 'EPC-avnav')
T['Disc player brackets'] = ('US plate 861701C shows two 91621-40612 fasteners at each support. Keep the handed brackets on their original sides.', '', 'EPC-avamp')
T['Microphone amplifier cover'] = ('Four 90167-30010 screws shown at the cover in the overhead console.', '', 'EPC-avmic')
T['Microphone bracket'] = ('Small spring retainer over the factory microphone. Check orientation at the grille before removal.', '', 'EPC-avmic')
T['Rear seat audio controls'] = ('Three 90159-50144 screws retain the controller in the rear panel. Support the panel while unplugging R39.', '', 'EPC-avmic')
T['Overhead microphone'] = ('Factory microphone at the left grille in the photographed assembly. The later photos show a phone adapter retrofit. Check the original clip and foam before disturbing the cable.', '', 'MUD-mic06')
T['DVD automatic changer'] = ('Changer D26 fits between the handed supports under the compartment. The photos show a 2006 assembly. The storage conversion in that thread changes the original hardware.', '', 'MUD-console06')
T['Console folding cup holder'] = ('Page 216. Open the upper lid, pull the cup holder down and support the lid while securing the holder. Check that it locks and fold it up before closing.', '', 'OM60B63U')
T['Rear console cup holder'] = ('Page 216. Retractable second-row holder in the rear end panel. Do not pull past the stops.', '', 'OM60B63U')
T['Console upper tray'] = ('Page 209. Use the lower release to lift the pocket with the lid. The upper release opens just the lid.', '', 'OM60B63U')
T['Rear console power outlet'] = ('Page 207. The outlet in the navigation console is in the lower compartment. Keep the cap closed when unused.', '', 'OM60B63U')
T['Console box lid'] = ('Four 93568-54516 screws at the lid trim. The hinge, bump stops and lock have separate callouts.', '', 'EPC-avbox')
T['Console box lock'] = ('Two 93567-54514 screws at the lock. Distinguish the upper and lower releases.', '', 'EPC-avbox')
T['Console rear end panel'] = ('Two 90159-50105 screws at the rear panel. Keep the rear controller lead clear.', '', 'EPC-avbox')
T['Center room lamp bulbs'] = ('Three 12 V 8 W lamps behind the F10 lens. Match the spring contacts and bulb type to the fixture.', '', 'EPC-avdome')
T['Rear room lamp bulb'] = ('One 12 V 8 W lamp behind the R27 lens. The 81241A callout is for the separate lens.', '', 'EPC-avdome')
T['Connector A31'] = ('Black six-position automatic light sensor plug. ALC uses cavities 3, 4 and 6. Check housing before ordering.', '', 'EW-ALC')
T['Connector A18'] = ('White two-way A/C solar sensor plug. Both leads are sky blue. Confirm terminal style and housing key.', '', 'EW-AC-FRO')
T['Connector IM2'] = ('Five-way white pair between the integration wire and instrument panel No.3 wire. EM0011U lists 90980-11921 and 90980-11920. Match the required half.', '', 'EW-InpaneL-W1')
T['Connector IU3'] = ('18-way white pair behind the glove compartment. EM0011U lists 90980-11914 and 90980-11912. Match the required half.', '', 'EW-InpaneL-W2')
T['Instrument panel No.3 wire'] = ('Short harness between IM2 and A31. Check the vehicle equipment and match both ends before ordering.', '', 'EW-InpaneL-G')
_specs('RM0000019V4000X',
    ('V-bank cover bracket No.1', '1 bracket bolt to the intake manifold', '7.5'),
    ('V-bank cover bracket No.2', '1 bracket bolt to the intake manifold', '7.5'),
    ('V-bank cover bracket No.3', '1 bracket bolt to the intake manifold', '7.5'),
    ('V-bank cover bracket No.4', '1 bracket bolt to the intake manifold', '7.5'))
_specs('RM0000017FJ001X',
    ('V-bank cover', '2 front bolts and 2 rear cap nuts to the brackets', '7.5'))
_specs('RM000001BG9001X',
    ('Sliding roof weatherstrip', 'With the glass closed, inspect for leaks and check perimeter clearance and seal height against the inspection figure. The illustrated seal profile is approximate.', ''))
_specs('RM000001BG6001X',
    ('Sliding roof side garnish', 'Step 4. Protect the trim with a taped screwdriver and release the two claws. The four glass nuts are underneath the pair of covers.', ''),
    ('Sliding roof housing bracket, front', 'Side mount shown retained on the body. Count the eight bolts and two nuts on the complete housing at step 7. The catalog also shows separate body hardware.', ''),
    ('Sliding roof drain hose, front', 'Step 7(a). Four hose connections at the housing, one per corner. Restore the clips and check for leakage after assembly. Hidden routes and body outlets are approximate. Trace the actual hose before service.', ''),
    ('Sliding roof housing bracket, rear', 'Side mount shown retained on the body. Count the eight bolts and two nuts on the complete housing at step 7. The catalog also shows separate body hardware.', ''),
    ('Sliding roof drain hose, rear', 'Step 7(a). Four hose connections at the housing, one per corner. Restore the clips and check for leakage after assembly. Hidden routes and body outlets are approximate. Trace the actual hose before service.', ''))
_specs('RM000001BG7001X',
    ('Sliding roof rear drip channel', 'Disassembly step 1. On the removed cassette release the front side, then remove the channel as shown.', ''),
    ('Sliding roof panel stopper', 'Disassembly step 2. Remove one screw and panel stop on each side, then withdraw the shade in step 3.', ''),
    ('Sliding roof guide rail stopper', 'Disassembly step 4. After taking out the shade remove the screw and rail stopper before withdrawing the drive cable.', ''),
    ('Sliding roof drive cable', 'Disassembly step 4. Slide each cable rearward after releasing its rail stop. On assembly set the closed, tilted-down position and align both marks per figure. Height adjustment screws are on the lift tabs. See RM000001BG3001X step 3.', ''),
    ('Sliding roof wind deflector', 'Disassembly step 5. Two screws. Release the panel as shown after removing the drive cables.', ''),
    ('Sliding roof guide block', 'Disassembly step 6. Remove the two screws at the front guide block shown in the figure. Matching block illustrated on the other side.', ''),
    ('Sliding roof cable guide casing', 'Disassembly steps 7 and 8. Release the six housing screws and separate the rails and housing before removing the cable guide casing.', ''))
_specs('RM0000018PM000X · RM0000018PO000X · RM0000018PP000X',
    ('Heater radiator packing', 'Remove before the bracket and clamp. Use new packing when reassembling the heater radiator.', ''))
_specs('RM0000018PO000X · RM0000018PP000X',
    ('Heater pipe bracket', 'One screw after removing the packing. Refit after the pipe clamp. Handle the thin pipes without twisting them.', ''),
    ('Heater pipe clamp', 'One screw after the bracket. Remove the heater core with both pipes attached.', ''),
    ('Mode damper control link', 'Unhook before undoing the two vent duct screws on the removed heater. Reconnect after the two screws are installed.', ''))
_specs('RM0000018MW000X · RM0000018NR000X',
    ('Room temperature sensor, front', 'R7 at the driver’s lower panel. The DTC 11 text reverses A46-17 and A46-18 and names R27. Follow the drawing and terminal table. Verify FRTR and FRSG before probing.', ''))
_specs('RM0000018PN000X · RM0000018PK000X',
    ('Heater hoses at the firewall', 'Two clips at the heater radiator. Cold, depressurized cooling system. Seat each hose to the second ridge. Align the clips and marks as drawn.', ''))
_specs('RM0000018C4000X · RM0000018RA000X · RM0000019V4000X · RM0000019V6000X · RM0000017S7001X',
    ('Purge valve (VSV for EVAP)', 'One manifold bolt. Withheld pending confirmation of the mount and current Toyota data. Both component drawings and the emission table show 18 N·m. The intake table lists 7.5 N·m. Installation step 1(a) gives no torque.', ''))
T['Front heater aspirator'] = ('Inspect the sample hose connection at R7 and the aspirator on the heater case. Check routing on the vehicle.', '', 'EPC-blower2006 · EPC-asp · EPC-samplehose')
T['Fuel return and EVAP hose clips'] = ('2 snap-on routing clips. Match the installed positions. Check both hoses for rubbing.', '', 'EPC-23271J')
_specs('RM000001BYF002X',
    ('Steering upper intermediate shaft', 'Upper intermediate shaft pinch bolt at the main shaft. Retain matchmarks.', '34'))
_specs('RM0000018NJ004X · RM0000018O2000X',
    ('Steering wheel nut', 'Set nut with wheel and shaft marks aligned and spiral cable centered. Follow SRS precautions.', '50'))
_specs('RM000001BGJ001X · RM000001BGG001X',
    ('Steering wheel pad screw', 'Two captive T30 screws. Use SRS procedures before any work on the pad.', '8.8'),
    ('Spiral cable wheel leads', 'Release both connector locks using the SRS procedure. Reconnect both, check the locks and keep leads clear of the pad.', ''))
_specs('RM000001BYC002X · RM000001BYF002X',
    ('Steering upper joint cross', 'Captive in the upper intermediate shaft assembly. Align the marks at the main shaft before tightening the separate pinch bolt.', ''))
_specs('RM000001BYC002X · RM0000018NJ004X',
    ('Steering lower joint cross', 'Captive in the No.2 intermediate shaft assembly. Follow the lower joint procedure for the separate pinch bolt.', ''))
_specs('RM000001BGI001X · RM000001BGJ001X · RM000001BGG001X',
    ('Steering wheel lower cover No.2', 'Remove under SRS precautions. Refit after tightening both pad screws.', ''),
    ('Steering wheel lower cover No.3', 'Remove under SRS precautions. Refit after tightening both pad screws.', ''))
_specs('RM000001BGB001X',
    ('Spiral cable', 'Four retaining screws. Follow SRS precautions. Remove a new cable’s lock pin before fitting the wheel. Center the cable and align its marks before installing the wheel.', ''))
_specs('RM000001ATV001X · RM000001ATW001X · RM000001ATU001X · RM0000018PM000X · RM000001BGL001X',
    ('Instrument panel reinforcement', 'After the pad, ECM, center ducts and both braces. Use the A, H and I callouts on plate 1 with the hardware table. The separate passenger airbag bolt setting does not apply to the beam ends. Follow the SRS precautions.', ''))
_specs('RM000001ATW001X · RM000001ATU001X · RM0000018PM000X · RM000001ATV001X',
    ('No.1 instrument panel brace', 'On the driver side of the center stack. Remove after the panel to floor brace at step 42. Install after the beam at step 2. Check the upper attachment and both lower fasteners against the heater drawing.', ''),
    ('Instrument panel to floor brace', 'No.2 in the front heater drawing. Locate the upper nut and the lower bolt. Remove at step 41 of safety pad removal and refit at step 3 of installation.', ''))
_specs('RM0000018SX000X · RM0000018SU000X · RM0000018SW000X · RM0000018SV000X · RM0000018UO000X',
    ('Rear A/C control switch', 'Disconnect battery negative and wait at least 90 seconds. Protect the trim, release four clips, pull down and unplug the short R8 lead. Install in reverse order and initialize affected systems. Verify the controls from the front and rear.', ''))
_specs('RM000001A3T000X · RM000001A3Q000X · RM000001A3R000X · RM000001A3S000X · RM0000018UO000X',
    ('Room temperature sensor, rear', 'For R34 at the headliner, disconnect battery negative and wait at least 90 seconds. Protect the trim, ease the sensor out and disconnect its plug. Install in reverse order and initialize affected systems.', ''))
T['Instrument panel brace mounting bracket'] = ('Fixed floor bracket for the removable instrument panel braces. Leave it on the body.', '', 'EPC-floor06')
_specs('RM000001BLH000X',
    ('Tail gate inside handle', 'One handle screw and a spacer. Step 19 gives no tightening torque. The two screws on the lock control are a separate joint.', ''),
    ('Tail gate lock cable', 'Release the retaining clamp and disconnect at the control. Steps 20 and 23. Keep the cable routed clear of the wiring and lamp.', ''))
_specs('RM000001DOH000X',
    ('Door control receiver', 'D27 on the left rear pillar. One bolt at the foot of the stay. No torque verified. Confirm the connector and Toyota test data before checking its supply. See Body wiring for the D27-5 discrepancy.', ''))
_specs('RM00000184S000X',
    ('Unlock warning switch', 'U1 slides into the lock guide. Secure the leads clear of the column and refit both steering column covers with three screws. No switch fastener.', ''))
T['Fusible link block'] = ('Disconnect battery negative first. The clamp feeds the starter cable and a stamped link separately. MAIN and ALT connect to the battery. ALT feeds the three J/B links and HTR. Identify F15 to F19 from the connector views. Never bridge a link.', '', 'EW-PS · EW-2UZFEL-P1 · PHOTO-FL06')
T['Fusible link block cover'] = ('Illustrated separately to show the internal links. Isolate battery negative before access. Inspect for heat damage. Keep all insulating covers in place in service.', '', 'EW-PS · EW-2UZFEL-P1 · PHOTO-FL06')
_specs('RM0000018O2000X',
    ('Power steering tube clamp', 'One clamp bolt holds the feed and return lines to the gear housing. Verify the separate return union specification before assembly.', '18'))
_specs('RM000000W6T003X · RM0000013F2002X',
    ('Drive plate front spacer', 'Captured under the drive plate. Leave the eight crank bolts in place. Engine installation step 28 and transmission inspection step 2 disagree. Confirm the current Toyota instruction by VIN before disturbing this joint.', ''),
    ('Drive plate rear spacer', 'Under the eight bolt heads. Leave the eight crank bolts in place. Engine installation step 28 and transmission inspection step 2 disagree. Confirm the current Toyota instruction by VIN before disturbing this joint.', ''),
    ('Drive plate mounting bolts', 'Leave the eight crank bolts in place. Engine installation step 28 and transmission inspection step 2 disagree. Confirm the current Toyota instruction by VIN before disturbing this joint.', ''))
_specs('RM0000018ZB000X · RM000000W6T003X · RM0000013F2002X',
    ('Torque converter', 'Six bolts to the drive plate. Identify the single first bolt before fitting. A750F step 10(a) calls it green, engine step 29(b) black. The catalog lists both finishes for 90119-09026. Stop if its identity is uncertain.', '48'),
    ('Torque converter setting bolts', 'Six bolts to the drive plate. Identify the single first bolt before fitting. A750F step 10(a) calls it green, engine step 29(b) black. The catalog lists both finishes for 90119-09026. Stop if its identity is uncertain.', '48'))
_specs('RM0000018ZB000X · RM000000W6T003X',
    ('Flywheel housing under cover', 'One bolt on the lower service opening. Refit after the six converter bolts. A750F installation step 10(b) and engine step 30 agree.', '18'))
_specs('RM000000SME003X · RM000000W6T003X · RM0000013F2002X',
    ('Rear crankshaft oil seal', 'Engine unit replacement step 3 permits either retainer method. Protect the crankshaft. Use the specified driver, fit flush to the retainer and apply MP grease to the lip. Resolve the drive plate torque before access.', ''))
_specs('RM000000SMJ003X · RM000000SMI004X',
    ('Rear oil seal retainer', 'Seven bolts at engine reassembly step 13(d). New O-ring. On dry faces follow the illustrated 1207B bead, 3 to 4.5 mm. Assemble within three minutes and wait at least an hour before starting.', '8.0'),
    ('Rear oil seal retainer O-ring', 'New O-ring at the block before installing the retainer. Follow engine unit reassembly step 13(c).', ''))
_specs('RM0000013F0002X · RM0000013FA005X',
    ('Transmission oil pump', 'Ten pump-to-case bolts only, unit reassembly step 32(e). Fit the No. 1 thrust race and a new outer O-ring coated with ATF. Hold the input shaft and seat gently to protect the rings.', '21'))
_specs('RM0000013FA005X · RM0000013F8004X',
    ('Transmission pump stator shaft', 'Fourteen bolts to the pump body. Front pump reassembly step 6(b). New inner O-ring at step 5.', '12'),
    ('Transmission pump seal rings', 'Fit the three rings with ATF at pump step 7. Limit end overlap to 8 mm, avoid spreading the ends and verify smooth rotation.', ''),
    ('Transmission front pump oil seal', 'Fit a new seal flush with the outer edge of the pump body using the specified driver. Use MP grease on the lip. Pump reassembly step 1.', ''),
    ('Transmission pump inner O-ring', 'Fit a new inner seal before the stator shaft. See pump reassembly steps 5 and 6.', ''))
_specs('RM0000013FA005X · RM0000013F0002X',
    ('Transmission pump outer O-ring', 'New seal around the assembled pump. Lubricate with ATF before seating the pump. See pump step 9 and unit step 32(b).', ''))
_specs('RM0000013F7005X · RM0000013FA005X',
    ('Transmission pump drive gear', 'Front pump reassembly steps 3 to 4. Lubricate with ATF and install the driven gear first. Check free rotation at step 8. Use the inspection limits for grade selection.', ''),
    ('Transmission pump driven gear', 'Front pump reassembly steps 3 to 4. Lubricate with ATF and install the driven gear first. Check free rotation at step 8. Use the inspection limits for grade selection.', ''))
_specs('RM0000013F0002X · RM0000013FC004X',
    ('Transmission input shaft', 'Turbine splines at the converter end. Follow unit reassembly steps 31 and 32 for the drum, bearing and pump race.', ''))
_specs('RM0000013F0002X',
    ('Transmission oil cooler tube unions', 'Two elbows at the case. Only if an elbow is removed, fit a new O-ring coated with ATF. Unit reassembly step 56. Separate from the tube nuts.', '29'),
    ('Transmission oil cooler tube union O-rings', 'One new O-ring on each removed elbow. Coat with ATF before installing to the elbow at unit reassembly step 56(a).', ''))
_specs('RM0000018ZB000X',
    ('Transmission oil cooler tube clamp', 'One clamp bolt at the two rigid tubes. Start the tube nuts by hand first. Assembly installation step 9(b).', '12'),
    ('Transmission oil cooler pipe, to the cooler', 'One tube nut on the elbow at the transmission. Assembly installation step 9(c). The reduced setting applies only to SST 09023-12701 in the illustrated arrangement.', '34 without SST, 31 with specified SST'),
    ('Transmission oil cooler pipe, from the cooler', 'One tube nut on the elbow at the transmission. Assembly installation step 9(c). The reduced setting applies only to SST 09023-12701 in the illustrated arrangement.', '34 without SST, 31 with specified SST'))
_specs('RM000001A8U001X · RM000001A8N000X',
    ('Rear No.1 seat armrest hinge', 'Two mounting bolts on the wider backrest after the hinge covers. No torque specified in step 12(c).', ''),
    ('Rear No.1 seat armrest bushings', 'Two sleeves at the center armrest pivots, shown with the hinge.', ''),
    ('Rear No.1 seat armrest hinge covers', 'After the armrest, remove the two screws and covers at step 12(b). Keep each cover with its hinge end.', ''))
T['Quarter storage lid, right'] = ('Lift the upper lid from its lower edge. Close it before driving. See the owner’s manual, pages 214 to 215.', '', 'OM60B63U · EPC-box06 · PHOTO-quarter06 · PHOTO-flap')
T['First-aid compartment cover'] = ('Release at the side finger recess. Secure the cover before driving. See the owner’s manual, pages 214 to 215.', '', 'OM60B63U · EPC-box06 · PHOTO-quarter06')
T['Quarter trim pocket No.1, right'] = ('The band retains a warning reflector. The reflector was optional. See the owner’s manual, pages 214 to 215.', '', 'OM60B63U · EPC-box06 · PHOTO-quarter06')
T['Quarter trim pocket No.2, right'] = ('The band retains a first-aid kit. The kit was optional. See the owner’s manual, pages 214 to 215.', '', 'OM60B63U · EPC-box06 · PHOTO-quarter06')
