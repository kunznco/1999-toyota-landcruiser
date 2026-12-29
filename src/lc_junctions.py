"""Interior distribution, US 2006 UZJ100.

EM0011U F pp 20, 28 to 32, 40 to 45, 52, 56, 60 and 64. Slot positions
cross-checked with OM60B63U pp 345 to 347. The wiring package is stored
under EM0010U. Layouts are from the US diagrams. Dimensions, molded
contours, lead grouping, colors, mounting angles and distances are estimates.
"""
from pathlib import Path
import json
import numpy as np
from lc_lib import box,loft,fillet,prism,part,tube,lathe,bolt,mesh,triangulate,curve,smooth
from lc_mat import STEEL,BLACK,BRASS,RUBBER,DASH,RESERV,SATIN,mat
from lc_controls import label
from lc_bay_fuses import COLOR,MARK,SLOT,TAB
import lc_connectors as plugs

FUSES=json.loads((Path(__file__).parent/'page'/'fuses.json').read_text(encoding='utf8'))
BODY=mat('Junction block nylon',(188,183,165),0,.55)
TANG=mat('Loom lock',(118,117,110),0,.45)
BASE=mat('Fuse surround',(79,76,71),0,.50)
EDGE=mat('Kick panel lip',(127,109,89),0,.66)
NUT=mat('Kick panel retainer',(140,125,107),0,.63)
J='Wiring'
ASSEMBLY='Body electrical'
# Local coordinate frame of the two blocks. Looking outwards, the front
# of the vehicle is to the right on the driver side, left on passenger.
S=.414
Y=739
def at(s,u,v,depth=0):
    return (796-s*(u-(396 if s>0 else 350))*S,s*(Y-depth),818+(551-v)*S)
def blk(n,p,w,d,h,m,b=0,g=J):
    q=np.array(p);r=.5*np.array((w,d,h))
    return box(n,q-r,q+r,m,g,b,seg=2)
def fuse_name(item):
    return 'Fuse '+item['name']+' '+str(item['amps'])+' A'

# Inner face of the closed front door card beside the kick panel, y in mm.
# Rows: height from 620 to 1000 by 20. Columns: x from 720 to 940 by 20.
# Smallest value of both sides within 11 mm, measured on the model.
CARD=np.array([
 [785,785,785,785,785,784,781,774,773,773,774,778],
 [784,784,784,780,780,778,767,760,756,755,754,755],
 [788,788,781,778,778,777,766,758,753,750,747,746],
 [788,788,780,778,778,775,766,758,753,749,746,743],
 [789,789,783,782,782,777,765,758,753,749,746,743],
 [797,789,785,785,785,779,766,759,753,749,746,743],
 [796,788,786,786,786,779,766,760,754,750,747,744],
 [795,788,786,786,786,780,767,761,755,752,749,746],
 [794,788,786,786,786,781,769,761,756,752,750,748],
 [794,787,786,786,786,783,772,762,757,753,751,749],
 [794,787,786,786,786,786,777,766,759,755,754,754],
 [794,787,786,786,786,786,784,775,768,765,766,770],
 [794,787,786,786,786,786,786,783,779,777,775,775],
 [794,787,786,786,786,786,784,778,766,756,747,744],
 [794,787,786,786,786,786,784,774,758,744,735,731],
 [794,787,786,786,786,786,784,774,759,739,727,725],
 [794,787,786,786,786,786,785,774,759,739,726,722],
 [794,787,787,787,787,787,786,779,762,740,726,722],
 [794,787,787,787,787,787,786,781,765,742,727,723],
 [794,787,787,787,787,787,786,783,769,747,730,726]],float)

def card_room(x,z):
    from lc_door_cards import kick_relief
    u=np.clip((x-720)/20,0,10.999);v=np.clip((z-620)/20,0,18.999)
    i,j=int(v),int(u);a,b=v-i,u-j
    q=CARD[i:i+2,j:j+2]
    return (1-a)*((1-b)*q[0,0]+b*q[0,1])+a*((1-b)*q[1,0]+b*q[1,1])+float(kick_relief(x,z))

def kick_wall(lining):
    """Outer and rear wall. It closes the space between the inner face of the
    kick trim and the door seal, around the junction block and its plugs."""
    # Even out the clearance, so the molding has one gentle bulge over the
    # block and no small dents. The result stays inside the door card.
    zz=np.arange(540,1101,5.);xx=np.arange(700,961,5.)
    room=np.array([[card_room(x,z) for x in xx] for z in zz])
    low=np.array([room[max(0,i-3):i+4].min(0) for i in range(len(zz))])
    def blur(a,w):
        k=np.exp(-.5*(np.arange(-12,13)*5/w)**2);k/=k.sum()
        return np.apply_along_axis(lambda v:np.convolve(np.pad(v,12,mode='edge'),k,'valid'),0,a)
    even=np.minimum(blur(blur(low,17).T,8).T,room)
    def wall(x,z):
        u=np.array([np.interp(x,xx,r) for r in even[np.clip([int((z-540)//5),int((z-540)//5)+1],0,len(zz)-1)]])
        return min(782.5,float(u[0]+(u[1]-u[0])*((z-540)/5%1))-3)
    def section(z):
        # Forward edge beside the door seal, along the closed door card,
        # around the rear corner and in to the inner face. Above the lower
        # edge of the dash the wall ends beside the dash end.
        rear=float(np.interp(z,[640,700,745,800,830,890,908],[929,933,941,941,944,944,927]))
        yin=float(np.interp(z,[640,745,800,830,888,908],[680,686,686,698,700,722]))
        # Fixed stations: 27 along the door, 8 around the corner, 11 inward.
        xe=rear-9
        p=[(x,wall(x,z)-5*(1-min(1,(x-703)/32))**2) for x in np.linspace(703,xe,27)]
        y=p[-1][1];yin=min(yin,y-3);r=min(9.,.75*(y-yin))
        p+=[(xe+9*np.sin(a),y-r+r*np.cos(a)) for a in np.radians(np.linspace(11.25,90,8))]
        p+=[(rear,v) for v in np.linspace(y-r,yin,12)[1:]]
        return np.array(p)
    grid=[]
    heights=np.linspace(0,1,27)
    levels=np.linspace(550,1070,105)
    table=np.stack([section(z) for z in levels])
    for i in range(46):
        # The washer hose and floor loom leave below the rear corner.
        # Beside the scuff plate the front of the wall reaches the sill.
        x=float(np.interp(i,[0,26,34,45],[703,869,878,937]))
        low=556+56*float(smooth(732,748,x))+28*float(smooth(823,838,x))
        # The top edge laps the lower edge of the dash end.
        high=float(np.interp(x,[770,786,806,830,928],[1062,1056,1030,1000,926]))
        z=low+heights*(high-low)
        grid.append(np.stack([np.interp(z,levels,table[:,i,0]),np.interp(z,levels,table[:,i,1]),z],axis=-1))
    G=np.array(grid)
    du=np.gradient(G,axis=0);dv=np.gradient(G,axis=1)
    n=np.cross(du,dv);n/=np.maximum(1e-6,np.linalg.norm(n,axis=-1,keepdims=True))
    if n[4,10,1]>0:n=-n
    # One closed ring for each vertical station: outer skin, then inner.
    rings=[np.vstack([a,(a+m)[::-1]]) for a,m in zip(G,n)]
    loft('kick outer wall',rings,lining,'Cabin',mirror=True,sharp=48)
    for path in (G[:,-1],G[0]):
        tube('kick wall bead',path+.5*(n[:,-1] if len(path)==46 else n[0]),1.5,lining,'Cabin',7,True,transport=True)

def kickpanel(lining):
    """Raised kick trim turns into the sill. Access lid is its own part."""
    panel='Cowl side trim'
    with part(panel,'Trim','estimated',36,'nut and retaining clips','',(1,0,0),'Front door scuff plate'):
        kick_wall(lining)
        outline=fillet(np.array([(705,864),(710,803),(754,754),(864,625),(922,625),(929,700),(937,745),(933,797),
                          (893,819),(842,870),(785,872),(717,869)],float),17,5)
        aperture=fillet(np.array([(749,785),(843,785),(843,851),(749,851)],float),5.8,5)
        def y(x,z):
            return 660+max(0,760-z)*.114+max(0,x-903)*.66
        p,f=triangulate([outline,aperture],15)
        mesh('kick lower',[(x,y(x,z),z) for x,z in p],f,lining,'Cabin',47,True)
        for edge,d in ((outline,22),(aperture,5)):
            loft('turned lip',[[(x,y(x,z)+dep,z) for x,z in edge] for dep in (0,d)],
                 lining,'Cabin',caps=False,mirror=True,sharp=50)
        # Trailing tongue seats beneath the threshold.
        loft('step return',[[(x,y0,z+rise*float(np.clip((y0-675)/45,0,1))) for y0,z in
            ((675,632),(687,624),(725,624),(772,619),(779,615),(722,619),(674,621))]
            for x,rise in ((861,6),(870,3),(886,0),(912,0),(941,0))],lining,'Cabin',mirror=True,sharp=42)
        for x,z in ((732,828),(894,737)):
            lathe('rosette',[(.1,-3),(8,-3),(10,-1.8),(10,0)],NUT,(x,y(x,z),z),'Cabin',16,True)
            lathe('cap',[(0,-5),(4,-5),(6,-4),(6,-3)],lining,(x,y(x,z),z),'Cabin',8,True)
    with part('Cowl fuse access cover','Trim','estimated',36,'molded tabs','',(0,-1,0)):
        def loop(a,b,d):
            return [(x,660+d,z) for x,z in fillet(np.array(
                [(796-a,818-b),(796+a,818-b),(796+a,818+b),(796-a,818+b)],float),6,6)]
        loft('access lid',[loop(46,32,5),loop(46,32,0),loop(45.5,31.5,-2.6),
            loop(44,30,-3.7)],lining,'Cabin',mirror=True,sharp=39)
        # Touch points and split line around the fuse access.
        lip=loop(46.5,32.6,-.3)
        tube('shadow gap',lip+[lip[0]],.65,EDGE,'Cabin',6,True,transport=True)
        prism('finger recess',fillet(np.array([(781,788),(811,788),(811,795),(781,795)]),2,3),
              655.7,656.3,EDGE,'Cabin',0,True)
        for x in (768,824):
            box('latch',(x-5,664,843),(x+5,672,852),lining,'Cabin',1,True)

def face(s,u,v,w,h,code,d=0,color=None):
    """Engaged connector. The separate face index shows mating orientation."""
    x,y,z=at(s,u,v,d)
    def f(a,b,t):return np.array((x-s*a,y-s*t,z+b))
    plugs.collar(f,'socket '+code,-1,3,w,h,1.5,BASE)
    plugs.collar(f,'plug '+code,2.8,10,w-1.7,h-1.5,1.4,color or BODY)
    plugs.collar(f,'retainer '+code,9.9,12,w-3.4,h-3,1,SATIN if color else plugs.SHELL)
    plugs.blank(f,code,w-4.5,h-4,12)
    blk('release',f(0,h*.5,7),min(9,w*.48),11,2,TANG,.35)
    return f

def junction(s):
    side='left' if s==1 else 'right'
    lh=s>0
    code='2' if lh else '3'
    b='Cowl side junction block, '+side
    a='Cowl fuse access cover '+('L' if lh else 'R')
    with part(b,ASSEMBLY,'estimated',50,'upper nuts and lower bolt','',(0,-s,0),
              'Cowl side trim '+('L' if lh else 'R')+('; Lower No.1 panel' if lh else '; Glove compartment door')):
        xy=[(258,272),(530,272),(530,593),(422,703),(258,703)] if lh else [
            (213,272),(486,272),(486,703),(321,703),(213,593)]
        outline=fillet(np.array([at(s,u,v)[::2] for u,v in xy]),4,4)
        y0,y1=sorted([s*Y,s*(Y+12)])
        prism('front distribution panel',outline,y0,y1,BODY,J,.72)
        for r in (-1,1):
            x=796+r*39
            h0=960 if lh else 955
            blk('anchor',(x,746*s,h0-15),18,9,31,BODY,1.7)
            lathe('ring',[(4,-3),(9,-3),(9,3),(4,3),(4,-3)],BODY,(x,746*s,h0),J,18)
        rear_x=839
        blk('lower stay',(rear_x,745*s,732),31,10,55,BODY,2.7)
        lathe('ring',[(4,-4),(11,-4),(11,4),(4,4),(4,-4)],BODY,(rear_x,746*s,710),J,18)
        bolt((rear_x,742*s,710),6,'y',-s,J,STEEL)
        # EM0011U 28/40. Double rows and central divider are modeled
        # separately on the three large multi-plugs.
        left=[('A',352,307,32,12),('B',432,300,30,14),('C',486,309,16,17),
              ('D',447,376,52,31),('E',447,461,52,31),('G',308,411,13,22),
              ('I',357,588,21,15),('J',283,659,14,20),('K',361,649,52,32),('L',286,314,15,29)]
        right=[('A',263,300,32,12),('B',345,302,30,14),('C',459,301,16,17),
               ('D',410,377,52,31),('E',386,462,52,31),('F',252,454,16,25),
               ('G',252,375,13,23),('H',295,392,12,15),('I',386,588,21,15),
               ('J',461,658,14,20),('K',382,651,52,32)]
        for k,u,v,w,h in left if lh else right:
            f=face(s,u,v,w,h,code+k,0,TAB if k in ('D','E','I','J') else None)
            if k in ('D','E','K'):
                blk('release carrier',f(0,0,13.3),3.2,2.5,h-3,BODY,.34)
        for row,slots in enumerate(FUSES['slots'][side]):
            for col,num in enumerate(slots):
                if num<=0:continue
                item=FUSES['fuses'][str(num)]
                u=(346 if lh else 242)+col*18.45
                v=(522.5,552,581.5)[row]
                x,y,z=at(s,u,v)
                w=14.4 if num==56 else 7.12
                if num==56:x+=3.8
                blk('carrier',(x,y-s*2,z),w,4,11.84,BASE,.38)
                if item.get('blank'):
                    blk('unused',(x,y-s*4,z),w-2,.45,8.7,BLACK,.1)
                    continue
                rating=item['amps']
                with part(fuse_name(item),ASSEMBLY,'estimated',42,'mini blade fuse','',(0,-s,0),a):
                    blk('body',(x,y-s*7.6,z),4.82,7.5,10.1,COLOR[rating],.45)
                    blk('face',(x,y-s*12.3,z),5.7,2,10.95,COLOR[rating],.40)
                    for sign in (-1,1):
                        blk('test window',(x,y-s*13.4,z+4.2*sign),1.68,.31,1.22,STEEL,.07)
                    label(str(rating),(x,y-s*13.61,z),2.36,6.4,
                          BLACK if rating in (20,25) else MARK,(0,0,-1),(-s,0,0),J)
        # The integration plug faces backwards along the sill. Compare
        # the edge views on pp 30 and 42 with the front projection.
        f=plugs.frame((850,s*744,844),(0,1,0),(0,0,1))
        plugs.collar(f,'side carrier',-6,10,46,78,3,BODY)
        plugs.collar(f,'socket '+code+'Q',9,15,39,72,2,plugs.SHELL)
        plugs.blank(f,code+'Q',36,69,15)
        if not lh:
            # Third projection, from the top (p. 43).
            plugs.bank((793,-747,936),(1,0,0),(0,1,0),[('3M',21),('3N',23),('3P',19)],13,None)
        for px,pz in ((783,766),(825,882),(809,931)):
            blk('key',(px,736*s,pz),5,6,5,TAB,.6)
    if lh:
        with part('Body ECU',ASSEMBLY,'estimated',60,'back of junction block','',(0,s,0),b):
            blk('module',(795,759*s,848),84,16,69,plugs.LOCK,2.3)
            blk('retaining edge',(795,768*s,848),81,3,66,BASE,.8)
            for n in range(6):blk('rib',(770+10*n,770*s,848),3,3,48,TANG,.32)
    # Rear face, looking in from outside. Ground paths and relay names are
    # tied to this block, not to the trim panel over it.
    relays=(('Defogger relay',758,16),('Ignition relay No.2',785,23),
            ('ACC relay',814,23),('Dome relay',840,16)) if lh else (
            ('Ignition relay No.3',787,23),('ACC cut relay',761,16))
    for name,x,w in relays:
        with part(name,ASSEMBLY,'estimated',50,'back of junction block','',(0,s,0),b):
            blk('relay foot',(x,753*s,902),w+1,4,23,BASE,.6)
            blk('relay cap',(x,766*s,902),w,22,22,TAB if w==23 else BLACK,1.1)
            blk('key',(x,777*s,902),w-4,1.3,18,BASE,.5)

def dashboard():
    """4 is a six-way dash block. 5, 6 and 7 have an opposing 40P face."""
    for n,x,y,z,s in [(5,978,462,1124,-1),(6,930,-600,978,-1),(7,950,-602,1080,1)]:
        key=str(n)
        main={5:'Engine room No.2 wire, left',6:'Engine wire',7:'Engine room No.2 wire, right'}[n]
        with part('Junction block No.'+key,ASSEMBLY,'estimated',55,'bracket tabs','',(0,0,s)):
            blk('block',(x,y,z),51,99,23,plugs.SHELL,2.5)
            blk('spine',(x,y,z),57,90,9,TANG,1.5)
            for yy in (y-42,y+42):
                blk('ear',(x-28,yy,z),15,11,16,plugs.LOCK,1)
            plugs.bank((x,y,z+11*s),(0,1,0),(-s,0,0),
                  [(key+'B',25),(key+'C',32),(key+'A',21)],18,(x,y,z+46*s))
            plugs.bank((x,y,z-11*s),(0,-1,0),(-s,0,0),[(key+'D',59)],19,(x,y,z-44*s),main)
    with part('Junction block No.4',ASSEMBLY,'estimated',70,'behind center dash','',(0,0,1)):
        x,y,z=862,0,1175
        blk('carrier',(x,y,z),28,177,28,TAB,2)
        for q in (y-91,y+91):
            blk('end latch',(x,q,z),40,7,33,plugs.LOCK,.8)
        plugs.bank((x+13,y,z),(0,1,0),(0,0,1),
                   [(code,w) for code,w in zip(['4A','4B','4C','4D','4E','4F'],[26,18,22,26,32,18])],
                   16,(916,0,1175))
