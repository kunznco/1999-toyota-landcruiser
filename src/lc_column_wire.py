"""Driver column breakouts, pre-Jan-2006 US vehicle.

EM0011U InpaneL-W1, sheets 1 and 4 give the four shell locations,
colors, mating pairs and face layouts. The colors below identify only
conductors established from the corresponding system sheets. The trunk
positions, sleeves, latches and local breakouts are illustrative. Sealed
SRS hardware is shown for identification only.
"""
import numpy as np
from lc_lib import tube,curve
from lc_mat import BLACK
from lc_column import p,AX,LEFT,UP
import lc_connectors as plugs
from lc_power_leads import neck
from lc_engine_plugs import lead
from lc_dash_centers import inline,fan,DASH,PANEL
import lc_srs as srs

X,Y,Z=np.eye(3)
G='Wiring'
COL='Column wire'
# EM0011U ABS 6, AHCS 4, PTPT 1, MPX-BEA 5 to 6, AS 1, FWW and
# RWW 1, TSHWL 2, CC 1. II3 pins 16 to 18 change colors at the joint.
II3={1:'G-B',2:'G-Y',3:'W-B',4:'L-O',5:'L-Y',7:'L-W',8:'R',9:'G-W',
     15:'B',16:'R',17:'W',18:'G',23:'B-R',24:'W-R',25:'BR',26:'G',
     27:'W',28:'L-R',29:'L',31:'L-Y',32:'L-R',33:'L',34:'L-B',35:'L-W',36:'P'}
II5={1:'G-O',2:'R-W',3:'R-B',4:'R-Y',5:'G-B',8:'V',9:'V-Y',
     10:'G-W',11:'G-R',12:'G-Y'}
# IH2 changes at the integration wire. ILL 2, FFL 1, CC 1, ABS 6, HS 1.
IH2={2:'G',3:'G-Y',5:'BR',6:'B-W',8:'G-O',9:'W-B'}
# SRS-BE 2, the four conductors to the spiral cable. No test contacts.
II4={1:'Y-B',2:'Y',3:'Y-O',4:'Y-V'}
COLOR={'II3':(II3,{**II3,16:'P',17:'L',18:'Y'}),'II5':(II5,II5),
       'IH2':({n:'SB'for n in IH2},IH2),'II4':(II4,II4)}

# xyz, width, depth, height, color. Dash or integration loom above, column
# below. The two banks on II3 are separated by the central indexing key.
BANK={'II3':((938,269,1011),50.,22.,31.,plugs.LOCK),
      'II5':((928,244,1012),25.,13.,26.,plugs.SHELL),
      'II4':((976,252,1011),19.,11.,24.,srs.LOCK),
      'IH2':((935,295,1012),21.,13.,25.,plugs.SHELL)}
SRS_P=p(-15.7,-42,-85)
# Every sleeve terminates at its housing. Pin views use the EWD face.
def connector(code):
    xyz,w,h,l,m=BANK[code]
    inline(code,np.array(xyz),X,Y,w,h,l,m)
    if code=='II4':
        f=plugs.frame(xyz,X,Y)
        plugs.collar(f,'SRS lock',-4,-2.5,w+1.5,h+1,1.2,srs.CLIP)

def socket():
    # On the sealed drum. Keep well clear of the shaft and wheel hub.
    f=plugs.frame(SRS_P+.45*UP,LEFT,AX)
    plugs.collar(f,'drum socket',-11.5,-7.8,16.,9.,1.7,BLACK)
    plugs.collar(f,'secondary lock',-8.,-6.7,16.,9.,1.7,srs.CLIP)
    plugs.collar(f,'SRS socket',-6.8,0,15.5,8.6,1.5,srs.LOCK)
    plugs.blank(f,'II4',13,6,.08)

def pt(y,z,d):
    return tuple(round(float(k),1)for k in p(y,z,d))
MID=[
 (DASH,5.75,'DJ',[(936,307,1062),(938,280,1057),(938,269,1050),(938,269,1040)],'II3'),
 (DASH,4.2,'DJ',[(928,302,1068),(922,264,1066),(928,244,1059),(928,244,1040)],'II5'),
 (PANEL,3.48,'J5',[(970,404,1056),(952,362,1042),(935,318,1047),(935,295,1045)],'IH2'),
 (DASH,3.5,'DJ',[(961,313,1055),(976,264,1048),(976,252,1041)],'II4'),
 (COL,5.75,'II3',[(938,269,979)],'CC'),
 (COL,4.2,'II5',[(928,244,981),(935,258,967)],'CC'),
 (COL,3.48,'IH2',[(935,295,981),(942,289,969)],'CC'),
 (COL,3.5,'II4',[(976,252,965),(1012,296,951),(1042,326,960),(1080,335,976),
   pt(-22,-43,-150),pt(-14,-38,-132),pt(-5,-44,-120),pt(-1,-48,-115),
   pt(-1,-51,-103),pt(-15.7,-53,-85)],'SRSW'),
 # PS 3, PTPT 2. I18 and T4 have no column inline on these circuits.
 (DASH,4.45,'DJ',[(958,307,1043)],'KSW'),
 (DASH,4.45,'KSW',[(983,284.3,1029.3)],'IG'),
 (DASH,4.15,'J5',[(972,436,1054),(981,418,1033),(988,424,1026)],'TL'),
 (COL,5.1,'COL',[pt(-15,-61,-148),(1083,340,968),(1030,339,946),
   (994,318,939),(965,291,955)],'CC'),
 (COL,4.,'TM',[(964,381,944),(964,336,942),(962,311,959)],'CC')]
def wiring(nodes,segments):
    nodes['CC']=(948,278,960)
    nodes['KSW']=(968,278,1029)
    nodes.update({n:q[0]for n,q in BANK.items()})
    nodes['SRSW']=pt(-15.7,-42,-85)
    segments.extend(MID)

# The face numbers below are from the connector and system sheets.
# A small R-L link bridges C16-10/17 in MPX-BEA 6. It does not enter
# the main loom. PTPT 1 does not assign its shield return a tracer.
C16={1:'G-B',2:'W-B',3:'G-Y',7:'R-Y',8:'R-B',11:'G-Y',12:'G-O',
     13:'R-W',14:'G-B',16:'W-B'}
C17={1:'B-W',2:'W-B',3:'W',4:'R',8:'V-Y',9:'L-W',10:'L-R',11:'G',
     12:'G-W',16:'V'}
C18={1:'G',4:'BR',5:'L',6:'G-O',10:'BR',11:'B-R',12:'W-R'}
C19={2:'W-B',7:'L-B',8:'L-R',10:'L-O',11:'L-Y',12:'P',13:'L-Y',
     16:'L-W',17:'L'}
T9={1:'P',3:'G-W',4:'L',6:'B',7:'G-Y',8:'G-R'}
T4={1:'W',3:'B-W',4:'G',5:'B',6:'R',7:'B-Y',8:'B-R'}
I18={2:'B-R',3:'B',4:'L-B',6:'B-R',7:'W-R',8:'B-W'}
# Lead axis, width direction and active face match lc_steering.column().
ENDS={
 'IG':('I18',I18,(-50,-29,-5),Y,21.5,10.6,13.),
 'TM':('T9',T9,(10,-17,18),UP,17.5,9.1,12.),
 'TL':('T4',T4,(-12,-22,18),AX,17.5,9.1,12.),
 'COL16':('C16',C16,-UP,LEFT,20.,13.,7.5),
 'CS':('C17',C17,-UP,LEFT,24.,11.,7.5),
 'COL18':('C18',C18,-UP,LEFT,21.,10.,7.5),
 'COL19':('C19',C19,-UP,LEFT,20.,13.,7.5),
 'SRSW':('II4',II4,-UP,LEFT,13.,6.,7.)}

def termination(key,q,r):
    code,col,n,wide,w,h,depth=ENDS[key]
    n=np.asarray(n)/np.linalg.norm(n)
    v=np.cross(n,wide)
    v/=np.linalg.norm(v)
    u=np.cross(v,n);tail=q[0]+depth*n
    pts,pitch=plugs.centers(code,w,h)
    rr=min(.78,.294*pitch)
    s=min(.28,r*1.15/max(w,h))
    pos={c[0]:x for c,x in zip(plugs.CAV[code][0][2],pts)}
    for pin,color in col.items():
        a,b=pos[pin];delta=a*u+b*v
        start=q[0]+delta
        t=tail+s*delta
        path=curve([start,start+n*1.5,.45*(start+n*2)+.55*t,t],1.2)
        lead(code+' lead',path,color,(v if b>=0 else -v)+.22*u,rr)
    if code=='T9':
        # PTPT 1 shows a dashed shield path to T9-5. Use the neutral
        # jacket material rather than extending the yellow tracer.
        a,b=pos[5]
        d=a*u+b*v
        tube('shield termination',[q[0]+d,q[0]+d+n*2,tail+s*d],
             rr,plugs.INS,G,8,transport=True)
    if code=='C16':
        x,y=[q[0]+a*u+b*v for a,b in (pos[10],pos[17])]
        lead('switch link',curve([x,x+n*3,(x+y)/2+n*4,y+n*3,y],.8),'R-L',u,rr)
    return tail,n

def branch(a,b,route,r):
    if a in BANK or b in BANK:
        code,side,sign,q=(a,1,-1,route)if a in BANK else (b,0,1,route[::-1])
        xyz,w,h,l,_=BANK[code]
        xyz=np.asarray(xyz)
        n=sign*Z
        tail=xyz+(l/2+(12 if code=='II3'else 9))*n
        fan(code,xyz+.3*n,X*sign,Y,w,h,l,COLOR[code][side],tail,r,side)
        q=np.asarray(q,float)
        if b=='SRSW':
            tq,tn=termination(b,q[::-1],r)
            i=np.flatnonzero((q-tq)@tn>1.)[-1]
            q=np.vstack((q[:i+1],tq))
            neck(q[::-1],r)
    elif a in ENDS or b in ENDS:
        key,q=(a,route)if a in ENDS else (b,route[::-1])
        q=np.asarray(q,float)
        tail,n=termination(key,q,r)
        code=ENDS[key][0]
    else:return False
    idx=np.flatnonzero((q-tail)@n>1.)
    if not len(idx):raise ValueError('short column tail '+code)
    path=np.vstack((tail,q[idx[0]:]))
    neck(path,r)
    color=srs.LOCK if code=='II4' else plugs.TAPE
    tube('column branch',path,r,color,G,10,transport=True)
    return True

