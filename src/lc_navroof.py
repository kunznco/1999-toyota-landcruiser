"""2006 US navigation and overhead wiring.

EM0011U NS 2,5, MR 1, AGRM, IL 1 to 2, ILL 2, GDO, PRQW,
BodyL-P1/2, BodyL-W1 and InpaneL-W1. RM0010U AI5, 95D/E, BG5/6.
Left-hand-drive mic at the driver's grille per IH8MUD 1234989 #5.
861703E shows antenna and two screws above the combination meter.
Positions, concealed brackets, motor contours, clips and bends are
estimated. The navigation antenna has its own screened cable. There is
no factory overhead entertainment monitor assumed here.
"""
import numpy as np
from lc_lib import part,box,loft,curve,lathe,lathe_x,lathe_v,tube,bolt,pipe
from lc_mat import mat,BLACK,SATIN,DASH,DARK,WHITEL,STEEL,RUBBER,BRASS
import lc_av as av
import lc_controls as ctl
import lc_dash_centers as jc
import lc_connectors as plug
from lc_power_leads import neck
from lc_year import Y99

X,Y,Z=np.eye(3)
A='Audio'
G='Cabin'
W='Wiring'
RF='Roof trim'
GPS='GPS antenna'
COAX='GPS antenna cable'
MIC='Overhead microphone'
AMP='Microphone amplifier'
CLIP='Microphone bracket'
COV='Microphone amplifier cover'
OH='Overhead console'
JB='Overhead junction block'
LAMP='Front personal lamp'
MOON='Moon roof switch'
DRV='Sliding roof drive gear'
RAIL='Sliding roof housing'
VENT='Rear quarter window motor'
ROOF='Roof No.1 wire'
RL='Roof No.3 wire'
WH=jc.WHITE
SHEET=av.SHEET
FACE=av.FACE
ORANGE=mat('Mirror plug',(222,126,48),.07,.57)
BOARD=mat('Console circuit board',(40,85,72),.09,.42)
# 1999: the lens of a front personal lamp is gray when the lamp is off. An estimate from photos of a US truck of the 1998 model year.
LENS99=mat('Personal lamp lens',(168,166,158),0,.22,.4,.35,1.3)

# code: origin, transverse and vertical units as seen from the leads,
# width, height, occupied cavities. On paired housings the first half
# takes the listed directions and the other faces back along the wire.
BANK={
 'IE2':((920,742,807),X,-Y,29,16,{1:'W-B',4:'W',5:'B',6:'Y-G'}),
 'BR1':((1280,214,1758),-X,Z,22,13,{4:'W',5:'W',8:'W',9:'W',11:'W'}),
 'BI1':((3514,-753,1184),X,Y,15,10,{1:'Y',2:'Y-R'})}
LENGTH={'IE2':26,'BR1':23,'BI1':20}
END={
 'O5':((1282,0,1734),X,Y,25,12,{1:'W-B',2:'W',3:'B',8:'L-Y',11:'Y-G',16:'G'}),
 'F11':((1227,67,1735),X,Y,13,9,{1:'R',2:'W-B'}),
 'M3':((1227,19,1738),-Y,X,15,11,{1:'R-Y',2:'R-W',3:'W-B',4:'G-Y',5:'R'}),
 'I22':((1183,31,1740),Y,Z,9,16,{1:'B-W',4:'W-B'}),
 'M2':((1291,121,1779),-X,Z,22,11,{1:'W-B',2:'L',3:'R-W',4:'R-Y',5:'B',
     7:'W-B',8:'B-W',9:'R',10:'G-Y'}),
 'F10':((2380,13,1810),-X,Z,15,9,{1:'W',3:'W',4:'W'}),
 'R27':((3120,13,1790),-X,Z,12,8,{1:'W',2:'W'}),
 'P10':((3508,749,1386),Y,Z,14,9,{1:'R',2:'P'}),
 'P11':((3510,-721,1345),X,-Y,14,9,{1:'Y-R',2:'Y'})}
N={k:v[0]for k,v in {**BANK,**END}.items()}
N.update(BR=(1263,176,1753),OC=(1243,54,1762),FOH=(1250,19,1765),
    CLH=(2380,154,1824),GPS=(871,271,1210),GNAV=(1575,-329,650),
    RKR=(793,710,825),**{'2L':(841.54,727,916.1)})
SEG=[
 ('Dash wire',3.1,'JL',[(819,703,767),(828,703,767),(842,710,764),(856,716,770),(866,723,776),(920,742,776)],'IE2'),
 (ROOF,3.1,'IE2',[(920,742,835),(910,719,833),(883,714,823),
                    (857,712,814),(831,714,812),(809,703,830)],'RKR'),
 (ROOF,3.5,'2L',[(841.54,722,916.1),(837,721,908),(822,722,896),(815,717,887),
                    (815,717,869),(804,703,835)],'RKR'),
 (ROOF,5,'RKR',[(752,714,874),
    (724,725,932),(722,739,986),(720,744,1101),(682,755,1184),(689,757,1221),
    (716,756,1257),(765,749,1300),(817,738,1346),(881,723,1400),(935,708,1450),
    (991,695,1500),(1050,685,1550),(1112,674,1600),(1132,672,1616),
    (1152,665,1631),(1172,660,1647),(1190,651,1663)],'PIL'),
 (ROOF,5,'PIL',[(1211.5,644.9,1694.1),(1223,629,1710),(1233,611.4,1725.5),
    (1256,604,1744),(1295,601,1758),(1328,594,1758),(1306,531,1759),
    (1272,390,1760),(1262,267,1750)],'BR'),
 (ROOF,3.6,'BR',[(1280,178,1758)],'BR1'),
 (ROOF,3,'BR',[(1246,287,1742),(1247,455,1738),(1236,536,1732)],'VISL'),
 (ROOF,4,'BR',[(1250,117,1759)],'OC'),
 (ROOF,3,'OC',[(1260,26,1764),(1254,-44,1764),(1266,-206,1761),(1262,-443,1764),(1236,-536,1732)],'VISR'),
 (ROOF,4,'OC',[(1264,47,1768),(1282,7,1763)],'O5'),
 (ROOF,2,'OC',[(1227,67,1759)],'F11'),
 (ROOF,3.2,'OC',[],'FOH'),
 (ROOF,2.6,'FOH',[(1227,19,1762)],'M3'),
 (ROOF,2.1,'FOH',[(1236,37,1750),(1210,31,1740)],'I22'),
 (ROOF,3.6,'BR',[(1277,170,1764),(1291,148,1779)],'M2'),
 (RL,3.5,'BR1',[(1280,244,1758),(1300,252,1770),(1310,340,1770),
      (1302,391,1766),(1302,427,1764),(1315,490,1761),(1346,521,1765),
      (1386,533,1771),(1460,537,1780),(1552,532,1790),(1742,530,1795),
      (1872,530,1805),(2002,530,1805),(2074,531,1802),(2119,518,1796),
      (2126,488,1795),(2148,442,1798),(2158,423,1798.4),(2185,370,1804),(2231,312,1809),
      (2337,192,1817),(2355,175,1820),(2367,162,1832)],'CLH'),
 (RL,2.5,'CLH',[(2380,117,1824),(2380,42,1810)],'F10'),
 (RL,2.3,'CLH',[(2452,147,1822),(2465,150,1832),(2500,150,1832),
      (2512,155,1822),(2560,157,1820),(2802,162,1820),(2875,168,1817),
      (3017,90,1812),(3025,82,1805),(3120,41,1790)],'R27'),
 ('Roof No.2 wire',2.7,'BI1',[(3514,-753,1225),(3514,-740,1263),(3510,-721,1303)],'P11'),
 ('Pillar No.1 wire',2.7,'Pup',[(3552,728,1399),(3540,749,1386)],'P10'),
 (COAX,2.35,'GPS',[(872,249,1211),(900,99,1207),(905,19,1202),(905,1,1192),
       (905,-68,1192),(902,-91,1177),(902,-128,1175),(902,-136,1167),(915,-148,1150),
       (920,-153,1127),(937,-158,1110),(947,-161,1107),(977,-156,1082),
       (990,-168,1077),(986,-182,1063),(986,-182,1041),(984,-187,1031),
       (984,-187,896),(991,-207,876),(996,-211,842),(1350,-243,664),
       (1370,-245,662),(1383,-246,649),(1395,-255,657),(1407,-260,657),
       (1450,-260,657),(1462,-273,647),(1492,-310,647),(1500,-318,652),
       (1525,-320,654),(1548,-329,650)],'GNAV')]

def wiring(n,seg):
    n.update(N)
    seg.extend(SEG)

def inline(code):
    p,u,v,w,h,_=BANK[code]
    jc.inline(code,np.array(p,float),u,v,w,h,LENGTH[code],color=WH)

def socket(code):
    p,u,v,w,h,c=END[code]
    f=plug.frame(p,u,v)
    plug.collar(f,'socket',-4,-.55,w+2,h+2,1.8,WH)
    plug.collar(f,'locator',-1.4,-.1,w+1,h+1,1,WH)
    plug.collar(f,'cavity',-.3,0,w-.5,h-.5,1,plug.INS)
    pts,pitch=plug.centers(code,w-3.3,h-3)
    for (k,*_),pt in zip(plug.CAV[code][0][2],pts):
        if k in c:tube('pin',[f(*pt,-.3),f(*pt,1.25)],min(.4,.18*pitch),BRASS,G,6)

def end(code,q,r,first):
    p,u,v,w,h,c=END.get(code)or BANK[code]
    which=0
    if code in BANK:
        length=LENGTH[code]
        which=int(not first)
        if code=='IE2':which=1-which
        if which:u=-u
        if code=='BR1'and which:c={4:'G-Y',5:'R',8:'R',9:'G-W',11:'W-B'}
    else:
        length=17
        color=ORANGE if code=='I22'else WH
        f=plug.frame(p,u,v)
        plug.collar(f,'plug',.15,6.8,w,h,1.3,color)
        plug.collar(f,'retainer',6.7,8.5,w-1,h-.75,1,color)
        plug.blank(f,code,w-3.3,h-3,8.5)
        jc.latch(f,w,h,color)
    p=np.asarray(p,float)
    d=np.cross(u,v)
    t=p+(length*.5+7.8)*d
    ids=np.flatnonzero((q-t)@d>.7)
    if not len(ids):raise ValueError('short lead '+code+' '+str(first))
    jc.fan(code,p,u,v,w,h,length,c,t,r,which)
    if code=='IE2':
        pts,pitch=plug.centers(code,w-3.3,h-3,which)
        pt=next(k for (n,*_),k in zip(plug.CAV[code][0][2+which],pts)if n==3)
        a=p+u*pt[0]+v*pt[1]+d*length*.5
        tube('mic drain',curve([a,a+2*d,t],2),.46,SATIN,W,6,transport=True)
    return np.vstack((t,q[ids[0]:]))

def branch(a,b,path,r):
    if a=='GPS':
        p=np.array(N['GNAV'])
        f=plug.frame(p,-Y,Z)
        plug.collar(f,'coax coupling',0,14,10,9,1.7,WH)
        plug.collar(f,'ferrule',13.2,18,8.1,7.1,1.6,plug.TAPE)
        tube('antenna cable',path,r,BLACK,W,10,transport=True)
        for i in (2,20,36,60):
            if i+2<len(path):tube('sleeve',path[i:i+3],r+.5,plug.TAPE,W,9,transport=True)
        return True
    if a not in BANK and b not in END and b not in BANK:return False
    q=np.array(path,float)
    if a in BANK:q=end(a,q,r,True)
    if b in BANK or b in END:q=end(b,q[::-1],r,False)[::-1]
    if len(q)<2:raise ValueError('short path '+a+' '+b)
    if a in BANK:neck(q,r)
    if b in BANK or b in END:neck(q[::-1],r)
    tube('roof lead',q,r,plug.TAPE,W,11,transport=True)
    if len(q)>5:plug.binding(q,r,False)
    return True

def panel(tag,lo,hi,m=FACE,r=.65):
    box(tag,lo,hi,m,G,r)


def room_lamps(zr,pill):
    """OM60B63U p.113, RM000001CM4000X steps 33 to 34, PNCs 81240B/E.
    F10 has three festoons and personal light switches. R27 has one.
    Lens profiles, contact clips, bulb orientation and screw pitch are estimates.
    """
    for name,x,b,code in (('Room lamp, center',2380,99,'F10'),('Room lamp, rear',3120,56,'R27')):
        center=code=='F10'
        lens=('Center' if center else 'Rear')+' room lamp lens'
        bulbs='Center room lamp bulbs' if center else 'Rear room lamp bulb'
        ys=(-48,0,48) if center else (0,)
        z=zr(x,0)
        with part(name,RF,'estimated',40,'four screws under lens',out=-Z,move=lens):
            socket(code)
            # Reflector tray with a recessed diffuser, accessible from below.
            panel('housing',(x-50,-b,z-2.3),(x+50,b,z+2),pill,2)
            panel('reflector',(x-38,8-b,z-2.8),(x+38,b-8,z-2.2),SHEET,.2)
            for s in (-1,1):
                edge=x+43*s
                panel('rim',(edge-7,5-b,z-14),(edge+7,b-5,z),pill,4)
                cap=b-10
                panel('rim',(x-45,s*cap-10,z-14),(x+45,s*cap+10,z),pill,5)
                if center:
                    panel('switch seat',(x-28,s*89-5,z-15),(x+4,s*89+5,z-11),FACE,2.5)
                    panel('rocker',(x-26,s*89-4,z-18),(x+2,s*89+4,z-13),pill,2.4)
            tx=x+(30 if center else 34)
            panel('switch pod',(tx-13,-33,z-15.6),(x+45,33,z-1),pill,4)
            panel('select slide',(tx-4,-23,z-16.2),(tx+10,23,z-15.2),FACE,.4)
            panel('slider',(tx-3,-6,z-20),(tx+9,6,z-15),DARK,1.3)
            for word,y in (('ON',-16),('OFF',0),('DOOR',16)):
                ctl.label(word,(tx-8,y,z-15.9),3.55,13,FACE,Y,X)
            for y in ys:
                for s in (-1,1):
                    a=x-7+15.7*s
                    panel('spring contact',(a-.35,y-3.5,z-11.6),(a+.35,y+3.5,z-2.7),BRASS,.2)
                    panel('blade',(a-2.2,y-2.8,z-4),(a+2.2,y+2.8,z-2.6),BRASS,.32)
            for dx in (-26,24):
                for s in (-1,1):
                    pt=np.array((x+dx,s*(b-31),z-10))
                    lathe_v('boss',pt,[(.2,0),(5.4,0),(5.6,7.5),(.2,7.5)],WH,G,15)
                    lathe_v('mount screw',pt,[(.1,0),(4.3,0),(4.3,-1),(3.3,-2.4),(.1,-2.4)],STEEL,G,17)
                    for axis in (X,Y):
                        c=pt-Z*2.4
                        tube('drive',[c-2.3*axis,c+2.3*axis],.36,BLACK,G,6)
        with part(bulbs,RF,'estimated',23,'spring contacts, 12 V 8 W per bulb',out=-Z,move=lens):
            for y in ys:
                p=(x-7,y,z-8.7)
                lathe_x('festoon',p,[(.1,-11),(3.3,-11),(4.9,-8),(4.9,8),(3.3,11),(.1,11)],WHITEL,G,20)
                for s in (-1,1):
                    lathe_x('ferrule',p,[(3.8,s*8.9),(4.6,s*9),(4.6,s*12.5),
                       (1.3,s*15.45),(.1,s*15.45)],STEEL,G,16)
        with part(lens,RF,'estimated',22,'lens clips, protect trim',out=-Z):
            # The front of the F10 diffuser wraps around its selector recess.
            h=b-18.8
            a=[(-39,-h), (39 if center else 20,-h)]
            if center:
                a.extend([(39,-39),(14,-33),(14,33),(39,39)])
            a.extend([(39 if center else 20,h),(-39,h)])
            pts=np.array(a,float)
            for _ in range(3):
                mids=np.roll(pts,-1,axis=0)
                pts=np.stack([pts*.83+mids*.17,pts*.17+mids*.83],axis=1).reshape(-1,2)
            loft('diffuser',[[(x+i*k,j*k,z+dz)for i,j in pts]
                 for k,dz in ((.94,-17.6),(1,-16.6),(1,-14.1))],WHITEL,G)
            for y in np.arange(23-b,b-21,4.35):
                hi=(11 if abs(y)<38 else 31) if center else 15
                if abs(y)>h-10:hi-=4
                panel('prism',(x-31,y,z-18.1),(x+hi,y+.89,z-17.57),WHITEL,.19)

def gps():
    with part(GPS,A,'estimated',35,'two screws, attached antenna lead',move='Instrument panel'):
        panel('ground plate',(834,271,1205),(906,329,1207),SHEET,.72)
        panel('aerial',(853,274,1207),(889,326,1222),BLACK,4)
        panel('moulded top',(855,276,1220),(887,324,1223),FACE,1.4)
        tube('cable exit',[(871,269,1210),(871,277,1210)],4.2,BLACK,G,16)
        for x,z in ((846,1252.9),(896,1259.35)):
            lathe_v('boss',(x,300,1207),[(3,0),(7,0),(6,z-1207),(3,z-1207),(3,0)],DARK,G,20)
            lathe_v('screw',(x,300,1205),[(.1,-2.5),(4,-2.5),(5,-1),(5,0)],STEEL,G,16)
            for a in (X,Y):
                p=np.array((x,300,1202.4))
                tube('cross head',[p-2.6*a,p+2.6*a],.35,BLACK,G,6)
    # Preserve the existing seating and fasteners on the ECU case.
    import lc_lib
    save={k:v for k,v in lc_lib.REG.items()if k.startswith(av.NAV)}
    with part(av.NAV,A,'estimated',48):
        panel('antenna input',(1575,-335,645),(1579,-323,655),WH,1)
        lathe_x('coax tip',(1575,-329,650),[(1,-2),(2,-2),(2,0)],BRASS,G,12)
    lc_lib.REG.update(save)

def overhead(zr,pill):
    # Cup-shaped rear face and molded lip leave room for the two switch
    # bodies, lamp reflectors, front bin and microphone electronics.
    base=lambda x:1682+(x-1180)*.17
    def face(tag,x,y,a,b,d,h,m):
        loft(tag,[[(u,v,base(u)-i) for u,i in ((x-a,d),(x+a,d),(x+a,h),(x-a,h))]
                  for v in (y-b,y+b)],m,G,sharp=40)
    def screw(x,y,z,sign=1):
        lathe_v('cross screw',(x,y,z),[(.1,0),(3.6,0),(3.3,sign*1.3),
            (2.1,sign*1.8),(.1,sign*1.8)],STEEL,G,14)
        for a in (X,Y):
            p=np.array((x,y,z+sign*1.8))
            tube('recess',[p-a*1.96,p+a*1.96],.27,BLACK,G,6)
    with part(OH,RF,'estimated',28,'single retaining bolt in bin and clips',out=-Z):
        xw=((1178,84),(1192,92),(1298,103),(1322,95))
        loft('molded rim',[[(x,y,base(x)+h)for y,h in ((-w,36),(6-w,9),
            (13-w,0),(w-13,0),(w-6,9),(w,36),(w-3,36),(w-9,10),
            (w-14,3),(14-w,3),(9-w,10),(3-w,36))]for x,w in xw],pill,G)
        for x,w in ((1180,81),(1320,89)):
            panel('lip',(x-1.5,-w,base(x)+3),(x+1.5,w,base(x)+36),pill)
        for sign in (-1,1):
            y=sign*80
            for x in (1195,1314):
                z=base(x)+31
                panel('tab',(x-3.7,y-4,z-19),(x+3.7,y+4,z+2),pill,1.5)
                pts=[(x-3.2,y,z+2),(x-3.2,y,z+10),(x,y,z+13),
                     (x+3.2,y,z+10),(x+3.2,y,z+2)]
                tube('spring',pts,1.4,STEEL,G,8)
        face('bin seam',1212,0,29,75,0,2,BLACK)
        face('eyeglass lid',1212,0,27,73,1,5,pill)
        if Y99:
            # 1999: the front lid is the box for the owner's garage door opener (OM60850U, printed pages 141 to 144). Its latch is at the front edge,
            # and a cover closes the opening for the button of the opener. The place of the latch comes from photos of a 1998 truck. The sizes are estimates.
            face('release',1188,0,3.2,15,4.6,6.2,pill)
            face('opening seam',1214,0,11.2,13.2,4.9,5.12,DARK)
            face('opening cover',1214,0,10.4,12.4,5,5.5,pill)
        else:
            face('release',1235,0,4,23,5,6,ctl.TRIM)
        panel('spectacle holder',(1188,-72,1696),(1239,72,1716),pill,3)
        panel('back wall',(1220,-8,1715),(1243,72,1722),pill,2)
        lathe_v('bin bolt',(1227,43,1696),[(.1,0),(5.8,0),(5.8,-.9),(4.2,-.9),(4.2,-3.6),(.1,-3.6)],STEEL,G,6)
        for t in (X,Y):
            p=np.array((1227.,43.,1692.4))
            tube('drive',[p-t*2.7,p+t*2.7],.4,BLACK,G,6)
        for y in (-21,21):
            lathe_v('molded seat',(1248,y,base(1248)+.5),
                    [(1,0),(3,0),(3,-1.5),(2,-2),(1,-2)],DARK,G,17)
        for sign in (() if Y99 else (-1,1)):                # 1999: no microphone, so no grilles (OM60850U names no microphone)
            y=sign*67
            face('grille recess',1310,y,7.5,11,.1,1,FACE)
            for j in range(-2,3):
                face('grille bar',1310+j*3.1,y,.72,11,1,1.85,pill)
    with part(LAMP,RF,'estimated',26,'two lenses and individual bulb holders',out=-Z,move=OH):
        for s in (-1,1):
            y=53*s
            if Y99:
                # 1999: a long lens with a small switch at its outer end (OM60850U, printed page 85). The sizes are estimates from photos of a 1998 truck.
                face('lens seat',1274,y,13.5,23,.3,3.4,ctl.TRIM)
                face('diffuser',1274,y,11.5,21,3.4,5.6,LENS99)
                for k in range(-18,19,4):face('lens rib',1274,y+k,10,.6,5.4,6.2,LENS99)
                face('switch seat',1274,84*s,7,4.4,.1,1.6,DARK)
                face('rocker',1274,84*s,5.8,3.2,1.6,4.4,pill)
            else:
                face('lens seat',1274,y,23,24,.3,3.6,ctl.TRIM)
                face('diffuser',1274,y,21,22,3.6,6.3,WHITEL)
                for k in range(-19,20,4):face('lens rib',1274,y+k,19,.68,6,7.3,WHITEL)
                face('rocker',1274,84*s,11,3,1,3.8,DARK)
            panel('reflector',(1250,y-23,1707),(1297,y+23,1722),WH,3.3)
            lathe_v('lamp socket',(1277,y,1722),[(.1,0),(9.5,0),(9.5,5),(6.8,7),(.1,7)],WH,G,18)
            for x in (1255,1291):screw(x,y+16,1722)
        panel('F11 support',(1219,61,1722),(1235,73,1731),WH,1.5)
        socket('F11')
        for y,d in ((60,0),(62,2)):
            pipe('lamp jumper',[(1233,y,1727),(1247,y,1729),(1265,55,1729),
             (1277,55,1729),(1293,38,1726),(1301,17,1728+d),
             (1301,-24,1726+d),(1302,-37,1723+d),(1302,-46,1723+d),(1297,-53,1726+d),(1277,-53,1727)],.9,BLACK if d else DARK,G,7,step=5)
    with part(MOON,RF,'estimated',24,'rockers retained in overhead console',out=-Z,move=OH):
        panel('switch body',(1257,-20,1704),(1287,20,1714),BLACK,2.2)
        for y,t in ((10,'SLIDE'),(-10,'TILT')):
            if Y99:
                # 1999: two small switches between the lamps (OM60850U, printed page 28). No source on hand shows words, so they have none. The sizes are estimates.
                face('key seat',1274,y,9.5,8,.1,2,BLACK)
                face('rocker',1274,y,8,6.4,2,5.2,pill)
                continue
            face('key seat',1274,y,17,8,.1,2,BLACK)
            face('rocker',1274,y,15.6,7,2,5.6,pill)
            for x in (1266,1282):face('marker',x,y,.73,2.4,5.6,6,DARK)
            ctl.label(t,(1297,y,base(1297)-.5),3.4,15,DARK,Y,X+Z*.17)
        panel('M3 pedestal',(1217,11,1722),(1237,27,1734),WH)
        socket('M3')
        pipe('switch branch',[(1236,21,1729),(1247,17,1729),(1248,16,1716),(1258,15,1711)],2,BLACK,G,10,step=4)
    with part(JB,RF,'estimated',25,'overhead console junction and transmitter',out=Z,move=OH):
        panel('transmitter',(1194,-69,1716.4),(1236,-11,1734),BLACK,3.2)
        panel('ID',(1202,-61,1734),(1225,-25,1734.4),av.ID,.18)
        panel('back plate',(1253,-27,1714.4),(1296,27,1729.9),BLACK,2.5)
        panel('switch PCB',(1304,-33,1712),(1316,33,1714),BOARD,.9)
        panel('amp socket',(1262,-20,1729.8),(1268,-15,1731.9),BLACK,.42)
        for i in (-1,0,1):
            face('door opener key',1310,17*i,5,7,.1,4.4,BLACK)
            ctl.label(str(i+2),(1310,17*i,base(1310)-4.9),4.5,7,ctl.INK,Y,X+.17*Z)
        socket('O5')
        pipe('junction branch',[(1236,-23,1727),(1248,-23,1727),(1267,-20,1727)],
             3,BLACK,G,11,step=4)
        for y in (28,-28):
            pipe('key wire',[(1292,y*.65,1721),(1302,y,1718),(1310,y,1715)],1.6,DARK,G,9,step=3)
    with part(MIC,A,'estimated',23,'foam and spring clip at left grille',out=Z,move=OH+'; '+CLIP):
        panel('foam',(1300,54,1708.2),(1316.8,76,1714.8),FACE,2)
        lathe_v('capsule',(1309,64,1712),[(.1,0),(6,0),(6,7),(5,8),(.1,8)],BLACK,G,22)
        for i in (-1,1):
            pipe('mic pair',[(1307,61,1718+i),(1307,50,1723+i),(1309,33,1726+i),
                 (1309,-36,1726+i),(1304,-40,1729.7+i),(1300.9,-40,1731+i),(1298.75,-40,1731+i)],.85,BLACK if i==1 else DARK,G,8,step=3.4)
    with part(CLIP,A,'estimated',22,'spring retainer over mic',out=Z,move=OH):
        path=[(1299,70,1710),(1299,70,1718),(1302,70,1721),
              (1316,70,1721),(1318,70,1718),(1318,70,1710)]
        loft('clip',[[(x,y+k,z)for x,y,z in path]+[(x,y+k,z-.74)for x,y,z in path[::-1]]
             for k in (-2,2)],STEEL,G)
    with part(AMP,A,'estimated',23,'retained beneath cover',out=Z,move=OH+'; '+COV):
        panel('board',(1263,-69,1730),(1295,-32,1732),BOARD,.74)
        for x,y in ((1271,-55),(1285,-46),(1272,-39)):
            panel('IC',(x-5,y-4,1731.9),(x+5,y+4,1733.5),DARK,.54)
        panel('amplifier input',(1294,-42,1729),(1298.65,-38,1733),BLACK,.4)
        panel('lead heel',(1263,-34,1730),(1267,-30,1732.6),BLACK,.4)
        pipe('amplifier output',[(1265,-30.1,1731.5),(1265,-27.5,1732.4),
             (1265,-23,1733.8),(1265,-18,1733.4),(1265,-17.65,1732.15)],
             1.38,BLACK,G,10,step=.95)
    with part(COV,A,'estimated',23,'four screws',out=Z,move=OH):
        panel('shield',(1260,-73,1734),(1298,-29,1736),BLACK,1)
        for y in (-71,-30):
            panel('return',(1270 if y>-40 else 1260,y-1,1724),(1298,y+1,1734),BLACK)
            for x in (1264,1294):screw(x,y,1736)

def drive(zr):
    import lc_roofslider
    lc_roofslider.hardware()
    with part(DRV,RF,'estimated',32,'M2, two bolts',out=-Z,move=OH+'; Sliding roof glass'):
        # Integral motor, reduction and limit-switch case. Service the
        # complete assembly with the roof fully closed and its marks aligned.
        lathe('motor shell',[(.1,-109),(8,-109),(10,-106),(12,-103),
            (12,-32),(10,-30),(.1,-30)],SHEET,(1307,0,1775),G,24)
        lathe('motor brush cap',[(.1,-39),(12.4,-39),(12.4,-23),
            (10,-20),(10,-16),(.1,-16)],BLACK,(1307,0,1775),G,20)
        panel('reduction',(1286,-17,1769),(1328,44,1785),STEEL,5)
        lathe_v('gear case',(1307,20,1769),[(.1,-4),(18,-4),(20,-1),
            (20,15),(.1,15)],SHEET,G,26)
        lathe_v('index cover',(1307,20,1767),[(.1,-3),(10,-3),(11,0)],FACE,G,22)
        # Cam cover and lever slot. The timing points are on the cam
        # underneath and must be aligned against the service diagram.
        lathe_v('cam lip',(1307,20,1764),[(8.8,.2),(8.8,-.45),
            (10.3,-.45),(10.3,.2),(8.8,.2)],SHEET,G,22)
        panel('lever slot',(1304,10,1763.25),(1310,13,1763.85),BLACK,.26)
        lathe_v('output',(1307,20,1785),[(.1,-2),(4.1,-2),(4.1,9),(.1,9)],STEEL,G,16)
        # Teeth occupy the exposed passage between the two strands.
        for t in np.linspace(0,2*np.pi,10,endpoint=False):
            a=np.array([np.cos(t),np.sin(t),0.])
            b=np.array([-a[1],a[0],0.])
            p=np.array([1307,20,1791.])
            tooth=np.array([p+a*r+b*y for r,y in ((3.9,-.6),(5,-.34),(5,.34),(3.9,.6))])
            loft('drive tooth',[tooth-[0,0,2.8],tooth+[0,0,2.8]],STEEL,G)
        panel('control case',(1277,43,1774),(1324,118,1785),FACE,3)
        panel('label',(1292,64,1773.5),(1315,104,1774.1),av.ID,.22)
        for x,y in ((1287,-19),(1322.72,57)):
            lathe_v('lug',(x,y,1771),[(3,0),(5.7,0),(5.7,17),(3,17),(3,0)],STEEL,G,16)
            bolt((x,y,1771),5,'z',-1,G,STEEL)
        socket('M2')

def quarter():
    for s,code,x,y,z in ((1,'P10',3469,749,1386),(-1,'P11',3492,-721,1368)):
        ident=VENT+(' L'if s>0 else ' R')
        with part(ident,'Glass','estimated',45,'motor and operating link',
                  out=-s*Y,move='Quarter trim panel, upper'):
            p=np.array((x,y,z))
            panel('drive',p+(-14,-17,-20),p+(36,17,21),BLACK,4.1)
            panel('bracket',p+(-38,-15,-20),p+(17,15,-18),STEEL)
            lathe_x('motor',p,[(.1,-38),(10,-38),(12,-35),(12,-15),(.1,-12)],
                    STEEL,G,22)
            panel('drive cap',p+(-12,-17.5,-17),p+(32,17.5,17),DARK,3)
            socket(code)
            for k in (-1,1):
                a=p+np.array((22,17.5*s,12*k))
                bolt(a,4,'y',s,G,STEEL)
            # Swing link goes from the motor toward the trailing glass edge.
            pin=p+np.array((-37,0,-3))
            # The lock shoe lies tangent to the quarter glass on each side.
            normal=np.array((.0278,s,.29))
            normal/=np.linalg.norm(normal)
            end=np.array((3386,801.2*s,1396))-5.1*normal
            tube('hinged arm',[pin,pin+(-9,8*s,0),end+(16,-18*s,0),end],
                 4,STEEL,G,10)
            tube('pivot',[pin-8*Z,pin+8*Z],5,BLACK,G,16)
            tube('shoe',[end,end+5*normal],12,BLACK,G,24)
            bolt(end-4.3*s*Y,5,'y',-s,G,STEEL)
