"""Rear door handoffs at the center pillars, U.S. 2006 UZJ100.

EM0011U BodyL-W1 pp.1 to 2, PW pp.2 to 4,7, WDLC pp.3 to 4, IL p.3,
AS and AS-NS pp.3 to 4. Two parallel plugs share each loom, with
the speaker leads changing color at BC3. Plug position, attachment,
fan-out and wire diameters are illustrative. Read pin numbers at
the mating face in the EWD, not from the installed backs.
"""
import numpy as np
import lc_connectors as c
from lc_lib import box, tube, loft, curve
from lc_mat import mat
from lc_engine_plugs import lead

G='Wiring'
BLUE=mat('Rear door 10P blue',(64,106,160),0,.47)
BLUE2=mat('Rear door 10P retainer',(50,82,127),0,.49)
X,Y,Z=np.eye(3)
# (floor, door) if the insulation color changes at the joint.
WIRE={
 'BA3':{1:'L',2:'Y',3:'B',8:'V',9:'L-B',10:'W-B'},
 'BC3':{1:'L',2:('W','Y'),3:('R','B'),8:'V',9:'L-B',10:'W-B'},
 'BA4':{1:'R',2:'G-Y',10:'Y-B',11:'W',12:'W-B',13:'GR-L',14:'W-B'},
 'BC4':{1:'R',2:'G-R',10:'Y-B',11:'W',13:'GR-L',14:'W-B'},
}

def connector(code,p,size):
    l,w,h=size
    f=c.frame(p,-Y,X)
    col,trim=(BLUE,BLUE2) if code.endswith('3') else (c.SHELL,c.LOCK)
    for a,b,k,m in ((-.39,-.08,.94,col),(-.08,.02,1.,col),
                    (.02,.065,.92,c.SEAL),(.065,.412,.91,col)):
        c.collar(f,code+' shell',l*a,l*b,w*k,h*k,2,m)
    for sign,which in ((1,0),(-1,1)):
        face=c.frame(p,-sign*Y,X)
        c.collar(face,'terminal lock',l*.38,l*.481,.83*w,.83*h,1.1,trim)
        c.blank(face,code,.72*w,.724*h,.481*l,which)
        for u in (-.36,.36):
            for t in (.15,.3):
                tube('stiffener',[face(u*w,-.41*h,t*l),face(u*w,.41*h,t*l)],.52,col,G,6)
    for u in (-4.9,4.9):
        box('latch guide',f(u+.9,h*.42,-4),f(u-.9,h*.5+3.1,4),col,G,.52)
    loft('latch',[[f(u,h*.5+y,z) for y,z in ((-.96,8),(1.2,6),(2.95,-6),
           (2.95,-9),(1.3,-9),(1.15,-5),(-.61,3))] for u in (-3.35,3.35)],trim,G)

def branch(dst,path,r,housings):
    q=np.asarray(path,float)
    side='BA' if dst=='DWL' else 'BC'
    for sign,which in ((1,0),(-1,1)):
        stem=q[q[:,2]>840] if sign>0 else q[q[:,2]<700][::-1]
        tube('rear door sleeve',stem,r,c.TAPE,G,12,transport=True)
        c.binding(stem,r,False)
        for code,pos,(l,w,h),_ in housings:
            if not code.startswith(side) or code not in WIRE:continue
            f=c.frame(pos,-sign*Y,X)
            start=f(0,0,.481*l+14.8)
            end=stem[0]+sign*Z
            split=curve([start,start+sign*Z*6,end-sign*Z*10,end],3.7)
            rad=4.6 if code[-1]=='3' else 4.2
            tube('rear door branch '+code,split,rad,c.TAPE,G,10,transport=True)
            tube('binding',[start,start+sign*Z*4.4],rad+.3,c.INS,G,10)
            xy,_=c.centers(code,w*.72,h*.724,which)
            for (n,*_),(a,b) in zip(c.CAV[code][0][2+which],xy):
                col=WIRE[code].get(n)
                if col is None:continue
                if isinstance(col,tuple):col=col[int(sign>0)]
                base=f(a,b,l*.481+.11)
                tip=start+.31*(b*X-sign*a*Y)
                pts=curve([base,base+sign*Z*4,(base+tip)*.5,
                           tip-sign*Z*1.7,tip+sign*Z*1.3],2.1)
                lead(code+' lead '+str(n),pts,col,X if b>0 else -X,
                     .99 if code[-1]=='3' and n in (1,10) else .73)

