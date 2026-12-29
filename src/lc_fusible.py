"""U.S. 2006 fusible link block, adjacent to the battery positive post.

EM0011U PS 1 gives the two separate paths off the clamp. F15 to F19 and
their relative cavity layouts come from 2UZFEL-P1 and the connector
index. 82620-60030 and installed photographs inform the case and cap.
Dimensions, the internal bends and the order of plugs along the exit
edge are illustrative. The molded block is supplied as one assembly.
"""
import numpy as np
from lc_lib import part, tube, loft, lathe_v, pipe, box, curve
from lc_frame import rrect
from lc_engine import PLASTIC, BOLT, HOSE
from lc_mat import BLACK, DARK, STEEL, BRASS, RUBBER, SATIN
from lc_engine_plugs import lead
import lc_connectors as plugs

G='Engine bay'
H='Engine room No.2 wire, left'
ALT='Alternator wire'
X,Y,Z=np.eye(3)
N={'FB':(-186,479,1015),'ALF':(-238,411,1025),'FL19':(-240,446,1038)}
# Width across the terminals, height, actual EWD lead colors. F15-2 goes
# to 1C-1 (MAIN). F15-1 goes to 1C-2. Never infer the pin from the viewpoint.
SOCKETS={
 'F15':(389,28,15,('B-G','B-G')),
 'F16':(412,14,19,('B-G',)),
 'F17':(431,14,19,('B-G',)),
 'F18':(452,13,16,('L-B',))}
for code,(y,w,h,labels) in SOCKETS.items():
    N['L'+code]=(-208,y,1013)
# The switch and lamp leads join at the jacket, before F19.
SEG=[
 (H,4.7,'FB',[(-181,459,1009),(-180,413,1003),(-190,391,1003),(-202,389,1005)],'LF15'),
 (H,3.4,'FB',[(-188,453,1008),(-190,420,1003),(-200,412,1005)],'LF16'),
 (H,3.4,'FB',[(-194,456,1008),(-198,435,1003),(-205,431,1007)],'LF17'),
 (H,2.5,'FB',[(-202,468,1008),(-207,456,1006)],'LF18'),
 (ALT,5.9,'ALF',[(-239,424,1030),(-240,433,1038)],'FL19')]

def aperture(name,c,u,v,a,b,w,h,m):
    return plugs.collar(plugs.frame(c,u,v),name,a,b,w,h,min(1.8,h*.17),m)

def tray(name,z0,z1,w,h,t,m):
    c=np.array((-230.13,420,0))
    rings=[[c+[x,y,z] for x,y in rrect(-w/2+d,w/2-d,-h/2+d,h/2-d,3.1-d,4)]
           for d,z in ((0,z0),(0,z1-.55),(.45,z1),(t,z1),(t,z0))]
    loft(name,rings+[rings[0]],m,G,caps=False,sharp=38)

def strip(name,pts,w=2.1,z=1079.1):
    # Constant-thickness stamped strap on the insulated upper deck.
    p=curve([(x,y,z) for x,y in pts],1.0)
    d=np.gradient(p,axis=0)
    v=np.cross(d,Z)
    v=v/np.linalg.norm(v,axis=1)[:,None]
    loft(name,[[x+a*w*.5*n+b*Z for a,b in ((1,0),(1,.74),(-1,.74),(-1,0))]
               for x,n in zip(p,v)],SATIN,G,sharp=38)

def case(z):
    from lc_bay_detail import plate, TIN
    # The link eye and starter lug share a stud. The starter lead goes
    # through the open throat under the deck with no link in series.
    lathe_v('link eye',(-274,418,z+8.28),[(4.75,0),(8.6,0),(8.6,2.06),
             (4.75,2.06),(4.75,0)],TIN,G,28)
    plate('eye neck',(-274,408.8,z+9.27),(10,7.2,2.02),TIN,.65)
    plate('link feed',(-267,405.45,z+9.27),(23,7.6,2.02),TIN,.62)
    plate('link base',(-230,420,1042.52),(65,89,2.18),BLACK,2.7)
    plate('insulator',(-230,388.3,1059.4),(65,27.4,33.6),BLACK,3.1)
    plate('insulator',(-230,448.25,1059.4),(65,34.5,33.6),BLACK,3.1)
    plate('top deck',(-230.35,420,1077.35),(64,89,2.45),BLACK,1.15)
    tray('rim',1076.7,1084,65,90,1.47,BLACK)
    for y in (404,436):
        for x in (-212,-242):
            plate('rib',(x,y+(1 if y>418 else -1),1058),(3.2,4.6,32),BLACK,1)
    # The links model the electrical branches in PS 1. Exact caliper,
    # stamping shape and socket order cannot be read from a wiring diagram.
    plate('positive bus',(-255.5,394,1079.35),(9.5,24,1.51),SATIN,.62)
    plate('ALT bus',(-239,425,1079.35),(8,65,1.51),SATIN,.65)
    plate('J/B bus',(-234.1,426,1079.35),(15,46,1.51),SATIN,.4)
    # MAIN and ALT leave the battery side. HTR and three J/B links
    # leave the ALT side of the strip.
    strip('MAIN',[(-254,384),(-247,384),(-247,380),(-218,380),(-218,383),(-209,383)],2.45)
    strip('ALT',[(-255,403),(-249,403),(-249,396),(-239,396)],2.7)
    for code,y in (('J/B 1',396),('J/B 2',413),('J/B 3',431),('HTR',451)):
        strip(code,[(-239,y),(-225,y),(-225,y+3),(-220,y+3),
             (-220,y-3),(-215,y-3),(-215,y),(-208,y)],1.42 if code=='HTR' else 2.28)
    for y in (383,396,413,431,451):
        plate('takeoff',(-207.5,y,1079.45),(11.5,8.25,1.8),TIN,.5)
        tube('rivet',[(-207,y,1080.2),(-207,y,1081.15)],1.32,STEEL,G,12)
    for x,y in ((-255,391),(-240,446)):
        lathe_v('post',(x,y,1080),[(.1,0),(3.3,0),(3.3,1.62),(.1,1.62)],BOLT,G,6)
    for y in (389.4,404.2,421.7,441.5):
        plate('divider',(-213,y,1080.9),(25,1.5,5),BLACK,.53)
    for x in (-251,-208):
        for d in (-1,1):
            plate('catch',(x,420+45.02*d,1071.7),(7.72,1.92,10.5),BLACK,.79)
            plate('hook',(x,420+46.23*d,1073.7),(7.3,1.3,3.5),DARK,.42)
    for code,(y,w,h,colors) in SOCKETS.items():
        c=N['L'+code]+Z*18
        aperture(code+' bezel',c,Y,X,-10.1,-.4,w+.4,h+.4,BLACK)
        aperture('rim',c,Y,X,-1.8,-.25,w+1,h+1,plugs.INS)
        centers,_=plugs.centers(code,w-4,h-4)
        for u,v in centers:
            plate('blade',c+u*Y+v*X-.92*Z,(1.5,5.5,3.4),BRASS,.24)
    # F19 is a separate bolted eye, behind the release clips.
    c=np.asarray(N['FL19'])
    lathe_v('contact',c,[(.1,1.5),(9,1.5),(9,4),(.1,4)],TIN,G,20)
    lathe_v('stud',c,[(.1,-10.6),(3.5,-10.6),(3.5,2),(.1,2)],STEEL,G,20)

def lid():
    from lc_bay_detail import plate
    with part('Fusible link block cover','Engine electrical','estimated',45,
              'integral with link block','',(0,0,1),'Negative battery cable; Positive terminal cover'):
        tray('lid rim',1077.25,1089.8,68.74,93.9,1.22,BLACK)
        plate('link cover',(-230.54,420,1089.26),(68.0,92,2.1),PLASTIC,1.04)
        for y in (381,459):
            plate('seam',(-230,y,1090.38),(63,.74,.51),DARK,.22)
        for x in (-251,-208):
            for d in (-1,1):
                for a in (-4.92,4.92):
                    plate('lock',(x+a,420+47.5*d,1077.6),(1.6,2.6,15.3),BLACK,.64)
                plate('lock',(x,420+47.5*d,1070.3),(11,2.65,2.1),BLACK,.58)

def jackets(name):
    from lc_bay_detail import plate, TIN
    if name==H:
        for code,(y,w,h,colors) in SOCKETS.items():
            c=N['L'+code]+Z*18
            face=plugs.frame(c,Y,X)
            nose=aperture(code+' nose',c,Y,X,0,8,w,h,plugs.INS)
            centers,_=plugs.centers(code,w-4,h-4)
            from lc_lib import cut
            for u,v in centers:
                a=face(u,v,1.4)
                cut(box('blade pocket',a-[1.05,3.07,2.05],a+[1.05,3.07,2],BLACK,G),[nose])
            aperture(code+' lock',c,Y,X,7,11,w-1,h-1,plugs.LOCK)
            plate('latch',face(0,h/2+1.3,6.4),(1.65,w*.54,10),plugs.INS,.55)
            plate('thumb',face(0,h/2+2.1,9.2),(2.05,w*.57,3.9),BLACK,.48)
            for (u,v),color in zip(centers,colors):
                tube('seal',[face(u,v,10.6),face(u,v,12.9)],3.35,plugs.SEAL,G,13)
                lead(code+' lead',curve([face(u,v,12),face(u,v,14.1),
                      face(.58*u,v,16.8),face(.27*u,0,18.55)],1.45),color,X,2.36 if code!='F18' else 1.89)
    if name==ALT:
        c=np.asarray(N['FL19'])
        lathe_v('F19 eye',c,[(4.12,-1.1),(8.25,-1.1),(8.25,1.1),(4.12,1.1),(4.12,-1.1)],TIN,G,24)
        plate('strap',c-10.85*Y,(11,10,2.2),TIN,.67)
        tube('F19 crimp',[c-15*Y-3.55*Z,c-21*Y-6*Z],5.9,TIN,G,16)
        tube('F19 cable',[c-19*Y-5.45*Z,c-24*Y-8*Z,N['ALF']],5.5,HOSE,G,16)
        lathe_v('washer',c,[(3.9,-2.6),(8.4,-2.6),(8.4,-1.24),(3.9,-1.24),(3.9,-2.6)],TIN,G,24)
        lathe_v('nut',c,[(4.38,-8.7),(7.32,-8.7),(7.32,-2.5),(4.38,-2.5),(4.38,-8.7)],BOLT,G,6)
