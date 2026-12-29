"""US AHC hardware, UZJ100 with electronic damping.

RM0010U RM000001DUG000X / DUH000X / DUE000X (damping actuator)
and RM000001DUL000X / DWA000X (height link and bracket plates).
External forms checked against the 49052-60020 and 49151-60010 parts
and photographs listed in knowledge/MODEL.md. These are illustrative
assemblies. Do not infer thread, tool, seal or fabrication sizes.
"""
import math
import numpy as np
import lc_ahc as h
from lc_lib import box, loft, lathe, lathe_v, lathe_x, part, tube, bolt
from lc_frame import turn, rrect
from lc_mat import mat, BLACK, DARK, SATIN, RUBBER, STEEL, BRASS
from lc_connectors import frame, collar, blank, LOCK, INS, SEAL
from lc_ahc import A,G,TAU,block,at,rail_out,frame3

SHELL = mat('AHC gas chamber enamel',(25,27,29),.42,.28,.3)
CAST = mat('AHC iron casting',(50,52,51),.46,.54)
DIE = mat('AHC die casting',(138,140,140),.71,.48)
TAG = mat('AHC chamber band',(180,188,107),.12,.53)
GOLD = mat('AHC cylinder band',(185,160,101),.42,.45)
RING = mat('Backup ring',(56,60,59),0,.57)
PA = mat('Height sensor cap',(161,157,139),.04,.55)
URETHANE = mat('Front upper cushion',(228,164,29),0,.58)
PIN = mat('Link adjuster',(157,155,143),.75,.36)
Z = (0,0,1)
Y = (0,1,0)
X = (1,0,0)

def bleed_seat(p,lands,m=True):
    """Keep the seat with the casting when inspecting the screw."""
    from lc_plenum import drill
    # The central accumulator has a longer boss on the inlet housing.
    d=(0,0,-1)
    r=10 if m else 12
    boss=turn('bleed lug',p,d,[(-18,r),(-1.4,r),(-.4,r-.8),(0,r-1.6)],CAST,24,m)
    cut=turn('bleed passage',p,d,[(-20.4,1.75),(-14.91,1.75),(-13.54,2.97),
        (-10.56,2.97),(-9.46,4.18),(1.17,4.18)],STEEL,24,m)
    if m:
        for i in range(2):
            drill(cut[i],boss[i],*(a[i] for a in lands))
    else:
        drill(cut,boss,*lands)

def bleed(p,where,m=True):
    # 49189-60010 screw, cap 49177-60010 at each wheel circuit.
    # The central fitting has a different tightening specification.
    # Internal passage, pitch and the installed cap shape are estimates.
    from lc_plenum import drill
    d=(0,0,-1)
    with part('AHC bleeder plug, '+where,A,'estimated',100,out=d,
              move='AHC bleeder cap, '+where+(' #' if m else '')):
        stem=turn('bleeder stem',p,d,[(-14.42,1.58),(-13.39,2.66),
            (-10.43,2.66),(-9.57,3.4),(.32,3.4)],PIN,24,m)
        holes=[tube('passage',[np.array(p)+q for q in ((0,0,12.35),(0,0,-1))],1.08,
                    STEEL,G,14,m),
               tube('passage',[np.array(p)+q for q in ((-.35,0,12.19),(3.1,0,12.19))],.76,
                    STEEL,G,12,m)]
        for tool in holes:
            if m:
                for bit,obj in zip(tool,stem):drill(bit,obj)
            else:drill(tool,stem)
        def crest(q):
            a=q*TAU
            peak=3.49+.45*max(0,min(1,q*2,(8.5-q)*2))
            return [np.array(p)+(r*math.cos(a),-r*math.sin(a),9.02-q-h)
                for h,r in ((-.44,3.36),(-.06,peak),(.06,peak),(.44,3.36))]
        loft('thread',[crest(q) for q in np.linspace(0,8.5,138)],STEEL,G,mirror=m)
        turn('bleeder hex',p,d,[(.22,1.08),(.22,5.08),(.63,10/math.sqrt(3)),
             (3.29,10/math.sqrt(3)),(3.65,5.27),(3.65,1.08)],PIN,6,m)
        turn('nipple',p,d,[(3.62,1.08),(3.62,3.12),(4.14,2.47),(6.24,2.47),
             (6.9,3.01),(7.95,3.01),(9.54,2.03),(9.54,1.35),(9.1,1.08)],PIN,20,m)
    with part('AHC bleeder cap, '+where,A,'estimated',100,'press-on','',d):
        turn('keeper',p,d,[(3.89,3.34),(3.89,4.55),(4.21,4.87),
             (5.12,4.87),(5.39,4.49),(5.39,3.34)],RUBBER,22,m)
        turn('dust cap',p,d,[(10.09,2.41),(8.06,3.29),(5.8,3.29),
             (5.8,5.17),(6.43,5.17),(6.73,4.62),
             (9.11,4.55),(10.76,4.05),(12.07,2.98),(12.8,1.62),
             (12.96,.55)],RUBBER,24,m)
        # The molded tether doubles back on itself with the cap fitted.
        band=[(4.24,4.57),(9.13,4.57),(10.53,5.02),(11.08,6.14),
              (10.42,7.42),(9.25,7.81),(4.59,6.48)]
        dirs=np.gradient(band,axis=0)
        dirs/=np.linalg.norm(dirs,axis=1)[:,None]
        loft('cap strap',[[np.array(p)+(x+f*v,k,-t+f*u)
            for k,f in ((-1.77,-.37),(1.77,-.37),(1.77,.37),(-1.77,.37))]
            for (x,t),(u,v) in zip(band,dirs)],RUBBER,G,mirror=m)

def actuator(name,o,d,R,L):
    # The frame attachment is under the two separate cover bolts.
    pt=lambda a,b=0,c=0:at(o,d,(a,b,c))
    d,y,z=frame3(d)
    def rev(n,prof,col=CAST,count=28):return turn(n,o,d,prof,col,count,True)
    with part('AHC damping actuator, '+name,A,'estimated',100,out=(0,1,0)):
        body=block('actuator body',o,d,(-34,-26,-25),(37.5,24,24),CAST,5,True)
        # Leave room for the upward-facing socket through the end of
        # the horizontal boss. A flat end here blocks the chamber neck.
        bore=rev('bore boss',[(-36,.95),(-36,23),(-34,25),(33,25),(42,23.8),
                         (43,21.7),(43,20.3),(37.4,17.8),(37.4,.95)],CAST)
        # Cup bored for the gas-chamber nipple, then a wider seal groove.
        # The pressure passage turns up before the union. In section
        # (NCF 155CH89) it rises roughly 23 degrees from the motor axis.
        # The rear socket angle is estimated to clear the frame under
        # the measured gas chamber. Preserve both hydraulic ports.
        cd=h.unit(d+np.array([0,0 if name=='front' else .101,.424]))
        co=np.asarray(pt(31))-cd*31
        def joint(n,prof,col,count):turn(n,co,cd,prof,col,count,True)
        joint('actuator socket',[(36,5.6),(36,20),(40,23),(44,23),(46,24),(60,24),
              (63.6,22.6),(69.8,22.6),(70.4,21.8),(70.4,15.6),(65.8,15.6),
              (65.8,12.3),(61,12.3),(59.9,11.35),(43.8,11.35),
              (43.8,6.2),(43.2,5.6)],CAST,36)
        webs=[block('web',o,d,(-32,-29,zc-1.9),(36,28,zc+1.8),CAST,1.5,True)
              for zc in (-18,-7,5,17)]
        for t in (-23,24):
            block('return',o,d,(t-2,19,-20),(t+2,28,20),CAST,1.25,True)
        rev('stepper flange',[(-35,.95),(-35,23),(-39,24),(-42,24),(-42,.95)],CAST)
        rev('stepper seal',[(-42,.95),(-42,22),(-44,22),(-44,.95)],SEAL)
        rev('step motor',[(-44,.95),(-44,24),(-47,26),(-62,26),(-64,25),
             (-66,20),(-78,19),(-80,18),(-80,.95)],BLACK,36)
        rev('end lip',[(-64.4,19),(-64.4,22),(-66,22),(-66.2,19)],INS)
        for s in (-1,1):
            block('flange ear',o,d,(-42,21*s-4,10*s-5),(-33,21*s+4,10*s+5),CAST,2,True)
            turn('flange screw',pt(-42,21*s,10*s),-d,[(0,.1),(0,4),(3.2,4),(3.2,.1)],PIN,6,True)
        import lc_damper_plug
        lc_damper_plug.socket(pt(-100),-d)
        for t,r in [(18,10.2),(-14,13.3)]:
            p=pt(t,-22,34)
            turn('pipe boss',p,Z,[(-35,.1),(-35,r-1),(-17,r+1),(-7,r),
                  (-3,r),(-2,r-1),(-2,.1)],CAST,18,True)
            turn('flare seat',p,Z,[(-4,.1),(-4,r-1.5),(0,r-1.5),(0,.1)],PIN,20,True)
        bleed_seat(pt(6,14,-29),[body,bore,webs[0],webs[1]])
        for a,b in [(-27,20),(28,-20)]:
            x,outer,zz=pt(a,-21,b)
            y0=rail_out(x)
            box('frame lug',(x-12,y0,zz-12),(x+12,outer,zz+12),CAST,G,3,True)
            lathe('land',[(.1,-5),(10.7,-5),(10.7,3),(.1,3)],STEEL,
                  (x,outer,zz),G,20,True)
            bolt((x,outer+3,zz),10,'y',1,G,PIN,mirror=True)
        x,outer,zz=pt(-22,-26,-24)
        y0=rail_out(x)
        box('stud foot',(x-12,y0,zz-9),(x+12,outer+6,zz),CAST,G,2,True)
        turn('stud',(x,y0+12,zz),Z,[(-22,.1),(-22,4),(0,4),(0,.1)],PIN,14,True)
        turn('nut',(x,y0+12,zz),(0,0,-1),[(9,4.1),(9,8),(16,8),(16,4.1)],PIN,6,True)
        for a,b in [(-65,4),(33,-16)]:
            turn('cover boss',pt(a,15,b),y,[(0,.1),(0,8),(26,8),(27.94,7),(27.94,.1)],CAST,18,True)
    bleed(pt(6,14,-29),name)
    with part('AHC actuator cover, '+name,A,'estimated',100,out=(0,1,0)):
        # Flanged stone deflector with the bleed nipple accessible below.
        stations=[(-91,0),(-83,8),(-67,10),(-32,15),(12,23),(39,23),(48,16)]
        rim=[(40,-29),(43,-26),(43,23),(39,26),(27,28),
             (27,30),(40,28),(45,24),(45,-27),(41,-31),(29,-33),(29,-31)]
        loft('stone shield',[[pt(a,b,c+15-e) for b,c in rim] for a,e in stations],
             DARK,G,mirror=True)
        for a,b in [(-65,4),(33,-16)]:
            turn('cover washer',pt(a,45,b),y,[(0,.1),(0,10),(1.2,10),(1.2,.1)],STEEL,18,True)
            turn('cover bolt',pt(a,46.2,b),y,[(0,.1),(0,8),(5.2,8),(5.2,.1)],PIN,6,True)
        tube('pressed bead',[pt(a,44.8,3-e*.66) for a,e in stations[1:-1]],1.7,DARK,G,8,True)
    chamber(name,co,cd,R,L)

def chamber(name,o,d,R,L):
    # RM000001DUE000X. The split ring goes on the gas chamber first,
    # then the O-ring. Independent meshes keep both visible on removal.
    along=lambda t,r,a:np.asarray(at(o,d,(t,r*math.cos(a),r*math.sin(a))))
    def rev(n,prof,k,col):turn(n,o,d,prof,col,k,True)
    with part('AHC globe O-ring, '+name,A,'estimated',100,out=(-1,0,0)):
        rev('seal',[(67.45+1.5*math.cos(t),13.8+1.62*math.sin(t))
                  for t in np.linspace(0,TAU,13)],40,RUBBER)
    with part('AHC globe backup ring, '+name,A,'estimated',100,out=(-1,0,0)):
        # Oblique split visible even when the neck is hidden.
        loft('split support',[[along(t,r,a+.033*(r-12.2)) for t,r in
             [(69.07,12.2),(70.31,12.2),(70.31,15.42),(69.07,15.42)]]
             for a in np.linspace(-.3,TAU-.345,46)],RING,G,mirror=True)
    with part('AHC globe, '+name,A,'estimated',100,out=d):
        # IH8MUD thread 442040, posts 19 to 20. The rear sample shows a
        # 26.5 mm neck, 24 mm collar and an apparent M22 x 1.5 thread.
        # Keep as visual estimates. Toyota specifies SST for removal.
        dark=mat('AHC chamber neck',(50,54,58),.71,.44)
        rev('gas chamber union',[(44,4.65),(44,9.6),(44.7,10.1),(60.3,10.1),
             (61.2,12),(70.5,12),(70.5,17.85),(77,17.85),(77,4.65)],32,dark)
        rev('neck flats',[(70.5,16.7),(70.5,20),(71.05,20.78),
            (76.6,20.78),(77.1,20.3),(77.1,16.7)],6,dark)
        # Continuous helical crest with tapered entry and exit.
        def thread(turn):
            x=45.12+1.5*turn
            rise=max(0,min(1,turn*2,(9.8-turn)*2))
            return [along(x+t,r,turn*TAU) for t,r in
                    ((-.61,10),(-.095,10.14+.86*rise),(.095,10.14+.86*rise),(.61,10))]
        loft('rolled thread',[thread(t) for t in np.linspace(0,9.8,240)],PIN,G,mirror=True)
        # Side silhouette scaled from the rear part and its caliper.
        # The front is visibly smaller. Its envelope is approximate.
        z0=76.9
        face=lambda x:z0+L*x/101.6
        radius=lambda x:R*x/64
        ahead=[(0,21.7),(1.5,24.4),(5.2,29.4),(11.4,38.1),(17.1,45),
               (24.6,50.4),(32.8,55.9),(41.2,60.5),(50.9,62.8),(56.5,63.7),
               (60.3,64),(64.6,63.65),(67.8,63.15),(68.6,62.7),(69.1,62)]
        back=[(68.4,61.9),(69.6,61.7),(73.2,59),(79.4,54),(86.3,47.5),
              (92.7,38),(98.3,25),(100.5,15),(101.4,8),(101.6,5)]
        # A tiny central end ring collapses in a 16-bit position buffer.
        def shell(n,p):
            rev(n,[(face(p[0][0]),.95)]+[(face(t),radius(r))for t,r in p]+
                [(face(p[-1][0]),.95)],48,SHELL)
        shell('lower half',ahead)
        shell('upper half',back)
        rev('seam',[(face(x),radius(r))for x,r in
            ((67.9,61.6),(67.9,63.2),(68.45,63.65),(69.35,63.58),
             (69.9,62.95),(69.9,61.6))],48,dark)
        rev('gas fill point',[(face(100.9),.8),(face(100.9),6.2),
            (face(102.2),6.2),(face(103.4),5.25),(face(103.4),.8)],24,BLACK)
        # Curved label and two dark borders. The shell stays closed.
        def band(a,b,s,e,lift,col):
            q=np.linspace(s,e,11)
            tt,rr=zip(*back)
            loft('chamber label',[[along(face(x)+lift,radius(r)+lift,t)
                  for x,r in zip(q,np.interp(q,tt,rr))]
                 for t in np.linspace(a,b,max(2,int((b-a)*9)))],
                 col,G,closed=False,caps=False,mirror=True)
        band(.014,TAU-.014,76.7,95.2,.24,TAG)
        for t in (77.1,94.3):band(.055,TAU-.055,t,t+.33,.42,CAST)
        for a in (.08,math.pi):band(a,a+.022,77.55,94.25,.43,CAST)

def central():
    x,y,z=h.ACC
    with part('AHC height control accumulator',A,'estimated',100,out=(0,1,0)):
        # Free-piston accumulator and normally closed solenoid, NCF p.101.
        def drum(n,pr,col,k=36):
            # Give the flat end faces a broad center disk. Tiny facets
            # at the axis can disappear when packing an entire cylinder.
            return turn(n,h.ACC,X,[(t,max(.8,r)) for t,r in pr],col,k)
        drum('solenoid',[(8,.1),(8,16),(12,22),(37,22),(38,25),
                         (44,25),(44,.1)],BLACK)
        drum('solenoid lip',[(12,21),(14,23),(17,23),(18,21)],INS)
        box('plug socket',(x+6.3,y-12,z-9),(x+15,y+12,z+9),INS,G,3)
        inlet=drum('inlet housing',[(38,.1),(38,27),(44,31),(58,32),
             (71,41),(74,42),(74,.1)],CAST)
        for q in h.ACP.values():
            turn('port',q,Z,[(-31,.1),(-31,11),(-4,11),(-3,10),(0,10),(0,.1)],CAST,20)
        drum('cylinder',[(68,.1),(68,44),(71,47),(74,48),(327,48),
              (333,46.5),(336,42),(336,.1)],SHELL,44)
        for a in (74,326):
            drum('end bead',[(a,47.6),(a+2,49),(a+4,49),(a+5,47.4)],SHELL,44)
        drum('end cap',[(334,.1),(334,44),(337,44),(342,42),(343,25),
              (345,21),(345,13),(357,13),(357,.1)],CAST)
        drum('cap flats',[(353,.1),(353,16),(366,16),(366,.1)],CAST,6)
        drum('fill cap',[(366,.1),(366,11.9),(368,11.9),(368,.1)],BLACK,22)
        def panel(a,b,l,r,col):
            rr=48.36 if col==GOLD else 48.62
            loft('AHC label', [[(x+i,y+rr*math.cos(t),z+rr*math.sin(t)) for i in (a,b)]
                for t in np.linspace(l,r,21)],col,G,closed=False,caps=False)
        panel(128,261,-.84,.36,GOLD)
        for a in (-.77,-.61,.27):
            panel(132,257,a,a+.022,DARK)
        for t,off in ((52,-30),(318,-38)):
            y0=rail_out(x+t)
            # Follow the tapered face of the frame rail under each foot.
            for name,bottom,top,lip in (('bracket',-35,36,False),
                                        ('bracket foot',-45,45,True)):
                rows=[]
                for q in np.linspace(x+t-15,x+t+15,5):
                    rail=rail_out(q)+.22
                    high=rail+5 if lip else y+off
                    rows.append([(q,r,z+j) for r,j in
                               ((rail,bottom),(high,bottom),(high,top),(rail,top))])
                loft(name,rows,CAST,G)
            for j in (-32,32):
                p=(x+t,y0+6,z+j)
                if j<0 and t==52:
                    turn('stud',p,Y,[(-5,.1),(-5,4),(16,4),(16,.1)],PIN,18)
                    turn('retaining nut',p,Y,[(0,4.2),(0,8),(8,8),(8,4.2)],PIN,6)
                else:bolt(p,10,'y',1,G,PIN)
        bleed_seat((x+53,y+16,z-37),[inlet],False)
    bleed((x+53,y+16,z-37),'accumulator',False)
    control_valve()

def control_valve():
    # RM0010U RM000001DTW000X. Four upper tubes and a forward side
    # union. The two middle ports sit farther outboard on 48940-60010.
    # The plate does not number the lines. Identify them on the truck.
    from lc_plenum import drill
    from lc_frame import sect,XF,K,hy
    from lc_connectors import centers
    x,y,z=h.VAL
    seal_plane=y-4.05
    def inner(t):return hy(sect(1260+(t-XF)/K)[1])
    def socket(p,w,t,direction,col):
        u=X
        v=Z if direction<0 else (0,0,-1)
        f=frame(p,u,v)
        # Molded, rounded shell and a stepped latch catch.
        collar(f,'C36',0,t,w,18,3.4,col)
        collar(f,'C36',t-1.55,t,w+.7,18.65,3.6,col)
        loft('lock',[[f(a,b,c)for b,c in
              ((8.5,1.5),(10,2),(11.4,5),(11.4,6),(8.5,6))]
              for a in (-4.2,4.2)],col,G)
    with part('AHC control valve assembly',A,'estimated',80,
              'Three holder nuts','5.5',out=(0,-1,0)):
        # Machined aluminum, shallow recess between the four ports.
        casting=box('manifold',(x-62,y-4,z-32),(x+62,y+34,z+27.5),DIE,G,3.2)
        drill(box('recess',(x-34,y-7,z+17.5),(x+34,y+6,z+30.5),
            DIE,G,2),casting)
        for a in (-11,11):
            drill(tube('socket',[(x+a,y+.5,z+15),(x+a,y+.5,z+22)],
                3.2,DIE,G,16),casting)
        for a in (-1,1):
            # Two threaded bores and raised register pads on the back.
            q=(x+a*40,y+34,z-1)
            turn('register',q,Y,[(-1,4.2),(-1,10),(2,10),(3,9),(3,4.2)],DIE,20)
            drill(tube('socket',[(q[0],y+17,q[2]),(q[0],y+40,q[2])],
                 4.2,DIE,G,16),casting)
            box('rib',(x+a*32-7,y+32,z-20),(x+a*32+7,y+37,z+24),DIE,G,2.2)
        for k,p in h.VP.items():
            d=(-1,0,0) if k=='supply' else Z
            q=np.array(p);u=np.array(d)
            turn('seat',p,d,[(-5,4.85),(-5,9),(-1.45,9),(-.12,8.35),
                  (-.12,4.85)],DIE,24)
            drill(tube('gallery',[q+u*3,q-u*18],4.85,DIE,G,22),casting)
        # The opposing holders sit on opposite sides of the block.
        for s,b in ((1,-17),(1,13),(-1,11)):
            u=s,0,0
            p=x+s*62,y+18,z+b
            turn('cushion bolt',p,u,[(0,.1),(0,8.3),(3.5,8.3),
                 (4,4.7),(18.7,4.7),(18.7,.1)],PIN,22)
            turn('cushion',p,u,[(4.1,4.8),(4.1,10.7),(5.4,11.1),
                 (17.3,11.1),(18.7,10.7),(18.7,4.8)],RUBBER,24)
            for i in range(10):
                off=np.array([0,11.1*math.cos(i*TAU/10),11.1*math.sin(i*TAU/10)])
                tube('rib',[np.array(p)+off+[s*t,0,0] for t in (5.2,11)],
                      .81,INS,G,8)
            turn('holder',p,u,[(10,12.1),(10,14.25),(11.4,14.25),
                 (12,13.5),(21,13.4),(22.5,12.5),(23.4,11.2),
                 (23.4,4.9),(19.1,4.9),(19.1,12.1)],CAST,24)
            turn('pin',p,u,[(17,.1),(17,3.1),(36.8,3.1),(37.6,2.6),
                 (37.6,.1)],PIN,18)
            turn('washer',p,u,[(27,3.2),(27,8.3),(28.2,8.3),
                 (28.2,3.2)],PIN,18)
            turn('nut',p,u,[(28.3,3.25),(28.3,6.45),(33.5,6.45),
                 (34,6.1),(34,3.25)],PIN,6)
        # Bent steel hanger has two open slots aft, one forward. The
        # holder shafts slide into them from the inboard face.
        for s,iz in ((-1,(11,)),(1,(-17,13))):
            outline=([(39,-32),(12,-32),(6,-27)] if s>0 else
                     [(39,-17),(34,-14),(29,-6),(10,-6),(6,-2)])
            for v in iz:
                outline.extend([(6,v-5),(8,v-3.8),(18,v-3.8),
                     (21,v-2.6),(22,v),(21,v+2.6),(18,v+3.8),
                     (8,v+3.8),(6,v+5)])
            outline.extend([(6,22),(11,27),(40,27),(44,23),(44,-27)])
            loft('mounting ear',[[(x+s*t,y+a,z+b) for a,b in outline]
                 for t in (85.6,88.85)],CAST,G)
        outline=[(-105,-23),(-91,-30),(-50,-30),(-44,-26),
             (-25,-26),(-18,-29),(0,-29),(17,-24),(26,-28),
             (92,-28),(104,-14),(104,11),(93,22),(56,23),
             (51,27),(-44,27),(-52,23),(-92,23),(-105,11)]
        base=loft('bracket',[[(x+a,y+t,z+b)for a,b in outline]
             for t in (41,44.3)],CAST,G)
        drill(tube('opening',[(x,y+38,z),(x,y+49,z)],12,CAST,G,26),base)
        for a in (-66,65):
            q=(x+a,y+40.8,z+1)
            # Seat follows the taper of the rail across the whole pad.
            box0=loft('standoff',[[(t,r,b) for r,b in
                   ((y+43, z-15),(inner(t)-.28,z-15),
                    (inner(t)-.28,z+17),(y+43,z+17))]
                   for t in (x+a-12,x+a+12)],CAST,G)
            drill(tube('bore',[(x+a,y+38,z+1),(x+a,inner(x+a)+6,z+1)],
                  4.3,CAST,G,18),base,box0)
            turn('thread',q,Y,[(0,.1),(0,4),(inner(x+a)-q[1]-1.2,4),
                  (inner(x+a)-q[1]-1.2,.1)],PIN,16)
            bolt(q,8,'y',-1,G,PIN,'frame attachment')
        # Inside the cover, four solenoids feed the five-way C36 header.
        for i,a in enumerate((43,14.5,-14.5,-43)):
            p=x+a,y-4,z-2
            box('coil',(x+a-12,y-28,z-14),(x+a+12,y-4,z+10),INS,G,2)
            turn('solenoid',p,(0,-1,0),[(0,.1),(0,12),(4,12),(4,10),
                 (24,10),(25,8),(27,8),(28,7),(28,.1)],DIE,22)
            turn('solenoid head',p,(0,-1,0),[(28,.1),(28,6),(29,6),
                 (29,.1)],CAST,22)
            turn('end',p,(0,-1,0),[(29,.1),(29,4.1),(30,4.1),(30,.1)],PIN,6)
            box('tab',(x+a-4,y-19,z-19),(x+a+4,y-11,z-11),BLACK,G,1)
            tube('coil lug',[(x+a,y-13,z-12),(x+a,y-14,z-21),
                 (x+8-i*5,y-19,z-23)],1.8,INS,G,7)
        box('contacts',(x-17,y-30,z-27),(x+17,y-13,z-16),BLACK,G,1.6)
        pts,_=centers('C36',20,14)
        for a,b in pts:
            box('blade',(x+a-1.1,y-34.5,z-16+b-.55),
                (x+a+1.1,y-26,z-16+b+.55),BRASS,G,.32)
    def hoop(n,w,y1,y2,col):
        rim=rrect(x-62,x+62,z-32,z+28,6,5)
        inner=rrect(x-62+w,x+62-w,z-32+w,z+28-w,6-w,5)
        sections=[[(i,y1,k),(i,y2,k),(j,y2,l),(j,y1,l)]for (i,k),(j,l)in zip(rim,inner)]
        loft(n,sections+sections[:1],col,G,caps=False)
    with part('AHC control valve gasket',A,'estimated',80,out=(0,-1,0)):
        hoop('packing',3,seal_plane,y-5.75,RUBBER)
    with part('AHC control valve cover',A,'estimated',80,
              'Four screws, renew gasket','4.4',out=(0,-1,0)):
        # Hollow case and flange with four recessed screw seats.
        hoop('flange',3.5,y-5.88,y-8.8,BLACK)
        hoop('shell',2,y-8.7,y-36.9,BLACK)
        box('lid',(x-61,y-40,z-32),(x+61,y-36.65,z+28),BLACK,G,1.5)
        for a in (-59,59):
            for b in (-29,25):
                p=x+a,y-18,z+b
                turn('ear',p,Y,[(0,2.7),(0,6.35),(12,6.35),(12,2.7)],BLACK,20)
                turn('shoulder',p,Y,[(-1,2.7),(-1,5.7),(0,5.7),(0,2.7)],CAST,20)
                bolt((x+a,y-19.1,z+b),5,'y',-1,G,PIN)
                turn('thread',p,Y,[(-1.1,.1),(-1.1,2.45),(12.05,2.45),
                      (12.05,.1)],PIN,16)
        socket((x,y-39,z-16),25,7.65,-1,INS)
        for a in (-1,1):
            turn('dimple',(x+a*32,y-40,z-3),(0,-1,0),[(0,.1),(0,1.9),
                  (.35,1.85),(.35,.1)],INS,14)

def branch(code,p,d,depth,w,height):
    # Mated housing. Each named harness owns its detachable half.
    d=h.unit(d)
    u=h.unit(np.cross(Y if abs(d[2])>.95 else Z,d))
    v=np.cross(d,u)
    f=frame(p,u,v)
    for a,b,s,col in [(-1,-.76,1,LOCK),(-.76,-.65,.91,SEAL),
                       (-.66,-.53,1,LOCK),(-.53,-.13,.93,INS),(-.14,0,.88,LOCK)]:
        collar(f,code,a*depth,b*depth,w*s,height*s,min(3,height*.18),col)
    blank(f,code,w*.77,height*.75,.07)
    loft('latch',[[f(a,height*.4+b,c*depth) for b,c in
        [(0,-.74),(2,-.7),(3.4,-.38),(3.4,-.13),(1.7,-.13),(1.5,-.38),(0,-.44)]]
        for a in (-w*.18,w*.18)],INS,G)
    n=1 if code=='P8' else 2
    for a in np.linspace(-.24,.24,n) if n>1 else [0]:
        tube('seal',[f(a*w,0,.1),f(a*w*.8,0,1.8),f(a*w*.17,0,3.6)],
             1.37,INS,G,8)
def harness(n,N):
    if n in ('Frame No.2 wire','Frame No.3 wire'):
        import lc_damper_plug
        left=n=='Frame No.2 wire'
        for code,key,d in (('D29','AFL',h.FD),('D31','ARL',h.RD)) if left else (
                ('D30','AFR',(1,-.2,0)),('D32','ARR',h.RD)):
            lc_damper_plug.plug(code,N[key],-np.array(d))
        if left:
            branch('A58',N['AS'],(-1,0,0),17,20,16)
            branch('C36',N['CV'],(0,-1,0),19,23,17)
    elif n=='Floor No.1 wire':branch('P8',N['P8'],(-1,0,0),15,10,10)

def slotted(front,m=None):
    """Work from the arm, which moves independently of the sensor body."""
    from lc_brakes import slab
    if front:
        x,y,z=112,511,725
        outer=rrect(x-14,x+13,z-23,z+20,5)
        box('bracket web',(54,y,z-8),(x-12,y+4,z+7),CAST,G,1,True)
        box('folded edge',(54,y+3,z-9),(x-12,y+10,z-6),CAST,G,1,True)
    else:
        assert abs(m[0]-2711.52)<.3
        x,y,z=m[0],m[1]-55,512
        outer=rrect(x-14,x+14,z-22,z+21,5)
        box('sensor foot',(x-14,y+3,z-22),(x+14,m[1]-13,z-18),CAST,G,1,'L')
    slot=rrect(x-3.7,x+3.7,z-14,z+14,3.65,6)
    slab('sensor bracket',np.array(outer),[np.array(slot)],y,y+4,CAST,.45,True if front else 'L')

def ball(x,y,z,sign,mirror):
    p=x,y,z
    d=(0,sign,0)
    def rev(n,pr,m,k=20):turn(n,p,d,pr,m,k,mirror)
    rev('eye',[(-6,.1),(-6,6.5),(-4,9),(3,9),(5,8),(6,5),(6,.1)],PIN)
    rev('joint',[(-6.5,.1),(-6.5,5),(-6,6.5),(-5,6),(-5,.1)],CAST)
    rev('dust boot',[(4,.1),(4,7.5),(5,8),(6.2,8),(6.5,6.8),(7.24,6.5),
          (7.58,5.2),(7.58,.1)],RUBBER)
    rev('stud',[(6,.1),(6,2.96),(22,2.96),(22,.1)],PIN,14)
    rev('washer',[(12.46,3),(12.46,7.7),(13.96,7.7),(13.96,3)],PIN)
    rev('link nut',[(14.06,3),(14.06,6.3),(19.2,6.3),(19.2,3)],PIN,6)
    for t in np.linspace(19.4,21.5,3):
        rev('thread',[(t,2.95),(t+.3,3.25),(t+.6,2.95)],PIN,14)

def sensors():
    from lc_brakes import slab,ring
    with part('AHC height sensor, front',A,'estimated',60,out=(0,1,0)):
        # Light-colored cap, offset pivot, triangular 3-way receptacle,
        # two mounting ears and two nuts on the screw-adjustable link.
        x,z=232,532
        plate=rrect(x-32,x+45,z-28,z+27,6)
        # The rail widens along this span. Match both lands to its
        # slope at the inner face of the sensor foot.
        slab('sensor support',np.array(plate),[ring((a,z),4.6,20) for a in (208,269)],465.1,469,CAST,.6,True)
        for a in (208,269):
            section=[]
            for r,flat in ((4.53,False),(8.14,False),(8.14,True),(4.53,True)):
                loop=[]
                for t in np.linspace(0,TAU,24,endpoint=False):
                    x1=a+r*math.cos(t)
                    loop.append((x1,465.24 if flat else rail_out(x1)+.41,z+r*math.sin(t)))
                section.append(loop)
            loft('sensor foot',section+section[:1],CAST,G,caps=False,mirror=True)
            bolt((a,469.18,z),8,'y',1,G,PIN,mirror=True)
            turn('shank',(a,469.31,z),(0,-1,0),[(0,.1),(0,3.85),(28,3.85),(28,.1)],PIN,20,True)
        box('pedestal',(218,468,514),(255,474,550),CAST,G,2,True)
        box('case',(212,474,510),(261,490,552),INS,G,5,True)
        box('joint',(212,489,510),(261,490.8,552),SEAL,G,.6,True)
        box('sensor lid',(212,490.6,510),(261,494,552),PA,G,1.5,True)
        for a,b in ((219,516),(219,546),(254,516),(254,546)):
            bolt((a,494,b),3,'y',1,G,PIN,mirror=True)
        p=(x,494,z)
        turn('pivot',p,Y,[(0,.1),(0,13),(2,13),(3,9),(5,9),(6,6),
             (15,5),(15,.1)],CAST,26,True)
        import lc_height_plugs
        lc_height_plugs.receiver(True)
        arm=[(103,511),(108,504),(119,504),(228,522),(241,529),(243,535),
             (237,542),(225,542),(167,530),(112,520)]
        slab('sensor arm',np.array(arm),[ring((232,532),5.5,18),ring((112,512),3.4,16)],
             499,503,CAST,.8,True)
        tube('pressing',[(133,503,516),(201,503,528)],1.8,CAST,G,10,True)
        turn('retainer',p,Y,[(9,.1),(9,8),(10,8),(11,7),(14,7),(14,.1)],PIN,6,True)
        ball(112,510.9,512,-1,True)
        ball(112,502.85,725,1,True)
        u=np.array((112,510.9,512))
        v=np.array((112,502.85,725))
        d=h.unit(v-u)
        turn('shaft',u,d,[(6,.1),(6,5.1),(22,4.7),(27,4),(186,4),(192,4.6),
             (206,5.1),(206,.1)],PIN,16,True)
        turn('adjuster',u,d,[(76,4),(76,6),(81,7),(134,7),(138,6),(138,4)],STEEL,6,True)
        for t in (68.7,138):
            turn('lock nut',u,d,[(t,4),(t,7.45),(t+7.2,7.45),(t+7.2,4)],PIN,6,True)
        for t in list(np.arange(53,68,1.38))+list(np.arange(146,162,1.38)):
            turn('thread',u,d,[(t,3.95),(t+.46,4.46),(t+.9,3.95)],PIN,12,True)
    with part('AHC height sensor, rear',A,'estimated',200,out=(0,0,-1)):
        # One sensor on the crossmember. RM000001DUL000X step 2(c)
        # identifies the link attachment as the left upper control arm.
        box('standoff',(2596.91,228,546),(2606.5,260,590),CAST,G,2)
        box('bracket',(2606,219,535),(2610,266,596),CAST,G,2)
        box('leg',(2608,262,540),(2664,266,592),CAST,G,1)
        for b in (548,582):bolt((2610,233,b),10,'x',1,G,PIN)
        box('case',(2619,247,544),(2664,262,588),INS,G,5)
        box('sensor lid',(2619,242,544),(2664,247,588),PA,G,2)
        for a,b in ((2626,550),(2626,581),(2657,550),(2657,581)):
            bolt((a,242,b),3,'y',-1,G,PIN)
        lc_height_plugs.receiver(False)
        p=(2640,242,566)
        turn('pivot',p,(0,-1,0),[(0,.1),(0,13),(3,13),(4,8),(17,6),(17,.1)],CAST,24)
        slab('sensor arm',np.array([(2629,565),(2633,557),(2712,552),(2721,556),(2719,566),
             (2709,568),(2636,576)]),[ring((2640,566),5,14),ring((2711.5,560),3.3,14)],
             222,226,CAST,.6,False)
        turn('retainer',p,(0,-1,0),[(20,.1),(20,8),(21,8),(21,7),(26,7),(26,.1)],PIN,6)
        tube('pressing',[(2653,222,565),(2699,222,561)],1.7,CAST,G,10)
        ball(2711.5,234,560,-1,False)
        ball(2711.5,234,512,1,False)
        turn('link',(2711.5,234,512),Z,[(6,.1),(6,5.1),(12,4),(37,4),
             (42,5.1),(42,.1)],PIN,16)
        for t in (527,535):
            turn('flats',(2711.5,234,t),Z,[(0,3.95),(0,5.6),(6.7,5.6),(6.7,3.95)],PIN,6)

def bore_seat(seats,front):
    """Local hole for the stem in the horizontal spring/shock tower plate."""
    import lc_lib,lc_points
    from lc_rig import HP
    c=HP['st' if front else 'rst']
    d=h.unit(c-HP['sb' if front else 'rsb'])
    rc=c+[0,0,lc_points.drop(c[0])]
    r=13 if front else 34
    tool=turn('stem bore',rc,d if front else Z,[(-41,.1),(-41,r),
           (41,r),(41,.1)],STEEL,40,True)
    if not front:
        # Form the tilted landing in the rear tower. A flat plate cuts
        # through both rubber pads at the rear shock's installed angle.
        u=h.unit(np.cross(d,Y))
        v=np.cross(d,u)
        rings=[]
        # Pre-compensate the frame datum slope so the landing is
        # normal to the installed shock axis. Under the bent retainer
        # tongue a local recess clears the return at the outer edge.
        # Flare the seat toward the rim for the angular travel of the
        # two rigid retainers around the compressible pads.
        tongue=h.unit(np.cross(d,X))
        phase=math.atan2(np.dot(tongue,v),np.dot(tongue,u))
        angles=np.linspace(.21,TAU-.21,40).tolist()
        def installed(a):
            return a+[0,0,lc_points.drop(a[0])-lc_points.drop(c[0])]
        for t in [-.17,.17,*angles,TAU-.17]:
            a=phase+t
            q=u*math.cos(a)+v*math.sin(a)
            w=h.unit([q[0],q[1],0])
            def at(r,z):
                return installed(rc+r*q+z*d)
            land=.78 if math.cos(t)>math.cos(.18) else 2.83
            rings.append([at(12.7,4.05),at(21,3.32),at(23,land),at(27.5,land),
                rc+34.3*w+[0,0,3.9],rc+34.3*w-[0,0,3.9],
                at(27.5,-3.55),at(12.7,-4.63)])
        loft('sloping seat',rings,CAST,G,mirror=True,caps=False)
    for obj,cutter in zip(seats,tool):
        cutter.name='cutter'
        lc_lib.TOOLS.append(cutter)
        del cutter['pid']
        mod=obj.modifiers.new('shock mounting hole','BOOLEAN')
        mod.operation='DIFFERENCE'
        mod.solver='EXACT'
        mod.object=cutter

def shock_top(c,d,front):
    """2006 AHC plate. The upper isolator carries both flange bolts.
    The shock stem nut fits in the center, under the pressure connection.
    """
    side='Front' if front else 'Rear'
    top=41 if front else 44
    gap=5.6 if front else 5.15
    u=h.unit(np.cross(d,X))
    def rev(n,pr,col,k=28):turn(n,c,d,pr,col,k,True)
    # In the parent shock PID. Leave the top few mm open for the fitting.
    rev('hollow stem',[(-54,4),(-54,8),(top-11,8),(top-11,7.7),(top-5,7.7),
             (top-4,6.8),(top-4,4)],PIN)
    for t in range(top-14,top-6,2):
        rev('thread',[(t,7.9),(t+.63,8.5),(t+1.6,7.9)],STEEL,16)
    with part(side+' shock lower cushion',side+' suspension','estimated',16,out=-d):
        rev('retainer',[(-27,8.2),(-27,23),(-25,26),(-21,26),
             (-21,24.7),(-24.7,23),(-24.7,8.2)],CAST)
        lip=-3.02 if front else -8.45
        # Two flats on the 90948-01075 / 01078 stem bore.
        v=np.cross(u,d)
        def bore(a,j):
            return c+d*j+9.6*u*math.cos(a)+v*np.clip(9.6*math.sin(a),-8.15,8.15)
        def surface(a):
            r=u*math.cos(a)+v*math.sin(a)
            return [bore(a,-24.7)]+[c+d*j+r*r0 for j,r0 in
                [(-24.7,20),(-23.8,23),(lip-4,23.5),(lip,21),(lip,11),(-1,11)]]+[bore(a,-1)]
        loft('lower pad',[surface(a) for a in np.linspace(0,TAU,33)],RUBBER,G,
             mirror=True,caps=False)
        if not front:
            rev('upper lip',[(-8.3,12),(-8.3,23),(-9.1,25),
                 (-6,25),(-5.8,12)],CAST)
    with part(side+' shock upper cushion',side+' suspension','estimated',16,out=d):
        rev('retainer',[(gap,10.6),(gap,24.2),(gap+.8,26),(gap+4,26),
             (gap+4,24.1),(gap+2.3,23),(gap+2.3,10.6)],CAST)
        tab=c+u*25
        loft('retainer tab',[[tab+a*np.cross(d,u)+d*b+q*u for b,q in
            ((gap+2,0),(gap+2,2),(gap-2,2),(gap-2,.2))] for a in (-3.4,3.4)],CAST,G,mirror=True)
        rev('upper pad',[(.5,8.2),(.5,10.4),(gap+2.25,10.4),(gap+2.25,22),
             (gap+4,23.8),(top-18,23.8),(top-16,22),(top-16,8.2)],URETHANE if front else RUBBER)
        rev('upper plate',[(top-16,8.65),(top-16,23.8),
             (top-13.2,25),(top-10,22),(top-10,17),(top-14.2,15.4),(top-14.2,8.65)],CAST)
        for s in (-1,1):
            turn('flange ear',c+u*24.4*s,d,[(top-15,4.4),(top-15,8.8),
                 (top-1,8.8),(top-.11,7.7),(top-.11,4.4)],CAST,20,True)
        rev('spigot seat',[(top-4.97,8.8),(top-4.97,16.2),(top-.26,16.2),
             (top-.26,8.8)],CAST)
    with part(side+' shock top nut',side+' suspension','estimated',20,out=d):
        rev('flange nut',[(top-14.2,8.55),(top-14.2,14.6),(top-12.4,14.6),
             (top-12.4,8.55)],PIN)
        rev('top nut',[(top-12.4,10),(top-12.4,13.3),(top-5.3,13.3),
             (top-5.3,10)],PIN,6)

def hose_head(n,e):
    # Same reference point as the shock, before the frame is set at N.
    # Compensate for the small longitudinal rake in lc_parts.lower.
    import lc_points
    from lc_rig import HP
    front='front' in n
    s=1 if n.endswith(' L') else -1
    m=np.array((1,s,1))
    c=HP['st' if front else 'rst']
    d=h.unit(c-HP['sb' if front else 'rsb'])
    u=h.unit(np.cross(d,X))*m
    d*=m
    top=41 if front else 44
    assert np.linalg.norm(e-[0,0,lc_points.drop(e[0])]-c*m-top*d)<.08
    d[2]+=lc_points.drop(d[0])-lc_points.drop(0)
    def rev(k,pr,col,count=22):turn(k,e,d,pr,col,count)
    rev('hose union',[(-3.8,3.65),(-3.8,5.5),(0,5.5),(0,16.4),(6.1,16.4),
          (8,12),(12,10),(12,8),(19,8),(19,6.7),(1,6.7),(1,3.65)],DIE)
    rev('swage',[(15,6.52),(15,9.5),(21,9.5),(21,6.52)],PIN)
    for side in (-1,1):
        p=e+side*u*24.4
        turn('hold-down ear',p,d,[(.24,4.36),(.24,10.6),(5.8,10.6),(5.8,4.36)],DIE,20)
        turn('bolt',p,d,[(-9.1,.1),(-9.1,3.6),(5.8,3.6),(5.8,7.4),(6.8,7.4),(6.8,.1)],PIN,16)
        turn('head',p,d,[(6.8,.1),(6.8,6.9),(11.7,6.9),(11.7,.1)],PIN,6)
    tag=n.split(', ')[1]
    with part('AHC hose O-ring, '+tag,A,'estimated',35,out=d):
        rev('hose seal',[(-1.22+1.13*math.cos(t),6.91+1.36*math.sin(t))
                     for t in np.linspace(0,TAU,13)],RUBBER,28)
    with part('AHC hose backup ring, '+tag,A,'estimated',35,out=d):
        rev('hose backup',[(-3.84,5.56),(-3.84,8.12),(-2.48,8.12),(-2.48,5.56)],RING,26)
