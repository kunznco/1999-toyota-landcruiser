"""D29 to D32 plug and actuator receptacle, EM0011U AHCS sheets 2 and 3.

The five-way plug is 90980-11960. Toyota's mating face and the
opposite actuator face in RM000001DUF000X are mirror images. Use the
cavity drawing for identification. Dimensions and clocking are estimates.
"""
import numpy as np
from lc_connectors import CAV,frame,INS,SEAL,LOCK,SHELL,SOCKET
from lc_engine_plugs import lead
from lc_frame import turn,rrect
from lc_lib import loft
from lc_mat import BRASS,BLACK,STEEL
from lc_plenum import drill
from lc_points import drop

G='Height control'
Z=(0,0,1)
FRONT=('B','W-B','R','L','Y')
REAR=('W','W-B','LG','GR','G-W')

def mount(p,d,installed):
    d=np.array(d,float)
    d/=np.linalg.norm(d)
    # Use the same physical terminal orientation on both sides.
    raw=frame(p,np.cross(Z,d),Z)
    if not installed:return raw
    def lowered(x,y,t):
        q=raw(x,y,t)
        q[2]-=drop(q[0])-drop(p[0])
        return q
    return lowered

def contacts(code):
    colors=FRONT if code in ('D29','D30') else REAR
    for n,x,y in CAV[code][0][2]:
        # Snap the two staggered lower contacts to half-pitch.
        yield round((x-99)/49.5)*2.32,2.52-y*5.04/127,colors[n-1]

def shape(f,name,profile,col,m=False,hollow=False):
    rings=[]
    for t,b in profile:
        edge=rrect(-10.55+b,10.55-b,-8.79+b,8.79-b,4.79-b,4)
        rings.append([f(x*(.946+.0061*y),y,t)for x,y in edge])
    return loft(name,rings+rings[:1]*hollow,col,G,caps=not hollow,mirror=m)

def bar(f,name,u,v,t,a,b,t2,col,m=False):
    return loft(name,[[f(u+i*a,v+j*b,s)for i,j in
               ((-1,-1),(1,-1),(1,1),(-1,1))]for s in (t,t2)],col,G,mirror=m)

def socket(p,d):
    # The molding is symmetric. The individual wire colors are not.
    f=mount(p,d,False)
    shape(f,'socket base',[(-20.2,.65),(-19.87,0),(-18.59,0)],SHELL,True)
    shape(f,'actuator socket',[(-18.72,0),(-9.05,0),(-8.73,.4),
          (-8.73,1.14),(-9.08,1.52),(-18.72,1.52)],SHELL,True,True)
    shape(f,'insert',[(-18.71,1.49),(-18.06,1.49)],INS,True)
    for x,y,_ in contacts('D29'):
        bar(f,'tab shoulder',x,y,-18.13,1.41,1.12,-17.49,BLACK,True)
        loft('actuator tab',[[f(x+i*a,y+j*b,t)
              for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
              for t,a,b in ((-17.57,.88,.37),(-11.11,.88,.37),(-10.65,.69,.18))],
              BRASS,G,mirror=True)
    for x in (-3.3,3.3):
        bar(f,'guide',x,-8.9,-18.9,.76,.34,-9.45,SHELL,True)
    bar(f,'key',0,9.12,-15.7,2.31,.69,-12.71,SHELL,True)

def plug(code,p,d):
    f=mount(p,d,True)
    insert=shape(f,'nose '+code,[(-16.96,2.72),(-16.43,2.17),(-7.52,2.17)],SOCKET)
    for x,y,color in contacts(code):
        drill(bar(f,'passage',x,y,-18,1.58,1.23,-9.36,STEEL),insert)
        for sign in (-1,1):
            bar(f,'terminal face',x,y+sign*.91,-16.32,1.26,.17,-9.32,BRASS)
        bar(f,'locking tongue',x,y,-10.25,1.46,1.18,-9.33,INS)
        turn('seal',f(x,y,0),d,[(-.35,2.12),(1.46,2.12),(2.04,1.46)],SEAL,14)
        lead('lead '+code,[f(x*k,y*k,t)for t,k in
             ((1.85,1),(3.25,.97),(7.94,.62),(11.12,.46),(12.9,.42))],color,Z,r=.87)
    shape(f,'weather seal',[(-12.1,2.22),(-11.8,1.85),(-10.92,1.85),
          (-10.78,2),(-10.26,2),(-10.14,1.85),(-9.16,1.85),(-8.94,2.22)],
          SEAL,hollow=True)
    shape(f,'plug shell '+code,[(-8.35,.26),(-7.79,-.18),(-6.19,-.18),
          (-5.83,.42),(-1.14,.42),(0,1.19)],LOCK)
    for x in (-3.19,3.19):
        bar(f,'lock rail',x,10.91,-15.91,.78,.76,-3.09,LOCK)
        bar(f,'web',x,9.09,-7.63,.77,1.59,-4.56,LOCK)
    bar(f,'lock bridge',0,10.99,-16.45,3.96,.76,-14.86,LOCK)
    bar(f,'thumb release',0,10.86,-8.34,4.04,1.02,-1.71,LOCK)
    for z in (-6.5,-4.8,-3.1):
        bar(f,'release pad',0,12.05,z-.32,3.68,.26,z+.32,LOCK)
