"""Generate viewer joint markers. Run without Blender after editing.

The torque table supplies joint descriptions, torques and Toyota references.
These rules only choose locations, or add a short service note. A FAST tag
identifies geometry and may also be a nearby clamp, case screw or fixed stud.
Only show a tagged set after matching the joint, range and count. Selectors
measure x, |y|, z and radius in vehicle millimetres.

k         accepted model kinds (see fasteners.py)
count     expected attachment locations, checked independently of the text
take      use another part's positions on this side, keep our specification
as        use another part's entire joint (e.g. wheel → wheel nuts)
p / r     coordinate fallback for left or single part / optional right part
m         supplied coordinates measured on the model. Others use dashed marks
none      deliberately suppress geometry tags unrelated to this joint
self      mark a threaded part itself if no more specific point is available
note      service note where the torque table needs context or has no entry
"""
import json
import math
from pathlib import Path

F = {}
X, Y, Z = (1,0,0), (0,1,0), (0,0,1)

def select(name, count=None, k=None, **opts):
    if name in F:
        raise ValueError('duplicate marker rule '+name)
    if count is not None:
        opts['count'] = count
    if k is not None:
        opts['k'] = str(k)
    F[name] = opts

def src(part, k=None, **opts):
    if k is not None:
        opts['k'] = str(k)
    return dict(part=part, **opts)

def alias(name, joint):
    F[name] = {'as': joint}

def fixed(name, pts, **opts):
    select(name, len(pts), p=pts, m=1, none=1, **opts)

def text(name, note):
    select(name, none=1, note=note)

def ring_y(k, x, y, z, radius, degrees, size):
    def one(t):
        a = math.radians(t)
        return [k, round(x+radius*math.cos(a),2), y, round(z+radius*math.sin(a),2), *Y, size]
    return [one(t) for t in degrees]

# OM60B63U pp. 280 to 285. Wheel torque is for nuts on the studs only.
for end, cx, track in [('Front',0,1620), ('Rear',2850,1615)]:
    alias(end+' wheel and tire', end+' hub nuts')
    fixed(end+' hub nuts',ring_y(2,cx,track/2+99.5,382,75,range(90,450,72),16))
    text(end+' wheel center cap',
         'Use the beveled end of the wheel ornament remover at the edge. Keep fingers clear and avoid pulling by hand. See the owner’s manual, page 280.')
    select(end+' brake pads',none=1)
    select(end+' brake bleeder plug',1,self=1,
           note='Use a secured hose. Close before pedal release and refit the protective cap after bleeding.')
    text(end+' brake bleeder cap','Push-on cap. Tighten only the separate bleed screw.')
    select(end+' brake caliper',2,1,
           note='The two marks locate the mounting bolts. The bleeder is separate.')
    select(end+' door lock',3,3,
           note='Three precoated T30 screws only. Release the link protector clip first.' if end=='Front' else
                'Three precoated T30 screws only. The cable bracket has a separate screw.')
    select(end+' door outside handle',2,1)
    select(end+' door trim board',10 if end=='Front' else 7,35,
           note='The screw under the window switch is included. Two more screws are under caps.' if end=='Front' else
                'The screw under the window switch is included. Four edge clips are separate from the three screws.')
    select(end+' door inside handle',1,3,
           note='The handle has one screw behind the trim board. Release both control cables.')
    select(end+' door inside handle bezel',1,3,
           note='The bezel screw is under the small No. 2 cap.')
    select(end+' door bezel cap',none=1)
    select(end+' door weatherstrip',none=1)
    select(end+' door courtesy switch',1,1,
           note='Single body-side bolt below the rubber plunger.')
    select(end+' door speaker',3,3)
    select(end+' door lock striker',2,3)
    select(end+' door check',3,take=[src(end+' door check guide',2),src(end+' door check bracket',1)])
    select(end+' door check guide',2,2)
    select(end+' door check bracket',1,1)
    select(end+' door check cover',none=1)
    for level in ('upper','lower'):
        select(end+' door hinge, '+level,2,2 if end=='Rear' and level=='upper' else 1)
        select(end+' door hinge leaf, '+level,2,1)

select('Transfer ground cable',1,1,
       note='The marked bolt is at the transfer. The body attachment is separate.')
select('Front door trim screw caps',none=1)
select('Front door lock cylinder',1,1,
       note='Separate cylinder bolt. The two outside handle bolts are marked on the handle.')
select('Rear door latch cables',1,3,
       note='Single cable bracket screw. No torque specified for this screw.')
select('Front door tweeter',1,3)
select('Outer rear view mirror',3,1,
       note='Support the mirror before releasing the bolts. Separate both electrical connectors.')
# Separate the three pad nuts and two bar bolts. The bar end plates
# have different fasteners with no torque stated in the pad drawing.
fixed('Front passenger airbag',
    [[1,965.38,y,1067,*X,8] for y in (-426,-366)]+
    [[2,x,y,1173.86,0,0,-1,6] for x,y in ((800,-270),(800,-500),(989,-392))],
    note='Two bolts to the beam below. Three nuts at the rim of the module. See the two different specifications. Use SRS precautions.')
fixed('Instrument panel reinforcement',
    [[1,768.75,681,1056,*X,8],[2,768.75,681,984,*X,8],
     [2,862.25,-683,1091,*X,6],[2,862.25,-683,1036,*X,6]]+
    [[1,619.48,338,1086,*X,8],[1,622.61,457,1086,*X,8],[2,622.9,531,1068,*X,8]],
    note='Illustrative mounts. The passenger airbag bolts are shown separately on the airbag.')
for side,brace in ((1,'No.1 instrument panel brace'),(-1,'Instrument panel to floor brace')):
    fixed(brace,[[2,942,142*side,1036,*X,6],[1,939,132*side,813,*X,6]]+
        ([[1,925.7,183,844,*X,6]] if side>0 else []),
        note='Keep the upper nut separate from the lower hardware. See the front heater and safety pad drawings.')
fixed('Rear A/C control switch',[[5,2325+s*27.5,425+y,1791,s,0,0,6]
    for s in (-1,1) for y in (-25.4,25.4)],note='Four spring clips. Pull down only far enough to unplug R8.')
select('Pillar assist grip',2,3)
select('Front pillar garnish',none=1)
select('Rear lateral control rod',2,1)

# RM0000018RT000X. Five inner bolts hold the disc and six small nuts
# secure the drive flange. Neither joint uses wheel nut torque.
select('Front brake disc',5,1,
       p=ring_y(1,0,828,382,72,range(126,486,72),8),
       note='These bolts are on the inboard face of the hub.')
select('Front drive flange',6,2)
select('Front hub adjusting nut',1,2)
select('Front hub lock nut',1,2)
select('Front axle hub',11,take=[src('Front brake disc',1),src('Front drive flange',2)],
       note='Five inner disc bolts and six outer flange nuts. The pressed wheel studs stay in the hub.')
select('Rear brake disc',none=1)
# fasteners.py merges each rear serration stud and nut. Place the marks
# on the actual inboard nut flats instead of the middle of each stud.
for name in ('Rear brake backing plate','Rear axle hub','Rear axle shaft'):
    fixed(name,ring_y(2,2850,752,382,64,(55,125,235,305),11))
select('Steering gear bolts',2,1)
select('Steering gear',2,take=[src('Steering gear bolts',1)],
       note='The marks locate the two gear mounts. The tube clamp is separate.')
fixed('Steering rack end',[[0,-222,319,401.4,*Y,16]])
# The castle nuts and cotter pins move independently of the knuckle.
# Keep each arm's locator on the matching nut, including the mirrored side.
lower_joint = 'Front lower ball joint nut and cotter pin'
upper_joint = 'Front upper ball joint nut and cotter pin'
select('Steering knuckle',2,take=[src(upper_joint,2),src(lower_joint,2)])
select('Front lower suspension arm',1,take=[src(lower_joint,2)],
       note='The mark locates the ball joint only. Verify the pivot specification before work.')
for side in ('front','rear'):
    select('Lower arm pivot bolt, '+side,1,2,
           note='Nut shown. Toyota’s plate and written procedure disagree. Verify the current pivot specification by VIN before work.')
select('Torsion bar torque arm',2,take=[src('Torsion bar torque arm nuts',2)])
select('Torsion bar torque arm nuts',2,2,
       note='Unload the bar and remove it first. The short bolt stays in the lower arm.')
select('Torsion bar torque arm bolt',1,1,
       note='The long bolt is removable. Torque both nuts at the arm.')
select('Torsion bar adjusting bolt',1,1,
       note='Stored spring energy. Mark both spline joints and measure A before careful unloading. See Replace a front torsion bar.')
select('Torsion bar anchor bracket bolt',1,1,
       note='The transverse support carries BOTH springs. Fully unload both sides before support work.')
select('Front upper suspension arm',3,take=[src('Front upper suspension arm',1),
       src(upper_joint,2)])
select('Front suspension crossmember',5,take=[src('Front suspension crossmember',2),
       src('Front differential support, left',1,x=[96,123])])
select('Front differential support, left',3,1)
select('Front differential support, right',3,1)
select('Front differential mount cushion',1,1)
text('Front stabilizer bar','See the left and right bracket cards for the four mounting bolts. Use new bolts.')
text('Rear stabilizer bar','Select each axle bracket to locate its two bolts. Support the axle as Toyota specifies.')
select('Front stabilizer bar bracket',2,1,
       note='Install new mounting bolts. RM000001AEB000X marks them non-reusable.')
select('Front stabilizer link',2,12)
select('Rear stabilizer bar bracket',2,1)
select('Rear stabilizer link bracket',2,1)
select('Rear stabilizer link',2,12,
       note='Replace the upper nuts on both sides. Each lower fork has a bolt and nut.')
select('Tie rod end',2,2)
select('Front speed sensor',k=1)
select('Rear speed sensor',k=1)
select('Parking brake lever',3,1)
select('Parking brake bellcrank',3,12)
select('Brake pedal bracket',6,12)
select('Brake master cylinder and booster',5,
       take=[src('Brake pedal bracket',2),src('Brake master cylinder and booster',2)])
select('Brake booster pump hose and tube',2,2)
# RM0000019ZE000X step 7 and RM0000019ZF000X step 4. Two opposing
# bolts retain the pump. Three more bolts hold the pump brackets and
# two fasten the accumulator bracket. Torque remains on hold.
booster_brackets='Brake booster pump brackets'
select('Brake booster pump motor',2,take=[
       src(booster_brackets,1,x=[419,425],z=[910,922])])
select(booster_brackets,5,take=[
       src(booster_brackets,1,x=[448,455],z=[918,928]),
       src(booster_brackets,1,x=[535,568],z=[914,927]),
       src(booster_brackets,1,z=[1012,1022])])
select('Brake booster pump wire',4,3)
# RM0000019ZE000X steps 2 to 3. Exclude the separate level-switch clamp bolt.
select('Brake fluid reservoir',3,3)

# Engine. Reject service covers, installation studs and wiring clips.
select('Ignition coils',4,1)
def plugs(s):
    # 16 mm hex at u=270.5 in lc_ignition, with the block's bank stagger.
    a = math.sqrt(.5)
    return [[0,round(40+(x-650)*.96-10.5*s,2),round(s*a*270.5,2),
             round(660+a*270.5,2),0,round(s*a,4),round(a,4),10] for x in (413,523,633,743)]
fixed('Spark plugs',plugs(1),r=plugs(-1))
select('Fuel delivery pipe and injectors',2,2)
select('Front fuel pipe',3,1)
select('Fuel return pipe',3,1)
select('Fuel return and EVAP hose clips',2,5,
       note='Paired routing clips, separate from the clamp at the upper return connector. Match the original routing and support both hoses.')
select('Fuel pump plate and sender gauge',8,take=[src('Fuel tank vent tube set plate',1)])
select('Fuel pressure pulsation damper',1,7)
select('Fuel filter',1,take=[src('Fuel main tube',2,x=[530,580])])
select('Charcoal canister',3,1)
select('V-bank cover',4,12,
       note='Two front bolts and two rear cap nuts. Lift the cover clear of both rear studs and the oil cap.')
for number in range(1,5):
    select(f'V-bank cover bracket No.{number}',1,1,
           note='Bracket to intake manifold. The cover hardware is marked on the cover itself.')
select('Oil filler cap housing',2,2)
text('Oil filler housing gasket','Use a new gasket at the filler housing. The two nuts are marked on the housing.')
select('Intake manifold',10,12)
fixed('ACIS vacuum valve (VSV)',[[1,115,-14,973.44,0,0,-1,6]])
fixed('ACIS VSV wire',[[1,190,-107,1061.56,0,0,1,6]])
text('ACIS actuator rod','Part of the manifold linkage. Do not force or adjust the rod.')
select('Throttle body',4,12,y=[0,58])
select('Air flow meter',2,3)
select('Intake air connector',4,1)
select('Air switching valve',2,1,x=[280,300])
select('Air injection control driver',2,1,y=[720,780])
select('Alternator',3,12,
       note='The marks locate the mounting hardware. Identify the output terminal separately.')
select('Alternator coil',4,1)
select('Starter motor',3,take=[src('Starter drive housing',1,x=[230,266]),src('Starter magnetic switch',4)])
select('Starter drive housing',2,1,x=[190,215])
select('Starter magnetic switch',2,24)
select('Starter wire protector',1,1)
select('Water bypass pipe',1,2)
select('Water inlet housing',2,1)
alias('Thermostat','Water inlet')
alias('Thermostat gasket','Water inlet')
select('Fan bracket',4,12)
select('Fan',4,2)
select('Fluid coupling',4,2,x=[-424,-390])
select('Fan pulley',4,take=[src('Fluid coupling',2,x=[-424,-390])])
select('Rear heater inlet cover',3,3)
select('Rear heater power transistor',2,3)
select('Rear heater inlet temperature sensor',1,3)
select('Rear air mix servomotor',3,3)
select('Rear heater unit case',3,1)
select('Rear cooling unit case',3,1)
select('Rear cooler blower motor',3,3)
select('Rear A/C amplifier',2,3)
select('Rear cooler power transistor',2,3)
select('Rear cooler tube plate',1,1)
select('Rear expansion valve with magnetic valve',2,1)
fixed('Rear cooler floor tubes',[[2,3317,-797,896,*Z,9],[2,3317,-762,896,*Z,12]],
      note='Inside the case, counterhold the opposite fitting. The smaller pipe is liquid and the larger one is suction.')
for n in ('liquid','suction'):
    select('A/C '+n+' tube, rear, under the floor',1,take=[src('Rear cooler tube plate',1)])

select('Fan shroud',3,1)
select('Radiator side plate',4,1)
select('Radiator lower bracket',2,2)
select('Radiator upper collar',1,2)
select('Radiator lower collar',1,1)
select('Radiator reserve tank',2,1)
fixed('Radiator',[[2,-587,s*410,985,-1,0,0,8] for s in (1,-1)]+
                 [[1,-550,s*410.5,717,0,0,1,8] for s in (1,-1)],
      note='Upper nuts face the grille. Lower bolts pass down through the collars. Select either collar to see its own joint.')
text('Radiator support','Body structure. For the radiator itself, select its upper or lower collar. The side plates are separate parts.')
text('Radiator lower body stay','No.1 stay on the body. Leave it attached for radiator replacement. No separate torque confirmed for the pair of body bolts.')
select('A/C discharge pipe clamps',2,2)
select('Radiator wire brackets',2,1)
select('Cylinder head',10,take=[src('Cylinder head bolt set',1)])
select('Cylinder head cover',9,take=[src('Cylinder head cover fasteners',1)])
def manifold_nuts(s):
    # Match lc_manifolds.flanges, lc_heads.studxy and lc_engine.BK.
    # Other nearby hexes belong to the air rail. The two banks are
    # staggered by 21 mm. This is a location list, not tightening order.
    v=94+21
    q=math.sqrt(.5)
    return [[2,round(40+(x-650)*.96-10.5*s+sign*dx,2),
             round(s*q*(u+v),2),round(660+q*(u-v),2),
             0,round(s*q,4),round(-q,4),10.4]
             for x,sign in ((413,1),(523,1),(633,-1),(743,-1))
             for dx,u in ((12,325),(23,260))]
fixed('Exhaust manifold',manifold_nuts(1),r=manifold_nuts(-1))
select('Seat belt shoulder adjuster',2,1)
select('Seat belt lap anchor cover',none=1)
select('Seat belt shoulder cover',none=1)
select('Center pillar garnish, upper',none=1)
select('Front seat outer belt',none=1,note='Use the Toyota illustration for the separate anchor and retractor torques. Never disturb the pretensioner.')
# 2006 RM0000018YC000X, steps 1 to 5. Each pair of flange bolts
# travels with the downstream assembly in the pipe removal sequence.
select('Exhaust manifold heat insulator',4,1)
select('Exhaust front pipe',3,2,note='The three marks are the manifold nuts. The outlet hardware moves with No.2 on the left and the center pipe on the right.')
select('Exhaust front pipe No.2',2,2,note='The two marks are at the left front pipe. The other end connects to the center pipe.')
select('Exhaust center pipe',4,2,note='The four marks are the nuts on the two inlet flanges.')
select('Exhaust catalytic converter',none=1)
select('Exhaust pipe clamp',1,1)
select('Timing belt cover No.1',4,1)
select('Timing belt cover No.2',2,1)
select('Timing belt cover No.3',4,12,partial=1)
select('Timing belt tensioner',2,1)
select('Drive belt idler pulley',1,take=[src('Drive belt idler cover plate',1)])
text('Rear heater pipe supports','Illustrated mounting positions only. Check the clips on both pipes. Match fasteners to the truck.')
select('Camshaft bearing caps',22,1,partial=1)
# RM000000SM0004X and SM1004X. Never mark the four integral setting
# screws on a timing tube. Draw the two separate circles at their real
# model positions on the front of the pulley and the rear of the gear.
def timing(x,r=0,a=0,d=-1,b=6):
    y,z=math.sqrt(.5)*318.8,660+math.sqrt(.5)*380.6
    return [[1,x,round(y+r*math.cos(w),3),round(z+r*math.sin(w),3),d,0,0,b]
            for w in [a+j*math.pi*.5 for j in range(4 if r else 1)]]
def timing_r(p):
    return [[k,x,round(y-math.sqrt(2)*318.8,3),z,d,0,0,b] for k,x,y,z,d,_,_,b in p]
for item,coord in [('Camshaft timing pulley bolts',timing(-337.05,49.75,.68)),
                   ('Camshaft drive gear screws',timing(-231.01,22.38,math.pi/4,1))]:
    fixed(item,coord,r=timing_r(coord))
alias('Camshaft timing pulley','Camshaft timing pulley bolts')
import lc_belt
def plate_bolts(s,no2):
    x=-289.11 if no2 else -286.31
    rows=lc_belt.rear_mounts(s)
    return [[1,x,round(y,3),round(z,3),-1,0,0,6] for y,z in (rows[1:] if no2 else rows[:1])]
fixed('Rear timing belt plate',plate_bolts(1,False),
      r=plate_bolts(-1,False)+[[1,-288.3,-159,896,-1,0,0,6]])
fixed('Rear No.2 timing belt plate',plate_bolts(1,True),r=plate_bolts(-1,True))
alias('Camshaft drive gear','Camshaft drive gear screws')
fixed('Camshaft timing tube screw plug',timing(-364.83,b=12))
fixed('Camshaft timing tube bolt',timing(-350.33,b=10.25))
text('Camshaft timing tube','Leave all four housing setting screws in place. Select the center plug, seal washer and center bolt separately.')
select('Power steering pump',3,1)
select('Front door window regulator',6,1,z=[600,1100])
select('Rear door window regulator',4,1)
select('Roof rack side rail',5,take=[src('Roof rack mounting bolts',1)])
select('Roof rack mounting bolts',5,1)

# RM0000018ZC000X, 8ZB000X, 8CW000X. Keep converter, case, transfer,
# mount, crossmember and flange locations distinct even with a joined mesh.
select('Automatic transmission (A750F)',10,1,x=[240,314],
       note='Use the installation drawing to distinguish the two bolt types.')
# Physical locations on separate subparts. The cutaway shows all six
# setting bolts, although the service cover exposes one at a time.
select('Torque converter',6,take=[src('Torque converter setting bolts',1)])
select('Torque converter setting bolts',6,1)
select('Drive plate and ring gear',8,take=[src('Drive plate mounting bolts',1)])
select('Drive plate mounting bolts',8,1)
select('Flywheel housing under cover',1,1)
select('Rear oil seal retainer',7,1)
select('Transmission pump stator shaft',14,1)
select('Transmission mount',4,1)
select('Transmission crossmember',10,12)
select('Transmission breather tube',3,1,partial=1)
select('Transmission oil cooler',12,1)
select('Transmission oil cooler pipe, to the cooler',1,2)
select('Transmission oil cooler pipe, from the cooler',1,2)
select('Transmission oil cooler tube clamp',1,1)
select('Transmission oil cooler tube unions',2,7)
select('Transmission oil pump',10,1,
       note='The marks locate only the pump-to-case bolts.')
select('Transmission oil strainer',4,1)
select('Transmission oil pan',20,1)
select('Transmission valve body',19,1)
select('Transmission solenoid S1',1,1)
select('Transmission solenoid S2',1,1)
select('Transmission solenoid SR',2,1)
for pair in (('SL1','SLT'),('SL2','SLU')):
    for coil in pair:
        alias('Transmission solenoid '+coil,'Solenoid lock plate, '+' and '.join(pair))
select('Neutral start switch',2,12,size=[5,10])
select('Transmission shift control rod',2,25,
       note='Only the swivel nut at the floor lever has a torque setting here. Use the pin and clip at the transmission.')
select('Shift lever',7,take=[src('Shift lever',1),src('Transmission shift control rod',2)])
select('Transfer shift lever',4,1)
select('Transfer shift lever rod',2,25)
select('Transfer case (HF2A)',6,1,x=[935,990])
select('Transfer front extension housing',6,1)
select('Transfer rear extension housing',9,1,x=[1130,1165])
select('Transfer oil strainer',2,1)
select('Transfer oil pump plate',3,1,
       note='Three bolts around the output bore. The separate pump cover has T30 screws.')
select('Transfer oil pump cover',3,3,
       note='Three T30 screws. Two opposite holes for removal bolts are separate.')
select('Transfer oil pump relief plug',1,3,
       note='Hex socket in the rear extension. The spring, ball and seat are grouped with this plug.')
select('Center differential lock motor',4,1,z=[608,632])
for end in ('Front','Rear'):
    name = end+' propeller shaft'
    select(name,8,take=[src(name+' flange yoke, '+s,12) for s in ('front','rear')])
    for side in ('front','rear'):
        select(name+' flange yoke, '+side,4,12)
for name in ('Center differential lock indicator switch','Transfer L position switch',
             'Transfer neutral position switch','Front differential drain plug',
             'Front differential filler plug','Rear differential drain plug',
             'Rear differential filler plug','Transfer drain plug','Transfer filler plug',
             'Transmission drain plug','Transmission overflow plug','Transmission refill plug',
             'Oil pressure sender','Oil pump relief plug','Oil filter',
             'AHC bleeder plug, front','AHC bleeder plug, rear'):
    select(name,1,self=1)

# AHC hardware. Exclude actuator case screws and sensor cover screws.
for side in ('front','rear'):
    select('AHC damping actuator, '+side,3,12)
    select('AHC pressure hose, '+side,3,12)
    select('AHC globe, '+side,1,7)
    lower=side.title()+' shock lower '
    select(lower+'bolt',1,1)
    if side=='front':select(lower+'nut',1,2)
    select(side.title()+' shock absorber',2,take=[
        src(side.title()+' shock top nut',2),src(lower+'bolt',1)])
select('AHC height sensor, front',5,take=[
       src('AHC height sensor, front',1,y=[463,482]),
       src('AHC height sensor, front',2,z=[550,750])])
select('AHC height sensor, rear',3,take=[
       src('AHC height sensor, rear',1,x=[2600,2620]),
       src('AHC height sensor, rear',2,z=[500,530])])
# Seat adjuster, pan and backrest have independent four-bolt joints.
fixed('Front seat mounting bolts',
      [[1,1294,y,628,-.6,0,.8,10] for y in (181,566)]
      + [[1,1816,y,620,*Z,10] for y in (181,566)])
alias('Front seat adjuster','Front seat mounting bolts')
select('Front seat cushion frame',4,1)
alias('Front seat cushion','Front seat cushion frame')
select('Front seatback frame',4,take=[src('Front seat power drive',1,x=[1750,1810],z=[830,917])])
alias('Front seat back','Front seatback frame')
fixed('Front seat inner belt',[[1,1726,126,788,0,-1,0,10]])
fixed('Front seat inner shields',[[3,x,y,z,0,-1,0,4.2] for x,y,z in
      ((1341,143,751),(1632,143,774),(1668,143,792),(1787,140,860),(1436,154,692))])
fixed('Front seat cushion shield',[[3,1354,617,699,0,0,-1,4.6],
      [3,1471,617,699,0,0,-1,4.6],[3,1678,617,704,0,0,-1,4.6],
      [3,1854,636.1,840,0,1,0,4.5]])
fixed('Power seat switch',[[3,x,608,z,0,-1,0,4.2] for x,z in ((1424,751),(1470,792),(1550,752))])
fixed('Lumbar support switch',[[3,x,617,770,0,-1,0,4] for x in (1592,1642)])
fixed('Front seat lumbar adjuster',[[1,1892,y,1177,0,1,0,5.7] for y in (225,527)])
text('Front seat power drive','Gears and shafts are shown in the adjuster. See the seatback frame for the four attachment bolts.')
select('AHC fluid reservoir',2,1)
select('AHC reservoir bracket',2,1)
select('AHC pump and motor',3,take=[src('AHC pump and motor',1,z=[882,891]),
                                    src('AHC pump and motor',2)])
select('AHC pump bracket',4,12)
select('AHC pump attenuator',2,1)
# RM000001BYC002X plates 2 and 5. Both pad screws stay with the
# wheel. The set nut secures the hub and has a separate torque.
select('Steering wheel',1,take=[src('Steering wheel nut',2)])
select('Steering wheel nut',1,2)
select('Spiral cable',4,3)
select('Steering wheel pad screw',1,3)
select('Steering wheel pad (airbag)',2,take=[
       src('Steering wheel pad screw L',3),src('Steering wheel pad screw R',3)])
select('Steering main shaft',1,1,x=[815,920])
select('Steering upper intermediate shaft',1,
       take=[src('Steering main shaft',1,x=[815,920])])
select('Steering sliding yoke',2,1)
select('Steering shaft lower joint',1,1)
select('Steering intermediate shaft',3,take=[
       src('Steering shaft lower joint',1),src('Steering sliding yoke',1)])
select('Steering column',4,2)
select('Steering column hole cover',4,1)
select('Steering control valve housing',2,1)
select('Steering turn pressure tubes',4,27)
select('Steering rack guide',1,2)
select('Power steering tube clamp',1,1,
       note='One bolt holds the paired feed and return tubes to the gear. The pipe unions have separate specifications.')
select('Power steering pressure hose',2,1,
       note='The tube clamp is separate. Confirm the pump-end discrepancy before tightening.',
       take=[src('Power steering pressure hose',1,z=[835,900]),
             src('Power steering pressure hose',1, y=[140,320])])

# U.S. washer plate 850440F. Bolt positions and access are estimated
# from the original assembly in IH8MUD thread 1338764, posts 33 to 35.
select('Washer jar bolts',3,1,
       note='Three shared bolts. One lies above the long channel in the bottom of the shield.')
for p in ('Windshield washer jar','Washer jar protector'):
    select(p,5,take=[src('Washer jar bolts',1),src('Windshield washer jar',5)],
           note='Three bolts and two bottom clips marked. The outboard hook also locates the shield. Support the tank before releasing any mount.')
select('Washer jar filler',1,5,note='Upper retainer at the support. A separate packing seals the lower inlet.')
text('Washer jar cap','Snap cap with a ring around the filler neck. The filter lifts out separately.')

# U.S. 520357C. Mark each joint once, at its lower nut. The pair of
# short flange bolts at No.2 and the rear mount are separate fixings.
for i in range(1,6):
    flange=i in (2,5)
    select(f'Body mount cushion {i}',3 if flange else 1,2,
           note=('One through bolt and two short flange bolts.' if flange else 'One through bolt.')+
           ' Lower nuts marked. Support the body and frame independently before loosening mounts. Check the Toyota service information for this vehicle.')

# EM0011U and RM000001ATV001X. Select the actual attachment heads,
# excluding the ornamental grilles, crease lines and spring leaves.
select('Defroster nozzle',5,3)
for n in (1,4):select(f'No.{n} register',2,3)
for n in range(2,6):select(f'Heater to register duct No.{n}',1,3)
select('Air duct (vent)',2,3)
select('Center register',6,5,note='Illustrative retainer locations per RM0000018T5000X. Panel chapter gives different counts. Release each lead and check for remaining clips. Do not pull against resistance.')

# Front blower. One motor screw at each tab, independent of the
# harness retaining screw and the controller (RM0000018QE000X).
select('Front blower motor',3,3)
select('Blower motor controller',1,3)
select('Blower motor wire',1,3)
select('Air inlet servomotor',3,3)
select('Blower unit case',3,12)
select('Automatic antenna relay',2,3)
select('Front cooling unit case',6,23)
select('Front cooler cover No.1',8,3)
select('Front expansion valve',2,1)
select('Evaporator tubes',2,take=[src('Front expansion valve',1)])
select('Glove compartment door',2,3,
       note='Support the bin, remove the two screws and release the clip on the damper cord.')
select('Glove compartment door damper',2,3)
select('Lower No.2 panel',3,3)
select('A/C condenser',2,take=[src('A/C discharge tube',1),src('A/C liquid tube, condenser to pressure switch',1)],
       note='Marks the two pipe bolts. Select the upper, lower and center brackets separately for their ten bolts.')
select('A/C condenser upper bracket',2,1)
select('A/C condenser center bracket',1,1)
select('A/C condenser lower bracket',2,1)
select('A/C liquid tube, condenser to pressure switch',1,1)
select('A/C pressure switch',none=1,self=1)
select('A/C compressor',3,1)
select('A/C clutch pressure plate',1,1)
select('A/C discharge tube',2,127)
select('A/C discharge hose',1,1)
select('A/C suction hose',1,1)
select('Radiator grille',3,3)
# Four fitted positions on the two-boss rail ends. Eight access ports.
select('Front bumper reinforcement',4,1)
select('Front bumper cover',9,135)
select('Fog light',1,2)

# US RM0000018IM001X (receiver), RM000001BPT000X and RM000001F96000X.
# The ball ends are shown separately. The 18 N·m setting belongs only
# to the support's lower attachment to the body.
select('Hood lock',3,12)
select('Hood lock support',1,1)
select('Hood release cable',none=1,
       note='The modeled retaining tabs belong to the cable guard. Confirm the installed guard fasteners before disturbing the cable.')
select('Hood support',1,1)
select('Hood support rod',1,1)
select('Hood hinge',2,1)
select('Hood hinge leaf',2,1)
# Toyota 530604F and 550469-E. Positions are estimated.
select('Hood insulator',10,5,note='Ten insulation pad clips on this production range.')
select('Headlamp cover to hood seal',14,5,note='Fourteen clips retain the leading seal.')
select('Hood to radiator support seal',11,5,note='Eleven clips retain the inboard seal.')
select('Hood to cowl top seal',10,5)
# RM000001A02000X and RM0000019ZZ000X.
select('Windshield wiper motor',4,1)
select('Windshield wiper link',6,1)
select('Front wiper, driver',1,2)
select('Front wiper, passenger',1,2)


# US RM000001BLG000X plates 1 to 3 and RM000001BLH000X steps 10 to 25.
select('Back door inside handle',2,1)
select('Back door lock control',3,1)
select('Back door outside handle',3,1)
select('Back door lock',4,1)
select('Upper back door striker',2,1)
select('Tail gate inside handle',1,3)
select('Tail gate lock control',2,3)
select('Tail gate key cylinder',2,1)
select('Tail gate lock',3,3,note='T30 screws. Release the control cable from its clamp first.')
select('Back door striker',2,1)
select('Tail gate stay',2,3,note='Support the gate before undoing the stay. T30 screws, one at each end.')

# Where the current part has no distinct matching joint, keep the torque
# table and its warnings visible but do not label unrelated minor hardware.
select('Engine ECU',3,3)
for name in ('Skid control ECU','Parking lock pawl',
             'Drive belt tensioner',
             'Air injection vacuum valve (VSV)','Radio receiver bracket'):
    select(name,none=1)

text('Air cleaner element','The case retains the element. Check the seating of the seal before closing the cover.')
text('Radiator cap','Never open a hot cooling system. Wait until the engine and radiator have cooled completely. See the owner’s manual, page 316.')
text('Oil filler cap','Hand-operated cap. Keep debris out of the filler neck.')
text('Engine room R/B cover','Release the cover clips.')
text('Heater relay','Five blades. Verify the markings and contact diagram on the installed relay.')
text('Circuit opening relay (C/OPN)','Socket-mounted relay. Verify the connector and locking tabs before removal.')
text('Drive belt','The tensioner keeps the belt under spring load. Follow the routing diagram and the specified release procedure.')
text('Timing belt','Set and verify timing before releasing belt tension. Follow the engine procedure for crank and cam positions to prevent valve damage.')

if __name__ == '__main__':
    out = Path(__file__).resolve().parent/'page'/'fast_add.json'
    out.write_text(json.dumps(F,separators=(',',':')),encoding='utf-8')
    print('FAST ADD',len(F))
