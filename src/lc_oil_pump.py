"""2006 Land Cruiser 2UZ-FE front oil pump, 15100-50040.

RM000000PXQ002X exploded view, RM000000SJW002X steps 1 to 2, PXR002X,
SJY002X, SJX002X and PXS002X. The relief valve has a threaded plug.
The gallery position, two pickup studs, ribs and cover follow pump photos.
The casting, depths, rotor profiles, flats and spring pitch are schematic.
Coordinates in mm, +X toward transmission. View cover from the block side.
"""
import math
import numpy as np
from lc_lib import part,cut,box,mesh,prism,tube,loft,lathe_x,triangulate,fillet,bolt
from lc_mat import mat,STEEL,DARK,RUBBER
from lc_frame import turn
from lc_shields import circle,outline
from lc_engine import BOLT,CZ,ALU
from lc_gerotor import E,SHELL,contours
from lc_cast_pan import CAST,FLANGE,G,FWD,UP,DOWN

AFT=(1,0,0)
PLATE=mat('Pump backing plate',(148,140,129),.79,.39)
STEEL2=mat('Ground pump rotor',(146,147,140),.82,.3)
DARK2=mat('Pump matchmark',(44,46,46),.32,.44)
ZINC=mat('Relief plug',(143,129,79),.68,.35)
RED=mat('Front seal lip',(58,43,38),0,.56)
SCREWS=[(75,0),(57,31),(24,51),(-16,54),(-49,23),(-52,-17),
         (-13,-51),(31,-54),(75,-30),(40,-24)]
BACK=-253.48
FRONT=-257.62
RELIEF=(-267.2,55.6,598.)
OIL_PORT=(-253.12,0,753)
def yz(y,z,x):
    return np.stack([x,y,z],axis=-1)

def shell(n,p,bores,x0,x1,m,step=8):
    # Flat milled faces with all through openings, including triangular
    # webs between adjacent holes, in a single triangulation.
    a,f=triangulate([p]+bores,step)
    l=len(a)
    v=np.vstack([np.c_[np.full(l,x),a[:,0],CZ+a[:,1]] for x in (x0,x1)])
    edge=set()
    for face in f:
        for i,j in zip(face,face[1:]+face[:1]):
            if (j,i) in edge:edge.remove((j,i))
            else:edge.add((i,j))
    faces=[t[::-1] for t in f]+[tuple(k+l for k in t) for t in f]
    faces.extend((i,j,j+l,i+l) for i,j in sorted(edge))
    mesh(n,v,faces,m,G,42,recalc=True)

def flats(r,w):
    a=math.asin(w/r)
    t=np.r_[np.linspace(-a,a,27),np.linspace(math.pi-a,math.pi+a,27)]
    return np.c_[r*np.cos(t),r*np.sin(t)]

def nose(m):
    # The seal runs on the round shoulder. Two opposing flats drive
    # the inner rotor. Both the crankshaft and rotor turn about CZ.
    lathe_x('seal land',(0,0,CZ),[(18.45,-280.94),(21.24,-280.94),
        (21.46,-280.56),(21.46,-266.84),(18.45,-266.84),(18.45,-280.94)],m,G,68)
    prism('oil pump drive',flats(21.46,19.48)+[0,CZ],-266.86,-253.3,m,G,0,False,yz)

def arrow(y,z):
    prism('triangle',np.array([(y-1.6,z+1.26),(y+1.58,z+1.26),(y,z-1.4)])+[0,CZ],
          -257.683,-257.658,DARK2,G,0,False,yz)

def rotors():
    inside,outside=contours()
    z0,z1=-266.76,-257.68
    with part('Oil pump drive rotor',G,'estimated',37,out=AFT,move='Oil pump body cover'):
        shell('rotor',inside,[flats(21.62,19.63)],z0,z1,STEEL2,5)
        arrow(0,-27.)
    with part('Oil pump driven rotor',G,'estimated',37,out=AFT,move='Oil pump body cover'):
        shell('annulus',circle(0,E,SHELL,n=168),[outside],z0,z1,PLATE,5)
        arrow(0,-37.5)

def small_screw(y,u):
    p=(BACK,y,CZ+u)
    turn('countersunk screw',p,AFT,[(-4,.2),(-4,2.32),(-2.33,2.32),
         (-.24,4.63),(0,4.63),(.08,4.21),(.08,.12)],STEEL,20)
    for ang in (0,math.pi/2):
        d=np.array([math.cos(ang),math.sin(ang)])
        q=np.array([(a*d+b*d[::-1]*[1,-1]) for a,b in
           ((-3.06,-.54),(3.06,-.54),(3.06,.54),(-3.06,.54))])+[y,CZ+u]
        prism('driver slot',q,BACK+.075,BACK+.116,DARK2,G,0,False,yz)

def cover_shape():
    return outline([(-61,5),(-55,30),(-35,39),(-25,50),(-20,62),(-6,62),
        (2,57),(20,60),(34,56),(44,45),(64,36),(82,12),(83,-33),
        (76,-47),(59,-59),(37,-61),(-17,-60),(-19,-45),(-47,-29),
        (-60,-29)],8,3.9)

def cover():
    with part('Oil pump body cover',G,'traced',37,out=AFT,move='Oil pump'):
        shell('pump cover',cover_shape(),[circle(0,0,23.4,n=72)]
            +[circle(y,z,2.65,n=14) for y,z in SCREWS],FRONT,BACK,PLATE)
        for y,z in SCREWS:small_screw(y,z)
        lathe_x('edge of bore',(0,0,CZ),[(23.35,BACK-.15),(24.2,BACK-.15),
            (24.25,BACK+.11),(23.7,BACK+.18),(23.35,BACK-.15)],STEEL2,G,64)

def seal():
    with part('Front crankshaft oil seal',G,'estimated',36,out=FWD,
              move='Crankshaft timing pulley'):
        turn('seal',(-280.96,0,CZ),AFT,[(0,21.75),(0,29.2),(.38,29.62),
              (6.88,29.62),(7.3,29.2),(7.3,28.36),(1.46,28.1),
              (1.24,24.3),(4.22,22.9),(5.68,21.6),(5.44,21.53),
              (2.7,22.3),(1.36,22.27),(.35,21.57),(0,21.75)],RED,72)
        lathe_x('lip spring',(-276.23,0,CZ),
              [(23.1+.6*math.cos(t),.6*math.sin(t)) for t in np.linspace(0,math.tau,9)],
              STEEL,G,56)
    with part('Oil pump O-ring',G,'traced',24,out=FWD,move='Oil pump'):
        lathe_x('oil gallery seal',OIL_PORT,
            [(9.42+1.73*math.cos(t),1.73*math.sin(t)-.87)
              for t in np.linspace(0,math.tau,15)],RUBBER,G,32)

def relief():
    p=RELIEF
    with part('Oil pump relief plug',G,'traced',40,out=DOWN,move='Oil pump'):
        turn('plug land',p,UP,[(-1.61,.1),(-1.61,10.1),(-.2,10.1),
               (.01,9.81),(.01,7.54),(7.76,7.54),(8.4,7.2),(8.4,6.3),
               (5.8,6.3),(5.8,.1)],ZINC,28)
        turn('hex head',p,DOWN,[(1.48,.1),(1.48,10.9),(5.9,10.9),
               (6.5,10.04),(6.5,.1)],ZINC,6)
        turn('recess',p,DOWN,[(6.47,.14),(6.47,8.26),
               (6.77,8.26),(6.77,7.81),(6.48,7.81)],ZINC,26)
        for i in range(5):
            turn('thread',p,UP,[(.24+1.48*i,7.45),(.88+1.48*i,8.04),
                 (1.35+1.48*i,7.54)],ZINC,24)
    with part('Oil pump relief spring',G,'traced',40,out=DOWN,move='Oil pump relief plug'):
        tube('spring',[(p[0]+5.05*math.cos(k*math.tau*10),
            p[1]+5.05*math.sin(k*math.tau*10),p[2]+6.9+27.7*k)
            for k in np.linspace(0,1,212)],1.04,STEEL,G,8,transport=True)
    with part('Oil pump relief valve',G,'traced',40,out=DOWN,move='Oil pump relief spring'):
        turn('valve',p,UP,[(32.72,6.24),(32.72,7.41),(33.13,7.85),
            (39.33,7.85),(39.63,7.47),(40.1,5.64),(44.36,5.64),
            (44.81,7.47),(45.23,7.85),(48.43,7.85),(48.86,7.55),
            (48.86,2.11),(49.41,1.68),(49.41,.12),(35.74,.12),(35.74,6.24),
            (32.72,6.24)],STEEL2,32)

def housing():
    # The upper edge feeds a single O-ring at the block. The front
    # boss supports the idler, with the pump outlet running diagonally
    # from there to the filter side. No through bore behind the plug.
    from lc_timing import pump_support
    path=outline([(-147,-62),(-141,-47),(-118,-25),(-113,-10),
        (-121,39),(-127,62),(-105,54),(-81,57),(-73,80),(-46,90),
        (-27,98),(-5,107),(14,111),(39,102),(65,104),(76,81),
        (102,40),(117,33),(106,6),(104,-28),(110,-38),(104,-62)],7,5)
    shell('front pump body',path,[circle(0,0,29.7,n=72),circle(0,93,6.8,n=30)],
          -277.12,-266.8,CAST)
    shell('rotor chamber',path,[circle(0,E,SHELL+.289,n=168),circle(0,93,6.8,n=30)],
          -266.81,-257.75,CAST)
    # Milled relief bore. The blind end is cast into the pressure side.
    turn('pressure gallery',RELIEF,UP,[(0,8.25),(0,9.48),(1,9.48),
         (48,9.48),(52,9.3),(52,8.25),(0,8.25)],CAST,28)
    cut(tube('bore',[(RELIEF[0],RELIEF[1],595),(RELIEF[0],RELIEF[1],650)],
             8.14,CAST,G,32))
    # The pickup enters from the vehicle right, the relief plug on the left.
    box('inlet seat',(-274,-64,598),(-253.55,-22,612),CAST,G,1.55)
    cut(tube('suction bore',[(-263,-41,596),(-263,-41,616)],9.62,CAST,G,32))
    for x,y in FLANGE:
        turn('stud',(x,y,598),DOWN,[(0,.1),(0,3),(15.5,3),(16,2.35),(16.5,.1)],STEEL,16)
    # Front pad for the radial oil seal and two curved windows behind
    # the rotor set. Windows are illustrative, not a flow section.
    lathe_x('shoulder',(0,0,CZ),[(29.65,-280.98),(34.55,-280.98),
         (40.47,-277.4),(47.8,-272),(50,-266.88),(22.95,-266.88),
         (22.95,-273.38),(29.65,-273.38),(29.65,-280.98)],CAST,G,72)
    for s in (-1,1):
        u=np.linspace(-1.2,1.2,22)
        q=np.vstack([np.c_[s*r*np.cos(t),CZ+E+r*np.sin(t)]
                     for r,t in ((36.3,u),(30.75,u[::-1]))])
        prism('kidney port',q,-266.86,-266.79,DARK,G,0,False,yz)
    pump_support()
    # Rear sealing lands leading up to the block gallery.
    turn('outlet',OIL_PORT,FWD,[(.12,6.76),(.12,7.54),(2.82,7.54),
        (2.82,11.38),(.12,11.38),(.12,16),(7.32,16),(8.18,6.76),(.12,6.76)],
        ALU,34)
    for s in (-1,1):
        pts=[(s*y,CZ+u) for y,u in [(14,96),(33,92),(65,75),(98,41),(93,10),
              (95,-30),(91,-58),(78,-58),(85,6),(83,36),(57,62),(24,81),(14,81)]]
        prism('block land',fillet(pts,5),-258.1,-253.27,ALU,G,0,False,yz)
    # The machined foot meets four M6 pan bolts.
    for x,y in [(-289,-37),(-289,37),(-262,-103),(-262,103)]:
        box('pan seat',(x-8,y-6.8,598),(max(x+8,-269),y+6.8,611),CAST,G,1.4)
        turn('thread seat',(x,y,598.1),UP,[(0,3.36),(0,7.25),(9,7.17),
                 (11,7.04),(11,3.36)],ALU,20)
    box('pan flange',(-297,-55,598),(-277,55,607),CAST,G,2.1)
    for s in (-1,1):
        tube('pan flange',[(-287,s*47,603),(-285,s*72,603),(-263,s*96,603)],
             5.12,CAST,G,9,False,(1.92,1.07),(0,0,1))
    # Machined seal surround and stiffening ribs. The deep arched rib
    # on the front of the casting carries two small recessed bosses.
    a=np.linspace(-.46,3.92,38)
    for r0,r1 in ((44,46.4),(49,51.2)):
        loft('arch',[[(-276.6+u,r*math.cos(q),CZ+r*math.sin(q)) for r,u in
             ((r0,0),(r0-.06,-3.2),(r1,-3.2),(r1+.1,0))] for q in a],CAST,G)
    for u,v in [(-18,48),(27,43),(-76,4),(69,1),(-31,-52)]:
        lathe_x('pocket',(0,u,CZ+v),[(3.1,-280),(6.77,-280),(7.43,-276.1),
             (6.1,-270),(3.1,-270),(3.1,-280)],ALU,G,20)
        lathe_x('counterbore',(0,u,CZ+v),[(.1,-277.42),(3.3,-277.42),(3.3,-277),(.1,-277)],DARK2,G,18)
    for y,z,y1,z1 in [(-18,50,-27,88),(-72,5,-104,5),(-99,-2,-105,-46),
                   (-75,42,-113,43),(-29,-54,-66,-51),(-118,-17,-132,-52),
                   (29,39,49,31),(45,-28,61,-44),(47,22,74,32)]:
        tube('fin',[(-275,y,CZ+z),(-275,y1,CZ+z1)],3.2,CAST,G,8,False,(.62,1.1))
    fasteners()
    # The lower charge bracket crosses the outer right wing. Recess
    # the casting locally under the tensioner mounting shelf.
    cut(box('lower pad',(-272.62,-168,597),(-250,-121.8,614.66),CAST,G))
    cut(box('shelf seat',(-286,-121,677.81),(-276.8,-66,686.16),CAST,G))
    # The rear face of the second idler's spacer seats on this boss.
    cut(tube('seat',[(-292,62.5,754.5),(-275.84,62.5,754.5)],16.89,ALU,G,36))

def fasteners():
    # Fastener codes from RM000000SJW002X step 1, with C as the long
    # projecting stud and E the internal hex fastener.
    fast=[('A',-109,-8),('C',-119,51),('D',-75,32),('A',-88,65),
          ('A',-26,94),('A',30,95),('E',94,28),('B',96,-50)]
    for a,y,u in fast:
        z=CZ+u
        size=10 if a in 'CD' else 8
        p=(-273.2 if a=='D' else -278.4,y,z)
        if a=='D':
            cut(tube('recess',[(-285,y,z),(-272.93,y,z)],10.86,CAST,G,24))
        turn('cast pad',p,FWD,[(-23,.1),(-23,11.1),(-2,10.7),(0,9.5),(0,.1)],CAST,22)
        if a=='C':
            box('boss web',(-276,-120,z-8),(-255,-69,z+9),CAST,G,3)
            turn('stud',p,FWD,[(0,.1),(0,4.85),(61,4.85),(62,4.3),(62,.1)],STEEL,16)
            turn('hex shoulder',p,FWD,[(0,4.8),(0,9.55),(1.7,9.55),(2,8.1),
                 (8.3,8.1),(8.3,4.8)],BOLT,6)
            for j in range(11):
                turn('thread',(-324-1.45*j,y,z),FWD,[(0,4.72),(.48,5.24),
                     (1,4.72)],STEEL,15)
        elif a=='E':
            turn('socket bolt',p,FWD,[(0,.1),(0,6.4),(7,6.4),
                      (8,5.6),(8,.1)],BOLT,22)
            cut(turn('hexagon',p,FWD,[(3,.1),(3,3.464),(10,3.464),(10,.1)],BOLT,6))
        else:
            bolt(p,size,'x',-1,G,BOLT,'bolt '+a)

def pump():
    with part('Oil pump',G,'traced',40,out=FWD,
          move='Timing belt; Crankshaft timing pulley; No.1 oil pan; Oil strainer; Crankshaft position sensor'):
        housing()
    seal()
    cover()
    rotors()
    relief()
