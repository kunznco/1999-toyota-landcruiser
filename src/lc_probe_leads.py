"""Leads on the four threaded exhaust probes.

EM0011U ECS 8 to 9, 13 to 14 and routing 2UZFEL-P1/P2. H6 returns via
EB3, H12 returns on the engine harness. Estimated mating positions,
bends and mounting. Circuit colors are in the electrical diagram.
"""
from math import cos,sin,pi
import numpy as np
from lc_lib import tube,pipe,loft,curve
from lc_connectors import frame,collar,blank,centers,INS,SEAL,LOCK,TAPE
from lc_mat import mat,DARK,BLACK,RUBBER
from lc_frame import turn
from lc_exhaust_path import delta
G='Engine electrical'
GRAY=mat('Dark gray probe socket',(76,76,78),0,.47)
BRAID=mat('Oxygen probe heat sleeve',(133,128,115),.24,.7)
BRICK=mat('Loom retaining band',(122,66,45),.17,.64)
# node, point on installed vehicle at the two mating faces, wire routing
LEADS={
 'A50':('o11',(343,214,796),[(333,204,711),(345,200,726),(348,204,752),(343,214,768)]),
 'A51':('o21',(324,-224,849),[(336,-201,712),(358,-202,731),(360,-219,767),
                               (343,-228,802),(324,-224,820)]),
 'H6':('o12',(688,151,723),[(732,213,549),(726,199,575),(737,173,606),
                             (733,152,630),(703,142,663),(688,151,695)]),
 'H12':('o22',(726,-235,651),[(736,-218,540),(757,-227,560),(752,-245,584),
                               (733,-240,603),(726,-235,623)])
}
def endpts():
    return {node:np.array(p)+[0,0,23] for node,p,_ in LEADS.values()}
def lead(name,start):
    node,p,via=LEADS[name]
    # Exhaust meshes are lowered with the frame in lc_parts.lower().
    # Invert that transform for the ends taken from the installed EWD.
    def raw(x,y,z):return (x,y,z+float(delta(x)))
    o=np.array(raw(*p))
    end=o-[0,0,24]
    path=curve([start,*[raw(*q) for q in via],end],5)
    upstream=name[0]=='A'
    tube('heat sleeve',path,3.94 if upstream else 3.58,
         BRAID if upstream else INS,G,16,transport=True)
    for i in (2,len(path)-3):
        turn('binding',path[i],path[i+1]-path[i-1],
            [(-3,3.45),(-3,4.35),(3,4.35),(3,3.45)],TAPE,16)
    if name=='H12':
        i=len(path)//2
        turn('ID',path[i],path[i+1]-path[i-1],[(-4,3.45),(-4,4.3),(4,4.3),(4,3.45)],BRICK,16)
    f=frame(o,(1,0,0),(0,1,0))
    w=17.5 if upstream else 19
    collar(f,'lead end',-17,-5,w-2,14,2.3,GRAY)
    collar(f,'lead socket',-6.5,-1,w,16,2.7,GRAY)
    collar(f,'seal',-1.5,.05,w-.75,15,2.5,SEAL)
    for a in (-2.7,2.7):
        for b in (-2.5,2.5):
            turn('boot',o+[a,b,-19],(0,0,1),[(0,.1),(0,2.55),(3,2.4),(3,.1)],LOCK,10)
            tube('lead',[o+[a,b,-19],end],1.34,BLACK,G,9)
def harness(bundle):
    for name,(_,p,_) in LEADS.items():
        if bundle!=('Transmission wire' if name=='H6' else 'Engine wire'):continue
        w=17.5 if name[0]=='A' else 19
        o=np.array(p)
        f=frame(p,(1,0,0),(0,1,0))
        collar(f,'plug '+name,.12,12.3,w-.7,15.7,2.3,GRAY)
        collar(f,'perimeter',1,3.4,w+.5,16.7,2.4,LOCK)
        collar(f,'plug cap',12,14.6,w-2,14,2.1,INS)
        blank(f,name,w-4,12.1,14.6)
        loft('latch',[[f(x,y,z) for x,y in
            ((-3,7),(3,7),(3,9.6+d),(-3,9.6+d))]
            for z,d in ((1,0),(6,.8),(14,1.5))],GRAY,G)
        for x,y in centers(name,w-4,12.1)[0]:
            turn('seal',o+[x,y,14.5],(0,0,1),[(0,.1),(0,2.63),(2.8,2.53),(2.8,.1)],SEAL,10)
            tube('wire',[f(x,y,17),f(x*.25,y*.25,23)],1.24,BLACK,G,8)
        turn('tape',p,(0,0,1),[(21,.1),(21,4.35),(25,4.12),(25,.1)],TAPE,14)
