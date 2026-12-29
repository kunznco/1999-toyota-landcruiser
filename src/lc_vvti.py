"""Parts that only the VVT-i engine has: timing tubes, vane rotors, oil control valves, VVT sensors, camshaft gears and caps, oil jets,
intake air control valves (ACIS) and secondary air.
See Toyota RM0010U SMV003X to SMR003X and NCF275U pp.47, 64 to 69.
Camshaft drive parts are in lc_camdrive.
The early U.S. 2006 air injection variant, including its reference
drawings and connections, is in lc_airpump.
"""
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe, cut
from lc_mat import BRASS, mat as newmat
from lc_engine import ALU, CAST, BOLT, HOSE, PLASTIC, COPPER, BK, CYL, OFF, SIDE_, CZ, Q
from lc_inner import FORGE, CU, CI, CE, at, gear_x
from lc_frame import turn
import lc_airpump as ai
G = 'Engine'; TAU = 2*math.pi; P_ = lambda *a: np.array(a, float); N_ = lambda v: np.array(v, float)/np.linalg.norm(v)
CAM = {s: P_(0, s*Q*(CU+CI), CZ+Q*(CU-CI)) for s in (1, -1)}; EXC = {s: P_(0, s*Q*(CU+CE), CZ+Q*(CU-CE)) for s in (1, -1)}
import lc_camdrive as cam
OCV = {s: BK(s, 0, 320, -96)*[0,1,1]+[-243,0,0] for s in (1, -1)}; DV = {s: P_(0, -s*Q, Q) for s in (1, -1)}          # seat of the oil control valve and its axis, toward the middle of the engine
VTS = {s: BK(s, CYL[1]+52.75, 341, -96) for s in (1, -1)}                                                             # seat of the VVT sensor
import lc_acis
def ocv_tail(s):
    return OCV[s]+DV[s]*69+P_(-11,s*16*Q,16*Q)
def vvt_tail(s):
    return VTS[s]+DV[s]*26-P_(38,0,-4)
CON = dict(ocl=ocv_tail(1), ocr=ocv_tail(-1), vtl=vvt_tail(1), vtr=vvt_tail(-1),
           acv=lc_acis.TAIL, **ai.NODES)
# The molded ACIS hose paths live on the intake. Keep these routes
# alongside the two reference ends for the automatic routing tool.
LINES = {k:(r,[[round(float(x),1) for x in p] for p in q])
         for k,(r,q) in ai.LINES.items()}
LINES.update({k:(4.03,[p.tolist() if hasattr(p,'tolist') else p for p in q])
              for k,q in lc_acis.ROUTES.items()})


def phaser():
    for s in (1,-1):
        cam.phaser(CAM[s],s)


def gears():
    for s in (1,-1):
        L=SIDE_[s]
        cam.driver(s,CAM[s])
        cam.scissor(s,EXC[s])
        cam.housing_plug(s,EXC[s])
        with part(f'Camshaft bearing caps {L}', G, 'estimated', 40, '22 bolts', '16, except 7.5 on bolts 21 and 22', (0, s*Q, Q), f'Cylinder head cover {L}'):
            # front cap over both camshafts, then one cap on each camshaft above every cylinder: 9 caps
            for v, ex in ((CI, 0), (CE, 1)):
                for x in [q+OFF[s] for q in CYL]:
                    # Keep the bearing saddle on its traced journal and
                    # relieve its inboard end around the plug well.
                    q=1 if ex else -1
                    P=[(CU+13.9*math.sin(t),v+13.9*q*math.cos(t))
                       for t in np.linspace(0,math.pi,14)]
                    P.extend([(CU,v-15.5*q),(CU+19,v-15.5*q),
                       (CU+20,v+9*q),(CU+12,v+15*q),(CU+9,v+25*q),(CU,v+25*q)])
                    loft('cap',[[tuple(BK(s,a-OFF[s],u,w)) for u,w in P]
                         for a in (x-7,x+7)],ALU,G)
                    inner=23 if ex and x==CYL[0]+OFF[s] else v-10.8*q
                    for u,w in ((CU+9,v+q*20),(CU+19.5,inner)):
                        turn('bolt',BK(s,x-OFF[s],u,w),(0,s*Q,Q),
                            [(0,.1),(0,5.2),(5,5.2),(5,.1)],BOLT,6)
            front_cap(s)
        front_pipe(s,L)

# RM000000SMR003X, bearing cap drawings for the two heads. Four new
# washers under the central bolts. The small end fasteners are separate.
# The projected pitch here is for identification, not for torque order.
CAPX=-248.62
CAPV=((-47,34),(-20,34),(8,22),(34,22))
def front_cap(s):
    def P(x,u,v):return BK(s,x-OFF[s],CU+u,v)
    n=(0,s*Q,Q)
    rim=[(0,68),(0,CE+13.98)]
    rim.extend((13.98*math.sin(a),CE+13.98*math.cos(a)) for a in np.linspace(.06,math.pi,20))
    rim.extend((20.31*math.sin(a),CI+20.31*math.cos(a)) for a in np.linspace(0,math.pi,24))
    rim.extend([(0,-68),(11,-68),(11,-56),(30,-54),(34,-52),(34,-14),
                (22,2),(22,46),(11,53),(11,68)])
    loft('bearing bridge',[[P(x,u,v) for u,v in rim] for x in (CAPX-5.2,CAPX+5.2)],ALU,G)
    cam.saddle(s,True)
    for v,h in [*CAPV,(-61,11),(61,11)]:
        end=h==11
        # Stepped machined pads. Small end fasteners lie outside the
        # seal washer row and have lower heads.
        d=4.85 if end else 5.6
        h0=.36 if end else 1.87
        p=P(CAPX,h,v)
        turn('pad',p,n,[(-2,3.3),(-2,d+.85),(.28,d+.85),(.28,3.3)],ALU,19)
        turn('bolt',p,n,[(h0,.1),(h0,d),(h0+3.94,d),(h0+4.5,d-.65),(h0+4.5,.1)],BOLT,6)
        if not end:
            turn('stem',p,n,[(.27,.1),(.27,3.24),(1.92,3.24),(1.92,.1)],BOLT,16)

def front_pipe(s,L):
    P=lambda x,u,v:BK(s,x-OFF[s],CU+u,v)
    n=(0,s*Q,Q)
    with part('Camshaft bearing cap seal washers '+L,G,'estimated',35,
              '4 per head','',n,'Camshaft bearing caps '+L):
        for v,h in CAPV:
            turn('washer',P(CAPX,h,v),n,[(.31,3.61),(.31,6.26),(.54,6.55),
                 (1.56,6.55),(1.82,6.32),(1.82,3.61)],COPPER,27)
    with part('Camshaft oil feed pipe '+L,G,'estimated',40,out=n,move='Cylinder head cover '+L):
        a=CYL[0]+OFF[s]
        pipe('tube',[P(CAPX+1,23,18),P(-244,39,18),P(-237,39,18),P(-226,38,21),P(a-14,36,21),
                   P(a,30,21),P(a+13,37,21),P(a+23,35,22)],2.8,STEEL,G,12,step=3.6)
        # Eye at the first exhaust saddle.
        turn('end',P(a,20.68,23),n,[(.2,6.3),(.2,8.3),(3.2,8.3),(3.2,6.3)],STEEL,22)
        tube('seat',[P(a+7.96,24.65,23),P(a+7.42,31.5,21)],2.65,STEEL,G,13)
        turn('port',P(a+23,35,22),(1,0,0),[(-3,1.45),(-3,3.6),(0,3.6),(1,1.45)],ALU,13)

def filter_origin(s):
    # RM000000SMU003X component plates 14/15, SMR003X steps for
    # the camshafts. Strainer sits under the front bearing cap,
    # with insertion along the deck normal, not the external OCV.
    return BK(s,-249-OFF[s],349,4),P_(0,s*Q,Q)
def screen_seat(s):
    q,axis=filter_origin(s)
    turn('filter well',q,axis,[(-26,.1),(-26,7.3),(-2,7.5),
           (-2,8),(0,8),(0,.1)],ALU,22)
    cut(turn('bore',q,axis,[(-24.6,.1),(-24.6,4.98),(-.25,4.98),
        (-.25,6.55),(4.55,6.55),(4.55,.1)],ALU,24))
def ocv_screen(s):
    q,axis=filter_origin(s)
    # Blind end, fine brass mesh, four reinforcing webs and rim. The
    # dimensions and weave are representative. No external screw cap.
    turn('base',q,axis,[(-24,.1),(-24,4),(-23,4.5),(-21.7,4.5),
                (-21.7,.1)],STEEL,24)
    turn('lip',q,axis,[(-3.5,3.55),(-3.5,4.5),(-.2,4.5),(.1,5.6),
                (.94,5.6),(.94,3.55),(-3.5,3.55)],STEEL,24)
    turn('screen',q,axis,[(-21.9,3.74),(-21.9,3.94),(-3.45,3.94),(-3.45,3.74)],BRASS,26)
    u=P_(1,0,0)
    v=np.cross(axis,u)
    for k in range(4):
        r=u*math.cos(k*math.pi*.5)+v*math.sin(k*math.pi*.5)
        tube('spine',[q-axis*22+r*4,q-axis*3.2+r*4],.53,STEEL,G,7)
    for k in range(6):
        a=-20+2.8*k
        turn('gauze',q,axis,[(a,3.93),(a,4.08),(a+.25,4.08),(a+.25,3.93)],DARK,20)

def control():
    # RM0010U engine control, EM0011U ECS 10 to 11. Socket tails, head
    # clearances and oil ports are illustrative. C31 is a separate sender.
    from lc_engine_plugs import connector
    u=P_(1,0,0)
    for s in (1, -1):
        L=SIDE_[s]
        p,d=OCV[s],DV[s]
        b=np.cross(d,s*u)
        with part(f'Camshaft timing oil control valve {L}', G, 'traced', 40, '1 bolt', '', tuple(d), 'V-bank cover; Intake air connector'):
            turn('sleeve',p,d,[(-34,2.3),(-34,6.3),(-33,7.4),(-31,7.4),
                (-31,5.9),(-6,5.9),(-6,7.4),(-5,7.4),(-5,6.7),(-3.2,6.7),
                (-3.2,8.1),(-.3,8.1),(-.3,11.4),(1,11.4),(1,.1),(-29,.1),
                (-29,2.3),(-34,2.3)],ALU,28)
            turn('spool',p,d,[(-33,.1),(-33,1.7),(-29,1.7),(-29,.1)],DARK,14)
            for k in (-31,-24,-17,-10):
                turn('oil passage',p,d,[(k,5.8),(k,6),(k+4,6),(k+4,5.8)],DARK,24)
                if k<-10:
                    turn('land',p,d,[(k+4,5.8),(k+4,7.25),(k+7,7.25),
                        (k+7,5.8)],ALU,24)
                for a in (0,math.pi):
                    loft('sleeve',[[p+d*h+(math.cos(a+t)*u+math.sin(a+t)*b)*r
                         for r,h in ((5.92,k),(7.25,k),(7.25,k+4),(5.92,k+4))]
                         for t in np.linspace(-.46,.46,5)],ALU,G)
            turn('O-ring',p,d,[(-4.1+1.1*math.sin(a),7.48+.98*math.cos(a))
                 for a in np.linspace(0,TAU,10)],RUBBER,26)
            turn('solenoid',p,d,[(.3,.1),(.3,11.8),(2.6,11.8),(2.6,13.3),
                (4.2,13.3),(4.2,12.9),(6,12.9),(7,13.5),(35,13.5),
                (36,13.7),(38,13.7),(39.5,12.5),(39.5,5.4),(38,4.5),
                (36,4.5),(36,.1)],STEEL,30)
            turn('core',p,d,[(36,.1),(36,4.4),(37,4.4),(37,.1)],DARK,18)
            loft('ear',[[p+d*h+u*x+b*y for x,y in ((4,-7),(-23,-6),(-27,-3),
                  (-27,3),(-23,6),(4,7))] for h in (0,2.4)],STEEL,G)
            turn('bolt flange',p-20*u,d,[(2.4,.1),(2.4,6.33),(3.8,6.33),
                (3.8,.1)],BOLT,18)
            turn('bolt',p-20*u,d,[(3.8,.1),(3.8,5.6),(8,5.6),(8,.1)],BOLT,6)
            loft('pin header',[[p+d*h+u*x+b*y for x,y in ((-3,7),(-13,6),
                 (-18,14),(-12,18),(-3,18))] for h in (25,35)],BLACK,G,1.3)
            code,wires=('C32',{1:'R',2:'W'}) if s>0 else ('C33',{1:'R-B',2:'R-W'})
            connector(code,'Engine wire',p+d*43-u*11+b*16,s*u,b,ocv_tail(s),
                      18,13,wires,14)
        with part(f'Oil control valve filter {L}', G, 'estimated',45,out=(0,s*Q,Q),
                  move=f'Camshaft bearing caps {L}'):
            ocv_screen(s)
        with part(f'VVT sensor {L}', 'Engine electrical', 'traced', 40, '1 bolt', '', tuple(d), 'Intake manifold'):
            v=VTS[s]
            tip=(abs(-96-CI)-22.6)*-1
            turn('pickup',v,d,[(tip,.1),(tip,5.7),(tip+.7,6.2),(-6.5,6.2),
                  (-6.5,.1)],STEEL,24)
            turn('O-ring',v,d,[(-4.1+math.sin(a),5.6+.93*math.cos(a))
                 for a in np.linspace(0,TAU,10)],RUBBER,26)
            turn('sensor',v,d,[(-6.5,.1),(-6.5,6.2),(-5.2,6.2),(-5.2,5.2),
                 (-3.2,5.2),(-3.2,6.2),(0,6.2),(0,10.6),(5,10.6),
                 (5,8.7),(21,8.7),(26,6),(26,.1)],BLACK,24)
            loft('tab',[[v+d*h+u*x+b*y for x,y in ((0,9),(17,7.6),(17,-7.6),
                  (0,-9))] for h in (.15,5)],BLACK,G)
            turn('eye',v+u*17,d,[(0,4),(0,7.65),(5,7.65),(5,4)],BLACK,22)
            turn('bush',v+u*17,d,[(0,3),(0,4.6),(5.3,4.6),(5.3,3)],STEEL,18)
            turn('bolt',v+u*17,d,[(5.3,.1),(5.3,5.7),(10,5.7),(10,.1)],BOLT,6)
            connector('C34' if s>0 else 'C35','Engine wire',v+d*22-u*14+b*3,
                     P_(0,-1,0),P_(0,0,1),vvt_tail(s),17,13,{1:'W',2:'B'},11)
def jet_seats():
    # NCF275U pp.45,48. The valve is fed from above, in the V.
    # Leave material for the shoulder and a separate fixing tab.
    for x in CYL:
        cut(tube('gallery',[(x,0,CZ+75),(x,0,CZ+105)],5.37,CAST,G,24))
        cut(tube('counterbore',[(x,0,CZ+79),(x,0,CZ+94.6)],8.05,CAST,G,24))
        cut(tube('tab hole',[(x+15,0,CZ+75),(x+15,0,CZ+104)],3.36,CAST,G,18))
def jets():
    # One check valve per opposed pair. 15790-50010 has separate bent
    # arms and a fixing lug. Show the open tips and the captive valve.
    for k,x in enumerate(CYL):
        with part(f'Piston oil jet {k+1}',G,'estimated',36,'one fixing bolt','',(0,0,-1),'No.1 oil pan; Crankshaft'):
            p=P_(x,0,CZ)
            lathe_v('union',p,[(.1,84),(6.25,84),(7.6,85),(7.6,94.39),
                      (4.89,94.39),(4.89,104.9),(3.09,104.9),(3.09,98),
                      (3.81,97),(3.81,86),(.1,86)],BRASS,G,26)
            lathe_v('check ball',p,[(3.35*math.sin(a),94.9+3.35*math.cos(a))
                      for a in np.linspace(.01,math.pi-.01,15)],STEEL,G,24)
            tube('spring',[p+[2.2*math.cos(a),2.2*math.sin(a),86+.184*a]
                      for a in np.linspace(0,10*math.pi,78)],.35,STEEL,G,6)
            box('ear',p+[6,-4,89.75],p+[15,4,91.95],STEEL,G,.62)
            lathe_v('eye',p+[15,0,0],[(3.4,89.75),(5.6,89.75),(5.6,91.95),
                      (3.4,91.95),(3.4,89.75)],STEEL,G,20)
            bolt(p+[15,0,89.65],6,'z',-1,G,BOLT)
            tube('thread',[(x+15,0,CZ+89.6),(x+15,0,CZ+103)],3,STEEL,G,14)
            for s in (1,-1):
                # Keep the tips below the skirt swept at bottom dead center.
                q=p+[OFF[s],s*24,87.7]
                pipe('nozzle',[p+[OFF[s]*.14,s*6.6,87],p+[OFF[s]*.5,s*12,86],
                    p+[OFF[s]*.82,s*19,85.6],q],1.82,STEEL,G,12,step=2)
                d=np.array([0,.62*s,.785])
                turn('spray tip',q,d,[(-.6,.98),(-.6,1.81),(5.8,1.8),
                                    (6,2),(7.5,2),(7.5,.98)],STEEL,15)
                turn('bore',q,d,[(.1,.1),(.1,1.05),(.28,1.05),(.28,.1)],BLACK,14)

def acis():
    lc_acis.build()


def pump():
    ai.build()
def rest():
    with part('Air cleaner charcoal filter', 'Intake', 'estimated', 60, 'fixed in the cap', '', (0, 0, -1), 'Air cleaner cap'): c = (-318,-556,0); lathe_v('filter', c, [(.1,1052),(84,1052),(84,1058),(.1,1058)], DARK, G, 40); [tube('grid', [(c[0]+a,c[1]-math.sqrt(82**2-a*a),1051.5),(c[0]+a,c[1]+math.sqrt(82**2-a*a),1051.5)], 1.2, BLACK, G, 5) for a in range(-72, 73, 18)]
def lines():
    for n,(r,_) in ai.LINES.items():
        with part(n,'Air injection',
                  'estimated',65,'pushed on','',(0,0,1),'V-bank cover'):
            q=np.array(LINES[n][1],float)
            pipe('line',q,r,HOSE,G,10,step=7)
            if n=='Air injection vacuum hose, supply':
                a=ai.AIV[-1]+[0,4,22]
                b=ai.AIV[1]+[0,4,22]
                pipe('vacuum feed tee',[a,a+[0,0,10],b+[0,0,10],b],r,HOSE,G,10,step=4)
            for a,b in ((q[0],q[1]),(q[-1],q[-2])):
                turn('end',a,b-a,[(-2,r+.2),(-2,r+1.4),(12,r+1.4),(12,r+.2)],HOSE,14)
SECTIONS = [phaser, gears, control, jets, acis, pump, rest, lines]
