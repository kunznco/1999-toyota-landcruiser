"""Body isolators, frame seats and bolt access on the U.S. UZJ100.

Keep the ten attachment points registered to BRM080E DI-9 A, E, F, H, K.
The sections through the formed rail and dimensions away from those points
are estimates. The parts catalog identifies distinct No.1, 3, 4 cushions
and a two-hole mounting flange at No.2 and at the rear end. See MODEL.md.
"""
import math
import numpy as np
from lc_lib import part, prism, tube, loft, box, bolt, lathe_v, TOOLS
from lc_mat import STEEL, DARK, RUBBER, BLACK, mat
from lc_points import FRAME,drop

G='Frame'
SLEEVE=mat('Body insulator sleeve',(126,121,110),.72,.5)
BUSH=mat('Isolator elastomer',(32,31,31),.01,.66)
KEYS='AEFHK'
flanges={2:45.,5:42.}
upr={1:34.,2:26.,3:35.,4:35.,5:29.}

def trim(items,tools):
    """Operate only on the relevant mirrored pair, before fusing."""
    for o,c in zip(items,tools):
        c.name='cutter'
        del c['pid']
        TOOLS.append(c)
        m=o.modifiers.new('pressing','BOOLEAN')
        m.operation='DIFFERENCE'
        m.solver='EXACT'
        m.object=c

def bore(plate,q,r,z0,z1):
    trim(plate,tube('punch',[(*q,z0),(*q,z1)],r,BLACK,G,32,True))

def land(rails):
    # Shape a shallow pocket at the outboard shoulder beside the small
    # outriggers. Otherwise a solid rectangular box runs through the rubber.
    for i in (1,3,4):
        x,y,z=FRAME[KEYS[i-1]]
        r=upr[i]+4
        rings=[]
        for a,b in ((z-59,r-21),(z-49,r-6),(z-41,r),(z+58,r)):
            rings.append([(x+b*math.cos(t),y+b*math.sin(t),a)
                for t in np.linspace(0,2*math.pi,36,endpoint=False)])
        trim(rails,loft('inset',rings,BLACK,G,mirror=True))

def rail_edge(x):
    from lc_frame import sect,hy,XF,K
    return hy(sect(1260+(x-XF)/K)[0])

def bracket(i,x,y,z):
    # The stamped shelves are pressed around a round seating hole.
    w={1:45.,2:65.,3:46.,4:46.,5:60.}[i]
    steps=np.linspace(0,math.pi,19)
    edge=rail_edge(x)
    r=upr[i]
    rear=max(r-2,y-edge+3)
    base=min(y-rear,edge-2)
    face=[(x-w,rail_edge(x-w)-1.4)]
    if i not in flanges:
        face += [(x-19,base),(x+19,base)]
    face += [(x+w,rail_edge(x+w)-1.4),(x+w,y+4)]
    face.extend((x+w*math.cos(a),y+4+(r+5)*math.sin(a)) for a in steps[1:])
    p=prism('saddle',np.array(face),z-5,z,BLACK,G,.9,True,
            lambda x,y,z:np.stack([x,y,z],-1))
    bore(p,(x,y),27.2 if i in flanges else 18.5,z-7,z+2)
    if i in flanges:
        for s in (-1,1):
            bore(p,(x+s*flanges[i],y),5.8,z-8,z+2)
    for s in (-1,1):
        h=x+s*(w-2.3)
        a=rail_edge(h)
        # Box-section side walls on the wide No.2 / 5 mounts, small
        # return lips on the other three. None extend through the rail.
        wq=np.array([(a-.8,z-3),(y+10,z-3),(y+8,z-22),
                     (a+7,z-61),(a-1,z-67)])
        prism('web',wq,h-2,h+2,BLACK,G,.8,True,
              lambda y,z,x:np.stack([x,y,z],-1))
        tube('edge weld',[(h,a+1,z-5),(h,a+1,z-62)],2.7,DARK,G,9,True)
        if i in flanges and y-a>50:
            tube('press rib',[(h+s*1.1,a+13,z-42),(h+s*1.1,y-17,z-13)],3.6,BLACK,G,9,True)
    if i in flanges:
        loft('flange',[[(xx,rail_edge(xx)+u,z+v) for u,v in
             ((-.9,-16),(3,-16),(3,-3),(-.9,-3))]
             for xx in (x-w+2,x,x+w-2)],BLACK,G,mirror=True)

# EPC 520357C shows five distinct 52217 bolt assemblies. Approximate
# the plain washer on No.1 and the tabbed washers at the other four
# positions from parts photos and IH8MUD 1352949. The reach under
# each washer follows the field check in IH8MUD 188213, posts 29
# and 46. The smooth pilot differs by bolt. Dimensions are illustrative.
BOLT_REACH={1:143.,2:140.,3:110.,4:100.,5:110.}

def long_mount_bolt(i,c,ring,low):
    x,y,z=c
    h=low-16+BOLT_REACH[i]
    tip=low-16-(7.2,3.1,2.5,4.2,36.4)[i-1]
    ring('shank',[(.14,h+4.7),(5.14,h+4.7),(5.14,low-15),
         (4.38,low-16),(4.32,tip+.9),(3.61,tip),(.14,tip)],STEEL,22)
    r=17.95 if i==1 else 18.9
    ring('upper washer',[(5.24,h),(r-.7,h),(r,h+.6),(r,h+3.6),
         (r-.64,h+4.3),(5.24,h+4.3)],SLEEVE)
    ring('bolt head',[(.08,h+4.27),(10.3,h+4.27),(10.3,h+11.1),
         (9.52,h+12.26),(.08,h+12.26)],STEEL,6)
    if i!=1:
        box('washer tab',(x-3.5,y+15.9,z+h),(x+3.5,y+23.03,z+h+4.28),SLEEVE,G,.7,True)
        box('washer stop',(x-3.42,y+20.63,z+h-6.3),(x+3.42,y+23.04,z+h+3.4),SLEEVE,G,.55,True)
    ring('nut seat',[(5.26,low),(10.45,low),(10.45,low-1.66),(5.26,low-1.66)],DARK)
    ring('nut',[(5.15,low),(10.38,low),(10.38,low-9),(9.66,low-10),(5.15,low-10)],STEEL,6)
    for k in range(4):
        a=low-11-1.25*k
        ring('thread',[(5.08,a),(5.63,a-.45),(5.08,a-1.04)],DARK,18)

def lower_tie_access(bar,m):
    # Vertical access to each No.1 bolt from the engine compartment.
    # Keep the centers given by DI-9 A. Radius and lip are estimated.
    from lc_lib import cut
    x,y,_=FRAME['A']
    for sign in (-1,1):
        cut(tube('opening',[(x,sign*y,710),(x,sign*y,750)],12.14,m,'Engine bay',32),[bar])
        lathe_v('flare',(x,sign*y,746),[(12.18,-1.65),(13.5,-1.65),
             (13.5,.08),(13.11,.51),(12.62,.51),(12.18,.06),(12.18,-1.65)],m,'Engine bay',32)

def floor_seat(i,x,y,z,h):
    # No.3 below the rear of the front seat, No.4 at the second row
    # and No.5 below the outer rear sill. The last support sweeps
    # forward around the back door opening frame. Keep the tab and
    # bolt head clear of the side walls and rear harness.
    top={3:591.,4:676.,5:749.}[i]-.21
    arc=((0,3,-20,20),(0,h-1,-24,24),(0,h+2,-24,24))
    rolls={3:((0,top-z-6,-38,38),(0,top-z,-40,40)),
           4:((0,54,-28,28),(2,top-z-9,-37,37),(3,top-z,-39,39)),
           5:((-18,53,-57,12),(-27,top-z-12,-64,4),(-29,top-z,-64,3))}
    for s in (-1,1):
        rows=[]
        bead=[]
        for j,(dx,dz,x0,x1) in enumerate((*arc,*rolls[i])):
            u=24.8 if j<3 else 25.7+1.24*(j-3)
            a,b=x+x0,x+x1
            v=y+s*u
            p=z+dz
            rows.append([(a,v-1.28,p),(b,v-1.28,p),(b,v+1.28,p),(a,v+1.28,p)])
            bead.append((x+dx+s*8,v+s*1.36,p))
        loft('side wall',rows,BLACK,'Body',mirror=True)
        bead[-1]=(bead[-1][0],bead[-1][1],top-3.2)
        tube('channel bead',bead,1.92,DARK,'Body',12,True)
        a,b=min(s*(-.8),s*9.3),max(s*(-.8),s*9.3)
        box('floor flange',(rows[-1][0][0],v+a,top-2.51),
            (rows[-1][1][0],v+b,top),BLACK,'Body',1.08,True)
    # Close the ends below the shelf. The upper wall faces the floor
    # panel. Leave the rear of No.5 open for the back door frame.
    for side in (-1,1):
        a=x+side*21
        b=x+side*24
        prism('folded edge',np.array([(a,z+3),(a+side*2.65,z+3),
             (b+side*2.65,z+h-1.22),(b,z+h-1.22)]),
             y-24.7,y+24.7,BLACK,'Body',.66,True)
        if i==5 and side>0:continue
        rows=[]
        for dx,dz,x0,x1 in (arc[-2],*rolls[i]):
            a=x+(x1 if side>0 else x0)
            b=a-side*2.52
            rows.append([(a,y-26.8,z+dz),(a,y+26.8,z+dz),
                         (b,y+26.8,z+dz),(b,y-26.8,z+dz)])
        loft('end wall',rows,BLACK,'Body',mirror=True)

def body_seat(i,x,y,t):
    from lc_frame import rrect
    front=i==1
    low=-35 if i in flanges else -33
    h=low-16+BOLT_REACH[i]-26
    z=t+26-drop(x)
    def point(a,b,u):
        return x+a,y+b,z+u+drop(x)-drop(x+a)
    def sheet(n,poly,u,v,bevel=.8):
        return prism(n,np.array(poly),u,v,BLACK,'Body',bevel,True,
             lambda a,b,d:np.stack(point(a,b,d),-1))
    outer=24.7 if i in flanges else 35
    outline=rrect(-outer,outer,-outer,outer,8)if i!=4 else [
        (35*math.cos(a),35*math.sin(a)) for a in np.linspace(0,math.tau,36,endpoint=False)]
    base=sheet('bearing land',outline,.18,3.65)
    bore(base,(x,y),6.75,z-1,z+7)
    # Reinforcing tube between the two sheets. Keep its ends inside
    # the stamping and its fastener passage open.
    lathe_v('body tube',(x,y,z),[(6.87,1.5),(14,1.5),(14,5),
            (11.7,7.1),(11.7,h-5.9),(13.7,h-3.55),(13.7,h-1.62),
            (6.87,h-1.62),(6.87,1.5)],DARK,'Body',28,True)
    if i in (3,4,5):
        cap=sheet('bolt seat',rrect(-28,28,-26,26,9),h-3.62,h-.21)
        bore(cap,(x,y),6.68,z+h-5,z+h+1)
        trim(cap,box('slot',(x-4,y+20,z+h-6),(x+4,y+23.38,z+h+2),BLACK,'Body',.62,True))
        floor_seat(i,x,y,z,h)
    elif front:
        # Front body mounting brackets 57211/57212. The two folded
        # cheek plates meet below the lower radiator support. Taper
        # the outer return short of the vertical fender apron.
        cap=sheet('bolt seat',rrect(-28,34,-32,32,7),h-3.5,h-.21)
        bore(cap,(x,y),6.61,z+h-5,z+h+1)
        for s in (-1,1):
            v=y+30.2*s
            poly=np.array([(x+a,z+b) for a,b in
               ((-34,3),(33,3.64),(34,76.1),(9,76.1),(-6,65.5),(-26,65.6),(-34,17))])
            prism('side cheek',poly,v-1.24,v+1.24,BLACK,'Body',.78,True)
            # Pressed rib and upturned lip on the upper tie bar.
            tube('shoulder bead',[(x-20,v+1.33*s,z+12),(x-2,v+1.7*s,z+41),
                 (x+15,v+1.32*s,z+59)],(1.88,3,1.7),DARK,'Body',12,True)
            box('tie flange',(-639,v-5,709.21),(-616.5,v+5,711.77),BLACK,'Body',.8,True)
            prism('tie web',np.array([(-637,687),(-619,687),(-619,710),(-626,710),
                         (-637,700)]),v-1.24,v+1.24,BLACK,'Body',.81,True)
        box('return',(x+31,y-30.5,z+3),(x+33.68,y+30.5,699.66),BLACK,'Body',1.04,True)
        box('apron flange',(-604,y-37.5,697.3),(-582,y+25.88,699.73),BLACK,'Body',.92,True)
        # Short forward return with a visible edge above the isolator.
        box('toe',(-661.5,y-31,z+3),(-659.1,y+31,z+13.3),BLACK,'Body',.96,True)
    else:
        # No.2. The slotted bearing surface catches the folded washer
        # tab. Keep the bolt recess open toward the footwell, outside
        # the firewall skin and clear of the adjacent fuel line.
        cap=sheet('bolt seat',rrect(-34,34,-24,26,5),h-3.62,h-.21)
        bore(cap,(x,y),6.68,z+h-5,z+h+1)
        trim(cap,box('slot',(x-4,y+20,z+h-6),(x+4,y+23.38,z+h+2),BLACK,'Body',.62,True))
        for s in (-1,1):
            v=y+24.63*s
            poly=np.array([(x+a,z+b)for a,b in
                    ((-24,2.2),(24,2.9),(33.6,58),(32,79),(18,104),
                     (15,127),(1,127),(1,111),(-19,85),(-33.6,61))])
            prism('side cheek',poly,v-1.22,v+1.22,BLACK,'Body',.83,True)
            tube('shoulder bead',[(x-10,v+1.18*s,z+11),(x+5,v+1.51*s,z+55),
                 (x+8,v+1.1*s,z+97)],(1.71,2.8,1.41),DARK,'Body',10,True)
            prism('dash flange',np.array([(612.25,636),(619,636),(619,644),
                (615,647),(615,680),(612.25,680)]),v-7,v+7,BLACK,'Body',.85,True)
        # Folded forward and rear webs bearing on the lower floor.
        for s in (-1,1):
            prism('folded edge',np.array([(x+s*a,z+b)for a,b in
                  ((21,3),(23.6,3),(33,61),(30.5,61))]),
                  y-24,y+24,BLACK,'Body',.61,True)
        # A pressed recess clears the bolt head down the diagonal
        # below the leading edge of the footwell.
        profile=[(-2.7,620),(0,620),(0,639.74),(-2.7,639.74)]
        loft('dash web',[[(x+a+dx,y+dy,z0)for a,z0 in profile]for dy,dx in
            ((-25,1.8),(-22,1.8),(-15,-5.3),(15,-5.3),(22,1.8),(25,1.8))],
             BLACK,'Body',mirror=True)

def insulator(i,c):
    x,y,z=c
    ring=lambda n,p,m=RUBBER,seg=36:lathe_v(n,c,p+[p[0]],m,G,seg,True)
    r=upr[i]
    low=-33 if i in (1,3,4) else -35
    if i in flanges:
        # The No.2 and rear end mounts use a shell with a pressed two-ear flange.
        w=flanges[i]
        def edge(a):
            return x+(.99*w+14)*math.cos(a),y+math.sin(a)*(18+16*math.sin(a)**2)
        xy=[edge(a) for a in np.linspace(0,math.tau,48,endpoint=False)]
        p=prism('insulator flange',np.array(xy),z+.2,z+3.6,SLEEVE,G,.71,True,
              lambda x,y,z:np.stack([x,y,z],-1))
        bore(p,(x,y),24,z-1,z+5)
        for s in (-1,1):
            a=x+s*w
            bore(p,(a,y),5.65,z-1,z+5)
            bolt((a,y,z+3.6),10,'z',1,G,STEEL,'flange bolt',True)
            lathe_v('flange nut',(a,y,z),[(5.1,-5.1),(9.6,-5.1),(9.6,-12.6),
                 (8.6,-13.7),(5.1,-13.7),(5.1,-5.1)],DARK,G,6,True)
            lathe_v('shank',(a,y,z),[(.1,4),(4.8,4),(4.8,-16.6),(.1,-16.6)],STEEL,G,14,True)
        if i==2:
            ring('cup',[(19.3,-11),(23,-11),(24.6,-6),(24.6,22),
                 (23.8,23.5),(20,23.5),(20,2),(19.3,1)],BLACK)
            ring('upper',[(10.5,0),(19.8,0),(19.8,21.5),(18,23.1),
                 (14,23.1),(14,20),(12.1,21.6),(12,25),(10.5,25)],BUSH)
            ring('isolation stop',[(10.5,1),(19,1),(19,-10),(26,-12),(27,-15),
                 (27,-18),(23,-19),(23,-27),(21,-31),(10.5,-31)],BUSH)
        else:
            ring('rear cup',[(11,-32),(23,-32),(25,-30),(26,-13),(26,3),
                 (22,6),(17,7),(17,15),(11,15)],BLACK)
            ring('rear upper',[(10.5,12),(r-4,12),(r-2,13),(r-1,15),(r-1,23),
                 (r,23),(r,24.9),(r-1,25.5),(12,25.5),(12,16),(10.5,16)],BUSH)
            ring('rebound land',[(17,3),(25,3),(26,5),(25,7),(20,9),(17,9)],BUSH)
    else:
        # Separate front, No.3 and No.4 compression and rebound pads.
        ring('upper cushion',[(10.5,-4.9),(16.8,-4.9),(17.5,.14),(r-1,.14),
            (r,1.3),(r,5),(r-2.5,7),(r-2.5,10 if i!=3 else 14),
            (r-1,14 if i!=3 else 16),(r,16 if i!=3 else 19),(r,21),
            (r-2,23),(10.5,23)],BUSH)
        ring('upper face',[(10.2,23),(r-1,23),(r-1,25),(r-2,26),(10.2,26)],SLEEVE)
        rl=r-(7 if i==1 else 5)
        ring('lower cushion',[(10.5,-5.2),(rl,-5.2),(rl+1,-8),(rl+1,-12),
            (rl-1.2,-12.5),(rl-1.2,-24),(rl-2,-28.5),(rl-3,-30),(10.5,-30)],BUSH)
        ring('rebound washer',[(7,-30),(rl-2,-30),(rl-2,-32),(rl-4,-33),(7,-33)],SLEEVE)
    ring('distance sleeve',[(6.8,low),(10.35,low),(10.35,26),(6.8,26)],SLEEVE)
    if i in flanges:
        ring('lower washer',[(7,-32),(22,-32),(22,-34),(21,low),(7,low)],SLEEVE)
    long_mount_bolt(i,c,ring,low)

def stops():
    # EPC 520357C position 6, one short rubber stop on each spring
    # seat. A separate part from the five through-bolted mounting pairs.
    x,y,z=2938.,462.,750.
    plate=box('stop tab',(2904,y-34,z-6),(2972,y+34,z),BLACK,G,4,True)
    bore(plate,(x,y),5,z-9,z+4)
    for d in (-29,29):
        loft('stop rib',[[(2900,y+d+w,z-34),(2966,y+d+w,z-10),
                (2966,y+d+w,z-5),(2900,y+d+w,z-5)] for w in (-2,2)],BLACK,G,mirror=True)
    with part('Body mount stopper','Frame','estimated',36,'1 bolt per stop','',(0,0,1)):
        lathe_v('stop',(x,y,z),[(4.55,.1),(21,.1),(22,1),(22,9),(25,10),(25,12),(22,13),
                (22,24),(21,25),(9,25),(8.8,24),(8.8,8),(4.55,8),(4.55,.1)],BUSH,G,32,True)
        lathe_v('seat washer',(x,y,z),[(4.1,7.9),(8.5,7.9),(8.5,9),(4.1,9),(4.1,7.9)],SLEEVE,G,24,True)
        bolt((x,y,z+9),8,'z',1,G,STEEL,mirror=True)
        tube('screw',[(x,y,z-11),(x,y,z+9)],4,SLEEVE,G,16,True)

def mounts():
    for i,key in enumerate(KEYS,1):
        c=FRAME[key]
        with part(f'Body mount bracket {i}','Frame','traced',18,out=(0,1,0)):
            bracket(i,*c)
        with part(f'Body mount cushion {i}','Frame','estimated',24,out=(0,0,-1)):
            insulator(i,c)

def seats():
    # These pads belong to the body, drawn in the installed position.
    # At No.2 the toe board rises to the dash. Do not bridge over the
    # fuel line and suspension hoses on the inboard side of the mount.
    for i,key in enumerate(KEYS,1):
        with part(f'Body mount seat {i}','Body shell','estimated',36,out=(0,0,1)):
            body_seat(i,*FRAME[key])

def tower_ears(q,w):
    from lc_frame import XF,K,sect,hz
    x,y,z=q
    z+=drop(x)
    for t in (-w-6,w):
        low=hz(sect(1260+(x+t+3-XF)/K)[2])-3
        top=z+(30 if q[2]>740 else 28)
        p=prism('arm clevis',np.array([(391,low),(449,low),(449,z-12),
            (442,top-5),(434,top),(404,top),(394,top-9)]),x+t,x+t+6,
             BLACK,G,1.8,True,lambda y,z,x:np.stack([x,y,z],-1))
        trim(p,tube('pivot bore',[(x+t-2,y,z),(x+t+8,y,z)],8.5,BLACK,G,22,True))

# Hidden lower face and clearances are estimated. The upper surface
# follows BRM080E DI-14 to 17 and the two pivot eyes stay at DI-9 I.
LINK_PAD=555.5
def link_member(st):
    from lc_frame import rrect,sect,XF,K,hy,pchip
    from lc_lib import cut
    st=np.asarray(st,float)
    f=pchip(st[:,0],st[:,1:])
    u=np.unique(np.r_[np.linspace(0,st[-1,0],26),np.arange(234,281,5),
                      281,343,np.arange(344,388,5)])
    R=[]
    for y in np.r_[-u[:0:-1],u]:
        x0,x1,z0,z1=f(np.array([abs(y)]))[0]
        blend=np.clip(min((abs(y)-238)/41,(384-abs(y))/39),0,1)
        z0+=(LINK_PAD-z0)*blend*blend*(3-2*blend)
        def side(x):
            if abs(y)<st[-1,0]-.001:return y
            return math.copysign(hy(sect((x-XF)/K+1260)[1])-.37,y)
        R.append([(x,side(x),z)for x,z in rrect(x0,x1,z0,z1,10)])
    loft('upper link member',R,BLACK,G)
    # Small drain holes in the underside, estimated from a July 2005
    # US truck. The model represents just the outer wall and lip here.
    for y,r in ((-164,5),(-47,4),(62,7),(117,5),(187,6)):
        x=2525
        cut(tube('drain',[(x,y,520),(x,y,541)],r,BLACK,G,18))

def upper_link():
    # Two cheeks, not a solid wedge. Leave the bush, bolt and nut exposed.
    x,y,z=FRAME['I']
    from lc_frame import fx
    a=fx(1651)
    h=LINK_PAD-.22
    profile=np.array([(x-34,z+7),(x-26,z+19),(a+6,h),
          (x+102,h),(x+89,z+25),(x+53,z-3),(x+19,z-30),(x-15,z-29),(x-31,z-14)])
    for b in (y-29.9,y+25.2):
        p=prism('upper arm hanger',profile,b,b+4.7,BLACK,G,1.35,True)
        trim(p,tube('pivot bore',[(x,b-1,z),(x,b+6,z)],7.7,BLACK,G,24,True))
        if b>y:
            # Single fastener through the RH cheek, next to the pivot.
            trim([p[1]],[tube('passage',[(x+25,-b+1,z+17.5),(x+25,-b-6,z+17.5)],
                              4.25,BLACK,G,20)])
        tube('weld lip',[(a+11,b+2,h-2.8),(x+99,b+2,h-2.8)],2.6,DARK,G,8,True)
    # The return wraps around the front of the pivot. The aft side
    # opens to let the upper rod rise with suspension compression.
    box('hanger lip',(x-33.4,y-27,z-10),(x-29.5,y+27,z+7),BLACK,G,.7,True)
    upper_bush_shield(x,y,z)

def upper_bush_shield(x,y,z):
    """RH only. RM000001AEN000X and AEO step 4(b), EPC 48691A.

    The angular heat shield is fixed to the frame hanger. A return
    clears the moving pivot bolt and separates the bush from the pipe.
    The drawing does not dimension the profile or the exhaust gap.
    """
    from lc_lib import cut
    finish=mat('Bush heat shield',(166,156,134),.69,.56)
    with part('Rear upper control arm heat insulator R',G,'estimated',20,
              '1 bolt on frame bracket','18',(0,-1,-.25)):
        c=-(y+29.95)
        window=np.array([(x+13,z+9),(x+37,z+9),(x+37,z+23),(x+33,z+26.5),
                         (x+17,z+26.5),(x+13,z+23)])
        prism('mounting ear',window,c-1.4,c,finish,G,.44)
        cut(tube('passage',[(x+25,c-3,z+17.5),(x+25,c+2,z+17.5)],4.5,finish,G,20))
        bolt((x+25,c-1.4,z+17.5),8,'y',-1,G,STEEL)
        tube('thread',[(x+25,c-1.4,z+17.5),(x+25,c+5.2,z+17.5)],3.9,STEEL,G,16)
        web=[(0,9.5),(1,7.1),(3,6),(13,6),(14.6,5.4),(15,4),(15,1),
             (16.4,1),(16.4,4),(15.7,6.5),(13.5,7.4),(3.4,7.4),(2,8.1),(1.4,9.5)]
        loft('offset fold',[[(x+u,c-d,z+h) for d,h in web] for u in (13,37)],finish,G)
        # Fold the lower edge back toward the hanger, away from the pipe.
        rows=[(14,-12,-9,15),(11,-25,-4,15),(4,-33,37,15),
              (-10,-33,37,14.5),(-15,-33,36,11),(-22,-31,31,6.5),
              (-27,-26,27,5.5),(-31,-17,13,5)]
        loft('heat deflector',[[(x+u,c-d-v,z+h) for u,v in
             ((a,0),(b,0),(b,1.4),(a,1.4))] for h,a,b,d in rows],finish,G)
        for u in (-32,36):
            box('folded edge',(x+u,c-15.2,z-9),(x+u+1.3,c-9,z+2),finish,G,.3)
        for u in (-17,13):
            tube('emboss',[(x+u-4,c-8.9,z-20),(x+u,c-12.6,z-14),
                           (x+u+1,c-15.8,z-9),(x+u+2,c-16,z-4)],1.4,finish,G,9)

def receiver():
    """Example below-bumper accessory. Reference truck in MODEL.md."""
    from lc_frame import cross,rrect
    from lc_lib import cut,pipe
    # The receiver runs under the valance. The tall side plates meet the
    # bottom of each longitudinal rail. The spare can pass forward of it.
    cross('receiver cross tube',[(0,3845,3880,411,468),
          (152,3831,3870,411,468),(335,3798,3841,418,474),
          (447,3769,3819,435,491),(629,3716,3769,459,509)],n=21,r=5)
    z=401
    loft('socket',[[(x,a,b) for a,b in rrect(-w,w,z-w,z+w,r)] for x,w,r in
                  ((3850,31,4),(4029,31,4),(4032,34,5),(4046,34,5),(4049,32.5,4.5))],
                  BLACK,G)
    cut(loft('bore',[[(x,a,b) for a,b in rrect(-25.4,25.4,z-25.4,z+25.4,2)]
             for x in (3854,4054)],DARK,G))
    cut(tube('cross pin bore',[(3979,-42,z),(3979,42,z)],8.5,STEEL,G,28))
    for s in (-1,1):
        a,b=sorted((s*629.9,s*637.9))
        cheek=[(3542,518),(3542,537),(3558,544),(3640,544),(3688,551),
               (3784,551),(3769,514),(3769,460),(3719,460),(3654,477)]
        prism('side cheek',np.array(cheek),a,b,BLACK,G,1.4)
        lo,hi=sorted((s*570,s*631))
        mount=box('mounting plate',(3542,lo,513.4),(3811,hi,523.7),BLACK,G,1.8)
        for x in (3577,3666,3768):
            y=s*599
            hole=tube('fixing hole',[(x,y,510),(x,y,526)],6.7,BLACK,G,18)
            trim([mount],[hole])
            bolt((x,y,513.4),12,'z',-1,G,STEEL,'hitch bolt')
            lathe_v('stud',(x,y,513.4),[(.1,0),(5.9,0),(5.9,10.3),(.1,10.3)],DARK,G,15)
        # A pad underneath the plate ties it to the cross tube.
        lo,hi=sorted((s*581,s*623))
        box('toe',(3717,lo,504),(3749,hi,514),BLACK,G,2)
        a,b=sorted((s*31,s*36))
        prism('gusset',np.array([(3854,390),(3854,459),(3880,459),
              (3943,420),(3943,394)]),a,b,BLACK,G,1)
        pipe('chain ear',[(3876,s*y,z0) for y,z0 in
                ((31,383),(39,379),(53,393),(70,420),(76,431),(76,444),(64,442),(31,411))],
                5.8,BLACK,G,12,False,6)
        box('tab',(3865,min(50*s,77*s),430),(3880,max(50*s,77*s),449),BLACK,G,1.5)

def towing_hooks():
    """1999: the emergency towing hooks. The owner's manual shows one below the front bumper, at the passenger side, and one below the rear
    bumper, at the driver's side (OM60850U, printed page 196). Each is at the frame nut of Toyota's frame dimensions (lc_points, DI-16 A and E).
    The shapes and the sizes are estimates. The heights are frame heights: lc_parts.lower puts the parts at the height of the truck.
    The rear hook is short, because the lower face of the bumper cover is 75 mm below the rail there. The drawing in the manual shows it lower."""
    with part('Front towing hook','Frame','estimated',40,'2 bolts','',(0,0,-1)):
        y=-418.; box('hook base',(-688,y-24,566),(-604,y+24,578),BLACK,G,3)
        tube('hook',[(-672,y,572),(-672,y,540),*[(-648+24*math.cos(t),y,487+24*math.sin(t)) for t in np.radians(np.linspace(180,400,20))]],10,BLACK,G,14)
        for x in (-644,-620): bolt((x,y,566),12,'z',-1,G,STEEL,'hook bolt')
    with part('Rear towing hook','Frame','estimated',40,'2 bolts','',(0,0,-1)):
        y=586.; box('hook base',(3815,y-30,513.7),(3872,y+30,523.7),BLACK,G,3)
        tube('hook',[(3854,y-20,518),*[(3854,y+20*math.cos(t),488+20*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,15)],(3854,y+20,518)],7,BLACK,G,12)
        for s in (-1,1): bolt((3829,y+s*17,513.7),12,'z',-1,G,STEEL,'hook bolt')
