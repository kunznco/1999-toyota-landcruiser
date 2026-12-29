"""Front engine mounting, U.S. UZJ100, 2UZ-FE.

Toyota RM000000W6V003X A115083E07, RM000000W6W003X §§37 to 38,
RM000000W6T003X §§20 to 21 and 31, EPC 110979-B. Profiles and local
dimensions are estimates from those plates and detached hardware.
"""
import math
import numpy as np
from lc_lib import part,loft,tube
from lc_mat import mat,STEEL
from lc_frame import turn,rrect
from lc_plenum import drill
from lc_points import drop

G='Engine'
COAT=mat('Stamped mount steel',(47,52,55),.53,.39)
CAST=mat('Front engine mounting iron',(75,77,77),.45,.53)
PLATED=mat('Mount fastener finish',(160,158,144),.68,.36)
CAP=mat('Mount rubber stabilizer',(46,43,42),.05,.64)
CUSH=mat('Front engine insulator',(30,31,32),.07,.74)
X0,Y0,Z0=-107,278,574
INCLINE=math.radians(18)
SIN,COS=math.sin(INCLINE),math.cos(INCLINE)
STUD=16.3
PIN=-10.4
EAR=74.5

def frame(s,raw=False):
    # Outward is local +v on both sides. z is normal to the inclined
    # base. Only the crossmember is lowered by the chassis builder.
    def at(x,v,z):
        return np.array([X0+x,s*(Y0+v*COS-z*SIN),
               Z0+v*SIN+z*COS+(drop(X0+x)if raw else 0)])
    return at, np.array([0.,-s*SIN,COS])

def blank(at,name,poly,a,b,col):
    return loft(name,[[at(i,j,k)for i,j in poly]for k in (a,b)],col,G)

def pad(at,name,layers,col):
    return loft(name,[[at(i,j,z)for i,j in rrect(-u,u,-v,v,r,4)]
                for z,u,v,r in layers],col,G)

def bore(at,x,v,a,b,r,*targets):
    obj=tube('passage',[at(x,v,a),at(x,v,b)],r,STEEL,G,24)
    drill(obj,*targets)

def fast(p,d,r,h,af,base):
    # Flange and underside shank follow one head in each drawing.
    turn('shank',p,d,[(-h,.48),(-h,r-.6),(-h+.68,r),(1.04,r),(1.04,.48)],PLATED,16)
    turn('flange',p,d,[(0,.47),(0,base),(.26,base+.34),
         (1.4,base+.34),(1.68,base),(1.68,.47)],PLATED,22)
    turn('bolt',p,d,[(1.6,.46),(1.6,af*.57735),(7.26,af*.57735),
         (7.96,af*.51),(7.96,.46)],PLATED,6)

def footprint(x):
    return [(u*x,v*x)for u,v in ((-92,-12),(-89,-16),(-42,-39),(-31,-41),
            (31,-41),(42,-39),(89,-16),(92,-12),(92,12),(89,16),
            (42,39),(31,41),(-31,41),(-42,39),(-89,16),(-92,12))]

def saddles():
    # The welded perches stay with the engine crossmember. Each tapped
    # ear receives one mounting bolt. The open underside clears the rack.
    for s in (1,-1):
        at,n=frame(s,True)
        flange=blank(at,'welded perch',footprint(1.015),-6.58,-.24,COAT)
        for h in (1,-1):
            x=h*EAR
            bore(at,x,0,-9,1,5.44,flange)
            turn('threaded boss',at(x,0,0),n,[(-21.2,5.58),(-21.2,10),
                 (-19.1,11),(-6,11),(-6,5.58)],COAT,24)
        # Open bracket wings free the rack and the lower steering
        # joint. Tie each saddle into the inboard face of the rail.
        from lc_frame import XF,K,sect,hy
        def point(x,y,z):return np.array([x,s*y,z+drop(x)])
        def inner(x):
            return hy(sect((x-XF)/K+1260)[1])-.26
        def web(x,thick):
            rows=[]
            for t in (x-thick*.5,x+thick*.5):
                end=inner(t)
                rows.append([point(t,y,z)for y,z in (
                    (257,560.1),(285,568),(312,577.7),
                    (end,567),(end,515),(336,531),(291,546))])
            loft('perch gusset',rows,COAT,G)
        for x in (-138,-76):web(x,6.5)
        loft('perch bridge',[[point(x,y,z)for y,z in
               ((311,577),(inner(x),569),(inner(x),563),(311,570))]
               for x in (-148,-66)],COAT,G)
        for x in (-155,-59):
            loft('flank',[[point(t,y,z)for y,z in
                 ((284,567),(308,574),(inner(t),566),
                  (inner(t),535),(308,552),(284,560))]
                 for t in (x-2.57,x+2.57)],COAT,G)

def block():
    # Cast stand-offs bring the four screw seats out to the same plane.
    for s in (1,-1):
        d=np.array([0.,s,0.])
        for x in (-46,46):
            for z,y in ((640,131),(688,143)):
                turn('mount seat',(X0+x,s*170,z),d,[(y-170,5.44),
                     (y-170,15.65),(-6,14.86),(-1,14.86),(0,13.28),
                     (0,5.44)],CAST,22)

def insulator(s):
    at,n=frame(s)
    # The long oval wings are fore and aft on the truck. The two
    # metal-lined side stops sit beside the bonded rubber block.
    base=blank(at,'insulator plate',footprint(1),0,5.25,COAT)
    for h in (-1,1):
        x=h*EAR
        bore(at,x,0,-1,6.3,5.44,base)
        fast(at(x,0,5.31),n,4.94,25.2,14,10.71)
    pad(at,'bonded isolator',[(5.18,37,32.71,3.4),(9,36,31.8,4),
         (25,32,29.82,5),(43,35,31.24,4),(48,36,33.45,3.43)],CUSH)
    for h in (-1,1):
        loft('upturned flange',[[at(x,h*v,z)for v,z in
             ((32,3.7),(42.9,3.7),(45.12,6),(45.12,25),(40.32,25),
             (40.32,10.53),(38.54,8.68),(32,8.68))] for x in (-23,23)],COAT,G)
        for x0,x1 in ((-24,-.5),(.5,24)):
            loft('rebound stop',[[at(x,h*v,z) for v,z in
              ((38,14),(39,12),(49.4,12),(51.75,14),
               (51.75,29),(49.4,31),(39.2,31),(38,29))]
              for x in (x0,x1)],CUSH,G)
    pad(at,'mount cap',[(47.74,38.96,39.48,5),(48.45,39.88,40.19,5),
         (52.78,39.88,40.19,5),(53.52,39.1,39.8,4.5)],COAT)
    turn('center post',at(0,STUD,0),n,[(52,.46),(52,5.69),(81.25,5.69),
         (83.04,5.2),(83.04,.46)],PLATED,22)
    def ridge(q):
        x,y=math.cos(q*math.tau),math.sin(q*math.tau)
        peak=5.7+.35*min(1,q*2,(9.45-q)*2)
        return [at(r*x,STUD+r*y,69.47+1.25*q+t)for r,t in
                ((5.55,-.44),(peak,-.09),(peak,.09),(5.55,.44))]
    loft('rolled thread',[ridge(q) for q in np.linspace(0,9.45,166)],PLATED,G)
    # Anti-rotation locator beside the threaded center post.
    turn('index pin',at(0,PIN,0),n,[(52,.5),(52,4.16),(65.23,4.16),
         (66.33,3.58),(66.33,.5)],COAT,18)
    turn('mold mark',at(-24,0,26),np.array([-1.,0,0]),
         [(8,.51),(8,2.18),(9.1,2.18),(9.24,1.75),(9.24,.51)],CAP,12)

def stabilizer(s):
    at,n=frame(s)
    # 12381. A rubber skirt spans the insulator above the two stops.
    blank_=pad(at,'stabilizer roof',[(53.77,43.32,43.49,7),
               (56.09,43.07,43.23,7),(57.34,40.12,40.26,5.2)],CAP)
    skirt=[(33.17,41.2,41.48,5.9),(33.17,45.16,46.15,7.55),
           (33.91,45.66,46.64,7.91),(50.65,45.66,46.64,7.91),
           (53.31,45.01,45.93,7.68),(56.13,42.64,42.75,6.73),
           (55.27,40.76,40.95,5.64),(53.8,40.95,41.42,5.73)]
    loft('stabilizer skirt',[[at(i,j,z) for i,j in rrect(-u,u,-v,v,r,4)]
         for z,u,v,r in skirt+skirt[:1]],CAP,G,caps=False)
    bore(at,0,STUD,50,60,6.73,blank_)
    bore(at,0,PIN,50,60,4.91,blank_)

def bracket(s):
    at,n=frame(s)
    # Folded cradle is open from above, around the center nut.
    b=pad(at,'sole',[(57.61,33.1,33.8,4),(58.19,34,35,5),
         (64.11,34,35,6),(65,33.15,34,5)],CAST)
    bore(at,0,STUD,55,69,6.69,b)
    bore(at,0,PIN,55,69,4.92,b)
    turn('washer',at(0,STUD,0),n,[(65.06,6.44),(65.06,13.1),
         (67.03,13.1),(67.03,6.44)],PLATED,26)
    turn('nut',at(0,STUD,0),n,[(67.06,7.57),(67.06,12.7),
         (77.65,12.7),(78.86,11.4),(78.86,7.57)],PLATED,6)
    # Lateral block flange and bolt pads.
    flat=lambda u,v,w:np.array([X0+u,s*(170.18+w),v])
    d=np.array([0.,s,0.])
    for h in (-1,1):
        tab=blank(flat,'engine mounting ear',[(h*u,v)for u,v in
          ((26.5,628),(46,625),(58.7,629),(61,634),(61,693),
           (56,701),(46,702.3),(25,693))],0,9.82,CAST)
        for z in (640,688):
            bore(flat,h*46,z,-3,12,5.5,tab)
            fast(flat(h*46,z,9.93),d,4.91,17.05,14,10.1)
        web=[]
        for x in (h*25.6,h*32.86):
            web.append([np.array([X0+x,s*y,z]) for y,z in
               ((174,628),(174,691),(209,687),(237,673),
                (272,652),(277,643),(230,619),(209,618))])
        loft('gusset',web,CAST,G)
    loft('bottom',[[np.array([X0+x,s*y,z])for y,z in
            ((172,627),(192,617),(208,614.5),(230,620.6),(239,623.3),
             (239,630),(225,625),(208,622.5),(192,627),(177,635))]
            for x in (-27,27)],CAST,G)
    # Raised identification on the outer lip, as the service article
    # distinguishes the installed assemblies by L and R.
    points=[(-4,63.87),(-4,58.8),(3,58.8)] if s>0 else [
             (-4,58.8),(-4,63.87),(2,63.87),(3.7,62.52),(2,61.06),
             (-3.36,61.06),(-1.2,60.78),(4,58.8)]
    tube('cast mark',[at(x,35,z)for x,z in points],.47,STEEL,G,8,transport=True)

def mount(s):
    side=' L' if s>0 else ' R'
    out=(0,s,0)
    with part('Engine mount'+side,G,'estimated',50,
              '2 base bolts and center stud','30',out):
        insulator(s)
    with part('Engine mount stabilizer'+side,G,'estimated',50,
              'under the mounting bracket','',out,move='Engine mount'+side):
        stabilizer(s)
    with part('Engine mount bracket'+side,G,'estimated',50,
              '4 block bolts and center nut','36 / 30',out):
        bracket(s)

