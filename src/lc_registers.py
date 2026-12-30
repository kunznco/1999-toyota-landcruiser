"""Side registers and end sections of the 2006 US instrument panel.

Approximate the curve of the dash from the same profile as lc_cabin.
The main outlet, roller and separate side-glass duct all have open
recesses instead of dark faces painted onto the surface.
"""
import numpy as np
import math
from lc_frame import rrect
from lc_lib import part,mesh,tube,loft,pchip,smooth,triangulate
from lc_mat import mat,BLACK,DARK,SATIN
from lc_year import Y99
G='Cabin'
Y0=646.
Z0=1111.
FACE=mat('Side register frame',(79,72,66),0,.5)
# 1999: photos of a US truck of this body show darker vanes in a frame of the dash color. The shape stays the 2006 one
SLAT=mat('Side vanes',(46,43,41) if Y99 else (75,68,62),0,.67)
INNER=mat('Inside the air outlet',(17,16,15),0,.92)
WHEEL=mat('Vent roller',(125,114,104),0,.47)
INK=mat('Vent marks',(194,186,177),0,.53)
CLIP=mat('Outlet grip',(43,40,38),.05,.42)
curve=pchip([1046,1051,1066,1084,1112,1142,1172,1194,1216],
            [1082,1088,1092,1092.3,1088,1078,1058,1034,1000])


def rounded(y,z,w,h,r,step=5,arc=5):
    ring=rrect(y-w/2,y+w/2,z-h/2,z+h/2,r,arc)
    out=[]
    for a,b in zip(ring,ring[1:]+ring[:1]):
        n=max(1,math.ceil(math.dist(a,b)/step))
        out.extend((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n) for j in range(n))
    return np.array(out)


def surround(d=0):
    return rounded(0,Z0,115+2*d,109+2*d,17+d,4.5,8)


def openings():
    return [rounded(0,1110.4,100,60,9,3.8,6),
            rounded(0,1152.8,92,12.6,5.25,3,6),
            rounded(0,1070.8,37,10.6,3.1,2.5,4)]


def surface(y,z):
    # Vehicle Y already includes the transverse taper at the windscreen.
    f=np.abs(y)/(.945*762)
    t=z+14*f**2*smooth(1066,1100,z)
    return 640+(curve(t)-640)*(1-.05*f**3)


def xform(y,z,d=0):
    x=surface(y,z)+d
    return np.stack(np.broadcast_arrays(x,y,z),axis=-1)


def end_face(sign,rows,finish):
    # Drop in a triangulated pad between the crown and the glovebox seam.
    # Lock all border vertices to the neighboring lofts.
    lb,rb=rows[0],rows[-1]
    frame=lb[4:]+[r[-1] for r in rows[1:-1]]+rb[4:][::-1]+[
        r[4] for r in rows[-2:0:-1]]
    border=np.array([(y,z) for x,y,z in frame])
    hole=surround(.79)
    hole[:,0]+=Y0*sign
    uv,f=triangulate([border,hole],6.1)
    vertices=xform(uv[:,0],uv[:,1])
    for a in frame:
        d=np.linalg.norm(uv-np.array(a[1:]),axis=1)
        i=d.argmin()
        if d[i]<.002:vertices[i]=a
    loft('register recess',[xform(hole[:,0],hole[:,1],d)
                                for d in (0,-.83,-6.5,-11)],finish,G,caps=False)
    return vertices,f


def pad(rows,left,right,finish):
    a=max(i for i,r in enumerate(rows) if r[6][1]<-579)
    b=min(i for i,r in enumerate(rows) if r[6][1]>585)
    for row in [r for r in rows if r[6][1]<-226]+rows[b:]:
        y=row[6][1]
        f=abs(y)/(.945*762)
        # A section at the two edges of the raised and returning surfaces.
        zz=[row[4][2],1188-14*f*f,1172-14*f*f,1152-14*f*f,
            1130-14*f*f,1112-14*f*f,1084,1066,1052,1046]
        fresh=xform(y,np.array(zz))
        if Y99 and y<0:
            # 1999: the round corner of the center panel needs an even surface here, so the rows change slowly from those beside it
            t=float(smooth(226,300,-y))
            fresh=np.array(row[4:])*(1-t)+fresh*t
        row[4:]=fresh.tolist()
    # One continuous surface with shared normals along the returns.
    # Separate strips leave a hard lighting seam at the change in curvature.
    pts=[]
    faces=[]
    verts={}
    def index(q):
        key=tuple(np.round(q,3))
        if key not in verts:
            verts[key]=len(pts)
            pts.append(q)
        return verts[key]
    def strip(rings):
        prev=None
        for row in rings:
            cur=[index(q) for q in row]
            if prev is not None:
                for j in range(len(cur)-1):
                    face=tuple(dict.fromkeys([prev[j],prev[j+1],cur[j+1],cur[j]]))
                    if len(face)>2:faces.append(face)
            prev=cur
    import lc_defrost as demist
    # The grille and both light sensors pass through the upper skin.
    x0=max(i for i,r in enumerate(rows) if r[1][1]<-612)
    x1=min(i for i,r in enumerate(rows) if r[1][1]>614)
    strip([r[:2] for r in rows])
    for outer in (rows[:x0+1],rows[x1:]):
        strip([r[1:3] for r in outer])
    uv,panels=demist.roof(rows[x0:x1+1],finish)
    ids=[index(q) for q in uv]
    faces.extend(tuple(ids[j] for j in face) for face in panels)
    strip([r[2:5] for r in rows])
    strip([r[4:12] for r in rows[a:b+1]])
    # Leave the meter harness and rear sockets accessible. The
    # shroud hides the opening between the two returns.
    # EM0011U, InpaneL-P2. Separate access for C12/C13 at the
    # left of the meter, and C14/C15 toward the center stack.
    g=max(i for i,r in enumerate(rows) if r[6][1]<220)
    h=min(i for i,r in enumerate(rows) if r[6][1]>304)
    i=max(i for i,r in enumerate(rows) if r[6][1]<409)
    j=min(i for i,r in enumerate(rows) if r[6][1]>521)
    for portion in (rows[a:left],rows[right:g+1],rows[h:i+1],rows[j:b+1]):
        strip([r[11:] for r in portion])
    for sign,group in [(-1,rows[:a+1]), (1,rows[b:])]:
        v,f=end_face(sign,group,finish)
        ids=[index(q) for q in v]
        faces.extend(tuple(ids[j] for j in face) for face in f)
    mesh('continuous upper pad',pts,faces,finish,G,59)


def outlet(sign):
    cy=sign*Y0
    def p(y,z,d=0):
        return xform(cy+y,z,d)
    def ring(u,d,shrink=0):
        y,z=u.T
        if shrink:
            y=y-np.clip(y,-1,1)*shrink
            z=z-np.clip(z-(z.min()+z.max())/2,-1,1)*shrink
        return p(y,z,d)
    def wire(name,points,r,color):
        tube(name,[p(*q) for q in points],r,color,G,8,transport=True)
    def cap(name,u,d0,d1,color,bevel=.28):
        loft(name,[ring(u,d0),ring(u,d1-bevel),ring(u,d1,bevel)],color,G,sharp=35)
    def ear(y,z):
        # G screw, 5 by 14 mm. One at each side of the register.
        # Accessible from the back once the pad is removed.
        boss=rounded(y,z,9.4,12.5,3.45,4.,4)
        loft('tab',[ring(boss,-9.45),ring(boss,-16.8)],CLIP,G,sharp=41)
        center=p(y,z,-16.9)
        from lc_lib import lathe_x
        lathe_x('screw G',center,[(.1,-2.41),(3.3,-2.41),(4.43,-1.14),
                 (4.43,.34),(.1,.34)],SATIN,G,14)

    with part('No.1 register' if sign==1 else 'No.4 register',
              'Instrument panel','traced',25,'two G screws','',(-1,0,0),'Instrument panel'):
        rim=surround(0)
        slot,top,roller=holes=openings()
        uv,f=triangulate([rim,*holes],4)
        mesh('perimeter',p(uv[:,0],uv[:,1],2.78),f,FACE,G,54)
        loft('outer radius',[ring(rim,2.78),ring(rim,2.54,-.29),
             ring(rim,1.92,-.42),ring(rim,-4,-.31),ring(rim,-11.4,.42),
             ring(rim,-15,1.76)],FACE,G,caps=False,sharp=49)
        for i,u in enumerate(holes):
            loft('inlet lip',[ring(u,2.78),ring(u,2.61,.46),
                ring(u,2.08,.91),ring(u,1.17,1.13),ring(u,-.5,1.14)],FACE,G,
                caps=False,sharp=49)
            loft('inner port',[ring(u,-.54,1.14),ring(u,-2,.98),ring(u,-14.1,.95)],
                INNER,G,caps=False)
        # Open housing with duct throat for the front port. Vane surfaces
        # follow the crown. Their rear edges roll back into the outlet.
        behind=rounded(0,1110.4,98.22,58.2,8,4,6)
        loft('throat',[ring(behind,-13.92),ring(behind,-32.97,1.6),
             ring(behind,-40,3.12),ring(behind,-40,4.52),
             ring(behind,-32.7,3.26),ring(behind,-14,1.38)],CLIP,G,caps=False)
        cap('dark channel',behind,-39,-37.8,INNER)
        cap('side glass channel',top,-17,-13.94,INNER)
        cap('roller recess',roller,-16,-12.,INNER)
        for y in np.linspace(-40.3,40.3,8):
            path=[]
            for z in np.linspace(1083.8,1137.0,6):
                path.append([p(y+m,z,d) for m,d in
                         ((-.66,-13.25),(-.68,-27),(.19,-29.05),(.7,-25.2),
                          (.68,-13.19),(.39,-12.77),(-.43,-12.77))])
            loft('vertical vane',path,CLIP,G,sharp=50)
        for i,z in enumerate(np.linspace(1086,1134.7,6)):
            bounds=46.03 if i in (0,5) else 47.79
            rows=[]
            for y in np.linspace(-bounds,bounds,13):
                rows.append([p(y,z+dz,x) for x,dz in
                        ((-11,-.43),(-10.41,-.92),(1.51,-1.43),(2.54,-1.29),
                         (3.22,-.70),(3.26,.21),(2.84,.97),(1.91,1.25),
                         (-8.41,1.02),(-10.7,.48))])
            loft('horizontal vane',rows,SLAT,G,sharp=45)
        cap('adjuster',rounded(0,1105.46,16,4,1.3,2.,4),1.29,6.07,CLIP)
        cap('adjuster mark',rounded(0,1105.45,6.7,.86,.36,2.,2),5.89,6.31,SATIN,.12)
        for i in range(-3,4):
            u=i*10.68
            loft('side glass guide',[[p(u+(z-1152.8)*.24+m,z,d) for m,d in
                         ((-1.04,-14),(-1.1,1.51),(-.6,2.01),(.76,2.09),(1.11,1.7),(1.11,-14))]
                         for z in (1147.04,1152.8,1158.57)],FACE,G,sharp=55)
        # Vertical-axis open/closed wheel and molded limit marks.
        for j in range(-5,6):
            t=j*.19
            u=14.85*math.sin(t)
            d=-10.33+14.85*math.cos(t)
            cap('grip',rounded(u,1070.74,2.18,6.4,.62,2.,3),-11.29,d,WHEEL,.35)
        cap('wheel pointer',rounded(0,1070.74,1.42,4.76,.48,2.,3),
            3.94,4.95,INK,.15)
        for k in (-1,1):
            q=k*25.39
            wire('wheel end',[(q-3,1068.1,3.05),(q-3,1073.3,3.05),
                 (q+3,1073.3,3.05),(q+3,1068.1,3.05),(q-3,1068.1,3.05)],.4,INK)
            if k>0:
                for j in (-1,1):
                    wire('wheel off',[(q-2.61,1070.7+j*2.14,3.05),
                         (q+2.61,1070.7-j*2.14,3.05)],.38,INK)
            else:
                for h in (-1.3,.02,1.33):
                    wire('wheel on',[(q-2.61,1070.65+h,3.05),
                         (q+2.61,1070.65+h,3.05)],.33,INK)
            ear(51.24*k,1119)


def registers():
    for s in (1,-1):
        outlet(s)
