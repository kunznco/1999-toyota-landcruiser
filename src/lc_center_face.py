"""Center outlets and trim for the US 2006 navigation stack.

RM0000018T4000X assembly members, RM0000018T5000X illustration 1
clip positions and OM60B63U control layout. The register and switch
profiles follow the photographed LHD truck. Setbacks are estimates.
"""
import numpy as np
import math
from lc_lib import loft,mesh,box,tube,cut,lathe_x,fillet,ccw,offset,triangulate,resample
from lc_mat import mat,BLACK,RUBBER,SATIN,STEEL
from lc_frame import rrect
import lc_controls as ctl
from lc_cabin import XF,face,rect,CONS,KEYS,SILV,UPPER,SCREEN,MARK
from lc_year import Y99

G='Cabin'
GUN=mat('Black center bezel',(29,28,28),.05,.5) if Y99 else mat('Dark satin bezel',(75,72,68),.37,.4)      # 1999: the radio, the clock strip and the air conditioning panel are black in the photo of the dash in the 1999 brochure
LCD99=mat('Lit display, green',(142,160,52),0,.4,emit=.3)      # the radio and the clock show a yellow-green display in that photo
SILK=mat('Brushed display trim',(163,161,158),.46,.5)
LENS=mat('Clock filter',(20,19,19),.22,.22)
LINER=mat('Display recess',(31,30,31),.03,.76)
INNER=mat('Inside center vent',(19,19,18),0,.87)
VANE=mat('Vent vanes',(51,48,46),.08,.57)
CAP=mat('Receiver buttons',(40,39,38) if Y99 else (68,64,61),.05 if Y99 else .23,.45 if Y99 else .4)

def q(uv,depth):
    y,z=np.array(uv).T
    x=XF(z)+(depth(y,z) if callable(depth) else depth)
    return np.stack((x,y,z),-1)

def roundrect(y,w,lo,hi,r,N=7):
    return np.array(rrect(y-w,y+w,lo,hi,r,N))

def front(name,outer,ins,depth,finish,gap=5):
    uv,fs=triangulate([outer,*ins],gap)
    return mesh(name,q(uv,depth),fs,finish,G,51)

def reveal(name,rows,finish):
    return loft(name,[q(uv,d) for uv,d in rows],finish,G,caps=False,sharp=43)

def ridges(name,y,z,rd,w,start,end,mat,m=26):
    a=np.linspace(start,end,m)
    pts=np.c_[y+rd*np.cos(a),z+rd*np.sin(a)]
    tube(name,q(pts,w),.4,mat,G,8,transport=True)

def screen():
    # The LCD sits behind the switch bank and the curved overhang.
    # Keep the screen off. The clock and anti-theft indicator are
    # physical features, not a simulated fault or operating readout.
    face('backing',rect(-119.94,119.94,1094.45,1194),-40,-33.5,LINER,5)
    bezel=roundrect(0,119.9,1094.42,1194.11,5.6)
    port=roundrect(.3,86,1097.4,1188.7,5.47)
    def d(y,z):
        return .05+.62*(1-(y/120.)**2)+np.minimum(3.48,np.maximum(0,(z-1173)*.21))
    front('display frame',bezel,[port],d,SILK)
    reveal('framed edge',[(bezel,d),(roundrect(0,120.47,1094.4,1194.55,4.9),-1.4),
           (roundrect(0,120.47,1094.4,1194.55,4.9),-31),(bezel,-37)],SILV)
    inner=roundrect(-1.3,75,1099.7,1177.3,4.8)
    stage=roundrect(-.07,83.7,1098.06,1187.23,6.15)
    reveal('bevel',[(port,d),(stage,lambda y,z:d(y,z)-.33),
        (roundrect(-.38,81.76,1098.58,1186.8,6.9),-1.12)],SILV)
    reveal('sunshade',[(roundrect(-.38,81.76,1098.58,1186.8,6.9),-1.12),
        (roundrect(-.93,78.3,1099.33,1184.6,6.5),-5.44),(inner,-17.9)],GUN)
    reveal('screen seal',[(inner,-17.92),(roundrect(-1.3,72.47,1101.13,1175.4,3.7),-18.7),
        (roundrect(-1.3,71.32,1101.73,1174.6,3),-21.75)],LINER)
    face('screen',rect(-74,72,1100.4,1176.8),-33.8,-21.83,SCREEN,3,.72)
    # The six navigation keys have a common surround and a separate
    # radius at the ends of the row. Trim does not bridge to the LCD.
    face('key recess',rect(86.86,118.52,1095.1,1184.5),-4,2.82,CONS,3.7,.8)
    for i,z in enumerate(np.linspace(1175,1102,6)):
        lo=1095.43 if i==5 else z-7.05
        hi=1183.89 if i==0 else z+7.13
        face('navigation key',rect(87.19,118.08,lo,hi),.5,3.54,SILV,1.54,.78)
    ctl.nav_labels()
    face('display base',rect(-120.28,120.28,1036.2,1094.1),-30,0,SILV,4.1,1.42)
    face('key trough',rect(-77.9,77.9,1072.9,1091.4),-.63,.51,GUN,7.84,.64)
    for i,y in enumerate(np.linspace(64,-64,6)):
        pts=rect(y-12.5,y+12.5,1073.62,1090.48)
        if i in (0,5):
            pts=[(v if i==0 else -v,h)for v,h in
                 ((51.55,1073.6),(71.4,1073.6),(75.5,1076.5),
                  (76.4,1083),(75.8,1086.5),(72.6,1090.4),(51.55,1090.4))]
        face('climate key',pts,-.71,4,SILK,1.46,.86)
    face('clock',[(-94,1040.3),(94,1040.3),(98,1041.7),
         (99,1063.58),(-99,1063.58),(-98,1041.7)],-2,1.67,LENS,4.8,.67)
    for y in (-58,-72,-86):
        face('time adjuster',rect(y-3,y+3,1055.95,1058.2),1.2,2.54,ctl.DIAL,1.08,.38)
    ctl.climate()

def outlets():
    # The air passage continues to the back flange. A black light trap
    # behind the movable vanes lies inside the throat.
    vent=[(129,1066),(176,1066),(173,1132),(164,1168),(154,1178),(129,1178)]
    if Y99: vent=[(129,1066),(175.4,1066),(175,1096),(172.6,1122),(168,1144),(161.5,1159),(152.5,1169.5),(142,1175),(129,1177)]      # 1999: the outer end is round, as the panel is
    for o in face('duct through port',vent,-52,9,BLACK,4.75,.54,True):cut(o)
    outline=ccw(fillet(np.array(vent,float),4.75,6))
    def mouth(r):
        u,v=offset(outline,r),offset(outline,-r)
        return u if np.ptp(u[:,0])<np.ptp(v[:,0]) else v
    vmask=lambda z:float(np.interp(z,[1066,1132,1168,1178],[176,173,164,154]))
    if Y99: vmask=lambda z:float(np.interp(z,[1066,1096,1122,1144,1159,1169.5,1175],[175.4,175,172.6,168,161.5,152.5,142]))
    for s in (1,-1):
        side='L' if s>0 else 'R'
        def p(y,z,d):return (XF(z)+d,y,z)
        def ring(r,d):return q(mouth(r),d)
        loft('vent reveal',[ring(a,d) for a,d in
                 ((-.0,0),(.38,.46),(1.04,.07),(1.72,-1.56),(1.72,-12),
                  (.7,-38.55),(.05,-39.68))],INNER,G,caps=False,mirror=side,sharp=49)
        face('light trap',vent,-39.6,-38.72,INNER,4.7,.27,side)
        for y in (135,143,151,159,167):
            rows=[]
            for z in np.linspace(1068.4,np.interp(y,[135,143,151,159,167],[1173.5,1171.5,1167.5,1160,1143] if Y99 else [1174.2,1174.2,1174.2,1167,1142]),7):
                rows.append([p(y+a,z,d)for a,d in
                        ((-.65,-12.9),(-.6,-31),(0,-33.3),(.63,-31),(.67,-12.74),(.04,-12.1))])
            loft('direction vane',rows,INNER,G,mirror=side,sharp=43)
        for i,z in enumerate(np.linspace(1073.4,1171,10)):
            hi=vmask(z+1.28)-2.14
            rows=[]
            for y in np.linspace(131.15,hi,9):
                u=(y-131.15)/(hi-131.15)
                dip=1.44*(.5-abs(.5-u))+(z-1112)*.003*(y-151)*.23
                rows.append([p(y,z+dz+dip,d)for dz,d in [
                    (-.61,-11.2),(-1.1,-6.5),(-1.17,1.43),(-.96,2.58),(-.44,3.27),
                    (.26,3.32),(.91,2.69),(1.13,1.3),(1.09,-7),(.5,-11.2)]])
            loft('slat',rows,VANE,G,mirror=side,sharp=57)
        # The thumb grip rides on one of the middle vanes.
        face('louvre grip',rect(143.1,160.1,1115.22,1119.58),-4,6.32,ctl.DIAL,1.95,1,side)
        face('grip insert',rect(143.7,159.5,1116.33,1118.47),5.4,6.72,SATIN,.8,.24,side)
        for n in range(4):
            face('grip rib',rect(146.9+n*3.11,147.43+n*3.11,1116.49,1118.33),6.21,6.91,KEYS,.19,.17,side)
        face('wheel pocket',rect(137.2,164.8,1050.95,1061.04),-1.7,.52,BLACK,3.74,.69,side)
        rows=[]
        for j in range(-9,10):
            a=j*.08
            y=151+18.56*math.sin(a)
            d=-14.56+18.56*math.cos(a)
            rows.append([p(y,z,x) for z,x in
                ((1052.8,-3),(1052.8,d-.77),(1053.3,d),(1058.8,d),(1059.18,d-.76),(1059.18,-3))])
        loft('shutter wheel',rows,VANE,G,mirror=side)

# Locations estimated from the front-view pointers in the control
# chapter. The separate pad chapter gives different clip counts.
TABS=[(132,1186),(173 if Y99 else 176.21,1148),(177.5,1060),(132,1038),(165.4,958),(132,928)]

def cut_slots(shell,s,upper):
    for y,z in TABS:
        if (z>1046)!=upper:continue
        cut(box('retainer slot',(XF(z)-68,s*y-3.7,z-4.1),
                (XF(z)-35,s*y+3.7,z+4.1),BLACK,G,.75),targets=[shell])

def clips():
    sleeve=mat('Trim clips',(218,207,179),.04,.54)
    for y,z in TABS:
        x=XF(z)
        box('clip post',(x-50.26,y-1.64,z-2.7),(x-39.5,y+1.64,z+2.7),VANE,G,.43,True)
        for side in (-1,1):
            rows=[]
            for d,r,h in [(-53,.47,1.4),(-52,1.84,2.38),(-46,3.25,3.2),
                          (-45,2.27,3.2),(-42,2.32,3.31),(-40,3.3,3.38)]:
                rows.append([(x+d,y+side*(r+b),z+k*h)for b,k in
                             ((-.63,-1),(.0,-1),(.0,1),(-.63,1))])
            loft('retaining spring',rows,sleeve,G,mirror=True,sharp=37)

# ---- 1999: the first center stack. OM60850U, instrument panel overview (view B), the audio drawing and the air conditioning drawing.
# The radio sits between the center vents, the clock strip is below it, and the air conditioning has three dials. Sizes are estimates.
def knob99(name,y,z,d,r,h,cap=GUN):
    c=(XF(z)+d,y,z)
    lathe_x(name+' base',c,[(.1,-.1),(r+1.6,-.1),(r+1.6,1.2),(r+.9,2.1),(.1,2.1)],BLACK,G,40)
    lathe_x(name+' ring',c,[(.1,1.9),(r,1.9),(r,h-1.6),(r-.5,h-.5),(r-1.6,h),(.1,h)],CAP,G,48)
    lathe_x(name+' cap',c,[(.1,h-.05),(r-2.4,h-.05),(r-2.6,h+.6),(r-3.4,h+1),(.1,h+1.2)],cap,G,40)

def frame99():
    # The surround of the radio and the clock strip. It takes the place of the 2006 display frame.
    face('backing',rect(-119.94,119.94,1094.45,1194),-40,-33.5,LINER,5)
    def arched(w,lo,top,r):
        # The frame reaches up to the arched top of the panel
        import lc_stack as stack
        y0,z0=np.array(stack.TOP99).T
        half=[(w,lo+r),*[(w-r+r*math.cos(a),lo+r-r*math.sin(a)) for a in np.linspace(.2,math.pi/2,6)]]
        crown=[(y,float(np.interp(abs(y),y0,z0))-top) for y in np.linspace(-w,w,31)]
        side=np.linspace(lo+r,crown[0][1],22)[1:-1]
        return np.array([(-w,z) for z in side[::-1]]+[(-y,z) for y,z in half]+[(y,z) for y,z in half[::-1]]+[(w,z) for z in side]+crown[::-1])
    bezel=arched(119.9,1072.62,.9,5.6)
    port=resample(roundrect(0,97,1076.4,1168.2,5),4.5)
    def d(y,z):
        return .05+.62*(1-(y/120.)**2)+np.minimum(3.48,np.maximum(0,(z-1173)*.21))
    front('radio frame',bezel,[port],d,GUN)
    lip=arched(120.47,1072.6,.4,4.9)
    reveal('framed edge',[(bezel,d),(lip,-1.4),(lip,-31),(bezel,-37)],GUN)
    reveal('radio return',[(port,d),(port,-24)],LINER)
    # The strip: the antenna switch at the left end, then one display for the outside temperature and the clock, then the H, M and :00 buttons
    # (OM60850U, view B and pages 113, 137 and 138; 1999 brochure, the photo of the dash)
    face('clock base',rect(-120.28,120.28,1036.2,1072.3),-30,0,GUN,4.1,1.42)
    cut(face('antenna switch recess',rect(*ANT99,1042.4,1063.6),-18,12,BLACK,5.6,1))
    face('clock',rect(-61,65,1042.6,1063.4),-2,1.67,LENS,3.4,.67)
    face('clock display',rect(-8,61,1045.6,1060.4),1.2,1.9,LCD99,2,.3)
    face('clock buttons',rect(-104,-67,1042.6,1063.4),-2,1.2,LENS,4,.67)
    for y,h in ((-74,'H'),(-85.5,'M'),(-97,':00')):
        face('time adjuster',rect(y-3.4,y+3.4,1045.6,1050.2),.8,3,CAP,1.3,.38)
        ctl.bezel_label(h,y,1056.4,1.5,3.2,9)

ANT99=(71,103)
def antenna99():
    # Push the left end for down, the right end for up (OM60850U, page 113)
    a,b=ANT99; m=(a+b)/2; z=1053
    face('antenna switch',rect(a+.5,b-.5,z-10.1,z+10.1),-5,4,BLACK,5.2,1.4)
    ctl.mark(m,z,4.44,[(-3,3.6),(0,0),(3,3.6),(-3,3.6)],r=.42)
    ctl.mark(m,z,4.44,[(0,3.6),(0,-4)],r=.42)
    for y,k in ((m+9.5,1),(m-9.5,-1)):
        ctl.mark(y,z,4.43,[(-2.4,1.3*k),(0,-1.3*k),(2.4,1.3*k)],r=.45)

def receiver99():
    # The radio opening is near the middle of the space above the clock strip, with a wide black band above it (view B, brochure)
    # Compact disc slot at the top, the display, the cassette door, six station keys in the lowest row
    d=-4.2
    face('case',rect(-92.75,92.75,1113,1165),-40,-12,STEEL,8.6,1.05)
    face('receiver bezel',rect(-95.6,95.6,1077.8,1166.8),-17,d,CONS,6,2.11)
    face('disc frame',rect(-64,58,1153.6,1161.6),d-2,d+1.1,GUN,3,1.08)
    face('disc slot',rect(-61,55,1157,1158.5),d+.7,d+1.5,BLACK,.66,.27)
    face('disc eject key',rect(70,84,1152.6,1162.4),d-.6,d+3.2,CAP,2.4,1.1)
    face('display frame',rect(-52,52,1126.5,1148.5),d-2,d+1.1,GUN,3,1.08)
    face('display',rect(-46,46,1128.3,1146.7),d-.2,d+1.34,LCD99,2.2,.85)
    face('tape frame',rect(-37,37,1101.4,1120.6),d-2,d+1.11,GUN,4.07,1.08)
    face('tape door',rect(-35.4,35.4,1102.6,1119.4),d-.2,d+1.34,SCREEN,3.2,.85)
    face('tape slot',rect(-32,32,1116.6,1118),d+.71,d+1.52,BLACK,.66,.27)
    for y in (47.5,-47.5): face('tape key',rect(y-5.5,y+5.5,1102,1120),d-.6,d+3.2,CAP,2.4,1.1)
    knob99('volume knob',74,1136,d,10.8,13)
    for a in np.linspace(0,math.tau,46,endpoint=False):
        tube('knurl',[(XF(1136)+d+v,74+10.9*math.cos(a),1136+10.9*math.sin(a)) for v in (2.36,11.4)],.28,GUN,G,6)
    for z in (1142,1126,1110):
        face('source surround',rect(-86.9,-62.1,z-6.6,z+6.6),d-.7,d+.65,BLACK,4.4,.7)
        face('source key',rect(-86.4,-62.6,z-6,z+6),d-.52,d+3.22,CAP,4.87,1.3)
    face('seek rim',rect(66.6,81.4,1082.6,1115.4),d-.7,d+.48,BLACK,3.1,.71)
    face('seek rocker',rect(67,81,1083,1115),d-.68,d+3.22,CAP,3.5,1.23)
    for y in np.linspace(44,-44,6):
        face('station surround',rect(y-8.7,y+8.7,1081.5,1095.5),d-.7,d+.65,BLACK,3,.7)
        face('station key',rect(y-8.3,y+8.3,1082,1095),d-.52,d+3.22,CAP,3.4,1.3)
    knob99('tone knob',-74,1089,d,7.2,10)

def control_panel99():
    # The same surround as in 2006. A closed face with three dials takes the place of the radio opening.
    outer=roundrect(0,120.48,904.25,1035.37,7.83)
    lip=roundrect(0,120.85,904.,1035.62,7.88)
    inner=roundrect(0,108.8,911.25,1023.6,14.21)
    lower=roundrect(0,101.24,914.45,1017.4,11.68)
    edge=roundrect(0,96.4,914.96,1011.18,9.73)
    slope=lambda y,z:-2.44-.054*(z-914)
    reveal('rolled return',[(outer,-21.23),(lip,-6.1),(lip,-.95),(outer,.04),
            (roundrect(0,118.52,905.63,1033.75,7.8),.61),
            (roundrect(0,114.45,907.53,1029.7,9.91),.77),
            (inner,.06),(lower,lambda y,z:-2.46-.025*(z-914)),(edge,slope)],GUN)
    keys=[roundrect(y,15.99,920.57,936.41,6.34)for y in (63,20,-23,-67)]
    front('dial face',edge,keys,slope,GUN,4)
    for hole in keys:
        reveal('button port',[(hole,slope),(hole,-9.01)],LINER)
    for y in (-108,108):
        box('lug',(1072,y-4,920),(1088,y+4,934),ctl.TRIM,G,1.4)
        box('flange',(1084,y-8,916),(1099,y+8,919.4),ctl.TRIM,G,1.19)
    rail=roundrect(0,117.8,905.8,1034.55,7)
    reveal('inner flange',[(outer,-21.22),(rail,-21.22),(rail,-19.25)],GUN)
    for y in (60,0,-60):                                 # temperature, air flow, fan speed
        dz=float(slope(y,968))
        knob99('dial',y,968,dz,20.5,15,CAP)
        face('dial grip',rect(y-3.4,y+3.4,950,986),dz+14.5,dz+21,ctl.DIAL,3,1.2)
        ridges('scale',y,968,25.6,dz+.3,-.5,math.pi+.5,ctl.DIAL)
    for y0,y1 in ((42.4,62),(22,41.6),(-58,-18)):         # two air intake keys and the A/C key (OM60850U, view B)
        dz=float(slope(0,1002))
        face('key surround',rect(y0-.5,y1+.5,996.4,1007.6),dz-.7,dz+.65,BLACK,3,.7)
        face('key',rect(y0,y1,997,1007),dz-.52,dz+2.6,CAP,3.4,1.2)

def control_panel():
    # Draw one continuous rounded surround with a deep central radio
    # opening, a flared upper brow and four independent lower keyways.
    outer=roundrect(0,120.48,904.25,1035.37,7.83)
    lip=roundrect(0,120.85,904.,1035.62,7.88)
    inner=roundrect(0,108.8,911.25,1023.6,14.21)
    lower=roundrect(0,101.24,914.45,1017.4,11.68)
    edge=roundrect(0,96.4,914.96,1011.18,9.73)
    reveal('rolled return',[(outer,-21.23),(lip,-6.1),(lip,-.95),(outer,.04),
            (roundrect(0,118.52,905.63,1033.75,7.8),.61),
            (roundrect(0,114.45,907.53,1029.7,9.91),.77),
            (inner,.06),(lower,lambda y,z:-2.46-.025*(z-914)),
            (edge,lambda y,z:-2.44-.054*(z-914))],ctl.TRIM)
    gap=roundrect(0,93.58,947.39,1006.58,8.04)
    keys=[roundrect(y,15.99,920.57,936.41,6.34)for y in (63,20,-23,-67)]
    front('radio shroud',edge,[gap,*keys],lambda y,z:-2.44-.054*(z-914),GUN,4)
    reveal('radio return',[(gap,lambda y,z:-2.44-.054*(z-914)),(gap,-22.4)],LINER)
    for hole in keys:
        reveal('button port',[(hole,lambda y,z:-2.44-.054*(z-914)),(hole,-9.01)],LINER)
    # Rolled wings locate the housing tabs on the control chassis.
    for y in (-108,108):
        box('lug',(1072,y-4,920),(1088,y+4,934),ctl.TRIM,G,1.4)
        box('flange',(1084,y-8,916),(1099,y+8,919.4),ctl.TRIM,G,1.19)
    rail=roundrect(0,117.8,905.8,1034.55,7)
    reveal('inner flange',[(outer,-21.22),(rail,-21.22),(rail,-19.25)],GUN)

def receiver():
    # Distinguish the pressed box behind the radio from its removable
    # fascia. The knob grips have fine flutes and separate inset caps.
    d=-6.4
    face('case',rect(-92.75,92.75,948.12,1005.83),-88,-12,STEEL,8.6,1.05)
    face('receiver bezel',rect(-93.03,93.03,947.87,1006.1),-17,d,CONS,8.75,2.11)
    face('tape frame',rect(-34,30,990.64,1001.95),d-2,d+1.11,GUN,4.07,1.08)
    face('tape door',rect(-32.9,28.9,991.34,1001.3),d-.2,d+1.34,SCREEN,3.2,.85)
    face('tape slot',rect(-31.65,27.65,999,1000.45),d+.71,d+1.52,BLACK,.66,.27)
    for y in (80,-80):
        c=(XF(973)+d,y,973)
        lathe_x('knob base',c,[(.1,-.1),(12,-.1),(12,1.15),(11.4,2.1),(.1,2.1)],BLACK,G,40)
        lathe_x('knob ring',c,[(.1,1.92),(10.83,1.92),(10.86,12),(10.49,13.21),
                     (9.94,13.69),(8.46,13.53),(7.83,12.82),(.1,12.82)],ctl.DIAL,G,48)
        lathe_x('knob cap',c,[(.1,12.78),(8.28,12.78),(8.15,13.43),(7.49,13.82),
                     (4,14.22),(.1,14.24)],GUN,G,40)
        for a in np.linspace(0,math.tau,46,endpoint=False):
            r=10.89
            tube('knurl',[(c[0]+v,y+r*math.cos(a),973+r*math.sin(a)) for v in (2.36,11.69)],
                       .28,GUN,G,6)
        ridges('scale',y,973,12.49,d+.3,.73,math.pi*1.45,GUN)
    for y in (55,-55):
        face('rocker rim',rect(y-7.39,y+7.39,955.55,983.41),d-.7,d+.48,BLACK,3.1,.71)
        face('rocker',rect(y-6.98,y+6.98,956,983),d-.68,d+3.22,CAP,3.5,1.23)
    for y in (32,10,-12,-34):
        face('band surround',rect(y-9.89,y+9.89,963.45,976.52),d-.7,d+.65,BLACK,4.4,.7)
        face('band key',rect(y-9.42,y+9.42,964,976),d-.52,d+3.22,CAP,4.87,1.3)
    for y in (40,-42):
        face('tape key',rect(y-5.35,y+5.35,991.2,1000.9),d-.77,d+3.22,CAP,2.44,1.1)
    ctl.radio(d)
