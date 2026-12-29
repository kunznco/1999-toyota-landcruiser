"""2UZ-FE VVT-i intake seals and exhaust attachment.

2006 RM000000SMR003X steps 1 to 4. Separate manifold flange, metal
port gasket with a heat deflector, eight studs in each head, four
insulator fasteners per bank. Shapes estimated from Toyota's figures
and 17198-50010, 17173-50030 and 17171-50030. Never infer a fastener
sequence, clearances or gasket orientation from this mesh.
"""
import math
import numpy as np
from lc_lib import part,loft,tube,pipe,mesh,triangulate,cut
from lc_mat import mat,STEEL,DARK
from lc_engine import CYL,BK,OFF,SIDE_,CAST,BOLT,ALU,CZ
from lc_ignition import across
from lc_heads import studxy,DARKMETAL
from lc_exh_joint import nut
from lc_frame import turn
from lc_shields import circle,outline
G='Exhaust'
METAL=mat('Heated manifold steel',(125,112,92),.73,.59)
HEAT=mat('Aluminized steel',(164,159,151),.74,.49)
LAND=mat('Exhaust gasket',(103,97,95),.71,.46)
SEAL=mat('Intake seal',(139,69,45),.1,.57)

def side_plate(s,loops,lo,hi,mt):
    p,f=triangulate(loops,10)
    n=len(p)
    v=[BK(s,x,u,w) for w in [lo,hi] for x,u in p]
    walls=set()
    for face in f:
        for i,j in zip(face,face[1:]+face[:1]):
            if (j,i) in walls:walls.remove((j,i))
            else:walls.add((i,j))
    r=[face[::-1] for face in f]+[tuple(i+n for i in face) for face in f]
    r.extend((i,j,j+n,i+n) for i,j in sorted(walls))
    return mesh('flange',v,r,mt,G,46,recalc=True)

def stud(s,x,i,top):
    dx,u=studxy(i,top)
    return BK(s,x+dx,u,94)

def flanges(s,gasket):
    d=across(s)
    lo,hi=(96.24,97.32) if gasket else (97.66,107.6)
    for i,x in enumerate(CYL):
        h=1 if i<2 else -1
        def at(dx,u):return (x+dx*h,u)
        profile=[(-32,272),(-24,265),(-5,261),(12,255),(17,249),
                 (29,249),(35,254),(34,266),(31,276),(34,300),
                 (23,316),(22,330),(17,336),(6,336),(1,332),
                 (-5,325),(-15,327),(-26,327),(-30,322),
                 (-30,312),(-32,307),(-35,294)]
        poly=outline([at(a,b) for a,b in profile],4.3,7)
        # The four smaller passages alongside the top studs connect
        # the injection gallery to the head. See 17198-50010/17173-50030.
        holes=[circle(x,289,20.8,n=28),circle(x-19*h,317.5,5.4,n=18)]
        for top in (True,False):
            dx,u=studxy(i,top)
            holes.append(circle(x+dx,u,5.4,n=14))
            if not gasket:
                o=stud(s,x,i,top)
                turn('washer',o,d,[(13.84,5.35),(13.84,9.85),(15,10.4),
                   (16,9),(16,5.35)],DARKMETAL,20)
                nut(o,d,15.9,10.1,5.35,9.3,DARKMETAL)
        side_plate(s,[poly,*holes],lo,hi,LAND if gasket else METAL)
        if gasket:
            q=BK(s,x,289,lo)
            turn('sealing bead',q,d,[(-.05,20.7),(-.05,22),(1.18,22),(1.18,20.7)],HEAT,28)
        if i:
            for u in [289]:
                side_plate(s,[[(CYL[i-1]+33,u-6),(x-33,u-6),(x-33,u+6),(CYL[i-1]+33,u+6)]],
                           lo,hi,LAND if gasket else METAL)
    if gasket:
        # Folded upper edge of the metal gasket above the air rail.
        ring=[(333,96.24),(337,96.24),(343,98.1),(343,104.1),(341.7,105.4),
              (341.7,99),(337,97.32),(333,97.32)]
        loft('lip',[[BK(s,x,u,v) for u,v in ring] for x in (
            CYL[0]-27,CYL[-1]+33)],HEAT,G)
        for x in CYL:
            side_plate(s,[[(x-11,338),(x+19,338),(x+19,342),(x-11,342)]],
                       97.08,97.88,HEAT)

def collector_axis(s,x):
    # A shallower aft pressing leaves room for the column shaft.
    # The nose curves above the compressor at the front on bank 1.
    return (274+np.interp(x,[CYL[0],CYL[1]],[4,0]),
            157-np.interp(x,[CYL[1],CYL[2],CYL[3]],[0,1,1]))
def insulator(s,stays=False):
    # Sleeves over the collector, two pairs of stamped retaining bands.
    x0=CYL[0]-23
    x1=CYL[3]-(22 if s>0 else 8)
    def sweep(name,xs,b,r0,r1,mt):
        angles=np.linspace(-1.58,1.49,21)
        rings=[]
        for x in xs:
            f=b(x)
            u,v=collector_axis(s,x)
            rings.append([BK(s,x,u+(f+r)*math.sin(w),v+(f+r)*math.cos(w))
                for r,A in ((r0,angles),(r1,angles[::-1])) for w in A])
        loft(name,rings,mt,G)
    def h(x):return np.interp(x,[x0,x0+55,CYL[1],CYL[2],x1-32,x1],[0,3,6,7,4,1])
    if not stays:
        sweep('outer shield',[x0,x0+5,x0+42,CYL[1],CYL[2],x1-19,x1],h,31.7,33.45,HEAT)
        for x in [x0+42,x0+61,CYL[1]+18,CYL[2]+47,x1-8]:
            sweep('pressing',[x-2.2,x,x+2.2],h,32,34.7,HEAT)
    for x in [CYL[0]+43,CYL[2]+25]:
        if not stays:sweep('band',[x-12,x-11,x+11,x+12],h,32.4,35.8,STEEL)
        for k in (-1,1):
            u,v=collector_axis(s,x)
            p=BK(s,x,u+k*(46+h(x)),v-3)
            if stays:
                # The band bolts have small seats on the collector.
                turn('mount',p,across(s),[(-15,3.58),(-15,9.1),
                     (-6.35,9.1),(-6.35,3.58)],METAL,18)
                ring=[(24,-12),(24,-7),(39,-10),(45,-10),(45,-17),(37,-17)]
                loft('rib',[[BK(s,j,u+k*y,v+z)for y,z in ring]for j in (x-4,x+4)],METAL,G)
                continue
            turn('tab',p,across(s),[(-6,3.7),(-6,12),(4,12),(4,3.7)],HEAT,16)
            turn('bolt',p,across(s),[(-12,.1),(-12,3),(4,3),
                 (4,7),(5,7),(5,.1)],BOLT,16)
            turn('hex',p,across(s),[(5,.1),(5,5.5),(10,5.5),(10,.1)],BOLT,6)

def intake_seal(s):
    # 17171-50030. A single molded gasket on each bank, with
    # four oval seals, three links and locating ends.
    for x in CYL:
        loop=[]
        for w in np.linspace(0,math.tau,49):
            # Clearance at the injector nose on the outboard edge.
            m=27.2*math.cos(w)
            u=289+21.65*math.sin(w)
            if math.sin(w)>0:u+=18.4*math.exp(-(m/14)**4)
            loop.append(BK(s,x+m,u,-107.4))
        tube('intake seal',loop,1.9,SEAL,G,10)
        tube('link',[BK(s,x,267,-107.4),BK(s,x,254,-107.4)],1.55,SEAL,G,8)
    tube('spine',[BK(s,x,254,-107.4) for x in (CYL[0],CYL[-1])],1.55,SEAL,G,8)
    for x,h in [(CYL[0],-1),(CYL[-1],1)]:
        tube('tab',[BK(s,x+h*20,304,-107.4),BK(s,x+h*29,311,-107.4)],1.62,SEAL,G,9)

def under_head(s):
    L=SIDE_[s]
    with part(f'Intake manifold gasket {L}','Intake','estimated',35,out=-across(s),move='Intake manifold'):
        intake_seal(s)
    with part(f'Exhaust manifold gasket {L}',G,'estimated',35,out=across(s),move=f'Exhaust manifold {L}'):
        flanges(s,True)
    with part(f'Exhaust manifold heat insulator {L}',G,'estimated',40,out=(0,s,-.25)):
        insulator(s)
    with part(f'Exhaust manifold {L}',G,'estimated',40,out=(0,s,-.2),
              move=f'Air-fuel ratio sensor {L}; Exhaust manifold heat insulator {L}; Exhaust front pipe {L}; Air injection pipe {L}'):
        flanges(s,False)
        col=[BK(s,x,*collector_axis(s,x)) for x in CYL]
        from lc_exh_joint import collector,barrel
        duct=collector(s,col,METAL)
        insulator(s,True)
        for x,c in zip(CYL,col):
            # Port mouths remain open into the collector. A short
            # parallel seat meets the flange before the runner bends.
            q=BK(s,x,289,108)
            d=c-q
            r0=BK(s,x,289,111)
            barrel('runner',[q,r0,q+.3*d,q+.55*d],
                   [21.2,21.2,20.,19.8],METAL,18.62)
            cut(tube('throat',[r0,c],18.86,METAL,G,28),targets=[duct])
            turn('port lip',BK(s,x,289,107.6),across(s),
                 [(0,19.7),(0,24),(8,23),(9,19.7)],METAL,24)
