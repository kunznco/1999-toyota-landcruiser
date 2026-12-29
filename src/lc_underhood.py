"""Service hardware in the 2006 LHD engine compartment.

Plug arrangements follow RM0000019ZA000X, RM000001A5H000X and
RM000001A6O000X, with terminal counts from the local EM diagrams.
Surface details and spatial tolerances are illustrative.
"""
import math
import numpy as np
from lc_lib import lathe_v,lathe_x,loft,box,pipe,bolt,tube,part
from lc_frame import turn
from lc_mat import BLACK,STEEL,DARK,SATIN,BRASS,RUBBER,ALLOY,mat
from lc_engine import BOLT,HOSE,PLASTIC
from lc_bay_detail import INK,TIN,BOOT,GRN,plate,top
from lc_controls import label
from lc_connectors import frame,collar,blank,centers
G='Engine bay'
MOLDED=mat('Hydraulic reservoir shell',(196,188,160),.03,.52)
OPAQUE=mat('Header tank',(198,201,184),.0,.47)
CAST=mat('Booster cast alloy',(141,145,141),.74,.41)
PHOS=mat('Steel clamp',(115,113,101),.7,.48)
GLAND=mat('Connector gland',(120,110,80),.08,.63)
ACC=mat('Accumulator wrap',(164,111,31),.18,.62)
AHCAP=mat('Reservoir lid',(47,45,41),.12,.43)
def connector(code,p,d,w,h,depth,body=DARK):
    if code in ('A49','F20','T24'):
        p=(p[0],p[1]-5.8,p[2])
        depth-=5.8
    # p marks the rear, wire-entry side. Numbering is on the face
    # diagram in the viewer. No cavity here implies a populated circuit.
    f=frame(p, (0,-1,0) if d=='-x' else (-1,0,0), (0,0,1))
    for a,b,s,k,m in [(-1,-.48,1,.22,body),(-.52,-.37,1.06,.19,body),
           (-.38,-.27,.91,.18,RUBBER),(-.28,-.04,.97,.19,PLASTIC),
           (-.06,0,.92,.18,body)]:
        collar(f,code,a*depth,b*depth,w*s,h*s,min(4.2,k*h),m)
    blank(f,code,w-3.2,h-3.2,.2)
    loft('thumb',[ [f(x,y+9*h/20,z) for y,z in
         [(0,-.83*depth),(4,-.62*depth),(5,-.23*depth),
          (3,-.16*depth),(3,-.4*depth),(0,-.4*depth)]]
            for x in (-.18*w,.18*w)],PHOS,G,sharp=35)
    pts,pitch=centers(code,w-3,h-3,back=True)
    # Short representative fan-out at the installed backshell. Stop at
    # the wrapped loom, without inventing per-pin colors or populations.
    for x,y in (pts[0],pts[-1]):
        tube('wire seal',[f(x,y,.15),f(x*.64,y*.6,2),f(x*.22,y*.24,4)],min(1.7,pitch*.27),GLAND,G,8)

def master():
    import lc_booster
    lc_booster.master()
def reservoir():
    # The low front roof carries the level-switch lead, while the filler
    # and screw shelf are on the rear half. 47050-60043 and US 2006 photos.
    import lc_booster
    lc_booster.fluid_switch()
    # Match the front face and raised molded belt. The legend is simplified.
    plate('data label',(387.2,311,1121),(1.2,44,23),DARK,.45)
    label('AISIN',(386.42,311,1127),4.4,25,INK,(0,1,0),(0,0,1),G)
    for z in (1114,1120):
        plate('bar',(386.5,311,z),(.32,36,3.3),INK,.09)
    for y in (283,339):
        plate('ridge',(389,y,1120),(4,2.5,52),MOLDED,1)
    for row in range(4):
        plate('cast legend',(408.8+row*4.4,318,1146.11),(.82,44-3*row,.59),MOLDED,.15)
    for t,z in (('MAX',1138),('MIN',1098)):
        label(t,(451,384.58,z),5.8,22,PHOS,(1,0,0),(0,0,1),G)
        box('level mark',(470,382.1,z),(531,384.37,z+1.25),PHOS,G,.4)
def accumulator():
    # Warning panels on both chambers of the steel accumulator, with a
    # center recess for the bracket. The top dimple is not a service port.
    ochre=mat('Accumulator caution label',(233,177,33),.09,.61)
    for z0,h,r in ((966,32,35),(1041,38,34.7)):
        def arc(z,rad,span=(0,1)):
            return [(430-rad*math.cos(t),222+rad*math.sin(t),z)
                    for t in np.linspace(*span,max(7,int((span[1]-span[0])*14)))]
        def band(a,b,x1,x2,R,col):
            loft('print',[arc(h,R,(a,b))for h in (z0+x1,z0+x2)],col,G,
                 closed=False,caps=False)
        band(-1.72,1.72,0,h,r+.27,ochre)
        # Short strips convey text density without illegible warnings.
        for j in range(6):
            z=3.8+j*(h-8.4)/5
            for a,b in ((-1.54,-.95),(-.9,-.31),(-.25,.27),(.33,.8),(.87,1.5)):
                band(a,b-.09*((j+int(15*a))%3),z,z+.68,r+.61,DARK)
        for a,b in ((-1.6,-1.56),(1.56,1.6)):
            band(a,b,1,h-1,r+.55,DARK)
    for z,r in ((960,35.15),(1004,35.3),(1034,34.75),(1081,34.8)):
        lathe_v('bead',(430,222,z),[(r-.7,0),(r+.52,.28),(r+.52,1.5),
                  (r-.7,2),(r-.7,0)],PHOS,G,44)
    lathe_v('spun top',(430,222,1097),[(.1,0),(10,0),(9,1.3),(4.2,1.3),
               (3.3,1.1),(.1,1.1)],TIN,G,24)
    lathe_v('indent',(430,222,1098),[(.1,0),(3,0),(2.5,.38),(.1,.38)],PHOS,G,24)
def master_sensor():
    import lc_booster
    lc_booster.sender()
def ahc_reservoir():
    # RM000001DUB000X §§8 to 9, assembly 48910-60012. The two tank
    # screws run horizontally through molded ears below the vessel.
    turn('neck',(364,-598,1140),(0,0,1),[(-2,22),(-2,37),(0,37),(1,34),
         (1,27),(3.9,27),(3.9,22)],OPAQUE,40)
    for y in (-645,-552):
        plate('flange',(277,y,1071),(5,11,9),OPAQUE,1)
    for x,y,z,s in ((336,-646,989,-1),(408,-553,986,1)):
        boss=(x,y,z)
        turn('eye',boss,(-s,0,0),[(0,3.45),(0,8.5),(8,8.5),(8,3.45)],OPAQUE,24)
        loft('leg',[[(x-s*t,y+a,h) for a,h in
             ((-7,z+5),(7,z+5),(9,1005),(12,1015),(-12,1015),(-9,1005))]
             for t in (0,8)],OPAQUE,G)
        loft('web',[[(x-s*a,y+q,h) for a,h in
             ((.5,z+8),(8,z+8),(8,1014),(-15,1014),(-15,1007))]
             for q in (-1.5,1.5)],OPAQUE,G)
        bolt(boss,6,'x',s,G,BOLT)
        turn('shaft',boss,(-s,0,0),[(0,.1),(0,2.9),(15,2.9),(15.5,2.5),(15.5,.1)],STEEL,16)
    for x in (398,406):
        plate('mark',(x,-528,1068),(2,4,107),OPAQUE,.9)
    for z in (1021,1118):
        plate('marker',(387,-527.5,z),(49,3,2.4),OPAQUE,.9)
    for word,z in (('MAX',1118),('MIN',1021)):
        label(word,(424,-526.4,z),5.5,22,DARK,(1,0,0),(0,0,1),G)
    turn('reservoir outlet',(372,-598,1007),(0,0,-1),[(0,10),(0,13),(10,13),
         (12,12),(12,10)],OPAQUE,28)

def ahc_lid():
    # Separate locking cover and inner cap. The access slot in the
    # cover lets the screwdriver engage both pieces (RM0010U §1).
    from lc_plenum import drill
    from lc_bay_detail import levels
    c=(364,-598,1140)
    turn('cap',c,(0,0,1),[(1.25,27.3),(1.25,29.8),(13,29.8),(16,27.8),
         (16,.1),(12.4,.1),(12.4,23),(10,26.8),(8,27.3)],AHCAP,40)
    lid=turn('cover',c,(0,0,1),[(2.3,30.1),(2.3,33),(19,33),(23,29),
             (23,.1),(16.4,.1),(16.4,30.1)],BLACK,40)
    drill(box('cover slit',(353,-640,1144),(361,-624,1158.7),BLACK,G,.6),lid)
    plate('cap drive',(358,-626.8,1152),(4,4,11),PHOS,.8)
    turn('cap rim',c,(0,0,1),[(21,26),(21,28),(23.5,28),(23.5,26)],DARK,36)
    levels('ahc',(364,-598,1163))

def ahc_strainer():
    c=np.array([364.,-598.,1140.])
    turn('seat',c,(0,0,1),[(-7,17),(-7,20.9),(4,20.9),(4,24.7),
         (6,24.7),(6,17)],MOLDED,32)
    turn('lip',c,(0,0,1),[(-61,.1),(-61,15),(-60,17),(-57,17),
         (-57,15.6),(-59,15.6),(-59,.1)],MOLDED,30)
    turn('screen',c,(0,0,1),[(-59,14),(-59,15.4),(-7,16.6),(-7,15)],GLAND,32)
    for a in np.arange(12)*math.tau/12:
        d=np.array([math.cos(a),math.sin(a),0.])
        tube('rib',[c+16.1*d-(0,0,58),c+17.4*d-(0,0,6.55)],1.05,MOLDED,G,8)
    for step in range(2,26):
        z=-59+step*2
        r=15.65+(z+59)*.024
        turn('weave',c,(0,0,1),[(z,r-.25),(z,r),(z+.5,r),(z+.5,r-.25)],PHOS,24)

def ahc_grommet():
    # One non-reusable grommet seals the reservoir to the pump.
    turn('grommet',(372,-598,1007),(0,0,-1),[(.08,5.6),(.08,9.9),(12.1,9.9),
         (12.1,12.9),(14.4,12.9),(15.9,10.6),(18.5,10.6),(18.5,5.6)],RUBBER,32)

def ahc_reservoir_bracket():
    # 48935-60010. The two bolts straddle the outlet. Three rubber
    # pads on the raised stay support the bottom of the tank.
    from lc_plenum import drill
    plate=[(302,-570),(307,-574),(327,-574),(337,-576),(348,-583),
           (350,-591),(350,-624),(355,-635),(361,-638),(362,-657),
           (366,-659),(379,-659),(383,-657),(383,-630),(393,-615),
           (400,-612),(424,-612),(428,-606),(428,-595),(424,-590),
           (402,-590),(394,-586),(386,-574),(384,-559),(380,-555),
           (333,-554),(317,-551),(306,-551),(302,-555)]
    metal=mat('Reservoir zinc plating',(161,144,104),.73,.4)
    stay=loft('reservoir support',[[(x,y,z) for x,y in plate]
            for z in (991.2,994.5)],metal,G,sharp=31)
    def hole(x,y,r):
        drill(tube('opening',[(x,y,989),(x,y,997)],r,metal,G,28),stay)
    hole(372,-598,14.15)
    turn('drawn lip',(372,-598,994.4),(0,0,1),[(0,14.15),(0,16.7),
         (.8,16.4),(1.5,15.6),(1.5,14.15)],metal,32)
    for x,y in ((314,-562),(417,-601),(373,-649)):
        hole(x,y,4)
        turn('cushion',(x,y,994.5),(0,0,1),[(-5.1,.1),(-5.1,4.5),
             (-3.4,4.5),(-3.3,3.85),(.08,3.85),(.08,8.5),(1.9,9),
             (8.2,9),(11.1,8.3),(12.4,7.5),(12.4,2.7),(9,2.7),(9,.1)],
             RUBBER,22)
    for x,y in ((372,-625),(372,-568)):
        hole(x,y,4.4)
        bolt((x,y,994.58),8,'z',1,G,BOLT)
        turn('shaft',(x,y,994.5),(0,0,-1),[(0,.1),(0,3.86),(11.8,3.86),
              (12.5,3.4),(12.5,.1)],STEEL,16)
    # Hem rolled up along the supported edge.
    for q in [[(308,-573),(328,-573),(338,-575),(346,-580)],
              [(382,-657),(382,-637),(382,-630),(391,-616)],
              [(394,-612),(405,-611),(423,-611)]]:
        tube('hem',[(x,y,994.6)for x,y in q],1.1,metal,G,10)

def ahc_motor():
    # Motor end cap with its two through-bolts and inboard A49 takeoff.
    connector('A49',(305,-525,927),'+y',23,19,25,DARK)
    x,y,z=286,-598,946
    motor=mat('AHC motor shell',(108,111,92),.57,.48)
    turn('motor',(x,y,z),(1,0,0),[(0,.1),(0,35),(3,38.7),(65,38.7),
         (65,40.5),(69.9,40.5),(69.9,.1)],motor,44)
    turn('crimp',(x,y,z),(1,0,0),[(3,38.3),(4,39.4),(7,39.4),
         (7.3,38.3)],PHOS,36)
    turn('plate',(x,y,z),(-1,0,0),[(-.15,.1),(-.15,38),(1.1,38),
          (3.8,36),(4.7,32),(4.7,.1)],CAST,40)
    turn('bearing cup',(x,y,z),(-1,0,0),[(4.5,.1),(4.5,8.7),
          (6,8.7),(7.8,7.3),(7.8,.1)],SATIN,24)
    for i in (-1,1):
        p=(281.3,y-5*i,z+29*i)
        turn('pad',p,(1,0,0),[(-1,.1),(-1,8),(2,8),(2,.1)],CAST,20)
        bolt((280.25,p[1],p[2]),6,'x',-1,G,BOLT)
    box('outlet',(276,-581,920),(297,-562,949),BLACK,G,3)
    for a in (922,948):
        turn('lug',(281,-570,a),(1,0,0),[(-2,.1),(-2,6),(7,6),(7,.1)],BLACK,18)
        bolt((278.9,-570,a),4,'x',-1,G,BRASS,'terminal screw')
    # Swept base of the two-pin connector at the motor end.
    loft('outlet',[[(a+i*w,b,c+j*h)for i,j in
            ((-.8,-1),(.8,-1),(1,-.8),(1,.8),(.8,1),(-.8,1),(-1,.8),(-1,-.8))]
            for a,b,c,w,h in ((286,-566,934,10,9),(291,-558,929,10,10),
                              (301,-551,927,11.4,9.3),(305,-549.6,927,11.4,9.3))],BLACK,G)
    turn('reservoir neck',(372,-598,986),(0,0,1),[(0,3.5),(0,9.45),
         (2.4,9.45),(2.4,5.38),(18,5.38),(19,4.95),(19,3.5)],CAST,28)
    for x,y,z,s in ((344.1,-646,989,1),(399.9,-553,986,-1)):
        turn('housing ear',(x,y,z),(s,0,0),[(0,3.45),(0,9),
              (14,9),(14,3.45)],CAST,24)
        # Cast gusset below the two threaded horizontal tank ears.
        loft('web',[[(x+s*i,y+j,z-k)for j,k in
             ((-6,6),(6,6),(6,13),(3,20),(-5,20),(-6,14))]
             for i in (5,14)],CAST,G)
def aprons(nuty,nutz,wall):
    # Upper returns, spot weld impressions, mounting pads and threaded
    # inserts. The outline follows the existing Toyota fender nut points.
    for a in (-382,-290,-36,138,291,407,508):
        y=nuty(a);z=nutz(a)
        lathe_v('seat',(a,y-4,z),[(4,-2),(10,-2),(9,0),(4,0)],wall,G,16,True)
    for x in (-250,-75,145,335,482):
        z=nutz(x)-63
        y=nuty(x)-39
        turn('insert',(x,y,z),(0,-1,0),[(-3,3),(-3,8),(2,8),(2,3)],PHOS,14,True)
        turn('bore',(x,y,z),(0,-1,0),[(-3,.1),(-3,4),(1,4),(1,.1)],BLACK,12,True)
        if x in (335,482):
            bolt((x,y-2,z),6,'y',-1,G,BOLT,'bolt',True)
    for l,h in ((-456,-155),(-111,115),(190,451)):
        lo=np.linspace(l,h,9)
        loft('press line',[[(x,nuty(x)-d,nutz(x)+j) for d,j in
                [(37,-60),(40,-56),(37,-50),(34,-50)]]
                for x in lo],wall,G,sharp=24,mirror=True)
        tube('rolled hem',[(x,nuty(x)-22,nutz(x)-4) for x in lo],2.7,wall,G,9,True)
    for x in (-449,-382,-326,-270,-158,-88,60,126,191,280,416,483):
        lathe_v('spot weld',(x,nuty(x)+6,nutz(x)-2.3),[(.1,0),(3.3,0),(3,.68),(.1,.68)],TIN,G,12,True)
    for x in (-293,135,430):
        lathe_v('threaded pad',(x,nuty(x)-5,nutz(x)),[(.1,-3),(9,-3),(9,.4),(.1,.4)],PHOS,G,14,True)
        bolt((x,nuty(x)-5,nutz(x)),7,'z',1,G,BOLT,'bolt',True)
def firewall(wall):
    # Return lip, insulation clips and brake line retainers behind the V8.
    for y in (-693,-540,-402,-234,-138,125,252,319,481,688):
        x=598+14*min(abs(y)/500,1)
        z=1156
        lathe_x('insert',(x,y,z),[(.1,-8),(10,-8),(9,1),(.1,1)],DARK,G,15)
        bolt((x-9,y,z),6,'x',-1,G,BOLT)
    for y in (-580,-264,-85,190,483):
        x=598+14*min(abs(y)/500,1)
        plate('tie',(x-4,y,1172),(14,18,26),BLACK,2)
    for y in (-685,-533,485,691):
        pipe('bead',[(608,y,1022),(608,y,1083),(608,y+12,1108),(608,y+12,1152)],4,wall,G,10)
    pipe('seal',[(552,y,1185) for y in (-739,-432,-8,435,742)],4.2,DARK,G,10)
def apron_relief(rows):
    # The inboard flange stops short of the headlamp at the front.
    for row in rows:
        x=row[0][0]
        if x< -482:
            for i in range(5,9):
                a,y,z=row[i]
                if z>870:
                    row[i]=(x+(-482-x)*(.85 if i==6 else .72),y,z)
    return rows

# Pass-throughs follow 2UZFEL-WG and InpaneL-W1. The installed
# model shares the aperture center and groove between the two parts.
LOOM_PORTS={
    'GR':('Engine room No.2 wire, right',-602,956,9),
    'EG':('Engine wire',-330,1124,13),
    'GL':('Engine room No.2 wire, left',644,956,11),
}

def wall_x(y):
    from lc_lib import smooth
    return 612-14*(1-smooth(0,500,abs(y)))

def loom_grommet(harness,nodes):
    for key,(name,y,z,r) in LOOM_PORTS.items():
        if harness!=name:continue
        assert tuple(nodes[key][1:])==(y,z)
        b=r+.18
        profile=[(b,-26),(b+4,-26),(b+5,-25),(b+5,-22),(b+3,-21),
            (19,-17),(30.5,-10),(32,-8.4),(32,-5.8),(30.8,-4.6),
            (24.1,-2.4),(24.1,2.4),(30.8,4.6),(32,5.8),(32,8.4),
            (30.5,10),(b+4,16),(b+4,19),(b+3,20),(b,20),(b,-26)]
        if key=='EG':
            # The cooler case sits close to the cabin side of this gland.
            profile=profile[:12]+[(29,3.4),(30,4.3),(28.8,4.9),
                       (b+2,6.8),(b+2,16),(b,17),(b,-26)]
        lathe_x('loom grommet',(wall_x(y),y,z),profile,RUBBER,G,32)

def dash_panel(wall):
    import lc_dash_support
    lc_dash_support.body_supports()
    # Retain the transmission tunnel slopes. Form the cuts on the
    # developed wing and map their edges back onto the curved sheet.
    from lc_lib import smooth,triangulate,mesh
    from lc_frame import rrect
    def base(y):
        return 640+205*(1-smooth(95,230,abs(y)))
    def point(y,t):
        return wall_x(y),y,base(y)+(1190-base(y))*t
    def outer(y0,y1,port,spacing,others=(),flip=False):
        border=np.array([(y,640) for y in range(y0,y1+1,35)]+
               [(y1,z) for z in np.linspace(640,1190,9)[1:-1]]+
               [(y,1190) for y in range(y1,y0-1,-35)]+
               [(y0,z) for z in np.linspace(1190,640,9)[-2:0:-1]])
        _,y,z,_=LOOM_PORTS[port]
        a=np.arange(32)*math.tau/32
        through=np.c_[y+24.5*np.cos(a),z+24.5*np.sin(a)]
        p,f=triangulate([border,*others,through],spacing)
        if flip:f=[t[::-1] for t in f]
        mesh('fw',[point(float(y),(z-640)/550) for y,z in p],f,wall,G)
    def center(start,stop,holes):
        # Holes use their installed (y,z), preserving their shape near
        # the curved shoulder of the transmission tunnel.
        bottom=[(y,base(y)) for y in range(start,stop+1,35)]
        right=[(stop,z) for z in np.linspace(base(stop),1190,9)[1:-1]]
        top=[(y,1190) for y,_ in reversed(bottom)]
        left=[(start,z) for z in np.linspace(base(start),1190,9)[-2:0:-1]]
        p,f=triangulate([bottom+right+top+left,*holes],29)
        mesh('fw',[(wall_x(float(y)),y,z) for y,z in p],f,wall,G)
    from lc_heating import heater_rim
    heater_port=heater_rim(17)
    from lc_rack import dash_apertures
    center(-280,560,[heater_port,*dash_apertures()])
    outer(-770,-420,'GR',37)
    outer(-420,-280,'EG',23,[np.array(rrect(-376,-326,961,1039,6,5))])
    a=np.arange(24)*math.tau/24
    hood_cable=np.c_[717+10.2*np.cos(a),1055+10.2*np.sin(a)]
    outer(560,770,'GL',42,[hood_cable],flip=True)

def latch(wall):
    # RM0000018IK001X, 8IM001X. Two upper bolts and one lower nut.
    # The bail travels with the hood. Pawl and safety lever are shown
    # released so the rigid model can open past the stationary receiver.
    x=-684
    with part('Hood lock','Hood','estimated',33,out=(-1,0,0)):
        def pressing(x,shape,w,m=PHOS):
            loft('pressing',[[(x+d,y,z) for y,z in shape] for d in (0,w)],m,G,sharp=22)
        outline=[(-52,1046),(-48,1064),(-30,1066),(-17,1083),(-9,1086),
            (-6,1065),(-3,1061),(4,1061),(7,1065),(9,1085),(16,1086),
            (27,1066),(49,1064),(52,1049),(48,1041),(23,1038),(13,1028),
            (-11,1028),(-24,1039),(-49,1041)]
        pressing(x,outline,2.25,PHOS)
        pressing(x+16,outline,3,PHOS)
        for y,z in ((-39,1055),(39,1055),(0,1038)):
            lathe_x('slot',(x,y,z),[(.1,-3),(9,-3),(9,16),(.1,16)],CAST,G,16)
            lathe_x('washer',(x,y,z),[(.1,-4),(9,-4),(9,-3),(.1,-3)],BOLT,G,16)
            if y:
                bolt((x-4,y,z),6,'x',-1,G,BOLT)
            else:
                turn('nut',(x-4,y,z),(-1,0,0),[(0,3),(0,6.4),(5.3,6.4),
                     (6,5.5),(6,3)],BOLT,6)
                turn('thread',(x-4,y,z),(-1,0,0),[(0,.1),(0,3),(8,3),(8.5,2.3),(8.5,.1)],TIN,16)
                # The single protective cap covers only the lock nut.
                turn('cover',(x-4,y,z),(-1,0,0),[(0,8.3),(0,9.6),(9,9.6),
                     (10,8.7),(10,.1),(9,.1),(9,8.3)],BLACK,16)
        for y in (-16,16):
            lathe_x('rivet',(x-2,y,1066),[(.1,-2),(6,-2),(6,2),(4,3),(4,20),(.1,20)],TIN,G,16)
        # Released cam, twin pressings, return spring and secondary lever.
        pressing(x+6,[(-23,1044),(-26,1065),(-22,1075),(-19,1066),
            (-14,1059),(4,1058),(21,1055),(7,1044)],6,STEEL)
        pipe('return spring',[(x-2,-27,1040),(x-4,-26,1039),(x-5,-15,1034)],1.1,STEEL,G,7)
        tube('spring',[(x-5+3*math.sin(a),-16+a/2,1034+3*math.cos(a)) for a in np.linspace(0,20*math.pi,112)],.85,TIN,G,6)
        pipe('catch',[(x+4,22,1060),(-690,25,1081),(-699,18,1092),(-716,15,1094)],4,PHOS,G,10,False,6)
        plate('grip',(-708,12,1093),(22,31,6),DARK,1.9)
        plate('retainer',(x+9,52,1046),(13,9,16),DARK,1.2)
    with part('Hood latch loop','Hood','estimated',36,out=(0,0,-1)):
        from lc_hood import deck
        # A raised stamping connects the receiver loop to the inner skin.
        plate('reinforcement',(-654,0,1141),(54,103,6),wall,2.5)
        for side in (-1,1):
            def edge(x):
                d=deck(x,side*42)[2]
                return [(x,side*y,z) for y,z in [(36,1143.7),(36,d-6),
                       (40,d-.4),(54,d-.9),(54,d-2.6),(41,d-2.2),
                       (38,d-6),(38,1143.7)]]
            loft('rib',[edge(x) for x in (-674,-667,-656,-644,-631)],wall,G,sharp=23)
            lathe_v('pad',(-675,15*side,1138),[(4,-3),(8,-2),(9,1),(4,1)],CAST,G,20)
        pipe('bail',[(-675,-15,1143),(-675,-15,1092),(-675,-9,1081),
              (-675,0,1079),(-675,11,1084),(-675,15,1092),(-675,15,1143)],4.2,TIN,G,14,False,3)
    with part('Hood release cable','Front body','estimated',82,out=(0,1,0)):
        points=[(-675,50,1046),(-675,101,1045),(-676,248,1040),(-673,325,1056),(-649,357,1079),
                (-622,416,1081),(-633,473,1079),(-578,550,1076),(-532,668,1064),
                (-490,721,1064),(-388,738,1066),(-171,743,1102),(148,746,1125),
                (443,747,1148),(548,737,1141),(578,719,1107),(591,717,1066),
                (613,717,1055),(655,710,1034),(701,709,958),(753,676,916),
                (801,645,886),(832,635,869),(876,639,858),(916,643,853),(956,621,847)]
        pipe('jacket',points,3.9,HOSE,G,10,False,19)
        # The jacket slopes down as it passes through the firewall.
        lathe_x('grommet',(612,717,1055),[(9,-10),(10,-4),(14,-2),
                (14,-.7),(9.8,-.7),(9.8,.7),(13,.7),(13,3),
                (9,4),(8,7),(5,3),(5,-2),(9,-10)],BLACK,G,24)
        tube('ferrule',[(-675,44,1046),(-675,68,1046)],5,TIN,G,12)
        # Molded wire guard, 53629-60040. Its two upturned tabs
        # locate on the lower lip of the upper tie plate.
        rows=[(63,-675,1046,6),(83,-675,1046,10),(114,-675,1044,10),
              (138,-675,1043,6),(172,-675,1041,6),(190,-675,1040,6),
              (216,-675,1040,6),(241,-676,1040,7),(278,-677,1042,9),
              (307,-676,1048,6),(319,-675,1053,4)]
        loft('guard',[[(x+a,y,z+b) for a,b in
            [(-6,7),(-8,5),(-8,-h),(-4,-h-3),(4,-h-3),(6,-h),
             (4,-h),(3,-h-1),(-3,-h-1),(-6,-h+1),(-6,4),(-4,7)]]
            for y,x,z,h in rows],DARK,G,sharp=24)
        for x,y,z in ((-675,88,1045),(-675,157,1042)):
            tip=-662+78*(y/640)**2
            high=1054-26*(y/640)**2
            loft('tongue',[[(a,t,h) for a,h in
                 [(x-6,z+7),(x-6,z+4),(tip-12,high+5),
                  (tip+.2,high+5),(tip+.2,high+7),(tip-12,high+7)]]
                 for t in (y-4,y+4)],DARK,G,sharp=23)
            turn('clip',(tip,y,high+6),(-1,0,0),
                 [(-.3,.1),(-.3,2),(1,2),(1,5),(3,5),(4,3),(4,.1)],BLACK,16)
