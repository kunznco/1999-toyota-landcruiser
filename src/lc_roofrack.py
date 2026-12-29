"""U.S. 2006 UZJ100 moonroof and optional three-foot Toyota roof carrier.

BRM080E RE-70/71 shows four pressings in the steel moonroof panel.
RM0010U RM000001B6U000X gives the five mounting bolts, cushions, seal,
reinforcements and covers on each side. OM60B63U pp.218 to 220 shows the
sliding cross rails, stop positions in principle and separate knobs.
Refer to MODEL.md for the field dimensions. Every profile and offset
is an estimate, including the hidden second mount and the screw length.
"""
import math
import numpy as np
from lc_lib import (part,mesh,box,loft,fillet,triangulate,panel)
from lc_mat import PAINT,BLACK,STEEL,SATIN,DARK,RUBBER,mat
from lc_panels import ROOFF
import lc_points as M

G='Roof rack'
X,Y,Z=np.eye(3)
TAU=math.tau
COAT=mat('Coated rail',(40,43,47),.49,.34,.18)
PLASTIC=mat('Carrier end cap',(29,32,36),.1,.37,.25)
CAST=mat('Carrier foot casting',(68,71,73),.68,.41)
CLAD=mat('Roof reinforcement coating',(32,31,32),.09,.66)
SLIDE=mat('Cross bar end',(38,41,42),.07,.57)
PAD=mat('Leg cushion',(25,26,28),.02,.62)
KNOB=mat('Carrier thumb knob',(19,20,20),.08,.55)
P=lambda *p:np.array(p,float)

def turn(name,p,d,profile,material,n,mirror=False):
    """Carrier hardware on a vertical or transverse axis."""
    g={'Roof':'Body','blank':'Trim'}.get(name,G)
    hollow=profile[0][1]>1 and profile[0][1]==profile[-1][1]
    path=profile+[profile[0]] if hollow else profile
    a=np.linspace(0,TAU,n,endpoint=False)[:,None]
    ring=X*np.cos(a)+np.cross(d,X)*np.sin(a)
    loft(name,[p+d*t+r*ring for t,r in path],
         material,g,caps=not hollow,mirror=mirror)

def smooth(a,b,v):
    x=np.clip((v-a)/(b-a),0,1)
    return x*x*(3-2*x)

def xy_to_uv(xy):
    """Project x,y onto the roof patch, close to a flat plane in this zone."""
    p=np.asarray(xy,float).reshape(-1,2)
    q=p+[-1160,ROOFF.V*.5]
    for _ in range(8):
        err=p-ROOFF(q)[:,:2]
        if abs(err).max()<.0005:break
        dx=(ROOFF(q+[.5,0])-ROOFF(q-[.5,0]))[:,:2]
        dy=(ROOFF(q+[0,.5])-ROOFF(q-[0,.5]))[:,:2]
        d=dx[:,0]*dy[:,1]-dy[:,0]*dx[:,1]
        q+=np.c_[err[:,0]*dy[:,1]-err[:,1]*dy[:,0],
                 err[:,1]*dx[:,0]-err[:,0]*dx[:,1]]/d[:,None]
    if abs(p-ROOFF(q)[:,:2]).max()>.005:
        raise ValueError('Roof location outside the projection zone')
    return q

def level(x,y):
    x,y=np.broadcast_arrays(x,y)
    return ROOFF(xy_to_uv(np.c_[x.ravel(),y.ravel()]))[:,2].reshape(x.shape)

def mounts():
    for i,x,w in M.ROOFM:
        for k in (-1,1):
            u=x+k*w/2
            yield i,k,u,M.roof_y(u)

def circle(x,y,r,n=20):
    t=np.linspace(0,TAU,n,endpoint=False)
    return np.c_[x+r*np.cos(t),y+r*np.sin(t)]

def rect(x,y,dx,dy,r,n=5):
    return fillet(P((x-dx,y-dy),(x+dx,y-dy),
                    (x+dx,y+dy),(x-dx,y+dy)),r,n)

def pressing(center):
    """A formed rib with a rounded shoulder, integral with the sheet."""
    a,b=1932,3338
    # Around the two radiused ends carry the same perimeter samples
    # into the surrounding panel triangulation and the rib surface.
    x=np.r_[a+np.array([0,2,5,8,12,16,22]),
            np.linspace(a+28,b-28,45),
            b-np.array([22,16,12,8,5,2,0])]
    t=np.array([-28,-26,-23,-20,-17,-13,-8,0,8,13,17,20,23,26,28])
    u,v=np.meshgrid(x,t,indexing='ij')
    d=np.minimum(u-a,b-u)
    u=u+np.where(u<(a+b)/2,1.,-1.)*(1-smooth(0,28,d))*8.5*(abs(v)/28)**4
    uv=xy_to_uv(np.c_[u.ravel(),center+v.ravel()])
    edge=uv.reshape(len(x),len(t),2)
    loop=np.vstack([edge[:,0],edge[-1,1:],edge[-2::-1,-1],edge[0,-2:0:-1]])
    p=ROOFF(uv)
    h=5.7*smooth(0,16,d)*smooth(0,14,28-abs(v))
    h*=1-.075*(v/28)**2
    p[:,2]+=h.ravel()
    m=len(t)
    faces=[(i,i+m,i+m+1,i+1) for i in range((len(x)-1)*m) if i%m!=m-1]
    mesh('Roof',p,faces,PAINT,'Body',42)
    return loop

def roof(outline,sun):
    # The edge returns around glass and rain gutters are distinct from
    # these small passages. Do not fold a sunroof-size hem into each bore.
    holes=[pressing(y) for y in (-467,-156,156,467)]+channels()
    for _,_,x,y in mounts():
        for s in (1,-1):
            holes.append(xy_to_uv(circle(x,s*y,5.1,22)))
            z=float(level(x,s*y))
            # Under-skin captive fixing. Diameters are illustrative.
            turn('Roof',(x,s*y,z),-Z,[(2.9,4.86),(2.9,9.9),(4.2,10.1),
                 (4.9,8.6),(10.3,8.6),(11,7.8),(11,4.86)],STEEL,6)
    panel('Roof',ROOFF,[outline,sun],PAINT,'Body',
          mirror=False,spacing=19,perforations=holes)
    for _,x,w in M.ROOFM:
        for s in (1,-1):
            y=s*M.roof_y(x)
            apertures=[circle(u,s*M.roof_y(u),5.0) for u in (x-w/2,x+w/2)]
            plate('Roof',rect(x,y,w/2+16,14.5,9),apertures,
                  lambda a,b:level(a,b)-3.6,lambda a,b:level(a,b)-.22,
                  STEEL,False)

def plate(label,edge,holes,bottom,top,material,mirror=True):
    p,faces=triangulate([edge,*holes],10)
    n=len(p)
    vertices=np.vstack([np.c_[p,h(*p.T) if callable(h) else np.full(n,h)]
                        for h in (bottom,top)])
    sides=set()
    for f in faces:
        for i,j in zip(f,f[1:]+f[:1]):
            if (j,i) in sides:sides.remove((j,i))
            else:sides.add((i,j))
    fs=[f[::-1] for f in faces]+[tuple(j+n for j in f) for f in faces]
    fs.extend((i,j,j+n,i+n) for i,j in sorted(sides))
    mesh(label,vertices,fs,material,'Body' if label=='Roof' else G,46,mirror,True)

def pad_xy(x,w):
    # Coated stamped reinforcement, broad circular ends and narrow neck.
    t=np.linspace(-math.pi/2,math.pi/2,18)
    u=w/2
    end=np.c_[u+11.4*np.cos(t),11.4*np.sin(t)]
    edge=np.vstack([end,[(u-5,11.4),(u-13,9.65),
               (-u+13,9.65),(-u+5,11.4)],-end,
               [(-u+5,-11.4),(-u+13,-9.65),(u-13,-9.65),(u-5,-11.4)]])
    edge[:,0]+=x
    edge[:,1]+=M.roof_y(edge[:,0])
    return edge

def ends():
    for i,x,w in M.ROOFM:
        if i==2:continue
        name={1:'front',3:'center',4:'rear'}[i]
        y=M.roof_y(x)
        yield name,x,y,float(level(x,y)),w/2


def channels():
    # The bonded clips seat below the moulding inside the pressed rain
    # gutter. A flat pad remains at each mounting pair, including the
    # covered second pair. Contour and depth follow the available envelope.
    cuts=[]
    for a,b in [(1299,1587),(1693,2057),(2191,2498),
                (2614,3204),(3320,3424)]:
        x=np.r_[a,a+5,a+11,a+17,np.linspace(a+24,b-24,
                      max(3,math.ceil((b-a-48)/26))),b-17,b-11,b-5,b]
        w=P(-13.15,-12.3,-11.8,-11.3,-10.45,-9.2,-5,0,5,
            9.2,10.45,11.3,11.8,12.3,13.15)
        u,t=np.meshgrid(x,w,indexing='ij')
        depth=3.5*smooth(0,20,np.minimum(u-a,b-u))*smooth(0,2.7,13.15-abs(t))
        for sign in (1,-1):
            v=sign*M.roof_y(u)+t
            uv=xy_to_uv(np.c_[u.ravel(),v.ravel()])
            edge=uv.reshape(len(x),len(w),2)
            cuts.append(np.vstack([edge[:,0],edge[-1,1:],
                                    edge[-2::-1,-1],edge[0,-2:0:-1]]))
            p=ROOFF(uv)
            p[:,2]-=depth.ravel()
            m=len(w)
            f=[(i,i+m,i+m+1,i+1) for i in range((len(x)-1)*m) if i%m!=m-1]
            mesh('Roof',p,f,PAINT,'Body',56)
    return cuts

def retainers():
    # RM00000196Z000X shows eight clips per side, each bonded to
    # the roof. The three inserts shown for a bare roof are omitted
    # where the installed carrier feet cover the apertures.
    with part('Roof drip moulding clips','Trim','estimated',56,
              'Eight bonded No.2 clips per side',
              move='Roof drip side finish moulding'):
        for x in (1414,1792,1986,2260,2428,2738,2943,3114):
            def along(label,profile,j,k,m):
                u=np.linspace(x+j,x+k,5)
                a=np.repeat(u[:,None],len(profile),axis=1)
                b=M.roof_y(a)+np.asarray(profile)[:,0]
                z=level(a,b)+np.asarray(profile)[:,1]
                loft(label,np.stack([a,b,z],axis=-1),m,'Trim',mirror=True)
            along('tape',[(-8,-3.27),(8,-3.27),(8,-2.94),(-8,-2.94)],
                  -14.8,14.8,CLAD)
            along('clip',[(-8.85,-2.95),(8.85,-2.95),(9.1,-2.2),
                  (7.65,-1.89),(-7.65,-1.89),(-9.1,-2.2)],-16,16,BLACK)
            for s in (1,-1):
                for a in (-8,8):
                    along('hook',[(s*b,h) for b,h in
                          [(3,-2.11),(4.15,-2.11),(5.45,.51),(6.9,.62),
                           (6.1,1.24),(4.35,1.24)]],a-4.5,a+4.5,BLACK)
            for a in (-15,15):
                along('rib',[(-3,-2.11),(3,-2.11),(3,.86),(-3,.86)],
                      a-.9,a+.9,BLACK)

def strip():
    retainers()
    # Strips clip over the fixed channel. The additional pair below the
    # front section is closed on the illustrated factory carrier.
    with part('Roof drip side finish moulding','Trim','estimated',45,
              'clip fit and end retainers',out=(0,0,1),
              move='Roof rack side rail'):
        profile=P((-11,1.0),(-10.6,2.3),(-8,2.8),(-6,2.9),(-5,2.35),
                  (5,2.35),(6,2.9),(8,2.8),(10.6,2.3),(11,1.0),
                  (10,.65),(8,.43),(7.5,1.7),(-7.5,1.7),(-8,.43),(-10,.65))
        spans=[(1298,1640-50),(1640+50,2556-55),
               (2556+55,3262-55),(3262+55,3425)]
        for a,b in spans:
            u=np.linspace(a,b,max(8,math.ceil((b-a)/18)))
            x=np.repeat(u[:,None],len(profile),axis=1)
            y=M.roof_y(x)+profile[:,0]
            z=level(x,y)+profile[:,1]
            loft('channel',np.stack((x,y,z),axis=-1),CLAD,G,mirror=True)
        for i,k,u,v in mounts():
            if i==2:
                z=float(level(u,v))
                turn('blank',(u,v,z),Z,[(-5,.1),(-5,3.35),(-2,3.76),
                     (-.1,3.76),(.12,4.51),(.3,4.51),(.45,.1)],RUBBER,18,True)


def through(x,y,w):
    return [circle(u,M.roof_y(u),5.15) for u in (x-w,x+w)]

def gradient(x):
    dx=np.array([-38,38])
    h=level(x+dx,M.roof_y(x+dx))
    return (h[1]-h[0])/76

def dogbones():
    for name,x,y,z,w in ends():
        partname=('Roof rack reinforcement, front' if name=='front'
                  else 'Roof rack reinforcements, center and rear')
        with part(partname,G,'estimated',42,
                  'Coated mounting plate',move='Roof rack side rail'):
            plate('reinforcement',pad_xy(x,2*w),through(x,y,w),
                  lambda u,v:level(u,v)+.22,lambda u,v:level(u,v)+2.57,CLAD)
    with part('Roof carrier seal',G,'estimated',42,'Center locating pin seal',
              move='Roof rack leg cushion, center'):
        _,x,w=M.ROOFM[2]
        x-=w/2
        y=M.roof_y(x)
        plate('seal',circle(x,y,8.35,28),[circle(x,y,3.85)],
              lambda u,v:level(u,v)+2.7,lambda u,v:level(u,v)+3.42,RUBBER)

def flange(name):
    if name=='front':return -28.,112.,30.,16.
    if name=='rear':return 25.,111.,30.,16.
    return 0.,74.,28.,13.

def cushion(name,x,y,z,w):
    with part('Roof rack leg cushion, '+name,G,'estimated',40,'Rubber locating nubs',
              move='Roof rack side rail'):
        side,length,width,r=flange(name)
        g=gradient(x)
        edge=rect(x+side,y,length,width,r,10)
        bores=through(x,y,w)
        top=lambda u,v:z+14.55+g*(u-x)
        plate('base',edge,bores,lambda u,v:level(u,v)+3.55,top,PAD)
        # Narrow outer return of the foot pad follows the roof roll
        # all the way down to the painted surface.
        inset=rect(x+side,y,length-2.15,width-2.15,r-2.15,10)
        def dense(loop):
            # Sample the narrow return where it bridges the drip moulding.
            p=[]
            for a,b in zip(loop,np.roll(loop,-1,axis=0)):
                n=19 if abs(a[1]-b[1])>12 else (10 if abs(a[0]-b[0])>60 else 1)
                p.extend(np.linspace(a,b,n,endpoint=False))
            return np.asarray(p).T
        a,b=dense(edge)
        lo=level(a,b)
        a2,b2=dense(inset)
        lo2=level(a2,b2)
        # The channel passes through a relief at each end of the pad.
        h=lambda u,v:.32+3.11*(1-smooth(11.8,16.3,abs(v-M.roof_y(u))))
        rings=[np.c_[a2,b2,lo2+3.9],np.c_[a2,b2,lo2+h(a2,b2)],
               np.c_[a,b,lo+h(a,b)],np.c_[a,b,lo+4.1],np.c_[a2,b2,lo2+3.9]]
        loft('lip',rings,PAD,G,caps=False,mirror=True)

def thread(center):
    # Short helical relief on the exposed end. The illustrated screw length
    # and plain shoulder are not ordering dimensions.
    rings=[]
    for a in np.linspace(0,9*TAU,145):
        d=3.55+a*1.25/TAU
        h=math.cos(a);v=math.sin(a)
        rings.append([center+[r*h,r*v,d+z] for z,r in
                      ((-.53,3.12),(-.13,3.89),(.13,3.89),(.53,3.12))])
    loft('thread',rings,STEEL,G,mirror=True,sharp=62)

def screws():
    with part('Roof rack mounting bolts',G,'estimated',40,
              '5 carrier-to-roof bolts per side','18',out=(0,0,1),
              move='Roof rack leg cover, front; Roof rack leg cover, center; Roof rack leg cover, rear'):
        for name,x,y,z,w in ends():
            g=gradient(x)
            for u in (x-w,x+w):
                if name=='center' and u<x:continue
                p=P(u,M.roof_y(u),z+g*(u-x))
                turn('plain shoulder',p,Z,[(-14.9,.1),(-14.9,2.9),(-14.25,3.23),
                     (-.3,3.23),(.75,3.89),(24,3.89),(24,.1)],STEEL,18,True)
                thread(p-18.1*Z)
                turn('bonded washer',p,Z,[(22.4,3.99),(22.4,9.1),(23,9.3),
                     (23.85,9.3),(23.85,3.99)],DARK,26,True)
                turn('washer',p,Z,[(23.85,4.03),(23.85,9.32),
                     (25.1,9.32),(25.35,8.9),(25.35,4.03)],STEEL,26,True)
                turn('bolt',p,Z,[(25.35,.1),(25.35,6.93),(30.45,6.93),
                     (31.1,6.27),(31.1,.1)],SATIN,6,True)
                turn('stamp',p,Z,[(31.1,2.1),(31.1,2.65),(31.24,2.65),
                     (31.24,2.1)],STEEL,18,True)

def base(name,x,y,z,w):
    g=gradient(x)
    k={'front':1,'rear':-1,'center':0}[name]
    side,length,width,r=flange(name)
    footprint=rect(x+side*.49,y,66 if name=='center' else 92,21.,7)
    holes=through(x,y,w)
    h=lambda u,v:z+g*(u-x)
    plate('foot',footprint,holes,lambda u,v:h(u,v)+14.8,lambda u,v:h(u,v)+20.05,CAST)
    for u in (x-w,x+w):
        p=P(u,M.roof_y(u),z+g*(u-x))
        if not k and u<x:
            # The forward socket under the center foot is sealed. It
            # accepts a locator rather than a sixth carrier-to-roof bolt.
            turn('locator',p,Z,[(-6,.1),(-6,1.8),(-1,3.25),(7,3.25),(9,4.42),
                 (19.4,4.42),(20,7.2),(21.4,7.2),(21.4,.1)],CAST,20,True)
        else:
            turn('spot face',p,Z,[(19.32,5.12),(19.32,12),(21.2,12),
                 (22.25,10.7),(22.25,5.12)],CAST,24,True)
    # Stiffening returns leave a clear socket path at both mounting positions.
    for v in (y-18.8,y+18.8):
        u0,u1=(x-63,x+63) if k==0 else sorted((x-95*k,x+71*k))
        loft('flange',[[(u,v+b,h(u,v)+c) for b,c in
             ((-1.3,18),(1.3,18),(1.3,23),(.7,24),(-.7,24),(-1.3,23))]
             for u in (u0,u1)],CAST,G,mirror=True)


def spine(x):
    y=M.roof_y(x)
    return level(x,y)+55.4

def channel(a,b,profile,mat=COAT,steps=50):
    x=np.linspace(a,b,steps)
    y=M.roof_y(x)
    z=spine(x)
    rings=[[(u,v+h,t+k) for h,k in profile] for u,v,t in zip(x,y,z)]
    loft('extrusion',rings,mat,G,mirror=True,sharp=45)

def rail():
    # Inward-facing anchor track. The two lips trap the sliding plates.
    # The underside is flat and the crown slopes down to the outside.
    a,b=1640+108,3262-108
    profile=[(-21,4.2),(-21,7.1),(-19.8,9.2),(-17,11.1),
             (-12,13.2),(-6,14.45),(1,14.9),(6.5,14.4),
             (12.7,12.5),(17.6,9.35),(20.7,5.2),(21.75,.8),
             (21.75,-6.2),(21.1,-9),(19,-11.2),(15.5,-13),
             (-17.5,-13),(-20.2,-11.8),(-21,-9.4),(-21,-4.2),
             (-18.3,-4.2),(-18.3,-9.3),(-16.4,-10.35),(14.5,-10.35),
             (17.5,-8.9),(18.7,-6.2),(18.7,.2),(17.4,4.1),
             (14.5,7.7),(10.8,10),(6,11.55),(1,12.1),(-6,11.75),
             (-12,10.45),(-16.7,8.65),(-18.3,7.1),(-18.3,4.2)]
    channel(a,b,profile)
    channel(a,b,[(-7.6,-10.5),(-5.4,-10.5),(-5.4,11.98),(-7.6,11.98)])
    # Stop at the forward limit of cross rail travel above the moonroof.
    p=P(1864,M.roof_y(1864),float(spine(1864)))
    turn('stop',p,-Y,[(8,.1),(8,3.8),(22.2,3.8),(22.4,7.5),
         (25,7.5),(26,6.5),(26,.1)],BLACK,20,True)

def drive_slot(p):
    # Cross recess in the end-foot screw head.
    for size in ((2.5,.55,.14),(.55,2.5,.14)):
        box('recess',p-size,p+size,DARK,G,.12,True)

def support(name,x,y,z,w):
    base(name,x,y,z,w)
    if name=='center':
        for side in (-1,1):
            u=x+side*17
            poly=P((-16,19.5),(-13,34),(-7,41.4),(10,41.4),(15,33),(16,19.5))
            loft('web',[[(q,y+b,z+h) for b,h in poly] for q in (u-2,u+2)],
                 CAST,G,mirror=True)
        box('seat',(x-21,y-12,z+38),(x+21,y+15,z+42.2),CAST,G,1.8,True)
        p=P(x,y+4,z+37.9)
        turn('head',p,-Z,[(0,.1),(0,6.6),(4.1,6.6),(5,6),(5,2.95),
             (1.8,2.95),(1.8,.1)],STEEL,22,True)
        turn('socket',p,-Z,[(1.9,.1),(1.9,2.9),(4.2,2.9),(4.2,.1)],DARK,6,True)
        turn('stem',p,Z,[(0,.1),(0,2.9),(13,2.9),(13,.1)],STEEL,16,True)
        return
    # The casting slides into the hollow rail. Both screws enter from below.
    side=1 if name=='front' else -1
    g=gradient(x)
    def station(u,b,h):
        a=x+side*u
        return (a,M.roof_y(a)+b,z+g*(a-x)+h)
    for b in (-12,12):
        profile=[(54,19.3),(64,35),(85,61),(105,64),(107,47),(79,18)]
        loft('rib',[[station(u,b+v,h) for u,h in profile] for v in (-2,2)],
             CAST,G,mirror=True)
    loft('shoulder',[[station(u,b,h) for b,h in ((-14,44),(14,44),
         (15,60),(10,64),(-10,64),(-15,60))] for u in (85,107)],
         CAST,G,mirror=True)
    a,b=sorted((x+side*92,x+side*168))
    channel(a,b,[(-4,-9.9),(-4,6.2),(7,7.8),(13,5.2),(13,-9.9)],CAST,7)
    for u in (121,151):
        a=x+side*u
        p=P(a,M.roof_y(a)+4,float(spine(a))-13.1)
        turn('retainer screw',p,Z,[(-3.5,.1),(-3.5,4),(-2.3,4.8),(0,4.8),
             (0,2.4),(14.5,2.4),(14.5,.1)],STEEL,16,True)
        drive_slot(p-Z*3.5)
    # Cast ears on both sides lock into the snap-on cap.
    for u in (-73,45):
        for v in (-1,1):
            q=P(*station(u,v*20.65,19.2))
            box('catch',q-[10,1.9,2.5],q+[10,1.9,2.5],CAST,G,.95,True)
            box('web',q-[8,3.48,1.7],q+[8,3.48,1.7],CAST,G,.95,True)

def nose(name,x,y,z,w):
    # The left and right end covers have soft upper corners, a crease
    # above the cushion and a narrow waist where the foot meets the rail.
    sign=1 if name=='front' else -1
    g=gradient(x)
    # station, lower edge, crown and half width
    stations=[(-133,15,20,16),(-129,14.95,24,20.8),(-119,14.95,31,24.1),
              (-103,14.95,41,26),(-85,14.95,52,27.3),(-63,14.95,63,28.3),
              (-42,14.95,70,28.5),(-19,14.95,73.4,28.5),(12,14.95,74.6,28.5),
              (44,14.95,75.1,28.4),(67,14.95,75.45,28.25),(76,15.4,75.6,28.1),
              (82,18.5,75.7,28),(89,24.3,75.9,27.7),(98,33.1,76,27.4),
              (106,36.7,76,27),(116,38.5,76,26.4),(140,39,76,25.9)]
    def shell(low,top,width):
        # Outside first, from the gutter towards the exposed shoulder.
        r=[(-.98,0),(-1,.14),(-.96,.53),(-.91,.7),(-.83,.82),
           (-.68,.88),(-.48,.95),(-.2,.998),(.12,1),(.42,.962),
           (.64,.921),(.77,.849),(.843,.741),(.913,.602),
           (.94,.518),(.955,.489),(.981,.479),(.994,.44),(.998,.32),(1,0)]
        return [(width*u,low+(top-low)*h) for u,h in r]
    sections=[]
    for u,lo,hi,width in stations:
        a=x+sign*u
        p=spine(a)-55.4
        lower=z+g*(a-x)+lo-p
        width+=1.4*smooth(86,122,u)
        outer=shell(lower,hi,width)
        inner=shell(lower+.12,hi-2.45,width-2.2)
        sections.append([(a,M.roof_y(a)+b,p+h) for b,h in outer+inner[::-1]])
    loft('cover',sections,PLASTIC,G,mirror=True,sharp=45)
    # Close the sloping nose and preserve the open socket at the inner end.
    ridge=sections[0][:20]
    loft('tip',[[(u-sign*d,b,h) for u,b,h in ridge] for d in (1.45,-.25)],
         PLASTIC,G,mirror=True,sharp=44)
    for u in (-73,45):
        v=x+sign*u
        for s in (-1,1):
            p=P(v,M.roof_y(v)+24.2*s,z+g*(v-x)+22.65)
            box('retainer',p-[8.4,2.4,.75],p+[8.4,2.4,.75],PLASTIC,G,.45,True)

def center_cap(x,y,z):
    # Center cover clips on the outboard face. The moving crossbar
    # channel in the side rail remains open on the inside.
    sections=[]
    g=gradient(x)
    for a,w,h in [(-73,18,33),(-69,23,37),(-61,25,40.4),(-40,25.7,40.6),
                  (42,25.7,40.6),(61,25,40.5),(69,23,37),(73,18,33)]:
        outline=[(w-1.6,15),(w,15),(w,22),(w-1.6,h-5),
                 (w-3,h-1),(w-6,h),(-17,h),(-17,h-2.1),
                 (w-7,h-2.1),(w-4.7,h-4),(w-3,h-9)]
        sections.append([(x+a,y+b,z+g*a+v) for b,v in outline])
    # Break the horizontal shelf around the central support.
    for i in (3,4):
        row=sections[i]
        row[6]=(row[6][0],y+17,row[6][2])
        row[7]=(row[7][0],y+17,row[7][2])
    loft('center cover',sections,PLASTIC,G,mirror=True,sharp=43)
    for s in (-1,1):
        p=P(x+68*s,y,z+g*68*s)
        box('end',p+[-1.1,-16,15],p+[1.1,21,36.45],PLASTIC,G,.7,True)
        box('retainer',p+[-3.7,-9,23],p+[3.7,8,25],PLASTIC,G,.4,True)

def carrier():
    strip()
    dogbones()
    stations=list(ends())
    for e in stations:cushion(*e)
    screws()
    with part('Roof rack side rail',G,'estimated',40,'Two end feet and one center support',
              out=(0,0,1),move='Roof rack mounting bolts'):
        rail()
        for e in stations:support(*e)
    for e in stations:
        name,x,y,z,w=e
        with part('Roof rack leg cover, '+name,G,'estimated',40,'Clips',out=(0,.25,1)):
            if name=='center':center_cap(x,y,z)
            else:nose(*e)
    with part('Roof rack cross bars',G,'estimated',40,'Side knobs and upper knobs'):
        for x in (2100,2980):crossbar(x)


def knob(p,d):
    # Four scallops and a shallow domed face. All ten adjusters are
    # hand knobs. Keep these distinct from the five mounting bolts per side.
    turn('spindle',p,d,[(-10,.1),(-10,2.9),(.68,2.9),(.68,.1)],STEEL,16)
    turn('washer',p,d,[(0,3.1),(0,6.2),(.8,6.2),(.8,3.1)],STEEL,20)
    a=np.linspace(0,TAU,40,endpoint=False)[:,None]
    lobes=1.48*np.cos(4*a)+.16*np.cos(8*a)
    v=X*np.cos(a)+np.cross(d,X)*np.sin(a)
    loft('thumb knob',[p+d*h+(r+k*lobes)*v for h,r,k in [
        (.7,5.8,0),(1.5,6,0),(4.1,6.3,.13),(5.5,7.4,.47),
        (6.4,9.3,.97),(7.6,9.9,1),(11.9,9.9,1),(13,9.51,.94),
        (14.2,8.6,.84),(14.9,7.2,.62),(15.37,5,.35),
        (15.6,2.6,.07)]],KNOB,G)

def slider(x,s):
    # The plates are trapped behind the inboard edges of the rail.
    # Curve the height of the whole end along its length to match the track.
    def ring(t):
        b,z=t
        return (x+b,s*M.roof_y(x+b),z)
    path=[(-79,-3.6),(-77.8,-7.1),(-75.2,-9.6),(-69,-10.7),
          (69,-10.7),(75.2,-9.6),(77.8,-7.1),(79,-3.6),
          (79,3.6),(77.8,7.1),(75.2,9.6),(69,10.7),(-69,10.7),
          (-75.2,9.6),(-77.8,7.1),(-79,3.6)]
    profile=np.array([ring(t) for t in path])
    a=profile[:,0]
    profile[:,2]+=spine(a)
    loft('backing',[profile-s*d*Y for d in (21.26,27.45)],SLIDE,G)
    for side in (-1,1):
        a=x+side*58
        u=M.roof_y(a)
        p=P(a,s*u,spine(a))
        d=-s*Y
        box('plate',p+d*15.35-[11.9,2.24,5.54],
            p+d*15.35+[11.9,2.24,5.54],STEEL,G,.9)
        turn('threaded sleeve',p,d,[(9.8,.1),(9.8,4.8),(14,4.8),
             (14,.1)],STEEL,18)
        turn('shaft',p,d,[(9.3,.1),(9.3,2.85),(26,2.85),(26,.1)],STEEL,16)
        turn('boss',p,d,[(27,.1),(27,9.1),(30.7,8.7),(31.7,8.1),
             (31.7,.1)],SLIDE,22)
        knob(p+d*31.75,d)
        # Inner sliding guides line up with the track inside the two knobs.
        a=x+side*18
        p=P(a,s*M.roof_y(a),spine(a))
        box('guide',p+d*16.4-[13,1.38,5.6],
            p+d*16.4+[13,1.38,5.6],SLIDE,G,.42)
        box('web',p+d*19.8-[12,3.2,2.85],
            p+d*19.8+[12,3.2,2.85],SLIDE,G,.36)

def crossbar(x):
    h=float(spine(x))
    u=M.roof_y(x)
    span=u-40
    def rise(y):
        return h+15.6*(1-(y/span)**2)
    def wing(profile,mat,name):
        r=np.linspace(-u+86,u-86,35)
        loft(name,[[(x+b,y,rise(y)+z) for b,z in profile] for y in r],
             mat,G,sharp=46)
    wing([(-35,-1.7),(-34.8,1.1),(-33.65,3.33),(-31.5,5),
          (-28,6.4),(-18,7.15),(17,7.15),(28,5.9),
          (32.3,4.1),(34.2,2.6),(35,1),(35,-1.7),
          (33.8,-3.6),(30,-5.2),(22,-6.8),(10,-7.6),
          (-8,-7.8),(-22,-7.2),(-30,-5.4),(-33.15,-4.1)],COAT,'aerofoil')
    wing([(-18,6.9),(-17,7.8),(-16,8.35),(-13.3,8.35),
          (-11.9,7.71),(-10.1,7.71),(-8.2,8.35),(9.5,8.35),
          (10.8,7.71),(12.5,7.71),(14,8.35),(16.5,8.35),
          (18,7.85),(18.7,6.9)],PAD,'wear strip')
    for s in (1,-1):
        slider(x,s)
        # Molded end socket, flared into the rail bracket.
        section=[(-1,-.13),(-1,.26),(-.97,.48),(-.91,.73),
                 (-.81,.89),(-.58,.98),(-.35,1),(.42,1),
                 (.72,.96),(.89,.8),(.98,.51),(1,.22),
                 (1,-.18),(.95,-.49),(.8,-.77),(.56,-.92),
                 (.38,-.99),(-.38,-.99),(-.61,-.9),
                 (-.83,-.73),(-.95,-.46)]
        shell=[]
        for off,w,r in [(25.5,47,10.4),(29.7,45,10.7),(39,42,11.1),
                        (54,39.7,11.35),(76,38.4,10.8),
                        (86,38.2,10.45),(89,37,9.85)]:
            y=s*(u-off)
            shell.append([(x+w*b,y,rise(y)+z*r) for b,z in section])
        loft('socket',shell,SLIDE,G)
        if s>0:
            # Width adjustment is on top of the left socket.
            p=P(x,u-58,rise(u-58)+12.2)
            turn('boss',p,Z,[(-1.9,.1),(-1.9,8.9),(0,8.55),(0,.1)],SLIDE,22)
            knob(p,Z)
        else:
            # The fixed right-hand socket has two Phillips retainers below.
            for off in (48,69):
                y=-u+off
                p=P(x,y,rise(y)-11.18)
                turn('retainer screw',p,Z,[(-2.7,.1),(-2.7,4.6),
                     (-1.7,5.13),(.4,5.13),(.4,2.4),(12,2.4),(12,.1)],STEEL,18)
                for size in ((2.48,.58,.14),(.58,2.48,.14)):
                    box('recess',p-Z*2.7-size,p-Z*2.7+size,DARK,G,.1)
