"""2006 model year U.S. headlamps and fog lamps.

Envelope follows the front and side drawings. Reflectors, prism fields,
seals, twist locks, aim screws and connector takeoffs are estimates based
on photos. OM60B63U pp. 334-335 identifies the bulb types and sockets.
The wiring index identifies F1-F4, H1-H4 and EH1.
"""
import math
import numpy as np
from lc_panels import FRW, FBF
from lc_lib import part, tube, loft, box, lathe_x, lathe_v, bolt, mesh, triangulate, fillet, curve
import lc_engine_plugs as connectors
from lc_frame import turn
from lc_mat import mat, LENS, CHROME, BLACK, STEEL, RUBBER, DARK, REFL, SATIN, AMBER, BRASS
from lc_controls import label
from lc_year import Y99

G='Lights'
TAU=2*math.pi
METAL=mat('Faceted aluminum',(188,195,203),.87,.21)
SHADE=mat('Beam shield',(121,130,139),.85,.28)
ORANGE=mat('Corner reflex',(190,68,9),.24,.31)
SEAL=mat('Bulb seal',(113,58,33),0,.65)
QUARTZ=mat('Lamp envelope',(182,199,201),.28,.19,0,.56)
SHOE=mat('Socket shell',(49,49,45),0,.55)
# x is the rear mounting plane. y, z are bulb center.
MOUNT={'high':(-614,546,957),'low':(-591,680,965),
       'corner':(-552,781,948),'fog':(-713,729,645)}
BULB={'high':'High beam bulb (9005)','low':'Low beam bulb (9006)',
      'corner':'Turn and parking bulb (1157NA)','fog':'Fog lamp bulb (9006)'}
LA={'high':('H1','H3'),'low':('H2','H4'),'corner':('F3','F4'),'fog':('F1','F2')}
# The rear of the late U.S. lamp has two recessed headlight circles
# and a smaller angled turn socket. 81170-60B11 rear photo, 81175 and
# 81515B in the U.S. 325W catalog. The rear molding is approximate.
CASE=mat('Lamp case',(48,48,47),.07,.46)
X,Y,Z=np.eye(3)
D=np.array([.80,-.60,0.])
U=np.array([.60,.80,0.])
def apron(rows,m,g):
    # BRM080E RE-12 and RE-13. Keep the cylindrical lamp access
    # opening and stamped shelf slots clear of the harness. These
    # outlines follow the panel illustration, without cut dimensions.
    a=np.asarray(rows,float)
    n,k=a.shape[:2]
    stop=6
    raw=a[:stop,0,0]
    shift=np.maximum(0,-482-raw)
    a[:stop,6,0]=raw+.25*shift
    a[:stop,7,0]=raw+.53*shift
    a[:stop,8,0]=raw+.61*shift
    loops={}
    for col,axes,voids in (
      (3,(0,1),[(-529,594,16,13),(-556,646,18,10),(-551,689,19,9)]),
      (5,(0,2),[(-509,992,24,24)])):
        edge=np.vstack([a[:stop+1,col],a[stop::-1,col+1]])
        uv=edge[:,axes]
        holes=[]
        for x,y,rx,ry in voids:
            t=np.arange(32)*TAU/32
            holes.append(np.c_[x+rx*np.cos(t),y+ry*np.sin(t)])
        q,f=triangulate([uv,*holes],11)
        def surface(q):
            x,b=q.T
            if col==3:return np.c_[x,b,np.full(len(q),a[0,3,2])]
            # Interpolate between the shelf return and the upper lip.
            h=np.interp(x,a[:stop+1,6,0],a[:stop+1,6,2])
            w=np.interp(x,a[:stop+1,6,0],a[:stop+1,6,1])
            y0,z0=a[0,5,1:]
            return np.c_[x,y0+(w-y0)*(b-z0)/(h-z0),b]
        mesh('pierced apron',surface(q),f,m,g,31,True,True)
        for (x,y,_,_),hole in zip(voids,holes):
            c=np.array([x,y])
            rings=[surface(c+(hole-c)*s)+(-Y if col==5 else Z)*h
                 for s,h in ((1.17,0),(1.11,.65),(1.07,1),(1.,1),(1.,-.9))]
            loft('rolled edge',rings,m,g,mirror=True,caps=False)
        loops[col]=stop
    faces=[(i,i+1,i+1+k,i+k) for i in range((n-1)*k)
            if i%k<k-1 and i//k>=loops.get(i%k,0)]
    # Retain the separately pierced wheel-speed lead on the rear wall.
    import lc_abs_leads
    lc_abs_leads.panel('ap',a.reshape((-1,3)),faces,m,g,35,False)

def side_return(m,g):
    # Approximate the large lamp opening and lower sill in
    # BRM080E RE-4, RE-8. Both elbows and the loom enter from behind.
    from lc_frame import rrect
    def section(x,y,lo,hi):
        return [(a,y,b) for a,b in rrect(x-5,x+5,lo,hi,1.8,3)]
    loft('side return',[section(x,y,lo,hi) for x,y,lo,hi in (
          (-583,446,700,984),(-583,468,700,984),(-583,477,700,975),
          (-583,482,700,911),(-583,487,700,889),(-583,501,700,875),
          (-583,526,700,865),(-583,540,708,865),(-583,559,745,862),
          (-579,581,774,857),(-574,618,774,849),(-564,656,777,841),
          (-560,686,788,839),(-558,714,796,839),(-557,726,826,839))],m,g,mirror=True)
    loft('tie flange',[section(x,y,lo,hi) for x,y,lo,hi in (
          (-594,454,1019,1035),(-579,476,1021,1036),(-568,507,1020,1031),
          (-562,579,1020,1031),(-548,644,1021,1030),(-542,694,1020,1029),
          (-538,735,1017,1029))],m,g,mirror=True)
    # Straight outer upright behind the turn socket.
    loft('side flange',[[(x,y,z) for x,y in rrect(x0-4,x0+4,722,737,1.6,3)]
          for x0,z in ((-558,836),(-562,900),(-564,967),(-559,1013),(-538,1022))],m,g,mirror=True)

def frame(kind):
    return (U,Z,D) if kind=='corner' else (Y,Z,X)
def section(kind,r,a=0,n=48):
    u,v,d=frame(kind)
    t=(np.arange(n)*TAU/n)[:,None]
    return MOUNT[kind]+a*d+r*(np.cos(t)*u+np.sin(t)*v)
def collar(kind,name,prof,m,n=40):
    return loft(name,[section(kind,r,k,n) for r,k in prof],m,G,mirror=True,caps=False)
def mould(points):
    y,z=points.T
    a=np.interp(y,[465,550,678,740,793,838],[-642,-629,-607,-583,-551,-507])
    return np.c_[a+.21*(z-958),points]
def rear(rim):
    # Roll the perimeter into the three separate service openings.
    edge=np.array([(481,869),(541,868),(689,868),(762,869),
                   (789,877),(803,900),(813,934),(816,968),
                   (812,1015),(796,1032),(765,1037),(542,1042),
                   (517,1033),(506,1012),(480,881)],float)
    edge=fillet(edge,10,7)
    def measure(a):return np.r_[0,np.linalg.norm(np.diff(np.vstack((a,a[:1])),axis=0),axis=1).cumsum()]
    arc=measure(rim);back=measure(edge)
    pos=arc[:-1]*back[-1]/arc[-1]
    contour=np.stack([np.interp(pos,back,np.r_[v,v[0]]) for v in edge.T],1)
    boundary=mould(contour)
    # Keep the aft end of the wraparound clear of the outer fender.
    side=np.clip((rim[:,1]-817)/44,0,1)
    boundary[:,0]+=side*np.maximum(0,rim[:,0]+12-boundary[:,0])
    mesh('Headlamp wall',np.vstack((rim,boundary)),
         [(i,(i+1)%len(rim),len(rim)+(i+1)%len(rim),len(rim)+i)
          for i in range(len(rim))],CASE,G,27,True,True)
    loops=[contour]
    for kind in ('high','low','corner'):
        corner=kind=='corner'
        radius=28 if corner else 46
        ring=section(kind,radius)
        loops.append(ring[:,1:])
        q=mould(ring[:,1:])
        shoulder=[(27,-7),(25,-5),(23,-4)] if corner else [
             (44,-10),(43,-5),(42,-4),(40,-4),(39,-6),(39,-10),
             (36,-10),(35,-8),(35,-4),(34,-2),(29,-2),(28,-6),(24,-6)]
        loft('Headlamp recess',[q]+[section(kind,r,k) for r,k in shoulder],
             CASE,G,caps=False,mirror=True)
        if not corner:
            collar(kind,'Headlamp molding ring',[(34,-2),(35,-2),(36,-1),
                   (36,.4),(35,.7),(34,.3),(34,-2)],BLACK)
    # The rear reflector skin ends at the rolled shoulders. There is
    # no mesh across a bulb or its seal.
    P,F=triangulate(loops,13)
    V=mould(P)
    # Carry the shaped wall into the perimeter of the back plate.
    # triangulate orders the main contour counter-clockwise.
    if np.linalg.norm(P[0]-contour[0])<.01:V[:len(rim)]=boundary
    else:V[:len(rim)]=boundary[::-1]
    mesh('Headlamp housing',V,F,CASE,G,40,True,True)
    for y,z in ((577,902),(606,897),(638,900),(735,904)):
        a=mould(np.array([[y,z]]))[0]
        tube('Headlamp support',[a,a+[2,0,2],a+[3,0,15]],1.15,BLACK,G,6,True)

def turn_socket():
    # One bayonet 1157NA bulb supplies both intensities. The socket
    # and its three-contact F3/F4 plug are separate from the glass.
    p=np.array(MOUNT['corner'])
    collar('corner','Headlamp collar',[(16,-10),(23,-10),(24,-3),(23,1.5),
                                  (16,1.5),(16,-10)],BLACK)
    with part(BULB['corner'],'Lights','estimated',24,'bayonet','',tuple(D)):
        collar('corner','amber bulb',[(.1,-44),(5,-43),(9.7,-39),
             (12,-34),(12.4,-29),(11.7,-24),(8,-17),(7.6,-15),(.1,-15)],AMBER)
        collar('corner','bayonet',[(.1,-17),(7.7,-17),(7.7,-2),(.1,-2)],TIN)
        for a in (-1,1):
            c=p+a*2.7*U
            tube('contact',[c-D*2.4,c-D*.7],1.9,BRASS,G,8,True)
    with part('Front turn signal socket','Lights','estimated',24,'twist lock','',tuple(D)):
        collar('corner','bayonet socket',[(8.1,-15.5),(12,-15.5),
            (13,-5),(15,1.2),(20,2),(20,5),(13,7),(12,14),(.1,14),(.1,-.6),(8.1,-.6),(8.1,-15.5)],SHOE)
        collar('corner','seal',[(13,1.5),(19,1.5),(19,2.8),(13,2.8),(13,1.5)],SEAL)
        for a in (-1,1):
            t=p+U*a*12
            tube('tab',[t-D*8,t+D*2],2.4,SHOE,G,8,True,(1,1.7))
        loft('receptacle',[[p+D*t+U*u+Z*v for u,v in
             ((-10,-7),(10,-7),(10,5),(7,8),(-7,8),(-10,5))]
             for t in (10,23)],SHOE,G,mirror=True)
    # The angled recess clears the amber bulb. Prisms and side reflex
    # are outside this reflector, under the clear wraparound lens.
    t=(np.arange(44)*TAU/44)[:,None]
    loft('Turn signal field',[p-D*a+U*y*np.cos(t)+Z*z*np.sin(t)
          for a,y,z in ((10,13,13),(12,17,17),(21,26,38),
             (28,31,53),(31,34,67))],METAL,G,caps=False,mirror=True)

def lead_position(kind,s):
    x,y,z=MOUNT[kind]
    if kind=='corner':return x+42.4,s*(y-31.8),z
    return x+27,s*y,z-60
def socket(kind):
    """An independently picked lamp and its base. The harness plug
    remains with the vehicle when the lamp is removed in the model."""
    p=np.array(MOUNT[kind],float)
    x,y,z=p
    if kind!='fog':
        name='Headlamp'
        lathe_x(name+' collar',p,[(14,-10),(25,-10),(26,0),(23,2),(14,2),
                        (14,-10)],BLACK,G,28,True)
        for a in np.arange(3)*TAU/3:
            b=p+[1,24*math.cos(a),24*math.sin(a)]
            tube(name+' lock slot',[b,b+[3,0,0]],3.1,SHOE,G,9,True)
    with part(BULB[kind],'Lights','estimated',24,'bulb in twist base','',(1,0,-.1)):
        lathe_x('glass',p,[(.1,-45),(3.5,-44),(5.7,-41),(5.7,-10),
                (8,-8),(8,0),(.1,0)],QUARTZ,G,20,True)
        lathe_x('metal stem',p,[(.1,-14),(6.9,-14),(7.5,-8),(10,-4),(10,3),
                (.1,3)],STEEL,G,18,True)
        for a in (-1,1):
            q=p+[0,2.5*a,0]
            tube('filament lead',[q+[-12,0,0],q+[-30,0,0],q+[-34,-1.6*a,1.2]],.66,STEEL,G,5,True)
        tube('filament',[p+[-34,-1.2,1.2],p+[-34,1.2,1.2]],.73,BRASS,G,6,True)
        if kind!='high':
            lathe_x('opaque tip',p,[(.1,-45.7),(3.9,-44.8),(5.92,-41),
                    (5.92,-37.8),(5.4,-37.8)],SHADE,G,18,True)
        lathe_x('seal',p,[(10,.5),(14,.5),(14,3.2),(10,3.2),(10,.5)],SEAL,G,20,True)
        lathe_x('socket',p,[(.1,3),(17.6,3),(18,7),(13.8,9),(13.8,14),
                    (11,17),(.1,17)],SHOE,G,20,True)
        box('elbow',(x+11,y-11,z-16),(x+36,y+11,z+11),SHOE,G,4,True)
        box('base',(x+17,y-11,z-35),(x+36,y+11,z-7),BLACK,G,2.4,True)
        box('key',(x+34,y-4,z-29),(x+39,y+4,z-15),SHOE,G,1.4,True)
        for a in (-1,1):
            box('terminal',(x+24,y+a*4.5-1.25,z-40),(x+25,y+a*4.5+1.25,z-32),
                BRASS,G,.2,True)
        for a in np.arange(3)*TAU/3:
            b=p+[3.3,17*math.cos(a),17*math.sin(a)]
            tube('twist ear',[b,b+[3.5,0,0]],3.5,SHOE,G,9,True)

TIN=STEEL
def reflector(kind):
    """Fluted multi-surface reflector. Its rim sweeps up with the lens,
    while the focus is on the longitudinal bulb axis."""
    x,y,z=MOUNT[kind]
    wide=kind=='low'
    sy,sz= (72,76) if wide else (53,66)
    cy=cz=0
    if Y99: sy,sz,cy,cz=(60,92,-18,0) if wide else (53,94,1,3)      # 1999: two cells with square corners that meet behind one rectangular lens, the low beam cell wider. cy and cz move the rim of a cell, not its bulb. Estimated from Toyota's press photo and the 1999 brochure
    ns=96
    rings=[]
    for r in [.18,.20,.26,.35,.45,.55,.65,.75,.85,.94,.986,1]:
        ring=[]
        for j,t in enumerate(np.arange(ns)*(TAU/ns)):
            a,b=math.cos(t),math.sin(t)
            k=2+((7. if Y99 else .32 if wide else 3.1)*r*r)
            k=(abs(a)**k+abs(b)**k)**(-1/k)
            v=sz*b*r*k+cz*r;u=sy*a*r*k+(v-cz*r)*(.105 if not wide and not Y99 else 0)+cy*r
            d=67 if wide else 66
            # Flutes change the optical normals on the outer wall.
            ripple=(1.18 if j%4==2 else (.5 if j%2 else 0))*r
            p=x-9-d*r*r+((.22 if wide else .14)*u+.36*v+.00095*v*v)*r+ripple
            ring.append((p,y+u,z+v))
        rings.append(ring)
    edge=np.asarray(rings[-1])
    q=(edge-[x,y,z])*[0,1,1]
    rings.extend([edge+[-1,0,0]+q*.021,edge+[.5,0,0]+q*.045,
                  edge+[5,0,0]+q*.054,edge+[26,0,0]+q*.047])
    name='Low beam' if wide else 'High beam'
    loft(name+' reflector',rings,REFL,G,caps=False,mirror=True,sharp=3.1)
    lathe_x(name+' shield ring',(x,y,z),[(15,-15),(17,-16),(20,-13),(20,-7),
            (15,-7),(15,-15)],METAL,G,24,True)
    if wide:
        lathe_x(name+' shield',(x,y,z),[(.1,-57),(8.5,-54.5),(11.3,-49),
                    (11.9,-44.5),(11.3,-44.5),(9.9,-49),(7.5,-53),(.1,-56)],SHADE,G,22,True)
        tube(name+' arm',[(x-47,y+10,z),(x-44,y+24,z),(x-30,y+43,z)],
             2.7,METAL,G,8,True, (.56,1.4))
    socket(kind)

def corner(sd,outline):
    # Faceted clear corner with an amber side reflex and a separate amber
    # turn/parking bulb. Follow the curved fender footprint.
    v=np.linspace(0,1,16)
    z=886+v*158
    edges=np.array(FRW(sd))
    ys=np.interp(z,edges[::-1,2],edges[::-1,1])
    # The two rails span the angled corner. Work in patch parameters.
    a=FRW.inv([((785 if Y99 else 798)-3*u,z1) for z1,u in zip(z,v)],(1,2),(0,FRW.uk[10]))
    b=FRW.inv([(y1-6,z1) for y1,z1 in zip(ys,z)],(1,2),(FRW.uk[6],FRW.uk[15]))
    def wave(u,offset):
        q=a+(b-a)*u
        return FRW(q)+FRW.normal(q)*offset
    R=[wave(u,-14 if j%2 else -22) for j,u in enumerate(np.linspace(.01,.79,17))]
    loft('Turn signal prism',R,LENS,G,closed=False,caps=False,mirror=True,sharp=12)
    for p in np.stack(R,1)[1:-1]:
        tube('Turn signal return',p+[3,0,0],.72,METAL,G,6,True)
    R=[wave(u,-9.5 if j%2 else -13)[2:-1] for j,u in enumerate(np.linspace(.81,.992,9))]
    loft('Turn signal amber reflex',R,AMBER,G,closed=False,caps=False,mirror=True,sharp=9)
    for p in np.stack(R,1)[1:-1]:
        tube('Turn signal reflector',p,.86,ORANGE,G,6,True)
    turn_socket()

def parking99():
    """1999: the parking light, a narrow cell at the outer end of the headlamp with one small wedge bulb
    (OM60850U, page 233). Its place and size are estimates from Toyota's press photo."""
    x,y,z=-652,747,964
    rings=[]
    for r in [.2,.3,.45,.6,.75,.88,.96,1]:
        ring=[]
        for j,t in enumerate(np.arange(64)*(TAU/64)):
            a,b=math.cos(t),math.sin(t)
            k=2+7.*r*r
            k=(abs(a)**k+abs(b)**k)**(-1/k)
            u,v=23*a*r*k,88*b*r*k
            ring.append((x+28*(1-r*r)+.2*u+(.5 if j%2 else 0)*r,y+u,z+v))
        rings.append(ring)
    edge=np.asarray(rings[-1])
    rings.append(edge+[-2,0,0])
    loft('Headlamp parking light reflector',rings,REFL,G,caps=False,mirror=True,sharp=3.1)
    lathe_x('Headlamp parking light bulb',(x+26,y,z),[(.1,-22),(3.2,-21),(4.6,-17),(4.6,-7),(3.6,-4),(.1,-4)],LENS,G,14,True)
    lathe_x('Headlamp parking light bulb base',(x+26,y,z),[(.1,-4),(5.2,-4),(5.2,2),(.1,2)],BLACK,G,14,True)

def details(rim,sd,outline):
    reflector('high');reflector('low');corner(sd,outline)
    if Y99: parking99()
    tube('Headlamp gasket',np.vstack([rim,rim[:1]]),2.15,RUBBER,G,7,True)
    # B7U000X uses the upper opening for one vertical aim adjuster.
    # The remaining protrusions on the replacement case are capped.
    for y,z in ((519,1008),(722,907),(775,901)):
        p=mould(np.array([[y,z]]))[0]
        lathe_x('Headlamp socket cap',p,[(.1,-5),(10,-3),(10,5),
             (8,8),(8,13),(.1,13)],SHOE,G,16,True)
        lathe_x('Headlamp cap rib',p,[(7,10),(9,10),(9,12),(7,12),(7,10)],
              BLACK,G,16,True)
    a,b=AIM
    p=(a,b,1018.)
    lathe_x('Headlamp aim boss',p,[(.1,-41),(11,-40),(12,-18),
            (11,4),(9,8),(.1,8)],SHOE,G,24,True)
    lathe_v('Headlamp adjusting mechanism',p,[(.1,0),(10,2),(10,17),
            (7.5,19),(4.2,19),(4.2,34),(.1,34)],DARK,G,22,True)
    lathe_v('Headlamp crown',p,[(2,18),(7,19),(7,22),(4,22),(2,18)],
            SATIN,G,18,True)
    lathe_v('Headlamp adjuster A',p,[(.1,31),(5.85,32),(5.85,37),
            (5,37.4),(.1,37.4)],STEEL,G,6,True)
    for u,v in ((3.4,.58),(.58,3.4)):
        box('Headlamp recess',(a-u,b-v,1055.15),(a+u,b+v,1055.56),
            BLACK,G,.15,True)

AIM=(-577,638)
def upper_cover(m,g):
    y=np.linspace(455,741,26)
    r=(y-455)/350
    edge=np.vstack((np.c_[-619+93*r*r,y],np.c_[-560+60*r,y][::-1]))
    t=np.arange(28)*TAU/28
    hole=np.c_[7.25*np.cos(t),7.25*np.sin(t)]+AIM
    P,F=triangulate([edge,hole],12)
    def skin(q,h):
        return np.c_[q,1066-14*((q[:,1]-455)/350)+h]
    for h in (0,-4):mesh('cover',skin(P,h),F,m,g,30,True,True)
    for ring in (edge,hole):
        loft('return',[skin(ring,h) for h in (-4,0)],m,g,caps=False,mirror=True)
    p=skin(np.array([AIM]),0)[0]
    lathe_v('rolled lip',p,[(7.2,-1),(7.4,.35),(8,.65),(9,.5),
            (9.5,0),(7.2,-1)],m,g,28,True)

def fog(l,pocket):
    import lc_impact
    p=pocket(l)-pocket.normal(l)*16
    tube('Fog lamp seal',np.vstack([p,p[:1]]),2,RUBBER,G,7,True)
    x,y,z=MOUNT['fog']
    # Perimeter of the lens and a fluted bowl around an open center.
    edge=pocket(l)-pocket.normal(l)*52
    d=edge-[x,y,z]
    q=d[:,1:]/np.linalg.norm(d[:,1:],axis=1)[:,None]
    throat=np.c_[np.full(len(q),x-8.),q*15+[y,z]]
    shade=np.cos(np.arctan2(q[:,1],q[:,0])*28)
    rings=[]
    for k in (0,.14,.32,.54,.71,.88,1.):
        row=(1-k)*throat+k*edge
        row[:,0]+=k*(1-k)*(11+2.7*shade)
        rings.append(row)
    rings.extend([pocket(l)-pocket.normal(l)*38,p])
    loft('Fog lamp reflector',rings,REFL,G,caps=False,mirror=True,sharp=6)
    lathe_x('Fog lamp shield',(x,y,z),[(.1,-58),(9,-56),(12,-49),(12,-42),
             (11,-42),(11,-49),(.1,-57)],SHADE,G,24,True)
    tube('Fog lamp support',[(x-46,y-11,z),(x-29,y-39,z),(x-24,y-58,z)],2.1,SATIN,G,7,True)
    lc_impact.fog_housing(MOUNT['fog'],rings)
    socket('fog')
def wiring(N,SEG):
    N['EH1']=(-682,-7,836)
    N['FGB']=(-722,-8,787)
    SEG.append(('Engine room main wire',4.2,'FH',[],'EH1'))
    SEG.append(('Engine room No.4 wire',4.2,'EH1',[],'FGB'))
    for k,codes in LA.items():
        for s,c in zip((1,-1),codes):
            node='lamp'+c
            N[node]=lead_position(k,s)
            if k=='fog':SEG.append(('Engine room No.4 wire',4,'FGB',[],node))
            else:SEG.append(('Engine room main wire',4.3,'FL' if s==1 else 'FR',[],node))

# EM0011U HL p.2, TL p.1, TSHWL pp.1 to 2 and FFL p.1.
# Entries are in terminal order as numbered on the EWD mating face.
COLORS={'H1':('W-R','R-G'),'H2':('W-B','R-L'),
        'H3':('W-R','R-Y'),'H4':('W-B','R-B'),
        'F1':('W-B','R-B'),'F2':('W-B','R-B'),
        'F3':('G','W-B','G-B'),'F4':('G','W-B','G-Y')}
def plugs(fog,side):
    import lc_connectors as shell
    for kind,codes in LA.items():
        if (kind=='fog')!=fog: continue
        x,y,z=lead_position(kind,side)
        code=codes[int(side<0)]
        if kind=='corner':
            u=np.array([.6*side,.8,0])
            d=np.array([.8,-.6*side,0])
            p=np.array((x,y,z))-30*d
            f=shell.frame(p,u,Z)
            shell.collar(f,code+' plug',.1,14,19,14,2.1,SHOE)
            shell.collar(f,'retainer',12,16,17,12.8,1.6,shell.INS)
            shell.blank(f,code,16.7,10.4,16)
            loft('latch',[[f(a,b,k) for a,b in ((-3,8.1),(3,8.1),(3,10.1),(-3,10.1))]
                 for k in (-3,10)],DARK,G)
            pitch,_=shell.centers(code,16.7,10.4)
            for (a,b),col in zip(pitch,COLORS[code]):
                turn('wire seal',f(a,b,15.9),d,[(0,1),(0,1.85),(1.6,1.85),
                     (2,1.56),(2.9,1.68),(3.4,1.10)],shell.SEAL,10)
                connectors.lead(code,curve([f(a,b,18.8),f(a,b,21),
                        f(a*.56,0,26),f(a*.38,0,31)],2),col,Z)
            continue
        box('weather seal',(x-10,y-11,z+17),(x+9,y+11,z+25),DARK,G,2)
        box(code+' plug',(x-9.4,y-10,z+9),(x+8.7,y+10,z+20),SHOE,G,2)
        box('plug latch',(x+8,y-4,z+9),(x+12,y+4,z+25),DARK,G,.95)
        f=shell.frame((x,y,z),Y,X)
        pitch,_=shell.centers(code,15.5,13.7)
        for (a,b),col in zip(pitch,COLORS[code]):
            turn('wire seal',f(a,b,-9.8),-Z,[(0,1),(0,3),(1.4,3.1),(2.4,2.6),
                 (3.5,3.1),(4.8,2),(4.8,1)],SEAL,12)
            connectors.lead(code,curve([f(a,0,-5.7),f(a,0,-3),
                     f(a*.6,0,-.5),f(a*.47,0,1.1)],1.35),col,X,1.21)
