"""Four-spoke leather wheel on the 2005-built U.S. 2006 Land Cruiser.

RM000001BGI001X, BGJ001X, BGG001X, 8NM004X and 8NJ004X.
The two airbag locks are closed. No exposed SRS test points or
inflator internals. EM0011U SRS-BE sheet 2, HS / CC sheet 1.
The rotor lead lengths, casting details and trim are estimates.
"""
import math
import numpy as np
from lc_lib import part,loft,tube,cut,pipe,fillet,resample
from lc_frame import turn,rrect
from lc_mat import DARK,BLACK,CHROME,RUBBER,STEEL,SATIN,mat
from lc_column import p,AX as D,UP as V,LEFT as U
from lc_rack import drill,flats,WC
import lc_controls as ctl
import lc_srs as srs
from lc_year import Y99
G='Cabin'
WHEEL='Steering wheel'
PAD=WHEEL+' pad (airbag)'
NUT=WHEEL+' nut'
SCREWS=WHEEL+' pad screw'
LEADS='Spiral cable wheel leads'
OUT=tuple(D)
T=math.tau
FRAME=mat('Wheel carrier',(141,135,126),.61,.53)
CASING=mat('Horn contact carrier',(76,73,67),.31,.47)
SHEATH=mat('Wheel lead sleeve',(55,53,50),0,.58)
LATCH=mat('Wheel harness plug',(207,202,190),.05,.47)
FELT=mat('Wheel pad edge',(43,40,37),.02,.6)
MARK=mat('Horn relief',(90,83,72),.12,.41)
SKY=mat('Horn lead',(57,108,71),0,.42)
TEAL=mat('Cruise switch lead',(43,89,142),0,.48)

def polar(r,a,h=0):
    return p(r*math.cos(a),r*math.sin(a),h)

def block(name,u,v,d,w,h,l,m,r=1.3):
    return loft(name,[[p(u+x,v+y,d+t)for x,y in rrect(-w/2,w/2,-h/2,h/2,
                 min(r,w*.44,h*.44),3)]for t in (-l*.5,l*.5)],m,G)

def radial(name,side,start,end,v,d,w,h,r,m):
    return loft(name,[[p(side*q,v+y,d+z) for y,z in rrect(-w/2,w/2,-h/2,h/2,r)]
                    for q in (start,end)],m,G)

def rim(leather):
    # Section along the stitched inside edge. The four spoke roots
    # widen toward the leather grip, with a narrow saddle at each seam.
    def hoop(t):
        a=math.cos(t)
        b=math.sin(t)
        relief=max(0.,a*a-.56)**2*4.5
        return [polar(190+(16.06+relief)*math.cos(k),t,(16.34+.4*relief)*math.sin(k))
            for k in np.linspace(0,T,24,endpoint=False)]
    loft('rim',[hoop(t) for t in np.linspace(0,T,133)],leather,G,caps=False)
    low=.715 if Y99 else .52                # 1999: the lower spokes stand further apart. An estimate from photos of a US truck of the 1998 model year
    for angle,upper in [(.054,True),(math.pi-.054,True),(-math.pi/2-low,False),(-math.pi/2+low,False)]:
        rows=[]
        if upper:
            sections=[(86,28,-16.2,4.94),(102,29,-16.7,5.47),
              (123,26,-16.6,5.64),(132,22,-16.3,5.3),(140,20,-11,10.5),
              (147,19,-8,13),(158,18,-4,15),(171,21,-1,16),
              (178,25,0,16),(185,29,0,15)]
        else:
            sections=[(68,24,-26,12),(89,22,-25,13),(101,21,-23,11),
              (116,19,-21.5,10.25),(125,17,-19,8.2),(137,14,-5,13),
              (157,15,-2,15),(172,20,-1,16),(184,28,0,15)]
            # 1999: the pad is larger, so the spoke stays below it and rises at its corner
            if Y99: sections=[(68,24,-26,12),(101,21,-26,12),(128,20,-25,12),(143,19,-23,12),
                (149,18.5,-14,14),(156,18.5,-5,15),(170,21,-1,16),(184,29,0,15)]
        for a,w,h,d in sections:
            rows.append([polar(a,angle+u/a,h+z)for u,z in rrect(-w,w,-d,d,min(d*.72,w*.78),4)])
        loft('padded spoke',rows,leather,G,sharp=50)
    ctl.steering_details(WC,D,U,V,polar)
    # Slim inner frames behind the lower switch wings.
    for s in (() if Y99 else (-1,1)):       # 1999: no switch wings, so no frames for them
        loft('switch support',[[p(s*u,v,d)for u,d in ((inside,-10.31),
           (outside,-10.31),(outside-2.48,-18.6),(inside+1.24,-22.36))]
           for v,inside,outside in [(-90,93,105),(-77,88,105),(-53,86,105),
                (-35,88,110),(-19,95,117),(5,114,136),(17,128,142)]],leather,G)

def housing(m):
    # Deep open rear case, a cast central spider, and two tapped
    # puller holes in the crossbar (8NM004X step 3).
    def section(h,a,b):
        return [p(x,y,h)for x,y in rrect(-a,a,-b,b,min(31,b*.77),7)]
    rings=[section(*coords) for coords in ((-65.94,43,44),(-62,55,50.6),
           (-55,70,57),(-48,81,62),(-43,83,63),(-22,83,63),
           (-21,82,62),(-21,79,59),(-42,79,59),(-45,77,58),
           (-52,67.4,53.8),(-59,54.5,47),(-62.4,43,40.86),
           (-62.4,37.16,36.4),(-65.94,37.16,36.4))]
    cup=loft('back shell',rings+rings[:1],m,G,caps=False)
    # Hole, insulated wire windows and the rim around the shaft hub.
    bridge=block('hub base',0,0,-59.54,87,84,8.32,FRAME,24)
    drill(WC,D,16.46,-70,-44,bridge,n=28)
    for s in (-1,1):
        cut(block('lead clearance',s*14.1,-26,-58,22.5,18.2,15.6,BLACK,3.7),[bridge])
    cut(block('switch socket',-28,19,-59,13.5,21.5,20.8,BLACK,2),[bridge,cup])
    turn('center sleeve',WC,D,[(-64,9.36),(-64,18.68),(-47.7,18.68),
           (-42,19.64),(-38,18.6),(-38,9.36)],FRAME,40)
    # Pair of puller bosses and ribs. Keep an open channel under
    # the hub for the spiral-cable pigtails.
    for s in (-1,1):
        c=p(s*33,0,-38.9)
        turn('extractor',c,D,[(-19,4.24),(-19,9),(-5,9),(-2.4,9.53),
             (0,9.53),(0,4.24)],SATIN,26)
        stiff=block('bridge',s*30,0,-46.7,39.47,15.74,8.3,FRAME,3)
        drill(c,D,4.39,-24,6,stiff)
        for sign in (-1,1):
            if s<0 and sign<0:
                tube('casting rib',[p(-16,-7,-49),p(-41,-18,-47),p(-51,-32,-45.7),
                       p(-62,-44,-41.3)],[4.8,4.81,4.89,4.27],FRAME,G,12,up=tuple(D))
                continue
            tube('casting rib',[p(s*16,sign*7,-49),p(s*41,sign*18.46,-44),
                 p(s*54,sign*34,-38),p(s*59,sign*49,-34)],
                 [4.94,4.94,6.74,6.68],FRAME,G,10,up=tuple(D))
        # Lateral socket for the captive screw. The case has room
        # behind the head for loosening to the retaining groove.
        cut(radial('access',s,58,99,-14,-38.6,54.28,31.54,5.7,BLACK),[cup])
        c=p(s*60,0,-31.4)
        turn('retaining case',c,U*s,[(-1,3.28),(-1,9.3),(6.86,9.3),
              (7.2,7.37),(7.2,3.28)],CASING,22)
        tube('flange support',[p(s*62,0,-39.47),p(s*55,0,-45),p(s*41,0,-46)],
             [3.57,5.4,6.18],FRAME,G,12)
        turn('catch',c,U*s,[(6.3,6.94),(6.3,9.74),(13.7,9.74),(13.7,6.94)],DARK,24)
    # Wheel-to-switch breakout at C18. The loom on the opposite
    # face of the drum is part of lc_column_wire.
    block('coupler',-29,19,-50,10.6,18,28,LATCH)
    block('latch',-28,19,-36,6.7,11,3.77,SHEATH)
    pipe('switch sleeve',[p(-29,24,-44),p(-28,26,-35),p(-18,27,-31),
                 p(2,39,-30),p(54,40,-28),p(82,25,-21),p(91,21,-16.7),
                 p(103,-7,-15.68)],3.18,SHEATH,G,10,step=6)
    pipe('switch sleeve',[p(-30,19,-44),p(-33,9,-26),p(-37,-18,-20.9),p(-62,-32,-17),
                 p(-79,-55,-22),p(-91,-59,-18)],2.6,SHEATH,G,10,step=6)
    # C18-6 feeds the separate horn contact.
    pipe('horn lead',[p(-26,25,-44),p(-16,21,-30),p(7,35,-25),
                 p(27,39,-23),p(41,36,-22)],1.23,SKY,G,10,step=4)
    block('horn connector',43,36,-19,8.33,10.1,8.26,LATCH)
    block('horn latch',43,36,-23.35,4.81,6,2.22,CASING)
    for s in (-1,1):
        drill(p(s*60,0,-31.4),U*s,3.38,-18,17,cup)

def plugs():
    # SRS-BE sheet 2. The two sealed plugs move with the rotor,
    # and remain with the cable when the wheel is withdrawn.
    with part(LEADS,'Airbag','traced',28,'two locks on A28',out=OUT,move=PAD):
        # Circular face of the spiral cable. The stationary witness
        # arrow is on the case in lc_srs.spiral. Both arrows agree
        # with the wheel straight ahead. Locks and boots are sealed.
        turn('rotor',WC,D,[(-69.85,15),(-69.85,32.1),(-67.86,32.1),
             (-67.47,31.6),(-67.47,15)],srs.CASE,60)
        turn('edge',WC,D,[(-67.51,15.1),(-67.51,17.2),
             (-66.79,17.2),(-66.79,15.1)],BLACK,38)
        color=mat('Spiral cable alignment',(196,191,59),.23,.45)
        for a,b in ((-.65,1.95),(3.96,4.89)):
            loft('label',[[polar(r,k,d) for r,d in
                ((18.5,-67.5),(29.9,-67.5),(29.9,-67.28),(18.5,-67.28))]
                for k in np.linspace(a,b,28)],color,G)
        loft('rotor datum',[[polar(r,t,d) for r,t in ((31.63,-.912),
              (24.47,-1.01),(24.47,-.814))]for d in (-67.51,-67.14)],ctl.PRINT,G)
        # C18 contact cassette connects the wheel switches and horn.
        # The terminal end in the column remains on the fixed side.
        block('terminal block',-29,19,-66.15,10.24,17.6,3.88,BLACK)
        for s in (-1,1):
            u=s*14.1
            case=srs.CLIP if s<0 else BLACK
            block('connector',u,-26,-20.72,13.7,13.8,6.69,case,2.1)
            block('secondary lock',u,-23.6,-24.78,8.36,7,1.8,srs.LOCK,1)
            for sign in (-1,1):
                block('wing',u+sign*6.82,-25.84,-21.41,1.17,5.72,3.47,case,.46)
            # Two sleeved branches to A28. The windows and bends are
            # estimated. The closed plug geometry is for identification.
            path=[p(u,-26.6,-66.1),p(u,-27,-54),p(u+1.76*s,-29.36,-44),
                  p(u+3.3*s,-31.47,-35),p(u+2.6*s,-31.56,-28),p(u,-29.1,-22)]
            pipe('jacket',path,2.1,srs.LOCK,G,12,step=4)
            turn('neck',p(u,-26.9,-67.64),D,[(0,.29),(0,3.98),(8.8,3.98),
                (11,3.22),(11,.29)],BLACK,16)

def pad(leather):
    with part(PAD,'Airbag','traced',22,'2 captive T30 screws','8.8',OUT,
              WHEEL+' lower cover No.2; '+WHEEL+' lower cover No.3'):
        # A single closed pad. Allow for the switches curving around
        # either side, and keep the horn contact separate at the rear.
        half=[(0,67),(53,64),(93,56),(123,42),(128.3,26),(124,18),
              (109,6),(97,-7),(88,-22),(83,-37),(80.8,-55),(82,-73),
              (86,-86),(83,-90),(70,-100),(49,-104),(24,-102),(0,-99)]
        # 1999: a larger pad with an arched top and nearly straight sides. An estimate from the same photos
        if Y99: half=[(0,68),(40,66),(75,60),(108,48),(127,38),(134,25),(132,9),(122,-9),(115.5,-30),
                      (112.5,-60),(109,-88),(101,-103),(85,-110.5),(50,-113),(0,-113.6)]
        poly=fillet(np.array(half+[(-a,b)for a,b in half[-2:0:-1]],float),5,4)
        def contour(t,k):
            return [p(a*k,b*k,t)for a,b in poly]
        loft('pad',[contour(t,k)for t,k in ((-9,.96),(-7,.991),(-4,1),
             (.6,.994),(6.25,.979),(11.4,.948),(15.2,.891),(17.96,.79),
             (19.14,.67),(19.67,.55))],leather,G,sharp=58)
        loft('pad seam',[contour(t,k)for t,k in ((-10,.936),(-9.64,.966),
             (-8.6,.968),(-8.5,.936))],FELT,G)
        if Y99:                             # the line across the pad below the mark
            def height(x,y):
                k=max((abs(a*y-b*x)<1.5*math.hypot(a,b) and a*x+b*y>0)*math.hypot(x,y)/math.hypot(a,b) for a,b in resample(poly,1.))
                return float(np.interp(k,[.55,.67,.79,.891,.948,.979],[19.67,19.14,17.96,15.2,11.4,6.25]))
            xs=np.linspace(-90,90,37)
            pipe('pad line',[p(x,-31+2*(x/90)**2,height(x,-31+2*(x/90)**2)+.02) for x in xs],.45,FELT,G,6,step=5)
        turn('closed cover',p(0,-3,-14),D,[(-3,.36),(-3,37),(-2.6,40),
              (-.72,42.6),(6,42.6),(6,.36)],CASING,38)
        for s in (-1,1):
            block('socket',s*14.1,-26,-15,14.26,14.32,4.32,BLACK,2)
            ear=block('retaining ear',s*53.6,0,-22.95,9.48,19.38,25.08,FRAME,2)
            drill(p(s*54,0,-31.4),s*U,3.16,-9,9,ear,n=18)
        block('horn terminal',43,36,-11.75,9.34,10.93,5.84,CASING)
        from lc_detail import emblem
        emblem('em',p(0,14 if Y99 else 22,19.9 if Y99 else 20.5),70 if Y99 else 66,leather if Y99 else CHROME,G,U,V)      # 1999: the mark is pressed into the pad, with no bright emblem. From the 1999 brochure
        ctl.label('SRS AIRBAG',p(0,-64 if Y99 else -42,20 if Y99 else 20.1),4.3,56,ctl.PRINT,-U,V)
        for a in (1,-1):
            pipe('horn mark',[p(a*x,y,19.97)for x,y in
                 ((0,-54.3),(2.2,-54.3),(3.6,-53),(5,-52.6),(5,-55.9),
                  (3.9,-55.7),(2.2,-55.45),(0,-55.45))],.36,MARK,G,6,step=2)
    # L=18, PNC 45188. The grooves catch in the case when loose.
    for s,side,num in ((-1,' R','2'),(1,' L','3')):
        with part(SCREWS+side,'Steering','traced',24,'captive T30 pad screw','8.8',
                  (0,s,0),WHEEL+' lower cover No.'+num):
            c=p(s*67.38,0,-31.4)
            d=s*U
            turn('shoulder',c,d,[(-18,.31),(-18,2.45),(-17.44,2.96),(-11.8,2.96),
                 (-10.71,2.56),(-9.33,2.56),(-8.86,2.96),(.5,2.96),(.5,.31)],STEEL,20)
            head=turn('screw',c,d,[(0,.31),(0,6.52),(.7,6.61),(3.63,6.31),
                   (4.35,5.71),(4.35,.31)],SATIN,30)
            def lobes(h,r):
                return [c+d*h+(D*math.cos(a)+V*math.sin(a))*(r+.33*math.cos(6*a))
                        for a in np.linspace(0,T,48,endpoint=False)]
            cut(loft('socket',[lobes(1.61,2.3),lobes(5.2,2.45)],BLACK,G),[head])
            loft('socket shadow',[lobes(1.62,2.27),lobes(1.67,2.27)],DARK,G)
    with part(NUT,'Steering','traced',19,'wheel set nut','50',OUT,PAD):
        turn('flange',WC,D,[(-37.84,6.26),(-37.84,13.8),(-37.21,14),(-36.41,13.8),
              (-35.81,12.18),(-35.81,6.26)],SATIN,28)
        flats('nut',WC,D,-36,-27.16,6.24,11.14,STEEL)

def sides(plastic):
    for s in (-1,1):
        n='3' if s>0 else '2'
        with part(WHEEL+' lower cover No.'+n,'Steering','traced',23,'clipped',
                  out=(0,s,0)):
            panel=radial('cover',s,80.2,84.01,-14,-38.6,53.26,30.48,5.32,plastic)
            for z in (-46.3,-30.3):
                for h in (-1,1):
                    u=-14+25.33*h
                    radial('catch',s,74.8,80.4,u,z,2.1,6,.68,DARK)
            if s<0:
                drill(p(-80,-28.52,-30),U,10.09,-9,14,panel,n=28)
                cut(radial("mouth",s,78,87,-39.4,-30,21.86,19.92,.73,BLACK),[panel])
    with part('Cruise control switch','Steering','traced',30,'in steering wheel',
              out=OUT,move=PAD):
        # The stalk exits through No.2 on the right of the driver.
        block('switch',-53.1,-28.52,-30,19,15.24,14.84,CASING)
        block('guide',-59.8,-28.52,-30,9.18,14.6,16.8,plastic)
        tube('stem',[p(-x,y,d)for x,y,d in ((59,-28.52,-30),(82,-28.52,-30),
             (103,-29.38,-31),(116,-31,-31.7),(139,-37,-33))],
             [6.35,6.05,5.7,6.2,7.5],BLACK,G,18,transport=True)
        turn('bellows',p(-71,-28.52,-30),-U,[(0,6.1),(0,8.53),(2,8.53),
             (3,7.96),(4.3,8.43),(6.6,8.43),(7.67,6.1)],RUBBER,24)
        for k,m in [(1,TEAL),(-1,SHEATH)]:
            pipe('lead',[p(-28+k*1.32,12,-35.02),p(-28+k*1.32,12,-33.22),p(-29+k*1.32,6,-33),p(-29+k*1.32,-12,-32),p(-43.3,-27+k*1.32,-30)],
                  1.14,m,G,9,step=4)
        tip=p(-140,-36,-31.97)
        axis=(-U-V*.22-D*.04)
        axis/=np.linalg.norm(axis)
        turn('handle',tip,axis,[(-20,.31),(-20,7.19),(-17,9.93),(-14.8,10.37),
             (13,10.37),(15.9,9.75),(16,7.4),(16,.31)],ctl.PRINT,28)
        turn('push',tip,axis,[(16.32,.31),(16.32,7.47),(19.32,7.42),
             (20.8,6.34),(20.8,.31)],BLACK,22)
        for i,(t,z)in enumerate((('RES +',4.21),('SET -',-3.6))):
            ctl.label(t,tip+axis*1.4+D*10.19+V*z,2.77,14.84,ctl.INK,
                      -U-.22*V,V-.22*U)

def build(leather,plastic):
    with part(WHEEL,'Steering','traced',24,'one wheel set nut','50',
              OUT,PAD+'; '+NUT):
        rim(leather)
        housing(plastic)
    pad(leather)
    sides(plastic)
    plugs()
    srs.spiral(polar,OUT)

