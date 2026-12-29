"""Power steering for a 2006 U.S. Land Cruiser without VGRS.

See lc_rack.py for hydraulic gear and shafts. Geometry follows
U.S. RM0010U, EPC 44-01 / 44-04 and late U.S. owner photos.
Hose bends, stopper tab and reservoir dimensions are illustrative.
See route() and lc_front_coolers.py for installed hydraulic paths."""
import json, os
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe, cut
from lc_mat import RESERV, BRASS
from lc_engine import ALU, CAST, HOSE
DARKP = DARK
from lc_frame import turn
from lc_brakes import coil
import lc_rig as RG
A = 'Steering'; G = 'Steering'; TAU = 2*math.pi; HERE = os.path.dirname(os.path.abspath(__file__)); N_ = lambda v: np.array(v, float)/np.linalg.norm(v); P_ = lambda *a: np.array(a, float)
RI, TE = RG.HP['ri'], RG.HP['te']
Y1 = (0, 1, 0)
from lc_rack import VA,WA,WC,GD,GT,FACE as FACING,EP as E_,gear
XP, YP, ZP = -363., -278., 787.65                                                                    # pump: rear face of the pulley, axis (lc_engine.py)
RV = P_(-52, -536, 926)                                                                           # reservoir, middle of the bottom
# RM0000018O2000X step 5. The pressure banjo sits below and
# outboard of the flare fitting. The crossover tubes use the other face.
# Fittings on the inboard face of the reservoir. The large suction
# elbow sits below the return nipple, as on the late U.S. assembly.
from lc_vent import BANJO as PRESS
LINES = {'Power steering suction hose': (11, [RV+[23,47,-11], RV+[23,79,-11],
            P_(-47,-419,912), P_(-120,-394,897), P_(-239,-378,885),
            P_(-283,-372,878), P_(-297,-355,863),
            P_(-300,-350,841), P_(-300,-350,812)]),
         'Power steering pressure hose': (8, [PRESS, PRESS+[0,-26,0],
            P_(-338,-354,829),P_(-280,-150,474), E_['pt']+[0,-26,4], E_['pt']+[0,-9,1]]),
         'Power steering return hose': (8, [P_(-475,-453,765), P_(-437,-453,765), P_(-298,-170,478), E_['rt']+[0,-26,4], E_['rt']+[0,-9,1]])}
LINES = {k: (r, [[round(float(x), 1) for x in p] for p in q]) for k, (r, q) in LINES.items()}
def route(n):
    f = HERE+'/lc_steering_lines.json'
    r = json.load(open(f)).get(n) if os.path.exists(f) else None
    if 'suction' in n or not r:return LINES[n][1]
    if 'pressure' in n:
        # Pipe leaves the side of the banjo, clear of the bolt and
        # suction neck, before joining the section that crosses the rack.
        return [PRESS.tolist(),[-338,-350,852],[-338,-360,847],[-338,-364,837],
            [-332,-366,811],[-308,-376,781],[-242,-342,756],[-217,-279,740]]+[
            p for p in r if p[2]<732 and p[1]<-155]+[
            [-267,-150,483],[-289,-143,451],[-308,-129,419],
            [-311,-105,400],[-311,-68,399],[-311,22,399],[-311,70,399],
            [-311,139,399],[-310,212,399],[-298,260,399],[-286,288,415],
            [-263,306,449],[-220,315,463],[-184,305,458],[-177,289,445],
            (E_['pt']+20*N_(GT-.32*GD+.71*VA)).tolist(),E_['pt'].tolist()]
    # Return circuit includes the air cooled loop behind the grille.
    return [[-475,-453,765],[-437,-453,765],[-383,-434,739],[-365,-398,700],
            [-339,-344,659],[-326,-310,597],[-308,-275,543]]+[
            q for q in r if q[2]<537 and q[1]<-165]+[
            [-306,-159,479],[-316,-135,452],[-313,-102,422],[-311,-68,419],
            [-311,22,419],[-311,70,419],[-311,136,419],[-315,176,443],
            [-291,192,458],[-263,206,474],[-235,218,487],[-196,232,493],
            (E_['rt']+FACING['rt']*29).tolist(),
            (E_['rt']+FACING['rt']*15).tolist(),E_['rt'].tolist()]
def ends():
    import lc_tierod
    d = N_(TE-RI)
    with part('Steering rack boot', A, 'traced', 15, 'clamp inside, clip outside', out=(0, 1, 0)):
        lc_tierod.boot(RI,d)
    with part('Steering rack end', A, 'traced', 15, 'thread, with a claw washer', '132', out=(0, 1, 0)):
        lc_tierod.rod(RI,TE,d)
    with part('Tie rod end', A, 'traced', 15, 'castle nut with cotter pin, lock nut', 'castle nut 122, lock nut 55', out=(0, 1, 0)):
        lc_tierod.tie(TE,d)

def pump_seats():
    # RM0000018NY000X. Three threaded bosses behind the P/S casting.
    # The supporting webs are schematic. Keep the rear case and the
    # four cover bolts clear so the complete pump can come forward.
    from lc_lib import prism
    def web(poly,x0,x1):
        return prism('supporting web',poly,x0,x1,ALU,'Engine',
                     frame=lambda y,z,x:np.stack([x,YP+y,ZP+z],-1))
    for y,z in ((33,33),(33,-33),(-33,-33)):
        p=(0,YP+y,ZP+z)
        r=4.7 if z>0 else 8.2
        lathe_x('mounting seat',p,[(4.21,-296.8),(r,-296.8),
            (r,-254),(.1,-254),(.1,-260),
            (4.21,-260),(4.21,-296.8)],ALU,'Engine',24)
        if z>0:
            web([(37.35,30),(42,30),(42,36),(37.35,36)],-296.8,-255)
    web([(30,34),(35,40),(49,27),(49,-27),(38,-38),(32,-35),
         (42,-24),(42,23)],-257.5,-250)
    web([(37,-35),(30,-39),(23,-37),(8,-36),(-29,-38),(-34,-36),
         (-32,-30),(-24,-30),(26,-29),(33,-31)],-257.5,-251)
    web([(45,10),(55,14),(55,-12),(47,-27),(43,-23)],-257.5,-250)

def pump():
    c = P_(0, YP, ZP); w = (-.4, -1, 0)
    # U.S. RM0010U RM0000018NY000X sheet 2 and RM0000018O1000X.
    # Four access windows and a single shaft/pulley, confirmed by 44303-60010.
    # The central bolt is only fitted for a rotating-torque check.
    from lc_lib import prism
    def extrude(n,poly,x0,x1,m):
        return prism(n,poly,x0,x1,m,G,frame=lambda y,z,x: np.stack([x,YP+y,ZP+z],-1))
    def disc(n,pr,m,seg=48,q=c):
        return lathe_x(n,q,pr+[pr[0]],m,G,seg)
    def axial_hole(y,z,r,x0,x1,seg=22):
        cut(extrude('cutter',[(y+r*math.cos(t),z+r*math.sin(t))
             for t in np.linspace(0,TAU,seg,endpoint=False)],x0,x1,ALU))
    def shaft_profile(clearance):
        return [((r+clearance)*math.cos(t),(r+clearance)*math.sin(t))
                for j in range(18) for k,r in ((0,6.6),(.18,7.35),(.56,7.35),(.74,6.6))
                for t in [TAU*(j+k)/18]]
    def seal(n,x,r,w):
        return disc(n,[(r+w*math.cos(t),x+w*math.sin(t))
                    for t in np.linspace(0,TAU,8,endpoint=False)],RUBBER,48)
    with part('Power steering pump pulley', A, 'traced', 25, 'Integral shaft', '', (-1,0,0),
              'Power steering pump rotor and vanes'):
        disc('pressed web',[(10,-379),(15,-379),(17,-376),(35,-376),
              (41,-380),(59.9,-380),(59.9,-376.2),(42,-376.2),(36,-372.2),
              (16,-372.2),(14,-369),(10,-369)],BLACK,64)
        # Four kidney-shaped openings. The broad end exposes the mounting ears.
        for j in range(4):
            t=TAU*(j+.5)/4
            a,b=math.cos(t),math.sin(t)
            poly=fillet(np.array([(55,-13),(57,0),(55,13),(50,21),(38,21),(32,16),
                    (32,10),(23,8),(21,0),(23,-8),(32,-10),(32,-16),(38,-21),(50,-21)],
                    float),4,5)
            cut(extrude('cutter',[(y*a-z*b,y*b+z*a) for y,z in poly],-386,-363,DARK))
        disc('six grooves',[(59,-389.5),(60,-391),(64.0,-391),(64.82,-389.5),(64.82,-386.5)]+
             [(64.82-3.1*(k%2),-385.9+1.78*k) for k in range(13)]+
             [(64.82,-363.6),(64,-363),(60,-363),(59,-364)],BLACK,72)
        for x in (-389.2,-364.1):
            disc('rim edge',[(64.75,x-.23),(64.94,x),(64.75,x+.23)],DARK,72)
        disc('collar',[(9.3,-380),(12.5,-380),(13.2,-379),(13.2,-369),
              (13.9,-368),(13.9,-366.6),(12.5,-365),(9.3,-365)],DARK,40)
        disc('pulley shaft',[(.05,-362),(3.5,-365),(3.5,-379),(4.3,-380),
              (8.6,-380),(9.25,-379),(9.25,-365),(9,-364),(9,-291),
              (7.4,-290.3),(7.4,-284.6),(6.45,-284.6),(6.45,-284.25),
              (.05,-284.25)],STEEL,48)
        for i in range(6):
            x=-378+i*1.25
            disc('thread',[(3.55,x-.5),(3.03,x),(3.55,x+.5)],DARK,20)
        extrude('drive splines',shaft_profile(0),-284.3,-272.45,STEEL)
        disc('rear journal',[(.05,-272.5),(6.4,-272.5),(6.4,-272.2),
              (5.9,-272.15),(5.9,-271.05),(6.1,-270.95),(6.1,-261.6),
              (5.3,-261),(.05,-261)],STEEL,36)

    rear_pts=((19,32),(35,-13),(-8,-37),(-19,32))
    mount_pts=((33,33),(33,-33),(-33,-33))
    guide=(23.92,-2.6)
    with part('Power steering pump', A, 'traced', 35, 'Three mounting bolts', '17', w,
              'Drive belt; Power steering suction hose; Power steering pressure hose; Power steering idle-up hoses'):
        disc('front casting',[(14.3,-359),(18,-359),(19.5,-357),(20,-347),
              (26,-343),(29,-336),(29,-326),(32,-320),(32,-305),
              (35.5,-300),(35.5,-280),(36.4,-279.5),(36.4,-271.8),
              (30.4,-271.8),(30.4,-289),(9.68,-289),(9.68,-353),
              (14.3,-353)],ALU)
        disc('sleeve',[(9.025,-352.85),(9.62,-352.85),(9.62,-327),(9.025,-327)],BRASS)
        disc('front bearing shoulder',[(19.45,-355.4),(21.4,-355.4),(22,-354),
              (21,-352.5),(19.45,-352.5)],ALU)
        for y,z in mount_pts:
            q=c+[0,y,z]
            u=np.array([y,z],float)/math.hypot(y,z)
            v=np.array([-u[1],u[0]])
            extrude('cast rib',[u*r+v*t for r,t in ((17,4),(17,-4),(42,-6),(42,6))],
                    -345,-300,ALU)
            disc('mount boss',[(4.45,-351),(9.4,-351),(10.6,-349),
                  (10.6,-319),(9.4,-317),(9.4,-297),(4.45,-297)],ALU,24,q)
        # The pressure gallery (27 mm union) and vacuum valve are distinct.
        ctr=np.array([PRESS[0],PRESS[1],0])
        # The raised RH union must clear the lower mounting eye of the
        # timing cover. The offset and webs are visual approximations.
        box('valve block',(-353,-343,805),(-320,-292,835),ALU,G,4.5)
        box('shoulder',(-351,-338,787),(-321,-296,816),ALU,G,4)
        box('stopper pad',(-359.5,-343,827),(-353.8,-321,839),ALU,G,1.4)
        lathe_v('machined boss',ctr,[(.1,788),(11,788),(14.8,792),
            (15,827),(16,828),(16,836),(14.7,837.5),(.1,837.5),(.1,788)],ALU,G,32)
        for dx in (-349,-325):
            prism('valve rib',[(-335,793),(-319,780),(-294,780),(-294,819),
                  (-335,819)],dx,dx+3,ALU,G,.9)
        cut(lathe_v('cutter',ctr,[(.04,790.8),(7,790.8),(7,826),
            (11.3,826),(11.3,855),(.04,855),(.04,790.8)],ALU,G,32))
        # Suction flange faces forward. One bolt retains the lower lug.
        disc('suction socket',[(8.85,-288),(12.8,-288),(12.8,-274),
            (8.85,-274)],ALU,30,c+[0,-41,1])
        disc('suction ear',[(3.75,-288),(8.5,-288),(8.5,-274),
            (3.75,-274)],ALU,22,c+[0,-40,-17])
        box('reinforcement',(-288,YP-42,ZP-20),(-275,YP-24,ZP+10),ALU,G,2)
        for y,z in rear_pts:
            disc('rear boss',[(1.3,-304),(7.6,-304),(9,-302),(9,-271.8),
                (1.3,-271.8)],ALU,22,c+[0,y,z])
        for y,z in rear_pts:axial_hole(y,z,4.25,-305.5,-270.1,18)
        axial_hole(-41,1,8.84,-290,-273)
        axial_hole(-40,-17,3.75,-290,-272)
        # Shoulder clearance around the suction elbow and its retaining bolt.
        axial_hole(-41,1,11.95,-310.4,-288.01)
        axial_hole(-40,-17,8.4,-299,-288.03)
        cut(extrude('cutter',[(-41+r*math.cos(t),h+r*math.sin(t)) for h,r,ang in
             ((1,10.48,0),(-17,7.25,math.pi)) for t in np.linspace(ang,ang+math.pi,15)],-294,-288.025,ALU))
        cut(lathe_v('cutter',(-300,-340,0),[(.1,786),(10.67,786),
            (10.67,816),(.1,816),(.1,786)],ALU,G,30))
        # Relieve the lower outboard web for the complete suction elbow.
        boxcut = box('cutter',(-311.85,-370,778),(-293.2,-320.3,830),ALU,G,2)
        cut(boxcut)
        # Machine the pump cavity through any adjoining cast ribs.
        axial_hole(0,0,30.35,-289,-270,52)
        axial_hole(*guide,1.67,-294,-287,16)
        for y,z in mount_pts:
            axial_hole(y,z,4.45,-353,-271)
            bolt((-351,YP+y,ZP+z),8,'x',-1,G,STEEL)
            disc('shank',[(.05,-351),(4,-351),(4,-263),(3,-262),(.05,-262)],
                    STEEL,18,c+[0,y,z])

    with part('Power steering suction port union', A, 'traced',35,
              'One bolt and new O-ring','12',(-1,0,0),'Power steering suction hose'):
        q=c+[0,-41,1]
        extrude('retainer',[(-41+r*math.cos(t),h+r*math.sin(t)) for h,r,ang in
             ((1,10.3,0),(-17,7,math.pi)) for t in np.linspace(ang,ang+math.pi,14)],-291.8,-288.1,STEEL)
        axial_hole(-41,1,8,-294,-286)
        axial_hole(-40,-17,4.25,-294,-286)
        disc('suction seat',[(6,-300),(9.4,-300),(10,-298.5),(10,-292),
             (7.95,-292),(7.95,-287.2),(6.9,-287),(6.9,-284.3),
             (7.95,-284),(7.95,-281),(6,-281)],DARK,26,q)
        disc('port seal',[(7,-286.9),(8.15,-286.9),(8.7,-286.4),(8.7,-285.1),
             (8.15,-284.5),(7,-284.5)],RUBBER,28,q)
        bolt((-291.85,YP-40,ZP-17),7,'x',-1,G,STEEL)
        disc('shank',[(.05,-292),(3.4,-292),(3.4,-275),(.05,-275)],
            STEEL,18,c+[0,-40,-17])
        from lc_lube import hollow
        bend=curve([(-297,-319,788.65),(-301,-320,788.65),
                    (-301,-327,789.7),(-300,-337,791),(-299,-346,796),
                    (-300,-350,804),(-300,-350,811)],2.2)
        hollow('suction elbow',bend,6,8.7,DARK,G,24)
        lathe_v('barb',(-300,-350,0),[(6,805),(8.8,805),(9.4,807),
          (9.4,809),(8,810),(8,824),(8.7,826),(8.7,828),(8,829),
          (6,829),(6,805)],DARK,G,24)
        for z in (805,808):
            lathe_v('casting lip',(-300,-350,0),[(9.25,z),(10.15,z+.4),
                (10.15,z+1.5),(9.25,z+1.8),(9.25,z)],BLACK,G,24)

    with part('Power steering pump shaft seal',A,'traced',35,
              'Press to seat with the fluid-coated lip oriented per Toyota','',(-1,0,0),
              'Power steering pump pulley'):
        disc('lip',[(9.1,-358),(10.1,-358),(11.3,-357),(11.3,-358.9),
              (14.15,-358.9),(14.15,-353.15),(13.25,-353.15),(13.25,-357.5),
              (12.1,-357.5),(10.5,-355.5),(9.1,-354.4),(9.45,-356)],RUBBER)
        seal('garter spring',-355.4,10.8,.45)
        disc('seal carrier',[(12.2,-358.95),(13.9,-358.95),(13.9,-358.8),
              (12.2,-358.8)],DARK)
    with part('Power steering pump rear housing',A,'traced',35,
              'Four bolts and new gasket','22',(1,0,0),
              'Power steering pump; Power steering suction port union; Power steering pressure port union'):
        disc('cover',[(9.6,-271),(36.4,-271),(36.4,-268),(34,-267),
            (33,-266),(28,-265),(24,-263),(17,-263),(13,-259.7),
            (.08,-259.7),(.08,-260.8),(8,-260.8),(8,-270),(9.6,-270)],ALU)
        disc('gasket',[(30.8,-271.76),(36.5,-271.76),(36.5,-271.07),
            (30.8,-271.07)],DARK)
        disc('rear bushing',[(6.13,-270),(7.92,-270),(7.92,-261.2),(6.13,-261.2)],BRASS,36)
        for y,z in rear_pts:
            disc('lug',[(1.45,-271),(9,-271),(9,-267),(8.3,-266),
                  (1.45,-266)],ALU,22,c+[0,y,z])
            disc('washer surface',[(1.4,-266),(8.6,-266),(8.6,-265.5),
                  (1.4,-265.5)],STEEL,22,c+[0,y,z])
        for y,z in rear_pts:axial_hole(y,z,4.3,-272,-261,18)
        for y,z in mount_pts:axial_hole(y,z,4.6,-273,-259)
        for y,z in rear_pts:
            bolt((-265.5,YP+y,ZP+z),8,'x',1,G,STEEL)
            disc('shank',[(.1,-295),(3.8,-295),(3.8,-265.6),(.1,-265.6)],
                 STEEL,18,c+[0,y,z])

    with part('Power steering pump side plate',A,'traced',35,
              'New front housing and side plate O-rings. Align index holes.','',(1,0,0),
              'Power steering pump rotor and vanes; Power steering pump cam ring'):
        disc('side plate',[(8,-288.65),(10,-288.65),(10,-287.25),(13.5,-287.25),
            (13.5,-288.65),(26,-288.65),(26,-287.25),(28.5,-287.25),
            (28.5,-288.65),(30,-288.65),(30,-284.42),(8,-284.42)],STEEL,52)
        for s in (0,math.pi):
            for a,b,r0,r1 in ((.06,.52,14.8,18.2),(.775,1.65,20,23.15),(2.2,2.65,17,20)):
                tt=np.linspace(s+a,s+b,9)
                cut(extrude('cutter',[(r*math.cos(t),r*math.sin(t))
                     for r,seq in ((r0,tt),(r1,tt[::-1])) for t in seq],-290,-284,ALU))
        axial_hole(*guide,1.64,-290,-284,16)
        for r in (11.65,27.25):seal('o ring',-288.16,r,.75)
        disc('dowel',[(.08,-293.5),(1.5,-293.5),(1.5,-275.5),(.08,-275.5)],
             STEEL,16,c+[0,*guide])

    X0,X1=-284.1,-272.4
    rr=lambda t: 23.85-2.0*math.cos(2*t)
    with part('Power steering pump cam ring',A,'traced',35,
              'Align index holes with inscribed face to rear housing','',(1,0,0),
              'Power steering pump rear housing'):
        # Two expanding and two contracting sectors per turn.
        n=72
        verts=[(x,YP+r*math.cos(t),ZP+r*math.sin(t)) for x in (X0-.1,X1+.36)
              for w in (0,1) for t in np.linspace(0,TAU,n,endpoint=False)
              for r in [rr(t) if w else 30.1]]
        mesh('cam ring',verts,[(a*n+i,a*n+(i+1)%n,b*n+(i+1)%n,b*n+i)
            for a,b in ((0,1),(1,3),(3,2),(2,0)) for i in range(n)],STEEL,G,30,False,True)
        axial_hole(*guide,1.67,X0-1,X1+1,16)
        extrude('face mark',[(23,-17),(24,-16),(21,-13),(20,-14)],X1+.35,X1+.46,DARK)

    with part('Power steering pump rotor and vanes', A, 'estimated',35,
              'New shaft snap ring. Ten plates with rounded edges out.','',(1,0,0),
              'Power steering pump rear housing'):
        phase=.19
        poly=[]
        R=21.45
        for i in range(10):
            t=TAU*i/10+phase
            u=np.array([math.cos(t),math.sin(t)])
            v=np.array([-math.sin(t),math.cos(t)])
            # 1.43 mm plate in a 1.45 mm radial slot. Rounded working edge.
            poly.extend([u*r+v*s for r,s in ((21.43,-.725),(12.6,-.725),(12.6,.725),(21.43,.725))])
            for a in np.linspace(t,t+TAU/10,10)[1:-1]:poly.append([R*math.cos(a),R*math.sin(a)])
            h=rr(t)-.21
            extrude('vane',[u*(h-9.2)-v*.715]+[u*(h-.715+.715*math.cos(a))+v*.715*math.sin(a)
                for a in np.linspace(-math.pi/2,math.pi/2,10)]+[u*(h-9.2)+v*.715],X0+.03,X1-.03,BRASS)
        extrude('slotted rotor',poly,X0,X1,DARK)
        cut(extrude('cutter',shaft_profile(.10),X0-1,X1+1,ALU))
        extrude('rotor mark',[(13,-9),(14,-8),(11,-5),(10,-6)],X1-.01,X1+.09,STEEL)
        extrude('retainer',[(r*math.cos(t),r*math.sin(t))
             for r in (8,6.04) for t in np.linspace(.25,TAU-.25,42)[::(1 if r==8 else -1)]],
                -272.12,-271.22,STEEL)
    # RM0000018NY000X and RM0000018O1000X. Union-to-pump and
    # pressure-hose bolt are different joints. Illustrative internals.
    ctr=P_(PRESS[0],PRESS[1],0)
    with part('Power steering pressure port union',A,'estimated',40,out=(0,0,1),
              move='Power steering pressure hose'):
        # Toyota specifies a 27 mm socket for the union itself.
        af=27/math.sqrt(3)
        lathe_v('seat',ctr,[(4.5,827),(9.8,827),(10,833),(8.95,833),
             (8.95,836),(10.7,836),(10.7,837.68),(13,837.68),(13,838.3),
             (8.1,838.3),(8.1,830),(4.5,830),(4.5,827)],STEEL,G,32)
        lathe_v('flats',ctr,[(9.35,838.2),(af-.65,838.2),(af,838.65),
              (af,843.2),(af-.65,843.8),(9.35,843.8),(9.35,838.2)],STEEL,G,6)
        lathe_v('seat rim',ctr,[(8.11,843.2),(12.5,843.2),(12.5,843.78),
              (8.11,843.78),(8.11,843.2)],STEEL,G,32)
        for i in range(4):
            h=827.2+i*1.3
            lathe_v('thread',ctr,[(9.7,h),(10.8,h+.55),(9.7,h+1)],DARK,G,24)
    with part('Power steering port O-ring',A,'estimated',40,out=(0,0,1),
              move='Power steering pressure port union'):
        lathe_v('seal',ctr,[(9.18,834),(9.49,833.2),(9.8,833.2),(10.45,834),
             (10.45,835),(9.8,835.8),(9.49,835.8),(9.18,835),(9.18,834)],RUBBER,G,22)
    with part('Power steering flow control valve', A, 'estimated',35,out=(0,0,1),
              move='Power steering pressure port union'):
        from lc_plenum import drill
        spool=lathe_v('spool',ctr,[(1.25,812),(3.5,812),(3.5,814),
             (6.55,814),(6.55,816),(4.4,816),(4.4,819),(6.55,819),
             (6.55,823),(5.8,823),(5.8,824),(6.55,824),(6.55,826),
             (4.1,826),(4.1,829),(1.25,829),(1.25,812)],BRASS,G,26)
        for ax,h in ((np.array((8,0,0)),821),(np.array((0,8,0)),817.5)):
            u=ctr+[0,0,h]
            drill(tube('cross drill',[u-ax,u+ax],1.1,BRASS,G,14),spool)
    with part('Power steering valve spring',A,'estimated',40,out=(0,0,1),
              move='Power steering flow control valve'):
        coil('spring',ctr+[0,0,792],ctr+[0,0,813],5,.72,6.5,STEEL,hook=False)
    reservoir()

def reservoir():
    from lc_bay_detail import TIN, label
    from lc_mat import mat
    ink=mat('Reservoir level marks',(127,105,59),.12,.62)
    pc=mat('Reservoir molding',(185,154,79),.04,.58)
    lettering=mat('Cap lettering',(95,95,89),.1,.65)
    with part('Power steering reservoir', A, 'traced', 60, 'Two bolts', '', (0, 0, 1)):
        def shell(k,z):
            return [RV+[a,b,z] for a,b in
                fillet(np.array([(-46+k,-42+k),(46-k,-42+k),(46-k,42-k),(-46+k,42-k)],float),
                       max(3,13-k),6)]
        loft('tank',[shell(k,z) for k,z in ((12,-3),(4,0),(2,4),(0,40),(-2,41),
              (-2,45),(0,47),(1,74),(3,80),(7,84),(14,88),(17,89))],RESERV,G)
        loft('seam',[shell(k,z) for k,z in ((0,40),(-3,40),(-3,42),(-2.2,43),
              (-3,44),(-3,46),(0,46))],pc,G,caps=False)
        # Hollow center and neck with lip and twist-lock lugs.
        cut(loft('cutter',[shell(k,z) for k,z in ((12,0),(6,4),(2,42),
              (3,74),(7,81),(17,86))],RESERV,G))
        cut(lathe_v('cutter',RV,[(.1,81),(18.7,81),(18.7,96),(.1,96),(.1,81)],RESERV,G,36))
        lathe_v('neck',RV,[(18.75,86.5),(21,86.5),(22,88),(22,89.5),
            (20.8,89.5),(20.8,99),(22,99),(22,101),(18.75,101),(18.75,86.5)],pc,G,32)
        for j in (-1,1):
            box('bayonet',RV+[-8,j*21-1.7,95],RV+[8,j*21+1.7,98],pc,G,.6)
        # Raised fill marks on the inboard side of the tank.
        for h,t in ((58,'HOT'),(32,'COLD')):
            label(t,RV+[14,42.15,h],4.1,23,ink,(-1,0,0),(0,0,1),G)
            for z in (h-5,h+5):
                box('level',RV+[-.5,40,z-.47],RV+[26,42.23,z+.47],pc,G,.42)
        # Suction elbow below the tank and return nipple on the side.
        q=RV+[23,7,0]
        lathe_v('sump',q,[(7,1),(11,1),(11,-9),(9,-12),(7,-12),(7,1)],pc,G,22)
        for p,r,l in ((RV+[23,47,-11],8.3,49),(RV+[-22,47,23],6.9,7)):
            turn('port',p,Y1,[(-l,r-1.7),(-l,r),(-l+3,r+2),(-2,r+2),
                   (-2,r),(21,r),(23,r+1),(25,r+1),(27,r),(27,r-1.7)],pc,24)
            turn('grommet',p,Y1,[(-4,r+1.7),(-4,r+3.5),(-.2,r+3.5),(-.2,r+1.7)],BLACK,22)
        # Fender-side strap and mounting ears.
        box('strap',RV+[-41,-48,4],RV+[42,-40,26],BLACK,G,2)
        for j in (-1,1):
            x,y=j*57,-18
            box('strap end',RV+[j*45-2,-46,3],RV+[j*45+2,-11,26],BLACK,G,1.4)
            box('mount',RV+[x-14,y-11,3],RV+[x+14,y+11,6],BLACK,G,1.4)
            lathe_v('washer',RV+[x,y,6],[(4,0),(9.6,0),(9.6,1.7),(4,1.7),(4,0)],TIN,G,16)
            bolt(RV+[x,y,7.7],7,'z',1,G,STEEL)
    with part('Power steering reservoir cap', A, 'traced', 60, 'Turn', '', (0, 0, 1)):
        lathe_v('cap seat',RV,[(.1,101.4),(24.2,101.4),(24.2,95),
              (29,95),(29,108),(25,110),(.1,110)],BLACK,G,48)
        # Cap dipstick and separate tank marks are both shown in OM60B63U.
        lathe_v('plug',RV,[(.1,98),(14.7,98),(16.4,99.2),(16.4,101.5),
              (.1,101.5)],RESERV,G,24)
        box('dipstick',RV+[-3.8,-1.6,16],RV+[3.8,1.6,98.5],pc,G,1.25)
        for z in (27,37,53,63):
            box('dipstick line',RV+[-3.9,-1.92,z-.36],RV+[3.9,1.92,z+.36],ink,G,.3)
        # Sixteen rounded scallops and raised lettering as on 44305-32020.
        loft('grip',[[RV+[r*math.cos(t),r*math.sin(t),z] for t in
            np.linspace(0,TAU,112,endpoint=False) for r in [base+1.1*math.cos(16*t)]]
            for z,base in ((96,29),(97.3,31),(106.6,31),(108,30))],BLACK,G,caps=False)
        for t,x,size,w in (('OPEN',15,3.1,19),('POWER STEERING',4,4.4,48),
                            ('FLUID',-3,4.4,19),('ATF',-14,3,14)):
            label(t,RV+[x,0,110.14],size,w,lettering,(0,1,0),(1,0,0),G)

def hoses():
    import lc_vent
    lc_vent.idle()
    import lc_front_coolers
    lc_front_coolers.steering()
    for n, (r, _) in LINES.items():
        what={'suction':'Spring clamps','pressure':'Pump union bolt, gear feed bolt',
              'return':'Cooler clamp, gear flare nut'}[n.split()[2]]
        spec={'suction':'','pressure':'Pump 50, gear 42','return':'Check RM return-union figures before tightening'}[n.split()[2]]
        with part(n,A,'estimated',60,what,spec,(0,0,1)):
            q=np.array(route(n),float)
            if 'suction' in n:
                lc_front_coolers.hose(q,A,r)
                continue
            c=curve(q,10)
            k=int(np.argmin(np.linalg.norm(c-((-266,-151,490) if 'pressure' in n else (-303,-161,480)),axis=1)))
            start=14 if 'pressure' in n else 0
            if 'return' in n:
                lc_front_coolers.sleeved_hose(c[:k],r,7.2,17,((1,0,0),32),name='hose')
            else:
                tube('hose',c[start:k],r,HOSE,G,16,transport=True)
            tube('tube',c[k-3:(-1 if 'pressure' in n else None)],5,STEEL,G,14,transport=True)
            for i,step in ((start,1),(k-1,-1)):
                if i==0:continue
                axis=N_(c[i+step]-c[i])
                turn('ferrule',c[i],axis,[(-3,5.1),(-3,r+1.6),(22,r+1.6),(22,5.1)],STEEL,20)
                for along in (1,7,13,19):
                    turn('crimp',c[i]+axis*along,axis,
                        [(-1,r+1.6),(-1,r+2.1),(1,r+2.1),(1,r+1.6)],DARK,20)
            if 'pressure' in n:
                tube('pressure tube',c[1:start+2],5,DARK,G,14,transport=True)
                lc_vent.fitting()
                from lc_plenum import drill
                # Hollow union bolt with side ports. The two sealing
                # faces sit on opposite sides of the pressure fitting.
                shank=lathe_v('passage',q[0],[(3.25,-21),(7.4,-21),
                     (7.65,-20),(7.65,10),(3.25,10),(3.25,-21)],STEEL,G,28)
                for axis in (P_(0,9,0),P_(9,0,0)):
                    drill(tube('cross drill',[q[0]-axis,q[0]+axis],
                          2.12,STEEL,G,16),shank)
                for i in range(7):
                    z=-20.2+1.45*i
                    lathe_v('thread',q[0],[(7.58,z),(7.92,z+.48),
                          (7.58,z+1),(7.58,z)],STEEL,G,24)
                lathe_v('washer face',q[0],[(.1,9),(13,9),(13,10.4),
                      (12.6,11.1),(.1,11.1)],STEEL,G,28)
                lathe_v('union bolt',q[0],[(.1,10.9),(12.6,10.9),
                      (12.6,18),(11.7,19),(.1,19)],STEEL,G,6)
                lathe_v('dimple',q[0],[(.1,19),(7.8,19),(7.5,19.25),
                      (.1,19.25)],DARK,G,24)
                lathe_v('witness',q[0],[(.1,19.25),(5.6,19.25),(5.5,19.36),
                      (.1,19.36)],STEEL,G,24)
                lathe_v('banjo',q[0],[(7.95,-7),(13,-7),(13,8),
                      (7.95,8),(7.95,-7)],DARK,G,32)
                for z in (-8.16,8):
                    lathe_v('gasket',q[0],[(8,z),(12.5,z),(12.5,z+1),
                            (8,z+1),(8,z)],BRASS,G,26)
            else:
                lc_vent.band(q[0]+N_(q[1]-q[0])*5,q[1],r,'spring clip')
            if 'pressure' in n:
                # The single replacement gasket has two faces joined
                # by a folded bridge. The gear and pump fittings differ.
                p=q[-1]
                d=FACING['pt']
                turn('gear banjo',p,d,[(-6.9,6.2),(-6.9,11.8),(6.9,11.8),(6.9,6.2)],STEEL,28)
                for j in (-7.84,7):
                    turn('seal',p,d,[(j,6.15),(j,11.3),(j+.9,11.3),(j+.9,6.15)],BRASS,24)
                tube('gasket tab',[p+z*VA+v*d for z,v in
                     ((10.5,-7.1),(13,-7.1),(13.4,-6),(13.4,6),(13,7.5),(10.5,7.5))],.69,BRASS,G,10)
                turn('gear bolt',p,d,[(-22,2),(-22,5.9),(8,5.9),(8,2)],STEEL,22)
                turn('washer',p,d,[(8,2),(8,11),(9.5,11),(9.5,2)],STEEL,20)
                turn('head',p,d,[(9.5,.1),(9.5,10.5),(16,10.5),(17,9.6),(17,.1)],DARK,6)
                tube('stopper',[p-9*GT,p-14*GT,p-14*GT-5.98*d],1.62,STEEL,G,10)
            else:
                p=q[-1]
                d=FACING['rt']
                turn('flare nut',p,d,[(-12,4.6),(-12,6.8),(-1,6.8),(-1,4.6)],STEEL,22)
                turn('hex',p,d,[(-.97,5.1),(-.97,10),(11,10),(11,5.1)],STEEL,6)
                turn('shoulder',p,d,[(11,5.1),(11,6.8),(13,6.8),(13,5.1)],DARK,20)
    # The paired tube assembly has one retaining bolt, independent
    # of the return flare nut and the pressure banjos. 8O2000X step 3.
    with part('Power steering tube clamp',A,'estimated',26,'1 bolt','18',(0,0,1)):
        for center in ((-311.04,43,398.92),(-311.28,43,419.42)):
            turn('cushion',center,Y1,[(-7,5.49),(-7,7.3),(7,7.3),(7,5.49)],RUBBER,22)
            turn('strap',center,Y1,[(-5,7.32),(-5,8.9),(5,8.9),(5,7.32)],DARK,22)
        box('bridge',(-321,38,399),(-319,48,437.5),DARK,G,.7)
        tab=loft('strap seat', [[(x,y,z) for x,y in ((-321,38),(-298,38),(-275,33),
                     (-258,33),(-253,37),(-253,49),(-258,53),(-275,53),(-298,48),(-321,48))]
                     for z in (436,438)],DARK,G)
        cut(tube('passage',[(-264,43,435),(-264,43,441)],4.39,BLACK,G,24),[tab])
        for y in (38.7,47.3):
            tube('bead',[(-318,y,438),(-297,y,438),(-282,y+(y-43)*.67,438)],
                 [1.12,1.36,.41],DARK,G,12)
        bolt((-264,43,438),8,'z',1,G,STEEL)
        lathe_v('shank',(-264,43,438),[(.1,-13.9),(3.1,-13.9),(3.88,-13.1),
            (3.88,0),(.1,0)],STEEL,G,20)
def shafts():
    import lc_rack
    lc_rack.shafts()

def column():
    e1 = P_(0,1,0); e2 = np.cross(WA, e1); e2 = e2 if e2[2] > 0 else -e2; p = lambda y, z, d=0: WC+WA*d+e1*y+e2*z; w = tuple(WA); first = 'Steering wheel; Combination switch; Lower No.1 panel'
    def blk(n, y0, y1, z0, z1, d0, d1, mat): return mesh(n, [p(y, z, d) for d in (d0, d1) for y, z in ((y0,z0),(y1,z0),(y1,z1),(y0,z1))], [(0,1,2,3),(7,6,5,4)]+[(j,(j+1) % 4,4+(j+1) % 4,4+j) for j in range(4)], mat, G, 20, False, True)
    with part('Steering column', A, 'estimated', 40, '4 nuts', '25', w, first):
        turn('upper tube', WC, WA, [(-262,16),(-262,27),(-140,27),(-136,30),(-122,30),(-122,16)], STEEL, 32); turn('lower tube', WC, WA, [(-380.8,13),(-380.8,22),(-250,22),(-250,13)], ALU, 28)
        from lc_rack import drill, flats
        # RM0000018NJ004X step 4 and U.S. 455044A. Two pairs of
        # 90179-10055 retaining nuts seat on the column supports.
        plate=blk('bracket', -58, 58, 27, 33, -330, -270, STEEL)
        for y in (-32,28):
            blk('cheek', y, y+4, -24, 30, -326, -272, STEEL)
        for y in (-50,50):
            for d in (-318,-284):
                c=p(y,27,d)
                drill(c,e2,5.5,-6,12,plate)
                turn('flange',c,-e2,[(.04,5.24),(.04,8.46),(.99,8.46),
                         (1.55,7.92),(1.55,5.24)],SATIN,26)
                flats('nut',c,-e2,1.45,9.0,5.23,8.25,STEEL)
        blk('tilt support', -26, 26, -28.32, -21.85, -380, -340, STEEL)
    # US EM0011U I18, T9, T4. Cavity order is for the wire-entry
    # side. Keep the three strain reliefs on their harness nodes.
    from lc_connectors import collar, frame, blank, LOCK, SHELL
    from lc_mat import mat
    pcb=mat('Column drive pickup',(29,112,93),0,.53)
    shunt=mat('Column motor retainer',(176,94,35),0,.52)
    def column_plug(code,q,axis,wide,wd,ht,depth,paint):
        n=N_(axis);v=N_(np.cross(n,wide))
        f=frame(q-n*.42,np.cross(v,n),v)
        for start,end,amt,m in ((-depth,-11,1.05,DARKP),(-11,-8,1.1,LOCK),(-8,-2,1,paint),(-2,0,.93,paint)):
            collar(f,code,start,end,wd*amt,ht*amt,2.3,m)
        collar(lambda x,y,z:f(x,y+ht/2,z),'tang',-11,-3,6,3,1,DARKP)
        blank(f,code,wd-2.5,ht-2.4,.08)
        return f(0,0,-depth)
    def motor(c,tilt):
        # Reference exterior of 89231 and 89232 service motors. Foil
        # labels, electrical internals and lateral brackets simplified.
        turn('shell',c,WA,[(-23,.1),(-23,18),(-20,22.5),(-17,23),(13,23),
                    (16,22),(16,.1)],DARKP,32)
        turn('drive plate',c,WA,[(16,5.9),(16,22),(17,22.5),(19,21.8),(19,5.9)],ALU,32)
        turn('bearing',c,WA,[(17,4.9),(17,8),(20.5,8),(22,7),(22,4.9)],STEEL,26)
        turn('stay',c,WA,[(-20,12),(-20,22.3),(-17,22.9),(-17,12)],ALU,30)
        for r in (-14,10.5):
            turn('band',c,WA,[(r,22.85),(r,23.3),(r+.9,23.3),(r+.9,22.85)],BLACK,32)
        up=e1 if tilt else -e2
        side=e2 if tilt else e1
        # Sensor board and two molded plugs adjacent to the spindle.
        arc=np.linspace(-1.09,1.09,15)
        loft('readout',[[c+WA*depth+R*(up*math.cos(t)+side*math.sin(t))
             for R,span in ((10,arc),(20.1,arc[::-1]))for t in span]for depth in (19,20.3)],pcb,G)
        delta=.62 if tilt else -.62
        for t,m in ((delta,DARKP),(-delta,shunt)):
            u=up*math.cos(t)+side*math.sin(t)
            f=frame(c+u*16.7,np.cross(u,WA),u)
            collar(f,'terminal',20,23 if tilt and t>0 else 25,11,8.5,1.3,m)
        if tilt:
            turn('threaded shaft',c,WA,[(20,.1),(20,4.9),(63.5,4.9),(65,4),(68,4),(68,.1)],STEEL,18)
            for t in np.arange(23,49,2):
                turn('ridge',c,WA,[(t,4.8),(t+.4,5.3),(t+.85,4.8)],SATIN,16)
        else:
            turn('drive cable',c,WA,[(20,.1),(20,4),(26,4),(29,3),(65,3),(70,4),(84,4),(84,.1)],STEEL,16)
            turn('socket',c,WA,[(22,4),(22,5.8),(24.5,5.8),(24.5,4)],BLACK,10)
        for sign in (-1,1):
            h=c+(e1 if tilt else e2)*(25.8*sign)
            axis=(e1*sign if tilt else WA)
            surf=h+(e1*sign*1.6 if tilt else -WA*15)
            if tilt:
                turn('stopper',h,axis,[(-7,2),(-7,6),(2,6),(2,2)],ALU,18)
                turn('bush',h,axis,[(1.8,2),(1.8,6.5),(3.1,6.5),(3.1,2)],RUBBER,20)
                surf+=axis*1.6
            else:
                # Axial ears and two bolts through the front flange.
                tube('ear',[h-e2*sign*8-WA*14,h-WA*14],6.8,ALU,G,16,squash=(.36,1),up=e1)
                surf+=WA*4
            turn('bolt',surf,axis,[(-7,.1),(-7,3),(0,3),(0,5.7),(.95,5.7),
                 (1.2,5.1),(4.3,5.1),(4.9,4.6),(4.9,.1)],STEEL,18)
            turn('socket',surf,axis,[(4.86,.1),(4.86,2.55),(5.03,2.55),(5.03,.1)],DARKP,6)
    with part('Steering lock and ignition switch', 'Steering', 'estimated', 40, '2 break-off bolts', '', w, first):
        # RM000001BYC002X plates 3 to 4, BYF002X step 11. The upper
        # clamp and lock bracket wrap the column, with two sheared
        # bolt heads at the split. The key slot must stay centered on
        # the bore in the driver's knee trim. Interior castings estimated.
        for side in (-1,1):
            sec=[]
            for d in (-207,-182):
                sec.append([p(side*r*math.cos(a),r*math.sin(a),d)
                           for r,lo,hi in [(27.45,-1.55,1.55),(31.75,1.55,-1.55)]
                           for a in np.linspace(lo,hi,23)])
            loft('column clamp',sec,ALU,G,sharp=39)
            for z in (-34.6,34.6):
                blk('ear',*sorted((side*.55,side*11)),z-5.9,z+5.9,-203,-186,ALU)
        for z in (-34.6,34.6):
            turn('shear bolt',p(11,z,-194.5),e1,[(-21,.1),(-21,3.2),(0,3.2),(0,5.9),
                 (.8,5.9),(2.4,5.2),(3.6,3.7),(3.65,.1)],STEEL,18)
            turn('neck',p(14.65,z,-194.5),e1,[(0,.1),(0,2),(.33,1.7),(.33,.1)],DARKP,14)
        blk('switch',-48,-33,-20,20,-235,-205,DARKP)
        blk('housing',-50,-28,-25,20,-211,-169,ALU)
        for z in (-13,13):
            turn('screw',p(-40,z,-235),-WA,[(0,.12),(0,3.9),(1.75,3.9),(2.6,3),(2.7,.12)],STEEL,16)
        tube('lock casting',[p(-42,-4,-196),(1028,314,1018),(1021,283,1014),
                            (1022,265,1012),(1037,258,1012),(1051,258,1012)],
                            [16,16,15,15,16,16],ALU,G,24,transport=True)
        c=(1085,258,1012)
        turn('key barrel',c,(1,0,0),[(-36,.1),(-36,16),(-33,18),(-27,18),(-27,16),
             (11,16),(14,14),(14,10),(16,10),(16,.1)],DARKP,34)
        turn('key amp',c,(1,0,0),[(-9,16),(-9,18.7),(9,18.7),(12,17),(12,16)],BLACK,34)
        turn('key rim',c,(1,0,0),[(13,8),(17,10),(17,12),(15,15),(13,15),(12.9,8)],STEEL,32)
        box('key slot',(1100,251,1010.2),(1102,265,1013.8),BLACK,G,.7)
        import lc_lock_wires
        lc_lock_wires.key_mount()
        column_plug('I18',P_(1010,300,1032),P_(-50,-29,-5),P_(0,1,0),24,13,18,SHELL)
    with part('Steering tilt motor', A, 'estimated', 50, '2 tilt steering bolts', '20', w, first):
        motor(p(0,-52,-352),True)
        blk('adjuster', -10, 10, -62, -28, -300, -286, STEEL)
        tail=column_plug('T9',P_(954,398,926),P_(10,-17,18),e2,20,11.5,18,DARKP)
        pipe('sleeve',[p(15,-61,-327),p(28,-64,-334),p(41,-58,-342),tail],3.6,shunt,G,10,False,5)
    with part('Steering telescopic motor', A, 'estimated', 50, '2 bolts', '9.0', w, first):
        motor(p(52,-8,-236),False)
        blk('drive nut',27.45,60,-16,2,-168,-156,STEEL)
        tail=column_plug('T4',P_(1000,446,1008),P_(-12,-22,18),WA,20,11.5,18,SHELL)
        pipe('sleeve',[p(61,-22,-212),p(67,-25,-216),p(70,-27,-228),p(78,-18,-243),tail],3.7,shunt,G,10,False,5)
    import lc_rack
    lc_rack.hole_cover()

def splash_aprons():
    import lc_splash
    lc_splash.build()

SECTIONS = [gear, ends, pump, hoses, shafts, column, splash_aprons]
