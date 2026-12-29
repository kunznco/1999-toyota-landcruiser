"""2006 US service points. Proportions follow the local owner's manual,
RM0010U component figures, and a photographed 2006 U.S. vehicle.
These shapes locate parts. They are not dimensions for replacement cables.
"""
import math
import numpy as np
from lc_lib import pipe,tube,loft,lathe_v,lathe_x,bolt,box,part
from lc_engine import ALU,BOLT,COVER,HOSE,PLASTIC,COPPER,YEL
from lc_mat import mat,BLACK,STEEL,DARK,SATIN,BRASS,RUBBER,RED,RESERV
from lc_controls import label
from lc_frame import rrect
G='Engine bay'
INK=mat('Equipment legend',(207,204,191),0,.56)
LEAD=mat('Terminal lead',(125,123,114),.7,.48)
TIN=mat('Plated spring',(174,172,162),.7,.42)
BOOT=mat('Terminal boot',(133,36,28),0,.67)
GRN=mat('Vapor service cap',(58,130,52),0,.42)
def plate(name,p,size,m=BLACK,b=1):
    c=np.array(p);r=np.array(size)*.5
    return box(name,c-r,c+r,m,G,b,seg=2)
def top(t,x,y,z,size,w,m=INK):
    label(t,(x,y,z),size,w,m,(0,1,0),(1,0,0),G)
def nut(p,r=6,h=4.5,col=BOLT):
    lathe_v('washer',p,[(r*.51,0),(r*1.31,0),(r*1.31,1.4),(r*.51,1.4)],TIN,G,14)
    lathe_v('nut',p,[(r*.51,1.4),(r,1.4),(r,1.4+h),(r*.51,1.4+h)],col,G,6)
def screw(p):
    x,y,z=p
    lathe_v('head',p,[(.1,0),(4.6,0),(4.6,1.15),(3.9,2.9),(.1,3.05)],STEEL,G,12)
    for a,b in ((1.05,5),(5,1.05)):plate('drive',(x,y,z+3.07),(a,b,.24),DARK,.08)

# Direct battery feed, EM0011U SS 1 and PS 1. The heavy cable
# runs to S2. The fusible links take a separate feed at the post.
BPOS=(-296,418,1066)
FEED=[BPOS,(-286,418,1062),(-274,418,1063),(-274,418,1068),(-266,418,1068)]
BPLUS=[(-258,418,1066),(-243,418,1064),(-218,418,1058),(-191,419,1051),
              (-174,416,1051),(-150,414,1054),(-48,396,996),
              (40,396,944),(120,394,926),(176,374,908),(204,330,888),
              (223,240,886),(241,180,884),(258,118,886),(244,74,879),
              (216,54,871),(207,54,864),(194,54,864),(185,54,864)]

def post_clamp(x,y,z,positive):
    # The pinch faces forward, opposite the M8 terminal stud. Keep
    # the split and the tapered post bore open on both band clamps.
    r=9.5 if positive else 8.45
    lead=LEAD if positive else TIN
    rings=[]
    for t in np.linspace(-math.pi+.14,math.pi-.14,32):
        rings.append([(x+radius*math.cos(t),y+radius*math.sin(t),z+u)
            for radius,u in ((r+.23,3.05),(r+2.73,3.05),(r+2.83,3.33),
                             (r+2.13,15.7),(r+1.84,16),(r-.55,16))])
    loft('split terminal',rings,lead,G)
    for s in (-1,1):
        plate('pinch ear',(x-r-5.1,y+3.2*s,z+9.4),(10,2.4,12.4),lead,1)
        plate('fold',(x-r-5.1,y+2.95*s,z+15.6),(9.2,3.25,1.15),TIN,.42)
    ctr=x-r-6.1
    tube('draw pin',[(ctr,y-9.6,z+9.8),(ctr,y+12.4,z+9.8)],2.9,STEEL,G,16)
    bolt((ctr,y-4.6,z+9.8),5.8,'y',-1,G,BOLT)
    tube('clamp nut',[(ctr,y+4.6,z+9.8),(ctr,y+10,z+9.8)],5.9,BOLT,G,6)
    for i in range(3):
        offset=10.2+i*.76
        tube('thread',[(ctr,y+offset,z+9.8),(ctr,y+offset+.32,z+9.8)],3.13,BOLT,G,12)
    plate('band saddle',(x+11.55,y,z+5.8),(3.13,11,5.2),lead,1.2)
    if positive:
        plate('contact base',(-274,y,z+5.5),(20,18,4.7),lead,1.5)
        tube('square neck',[(-274,y,z+5.7),(-274,y,z+9.1)],4.1,STEEL,G,4)
        tube('terminal stud',[(-274,y,z+8),(-274,y,z+26)],3.92,STEEL,G,18)
        for i in range(4):
            lathe_v('rolled thread',(-274,y,z+21.6+i*1.06),
                    [(3.8,0),(4.14,.34),(3.8,.72)],TIN,G,18)
        # Narrow ring and crimp above the branch to F15 to F19.
        lathe_v('lead eyelet',(-274,y,z+11.5),
                [(4.1,0),(8.5,0),(8.5,2.23),(4.1,2.23),(4.1,0)],TIN,G,20)
        plate('terminal strap',(-264,y,z+12.6),(11,11,2.2),TIN,.72)
        tube('crimp',[(-262,y,z+12.4),(-248,y,z+9)],6.7,TIN,G,16)
        nut((-274,y,z+13.75),7.75,6.15)
    else:
        plate('saddle plate',(x+16.8,y,z+6.2),(12,16,5.8),TIN,.9)
        for c,w in ((y-4,6.8),(y+6.5,4.8)):
            tube('rolled lug',[(x+18,c,z+10),(x+38,c,z+11)],w,LEAD,G,14)
            for u in (23,31):
                tube('pressed band',[(x+u,c,z+10.4),(x+u+1.2,c,z+10.5)],w+.35,TIN,G,14)

def positive_cover():
    # Hinged weather hood on 82620-60030, with the stepped socket
    # around the ring terminal. The positive symbol faces up.
    def shell(title,a,b,y,w,t,z,r):
        rings=[[(x,u,h)for x,u in rrect(a+k,b-k,y-w+k,y+w-k,r,4)]for k,h in
               ((0,t),(0,z-2.2),(.4,z-1),(1.4,z),(2.1,z),(2.1,t))]
        loft(title,rings,PLASTIC,G,closed=True,caps=False)
        plate('cap',(a*.5+b*.5,y,z-1.18),(b-a-3,2*w-3,2.3),PLASTIC,1)
    shell('post shroud',-323.5,-285,418,19,1076.5,1095,4.5)
    for x,w in ((-318,10),(-303,20),(-289,8)):
        for s in (-1,1):
            plate('skirt',(x,418+s*17.95,1070.2),(w,2.1,13.5),PLASTIC,.56)
    plate('lower lip',(-322.4,418,1070.2),(2.1,30.5,13.5),PLASTIC,.8)
    # Rear half spans the exposed nut. Leave a throat for the lead.
    for sign in (-1,1):
        plate('shroud flank',(-275,418+sign*15.9,1079.8),(20,2.3,24.2),PLASTIC,1.05)
    plate('extension',(-275.2,418,1091.9),(20.2,33.6,3.45),PLASTIC,1.5)
    plate('flexure',(-262,418,1092.6),(10,22,2.4),DARK,.9)
    plate('catch',(-323,418,1066.3),(4,10,6),DARK,.92)
    lathe_v('polarity',(-303,418,1095.03),[(8.5,0),(10.2,0),(10.2,.63),
            (8.5,.63),(8.5,0)],BOOT,G,36)
    for a,b in ((12.4,2.25),(2.25,12.4)):
        plate('polarity',(-303,418,1095.35),(a,b,.65),BOOT,.19)

def tray(x0,x1,y0,y1,z,yc):
    """Tray with two open J-bolt passages on the hold-down centerline."""
    from lc_lib import mesh,triangulate
    edges=[np.array(rrect(x0-24,x1+18,y0-8,y1+4,5,4))]
    for x in (x0-14,x1+7):
        edges.append(np.array(rrect(x-4.9,x+4.9,yc-6,yc+6,4.4,5)))
    xy,tri=triangulate(edges,43)
    n=len(xy)
    xyz=np.vstack([np.c_[xy,np.full(n,h)] for h in (z-8,z-1)])
    faces=[tuple(reversed(t))for t in tri]+[tuple(n+i for i in t)for t in tri]
    for edge in edges:
        ids=[np.argmin(np.linalg.norm(xy-p,axis=1))for p in edge]
        for a,b in zip(ids,ids[1:]+ids[:1]):
            faces.append((a,b,n+b,n+a))
    mesh('tray floor',xyz,faces,BLACK,G,recalc=True)
    for a,b in (((x0-24,y0-8,z-6),(x0-20,y1+4,z+22)),
                ((x1+14,y0-8,z-6),(x1+18,y1+4,z+22)),
                ((x0-22,y0-8,z-6),(x1+16,y0-4,z+22)),
                ((x0-22,y1+1,z-6),(x1+16,y1+4,z+22))):
        box('lip',a,b,BLACK,G,1.24)

def battery(x0,x1,y0,y1,z0,z,yc,po,ne,nuty,nutz):
    with part('Battery','Charging','estimated',40,'terminal clamps and hold-down','',
              (0,0,1),'Negative battery cable; Positive terminal cover; Positive battery cable; Battery hold-down clamp'):
        box('shell',(x0+4,y0+4,z0),(x1-4,y1-4,z-16),BLACK,G,6)
        box('rim',(x0,y0,z-21),(x1,y1,z-13),PLASTIC,G,2)
        box('lid',(x0,y0,z-13),(x1,y1,z),COVER,G,4)
        for a,b in ((y0+13,yc-25),(yc+25,y1-13)):
            box('vent bank',(x0+45,a,z-.1),(x0+84,b,z+5),PLASTIC,G,2.4)
            for i in range(3):
                q=a+(b-a)*(i+.5)/3
                lathe_v('vent',(x0+65,q,z+4.9),[(.1,0),(11.3,0),(11.3,1),(.1,1)],BLACK,G,16)
                plate('slot',(x0+65,q,z+6),(1.2,12,.32),COVER,.14)
        for sign,(x,y) in ((1,po),(-1,ne)):
            r=9.5 if sign>0 else 8.45
            lathe_v('base',(x,y,z),[(.1,0),(15,0),(15,2),(.1,2)],BOOT if sign>0 else DARK,G,20)
            lathe_v('battery post',(x,y,z),[(.1,2),(r,2),(r-.9,19),(.1,19)],LEAD,G,20)
            plate('polarity',(x-30,y,z+.5),(2.4,14,1.2),INK,.35)
            if sign>0:plate('polarity',(x-30,y,z+.5),(14,2.4,1.3),INK,.35)
            q=y+sign*66
            plate('label',(x-18,q,z+.16),(60,62,.4),DARK,.1)
            top('12 V',x-5,q,z+.46,7.3,39)
            # Blank data lines. No guessed CCA, make or case size.
            for i in range(3):
                plate('rule',(x-20-i*7,q,z+.47),(1.5,42-i*4,.2),SATIN,.05)
    with part('Battery hold-down clamp','Charging','estimated',40,'hook bolts and nuts','',(0,0,1)):
        stations=((x0-23,13,5),(x0+2,15,5),(x0+29,13,12),(x0+56,10,17),
                  (x1-82,9,17),(x1-55,10,14),(x1-16,12,6),(x1+16,12,6))
        loft('stamped stay',[[(a,yc+w*b,z+h+d) for b,d in (
             (-1,-4),(-1,0),(-.75,2),(-.42,2),(-.32,0),(.32,0),(.42,2),(.75,2),
             (1,0),(1,-4),(.87,-4),(.87,-.9),(.69,.5),(.53,.5),(.4,-1.65),
             (-.4,-1.65),(-.53,.5),(-.69,.5),(-.87,-.9),(-.87,-4))]
             for a,w,h in stations],BLACK,G)
        for a,s,h in ((x0-14,-1,5),(x1+7,1,6)):
            tube('stud',[(a,yc,z0+4),(a,yc,z+h+19)],3.3,STEEL,G,10)
            pipe('hook',[(a,yc,z0+6),(a,yc,z0-9),(a+3*s,yc,z0-12),
                         (a+10*s,yc,z0-12),(a+15.9*s,yc,z0-8),(a+16.8*s,yc,z0-1)],
                         3.3,STEEL,G,12,step=2)
            nut((a,yc,z+h+.7),6.3,5.4)
            for i in range(6):
                lathe_v('thread',(a,yc,z+h+9+1.5*i),[(3.2,0),(3.55,.4),(3.2,.84)],BOLT,G,10)
        for a in (x0+8,x1-8):
            plate('foot',(a,yc,z+2.36),(13,22,4.65),RUBBER,1)
    with part('Positive battery cable','Charging','estimated',56,
              'pinch clamp, terminal stud and S2 eyelet','',(0,0,1),
              'Negative battery cable; Positive terminal cover'):
        post_clamp(*po,z,True)
        # A bare S2 connection is present under the rubber sleeve.
        pipe('starter B+',BPLUS[:-1],7.9,HOSE,G,12,step=16)
        lathe_x('B lug',(177.25,54,864),[(4.3,0),(10.7,0),(10.7,2.6),
                (4.3,2.6),(4.3,0)],TIN,G,16)
        lathe_x('nut',(180,54,864),[(4.3,0),(7.65,0),(7.65,6),(4.3,6)],BOLT,G,6)
        lathe_x('terminal sleeve',(177,54,864),[(11,0),(13,0),(13,16),(11,23),
                (10,24),(10,27),(9.2,28),(7.8,28),(7.8,23),(9.5,15),(11,13),(11,0)],RUBBER,G,18)
    with part('Positive terminal cover','Charging','estimated',30,
              'lift the cap at the hinge','',(0,0,1)):
        positive_cover()
    with part('Negative battery cable','Charging','estimated',50,
              'disconnect negative first, reconnect last','',(0,0,1)):
        post_clamp(*ne,z,False)
        # Short body bond on the inner fender. The larger leg disappears
        # into the harness at the front of the engine-room block. Its
        # continuation inside the binding is not inferred from the photo.
        a=-216
        edge=np.interp(a,[-240,-130],[838,880])
        zeye=nutz(a)-101
        p=np.array([a,np.interp(zeye,[edge+16,nutz(a)-62],[734,nuty(a)-38]),zeye])
        tube('ground eye',[p+[0,-1.35,0],p+[0,-4.2,0]],10.6,TIN,G,18)
        bolt(p+[0,-4.2,0],8,'y',-1,G,BOLT)
        tube('eye crimp',[p+[-7,-5.6,3],p+[-13,-8,16]],4.98,TIN,G,14)
        pipe('battery body lead',[(-261,678.5,1067),(-243,684,1066),(-233,703,1057),
              (-230,716,1034),p+[-11,-7,12]],4.1,HOSE,G,12,step=8)
        pipe('earth cable',[(-261,668,1067),(-230,663,1064),(-206,658,1050),
              (-199,659,1017),(-201,671,988),(-211.75,680.5,977.5)],6.28,HOSE,G,14,step=8)
        tube('loom tape',[(-201,671,988),(-211.75,680.5,977.5)],7.12,RUBBER,G,12)
    with part('Fusible link block','Engine electrical','estimated',44,
              'positive terminal and connectors F15 to F19','',(0,0,1),
              'Negative battery cable; Positive terminal cover; Fusible link block cover'):
        import lc_fusible
        lc_fusible.case(z)
    lc_fusible.lid()

def washer():
    # Tether, hinged tab and molded windshield/spray icon.
    p=np.array([-488.,478.,1049.4])
    def mark(points,r=.88):
        tube('screen',[p+[a,b,0] for a,b in points],r,INK,G,6)
    mark([(-12,-9),(-6,-13),(0,-16),(3,-9),(4,0),(3,9),(0,16),(-6,13),(-12,9),(-10,0),(-12,-9)])
    for s in (-1,1):
        mark([(-9,0),(1,3*s),(9,7*s),(11,11*s)],.76)
        for t in (13,16):mark([(t,10*s),(t+.5,10.8*s)],.83)
    tube('tether',[(-466,478,1043),(-454,478,1045),(-454,478,1028),(-469,478,1025)],3,BLACK,G,8,False,(1.5,.75))
    lathe_v('ring',(-488,478,1025),[(17,-2),(21,-2),(21,2),(17,2)],BLACK,G,24)

def radiator_support(top):
    # Formed upper tie bar with return, clips, grommets and stamped holes.
    for y in (-425,-335,-198,-101,101,198,335,425):
        a=-639+78*(abs(y)/640)**2
        z=top(y)+11.5
        lathe_v('hole',(a,y,z),[(.1,.42),(6,.42),(7,1.2),(10,1.2),(10,0)],BLACK,G,14)
        if abs(y)!=101:bolt((a,y,z+1.15),6,'z',1,G,BOLT)
        else: lathe_v('aperture',(a,y,z+1.26),[(.1,0),(6.8,0)],DARK,G,12)
    for sign in (-1,1):
        # The next two positions at 382 mm carry the condenser's
        # own upper brackets and fasteners (lc_condenser).
        for yy in (208,283):
            y=sign*yy
            a=-662
            z=top(y)
            lathe_x('boss',(a,y,z),[(.1,-3),(10,-3),(11,.8),(.1,.8)],COVER,G,16)
            bolt((a-3,y,z),7,'x',-1,G,BOLT)
        t=np.linspace(60,391,17)
        tube('return',[(-603+78*(y/640)**2,y*sign,top(y)+11) for y in t],2.3,COVER,G,8)

def pressure_cap():
    x,y,z=-573,-85,1071
    lathe_v('border',(x,y,z),[(17.5,-1),(21.1,-1),(21,.1),(17.5,.1)],BLACK,G,24)
    plate('stripe',(x+8,y,z+.17),(3.5,26,.32),BLACK,.1)
    top('HOT',x-.5,y,z+.3,5.8,21,BLACK)
    for j in (-6.7,0,6.7):
        tube('heat',[(x+a,y+j+b,z+.23) for a,b in ((-12,0),(-10.7,1),(-9,0),(-7.2,-1),(-5.6,0))],.55,BLACK,G,6)

def clips(bounds):
    # Spring catches around the air cleaner lip. Extension is outside the
    # body bead. Tabs are the finger ends on the lid, not mounting screws.
    x0,x1,y0,y1=bounds
    for x,y,ux,uy in ((-402,y1,0,1),(-156,y1,0,1),(x0,-650,-1,0),(x0,-530,-1,0)):
        def f(w,t,z):return np.array([x-uy*w+ux*t,y+ux*w+uy*t,z])
        for sign in (-1,1):
            a=sign*10
            loft('ear',[[f(w,t,z) for t,z in ((-4,951),(10,955),(10,965),(-1,970),(-5,970))]
                  for w in (a-2,a+2)],PLASTIC,G)
        tube('pivot',[f(-13.5,7,960),f(13.5,7,960)],2.65,TIN,G,10)
        loft('leaf clip',[[f(w,t+v,z) for w,v in
            ((-7,0),(7,0),(7,1.7),(-7,1.7))]
            for t,z in ((6,960),(12,965),(16,974),(16,986),(12,994),
                        (7,998),(2,1002),(.6,1004),(3,1007),(10,1009))],TIN,G,sharp=36)
        for sign in (-1,1):
            tube('bead',[f(sign*6,14,966),f(sign*6,17.4,975),f(sign*6,17.4,985),
                         f(sign*6,13,994)],.75,BOLT,G,6)
        tube('hinge',[f(-7,6,960),f(7,6,960)],3.6,TIN,G,12)
        tube('lip',[f(-7,10,1009),f(7,10,1009)],1.7,TIN,G,9)
    for x in (-432,-385,-350,-312,-272,-239,-131):
        loft('gusset',[[ (a,y1+b,z) for b,z in ((-6,994),(7,994),(-6,1016))]
              for a in (x-1.7,x+1.7)],PLASTIC,G)
    for y in np.linspace(-681,-495,7):
        loft('gusset',[[ (x0-b,a,z) for b,z in ((-7,994),(7,994),(-7,1014))]
              for a in (y-1.5,y+1.5)],PLASTIC,G)

MAF=(-204,-438,1072)
def meter_mount():
    # Toyota RM0000018K7000X. The meter penetrates the inboard wall of
    # the air cleaner cap, not the rubber duct.
    plate('MAF pad',(-204,-465,1027),(66,17,45),PLASTIC,4)
    for x,z in ((-228,1039),(-180,1015)):
        tube('boss',[(x,-465,z),(x,-455,z)],8.2,PLASTIC,G,12)
    tube('outlet',[(-300,-477,1036),(-300,-392,1036)],43.6,BLACK,G,32)
    tube('bead',[(-300,-401,1036),(-300,-398,1036)],45.3,COVER,G,32)

def meter():
    with part('Air flow meter','Intake','traced',40,'2 screws','',(0,1,0)):
        plate('probe',(-204,-494,1027),(21,66,22),COPPER,2.8)
        plate('sampling window',(-204,-513,1038),(11,17,1.1),BLACK,.34)
        plate('meter flange',(-204,-453,1027),(39,7,36),COPPER,3)
        tube('seal',[(-204,-460,1027),(-204,-456.5,1027)],15.4,RUBBER,G,16)
        plate('case',(-204,-443,1027),(36,16,30),BLACK,3.2)
        for x,z in ((-228,1039),(-180,1015)):
            tube('ear',[(x,-455,z),(x,-448,z)],7.25,COPPER,G,14)
            plate('link',((x-204)*.5,-451,z),(20,6,11),COPPER,1)
            tube('screw',[(x,-448,z),(x,-446,z),(x,-444.7,z)],
                 [5.05,4.7,3.8],BOLT,G,14)
            for a,b in ((5,1),(1,5)):
                plate('drive',(x,-444.56,z),(a,.35,b),DARK,.13)
        plate('socket',(-204,-438,1043),(25,18,15),PLASTIC,2.6)
        plate('rim',(-204,-438,1049),(27,19,3),DARK,.66)
        plate('key',(-204,-429,1047),(9,4,6),BLACK,.8)

def maf_plug():
    plate('MAF plug',(-204,-438,1058),(24,17,16),COPPER,2.1)
    plate('lock',(-204,-429,1056),(10,3,16),DARK,.72)
    plate('release',(-204,-427,1062),(12,3,6),SLOT_GREY,.55)
    plate('seal',(-204,-438,1065),(22,16,2),BLACK,.39)
    # EM0011U ECS. M1-1 is at +X on this wire-entry face. Refer to
    # the connector index for terminal positions at the mating face.
    from lc_engine_plugs import lead
    colors=('B-Y','G-W','L-Y','Y-B','BR')
    for i in range(-2,3):
        lead('MAF lead',[(-204+i*4,-438,1066),(-204+i*3.5,-438,1069),
             (-204+i*1.4,-438,1072)],colors[2-i],(0,1,0),1.03)

SLOT_GREY=mat('Latch gray',(79,80,77),0,.56)
def intake_band():
    tube('rubber sleeve',[(-300,-393,1036),(-300,-345,1038)],45,HOSE,G,26)
    tube('band',[(-300,-389,1036),(-300,-378,1036.5)],47,TIN,G,30)
    plate('clamp block',(-300,-383.5,1084),(20,13,9),STEEL,1.2)
    tube('clamp screw',[(-320,-383.5,1084),(-287,-383.5,1084)],3.2,TIN,G,10)
    bolt((-320,-383.5,1084),5,'x',-1,G,BOLT)
    plate('clamp block',(-326,0,1105),(11,23,9),STEEL,1.3)
    bolt((-326,-11,1105),5,'y',-1,G,BOLT)
    # Backing step and short return lip molded into the resonator.
    for d in (-1,1):
        plate('stiffener',(-458,-281+94*d,1056),(6,5,77),PLASTIC,2)

def levels(kind,c):
    x,y,z=c
    if kind=='ahc':
        for a in np.arange(20)*math.tau/20:
            plate('grip',(x+33*math.cos(a),y+33*math.sin(a),z-13),(3,3,14),BLACK,.7)
        top('AHC',x,y,z+.17,7,35)
        # A faint shadow on the lower casting suggests the semitranslucent
        # plastic. It does not represent a measured fluid level.
    elif kind=='brake':
        top('BRAKE',x,y,z+.17,5.65,39)
        plate('tag',(388.4,308,1121),(1.4,47,19),DARK,.42)
        for k in range(2):
            plate('rule',(387.49,308,1116+k*7),(.45,33,1.6),INK,.12)
        for t,height in (('MAX',1138),('MIN',1098)):
            label(t,(450,384.7,height),5.8,22,DARK,(1,0,0),(0,0,1),G)
    else:
        top('COOLANT',x,y,z+.15,4.7,37)
        for t,height in (('FULL',997),('LOW',934)):
            label(t,(-468.6,-336,height),6,33,DARK,(0,-1,0),(0,0,1),G)
            plate('emboss',(-468.4,-336,height-6),(1.6,42,1.6),INK,.36)
SHROUD_TABS=((-269,992),(250,993),(-362,809))
def radiator_ears():
    # RM000001BKZ000X step 4, and 16711-50090. The two top ears
    # are distinct from the hose saddles. The offset of the fan
    # opening places the third mounting at the RH side rail.
    for y,z in SHROUD_TABS:
        x=-554.5 if z<900 else -548.5
        plate('mount',(x-.5,y,z),(9,27,27),BLACK,3)
        lathe_x('insert',(x+4,y,z),[(3.15,0),(8.6,0),(8.6,-6),(3.15,-6),(3.15,0)],STEEL,G,18)
    for y in (-240,255):
        plate('saddle',(-543,y,587),(14,26,4),BLACK,1.25)
        plate('lip',(-537,y,595),(4,27,17),BLACK,1.35)

def shroud_ears():
    for y,z in SHROUD_TABS:
        x=-550.3 if z<900 else -544.3
        lathe_x('ear',(x,y,z),[(3.5,0),(14,0),(14,9),(11,12),(3.5,12),(3.5,0)],BLACK,G,24)
        lathe_x('eyelet',(x,y,z),[(3.06,0),(3.47,0),(3.47,11.5),(7.8,12),
                (7.8,13.6),(3.06,13.6),(3.06,0)],STEEL,G,20)
        bolt((x+13.6,y,z),6,'x',1,G,BOLT)
        for a in (-1,1):
            if z<900:
                plate('web',(x+6,y+13,z+a*7),(6,18,3),BLACK,1.02)
            else:
                plate('web',(x+7,y+a*8,z-16),(6,3,26),BLACK,1.02)
        # A diagonal web reinforces each outer eye.
        if z>900:
            tube('rib',[(x+9,y-8,988),(x+6,y-20,961)],2.2,BLACK,G,10)

def tiepoints():
    # RM000001BL1000X. The discharge line and wire stay attachments
    # belong to the radiator. They are generated by lc_compressor.
    shroud_ears()
