"""US MY06 center console and rear floor harness separations.

EM0011U routing InpaneL-W2 pp.1,4 and BodyL-W1 pp.1 to 4, plus
NS, AS-NS, AC-REA, ABS, AHCS, ECS, GP, TT, TL, TSHWL, BL, SL,
DLC and MPX-BEA. Each connector is a pair. Cavity locations and
wire color follow the corresponding diagrams. Spacing, clip positions,
sleeve profiles and local branches are estimates. Remaining holes
are unassigned here and may be populated on the installed truck.
"""
import numpy as np
import lc_connectors as plug
import lc_dash_centers as dash
from lc_lib import tube,curve
from lc_mat import BLACK,SATIN,mat
from lc_power_leads import neck

X,Y,Z=np.eye(3)
F1,F2,F3='Floor No.1 wire','Floor No.2 wire','Floor No.3 wire'
FR='Frame wire'
BLUE=mat('Floor junction blue',(49,100,164),.05,.43)
WH,GR=dash.WHITE,dash.GRAY
# Position, width/height axes, envelope and shell. u × v points
# toward the first wire named in each EM0011U connector title.
# BB1 is called BC1 in the original scene graph. It is unrelated
# to Bc1 on the right frame rail. The gray 8P joins the left
# sill loom to the tank branch, rising slightly toward the sill.
BB_U=np.array([-.831,-.556,0])
BB_U/=np.linalg.norm(BB_U)
BB_V=np.cross([-.52,.79,.335],BB_U)
BB_V/=np.linalg.norm(BB_V)
BANK={
 'BB1':((2200,690,704),BB_U,BB_V,23.5,13.8,22,GR),
 'BD2':((3394,645,708),X,Z,23,18,23,BLUE),
 'BD3':((3361,645,709),X,Z,34,12,23,WH),
 'BD4':((3322,645,710),X,Z,33,13,23,GR),
 'BF2':((3441,565,680),X,Z,20,12,22,GR),
 'BF3':((3415,565,681),X,Z,21,17,22,GR),
 'BF4':((3390,565,681),X,Z,17,20,22,BLACK),
 'BL1':((3448,-569,691),X,Z,21,17,22,GR),
 'BL3':((3423,-569,691),X,Z,16,12,22,GR),
 'BL4':((3398,-569,691),X,Z,19,12,22,GR),
 'BL5':((3377,-569,691),X,Z,14,12,22,GR),
 'BW1':((3339,-696,858),-X,Y,26,12,23,WH),
 'IP3':((1527,-71,800),Y,Z,28,12,22,WH),
 'Ig1':((997,-168,854),X,Y,49,20,27,GR)}
N={k:v[0]for k,v in BANK.items()if k!='BB1'}
N.update(IGC=(994,-167,925),BF45=(3330,677,719),BI=(3407,529,676),
         BL=(3386,-609,705),BLf=(3449,-533,700))
# Ig1-12 shield drain is modeled separately. A change from B-W
# to R-L at BW1-1 applies to the A/C sub wire side only.
COL={
 'BB1':{1:'Y-R',2:'B',5:'Y-B',6:'Y-G',8:'W-B'},
 'IP3':{1:'BR',2:'W-B',3:'B',4:'G',5:'R',7:'W',8:'O',9:'L-Y',
        11:'L',12:'P',13:'W',14:'W',15:'P',16:'L',17:'GR',18:'G-R'},
 'BD2':{1:'W-B',6:'G-W',7:'G-W',8:'G',9:'G-B',10:'W-B',11:'B',
        12:'R-B',13:'G',15:'L',17:'W-L'},
 'BD3':{1:'B-Y',2:'Y-G',6:'R',7:'G',9:'B',10:'W',12:'W-B',13:'W-L',
        14:'Y',15:'R-Y',16:'GR-R',17:'GR-G',18:'R-G',19:'R-W',20:'L',
        21:'B-R',22:'L-B',23:'L-R',24:'BR'},
 'BD4':{1:'B',2:'L',3:'Y',4:'R',5:'W',6:'GR',7:'G-W',8:'LG',9:'GR-L',
        12:'V',13:'B-Y',14:'B-R',15:'B-L',16:'L-Y',17:'L-R',18:'W',
        19:'R-B',20:'G-Y'},
 'BF2':{1:'B',2:'W',4:'W-B',5:'R',6:'G'},
 'BF3':{7:'L-R',8:'L',9:'W',10:'G-W',11:'GR',12:'LG'},
 'BF4':{1:'V',2:'B',3:'W',4:'B-Y',5:'R-B',6:'Y',7:'B-R',8:'L-Y',
        9:'B-L',10:'R',11:'G-Y'},
 'BL1':{6:'R-B',7:'Y-G',12:'W-B'},
 'BL3':{6:'G'},
 'BL4':{1:'R-W',2:'R-G',3:'W-L',4:'Y',5:'R-Y',6:'GR-G',7:'GR-R',8:'G-W'},
 'BL5':{1:'G-Y',2:'GR-L'},
 'BW1':{1:'B-W',2:'LG-R',3:'Y',4:'Y-G',5:'W-L',6:'R',7:'LG',
        8:'W-B',10:'R-Y'},
 'Ig1':{7:'Y',8:'W',9:'R',10:'G',11:'B',15:'G',16:'O',17:'P',18:'Y',
        19:'W',20:'R',21:'B',36:'BR',37:'B-R',39:'P',40:'L-B'}}
SEG=[
 (F3,4,'BFr',[(3389,549,723),(3367,511,722),(3303,489,720),
        (3172,408,717),(3070,292,703),(3081,260,706),
        (3095,183,710),(3112,138,712),(3183,-27,705),(3192,-43,707)],'CPMC'),
 (F3,7,'BLr',[(3486,-520,713),(3461,-533,700)],'BLf'),
 (F2,5,'RQ',[(3349,-705,818),(3342,-698,824),(3339,-696,830)],'BW1'),
 ('A/C sub wire',4.9,'BW1',[(3339,-696,913),(3339,-696,950),(3343,-696,977)],'ACvalve'),
 ('Dash wire',5.5,'DRA',[(959,-173,1113),(977,-168,1072),(990,-162,1033),
        (984,-164,979)],'IGC'),
 ('Dash wire',5.5,'IGC',[(997,-168,890)],'Ig1'),
 (F2,5.5,'Ig1',[(997,-168,822),(1029,-184,797),(1072,-196,792),
        (1141,-203,772),(1170,-212,753),(1202,-224,729),
        (1262,-236,677),(1322,-235,643),(1340,-233,634)],'STO')]
for k,r in {'BD2':4.6,'BD3':5.4,'BD4':5.3,'BF2':3.2,'BF3':3.4,
            'BF4':4.4,'BL1':3.3,'BL3':2.4,'BL4':3.6,'BL5':2.5}.items():
    a,b,m,n={'BD':('BFr','BF45',F3,F1),'BF':('BI','BFr',FR,F3),
             'BL':('BL','BLf',F2,F3)}[k[:2]]
    x,y,z=N[k]
    SEG.extend([(m,r,a,[(x,y-27,z)],k),(n,r,k,[(x,y+27,z)],b)])

def wiring(n,seg):
    n.update(N)
    seg.extend(SEG)

def connector(code):
    p,u,v,w,h,l,col=BANK[code]
    dash.inline(code,np.array(p,float),u,v,w,h,l,color=col)

def branch(a,b,path,r):
    if a=='BC1':a='BB1'
    if b=='BC1':b='BB1'
    if a in BANK:code,which,q=a,1,np.array(path,float)
    elif b in BANK:code,which,q=b,0,np.array(path,float)[::-1].copy()
    else:return False
    p,u,v,w,h,l,_=BANK[code]
    if which:u=-u
    d=np.cross(u,v)
    p=q[0]
    t=p+(l*.5+9)*d
    keep=np.flatnonzero((q-t)@d>1.7)
    if not len(keep):raise ValueError('short lead at '+code)
    c=COL[code]
    if which and code=='BW1':c={**c,1:'R-L'}
    dash.fan(code,p,u,v,w,h,l,c,t,r,which)
    if code in ('Ig1','IP3'):
        points,pitch=plug.centers(code,w-3.3,h-3,which)
        holes=dict(zip((k[0]for k in plug.CAV[code][0][which+2]),points))
        x,y=holes[12 if code=='Ig1' else 6]
        root=p+u*x+v*y+d*l*.5
        tube('shield drain',curve([root,root+2.7*d,t+.5*v],1.4),
             .53,SATIN,'Wiring',8,transport=True)
    q=np.vstack((t,q[keep[0]:]))
    neck(q,r)
    tube('floor branch',q,r,plug.TAPE,'Wiring',12,transport=True)
    plug.binding(q,r,False)
    return True
