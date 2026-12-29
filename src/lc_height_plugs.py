"""H13 to 15 height sensor connectors. EM0011U AHCS 3, US trucks with AHC.

The front plugs are triangular, the single rear plug has a straight
row. Pin assignment follows each connector, including the signal and
reference swap. Moldings and the wall clocking remain estimates.
"""
import numpy as np
from lc_connectors import frame,CAV,INS,LOCK,SEAL,SHELL,SOCKET
from lc_frame import turn,rrect
from lc_damper_plug import bar
from lc_engine_plugs import lead
from lc_lib import loft,tube,cut
from lc_mat import BRASS,BLACK,STEEL
from lc_plenum import drill

G='Height control'
Z=(0,0,1)
codes={'HFL':'H13','HFR':'H14','HR':'H15'}
colors={'H13':('R-L','R-B','G-Y'),'H14':('R-Y','R-B','G-Y'),
        'H15':('R-B','W','G-Y')}

def contact(code):
    for n,i,j in CAV[code][0][2]:
        if code=='H15':x,y=(2-n)*4.7,0
        else:x,y=3.32*round(1-i/65.5),2.64-j*5.28/108
        yield x,y,colors[code][n-1]

def atm(p,front):
    # Receiver and plug faces align. Viewing from behind reverses the
    # EWD's left-to-right order. Each front release faces the wheel.
    s=-1 if p[1]<0 else 1
    f=frame(p,(s,0,0),(0,s,0))
    def profile(name,stations,col,hollow=False,m=False):
        rings=[]
        for t,b in stations:
            w,h=(10.24,8.66) if front else (10.63,6.32)
            q=rrect(-w+b,w-b,-h+b,h-b,4.55-b,4)
            rings.append([f(x*(.943+.009*y if front else 1),y,t)for x,y in q])
        return loft(name,rings+rings[:1]*hollow,col,G,caps=not hollow,mirror=m)
    return f,profile

def receiver(front):
    code='H13' if front else 'H15'
    p=(254,484,578) if front else (2641,252,610)
    f,profile=atm(p,front)
    t=-27.5 if front else -24.5
    profile('sensor connector base',[(t,.2),(-21.3,0),(-19.05,0)],INS,m=front)
    profile('sensor socket',[(-19.26,0),(-9.08,0),(-8.74,.4),
             (-8.74,1.16),(-9.1,1.4),(-19.26,1.4)],LOCK,True,front)
    profile('insulator',[(-19.1,1.45),(-18.62,1.45)],INS,m=front)
    for x,y,_ in contact(code):
        bar(f,'pin block',x,y,-18.81,1.34,1.1,-18.04,BLACK,front)
        bar(f,'contact',x,y,-18.14,.77,.34,-11.05,BRASS,front)
    height=8.66 if front else 6.32
    bar(f,'lock key',0,height+.55,-15.6,2,.6,-12.51,LOCK,front)

def plug(node,p,end):
    code=codes[node]
    front=code!='H15'
    f,profile=atm(p,front)
    nose=profile(code+' nose',[(-17.61,2.61),(-17.22,2.02),(-7.1,2.02)],SHELL)
    for x,y,color in contact(code):
        drill(bar(f,'passage',x,y,-18.36,1.53,1.22,-10.1,STEEL),nose)
        for s in (-1,1):
            bar(f,'contact',x,y+s*.9,-17.2,1.2,.18,-10.06,BRASS)
        bar(f,'lock',x,y,-10.22,1.37,1.14,-9.7,SOCKET)
        turn('seal',f(x,y,0),Z,[(-.46,1.82),(.97,1.82),(1.7,1.25)],SEAL,14)
        # Each lead ends inside the jacket, including on the bent RH exit.
        path=[f(x,y,1.46),f(.97*x,.97*y,3.5)]
        for k,c in ((.57,.75),(.88,.47),(1.1,.27)):
            path.append(f(c*x,c*y,0)+k*(end-p))
        lead('lead '+code,path,color,(0,1,0),.96)
    profile('weather seal',[(-12.4,2.18),(-12.14,1.78),(-11.25,1.78),
             (-11.15,1.97),(-10.58,1.97),(-10.46,1.78),(-9.56,1.78),(-9.38,2.18)],SEAL,True)
    profile('plug '+code,[(-8.35,.26),(-8,-.21),(-6.5,-.21),(-6.15,.34),
             (-1.16,.34),(-.47,1.24),(0,1.24)],INS)
    h=8.66 if front else 6.32
    for x in (-3.26,3.26):
        bar(f,'lock guide',x,h+2.06,-15.96,.74,.74,-2.97,INS)
        bar(f,'lock web',x,h+.44,-7.45,.74,1.49,-4.42,INS)
    bar(f,'lock hook',0,h+2.11,-16.62,4,.75,-15.93,INS)
    bar(f,'release',0,h+2.11,-8.35,4,1.02,-1.72,INS)
    for z in (-6.81,-5,-3.19):
        bar(f,'grip',0,h+3.31,z-.45,3.73,.24,z+.45,INS)

def rail_eyes(rails):
    from lc_points import drop
    # Subtract only from the parent inner frame section. Its vertices
    # will be lowered along the same straight datum as the eye centers.
    for x in (208,269):
        z=532+drop(x)
        for tool in tube('passage',[(x,433,z),(x,469,z)],4.48,BLACK,G,22,True):
            cut(tool,targets=rails)

