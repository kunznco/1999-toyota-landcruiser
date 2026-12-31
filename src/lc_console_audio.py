"""US 2006 navigation console. See OM60B63U pp.207, 209, 216,
RM0010U RM000001AI5000X and US plates 581628G, 861701C.
The changer and removable cubby follow the factory navigation arrangement,
not a cooler, aftermarket console or later AV source. EM0011U AS-NS and
POS distinguish the changer lead from the R39/P5 loom through IP3.

All dimensions, case seams, bracket and cabinet clearances, drawer stroke,
hinge motion and cable dressing are illustrative. The exposed magazine is
an envelope for the removable cartridge, not a mechanism specification.
"""
import numpy as np
from math import pi,cos,sin
from lc_lib import part,loft,box,tube,bolt,lathe_v,lathe,lathe_x,curve,fillet
from lc_mat import mat,BLACK,DASH,STEEL,BRASS,LEATHER,RUBBER,DARK,SATIN
import lc_controls as ctl
import lc_av as av
from lc_year import Y99

A,G='Console','Cabin'
X,Y,Z=np.eye(3)
SHEET=av.SHEET
FACE=av.FACE
PAD=mat('Console bin liner',(36,35,33),0,.9)
THREAD=mat('Console stitching',(207,189,160),0,.9)
STAMP=mat('Magazine legend',(205,191,149),.04,.66)
FRAME='Rear console mounting bracket'
BIN='Rear console box'
LID='Console box lid'
TRAY='Console upper tray'
CUP='Console folding cup holder'
DRAWER='Rear console cup holder'
END='Console rear end panel'
CUBBY='Console storage tray'
DVD='DVD automatic changer'
DISC='Disc magazine'
FEET='Disc player brackets'
OUTLET='Rear console power outlet'
CTRL='Rear seat audio controls'
LOCK='Console box lock'
HINGE='Console box hinge'
PIVOT=(1884,0,958)
ANGLE=84
STROKE=119

def xhead(tag,c,ax,sg):
    lathe_x(tag,c,[(.1,.0),(2.8,.0),(2.8,sg),(2,1.5*sg),(.1,1.5*sg)],SHEET,G,14)
    for a in (Y,Z):
        center=np.array(c)+X*sg*1.45
        tube('recess',(center-1.4*a,center+1.4*a),.24,BLACK,G,6)

def plate(name,lo,hi,m,r=1):
    box(name,lo,hi,m,G,r)

def rim(name,x0,x1,y0,y1,z0,z1,r,w,m):
    def arc(d,z):
        p=fillet(np.array([(x0+d,y0+d),(x1-d,y0+d),(x1-d,y1-d),(x0+d,y1-d)],float),r-d,6)
        return [(x,y,z)for x,y in p]
    loft(name,[arc(0,z0),arc(0,z1-.5),arc(.4,z1),arc(w-.3,z1),
               arc(w,z1-.3),arc(w,z0),arc(0,z0)],m,G,caps=False)

def well(name,c,rx,ry,inner,depth):
    # Circle in a square shoulder leaves a real opening all the way through.
    x,y,z=c
    def arc(r,d,edge=False):
        a=[]
        for i in range(48):
            c0,s0=cos(pi*i/24),sin(pi*i/24)
            f=max(abs(c0),abs(s0))if edge else 1.
            a.append((x+c0*(rx if edge else r)/f,y+s0*(ry if edge else r)/f,z+d))
        return a
    loft(name,[arc(0,-depth,True),arc(0,0,True),arc(inner+1,0),arc(inner,-.8),
               arc(inner,-depth),arc(0,-depth,True)],FACE,G,caps=False)

def frame(floor):
    with part(FRAME,A,'estimated',45,'console support, upright and floor attachments',move=BIN):
        # Stamped steel bridge over the yaw sensor, with the narrower aft rail.
        # The tunnel loom passes below the upper deck at the right edge.
        for x in (1561,1720,1759):
            for s in (-1,1):
                y=92*s
                z=floor(x,y)+3.6
                if x>1740 and s>0:z=max(z,684)
                plate('foot',(x-13,y-10,z),(x+13,y+10,z+2.4),STEEL,.7)
                plate('web',(x-11,y-1.4,z+2),(x+11,y+1.4,765),STEEL,.5)
                if x!=1720:bolt((x-4,y-5*s,z+2.5),6,'z',1,G,SHEET)
        for a,b in ((-99,-70),(-18,18),(70,99)):
            plate('deck',(1549,a,764),(1838,b,766.5),STEEL,.45)
        for x in (1550,1594,1696,1792,1825):
            plate('bridge',(x,-99,764),(x+12,99,766.5),STEEL,.4)
        for y in (-96,96):
            plate('stiffener',(1560,y-1,759),(1790,y+1,764.4),STEEL,.28)
        for x in (1553,1831):
            for y in (-59,40):
                lathe_v('anchor',(x,y,765),[(4,0),(8,0),(8,1.8),(4,1.8),(4,0)],SHEET,G,20)

def cabinet(floor):
    with part(BIN,A,'estimated',34,'4 bolts, trim clips',out=Z,
              move='Front console panel; '+END+'; '+TRAY+'; '+CUBBY+'; '+DVD):
        for s in (1,-1):
            rings=[]
            for x,w,z,t in ((1501,128,893,70),(1519,126,923,71),
                         (1548,120,949,77),(1580,116,956,78),
                         (1700,115,956,78),(1785,118,956,78),
                         (1856,119,956,78),(1895,118,938,79)):
                z0=floor(x,0)+(10 if x>1892 else 3)
                # Taper to the lower bridge and back in to the top tray.
                rings.append([(x,s*y,h)for y,h in ((110,z0),(w,z0+30),
                    (w,779),(w-4,880),(w-5,z-17),(w-11,z-5),
                    (w-23,z),(t+7,z),(t,z-4),(t,z-12),(t+5,z-13),
                    (t+7,z-7),(w-22,z-7),(w-12,z-20),
                    (w-10,880),(w-7,778),(w-7,z0+31),(104,z0))])
            loft('grained side',rings,DASH,G)
        loft('nose',[[(x,y,z)for x,z in ((1501,884),(1511,909),(1533,939),
             (1540,940),(1540,946),(1534,946),(1505,911),(1501,902))]
             for y in (-75,75)],DASH,G)
        plate('receiver',(1520,-25,931),(1539,25,946),BLACK,2.4)
        plate('catch',(1522,-15,946),(1536,15,948),FACE,1.6)
        plate('rear return',(1880,-81,918),(1895.6,81,938),DASH,4)
        # Storage bin surrounds changer and removable right tray. The rear
        # right recess stays below the tray for the accessory outlet.
        for y in (-78,77):
            plate('insert wall',(1550,y-1.5,822 if y<0 else 770),(1840,y+1.5,925),FACE)
        for y0,y1 in ((-77,0),(0,76)):
            plate('rear liner',(1837,y0,865),(1840,y1,925),FACE)
            plate('front liner',(1548,y0,817),(1551,y1,925),FACE)
        plate('bin bottom',(1551,-76,770),(1818,3,773),FACE)
        plate('partition',(1566,2,773),(1821,4.7,902),FACE,.94)
        for x in (1561,1815):
            plate('cubby ledge',(x,-76,853),(x+7,1,858),FACE,1.5)
        for x in (1553,1831):
            for y in (-59,40):
                lathe_v('seat',(x,y,771),[(3.8,-3.9),(8,-3.9),(8,0),(3.8,0),(3.8,-4)],FACE,G,20)
                bolt((x,y,771),5,'z',1,G,SHEET)
        for y in (-76,76):plate('tray stop',(1552,y-2,921),(1840,y+2,925),RUBBER)
    with part(CUBBY,A,'estimated',30,'lift-out insert',out=Z,move=TRAY):
        plate('base',(1562,-75,858.2),(1821,1,861.1),FACE,1.3)
        rim('shell',1561,1822,-75,1,860,907,7,3,FACE)
        plate('shelf',(1568,-72,861),(1605,-2,906),FACE,1.1)
        for y in (-56,-20):
            lathe_v('holder',(1586,y,905),[(1,1),(9,1),(11,3),(12,2),(12,0)],BLACK,G,20)
        plate('liner',(1608,-70,861),(1813,-4,862.4),PAD,.4)
        rim('lip',1559,1824,-75,1,903,908,7.5,4,BLACK)

def pivot(y,t):
    lathe('knuckle',[(3,-t),(4.9,-t),(4.9,t),(3,t),(3,-t)],
          BLACK,(PIVOT[0],y,PIVOT[2]),G,20)

def cover(cushion):
    with part(HINGE,A,'estimated',35,'two hinge arms on a common support',out=Z,move=LID+'; '+TRAY):
        # Two fixed knuckles share an axis with the tray and padded lid.
        for s in (-1,1):
            y=s*60
            plate('hinge foot',(1880,y-8,938.2),(1893,y+8,941),BLACK)
            plate('hinge cheek',(1882,y-4.4,940),(1888,y+4.4,958),BLACK,1.5)
            tube('pivot',(np.array(PIVOT)+(y-4)*Y,np.array(PIVOT)+(y+4)*Y),4.72,BLACK,G,20)
            tube('pin',(np.array(PIVOT)+(y-28*s)*Y,np.array(PIVOT)+(y+12*s)*Y),2.6,SHEET,G,16)
    with part(TRAY,A,'estimated',31,'hinge, lower release',out=Z,move=LID):
        plate('base',(1547,-71,927),(1855,71,931),BLACK,1.8)
        for y in (-70,70):
            plate('wall',(1546,y-2,928),(1856,y+2,961),FACE,1.4)
        plate('front',(1545,-70,928),(1550,70,961),FACE,1.6)
        plate('tray end',(1852,-70,928),(1857,70,946),FACE,1.5)
        plate('tray mat',(1552,-65,931),(1850,65,932.6),PAD,.46)
        for s in (-1,1):
            y=s*44
            plate('corner',(1828,y-18,932),(1855,y+18,944),FACE,3)
            plate('hinge leaf',(1855,y-4,938),(1881,y+4,960),BLACK,1.4)
            pivot(y,4)
        plate('lower latch',(1512,-25,950.6),(1548,25,960.8),FACE,2)
        plate('thumb lever',(1505,-22,949),(1516,22,959),BLACK,2.2)
        for x in (1579,1842):
            for y in (-61,61):
                lathe_v('buffer',(x,y,960.3),[(.1,2.2),(3,2.2),(4,1),(4,0)],RUBBER,G,20)
    with part(CUP,A,'estimated',32,'pull-down cup ring in lid',out=-Z,move=LID):
        # The holder swings down over the upper tray. Thin plate with two
        # open wells rather than closed discs masking the tray underneath.
        for x in (1658,1766):
            well('cup ring',(x,0,954),54,54,37.5,5.6)
            for a in (.3,2.46,4.5):
                p=np.array((x+34*cos(a),34*sin(a),951.5))
                v=np.array((-sin(a),cos(a),0))
                tube('retainer',[p-v*6,p+v*6],2.6,RUBBER,G,10)
        for y in (-34,34):
            plate('folding support',(1817,y-3,949),(1884,y+3,954),BLACK)
            pivot(y,3)
        plate('grip',(1597,-7,940),(1610,7,952),FACE,2.3)
    with part(LID,A,'estimated',30,'hinge, four trim screws',out=Z):
        cushion('padded console lid',1531,1896,-73,73,965,1020,LEATHER,n=3.8,m=32)
        plate('backing',(1532,-72,963.35),(1891,72,970),FACE,3)
        # Follow the crown of the pad with a single perimeter welt.
        for t in (-1,1):
            ring=[]
            for a in np.linspace(0,2*pi,37):
                c0,s0=cos(a),sin(a)
                w=(abs(c0)**3.8+abs(s0)**3.8)**(-1/3.8)
                ring.append((1713.5+178*w*c0,72.48*t,992.5+26.2*w*s0))
            tube('welt',ring,.85,LEATHER,G,7,transport=True)
        rim('lower piping',1521,1886,-70,70,966,971,17,1.75,LEATHER)
        for y in (-68,68):
            plate('lid leaf',(1868,y-2,961.3),(1886,y+2,969),BLACK)
            pivot(y,2)
        for x in (1553,1849):
            for y in (-59,59):
                lathe_v('trim screw',(x,y,963.45),[(.1,-1.1),(2.5,-1.1),(3,0)],DARK,G,16)
        plate('usage decal',(1549,-45,962.55),(1582,45,963.46),FACE,.19)
        for x in range(1553,1579,4):
            plate('instruction line',(x,-39,962.25),(x+.65,31-(x%3)*9,962.6),ctl.PRINT,.09)
    with part(LOCK,A,'estimated',29,'upper release, two screws',out=-X,move=LID):
        plate('keeper',(1520,-17,963),(1531,17,965),FACE,.61)
        plate('lock',(1510,-24,963),(1520,24,977),BLACK,2.5)
        plate('upper release',(1506,-19,963.4),(1514,19,974),FACE,2.4)
        for z in (965,968,971):
            plate('grip',(1505,-13,z),(1507,13,z+1.16),DARK,.4)

def endpanel(charcoal,silver,screen):
    with part(END,A,'estimated',34,'two screws and clips',out=X):
        # Clear passages for the retracting holder and controller.
        for s in (-1,1):
            y=s*109
            plate('corner',(1896,y-10,681),(1913,y+10,933),DASH,5)
            lo,hi=sorted((s*57,s*107))
            plate('control reveal',(1896,lo,789),(1913,hi,925),DASH,4)
        for z0,z1 in ((681,697),(778,835),(905,938)):
            plate('end rail',(1896,-106,z0),(1913,106,z1),DASH,4)
        if Y99:
            # 1999: no rear seat audio. A plain panel with a dark rectangle is above the cup holder (OM60850U page 147, 1999 brochure). The sizes are estimates.
            plate('rear panel',(1898,-57,835),(1913,57,905),DASH,2)
            plate('rear panel lid',(1911.5,-49,843),(1914.4,49,897),BLACK,2.5)
        for y in (-95,95):
            plate('slide channel',(1774,y-3,732),(1907,y+3,746),FACE,1.4)
            plate('shoe',(1773,y-2,746),(1905,y+2,752),BLACK,.8)
    with part(DRAWER,A,'estimated',34,'sliding guide and retaining stops',out=X):
        plate('drawer base',(1784,-90,704),(1914,90,709),FACE,2)
        for y in (-45,45):
            well('cup opening',(1854,y,739),45,44.9,37.5,6)
            lathe_v('cup wall',(1854,y,709),[(36,0),(37.5,24),(40,24),
                    (39,0),(36,0)],FACE,G,36)
            lathe_v('mat',(1854,y,709),[(.25,1),(35,1),(35,0)],PAD,G,36)
        plate('drawer nose',(1898,-90,708),(1914,90,739),BLACK,2.2)
        for y in (-90,90):
            plate('drawer side',(1785,y-1,705),(1914,y+1,739),BLACK,.6)
            plate('travel stop',(1784,y-1.8,721),(1801,y+1.8,745),BLACK,.7)
        plate('front',(1914,-102,695),(1924,102,782),DASH,4.2)
        plate('recess',(1923,-43,760),(1925,43,774),charcoal,.85)
        plate('finger pull',(1924,-40,770),(1929,40,777),DASH,2.2)
    with part(CTRL,'Audio','estimated',40,'three screws at rear trim panel',out=X,move=END):
        av.receptacle('R39')
        tube('controller lead',curve([(1830,-30,829),(1843,-30,829),(1843,-27,849),
             (1844,-10,854),(1842,18,851),(1848,32,848),(1858,32,848)],4),
             3.65,BLACK,G,11,transport=True)
        tube('strain relief',[(1852,32,848),(1857,32,848)],4.4,FACE,G,11)
        # 1999: only the 2006 case behind the panel stays in this part. The 1999 panel of the console end is in its place.
        plate('rear case',(1856,-55,836),(1896 if Y99 else 1911,55,904),SHEET,3)
        if not Y99:
            plate('face',(1910,-56.8,835.4),(1916,56.8,904.6),silver,2.8)
            plate('display surround',(1915,-52,880),(1917,52,902),FACE,.8)
            plate('display',(1916.8,-49,883),(1917.8,49,900),screen,.42)
        for y in (() if Y99 else (-43,43)):
            lathe_x('volume',(1916,y,867),[(.1,12),(7,12),(8,11),(9,9),(9,0)],BLACK,G,26)
            lathe_x('bezel',(1916,y,867),[(8,11),(9,11),(9,10),(8,10)],SATIN,G,26)
            lathe_x('jack',(1916,y,844),[(1.7,0),(1.7,3),(3.3,3),(4.1,1),(4.1,0)],ctl.PRINT,G,18)
        for y,z,t in (() if Y99 else ((15,848,'MODE'),(-15,848,'AUDIO'),(15,864,'<'),(-15,864,'>'))):
            plate('key',(1916,y-13,z-6),(1921,y+13,z+6),FACE,2.1)
            ctl.label(t,(1921.25,y,z),3.5,19)
        for y,z in ((46,896),(-46,896),(0,842)):
            xhead('controller screw',(1855.8,y,z),'x',-1)

def changer():
    # The two end plates are independent of the steel bridge and of the
    # similarly named brackets on the navigation ECU under the right seat.
    with part(FEET,'Audio','estimated',32,'two brackets, side screws',out=Z,
              move=BIN):
        for x,sg in ((1579,-1),(1799,1)):
            a,b=sorted((x,x+sg*16))
            plate('foot',(a,6.4,767),(b,74,769),SHEET,.66)
            if sg>0:
                plate('end bracket',(x-1.2,8,768),(x+1.2,71,865),SHEET,.5)
            else:
                for a,b in ((8,24),(42,71)):
                    plate('upright',(x-1.2,a,768),(x+1.2,b,865),SHEET,.5)
                plate('return',(x-1.2,24,820),(x+1.2,42,865),SHEET,.5)
            for u in (20,63):
                xhead('case screw',(x+sg*1.3,u,841),'x',sg)
            for y in (14,69):
                bolt((x+sg*11,y,769.3),4,'z',1,G,STEEL)
    with part(DVD,'Audio','estimated',35,'console support, D26 lead',out=Z,
              move=TRAY+'; '+CUBBY):
        for y in (8,71):
            plate('chassis',(1580.4,y,768),(1797.6,y+2.6,904),SHEET,.71)
            for x in (1594,1783):
                for z in (791,879):
                    s=1 if y>15 else -1
                    t=y+1.3+1.25*s
                    tube('dimple',[(x,t,z),(x,t+.58*s,z)],6.5,STEEL,G,22)
        for x0,x1 in ((1580.6,1615),(1777,1797.4)):
            plate('drive',(x0,10,768),(x1,72,904),STEEL,1.2)
        for y in (12,65):
            plate('shelf',(1614,y,769),(1778,y+4,777),BLACK)
        for x0,x1 in ((1563,1615),(1777,1815)):
            plate('bezel',(x0,6,891),(x1,75,913),FACE,2.2)
        for y in (6,66):
            plate('bezel',(1613,y,891),(1779,y+9,913),FACE,1.2)
        av.receptacle('D26')
        tube('changer pigtail',
             curve([(1472,-17,823),(1497,-17,823),(1516,-11,818),
                    (1530,17,807),(1543,33,802),(1582,33,802)],5),
             4.8,BLACK,G,12,transport=True)
        for x in (1478,1568):
            y,z=(-17,823) if x==1478 else (33,802)
            tube('tape',[(x,y,z),(x+6,y,z)],5.1,av.plugs.TAPE,G,12)
        plate('eject recess',(1572,17,912),(1606,66,913.9),BLACK,.7)
        plate('eject',(1583,28,913.6),(1602,52,916.7),DARK,1.3)
        loft('arrow',[[(1588,35,z),(1598,40,z),(1588,45,z)]for z in (916.8,917)],ctl.INK,G)
        plate('eject mark',(1585,35,916.8),(1586.5,45,917),ctl.INK,.07)
        for k in range(4):plate('access',(1575+k*1.53,29,914),(1575.7+k*1.53,48,914.22),STAMP,.07)
    with part(DISC,'Audio','estimated',23,'eject from player',out=Z,move=TRAY):
        plate('cartridge',(1616,16,777.3),(1776,65,911),BLACK,2.4)
        plate('label',(1618,17,911),(1774,64,913.15),FACE,.92)
        for i in range(6):
            y=19+i*7.5
            plate('track',(1615.5,y,789),(1776.5,y+3,900),PAD,.82)
            plate('tab',(1769,y,887),(1776,y+4,900),DARK,.8)
        for x,y,t,w,k in ((1696,52,'MULTI-DISC PLAY',80,5.7),(1696,24,'MAGAZINE INSERTION DIRECTION',108,3.9),
                          (1755,48,'DVD',21,7),(1634,48,'DISC',22,5.4)):
            ctl.label(t,(x,y,913.36),k,w,STAMP,X,Y)
        for edge in ([(1674,32,913.43),(1683,40,913.43),(1711,40,913.43),(1720,32,913.43),
                     (1674,32,913.43)],[(1697,35,913.43),(1697,46,913.43)]):
            tube('orientation',edge,.32,STAMP,G,6)
    with part(OUTLET,'Electrical','estimated',35,'P5, socket and cap',out=Z,move=CUBBY):
        av.receptacle('P5')
        plate('socket saddle',(1707,-74,773.2),(1778,-19,831),FACE,5)
        lathe_v('power socket',(1748,-39,831),[(1,0),(1,1),(10,1),(10,4),
            (12,4),(14,2),(15,0)],STEEL,G,28)
        plate('cap',(1731,-56,834),(1765,-22,840),BLACK,3.2)
        plate('tab',(1726,-51,836),(1733,-27,841),DARK,1.8)
        ctl.label('12V',(1748,-39,840.25),6.2,19,ctl.PRINT,X,Y)

WIRE='Rear console box wire'
DEV={
 'D26':((1469,-17,823),-1,31,13,
       {1:'GR',3:'P',5:'R',6:'B',8:'B',9:'W',10:'L-Y',11:'W',
        13:'L',15:'W',16:'G',20:'W-B'},(7,14)),
 'R39':((1827,-30,829),-1,31,13,
       {6:'G',7:'B',8:'W',9:'R',11:'O',12:'L-Y',17:'BR',18:'W',
        19:'P',20:'L',21:'W',22:'P',23:'L',24:'GR'},(10,)),
 'P5':((1705,-43,799),-1,14,9,{1:'W-B',2:'G-R'},())}
av.DEV.update(DEV)
N={k:v[0]for k,v in DEV.items()}
N.update(CLA=(1378,-92,788),CLB=(1584,-44,794))
SEG=[
 ('Dash wire',4.8,'IGC',[(1019,-173,891),(1047,-172,845),
     (1065,-147,790),(1092,-108,782),(1120,-107,782),(1180,-102,795),(1302,-98,795)],'CLA'),
 ('Dash wire',4.4,'CLA',[(1399,-84,796),(1421,-40,813),(1430,-17,823)],'D26'),
 ('Dash wire',4.2,'IP3',[(1490,-71,800),(1446,-75,795)],'CLA'),
 (WIRE,4.2,'CLB',[(1560,-71,800)],'IP3'),
 (WIRE,3.9,'CLB',[(1660,-10,789),(1786,-10,788),(1794,-19,814),
       (1798,-30,829)],'R39'),
 (WIRE,2.5,'CLB',[(1624,-44,799),(1677,-43,799)],'P5')]

def wiring(n,seg):
    n.update(N)
    seg.extend(SEG)

def rear(floor,cushion,charcoal,silver,screen):
    frame(floor)
    cabinet(floor)
    cover(cushion)
    endpanel(charcoal,silver,screen)
    changer()
