"""Left and right kick-panel connections on the pre-January 2006 US truck.

EM0011U InpaneL-W1, W2, F 28 and 40. Positions and rotation are
illustrative. Pin backs are registered by number. Only a subset of the
conductors is shown. See the connector index for the mating faces.
"""
import numpy as np
from lc_lib import tube,curve,loft
from lc_engine_plugs import lead
import lc_connectors as plugs
from lc_power_leads import neck
from lc_junctions import at
X,Y,Z=np.eye(3)
G='Wiring'

# Center, length on the plug axis, width, thickness, bundle radius.
# The two 42-position gray halves are common to ID4 and IV4. IA2
# comes from Engine Room No.2, separate from the three Dash plugs.
BANK={
    'IA2':((803,701,724),26,27,15,3.6),
    'ID3':((829,701,710),24,19,15,3.2),
    'ID5':((858,702,710),26,32,16,4.7),
    'ID4':((898,703,710),30,41,19,4.6),
    'IV3':((816,-702,712),25,24,17,3.6),
    'IV4':((854,-702,712),30,41,19,4.9)}
CON=[(code,p,(l,w,h),('left' if p[1]>0 else 'right')+' kick panel')
     for code,(p,l,w,h,_)in BANK.items()]

# EM0011U AHCS, ABS, AC-REA, ECS, SH, PS, AS-NS 3 to 4, NS 2,
# DLC 1 to 6, WDLC 6, IL 4 and GP 1, 3 to 4.
# The navigation audio branch uses IV3-3 and -4 at the RH
# kick panel even for the two front LH speaker leads.
WIRE={
    'ID5':{1:'L-R',2:'L-Y',3:'V',4:'B-Y',5:'B-R',6:'B-L',12:'LG',13:'GR',14:'G-W',
           15:'W',16:'R',17:'L',18:'Y',19:'B'},
    'ID3':{4:'G-Y',5:'W',6:'R-B',8:'R-G',9:'B-R'},
    'IA2':{5:'W',6:'B',9:'B',14:'G',15:'R',18:'L'},
    'ID4':{10:'L',11:'B-R',12:'L-B',13:'L-R',14:'BR',15:'R-L',16:'R-L',17:'L',18:'V',37:'B',38:'Y',39:'L-B',
           40:'L-R'},
    'IV4':{7:'R-G',15:'B',16:'W',17:'R',18:'W-B',22:'LG-R',31:'B',32:'Y',35:'L-B',
           36:'L-R',40:'R-L',41:'B'},
    'IV3':{1:'LG',2:'L',3:'P',4:'V',16:'L-Y'},
    '2K':{1:'Y-R',9:'L-Y',10:'R-Y',13:'Y-G',16:'B-Y',19:'Y-B',21:'Y-R',24:'G-B',25:'GR-L',27:'R-W',29:'L-W',
          33:'W-B',38:'V',39:'R-B',42:'L-B'},
    '3K':{1:'Y-R',2:'GR',5:'V',8:'L-Y',16:'L-Y',17:'GR',18:'L-B',19:'L-W',26:'R-B',
          33:'B-W',34:'L-B',35:'B-W',39:'B-W',42:'LG'},
}
# The 2K and 3K bundles leave the cowl blocks directly. A wire
# passing through an ID or IV pair uses that pair's own route.
FLOOR={1:'Floor No.1 wire',-1:'Floor No.2 wire'}
N={'ID':(834,737,674),'IV':(837,-736,673),
   'IDU':(852,693,754),'IVU':(843,-693,756)}
N.update({code:item[0]for code,item in BANK.items()})
BUNDLE=[
    ('Dash wire',8,'KL',[(857,700,778)],'IDU'),
    ('Dash wire',6,'JR',[(831,-693,772)],'IVU'),
    (FLOOR[1],5,'JL',[(811,705,760),(781,704,752),(781,714,715),(790,723,702),
                  (808,726,687),(820,733,680)],'ID'),
    (FLOOR[-1],5.6,'JR',[(811,-705,760),(791,-700,749),(794,-717,720),
                  (807,-727,699),(820,-735,681)],'IV')]
def side(code):
    return 1 if BANK[code][0][1]>0 else -1
for code,(p,l,w,h,r) in BANK.items():
    s=side(code)
    x,y,z=p
    up=('IDU' if s>0 else 'IVU')
    down='ID' if s>0 else 'IV'
    a=(x,y,z+l/2+14)
    b=(x,y,z-l/2-14)
    leadout=[]
    if code=='IA2':
        up='KL'
        leadout=[(824,687,756)]
    trunk='Engine room No.2 wire, left' if code=='IA2' else 'Dash wire'
    BUNDLE.append((trunk,r,up,[*leadout,a],code))
    BUNDLE.append((FLOOR[s],r,code,[b],down))

def wiring(nodes,segments):
    nodes.update(N)
    segments.extend(BUNDLE)

def frame(code,sign):
    p,l,w,h,_=BANK[code]
    s=side(code)
    return plugs.frame(p,-s*sign*X,-s*Y)

def connector(code):
    """Mated pair with separate entry grids, latch, guide and seam."""
    p,l,w,h,_=BANK[code]
    f=frame(code,1)
    gray=code in ('ID4','ID5','IV4')
    body=plugs.LOCK if gray else plugs.SHELL
    seam=plugs.SEAL
    plugs.collar(f,'receptacle',-.41*l,-.08*l,w-1,h-1,1.55,body)
    plugs.collar(f,'collar',-.09*l,0,w,h,1.6,body)
    plugs.collar(f,'seam',-.01*l,.034*l,w-1.65,h-1.14,1.4,seam)
    plugs.collar(f,'insert',.032*l,.41*l,w-.95,h-.88,1.5,body)
    for sign,which in ((1,0),(-1,1)):
        g=frame(code,sign)
        plugs.collar(g,'terminal lock',.39*l,l/2,w-2.25,h-1.85,1.23,body)
        plugs.blank(g,code,w-3.75,h-3,l/2,which)
        for d in (-1,1):
            xx=d*(w/2-.64)
            pts=[(xx-1,-h*.33),(xx+1,-h*.33),(xx+1,-h*.23),(xx-1,-h*.23)]
            loft('rail',[[g(a,b,c*l)for a,b in pts]for c in (.05,.37)],body,G)
    for d in (-1,1):
        pts=[(3.15*d-.7,h/2-1.5),(3.15*d+.7,h/2-1.5),
             (3.15*d+.7,h/2+2),(3.15*d-.7,h/2+2)]
        loft('latch rail',[[f(a,b,c)for a,b in pts]for c in (-4,2)],body,G)
    loft('latch',[[f(a,h/2+b+t,c)for a,b in ((-2,0),(2,0),(2,1.28),(-2,1.28))]
             for c,t in ((-4,.25),(4,.35),(8,1.6),(10,1.6))],body,G)

def fanout(code,f,w,h,start,end,which=0):
    pts,pitch=plugs.centers(code,w,h,which)
    r=min(pitch*.295,.8)
    numbers=[row[0]for row in plugs.CAV[code][0][2+which]]
    for k,(x,y) in zip(numbers,pts):
        if k not in WIRE[code]:continue
        offset=(f(x,y,start)-f(0,0,start))*.19
        u=f(x,y,start+.1)
        p=curve([u,f(x,y,start+2.5),.56*f(x,y,start+4)+.44*end,end+offset],2.35)
        lead(code+' wire',p,WIRE[code][k],(1,.45,.24),r)

# Front-door harness, at rest. The dash grouping extends as far
# as each hinge boot. This does not splice the separate door harnesses
# into Dash wire. The IC2/IY2 pairs, cowl block plugs and Ii1/Ij1
# antenna leads are parallel connections shown on different sheets.
# EM0011U DLC 1 to 6, PW 1 to 4, IL 2 to 5, MH 1, RCM 1, AS-NS 3 to 4,
# MPX-BEA 2, 9, 11 to 15 and the two cowl block faces F28/F40.
WIRE.update({
    'IC2':{1:'V',2:'P',11:'B',12:'G-W',13:'L-B'},
    'IY2':{1:'L',2:'LG',4:'L-O',11:'W',12:'G-B',14:'R-W'},
    '2I':{1:'B-W',2:'L-W',3:'V',4:'R',7:'L',8:'W-B'},
    '2J':{2:'R-W',4:'Y-R',10:'Y-B',11:'G-R',14:'W'},
    '3I':{1:'L',2:'L',3:'V',5:'L-B',7:'G-W',8:'L-W',9:'W-B'},
    '3J':{3:'W',4:'Y-B',7:'R',10:'Y',11:'G',13:'G-O',14:'G-B'},
})

def door_frame(code):
    s=1 if code=='IC2' else -1
    p=np.array((718,s*743,841),float)
    # Local positive axis points toward the front door harness.
    n=np.array((-.66,.44*s,.62))
    n/=np.linalg.norm(n)
    u=np.cross(Z,n)
    u/=np.linalg.norm(u)
    return p,u,np.cross(n,u),28,22,26

def door_pair(code):
    import lc_dash_centers as dash
    dash.inline(code,*door_frame(code))

def door_leads(s,q):
    import lc_dash_centers as dash
    code='IC2' if s>0 else 'IY2'
    p,u,v,w,h,l=door_frame(code)
    n=np.cross(u,v)
    main=np.asarray(q,float)
    d=lambda x,y,z:np.array([x,s*y,z],float)
    seat=d(670,768,875)  # where both door branches enter the sleeve
    for sign,which in ((1,0),(-1,1)):
        tail=p+sign*(l/2+11)*n
        dash.fan(code,p,sign*u,v,w,h,l,WIRE[code],tail,3.6,which)
        if sign>0:
            path=curve([tail,tail+7*n,d(686,762,865),seat],3)
        else:
            link=main[np.where(main[:,0]<=751)[0][0]]
            via=[d(740,708,795),link,d(773,701,772),d(794,705,772)] if s>0 else [
                d(739,697,794),link,d(770,690,776),d(792,703,773)]
            path=curve([tail,tail-7*n,*via,main[0]],3)
        neck(path,3.6)
        tube(code+' branch',path,3.6,plugs.TAPE,G,10,transport=True)
    # Two separate outlets on each J/B. Do not thread these circuits
    # through the adjacent 20-position connector.
    cp='2' if s>0 else '3'
    hub=d(780,716,797) if s>0 else d(786,716,810)
    for letter,U,V,W,H,r in [('I',357 if s>0 else 386,588,21,15,3.7),
                             ('J',283 if s>0 else 461,659 if s>0 else 658,14,20,3.25)]:
        key=cp+letter
        x,y,z=at(s,U,V)
        face=lambda a,b,c:np.array((x-s*a,y-s*c,z+b))
        tail=face(0,0,24)
        fanout(key,face,W-4.5,H-4,12,tail)
        via=[d(804,710,802)] if letter=='I' else [d(832,717,787),d(812,719,792)]
        path=curve([tail,*via,hub],3)
        neck(path,r)
        tube(key+' leads',path,r,plugs.TAPE,G,10,transport=True)
    via=[d(756,718,822),d(740,718,841),d(722,718,846)] if s>0 else [
         d(761,718,812),d(742,715,841),d(722,712,846)]
    path=curve([hub,*via,d(708,718,850),
                d(695,730,857),d(689,749,866),seat],3)
    tube('cowl block branches',path,5.15,plugs.TAPE,G,12,transport=True)
    i=np.flatnonzero(main[:,0]<666)[0]
    tube('to door sleeve',np.vstack((seat,main[i:])),8,plugs.TAPE,G,12,transport=True)

def branch(a,b,q,r):
    """Sleeve stops at the fanout. The trace goes to the plug center."""
    if b in ('DML','DMR'):
        door_leads(1 if b=='DML' else -1,q)
        return True
    if (a,b) in (('JL','ID'),('JR','IV')):
        s=1 if a=='JL' else -1
        code='2K' if s==1 else '3K'
        x,y,z=at(s,361 if s==1 else 382,649 if s==1 else 651)
        face=lambda i,j,k:np.array((x-s*i,y-s*k,z+j))
        tail=np.array((811,705*s,760))
        fanout(code,face,47.5,28,12,tail)
        path=np.asarray(q)
        first=np.where(path[:,0]<805)[0][0]
        route=np.vstack((tail,path[first:]))
        neck(route,r)
        tube('floor branch',route,r,plugs.TAPE,G,10,transport=True)
        return True
    if a not in BANK and b not in BANK:return False
    sign=1 if b in BANK else -1
    code=b if sign>0 else a
    _,l,w,h,_=BANK[code]
    route=np.asarray(q[::-1] if sign>0 else q,float)
    # The shaped transition starts before the first bend. Keep this
    # point fixed, otherwise a guide radius could bury the terminals.
    g=frame(code,sign)
    tail=g(0,0,l/2+8)
    z=(route[1:,2]-tail[2])*sign
    if not np.any(z>1):raise ValueError('short kick panel lead '+code)
    route=np.vstack((tail,route[1+np.where(z>1)[0][0]:]))
    neck(route,r)
    fanout(code,g,w-3.75,h-3,l/2,tail,0 if sign>0 else 1)
    tube('kick lead',route,r,plugs.TAPE,G,10,transport=True)
    return True
