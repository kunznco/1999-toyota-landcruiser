"""2006 U.S. fuel pump assembly and cabin access.

RM0010U RM0000018Y5000X plates 1 to 3, 18Y6000X and 18Y4000X.
Body, float, clip, bracket and nozzle dimensions are estimates. Black
pump cage and two-port sock per photographs of the 06 to 07 assembly.
"""
import numpy as np
from math import sin,cos,tau,pi
from lc_lib import part,lathe_v,bolt,box,tube,pipe,loft,cut,mesh,triangulate
from lc_frame import turn,rrect
from lc_engine import YEL,ALU,BOLT,HOSE,PLASTIC,COPPER
from lc_mat import mat,BLACK,STEEL,BRASS,RUBBER,DARK
G='Fuel'
PLATE='Fuel pump plate and sender gauge'
PUMP='Fuel pump'
SET='Fuel tank vent tube set plate'
HOUSING='Fuel pump housing'
COVER='Rear floor service hole cover'
UP=(0,0,1)
DN=(0,0,-1)
ACCESS=(2240.,316.,676.)
BOOT=(2236.,470.,676.)
PA=mat('Pump plate resin',(204,193,165),.05,.61)
TEXTILE=mat('Inlet strainer',(190,172,133),.05,.8)
BRIGHT=mat('Pump motor zinc',(174,173,160),.78,.36)
LOCK=mat('Line clip',(232,181,24),.06,.48)
TIP=mat('Pump cable return',(119,57,48),.08,.7)
SEAM=mat('Brace paint',(79,84,84),.4,.6)


# EM0011U BodyL-P1 p.5 and CM 2, ECS 3. The upper row of
# three lies next to the latch. Looking into the tank-side
# socket reverses 1..3 and 4..5 versus the mating-face legend.
F12=((1,-9,4,'Y-R'), (2,0,4,'Y-B'), (3,9,4,'Y-G'),
     (4,-4.5,-4,'B'), (5,4.5,-4,'W-B'))
PUMP_PLUG=mat('F12 plug gray',(79,81,81),0,.45)

def taper(n,p,h0,h1,expand,col):
    # Rounded trapezoidal sides retain the two bottom corners.
    from lc_lib import fillet
    ru=14+expand
    rl=10.14+expand
    ht=8.6+expand
    corners=np.array([[-rl,-ht],[rl,-ht],[ru,3],[ru,ht],[-ru,ht],[-ru,3]])
    f=fillet(corners,2.2+expand,4)
    return loft(n,[[p+[x,y,z] for x,y in f] for z in (h0,h1)],col,G,sharp=46)

def tab(n,p,size,m,b=.6):
    d=np.asarray(size)*.5
    return box(n,p-d,p+d,m,G,b)
def ring(n,p,z0,z1,r0,r1,m=STEEL,k=28):
    return lathe_v(n,p,[(r0,z0),(r1,z0),(r1,z1),(r0,z1),(r0,z0)],m,G,k)
def oring(n,p,z,r,rr,m=RUBBER):
    v=[(r+rr*cos(t),z+rr*sin(t)) for t in np.linspace(0,tau,14,endpoint=False)]
    lathe_v(n,p,v+[v[0]],m,G,36)
def holes(p):
    return [p+[88*cos(a),88*sin(a),0] for a in np.linspace(.2,tau+.2,8,endpoint=False)]
def plate(p):
    with part(PLATE,G,'estimated',32,out=UP,move=SET):
        lathe_v('head',p,[(.1,-2),(80,-2),(80,2.4),(76,4),
                            (60,4),(57,6),(53,6),(48,4),(.1,4)],PA,G,64)
        ring('skirt',p,-36,-1.9,49,52,PA,50)
        for a in np.linspace(0,tau,12,endpoint=False):
            v=np.array([cos(a),sin(a),0])
            tube('flute',[p+52*v+[0,0,z] for z in (-35,-2)],2.2,PA,G,8)
        # Formed U-channel, set at the side of the assembly. It
        # cradles the resilient lower cushion, leaving the sock free.
        tab('bracket',p+[-15,0,-112],(2.5,38,176),BRIGHT)
        for k in [-1,1]:
            tab('flange',p+[-11,k*18,-110],(8,2,175),BRIGHT)
            tab('clip tab',p+[20,k*19,-198.1],(33,8,2.4),STEEL)
        tab('heel',p+[-1,0,-198.1],(31,39,2.4),STEEL)
        for z in [-54,-74,-145,-164]:
            turn('rivet',p+[-17,0,z],(-1,0,0),[(-2,.1),(-2,4),(2,3),(2,.1)],STEEL,12)
        # Two standpipes and a keyed electrical connection above the tank.
        for a,b in ((12,-22),(-2,8)):
            c=p+[a,b,0]
            lathe_v('outlet',c,[(.1,3),(9,3),(9,10),(7,12),(5,12),(5,17.9),
                          (6,18.76),(6,19.91),(5,20.2),(5,21.55),(3.2,21.92),(3.2,12),(.1,3)],PA,G,22)
            ring('metal collar',c,9,11,6.7,9.2,STEEL,20)
        # F12 pump socket, 3 over 2. Its keyed opening meets the
        # mated wire plug at the same offset as the actual lead end.
        c=p+[-32,29,5]
        tab('base',c,(32,22,10),PA,3)
        shell=taper('shell',c,3,15,2.34,BLACK)
        cut(taper('F12 mouth',c,5.5,18.5,.46,BLACK),[shell])
        cut(tab('latch keyway',c+[0,11,12],(10.77,6.57,13),BLACK,1),[shell])
        for x in (-6.35,6.35):
            tab('guide',c+[x,11.1,11],(1.78,4.2,7.4),DARK,.7)
        for _,x,y,_ in F12:
            tab('terminal',c+[x,y,9.5],(2.35,.95,7.67),BRASS,.1)
        for k in (-1,1):
            # Two independent lead eyes below the cover.
            q=p+[-21+k*4.1,29,-6]
            ring('stud',q,-.72,4.2,.11,.86,BRASS,16)
            ring('lip',q,-.95,-.11,.11,1.62,BRASS,16)
            ring('insulator',q,1.8,4.4,.94,1.64,DARK,16)
        # Sender unit, float arm and pivots.
        tab('potentiometer',p+[-31,-2,-100],(27,26,44),PA,3)
        for z in [-112,-106,-100,-94,-88]:
            tab('rib',p+[-44,-2,z],(2,22,2),BRIGHT)
        pivot=p+[-38,-16,-102]
        turn('hub',pivot,(0,-1,0),[(-2,1),(-2,9),(3,8),(4,5),(7,4),(7,1)],BLACK,16)
        pipe('arm',[pivot+[0,-4,0],p+[-55,-21,-107],p+[-74,-24,-147],
                    p+[-92,-24,-157],p+[-99,-20,-157]],1.45,BRIGHT,G,8,step=5)
        tab('float',p+[-110,-4,-157],(38,50,27),BLACK,9)
        tab('seam',p+[-110,-4,-157],(39.6,51,2),DARK,.8)
        for k in [-4,0,4]:
            pipe('sender wire',[p+[-35+k,25,-2],p+[-34+k,21,-49],
                   p+[-32+k,13,-66],p+[-32+k,10,-78]],1.32,HOSE,G,8,step=6)
        pipe('return pipe',[p+[-2,8,-2],p+[0,26,-32],p+[4,33,-71],
                 p+[6,33,-167],p+[14,36,-178]],4,PA,G,12)
        pipe('outlet stub',[p+[12,-22,-2],p+[12,-20,-11],p+[12,-20,-18]],3.96,PA,G,12)
    with part('Fuel pump gasket',G,'estimated',35,out=UP,move=PLATE):
        # Follow the installed frame pitch on the tank side only.
        # The plate face stays level. The inner lip enters the 62 mm
        # radius recess without trimming the gasket to the tank mesh.
        from lc_points import drop
        def section(a):
            points=[]
            for r,h in ((57,-1.85),(60.9,-1.85),(61.28,.12),(75,.12),
                        (76,.39),(76,None),(57,None)):
                x=p[0]+r*cos(a)
                z=p[2]-2.16 if h is None else 584-drop(x)+h
                points.append([x,p[1]+r*sin(a),z])
            return points
        loft('seal',[section(a) for a in np.linspace(0,tau,65)],RUBBER,G,caps=False)
    with part(SET,G,'estimated',32,out=UP,move=COVER+'; Fuel main tube; Fuel return tube'):
        lathe_v('ring',p,[(62,4.35),(80,4.35),(81,1),(82,-1.55),
            (97,-1.55),(98,2),(98,6),(94,7),(83,7),(80,8),(63,8),
            (62,6),(62,4.35)],STEEL,G,64)
        for q in holes(p):
            ring('washer',q,6.6,8.1,3.24,7.3,BOLT,14)
            bolt(q+[0,0,8],6,'z',1,G,BOLT)
        for a in [.59,2.16,3.73,5.3]:
            q=p+[72*cos(a),72*sin(a),0]
            tube('brace',[q+[5*cos(a),5*sin(a),8],q+[-8*cos(a),-8*sin(a),8]],
                  1.9,BOLT,G,9)
def motor(p):
    # p is the plate reference. The pickup is offset from the motor
    # center. These details follow the plate, not a substitute pump.
    c=p+[18,0,-163]
    with part(PUMP,G,'estimated',39,out=DN,move=PLATE+'; Fuel pump lead wire; Fuel pump hose'):
        lathe_v('can',c,[(.2,0),(17,0),(18.4,1),(19,3),(19,5),(18.65,6),
             (18.65,60),(19,62),(18.8,68),(17,69),(.1,69)],BRIGHT,G,40)
        ring('cap joint',c,62,65,17,19.3,STEEL,32)
        lathe_v('cover',c,[(.2,68),(18.45,68),(18.45,75),(17.8,77),
              (17.8,81),(15.5,83),(.2,83)],BLACK,G,30)
        lathe_v('stem',c,[(1.6,83),(4.7,83),(4.7,86),(3.6,86),
              (3.6,90),(4.65,90),(4.65,95),(2.8,96),(1.6,95),(1.6,83)],PLASTIC,G,20)
        for x in (-7,7):
            tab('pin',c+[x,10,86],(2.4,.9,8.4),BRASS,.2)
        for x in (-10,9):
            ring('inlet',c+[x,-3,0],-3,0,2.6,4.9 if x<0 else 3.7,DARK,15)
    with part('Fuel pump O-ring',G,'estimated',40,out=UP,move=HOUSING):
        oring('ring',c,88,4.94,1.26)
    with part(HOUSING,G,'estimated',40,out=UP,move=PLATE+'; Fuel pump hose; Fuel pump cushion'):
        ring('frame',c,1,7,19.45,22.9,BLACK,32)
        ring('frame',c,66,79,19.24,23,BLACK,32)
        for z in [22,42]:
            ring('web',c,z,z+4,19.1,21.9,BLACK,32)
        for i in range(8):
            a=tau*i/8
            d=np.array([cos(a),sin(a),0])
            t=np.array([-d[1],d[0],0])
            loft('rib',[[c+d*u+t*v+[0,0,z] for u,v in
                    ((19.53,-2.6),(21.9,-2.6),(21.9,2.6),(19.53,2.6))]
                   for z in (6,68)],PLASTIC,G)
            if i%2==0:
                # Four spring arms register with the four openings at the pickup.
                loft('claw',[[c+d*r+t*w+[0,0,z] for r,w in
                    ((u,-4),(u+2,-4),(u+2,4),(u,4))]
                    for z,u in [(6,20),(1,21.22),(-1,23.16),(-4.24,23.16),(-4.38,21.12),(-5.98,21.12)]],BLACK,G)
        ring('cap',c,83.11,87,6.4,19.48,BLACK,30)
        cut(box('terminal void',c+[-11,6,81],c+[11,17,90],BLACK,G))
        ring('shoulder',c,83.06,98,6.45,8,BLACK,24)
        ring('fitting',c,96.18,107,2.4,3.94,BLACK,18)
        ring('barb',c,104,105.8,3,4.18,BLACK,18)
        for k in [-1,1]:tab('lug',c+[k*20.92,0,81],(4.3,10,9),BLACK,1.62)
    with part('Fuel pump filter',G,'estimated',43,out=DN,move=PLATE+'; Fuel pump cushion'):
        ring('sock',c,-12,-6.3,3,22.2,PA,36)
        for i in range(4):
            a=tau*i/4
            for w in (-1,1):
                d=np.array([cos(a),sin(a),0]);s=np.array([-d[1],d[0],0])
                tab('lug',c+d*21+s*(6.3*w)+[0,0,-4.3],(3.8,3.8,8),PA,.7)
            u,v=(13,3.8) if i%2 else (3.8,13)
            tab('ledge',c+d*21+[0,0,-2.66],(u,v,2.9),PA,.6)
        for x in (-10,9):
            ring('port',c+[x,-3,0],-7,-.3,5.2,7,PA,13)
        # Woven sock seam and welded ribs. Keep the filter visible below
        # the plate bracket and clear of the sender float.
        q=c+[60,0,-9.65]
        loft('sock', [[(x,y,q[2]+h) for x,y in rrect_(q,w)] for h,w in
              [(-2.5,1),(-1,0),(1,0),(2.5,1)]],TEXTILE,G)
        for k in range(6):
            a=q+[-27+11*k,0,2.5]
            tube('seam',[a+[0,-16,0],a+[0,16,0]],.48,PA,G,6)
        for y in (-19,19):tube('seam',[q+[x,y,1.9] for x in (-31,34)],.6,PA,G,6)
    with part('Fuel pump cushion',G,'estimated',40,out=DN,move=PLATE):
        lathe_v('foot',c,[(3,-33.8),(14,-33.8),(21,-32),(23,-29),
                      (23,-25),(21,-16),(21,-12.4),(4,-12.4),(3,-33.8)],RUBBER,G,28)
        for k in [-1,1]:tab('key',c+[0,k*21,-15.79],(13,6.3,6.4),RUBBER,1.6)
def rrect_(q,w):
    return rrect(q[0]-40+w,q[0]+40-w,q[1]-21+w,q[1]+21-w,5)

def hoses(p):
    c=p+[18,0,-163]
    with part('Fuel pump hose',G,'estimated',42,out=UP,move=PLATE):
        path=[p+[12,-20,-14],p+[12,-20,-24],p+[14,-14,-31],p+[18,-4,-40],
                 p+[18,0,-47],c+[0,0,109],c+[0,0,99]]
        from lc_lib import curve
        from lc_lube import hollow
        line=curve(path,2)
        hollow('delivery hose',line,4.65,5.9,HOSE,G,20)
        for a,b in ((path[0],path[1]),(path[-1],path[-2])):
            turn('clip',a,b-a,[(1,5.9),(1,7.3),(7,7.3),(7,5.9)],STEEL,16)
            tab('ear',(a+b)/2+[6,0,0],(4,4,2),BOLT,.6)
        v=path[3]-path[2]
        for i in np.linspace(-6,18,7):
            turn('convolution',path[2],v,[(i,5.8),(i,6.5),(i+1.9,6.5),(i+2,5.8)],BLACK,14)
    with part('Fuel pump lead wire',G,'estimated',42,out=UP,move=PLATE):
        q=c+[0,11.55,89.27]
        plug=tab('housing',q,(20.68,9.25,12),DARK,1.3)
        cut(tube('shoulder relief',[c+[0,0,82],c+[0,0,97]],8.34,BLACK,G,24),[plug])
        for x in (-7,7):
            cut(tab('terminal',c+[x,10,86],(3.04,1.56,10.66),BRASS,.23),[plug])
        tab('clip',q+[0,4.1,2.45],(8,3.4,8.22),BLACK,1)
        for k in (-1,1):
            t=p+[-21+k*4.1,29,-6]
            pipe('lead',[t+[0,-3.11,.76],t+[.3,-6.72,.2],t+[.4,-6.85,-3.4],
                    p+[-15+k*4,24,-12],p+[-2+k*4,28,-17],p+[9+k*3,27,-24],
                    p+[14+k*2,18,-49],
                    q+[k*6,0,15],q+[k*5,0,4]],1.6,HOSE if k==1 else TIP,G,8,step=3.6)
            ring('eye',t,0,1.6,1.04,3.5,BRIGHT,16)
def tube_end(p):
    # Retainer legs pass through the side slots at the suction plate.
    ring('coupling',p,-9,2.5,6.3,9.1,BLACK,22)
    lathe_v('top',p,[(.1,2),(9.1,2),(8.6,5),(6.5,6),(.1,6)],BLACK,G,19)
    pipe('clip',[p+[6.78*cos(a),6.78*sin(a),-6.6] for a in np.linspace(-pi*.5,pi*.5,13)],1.32,LOCK,G,8,step=2)
    for k in [-1,1]:
        tab('clip leg',p+[-5,k*6.78,-6.6],(12,2.74,2.85),LOCK,.6)
        tab('catch',p+[-9,k*7,-6.6],(3,4,4),LOCK,.8)
    tab('retainer face',p+[9.7,0,-6.6],(4,14,5),LOCK,1.2)
    tab('tab',p+[12.6,0,-6.6],(2.6,10,3.8),LOCK,.6)
    tube('elbow',[p+[0,0,5.7],p+[-10,0,4.78],p+[-17,0,6]],4.68,BLACK,G,13)
def floor_opening(vertices,m,zfloor,material):
    # Re-triangulate only a rectangle around the access hole. A
    # Boolean cutter on a single sheet leaves unwanted cap faces.
    q=np.array(vertices).reshape(-1,m,3)
    X=q[:,m//2,0]
    Y=q[int(np.argmin(abs(X-2220))),:,1]
    a=np.flatnonzero(X<2060)[-1]
    b=np.flatnonzero(X>2360)[0]
    u=np.flatnonzero(Y<150)[-1]
    v=np.flatnonzero(Y>508)[0]
    cells=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j)
        for i in range(len(q)-1) for j in range(m-1)
        if not (a<=i<b and u<=j<v)]
    # The floor uses inward normals in modeling coordinates.
    border=np.vstack([q[a:b,u],q[b,u:v],q[b:a:-1,v],q[a,v:u:-1]])[:,:2]
    ring2=lambda c,r,k:np.array(c[:2])+r*np.array([(cos(t),sin(t)) for t in
                                    np.linspace(0,tau,k,endpoint=False)])
    xy,faces=triangulate([border,ring2(ACCESS,105,64),ring2(BOOT,12,20)],7)
    # Match shared boundaries exactly instead of leaving duplicated
    # vertices or unused grid points through the opening.
    used=sorted(set(i for face in cells for i in face))
    vert=[vertices[i] for i in used]
    maps={i:j for j,i in enumerate(used)}
    out=[tuple(maps[k] for k in f) for f in cells]
    key=lambda p:(round(float(p[0]),2),round(float(p[1]),2))
    table={key(w):i for i,w in enumerate(vert)}
    ids=[]
    for x,y in xy:
        k=key((x,y))
        if k not in table:
            table[k]=len(vert)
            vert.append((x,y,zfloor(float(x),float(y))-14))
        ids.append(table[k])
    out.extend(tuple(ids[i] for i in f[::-1]) for f in faces)
    from lc_shift import tunnel
    vert,out=tunnel(vert,out,zfloor)
    import lc_front_ac
    vert,out=lc_front_ac.foot_opening(vert,out,zfloor)
    from lc_rack import toe_opening
    vert,out=toe_opening(vert,out,zfloor)
    mesh('ff',vert,out,material,'Cabin',64)
    c=np.asarray(ACCESS)
    lathe_v('rolled lip',c,[(104,-8),(104.8,-8),(106,-1),(111,.2),
                    (109,.95),(104,.8),(104,-8)],SEAM,G,64)
def fuel_wire():
    p=np.asarray(BOOT)
    lathe_v('grommet',p,[(4.4,-9),(11,-9),(12,-6),(14,-3),(15,-1.4),
        (11,-1.4),(11,.9),(15,1),(14,2.4),(9,3),(4.4,3),(4.4,-9)],RUBBER,G,24)
    q=np.array((2198,329,568))
    from lc_engine_plugs import lead
    from lc_lib import curve
    plug=taper('F12',q,-7.9,12.65,0,PUMP_PLUG)
    taper('coupler flange',q,1.61,3.07,.89,PUMP_PLUG)
    tab('catch',q+[0,9.81,3],(8.94,3.31,16),PUMP_PLUG,.97)
    tab('release',q+[0,11.15,9.8],(9.43,2.24,6),PUMP_PLUG,.73)
    for z in (8.33,10.23,12.13):
        tab('ridge',q+[0,12.21,z],(8.48,.7,.85),PUMP_PLUG,.27)
    for k,x,y,color in F12:
        cut(tab('terminal slot',q+[x,y,-4],(2.9,1.45,10.26),PUMP_PLUG,.23),[plug])
        a=q+[x,y,12.]
        ring('seal',a,.18,2.38,1.12,2.64,BLACK,14)
        path=curve([a,a+[0,0,5.4],q+[x*.76,y*.69+2,20.7],q+[x*.3,8+y*.16,24+y*.32]],1.2)
        lead('F12 lead '+str(k),path,color,np.array([-.21,-.95,.63]),1.03 if k<=3 else 1.23)
    tube('taped exit',[q+[0,7,23.4],q+[0,12.6,25.2]],4.14,DARK,G,14)

def cover():
    with part(COVER,G,'estimated',43,out=UP,move='Rear No.1 seat cushion L; Front floor carpet'):
        c=np.asarray(ACCESS)
        lathe_v('stamping',c,[(.1,6),(91,6),(98,1.6),(122,1.6),(123,3),
                (99,3),(91,7.6),(.1,7.6)],STEEL,G,64)
        ring('lip seal',c,.9,1.45,108,121,RUBBER,60)
        for u in [-44,-23,0,23,44]:
            h=74-u*u*.004
            tab('rib',c+[u,0,8],(8,2*h,3),BRIGHT,1.42)
        for k in (-1,1):
            p=c+[k*114,0,3]
            lathe_v('screw',p,[(.12,0),(6.6,0),(6.6,1),(5.2,3),
                           (4.2,3.8),(.12,3.8)],BOLT,G,16)
            for a,b in [(6,1.6),(1.6,6)]:tab('drive',p+[0,0,3.88],(a,b,.2),DARK,.08)

def make(p):
    plate(p)
    motor(p)
    hoses(p)
    cover()
