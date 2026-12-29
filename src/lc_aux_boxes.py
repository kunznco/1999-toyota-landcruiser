"""RH quarter pockets. OM60B63U 214 to 215 and U.S. plate 641084H.

No.1 is above No.2. Show the retaining bands, with no assumption
about whether a kit or a warning reflector is carried. The long lid
has three hinge lands. Contours, depths and clip locations are
estimated. The pocket faces share a datum with the right-hand trim.
"""
import numpy as np
from lc_lib import loft, tube, mesh, part, smooth
from lc_frame import rrect
from lc_mat import STEEL, BLACK
from lc_cargo import G, TRIM, WEB, RECESS

UPPER=(2967,3469,1132,1214)
LOWER=(2967,3198,1018,1118)
COVERS=('Quarter storage lid, right','First-aid compartment cover')
POTS=('Quarter trim pocket No.1, right','Quarter trim pocket No.2, right')

def face(x):
    return 682-.055*(x-2967)

def panel(q):
    """Bring the cover surrounds inboard of the A/C case and roof feed."""
    v=q.copy()
    x,y,z=v.T
    for a,b,h,t in (UPPER,LOWER):
        weight=smooth(a-26,a-3,x)*(1-smooth(b+4,b+34,x))
        weight*=smooth(h-30,h-3,z)*(1-smooth(t+3,t+18,z))
        y+=weight*(face(x)-y)
    return v

def point(x,z,d=0):
    return (x,-face(x)+d,z)

def rounded(name,a,b,h,t,d,depth,r,m):
    def ring(s,f):
        return [point(x,z,f) for x,z in rrect(a+s,b-s,h+s,t-s,r-s,5)]
    e=min(1.9,r*.56,depth*.4)
    return loft(name,[ring(e,d-depth),ring(0,d-depth+e),ring(0,d-e),ring(e,d)],m,G)

def well(index,pill):
    a,b,h,t=(UPPER,LOWER)[index]
    center=(a+b)*.5
    mid=(h+t)*.5
    with part(POTS[index],'Trim','estimated',42,'retaining tabs','',(0,1,0),COVERS[index]):
        # Rolled lip and four walls. A formed shallow back keeps the
        # longer compartment clear of the rear cooler and A/C loom.
        deep=42 if not index else 75
        def ring(s,d):
            return [point(x,z,d) for x,z in rrect(a+s,b-s,h+s,t-s,6,5)]
        rings=[ring(-1.6,1),ring(-1.6,1.8),ring(-.5,2.3),
               ring(1.4,2.3),ring(3,1),ring(3,-deep+6),
               ring(6,-deep+2),ring(9,-deep)]
        loft('tray',rings,pill,G,caps=False,sharp=45)
        mesh('back',rings[-1],[tuple(range(len(rings[-1])))[::-1]],TRIM,G)
        for z in (h+2,t-2):
            for x in np.linspace(a+29,b-29,5 if not index else 3):
                rounded('tab',x-7,x+7,z-3,z+3,-10,12,1.6,TRIM)
        # The band is visible across each unoccupied well.
        path=[(a+3,-20),(a+10,-17),(a+11,-10),(a+19,-8),
              (b-19,-8),(b-11,-10),(b-10,-17),(b-3,-20)]
        loft('band',[[point(x,mid+u,y+v) for u,v in
             ((-10,0),(10,0),(10,-1.5),(-10,-1.5))] for x,y in path],WEB,G,sharp=36)
        for x in (a+9,b-9):
            rounded('loop',x-2.2,x+2.2,mid-15,mid+15,-9,9,1.9,BLACK)
            for z in (mid-14,mid+14):
                rounded('bar',x-6,x+6,z-1.7,z+1.7,-9,9,1.4,BLACK)
        if not index:
            for x in (a+45,center,b-45):
                rounded('hinge land',x-15,x+15,t-6,t-.1,2.46,12,2.5,TRIM)
                tube('pin',[point(x-8,t-1.5,3.42),point(x+8,t-1.5,3.42)],1.3,STEEL,G,14)
            # Finger recess immediately below the long door.
            rounded('pocket',center-48,center+48,h-12,h-2,1.02,.8,4.1,RECESS)
            rounded('pull',center-43,center+43,h-9,h-4,1.5,.4,1.7,WEB)
        else:
            rounded('pocket',a-15,a-3,mid-23,mid+23,2.6,1.9,5.5,RECESS)
            rounded('pull',a-12,a-6,mid-19,mid+19,2.9,.36,2,WEB)
    with part(COVERS[index],'Trim','estimated',42,
              'side clips' if index else 'upper hinge and side catches','',(0,1,0)):
        # Upper flap and lower plug cover each retain their own shadow
        # gap at the rim. Hinge knuckles stay with the upper lid.
        rounded('lid',a-2.58,b+2.58,h-2.56,t+2.55,8.36,3.38,6,pill)
        for x in (a+6,b-6):
            for z in ((mid,) if not index else (mid-23,mid+23)):
                rounded('spring',x-1.48,x+1.48,z-8,z+8,5.28,8.6,1.22,TRIM)
        if not index:
            for x in (a+45,center,b-45):
                for u in (-11,11):
                    tube('knuckle',[point(x+u-2.6,t-1.5,4.5),point(x+u+2.6,t-1.5,4.5)],1.9,TRIM,G,14)
            rounded('lift',center-41,center+41,h-3,h+1,8.76,4.5,1.9,TRIM)
        else:
            rounded('lift',a-4,a+2,mid-18,mid+18,8.19,4,1.9,TRIM)

def build(pill):
    for i in (0,1):well(i,pill)
