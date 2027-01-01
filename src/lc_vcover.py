"""2006 US VVT-i 2UZ V-bank cover. RM000000PXQ002X first illustration,
RM0000017FJ001X step 4, RM0000019V4000X and EPC 1104 plate 113628F.
The studded rear brackets stay on the manifold as the cover lifts off.
Shape estimated from 2006 US photos. Bolt centers, shield contours and
bracket bends are explanatory only, unsuitable as dimensions for repair.
"""
import math
import numpy as np
from lc_lib import part,loft,mesh,bolt,tube,lathe_v
from lc_mat import BLACK,DARK,STEEL,CHROME,mat
from lc_engine import G,ALU,PLASTIC,BOLT,COVER,VCOVER,BADGE,OILC
from lc_plenum import drill
from lc_year import Y99

TAU=2*math.pi
OX=OILC[0]
BRASS=mat('V-bank cover insert',(156,128,72),.63,.37)
TINT=mat('V-bank channel shadow',(23,23,23),.03,.58)
# No, side, x of runner boss, x of upper pad, y of upper pad (absolute).
POSTS=((1,1,102.88,116.,148.),(2,-1,102.88,116.,148.),
       (3,1,-161.12,-151.,148.),(4,-1,-161.12,-151.,148.))
BASE=1121.
PAD=1148.
WELL=1152.
HOLE=12.5

def circle(x,y,r,z,n=24):
    return [[x+r*math.cos(t),y+r*math.sin(t),z]
            for t in np.linspace(0,TAU,n,endpoint=False)]

def hollow(name,x,y,z,profile,finish,n=24):
    return loft(name,[circle(x,y,r,z+d,n) for d,r in (*profile,profile[0])],
                finish,G,caps=False,sharp=27)

def bore(x,y,z,r,deep,*target,n=24):
    tool=loft('cutter',[circle(x,y,r,z+d,n) for d in (-deep,deep)],BLACK,G)
    drill(tool,*target)

def bosses():
    """Follow the molded runner wall so the bosses do not enter the ducts."""
    import bpy
    from mathutils.bvhtree import BVHTree
    shells=[o.data for o in bpy.data.objects if o.get('pid')=='Intake manifold'
            and o.name.split('.')[0]=='runner']
    if len(shells)!=8:raise ValueError('V-bank brackets require 8 intake runners')
    trees=[BVHTree.FromPolygons([v.co for v in m.vertices],[p.vertices for p in m.polygons])
           for m in shells]
    def skin(x,y):
        z=[t.ray_cast((.001*y,.001*x,1.150),(0,0,-1),.100)[0] for t in trees]
        return max(float(p[2])*1000 for p in z if p is not None)
    feet(skin)

def feet(skin):
    for no,s,x,_,_ in POSTS:
        y=s*86.
        def toe(r):
            return [(a,b,skin(a,b)-.55) for a,b,_ in circle(x,y,r,0)]
        # A closed blind boss with a brass insert and four external buttresses.
        loft('cover boss',[toe(.75),toe(5.8),toe(11.7),circle(x,y,10.5,BASE-4),
             circle(x,y,9.,BASE-.2),circle(x,y,5.8,BASE-.2),
             circle(x,y,5.8,BASE-12.5),circle(x,y,.75,BASE-12.5)],PLASTIC,G)
        hollow('M6 insert',x,y,BASE,[(-12.38,3.15),(-12.38,5.74),
            (-1.2,5.74),(-1.,6.8),(0.,6.8),(0.,3.15)],BRASS)
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            def face(v):
                pts=[]
                for r,z in ((10,None),(12.9,None),(11.7,BASE-5.4),(10.2,BASE-4.7)):
                    a=x+r*dx-v*dy
                    b=y+r*dy+v*dx
                    pts.append((a,b,skin(a,b)-.4 if z is None else z))
                return pts
            loft('boss gusset',[face(-1.25),face(1.25)],PLASTIC,G)

def strap(no,s,x,u,v):
    """Pressed Z bracket. A lower locating tongue bears on the molded foot."""
    z=BASE+.12
    k=PAD-2.2
    # Stations in the local bending plane, parameterized around both radii.
    t=99 if no in (2,4) else 104
    prof=[(74,z),(t,z),(t+2,z+.4),(t+4,z+2),(121,k-3.4),
          (123,k-.95),(126,k),(v+12,k),(v+12,PAD),(126,PAD),
          (122,PAD-1),(119,k-2.1),(t+2,z+3.8),(t+1,z+2.5),
          (t,z+2.2),(74,z+2.2)]
    def edge(a):
        return [(x+(u-x)*np.clip((y-t)/(126-t),0,1)+a,s*y,p) for y,p in prof]
    body=loft('pressed bracket',[edge(-11.75),edge(11.75)],BOLT,G,sharp=30)
    bore(x,s*86,z,3.55,5,body)
    bore(u,s*v,k+1,3.4,5,body)
    y=s*86
    # 91621-J0612. Its own marker belongs to the bracket, not the cap nut.
    bolt((x,y,z+2.3),6,'z',1,G,BOLT)
    loft('thread',[circle(x,y,r,w,14) for w,r in
         [(z-9.7,2.4),(z-9.2,2.95),(z+2.31,2.95)]],STEEL,G)
    if no<3:
        loft('captive stud',[circle(u,s*v,r,PAD+w,16) for w,r in
             [(-4.1,4.3),(-3.55,5.25),(-2.25,5.25),(-2.25,2.94),
              (9.,2.94),(9.64,2.3)]],STEEL,G)
    else:
        hollow('tapped collar',u,s*v,k,[(-6,3.13),(-6,5.3),(-5,6.5),
               (-.05,6.5),(-.05,3.13)],STEEL,12)

def pieces():
    for no,s,x,u,v in POSTS:
        with part(f'V-bank cover bracket No.{no}','Intake','estimated',46,
                  '1 bolt to intake manifold','7.5',(0,s*.35,1),'V-bank cover'):
            strap(no,s,x,u,v)

def hardware(x,y,rear):
    z=WELL+.12
    if not rear:
        bolt((x,y,z),6,'z',1,G,BOLT)
        loft('thread',[circle(x,y,r,z+d,16) for d,r in
             [(-22.,2.4),(-21.5,2.92),(.1,2.92)]],STEEL,G)
        return
    # Dished hex cap nut, open underneath to receive the captive stud.
    h=[circle(x,y,r,z+d,n=12) for r,d in
       [(3.22,6.15),(3.22,0),(7,0),(7,1.35)]]
    for d in (1.42,5.9):
        h.append([(x+a,y+b,z+d) for a,b,_ in
             circle(0,0,5.77,0,12)])
        for j in range(1,12,2):
            h[-1][j]=tuple(.5*(np.array(h[-1][j-1])+np.array(h[-1][(j+1)%12])))
    h.extend(circle(x,y,r,z+d,12) for d,r in
             [(6.24,4.82),(7.55,4.65),(8.68,3.95),(9.46,2.45),(9.83,.68)])
    loft('cap nut',h,BOLT,G,sharp=27)


# Silver cap, twin fluted strips and carrier. Keep discrete sections at
# the front roll, oil port and vertical return so the lip keeps its gauge.
FR=-352.
RE=210.
def central():
    from lc_detail import emblem,text as badge
    import bmesh
    def text(*args):
        # Weld the cap faces and outlines of the molded lettering.
        ob=badge(*args)
        bm=bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1.e-7)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        bm.to_mesh(ob.data)
        bm.free()
    def end(y):
        def c(x,d,a=1,inset=0):
            r=abs(y); corner=np.clip((r-82)/19,0,1)
            z=1183.-2.75*(r/100)**2-1.9*corner**2
            z-=inset*np.clip((83.-r)/4.,0.,1.)
            return (x,y*a,z+d)
        front=[c(FR,-36),c(FR+3,-7),c(FR+4,-4),c(FR+6,-2),
               c(FR+9,-.5),c(FR+13,0)]
        top=[c(x,0,1,d) for x,d in [(-318,0),(-313,1.35),(-305,1.7),
             (-223,1.7),(-83,1.7),(0,1.7),(171,1.7),(177,1.35),(182,0)]]
        back=[c(RE-12,0),c(RE-6,-1),c(RE-3,-2.7),
              c(RE-1,-6),c(RE,-23)]
        inner=[c(RE-3.4,-22.9),c(RE-4.4,-7),c(RE-8,-4.5),c(RE-13,-3.75),
               c(170,-5),c(-304,-5),c(FR+14,-3.75),
               c(FR+9,-4),c(FR+6.4,-8),c(FR+3.5,-36)]
        return front+top+back+inner
    loft('silver roll',[end(y) for y in
         (-101,-96,-88,-84,-81,-78,-68,-50,-28,0,28,50,68,78,81,84,88,96,101)],
         VCOVER,G,sharp=27)
    # A molded black apron follows the intake elbow on the right.
    p=[(-176,-283,1125,1091),(-154,-300,1128,1087),
       (-125,-319,1132,1097),(-104,-333,1142,1102),
       (-100,FR-1,1143,1114),(-66,FR-1,1146,1117),
       (-34,FR-1,1147,1118),(-11,FR-1,1147,1117),
       (22,FR-1,1147,1117),(46,FR-1,1147,1113),
       (52,FR-1,1147,1107),(61,FR-1,1147,1102),
       (100,FR-1,1143,1098),(144,FR,1133,1093),(181,FR+1,1128,1092)]
    def edge(y,x,z,b):
        return [(x+2,y,b),(x+.4,y,b+1.5),(x,y,z-1.5),(x+1.25,y,z),
                (x+4.6,y,z),(x+5.25,y,b+1),(x+4.25,y,b)]
    loft('carrier nose',[edge(*q) for q in p],COVER,G,sharp=27)
    from lc_lib import box
    box('ID plaque',(FR-2.8,21,1122.1),(FR+.45,93.5,1140.1),TINT,G,1.3)
    text('engine family','2UZ-FE',(FR-3.16,57.25,1131.2),14.2,
         ALU,G,'front',1.35,1.0,.02)
    text('V8','V8',(-26.,0,1182.6),59.,TINT,G,'top',4.7,1.16,.07)
    from lc_controls import label
    # Small closed digits avoid self-crossing the triangular counter of 4.
    digits=label('4700',(-75,0,1184.),22.,88.,BADGE,(0,1,0),(1,.08,0),G)
    bm=bmesh.new()
    bm.from_mesh(digits.data)
    ext=bmesh.ops.extrude_face_region(bm,geom=list(bm.faces))
    bmesh.ops.translate(bm,vec=(0.,0.,-.004),
         verts=[p for p in ext['geom'] if isinstance(p,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.to_mesh(digits.data)
    bm.free()
    emblem('oval',(-211.,0,1182.1),70.,CHROME,G,(0,1,0),(1,0,0),.046)

def nose(s,y):
    if s==1:return FR+1.
    return float(np.interp(y,[101,108,129,149,176,181,211,256,360],
                              [FR,-341,-318,-299,-280,-276,-262,-251,-237]))

def band(s):
    # Fluted shield. Both strips have their own real cut-outs.
    def z(y):return 1169.75-.135*(y-101)
    def rib(y,front,back,h,a,b,base):
        x=nose(s,y)
        q=z(y)
        front_r=[(x+1,-35),(x+3,-7.1),(x+4.6,-3),
                 (x+7.35,-.9),(x+11,0)] if front else [(a,-.55),(a+1,0)]
        back_r=[(RE-12,0),(RE-6,-.87),(RE-3,-3.2),
                 (RE-1.3,-6.1),(RE,-23.)] if back else [(b-1,0),(b,-.55)]
        form=front_r+back_r
        def at(k,w,o):
            # Offset along the roll at both ends of each pressed flute.
            u=k-o*np.clip((x+10.-k)/7.3,0,1) if front else k
            if back:u+=o*np.clip((k-RE+11)/8.,0,1)
            v=o*np.clip((w+8)/7.,0,1)
            return u,s*y,q+w+v
        return [at(k,w,h) for k,w in form]+[at(k,w,base) for k,w in form[::-1]]
    ys=np.linspace(101.1,181.,17)
    skin=loft('flute bed',[rib(y,True,True,0,0,0,-3.35) for y in ys],
              TINT,G,sharp=27)
    stations=[(x,v,no<3) for no,t,_,x,v in POSTS if t==s]
    for x,v,rear in stations:
        bore(x,s*v,1168.,HOLE,24,skin,n=32)
        # The fastener bears on the relatively flat floor below the ribs.
        rr=[(3.43,PAD+.12),(10.6,PAD+.12),(12.15,PAD+2.8),
            (12.41,0),(13.05,1),(13.05,2),(10.25,3),
            (9.9,WELL+.8),(8.4,WELL),(3.43,WELL),(3.43,PAD+.12)]
        walls=[]
        for r,k in rr:
            def ht(b):
                if k==0:return z(abs(b))-3.1
                if k==1:return z(abs(b))-.15
                if k==2:return z(abs(b))+.32
                if k==3:return z(abs(b))-1.3
                return k
            walls.append([(a,b,ht(b)) for a,b,_ in circle(x,s*v,r,0,32)])
        loft('recessed pad',walls,COVER,G,caps=False)
        hardware(x,s*v,rear)
    # 1999: photos of a 1999 US truck show short slots across each band, in two columns between the edge ribs.
    # The 2006 cover has long flutes. The number and the size of the slots are estimates
    if Y99:
        for ya,yb in ((113.2,139.6),(142.4,168.8)):
            x0=max(nose(s,ya),nose(s,yb))+24.
            for x in np.arange(x0,RE-24.,9.6):
                if any(abs(x+2.6-c)<17.5 for c,_,_ in stations):continue
                loft('louver',[[(x+a,s*y,z(y)+d) for a,d in ((0,-.32),(.9,3.7),(4.3,3.7),(5.2,-.32))]
                     for y in (ya,ya+1.2,yb-1.2,yb)],COVER,G,sharp=27)
    for m in (np.linspace(107,175,7)[[0,6]] if Y99 else np.linspace(107,175,7)):
        sections=[(None,None)]
        # Round back the end of each interrupted rib around the pocket.
        for x,v,rear in sorted(stations):
            dy=max(0.,abs(m-v)-4.5)
            if dy>13.45:continue
            dx=math.sqrt(13.45**2-dy**2)+.2
            sections[-1]=(sections[-1][0],x-dx)
            sections.append((x+dx,None))
        for a,b in sections:
            surf=[rib(m+d,a is None,b is None,4.8-dr,a,b,-.32)
                    for d,dr in [(-3.95,1.0),(-3.23,.11),(2.98,0),(3.95,.85)]]
            loft('flute',surf,COVER,G,sharp=27)


def cover():
    with part('V-bank cover','Engine','traced',36,'2 bolts, 2 cap nuts','7.5',(0,0,1)):
        central()
        for s in (1,-1):
            band(s)
            wing(s)


WING=[(181.2,1156.),(183.,1159.4),(187.,1160.1),(192.,1159.2),
      (207.,1154.1),(225.,1148.05),(246.,1141.2),(247.5,1140.2),
      (249.,1139.95),(250.3,1139.8),(260.,1136.55),(290.,1125.6),
      (328.,1111.1),(347.,1103.5),(352.,1100.9),(356.,1097.5),(359.,1092.6),
      (361.,1086.),(361.4,1082.5)]
def top(y):
    return np.interp(y,*zip(*WING))
def endx(y):
    return float(np.interp(y,[181,194,209,245,347,361.4],[RE,RE,184,182,180,177]))

def ledge():
    # Below the rolled U aperture a narrow landing follows the cap.
    # A shallow open mouth leaves room to lift the cover over the neck.
    t=np.linspace(math.pi,TAU,29)
    outline=[(OX-45.,360.),*((OX+45*math.cos(p),315.+45*math.sin(p))for p in t),
             (OX+45.,360.),(OX+19.75,360.)]
    outline.extend((OX+39.5*math.cos(p),322.+39.5*math.sin(p))
                   for p in np.linspace(math.pi/3,-4*math.pi/3,37))
    outline.append((OX-19.75,360.))
    from lc_lib import triangulate
    q,f=triangulate([outline],22.)
    n=len(q)
    edge=set()
    for face in f:
        for i,j in zip(face,face[1:]+face[:1]):
            if (j,i) in edge:edge.remove((j,i))
            else:edge.add((i,j))
    faces=list(f)+[tuple(i+n for i in p[::-1])for p in f]
    faces.extend((i,j,j+n,i+n)for i,j in sorted(edge))
    mesh('filler landing',[(x,y,z+(359.-y)*.075)for z in (1083.,1080.)for x,y in q],
         faces,VCOVER,G,sharp=31,recalc=True)

def wing(s):
    def side(x,y):
        if s<0:return -y
        q=np.clip((-195-x)/65.,0,1)
        t=np.clip((y-296.)/65.,0,1)
        return y-18.75*t*q*q*(3-2*q)
    def section(y,z):
        x=nose(s,y)
        a=endx(y)
        def at(dx,dz,dy=0):return (dx,side(dx,y)-dy*s,z+dz)
        k=np.clip((y-350)/11.4,0,1)
        # A squared-off lip at both ends, rolled down the outer edge.
        a1,a2,a3=(-253,-227,-203) if s>0 else (-189,-163,-139)
        w=3.55*(1-k)
        h=3.55*k
        return [at(x,-29),at(x+1.5,-9),at(x+3.2,-4.2),
            at(x+5.2,-1.9),at(x+8,-.55),at(x+12,0),
            at(a1,0),at(a2,0),at(a3,0),at(-58,0),at(47,0),at(a-10,0),at(a-2.4,-1),
            at(a,-4.5),at(a,-21),at(a-3.65,-21,h),at(a-3.65,-5.7,h),
            at(a-8.,-w,h),at(50,-w,h),at(-58,-w,h),at(a3,-w,h),at(a2,-w,h),at(a1,-w,h),
            at(x+13,-w,h),at(x+8,-w-.6,h),at(x+5,-w-4,h),at(x+3.55,-29,h)]
    sections=[section(*p) for p in WING]
    if s>0:
        # Drill the straight section without wrapping the pocket cutter over
        # either rolled end. Both cuts finish far from the service opening.
        loft('head shield',[q[:9]+q[20:] for q in sections],VCOVER,G,sharp=28)
        pane=loft('filler surround',[q[8:10]+q[19:21] for q in sections],
                  VCOVER,G,sharp=28)
        loft('head shield',[q[9:20] for q in sections],VCOVER,G,sharp=28)
    else:
        loft('head shield',sections,VCOVER,G,sharp=28)
    if s>0:
        # U-shaped oil cap recess continues out through the LH edge.
        lip=49.
        arc=[(OX+lip*math.cos(t),315+lip*math.sin(t))
              for t in np.linspace(math.pi,TAU,29)]
        path=[(OX-lip,370),*arc,(OX+lip,370)]
        cutter=loft('cutter',[[(a,b,z)for a,b in path]for z in (1020,1190)],TINT,G)
        drill(cutter,pane)
        bevel=[]
        for j,(a,b) in enumerate([(OX-lip,361),(OX-lip,355),(OX-lip,345),
                              (OX-lip,330),*arc,(OX+lip,330),
                              (OX+lip,345),(OX+lip,355),(OX+lip,361)]):
            u=(a-OX)/lip
            v=min(0.,(b-315.)/lip)
            def q(r,z):return (a+u*r,b+v*r,z)
            def land(r,z):return q(r,top(b+v*r)+z)
            bevel.append([land(.4,-2.55),land(4,.18),land(2.,.31),
                  land(-.4,.24),land(-2,-.3),land(-3.5,-1.45),
                  land(-4.5,-3.9),q(-4.5,1080.),q(-1.75,1080.),
                  land(-1.78,-4.3)])
        loft('filler reveal',bevel,VCOVER,G,sharp=31)
        ledge()
        edge=[(-349,984),(-334,976),(-299,965),(-280,954),(-253,944),(-227,939),(-203,938),(-194,938),
              (-171,938),(-167,938),(-163,938),(-161,938),(-128,938),(-123,938),(-119,938),(-98,938),(-89,941),(-84,948),(-76,1045),(-73,1066),
              (-67,1071),(-57,1076),(160,1076),(177,1077)]
    else:
        edge=[(-235,966),(-216,950),(-195,941),(-177,938),(133,938),
              (145,941),(156,953),(162,964),(175,1074)]
    walls=[]
    for x,b in edge:
        w=abs(side(x,361.4))
        if s>0:
            # Slight outward flare below the neck keeps the raised cap
            # grip clear through the cover's entire upward travel.
            w+=2.65*np.clip((21.-abs(x-OX))/4.,0.,1.)
        h=1082.8-(5.6*np.clip((24-abs(x-OX))/6,0,1)if s>0 else 0)
        d=(h-b)/150
        walls.append([(x,s*w,h),(x,s*(w+1.6*d),b+2.9),
            (x,s*(w+1.35*d),b+1.15),(x,s*(w-.8*d),b),
            (x,s*(w-2.4),b+.3),(x,s*(w-3.6),b+1.7),
            (x,s*(w-3.6),h)])
    loft('shield return',walls,VCOVER,G,sharp=28)
    # The pressed lips lie under both fluted bands.
    def lip(y,b,t,x,r):
        return [[(a,s*(y+u),p)for u,p in ((0,b),(0,t),(2,t),(2,b))] for a in (x,r)]
    loft('center to band',lip(99.6,1166.3,1176.15,FR+12,RE-8),COVER,G)
    loft('band to wing',lip(180.2,1155.,1159.,nose(s,181)+11,RE-7),COVER,G)
