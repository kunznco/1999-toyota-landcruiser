"""US built-2005 navigation rear gate, quarter and camera leads.

EM0011U BodyL-W1 pp.1,3 to 4, NS p.5, RWW, RWD, SL, TL, IL, DLC,
PRQW and GP. BP3/BP4 are separate from the camera link through
BY1/BZ1. BH3/BH4 belong to the non-navigation installation.
"""
import numpy as np
import lc_connectors as plugs
import lc_dash_centers as centers
from lc_lib import tube,curve
from lc_mat import SATIN
from lc_power_leads import neck

X,Y,Z=np.eye(3)
G='Wiring'
# R/W/B travel inside the camera screen. The fourth terminal
# between BH1 and BY1 is the drain. NS calls out BR only after
# the screen terminates on the other side of those plugs.
COLS={'BH1':{3:'GR-L',4:'G',5:'R-L',6:'B',7:'R',9:'W'},
      'BH2':{1:'L',2:'G-W',3:'W-B',4:'B',5:'V',6:'L-B',7:'L-O',8:'L-Y'},
      'BP3':{1:'L-B',2:'V',3:'L-Y',4:'L-O',5:'L',6:'W-B',7:'GR-L',8:'G-W'},
      'BP4':{1:'L-Y',2:'B',3:'V',4:'R',5:'P',7:'G',8:'L',9:'W-B',11:'R-L'},
      'BY1':{1:'W',3:'R',4:'B'},'BZ1':{1:'BR',2:'B',3:'W',4:'R'},
      'BQ2':{1:'L-W',2:'G-B',8:'G',10:'W-B'}}
# u,v indicate the female side as seen from the leads. Length
# includes both mating halves. Clip and wire entry axes follow
# each branch, with both gate bellows remaining separate.
BANK={'BH1':(Z,X,21,14,21),'BH2':(Z,X,23,14,22),
      'BP3':(X,.8*Y-.6*Z,23,14,22),
      'BP4':(.8*X-.6*Z,Y,24,17,24),
      'BQ2':(-X,Y,24,14,23),
      'BY1':(X,Y,18,10,21),'BZ1':(Y,Z,14,14,25)}
def connector(code,p):
    if code=='BZ1':
        centers.inline(code,np.array(p,float),*BANK[code],color=plugs.INS)
    else:centers.inline(code,np.array(p,float),*BANK[code])

def branch(a,b,path,r):
    if a in BANK:code,q=a,np.asarray(path,float)
    elif b in BANK:code,q=b,np.asarray(path[::-1],float)
    else:return False
    # Pillar No.1 at BP/BH, Back Door Lower at BQ2.
    which=int((code==a)!=(code in ('BP3','BP4','BQ2','BY1')))
    u,v,w,h,l=BANK[code]
    u=u*(-1 if which else 1)
    d=np.cross(u,v)
    p=q[0]
    t=p+(l*.5+9)*d
    start=np.flatnonzero((q-t)@d>1.4)
    if not len(start):raise ValueError('short tail at '+code)
    colors=COLS[code]
    centers.fan(code,p,u,v,w,h,l,colors,t,r,which)
    if code in ('BH1','BY1'):
        points,pitch=plugs.centers(code,w-3.3,h-3,which)
        holes=dict(zip((k[0]for k in plugs.CAV[code][0][which+2]),points))
        x,y=holes[8 if code=='BH1' else 2]
        root=p+u*x+v*y+d*l*.5
        tube('camera shield drain',curve([root,root+2.6*d,t+.8*v],1.5),
             .58,SATIN,G,8,transport=True)
    qq=np.vstack((t,q[start[0]:]))
    neck(qq,r)
    tube('rear wiring sleeve',qq,r,plugs.TAPE,G,12,transport=True)
    plugs.binding(qq,r,False)
    return True

N={'Qcam':(3267,-660,808),'BY1':(3442,738,949),'BZ1':(3432,-515,713),
   'BFr':(3387.6,599.7,729.5),'BLr':(3493.5,-483.5,721)}
F3='Floor No.3 wire'
SEG=[
 (F3,9,'BFr',[(3470,541,728),(3492,511,726),(3498,398,724),
               (3498,-374,724)],'BLr'),
 (F3,3.3,'BLr',[(3483,-503,713),(3461,-515,713)],'BZ1'),
 ('Floor No.2 wire',3.3,'BZ1',[(3400,-515,713),(3374,-548,711),
         (3352,-619,727),(3320,-682,736),(3302,-705,769),
         (3282,-689,789)],'Qcam'),
 (F3,3.3,'BFr',[(3346,601,723),(3308,604,725),(3292,619,725),
      (3290,645,720),(3300,674,723),(3303,681,768),
         (3333,688,800),(3418,708,836),(3434,724,893),(3442,738,923)],'BY1'),
 ('Pillar No.1 wire',3.3,'BY1',[(3442,738,993),(3457,744,1098),
         (3462,742,1140),(3481,749,1179),(3519,749,1213),
         (3549,739,1297)],'Pup')]
def wiring(n,seg):
    n.update(N)
    seg.extend(SEG)
