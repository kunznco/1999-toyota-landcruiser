"""Right rear cooler of the US 2006 UZJ100.

Assembly hierarchy from RM0010U 18PS..18PQ and EPC 87-14. The
intake follows the grille at the quarter, the outlet the No.1 roof
duct. Molded sections, pipe bends and cable lengths are estimates.
Observed details and comparison vehicles are listed in MODEL.md.
"""
import math
import numpy as np
from lc_lib import part, box, loft, tube, bolt, pipe, cut
from lc_frame import turn, rrect
from lc_mat import mat, BLACK, DARK, STEEL, ALLOY, RUBBER
from lc_engine import ALU, BOLT, HOSE
from lc_engine_plugs import connector
from lc_connectors import SHELL,LOCK
from lc_seat_heater_unit import CASE, screw
import lc_heating
from lc_lube import hollow

A=G='Air conditioning'
H='A/C sub wire'
S='Rear cooling unit case'
U='Rear evaporator'
V='Rear expansion valve with magnetic valve'
LOW='Rear cooler floor tubes'
HIGH='Rear evaporator pipes'
JOINT='Rear cooler tube plate'
BLOWER='Rear cooler blower motor'
PLENUM='Rear cooler blower housing'
TRIM='Quarter trim panel R'
X,Y,Z=np.eye(3)
P=lambda *q:np.array(q,float)
SEAL=mat('Rear valve seals',(55,74,58),0,.8)
BLUE=mat('Harness wrap',(49,102,172),0,.47)
WHITE=SHELL
N={
 'RRS':(2680,-53,1804),'RCS':(2325,296,1811),
 'RAM':(3325,-701,1030),'RPT':(3345,-727,1126),
 'RRL':(3547,-754,1128),'RES2':(3421,-707,1099),
 'ACvalve':(3343,-697,1002),'ACtop':(3364,-705,1113),
 'RBL':(3511,-817,1114),'RVL':(3349,-723,1013)}
GUIDES={
 ('RQ','RAM'):[(3322,-719,808),(3295,-706,833),(3279,-706,910),
                  (3279,-703,975),(3297,-699,1028)],
 ('ACvalve','RVL'):[(3347,-703,1012),(3349,-714,1013)],
 ('ACvalve','ACtop'):[(3347,-698,1014),(3365,-703,1032),(3364,-705,1096)],
 ('ACtop','RPT'):[(3341,-712,1131),(3342,-720,1129)],
 ('ACtop','RRL'):[(3387,-729,1129),(3425,-737,1128),(3456,-741,1129),
                  (3494,-749,1126),(3530,-744,1125)],
 ('ACtop','RES2'):[(3384,-704,1116),(3404,-704,1114)],
 ('ACtop','RBL'):[(3363,-725,1126),(3360,-751,1126),(3403,-781,1126),
                  (3468,-782,1127),(3497,-795,1121)]}

def wiring(nodes,seg):
    nodes.update(N)
    # AC-REA pp. 3 to 7. BW1 is the local cooler sub-harness connection.
    # The amplifier harness continues directly to R8 and R34, outside
    # BW1. This branch follows the floor wire up the rear pillar.
    for i,(name,r,a,m,b) in enumerate(seg):
        if name!=H:continue
        if (a,b) in (('RQ','RAM'),('RAM','RRS'),('RRS','RCS')):
            seg[i]=('Floor No.2 wire',6 if a=='RQ' else 4.8,a,m,b)
        # Two taped breakouts. Neither the R15 solenoid wires nor the
        # other leads pass through the R21 sensor or R16 connector.
        if b in ('RES2','RBL','RRL'):
            seg[i]=(H,3 if b in ('RES2','RBL') else r,'ACtop',[],b)
        if b=='RVL':seg[i]=(H,2.6,'ACvalve',[],b)
    seg.extend([(H,4.6,'ACvalve',[],'ACtop'),(H,3.6,'ACtop',[],'RPT')])
    for i,(name,r,a,m,b) in enumerate(seg):
        if (a,b) in GUIDES:seg[i]=(name,r,a,GUIDES[a,b],b)

def socket(code,p,u,v,key,colors,color=WHITE,w=19,h=14,depth=12):
    connector(code,H,p,u,v,N[key],w,h,{i+1:c for i,c in enumerate(colors)},
              depth,.91,insert_color=color,wells=True)

def intake(s):
    # Rectangular gasket surrounding the inlet, on the back of the
    # slatted panel. The elbow opens into the lower air box.
    shape=[]
    for y,x,w,z,h in [(-724,3550,64,897,60),(-701,3577,64,896,69),(-691,3591,63,898,75)]:
        shape.append(np.array([(x+i,y,z+j) for i,j in rrect(-w,w,-h,h,9)]))
    def inset(a,k=3.1):
        return a-(a-a.mean(axis=0))*k/72
    if s:
        from lc_cabin import yq
        # The trim rolls outboard toward the hatch. Carry the whole seal
        # to the back of that panel, instead of a parallel slab of foam.
        q=shape[-1]+Y*.4
        def front(p):
            return [(x,-yq(x,z)-.78,z) for x,y,z in p]
        loops=[inset(q,-4),front(inset(q,-4)),front(inset(q,5)),inset(q,5)]
        loft('foam gasket',loops+[loops[0]],BLACK,G,caps=False)
    else:
        loft('inlet',shape+[inset(a) for a in shape[::-1]]+[shape[0]],CASE,G,caps=False)

def case():
    with part(S,A,'estimated',55,out=Y,move=TRIM+'; Rear cooler air duct; '+JOINT):
        def section(x,z,h,b,i):
            return [(x,y,k) for y,k in rrect(-855+i,-722-i,z+i,h-i,b)]
        stations=[(3307,902,1072,15),(3328,856,1092,16),(3373,807,1098,16),
            (3418,792,1098,16),(3472,804,1101,17),(3545,829,1095,19),
            (3593,814,1078,13),(3624,811,1073,14)]
        loft('case',[section(*a,0) for a in stations],CASE,G)
        inner=[(x+(3 if i==0 else -3 if i==len(stations)-1 else 0),z,h,b)
               for i,(x,z,h,b) in enumerate(stations)]
        cut(loft('case interior',[section(*a,3) for a in inner],CASE,G))
        cut(box('grille entry',(3486,-741,838),(3615,-714,955),BLACK,G,10))
        cut(box('outlet',(3555,-836,1046),(3615,-746,1114),BLACK,G,9))
        cut(box('pipe block opening',(3377.35,-870,780),(3428.65,-826.34,813.25),BLACK,G,3))
        # The retainer must be able to slide off both pilot tubes.
        # Form a short relief behind the twin pad without opening the
        # full pipe cavity from below.
        cut(box('plate travel',(3376.4,-871,781),(3429.5,-801,796.38),BLACK,G,1.15))
        # Oblique entries in the curved pan. Limit the openings to the
        # two tubes, leaving material across the bottom of the case.
        for r,a,_,_ in TUBES:
            x,y,_=a[0]
            path=lc_heating.bend([(x,y,798.9),(x,y,812),*a[1:-1]],15)
            cut(tube('floor sockets',path,r+1.22,BLACK,G,22,transport=True))
        cut(box('transistor',(3320,-793,1066),(3369,-727,1114),BLACK,G,6))
        cut(box('sensor opening',(3406,-726,1017),(3436,-717,1062),BLACK,G,5))
        cut(tube('magnet lead',[(3350,-716,1011),(3350,-730,1011)],5.2,BLACK,G,16))
        cut(box('relay relief',(3511,-783,1063),(3555,-736,1108),BLACK,G,3))
        cut(box('lower union relief',(3300,-815,850),(3356,-741,930),BLACK,G,8))
        cut(box('valve pocket',(3293,-807,926),(3323,-751,1031),BLACK,G,6))
        cut(box('motor exit',(3497,-856,1075),(3525,-805,1114),BLACK,G,3))
        intake(False)
        for z in (951,1062):
            for y in (-722,-855):
                pipe('flange',[(3308,y,z),(3315,y,z),(3534,y,z),
                     (3619,y,z-(5 if z<1000 else 12))],2.65,CASE,G,8,step=18)
        for x in (3311,3318,3366,3384,3450,3472,3507,3542,3587,3609):
            a=np.interp(x,[i[0] for i in stations],[i[1] for i in stations])
            b=np.interp(x,[i[0] for i in stations],[i[2] for i in stations])
            z=max(954 if x>3487 else a+10,842)
            box('stiffener',(x-1.25,-724,z),(x+1.25,-719,b-12),CASE,G,1.1)
        for x in (3385,3398,3411,3424,3437,3450):
            box('flute',(x-1.6,-723,821),(x+1.6,-718,925),CASE,G,1)
        for x,z in ((3312,951),(3418,951),(3565,1062)):
            box('spring',(x-4.5,-721,z-9),(x+4.5,-717,z+9),STEEL,G,1.2)
        # Screw heads identify the two distinct seams. Use the manual
        # for the exact order and the hidden fasteners on the underside.
        for x in (3313,3360,3409,3454,3500,3544,3596):
            for z in (951,1062):
                if z==951 and x>3489:continue
                turn('boss',(x,-722,z),Y,[(0,.1),(0,5.7),(5,5.7),(5,.1)],CASE,12)
                screw(P(x,-717,z),Y)
        for x,z in ((3298,956),(3576,794),(3636,1039)):
            y=-705
            if x<3350:
                box('foot',(3285,-732,951),(3312,y,966),CASE,G,3)
            elif x>3615:
                box('ear',(3613,-741,1029),(3647,y,1049),CASE,G,3)
            else:
                box('foot',(3564,-740,781),(3587,y,834),CASE,G,4)
            bolt((x,y,z),6,'y',1,G,BOLT)
        # Mounting lands for the two tabs of the A/C amplifier.
        for h in (974,1082):
            box('land',(3296,-789,h-8.6),(3305,-766,h-3.45),CASE,G,1.3)
            box('web',(3303,-795,h-9),(3321,-789,h-4.6),CASE,G,1.04)
        # The outlet turns up behind the right D-pillar. Bottom of
        # No.1 duct comes out separately from this molded elbow.
        out=[]
        for x,y,z,w,h in ((3584,-787,1066,32,46),(3590,-785,1100,36,48),
                           (3591,-783,1149,41,47),(3595,-781,1165.6,42,45)):
            out.append(np.array([(x+i,y+j,z) for i,j in rrect(-w,w,-h,h,10)]))
        inner=[a-(a-a.mean(axis=0))*.069 for a in out[::-1]]
        loft('outlet',out+inner+[out[0]],CASE,G,caps=False)
        for x,y in ((3327,-783),(3361,-734.8)):
            # Small bosses below the transistor flange.
            turn('boss',(x,y,1092.66),Z,[(-9,1.64),(-9,2.75),(0,2.75),(0,1.64)],CASE,16)
            b=-797 if x==3327 else -730
            box('land',(x-2.5,min(b,y),1084),(x+2.5,max(b,y),1088.5),CASE,G,1.12)
        # Lands for the outboard flanges on the blower scroll.
        for x in (3441,3592):
            for z in (961,1014):
                box('pedestal',(x-2,-854,z-4),(x+4,-813.5,z+5),CASE,G,1.5)
        # Cradles under the lower side seals leave the center free to
        # collect condensate. The upper surface ends below the core.
        for x in (3377,3427):
            for y0,y1 in ((-853,-835),(-750,-724)):
                box('cradle',(x-5,y0,835.4),(x+5,y1,841.57),CASE,G,1.3)
        # Drain collection point at the low end of the pan.
        for x in (3439,3464):
            turn('nipple',(x,-761,785),Z,[(-12,4),(-12,5.64),(-4,5.8),(1,7),
                 (13,10),(28,10),(28,4)],CASE,16)
    with part('Rear cooler inlet seal',A,'estimated',55,out=Y,move=TRIM):
        intake(True)
    for x,number,length in ((3439,'No.1',90),(3464,'No.2',100)):
        with part('Rear cooler drain hose '+number,A,'estimated',55,'Push-on drain and floor grommet',out=-Z):
            hollow('condensate drain',[(x,-761,780),(x,-761,746),
                   (x+1,-757,730),(x+6,-753,780-length)],6.15,8.45,HOSE,G,18)
            turn('floor seal',(x,-761,754),Z,[(-8.5,8.5),(-8.5,11.9),(-5.45,11.9),
                 (-5.45,10.79),(6.4,10.79),(6.4,12),(9,11.8),(9,8.5)],RUBBER,24)

def blower():
    # Outlet to the pillar at the rear. The wheel is in its own scroll
    # next to the core, with the drive motor on the outboard side.
    c=P(3517,-776,988)
    with part(PLENUM,A,'estimated',56,out=Z,move=S):
        turn('scroll',c,Y,[(-38,26),(-38,72),(-33,76),(35,76),
             (39,74),(39,49),(34,48),(32,74),(-31,74),(-35,70),(-35,26)],CASE,44)
        turn('collar',c,Y,[(37,48),(37,52),(43,52),(43,48)],CASE,36)
        turn('motor seat',c,Y,[(-38,48),(-38,52),(-35,52),(-35,48)],CASE,36)
        # Keep the inside of the scroll and the wheel unobstructed.
        cut(box('outlet throat',(3549,-807,1025),(3630,-750,1095),BLACK,G,4))
        for x in (3437,3586):
            for z in (-27,26):
                box('flange',(x,-813,988+z),(x+11,-777,991+z),CASE,G,1)
    with part(BLOWER,A,'estimated',50,out=-Y,move=PLENUM):
        turn('drive',c,Y,[(-75.5,.1),(-75.5,26),(-72,30),(-42,30),(-42,64),
             (-38.46,64),(-38.46,25.5),(-23,23.8),(-21.8,15),(-21.8,.1)],STEEL,30)
        turn('cage',c,Y,[(-20,6),(-20,62),(-17,64),(-14,64),(-14,40),
             (-9,22),(-9,6)],CASE,36)
        turn('rim',c,Y,[(24,55),(24,64),(28,64),(28,55)],CASE,36)
        for k in range(34):
            a=k*math.tau/34
            loft('blade',[[c+y*Y+r*(math.cos(a+j)*X+math.sin(a+j)*Z)
                for r,j in ((51,.0),(56,.04),(63,.032),(63,.06),(56,.07),(51,.022))]
                for y in (-16,25)],CASE,G)
        turn('shaft',c,Y,[(-22,.1),(-22,4.9),(-14,4.9),(-14,6),(-8,6),(-8,3.3),(5,3.3),(5,.1)],BOLT,14)
        bolt(c-2*Y,6,'y',1,G,BOLT,'nut')
        for a in np.arange(3)*math.tau/3:
            screw(c+57*math.cos(a)*X+57*math.sin(a)*Z-42*Y,-Y)
        # R14. The connector sits on an ear of the motor harness.
        box('ear',(3503,-849,1010),(3519,-845,1054),DARK,G,1.5)
        box('ear',(3503,-851,1052),(3519,-845,1086),DARK,G,1.5)
        box('tab',(3503,-851,1082),(3519,-808,1086),DARK,G,1.6)
        # Two short leads between the motor and its local connector.
        for d,col in ((-2,'L'),(2,'W')):
            from lc_engine_plugs import lead
            lead('pigtail',lc_heating.bend([(3511+d,-844,1010),(3511+d,-842,1050),
                  (3511+d,-834,1070),(3511+d,-820,1083)],8),col,X)
        socket('R14',(3511,-817,1089),X,Y,'RBL',('L','W'),LOCK,14,17,10)

def controls():
    # Front end of the unit under the shoulder belt, three keyed
    # amplifier couplers. Only assigned terminals get a conductor.
    with part('Rear A/C amplifier',A,'estimated',55,out=Y,move=TRIM):
        box('module',(3263,-814,955),(3294,-737,1096),BLACK,G,5)
        for z in (975,997,1020,1042,1065):
            box('band',(3262,-810,z),(3295,-741,z+1.5),DARK,G,.6)
        for h in (974,1082):
            box('bracket',(3293,-799,h-3),(3306.44,-755,h),BOLT,G,1.4)
            screw(P(3300,-770,h))
        # Bodies and cavity pitches are illustrative. Color and terminal
        # IDs follow the numbered connector views in AC-REA pp. 3 to 8.
        entries=[
          ('A32',1071,37,{1:'L-W',2:'B-W',3:'W-L',4:'R',5:'R-Y',6:'GR-R',7:'Y',
                8:'GR-G',9:'Y-G',11:'W-L',12:'Y',13:'R-Y',14:'L-B',15:'R-W',16:'R-G',
                18:'B',19:'R',20:'W',22:'W-B'}),
          ('A33',1029,27,{1:'L-R',4:'Y-R',5:'G',7:'B',8:'L-O',12:'G-Y'}),
          ('A34',986,36,{1:'W-G',2:'Y-B',3:'GR',4:'L-Y',5:'L-R',6:'L-W',
                7:'L',8:'G-W',9:'GR-R',10:'R-L',11:'R-Y',12:'R-G',15:'G',
                16:'W-G',17:'W-R',18:'L'})]
        for name,z,w,colors in entries:
            connector(name,'Floor No.2 wire',(3278,-730,z),Z,X,
                      (3291,-703,z),w,15,colors,10,.69,insert_color=WHITE,wells=True)
    with part('Floor No.2 wire','Wiring','estimated',72,'clamps and clips'):
        for z in (1071,1029,986):
            pipe('tail',[(3291,-703,z),(3301,-702,z),(3325,-701,1030)],5,BLACK,'Wiring',12,step=5)
        for i in (3401,3452,3499):
            turn('tape',(i,-691,1067),X,[(-5,4.58),(-5,5.44),(5,5.44),(5,4.58)],BLUE,18)
    # Estimated positions of the casing's loom retainers. The upper
    # line feeds the roof unit. The branch from BW1 serves the cooler.
    with part(S,A,'estimated',55,out=Y,move=TRIM+'; Rear cooler air duct; '+JOINT):
        for i in (3391,3513):
            turn('keeper',(i,-691,1067),X,[(-3.5,4.95),(-3.5,6.4),(3.5,6.4),(3.5,4.95)],CASE,16)
            box('mount',(i-3.5,-723,1064),(i+3.5,-696.3,1070),CASE,G,1)
        for x,y,z in ((3339,-696,929),(3365,-704,1057)):
            turn('keeper',(x,y,z),Z,[(-3.5,5.45),(-3.5,7),(3.5,7),(3.5,5.45)],WHITE,16)
            box('mount',(x-3.5,-722.3,z-3.5),(x+3.5,y-5.7,z+3.5),CASE,G,1)
    with part('Rear cooler power transistor',A,'estimated',50,out=Z,move=S):
        box('base',(3322,-791,1093),(3366,-731,1101),BLACK,G,3)
        for x in range(3330,3363,5):
            box('fin',(x,-778,1065),(x+2,-738,1094),ALLOY,G,.72)
        for x,y in ((3327,-783),(3361,-734.8)):
            screw(P(x,y,1101))
        socket('R16',(3345,-750,1106.48),X,Y,'RPT',('W-B','R','W-L','W'))
    with part('Rear cooler relay',A,'estimated',60,out=Z,move=S):
        box('relay',(3521,-774,1071),(3552,-740,1100),DARK,G,2)
        box('bracket',(3513,-780,1072),(3552,-773,1096),BOLT,G,1.2)
        screw(P(3518,-773,1081),Y)
        socket('R17',(3539,-758,1105),X,Y,'RRL',('R-Y','L','R-L','LG'))

# The 10 N·m retaining plate under the truck is separate from the
# 14 and 32 N·m unions INSIDE the case. RM0000018PT000X and 18PU.
TUBES=[
 (4.55,[(3390,-854,799),(3390,-811,817),(3360,-802,829),(3333,-797,860),(3317,-797,889),
         (3317,-797,906)],[(3317,-797,906),(3317,-797,950),(3322,-792,960),
         (3322,-779,980)],(3322,-779,1020)),
 (8.10,[(3414,-854,799),(3414,-803,816),(3373,-765,821),(3366,-762,830),(3340,-762,870),(3317,-762,889),
         (3317,-762,906)],[(3317,-762,906),(3317,-762,930),(3332,-752,942),
         (3347,-759,955),(3347,-779,980)],(3347,-779,1020))]

def through(o,x,y,z0,z1,r):
    cut(tube('port',[(x,y,z0),(x,y,z1)],r,BLACK,G,28),[o])

def valve_passages(o,z0,z1,upper=False,lower=False):
    for r,a,b,c in TUBES:
        x,y,_=c
        through(o,x,y,z0-1,z1+1,r-1)
        if upper:through(o,x,y,z1-1.72,z1+1,r+2.75)
        if lower:through(o,x,y,z0-1,z0+1.72,r+2.75)
    for y in (-786,-772):through(o,3334,y,z0-1,z1+1,3.43)

def socket_bolt(y):
    # Driven from the evaporator end of the joint (RM0000018PU000X,
    # step 7). Both bolts pass through the valve between the paired
    # refrigerant passages. Five millimetres across the drive flats.
    o=turn('Bolt',(3334,y,1028.32),Z,[(-54,.1),(-54,2.41),(-53.44,2.95),
            (0,2.95),(0,4.96),(5.38,4.96),(5.96,4.44),(5.96,.1)],BOLT,24)
    cut(tube('socket recess',[(3334,y,1031.2),(3334,y,1036)],5/(3**.5),BLACK,G,6),[o])

def pipes():
    with part(LOW,A,'estimated',54,out=Z,move=JOINT+'; '+S):
        pad=box('twin pad',(3378,-866,795.5),(3428,-827,812),ALU,G,3)
        for r,a,_,_ in TUBES:
            x,y,z=a[0]
            through(pad,x,y,793,802,r+2.7)
            through(pad,x,y,801,814,r-.89)
        through(pad,3402,-836,794,813,3.26)
        for r,a,_,_ in TUBES:
            x,y,_=a[0]
            line=[(x,y,799.35),(x,y,812),*a[1:-1],(3317,a[-1][1],904.52)]
            hollow('formed line',lc_heating.bend(line,15),r-1,r,ALLOY,G)
            p=np.array(a[-1])
            turn('nut',p,Z,[(-19,r),(-19,r+4.4),(-4.2,r+4.4),(-4.2,r)],BOLT,6)
            turn('seat',p,Z,[(-5,r-1),(-5,r+3.1),(-.24,r+3.1),(-.24,r+2.67),
                              (-1.61,r+2.67),(-1.61,r-1)],ALLOY,24)
        # Piping clamp secures the tube assembly inside the housing.
        for y in (-797,-762):
            turn('clamp',(3317,y,888),Z,[(-4,8.3),(-4,10),(4,10),(4,8.3)],STEEL,18)
        box('bridge',(3306,-808,885),(3311,-750,894),BOLT,G,1)
        screw(P(3306,-780,889),-X)
    with part(HIGH,A,'estimated',54,out=-Z,move=LOW):
        for r,_,b,c in TUBES:
            line=[(3317,b[0][1],907.6),*b[1:-1],(c[0],c[1],964),(c[0],c[1],978.3)]
            hollow('formed line',lc_heating.bend(line,13),r-1,r,ALLOY,G)
            p=np.array(b[0])
            turn('counterhold',p,Z,[(4,r),(4,r+4.61),(14,r+4.61),(14,r)],STEEL,6)
            turn('socket',p,Z,[(.23,r+2.69),(.23,r+3.2),(4.1,r+3.2),(4.1,r-1),
                                (1.65,r-1),(1.65,r+2.69)],ALLOY,24)
            if r>6:
                hollow('insulator',lc_heating.bend(line[1:-2],13),r+.15,r+3.4,BLACK,G)
        pad=box('valve pad',(3312,-791,972),(3359,-767,979.74),ALU,G,2)
        valve_passages(pad,972,979.74,upper=True)
    with part(JOINT,A,'estimated',45,out=(0,1,0)):
        # The two slots must open onto the same edge. A closed
        # plate cannot slide off the installed pipes (RM18PT step 3).
        outline=np.array(rrect(-24,26,-14,26,9))
        loft('sliding plate',[[(3402+x,-854+y,z) for x,y in outline]
                                for z in (789,795)],BOLT,G)
        for r,a,_,_ in TUBES:
            x,y,z=a[0]
            cut(tube('bore',[(x,y,783),(x,y,800)],r+1.4,BOLT,G,22))
            cut(box('slot',(x-r-1.41,-878,785),(x+r+1.41,y+.02,798),BOLT,G))
        turn('washer',(3402,-836,789),Z,[(-1,3.3),(-1,8.3),(0,8.3),(0,3.3)],ALLOY,24)
        cut(tube('hole',[(3402,-836,786),(3402,-836,800)],3.35,BOLT,G,18))
        bolt((3402,-836,788),6,'z',-1,G,BOLT)
    for pid,levels,first in [('Rear cooler floor tube seals',(0,),JOINT),
                             ('Rear evaporator pipe seals',(1,),LOW),
                             ('Rear expansion valve seals',(2,3),V)]:
        with part(pid,A,'estimated',50,out=-Z,move=first):
            for r,a,b,c in TUBES:
                for k in levels:
                    q=[a[0],a[-1],b[-1],c][k]
                    turn('seal',q,Z,[(1.12*math.cos(t),r+1.37+1.02*math.sin(t))
                         for t in np.linspace(0,math.tau,10)],SEAL,22)

def evaporator(core):
    # The upright core faces the front of the truck. Both lines
    # terminate in the valve pad. The sensor tip clips to the fins.
    with part(U,A,'estimated',52,out=Z,move=S+'; '+HIGH):
        core('evaporator',(3374,-843,843),(3434,-740,1060),1,15,14)
        for x0,x1 in ((3370,3375),(3433,3438)):
            for y in (-846,-743):
                box('end foam',(x0,y,842),(x1,y+6,1063),BLACK,G,1)
        box('upper seal',(3370,-846,1060),(3438,-737,1070),BLACK,G,3)
        pad=box('pad',(3312,-791,1020.26),(3359,-767,1028),ALU,G,2)
        valve_passages(pad,1020.26,1028,lower=True)
        for i,(r,a,b,c) in enumerate(TUBES):
            y=-800 if i else -751
            hollow('bypass',lc_heating.bend([(c[0],-779,1022.08),(c[0],-779,1040),
                   (c[0]+(6 if i else 1),y,1056),(3376,y,1056)],12),r-1,r,ALLOY,G)
    with part(V,A,'estimated',55,out=-Z,move=HIGH):
        body=box('valve',(3312,-791,980.27),(3359,-767,1019.73),ALU,G,3)
        valve_passages(body,980.27,1019.73,upper=True,lower=True)
        turn('power element',(3312,-779,1000),-X,[(0,.1),(0,17),(6,18),
             (8,16),(12,11),(14,.1)],STEEL,24)
        turn('coil',(3357,-779,997),X,[(-2,.1),(-2,13),(10,13),(11,10),(11,.1)],BLACK,20)
        for y in (-786,-772):
            socket_bolt(y)
        for x in (3347,3350):
            pipe('valve lead',[(3367,-779,994),(3368,-764,994),
                (x,-751,1000),(x,-750,1009)],1.4,HOSE,G,8,step=4)
        socket('R15',(3349,-745,1011),-X,Z,'RVL',('R-L','LG-R'),BLACK,15,12)
    with part('Rear evaporator temperature sensor',A,'estimated',54,out=Y,move=S):
        tube('sensor',[(3437.22,-762,975),(3437.36,-762,992)],2.85,BLACK,G,12)
        pipe('lead',[(3437.36,-762,992),(3437.66,-752,1005),(3441,-744,1020),
             (3439,-733.5,1032),(3429,-731,1041),(3421,-722,1048),
             (3421,-712,1056),(3421,-712,1069)],1.76,HOSE,G,9,step=4)
        socket('R21',(3421,-712,1078),X,Y,'RES2',('Y','Y-G'),WHITE,14,11)

def build(core):
    case()
    blower()
    controls()
    pipes()
    evaporator(core)

def room_plug():
    connector('R34','Floor No.2 wire',(2680,-27,1802),X,Z,
           N['RRS'],14,10,{1:'B',2:'G-Y'},10,.88,insert_color=BLACK,wells=True)

def floor_pan(m,g):
    # Right rear quarter, below the cooler (RM18PT step 3).
    # Form the tube access well and both drain holes before auto-fit.
    box('side pan',(3329,-891,750),(3682,-768,760),m,g,3)
    ring=np.array(rrect(-42,42,-32,69,17))
    cut(loft('opening',[[(3402+x,-850+y,z) for x,y in ring] for z in (744,767)],m,g))
    loops=[]
    for z,k in ((760,1.09),(770,1.02),(792,.85),(792,.78),(771,.95),(758,1.0)):
        loops.append([(3402+x*k,-850+y*k,z) for x,y in ring])
    loft('access well',loops+[loops[0]],m,g,caps=False)
    for x in (3439,3464):
        cut(tube('drain bore',[(x,-761,740),(x,-761,769)],11.2,m,g,28))
    for x in (3495,3566,3642):
        box('swage',(x,-878,759),(x+23,-782,765),m,g,2.5)
