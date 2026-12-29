"""US UZJ100, 2006 model year. DENSO 10PA20C and front refrigerant lines.

Toyota RM0010U 8QG to 8QL, 8QM and 8QW, EM0011U AC-FRO sheet 7, parts figure 8718.
The belt plane, service access, drive topology, line ends and common A5
coupler constrain the layout. The castings, internal cuts, mount pads and
line routes are illustrations, not manufacturing drawings. See MODEL.md.
"""
import math

import numpy as np

from lc_lib import bolt, box, curve, cut, lathe_v, lathe_x, loft, part, tube
from lc_mat import ALLOY, BLACK, BRASS, DARK, RUBBER, SATIN, STEEL, mat
from lc_engine import ALU, BOLT, BY, BZ, CAST, EX, HOSE
from lc_controls import label

G = 'Air conditioning'
X, Y, Z = np.eye(3)
ORIGIN = np.array([0.,BY(2383),BZ(455)])
X0, X1 = EX(204), EX(232)
XM = -279.
TILT = math.radians(17)
RP = 38.
RAD = 16.45
THROW = RP*math.tan(TILT)
TAU = math.tau
# x, z, block face, outer face. The long bolts come out toward vehicle LH.
MOUNTS = ((-341,769,172,247), (-340,640,166,244), (-181,735,204,231))
COAT = mat('Compressor clutch coating',(39,38,38),.52,.42)
GRAPHITE = mat('Piston skirt coating',(77,76,74),.56,.43)
CONNECTOR = mat('Compressor connector',(128,127,124),0,.48)
COPPER = mat('Magnetic clutch winding',(168,75,37),.75,.4)
TAG = mat('Compressor label',(212,211,199),.21,.42)


def ray(a):
    return math.cos(a)*Z+math.sin(a)*Y


def ring(name,c,start,end,bore,ro,color,n=32):
    return lathe_x(name,c,[(bore,start),(ro,start),(ro,end),(bore,end),
                           (bore,start)],color,G,n)


def turn(name,p,d,profile,color,n=20,solid=False):
    """Axially symmetric section, each station given as (advance,radius)."""
    p = np.asarray(p,float)
    d = np.asarray(d,float)/np.linalg.norm(d)
    u = np.cross(d,Z if abs(d[2])<.9 else Y)
    u /= np.linalg.norm(u)
    v = np.cross(d,u)
    section = profile if solid else [*profile,profile[0]]
    radii = np.array([math.cos(a)*u+math.sin(a)*v
                      for a in np.linspace(0,TAU,n,endpoint=False)])
    return loft(name,[p+t*d+r*radii for t,r in section],
                color,G,caps=solid,sharp=28)


def sleeve(name,p,d,a,b,ri,ro,color,n=20):
    turn(name,p,d,[(a,ri),(a,ro),(b,ro),(b,ri)],color,n)


def sector(name,c,a,b,profile,color,n):
    loft(name,[[c+X*x+r*ray(t) for x,r in profile]
               for t in np.linspace(a,b,n+1)],color,G,sharp=30)


def front_relief():
    """The leading outside wall has a recess and three mounting lands.

    The 61.8 mm tool radius leaves over 12 mm before the nearest running
    bore, even without the axial offset. None of the relief reaches the
    crankcase or the deck. The rear mount is beyond the end of the recess.
    """
    assert (ORIGIN[1]-(ORIGIN[2]-BZ(492)))/math.sqrt(2)-61.8 > 47.3+12
    cut(lathe_x('cutter',ORIGIN,[(.02,-262),(61.8,-262),(61.8,-222),
                (57,-213),(47,-201),(32,-198),(.02,-198)],CAST,'Engine',56))
    x,z,face,_ = MOUNTS[-1]
    assert (face-20-(z-BZ(492)))/math.sqrt(2)-5.5 > 47.3+12
    cut(tube('cutter',[(x,face-20,z),(x,face+8,z)],5.28,CAST,'Engine',20))
    for i,(x,z,face,_) in enumerate(MOUNTS):
        p = np.array([x,face,z])
        sleeve('compressor mount',p,Y,(-19,-21,-20)[i],-.8,5.25,12.9,CAST)
        sleeve('machined land',p,Y,-.8,0,5.27,12.6,ALU)
    # The vertical web is behind the compressor ears, clear of the
    # filter cup, the coolant hoses and the crank position sensor lead.
    loft('mounting web', [[(x,y,z) for y,z in poly]
         for x,poly in [(-341,[(144,650),(151,649),(154,759),(148,759)]),
                        (-329,[(144,645),(150,644),(154,767),(148,767)]),
                        (-322,[(142,691),(148,687),(155,777),(146,777)]),
                        (-308,[(143,726),(155,722),(163,777),(148,777)]),
                        (-254,[(144,742),(158,738),(174,777),(145,777)]),
                        (-251,[(144,742),(158,738),(174,777),(145,777)])]],
         CAST,'Engine')
    for y in (144,149):
        tube('support rib',[(-334,y,650),(-333,y,687),(-321,y,722),
             (-308,y,737),(-268,y+3,748),(-251,y+4,749)],3.3,CAST,'Engine',8)


def internals():
    c = ORIGIN+XM*X
    with part('A/C compressor shaft and swash plate',G,'estimated',40,
              'Shows the internal drive', '',(-1,0,0),'A/C compressor'):
        lathe_x('shaft',ORIGIN,[(.1,X0-3.968),(8.5,X0-3.968),(8.5,X0+.7),
                (9.3,X0+1.2),(9.3,-316),(10,-315),(10,-223),
                (8.7,-222),(8.7,-208),(.1,-208)],STEEL,G,28)
        lathe_x('drive hub',c,[(10,-24),(13,-24),(15,-20),(15.7,19),
                (13,24),(10,24),(10,-24)],GRAPHITE,G,25)
        for s in (-1,1):
            ring('thrust face',c,23.7*s,25*s,10.2,18.7,SATIN,32)
            ring('thrust race',c,25*s,27*s,10.2,18.4,GRAPHITE,32)
            for j in range(12):
                t = TAU*j/12
                tube('roller',[c+26*s*X+r*ray(t) for r in (11.5,17.4)],
                     .93,STEEL,G,8)
        n = math.cos(TILT)*X-math.sin(TILT)*Z
        turn('swash plate',c,n,[(-4.12,13),(-4.12,46.4),(-3.4,47.3),
             (3.4,47.3),(4.12,46.4),(4.12,13)],ALLOY,52)
        for s in (-1,1):
            sleeve('running face',c,n,4.12*s,4.16*s,29.5,45.6,STEEL,48)
    # The viewer uses the same pitch circle and phase. Five opposed
    # pistons sweep ten working ends. The bridge clears the disk edge.
    for k in range(5):
        with part(f'A/C compressor piston {k+1}',G,'estimated',40,
                  'One double-ended piston', '',(-1,0,0),'A/C compressor'):
            w = TAU*k/5
            u,v = ray(w),ray(w+TAU/4)
            p = c+RP*u+THROW*math.cos(w)*X
            for s in (-1,1):
                lathe_x('piston',p,[(r,s*t) for t,r in [
                    (16.4,.1),(16.4,13.6),(17.4,15.3),(19,RAD),
                    (39.7,RAD),(39.7,15.5),(40.9,15.5),(40.9,RAD),
                    (42.6,RAD),(43.3,15.75),(43.3,.1)]],ALLOY,G,32)
                ring('seal band',p,s*39.72,s*40.88,15.56,16.51,GRAPHITE,28)
                ring('skirt',p,s*20,s*28.9,16.45,16.48,GRAPHITE,32)
                lathe_x('slipper',p,[(r,s*t) for t,r in [
                    (4.9,.1),(5.15,2.0),(6.3,4.2),(8.3,5.6),
                    (10.9,6.1),(13.3,6),(16.45,7.2),(16.45,.1)]],
                    STEEL,G,20)
            loft('bridge',[[p+x*X+u*r+v*h for r,h in
                 ((a,-4),(13,-6),(14.7,-4),(14.7,4),(13,6),(a,4))]
                 for x,a in [(-20,9),(-14,11),(-10,11.4),(10,11.4),
                             (14,11),(20,9)]],ALU,G)


def housing():
    # Split cylinder halves, the bore arrays and both valve plates. These
    # remain in the housing selection when the moving parts are exposed.
    c = ORIGIN+XM*X
    for s in (-1,1):
        ring('cylinder barrel',c,27.15*s,55.5*s,10.35,55.35,ALU,56)
    for j in range(5):
        p = c+RP*ray(TAU*j/5)
        cut(tube('cutter',[p-58*X,p+58*X],16.76,CAST,G,36))
    ring('case',c,-55.4,55.4,55.3,56.98,ALU,64)
    for s in (-1,1):
        ring('valve plate',c,s*55.55,s*57,10.3,56.8,STEEL,56)
        for j in range(5):
            r = ray(TAU*j/5)
            p = c+s*57*X+RP*r
            for offset,d in ((-6,4.8),(6,3.2)):
                ring('reed port',p+offset*r,0,s*.22,.15,d,DARK,12)
            tube('reed stop',[p+s*.6*X-10*r,p+s*2.3*X+2*r,p+s*2*X+10*r],
                 1.3,STEEL,G,8)
    # Front and rear dishes. The center pocket at the back is the
    # speed pickup seat. The front snout carries the rotor bearing.
    lathe_x('front casting',ORIGIN,[(9.55,-388.4),(17.8,-388.4),
            (18.3,-387.8),(18.3,-385),(17.75,-385),(17.75,-382.9),
            (18.3,-382.9),(18.3,-358.4),(21.8,-358.4),(21.8,-356.6),
            (22.55,-356.6),(22.55,-353.4),(38,-353.4),(46,-351.8),
            (53.8,-347.7),(56.7,-343.5),(56.7,-336),(54.2,-336),
            (53.3,-343.3),(44,-348),(19,-349.7),(18,-336),
            (9.6,-336),(9.55,-388.4)],ALU,G,56)
    lathe_x('rear casting',ORIGIN,[(54,-222),(56.85,-222),
            (56.6,-220.5),(53.6,-216.8),(52.6,-214),(51.5,-210),
            (46.7,-206),(40,-203),(32,-201.2),(25,-201),
            (25,-199.2),(20.6,-199.2),(20.6,-206),(9.7,-206),
            (9.7,-222),(15,-222),(16,-210),(27,-208),(40,-209.1),
            (49.3,-215.2),(54,-222)],ALU,G,56)
    # Cast longitudinal webs with raised end bands, joint lines and
    # five tie positions between adjacent piston bores.
    for x,width,rad in [(-344,7,59),(-337,1.4,58.8),(-335.5,5.6,59.5),
                         (-305,3,59),(-302,7,60),(-295,1,58.9),
                         (-294,4,59.6),(-237,4,57.9),(-229,5.9,57.8)]:
        lathe_x('case band',ORIGIN,[(56.52,x),(rad-.7,x),(rad,x+.7),
                (rad,x+width-.4),(rad-.5,x+width),(56.52,x+width),
                (56.52,x)],ALU,G,48)
    for x in (-336,-295.1,-222.5):
        ring('parting line',ORIGIN,x,x+.49,56.6,57.1,GRAPHITE,48)
    for k in range(5):
        a = (k+.5)*TAU/5
        for x0,x1,h in [(-333,-303,59.2),(-292,-258,59.7),(-258,-226,57.7)]:
            sector('longitudinal rib',ORIGIN,a-.035,a+.035,
                   [(x0,56.4),(x0+1,h),(x1-1,h),(x1,56.4)],ALU,2)
        r = ray(a)
        p = ORIGIN+45.3*r
        ring('front tie boss',p,-352.3,-345,3.4,7.7,ALU,15)
        ring('socket cap',p,-356.7,-352.3,2.76,6.2,BOLT,16)
        ring('drive recess',p,-356.3,-354,.1,3.2,DARK,6)
        ring('rear boss',p,-216.7,-209.2,.1,6.75,ALU,16)
    # Flat cast land on the curved body under the port block.
    loft('manifold seat', [[(x,y,h) for x,h in
         ((-306,z),(-262,z),(-262,763),(-306,763))]
         for y in np.linspace(181,248,19)
         for z in [ORIGIN[2]+math.sqrt(56.15**2-(y-ORIGIN[1])**2)]],ALU,G)
    # Smooth outboard casting pad below the manifold.
    box('casting pad',(-289,268.6,693),(-248,273,713),ALU,G,2.3)
    box('label',(-285,273,695),(-251,273.24,711),TAG,G,.1)
    label('10PA20C',(-268,273.32,706),5.2,28,BLACK,(-1,0,0),Z,G)
    label('HFC 134a',(-268,273.32,700),3.6,27,BLACK,(-1,0,0),Z,G)


def mounts():
    for i,(x,z,base,face) in enumerate(MOUNTS):
        q = np.array([x,base,z])
        length = face-base
        sleeve('mounting eye',q,Y,0,length,5.5,10.6,ALU,24)
        sleeve('eye collar',q,Y,0,5,10.6,11.3,ALU)
        sleeve('seat',q,Y,length-6,length,10.6,11.6,SATIN)
        tube('threaded shank',[q-17*Y,q+length*Y],4.98,BOLT,G,14)
        bolt(q+length*Y,10,'y',1,G,BOLT,'mounting bolt')
        # Flare the two forward ears into the front head. The rear ear
        # is carried on a raised casting tab above the pickup.
        if i<2:
            d = -1 if i==0 else 1
            loft('ear root',[[(min(-334.8,x+s*w),y,z+d*h) for s,h in
                ((-1,5),(1,5),(1,23),(-1,23))]
                for y,w in [(base+12,6.1),(208,8),(232,7)]],ALU,G)
        else:
            loft('ear root',[[(a,y,b) for a,b in
                 ((-205,729),(-184,730),(-183,741),(-212,749))]
                 for y in (205,223)],ALU,G)
    # Spring clip tying down the sensor lead at the forward upper eye.
    box('clip base',(-333,246,752),(-311,247,773),STEEL,G,.8)
    box('clip lip',(-316,246,751),(-312,259,752.5),SATIN,G,1)
    box('clip tang',(-316,257.8,752),(-312,259,764),SATIN,G,.45)


def circlip(p,x0,x1,ri,ro,a):
    gap = .16
    sector('snap ring',p,a+gap,a+TAU-gap,
           [(x0,ri),(x0,ro),(x1,ro-.35),(x1,ri+.5)],GRAPHITE,44)
    for s in (-1,1):
        ring('snap ring eye',p+ro*ray(a+s*.22),x0,x1,1.1,3.,GRAPHITE,14)


def clutch():
    # 88410-60410 photo. Four drive points and eight open windows in
    # the stamped cover. The inner plate, flexures and lift are shown
    # separately so the shaft and adjustment washers stay seated.
    p = ORIGIN+X0*X
    with part('A/C clutch pressure plate',G,'estimated',30,
              'Center bolt, adjustment shims','13.2',(-1,0,0),'Drive belt'):
        lathe_x('cup',p,[(8.6,-8.9),(16.7,-8.9),(18.6,-10.7),
                (19.7,-11.1),(22,-10.7),(27,-8.6),(38.4,-6.85),
                (44.8,-7),(47.6,-6.35),(49,-4.85),(49,-3.94),
                (47.9,-3.94),(46.8,-5.2),(45,-5.7),(37.9,-5.6),
                (26.7,-7.3),(21.5,-9.4),(19.8,-9.8),(17,-7.6),
                (8.6,-7.6),(8.6,-8.9)],COAT,G,64)
        for j in range(8):
            q=p+34.1*ray(TAU*(j+.5)/8)
            cut(tube('window',[q-14*X,q-2*X],8.96,COAT,G,20))
        for j in range(4):
            a=TAU*j/4+.4
            q=p+13.35*ray(a)
            ring('drive rivet',q,-9.75,-6,.27,1.58,BOLT,14)
            ring('eye',q,-9.78,-9.58,.16,.65,GRAPHITE,14)
        # Retaining lugs visible at opposite edges.
        for a in (1.43,4.57):
            sector('tab',p,a-.070,a+.070,[(-6.9,46),(-6.9,49.4),
                (-5,50.2),(-3.93,50.2),(-3.93,48.9),(-5.7,46)],SATIN,5)
        # Keep a 32 µm modelling clearance at each shim face so automatic
        # assembly fitting preserves both the 0.50 and 0.30 mm examples.
        ring('drive flange',p,-10.55,-4.832,4.4,9.8,STEEL,24)
        ring('hub',p,-9.21,-6.8,9.3,15.6,COAT,32)
        bolt(p-10.55*X,8,'x',-1,G,BOLT,'center bolt')
    with part('A/C clutch armature',G,'estimated',35,
              'Part of pressure plate assembly','',(-1,0,0),'A/C clutch pressure plate'):
        # A nominal 0.50 mm stroke is applied only to the working face.
        lathe_x('armature',p,[(24,-3.78),(47.7,-3.78),(48.35,-3.1),
                (48.35,-1.55),(47.5,-.5),(29,-.5),(26,-1.06),(24,-1.6),
                (24,-3.78)],GRAPHITE,G,64)
        for j in range(4):
            a=TAU*j/4+.4
            # The return spring fingers are simplified.
            sector('drive spring',p,a-.13,a+.2,
                   [(-6.82,14),(-3.7,28),(-2.88,28),(-5.89,14)],STEEL,6)
            ring('rivet',p+23*ray(a),-4.94,-1.69,.22,2.,COAT,14)
    with part('A/C clutch shims',G,'estimated',35,
              'Select by indicated clearance','',(-1,0,0),'A/C clutch pressure plate'):
        ring('shim',p,-4.8,-4.3,4.25,8.5,SATIN,28)
        ring('shim',p,-4.3,-4.0,4.25,8.5,GRAPHITE,28)
    with part('A/C compressor pulley (rotor)',G,'traced',40,
              'Fit a new snap ring, beveled side out','',(-1,0,0),
              'A/C clutch pressure plate'):
        p = ORIGIN+X0*X
        w = X1-X0
        pitch = (w-4.25)/6
        profile = [(29,0),(48,0),(52,-.9),(58.1,-.9),
                   (59.5,-.1),(59.5,1.25),(58,1.91)]
        for j in range(6):
            t = 2.125+j*pitch
            profile += [(56.18,t+.44*pitch),(56.18,t+.56*pitch),
                        (58,t+pitch)]
        profile += [(58,w-1.91),(59.5,w-1.24),(59.5,w-.04),(58.6,w+.6),
                    (51.15,w+.6),(51.15,4.2),(33,4.2),(33,w-2.6),
                    (29,w-2.6),(29,0)]
        lathe_x('six groove rotor',p,profile,COAT,G,64)
        for r in (31,39,45):
            ring('friction face',p,0,.18,r,r+1.3,STEEL,44)
        ring('bearing race',p,5.4,w-4.3,18.5,28.95,STEEL,40)
        ring('bearing shield',p,4.7,5.4,20.8,27.6,DARK,40)
        circlip(p,3.3,4.65,18,20.8,.2)
    with part('A/C clutch coil (stator)',G,'estimated',30,
              'Fit a new snap ring, beveled side out','',(-1,0,0),
              'A/C compressor pulley (rotor)'):
        p = ORIGIN+X0*X
        w = X1-X0
        lathe_x('coil field',p,[(33.9,6),(36,6),(36,w-2),
                (47,w-2),(47,6),(50.3,6),(50.3,w+1.9),
                (33.9,w+1.9),(33.9,6)],GRAPHITE,G,44)
        ring('potting',p,6.4,w-2.1,36.3,46.7,COAT,42)
        for r in (37,38,39,40,41,42,43,44,45,46):
            ring('winding',p,6.1,6.45,r,r+.65,COPPER,34)
        ring('field support',p,w+1.9,w+7.65,29.5,38.3,STEEL,40)
        ring('seat',p,w+5.1,w+7.65,23,29.5,STEEL,36)
        circlip(p,w+3,w+5,22.65,26.3,-.8)
        tube('clutch lead',curve([(-357,224,747),(-356,232,759),
             (-355,235,774),(-352,235,786),(-333,213,786),
             (-322,211,771),(-319,215.25,767.35)],3),2.12,HOSE,G,10,transport=True)


def speed_pickup():
    # The sensor reads the shaft from behind the rear head. Its two
    # leads run in a braided sleeve to A5. The clutch joins the same plug.
    with part('A/C compressor lock sensor',G,'estimated',50,
              'Rear head speed pickup and three-way A5 connector',
              '',(1,.5,0),'A/C compressor'):
        lathe_x('pickup',ORIGIN,[(.1,-205.9),(18.5,-205.9),
                (19.6,-204.3),(19.6,-201.5),(18.4,-201.5),
                (18.4,-197.8),(15.8,-197.8),(15.8,-195.7),
                (10.9,-193.6),(.1,-193.6)],BLACK,G,32)
        circlip(ORIGIN,-199.15,-197.85,18.6,20.5,math.pi)
        p = ORIGIN-195*X
        ring('rear cap',p,1.4,2.8,.05,8,COAT,6)
        turn('strain relief',p+1.4*X,ray(2.26),[(7,5),(19,5.2),(25,4.4)],
             DARK,14,True)
        lead = curve([(-194,231,688),(-194,240,684),(-196,256,683),
             (-204,268,684),(-218,274,689),(-234,278,696),(-257,279,713),
             (-287,271,739),(-314,252,759),(-321,252,766),
             (-320,242,768),(-320,233,768)],4)
        tube('braided lead',lead,3.46,HOSE,G,12,transport=True)
        for p,d in ((lead[0],lead[2]-lead[0]),(lead[-1],lead[-3]-lead[-1])):
            sleeve('strain relief',p,d,0,7,3.45,3.85,DARK,12)
        box('support',(-325,217,759.7),(-313,232,765),STEEL,G,1.1)
        box('A5 base',(-328,217,764),(-310,233,771),CONNECTOR,G,1.7)
        # Two cavities on the upper row, one below. The mating half
        # belongs to the engine loom. Keep the guide on the outboard side.
        for x0,x1,y0,y1 in ((-329,-327.5,216,234),(-310.5,-309,216,234),
              (-327.5,-310.5,216,217.5),(-327.5,-324,232.5,234),
              (-314,-310.5,232.5,234),(-324,-314,232.5,234)):
            box('socket wall',(x0,y0,769),(x1,y1,780 if x0==-324 else 782.96),
                CONNECTOR,G,.45)
        for x,y in ((-323,228),(-315,228),(-319,221)):
            box('cavity',(x-2.8,y-2.45,770),(x+2.8,y+2.45,773),DARK,G,.5)
            box('terminal',(x-.8,y-.4,772),(x+.8,y+.4,780.2),BRASS,G,.18)
        box('lock',(-323,234,771),(-315,235.4,779),GRAPHITE,G,.4)


# Discharge toward the shroud, suction on the inboard side. Each pad
# has one independent line bolt and one O-ringed refrigerant port.
PORTS = ((np.array([-291.,231.,789.]),np.array([-274.,224.,789.]),6.65),
         (np.array([-277.,198.,789.]),np.array([-294.,205.,789.]),8.75))


def pad(name,p,q,h,r,color):
    d = q-p
    d /= np.linalg.norm(d)
    a = math.atan2(d[1],d[0])
    poly = [center+r*(math.cos(b)*X+math.sin(b)*Y)
            for center,start in ((q,a-math.pi/2),(p,a+math.pi/2))
            for b in np.linspace(start,start+math.pi,12)]
    loft(name,[poly,np.array(poly)+h*Z],color,G)


def manifold():
    with part('A/C compressor manifold',G,'estimated',40,
              'Port block on the compressor. Use the individual hose steps',
              '',(0,0,1),'A/C discharge hose; A/C suction hose'):
        box('manifold',(-306,181,763.04),(-262,248,778),ALU,G,3.6)
        box('cover',(-306.5,180,778),(-261.5,249,783),SATIN,G,2)
        for p,q,r in PORTS:
            pad('sealing land',p-6*Z,q-6*Z,6,r+2.9,ALU)
        for p,q,r in PORTS:
            for t,d in ((p,r),(q,4.1)):
                cut(tube('cutter',[t-13*Z,t+4*Z],d,ALU,G,24))
            sleeve('bore',p,Z,-11,-7,.1,r-.03,GRAPHITE,20)
            sleeve('thread',q,Z,-13,-8,.1,4,STEEL,16)
        for x in (-301.5,-266.5):
            for y in (185.4,243.5):
                p = np.array([x,y,0.])
                sleeve('cast foot',p,Z,763.04,778,.05,5.8,ALU,18)
                sleeve('socket cap',p,Z,783,786.9,2.55,4.22,BOLT,16)
                sleeve('drive recess',p,Z,783,786.5,.1,2.87,DARK,6)
        box('plate',(-301,248,764),(-267,248.28,776),TAG,G,.12)
        label('ND-OIL 8',(-284,248.38,770),4.6,28,BLACK,(-1,0,0),Z,G)


def build():
    with part('A/C compressor',G,'traced',40,'Three mounting bolts',
              '49',(-.4,1,-.2),
              'Engine under cover; Drive belt; A/C discharge hose; '
              'A/C suction hose; Front drive shaft L'):
        housing()
        mounts()
    internals()
    clutch()
    speed_pickup()
    manifold()


def unit(v):
    return v/np.linalg.norm(v)


def bent(points,r):
    """Round each tube bend in its own plane, tangent to both legs."""
    p = np.asarray(points,float)
    path = [p[0]]
    legs = np.diff(p,axis=0)
    lengths = np.linalg.norm(legs,axis=1)
    u = legs/lengths[:,None]
    alpha = np.arccos(np.clip((u[:-1]*u[1:]).sum(1),-1.,1.))
    t = np.r_[0,r*np.tan(alpha*.5),0]
    # Scale both adjoining setbacks for short straight portions.
    scale = np.minimum(1,.96*lengths/np.maximum(1e-7,t[:-1]+t[1:]))
    for k,a in enumerate(alpha,1):
        if a<.018:
            path.append(p[k])
            continue
        d = t[k]*min(scale[k-1],scale[k])
        radius = d/math.tan(a*.5)
        f = unit(u[k]-u[k-1]*math.cos(a))
        q = p[k]-d*u[k-1]
        for b in np.linspace(0,a,1+max(3,math.ceil(a/.17))):
            path.append(q+radius*(math.sin(b)*u[k-1]+(1-math.cos(b))*f))
    path.append(p[-1])
    return np.array(path)


# Hose selections include their own aluminum pipe sections, the crimp
# collars and bolt pads. The discharge union is near the passenger corner
# of the radiator. The suction tube combines the cross-dash pipe and the
# loop with resonator and low port at the passenger firewall.
DH = 'A/C discharge hose'
DT = 'A/C discharge tube'
SH = 'A/C suction hose'
ST = 'A/C suction tube'
D0 = bent([PORTS[0][0],(-291,231,826),(-302,297,830),(-324,324,853)],24)
D1 = bent([D0[-1],(-362,370,893),(-419,354,999),(-475,318,1068),
           (-515,275,1104),(-515,211,1104)],82)
D2 = bent([D1[-1],(-515,186,1104),(-515,-264,1104),(-521,-325,1101),
           (-553,-351,1101)],35)
D3 = bent([D2[-1],(-584,-376,1101),(-648,-436,1063),(-659,-452,1035),
           (-663,-384,1035),(-679,-342,1036),(-647,-342,1036)],18)
S0 = bent([PORTS[1][0],(-277,198,819),(-273,228,819),(-285,284,812),
           (-263,343,817),(-205,394,831)],19)
S1 = bent([S0[-1],(-162,432,841),(-43,459,923),(93,486,981),
           (161,506,1049),(228,548,1071)],110)
S2 = bent([S1[-1],(299,592,1110),(364,592,1110)],42)
# The end of the cooling unit is on the RH side of the truck.
REAR_TEE = np.array([548.,-340.,1100.])
S3 = bent([(576,-351,1016),(304,-351,1016),(304,-407,1048),
           (416,-407,1048),(507,-340,1051),(548,-340,1063),REAR_TEE],29)
S4 = bent([REAR_TEE,(518,-312,1096),(499,-278,1092),(514,-202,1118),(513,158,1156),
           (530,335,1179),(506,452,1153),(476,564,1110),
           (448,592,1110),S2[-1]],37)
SECTIONS = {DH:(D0,D1,D2),DT:(D3,),SH:(S0,S1,S2),ST:(S3,S4)}
LINES = {k:np.vstack([v[0]]+[p[1:] for p in v[1:]]) for k,v in SECTIONS.items()}
# Animated refrigerant particles travel from the evaporator to the compressor.
LINES[SH] = LINES[SH][::-1]


def hose_pad(i):
    p,q,r = PORTS[i]
    pad('hose block',p+.05*Z,q+.05*Z,10.95,r+2.5,ALU)
    cut(tube('cutter',[q-2*Z,q+14*Z],4.24,ALU,G,18))
    sleeve('pilot',p,Z,-6.8,.2,r-1.9,r-.61,SATIN)
    turn('port O-ring',p,Z,[(-5,r-.6),(-4.45,r-.14),(-3.45,r-.14),
                             (-2.8,r-.6)],RUBBER)
    sleeve('flare',p,Z,10,13,r-.18,r+1.05,ALLOY)
    tube('shank',[q-7.8*Z,q+11*Z],3.91,BOLT,G,14)
    bolt(q+11*Z,8,'z',1,G,BOLT,'line bolt')


def crimp(q,d,r):
    turn('ferrule',q,d,[(-4,r-3),(-4,r+.55),(-3,r+1.85),
         (26,r+1.85),(27,r+.3),(27,r),(.01,r),(.01,r-3)],ALU,22)
    for x in (1.5,9,16.5,24):
        sleeve('swage',q,d,x,x+1.4,r+1.78,r+2.3,SATIN,22)


def hose(i):
    n = (DH,SH)[i]
    metal,flex,tail = SECTIONS[n]
    r = (9.8,12.1)[i]
    h = (6.55,8.6)[i]
    with part(n,G,'estimated',65,'Line bolt on compressor, fit new O-ring',
              '10',(0,0,1)):
        hose_pad(i)
        if i==0: saddle(True)
        tube('formed pipe',metal,h,ALLOY,G,16,transport=True)
        tube('flexible hose',flex,r,HOSE,G,18,transport=True)
        tube('formed pipe',tail,h,ALLOY,G,16,transport=True)
        crimp(flex[0],unit(flex[1]-flex[0]),r)
        crimp(flex[-1],unit(flex[-2]-flex[-1]),r)
        q = tail[-1]
        d = unit(q-tail[-2])
        sleeve('union seat',q,d,-18,-12,h-.1,h+2,ALU,18)
        sleeve('hold hex',q,d,-12,-3,h-.1,h+5,ALU,6)
        sleeve('male thread',q,d,-3,-.02,h-.1,h+2,STEEL,18)
        for j in range(3):
            sleeve('crest',q,d,-2.8+j,-2.36+j,h+2,h+2.5,ALLOY,14)


def union(q,d,h,n="coupling"):
    turn(n,q,d,[(.07,h-.12),(.07,h+4),(.95,h+5.1),
         (12.5,h+5.1),(13.35,h+4),(13.35,h-.12)],ALU,6)
    sleeve('neck',q,d,13.3,18.3,h-.15,h+2.6,STEEL)
    sleeve('collar',q,d,18.3,21,h-.15,h+1.6,ALU)


def high_tube():
    with part(DT,G,'estimated',65,'Condenser bolt and union nut, two new O-rings',
              '10 and 22',(-1,0,0),'Transmission oil cooler; Engine under cover'):
        union(D3[0],unit(D3[1]-D3[0]),6.55,'union nut')
        # The drawing runs to the center of the condenser header. The
        # visible tube stops on the forward side, inside the bolted block.
        end = np.where(D3[:,0]<-663)[0][-1]+1
        tube('inlet pipe',np.vstack([D3[:end],D3[-1]-13*X]),6.55,
             ALLOY,G,16,transport=True)
        p = D3[-1]
        box('inlet block',p+[-22,-9,-24],p+[-11,9,8],ALU,G,2)
        sleeve('port seal',p,X,-11,-9,5,7,RUBBER)
        bolt(p-22*X-16*Z,6,'x',-1,G,BOLT,'condenser bolt')


def low_tube():
    with part(ST,G,'estimated',65,'Pipe unions, clamp and rear branch',
              '',(0,-.2,1)):
        union(S4[-1],X,8.6)
        tube('cooling unit tube',S3,8.6,ALLOY,G,18,transport=True)
        tube('cross pipe',S4,8.6,ALLOY,G,18,transport=True)
        p = S3[0]
        sleeve('piping joint',p,X,-24,0,8.4,9.84,ALU)
        sleeve('retainer seat',p,X,-24,-19,9.8,12.3,SATIN)
        sleeve('stop',p,X,-1.85,-.25,9.8,11.05,SATIN)
        saddle(False)
        c = np.array([383.,-351.,1016.])
        turn('resonator',c,X,[(-42,8.5),(-42,10),(-37,11),(-34,17),
             (-28,21),(-20,22.4),(20,22.4),(28,21),(34,17),
             (37,11),(42,10),(42,8.5)],ALU,30)
        for s in (-1,1):
            sleeve('seam',c,X,s*23,s*25,21.8,22.8,ALLOY)
        # Coupling between 88717C and D and the branch to 88717T.
        cut(tube('cutter',[REAR_TEE-26*Y,REAR_TEE+.15*Y],8.54,ALU,G,22))
        sleeve('rear branch',REAR_TEE,Y,-18,8,8.54,10.3,ALU)
        sleeve('branch hex',REAR_TEE,Y,-17,-7,10.42,13.4,SATIN,6)
        q = np.array([499.,-278.,1092.])
        d = unit(np.array([514.,-202.,1118.])-q)
        union(q+42*d,d,8.6)


HIGH = np.array([-515.,-166.,1104.])
LOW = np.array([450.,-351.,1016.])


def saddle(high):
    turn('port boss',HIGH if high else LOW,Z,
         [(4,2),(4,6.5),(7,8.5),(10,8.5),(10,2)],ALLOY)



def pipe_clamp(y):
    """The two split insulators and steel straps stay with the pipe."""
    p = HIGH.copy()
    p[1] = y
    for s in (-1,1):
        for r0,r1,width,color in [(6.68,9.27,8.8,RUBBER),
                                  (9.3,10.65,6.1,COAT)]:
            loft('pipe clamp',[[p+dy*Y+r*(math.cos(t)*X+math.sin(t)*Z)
                  for dy,r in [(-width,r0),(-width,r1),
                               (width,r1),(width,r0)]]
                 for t in np.linspace(.014*s,(math.pi-.014)*s,18)],
                 color,G,sharp=32)
    box('front catch',p+[-14,-6,-4],p+[-10,6,4],COAT,G,.7)
    q = p+17*X
    box('clamping tab',p+[9,-7,-1.5],p+[24,7,1.2],COAT,G,.7)
    cut(tube('cutter',[q-3*Z,q+3*Z],3.24,ALU,G,14))
    sleeve('flange',q,Z,1.2,2.32,3.12,6.3,BOLT,18)
    sleeve('pipe clamp nut',q,Z,2.32,7.25,3.51,5.78,BOLT,6)


def wire_bracket(y):
    """Upper captive post and separate horizontal attachment to the tank."""
    p = HIGH.copy()
    p[1] = y
    q = np.array([-547.93,y,1015.])
    box('tank foot',q+[0,-10,-9],q+[4,10,18],COAT,G,1)
    bolt(q+4*X,6,'x',1,G,BOLT,'bracket bolt')
    loft('riser', [[(x,y+a,z) for x,z in [(-547,1028),(-547,1032),
         (-536,1045),(-534,1072),(-530,1072),(-532,1043),(-543,1028)]]
         for a in (-8,8)],COAT,G)
    # The split loom is part of the alternator wire selection.
    wc = np.array([-546.1 if y<0 else -559.7,y,1089.9 if y<0 else 1087.7])
    d = np.array([.01,1,.108] if y<0 else [0,1,-.051])
    sleeve('harness clamp',wc,d,-6.1,6.1,10.25,12.65,BLACK,24)
    box('strap catch',wc+[-3,-6,11.4],wc+[4,6,15.4],BLACK,G,.7)
    box('crossbar',(wc[0]-6,y-8,1070),(-509,y+8,1074),COAT,G,1)
    box('harness seat',(wc[0]-6,y-6,1073),(wc[0]+6,y+6,wc[2]-11.8),BLACK,G,.8)
    box('clamp seat',p+[-10,-8,-14],p+[23,8,-11],COAT,G,1.1)
    box('tab support',p+[11,-6,-12],p+[22,6,-1.52],COAT,G,.7)
    box('mounting post',p+[-6,-7,-31],p+[5,7,-13],COAT,G,1)
    sleeve('captive thread',p+17*X,Z,-1.52,10,.06,2.96,BOLT,12)
    for a in range(3):
        sleeve('thread crest',p+17*X,Z,7.6+a,8+a,2.91,3.06,STEEL,12)


def restraints():
    # RM000001BL1000X and BKZ000X. The two wire stays bolt to the
    # radiator. The pipe clamps fasten independently to the wire stays.
    with part('A/C discharge pipe clamps',G,'estimated',40,'Two nuts',
              '5.0',(0,0,1)):
        for y in (-189,176):
            pipe_clamp(y)
    with part('Radiator wire brackets','Cooling','estimated',40,
              'Two bolts','5.0',(1,0,0),'A/C discharge pipe clamps'):
        for y in (-189,176):
            wire_bracket(y)


def service_port(high):
    if high:
        n = 'A/C service valve, high pressure'
        p,r,char = HIGH,8.,'H'
    else:
        n = 'A/C service valve, low pressure'
        p,r,char = LOW,6.5,'L'
    with part(n,G,'estimated',65,'Service port and protective cap',
              '',(0,0,1)):
        turn('service fitting',p,Z,[(10,2),(10,r+1),(13,r+1),(15,r-.5),
             (21,r-.5),(22,r),(24,r),(24,2)],SATIN)
        sleeve('valve core',p,Z,10,24,.1,1.7,BRASS,14)
        turn('dust cap',p,Z,[(19,r+.2),(19,r+2.7),(20,r+3.1),
             (34,r+3.1),(36,r+1.9),(36,.08),(34,.08),
             (34,r+.5),(20,r+.5)],TAG,28)
        for t in np.linspace(0,TAU,26,endpoint=False):
            q = p+(r+3.1)*(math.cos(t)*X+math.sin(t)*Y)
            tube('grip',[q+20.5*Z,q+33.8*Z],.49,TAG,G,5)
        label(char,p+36.15*Z,9,10,GRAPHITE,-Y,X,G)


def lines():
    hose(0)
    hose(1)
    high_tube()
    low_tube()
    service_port(True)
    service_port(False)
    restraints()
