"""US navigation, rear monitor and stereo amplifier under the RH seat.

Sources RM0010U RM000001AI5000X, RM0000017C8001X, EM0011U BodyL-P1,
BodyL-P2, AS-NS, NS pp.1 to 5 and EPC 861701C/861703E/861944A. A 2007
vehicle in IH8MUD thread 876207 shows the two cover clips, raised
trim, rear-facing DVD shutter and stamped supports. Position, clearances,
box sizes and lead dressing are illustrative. In particular the internal
stacking order under the seat is estimated.
"""
import numpy as np
from lc_lib import part,loft,box,tube,bolt,lathe_v,curve
from lc_mat import mat,BLACK,SATIN,STEEL,BRASS,LEATHER,RUBBER,DARK
from lc_power_leads import neck
import lc_dash_centers as centers
import lc_connectors as plugs

A,G='Audio','Wiring'
X,Y,Z=np.eye(3)
FLOOR='Floor No.2 wire'
NAV='Navigation ECU'
AMP='Stereo component amplifier'
CAM='Television camera ECU'
HIDE='Navigation disc cover'
BRK='Navigation ECU brackets'
PLATE='Stereo amplifier bracket'
SHEET=mat('Zinc plated shell',(174,176,173),.68,.48)
FACE=mat('Disc access trim',(31,33,35),.08,.54)
ID=mat('Controller label',(208,208,195),.06,.46)

# Mating plane, axis from unit to plug, w/h, colors and shield returns.
# T21-39 and T20-1 are on opposite ends of a screened cable.
# R/W/B designate insulation, not the displayed channel.
DEV={
'T21':((1460,-389,634),1,46,12,
 {10:'Y',11:'W',12:'R',13:'R',14:'W',15:'Y',19:'W',20:'B',
  27:'R-B',29:'P',30:'L-B',31:'G',32:'B',33:'B',34:'G',35:'L-B',36:'P',40:'R'},(9,16,39)),
'T22':((1460,-353,634),1,21,13,{1:'L-Y',2:'B-W',5:'GR',8:'W-B'},()),
'S6':((1456,-306,671),1,30,15,{1:'LG',2:'P',3:'R',4:'B',5:'L-B',6:'L-W',7:'L-Y',
     8:'L',9:'V',10:'W',11:'Y',12:'BR',13:'BR',14:'L-R',15:'L-Y',16:'L-Y'},()),
'S7':((1456,-435,671),1,28,15,{1:'B-R',2:'GR',4:'G',5:'P',6:'Y',10:'BR',
     11:'B',12:'O',13:'W',14:'R'},()),
'N2':((1576,-421,648),-1,35,15,{1:'P',2:'P',5:'V',9:'L-Y',10:'V',11:'V',12:'O',
     13:'W',14:'R-B',17:'W-B',18:'GR'},(3,)),
'N3':((1576,-385,648),-1,22,14,{1:'B',2:'Y',3:'R',5:'P',7:'W',8:'G',10:'L-B'},(6,)),
'N4':((1576,-351,648),-1,19,13,{3:'B',5:'W',7:'W-B'},())}

N={'AVa':(1514,-285,636),'AVb':(1516,-377,632),'AVc':(1515,-434,636)}
N.update({k:v[0] for k,v in DEV.items()})
SEG=[
 (FLOOR,6,'STO',[(1355,-235,641),(1366,-252,641),(1393,-254,636),(1490,-260,633)],'AVa'),
 (FLOOR,6,'AVa',[(1516,-325,633)],'AVb'),
 (FLOOR,5,'AVb',[],'AVc'),
 (FLOOR,5,'AVb',[(1503,-389,634)],'T21'),
 (FLOOR,3.1,'AVa',[(1497,-330,634),(1492,-353,634)],'T22'),
 (FLOOR,4.8,'AVa',[(1503,-298,657),(1487,-306,671)],'S6'),
 (FLOOR,4.2,'AVc',[(1502,-438,661),(1487,-435,671)],'S7'),
 (FLOOR,4.2,'AVc',[(1527,-421,647)],'N2'),
 (FLOOR,3.4,'AVb',[(1529,-385,647)],'N3'),
 (FLOOR,3,'AVb',[(1527,-351,647)],'N4')]
def wiring(n,seg):
    n.update(N)
    seg.extend(SEG)

def fast(tag,c,ax,sign):
    bolt(c,3,ax,sign,A,STEEL,name=tag)
    u,v=(X,Y)if ax=='z'else(Y,Z)
    center=np.array(c,float)+np.cross(u,v)*sign*2.29
    for a in (u,v):tube('drive recess',[center-a*1.8,center+a*1.8],.33,DARK,A,5)

def receptacle(code):
    xyz,sg,w,h,cols,sh=DEV[code]
    p=np.asarray(xyz,float)
    f=plugs.frame(p,sg*Y,Z)
    plugs.collar(f,'socket base',-3.1,-.6,w+3.4,h+2.3,1.6,plugs.SHELL)
    plugs.collar(f,'socket lip',-1.5,-.1,w+2,h+1.3,1.1,plugs.SHELL)
    plugs.collar(f,'socket cavity',-.3,0,w-.6,h-.6,1,plugs.INS)
    pts,pitch=plugs.centers(code,w-3.3,h-3)
    for (n,*_),pt in zip(plugs.CAV[code][0][2],pts):
        if n in cols or n in sh:
            tube('contact',[f(*pt,-.4),f(*pt,1.45)],min(.45,.2*pitch),BRASS,G,6)

def branch(a,b,path,r):
    if b not in DEV:return False
    xyz,sg,w,h,cols,sh=DEV[b]
    u=sg*Y;v=Z;d=sg*X
    q=np.asarray(path[::-1],float)
    p=np.array(xyz,float)
    f=plugs.frame(p,u,v)
    # NS pp.10 to 11 and AS-NS p.5 identify housing colors.
    color=BLACK if b=='N4' else plugs.LOCK if b[0]=='S' else plugs.SHELL
    plugs.collar(f,b+' plug',.16,8,w,h,1.7,color)
    plugs.collar(f,'terminal retainer',7.95,10,w-1,h-1,.9,color)
    plugs.blank(f,b,w-3.3,h-3,10)
    centers.latch(plugs.frame(p+4.7*d,u,v),w,h,color)
    t=p+(26 if b=='T21' else 20)*d
    centers.fan(b,p,u,v,w,h,20,cols,t,r)
    if sh:
        pts,pitch=plugs.centers(b,w-3.3,h-3)
        for (n,*_),pt in zip(plugs.CAV[b][0][2],pts):
            if n in sh:
                tube('shield drain',curve([f(*pt,10),f(*pt,13),
                     t+.6*v+.1*pt[0]*u],2.1),.5,SATIN,G,7,transport=True)
    good=np.flatnonzero((q-t)@d>1)
    if not len(good):raise ValueError('short lead '+b)
    qq=np.vstack((t,q[good[0]:]))
    neck(qq,r)
    tube('screened lead' if sh else 'jacket',qq,r,plugs.TAPE,G,10,transport=True)
    return True

def controller():
    with part(CAM,A,'estimated',70,'3 bolts',out=Z,move='Front seat adjuster R; '+AMP):
        # Three outboard lugs and four case screws on the low Aisin box.
        box('base',(1346,-431,620),(1458,-302,628),STEEL,A,3)
        box('shield',(1348,-429,622),(1458,-304,643),SHEET,A,6)
        box('cover seam',(1347,-430,639),(1457,-303,641),STEEL,A,.84)
        box('lid',(1350,-427,640),(1456,-306,644),SHEET,A,1.7)
        box('label',(1380,-396,644),(1415,-337,644.4),FACE,A,.13)
        for x,y in [(1352,-425),(1451,-425),(1352,-308),(1451,-308)]:
            fast('lid screw',(x,y,644),'z',1)
        for x,y,sign in [(1356,-445,-1),(1442,-445,-1),(1405,-285,1)]:
            y0=y-sign*27
            box('arm',(x-9,min(y,y0)-8,622),(x+9,max(y,y0)+8,624),SHEET,A,.9)
            lathe_v('standoff',(x,y,622),[(4,-16.81),(8,-16.81),(8,-1),(6,0)],STEEL,A,16)
            bolt((x,y,624),6,'z',1,A,STEEL)
        for c in ('T21','T22'):receptacle(c)

def amplifier():
    with part(PLATE,A,'estimated',70,'base and stay',out=Z,move=AMP):
        for x in (1329,1436):
            box('cross stay',(x-9,-480,645.5),(x+9,-276,647.5),STEEL,A,.7)
            for y0,y in [(-480,-492),(-278,-266)]:
                base=621 if x<1400 and y>-300 else 608
                box('drop',(x-9,y0-1,base+1),(x+9,y0+1,647),STEEL,A,.64)
                box('tab',(x-9,min(y0,y)-6,base),(x+9,max(y0,y)+6,base+2),STEEL,A,.55)
                lathe_v('boss',(x,y,base),[(4,-2.91),(8,-2.91),(8,0),(4,.5)],STEEL,A,14)
                if x>1400:bolt((x,y,610),6,'z',1,A,STEEL)
    with part(AMP,A,'estimated',60,'2 bolts and folded mounting tabs',out=Z,move='Front seat adjuster R'):
        box('chassis',(1290,-469,648),(1454,-281,689),SHEET,A,2.5)
        box('lower pan',(1294,-468,647.5),(1452,-282,650),STEEL,A,1)
        box('side cover',(1291,-470,652),(1453,-435,689.5),SATIN,A,1.2)
        for y0,y1 in ((-431,-368),(-366,-284)):
            for y in np.arange(y0,y1,3.4):
                box('cooling fin',(1294,y,688),(1450,y+1.15,691.5),SATIN,A,.35,seg=1)
        for y in (-463,-372,-287):
            for z in (653,684):fast('case screw',(1454,y,z),'x',1)
        for x,y,sg in ((1329,-469,-1),(1436,-469,-1),(1329,-281,1),(1436,-281,1)):
            box('folded ear',(x-8,y-9,648),(x+8,y+9,650),SATIN,A,.6)
            if x<1400:
                bolt((x,y+sg*5,650),6,'z',1,A,STEEL)
        for c in ('S6','S7'):receptacle(c)

def navigation():
    with part(BRK,A,'estimated',55,'4 bolts',out=Z,move=HIDE+'; Front seat adjuster R'):
        for y,sg in ((-478,-1),(-268,1)):
            box('upright',(1583,y-1,619),(1762,y+1,660),STEEL,A,.74)
            for x in (1629,1757):
                low,high=sorted([y,y+sg*26])
                box('flange',(x-13,low-2,618),(x+13,high+2,620),STEEL,A,.9)
                box('return',(x-13,y-1,616),(x+13,y+1,628),STEEL,A,.63)
                y2=y+sg*17
                low=(614.15 if x<1700 else 607.5) if y2<-450 else 605.12
                lathe_v('mount',(x,y2,618),[(4,low-618),(7,low-618),(7,-1),(4,0)],STEEL,A,18)
                bolt((x,y2,620),6,'z',1,A,STEEL)
                box('fold',(x-12,min(y,y-10*sg),633.95),(x+8,max(y,y-10*sg),635.95),
                    SHEET,A,.63)
        # Rear feet carry the two push pins of the access panel.
        for y in (-476,-270):
            box('clip wing',(1740,y-10,617),(1806,y+10,619),STEEL,A,.9)
            box('clip riser',(1794,y-10,618),(1796,y+10,636),STEEL,A,.87)
            # Folded head with an aperture for the plastic retainer.
            for x0,x1,u,v in ((1794,1799,-9,9),(1807,1812,-9,9),
                              (1799,1807,-9,-4),(1799,1807,4,9)):
                box('clip seat',(x0,y+u,635),(x1,y+v,637),STEEL,A,.65)
        box('tie rail',(1786,-477,613),(1805,-270,615),SHEET,A,.9)
    with part(NAV,A,'estimated',48,'LH and RH supports',out=Z,move=HIDE+'; Front seat adjuster R; '+BRK):
        box('disc housing',(1578,-475,636),(1766,-271,677),STEEL,A,2.7)
        box('lid',(1579,-475,673),(1766,-271,678.3),SHEET,A,1.8)
        for x in (1587,1608,1704,1743):
            box('bead',(x,-471,678),(x+4,-276,679.6),SHEET,A,.64)
        for y in (-470,-276):
            for x in (1596,1755):fast('lid screw',(x,y,678.3),'z',1)
        box('label',(1620,-401,678),(1673,-319,678.7),ID,A,.21)
        # The access side looks aft and is reached from the second row.
        box('faceplate',(1765,-476,635),(1774,-270,679),FACE,A,2.4)
        box('disc slot',(1773,-459,656),(1774.6,-329,666),BLACK,A,.56)
        box('shutter',(1774.4,-457,657),(1775,-331,665),FACE,A,.23)
        box('eject recess',(1773.4,-315,656),(1774.6,-283,666),BLACK,A,.48)
        box('slide switch',(1774,-308,656),(1776,-295,666),DARK,A,.86)
        for y in (-306,-303,-300,-297):
            box('grip',(1775.7,y,657),(1776.5,y+1,665),FACE,A,.34)
        for code in ('N2','N3','N4'):receptacle(code)
    with part(HIDE,'Floor','estimated',48,'2 push retainers',out=(1,0,.4)):
        # Thin raised kick cover with a skirt that clears the rear face.
        box('top',(1706,-483,683),(1782,-263,686),LEATHER,A,1.25)
        for y in (-484,-262):
            box('cheek',(1706,y-1.3,638),(1782,y+1.3,685),LEATHER,A,1)
        loft('skirt',[[(a,y,z) for a,z in [(1778,685),(1781,685),(1795,642),
             (1823,621),(1822,618),(1792,640)]]for y in (-464,-282)],LEATHER,A)
        for y in (-476,-270):
            # Outboard skirt edges return to the two clip pads.
            box('return',(1780,y-9,638),(1792,y+9,642),LEATHER,A,.94)
            box('clip pad',(1789,y-11,637.4),(1814,y+11,642),LEATHER,A,1.8)
            lathe_v('push clip',(1803,y,642),[(1,-11),(3,-10),(3,0),(7,0),(7,1.5),(5,2.5),(1,2.5)],LEATHER,A,18)

def build():
    controller()
    amplifier()
    navigation()

# Short camera pigtail inside the upper gate, with a six-position
# harness plug. EM0011U assigns only positions 1 through 4.
TC=(3899,-61,1084)
def camera_body():
    f=plugs.frame(TC,Z,X)
    q=curve([(3911,-6,1040),(3901,-24,1056),(3899,-42,1058),
             (3898,-87,1060),(3899,-80,1083),f(0,0,-11)],4)
    tube('camera pigtail',q,2.9,BLACK,G,9,transport=True)
    plugs.collar(f,'camera tail socket',-12,0,13,16,1.8,plugs.SHELL)
    plugs.collar(f,'retainer',-9,-7,15,17,1.5,plugs.LOCK)
def camera_lead(path):
    f=plugs.frame(TC,Z,X)
    plugs.collar(f,'T20 white plug',.2,9.8,13,16,1.8,plugs.SHELL)
    plugs.collar(f,'terminal lock',9.3,11,11,14,.95,plugs.LOCK)
    centers.latch(plugs.frame(np.array(TC)+5.24*Y,Z,X),13,16,plugs.SHELL)
    plugs.blank(f,'T20',9.7,13,11)
    t=f(0,0,20)
    centers.fan('T20',np.array(TC),Z,X,13,16,22,{1:'BR',2:'R',3:'W',4:'B'},t,3.1)
    q=curve([t,f(0,0,25),path[0]],2.2)
    neck(q,3.1)
    tube('lead',q,3.1,BLACK,G,10,transport=True)
