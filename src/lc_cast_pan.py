"""2UZ-FE No.1 pan, pickup, oil pump bolt map and the three sealing faces.

RM000000SJW002X 1 to 5, RM000000SMG003X plate 9. Bolt groups follow the
installed views. The shapes of the webs and the offsets away from them are
estimated. The front of the engine is negative X. Never measure this model
to choose bolts or place sealant. Use the illustrated procedure.
"""
import math
import numpy as np
from lc_lib import part,tube,box,lathe_v,lathe_x,loft,bolt,prism,cut,offset,ccw,curve
from lc_shields import stamp,outline,circle
from lc_lube import rim_pattern,hollow,port
from lc_engine import BOLT,EZ,ALU
from lc_frame import turn,rrect
from lc_mat import mat,RUBBER,STEEL,DARK,BLACK
G='Engine'
DOWN=(0,0,-1)
UP=(0,0,1)
FWD=(-1,0,0)
CAST=mat('Oil pan casting',(141,140,135),.78,.54)
SIEVE=mat('Pickup mesh',(121,119,110),.63,.37)
FIPG=mat('Oil pan joint',(28,27,26),.01,.5)
S=EZ(701)
T=597.85
F=S+9.2
# A and D have the small heads. C passes through the deep bosses.
# The two nuts sit behind the B bolts on the long rails.
PATTERN=[(a,x,s*y) for a,x,y in
    (('A',-262,103),('A',-289,37),('B',-214,118),('B',-160,125),
     ('B',-98,141),('B',-26,141),('N',61,141),('C',138,141),
     ('C',190,135),('D',225,44)) for s in (1,-1)]
# Six mounting pads are cast into short reinforcing ribs.
BP=[(-42,50),(-38,-51),(94,84),(113,-55),(69,-81),(53,81)]
FLANGE=[(-266,-57.4),(-259,-24.6)]
STRUT=[(10,72),(94,-44)]

def barrel(name,x,y,z0,z1,r,hole,metal=CAST):
    lathe_v(name,(x,y,z0),[(hole,0),(r-.8,0),(r,1),(r,z1-z0-.9),
        (r-.8,z1-z0),(hole,z1-z0),(hole,0)],metal,G,20)

def block_seats():
    for a,x,y in PATTERN:
        if abs(y)<120 or x>200:continue
        s=math.copysign(1,y)
        box('boss web',(x-12,min(y,s*115),598),(x+12,max(y,s*115),618),CAST,G,1.1)
        barrel('oil pan seat',x,y,598,621,10.9,3.33)

def upper():
    rail,edge,opening=rim_pattern()
    with part('No.1 oil pan',G,'traced',40,out=DOWN,
              move='No.2 oil pan; Oil pan baffle plate; Oil dipstick guide'):
        # Open cast shell. At the block the machined rail carries all
        # twenty fastening positions. Keep the rear end flush at x=243.
        lip=outline([(-299,-66),(-276,-119),(-239,-133),(-170,-138),
                     (-113,-153),(174,-153),(203,-145),(216,-125),
                     (242,-111),(242,111),(216,125),(203,145),(174,153),
                     (-113,153),(-170,138),(-239,133),(-276,119),(-299,66)],14,5.8)
        cavity=np.array(rrect(-278,204,-96,96,21,6))
        stamp('top rail',lip,[cavity]+[circle(x,y,3.7 if a in 'AD' else 4.7,n=16)
              for a,x,y in PATTERN],lambda x,y:T-10,10,ALU,8,group=G)
        # Vary the depth of the lower casting rather than closing the
        # opening all the way across the No.2 pan.
        # Plan form of the low portion. The short front bank bolts are
        # exposed beside the neck. Only the rear bowl spans the full width.
        def footprint(xa,xb,wall,widen):
            # Place the rising edges outside the irregular O-shaped
            # lower stamping, whose left and right rims differ.
            return ccw([(xa,0),(xa,65),(xa+16,wall-4),(xa+41,wall),
                (-136,wall),(-96,wall),(-69,wall+4),(-54,widen-9),
                (-26,widen),(xb-24,widen),(xb,widen-23),(xb,-widen+23),
                (xb-24,-widen),(-96,-widen),(-114,-widen+7),(-135,-wall-6),
                (-151,-wall),(-187,-wall),(xa+41,-wall),(xa+16,-wall+4),(xa,-65)])
        base=footprint(-272,214,92,134)
        stamp('cast floor',base,[opening]+[circle(x,y,3.32,n=13) for x,y in rail],
              lambda x,y:S,9.2,CAST,7,group=G)
        # Thick side and end webs. There is room under the front flanges
        # for the 22 and 25 mm bolts. The long C and nut columns run down
        # the lobes at the rear. The pickup passes through the open center.
        def section(z,a,b,wall,outer):
            p=footprint(a,b,wall,outer)
            return np.c_[p,np.full(len(p),z)]
        rings=[section(F-.25,-272,214,92,134),
               section(F+6,-272,213,94,132),
               section(F+27,-272,212,98,114),
               section(T-14,-281,212,100,108),
               section(T-9.95,-282,212,100,108),
               section(T-9.95,-277,204,92,99),
               section(F+27,-272,204,90,105),
               section(F+6,-265,205,86,122),
               section(F-.25,-265,206,84,124)]
        loft('cast shell',rings+[rings[0]],CAST,G,caps=False)
        # Hollow the long bolt paths, including the boss through the
        # taper of the shell. The bolts and studs are built afterwards.
        for a,x,y in PATTERN:
            if a in 'CN':
                barrel('bolt column',x,y,S+1,T-5,10.1,4.7)
                s=1 if y>0 else -1
                box('buttress',(x-6,min(s*102,s*138),F-3),
                     (x+6,max(s*102,s*138),T-6),CAST,G,1.9)
                cut(tube('drill',[(x,y,S-3),(x,y,T+6)],4.53,STEEL,G,20))
        for (x,y),(a,b) in zip(BP,[(-42,82),(-43,-82),(98,115),(153,-55),(69,-120),(53,120)]):
            barrel('baffle boss',x,y,S-2,F+3,7.6,3.4)
            # Slot ribs under the edge of the opening carry the six pads.
            d=np.array([a-x,b-y,0.]); d/=np.linalg.norm(d)
            tube('bolt rib',[np.array([x,y,S+4.8])+d*5,(a,b,S+4.8)],
                  5,CAST,G,10,False,(.86,1.1))
        for a,x,y in PATTERN:
            r=3 if a in 'AD' else 4
            # A is 22, B 25, C 60, D 35, per the code view in step 3.
            height={'A':10,'B':10,'C':T-S-1,'D':20,'N':T-S-1}[a]
            z=T-height
            if a=='D':
                barrel('rear pad',x,y,z,T-9.7,9.4,3.7)
            lathe_v('shank',(x,y,z),[(.1,-.5),(r-.1,-.5),(r-.1,height),(.1,height)],STEEL,G,14)
            if a=='N':
                turn('nut',(x,y,z),DOWN,[(0,4),(.2,8.6),(1.8,8.6),(2.1,7.2),
                      (7.4,7.2),(7.9,6.6),(7.9,4)],BOLT,6)
                turn('stud',(x,y,z),DOWN,[(0,.1),(0,3.8),(11,3.8),(11.5,3), (11.5,.1)],STEEL,14)
            else:
                bolt((x,y,z),r*2,'z',-1,G,BOLT,'bolt '+a)
            if a in 'BCN':
                # Raised ribs tie each pad to the wall of the casting.
                s=1 if y>0 else -1
                if a in 'CN':
                    tube('fin',[(x-7,s*(y*s-5),T-11),(x-24,s*124,F+16),
                         (x-30,s*129,F+1)],2.4,CAST,G,8)
                else:
                    w=132 if x>-120 else 92
                    tube('rib',[(x+12,s*(100 if w==92 else 107),T-9),
                         (x+16,s*(99 if w==92 else 119),F+21),
                         (x+19,s*(w-1),F)],2.85,CAST,G,8)
        for s in (-1,1):
            for x in (23,94,165):
                turn('casting land',(x,s*120,F+17),(0,s,0),
                  [(0,4.2),(0,11),(11,10.5),(13,8.4),(13,4.2)],CAST,20)
            # The dipstick guide has its own port and stay on the left.
            # There is no oil-level warning sensor or connector on this build.
            for x in (160,):
                box('shelf',(x-9,min(s*132,s*124),F-2),(x+9,max(s*132,s*124),F+4),CAST,G,1.4)
        port()

def pickup():
    c=(46,0,452)
    flange=outline([(-273,-58),(-269,-63),(-262,-63),(-251,-46),(-251,-23),
                     (-258,-18),(-265,-18),(-275,-39)],6,3.4)
    holes=[circle(-263,-41,9.6)]+[circle(x,y,3.6) for x,y in FLANGE]
    with part('Oil strainer gasket',G,'estimated',34,out=DOWN,move='Oil strainer'):
        stamp('screen inlet seal',flange,holes,lambda x,y:596.8,1.15,FIPG,6,group=G)
    with part('Oil strainer',G,'traced',35,out=DOWN,move='No.1 oil pan'):
        stamp('flange',flange,holes,lambda x,y:593,3.8,STEEL,6,group=G)
        for x,y in FLANGE:
            turn('nut',(x,y,593),DOWN,[(0,3.1),(0,7.35),(1,7.35),(1.8,5.78),
                 (6,5.78),(6,3.1)],BOLT,6)
        path=curve([(-263,-41,593),(-261,-41,580),(-238,-39,557),(-119,-27,551),
             (10,16,553),(42,1,536),(46,0,510),(46,0,474)],7)
        hollow('pickup',path,9.4,10.9,STEEL)
        lathe_v('bell',c,[(40,0),(42,0),(42,8),(16,20),(11,25),(9,24),(14,18),
             (40,6),(40,0)],STEEL,G,44)
        lathe_v('rolled edge',c,[(38.5,.1),(42,.1),(43,1),(43,2.8),
             (42,4),(40.2,4),(40,2),(38.5,2),(38.5,.1)],SIEVE,G,44)
        for a in range(-37,39,3):
            b=math.sqrt(39.8**2-a*a)
            tube('mesh',[(46+a,-b,453.5),(46+a,b,453.5)],.52,SIEVE,G,6)
            tube('mesh',[(46-b,a,454.2),(46+b,a,454.2)],.53,SIEVE,G,6)
        for x,y in STRUT:
            tube('stay',[(46,0,495),(43+(x-43)*.3,.38*y,510),
                 (x,y*.87,591),(x,y,593)],3.4,STEEL,G,12,False,(.5,2.2),(0,0,1))
            barrel('support foot',x,y,592.7,597.9,9.2,3.3,STEEL)
            bolt((x,y,592.7),6,'z',-1,G,BOLT)
    with part('Oil pan baffle plate',G,'traced',32,out=DOWN,move='No.2 oil pan'):
        plate=outline([(-60,-60),(-2,-76),(30,-90),(83,-94),(125,-63),(121,59),
             (102,97),(44,95),(-4,65),(-53,60)],10,4)
        through=[circle(46,0,54,49,52),circle(-28,0,14,8)]
        z=S-4.9
        stamp('baffle',plate,through+[circle(x,y,3.6,n=13) for x,y in BP],
              lambda x,y:z,2.6,STEEL,7,group=G)
        bead=np.linspace(0,math.tau,52)
        tube('rolled mouth',[(46+57*math.cos(a),52*math.sin(a),z) for a in bead],
              1.3,SIEVE,G,9)
        for j,(x,y) in enumerate(BP):
            if j<2:
                turn('nut',(x,y,z),DOWN,[(0,3),(0,7),(1,7),(1.5,5.8),
                      (5.8,5.8),(5.8,3)],BOLT,6)
                turn('stud',(x,y,z),DOWN,[(-5,.1),(-5,2.94),(8,2.94),(8,.1)],STEEL,12)
            else:bolt((x,y,z),6,'z',-1,G,BOLT)
