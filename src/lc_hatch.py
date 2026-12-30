"""US split back door. See RM0010U RM000001BLG000X (all four plates),
RM000001A06000X, electrical BodyL-P1/P2, BodyL-W1, TL, RWD, RWW, DLC, NS
and OM60B63U pp.334,337. The cases, paths and linkage geometry are estimates.
The hinge holes come from M.TAIL. Motion of both boots models extension only.
"""
import math
from functools import lru_cache
import numpy as np
from lc_panels import REAR
from lc_lib import part,tube,pipe,loft,lathe_x,lathe,lathe_v,box,bolt
from lc_mat import mat,BLACK,STEEL,DARK,RUBBER,CHROME,SATIN,BRASS,LENS,PAINT,WHITEL
from lc_controls import INK,PRINT
from lc_lamps import QUARTZ,SEAL,SHOE
from lc_year import Y99

H='Hatch'
T='Tail gate'
G='Openings'
PLATE=mat('Lock carrier',(93,95,94),.48,.51)
GRID=mat('Defogger silver paste',(127,73,35),.42,.54)
LAMP=mat('Plate light opal',(224,226,211),.16,.34)
RIM=mat('Garnish shadow',(88,71,54),0,.71)
CAM=mat('Reversing camera lens',(37,56,65),.44,.13)
TAB=mat('Link retainer',(208,192,147),.06,.58)
@lru_cache(maxsize=8192)
def rx(y,z):return float(REAR(REAR.inv([(y,z)],(1,2)))[0,0])
def hp(y,z,d=25):return (round(rx(y,z)-d,2),y,z)

UP='Back door upper wire'
LOW='Back door lower wire'
END='Pillar No.1 wire, hatch section'
FEED='Back door lower wire, body section'
UFOOT='Hatch wiring bellows'
LFOOT='Tail gate wiring bellows'
A1,A2=(3466,246,1741),(3494,246,1762)
B1,B2=(3763,716,841),(3786,657,781)
BOOT={UFOOT:(H,[A1,A2]),LFOOT:(T,[B1,B2])}
SIDE={UP:H,LOW:T,END:H}
PATHS=[]
def wiring(n,seg):
    PATHS.clear()
    # BP3/4 via the pillar and LH roof corner to BH1/2 *inside* the
    # hatch. BH3/4 take their place on vehicles without navigation.
    spade=hp(663,1322,14)[0]-9
    import lc_av
    n.update(Hup=A1,Hin=A2,Tup=B1,Tin=B2,
             BQ2=(3483,706,837),BH2=hp(570,1188,27),BH1=hp(574,1148,26),
             Hreturn=hp(536,1188,33),Hcorner=hp(698,1261,28),Hloom=hp(448,1155,25),
             Hlock=hp(92,1113,27),Hcam=hp(-19,1069,25),
             Hright=hp(-495,1159,26),H11=(3550,47,1765),
             L1=(3904,96,1051.5),L2=(3904,-96,1051.5),
             T20=lc_av.TC, B4=(3874,-103,1131), B2=hp(31,1055,36),
             R30=(3850,250,1140),R31=(3822,367,1145),
             R28=(spade,682,1322),R29=(spade,-682,1322),
             Tloom=hp(470,832,32),Tkey=hp(-310,843,33),
             B3=(rx(-279,950)-64,-279,933), R11=hp(604,865,44),R12=hp(-604,865,44),
             R10=(3706,807,898),R13=(3706,-807,898))
    def run(h,r,a,b,*mid):
        seg.append((h,r,a,list(mid),b))
        PATHS.append((a,b,list(mid),12 if r<4 else 16))
    run('Pillar No.1 wire',8,'Pup','Hup',(3537,708,1497),(3507,672,1587),
        (3474,648,1653),(3461,637,1696),(3463,620,1742),(3451,605,1764),
        (3447,587,1771),(3440,559,1772),(3429,511,1763),(3421,495,1767),
        (3412,469,1779),(3411,408,1784),(3410,308,1785),(3422,259,1790),
        (3435,249,1779),(3441,246,1759),(3448,246,1749))
    run(UFOOT,9,'Hup','Hin')
    # The seam and glass approach each other above the stay. Two
    # different depths keep the return feed on the outer side of the
    # pillar lead, inside the moving sheet metal, clear of the fixed pillar.
    run(END,7,'Hin','Hcorner',(3507,261,1771),(3511,285,1774.5),(3523,300,1773),(3541,321,1765),
        hp(349,1757,29),hp(383,1752,29),hp(524,1745,27),hp(566,1729,27),
        hp(593,1700,27),hp(612,1660,28),hp(627,1620,28),hp(640,1580,28),
        hp(652,1540,28),hp(666,1480,28),hp(678,1420,28),hp(689,1360,33),
        hp(697,1320,37),hp(701,1286,36))
    run(END,4.5,'Hcorner','BH1',hp(688,1218,29),hp(641,1186,30),hp(634,1155,25),hp(605,1148,23))
    run(END,5.5,'Hcorner','BH2',hp(684,1234,25),hp(646,1204,27),hp(614,1188,23),hp(599,1188,22))
    run(UP,5.5,'BH2','Hreturn')
    run(UP,4,'Hreturn','H11',hp(542,1209,13),hp(574,1209,11),hp(648,1217,10),hp(684,1236,11),hp(701,1260,12),
        hp(702,1319,12),hp(694,1360,12),hp(683,1420,12),hp(671,1480,12),
        hp(658,1540,12),hp(646,1580,12),hp(632,1620,12),hp(614,1660,12),
        hp(585,1700,12),hp(551,1729,12),hp(508,1740,12),hp(386,1748,13),
        hp(290,1754,20),hp(241,1760,25),hp(146,1761,25),(3554,72,1765))
    run(UP,3,'Hreturn','R28',hp(543,1208,21),hp(564,1213,18),hp(603,1205,14),hp(664,1209,14),
        hp(703,1243,15),hp(713,1282,15),hp(708,1303,20),(3697,698,1310),(3701,688,1317))
    run(UP,5,'Hreturn','Hloom',hp(455,1190,24))
    run(UP,5,'BH1','Hloom',hp(542,1148,33),hp(511,1158,27))
    run(UP,4,'Hloom','R31',hp(424,1168,36),(3820,397,1165),(3820,380,1162))
    run(UP,6,'Hloom','Hlock',hp(418,1115,21),hp(310,1099,18),hp(184,1099,18))
    run(UP,4,'R31','R30',(3819,339,1155),(3827,314,1156),(3848,289,1144))
    run(UP,3.5,'Hlock','L1',(3897,98,1084),(3904,96,1064))
    run(UP,4,'Hlock','Hcam',hp(62,1072,18))
    run(UP,3,'Hcam','T20')
    run(UP,3,'Hcam','L2',(3909,-57,1071),(3904,-96,1067))
    run(UP,3,'Hcam','B2',hp(-24,1057,30))
    run(UP,4,'Hlock','B4',hp(21,1141,19),(3871,-76,1145),(3874,-101,1143))
    run(UP,3,'Hlock','Hright',hp(34,1175,24),hp(-180,1177,25),hp(-398,1155,25))
    run(UP,3,'Hright','R29',hp(-602,1175,26),hp(-674,1224,22),
        hp(-691,1257,22),hp(-707,1280,17),hp(-710,1310,16),(3709,-692,1324))
    # The lower gate is fed separately by Floor No.1 at BQ2 behind the LH trim.
    run('Floor No.1 wire',5,'BMs','BQ2',(3456,703,850),(3468,706,866),(3483,706,864))
    # BQ2 is forward of the jack well. Pass under the tool bag, then
    # through the left quarter and a separate grommet into the lower gate.
    run(FEED,5,'BQ2','Tup',(3485,707,798),(3496,719,778),(3580,730,777),
        (3667,748,780),(3699,742,782),(3723,730,811),(3738,725,834))
    run(LFOOT,6,'Tup','Tin')
    run(LOW,5,'Tin','Tloom',hp(662,783,32),hp(594,808,29),hp(510,815,29))
    # Reach each lamp connector from below the inboard mounting foot.
    def lamp_path(s):
        return [hp(s*y,z,d) for y,z,d in
                [(480,837,32),(554,840,33),(579,844,35),(580,864,40),(590,865,42)]]
    run(LOW,3,'Tloom','R11',*lamp_path(1))
    run(LOW,4,'Tloom','Tkey',*[hp(y,z,33.5) for y,z in
        [(388,842),(264,843),(175,841),(12,844),(-129,844),(-224,844)]])
    run(LOW,3,'Tkey','B3',hp(-322,871,34),hp(-313,891,49),
        hp(-304,899,64),hp(-284,912,65),hp(-279,923,64))
    run(LOW,3,'Tkey','R12',*lamp_path(-1))
    run('Floor No.1 wire',5,'BMs','R10',(3466,687,836),(3522,689,775),(3648,709,779),
        (3690,782,805),(3685,807,887),(3694,807,898))
    run('Floor No.2 wire',5,'RQ','R13',(3397,-710,798),(3488,-695,778),(3564,-695,778),(3648,-707,779),
        (3690,-782,805),(3685,-807,887),(3694,-807,898))

def bellows(name):
    h,(a,b)=BOOT[name]
    a=np.array(a,float);b=np.array(b,float)
    r=10.5 if h==H else 7.6
    steps=int(np.linalg.norm(b-a)/6)
    pts=[(0,1.4),(.04,1.4),(.07,.92)]
    for k in range(steps):
        t=.07+.86*k/steps
        pts.extend([(t+.25/steps,.95),(t+.47/steps,1.1),(t+.6/steps,1.12),(t+.77/steps,.95)])
    pts.extend([(.95,1),(.96,1.45),(1,1.45)])
    tube('grommet',[a+(b-a)*s for s,w in pts],[r*w for s,w in pts],RUBBER,G,12,transport=True)

def motor():
    # Arm shaft at the traced wiper boss. Offset crank links to the gear drive.
    with part('Rear wiper motor and link',H,'estimated',32,out=(-1,0,0),move='Hatch trim panel; Rear wiper'):
        x,y,z=3849,140,1196
        lathe_x('seal',(x,y,z),[(4,9),(16,11),(19,16),(17,23),(12,26),(4,27)],RUBBER,G,18)
        lathe_x('spindle',(x,y,z),[(.1,-22),(6,-22),(7,24),(5,28),(.1,28)],STEEL,G,16)
        lathe_x('bush',(x,y,z),[(.1,-14),(14,-14),(16,-9),(16,8),(10,12),(.1,12)],PLATE,G,16)
        lathe_x('cover',(3856,31,1121),[(.2,-26),(32,-26),(36,-22),(36,-16),(32,-14),(31,8),(.1,8)],PLATE,G,26)
        lathe_x('cap',(3856,31,1121),[(.2,-27),(12,-27),(23,-26),(28,-25)],DARK,G,18)
        lathe('motor',[(.1,-55),(21,-54),(24,-48),(24,46),(21,52),(16,52),(.1,59)],STEEL,(3851,146,1142),G,22)
        lathe('band',[(22,-11),(25,-10),(25,9),(22,11)],BLACK,(3851,185,1142),G,18)
        box('brush cage',(3835,194,1123),(3869,221,1158),DARK,G,4)
        box('plug',(3839,216,1130),(3861,250,1151),TAB,G,2)
        pipe('crank',[(3834,31,1121),(3825,38,1148),(3824,102,1173),(3831,140,1196)],6,STEEL,G,10,False,6)
        for y,z in ((38,1148),(102,1173)):
            lathe_x('pin',(3825,y,z),[(.1,-5),(8,-4),(8,6),(.1,7)],BRASS,G,10)
        for c,d in (((3834,26,1106),(3848,3,1075)),((3841,101,1141),(3824,89,1189)),
                    ((3842,187,1132),(3848,222,1104)),((3834,140,1196),(3822,188,1203)),((3834,140,1196),(3834,104,1216))):
            tube('stay',[c,d],7,PLATE,G,10)
            lathe_x('mount',d,[(.2,-4),(13,-4),(13,6),(.2,6)],RUBBER,G,14)
            bolt((d[0]-4,*d[1:]),6,'x',-1,G,STEEL)
    with part('Rear wiper relay',H,'estimated',42,out=(-1,0,0),move='Hatch trim panel'):
        box('foot',(3828,328,1127),(3834,410,1144),STEEL,G,2)
        box('relay',(3828,343,1116),(3849,392,1158),SHOE,G,4)
        box('inlet',(3821,346,1128),(3833,385,1146),TAB,G,2)
        for y in (334,):bolt((3827,y,1135),6,'x',-1,G,STEEL)

def defogger(pill):
    # Inboard face of the actual glass surface, not a plane in front of it.
    with part('Rear window defogger',H,'estimated',25,'printed on back glass',out=(-1,0,0)):
        def width(z):return float(np.interp(z,[1260,1306,1385,1538,1612,1662,1695],[636,659,651,623,595,566,521]))
        def glass(points):
            q=REAR.inv(points,(1,2))
            return REAR(q)-REAR.normal(q)*2.15
        for z in np.linspace(1276,1684,16):
            y=width(z)
            # A ribbon avoids small cylinders and grazing-angle aliasing.
            yz=[(k,z+a) for k in np.linspace(-y,y,41) for a in (-1.27,1.27)]
            loft('heater',glass(yz).reshape(-1,2,3),GRID,G,closed=False,caps=False)
    with part('Rear window defogger terminal',H,'estimated',25,'bonded to back glass',out=(-1,0,0)):
        yz=[(width(z)+d,z) for z in np.linspace(1271,1689,51) for d in (-1.6,3)]
        loft('rail',glass(yz).reshape(-1,2,3),GRID,G,closed=False,caps=False,mirror=True)
        x,y,z=hp(663,1322,14)
        box('tab',(x-6,y-6,z-13),(x+4,y+10,z+13),BRASS,G,1,True)
        box('spade',(x-14,y,z-11),(x-3,y+19,z+10),BLACK,G,3,True)
    with part('Center back door garnish',H,'estimated',25,out=(-1,0,0),move='Hatch trim panel'):
        sides=[(685,1224),(709,1254),(715,1303),(707,1385),(690,1464),
               (664,1571),(640,1633),(608,1684),(571,1723),(518,1743),
               (388,1749),(194,1744),(0,1744)]
        rings=[]
        for i,(y,z) in enumerate(sides):
            t=np.array(sides[min(i+1,len(sides)-1)],float)-sides[max(i-1,0)]
            a,b=np.array([t[1],-t[0]])/np.linalg.norm(t)
            rings.append([hp(y+a*w,z+b*w,d) for w,d in
                  ((-23,51),(-21,59),(-13,64),(6,66),(18,63),(20,53))])
        loft('window surround',rings,pill,G,mirror=True,sharp=37)

def prisms(rows):
    # Prismatic ridges in the clear section of the rear lens.
    for y0,y1,z0,z1 in rows:
        yz=[(y,z) for z in np.arange(z0,z1,6) for y in np.linspace(y0,y1,12)]
        q=REAR.inv(yz,(1,2))
        P=REAR(q)+REAR.normal(q)*7.9
        for path in P.reshape(-1,12,3):
            tube('lens ribs',path,.94,LAMP,G,5,True)

def lights():
    import lc_gate_locks as locks
    locks.license_lights()
    locks.camera()
    with part('High mounted stop light',H,'traced',20,out=(1,0,0)):
        box('socket',(3541,18,1754),(3558,47,1776),DARK,G,3)
    with part('Rear combination light, tail gate',T,'traced',22,out=(1,0,0),move='Tail gate service hole cover #'):
        prisms([(577,738,946,999)])
        # The inner clear band is a lens feature. Both service bulbs
        # are in the outer body lamp. R11/R12 are two-terminal LED feeds.
        # The side latch is behind the inner lamp. Shallow the shell and
        # move the outer fixing rib away from the latch plate.
        loft('housing',[[hp(y,z,min(d,13.6) if y==734 else d) for z,d in
            ((833,8),(848,24),(968,27),(zmax-5,22),(zmax,6))]
            for y,zmax in ((554,931),(588,996),(636,1055),(690,1072),(734,1073))],
            SHOE,G,mirror=True)
        for y in (557,616,683,730):
            x=rx(y,958)
            if y==557:
                box('foot',(x-40,y-7,855),(x-13,y+7,933),DARK,G,4,True)
            else:
                reach={683:34.1,730:22.3}.get(y,36.)
                box('foot',(x-reach,y-7,870),(x-13,y+7,1026),DARK,G,4,True)
        x=rx(604,865)
        box('tail socket',(x-44,591,855),(x-13,619,877),SHOE,G,3,True)
        box('latch',(x-44,594,874),(x-24,616,881),TAB,G,1,True)
    with part('Rear combination light, body','Lights','traced',23,out=(1,0,0)):
        prisms([(770,850,946,999)])
        loft('back shell',[[hp(y,z,d) for z,d in
            ((836,15),(868,38),(1012,39),(1059,28),(1077,14))]
            for y in (767,785,808,830,852,870)],SHOE,G,mirror=True)
        for y in (768,850):
            x=rx(y,957)
            box('bridge',(x-54,y-8,872),(x-13,y+8,1070),SHOE,G,6,True)
        box('socket',(3711,792,885),(3746,823,910),SHOE,G,2,True)
        box('plug',(3706,796,888),(3714,820,907),TAB,G,1,True)
        for y,z,r in ((809,1051,26),(809,968,21)):
            x=rx(y,z)
            lathe_x('reflector',(x,y,z),[(r-10,-51),(r-6,-49),(r,-44),(r+11,-21),
                 (r+12,-9),(r+10,-9),(r+10,-20),(r-2,-43),(r-10,-48)],SATIN,G,20,True)
            tube('lead',[(x-64,y,z),(x-68,782,z-6),(x-55,778,915),(3722,800,900)],3,BLACK,G,8,True)
        for z in (899,1032):bolt((3750,760,z),6,'y',-1,G,STEEL,'bolt',True)
    for name,z,r in (('Rear turn signal bulb (7440)',1051,10),
                     ('Back-up bulb (921)',968,7.5)):
        with part(name,'Lights','estimated',22,out=(-1,0,0),move='Rear combination light, body #'):
            x=rx(809,z);c=(x,809,z)
            lathe_x('socket',c,[(.1,-69),(10,-68),(12,-59),(17,-58),(17,-52),(10,-50),
                 (9,-41),(.1,-41)],DARK,G,16,True)
            lathe_x('o-ring',c,[(12,-52),(16,-52),(16,-49),(12,-49)],SEAL,G,16,True)
            lathe_x('bulb',c,[(7,-42),(r,-35),(r,-21),(r*.75,-17),(r*.4,-15),(.1,-14)],QUARTZ,G,16,True)
            tube('filament',[(x-42,806,z),(x-26,806,z),(x-26,812,z),(x-42,812,z)],.64,BRASS,G,6,True)
            for a in range(0,360,60):
                y=809+12*math.cos(math.radians(a))
                z0=z+12*math.sin(math.radians(a))
                box('knurl',(x-66,y-2,z0-2),(x-55,y+2,z0+2),SHOE,G,1,True)

def upper_locks(pill):
    import lc_gate_locks as locks
    import lc_grips
    locks.outside()
    locks.inside(pill)
    lc_grips.hatch(pill,hp)
    locks.upper_control()
    locks.upper_latch()
    with part('Hatch lower stopper',H,'estimated',30,out=(-1,0,0)):
        x=rx(683,1144)-44
        box('block',(x-19,663,1115),(x+1,705,1162),RUBBER,G,6,True)
        bolt((x-19,684,1138),6,'x',-1,G,STEEL,'bolt',True)
        lathe_x('buffer',hp(679,1197,47),[(.2,-18),(12,-17),(15,-8),(17,4),(.1,5)],RUBBER,G,14,True)

def lower_locks(pill):
    import lc_gate_locks as locks
    locks.striker()
    locks.lower_control()
    locks.barrel()
    locks.cables()
    locks.side_locks()
    with part('Tail gate service hole cover',T,'estimated',32,out=(-1,0,0),move='Tail gate trim panel'):
        loft('lid',[[hp(y,z,d) for z,d in
               ((815,45),(817,49),(858,53),(959,51),(971,48),(974,45))]
               for y in (533,544,602,660,684)],SHOE,G,mirror=True,closed=False,caps=False)
        for y,z in ((547,838),(574,950),(667,875)):
            lathe_x('clip',hp(y,z,51),[(.1,-3),(7,-3),(8,1)],BLACK,G,12,True)
    with part('Tail gate lower torsion bar',T,'estimated',32,out=(0,0,1)):
        pts=[(3825,-561,743),(3827,-557,708),(3841,-537,702),(3841,-482,702),
             (3851,-459,713),(3851,461,713),(3841,483,705),(3841,520,705),
             (3836,548,709),(3829,557,743)]
        pipe('torsion bar',pts,7,STEEL,G,12,False,9)
        for y in (262,462):
            lathe('guide',[(7,-18),(12,-18),(13,18),(7,18)],SHOE,(3851,y,713),G,12)
            lathe('guide',[(7,-18),(12,-18),(13,18),(7,18)],SHOE,(3851,-y,713),G,12)
        # Main transverse bar and folded ends form one part.

def badge():
    from lc_detail import text
    # Small plated emblem above the driver's side of the garnish.
    with part('V8 emblem',H,'estimated',28,out=(1,0,0)):
        # 1999: the mark sits level with the name on the door, an estimate from photos of a US truck of the 1998 model year
        x,y,z=hp(520,1042,0) if Y99 else hp(503,1075,0)
        for off,depth,material in ((1.1,3,SHOE),(3.4,2.1,CHROME)):
            q=text('badge','V8',(x+off,y,z),31,material,G,depth=depth,space=.97,slant=.08)
            curve_text(q,y,z,x)

def curve_text(obj,y,z,x,garnish=False):
    # Project a whole glyph set together. This is the same rear patch
    # used for the skins. Only the moulding interpolates between levels.
    rm=obj.rotation_euler.to_matrix()
    ir=rm.transposed()
    points=[rm@v.co for v in obj.data.vertices]
    yz=np.array([(y+w.x*1000,z+w.z*1000)for w in points])
    if garnish:
        def row(plane,depth):
            sample=np.c_[yz[:,0],np.full(len(yz),plane)]
            return REAR(REAR.inv(sample,(1,2)))[:,0]+depth
        a,b,c=row(1018,16),row(1040,20),row(1061,14)
        face=a+(b-a)*np.clip((yz[:,1]-1018)/22,0,1)
        face+=(c-b)*np.clip((yz[:,1]-1040)/21,0,1)+1.6
    else:
        face=REAR(REAR.inv(yz,(1,2)))[:,0]
    for v,w,delta in zip(obj.data.vertices,points,face-x):
        w.y+=delta*.001
        v.co=ir@w
    obj.data.update()

def build(pill):
    badge()
    motor()
    defogger(pill)
    lights()
    upper_locks(pill)
    lower_locks(pill)
