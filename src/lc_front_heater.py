"""US 2006 front heater and aspirator. Dimensions are illustrative.

RM0010U RM0000018PM000X to 8PP and 8PK, AC-FRO 3 to 5, plates
8712 and 8715. Earlier LHD NCF147E p. 257 gives a 216.9 x 140
x 27 mm matrix, 46 mm deep with cold area equipment. The standard
core, brackets and position of the pipe bends are shown here.
"""
import math
import numpy as np
from lc_lib import part,box,bolt,cut,fillet,loft,mesh,pipe,prism,triangulate,tube
from lc_engine_plugs import connector
from lc_frame import rrect,turn
from lc_mat import mat,ALLOY,BLACK,STEEL,RUBBER,DARK,RESERV,SATIN
from lc_engine import BOLT
from lc_front_ac import CASE,FELT,LID,IMPEL
from lc_seat_heater_unit import screw
import lc_heating as water
from lc_lube import hollow
from lc_bay import COREM

G='Air conditioning'
H='Front heater unit case'
CORE='Heater radiator (heater core)'
F='Air duct (foot)'
V='Air duct (vent)'
M='Air mix servomotor'
O='Air outlet servomotor'
MIX='Air mix damper'
OUT='Air outlet damper'
LINK='Mode damper control link'
P='Heater radiator packing'
B='Heater pipe bracket'
K='Heater pipe clamp'
AS='Front heater aspirator'
R='Room temperature sensor, front'
D='Dash wire'
X,Y,Z=np.eye(3)
p=lambda *a:np.array(a,float)
ARM=mat('Heater levers',(212,206,189),.05,.54)
SHADE=mat('Heat exchanger fins',(128,133,133),.62,.46)
HOSE=mat('Aspirator corrugations',(208,199,171),0,.65)
LABEL=mat('Service sticker',(202,200,185),.05,.64)

# Front, passenger and driver sides are deliberately asymmetric.
# The mounting ears sit on the passenger compartment side of the firewall.
EARS=((612,-167,1129),(612,82,1110),(611,-180,901),(612,137,933))
U=water.SPREAD
T=np.cross(U,Z)
C=water.HEADER-Z*water.HEADER[2]
def cp(u,t,z):return C+u*U+t*T+z*Z

def matrix_box(n,a,b,t1,t2,z0,z1,r,m):
    return loft(n,[[cp(u,t,z) for u,t in rrect(a,b,t1,t2,r,4)]
                        for z in (z0,z1)],m,G)

def lower_seat(o):
    # Clearance through the wall behind the vent, defrost, core or foot duct.
    for a,b in [((650,-212,862),(875,-197,1085)),
        ((832,-159,976),(902,147,1128)),
        ((677,2,1110),(751,118,1129)),
        ((826,-139,847),(883,117,861))]:
        cut(box('opening',a,b,CASE,G),[o])
    cut(matrix_box('slot',-72,72,-15.7,15.7,1094,1129,4,CASE),[o])
    # Link shafts, pivots and the aspirator inlet.
    for a,b,r in [((780,-137,849),(780,-137,860),6.15),
                  ((774,155,998),(774,171,998),5.3),
                  ((852,155,1041),(852,171,1041),4.9),
                  ((866,154,938),(866,168,938),7.65)]:
        cut(tube('pivot aperture',[a,b],r,CASE,G,24),[o])

def casing():
    with part(H,G,'traced',48,'four nuts and connector',out=X,
              move='Instrument panel; Instrument panel reinforcement; Front cooling unit case; Air duct (defroster); Heater hoses at the firewall'):
        # The lower leading corner rises ahead of the transmission tunnel.
        # Keeping the shoulder above the toe board leaves room for carpet.
        def outline(t):
            return fillet([(639+t,895),(676,854+t),(896-t,854+t),
                  (896-t,1120-t),(639+t,1120-t)],(13,14,10,12,9),4)
        body=prism('heater molding',outline(0),-205.8,164,CASE,G,3.4)
        body.data.shade_flat()
        cut(prism('heater chamber',outline(2.72),-203.28,161.28,CASE,G,.84),[body])
        lower_seat(body)
        features()
        # Thermal pad under the header. The heater slides up through its slot.
        matrix_box('saddle',-71,71,-13.5,13.5,856.9,861.7,4,FELT)
        for s in (-1,1):
            c=s*72.
            matrix_box('guide',c-1,c+1,-17,17,857.2,1116.9,1,CASE)
            for t in (-16.52,16.52):
                matrix_box('guide edge',c-8,c+8,t-.83,t+.83,861,1116,.6,CASE)
        # Partition slopes toward the heat exchanger and separates the
        # upper cool bypass from the lower gap in the inlet.
        box('inlet bar',(653,-205,974),(670,-161,978),CASE,G,1.9)
        box('inlet ledge',(848,-205,974),(875,-165,978),CASE,G,1.6)
        for x in (695,724):
            prism('turning vane',[(x,1090),(x+2,1090),(x+8,1113),
                 (x+8,1119),(x+6,1119),(x+6,1114)],19,100,CASE,G)
        # Split flanges and spring clips on the forward shell.
        box('case flange',(633,-202,980),(640,-0.4,983),CASE,G,.95)
        box('case flange',(633,-.4,980),(640,160,983),CASE,G,.95)
        for y in (-169,-73,13,95,146):
            box('clip land',(631,y-6,977),(640,y+6,987),CASE,G,1.8)
            prism('retaining clip',[(631,976),(638,976),(638,977),(632,977),
                (632,987),(638,987),(638,988),(631,988)],y-4.5,y+4.5,SATIN,G,.3)
        for x,y,z in EARS:
            a=p(x,y,z)
            box('pad',a-2.9*X-13*Y-12*Z,a+3*X+13*Y+12*Z,CASE,G,2.3)
            z0=min(z,1109)
            for d in (-10.,10.):
                prism('web',[(x+2,z+7),(661,z0+4),(661,z0-13),
                      (643,z0-13),(x+2,z-8)],y+d-1.55,y+d+1.55,CASE,G,.7)
            box('return',a+2*X-11*Y-9*Z,p(643,y+11,z-5),CASE,G,1)
            # The nut and exposed end of the stud sit behind the tab.
            turn('stud',a,X,[(-8.45,.1),(-8.45,3),(10,3),(11,2.3),(11,.1)],STEEL,14)
            bolt(a+3*X,6,'x',1,G,BOLT,'heater nut')
        # Support for the two tubes where they turn toward the firewall.
        box('pipe bracket ear',(631,150,1116),(647,168,1121.2),CASE,G,1.66)
        box('ear foot',(633,151,1108),(645,162,1119.4),CASE,G,1.3)
        box('inboard clamp boss',(677,-22,1119),(705,-2,1126.35),CASE,G,2)
        for v in (761,793):
            box('molded rib',(v,-192,1119),(v+2,-39,1123),IMPEL,G,.76)
        for a in MIX_BOLTS+MODE_BOLTS:
            d=-Z if a[2]<890 else Y
            turn('pedestal',a,d,[(-6,.1),(-6,5.9),(0,5.9),(0,.1)],CASE,14)

def features():
    # Stiffening webs, molded lands and foam seals around the separate
    # vent and defrost air paths. None of the lips cap the duct.
    for w,h,material,z0,z1 in [(40.8,61.4,FELT,1119.85,1120.17)]:
        outer=[(714+x,60+y)for x,y in rrect(-w,w,-h,h,7,4)]
        inner=[(714+x,60+y)for x,y in rrect(-37,37,-58,58,5,4)]
        rims=[[(x,y,z)for x,y in points] for points,z in
              [(inner,z0),(outer,z0),(outer,z1),(inner,z1),(inner,z0)]]
        loft('nozzle foam',rims,material,G,caps=False)
    for z in (910,960):
        box('rib',(895.45,-185,z),(898.2,143,z+2.12),IMPEL,G,.65)
    # Horizontal joining flange under the rear duct and vertical spot
    # gussets. Feet may be separated with the two lower screws.
    box('return flange',(895.1,-194,968),(901,137,973),CASE,G,1.25)
    for y in (-183,-142,-105,30,77,131):
        prism('stiffener',[(895.38,887),(898,894),(900,943),
              (901,969),(895.38,969)],y-.93,y+.93,IMPEL,G,.54)
    for y in (-161,111):
        for x,z in ((894,873),(894,946)):
            turn('boss',(x,y,z),X,[(0,2.3),(0,6.1),(5.7,6.1),
                   (6.55,5.1),(6.55,2.3)],CASE,20)
    for x,z in ((663,906),(678,1084),(774,998),(852,1041),(852,884)):
        r=6.2 if x>710 else 3.5
        turn('boss',(x,164,z),Y,[(-2,r),(-2,r+3.4),(-.08,r+3.4),
                   (0,r+.6),(0,r)],IMPEL,21)
    for x0,x1,z0,z1 in ((676,710,933,940),(678,708,1064,1068),
                       (824,857,989,993),(780,853,883,886)):
        box('servo rail',(x0,163.45,z0),(x1,167,z1),CASE,G,1.2)
    # A matching landing for the rear fastener of the foot duct.
    box('duct screw land',(886,-133,854.16),(903,-115,866.35),CASE,G,1.3)
    # End blocks, crimp channels and foam at the visible heater header.
    for s in (-1,1):
        u=73*s
        matrix_box('header gasket',u-2.3,u+2.3,-17,17,1118.4,1121,1.5,FELT)
    for s in (-1,1):
        matrix_box('rail',-67,67,s*16-.75,s*16+.75,1119.76,1121.5,.74,IMPEL)

def core():
    # Two tanks joined by flat tubes. Fin pitch follows the earlier
    # reference. One thin folded strip spans each pair of tubes.
    with part(CORE,G,'estimated',44,'one screw each on bracket and clamp',
              out=Z,move='; '.join((P,B,K))):
        for z0,z1 in ((862,879),(1095.9,1123.5)):
            matrix_box('header',-70,70,-13.5,13.5,z0,z1,5,ALLOY)
            for z in (z0+2,z1-2):
                matrix_box('rolled seam',-70.42,70.42,-14,14,z,z+1,5,STEEL)
        for s in (-1,1):
            matrix_box('stile',s*69-1,s*69+1,-13,13,879,1095.9,.85,ALLOY)
        spans=np.linspace(-66.3,66.3,17)
        for u in spans:
            matrix_box('flat tube',u-.96,u+.96,-12.65,12.65,878.5,1096,.88,ALLOY)
        for a,b in zip(spans,spans[1:]):
            strip=[[cp(a+1 if i%2 else b-1,v,z) for v in (-12.,12.)]
                   for i,z in enumerate(np.linspace(879.3,1095.6,241))]
            loft('folded fin',strip,SHADE,G,caps=False,closed=False,sharp=33)
        # Keep the stubs and tubes with the matrix on removal.
        water.front_tubes(ALLOY)
        for s in (-1,1):
            q=cp(56*s,0,1123.5)
            turn('pipe flange',q,Z,[(-.15,6.4),(-.15,11.6),(1.8,11.6),
                 (2.8,10.3),(2.8,6.4)],ALLOY,22)
            for z in (3.55,6.1):
                turn('crimp',q,Z,[(z,8),(z,9),(z+.95,8.75),(z+.95,8)],STEEL,22)
        for t in (-6,0,6):
            matrix_box('stiffening bead',-42,42,t-.84,t+.84,1123,1125,.6,ALLOY)

def packing():
    from lc_underhood import wall_x
    with part(P,G,'traced',24,'replace at heater disassembly',out=-X,move=H):
        # One oval with two holes. The wide lips straddle the sheet metal.
        def ring(r,x):
            return np.array([(wall_x(y)+x,y,z)for y,z in water.heater_rim(r)])
        rims=[ring(r,x)for r,x in ((18.5,-6.4),(22,-5),(22,-2.4),(16.4,-1.8),
              (16.4,1.7),(21,2.3),(21,4.85),(18.5,6.42))]
        loft('double gland',rims,RUBBER,G,caps=False)
        holes=[]
        for _,y,z in water.CORE:
            angle=np.arange(24)*math.tau/24
            # Allow the molded pipe beads to clear a rigid illustration.
            # A real packing flexes on the way over the two ridges.
            wall=np.c_[y+9.27*np.cos(angle),z+9.27*np.sin(angle)]
            holes.append(wall)
            q=p(wall_x(y),y,z)
            turn('lip',q,X,[(-7,9.28),(-7,10.8),(-6,11.55),(6,11.55),
                           (7,10.8),(7,9.28)],RUBBER,24)
        pts,faces=triangulate([water.heater_rim(18.5),*holes],6)
        for x in (-6.4,6.42):
            mesh('foam',[(wall_x(y)+x,y,z)for y,z in pts],faces,FELT,G)

def retainers():
    # The front bracket captures the pipes at the bulkhead return.
    with part(B,G,'traced',42,'one screw',out=Z,move=P):
        q=p(642,156,1155.8)
        box('upright',(636,151,1121.42),(646,161,1154),ARM,G,1.44)
        box('shelf',(633,151,1152),(665,161,1155.8),ARM,G,.9)
        box('bridge',(660,96,1144),(664,158,1153),ARM,G,.7)
        # Each capture lines up with an individual tube.
        for x,y,z in [(624,157,1158),(651,96,1138.55)]:
            poly=[]
            for r,theta in ((8.8,np.linspace(0,math.pi,17)),
                            (11.4,np.linspace(math.pi,0,17))):
                poly.extend((x+r*np.cos(a),z+r*np.sin(a))for a in theta)
            prism('half round',poly,y-5,y+5,ARM,G,.4)
        screw(q)
    with part(K,G,'traced',41,'one screw',out=Z,move=B):
        # Retaining strap close to the second header port.
        x,y,z=691,-52,1141
        poly=[]
        for r,theta in ((8.45,np.linspace(math.pi,0,21)),(10.48,np.linspace(0,math.pi,21))):
            poly.extend((z+r*np.sin(a),y+r*np.cos(a))for a in theta)
        loft('pipe clamp',[[(x+u,v,w)for w,v in poly]for u in (-5,5)],SATIN,G)
        for s in (-1,1):
            box('clamp leg',(686,y+s*9.45-1,1126),(696,y+s*9.45+1,1142),SATIN,G,.36)
        box('arm',(685,-44,1126.55),(697,-5,1128.5),SATIN,G,.55)
        screw(p(691,-12,1128.5))

MIX_BOLTS=[p(742,-159,854),p(791,-83,854),p(813,-151,854)]
MODE_BOLTS=[p(727,164,1035),p(726,164,966),p(806,164,964)]
N={'AMX':(741,-185,834),'AOS':(794,186,934),'RMS':(982,237,982)}

def plate(a,b,d,n,m,r=6.3):
    """Link with rounded ends on a shared pivot plane."""
    e=water.unit(b-a)
    f=np.cross(n,e)
    rim=[]
    for q,sg in ((b,1),(a,-1)):
        rim.extend([q+sg*r*(np.sin(phi)*f+np.cos(phi)*e)
                   for phi in np.linspace(-np.pi/2,np.pi/2,10)])
    loft('arm',[rim,np.array(rim)+d*n],m,G)

def ear(a,d,b):
    plate(a+d*.23,b+d*.23,3.54,d,LID,6.6)
    turn('bushing',a,d,[(.2,2.64),(.2,5.28),(3.93,5.28),(3.93,2.64)],SATIN,18)
    screw(a+d*4.05,d)

def mix():
    with part(MIX,G,'estimated',55,'lower vertical shaft and flap',out=-Z,move=M):
        # Position shown is illustrative. Shaft runs to an upper journal.
        q=p(780,-137,0)
        tube('shaft',[q+Z*851,q+Z*1116.8],5.45,ARM,G,22)
        turn('socket',q+Z*855,Z,[(-4,2.4),(-4,5.1),(2,5.1),(2,2.4)],IMPEL,14)
        tip=p(818,-67,0)
        plate(q+Z*873,tip+Z*873,219,Z,ARM,2.8)
        for z in (882,985,1083):
            plate(q+Z*z,tip+Z*z,2.12,Z,IMPEL,4.65)
        tube('soft edge',[tip+Z*872,tip+Z*1093],3.42,FELT,G,14)
    with part(M,G,'traced',43,'connector, three screws and wiring claw',
              out=-Z,move='; '.join((H,CORE,O))):
        # The air mix motor sits below the housing. The stamped driver
        # engages the white molded lever above it.
        box('drive',(748,-152,825),(805,-98,845),LID,G,5)
        box('molding split',(747.2,-152.8,836),(805.8,-97.2,838.6),DARK,G,1)
        box('motor',(735,-153,825),(758,-97,845),LID,G,4)
        turn('gearbox',p(776,-120,825),Z,[(0,.1),(0,22),(19,22),(19,.1)],LID,32)
        for a,b in zip(MIX_BOLTS,[(753,-143),(789,-108),(795,-135)]):
            q=p(*b,854)
            ear(a,-Z,q)
            tube('mount',[q-3*Z,q-12*Z],5.25,LID,G,14)
        box('nameplate',(767,-143,824.8),(789,-115,825.05),LABEL,G)
        for i in range(4):
            x=772+i*2.6
            box('printing',(x,-139,824.68),(x+.96,-123,824.9),DARK,G)
        c=p(768,-118,846)
        turn('motor shaft',c,Z,[(-3,.1),(-3,7),(1,7),(1,.1)],STEEL,18)
        plate(c,c+22*X,2.26,Z,SATIN,5.5)
        a=p(780,-137,848.46)
        plate(a,c+22*X+2.46*Z,2.36,Z,ARM,6)
        turn('rivet',c+22*X,Z,[(1.4,.1),(1.4,3.2),(5.5,3.2),(5.5,.1)],STEEL,16)
        connector('A25',D,p(741,-162,834),X,Z,N['AMX'],21,15,
                  {2:'P-G',3:'P-B',4:'B-Y',5:'G-R',6:'Y-G'},depth=10,
                  wire_radius=.79,wells=True)
        # Claw holds the white plug at the drive housing.
        box('claw',(757,-169,843),(761,-151,846),ARM,G,1.2)
        box('tooth',(751,-169,843),(759,-165,845.4),ARM,G,.5)

def outlet():
    with part(OUT,G,'estimated',52,'shaft and followers',out=Y,move=V):
        # The outlet vanes pivot about separate transverse axes. Leave
        # channels between the flaps to the front pair of floor outlets.
        for a,b,y0,w,r in ((p(774,0,998),p(707,0,1051),-13,172,4.8),
                            (p(852,0,1041),p(810,0,1089),-139,173,4.4)):
            if a[0]>820:
                # Clearance for the vertical air mix gate.
                b=p(837,0,1101)
            tube('spindle',[a+y0*Y,a+w*Y],r,ARM,G,20)
            plate(a+(y0+2)*Y,b+(y0+2)*Y,152-y0,Y,ARM,2.45)
            tube('seal',[b+(y0+1)*Y,b+155*Y],3.1,FELT,G,12)
            for y in (y0+13,56,143):
                plate(a+y*Y,b+y*Y,1.56,Y,IMPEL,3.94)
            if a[0]<800:
                plate(a+164.21*Y,p(795,164.21,1020),4,Y,ARM,6.7)
            else:
                plate(a+164.21*Y,p(831,164.21,1058),4,Y,ARM,6.7)
    with part(O,G,'traced',41,'three screws',out=Y,move='; '.join((H,CORE))):
        outer=fillet([(732,1024),(737,1032),(783,1032),(785,1021),
                (801,1015),(804,981),(795,971),(745,971),(732,980)],6)
        prism('mode gearbox',outer,174,196,LID,G,2.1)
        prism('body seam',outer,186,188,DARK,G,.68)
        for a,b in zip(MODE_BOLTS,[(741,1013),(741,981),(795,985)]):
            q=p(b[0],164,b[1])
            ear(a,Y,q)
            tube('pillar',[q+2*Y,q+13*Y],4.6,LID,G,14)
        box('motor',(731,175,979),(753,197,1018),LID,G,4)
        turn('hub',p(774,168.8,998),Y,[(0,5.25),(0,9.65),(6.2,9.65),(6.2,5.25)],LID,20)
        tube('drive dog',[p(774,172.24,998),p(774,174.3,998)],5.8,STEEL,G,14)
        box('nameplate',(759,195.8,983),(790,196.3,1009),LABEL,G,1)
        for z in (990,994,1001):
            box('text',(763,196.25,z),(775,196.5,z+.86),LID,G)
        connector('A26',D,p(788,186,960),-X,Y,N['AOS'],30,11,
                  {1:'GR',2:'BR-W',3:'W',4:'P-L',5:'B-W',6:'R-L',7:'W-B'},
                  depth=13,wire_radius=.7,wells=True)
    with part(LINK,G,'traced',44,'release at vent duct',out=Y,move=F):
        a,b=p(795,168.47,1020),p(831,168.47,1058)
        plate(a,b,3.5,Y,ARM,5.4)
        for q in (a,b):
            turn('clevis',q,Y,[(-.19,.1),(-.19,3.9),(4.5,3.9),(4.5,.1)],IMPEL,14)
            tube('retainer',[q+4.54*Y+3*X,q+4.54*Y-3*X],.58,STEEL,G,8)

def feet():
    # The driver end stops before the pedal arm. The other passes
    # beneath the evaporator pan. The mouths remain open at both ends.
    with part(F,G,'traced',41,'two screws',out=-Z,move=M):
        profile=[(-229,858,778,31,14),(-215,857,785,32,15),
            (-198,856,819,33,13),(-181,855,833,33,16),(-159,855,836,33,17.75),
            (130,855,836,33,17.75),(151,853,834,33,16),
            (174,849,824,32,15),(184,848,818,32,15)]
        def shape(t):
            return [[(x+u,y,z+v)for u,v in rrect(-w+t,w-t,-h+t,h-t,6.2-t,5)]
                    for y,x,z,w,h in profile]
        a,b=shape(0),shape(1.92)
        trunk=loft('foot plenum',a+b[::-1]+[a[0]],LID,G,caps=False)
        cut(box('foot inlet',(826,-139,850),(883,117,860),LID,G),[trunk])
        for s in (1,-1):
            i=0 if s<0 else -1
            rim,bead=np.array(a[i]),np.array(shape(-2.1)[i])
            loft('flared outlet',[rim,bead,bead-s*Y*4,rim-s*Y*4,rim],DARK,G,caps=False)
            for x in (844,870):
                y=profile[i][0]
                box('web',(x-1,y-1 if s>0 else y,profile[i][2]-14),
                    (x+1,y if s>0 else y+1,profile[i][2]+14),LID,G,.38)
        for x,y,sg in ((814,95,-1),(896,-124,1)):
            q=p(x,y,850)
            box('mount',q-8*X-9*Y,q+8*X+9*Y+3.8*Z,LID,G,1.2)
            box('rib',q-3*X-2*Y-8*Z,q+3*X+2*Y,LID,G,.6)
            screw(q-8*Z,-Z)
        for y in (-109,-29,41,85):
            box('web',(823,y-1,816.55),(887,y+1,820),DARK,G,.9)

def sensor():
    # R7 front thermistor behind the grille. Earlier RM captions may
    # mention R27, the rear interior lamp. Use AC-FRO 4 and 8MW fig. 1.
    a=p(1048.3,237,952)
    n=water.unit([1,0,-.34])
    v=np.cross(n,Y)
    with part(R,G,'traced',42,'clip at lower panel',out=-X,move='Lower No.1 panel'):
        f=a-n*6
        turn('inlet',a,n,[(-34,6.1),(-34,8.2),(-23,8.2),(-21,11),(-5,11),
                      (-4,13),(-.46,13),(-.46,8.65),(-13,7.2),(-34,6.1)],LID,22)
        tube('thermistor leads',[a-n*9+7*Y,a-n*9-7*Y],.42,STEEL,G,7)
        turn('probe',a-n*9,Y,[(-3,.1),(-3,1.96),(2,1.96),(3,.1)],DARK,14)
        for s in (-1,1):
            q=f+12.4*s*Y
            loft('spring clip',[[q+u*n+w*v+j*s*Y for u,j in
                ((-12,-2),(-3,1),(3,1),(3,2),(-4,2),(-12,-1))]for w in (-4,4)],LID,G)
        box('electrical flange',(1016,228,975),(1038,246,987),LID,G,1.8)
        box('bridge',(1021,229,966),(1039,245,980),LID,G,2.2)
        connector('R7',D,p(1008,237,982),-Y,Z,N['RMS'],16,11,{1:'Y-G',2:'B'},
                  depth=10,wire_radius=.84,wells=True)
    with part(AS,G,'estimated',55,'room temperature sampling tube',out=Y,move=R):
        q=p(866,164.32,938)
        turn('jet',q,Y,[(-5,4.5),(-5,6.3),(0,6.3),(0,11.25),
                       (2,11.25),(3,9),(12,9),(15,7.55),(15,4.5)],IMPEL,18)
        path=water.bend([q+Y*14.6,p(866,185,938),p(886,187,938),
                p(916,189,941),p(937,204,942),p(956,227,951),
                p(979,237,970),a-47*n,a-36.3*n],10)
        hollow('sample hose',path,5.7,7.64,HOSE,G,14)
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
        at=lambda t: np.array([np.interp(t,d,q)for q in path.T])
        for t in np.arange(2.5,d[-1]-3,3.2):
            turn('flute',at(t),at(t+1)-at(t-1),
                 [(-.85,7.28),(-.58,8.55),(.58,8.55),(.85,7.28)],HOSE,14)
        turn('sleeve',a,n,[(-39,8.84),(-39,9.65),(-34.16,9.65),(-34.16,6.12),(-35.93,6.12),(-35.93,8.84)],IMPEL,18)

def build():
    casing()
    packing()
    retainers()
    core()
    outlet()
    mix()
    feet()
    sensor()
