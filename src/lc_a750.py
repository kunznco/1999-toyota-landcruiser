"""A750F casing, controls and service contacts. See RM0010U speed sensor,
transmission wire, valve body, fluid and transmission component illustrations.
Dimensions and paths are visual approximations on the lc_drive shaft datum.
No dimensions here are intended for machining or for filling the transmission.
"""
import math
import numpy as np
from lc_lib import part,lathe_x,lathe_v,loft,tube,pipe,box,bolt,fillet,cut
from lc_mat import mat,STEEL,SATIN,BLACK,DARK,ALLOY,BRASS,RUBBER
from lc_engine import HOSE,BOLT
from lc_frame import turn
from lc_drive import T0,CASE,D,UP,LE,P_,at_,slab,G,A,NT,SP2,E1,SOL
import lc_controls as ctl
from lc_year import Y99
CAST=mat('Transmission casting',(145,147,144),.7,.46)
RIB=mat('Cast webs',(172,176,171),.73,.39)
IRON=mat('Range selector pivot',(101,97,85),.63,.46)
INS=mat('Valve harness clip',(199,188,159),.06,.57)
ORANGE=mat('ATF sensor orange',(221,94,39),.2,.47)
BLUE=mat('ATF sensor blue',(54,106,158),.17,.53)
PAN=mat('Stamped transmission pan',(66,68,69),.36,.5)
GASKET=mat('Pan gasket',(63,56,49),.1,.73)
INSIDE=mat('Transmission passage',(49,44,38),.35,.64)
TRUNK=mat('Transmission loom',(62,58,51),.1,.65)
PLATE=mat('Valve body plates',(165,160,147),.78,.36)
CORK=mat('Filter medium',(143,122,91),.08,.71)
WS=mat('Plug stamping',(62,57,47),.63,.35)
FILL=(544,147,4)
OVER=(396,-91)
DRAIN=(544,53)
def radius(t):
    if t<130: return float(np.interp(t,[35.,130.],[183.6,168.]))
    return float(np.interp(t,*np.array(CASE).T))
def cylinder(n,p,d,r,h,m=CAST,seg=16):
    return turn(n,p,d,[(0,.1),(0,r),(h,r),(h,.1)],m,seg)
def hexhead(p,d,sz=10,h=5):
    cylinder('washer',p,d,sz*.75,1.4,STEEL)
    turn('bolt',p,d,[(1,.1),(1,sz*.577),(h,sz*.577),(h+.8,sz*.5),(h+.8,.1)],BOLT,6)
def web(stations,phi,thick=5):
    # Longitudinal truss, width measured along the circumference.
    rings=[]
    for t,h in stations:
        r=radius(t)
        rings.append([T0.p(t,r+rr,phi+w*thick/r)
          for rr,w in ((-2,-.65),(h,-.39),(h,.39),(-2,.65))])
    loft('gusset',rings,RIB,G,sharp=24)
def arc(t,r,a,b,w=4,h=7):
    loft('web',[[T0.p(t+d,r+e,k) for d,e in
       ((-w,-3),(-w*.7,h-1),(-w*.5,h),(w*.5,h),(w*.7,h-1),(w,-3))]
       for k in np.linspace(a,b,int(19*abs(b-a))+2)],CAST,G,sharp=34)
def casing(ci,co):
    # Engine, bellhousing, main body and rear adapter have distinct flange
    # stations. Keep the passage beneath the transmission wire retainers.
    # The front flange, bores and bolt lands are built on the engine axis in lc_bell.
    T0.ring([(161,149),(161,164),(171,165),(175,158),(176,144)],CAST,60)
    T0.ring([(177,144),(177,157),(183,157),(190,146),(190,140)],RIB,60)
    for k in range(10):
        phi=(k+.5)*math.tau/10
        p2=T0.p(176,153,phi)
        cylinder('ear',p2,D,11,17)
        hexhead(p2+D*17,D,14 if k not in (4,5) else 17,8)
        # Leave clearance for the right-front drive flange as the
        # high-pinion propeller yoke turns beside this bellhousing rib.
        h1,h2 = (5,7) if k==6 else (12,18)
        web([(37,4),(47,h1),(66,h2),(135,13),(160,10)],phi,8)
        if k not in (4,5):
            web([(61,1),(128,7),(160,3)],phi-.15,5)
    for a in (-1,1):
        arc(93,radius(93),*sorted((a*.43,a*2.71)))
        for ang in (.43,.97,1.42,1.96):
            web([(187,4),(225,8),(286,7),(406,6),(550,6),(594,4)],ang*a,4.5)
        for ang in (.66,1.3,2.03,2.68):
            web([(607,15),(628,13),(674,6),(687,15)],ang*a,6)
        # Flange lugs and the narrow stiffeners above the oil pan.
        for i,t in enumerate((207,275,337,400,462,524,582)):
            y=-132 if a<0 else 142
            cylinder('rail lug',at_(t,y,-146),UP,9,32,CAST,12)
            loft('rib',[[at_(s,y*a,d) for y,d in
                     [(118,-123),(r,-123),(r,-89),(122,-50),(115,-58)]]
                     for s,r in [(t-3,137),(t+3,137)]],CAST,G)
    for t in (204,286,344,421,494,584):
        arc(t,radius(t),-2.16,2.16,3.5,7)
    for t,r in ((591,131),(601,132),(684,132),(694,131)):
        T0.ring([(t-4,119),(t-4,r-2),(t-2,r),(t+4,r),(t+4,119)],CAST,56)
    for i in range(8):
        phi=i*math.tau/8+.16
        p=T0.p(585,128,phi)
        cylinder('rear lug',p,D,11,25,CAST,12)
        hexhead(p+D*25,D,14,7)
    # Machined supports for the upper cable clamps and breather.
    # Clear the clutch drums and brake packs inside the casting.
    for s in (217,323,456):
        slab('top rail',s,s+25,-81,20,radius(s)-6,radius(s)+2,4,CAST)
    p=at_(*FILL)
    turn('filler pad',p,-LE,[(0,11),(0,22),(6,23),(22,19),(22,11)],CAST,26)
    for g in (-1,1):
        loft('local web',[[p+D*a+LE*b+UP*c for a,b,c in
          ((15,-5,6*g),(75,-24,37*g),(74,-28,37*g),(15,-19,6*g))]
          for p in (at_(*FILL)-UP*2,at_(*FILL)+UP*2)],CAST,G)
    bosses((ci,co))
    for s,y,h in ((248,109,87),(304,127,54),(450,126,16),(476,126,14),
                  (350,-133,38),(394,-133,38),(443,-126,25),(421,130,-38)):
        d=LE*np.sign(y);p=at_(s,y,h)
        depth=max(3,abs(y)-122.5)
        turn('tapped boss',p,d,[(-depth,3.3),(-depth,9),(10,8),(11,7),(11,3.3)],CAST,14)
        cylinder('dark bore',p,d,3.4,5,BLACK,12)
    # Transmission wire and control shaft mounting lands.
    p=at_(323,127,-10)
    turn('shaft bearing',p,LE,[(-3,9),(-3,21),(11,22),(17,18),(17,9)],CAST,20)
    slab('switch seat',276,367,-143,-125,-44,29,7,CAST)
    # A750F breathes through a short tube assembly along its upper surface.
    # RM0000013F0002X step 54. Two strap screws plus a bolted,
    # O-ring sealed foot at the rear end of the breather.
    foot=at_(535,-12,131)
    turn('socket',foot,UP,[(-10,6.6),(-10,12),(0,10),(0,6.6)],CAST,24)
    cut(cylinder('vent bore',foot-UP*14,UP,6.6,16,CAST,24))
    cylinder('pad',foot-LE*21-UP*17,UP,8.3,17,CAST,20)
    with part('Transmission breather tube',A,'estimated',38,out=(0,0,1)):
        turn('stem',foot,UP,[(-9,4.12),(-9,5.5),(4,5.5),(4,4.12)],STEEL,18)
        turn('O-ring',foot,UP,[(-4,5.5),(-4,6.4),(-2,6.4),(-2,5.5)],DARK,20)
        for dy in (0,21):
            r=6.1 if not dy else 3.1
            turn('flange',foot-LE*dy,UP,[(.1,r),(.1,8.3),(3,8.3),(3,r)],STEEL,18)
        loft('bridge',[[foot+D*x-LE*y+UP*h for x,y in
             ((-4,5),(4,5),(4,16),(-4,16))] for h in (.12,3)],STEEL,G)
        hexhead(foot-LE*21+UP*3,UP)
        # The vent passes under the transmission wire where the harness
        # crosses the top of the case. Two steel straps locate the run.
        clips=[(229,-23,radius(217)+2),(330,-23,radius(323)+2)]
        a,b=[h+7.4 for s,y,h in clips]
        coords=[(535,-12,125),(535,-12,144),(486,-18,144),
                (390,-23,146),(343,-23,b),(327,-23,b),
                (311,-31,143.8),(299,-38,142.9),(289,-44,143.8),
                (283,-44,144.6),(273,-39,145.5),
                (250,-24,a),(218,-23,a),(201,-10,155),(190,1,161),
                (178,6,170),(150,9,177),(112,20,186),(94,24,191)]
        pts=[at_(*v) for v in coords]
        pipe('vent',pts,4.1,HOSE,G,12,False,6.5)
        for s,y,h in clips:
            q=at_(s,y,h)
            turn('retainer',q+UP*7.4,D,[(-4,4.3),(-4,6.35),(4,6.35),(4,4.3)],STEEL,22)
            loft('retainer foot',[[q+D*x+LE*j+UP*t
                  for x,j in ((-4,-3),(4,-3),(6.5,18),(4,23),(-4,23),(-6.5,18))]
                  for t in (.2,2.1)],STEEL,G)
            hexhead(q+LE*17+UP*2.1,UP)
        cylinder('cap',pts[-1],UP,8,13,DARK)

def service_plugs():
    p=at_(*FILL)
    with part('Transmission refill plug',A,'estimated',35,'new seal','39',(0,1,0)):
        # EPC 35015P / 35015Q. Fit the elastomer ring under the WS
        # refill plug. Do not confuse with the M14 case plug.
        turn('O-ring',p,LE,[(1.42+1.39*math.cos(t),10.5+1.46*math.sin(t))
             for t in np.linspace(0,math.tau,14)],RUBBER,32)
        turn('thread',p,LE,[(-14,.1),(-14,8.4),(3,8.4),(3,.1)],STEEL,22)
        for i in range(8):
            h=-13+i*1.55
            turn('thread',p,LE,[(h,8.35),(h+.61,9),(h+1.2,8.35)],STEEL,24)
        turn('flange',p,LE,[(2.8,7),(2.8,15.2),(4,15.4),(4.65,15),(4.65,7)],BOLT,36)
        turn('24 hex',p,LE,[(3,.1),(3,13.85),(10,13.85),(11,12),(11,.1)],BOLT,6)
        # 1999: the fluid is ATF D-II or Dexron III (OM60850U, part 8), so the plug has no WS mark
        if not Y99:ctl.label('WS',p+LE*11.56,7.1,16,WS,(1,0,0),UP,G)
    for name,(s,y),h in (('Transmission drain plug',DRAIN,10),('Transmission overflow plug',OVER,6)):
        p=at_(s,y,-238)
        with part(name,A,'estimated',38,'new gasket','20',(0,0,-1)):
            turn('gasket',p,-UP,[(0,6),(0,11),(1.4,11),(1.4,6)],STEEL,22)
            cylinder('thread',p,UP,5.5,10,STEEL)
            if h==10:
                hexhead(p-UP*1.25,-UP,14,8)
            else:
                turn('plug',p,-UP,[(1,.1),(1,9),(4,9),(6,7.8),(6,.1)],BOLT,22)
                cylinder('socket',p-UP*5.9,-UP,2.89,.35,BLACK,6)
                turn('socket lip',p,-UP,[(6,2.9),(6,3.4),(6.4,3.4),(6.4,2.9)],STEEL,6)
DIPH=mat('Dipstick handle',(226,96,36),.08,.5)
DIP=[(300,215,1082),(312,234,960),(327,242,810),(372,230,660),(425,196,555),(452,162,519)]
def dipstick():
    """1999: the 4-speed A343F has a fluid dipstick. Photos of a 1999 US truck show its orange pull ring behind the left rear
    corner of the engine cover, and owners say that the tube goes down to the front of the oil pan on the driver's side and that
    the fluid goes in through it. The 2006 A750F has none. The path of the tube is an estimate."""
    q=[P_(*v) for v in DIP];d=q[0]-q[1];d/=np.linalg.norm(d)
    with part('Transmission dipstick guide',A,'estimated',70,out=(0,0,1),move='Transmission dipstick'):
        pipe('guide tube',q,6.2,STEEL,G,12)
        turn('guide mouth',q[0],d,[(-9,6.2),(-9,7.6),(0,8.4),(0,6.2)],STEEL,20)
        e=q[-1]-q[-2];e/=np.linalg.norm(e)
        turn('guide flange',q[-1],e,[(-7,6.2),(-7,11),(-3,11),(-3,6.2)],STEEL,20)
    with part('Transmission dipstick',A,'estimated',70,out=(0,0,1)):
        turn('dipstick cap',q[0],d,[(.6,.1),(.6,9.6),(9,9.6),(11,7.5),(11,.1)],DIPH,22)
        c=q[0]+d*23;u=np.cross(d,(1,0,0));u/=np.linalg.norm(u)
        tube('pull ring',[c+13*(math.cos(t)*d+math.sin(t)*u) for t in np.linspace(0,math.tau,29)],2.7,DIPH,G,10,transport=True)
def skin(points,d):
    return [at_(s,y,d) for s,y in points]
def pan_outline(inset):
    # Clipped corners, peripheral rail and shallow draw into the sump.
    A=192+inset;B=600-inset;L=-137+inset;R=147-inset
    return fillet(np.array([(A,L+5),(A+17,L),(B-25,L),(B,L+19),(B,R-7),
              (B-18,R),(A+23,R),(A,R-26)],float),[9,11,13,15,9,10,15,14],5)
def sump():
    with part('Transmission oil pan',A,'estimated',31,out=(0,0,-1)):
        steps=[(30,-236),(28,-236),(22,-233),(18,-224),(15,-195),(13,-160),
               (11,-154),(0,-151),(0,-148),(12,-151),(15,-157),
               (17,-194),(20,-223),(24,-231),(28,-233),(30,-233)]
        loft('drawn steel',[skin(pan_outline(i),z) for i,z in steps],PAN,G,sharp=27)
        loft('gasket',[skin(pan_outline(i),z) for i,z in
            ((11,-150),(-.2,-148),(-.2,-146),(11,-146),(11,-150))],GASKET,G,caps=False)
        for y in (140,-130):
            for s in (218,273,335,398,462,526,575):
                hexhead(at_(s,y,-152),-UP,10,5.6)
        for s in (198,594):
            for y in (-74,0,81):hexhead(at_(s,y,-152),-UP,10,5.6)
        # Stiffening ribs on the bottom and pressed channels in the walls.
        for y in (82,66):
            pipe('sump rib',[at_(s,y,z) for s,z in
                  ((251,-234),(260,-237),(451,-237),(467,-234))],2.7,PAN,G,9)
        for s in (258,318,465,555):
            for sign in (-1,1):
                y=126*sign+5
                pipe('pressed rib',[at_(s,y,-161),at_(s,y,-181),at_(s,y-1.2*sign,-213),at_(s,y-13*sign,-234)],5,PAN,G,8)
        for s,y in (OVER,DRAIN):
            p=at_(s,y,-238)
            turn('port',p,UP,[(0,6),(0,14),(2.9,17),(5,14),(6,6)],PAN,24)
            # Bore through both skins, aligned to the plug and level tube.
            cut(cylinder('cutter',p-UP,UP,6.1,9,STEEL))
        p=at_(*OVER,-233)
        turn('overflow standpipe',p,UP,[(0,6),(0,11),(6,11),(9,8),(50,7.8),(51,7.5),(51,6)],BRASS,22)
    with part('Transmission oil pan magnets',A,'estimated',34,out=(0,0,1),move='Transmission oil pan'):
        # RM0000013F0002X step 49. Two forward pockets and two at center.
        for s,y in ((287,-37),(287,48),(375,5),(475,5)):
            slab('magnet',s-14,s+14,y-12,y+12,-233.1,-226,3,DARK)
    service_plugs()
    if Y99:dipstick()

def polygon(n,outline,zlo,zhi,m,r=6):
    path=fillet(np.array(outline,float),r,4) if r else outline
    return loft(n,[skin(path,d) for d in (zlo,zhi)],m,G,sharp=37)
def valve_body():
    # The four ears of the strainer register against cast bosses. Its
    # O-ring seals against a separate mating socket in the valve body.
    ears=((247,54),(247,-53),(422,-52),(443,53))
    # Land and channel details illustrate the valve casting. A relief at
    # the right edge keeps the overflow tube clear of the lower casting.
    upper=[(215,-105),(242,-110),(538,-111),(571,-98),(582,-57),
           (581,90),(563,102),(531,118),(243,119),(214,101)]
    plate=[(222,-97),(248,-102),(368,-101),(376,-80),(389,-71),(405,-72),
           (415,-84),(422,-104),(540,-104),(571,-86),(571,80),
           (533,109),(241,108),(222,95)]
    with part('Transmission valve body',A,'estimated',28,out=(0,0,-1),
              move='Transmission oil strainer; Transmission inner wire'):
        polygon('upper deck',upper,-158,-132,CAST)
        polygon('separator plate',upper,-160,-158,STEEL)
        polygon('lower casting',plate,-180,-160,RIB)
        for y0,y1,s,d,m in [(-59,50,260,13,10),(-69,66,292,12,7),(-67,65,329,12,7),
           (-72,72,354,10,6),(-64,80,382,11,5),(-66,82,410,10,7),
           (-85,105,440,9,6),(-84,109,476,12,12),(-83,103,511,10,8),(-92,96,544,12,6)]:
            c=at_(s,y0,-179)
            cylinder('valve bore',c,LE,d,y1-y0,PLATE,14)
            for t,sg in ((y0,-1),(y1,1)):
                for k in (0,10,17):
                    q=at_(s,t-sg*k,-179)
                    cylinder('land',q,LE*sg,d+1.9,4,CAST,14)
                cylinder('cap',at_(s,t,-179),LE*sg,d*.85,2.6,IRON,14)
            slab('bridge',s-d-1,s+d+1,-m,4,-191,-179,2,CAST)
        for z in (-93,-42,-18,17,55,87):
            segments=[(236,570)] if z>-71 else [(236,375),(424,570)]
            for a,b in segments:
                slab('gallery wall',a,b,z-2,z+2,-187,-177,1.5,CAST)
        # RM0000013CK003X fig.2. Nineteen attachment points. There are
        # differing shank lengths. The exploded drawing remains authoritative.
        seats=[(231,-99),(221,-44),(221,71),(228,94),(257,-90),
          (317,-96),(350,-93),(440,-97),(546,-93),(561,-40),
          (561,7),(556,82),(520,93),(455,87),(430,102),(364,98),
          (309,91),(282,95),(256,95)]
        for s,y in seats:
            p=at_(s,y,-185.3 if s in (309,440,520) else -190)
            cylinder('boss',p,UP,9,20,CAST)
            hexhead(p,-UP,10,6)
        for s,y in [(239,-9),(232,22),(235,51),(516,34)]:
            p=at_(s,y,-188)
            turn('plug',p,-UP,[(-11,.1),(-11,12),(1,14),(3,12),(3,.1)],STEEL,16)
        for s,y in ((276,12),(371,-6),(521,-28)):
            turn('drum seal',at_(s,y,-132),UP,[(0,7),(0,11),(3,11),(3,7)],RUBBER,14)
        # Manual spool, slot, pin and detent drive.
        cylinder('manual spool',at_(210,-88,-155),D,9,118,STEEL)
        cylinder('link pin',at_(320,-88,-153),UP,6,30,STEEL)
        for y in (-97,-79):
            slab('drive fork',309,338,y-2,y+2,-162,-135,2,IRON)
        for s,y in ((265,81),(419,77),(432,-73),(509,-76)):
            slab('stopper',s-6,s+7,y-6,y+6,-194,-181,3,CAST)
        # Bosses around the solenoid spools, open where the coils seat.
        for code,(s,y,sign) in SOL.items():
            d=LE*sign
            c=at_(s,y,-206)
            turn('guide',c,d,[(-13,8.4),(-13,10),(-10,10.5),
                 (-4.9,10.5),(-4.9,8.4)],CAST,24)
            a,b=sorted((y-13*sign,y-5*sign))
            slab('web',s-7,s+7,a,b,-198,-177,1.5,RIB)
            if code in ('SR','S1','S2'):
                for j in ((-18,18) if code=='SR' else (-18,)):
                    cylinder('solenoid seat',c+D*j+d*2.7+UP*4.9,UP,4.4,24,CAST,16)
        for a,b,y in [(300,342,79),(448,485,-75)]:
            turn('retainer boss',at_((a+b)/2,y,-220.5),UP,
                 [(0,3.2),(0,4.35),(26,4.45),(41,4.45),(41,3.2)],CAST,18)
        for s,y in ears:
            turn('strainer boss',at_(s,y,-194),UP,
                 [(0,3),(0,10),(4,10),(9,11),(18,11),(18,3)],CAST,20)
        turn('socket',at_(263,0,-194),UP,
             [(0,20.1),(0,23),(3,23),(14,22),(14,20.1)],CAST,36)
        cut(cylinder('cutter',at_(263,0,-196),UP,20.1,23,CAST,36))
    with part('Transmission oil strainer',A,'estimated',27,out=(0,0,-1),move='Transmission oil pan'):
        # Preserve the waist beside the solenoids and strainer socket clearance.
        p=np.array([(237,-49),(241,-60),(265,-65),(391,-61),(415,-62),
           (438,-55),(458,-54),(465,-38),(465,32),(456,59),(435,64),
           (404,63),(386,59),(280,58),(262,64),(243,63),(237,50)],float)
        c=np.array([357,0])
        line=fillet(p,13,6)
        loft('filter case',[skin(c+(line-c)*k,z) for k,z in
             ((.82,-222),(.84,-222),(.92,-217),(.96,-210),(1,-208),(1,-207),(.93,-203),(.87,-197))],PLATE,G)
        loft('seam',[skin(c+(line-c)*k,z) for k,z in
             ((.98,-208),(1.003,-208.2),(1.01,-205),(1,-204.5),(.95,-204.5))],STEEL,G,caps=False)
        for i,y in enumerate((-47,-3,46)):
            pipe('pressed rib',[at_(263,y,-219),at_(271,y*.94,-221.3),at_(281,y*.91,-221.6),
                at_(374,y*.68,-221.6),at_(384,y*.65,-221.3),at_(395,y*.65,-218)],3.3,SATIN,G,8,False,6)
        path=fillet(np.array([(401,-42),(447,-42),(447,42),(401,42)],float),18,7)
        polygon('inlet',path,-224,-220,INSIDE,0)
        for y in range(-35,36,5):
            tube('screen',[at_(408,y,-224),at_(441,y,-224)],.6,CORK,G,6)
        for s in range(408,443,6):
            tube('screen',[at_(s,-33,-224),at_(s,33,-224)],.6,CORK,G,6)
        cc=np.array([424.0,0.0])
        loft('mouth',[skin(cc+(path-cc)*k,z) for k,z in
              ((.96,-225),(.96,-222),(1.12,-220),(1.11,-225),(1,-226),(.96,-225))],CAST,G,caps=False)
        turn('neck',at_(263,0,-198),UP,[(0,14),(0,20),(11,19),(11,14)],CAST,24)
        turn('seal',at_(263,0,-191),UP,[(0,18),(0,20),(3,20),(3,18)],RUBBER,24)
        for s,y in ears:
            q=at_(s,y,-217)
            cylinder('ear',q,UP,9,22.9,CAST)
            hexhead(q,-UP,10,6)

def solenoids():
    for code,(s,y,sign) in SOL.items():
        long=code.startswith('SL')
        with part('Transmission solenoid '+code,A,'estimated',25,out=(0,0,-1),
              move='Transmission oil pan; Transmission inner wire'):
            c=at_(s,y,-206)
            d=LE*sign
            l=25 if long else 20
            turn('spool',c,d,[(-15,.1),(-15,6),(-14,7.1),(-11,7.1),(-11,5.2),
                 (-8,5.2),(-8,7),(-4.2,7),(-2.8,10),(2,10),(2,.1)],CAST,20)
            for q in (-13,-6.7):
                turn('seal ring',c+d*q,d,[(0,7),(0,7.9),(1.4,7.9),(1.4,7)],RUBBER,18)
            turn('coil',c,d,[(0,.1),(0,12),(2,13.3),(l-2,13.3),(l,12),(l,.1)],
                  STEEL if long else IRON,20)
            for q in (3,l-6):
                turn('band',c+d*q,d,[(0,12),(0,13.7),(2,13.7),(2,12)],BOLT,16)
            slab('inlet',s-8,s+8,min(y+sign*l,y+sign*(l+7)),
                max(y+sign*l,y+sign*(l+7)),-213,-198,2,DARK)
            if code in ('SR','S1','S2'):
                for j in ((-18,18) if code=='SR' else (-18,)):
                    p=c+D*j+d*2.7
                    tube('ear',[c+d*2.7,p],4.8,STEEL,G,8)
                    # Compact flange clears the adjacent coil.
                    cylinder('solenoid washer',p-UP*3,-UP,5.85,1.4,STEEL)
                    turn('bolt',p-UP*3,-UP,[(1,.1),(1,5.77),(5,5.77),(5.8,5),(5.8,.1)],BOLT,6)
    for name,s1,s2,y in (('SL1 and SLT',300,342,79),('SL2 and SLU',448,485,-75)):
        with part('Solenoid lock plate, '+name,A,'estimated',28,out=(0,0,-1),move='Transmission inner wire'):
            slab('retainer',s1-2,s2+2,y-5,y+5,-222.3,-220.6,2,STEEL)
            for s,j in ((s1,1),(s2,-1)):
                cylinder('pin',at_(s+j*12.15,y-np.sign(y)*3.4,-220.55),UP,1.35,25,CAST,12)

            hexhead(at_((s1+s2)/2,y,-222.3),-UP,10,5)

# Inside E1 the lead passes around the outer face of brake B3 and
# enters the valve-body cavity inside the pan rail.
E1_ROUTE=[(364,134,-48),(364,125,-48),(364,119,-50),(364,114,-57),
    (364,107,-69),(364,98,-81),(364,96,-91),(364,108,-102),
    (364,125,-118),(364,129,-132),(364,127,-154),(364,122,-177),
    (355,117,-201),(352,114,-218)]
def harness():
    # RM0000013BZ003X and RM0000013CK003X show the same routing and
    # different bolt-length legends. Bolt lengths cannot be inferred here.
    for n,y,col,sg in (('No.1',80,BLUE,1),('No.2',-80,ORANGE,-1)):
        with part('ATF temperature sensor '+n,A,'estimated',41,out=(0,0,-1),
                  move='Transmission oil pan; Transmission oil strainer'):
            p=at_(260,y,-201)
            cylinder('tip',p+D*2,D,4.8,23,DARK,14)
            cylinder('collar',p,D,6.2,9,col,16)
            turn('bush',p-D*9,D,[(0,.1),(0,4),(4,6),(10,6),(10,.1)],BLACK,14)
            slab('clamp',253,265,min(y,y+sg*19)-2,max(y,y+sg*19)+2,-208,-205,1.5,STEEL)
            hexhead(at_(259,y+sg*15,-208),-UP,10,6)
    with part('Transmission inner wire',A,'estimated',32,out=(0,0,-1),
              move='Transmission oil pan; Transmission oil strainer'):
        def cable(points,r,m=HOSE):
            pipe('wire',[at_(*q) for q in points],r,m,G,9,False,8)
        cable(E1_ROUTE,3.8)
        cable([(351,114,-218),(286,113,-218),(236,107,-211),
               (235,90,-202),(251,80,-201)],3.2)
        cable([(349,114,-218),(414,113,-217),(461,112,-216),(508,111,-216)],3.4)
        # The branch through the casting channel lies above the strainer.
        cable([(351,114,-218),(365,114,-218),(369,100,-214),
               (371,80,-204),(371,68,-194.1),(371,55,-194.1),
               (371,27,-194.1),(371,0,-194.1),(371,-27,-194.1),(371,-44,-194.1),(371,-68,-194.1),
               (371,-86,-206),(371,-96,-214),(397,-103,-217),
               (436,-104,-217),(479,-105,-217),(527,-104,-216)],2.65)
        cable([(371,-68,-194.1),(347,-82,-197),(302,-88,-200),
               (258,-92,-201),(237,-90,-201),(235,-80,-201),(251.5,-80,-201)],2.6)
        for y in (-47,16,47):
            slab('tap',367.4,374.6,y-3,y+3,-196.9,-190.9,1.5,INS)
        for i,(code,(s,y,sign)) in enumerate(SOL.items()):
            length=25 if code.startswith('SL') else 20
            tap=113 if sign==1 else -104
            end=y+sign*(length+7)
            start=s+8 if s<=480 else s-14
            h=-218 if s<415 or sign<0 else -213
            cable([(start,tap,h),(s,end+sign*3.6,h+1),(s,end+sign*4,-211)],2.2)
            slab('plug',s-6,s+6,min(end,end+sign*6),max(end,end+sign*6),
                 -211,-200,2,INS if code in ('S1','SL1','SLT') else IRON)
        for s,y,h in ((274,113,-217),(393,113,-217),(487,111,-215)):
            p=at_(s,y,h)
            tube('ties',[p-D*3,p+D*3],6,BLACK,G,12)

def selector():
    # The park/neutral switch on the right and lever on the left locate
    # opposite ends of the same shaft. See RM0000013EY002X, sheet 1.
    p=at_(323,-144,-10)
    with part('Neutral start switch','Engine electrical','estimated',30,out=(0,-1,0)):
        def cover(outline,y0,y1,m):
            verts=fillet(np.array(outline,float),5,5)
            loft('body',[[p+D*s+UP*h+LE*y for s,h in verts] for y in (y0,y1)],m,G)
        shape=[(-43,-13),(-31,-24),(-8,-33),(21,-34),(37,-18),(32,2),
                 (20,23),(6,25),(-20,22),(-35,14)]
        cover(shape,-12,1,PLATE)
        turn('ring',p,-LE,[(10,7),(10,26),(19,26),(22,24),(22,9),(14,7)],DARK,26)
        for x,z in [(-35,4),(-17,-23),(23,-21)]:
            c=p+D*x+UP*z
            cylinder('boss',c,-LE,5.5,15,DARK,12)
            hexhead(c-LE*15,-LE,6,3)
        cover([(-39,18),(-33,40),(-16,49),(3,24)],-16,0,PLATE)
        # Curved mounting slot and the N scribe.
        tube('slot',[p-LE*16+UP*44*math.cos(k)-D*44*math.sin(k)
             for k in np.linspace(.36,.76,9)],3.4,INSIDE,G,9)
        hexhead(p-D*23+UP*37-LE*16,-LE,12,7)
        turn('oil seal',p,-LE,[(18,6),(18,14),(24,14),(24,6)],BLACK,16)
        cylinder('spindle',p,-LE,6.5,36,STEEL,14)
        hexhead(p-LE*24,-LE,14,7)
        box('tang',tuple(p+P_(-6,-35,-3)),tuple(p+P_(6,-31,3)),STEEL,G,1)
        tube('scribe',[p-LE*23+UP*15,p-LE*23+UP*24],.95,INS,G,6)
        for a,b,m in [(16,44,DARK),(41,53,BLACK),(52,67,TRUNK)]:
            box('P1',tuple(p+P_(a,-26,-4)),tuple(p+P_(b,-3,29)),m,G,3)
        box('plug latch',tuple(p+P_(32,-28,10)),tuple(p+P_(53,-25,19)),INS,G,1)
        for z,col in ((11,INS),(18,STEEL)):
            cylinder('rear',p+D*66+UP*z-LE*13,D,5,7,col,14)
    with part('Transmission control shaft lever',A,'estimated',27,out=(0,1,0),
              move='Transmission shift control rod'):
        import lc_shift
        lc_shift.transmission_arm()
    with part('Transmission shift control rod',A,'estimated',45,out=(0,1,0)):
        lc_shift.transmission_rod()

def electrical():
    with part('Transmission solenoid plug (E1)','Engine electrical','estimated',32,out=(0,1,0)):
        turn('body',E1-LE*15,LE,[(0,.1),(0,13),(13,13),(13,17),(22,17),(22,.1)],DARK,22)
        turn('grommet',E1,LE,[(-9,11),(-9,14),(-7,14),(-7,11)],SEAL_TX,16)
        box('E1',tuple(E1+P_(-19,4,-14)),tuple(E1+P_(19,22,22)),BLACK,G,4)
        box('coupler',tuple(E1+P_(-18,5,21)),tuple(E1+P_(18,20,41)),TRUNK,G,3)
        box('saddle',tuple(E1+P_(-11,22,7)),tuple(E1+P_(11,25,22)),IRON,G,2)
        tube('loom',[E1+UP*40+LE*12,E1+UP*45+LE*12],8,HOSE,G,12)
        p=E1+D*24-UP*10
        tube('ear',[p,E1],7,STEEL,G,12)
        hexhead(p+LE*4,LE)
    for n,q,d,x in (('Input speed sensor (NT)',NT,LE,32),
                      ('Output speed sensor (SP2)',SP2,-LE,74.5)):
        with part(n,'Engine electrical','estimated',35,out=tuple(d)):
            turn('probe',q-d*x,d,[(0,.1),(0,5),(1,7.2),(x-5,7.2),(x-4,6),
                (x-2,6),(x-1,8.5),(x,8.5),(x,.1)],BLACK,18)
            cylinder('ring',q-d*5,d,8,3,SEAL_TX,18)
            cylinder('head',q,d,11,18,DARK,18)
            # Different take-off angles on the two molded right-angle plugs.
            a=-UP if d[1]>0 else D
            p=q+d*13
            tube('plug',[p,p+a*16,p+a*19,p+a*37],[10,11,9,9],TRUNK,G,10,squash=(.8,1))
            cylinder('band',p+a*18,a,10.5,3,IRON,12)
            pg=-D if d[1]<0 else D
            tube('bracket',[q+d*2,q+d*2+pg*22],8,STEEL,G,12,squash=(.24,1))
            hexhead(q+pg*22+d*4,d)
SEAL_TX=mat('Transmission O-ring',(59,48,42),.1,.63)

# RM0000013F0002X step 56, RM0000018ZD000X step 14,
# RM0000018ZB000X step 9 and US 356482 (353938D).
# Both elbows face forwards on the vehicle right. Keep the elbow,
# its case seal, tube flare and retainer bolt independently identifiable.
# Port spacing, bend angles and the stamped bracket are illustrative.
COOL_UNIONS='Transmission oil cooler tube unions'
COOL_SEALS='Transmission oil cooler tube union O-rings'
COOL_CLAMP='Transmission oil cooler tube clamp'
AXIS=np.array([-.976,-.218,0.])
AXIS/=np.linalg.norm(AXIS)
CLX=375.
STATIONS=[P_(CLX,-180.8,584.3),P_(CLX,-189.2,567.7)]
LOCK=P_(CLX,-184.,603.2)
def tube_axis(p):return p-LE*16.8+13.2*AXIS
def bosses(ports):
    for p in ports:
        turn('seat',p,LE,[(0,8.67),(0,12),(7,13),(41,10),
              (41,4.8),(11.5,4.8),(11.5,8.15),(3.72,8.15),(3.7,8.67)],CAST,24)
    # Body support remains on the bell when the clamp is removed.
    turn('pad',LOCK,LE,[(3,4.22),(3,9.45),(9,9.45),(43,11),(43,4.22)],RIB,22)
    for c in STATIONS:
        band(c,-math.pi*.487,math.pi*.487,IRON)
    # Folded plate, swaged recesses and separate mounting eye.
    box('spine',(369,-173.13,567.),(381,-171.1,597.6),IRON,G,.55)
    box('fold',(369,-182.,566.4),(381,-172.,569.),IRON,G,.45)
    turn('support',LOCK,LE,[(0,4.33),(0,9.2),(3.,9.2),(3.,4.33)],IRON,20)
def band(p,a,b,c):
    w=np.linspace(a,b,16)
    loft('saddle',[[p+[x,r*math.cos(t),r*math.sin(t)]
         for x,r in [(-6,6.54),(-6,8.2),(6,8.2),(6,6.54)]]for t in w],c,G)
def fittings(ports):
    with part(COOL_UNIONS,A,'estimated',36,'2 elbows into the case','29',
              (0,-1,0),'Transmission oil cooler pipe, to the cooler; Transmission oil cooler pipe, from the cooler'):
        for p in ports:
            # Stub, seal groove, hex and forward-facing flare seat.
            turn('shank',p,-LE,[(-10.3,4.23),(-10.3,7.36),(-9.7,7.7),
                (-3.52,7.7),(-3.4,5.54),(.12,5.54),(.13,10.12),(1.3,10.12),
                (1.55,7.23),(16.9,7.23),(19.2,6.6),(19.3,4.23)],STEEL,22)
            turn('union',p,-LE,[(1.12,5.2),(1.12,10.86),(7.2,10.86),
                (7.6,9.4),(7.6,5.2)],BOLT,6)
            at=p-LE*16.8
            turn('elbow',at,AXIS,[(-6.75,4.82),(-6.75,6.56),(-5.1,7.94),
                (9.,7.94),(10.8,9.24),(19.84,9.24),(20.,8.52),
                (20.,7.57),(12.97,7.57),(12.97,4.82)],STEEL,16)
    with part(COOL_SEALS,A,'estimated',25,out=(0,-1,0),move=COOL_UNIONS):
        for p in ports:
            turn('seal',p,-LE,[(-1.69+1.54*math.sin(t),7.10+1.34*math.cos(t))
                   for t in np.arange(-3.5,4.,1.)*math.tau/8],BLACK,22)
    with part(COOL_CLAMP,A,'estimated',48,'1 bolt','12',(0,-1,0)):
        for p in STATIONS:band(p,.513*math.pi,1.487*math.pi,BOLT)
        loft('bridge',[[(x,y,z)for y,z in ((-193.7,574.3),(-190.35,574.3),
            (-190.35,576.3),(-184.4,576.35),(-184.3,578.0),(-192.5,577.3))]
            for x in (369.,381.)],BOLT,G)
        box('leg',(369,-187.66,588.6),(381,-185.62,597.3),BOLT,G,.45)
        turn('eye',LOCK,-LE,[(.12,4.33),(.12,9.),(2.56,9.),(2.56,4.33)],BOLT,20)
        bolt(LOCK-LE*2.59,8,'y',-1,G,BOLT)
        cylinder('shank',LOCK-LE*2.82,LE,3.89,21.,STEEL,16)
def hardline(i,raw,anchor):
    from lc_lib import curve
    from lc_front_coolers import nipple
    p=tube_axis(anchor)
    c=STATIONS[i]
    # Short straight tangents at both fittings and through the two
    # clamp stations. Preserve the traced route under the engine.
    q=[p,p+20.*AXIS]
    if i:
        q += [(446.,-177.,564.),(427.,-184.,565.),(409.,c[1],c[2])]
    else:
        q += [(421.,-178.,588.),(411.,c[1],c[2])]
    q += [c+[18.,0.,0.],c,c+[-18.,0.,0.],*raw[1:]]
    xyz=curve(q,8.)
    for a,d,l in [(xyz,AXIS,20.),(xyz[::-1],P_(1,0,0),23.)]:
        t=np.r_[0.,np.linalg.norm(np.diff(a,axis=0),axis=1).cumsum()]
        k=np.clip((t-l)/26.,0.,1.)
        k=(k*k*(3.-2.*k))[:,None]
        center=a[0]+d*t[:,None]
        a[:]=center+(a-center)*k
    k=np.clip((np.abs(xyz[:,0]-CLX)-12.)/14.,0.,1.)
    k=(k*k*(3.-2.*k))[:,None]
    xyz[:,1:]=c[1:]+(xyz[:,1:]-c[1:])*k
    tube('hard line',xyz,6.,STEEL,G,12,transport=True)
    turn('flare',p,AXIS,[(0,5.),(0,6.92),(.75,7.07),(1.5,6.54),(2.,5.)],STEEL,16)
    turn('thread',p,AXIS,[(1.7,6.),(1.7,7.17),(7.,7.17),(7.,6.)],BOLT,18)
    turn('flare nut',p,AXIS,[(6.92,6.),(6.92,10.66),(15.29,10.66),
           (15.8,9.35),(15.8,6.)],BOLT,6)
    nipple(raw[-1],(-1,0,0))

