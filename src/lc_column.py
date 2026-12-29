"""US LHD column and driver's footwell. RM0010U BYC002X / A40000X
and 1961000X. The four switch connectors follow EM0011U C16 to 19, A14
is the 6-way position sensor on the accelerator. Cross sections, details
and the hidden cable fan are illustrative. All SRS parts remain sealed.
"""
import math
import numpy as np
from lc_lib import part,box,loft,tube,pipe,bolt,lathe_x,lathe_v,fillet,mesh
from lc_frame import turn
from lc_mat import mat,BLACK,DARK,RUBBER,STEEL,SATIN
from lc_controls import label,INK,PRINT,TRIM
from lc_connectors import frame,collar,blank,SHELL,LOCK
G='Cabin'
S='Steering'
DIE=mat('Column switch molding',(53,51,49),0,.48)
PVC=mat('Soft pedal rubber',(37,36,34),0,.79)
HEEL=mat('Footwell heel pad',(159,142,118),0,.90)
PULL=mat('Release lever trim',(174,153,128),0,.55)
ADAPTER=mat('Throttle sensor bracket',(127,127,121),.61,.53)
AX=np.array([math.cos(.42),0,math.sin(.42)])
LEFT=np.array([0,1.,0])
UP=np.cross(AX,LEFT)
def p(y,z,d):
    return np.array([1235,370,1105.])+AX*d+LEFT*y+UP*z
def cb(name,y,z,d,w,h,l,m,r=3):
    line=fillet([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r,3)
    loft(name,[[p(y+a,z+b,d+e) for a,b in line] for e in (-l/2,l/2)],m,G,sharp=40)
def screw(q,d):
    turn('screw',q,d,[(0,0),(0,5),(1,5),(2,4),(3,2),(3,.1)],STEEL,12)
    turn('head',q,d,[(2.9,.1),(2.9,1.8),(3.1,1.6),(3.1,.1)],DARK,6)
def plug(code,y,z,d,w,h):
    # Seen from the harness side, the cavity pattern mirrors the EWD
    # mating face. The terminal diagrams, not these surfaces, give IDs.
    f=frame(p(y,z+.93,d),LEFT,AX)
    for a,b,k,m in ((-21,-14,1.06,DIE),(-14,-11,1.04,LOCK),(-11,-3,1,SHELL),(-3,0,.95,LOCK)):
        collar(f,code,a,b,w*k,h*k,2.7,m)
    blank(f,code,w-3,h-3,.1)
    cb('latch',y,z+6,d+h/2+1,9,9,3,DIE,1)
def switches():
    # The carrier sits inside the two stalk cassettes and under the
    # reader module. Its four plug faces follow the harness anchors.
    with part('Combination switch',S,'estimated',27,out=tuple(AX),
             move='Steering wheel; Steering column cover; Upper steering column cover'):
        turn('carrier',p(0,0,-121),AX,[(0,16),(0,25.5),(4,26.55),(9,26.55),
              (36,26.55),(38,28),(41,28),(41,16)],DIE,32)
        turn('cancel cam',p(0,0,-88),AX,[(0,11),(0,19),(3,19),(6,16),(9,16),(9,11)],SHELL,24)
        for y,z in ((22,20),(-22,20),(0,-32)):
            cb('ear',y,z,-88,13,12,9,DIE)
            screw(p(y,z,-83),AX)
        for s in (-1,1):
            cb('socket',s*26,-1,-101,8.8,34,30,PRINT)
            for h in (-12,12):
                cb('guide',s*27.8,h,-95,11.6 if h>0 else 4.8,3,26,DIE,1)
        plug('C17',-14,-43,-109,27,14)
        plug('C18',13,-43,-94,24,13)
    with part('Steering angle sensor',S,'estimated',30,out=(0,0,1),move='Combination switch'):
        cb('reader',1,34,-110,44,14,21,PRINT)
        cb('cap',1,41,-108,38,3,17,DIE,1)
        pipe('lead',[p(-21,36,-111),p(-32,34,-119),p(-42,17,-128),
             p(-42,-15,-128),p(-28,-30,-124),p(-16,-37,-118.6)],2.1,BLACK,G,8,False,7)
    with part('Tilt and telescopic switch',S,'estimated',30,out=(0,1,0),move='Steering column cover'):
        cb('body',46,-25,-127,22,18,22,PRINT)
        cb('stem',60,-29,-124,11,7.5,9,DIE)
        cb('tip',70,-29,-124,14,15,19,BLACK,5)
        label('TILT',p(70,-29,-114),3,11,INK,-LEFT,UP)
        for h in (-5,5):tube('ridge',[p(67,-29+h,-114),p(72,-29+h,-114)],.65,DIE,G,7)
        tube('lead',[p(42,-26,-133),p(31,-31,-132),p(13,-36,-121),p(-5,-36,-118.6)],2,BLACK,G,9)
        screw(p(45,-26,-115),AX)
    for s,who,code in [(1,'Headlight dimmer switch','C16'),(-1,'Wiper and washer switch','C19')]:
        with part(who,S,'estimated',28,out=(0,s,0),move='Steering column cover; Upper steering column cover'):
            cb('body',45*s,4,-102,22,36,36,DIE,6)
            cb('rear cap',45*s,4,-119,21,33,4,PRINT)
            plug(code,43*s,-27,-102,23,16)
            for z in (-11,20):
                cb('tab',47*s,z,-89,14,13,9,BLACK)
                screw(p(47*s,z,-84),AX)
            tube('stem',[p(s*y,z,d) for y,z,d in [(49,6,-106),(71,11,-107),
                (95,22,-104),(114,28,-103),(125,31,-102)]],
                [10,8.3,7.3,7.5,8.5],DIE,G,15)
            a=p(s*116,29,-103)
            u=s*LEFT+.12*UP+.05*AX
            u/=np.linalg.norm(u)
            turn('collar',a,u,[(0,1),(0,8),(2,10),(12,10.7),(12,1)],BLACK,22)
            for start,end,r,m in [(12,26,11.2,PRINT),(26.6,36,11.5,DIE),(36.8,67,12.2,DIE)]:
                turn('grip',a,u,[(start,1),(start,r-1.1),(start+1,r),(end-2,r+.2),
                            (end,r-1),(end,.1)],m,28)
            for t in (12,25.7,36.5,64):
                turn('mark',a,u,[(t,10.9),(t,11.8),(t+.6,11.8),(t+.6,10.9)],SATIN,24)
            for t in range(28,36,2):
                turn('groove',a,u,[(t,11),(t,11.8),(t+.8,11.8),(t+.8,11)],BLACK,20)
            for word,v,w,size in ([('AUTO',4,51,3.9),('OFF',-3.4,52,3.8),('FOG',0,18,3)] if s>0
              else [('REAR',4,52,3.5),('PULL',-3,52,3.3),('INT',0,18,3.6)]):
                label(word,a+u*w+AX*(11.8 if w<30 else 12.35)+UP*v,size,18 if w>30 else 10,INK,-LEFT,UP)
def covers(m):
    """Two stalk reliefs, one tilt-switch window, pair of wheel-end screws
    and one bottom screw. RM000001BYC002X plate 2, 8NM004X §§4 to 5.
    Sections fitted to the meter, column and hard shell of each plug.
    The dimensions of the molded skirts and ribs are estimates in mm.
    """
    from lc_plenum import drill
    lower='Steering column cover'
    # Axis station, half width, roof and undertray depths, stalk relief.
    sec=((-140,61.4,49,72,0),(-130,61.8,51,71.8,0),(-118,62,54,68,0),
         (-117,62,55,67,.50),(-114,62,56,66,.8),(-110,62,56,65,.97),
         (-106.5,62,56,64,1),(-103,62,56,64,.97),(-99,62,56,64,.8),
         (-96,62,55,64,.48),(-95,62,55,64,0),(-91,62,55,63,0),
         (-84,61.6,54,60,0),(-81,60.4,53,57,0),(-78,59,52,55,0),
         (-74,57.4,51,54,0),(-72.7,57.1,50.5,53,0))
    for s,name in [(-1,lower),(1,'Upper steering column cover')]:
        with part(name,S,'estimated',32,out=tuple(UP*s),
               move='Steering wheel' if s<0 else lower):
            v=[]
            for inner in (0,1):
                arcs=[]
                for d,w,roof,tray,f in sec:
                    h=(roof if s>0 else tray)-inner*1.65
                    w-=inner*1.65
                    edge=1.1+f*(19.5 if s>0 else 3)
                    # Side facets also define the window through the LH skirt.
                    zz=[edge,*np.linspace(edge,23.7,4)[1:],34.3,39,43]
                    def arc(z):return w*max(0,1-(z/h)**4)**.25
                    half=[(arc(z),z) for z in zz]
                    for y in np.linspace(arc(43),0,13)[1:]:
                        half.append((y,h*(1-(y/w)**4)**.25))
                    pts=[(-y,z) for y,z in half]+list(reversed(half[:-1]))
                    row=[]
                    for y,z in pts:
                        # The right-hand lip follows the ignition casting.
                        # Keep the roof aft of the bottom instrument lens.
                        taper=max(0,(-118-d)/22)
                        front=max(-132,-124.1-.16*z) if s>0 else -140
                        if y<0:front=max(front,-140+16*min(1,(-y/34)**2))
                        row.append((y,s*z,d+(front+140)*taper))
                    arcs.append(row)
                # The annular return surrounds the spiral cable without
                # closing the center opening or crossing the opposite rim.
                lip=[]
                for y,z,d in arcs[-1]:
                    a=40.9/math.hypot(y,z)
                    lip.append((y*a,s*max(.85,abs(z*a)),-71.7-1.65*inner))
                arcs.append(lip)
                v.extend(p(*q) for row in arcs for q in row)
            n=len(arcs[0])
            size=n*len(arcs)
            faces=[]
            border={}
            for i in range(len(arcs)-1):
                for j in range(n-1):
                    if s<0 and i==1 and j==n-5:continue
                    k=i*n+j
                    face=(k,k+1,k+1+n,k+n)
                    faces.extend((face,tuple(size+k for k in face[::-1])))
                    for a,b in zip(face,face[1:]+face[:1]):
                        if (b,a) in border:del border[b,a]
                        else:border[a,b]=1
            faces.extend((a,b,b+size,a+size) for a,b in border)
            shell=mesh('column shell',v,faces,m,G,44,False,True)
            for j in (0,n-1):
                tube('seam',v[j:size-n:n],.68,DIE,G,8)
            if s<0:
                for ctr,direction,lateral in ((p(-48,-10,-72),AX,LEFT),
                         (p(48,-10,-72),AX,LEFT),(p(0,-64,-97),-UP,LEFT)):
                    drill(tube('clearance',[ctr+direction*t for t in (-5,5)],2.3,m,G,14),shell)
                    turn('recess',ctr,direction,[(-1,2.4),(-1,5.3),(.05,6),(.6,5.7),
                         (.6,4.9),(.2,4.65),(.2,2.4)],DIE,24)
                    turn('screw',ctr,direction,[(-3.4,.12),(-3.4,1.94),(.25,1.94),
                         (.25,4.2),(1.2,4.2),(1.7,4),(2.1,3.3),(2.25,2),(2.25,.12)],STEEL,20)
                    for axis in (lateral,np.cross(lateral,direction)):
                        tube('drive',[ctr+direction*2.19+axis*t for t in (-2.1,2.1)],.45,BLACK,G,8)

def pedal():
    # RM0000017GK001X prohibits disassembly. The sensor and pedal are
    # a single model part and move together in every inspection state.
    with part('Accelerator pedal with position sensor','Engine electrical','estimated',42,out=(1,0,-.18)):
        box('base',(763,200,844),(775,251,942),ADAPTER,G,4)
        box('sensor enclosure',(770,199,873),(798,248,931),DIE,G,7)
        box('cover',(798,201,877),(803,247,927),BLACK,G,4)
        for x,y,z in [(800,211,930),(782,227,856)]:
            lathe_x('boss',(x,y,z),[(3,-14),(11,-14),(12,0),(3,0)],ADAPTER,G,18)
            bolt((x,y,z),6,'x',1,G,STEEL,'bolt')
        turn('pivot',(785,199,901),LEFT,[(0,.1),(0,15),(3,17),(44,16),(50,13),(50,.1)],DIE,22)
        turn('washer',(785,246,901),LEFT,[(0,.1),(0,11),(4,11),(5,9),(5,.1)],STEEL,20)
        f=frame((783,227,960),(1,0,0),(0,1,0))
        collar(f,'A14',-33,-18,19,27,2.7,DIE)
        collar(f,'A14',-18,0,18,26,2.5,LOCK)
        blank(f,'A14',15.8,24,.2)
        box('detent',(772,220,940),(776,232,955),BLACK,G,2)
        pipe('arm',[(785,248,901),(798,246,859),(805,241,802),(819,236,779),
             (848,226,754),(877,222,723),(892,222,691)],6,STEEL,G,12,False,12)
        def foot(d,x,y):
            return (884+d-.42*x,222+y,707+x)
        loop=fillet([(-66,-25),(-66,25),(63,23),(66,-23)],8,5)
        loft('accelerator pad',[[foot(d,x*k,y*k) for x,y in loop]
           for d,k in ((-10,.97),(-7,1),(3,1),(6,.94))],PVC,G,sharp=49)
        for y in range(-17,18,6):
            tube('rib',[foot(6,x,y) for x in (-57,-54,49,57)],1.2,DIE,G,8)
        turn('pad hinge',foot(-10,-12,-21),LEFT,[(0,1),(0,6),(42,6),(42,.1)],DIE,14)
def rest():
    with part('Foot rest','Pedals','estimated',34,out=(1,0,0)):
        def toe(x,y,d):
            return (871+.67*x+d,611+y,703-x*.85+.76*d)
        loop=fillet([(-90,-47),(-90,47),(91,52),(91,-52)],8,4)
        loft('support',[[toe(x*k,y*k,d) for x,y in loop]
           for d,k in ((-19,1),(-8,1),(-4,.98),(1,.91))],BLACK,G)
        for u in np.arange(-78,80,6):
            for r in (-1,1):
                tube('tread',[toe(u+r*(-1)**i*3.2,y,1.) for i,y in enumerate(range(-39,42,6))],
                    .87,PVC,G,6)

def releases(surface):
    # Adjacent recessed pulls under the driver switches. Viewed from
    # the seat, fuel is on the left and the hood pull is to its right.
    for y,word,name in ((664,'FUEL','Fuel lid release lever'),(626,'HOOD','Hood lock release lever')):
        with part(name,'Trim','estimated',36,out=(1,0,-.6)):
            x=surface(879)
            box('carrier',(x-40,y-17,855),(x-8,y+17,894),DIE,G,3)
            box('pull surround',(x-10,y-18,855),(x+8,y+18,895),PULL,G,4)
            box('recess',(x+3,y-15,860),(x+9,y+15,895),DARK,G,3)
            loft('handle', [[(x+a,b,z) for a,z in
                ((10,893),(13,888),(11,875),(14,872),(11,867),(7,861),(6,893))]
                for b in (y-14,y+14)],PULL,G)
            box('legend window',(x+12.3,y-10.4,875),(x+14,y+10.4,889),DIE,G,1)
            label(word,(x+14.35,y,881),3.5,16,INK,-LEFT,(0,0,1))
            screw((x-19,y,854),np.array([0,0,-1]))
            for a in (-1,1):
                box('spring tab',(x-14,y+a*14-1,857),(x-6,y+a*14+1,882),STEEL,G,.3)
            if word=='HOOD':
                tube('outer sheath',[(956,621,847),(968,622,847),(978,626,866),(993,626,873)],4,BLACK,G,9,transport=True)
def floor(zfloor):
    # Reference vehicle with the loose floor mat removed (driver footwell).
    # Follow the carpet, leaving the pedal sweep clear.
    with part('Driver heel pad','Floor','estimated',39,out=(0,0,1)):
        def loc(x,y,d):return x,y,zfloor(x,y)+d
        lip=fillet([(939,261),(937,465),(925,478),(926,560),(1038,550),
                         (1080,534),(1098,294),(1030,260)],10,5)
        loft('heel pad',[[loc(x,y,h) for x,y in lip] for h in (.03,2)],HEEL,G)
        for x in range(952,1042,6):
            tube('fine rib',[loc(x,y,2.3) for y in (274,426,535)],.61,TRIM,G,6)
    with part('Accelerator heel guard','Floor','estimated',37,out=(0,1,0)):
        def guard(x,y,d):
            return x,y+d,zfloor(x,y)+d*.52
        loft('scuff',[[guard(x,y,1.9) for y in range(133,205,5)] for x in range(828,910,8)],
             HEEL,G,caps=False,closed=False,sharp=42)
        for y in range(142,200,3):
            tube('rib',[guard(x,y,2.7) for x in range(836,906,8)],.72,TRIM,G,6)
