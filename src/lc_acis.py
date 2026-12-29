"""2006 US 2UZ-FE acoustic control induction system.

NCF275U pp.68 to 69, RM0010U 8IV to 8IX, EM0011U ECS 4/6 (V9).
An illustrative linkage fitted to this model. Travel, stroke, wire length
and the exact route under the plenum are not service measurements.
"""
import math
import numpy as np

from lc_lib import part,loft,box,tube,cut,lathe_x,lathe_v,bolt
from lc_mat import mat,BLACK,RUBBER,STEEL,BRASS,DARK,SATIN
from lc_engine import CYL,BOLT,PLASTIC,HOSE
from lc_compressor import bent
from lc_lube import hollow
from lc_engine_plugs import connector
from lc_connectors import collar,frame,INS,LOCK

G='Engine'
ASM='Intake'
T=math.tau
X,Y,Z=np.eye(3)
STOP=86.
SHAFT=np.array([218.,0.,1077.])
ARM=19.
D=np.array([0.,.40,math.sqrt(.84)])
K=np.array([0.,-D[2],D[1]])
R=ARM*math.cos(math.radians(STOP*.5))
GUIDE=SHAFT+R*K-D*40
AXES=sorted(x+s*26.4 for s in (1,-1) for x in CYL)
COIL=mat('ACIS VSV coil case',(124,53,39),.13,.55)
SKIN=mat('ACIS diaphragm shell',(36,37,37),.16,.46)
WING=mat('Intake valve disc',(178,163,112),.49,.43)
COAT=mat('ACIS wire sleeve',(76,73,68),.04,.58)
CUT='Intake air control valves (ACIS)'
DECK='Intake air control valve seats (ACIS)'
ACT='ACIS actuator'
ROD='ACIS actuator rod'
VSV='ACIS vacuum valve (VSV)'
SUP='ACIS vacuum hose, supply'
LINE='ACIS vacuum hose, to the actuator'
LEAD='ACIS VSV wire'
MAN='Intake manifold'
C=np.array([137.,-14.,961.])
PORT_E=C+22.5*Y
PORT_F=C+34*Y
PAD=C+np.array([-22.,0.,19.])
V9=np.array([207.,-98.,1063.])
TAB=V9+[-17.,-9.,-6.]
TAIL=V9+27.*Z
NIP=GUIDE-48*D
TAKE=np.array([191.,25.,1008.])
ROUTES={SUP:[PORT_F+5.32*X,PORT_F+21*X,[164,20,977],[199,25,977],
             [211,25,980],[215,25,1008],[207,25,1008],TAKE+5.36*X],
        LINE:[PORT_E+5.32*X,PORT_E+29*X,[171,3,974],[181,-18,976],
              [185,-35,976],[190,-52,977],[212,-58,976],NIP-21*D,NIP-5.38*D]}
CABLE=[C+[34.,-7.,0.],[182,-21,961],[193,-39,962],[200,-71,964],
       [206,-94,981],[207,-98,1010],V9-15*Z]
HR_DOWN=[(269,-38,1057),(256,-14,1030),(245,0,997),(222,2,969)]
HR_GUIDE=[(255,-87,1087),(236,-96,1102),(209,-99,1104)]

def turned(n,p,axis,shape,m,k=24):
    p=np.asarray(p)
    a=np.cross(axis,Z if abs(axis[2])<.9 else X)
    a/=np.linalg.norm(a)
    b=np.cross(axis,a)
    w=np.linspace(0,T,k,endpoint=False)
    rad=np.cos(w)[:,None]*a+np.sin(w)[:,None]*b
    return loft(n,[p+axis*h+rad*r for h,r in shape+[shape[0]]],m,G,
                caps=False,sharp=29)

def ring(n,p,d,l,h,ri,ro,m,k=24):
    return turned(n,p,d,[(l,ri),(l,ro),(h,ro),(h,ri)],m,k)


def joint(a):
    # Pin on the short crank. The rod pivots in the actuator guide
    # as the crank moves over center. Clockwise as seen from the grille.
    w=math.radians(a-STOP*.5)
    p=SHAFT+ARM*(K*math.cos(w)+D*math.sin(w))
    v=p-GUIDE
    return p,v/np.linalg.norm(v)


def spool():
    p,d=joint(0)
    with part(CUT,ASM,'traced',42,out=X,move=MAN):
        ring('spindle',SHAFT,X,-441.,-6.5,.06,2.59,STEEL,18)
        for x in AXES:
            q=SHAFT+X*(x-SHAFT[0])
            turned('butterfly',q,Z,[(-.93,.1),(-.93,16.61),(-.62,16.98),
                  (.83,16.98),(.96,16.75),(.96,.1)],WING,44)
            for j in (-7.6,7.6):
                a=q+j*X
                ring('rivet',a,Z,-1.55,2.87,.1,1.23,STEEL,12)
                ring('head',a,Z,2.62,3.2,.1,2.21,BOLT,14)
                box('drive slot',a+[-1.63,-.32,3.18],a+[1.63,.32,3.33],DARK,G)
        # Anchor the crank and its pivot to the same spindle.
        b=SHAFT-X*8.54
        r=(p-SHAFT)/ARM
        s=np.cross(X,r)
        loft('bellcrank',[[b+X*x+t*r+y*s for t,y in
            ((-5,-5),(0,-7),(18,-4.9),(21,-3),(22,0),(21,3),(18,4.9),(0,7),(-5,5))]
            for x in (-1.8,1.9)],STEEL,G)
        ring('boss',b,X,-4,2.2,.1,6.77,SKIN,24)
        ring('pin end',b,X,2.2,3.6,.1,3.85,BRASS,18)
        ring('rod pivot',p,X,-8,3.9,.1,2.31,BOLT,18)
        ring('pivot shoulder',p,X,-6.73,-3.32,.1,3.58,STEEL,20)
        ring('clip',p,X,3.28,3.89,2.24,4.14,BRASS,20)
    with part(DECK,ASM,'traced',42,out=Z,move=MAN):
        for x in AXES:
            q=SHAFT+X*(x-SHAFT[0])
            # A cut through each pressed seat for the common shaft.
            seat=turned('air passage',q,Z,[(-8.6,17.48),(-8.6,18.77),
                (-6.7,19.37),(4.5,19.37),(6.42,18.85),(6.42,17.48)],PLASTIC,40)
            cut(tube('cross bore',[q-22*X,q+22*X],3.04,DARK,G,18),[seat])
            ring('seat rim',q,Z,5.53,6.74,17.49,19.21,SKIN,36)
            ring('lower seat',q,Z,-8.86,-7.62,17.58,19.28,SKIN,36)
        for x in [(a+b)/2 for a,b in zip(AXES,AXES[1:])]:
            q=SHAFT+X*(x-SHAFT[0])
            ring('journal',q,X,-6.6,6.6,2.89,4.51,SKIN,20)
        ring('outer bearing',SHAFT,X,-41.66,-13.,3.02,7.3,SKIN,24)
        ring('seal',SHAFT,X,-17,-13.3,2.93,7.79,BLACK,24)
        ring('outer bush',SHAFT,X,-28,-13.13,2.81,3.56,BRASS,20)
    with part(ROD,ASM,'estimated',35,out=X,move=MAN):
        ring('clevis',p,X,-3.14,3.14,2.62,4.88,STEEL,20)
        ring('bush',p,X,-3.14,3.14,2.52,3.21,BRASS,20)
        ring('rod',p,d,-65.5,-4.32,.06,1.94,STEEL,16)
        ring('tip',p,d,-11,-4.03,.16,2.66,STEEL,16)
        ring('spring stop',p,d,-65.6,-64.1,.1,6.32,STEEL,18)


def barb(p,d):
    turned('vacuum nipple',p,d,[(0,1.05),(0,3.16),(5,3.16),(5,2.08),
           (11,2.08),(11,2.31),(11.84,2.31),(14,1.94),(14,1.05)],BLACK,18)


def actuator():
    with part(ACT,ASM,'estimated',41,out=X,move=MAN):
        turned('can',GUIDE,D,[(-48,2.3),(-48,6.2),(-45,8),(-43,13.7),
             (-42,16.7),(-35,22.45),(-28,23.13),(-26.55,24.8),
             (-22.45,24.8),(-21.65,23.3),(-16,22.97),(-8,18.2),
             (-5,10.23),(-3,7.31),(-3,3.71),(-6,3.66),
             (-10,14.81),(-16,18.6),(-34,18.6),(-42,9.1),(-45,2.3)],SKIN,40)
        ring('seal seam',GUIDE,D,-25.7,-23.8,24.75,25.77,BLACK,38)
        for k in (1,-1):
            ring('swage',GUIDE,D,-24.65+k*2.1-.6,-24.65+k*2.1+.2,23.7,25.22,DARK,36)
        turned('nose',GUIDE,D,[(-5,3.68),(-5,7.73),(1,6.75),(1,3.43)],BLACK)
        barb(NIP,-D)
        for a in (-1,1):
            pts=[GUIDE-D*23+K*12*a-X*17,GUIDE-D*22+K*12*a-X*19,
                 GUIDE-D*17+K*18*a-X*21,GUIDE-D*15+K*18*a-X*22]
            tube('mount',pts,4.07,SKIN,G,14,transport=True)
            ring('mount bush',pts[-1],X,-3.74,4,.1,6.6,SKIN,18)
            ring('insert',pts[-1],X,3,4.2,2.4,4.23,BRASS,18)

def vacuum():
    # Two independent hoses. E connects the diaphragm to manifold
    # vacuum through F when powered, or to the vent when released.
    for name,pts in ROUTES.items():
        path=bent(pts,12.8)
        with part(name,ASM,'estimated',46,'push on','',out=-Z,move=MAN):
            hollow('vacuum line',path,2.38,4.03,HOSE,G,14)
            for p,v in ((path[0],X),(path[-1],X if name==SUP else -D)):
                ring('hose sleeve',p,v,.04,10.17,3.96,4.59,BLACK,16)
            if name==LINE:
                u=(path[-1]-path[-2])/np.linalg.norm(path[-1]-path[-2])
                for j in range(6):
                    ring('spiral wrap',path[-1],u,-12.2-j*3.1,-9.68-j*3.1,
                          4,4.69,BLACK,16)


def subwire():
    # V9 is accessible from above. The lower connector is under
    # the manifold. Both ends are on the same VSV wire subassembly.
    with part(LEAD,ASM,'estimated',47,'bolt','7.5',X,'V-bank cover'):
        p=C+[23.,-7.,0.]
        f=frame(p,Y,Z)
        collar(f,'VSV plug',-3.8,4.3,16,14,1.9,BLACK)
        sleeve=collar(f,'sleeve',-9.24,-3.78,13.1,11.53,1.65,INS)
        for sign in (-1,1):
            mid=p+Y*sign*3.4
            cut(box('slot',mid+[-10,-1.41,-1.17],mid+[-4.31,1.41,1.17],
                    DARK,G,.22),[sleeve])
            for h in (-.65,.65):
                box('contact',mid+[-8.72,-1.08,h-.09],mid+[-4.08,1.08,h+.09],
                    BRASS,G,.04)
        collar(f,'lock',4,6,14.75,12,1.7,INS)
        for s in (-1,1):
            ring('seal',p+Y*3.4*s,X,5.85,7,1.2,2.11,LOCK,14)
            tube('tail',[p+Y*3.4*s+6.2*X,p+Y*3.4*s+8*X,p+Y*1.23*s+11.7*X],
                 1.18,BLACK,G,9,transport=True)
        tube('lead',bent(CABLE,12),2.63,COAT,G,12,transport=True)
        ring('rear ferrule',V9,Z,-24.2,-12.6,2.48,3.84,BLACK,16)
        collar(frame(V9,X,Y),'upper boot',-16.6,-13.4,15,13,1.8,INS)
        connector('V9','Engine wire',V9,X,Y,TAIL,18.4,15.,
                  {1:'B-Y',2:'W'},14.,wells=True)
        a=TAB
        ring('ear',a,Z,-1.7,0,3.45,9.7,SATIN,24)
        loft('wire bracket',[[a+[u,v,h] for h,v in
             ((0,5),(-1.7,5),(-1.7,-6),(-3,-7.75),(-3,-8.81),(0,-7.45))]
              for u in (7.89,15.,23.5)],SATIN,G)
        box('stay',V9+[-8.4,-10,-14.5],V9+[5,-7,-5.88],BLACK,G,1.03)
        bolt(a,6,'z',1,G,BOLT)
        ring('bolt',a,Z,-7.66,.5,.13,2.84,STEEL,14)


def solenoid():
    with part(VSV,ASM,'estimated',47,'1 bolt','7.5',-Z,MAN+'; '+LEAD):
        # Bronze-red coil, black filter at the far end, double barb,
        # wrapover yoke and keyed connector as on 25860-50170.
        turned('coil',C,Y,[(-16.6,.08),(-16.6,10.2),(-15.87,12.16),
              (-2.3,12.16),(-2.1,11.93),(-1.4,11.93),(-1.14,12.16),
              (13.6,12.16),(14,11.33),(14,.08)],COIL,32)
        ring('pole',C,Y,-22.54,-14,.12,5.56,BLACK)
        turned('exhaust filter',C,Y,[(-42,.08),(-42,8.24),(-41.27,9.64),
            (-24,9.64),(-22.3,7.12),(-22.3,.08)],SKIN,28)
        ring('vent',C,Y,-42.11,-41.97,1.84,6.16,BLACK)
        for j in range(4):
            p=C-42.2*Y
            n=math.cos(T*j/4)*X+math.sin(T*j/4)*Z
            tube('strut',[p+n*1.5,p+n*7.16],.54,INS,G,6)
        for y in (-17.27,14.3):
            box('steel turn',C+[-14.1,y,-11],C+[5.5,y+1.4,11],SATIN,G,1.)
            ring('retainer',C,Y,y,y+1.53,5.95,12.77,SATIN,24)
        box('strap',C+[-14.67,-17.25,-10],C+[-13.13,15.73,10],SATIN,G,.7)
        box('foot',C+[-16.76,-10.,6],C+[-13.1,7.3,19.],SATIN,G,1.5)
        ring('lug',PAD,Z,-2.,0,3.5,9.55,SATIN)
        bolt(PAD-2.*Z,6,'z',-1,G,BOLT)
        ring('shank',PAD,Z,-2.13,3.24,.12,2.9,STEEL,16)
        neck=ring('neck',C,Y,13.1,35.94,.12,4.24,BLACK,18)
        for a in (PORT_E,PORT_F):
            cut(tube('port opening',[a-1.1*X,a+6.1*X],1.17,BLACK,G,18),[neck])
        ring('stop',C,Y,35,37.53,.08,3.41,BLACK,18)
        for q in (PORT_E,PORT_F):
            barb(q,X)
        f=frame(C-7*Y,Y,Z)
        collar(f,'socket neck',8.79,12.9,14.75,12,2,COIL)
        case=collar(f,'socket',12.6,18.94,16.67,14.87,2.,SKIN)
        cut(collar(f,'socket pocket',13.12,20.45,13.6,12,1.72,BLACK),[case])
        # RM0010U inspection drawings 2 to 4. Two recessed blades and the
        # keyed detachable plug. Use the published view for polarity.
        for sign in (-1,1):
            a=C+Y*(sign*3.4-7)
            box('socket block',a+[12.98,-1.73,-1.27],
                a+[13.52,1.73,1.27],INS,G,.19)
            box('blade',a+[13.18,-.91,-.29],a+[18.22,.91,.29],BRASS,G,.116)
        collar(frame(C-7*Y+7.86*Z,Y,Z),'catch',12.72,16.42,6.1,1.28,.39,BLACK)
        for k in (-1,1):
            box('key',C+[10,-7+7.89*k-1,-2],C+[19,-7+7.89*k+1,2],BLACK,G,.3)


def attachment():
    """Features molded into the manifold. Run under its part context."""
    barb(TAKE,X)
    for q,j in ((PAD,1),(TAB-2.32*Z,-1)):
        d=Z*j
        ring('molded boss',q,d,.1,9.17,3.19,7.47,PLASTIC,24)
        ring('insert',q,d,.08,6.7,3.16,5.37,BRASS,19)
    a=TAB-9.3*Z
    tube('gusset',[a-3.41*Z,a-X*14,a-X*20+Y*8],3.1,PLASTIC,G,14)
    tube('bracket foot',[a+3*X-2*Z,a-X*9-Z*10,a-X*17-Z*13],2.46,PLASTIC,G,12)


def build():
    spool()
    actuator()
    vacuum()
    subwire()
    solenoid()
