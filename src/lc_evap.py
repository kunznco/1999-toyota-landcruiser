"""2006 US 2UZ-FE vapor system, built in 2005.

RM0010U 7S6001X / 7S3001X, 7S4001X, 7S8001X, early layout and
NCF275U pp. 76 to 79. Functional ports follow the system diagram and
inspection illustrations. Removal and installation swap two tube names.
77740-60450 underbody photos confirm the three-port arrangement.
Offsets, mount sizes and hose bends are illustrative.
"""
import math
import numpy as np
from lc_lib import REG, bolt, box, curve, loft, part, pipe, tube
from lc_mat import BLACK, BRASS, DARK, RESERV, RUBBER, STEEL, mat
from lc_engine import ALU, BOLT, HOSE, PLASTIC
from lc_engine_plugs import connector
from lc_frame import turn

G='Fuel'
X,Y,Z=np.eye(3)
CASE=mat('Canister shell',(27,29,31),.11,.39)
CAP=mat('Molded charcoal housing',(39,41,44),.05,.31)
CLIP=mat('EVAP retainer',(165,65,57),0,.51)
FRAME=mat('E-coated support',(48,49,48),.57,.44)
SEAL=mat('Vapor pump joint',(203,198,180),.08,.57)
CAPG=mat('Service port cap',(30,120,60),0,.5)
P=lambda *a:np.array(a,float)
U=lambda a:np.array(a,float)/np.linalg.norm(a)
HOSE_AB='Canister air hose'
VENT='Fuel tank vent assembly'
CPMC=P(3208,-62,722)

def body(name,c,size,col,b=1.5):
    h=.5*np.array(size)
    box(name,c-h,c+h,col,G,b)
def ring(name,p,d,l,r,m,t=1.6,n=18):
    turn(name,p,d,[(-l/2,r-t),(-l/2,r),(l/2,r),(l/2,r-t)],m,n)
def nipple(p,d,r,length,m=BLACK):
    # Terminate the rigid lip at the line coupling.
    turn('port',p,d,[(0,r-2.2),(0,r+2.3),(2.4,r+2.3),(2.4,r),
         (length-3,r),(length-2,r+.8),(length-.5,r+.8),
         (length,r),(length,r-2.2)],m,18)
def canister(c):
    with part('Charcoal canister',G,'estimated',150,'3 bolts to body',
              '14.7',(0,0,-1),'Spare tire'):
        body('charcoal bed',c,(190,213,59),CASE,8)
        for t in (-57,57):
            body('mold seam',c+[t,0,-29.5],(2.6,205,1.9),CAP,.7)
            body('mold seam',c+[t,0,29],(2.6,205,1.7),CAP,.7)
        for s in (-1,1):
            body('flange',c+[0,107*s,0],(194,6.4,61),CAP,3)
            body('joint bead',c+[0,105*s,0],(197,1.9,63),CASE,.8)
        # A raised pair of outer feet at the port end and a single tab
        # on the opposite end. All three bolts enter from underneath.
        body('canister bracket',c+[0,-102,32],(224,27,3),FRAME,1.2)
        body('bracket return',c+[0,-90,33],(197,2,5),FRAME,.8)
        for s in (-1,1):
            body('mounting web',c+[87*s,-104,14],(13,8,39),BLACK,2)
        body('third foot',c+[4,116,30],(76,30,4),FRAME,2)
        body('gusset',c+[4,111,20],(40,7,22),FRAME,1.8)
        for x,y,z,t in [(-110,-120,30.5,42.8),(110,-120,30.5,36.8),
                        (10,136,28,36.8)]:
            p=c+[x,y,z]
            body('pad',p+[0,0,1.6],(24,23,3.2),FRAME,1.5)
            ring('sleeve',p+.5*(t-z)*Z,Z,t-z,8.7,FRAME,3.7)
            bolt(p,7.5,'z',-1,G,BOLT)
        # Captive harness saddle carried by the canister bracket.
        p=P(3201,-53.7,715.4)
        ring('lead clip',p,U([11.4,-13.6,10.7]),4,6.3,BLACK,1.5,15)
        tube('clamp stay',[P(3205.4,-50,715),P(3207,-43,719),
             P(3201,-37,724),P(3198,-33,729),P(3198,-23,744)],
             2,FRAME,G,7,squash=(1,1.6),transport=True)
        nipple(c+[0,-110,16],-Y,4.7,8)
        turn('pump flange',c+[-46,-110,0],-Y,[(0,6),(0,21),(4,21),
             (5,18),(5,6)],CAP,24)
        turn('valve seat',c+[58,-110,3],-Y,[(0,7),(0,16),(3,16),(3,7)],CASE,20)

def pump(q):
    # NCF275U D13N15 and D13N16. The pressure sensor, motor and vent
    # valve are molded into one service unit, not external solenoids.
    with part('Canister pump module',G,'estimated',150,
              'module on the canister','',(0,-1,0),'Spare tire; Charcoal canister'):
        o=q+[0,0,-2]
        turn('pump neck',o,Y,[(21,6.2),(21,15),(36.7,15),(36.7,6.2)],BLACK,20)
        ring('neck seal',o+32*Y,Y,3.4,16.5,RUBBER,1.5,24)
        body('pump base',o+[0,13,1],(58,24,46),CASE,9)
        body('module seam',o+[0,1,1],(59,5,47),SEAL,7)
        body('pressure sensor',o+[-8,-9,5],(46,19,35),CAP,7)
        body('transducer step',o+[-21,-9,8],(24,16,26),BLACK,5)
        turn('pump motor',o+[16,7,-8],-Y,[(-15,.1),(-15,15),(20,15),
             (24,14),(24,.1)],FRAME,24)
        ring('motor ring',o+[16,0,-8],Y,4.9,15.7,SEAL,1.8,22)
        turn('vent valve end',o+[0,-13,6],X,[(-9,.1),(-9,13),(17,13),
             (19,12.2),(19,.1)],CASE,20)
        turn('vent end cap',o+[0,-13,6],X,[(18,.1),(18,10),(20,10),(20,.1)],SEAL,20)
        nipple(q+[0,-23,4],-Y,7.2,11)
        for s in (-1,1):
            p=o+[s*25,27,s*13]
            body('module ear',p,(12,19,14),CASE,3)
            turn('ear boss',p,-Y,[(-9,2.7),(-9,7),(8,7),(8,2.7)],CAP,14)
            bolt(p-8*Y,5,'y',-1,G,BOLT)
        # Port B on the module side of the short air hose.
        nipple(P(3297,-38,735),Z,3.4,3.5)
        connector('L5','Floor No.3 wire',P(3234,-62,722),-Y,Z,CPMC,25,16,
                  {1:'B-R',2:'BR',3:'L-B',4:'L-R',6:'W-B',8:'L',9:'B-Y'},12)


def refuel(q):
    with part('Refueling valve (ORVR)',G,'estimated',150,'part of the canister',
              '',(0,-1,0),'Spare tire; Charcoal canister'):
        o=q+[0,6,-5]
        turn('diaphragm case',o,Z,[(-20,.1),(-20,15.2),(-16,20),
             (-7,20),(-4,23.3),(1,23.3),(3,21),(15,21),
             (17.6,18),(18,13),(21,11),(21,.1)],CASE,28)
        ring('case bead',o-2*Z,Z,3.5,24.8,CAP,1.7,26)
        turn('outlet',q+[0,18,1],Y,[(0,6),(0,13),(14.9,13),(14.9,6)],BLACK,20)
        nipple(q+[0,-12,4],-Y,7.2,10)
        nipple(q+[0,6,15],Z,3.4,6)
    with part(HOSE_AB,G,'estimated',150,'between ports A and B on the canister',
              '',(0,0,1),'Spare tire; Charcoal canister'):
        path=[(3376,-44,735),(3376,-44,739),(3371,-43,742),(3360,-42,742),
              (3313,-38,742),(3303,-38,742),(3298,-38,741),(3297,-38,738.5)]
        pipe('equalization hose',path,4.4,HOSE,G,12,step=3)
        for x,y,z in ((3376,-44,737),(3297,-38,740)):
            ring('spring band',P(x,y,z),Z,2.5,5.3,STEEL,1,12)

def inlet_filter(q):
    # The filter subassembly includes a hose and an offset upper tab.
    with part('Canister filter',G,'estimated',150,'at the air inlet line',
              '',(0,0,-1),'Spare tire'):
        body('filter bowl',q-[0,2,6],(64,52,30),CASE,6)
        body('filter seam',q+[0,-1,7],(70,57,5),CAP,2)
        body('crimp',q+[0,-1,4],(71,58,2),BLACK,.7)
        body('filter lid',q+[0,-1,13],(66,54,10),CASE,4)
        for k in (-1,1):nipple(q+[14*k,24,0],Y,6,11.9)
        body('support',q+[8,-12,20],(28,35,4),FRAME,1.4)
        body('riser',q+[8,-27,26],(26,3,14),FRAME,1)
        tube('tongue',[q+[8,-27,33],q+[24,-52,33]],1.8,FRAME,G,8,squash=(5,1))
        body('tab',q+[24,-54,33],(19,18,3.6),FRAME,1.6)
        bolt(q+[24,-54,31],6,'z',-1,G,BOLT)

def tank_vent():
    # Separate connection beside the filler hoses. The suction plate for
    # the pump and sender stays in lc_pump.make().
    with part(VENT,G,'estimated',90,'evaporation vent pipe and seal',
              '',(0,0,1),'Fuel tank'):
        p=P(2368,250,547)
        ring('grommet',p+1.3*Z,Z,2.6,20,RUBBER,10,24)
        turn('vent base',p,Z,[(2.5,6),(2.5,18.7),(5,18.7),
             (8,14),(10,11),(10,6)],STEEL,24)
        turn('neck',p,Z,[(7,.1),(7,9),(14,9),(15,7),(15,.1)],CASE,18)
        pipe('vent tube',[p+[0,0,13],p+[6,0,18],p+[16,0,19],
            p+[20,0,22],p+[24,0,27]],6.4,CASE,G,14,step=3)
        ring('joint',p+[21,0,23],P(4,0,5),5,7.8,BLACK,1.5)
        for s in (-1,1):
            turn('pin',p+[0,s*14,4],Z,[(0,.1),(0,2.3),(2,2.3),(2,.1)],BOLT,10)

TIES='Fuel return and EVAP hose clips'
def clips():
    # 221766G and 771712-A cross-reference the 23273C and 77754 runs
    # to PNC 23271J. The catalog gives two clips, not their spacing.
    a=P(-27,394,1051)
    d=U(P(-9,-13,4))
    u=U(P(13,-9,0))
    z=np.cross(d,u)
    with part(TIES,G,'estimated',75,'2 paired clips','',(0.,.65,1)):
        for s in (-1,1):
            p=a+15.5*s*d
            def at(t,x,y):
                return p+d*t+u*x+z*y
            def form(label,outline):
                return loft(label,[[at(j,x,y) for x,y in outline]
                         for j in (-4.3,4.3)],CASE,G,sharp=35)
            for x,r,sign in [(0.,5.91,1),(18.,4.43,-1)]:
                th=np.linspace(-2.2,2.2,27)
                cup=[(x+sign*b*math.cos(t),b*math.sin(t))
                     for b,g in ((r+1.7,th),(r,th[::-1])) for t in g]
                form('snap jaw',cup)
                for k in (-1,1):
                    b=r+.85
                    left=at(-4.35,x+sign*b*math.cos(2.2),k*b*math.sin(2.2))
                    tube('entry bead',[left,left+8.7*d],.92,CASE,G,9)
            form('clip bridge',[(7.15,-1.35),(12.26,-1.35),(12.26,1.35),(7.15,1.35)])

def inline():
    # The molded rectangular chamber is on the engine end of 77754.
    a=P(-66,243,1074)
    body('purge line chamber',a,(23,23,19),BLACK,2.8)
    body('chamber seam',a+P(0,0,-1.6),(24.5,24.5,3.),CASE,.8)
    for k in (-1,1):
        ring('neck collar',a+k*Y*13.25,Y,5,6.9,BLACK,1.7,16)

def service(q,svp):
    # Green-capped early test port. The later production diagram omits it.
    k=np.argmin(np.linalg.norm(q-svp,axis=1))
    a=q[k]
    d=U(q[min(k+1,len(q)-1)]-q[max(k-1,0)])
    u=U(Z-d*d[2]) if abs(d[2])<.96 else U(Y-d*d[1])
    v=U(np.cross(d,u))
    with part('EVAP service port',G,'estimated',80,
              'pre-January 2006 purge-line test fitting','',(0,0,1)):
        ring('tee',a,d,27,8.6,CASE,2.27)
        for s in (-1,1):
            ring('fitting shoulder',a+11.1*s*d,d,3.8,9,BLACK,2)
            ring('hose band',a+18*s*d,d,5,7.4,STEEL,1.05)
            tube('ears',[a+18*s*d+v*6.45,a+18*s*d+v*10],1.2,STEEL,G,6)
        turn('test neck',a,u,[(6,.1),(6,6),(20,6),(20,.1)],BLACK,16)
        turn('service seat',a,u,[(11,5.7),(11,7.5),(16,7.5),(16,5.7)],BLACK,6)
        turn('cap',a,u,[(16,6),(16,8.1),(27,8.1),(30,7),(30,.1)],CAPG,22)
        for t in np.linspace(0,math.tau,14,endpoint=False):
            p=a+8*(math.sin(t)*d+math.cos(t)*v)
            tube('cap knurl',[p+17*u,p+27*u],.53,CAPG,G,5)

def retainer(p,d):
    # A captive U retainer on the air inlet and vent tube couplers,
    # distinct from the purge hose's spring clamp. See RM0000017S6001X.
    turn('tube fitting',p,d,[(0,6.2),(0,10.2),(2,11.2),(7,11.2),(8,10.1),
         (12,10.1),(14,8.4),(20,8.4),(22,7.6),(22,6.2)],BLACK,20)
    v=U(np.cross(d,X));u=np.cross(v,d)
    a=p+d*4
    path=[a+10.6*(u*math.cos(t)+v*math.sin(t)) for t in
          np.linspace(-.29,math.pi+.29,13)]
    tube('lock',path,1.9,CLIP,G,7,squash=(1,1.33),transport=True)
    for s in (-1,1):
        a0=a+10*s*u-3*v
        tube('retainer leg',[a0,a0-3.5*v,a0-5*v-1.4*s*u],2.1,CLIP,G,6)
    tube('retainer bridge',[a-5*u+10*v,a+5*u+10*v],2.6,CLIP,G,6)
def spring(a,d,r):
    ring('spring clamp',a+6*d,d,4.3,r+1.3,STEEL,1.25,16)
    u=U(np.cross(d,Z)) if abs(d[2])<.85 else U(np.cross(d,Y))
    for s in (-1,1):
        q=a+(6+s)*d
        tube('tabs',[q+u*r,q+u*(r+3.9)+s*d],1,STEEL,G,6)
def corrugated(path,r,lo,hi):
    # A single connected ribbed sleeve avoids a mesh per convolution.
    q=curve(path,3.2)
    if hi is None:hi=len(q)
    p=q[lo:hi]
    if len(p)>3:tube('convolutions',p,r+.25+1.24*(np.arange(len(p))%2),CASE,G,11,transport=True)

def line(n,q,r):
    vent=n=='EVAP vent hose, pump module to filter'
    tank=n=='EVAP line, tank to canister'
    fresh=n=='EVAP fresh air line'
    purge=n=='EVAP line, canister to purge valve'
    material=COATED if purge else HOSE
    if purge:
        # V4 port E. Bring the flexible hose over the barb without
        # running a closed end through the nipple or the retaining band.
        q=np.asarray(q,float).copy()
        end=q[-1].copy()
        q[-1]=end+1.75*Y
        turn('V4 sleeve',end,Y,[(-10.27,4.94),(-10.27,6.28),(-1.,6.28),
             (2.6,5.56),(2.6,4.94)],HOSE,24)
        spring(end-10.25*Y,Y,6.31)
        inline()
    pipe('line',q,r,material,G,13,step=6)
    if tank or vent:
        corrugated(q,r,10,-10)
    if fresh:
        corrugated(q[:6],r,7,None)
    if purge:
        # Flexible sections at the canister and under the engine cover.
        p=curve(q,8)
        tube('purge hose',p[:30],r+.5,HOSE,G,12,transport=True)
        tube('purge hose',p[-63:],r+.5,HOSE,G,12,transport=True)
    for i,j in ((0,1),(-1,-2)):
        a=q[i];d=U(q[j]-a)
        if (tank and i==-1) or (vent and i==0):retainer(a,d)
        elif fresh and i==-1:
            turn('air inlet',a,-d,[(-8,4),(-8,7),(-2,7),(2,9),
                 (5,9),(5,6),(-2,4)],BLACK,16)
        elif tank:
            ring('connector',a+6*d,d,12,8.5,BLACK,2.5)
            ring('joint lock',a+3*d,d,3,9.1,CAP,1.5)
        elif not purge or i==0:spring(a,d,r+.5 if purge else r)
COATED=mat('Vapor line coating',(84,80,70),.65,.4)

def rear(c,cp,rf,fi):
    canister(c)
    pump(cp)
    refuel(rf)
    inlet_filter(fi)
    tank_vent()

def purge(c):
    # 25860-50160. F is the axial hose to the plenum, E enters
    # perpendicular to it. V4 and both ports leave the valve separately.
    a=c+P(-8,-19,6)
    turn('solenoid',a,X,[(-20,.1),(-20,8),(-18,9),(-10,9),(-9,13),
         (-5,13),(-4,11.5),(14,11.5),(17,10),(17,.1)],BLACK,26)
    body('coil encapsulation',a+[4,0,2],(28,21,19),CASE,3)
    body('V4 boss',a+[8,5,-2],(19,12,17),BLACK,2)
    connector('V4','Engine wire',a+[8,12,-3],-X,Z,c-24*Z,16,13,
              {1:'L-B',2:'B-Y'},7)
    nipple(a+P(-20,0,0),-X,4,18)
    nipple(a+P(-14,7,0),Y,4,17)
    body('valve mount',a+[4,-2,12],(13,11,10),CASE,1.2)
    body('plated bracket',a+[4,-14,17],(19,38,2.2),BRASS,.8)
    body('retaining lip',a+[4,4,14],(19,2.2,6),BRASS,.8)
    body('gusset',a+[-4,-9,13],(2,19,8),BRASS,.8)
    ring('lug',a+[4,-29,17],Z,2.2,10,BRASS,5.6)
    bolt(a+[4,-29,18.1],8,'z',1,G,BOLT)

def plenum():
    # In the Intake manifold context. Keep the boss and nipple behind
    # after detaching the purge VSV and its hose.
    turn('purge mounting boss',P(-121,111,1075),Z,[(-12,4),(-12,8),
         (14,8),(15.8,9),(15.8,4)],ALU,20)
    pipe('evap nipple',[(-228,44,1080),(-232,50,1096),(-232,52,1112),
         (-232,52,1123)],4.2,PLASTIC,G,14,step=5)
    ring('barb',P(-232,52,1121),Z,2.6,4.8,PLASTIC,1.4,16)
