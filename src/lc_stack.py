"""US navigation center stack, 2006 MY.

Toyota RM0010U RM0000018T4000X (components with navigation),
RM0000018T5000X (bracket sequence), RM0000018NR000X and
RM000001BUX000X (connector groups). These are approximate housings.
Layouts do not imply an installed option or terminal population.
"""
import numpy as np
from lc_lib import part, loft, box, bolt, pipe, tube, lathe_x
from lc_mat import mat, BLACK, STEEL, SATIN, RUBBER
import lc_connectors as plugs
from lc_year import Y99

G='Cabin'
AL=mat('Head unit aluminum',(151,152,148),.68,.47)
ABS=mat('Amplifier black case',(54,53,49),.05,.36)
SH=mat('Pressed radio brackets',(133,133,122),.46,.51)
C=(947,-6,1144)
D=(983,-17,1097)
R=(914,-8,979)
C28=(930,166,1020)
C28WIRE='Instrument panel wire, to C28'
SW1='Center cluster integration switch No.1'
BOARD='Integration control board'
HOUSING='Integration control housing'
PANEL='A/C control assembly'
KNOBS='Integration control knobs'
# 1999: right half of the outline of the black center panel, from the top center down (y, z). The upper corners are round and the top is a low arch.
# An estimate from photos of a US truck of the 1998 model year. TOP99 is the part above the radio frame.
TOP99=[(0,1203.5),(60,1203.1),(100,1202),(122,1200.5)]
RIM99=TOP99+[(130,1199.5),(138,1198),(146,1195.6),(153,1192.6),(159,1188.9),(164,1184.6),(169,1178.6),(173,1171.5),(176.4,1163),
       (179.2,1152),(181.7,1138),(183.8,1120),(185.2,1100),(186,1078),(186,1058),(185.3,1038),(183.4,1018),(180.4,998),(176.2,976),
       (170.6,954),(164.4,937),(158,925.6),(150,916.4),(141,909.8),(131,905.6),(122,904)]
def rim99(z):
    # outer half width of the panel at the height z, below its top corner
    return float(np.interp(z,[b for a,b in RIM99[:3:-1]],[a for a,b in RIM99[:3:-1]]))
def panel_switch(xf):
    # The short leads come off with the registers. The long 24-way lead
    # belongs to the panel below the radio (RM0000018T3000X fig 1).
    with part(SW1,'Instrument panel','estimated',35,out=(-1,0,0),move='Center register L'):
        housing('back',(1078,151,981),(17,26,69),ABS,3)
        for y in (137,165):
            housing('clip',(1078,y,982),(12,2,30),BLACK,1)
            for z in (961,997):housing('claw',(1083,y,z),(8,4,5),SATIN,1)
        for z in (960,1001) if Y99 else (947,970,1001):
            # Stay behind the cap on each switch. The hazard cap has
            # a shorter skirt than the two oval ones below it.
            stop=3.71 if z==1001 else 5.71
            housing('plunger',(xf(z)-stop-9.52,151,z),(19.04,15,9),BLACK,2)
        short_lead(1)
    with part('Center register R','Instrument panel','traced',25,out=(1,0,0)):
        if not Y99:                               # 1999: no lamp for the passenger airbag, so no lamp body and no lead behind the right register
            housing('passenger lamp',(1077,-151,1003),(21,27,21),ABS,3)
            short_lead(-1)

def short_lead(s):
    P=lambda x,y,z:(x,s*y,z)
    pipe('register sleeve',[P(1076,150,1008),P(1068,145,1018),P(1060,131,1020),
                            P(1040,118,1016),P(1034,119,995),P(1035,122,978)],
         4.7,RUBBER,G,14,step=4)
    housing('short plug',P(1035,122,972.36),(13,20,13.35),plugs.RESERV,1.65)
    housing('detent',P(1027,122,973),(3,6,10),plugs.SHELL,.66)
    for dy in (-6,-3,0,3,6):
        housing('web',P(1041.5,122+dy,972),(1,1,12),plugs.RESERV,.4)

def integration():
    # Model the open folded frame and the two clipped branch exits.
    # The front panel, four caps, switch board and housing can be
    # inspected separately. The US vehicle photographed has a blank
    # cap in position two. Other markets have a rear heater switch.
    with part(HOUSING,'Air conditioning','estimated',32,'2 screws','',(-1,0,0),PANEL):
        for x,z,w,d in [(1039,911,81,2),(1039,940,81,2),(1000,925,2,30)]:
            housing('chassis',(x,0,z),(w,180,d),SH,1)
        for s in (-1,1):
            housing('housing edge',(1047,s*89,925),(68,2,27),SH,.8)
            housing('tab',(1076,s*95,926),(5,14,14),SH,1.5)
            bolt((1073,s*94,926),3,'x',-1,G,STEEL)
            housing('clamp',(1008,s*72,909),(10,8,3),ABS,.8)
            for k in range(6):
                housing('slot',(1020+k*8,s*58,909.9),(3.1,30,.53),ABS,.22)
    pcb=mat('Switch PCB',(33,91,66),.1,.5)
    with part(BOARD,'Air conditioning','estimated',32,out=(-1,0,0),move=HOUSING+'; '+KNOBS):
        housing('board',(1050,0,920),(54,171,2.5),pcb,.68)
        housing('key board',(1078,0,928),(2.5,173,20),pcb,.55)
        for k in range(6):
            housing('chip',(1038,-55+k*22,923),(12,13,4),ABS,.65)
        for s in (-1,1):
            bolt((1031,s*79,918.7),3,'z',-1,G,STEEL)
            housing('socket',(1014,s*68,926),(25,17,10.3),plugs.RESERV,1)
            # Keep both local couplers distinct from the C28 shell.
            P=lambda x,y,z:(x,s*y,z)
            pipe('switch lead',[P(1010,68,927),P(991,72,927),P(986,84,916),
                               P(992,108,915),P(1021,121,918),P(1035,122,940),
                               P(1035,122,956)],4.2,BLACK,G,12,step=3.5)
            housing('register socket',P(1035,122,959),(14,22,13),ABS,1.62)
            housing('socket lip',P(1035,122,964),(16,23,3),BLACK,.78)
        for y in (63,20,-23,-67):
            housing('tactile switch',(1082,y,928),(6,11,9),BLACK,1)
            housing('cap stem',(1090.04,y,928),(12.06,8,6),plugs.RESERV,.75)
        housing('wire clamp',(1009,12,925),(36,18,11),ABS,1.7)
        pipe('C28 sleeve',[(1005,12,925),(981,16,925),(958,59,927),(953,109,931),
                           (962,143,942),(983,162,980),(989,166,1009),
                           (982,166,1019),(974,166,1020)],5.3,RUBBER,G,14,step=4)
        housing('pigtail socket',(969.5,166,1020),(15,36,14.5),ABS,2)
        plugs.bank((962,166,1020),(0,-1,0),(0,0,1),[('C28',34)],14,C28,C28WIRE)

def housing(n,c,size,m,r=1):
    a=np.array(c)
    b=np.array(size)*.5
    box(n,a-b,a+b,m,G,r)

def amplifier():
    with part('Front A/C amplifier','Air conditioning','estimated',38,
              '2 screws','',(-1,0,0),'Radio receiver bracket L'):
        housing('case',(1016,0,1149),(30,154,70),ABS,3.2)
        housing('back',(1001,0,1149),(3,155,70),SH,1.4)
        housing('cover',(1000,0,1149),(3,150,65),ABS,.8)
        for y in range(-66,67,11):
            housing('web',(997.9,y,1166.5),(2.5,1.45,24),ABS,.42)
            housing('lower web',(997.9,y,1123.5),(2.5,1.45,10),ABS,.42)
        for y in (-82,82):
            housing('flange',(1017,y,1158),(5,14,23),SH,1.8)
            bolt((1014,y,1158),4,'x',-1,G,STEEL)
            housing('backing pad',(1026.0,y,1158),(14.7,11,17),ABS,1.3)
        plugs.bank((998.5,0,1141),(0,-1,0),(0,0,1),
                    [('A47',40),('A46',36),('A45',57)],20,C,'Instrument panel integration wire')

def display():
    # The display plugs form a separate row below the front amplifier.
    housing('multidisplay lower housing',(1038,0,1094),(25,171,32),AL,2.6)
    for y in (-77,77):
        housing('rear pad',(1033,y,1093),(14,6,28),BLACK,1)
    plugs.bank((1025,0,1094),(0,-1,0),(0,0,1),
               [('M5',44),('M6',46),('M7',25)],21,D,'Instrument panel integration wire')
    for y in (-95,95):
        housing('lug',(1036,y,1110),(18,12,24),AL,2)
        bolt((1027,y,1110),5,'x',-1,G,STEEL)

def receiver():
    housing('shroud',(982,0,977),(67,187,60),AL,2)
    housing('receiver plate',(946.8,0,977),(3.2,180,56),SH,1.3)
    plugs.bank((945,0,978),(0,-1,0),(0,0,1),
               [('R36',40),('R38',40),('R37',26)],21,R,'Instrument panel integration wire')
    for z in (956,998):
        for y in range(-57,58,9):
            housing('vent',(944.6,y,z),(1.6,5,2),BLACK,.44)
    for y in (-83,-78,-73,-68):
        housing('fin',(941,y,977),(9,2.45,46),AL,.6)
    for z in (966,990):
        lathe_x('coax',(944,74,z),[(.1,-1),(7,-1),(7,-11),(4,-11),(4,-2),(.1,-2)],SATIN,G,14)
        lathe_x('insulator',(944,74,z),[(.1,-4),(3.9,-4),(3.9,-10),(.1,-10)],BLACK,G,14)
    for y in (-85,85):
        for x in np.linspace(968,1004,5):
            housing('cooling slot',(x,y,1007),(3,9,.85),BLACK,.25)

def brackets():
    # Return lips and projecting mounting ears, as seen with the LH and
    # RH radio brackets removed. Bracket names use the vehicle's sides.
    for side,s in [('L',1),('R',-1)]:
        y=s*99
        with part('Radio receiver bracket '+side,'Audio','estimated',40,
                  ('3 screws and 4 bolts' if s==1 else '1 screw and 2 bolts'),'',
                  (0,s,0),'Center register' if s==1 else 'Multi-display (navigation)'):
            for x,z,dx,dz in [(1028,1017,19,136),(992,992,75,22),
                            (989,961,65,19),(966,979,15,36),
                            (1014,939,87,18),(1031,1101,15,56),(1020,1149,26,55)]:
                housing('bracket',(x,y,z),(dx,2.6,dz),SH,1.1)
            for x,z,dx in [(1011,1120,37),(1024,1061,25),(980,952,54),(995,1001,74)]:
                housing('flange',(x,y+s*4,z),(dx,9,2.0),AL,.5)
            mounts=[(974,964),(1005,987),(1030,1096),(1022,1167)] if s==1 else [(974,964),(1005,987)]
            for x,z in mounts:
                tube('boss',[(x,y,z),(x,y+3*s,z)],6.3,SH,G,16)
                bolt((x,y+s*3,z),4,'y',s,G,STEEL)
            # RM0000018T5000X, steps 4-6. Screws through thin tabs.
            for x,z in ([(1012,939),(1023,1024),(1029,1119)] if s==1 else [(1012,939)]):
                tube('screw head',[(x,y+1*s,z),(x,y+3*s,z)],4,STEEL,G,14)
                for a,b in ((4,.67),(.67,4)):
                    housing('recess',(x,y+s*3,z),(a,.46,b),ABS,.2)
            for z in (932,1171):
                x=1011 if z>1000 else 1055
                yy=s*112
                housing('ear',(x,yy,z),(4,30,23),SH,1.5)
                tube('bush',[(x-3,yy+s*4,z),(x+3,yy+s*4,z)],6.4,RUBBER,G,16)
                bolt((x+3,yy+s*4,z),6,'x',1,G,STEEL)

def aperture(name,profile,slot,d0,d1,finish,xf):
    """Loft tapered strips around an open center for the center-stack parts.
    profile entries are z and outer half width in mm. slot is the inner width
    on each side. Leave a small bevel along both edges of the visible lip."""
    for s in (1,-1):
        rows=[]
        for z,w in profile:
            edge=slot(z) if callable(slot) else slot
            if name=='surround, upper' and z>=1172:edge=127.68
            # The switch housing fills the recess behind the LH register.
            d=min(d1,-41) if name=='surround, lower' and z>=901 else d1
            pts=[(edge,d0),(w,d0),(w,d-1.6),(w-1.6,d),
                 (edge+1.3,d),(edge,d-1.4)]
            rows.append([(xf(z)+d,s*y,z) for y,d in (pts if s<0 else pts[::-1])])
        shell=loft(name,rows,finish,G,sharp=39)
        if name.startswith('surround, '):
            from lc_center_face import cut_slots
            cut_slots(shell,s,name=='surround, upper')
        if name=='surround, upper':
            from lc_lib import cut
            from lc_cabin import face
            bore=[(126.5,1066),(176.5,1066),(176.5,1140),
                  (173.5,1160),(169,1177),(126.5,1177)]
            cut(face('register through port',[(s*y,z) for y,z in bore],
                     -71,-33,BLACK,3,1),targets=[shell])

# The lower panel curls inward beside the center stack. The glovebox
# aperture, cluster and driver knee trim impose three different edges.
def cheeks(xf,glove_edge,lower,upper,pad=None):
    # z, inside width, driver edge, passenger edge. The center register
    # itself is a separate clip-on part. Leave a small reveal at the seam.
    low=[(863.5,115,152,167),(878,124,160,184),(893,133,164,202),
         (900,132,166,213),(904,131,168,226),(920,152,177,230.35),
         (948,171,186,230.55),(975,177.6,197,230.55),(994,182,202,230.55),
         (1023,184.2,207,231),(1045.5,185.91,207,232.3)]
    high=[(1046,185.93,207,232.3),(1060,186.9,186.95,232.6),
          (1107,183.63,184.1,232.9),(1130,181.92,185.55,233.1),
          (1172,170.95,179,233.5),(1184,161.22,177,233.6),
          (1194,152.95,175,233.6),(1196,132,174,233.6)]
    if Y99:
        # The lower corners follow the 1999 outline. The frame around the panel has the color of the dash pad.
        low=[(863.5,115,152,167),(878,124,160,184),(893,133,164,202),(900,133.5,166,213),(904,134,168,226),(906,139,169,227)]
        low+=[(z,rim99(z)+1.2,v,w) for z,v,w in [(910,170,228),(916,173,229.5),(925,178,230.4),(937,182,230.5),(954,189,230.55),
              (976,197,230.55),(998,203,230.55),(1023,207,231),(1045.5,207,232.3)]]
    for s in (-1,1):
        for rows,m in [(low,lower),(high,upper)]:
            if rows is high and (s==1 or Y99):
                # The near-vertical LH wall is the cluster jamb.
                continue
            q=[]
            for z,u,v,w in rows:
                if s==1 and z>1039.35:
                    z,u=1039.35,185.28
                end=v if s==1 else w
                front=xf(z)
                if rows is high:
                    out=np.interp(z,[1046,1066,1107,1130,1172,1184,1194,1196],
                                      [1078,1089,1087,1081,1058,1046,1034,1029])
                elif s<0:out=glove_edge(z)-1
                else:out=1057+(z-1040)*.34
                n=end-u
                ret=min(front-18,out+1) if z<926 else front-13
                strip=[(ret,u),(front-1.6,u),(front-.44,u+1.45),
                       (front-.51,u+n*.28),(front+(out-front)*.31,u+n*.56),
                       (out+(front-out)*.148,end-min(5,.08*n)),(out,end)]
                q.append([(x,s*y,z)for x,y in (strip if s<0 else strip[::-1])])
            if Y99:
                k=3 if s<0 else 4           # the seam between the frame and the light lower panel. On the driver's side the whole strip belongs to the frame
                if s<0:
                    loft('center reveal',[r[:k+1] for r in q],upper,G,caps=False,closed=False,sharp=43)
                    loft('center reveal',[r[k:] for r in q],lower,G,caps=False,closed=False,sharp=43)
                else: loft('center reveal',q,upper,G,caps=False,closed=False,sharp=43)
                continue
            loft('center reveal',q,m,G,caps=False,closed=False,sharp=43)
    # Swept edge between the controls and the ash receiver.
    z=[892.42,894.5,898,902.3,903.42]
    loft('control panel lower reveal',[[(xf(h)+d,k,h) for h,d in
         zip(z,(-5,-2.2,-.62,-.68,-2.1))] for k in (-134,-116,-91,0,91,116,134)],
         upper if Y99 else lower,G,caps=False,closed=False,sharp=50)
    if Y99:
        frame99(xf,upper,pad)
        corners(xf,upper)
        return
    # A rolled hood wraps the upper corners and joins the meter hood.
    # Both returns meet the pad without exposing the cavities beside
    # the display to a viewer sitting in the front seats.
    arch=[]
    for k in np.linspace(-152,152,29):
        a=k/152
        h=5.45*(1-a*a)
        z=1195.45
        v=[(-28,z),(-2.9,z),(2,z+.63),(4.16,z+3.44+h*.54),
           (4.7,z+7.1+h),(3.24,z+12+h),(-1.4,z+16.7+h),
           (-7.85,z+21.27+h),(-15,z+23.4+h)]
        arch.append([(xf(q)+d,k,q)for d,q in v])
    loft('display arch',arch,upper,G,caps=False,closed=False,sharp=52)
    for s in (1,-1):
        panels=[]
        for y,z in [(152,1195.45),(155,1192.36),(160,1186.42),
                     (165,1180.28),(171,1172.96),(175,1157.8),(179,1142.25),
                     (182,1131.4),(184,1105.18),(185.9,1076.2)]:
            outer=1218.85-(y-152)*(.45 if s<0 else .22)
            land=1217.-(y-152)*.19 if s>0 else 1213.-(y-152)*.61
            w=(y-152)/34
            end=(1070.+15*w if s>0 else 1057.-9*w)
            pts=[(xf(z)-28,z),(xf(z)-2.9,z),(xf(z)+2,z+.63)]
            for t1,d in [(.15,4.16),(.305,4.7),(.513,3.24),(.714,-1.4),(.909,-7.85),(1,-15)]:
                u=z+(outer-z)*t1
                pts.append(((1-t1*w)*(xf(u)+d)+t1*w*end,u))
            pts.extend([(end-11,land),(end-31,land-2.6)])
            panels.append([(x,s*y,h) for x,h in pts])
        loft('cap return',panels,upper,G,caps=False,closed=False,sharp=51)
    corners(xf,lower)

def corners(xf,finish):
    for s in (1,-1):
        # Lower corner of the radio surround.
        corner=[]
        for z,y,w in [(893,128,143),(900,120.94,143),(903.6,120.91,141),
                      (906,121.18,122.15),(914,121.18,121.77),(920,121.18,121.77),
                      (933,121.47,121.77)]:
            d=-5.1 if z>903.6 else -1.84
            corner.append([(xf(z)+dd,s*u,z)for dd,u in
                       [(-18,y),(d,y),(d-.32,w),(-19,w)]])
        loft('corner infill',corner,finish,G,caps=False,closed=False,sharp=45)

def frame99(xf,finish,pad):
    """1999: the frame of the dash color around the upper half of the black panel. It rolls out of the opening and runs into the dash pad.
    pad holds the rows of the dash pad. Its lower edge, column 11, is the outer end of this frame. The driver's side meets the hood of the meter instead."""
    def walk(p,n):
        p=np.asarray(p,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; u=np.linspace(0,t[-1],n)
        return np.stack([np.interp(u,t,p[:,k]) for k in range(p.shape[1])],1)
    rim=[q for q in RIM99 if q[1]>=1058]+[(rim99(1046),1046)]
    rows=sorted((r for r in pad if -225.5<r[6][1]<.5),key=lambda r:-r[6][1])
    edge=[(r[11][0],-r[11][1],r[11][2]) for r in rows]
    side=[(x,-y,z) for x,y,z in rows[-1][11:14]]
    # top, corner and side: the two curves get the same number of points in each stretch
    A=[walk([q for q in rim if q[0]<=138 and q[1]>1190],24),walk([q for q in rim if 1120<=q[1] and q[0]>=138],70),walk([q for q in rim if q[1]<=1120],20)]
    B=[walk([q for q in edge if q[1]<=151],24),walk([q for q in edge if q[1]>=149],70),walk(side,20)]
    P=np.vstack([A[0],A[1][1:],A[2][1:]]); T=np.vstack([B[0],B[1][1:],B[2][1:]])
    n=np.gradient(P,axis=0); n=np.c_[-n[:,1],n[:,0]]; n/=np.linalg.norm(n,axis=1,keepdims=True); n*=np.sign(n[0,1])
    def section(p,m,t,s):
        out=[(xf(p[1])+d,*(p+m*e)) for d,e in ((-28,.5),(-3,.5),(.4,.9),(1.7,1.9))]
        x,y,z=out[-1]
        for k in np.linspace(0,1,10)[1:]:
            h=k*k*(3-2*k)
            out.append((x+(t[0]-x)*h,y+(t[1]-y)*k,z+(t[2]-z)*k))
        return [(x,s*y,z) for x,y,z in out]
    loft('center frame',[section(p,m,t,-1) for p,m,t in zip(P,n,T)],finish,G,caps=False,closed=False,sharp=52)
    # Driver's side: the frame ends under the hood of the meter, as the 2006 one does.
    panels=[]
    for y,z in walk([q for q in RIM99 if q[1]>=1078],52):
        w=max(0.,(y-152)/34)
        outer=1218.85-max(0.,y-152)*.22
        land=1217.-max(0.,y-152)*.19
        end=1070.+15*w
        pts=[(xf(z)-28,z+.5),(xf(z)-3,z+.5),(xf(z)+.4,z+.9)]
        for t1,d in [(.15,3.2),(.305,4.2),(.513,3.24),(.714,-1.4),(.909,-7.85),(1,-15)]:
            u=z+(outer-z)*t1
            pts.append(((1-t1*w)*(xf(u)+d)+t1*w*end,u))
        pts.extend([(end-11,land),(end-31,land-2.6)])
        panels.append([(x,y,h) for x,h in pts])
    loft('cap return',panels,finish,G,caps=False,closed=False,sharp=51)
