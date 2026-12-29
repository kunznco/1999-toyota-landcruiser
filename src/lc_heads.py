"""2UZ-FE VVT-i head and valve-cover detail.

2006 RM0010U SMU003X plates 14 to 15, SMV003X, SMR003X figures for
both heads, bearing saddles, the two cover patterns and filler neck.
Uses the same staggered bank coordinates as the cams and piston bores.
Fastener patterns, gasket edges, waterways, decks and the ports are
estimated for orientation. Do not use this display as a torque sequence.
"""
import math
import numpy as np
from lc_engine import BK, CYL, OFF, Q, SIDE_, ALU, BOLT, G, bank, rr
from lc_ignition import axis, across, radial
from lc_lib import part, tube, loft, mesh, triangulate, cut, box
from lc_shields import circle, outline
from lc_mat import mat, BLACK, RUBBER, STEEL, DARK
from lc_controls import label
from lc_frame import turn

EDGE=mat('Head deck',(159,160,155),.74,.47)
DARKMETAL=mat('Phosphate finish',(60,60,58),.56,.5)
FIRE=mat('Cylinder sealing ring',(154,145,116),.64,.32)
FIBER=mat('Gasket layer',(75,79,78),.48,.51)
LETTER=mat('Gasket ID',(210,207,185),.28,.53)

def plate(s,name,cycles,lo,hi,m):
    # Plane in bank coordinates, with explicit walls on all apertures.
    xy,f=triangulate(cycles,11)
    n=len(xy)
    a=[BK(s,x,u,y) for u in (lo,hi) for x,y in xy]
    walls=set()
    for face in f:
        for i,j in zip(face,face[1:]+face[:1]):
            if (j,i) in walls:walls.remove((j,i))
            else:walls.add((i,j))
    faces=[r[::-1] for r in f]+[tuple(i+n for i in r) for r in f]
    faces.extend((i,j,j+n,i+n) for i,j in sorted(walls))
    mesh(name,a,faces,m,G,46,recalc=True)

def studs(s):
    xs=[CYL[0]-45-OFF[s],*[(l+r)*.5 for l,r in zip(CYL[:-1],CYL[1:])],CYL[-1]+43]
    return [(x,v) for x in xs for v in [-54,54]]

def gasket(s,x0,x1):
    L=SIDE_[s]
    with part(f'Cylinder head gasket {L}',G,'estimated',24,out=axis(s),move=f'Cylinder head {L}'):
        outline2=outline([(x0,-58),(x0+8,-75),(x1-12,-75),(x1-3,-65),
                (x1-1,-27),(x1+7,-22),(x1+7,4),(x1-1,6),(x1-1,63),
                (x1-13,75),(x0+7,75),(x0,56)],4,9)
        holes=[circle(x,0,47.65,n=52) for x in CYL]+[circle(x,v,6.5,n=15) for x,v in studs(s)]
        for x in CYL:
            for sign in (-1,1):
                for r in (-1,1):
                    holes.append(circle(x+r*21,sign*58,7,3.35,n=13))
        plate(s,'head gasket',[outline2,*holes],239.7,240.54,FIBER)
        for x in CYL:
            radial('compression bead',s,x,[(240.55,47.6),(240.55,49.9),
                  (240.76,49.9),(240.76,47.6)],FIRE,46,True)
        label(L,BK(s,x1-.7,240.85,-10),10,10,LETTER,(1,0,0),tuple(-across(s)*s),G)

def studxy(i,top):
    k=1 if i<2 else -1
    return ((12 if top else 23)*k,325 if top else 260)

def bores(s,x0,x1):
    # Radius and locations are conceptual. This leaves the head bolt
    # bores and gas passages open instead of displaying solid cylinders.
    for x,v in studs(s):
        cut(tube('bolt seat',[BK(s,x,u,v) for u in (236,253)],5.85,ALU,G,14))
    for x in CYL:
        for k in (-1,1):
            cut(tube('runner',[BK(s,x,289,66*k),BK(s,x,289,114*k)],19.2,ALU,G,20))
    # Four smaller secondary-air passages through the exhaust face.
    # Align with the small holes beside the manifold studs in the
    # 05/2005-on gaskets. Internal depth is illustrative.
    for i,x in enumerate(CYL):
        dx=-19 if i<2 else 19
        cut(tube('air opening',[BK(s,x+dx,317.5,v)for v in (79,98)],5.2,ALU,G,18))
    # Two tilted inlet and two exhaust seats in each chamber.
    # Match the actual animated valve axes used by lc_inner.
    from lc_inner import valve
    seats=[]
    for x in CYL:
        for side in (-17,17):
            for ex,r in ((False,16.6),(True,15.5)):
                a,b=valve(s,x+side+OFF[s],ex)
                d=(a-b)/np.linalg.norm(a-b)
                cut(turn('valve bore',b,d,[(-4,.1),(-4,r+.32),(2.25,r+.32),
                    (7.5,10.8),(14,10.5),(14,.1)],ALU,26))
                seats.append((b,d,r))
    for b,d,r in seats:
        turn('seat insert',b,d,[(2.3,r+.32),(2.3,r+.38),(7.3,11.25),
            (8,10.15),(4,12.1),(2.21,r+.32)],FIRE,26)
        turn('spring seat',b,d,[(42.5,6.32),(42.5,13.93),(45,13.93),(45,6.32)],STEEL,26)
        turn('guide seal',b,d,[(33.91,3.1),(33.91,7.3),(36,7.5),
              (38.5,6.2),(42.45,6.2),(46,5.7),(46,3.1)],RUBBER,20)
        turn('valve guide',b,d,[(13,3.37),(13,6),(32,6),(34,5),(34,3.37)],EDGE,14)
    for x in CYL:
        for k in (-1,1):
            u=289
            direction=across(s)*k
            end=24 if k==1 else 34
            turn('runner wall',BK(s,x,u,k*72),direction,[(0,18.6),(0,20.3),(18,24),
                   (end-4,26),(end,26),(end,18.6)],ALU,26)
            # Paired bowls on the inside and cast webs flanking the port.
            for j in (-1,1):
                start=BK(s,x+8*j,288,k*73)
                tube('bowl',[start,BK(s,x+13*j,278,54*k),BK(s,x+16*j,262,36*k)],
                      [11,12,12.4],ALU,G,16)
                tube('web',[BK(s,x+27*j,262,k*80),BK(s,x+26*j,302,k*84),
                      BK(s,x+23*j,326,k*84)],3.1,ALU,G,8)
            # Integral lower journal saddle. The upper half is on the
            # removable cap, with the central plug tube left unobstructed.
            v=k*30.9
            ring=[(349.7-13.95*math.sin(a),v+k*13.95*math.cos(a))
                     for a in np.linspace(0,math.pi,15)]
            ring.extend([(349.7,v-15*k),(314,v-15*k),(291,v-8*k),(286,v+13*k),
                 (303,v+22*k),(349.7,v+22*k)])
            support=bank('saddle',s,[(x-7,ring),(x+7,ring)],EDGE)
            stays=[support]
            for diff in (-10.8,20):
                stays.append(radial('seat',s,x,[(327,3.2),(327,5.2),(349.4,5.4),
                                      (349.4,3.2)],ALU,16,True,v+k*diff))
            cut(tube('bearing relief',[BK(s,x+dx,349.7,v) for dx in (-8.3,8.3)],
                     13.98,ALU,G,42),stays[1:])
            # Clearance for the buckets both sides of each saddle.
            for q in (-17,17):
                top,b=valve(s,x+OFF[s]+q,k>0)
                d=(top-b)/np.linalg.norm(top-b)
                cut(tube('tappet bore',[b+d*42,b+d*119],15.72,ALU,G,36),stays)
                guide=turn('bucket guide',b,d,[(52,15.69),(52,16.63),(80,16.63),
                     (83,16.15),(83,15.69)],ALU,36)
                if s==1 and x==CYL[0] and q==-17:
                    cut(box('front face',(-235,120,771),(-230.82,410,1080),ALU,G),[guide])

    for x,v in studs(s):
        radial('boss',s,x,[(249.7,5.9),(249.7,13.6),(261,12.5),
            (302,11.8),(304,11.8),(304,5.9)],ALU,20,True,v)
        tube('web',[BK(s,x,268,v),BK(s,x,270,v*1.54)],5.5,ALU,G,9)
    for k in (-1,1):
        # Valve sensor and external oil control valve pads on the inner face.
        from lc_vvti import OCV,VTS,DV
        if k<0:
            for main,q,r,delta in ((True,OCV[s],8.6,-20),(False,VTS[s],6.6,17)):
                turn('port flange',q,DV[s],[(-12,r),(-12,r+5),(-2,r+9),
                     (-.28,r+9),(-.28,r)],ALU,24)
                turn('ear',q+[delta,0,0],DV[s],[(-8,3),(-8,9),(0,8),(0,3)],ALU,17)
                cut(turn('sender well',q,DV[s],[(-51,.1),(-51,r),(2,r),(2,.1)],ALU,20))
        # Manifold studs and flanges. The exhaust studs follow the
        # asymmetric bolt positions in the exhaust gasket.
        for i,x in enumerate(CYL):
            for h in (325,260):
                if k<0:continue
                dx,u=studxy(i,h>300)
                pos=BK(s,x+dx,u,94)
                turn('exhaust boss',pos,across(s),[(-9,4.8),(-9,12),(2,11),(2,4.8)],ALU,18)
                turn('stud',pos,across(s),[(-7,.1),(-7,4.95),(32,4.95),(34,4),(34,.1)],DARKMETAL,16)
            for j in [-1,1]:
                # Leave the machined gasket land proud of the ribs.
                v=91.55 if k>0 else -93.5
                a=BK(s,x+j*29,257,v)
                b=BK(s,x+j*32,303,v if k>0 else -94)
                tube('web',[a,b,BK(s,x+j*33,335,v)],4,ALU,G,10)
    for v in (-86,86):
        tube('cast rib',[BK(s,x0+8,330,v),BK(s,x1-8,330,v)],5,ALU,G,9)
    for x0_ in (x0+26,x1-30):
        for v in (-74,74):
            radial('return',s,x0_,[(250,5),(250,8),(267,7),(272,6),(272,5)],DARKMETAL,14,True,v)

def bolts(s):
    L=SIDE_[s]
    with part(f'Cylinder head bolt set {L}',G,'estimated',30,out=axis(s),
              move=f'Camshaft, intake {L}; Camshaft, exhaust {L}; Camshaft bearing caps {L}'):
        for x,v in studs(s):
            radial('shank',s,x,[(241,4.8),(306,5),(307,5)],DARKMETAL,14,False,v)
            radial('plate washer',s,x,[(304.1,5.5),(304.1,11.6),(306.7,11.6),
                   (306.7,5.5)],STEEL,22,True,v)
            radial('bolt',s,x,[(306.7,.1),(306.7,10.7),(308.8,10.7),(309,9),
                   (317,8.55),(317.3,7.8),(317.3,.1)],DARKMETAL,12,False,v)

def cover_pos(x0,x1):
    # Four per edge and one through the front. See the SMR003X
    # illustrations either side of the LH oil filler housing.
    x=[CYL[0]-33,CYL[1]+21,CYL[2]+8,CYL[3]+22]
    return [(u,v,355.1) for u in x for v in (-99,99)]+[(x0+17,5,428)]

def cover_trim(s,x0,x1):
    # Fine cast stiffeners and the perimeter sealing lip.
    for v in (-62,62):
        tube('reinforcement',[BK(s,x,427.6,v) for x in (x0+36,x1-27)],2,ALU,G,9)
        tube('cover flange',[BK(s,x,356,v*1.46) for x in (x0+18,x1-19)],
             4.6,ALU,G,10)
    for x in [CYL[0]-14,CYL[0]+44,CYL[1]+52,CYL[2]+53,CYL[3]+30]:
        for k in (-1,1):
            tube('cast rib',[BK(s,x,361,k*89),BK(s,x,366,k*92),BK(s,x,403,k*91),
                BK(s,x,418,k*84),BK(s,x,426,k*73)],2.2,ALU,G,8)
    for x,v,h in cover_pos(x0,x1):
        r=8.5 if v==5 else 11
        radial('tab',s,x,[(h-3,3.75),(h-3,r),(h+3,r),(h+4,r-.85),(h+4,3.75)],ALU,18,True,v)
    # Cast ribs by the raised channels and coil anchor pads. Keep the
    # flanges and the nine short bolt bosses exposed from the top.
    for x in CYL:
        for v in [-27,27]:
            if s==1 and v<0 and x==CYL[0]:continue
            tube('web',[BK(s,x,427,v*.56),BK(s,x,430,v),BK(s,x,429,v*2.25)],2,ALU,G,8)
        tube('coil rib',[BK(s,x-25,431,17),BK(s,x-31,429,30),
            BK(s,x-31,428,61)],2,ALU,G,8)
    for v in [-34,37]:
        xx=CYL[0]+100 if s==1 and v<0 else x0+30
        bank('ledge',s,[(x,rr(426,432,min(v,v*1.62),max(v,v*1.62),2))
            for x in (xx,x1-25)],ALU)
    for x,v,h in cover_pos(x0,x1)[:-1]:
        tube('gusset',[BK(s,x,355,v),BK(s,x,357,v*.89),BK(s,x,393,v*.91)],5.1,ALU,G,10)
    # Full-length plug guides. Concentric boot and seal are separate.
    for x in CYL:
        radial('tower',s,x,[(375,13.7),(375,16.4),(412,17),(420,17),(420,13.7)],ALU,22,True)
    if s==1:
        a,d=filler_axes()
        # The housing axis is steeper than the bank axis. The underside
        # of the cast landing follows the sloped wall. The face carrying
        # the gasket must clear the high edge of that wall and the web.
        cut(tube('filler bore',[a+d*u for u in (-26,25)],16.35,ALU,G,36))
        n=axis(s)
        h=FILL_LEVEL
        filler_flange('oil filler pad',a,d,
            lambda v:(2.-v*np.dot(n,[0,d[2],-d[1]]))/np.dot(n,d),
            h,16.5,ALU,0.,False)
        for k in (-1,1):
            p=a+[k*FILL_STUD,0,0]
            turn('stud',p,d,[(h-3,.1),(h-3,3.),(h+19.25,3.),
                 (h+19.95,2.36),(h+19.95,.1)],STEEL,16)

# US 1104 plate 113628F and RM000000SMR003X step 19(f).
# Estimated local coordinates. The twin studs stay in the head cover.
FILL_LEVEL=18.5
FILL_STUD=30.7

def filler_axes():
    d=np.array([0,.38,.925])
    return BK(1,CYL[0]+53,425,-40),d/np.linalg.norm(d)

def filler_flange(name,a,d,lo,hi,r,finish,inset=0.,holes=True):
    # 12196-50010 has two pierced tabs. Form the same lands on both castings.
    from lc_lib import offset
    def arc(x,r,b,e,n):
        return [(x+r*math.cos(t),r*math.sin(t)) for t in np.linspace(b,e,n)]
    u=FILL_STUD
    t=1.044
    rim=(arc(u,8.05,-t,t,13)+arc(0,24.8,t,math.pi-t,15)
        +arc(-u,8.05,math.pi-t,math.pi+t,13)+arc(0,24.8,math.pi+t,2*math.pi-t,15))
    curves=[offset(rim,inset),circle(0,0,r,n=36)]
    if holes:curves.extend(circle(x,0,3.58,n=20)for x in (-u,u))
    xy,f=triangulate(curves,14)
    n=len(xy)
    t=np.array([0,d[2],-d[1]])
    pts=[a+[x,0,0]+t*y+d*(w(y) if callable(w)else w) for w in (lo,hi) for x,y in xy]
    edges=set()
    for face in f:
        for i,j in zip(face,face[1:]+face[:1]):
            if (j,i) in edges:edges.remove((j,i))
            else:edges.add((i,j))
    faces=[p[::-1]for p in f]+[tuple(i+n for i in p)for p in f]
    faces.extend((i,j,j+n,i+n)for i,j in sorted(edges))
    mesh(name,pts,faces,finish,G,40,recalc=True)

def cover_parts(s,x0,x1):
    L=SIDE_[s]
    with part(f'Cylinder head cover gasket {L}',G,'estimated',25,out=axis(s),move=f'Cylinder head cover {L}'):
        # Arched front seal runs above both cam snouts.
        for v in (-88,88):
            tube('gasket run',[BK(s,x0-1,351.8,v),BK(s,x1-6,351.8,v)],2.24,RUBBER,G,10)
        tube('rear seal',[BK(s,x1-6,351.8,a) for a in (-88,88)],2.24,RUBBER,G,10)
        path=[(351.8,-88),(351.8,-74)]
        for v,r in ((-30.9,40.52),(30.9,18.48)):
            path.extend((351.8+math.sin(a)*r,v-math.cos(a)*r)for a in np.linspace(0,math.pi,20))
        path.append((351.8,88))
        tube('front seal',[BK(s,x0-1,u,v) for u,v in path],2.24,RUBBER,G,10)
    with part(f'Cylinder head cover fasteners {L}',G,'estimated',25,out=axis(s),
              move=f'Ignition coils {L}; V-bank cover'):
        for x,v,h in cover_pos(x0,x1):
            radial('seal',s,x,[(h+4.2,3.45),(h+4.2,8.8),(h+6,8.8),
                    (h+6,3.45)],RUBBER,18,True,v)
            radial('washer',s,x,[(h+6.05,3.2),(h+6.05,9),(h+7.4,9),
                    (h+7.4,3.2)],STEEL,18,True,v)
            radial('shank',s,x,[(h-5,3),(h+8,3)],STEEL,12,False,v)
            radial('bolt',s,x,[(h+7.5,.1),(h+7.5,6.7),(h+13,6.7),
                    (h+13.7,5.8),(h+13.7,.1)],BOLT,6,False,v)

def filler():
    a,d=filler_axes()
    h=FILL_LEVEL
    with part('Oil filler housing gasket',G,'estimated',38,out=d,move='Oil filler cap housing'):
        filler_flange('filler seal',a,d,h+.18,h+1.68,17.55,RUBBER,.7)
        turn('seal bead',a,d,[(h+.08,18.45),(h+.08,20.),(h+1.79,20.),
             (h+1.79,18.45)],RUBBER,36)
    with part('Oil filler cap housing',G,'estimated',32,out=d,move='Oil filler cap; V-bank cover'):
        filler_flange('neck flange',a,d,h+1.88,h+9.75,16.,ALU,.27)
        turn('neck',a,d,[(h+9.55,16),(h+9.55,21.73),(h+12.5,21.76),(90,21.9),
             (118,23),(122,27),(129,27),(129,22),(126,19),(126,16)],ALU,36)
        for sign in [-1,1]:
            p=a+[FILL_STUD*sign,0,0]
            turn('nut',p,d,[(h+10.7,3.78),(h+10.7,5.79),(h+16.3,5.79),
                (h+16.3,3.78)],BOLT,6)
            turn('nut seat',p,d,[(h+9.85,3.25),(h+9.85,7.22),(h+10.75,7.22),
                (h+10.75,3.25)],BOLT,20)
            for side in (-1,1):
                tube('rib',[a+d*(h+8.7)+[21.6*sign,side*7.2,-side*3.1],
                     a+d*(h+19.3)+[19.75*sign,side*7.55,-side*3.22]],
                     1.31,ALU,G,8)
    with part('Oil filler cap',G,'estimated',32,out=d):
        turn('cap',a,d,[(118,.1),(118,15.8),(130,15.8),(130,31.7),
            (134,34),(140,33),(144,30),(145,.1)],BLACK,36)
        turn('gasket',a,d,[(129.1,18),(129.1,26.5),(130,26.5),(130,18)],RUBBER,28)
        # RM000000PX6002X step 2. Handle and grade follow the US 12180-50031
        # reference cap. Installed clocking is illustrative.
        right=np.array([0,d[2],-d[1]])
        up=np.array([1,0,0])
        def point(u,v,h):return a+right*u+up*v+d*h
        def row(w,b,h):
            return [point(u,v,h) for u,v in rr(-w,w,-b,b,min(3.8,b-1))]
        loft('grip',[row(30.5,8.14,143.55),row(30.5,7.95,145.65),
              row(29.65,7.35,154.4),row(29.25,7.15,155.85),
              row(28.55,6.48,156.6),row(27.4,5.55,157.)],BLACK,G,sharp=29)
        label('ENGINE OIL',point(-5.66,0,157.2),4.45,34.8,DARK,right,up,G)
        label('SAE 5W-30',point(0,-15.2,145.17),3.92,32.4,LETTER,right,up,G)
        def line(points):
            tube('oil symbol',[point(16+u*.53,(v-16)*.71,157.2) for u,v in points],
                 .43,DARK,G,6)
        line([(-7,18),(-7,13),(4,13),(8,16),(13,16.8),(7,18.1),(-7,18)])
        line([(-4,20.4),(0,20.4)])
        line([(-2,20.4),(-2,18.)])
        line([(-7,17.8),(-10,18.3),(-10,16.1),(-7,14)])
        line([(13.4,15.1),(13.4,13.5)])
        # Oil classification mark on the cap. Follow current owner guidance
        # when selecting oil, independent of any replacement cap markings.
        turn('quality ring',point(0,17.65,145.12),d,
             [(-1.05,6.35),(-1.05,8.),(0.,8.),(0.,6.35)],LETTER,38)
        for j,(word,width) in enumerate([('FOR',6),('GASOLINE',11),('ENGINES',9.8)]):
            label(word,point(0,20.-2.5*j,145.15),1.81,width,LETTER,right,up,G)
        for j,c in enumerate('ENERGY CONSERVING'):
            t=(j-8)*.091
            if c!=' ':label(c,point(24*math.sin(t),-24*math.cos(t),144.82),2.68,1.84,LETTER,
                math.cos(t)*right+math.sin(t)*up,math.cos(t)*up-math.sin(t)*right,G)

        for r in np.linspace(0,2*math.pi,26,endpoint=False):
            p=a+np.array([math.cos(r),d[2]*math.sin(r),-d[1]*math.sin(r)])*33
            tube('edge',[p+d*133,p+d*139],1.28,DARK,G,6)
