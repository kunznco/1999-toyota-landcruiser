"""US 2006 door lock receiver, key reminder and integration leads.

EM0011U DLC, WDLC, IL, GP, F33/45 and InpaneL-G / BodyL-G, RM0010U
84U through 84V, 89U and DOH. Cavity assignments follow the diagrams.
US EPC 844894E, 844913-B, 823114G and vehicle pictures constrain the
shapes. Case, mounts, harness bends and breakout locations are estimated.
"""
import numpy as np
from lc_lib import box,curve,loft,part,tube
from lc_mat import BLACK,STEEL,SATIN,mat
from lc_frame import turn
import lc_connectors as plugs
from lc_engine_plugs import lead
from lc_power_leads import neck
from lc_controls import label

G='Wiring'
PANEL='Instrument panel integration wire'
X,Y,Z=np.eye(3)
RX=mat('Door receiver molding',(158,30,46),0,.42)
RIM=mat('Door receiver rim',(119,23,33),0,.48)
MARK=mat('Door receiver relief',(195,65,75),0,.47)
IVORY=mat('Lock connector nylon',(222,218,204),0,.42)
PLATE=mat('Receiver stamped steel',(177,175,166),.57,.43)

def unit(v):
    return np.array(v,float)/np.linalg.norm(v)

# D27 stands behind the left quarter trim. The bottom of the module
# points down and rearward toward the foot of its pressed steel stay.
UP=unit((-.43,-.21,.879))
WIDE=unit(np.cross(UP,(-.14,-.98,-.17)))
FACE=np.cross(WIDE,UP)
BODY=np.array((3596.,763.,1356.))
PN=BODY-45*UP+2*FACE
# The U1 warning switch slides into the lock. Its white inline connector
# sits at the loose end of the short lead, away from the key ring.
KEY=np.array((994.,256.,1047.))
KN=unit((-25.,22.,-18.))
KU=unit(np.cross(Z,KN))
KV=np.cross(KN,KU)

# code: center, horizontal, vertical, face width and height, lead length
PORTS={'U1':(KEY,KU,KV,12.,9.5,20.),
       'D27':(PN,WIDE,FACE,20.,11.,23.)}
COLORS={'U1':{1:'W-B',2:'R-B'},
        'D27':{1:'W-B',2:'L',3:'V',5:'L-Y'}}
PILLAR='Pillar No.1 wire'
SEG=[(PILLAR,5,'D27tap',[(3569,727,1346),(3573,699,1389)],'Pup'),
     (PILLAR,2.85,'D27tap',[(3569,747,1273),(3590,761,1263),
             (3615,776,1266),(3631,778,1276),(3630,778,1285)],'D27'),
     ('Dash wire',2.25,'KSW',[],'U1')]

def wiring(n,segments):
    n.update(U1=tuple(KEY),D27=tuple(PN),D27tap=(3554,731,1278))
    n.update(IP_NODES)
    segments.extend(SEG)

def gate(code):
    c,u,v,w,h,length=PORTS[code]
    f=plugs.frame(c,u,v)
    plugs.collar(f,code+' receptacle',-11,-.15,w,h,1.6,IVORY)
    plugs.collar(f,'housing lip',-2.8,-.15,w+.64,h+.64,1.5,plugs.SHELL)
    plugs.collar(f,'mating ledge',-.16,-.05,w-.9,h-.9,1.4,plugs.LOCK)
    # Short anti-rotation rib and lock tab
    for s in (-1,1):
        loft('keyway',[[f(s*(w*.5+x),y,z)for x,y in
              ((-.75,-1.6),(.7,-1.6),(.7,.25),(-.75,.25))]
              for z in (-9.4,-1.55)],IVORY,G)
    loft('catch',[[f(x,h*.5+y,z)for x,y in
          ((-2.1,-.48),(2.1,-.48),(2.1,a),(-2.1,a))]
          for z,a in ((-8,.5),(-4,1.55),(-2,1.7))],IVORY,G)

def plug(code):
    c,u,v,w,h,length=PORTS[code]
    f=plugs.frame(c,u,v)
    tail=f(0,0,length)
    plugs.collar(f,code+' harness plug',.08,8.8,w-.34,h-.3,1.35,IVORY)
    plugs.collar(f,'secondary lock',8.3,10,w-1.2,h-1.3,.8,plugs.SHELL)
    loft('release tab',[[f(x,h*.5+y,z)for x,y in
          ((-2.2,a),(2.2,a),(2.2,a+1),(-2.2,a+1))]
          for z,a in ((.2,-.45),(3,.45),(8,1.15),(10,1.25))],IVORY,G)
    width,height=w-2.2,h-2.6
    plugs.blank(f,code,width,height,10.)
    pts,pitch=plugs.centers(code,width,height)
    for item,(x,y) in zip(plugs.CAV[code][0][2],pts):
        k=item[0]
        if k not in COLORS[code]:continue
        path=curve([f(x,y,10.1),f(x,y,14),f(.8*x,.8*y,16.2),tail+.22*(x*u+y*v)],2)
        lead(code+' terminal '+str(k),path,COLORS[code][k],v,min(.78,pitch*.26))
    return tail,np.cross(u,v)

def branch(a,b,q,r):
    if b in METERS:return meter_plug(b,q,r)
    if a in QMAP:return panel_end(a,np.asarray(q),r)
    if b in QMAP:return panel_end(b,np.asarray(q[::-1]),r)
    if b not in PORTS:return False
    t,n=plug(b)
    p=np.asarray(q[::-1],float)
    k=np.flatnonzero((p-t)@n>1)[0]
    route=np.vstack((t,p[k:]))
    neck(route,r)
    tube(b+' taped breakout',route,r,plugs.TAPE,G,10,transport=True)
    return True

def key_mount():
    """Slide tracks on top of the steering lock casting."""
    tube('warning switch clip seat',[(1016,256,1023),(1016,256,1028)],2.82,SATIN,G,14)
    box('warning switch base',(1025,251,1025.6),(1048,265,1029),SATIN,G,.5)
    for y in (250.5,264.25):
        box('warning switch tab',(1025,y,1027.8),(1048,y+1.25,1032.2),SATIN,G,.35)

def key_switch():
    with part('Unlock warning switch','Steering','estimated',25,
              'slide in guide','',(-1,0,0),'Steering column cover; Upper steering column cover'):
        box('warning switch',(1024,252,1029.1),(1049.5,264,1036.25),BLACK,G,1)
        box('warning switch cover',(1025,252.5,1035.8),(1048,263.5,1037.2),plugs.INS,G,.52)
        box('plunger stop',(1047,253,1032.2),(1052,263,1036.3),IVORY,G,.6)
        box('plunger',(1050,254,1030.2),(1053,262,1034.1),IVORY,G,.4)
        # Two switch-side leads inside one sleeve. Only the harness side
        # has verified tracer assignments.
        gate('U1')
        f=plugs.frame(KEY,KU,KV)
        for s in (-1,1):
            tube('switch lead',[f(2*s,0,-10.8),f(2*s,0,-14),f(.98*s,0,-17)],
                 1.01,BLACK,G,9,transport=True)
        wire=curve([f(0,0,-16),f(0,0,-21),(1006,233,1056),
                    (1009,232,1045),(1012,241,1033),(1016,256,1033)],4)
        tube('switch sleeve',wire,2.24,plugs.TAPE,G,10,transport=True)
        tube('lead clip',[wire[-1]-.4*X,wire[-1]+2*X],3.09,plugs.LOCK,G,14)
        tube('locator',[(1016,256,1028.1),(1016,256,1031)],1.85,plugs.LOCK,G,12)
        for s in (-1,1):
            tube('switch lead',[wire[-1]+s*.94*Z,(1020,258,1033+s*1.7),
                  (1024.8,258,1033+s*1.7)],.92,BLACK,G,9,transport=True)

def receiver():
    with part('Door control receiver','Body electrical','estimated',60,
              'one foot bolt and locating tab','',(0,-1,0),'Quarter trim panel, upper L'):
        gate('D27')
        f=plugs.frame(BODY,WIDE,UP)
        for z0,z1,w,h,r,col in ((-12,7.65,63,74,1.5,RX),(7.45,8.5,63.2,74.4,1.4,RIM),
                  (8.48,10.7,63,74,1.4,RX),(10.67,11.7,61,72,1.4,RX)):
            plugs.collar(f,'receiver cover',z0,z1,w,h,r,col)
        for s in (-1,1):
            for t in (-1,1):
                loft('snap catch',[[f(s*(31+x),t*18+y,z) for x,y in
                     ((-1,-3),(a,-3),(a,3),(-1,3))]
                     for z,a in ((-6,1.2),(2,1.8),(7,1.7),(9,.76))],RX,G)
        for a,b in ((-32,2),(34,-2)):
            loft('locating lug',[[f(x,y,z) for x,y in
                 ((-6,a+b),(-6,a-b),(8,a-b),(8,a+b))]
                 for z in (-12.8,-8.6)],RIM,G)
        for text,y,size,width in [('RECEIVER  DOOR  CONTROL',26,2.84,52),
                ('89741-60370',19,3.65,44),('12V',12,3,20),('ABS',-29,2.75,15)]:
            label(text,f(0,y,11.83),size,width,MARK,-WIDE,UP,G)
        # Owner photos show a stamped one-bolt stay under the red case.
        # US 844894E shows 90119-06915. The exact rib profile is estimated.
        mount=np.array((3669.6,704.1,1257.3))
        z=unit((-.85,-.36,-.38))
        u=unit(np.cross(Z,z))
        v=np.cross(z,u)
        axes=[]
        for y,w in ((15,19),(-26,19),(-44,14)):
            axes.append((f(0,y,-13),WIDE,FACE,w))
        for center,heading,depth,w in [
            ((3635,790,1300),(.88,-.14,.46),(-.19,-.98,.07),13),
            ((3642,777,1278),(.47,-.36,.82),(-.83,-.52,.14),12),
            ((3641,742,1264),(.11,-.16,.98),(-1,-.05,.14),10),
            ((3655,717,1257),(-.26,-.17,.96),(-.85,-.36,-.38),9.3)]:
            axis=unit(heading)
            normal=unit(np.asarray(depth)-axis*np.dot(axis,depth))
            axes.append((np.array(center),axis,normal,w))
        axes.append((mount+1.48*z-u*7.7,v,z,8.6))
        profile=[(-1,0),(-1,1.75),(-.55,1.75),(-.35,3.7),(.35,3.7),
             (.55,1.75),(1,1.75),(1,0),(.51,0),(.3,2),(-.3,2),(-.51,0)]
        loft('formed stay',[[p+x*w*a+(y-1.3)*b for x,y in profile]
                   for p,a,b,w in axes],PLATE,G,sharp=48)
        turn('mounting eye',mount,z,[(.12,3.45),(.12,10),(1.83,10),(1.83,3.45),(.12,3.45)],PLATE,24)
        turn('bracket fastener',mount,z,[(.12,.1),(.12,3),(1.8,3),(1.8,7),
              (2.9,7),(3.3,5.9),(3.3,.1)],STEEL,20)
        turn('flats',mount,z,[(3,.11),(3,5.69),(6.9,5.69),(7.4,5.14),(7.4,.11)],STEEL,6)

# EM0011U F33 and F45. Gray center bank, blue outer banks. The 84
# cavities are present even though only confirmed application leads
# are drawn. A blank in the illustration does not certify an empty bore.
QBLUE=mat('Integration connector blue',(43,99,149),0,.45)
QGRAY=mat('Integration connector gray',(123,129,132),0,.46)
QMAP={'2Q':(2,4,7,9,10,11,12,14,16,20,21,22,23,24,25,26,27,29,31,36,37,38,39,
             41,43,44,45,47,48,53,55,57,59,60,61,62,63,65,66,70,74,77,78,79,83),
      '3Q':(2,3,5,6,7,9,14,17,18,19,22,24,26,27,28,30,33,35,37,39,40,41,42,43,
             44,45,46,47,48,50,51,52,53,54,56,57,58,61,66,68,71,72,73,74,76,78,80,81,82,83,84)}

def panel_end(code,q,r):
    p=q[0]
    f=plugs.frame(p,Y,Z)
    plugs.collar(f,code+' case',.26,6.5,36.2,70.1,2.6,plugs.SHELL)
    plugs.collar(f,'bead',1.55,2.81,37.1,70.7,2.6,plugs.INS)
    for s in (-1,0,1):
        for t in (-1,1):
            g=plugs.frame(f(13.2*s,18*t,0),Y,Z)
            col=QGRAY if s==0 else QBLUE
            plugs.collar(g,'terminal insert',5.75,8.5,8.3,30.3,.75,col)
            plugs.collar(g,'guide',6.4,7.1,9.4,31,.54,col)
    plugs.blank(f,code,30.45,66.6,8.5)
    turn('center retainer',f(0,0,6.5),X,[(0,.35),(0,3.8),(1.6,3.8),(1.6,.35)],SATIN,20)
    turn('center drive',f(0,0,7.9),X,[(0,.12),(0,2.64),(1.6,2.64),(1.6,.12)],STEEL,6)
    # The selected trace reaches the block itself. The jacket ends at
    # the fanout. Keep the actual conductor numbers on each insert.
    q=np.asarray(q,float)
    s=1 if code=='2Q'else -1
    t=f(0,-3*s,0)+X*34
    xy,_=plugs.centers(code,30.45,66.6)
    for (k,*_), (y,z) in zip(plugs.CAV[code][0][2],xy):
        if k not in QMAP[code]:continue
        a=f(y,z,8.6)
        w=t+.16*(y*Y+z*Z)
        lead(code+' sky blue',curve([a,a+X*4.3,.58*a+.42*w+X*3.8,w],3),'SB',Z,.63)
    j=np.flatnonzero((q-t)@X>.45)
    span=np.vstack((t,q[j[0]:]))
    neck(span,r)
    tube('integration loom',span,r,plugs.TAPE,G,14,transport=True)
    plugs.binding(span,r,False)
    return True

IP_NODES={'2Q':(865,744,844),
          'IPQL':(899,495,1139),
          'IPLx':(912,158,1198),
          'IPQC':(937,0,1200),
          'IPRx':(929,-213,1180),
          'IPQR':(911,-503,1106),
          '3Q':(865,-744,844)}
SEG.extend([
    (PANEL,7,'2Q',[(905,740,844),(904,735,864),(904,704,895),
           (916,694,1000),(922,677,1055),(922,623,1103),
           (913,611,1112),(910,555,1112),(904,542,1118)],'IPQL'),
    (PANEL,5.5,'IPQL',[(935,480,1109),(953,465,1090),(972,465,1084)],'J5'),
    (PANEL,7.3,'IPQL',[(881,378,1165)],'IPLx'),
    (PANEL,7.3,'IPLx',[(913,124,1202),(925,105,1202)],'IPQC'),
    (PANEL,5.5,'IPQC',[(935,6,1174)],'DC'),
    (PANEL,7.3,'IPQC',[(938,-18,1199),(938,-52,1208),(938,-136,1208),
           (938,-173,1199),(928,-191,1180)],'IPRx'),
    (PANEL,7.3,'IPRx',[(916,-235,1152),(916,-235,1115),(916,-244,1106),
           (913,-340,1106),(907,-346,1103)],'IPQR'),
    (PANEL,5.5,'IPQR',[(913,-514,1106),(925,-526,1106)],'DR'),
    (PANEL,7,'IPQR',[(894,-508,1099),(879,-508,1084),(879,-508,1072),
           (888,-511,1056),(897,-523,1044),(901,-545,1041),
           (904,-582,1003),(904,-601,1000),(894,-616,1000),
           (882,-629,988),(882,-638,979),(882,-650,979),
           (894,-663,966),(901,-666,951),(901,-691,926),
           (904,-706,876),(903,-737,844)],'3Q'),
])


# EM0011U Combination Meter pp.2 to 6. Four upright 20-way plugs in
# alternating gray and white, in pairs around two service recesses.
# Only the documented US lead population is drawn. The CM schedule
# takes precedence here for topology; see meter warning re RM A4U/ACC.
METERS={'C12':(507, (3,4,5,6,7,10,12)),
        'C13':(458, (4,5,6,7,8,11,13,14,15,16,17,18,19)),
        'C14':(286, (1,4,7,10,11,14,16,17,18,19,20)),
        'C15':(237, (1,2,4,6,7,9,10,11,12,13,14,15,16,19,20))}
IP_NODES.update(MTL=(1010,482,1098),MTR=(1004,261,1098))
METER_GRAY=mat('Meter plug gray',(119,123,126),0,.42)
METER_BACK=mat('Meter back plate',(170,170,157),0,.5)
SEG.extend([(PANEL,4.9,'MT',[(1009,452,1099)],'MTL'),
            (PANEL,5.4,'MT',[(1005,414,1100),(1004,297,1100)],'MTR')])
for _code,(_y,_) in METERS.items():
    IP_NODES[_code]=(1030,_y,1128)
    _left=_y>372
    sg=1 if _code in ('C12','C14') else -1
    SEG.append((PANEL,3.8 if _left else 4.1,'MTL'if _left else 'MTR',
        [(1011 if _left else 1005,_y-8*sg,1105),
         (1012 if _left else 1006,_y,1119),(1016,_y,1128)],_code))

def meter_sockets():
    """A4U terminal illustration, CM, InpaneL-P2 and IP harness."""
    for center in (482.5,261.5):
        box('meter receptacle bridge',(1032,center-36,1107),
            (1034.7,center+36,1149),METER_BACK,G,1.23)
        for z in (1107,1148):
            box('stiffener',(1030.3,center-37,z),(1033,center+37,z+1.4),IVORY,G,.45)
        c=np.array([1033.,center,1128])
        for d,r,m in ((4.5,12.,IVORY),(5.7,10.15,BLACK),
                      (6.,8.7,METER_BACK),(7.,6.4,plugs.INS)):
            tube('service recess',[c-X*(d-2),c-X*d],r,m,G,24)
        box('cap finger',(1024.9,center-1.8,1121.5),
                          (1026.6,center+1.8,1134.5),plugs.LOCK,G,.5)
        for y in (center-36,center+36):
            for z in (1112,1144):
                tube('pillar',[(1030,y,z),(1034.4,y,z)],2.35,METER_BACK,G,12)
    for code,(y,_) in METERS.items():
        f=plugs.frame(IP_NODES[code],Z,Y)
        plugs.collar(f,code+' receptacle',-3.8,-.11,36.8,15.3,1.38,IVORY)
        plugs.collar(f,'plug lip',-1.6,-.07,37.6,16.1,1.55,plugs.SHELL)
        plugs.collar(f,'seat',-.21,-.05,34.5,13.9,1.2,plugs.INS)

def meter_plug(code,q,r):
    c=np.asarray(IP_NODES[code],float)
    f=plugs.frame(c,Z,Y)
    gray=code in ('C12','C14')
    col=METER_GRAY if gray else IVORY
    plugs.collar(f,code+' plug',.03,6.1,33.2,12.6,.96,col)
    plugs.collar(f,'retainer lip',5.1,6.9,34.1,13.36,.96,col)
    plugs.collar(f,'pin insert',6.4,8.3,30.42,9.8,.58,col)
    for s in (-1,1):
        box('alignment fin',f(s*14.2-.68,-.87,7.97),f(s*14.2+.68,.87,5.),col,G,.41)
    # Grays and whites use different keying.
    y=1 if gray else -1
    loft('lock finger',[[f(x,y*(6+v),d) for x,v in
         ((-3.,0),(3.,0),(3.,.98),(-3.,.98))] for d in (.64,6.6,10.2)],col,G)
    plugs.blank(f,code,26.2,6.62,8.3)
    pos,_=plugs.centers(code,26.2,6.62)
    t=f(0,0,17.)
    for (k,*_), (z,w) in zip(plugs.CAV[code][0][2],pos):
        if k not in METERS[code][1]:continue
        a=f(z,w,8.46)
        b=t+.21*(z*Z+w*Y)
        lead(code+' terminal '+str(k),curve([a,a-2.55*X,.52*a+.48*b-X*.9,b],2),
             'SB',Y,.62)
    q=np.asarray(q[::-1],float)
    # Use the first out-going point past the wire fan. C12/C13 turn
    # down along the inboard face of junction block No.5.
    p=q[(q[:,0]<t[0]-.55)|(q[:,2]<t[2]-3.3)]
    span=np.vstack((t,p))
    neck(span,r)
    tube('meter loom',span,r,plugs.TAPE,G,12,transport=True)
    return True

"""Door circuits on the closed vehicle, EM0011U DLC 1 to 6 and WDLC 6.

The moving harnesses and their sleeves belong to each door in the
model. The cowl leads fan out from the same sleeve. Add the individual
branches to the trace graph without duplicating their meshes or changing
the paths used for body clearance tests. Mirror only matched locations.
"""
def overlay(places, segments):
    def marker(name, xyz):
        if name in places:
            raise ValueError('Duplicate wire marker '+name)
        places[name] = list(xyz)
    def add(a,b,r,via=()):
        pts = [places[a],*via,places[b]]
        q = [[round(x) for x in p] for p in pts]
        if any(p==v for p,v in zip(q,q[1:])):
            raise ValueError('Duplicate point '+a+'>'+b)
        segments.append([a,b,r,q])
    base = {(a,b):pts for a,b,r,pts in segments}

    for s,side,block,cowl,bus,mate,rocker,key,latch,rear,pillar in (
        (1,'L','JL','IC2','2','BS1','P12','D18','D21','D23','BA'),
        (-1,'R','JR','IY2','3','BT1','D20','D19','D22','D24','BC')):
        d = lambda x,y,z: (x,s*y,z)
        # lc_kick_looms.door_leads. Cowl J/B outlets and the inline
        # pair approach the hinge side of each door in parallel.
        tap = 'FDtap'+side
        hub = 'FDhub'+side
        boot = 'DM'+side
        switch = 'FDswitch'+side
        stem = 'FDkey'+side
        main = base[block,boot]
        marker(tap,d(670,768,875))
        marker(hub,d(780,716,797) if s==1 else d(786,716,810))
        marker(cowl,d(718,743,841))
        via = ([d(794,705,772),d(773,701,772)] if s==1 else
               [d(792,703,773),d(770,690,776)])
        via += [next(p for p in main if p[0]<=751),
                d(740,708,795) if s==1 else d(739,697,794),d(734,732,826)]
        add(block,cowl,3.6,via)
        add(cowl,tap,3.6,[d(702,754,856),d(686,762,865)])
        marker(bus+'I',d(812 if s==1 else 811,727,803))
        marker(bus+'J',d(843 if s==1 else 842,727,773 if s==1 else 774))
        add(bus+'I',hub,3.7,[d(812 if s==1 else 811,715,803),d(804,710,802)])
        add(bus+'J',hub,3.25,[d(843 if s==1 else 842,715,773 if s==1 else 774),
                              d(832,717,787),d(812,719,792)])
        via = ([d(756,718,822),d(740,718,841),d(722,718,846)] if s==1 else
               [d(761,718,812),d(742,715,841),d(722,712,846)])
        add(hub,tap,5.15,via+[d(708,718,850),d(695,730,857),d(689,749,866)])
        start = next(i for i,p in enumerate(main) if p[0]<666)
        add(tap,boot,8,main[start:-1])

        # lc_door_looms.front_lock and .wire. The cylinder switch
        # taps the main door loom before the latch subwire connector.
        marker(switch,d(1083,848,992))
        marker(stem,d(1510,859,937))
        marker(rocker,d(1010 if s==1 else 979,790,984))
        marker(key,d(1654,881,1054))
        marker(mate,d(1548,858,889))
        marker(latch,d(1614,856,850))
        add(boot,switch,4.35,[d(772,836,922),d(822,840,929),d(925,838,971),d(983,844,982)])
        add(switch,stem,4.35,[d(1132,858,989),d(1269,860,994),d(1403,856,975)])
        via = [d(1064,844,982),d(1064,812,981),d(1056,811,976),d(1038,811,979)]
        via += [d(1016,810,983),d(1010,799,984)] if s==1 else [d(999,810,984),d(979,805,984)]
        add(switch,rocker,4.0 if s==1 else 2.85,via)
        add(stem,key,2.85,[d(1532,859,970),d(1576,864,997),d(1593,860,1008),
                           d(1614,850,1015),d(1644,873,1022),d(1654,881,1031)])
        add(stem,mate,4.35,[d(1535,859,906)])
        add(mate,latch,3.15,[d(1561,857,872),d(1570,854,860),d(1578,851,850),d(1593,856,850)])

        # lc_pillar.branch. The rear door lock motor and switch are
        # different connector pairs on the same center pillar.
        floor = 'BP'+side
        boot = 'DW'+side
        main = base[floor,boot]
        low = [p for p in main if p[2]<700]
        high = [p for p in main if p[2]>840]
        for letter,y,z,r in (('3',775,766,4.6),('4',807,779,4.2)):
            plug = pillar+letter
            marker(plug,d(1768,y,z))
            add(floor,plug,r,low[1:]+[d(1768,y,z-30)])
            add(plug,boot,r,[d(1768,y,z+30)]+high[:-1])
        marker(rear,d(2536,868,890))
        add(boot,rear,4.25,[d(1850,848,933),d(1912,843,969),d(1972,836,1030),
           d(2014,839,1041),d(2070,861,1038),d(2115,863,1023),d(2167,856,990),
           d(2250,851,959),d(2330,847,906),d(2395,859,908),d(2485,867,920),
           d(2515,878,909),d(2522,878,896)])
