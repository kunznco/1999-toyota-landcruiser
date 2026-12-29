"""Early MY2006 front seats. Dimensions and cable runs are approximate.

RM000001AAA000X, RM000001CDW000X, RM0000019Z7000X, RM000001A8Y000X,
EM0011U SeatL-P1 / SeatL-W (*2), PST and SH. Connector terminal
information belongs to the diagrams. No later passenger classification
equipment, memory seat logic or SRS electrical tests are inferred.
"""
from math import pi,cos,sin
import numpy as np
from lc_lib import part,mesh,loft,box,prism,tube,pipe,cut,bolt,fillet,triangulate
from lc_mat import mat,BLACK,DARK,DASH,STEEL,SATIN,RUBBER,BRASS
from lc_frame import turn,rrect
from lc_shields import outline,circle
import lc_connectors as con
G='Cabin'
A='Front seat'
TRIM=mat('Seat trim',(162,142,119),.04,.53)
TRIMD=mat('Seat control recess',(148,129,108),.03,.59)
ROCKER=mat('Seat rocker',(173,153,132),.06,.44)
STAMP=mat('Control key legend',(222,219,206),0,.59)
FRAME=mat('Seat frame plates',(84,81,75),.6,.53)
CASE=mat('Seat drive case',(156,152,142),.71,.38)
GEAR=mat('Seat drive nylon',(201,196,161),0,.51)
WHT=mat('Seat connector white',(211,209,199),0,.48)
ORG=mat('Front lift connector',(198,112,58),0,.46)
BLUE=mat('Rear lift connector',(45,82,152),0,.43)
FELT=mat('Heater substrate',(186,180,156),0,.84)
ELEM=mat('Heater conductor',(137,94,60),.23,.55)
SPRING=mat('Seat suspension springs',(59,55,50),.44,.55)
Z=np.array((0,0,1))
X=np.array((1,0,0))
MOTOR=(('slide','MSL',1349,474,730,-1,WHT,('P29','P33')),
       ('front lift','MFV',1418,439,735,-1,ORG,('P25','P30')),
       ('rear lift','MRV',1496,334,733,1,BLUE,('P27','P31')))
def at(s,x,y,z):
    return np.array((x,s*y,z),float)
def yout(s):return np.array([0,s,0])
def cube(name,o,d,mt,r=1):
    p=np.array(o)
    h=np.array(d)*.5
    box(name,p-h,p+h,mt,G,r,False,3)
def plate(name,s,ring,holes,t0,t1,mt):
    # Triangulate the two surfaces with matching through apertures.
    v,f=triangulate([ring,*holes],9)
    n=len(v)
    pts=[(x,s*t,z) for t in (t0,t1) for x,z in v]
    e=set()
    for q in f:
        for i,j in zip(q,q[1:]+q[:1]):
            if (j,i) in e:e.remove((j,i))
            else:e.add((i,j))
    mesh(name,pts,[q[::-1] for q in f]+[tuple(j+n for j in q) for q in f]+
        [(i,j,j+n,i+n) for i,j in sorted(e)],mt,G,43,recalc=True)
def switch_frame(name,x,z,w,h,s,levels,mt,r=6):
    def section(y,dx,dz):
        return [(u,y*s,v) for u,v in rrect(x-w*.5+dx,x+w*.5-dx,z-h*.5+dz,z+h*.5-dz,r,5)]
    loft(name,[section(*a) for a in levels],mt,G,sharp=43)
def snap(p,d,r=4,mt=STEEL):
    turn('screw',p,d,[(-6,.1),(-6,2.2),(0,2.2),(0,r),(.9,r),(2.6,r*.83),(3,.1)],mt,13)
    a=np.cross(d,[.45,.55,.4]);a=a/np.linalg.norm(a)
    for v in (a,np.cross(d,a)):
        tube('recess',[p+2.81*d+b*v for b in (-2.1,2.1)],.44,DARK,G,6)
def plug(code,o,d,w=16,h=13,color=WHT,length=13):
    # Origin at the harness side. Terminal wells face out along d.
    v=Z if abs(d[2])<.7 else np.array((0,1,0))
    u=np.cross(v,d)
    f=con.frame(o,u,v)
    con.collar(f,code+' body',-length,-3,w,h,1.4,color)
    con.collar(f,'lip',-4,-2,w+.9,h+.8,1.6,color)
    con.collar(f,'plug end',-2,0,w-1.7,h-1.6,1.,color)
    con.blank(f,code,w-3,h-3,0.)
    loft('latch',[[f(a,b,z) for a,b in ((-3,.41*h),(3,.41*h),(3,h*.5+k),(-3,h*.5+k))]
                   for z,k in ((-length+2,1.4),(-6,2.8),(-.5,2.4))],color,G)
def motors(s,L):
    # Nearest the front rail is the slide drive. The lift drives
    # turn their respective screws on opposite sides of the frame.
    for what,key,x,y,z,sg,color,ids in MOTOR:
        d=sg*yout(s)
        with part('Front seat '+what+' motor '+L,A,'estimated',50,
                  'within adjuster','',(0,0,-1),'Front seat cushion '+L):
            o=at(s,x,y,z)
            turn('motor shell',o,d,[(-69,.1),(-69,6.5),(-65,8),(-63,12.5),
                (-59,14),(-57,17),(7,17),(11,16),(12,15.2),(13,15.2),(14,.1)],CASE,26)
            # Rolled end pressing, commutator support, fold-over tabs.
            turn('end cap',o,d,[(9,.1),(9,16.7),(10,17.55),(13,17.5),
                (15,14),(18,14),(18,4),(29,4),(29,.1)],GEAR,20)
            for a in [-.85,.85,pi-.85,pi+.85]:
                cube('stamped tab',o+d*9+16.9*(cos(a)*X+sin(a)*Z),(4,8,3),STEEL,.6)
            for u in (-49,-47,-45,-37,-35,-34,-31,-30,-28,-26,-25):
                tube('rating plate',[o+u*d+h*X-Z*16.9 for h in (-5.7,5.7)],.46,DARK,G,6)
            cube('plug carrier',o+d*9-X*6-Z*11,(29,28,12),GEAR,1.65)
            plug(ids[0 if s>0 else 1],at(s,x+23,y+sg*9,z-12),X,20,11,color,18)
    with part('Front seat recline motor '+L,A,'estimated',40,'within adjuster','',
              (0,s,0),'Front seat cushion shield '+L):
        d=np.array([.6,0,.8]);o=at(s,1746,599,807)
        turn('recliner motor',o,d,[(-46,.1),(-46,8),(-42,15),(-40,17.5),
            (26,17.5),(28,16),(31,12),(34,5),(46,5),(46,.1)],CASE,26)
        turn('clamp',o,d,[(-31,17),(-31,18.6),(-22,18.6),(-22,17)],FRAME,20)
        plug('P28' if s>0 else 'P32',at(s,1700,599,767),-X,17,12,WHT,22)
        cube('cap',at(s,1722,599,774),(21,24,23),GEAR,3)
def feet(s,L):
    with part('Front seat adjuster '+L,A,'estimated',35,'4 floor bolts','42',
              (0,0,1),'Front seat mounting bolts '+L):
        for y in (181,566):
            # Nested U-sections, return flanges, end stops and slide screw.
            rail=[(-21,27),(-21,52),(-16,57),(-9,57),(-9,53),(-16,53),(-17,51),
                  (-17,31),(17,31),(17,51),(16,53),(9,53),(9,57),(16,57),
                  (21,52),(21,27)]
            loft('fixed rail',[[(x,s*(y+u),605+z) for u,z in rail] for x in (1323,1790)],FRAME,G)
            for k in (-1,1):
                cube('rail return',at(s,1558,y+12*k,648),(424,8,9),STEEL,1.35)
                cube('rail stiffener',at(s,1558,y+8*k,659),(437,4,20),STEEL,1.)
            cube('slider web',at(s,1558,y,670),(437,24,4.5),STEEL,.7)
            for x in (1332,1781):
                cube('end stop',at(s,x,y,647),(13,29,20),FRAME,2.4)
            # First pair of floor bolts are inclined toward the front.
            sec=[(1283,608),(1289,605),(1320,628),(1358,628),(1358,633),
                 (1319,633),(1313,631)]
            loft('front foot',[[(x,s*(y+h),z) for x,z in sec] for h in (-23,23)],STEEL,G)
            for h in (-21,21):
                sec=[(1289,612),(1317,632),(1352,632),(1324,642),(1316,642),(1307,636)]
                loft('foot rib',[[(x,s*(y+u),z) for x,z in sec] for u in (h-2,h+2)],STEEL,G)
            sec=[(1757,628),(1774,628),(1792,605),(1838,605),(1838,610),
                 (1796,610),(1777,633),(1757,633)]
            loft('rear foot',[[(x,s*(y+h),z) for x,z in sec] for h in (-24,24)],STEEL,G)
            for h in (-21,21):
                loft('rib',[[(x,s*(y+u),z) for x,z in ((1771,628),(1791,609),(1832,608),
                      (1829,616),(1796,625),(1781,636))] for u in (h-2,h+2)],STEEL,G)
            for x,z,d in ((1300,620,np.array([-.6,0,.8])),(1816,610,Z)):
                turn('seat land',at(s,x,y,z),d,[(-2,6),(-2,15),(1.8,15),(1.8,6)],FRAME,25)
    with part('Front seat mounting bolts '+L,A,'estimated',28,'4 bolts','42',
              (-.35,0,.95),'Front seat track covers '+L):
        for y in (181,566):
            for x,z,d in ((1300,620,np.array([-.6,0,.8])),(1816,610,Z)):
                o=at(s,x,y,z)
                turn('washer',o,d,[(1.85,5),(1.85,13),(4.8,13),(4.8,5)],STEEL,20)
                turn('floor bolt',o,d,[(-4,.1),(-4,4.95),(5,4.95),(5,9.75),
                     (11.6,9.75),(12.3,9),(12.3,.1)],SATIN,6)
def power_train(s,L):
    motors(s,L)
    with part('Front seat power drive '+L,A,'estimated',52,'sector gears and cross shafts','',
              (0,0,-1),'Front seat cushion '+L):
        for key,_,x,y,z,sg,color,_ in MOTOR:
            d=sg*yout(s)
            o=at(s,x,y,z)
            for u in (-4,-48):
                turn('retaining band',o,d,[(u-3,17.15),(u-3,18.55),(u+3,18.55),(u+3,17.15)],FRAME,24)
                cube('bracket',o+d*u+20*Z,(42,6,4.2),FRAME,1)
            if key=='slide':
                a=at(s,x,0,z)
                for lo,hi in ((182,445),(544,565)):
                    turn('drive cable',a,yout(s),[(lo,.1),(lo,4.5),(hi,4.5),(hi,.1)],FRAME,14)
                    turn('jacket',a,yout(s),[(lo+8,4.4),(lo+8,6.1),
                         (hi-7,6.1),(hi-7,4.4)],RUBBER,14)
                for yy in (181,566):
                    p=at(s,x,yy,z)
                    cube('slide gearbox',p-23*Z,(36,34,71),GEAR,5)
                    for dz in (0,-50):
                        turn('bearing',p+dz*Z,yout(s),[(-18,4),(-18,12),(18,12),(18,4)],FRAME,18)
                    turn('shaft stop',p,yout(s),[(17,.1),(17,8),(22,8),(22,.1)],GEAR,16)
            else:
                yy=522 if key=='front lift' else 228
                p=at(s,x,yy,z)
                turn('reduction',o,-d,[(70,4),(70,14),(74,16.4),(90,16.4),(101,12),(114,9),(114,4)],GEAR,21)
                cube('lift gearbox',p,(41,36,36),GEAR,5)
                u=-1 if key=='front lift' else 1
                b=96 if u<0 else 198
                turn('lead screw',p,u*X,[(15,.1),(15,5),(b,5),(b,.1)],STEEL,12)
                for k in range(29,b-30,4):
                    turn('thread',p,u*X,[(k,4.9),(k+1,5.8),(k+2.4,4.9)],SATIN,10)
                # Pivot the traveler against the corresponding lift shaft.
                target=(1377,750) if u<0 else (1741,742)
                for k in (-1,1):
                    q=at(s,x+u*(b-9),yy+k*10,z)
                    center=at(s,target[0],yy+k*10,target[1])
                    tube('lift arm',[q,q+14*Z,center+16*Z,center],5.2,FRAME,G,10)
                    turn('bush',center,yout(s),[(-4,6),(-4,12),(4,12),(4,6)],STEEL,16)
                turn('travel stop',p,u*X,[(b-19,4.9),(b-19,12),(b+2,12),(b+2,4.9)],GEAR,18)
        for x in (1350,1417,1497):
            sec=[(x-17,753),(x-16,761),(x-12,765),(x+16,765),
                 (x+17,752),(x+14,752),(x+14,762),(x-14,762),(x-15,753)]
            loft('motor support',[[at(s,a,y,z) for a,z in sec] for y in (189,557)],FRAME,G)
        # Wiring retainers. A non-memory seat is illustrated.
        for x,y,z,d,r in ((1441,225,688,at(s,1,-.1,.14),7),(1541,476,715,yout(s),6.7),(1633,459,709,X,6)):
            cube('retainer land',at(s,x,y,z+r+3),(15,13,4),con.TAPE,1.)
            turn('cable clip',at(s,x,y,z),d,[(-5,r),(-5,r+2.1),(5,r+2.1),(5,r)],FRAME,16)
        # Folded tabs from the transverse motor carriers and lift plate.
        for y,sec in ((225,[(1434,758),(1434,710),(1440,700),(1447,700),
                           (1447,698.5),(1439,698.5),(1432.5,710),(1432.5,758)]),
                     (476,[(1513,758),(1514,751),(1534,726),(1548,726),
                           (1548,724.5),(1533,724.5),(1512.5,751),(1511.5,758)])):
            loft('retainer tab',[[at(s,x,yy,z) for x,z in sec] for yy in (y-5,y+5)],FRAME,G)
        sec=[(453,718),(465,718),(480,729),(552,729),
             (552,730.5),(479.5,730.5),(464.5,719.5),(453,719.5)]
        loft('retainer tab',[[at(s,x,y,z) for y,z in sec] for x in (1628,1638)],FRAME,G)
        for yy in (181,566):
            y=yy*s
            turn('jack screw',(1328,y,679),X,[(0,.1),(0,5),(449,5),(449,.1)],STEEL,14)
            for x in range(1378,1752,6):
                turn('thread',(x,y,679),X,[(0,4.9),(1.8,5.67),(4,4.9)],STEEL,9)
            for x in (1384,1720):
                cube('nut block',(x,y,679),(31,24,23),FRAME,3)
                pipe('link',[(x,y,683),(x+10,y,706),(x+33,y,732)],10,FRAME,G,10)
                for a,h in ((x,685),(x+33,732)):
                    turn('pin',(a,y,h),yout(s),[(-17,.1),(-17,8),(17,8),(17,.1)],STEEL,14)
            for k in (-1,1):
                sec=[(1343,749),(1355,720),(1409,711),(1614,704),(1710,707),(1770,720),
                     (1795,771),(1820,883),(1811,910),(1782,910),(1722,775),(1490,759),(1380,760)]
                plate('lift plate',s,outline(sec,4,8),
                   [circle(1417,732,9),circle(1753,732,9),circle(1795,882,14),
                    outline([(1500,721),(1588,717),(1631,728),(1601,743),(1497,743)],6,6)],
                    yy+k*12-2.2,yy+k*12+2.2,FRAME)
                for x in (1424,1731):
                    snap(at(s,x,yy+14*k,747),k*yout(s),4.8)
            for x,h in ((1377,750),(1741,742),(1795,882)):
                turn('bearing',at(s,x,yy,h),yout(s),[(-19,6),(-19,16),(19,16),(19,6)],GEAR,23)
            for x,h in ((1766,846),(1798,899)):
                bolt(at(s,x,yy+15,h),10,'y',s,G,STEEL)
        # Solid synchronizing tube across each side, two rotation axes.
        for x,z,r in ((1377,750,6.5),(1741,742,9),(1795,882,10)):
            turn('cross shaft',at(s,x,373.5,z),yout(s),[(-207,r-2.5),(-207,r),(207,r),(207,r-2.5)],STEEL,22)
        turn('sector drive',at(s,1795,592,882),yout(s),[(-8,10),(-8,37),(-2,40),
             (7,39),(10,31),(11,21),(11,10)],FRAME,36)
        for j in range(24):
            a=j*pi/12
            turn('drive tooth',at(s,1795+39*cos(a),590,882+39*sin(a)),yout(s),
                 [(-2,.1),(-2,3.2),(9,3.2),(9,.1)],STEEL,7)
def controls(s,L):
    # One molded outboard shield with a dished opening for the two
    # power caps. The lumbar rocker is immediately behind the opening.
    def bezel(x,z,w,h,r):
        return np.array(rrect(x-w*.5,x+w*.5,z-h*.5,z+h*.5,r,6))
    d=yout(s)
    with part('Front seat cushion shield '+L,A,'estimated',28,'4 screws','',
              tuple(d),'Power seat switch knobs '+L+'; Front seat back board '+L):
        shape=outline([(1309,744),(1314,799),(1320,811),(1347,815),(1433,818),
            (1558,821),(1656,828),(1708,844),(1748,876),(1784,916),(1809,935),
            (1833,935),(1853,921),(1869,887),(1868,832),(1843,783),(1821,754),
            (1789,723),(1742,709),(1560,699),(1351,696),(1328,701)],16,6)
        window=bezel(1484,767,172,68,17)
        lumbar=bezel(1617,770,42,25,6)
        plate('outer shield',s,shape,[window,lumbar],633.1,636.1,TRIM)
        # Upholstery-side edge returns and radiused outer rolled edge.
        center=np.array([1565,774])
        rings=[]
        for y,scale in ((615,.997),(629,1),(633,1),(636,.994),
                        (633.5,.989),(628,.989),(615,.987)):
            rings.append([(x,s*y,z) for x,z in center+(shape-center)*scale])
        loft('rolled perimeter',rings,TRIM,G,caps=False)
        well=bezel(1484,767,161,58,14.5)
        recess=[]
        for y,k in ((636.2,0),(635,.23),(631,.6),(627,.95),(626,1)):
            recess.append([(x,s*y,z) for x,z in (1-k)*window+k*well])
        loft('finger well',recess,TRIM,G,caps=False)
        plate('sunken pad',s,well,[bezel(1458,766,63,16,5),bezel(1531,766,15,28,5)],623.5,626.1,TRIMD)
        for x,z in ((1354,699),(1471,699),(1678,704)):
            cube('fastener land',at(s,x,618,z+5),(19,23,12),TRIM,3)
            snap(at(s,x,617,z),-Z,4.6,FRAME)
        snap(at(s,1854,636.1,840),d,4.5,TRIMD)
        # Trim around the recliner and an attachment to the seat pan.
        cube('attachment',at(s,1760,606,734),(43,34,12),FRAME,2)
    with part('Power seat switch '+L,A,'estimated',26,'3 screws','',
              tuple(-d),'Front seat cushion shield '+L):
        cube('switch base',at(s,1487,612,766),(133,20,44),DARK,3)
        for x,z,w,h in ((1458,766,62,15),(1531,766,14,26)):
            cube('actuator',at(s,x,625,z),(w,9,h),FRAME,2)
        for x,z in ((1424,751),(1470,792),(1550,752)):
            turn('tab',at(s,x,608,z),d,[(0,2.6),(0,7),(7,7),(7,2.6)],BLACK,16)
            snap(at(s,x,608,z),-d,4.2)
        plug('P23' if s>0 else 'P24',at(s,1487,594,769),-d,34,16,WHT,10)
    def icon(x,z,y,coords,r=.6):
        tube('legend',[at(s,x+u,y,z+w) for u,w in coords],r,STAMP,G,7)
    with part('Power seat switch knobs '+L,A,'estimated',26,'two push-fit knobs','',
              tuple(d),'Front seat back board '+L):
        switch_frame('slide and tilt',1458,766,80,23,s,[(628,1,1),(632,0,0),
            (642,.8,.8),(644,2,2),(645,4,4)],ROCKER,6.2)
        switch_frame('recline',1531,766,22,36,s,[(628,1,1),(634,0,0),(642,.7,.7),
            (644,2.3,2),(645,3.6,3.5)],ROCKER,6.1)
        for xx in (-27,27):
            icon(1458+xx,766,645.2,[(0,-4),(0,4)])
            for sig in [-1,1]:
                icon(1458+xx,766,645.2,[(-1.3,sig*2.4),(0,sig*4),(1.3,sig*2.4)],.42)
        for x,z in ((1458,767),(1531,766)):
            icon(x,z,645.3,[(-5,-1.6),(1.4,-1.6),(4,4.6)],1.12)
        for k in [-1,1]:
            icon(1458,766,645.3,[(1*k,-3.2),(5*k,-3.2),(4*k,-2.15)],.46)
            icon(1531,766,645.3,[(k*4.7,2.9),(k*7,2.9),(k*6.1,4)],.41)
    with part('Lumbar support switch '+L,A,'estimated',26,'2 screws','',
              tuple(-d),'Front seat cushion shield '+L):
        cube('rocker case',at(s,1617,624,770),(44,18,26),DARK,3)
        switch_frame('bezel',1617,770,41,24,s,[(631,0,0),(636,0,0),(637,1,1)],BLACK,5)
        switch_frame('lumbar rocker',1617,770,38,21,s,[(636,0,0),(639,.5,.5),(640,2,2)],ROCKER,5)
        for k in (-1,1):
            turn('thumb pad',at(s,1617+11*k,639.6,770),d,[(0,.1),(0,5.5),(.35,5.7),(.45,.1)],TRIMD,18)
            turn('ear',at(s,1617+25*k,617,770),d,[(0,2.5),(0,6),(4,6),(4,2.5)],DARK,16)
            snap(at(s,1617+25*k,617,770),-d)
        icon(1617,770,640.3,[(-3.9,-2.3),(1.2,-2.3),(3.3,4)],.95)
        plug('L3' if s>0 else 'L4',at(s,1617,599,770),-d,18,15,BLACK,17)
def heater_switch_openings():
    for y in (-74,-45):
        p=rrect(1332.2,1373.8,y-9.1,y+9.1,3,4)
        cut(loft('heater switch cut',[[(a,b,z) for a,b in p] for z in (834,920)],BLACK,G))
def heater_switch(s,L,top,zc):
    import lc_controls as ctl
    y=-45 if s>0 else -74
    x=1353
    def key(title,u,r,h,a,b,c):
        top(title,[(u-r,y-h),(u+r,y-h),(u+r,y+h),(u-r,y+h)],a,b,c,2.7,.56)
    with part('Seat heater switch '+L,'Instrument panel','estimated',32,
              'console clips','',(0,0,-1),'Front console panel'):
        cube('housing',(x,y,869),(40,17,41),DARK,2)
        plug('S3' if s>0 else 'S4',np.array([x,y,831]),-Z,21,15,con.LOCK,19)
        for k in [-1,1]:
            cube('spring tongue',(x+18*k,y,869),(4,10,19),BLACK,1.7)
            turn('pin',(x,y,871),(0,k,0),[(8,.1),(8,3.5),(9.3,3.5),(9.3,.1)],STEEL,12)
        key('rim',x,22,10.6,10.42,13.9,BLACK)
        for u,text in ((x-13,'HI'),(x+13,'LO')):
            key('rocker',u,6.3,8.2,13.8,16.4,ctl.PRINT)
            ctl.top_label(text,u,y,zc(u)+16.7,3.9,10)
        key('seat symbol',x,6,8.1,13.85,14.4,DARK)
        def sym(points,r=.28):
            tube('heater legend',[(x+a,y+b,zc(x+a)+14.62) for a,b in points],r,ctl.INK,G,6)
        sym([(-4,-2),(3,1),(3,7.1)],.46)
        for d in (2,3.6,5.2):
            sym([(q,d+.38*sin(q*1.5)) for q in np.linspace(-1.6,3.9,10)],.22)
        ctl.top_label(L,x+.3,y-4.9,zc(x)+14.75,3.5,4.2)
def pan(s,L):
    # The sprung cushion pan above the three transverse drives leaves
    # space for the heater case on the LH side. Seat foam is one piece
    # in the model. Its stamped supports can be inspected separately.
    with part('Front seat cushion frame '+L,A,'estimated',40,'4 mounting bolts','21',
              (0,0,1),'Front seat cushion '+L):
        for yy in (188,559):
            ring=[(1300,811),(1300,780),(1334,760),(1434,756),(1616,756),
                  (1716,749),(1763,759),(1782,806),(1763,809),(1736,785),
                  (1694,778),(1620,785),(1380,780),(1336,791),(1324,811)]
            plate('pan side',s,outline(ring,6,8),[],yy-2.8,yy+2.8,FRAME)
            for x in (1344,1723):
                cube('fixing ear',at(s,x,yy,757),(29,39,5),FRAME,2)
                if x==1344:bolt(at(s,x,yy,754),8,'z',-1,G,SATIN)
                else:bolt(at(s,x,yy+4,764),8,'y',s,G,SATIN)
            tube('rolled lip',[at(s,x,yy,z) for x,z in ring[:8]],3.3,STEEL,G,12)
        for x,h in ((1350,779),(1738,776)):
            turn('cross member',at(s,x,374,h),yout(s),[(-188,5),(-188,9),(188,9),(188,5)],FRAME,18)
        for yy in (249,331,416,498):
            spring=[]
            for i in range(169):
                t=i/168
                x=1350+388*t+4.8*sin(32*pi*t)
                z=779-3*t+5*sin(pi*t)
                spring.append(at(s,x,yy+23*sin(16*pi*t),z))
            tube('sinuous spring',spring,1.8,SPRING,G,8,transport=True)
            for x,z in ((1350,779),(1738,776)):
                turn('saddle',at(s,x,yy,z),yout(s),[(-10,8.5),(-10,10.7),(10,10.7),(10,8.5)],GEAR,13)
        loft('front apron',[[at(s,x,y,z) for x,z in ((1296,804),(1307,778),
            (1348,771),(1356,773),(1308,781),(1298,805))] for y in (188,559)],FRAME,G)
        for j in range(5):
            y=212+70*j
            tube('pressing',[at(s,x,y,z) for x,z in ((1297,798),(1306,781),(1345,773))],3.3,FRAME,G,8)
    with part('Front seat inner shields '+L,A,'estimated',37,'inner, No.1 and rail protector',
              '',tuple(-yout(s)),'Front seat inner belt '+L):
        for path,a,b in [([(1320,716),(1327,800),(1430,803),(1561,804),(1689,817),
                      (1686,776),(1600,741),(1543,721)],143,153),
                    ([(1311,691),(1330,678),(1698,678),(1706,701),(1553,705),(1538,722),(1322,721)],154,163),
                    ([(1691,807),(1707,777),(1765,773),(1800,822),(1831,903),
                      (1820,930),(1791,941),(1771,913),(1752,857),(1737,839)],140,149)]:
            sec=outline(path,9,6)
            if a==140:
                plate('inside cover',s,sec,[circle(1726,788,15)],a,b,TRIM)
            else:prism('inside cover',sec,*sorted((s*a,s*b)),TRIM,G,1.5)
        for x,y,z in ((1341,143,751),(1632,143,774),(1668,143,792),(1787,140,860),(1436,154,692)):
            snap(at(s,x,y,z),-yout(s),4.2,TRIMD)
def buckle_bracket(s):
    # The front buckles switch B5/B6 runs to the seat harness. The bolt
    # secures the steel end, not the cover or the plastic latch shell.
    d=-yout(s)
    p=at(s,1726,142,788)
    shape=outline([(1704,852),(1708,789),(1718,773),(1739,777),
                   (1741,795),(1725,846)],8,5)
    plate('buckle stalk',s,shape,[circle(1726,788,6)],132,137,FRAME)
    turn('anchor washer',p,d,[(0,5.4),(0,14),(6,14),(6,5.4)],STEEL,24)
    turn('anchor bolt',p,d,[(-27,.1),(-27,5.1),(10,5.1),(10,12),(12,12),(12,.1)],STEEL,20)
    turn('bolt head',p,d,[(11,.1),(11,9.5),(18,9.5),(18,.1)],SATIN,6)
    tube('reinforced sleeve',[at(s,1713,133,865),at(s,1720,134,835),
         at(s,1723,134,819)],11,BLACK,G,12,False,(1.26,.94))
    cube('bolt collar',at(s,1726,158,788),(33,28,30),FRAME,3.2)
    tube('switch pair',[at(s,x,y,z) for x,y,z in
        ((1702,143,900),(1716,146,845),(1718,145,814),(1712,133,779),
         (1706,138,752),(1706,156,691),(1690,213,701),(1684,233,706),
         (1664,254,706))],2.4,BLACK,G,9,transport=True)
    turn('wire clamp',at(s,1708,138,752),Z,[(-5,2.6),(-5,5),(6,5),(6,2.6)],FRAME,12)
    plug('B5' if s==1 else 'B6',at(s,1642,254,706),-X,20,12,
         WHT if s==1 else con.SHELL,23)
def reminder_pad():
    # SBW sheet 2, *6 (before January 2006). Only the two-wire
    # warning switch S8 is depicted. Patch layout is schematic.
    with part('Passenger seat belt reminder sensor',A,'estimated',52,
              'in passenger cushion','',(0,0,1),'Front seat cushion R'):
        for y in (-329,-422):
            cube('sensing zone',(1530,y,836),(176,83,1.5),FRAME,.5)
            for x in (1459,1484,1509,1534,1559,1584):
                cube('contact pad',(x,y,837.2),(16,72,.65),CASE,.22)
        cube('bridge',(1510,-375,836),(46,23,1.46),FRAME,.6)
        tube('mat lead',[(1512,-330,835),(1515,-307,823),(1522,-291,790),
            (1542,-290,765),(1564,-290,745)],2.75,BLACK,G,10,transport=True)
        plug('S8',at(1,1582,-290,745),X,16,11,WHT,19)
def back_point(s,y,z,offset):
    return at(s,1743+.36*(z-885)+offset,y,z)
def heaters(s,L):
    # Simplified mats and retaining tabs. The cutouts and element
    # traces identify separate pads, not wire patterns for repair.
    for back in (False,True):
        name='Front seatback heater' if back else 'Front seat heater mat'
        with part(name+' '+L,A,'estimated',53,'fixed to cover','',(-1,0,0) if back else (0,0,1),
                  ('Front seat back ' if back else 'Front seat cushion ')+L):
            y0,y1=230,517
            def point(t,y,d):
                if back:
                    return back_point(s,y,942+t*424,9+6.5*cos(1.6*t*pi)-d)
                return at(s,1321+435*t,y,858+10*sin(pi*t)-11*t+d)
            for u,v in ((.016,.35),(.41,.64),(.70,.978)):
                path=np.linspace(u,v,12)
                loft('heater mat',[[point(t,y,z) for y,z in
                     ((y0,-1.2),(y1,-1.2),(y1,1.2),(y0,1.2))] for t in path],FELT,G)
                spiral=[]
                for i,t in enumerate(np.linspace(u+.023,v-.025,6)):
                    spiral.extend(point(t,y,1.35) for y in ((y0+26,y1-26) if i%2 else (y1-26,y0+26)))
                tube('heater winding',spiral,1.2,ELEM,G,8,transport=True)
                for y in (y0+17,y1-14):
                    for t in (u+.03,v-.03):
                        turn('tack',point(t,y,.4),-X if back else Z,
                             [(0,.1),(0,4),(2.2,4),(2.2,.1)],GEAR,12)
            for y in (y0+7,y1-6):
                loft('connecting strip',[[point(t,y+dy,z) for dy,z in
                     ((-6,-.85),(6,-.85),(6,.85),(-6,.85))] for t in np.linspace(.02,.976,17)],FELT,G)
            turn('thermal switch',point(.77,486,1.6),-X if back else Z,
                 [(0,.1),(0,9),(3,9),(3.9,7),(4,.1)],DARK,18)
            if back:
                pipe('heater lead',[point(.045,398,-1),at(s,1772,398,919),at(s,1774,408,849),
                       at(s,1778,430,802),at(s,1766,439,771),at(s,1758,439,759),
                       at(s,1721,439,759)],3.2,BLACK,G,9)
                plug('S9' if s>0 else 'S10',at(s,1708,439,759),-X,19,12,WHT,15)
            else:
                pipe('mat lead',[point(.95,289,0),at(s,1724,294,828),at(s,1708,290,788),
                     at(s,1705,290,767),at(s,1682,314,755)],3.6,BLACK,G,9)
                plug('S15' if s>0 else 'S16',at(s,1668,314,755),-X,21,14,WHT,16)
def backframe(s,L):
    with part('Front seatback frame '+L,A,'estimated',45,'recliner brackets','',
              (1,0,0),'Front seat back '+L):
        for y in (195,522):
            d=yout(s)
            path=[(1797,849),(1827,885),(1828,920),(2005,1416),
                  (1984,1426),(1954,1395),(1771,907),(1764,870)]
            plate('upright',s,outline(path,10,12),[circle(1795,882,12)],y-3,y+3,FRAME)
            pipe('rim tube',[back_point(s,y,z,58) for z in (913,1185,1414)],8.6,FRAME,G,13)
        rail=[back_point(s,y,z,53) for y,z in ((196,1333),(196,1395),(212,1427),
              (250,1438),(450,1438),(498,1427),(522,1395),(522,1333))]
        pipe('top hoop',rail,9.8,STEEL,G,16)
        for j in (-1,1):
            a=back_point(s,373.5+58*j,1413,49)
            turn('headrest guide tube',a,(.36,0,1),[(-45,7),(-45,13),(31,13),(31,7)],FRAME,16)
        for z in (943,1294):
            turn('crossbar',back_point(s,358,z,60),yout(s),
                 [(-164,7),(-164,11),(164,11),(164,7)],FRAME,19)
        for y in (239,302,364,427,490):
            q=[]
            for i in range(129):
                t=i/128
                q.append(back_point(s,y+21*sin(14*pi*t),943+351*t,60))
            tube('back spring',q,1.7,SPRING,G,7,transport=True)
    with part('Front seat lumbar adjuster '+L,A,'estimated',55,'motor, linkage and spacer','',
              (1,0,0),'Front seat back '+L):
        q=back_point(s,550,1267,70)
        turn('lumbar motor',q,(.36,0,1),[(-42,.1),(-42,13),(-40,17),(34,17),
              (39,13),(42,11),(42,.1)],CASE,22)
        turn('gearbox',q-43*Z-16*X,yout(s),[(-20,.1),(-20,24),(7,24),(10,21),
              (10,9),(16,8),(16,.1)],GEAR,26)
        plug('P26' if s>0 else 'P34',back_point(s,550,1194,83),-Z,18,13,WHT,21)
        for yy in (208,510):
            o=back_point(s,yy,1177,44)
            turn('pivot',o,yout(s),[(-15,4),(-15,13),(18,13),(18,4)],GEAR,18)
            turn('spacer',o,yout(s),[(8,3.6),(8,10),(16,10),(16,3.6)],WHT,16)
            bolt(o+17*yout(s),6,'y',s,G,STEEL)
        pipe('bow',[back_point(s,y,z,ofs) for y,z,ofs in ((207,1180,44),(234,1178,23),
              (266,1146,25),(320,1141,25),(430,1141,25),(466,1156,25),(490,1179,34),
              (522,1184,43),(530,1226,55))],5.7,STEEL,G,12)
        loft('lumbar paddle',[[back_point(s,y,z,offset+q) for z,q in
                ((1084,5),(1079,0),(1098,-5),(1147,-2),(1150,1),(1146,4),(1100,1))]
                for y,offset in ((252,32),(283,29),(352,28),(427,29),(474,32))],GEAR,G)
        for y in (264,284,440,460):
            tube('rib',[back_point(s,y,z,b) for z,b in ((1086,32),(1099,29),(1149,34))],
                 2.2,GEAR,G,7)
# Positions are in the installed body frame. The mechanical harness
# centerlines are also the paths used by the interactive circuit tracer.
def wiring(N,SEG):
    N.update(JC6=(932,413,1059),JC18=(1127,75,826),JC20=(1127,-59,826),
             RHE=(1033,611,1019),SHTL=(1353,-45,831),SHTR=(1353,-74,831))
    SEG.extend([('Instrument panel integration wire',4.2,'J5',[(954,446,1058),(949,425,1058)],'JC6'),
        # IF2-8 to R6-3 shares the knee-panel breakout with T27.
        ('Dash wire',3.25,'IPC',[(1008,605,1018),(1017,611,1019)],'RHE'),
        ('Instrument panel integration wire',4,'HS',[(1150,61,834)],'JC18'),
        ('Instrument panel integration wire',4.5,'HS',[(1149,3,834),(1148,-45,826)],'JC20')])
    N['SHTB']=(1326,-95,810)
    SEG.extend([('Instrument panel integration wire',4.1,'JC20',
                [(1140,-86,817),(1171,-102,810),(1283,-102,809)],'SHTB'),
       ('Instrument panel integration wire',2.9,'SHTB',[(1330,-59,808),
        (1353,-45,808)],'SHTL'),
       ('Instrument panel integration wire',2.9,'SHTB',[(1349,-93,807),
        (1353,-74,811)],'SHTR')])
    for s,L,front,rear in ((1,'L','BM','BN1'),(-1,'R','BO','Ba1')):
        def loc(p):
            x,y,z=p
            return (x,s*y,z)
        def key(n):return n if n in (front+'2',front+'3',rear) else n+L
        def add(a,b,r,path,tail=False):
            SEG.append((('Seat No.2 wire ' if tail else 'Front seat wire ')+L,
                        r,key(a),list(map(loc,path)),key(b)))
        pts={'SCT':(1487,594,769),'LUS':(1617,599,770),'SHB':(1708,439,759),
             'SHC':(1668,314,755),'MRC':(1700,599,767),
             'LUM':tuple(back_point(1,550,1194,83)),
             'SHP':(1461,223,691),'SJT':(1544,253,707),
             'SMT':(1543,444,710),'SWT':(1543,531,731),
             'SBT':(1656,459,709)}
        pts.update({name:(x+23,y+sg*9,z-12) for _,name,x,y,z,sg,*_ in MOTOR})
        for name,p in pts.items():
            assert key(name) not in N,key(name)
            N[key(name)]=loc(p)
        N[rear]=loc((1752,471,702))
        add(front+'3','SHP',4.6,[(1422,227,686)])
        add(front+'2','SHP',3.3,[(1420,227,658),(1447,223,672)])
        add('SHP','SJT',5.8,[(1496,223,699),(1521,226,706)])
        add('SJT','SMT',5.1,[(1544,273,706),(1545,326,706),(1544,420,710)])
        add('SMT','SWT',4.8,[(1541,470,715),(1541,485,715),(1541,503,716)])
        # Fan the three branches through the stamped lift-plate window,
        # below the pan flange. Leave a flexible bend under each switch.
        add('SWT','SCT',4.,[(1521,551,732),(1521,580,732),(1518,589,734),
            (1497,591,741),(1487,586,751),(1487,586,765),(1487,588,769)])
        add('SWT','LUS',3.,[(1549,550,731),(1549,579,731),(1557,592,745),
            (1600,592,752),(1617,591,761),(1617,592,770)])
        add('SWT','MRC',3.6,[(1577,549,730),(1577,580,730),(1594,590,730),
            (1648,603,737),(1676,599,767)])
        add('SMT','SBT',4.3,[(1580,455,707),(1608,459,709)])
        add('SBT',rear,3.6,[(1689,451,713),(1726,448,715),(1771,448,709),
            (1790,458,703),(1785,471,702),(1770,471,702)])
        add(rear,'LUM',3.2,[(1718,471,702),(1714,511,708),(1744,516,717),
            (1765,513,740),(1784,510,783),(1819,503,850),(1833,504,910),
            (1869,504,1010),(1905,504,1110),(1917,510,1142),(1927,532,1170),
            (1932,542,1183),(1937,550,1189)],True)
        add('SBT','SHB',3.3,[(1656,440,712),(1668,426,733),(1688,439,759)])
        add('SJT','SHC',3.45,[(1576,258,716),(1602,270,733),(1620,288,749),(1644,314,755)])
        # The reminder circuit uses B5/B6. The airbag lead is a
        # separate floor plug, never routed through a heater terminal.
        N['BSW'+L]=loc((1642,254,706))
        add('SJT','BSW',2.6,[(1553,235,706),(1624,244,704)])
        if s>0:
            N['SPSL']=(1554,541,688)
            add('SWT','SPS',2.5,[(1534,538,710),(1540,545,690)])
        else:
            N['S8R']=(1582,-290,745)
            add('BSW','S8',2.3,[(1624,278,710),(1603,290,742)])
        N['SQB'+L]=loc((1722,227,699))
        SEG.append(('Floor No.1 wire' if s>0 else 'Floor No.2 wire',3.,
           'STM' if s>0 else 'STO',list(map(loc,[(1357,217,641),(1376,209,667),
            (1401,209,679),(1453,218,666),(1526,220,660),(1643,214,671),
            (1665,214,675),(1688,227,697)])),'SQB'+L))
        add('SJT','MRV',2.8,[(1534,292,708),(1534,331,721),(1532,343,721)])
        add('SMT','MFV',2.8,[(1508,431,711),(1478,430,722)])
        add('SMT','MSL',2.8,[(1530,467,708),(1473,485,711),(1401,469,714)])
def terminations(n,N):
    # J18 to 21 share two steel clips. The shorting caps and wire
    # ends are individually selectable with the other dash joints.
    if n=='Instrument panel integration wire':
        for code in ('JC18','JC20'):
            p=np.array(N[code])
            cube('junction bracket',p-28*X,(7,38,23),FRAME,2)
    if n.startswith(('Front seat wire ','Seat No.2 wire ')):
        for key in ('SJT','SWT','SBT') if n.startswith('Front') else ('LUM',):
            p=np.array(N[key+n[-1]])
            s=1 if n[-1]=='L' else -1
            d=yout(s) if key in ('SJT','SWT') else X
            if key=='LUM':
                p=back_point(s,504,1060,81)
                d=np.array([.36,0,1.])
            turn('tape',p,d,[(-4,.1),(-4,5.7),(4,5.7),(4,.1)],con.TAPE,10)
def dimmer():
    cube('dimmer body',(1065,611,1019),(21,14,17),DARK,2)
    plug('R6',np.array([1033,611,1019]),-X,21,15,WHT,22)
