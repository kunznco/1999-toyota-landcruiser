"""Hydraulic steering gear, LHD UZJ100 without VGRS.

Toyota RM0010U RM0000018O4000X figs.1 to 3, 8O7000X assembly,
RM000001BYC002X figs.2,5 and RM0000018NJ004X. Progressive
rack and turns per NCF229E p.215. See IH8MUD post 11649784
for external routing, housing, guide and the two unions.
Contours, pinion phase, tooth shapes, bores and mount positions
are illustrative only. Keep the two road-wheel hard points.
"""
import math
import numpy as np
from lc_lib import part,loft,tube,cut,box,pipe
from lc_frame import turn,rrect
from lc_mat import RUBBER,BLACK,DARK,STEEL,ALLOY,SATIN,BRASS,mat
import lc_rig as R
A=G='Steering'
TAU=math.tau
X,Y,Z=np.eye(3)
def v(*p):return np.array(p,float)
def unit(p):return np.array(p)/np.linalg.norm(p)
RI=R.HP['ri']
O=RI*[1,0,1]
RX,_,RZ=O
PB,J3,J2,J1=R.PB,R.J3,R.J2,R.J1
WC,WA=R.WC,R.WA
VA=unit(J3-PB)
LS=unit(J1-J3)
GD=unit(np.cross(VA,Y))
GT=np.cross(GD,VA)
GC=O+PB[1]*Y
BOSS=(95.,-204.)
BX=RX-44.
EARS=unit(GD-.69*GT)
FACE={'pt':unit(GD+.32*GT),'rt':unit(GD-.17*GT),'turn':unit(.26*GD-GT)}
EP={'pt':PB+74*VA+40*FACE['pt'],'rt':PB+106*VA+33*FACE['rt']}
COAT=mat('Steering carrier phosphate',(65,67,69),.51,.48)
ZINC=mat('Steering joint hardware',(160,156,134),.68,.45)
STEM=mat('Steering shaft heat treatment',(104,97,89),.60,.47)
CUP=mat('Steering bearing cup',(134,140,140),.62,.38)
SEAL=mat('Steering seal band',(132,88,60),.15,.54)
CAST=mat('Steering cast aluminum',(147,149,147),.53,.62)

def drill(p,d,r,a,b,*obj,n=24):
    cut(tube('passage',[p+a*d,p+b*d],r,BLACK,G,n),list(obj))

def flats(name,c,d,a,b,ri,ro,m=ZINC):
    """Hex head with machined round passage and face bevels."""
    u=unit(np.cross(Y if abs(d[1])<.97 else Z,d))
    w=np.cross(d,u)
    rings=[]
    for t,r,f in [(a,ri,False),(a,ro*.89,True),(a+.68,ro,True),
            (b-.68,ro,True),(b,ro*.89,True),(b,ri,False),(a,ri,False)]:
        ring=[]
        for h in np.linspace(0,TAU,24,endpoint=False):
            rad=r*math.cos(TAU/12)/math.cos(h%(TAU/6)-TAU/12) if f else r
            ring.append(c+t*d+rad*(u*math.cos(h)+w*math.sin(h)))
        rings.append(ring)
    loft(name,rings,m,G,caps=False)

def rack():
    # A shallow flat is milled normal to the illustrated pinion.
    # Pitch increases toward either end. Slot spacing is a model
    # assumption, not a usable specification for a replacement rack.
    import lc_tierod
    L=RI[1]-14
    q=R.RACK/(R.TURNS*math.pi)
    u=-GD
    w=np.cross(u,Y)
    helix=(VA[1]-.03*q)/float(VA@w)
    rings=[]
    def section(y,r,h=None,slant=0):
        a=math.acos(h/r) if h is not None else math.pi/28
        phi=np.linspace(a,TAU-a,28)
        x=r*np.cos(phi)
        z=r*np.sin(phi)
        rings.append(O+x[:,None]*u+(y+slant*z)[:,None]*Y+z[:,None]*w)
    for y,r in [(-L+11.2,1.42),(-L+11.2,11.54),(-L,11.54),(-L,13.2),
                (-L+1,14),(-L+11,14),(-L+13,13),(62,13)]:section(y,r)
    section(72,13,12,helix)
    for k in range(-14,15):
        for t,h in ((-.5,9.39),(-.34,9.39),(-.16,7.04),(.16,7.04),(.34,9.39)):
            a=(k+t)/(R.TURNS*4)
            b=a
            for _ in range(3):
                b-=(R.variable_pitch(b)-a)/(1+R.PROGRESSION*(1-3*b*b))
            section(PB[1]+b*R.RACK,13,h,helix)
    section(286,13,12,helix)
    for y,r in [(304,13),(L-11,14),(L-1,14),(L,13.2),(L,11.54),
                (L-11.2,11.54),(L-11.2,1.42)]:section(y,r)
    bar=loft('rack teeth',rings+rings[:1],STEEL,G,sharp=28,caps=False)
    lc_tierod.rack_grooves(bar,RI)
    # Separate O-ring and Teflon piston band within the rack group.
    c=O-120.5*Y
    turn('piston',c,Y,[(-5,13),(-5,18.9),(-4.5,19.64),(-2,19.64),
         (-2,17.45),(2,17.45),(2,19.64),(4.5,19.64),(5,18.9),(5,13)],STEM,36)
    turn('piston rubber',c,Y,[(-1.65,17.41),(-1.65,18.4),(1.65,18.4),(1.65,17.41)],SEAL,36)
    turn('piston band',c,Y,[(-1.95,18.42),(-1.95,19.87),(1.95,19.87),(1.95,18.42)],DARK,36)

def housing():
    # Cylinder, annular end closure, fixed seals and guide bush.
    # Keep the seat of the claw washer free at both steering stops.
    shell=turn('cylinder',O,Y,[(-224,20.15),(-224,25.45),(-10,25.45),(-10,20.15)],STEEL,48)
    shoulder=turn('outer collar',O,Y,[(-257,23),(-257,31),(-252,33),(-240,33),
        (-238,30.5),(-212,30.5),(-210,28),(-210,25.5),(-224,25.5),(-224,23)],CAST,40)
    end=turn('end stop',O,Y,[(-251,21.58),(-251,23),(-222,23),(-219.2,20.09),
         (-219.2,18.3),(-221.6,18.3),(-221.6,21.58)],STEM,36)
    turn('spacer',O,Y,[(-226.07,14.56),(-226.07,21.51),(-223.82,21.51),(-223.82,14.56)],BRASS,36)
    turn('end seal',O,Y,[(-223.71,14.43),(-223.71,18.26),(-222.2,18.26),(-222.2,14.43)],SEAL,36)
    turn('bush',O,Y,[(-222,14.44),(-222,18.24),(-219.18,18.24),(-219.18,14.44)],BRASS,36)
    turn('seal',O,Y,[(-21.74,13.31),(-21.74,19.94),(-19,19.94),(-19,13.31)],SEAL,36)
    turn('stop ring',O,Y,[(-18.8,13.4),(-18.8,20),(-10,20),(-10,13.4)],BRASS,36)
    body=turn('housing',O,Y,[(-20,25.5),(-20,33),(0,33),(5,28.8),(140,28.8),
         (148,31),(236,31),(240,33),(252,33),(257,31),(257,23),
         (226,23),(222,15),(-10,15),(-10,25.5)],CAST,44)
    ribs=[]
    for a in np.linspace(-.52,1.85,6):
        p=O+v(-28*math.cos(a),0,28*math.sin(a))
        ribs.append(tube('rib',[p+Y*i for i in (1,6,139,147)],(1.2,3.46,3.46,1.2),CAST,G,10))
    for y in (-217,-24):
        p=O+y*Y
        boss=turn('feed',p,Z,[(21,5.98),(21,9.5),(30,9.5),(31.9,8.62),(31.9,5.98)],CUP,24)
        drill(p,Z,6.18,19.9,33,shell,boss,shoulder,body,end)
        drill(p,Z,10.47,31.91,38,body,shoulder)
        drill(p,Z,1.79,16.5,28,shell,boss,shoulder,body)
    for y in BOSS:
        c=v(BX,y,RZ)
        boss=turn('mounting boss',c,Z,[(-33,20.3),(-33,26),(-28,27),
               (24,27),(30,25),(30,20.3)],CAST,36)
        web=box('mounting web',c+v(8,-19,-20),c+v(29,19,18),CAST,G,5)
        fins=[]
        for j in (-1,1):
            fins.append(tube('fin',[c+v(19,j*16,16),c+v(22,j*16,20),c+v(36,j*23,20)],
                 2.6,CAST,G,8))
        drill(c,Z,20.30,-42,38,body,shoulder,shell,web,*ribs,n=36)
        if y<0:drill(O,Y,20.24,-239,-166,boss,web,*fins,n=40)
    # RM0000018O2000X step 3. The pipe strap bears on a tapped
    # pad. The web runs to the barrel and the LH mounting boss.
    # The local projection and bore are estimates from the casting.
    c=v(-264,43,435.8)
    turn('tube clamp boss',c,Z,[(-33,.15),(-33,7.6),(-30,10.2),(-4,10.2),
         (-2,9.76),(0,9.76),(0,4.19),(-15,4.19),(-17.4,.15)],CAST,28)
    box('tube clamp web',c+v(6,-6,-33),c+v(25,6,-14),CAST,G,3)
    tube('casting rib',[c+v(0,6,-28),c+v(0,17,-26),c+v(0,28,-23)],
         5,CAST,G,12,squash=(.77,1.5))
    # Machine a continuous guide passage across the face of the rack.
    boss=turn('guide boss',GC,GD,[(13,18.96),(13,24.54),(36,24.54),
         (40.88,23.8),(40.88,18.96)],CAST,32)
    drill(GC,GD,19.02,5,45,body,boss,n=32)
    seat=turn('valve seat',PB,VA,[(-32,13),(-32,23),(-29,24.6),(21,24.6),
              (29,30.94),(44,30.94),(44,13)],CAST,36)
    ears=[]
    for side in (-1,1):
        c=PB+EARS*side*32
        ear=turn('ear',c,VA,[(28,4.39),(28,10.2),(44,10.2),(44,4.39)],CAST,22)
        ears.append(ear)
        drill(c,VA,4.41,25,47,seat,body)
    # Limit each bore to the cast parts that need it.
    drill(PB,VA,31.64,44.06,150,body,n=36)
    for side in (-1,1):drill(PB+EARS*side*32,VA,10.49,44.06,66,body,n=24)
    drill(PB,VA,11.4,-34,48,body,n=36)
    drill(PB,VA,16.48,19,48,body,seat,n=36)
    drill(O,Y,13.45,-255,256,boss,seat,*ears,n=36)
    drill(O,Y,20.6,226.64,260,boss,seat,*ears,n=36)
    # Lower bearing, bearing guide nut, center bearing, lower seal.
    turn('lower bearing',PB,VA,[(-26,6.5),(-26,12.94),(-18.85,12.94),(-18.85,6.5)],CUP,32)
    turn('bearing guide',PB,VA,[(-34.9,7.2),(-34.9,12.9),(-26.2,12.9),(-26.2,7.2)],SATIN,32)
    turn('bearing ring',PB,VA,[(21,10.3),(21,16.4),(25.4,16.4),(25.4,10.3)],CUP,30)
    turn('valve seal',PB,VA,[(25.58,10.35),(25.58,16.38),(29.6,16.38),(29.6,10.35)],SEAL,30)
    # Keep the pinion bearings and joint slots outside the swept envelopes.
    for a,b,r in ((-262,-226.66,20.87),(150,258,13.34),(213.6,258,14.29)):
        cut(tube('relief',[O+a*Y,O+b*Y],r,BLACK,G,40))

def guide():
    from lc_brakes import coil
    p=GC
    # Face relief follows the back of the cylindrical rack.
    piston=turn('rack guide',p,GD,[(7,.4),(7,18.4),(26.9,18.4),
        (26.9,11.4),(22.6,11.4),(22.6,.4)],CUP,34)
    drill(O,Y,13.25,158,228,piston,n=40)
    coil('guide spring',p+GD*24,p+GD*32.2,7.54,1.31,3,STEEL,hook=False)
    turn('spring cap',p,GD,[(33.55,.38),(33.55,18.6),(48.26,18.6),(48.26,.38)],STEM,32)
    flats('cap hex',p,GD,48,54.6,.4,13.36,CUP)
    flats('lock nut',p,GD,41.1,47.9,18.8,27.1,COAT)

def mounts():
    with part('Steering gear bushings',A,'estimated',20,'pressed into the housing',out=(-1,0,-.3)):
        for y in BOSS:
            p=v(BX,y,RZ)
            turn('rubber',p,Z,[(-32,11.94),(-32,19.65),(-30,20.02),(27,20.02),
                  (29,19.65),(29,11.94)],RUBBER,32)
            turn('ferrule',p,Z,[(-34.9,7.57),(-34.9,11.9),(32.94,11.9),(32.94,7.57)],CUP,28)
            if y>0:
                for side in (-1,1):
                    a=side*Y*14.4
                    turn('rubber pad',p+a,Z,[(28.9,.2),(28.9,5.4),(30.6,5.4),(30.6,.2)],DARK,16)
    with part('Steering gear bracket',A,'estimated',40,'welded to the crossmember',out=(-1,0,-.3)):
        for y in BOSS:
            p=v(BX,y,RZ)
            # The stamped pad is welded to the leading edge of the member.
            plate=box('landing plate',p+v(-24,-32,-42),v(-183,y+32,366.4),COAT,G,2)
            drill(p,Z,7.64,-46,-30,plate)
            for side in (-1,1):
                loft('gusset',[[v(x,b,z) for x,z in [(-286,360),(-266,350.7),
                   (-244,350.7),(-241,353),(-237,359.8)]]
                   for b in (y+side*29-2,y+side*29+2)],COAT,G)
    with part('Steering gear bolts',A,'traced',20,'2 new bolts from below with washers and nuts on top',
              '120',out=(0,0,-1)):
        for y in BOSS:
            p=v(BX,y,RZ)
            turn('shank',p,Z,[(-45,.58),(-45,7), (50,7),(51,6.1),(51,.58)],STEM,24)
            flats('bolt',p,Z,-53.48,-44.94,.43,11.8)
            turn('shoulder',p,Z,[(-45.1,6.8),(-45.1,15.9),(-43,16),(-42.12,15),(-42.12,6.8)],CUP,28)
            turn('washer',p,Z,[(33.08,7.35),(33.08,16.53),(33.5,17),(35.5,17),
                           (36,16.4),(36,7.35)],CUP,28)
            turn('flange',p,Z,[(36,7.26),(36,13),(37.6,12.5),(37.6,7.26)],ZINC,28)
            flats('nut',p,Z,37.4,47.4,7.26,11.8)
            for h in (48,49.5):
                turn('thread',p,Z,[(h,6.9),(h+.4,7.2),(h+.8,6.9)],CUP,22)

def valve():
    # Eight teaching teeth, spool, four independent seal lands and
    # the reduced relief at the gear-end pinch bolt.
    turn('pinion',PB,VA,[(-31,.28),(-31,6),(-18.6,6),(-17.6,8.4),
         (17.6,8.4),(19.3,10),(53.4,10),(53.4,.28)],STEM,32)
    u=unit(np.cross(VA,Y));w=np.cross(VA,u)
    for h in np.linspace(0,TAU,8,endpoint=False):
        tube('tooth',[PB+VA*t+8.53*(math.cos(h+t*.03)*u+math.sin(h+t*.03)*w)
              for t in np.linspace(-16.8,16.8,11)],1.53,CUP,G,8,transport=True)
    turn('spool',PB,VA,[(51,.32)]+[(t+d,r) for t in (52,64,76,88)
          for d,r in ((0,15.2),(9,15.2),(9.34,13.45),(11.72,13.45))]+
          [(100,15.2),(106,15.2),(106,.32)],BRASS,32)
    for t in (62.45,74.45,86.45,98.45):
        turn('packing',PB+t*VA,VA,[(-1,13.49),(-1,15.42),(1,15.42),(1,13.49)],DARK,32)
    turn('input shaft',PB,VA,[(105,.38),(105,9),(143,9),(145,8.3),(190,8.3),
        (192,7.64),(202,7.64),(203,6),(211,6),(212,7.64),(217,7.64),(218,6.8),(218,.38)],STEEL,28)
    splines(PB,VA,192,202,7.63,8.13)
    splines(PB,VA,212,217,7.63,8.13)

def cover():
    shell=turn('body',PB,VA,[(44.2,15.73),(44.2,30.97),(54,30.97),
          (59,25),(112,25),(118,27),(128,27),(128,15.73)],CAST,36)
    turn('valve packing',PB,VA,[(44.12,18.4),(44.12,19.7),(44.4,20.2),(44.4,18.4)],SEAL,32)
    for side in (-1,1):
        c=PB+EARS*side*32
        turn('flange ear',c,VA,[(44.2,4.38),(44.2,10.16),(54.12,10.16),(54.12,4.38)],CAST,24)
        drill(c,VA,4.4,41,59,shell)
        turn('shank',c,VA,[(31,.36),(31,3.4),(31.65,4),(54.3,4),(54.3,.36)],STEM,18)
        turn('flange',c,VA,[(54.3,.36),(54.3,8.7),(55.35,8.7),(56,8.2),(56,.36)],ZINC,20)
        flats('bolt',c,VA,55.8,61.2,.34,6.87)
    for k,t,r,h,a in (('pt',74,6.27,32,11.8),('rt',106,7.16,32,11.8),
                     ('turn',70,6.1,33,9.36),('turn',94,6.1,33,9.36)):
        d=FACE[k]
        c=PB+t*VA
        turn('port',c,d,[(18,r),(18,a),(h-1.6,a),(h,a-.77),(h,r)],CAST,26)
        drill(c,d,r+.15,14,h+3,shell)
    turn('stop pad',PB+VA*74-15*GT,FACE['pt'],
           [(21,.28),(21,4.25),(31.6,4.25),(31.6,.28)],CAST,20)
    turn('bearing',PB,VA,[(109,9.3),(109,15.58),(116,15.58),(116,9.3)],CUP,30)
    turn('upper seal',PB,VA,[(117,9.27),(117,15.54),(124,15.54),(124,9.27)],SEAL,30)
    turn('dust cover',PB,VA,[(125.8,27.4),(125.8,28.46),(128,29),(134,29),
           (138,22),(140,18),(144,12.3),(144,9.4),(141,9.4),
           (134,21),(131,25),(129,27.4)],RUBBER,32)

def pipe_end(p,d):
    # One replacement O-ring at each tube end. The ring and flare nut
    # follow the corresponding pipe when the pair is removed.
    turn('shoulder',p,d,[(-11.68,3),(-11.68,4.83),(-9,4.83),(-9,4.37),
        (-7,4.37),(-7,5.78),(-.1,5.78),(2,5.78),(2,3)],CUP,20)
    turn('seal',p,d,[(-8.95,4.39),(-8.9,5.69),(-8,5.81),
                     (-7.1,5.69),(-7.05,4.39)],SEAL,22)
    flats('union nut',p,d,.16,10.94,4.06,8.18)
    turn('neck',p,d,[(10.72,4.06),(10.72,5.82),(12.83,5.82),(12.83,4.06)],CUP,20)

def pipes():
    d=FACE['turn']
    for y,t,i in ((-217,94,1),(-24,70,0)):
        a=O+y*Y+31.9*Z
        b=PB+t*VA+33*d
        z=462+i*18
        x=RX-6-i*11
        pipe_end(a,Z)
        pipe_end(b,d)
        p=[a,a+18*Z,v(x,y+10,z-4),v(x,y+26,z),v(x,51,z),
           v(x,105,z),v(x+9,136,z+2),v(-196,154,z+7),
           v(-168+i*14,163+i*9,z+6),b+29*d,b+14*d,b]
        pipe('tube',p,3.98,STEEL,G,14,step=6)

def gear():
    out=(-1,0,-.3)
    with part('Steering gear',A,'traced',20,'2 bolts and nuts',out=out):
        housing()
    mounts()
    with part('Steering rack',A,'traced',20,'inside the housing',out=(0,1,0)):
        rack()
    with part('Steering control valve',A,'traced',25,'inside the valve housing',out=tuple(VA)):
        valve()
    with part('Steering control valve housing',A,'traced',25,'2 bolts','18',out=tuple(VA)):
        cover()
    with part('Steering turn pressure tubes',A,'traced',30,'4 union nuts','24.5',out=(-.6,0,1)):
        pipes()
    with part('Steering rack guide',A,'traced',25,'spring cap and lock nut, follow bench preload procedure',out=tuple(GD)):
        guide()

def splines(p,d,a,b,r,h):
    u=unit(np.cross(Y,d))
    w=np.cross(d,u)
    rings=[]
    for x,r0,r1 in ((a,r-.35,r-.35),(a,r,r),(a+.59,r,h),
                    (b-.59,r,h),(b,r,r),(b,r-.35,r-.35),(a,r-.35,r-.35)):
        rings.append([p+d*x+(u*math.cos(i*TAU/64)+w*math.sin(i*TAU/64))*
                (r1 if i%2 else r0)for i in range(64)])
    loft('splines',rings,CUP,G,caps=False,sharp=24)

def joint(c,a,b,name,who):
    """Spider. Each journal is driven only by its own fork."""
    e=unit(np.cross(a,b))
    f=unit(np.cross(b,e))
    with part('Steering '+name+' joint cross',A,'estimated',40,
              'included in '+who,out=(-1,0,.18)):
        turn('center',c,np.cross(e,f),[(-5.1,.4),(-5.1,5.89),
                (-3.4,7.75),(3.4,7.75),(5.1,5.89),(5.1,.4)],STEM,26)
        for t in (e,f):
            for s in (-1,1):
                d=s*t
                turn('journal',c,d,[(4,.4),(4,4.96),(8.5,4.96),
                      (8.8,3.98),(16.9,3.98),(17.5,3.39),(17.5,.4)],CUP,18)
                turn('seal',c,d,[(8.9,4),(8.9,5.4),(9.96,5.4),(9.96,4)],DARK,20)
    return e,f

def pinch(c,d,u,a,b,stations,r):
    """Clamping sleeve with a machined slot and cross-drilled bolts."""
    w=unit(np.cross(d,u))
    shell=turn('collar',c,d,[(a,r),(a,r+4.55),(a+1.63,r+6),(b-1.2,r+6),
         (b,r+4.6),(b,r)],COAT,30)
    body=loft('pad',[[c+d*t+u*i+w*j for i,j in
               [(r+1.1,-10),(r+7.62,-10),(r+9,-8.7),
                (r+9,8.7),(r+7.62,10),(r+1.1,10)]]for t in (a+.43,b-.43)],COAT,G)
    slit=loft('slot',[[c+d*t+u*i+w*z for i,z in
            [(r-1,-.66),(r+11,-.66),(r+11,.66),(r-1,.66)]]
            for t in (a-1,b+1)],BLACK,G)
    cut(slit,[shell,body])
    for t in stations:
        p=c+d*t+u*(r+2.03)
        drill(p,w,4.19,-15,14,shell,body,n=18)
        drill(p,w,8.91,10.05,22,shell,body,n=20)
        turn('pinch shank',p,w,[(-13,.29),(-13,3.43),(-12.15,3.93),
             (10.32,3.93),(10.32,.29)],STEM,16)
        turn('shoulder',p,w,[(10.22,.29),(10.22,8.3),(11.08,8.3),(11.6,8),(11.6,.29)],ZINC,22)
        flats('bolt',p,w,11.4,16.66,.31,6.83)

def fork(c,d,e,clamp):
    t=unit(np.cross(d,e))
    if clamp:
        pinch(c,d,e,25.04,46.5,(37,),8.48)
    else:
        turn('socket',c,d,[(22,.42),(22,11),(25,14),(30,14),(36,11),(36,.42)],STEM,24)
    for side in (-1,1):
        axis=e*side
        # The two arms wrap the cups. Model the closed end of each cup
        # separately so the trunnions visibly enter their bearing bores.
        turn('bearing cap',c,axis,[(10.12,4.15),(10.12,6.45),(10.75,7.58),
             (18.35,7.58),(18.72,6.78),(18.72,4.15)],COAT,24)
        turn('race',c,axis,[(17.69,.33),(17.69,6.35),(18.65,6.35),
             (19.18,5.63),(19.18,.33)],CUP,22)
        turn('stamp',c,axis,[(19.19,3.18),(19.19,4.3),(19.31,4.3),(19.31,3.18)],DARK,22)
        loft('arm',[[c+d*h+axis*i+t*j*r for i,j in
              [(u,-.71),(u+.83,-1),(v1-.86,-1),(v1,-.72),(v1,.72),
               (v1-.86,1),(u+.83,1),(u,.71)]]
              for h,u,v1,r in [(4.55,11,18.2,4.8),(9,10.4,18.6,6.45),
                  (17,10.51,18.34,5.64),(22,9.61,17.6,6.78),
                  (27,9.24,15.9,7.17),(31,9.15,13,6.1)]],
                  COAT,G,sharp=33)

def coupling(c,d,t):
    # U.S. 455044A. 45230 flexible coupling between the upper
    # universal joint and 45202. The flexible disc and retainers
    # move together. This is an illustration, not a bolt pattern.
    u=unit(np.cross(d,t))
    t=unit(np.cross(u,d))
    hub=turn('flex disc',c,d,[(-7,9.12),(-7,27.9),(-5.72,29.6),
      (5.72,29.6),(7,27.9),(7,9.12)],RUBBER,44)
    for i in (-1,1):
        turn('bead',c,i*d,[(5.02,29.51),(5.02,30.22),(5.76,30.22),
             (6.18,29.53),(6.18,29.14)],DARK,40)
    for s,axis in ((-1,t),(1,u)):
        b=np.cross(d,axis)
        turn('flange boss',c,s*d,[(7.1,1.7),(7.1,12.72),(12.3,12.72),
             (14.35,10.82),(22,10.82),(22,1.7)],STEM,26)
        plate=loft('coupling',[[c+h*s*d+a*axis+k*b for a,k in
            rrect(-27,-8.2,27,8.2,7.2,5)]for h in (7.16,11.16)],COAT,G)
        for side in (-1,1):
            at=c+18.96*axis*side
            drill(at,d,4.41,-16,16,hub,plate,n=16)
            turn('fastening pin',at,s*d,[(-14.92,.37),(-14.92,3.37),(-14,3.95),
                 (11.32,3.95),(11.32,.37)],STEM,16)
            for i,q in ((-1,7.17),(1,11.27)):
                turn('seat',at,d*s*i,[(q,4),(q,7.16),(q+1.21,7.16),(q+1.21,4)],SATIN,20)
            flats('cap',at,s*d,12.45,17.2,.33,6.97,STEEL)
            flats('lock',at,s*d,-14.23,-8.47,4.03,6.88)
    for side in (-1,1):
        # Two concentric sheet-metal shrouds protect the flex disc
        # and clear the upper joint while exposing the attachment.
        turn('No. 2 dust shield',c,side*d,[(18.15,11),(18.15,33.88),
              (16.87,34.84),(6.22,34.84),(6.22,35.54),(17.5,35.54),
              (19.26,34.27),(19.26,11)],COAT,40)

def shafts():
    lower='Steering intermediate shaft'
    upper='Steering upper intermediate shaft'
    e,f=joint(J3,LS,VA,'lower',lower)
    t,w=joint(J1,WA,LS,'upper',upper)
    with part(lower,A,'traced',35,'3 pinch bolts A, B and C','34',out=(-1,0,0)):
        fork(J3,LS,e,False)
        # The corrugated protective section is on No.2. Its upper
        # splines slide in the straight coupling beside the thrust stop.
        turn('shaft',J3,LS,[(31,.37),(31,10.5),(53,10.5),(55,9.25),
             (171,9.25),(174,10.52),(369,10.52),(372,7.85),(385,7.85),
             (386,6.0),(394,6.0),(395,7.85),(407,7.85),(408,7.4),(408,.37)],STEEL,30)
        sleeves=[(166,9.6),(166,10.6),(169,11.78),(178,11.78)]
        for i in range(24):
            k=178+i*7.3
            sleeves.extend([(k+.45,12.63),(k+2.72,13.29),(k+4,13.29),(k+6.94,11.68)])
        turn('collapsible section',J3,LS,sleeves+
             [(354,11.75),(363,11.75),(364,10.56),(364,9.6)],COAT,22)
        splines(J3,LS,372,385,7.82,8.16)
        splines(J3,LS,395,407,7.82,8.16)
    with part('Steering shaft lower joint',A,'traced',30,'pinch bolt B','34',out=(-1,0,0)):
        fork(J3,-VA,f,True)
    with part('Steering sliding yoke',A,'traced',35,'pinch bolts A and C','34',out=tuple(-LS)):
        u=unit(np.cross(LS,Y))
        pinch(J2,LS,u,-32,32,(-20,20),8.46)
        turn('thrust stop',J2,LS,[(32.16,8.46),(32.16,15.77),
            (33.5,16.34),(35,15.75),(35.37,8.46)],STEM,28)
    with part(upper,A,'traced',35,'pinch bolt to main shaft','34',out=tuple(-LS)):
        L=np.linalg.norm(J1-J2)
        fork(J1,-LS,w,False)
        turn('shaft',J2,LS,[(1,.39),(1,7.48),(1.6,7.84),(15,7.84),
            (16,6),(24,6),(25,7.84),(72,7.84),(74,9),(L-122,9),
            (L-122,.39)],STEM,28)
        turn('neck',J1,-LS,[(32,.36),(32,10.71),(78,10.71),(78,.36)],STEM,28)
        coupling(J1-100*LS,LS,w)
        splines(J2,LS,2,15,7.8,8.18)
        splines(J2,LS,25,72,7.8,8.18)
        turn('collar',J1,-LS,[(43,10.77),(43,14.38),(54,14.38),
             (56.5,13.3),(58,10.77)],CUP,22)
    with part('Steering main shaft',A,'traced',35,'upper intermediate shaft pinch bolt','34',out=tuple(WA)):
        fork(J1,WA,t,True)
        L=np.linalg.norm(WC-J1)
        turn('shaft',WC,WA,[(-L+26,.36),(-L+26,7.78),(-L+32,7.78),(-L+33,6),
            (-L+41,6),(-L+42,7.78),(-L+51,7.78),(-L+52,9),(-300,9),
            (-300,12),(-120,12),(-118,9),(-50.3,9),(-49,8.36),(-38.8,8.36),(-38.33,5.86),(-24.8,5.86),(-24,5.54),(-24,.36)],STEEL,32)
        turn('thrust collar',J1,WA,[(46.67,8.12),(46.67,12.01),(49,12.01),(49,8.12)],STEM,28)
        splines(WC,WA,-49,-39,8.35,9.07)
        for t0 in (-26.8,-25.36):
            turn('thread',WC,WA,[(t0,5.8),(t0+.28,6),(t0+.72,5.8)],CUP,24)

def firewall_center():
    from lc_underhood import wall_x
    x=609
    for _ in range(4):
        p=J1+(x-J1[0])*LS/LS[0]
        x=wall_x(p[1])
    return p

def dash_bolts(p):
    return [(p[1]+s*37,p[2]+t*38) for s in (-1,1) for t in (-1,1)]

def dash_apertures():
    c=firewall_center()
    def hole(p,r,n):
        return np.array([np.array(p)+r*np.array([math.cos(a),math.sin(a)])
             for a in np.linspace(0,TAU,n,endpoint=False)])
    return [hole(c[1:],38.74,44)]+[hole(p,4.54,18)for p in dash_bolts(c)]

def hole_cover():
    from lc_underhood import wall_x
    # RM0000018NJ004X steps 1 to 5. The four-bolt plate and the
    # inner rubber cover with clamp stay fixed at the dash.
    with part('Steering column hole cover',A,'traced',32,'4 bolts','13',
                 (-1,0,0),'Steering intermediate shaft'):
        c=firewall_center()
        def at(y,z,t):return v(wall_x(c[1]+y)+t,c[1]+y,c[2]+z)
        def coords(a,r):
            return r*math.cos(a),r*math.sin(a)
        for x0,x1,m in [(-4.28,-1.65,COAT),(-1.65,-.59,RUBBER)]:
            pad=loft('plate',[[at(y,z,h)for y,z in rrect(-48,48,-49,49,10,5)]
                    for h in (x0,x1)],m,G)
            drill(c,X,37.24,-15,10,pad,n=38)
            for y,z in dash_bolts(c):drill(v(c[0],y,z),X,4.44,-15,10,pad)
        u=unit(np.cross(LS,Z))
        if u@Y<0:u=-u
        w=np.cross(LS,u)
        def ring(h,r,flat=False):
            return [at(*coords(a,r),h) if flat else c+LS*h+(math.cos(a)*u+math.sin(a)*w)*r
                    for a in np.linspace(0,TAU,40,endpoint=False)]
        for side in (-1,1):
            a,b=(.35,3.45) if side>0 else (-4.16,-7.3)
            rings=[ring(a,43,True),ring(b,43,True),ring(b,38,True)]
            sections=((24,32.18),(30,25),(35,23),
                (39,16.3),(46,14),(48,10.6),(46,9.4),(42,9.4),(39,12.5),
                (34,20.9),(29,22.58),(24,29.4))
            if side>0:
                sections=((22,30.46),(26,33),(28,33),(29.75,26.3),(32.2,28.8),
                  (34,28.8),(36,24.1),(39,26.5),(41,26.5),(44,22.77),
                  (65,22.77),(67.5,26),(69,26),(72,15),(79,15),(80,16.26),
                  (81.5,16.26),(82,9.4),(74,9.4),(71,12),(66,19.38),
                  (44,19.38),(36,21.6),(32.2,24.3),(22,27.55))
            rings.extend(ring(side*h,r)for h,r in sections)
            loft('dust seal',rings+[ring(a,34.8,True),rings[0]],RUBBER,G,caps=False)
        turn('hose clamp',c,LS,[(72.52,15.08),(72.52,16.34),(78.82,16.34),(78.82,15.08)],CUP,32)
        fast=c+LS*75.58-w*17.86
        turn('worm',fast,u,[(-10,.35),(-10,4.78),(11,4.78),(11,.35)],CUP,18)
        flats('drive',fast,u,10,14.3,.4,3.75)
        tube('slit',[fast+14.38*u+z*LS for z in (-2.73,2.73)],.34,DARK,G,6)
        for y,z in dash_bolts(c):
            p=v(wall_x(y),y,z)
            turn('shank',p,X,[(-5.12,.31),(-5.12,4),(10.15,4),(10.85,3.5),(10.85,.31)],STEM,18)
            turn('washer',p,X,[(-5.81,4.04),(-5.81,8.6),(-4.45,8.6),(-4.45,4.04)],CUP,24)
            flats('bolt',p,X,-11.84,-5.74,.34,6.91)
            turn('captive boss',p,X,[(.43,4.2),(.43,7.52),(8.6,7.52),(8.6,4.2)],STEM,20)

def toe_opening(vertices,faces,zfloor,carpet=False):
    """Follow the shaft through the sloping toe panel and trim."""
    from lc_lib import triangulate
    o=firewall_center()
    p=np.array(vertices)
    x,y=p[:,:2].T
    # Restrict alignment to the left floor grid. The heater drain
    # and shift cutouts carry their own local vertex sets.
    region=(y>286)&(y<436)
    x0=x[region & (x<626)].max()
    x1=x[region & (x>690)].min()
    local=region & (x>=x0)&(x<=x1)
    y0=y[local & (y<315)].max()
    y1=y[local & (y>404)].min()
    local&=(y>=y0)&(y<=y1)
    def edge(mask,axis,sign):
        ids=np.flatnonzero(local&mask)
        return p[ids[np.argsort(sign*p[ids,axis])],:2]
    border=np.vstack((edge((y==y0)&(x<x1),0,1),edge((x==x1)&(y<y1),1,1),
                      edge((y==y1)&(x>x0),0,-1),edge((x==x0)&(y>y0),1,-1)))
    # Project a circular passage onto the local toe-board plane.
    u=unit(np.cross(LS,Z))
    w=np.cross(LS,u)
    offset=0 if carpet else 14
    rim=[]
    for a in np.linspace(0,TAU,40,endpoint=False):
        r=24.65 if carpet else 23.23
        q=o+r*(math.cos(a)*u+math.sin(a)*w)
        k=(zfloor(*q[:2])-offset-q[2])/(1.4*LS[0]+LS[2])
        rim.append((q+k*LS)[:2])
    points,tris=triangulate([border,np.array(rim)],6.)
    left=[face for face in faces if not all(local[i] for i in face)]
    used=sorted({i for face in left for i in face})
    index={k:i for i,k in enumerate(used)}
    verts=[vertices[i] for i in used]
    fs=[tuple(index[i] for i in face) for face in left]
    key=lambda q:(round(float(q[0]),3),round(float(q[1]),3))
    existing={key(q):i for i,q in enumerate(verts)}
    ids=[]
    for a,b in points:
        k=key((a,b))
        if k not in existing:
            existing[k]=len(verts)
            verts.append((a,b,zfloor(float(a),float(b))-offset))
        ids.append(existing[k])
    fs.extend(tuple(ids[i] for i in f[::-1])for f in tris)
    return verts,fs

def crossmember():
    """Stamped tray beneath the steering gear, plus two open arches.

    Approximate section inferred from the removed U.S. 100 frame
    with four round holes across the crown. Keep the DI-14 to 17 rail
    station, the diff mount and the two front lower pivot seats.
    All these vertices drop once with the frame in lc_parts.lower().
    """
    from lc_points import drop
    from lc_frame import sect,hy,hz,XF,K
    def at(x,y,z):return v(x,y,z+drop(x))
    # Stations are lateral position, leading edge, trailing edge,
    # underside and upper shelf. Relief for the LHD pinion is local.
    points=np.array([
      (-359,-291,-114,350.36,373),
      (-337,-295,-109,350.36,376),
      (-312,-287,-108,350.36,376),
      (-291,-261,-110,350.36,376),
      (-262,-238,-111,350.36,380),
      (-228,-236,-114,350.42,382),
      (-180,-236,-114,350.52,387),
      (-146,-236,-112,350.74,391),
      (-83,-236,-108,351.75,397),
      (  0,-236,-108,352.2,400),
      ( 63,-236,-108,351.2,397),
      (113,-236,-106,350.66,395),
      (124,-229,-106,350.61,392),
      (131,-211,-104,350.55,388),
      (143,-192,-104,350.5,381),
      (160,-188,-104,350.41,377),
      (185,-192,-104,350.38,374),
      (218,-202,-104,350.36,372),
      (242,-223,-104,350.36,375),
      (262,-238,-107,350.36,376),
      (291,-261,-110,350.36,376),
      (312,-287,-108,350.36,376),
      (337,-295,-109,350.36,376),
      (359,-291,-114,350.36,373)],float)
    rows=[]
    for y in sorted(set(np.linspace(-359,359,41))|set(points[:,0])):
        front,back,low,high=(np.interp(y,points[:,0],values)for values in points.T[1:])
        # Low front flange runs under the housing and the rack boots.
        ridge=max(front+6,-181 if y<130 or y>246 else -151)
        peak=min(ridge+20,back-12)
        # Roll down the boot shelf beyond both mounting pads. This
        # clears the lowest corrugation at steering lock and full droop.
        shelf=359.21-2.75*min(1,max(0,(abs(y)-239)/32))
        rows.append([at(x,y,z)for x,z in (
           (front,low+3),(front+1,low+1),(front+3,low),(back-6,low),
           (back-1.7,low+1.61),(back,low+5.5),(back,high-5),
           (back-1.34,high-1.61),(back-5,high),(peak,high),(peak-6,high-3),
           (ridge+4,shelf+3.16),(ridge,shelf+.41),(ridge-3.4,shelf),
           (front+2,shelf),(front,shelf-1.89))])
    tray=loft('member',rows,COAT,'Frame',sharp=34)
    for x,y,r in ((-148,-104,16.28),(-147,-26,17.36),(-146,54,16.3),(-128,167,17.98),
                  (-132,-146,5.2),(-130,96,5.2),(-208,-138,6.26),(-208,22,6.5)):
        drill(at(x,y,380),Z,r,-50,45,tray,n=32 if r>10 else 16)
    for side in (-1,1):
        for a,b in ((-302,-270),(-163,-111)):
            sections=[]
            for z,inside,outside,width in ((351,322,355,1.2),(358,316,363,1.16),
                        (378,323,377,1.02),(401,332,384,.96),(443,345,398,.89),
                        (466,349,407,.93),(482,352,413,1.07),
                        (494,357,418,1.23),(503,362,424,1.38)):
                mid=(a+b)/2.
                rad=(b-a)*width*.5
                sections.append([at(x,side*y,min(z,502.04+.0146*(x+267)))
                      for x,y in rrect(mid-rad,mid+rad,inside,outside,7)])
            loft('arch foot',sections,COAT,'Frame')
        # Bridge above the bellows. Land the top face on the bottom
        # of the frame rail without covering the inner wall.
        rows=[]
        for x in (-318,-310,-294,-257,-188,-137,-110,-96):
            _,inner,_,btm=sect((x-XF)/K+1260)
            shelf=hz(btm)-drop(x)-.21
            start=hy(inner)-30
            lower=474 if x<-274 or x>-160 else 483
            rows.append([at(x,side*y,z)for y,z in rrect(start,start+67,lower,shelf,5.88)])
        bridge=loft('arch bridge',rows,COAT,'Frame')
        for x in (-289,-137):drill(at(x,side*392,487),Y,7.44,-53,53,bridge,n=18)
