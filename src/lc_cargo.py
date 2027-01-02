"""Second row back boards, third-row folding hardware and load floor.
RM0010U rear seats 1 & 2, A8N / A8S / BSE. OM60B63U pp. 44 to 48.
Profiles, lever dimensions and fold datums are visual estimates. Match
the inspection-only transforms in page/third.txt when moving a pivot.
"""
import math
import numpy as np
from lc_lib import loft,tube,pipe,box,lathe,lathe_v,part,fillet,bolt
from lc_mat import mat,DASH,BLACK,DARK,RUBBER,STEEL,SATIN,CARPET,LEATHER
from lc_upholstery import CLIP,WELT,THREAD,buckle
import lc_controls as ctl
from lc_year import Y99
from lc_controls import INK,PRINT
G='Cabin'
S='Rear No.2 seat'
L='Rear No.1 seat'
TRIM=mat('Third seat side covers',(164,141,115),0,.66)
FELT=mat('Carpeted seatback',(146,125,102),0,.96)
WEB=mat('Tumble strap',(60,55,49),0,.95)
RECESS=mat('Seat release recess',(88,76,62),0,.75)
H3=980
BX,BZ=3198,H3-20
TILT=.36
XFR,XR=2860,3296
CATCH=(2950,3200)
RAIL=(105,450)

def panel(name,p,w,h,a,b,m,slope=0,r=8,mirror=False):
    def ring(k,t):
        v,z=w*.5-k,h*.5-k
        poly=fillet(np.array([(-v,-z),(v,-z),(v,z),(-v,z)]),r,4)
        return [(p[0]+dz*slope+t,p[1]+dy,p[2]+dz) for dy,dz in poly]
    er=min(2,(b-a)*.34,w*.07,h*.07)
    loft(name,[ring(0,a),ring(0,b-er),ring(er,b)],m,G,sharp=35,mirror=mirror)

def second():
    for s,a,b,side in ((1,-92,646,'L'),(-1,-646,-98,'R')):
        y=(a+b)*.5
        # Short top leather band and carpeted back board. The passenger
        # side is the narrower section of the 60/40 second row.
        with part(L+' back board '+side,L,'estimated',38,'retaining clips','',(1,0,-TILT)):
            z=1182
            x=2497+TILT*(z-940)+106
            p=(x,y,z)
            panel('board frame',p,b-a-30,442,-5,4,TRIM,TILT,23)
            panel('felt',p,b-a-36,435,3.5,6.7,FELT,TILT,21)
            for yy in (a+48,b-48):
                pipe('welting',[(x-79,yy,967),(x-73,yy-19,979),(x-52,yy-19,1040)],1.3,WELT,G,6)
            for yy in (np.linspace(a+115,b-115,4) if s==1 else [y]):
                tube('stitched seam',[(x+TILT*(zz-z)+.6,yy,zz) for zz in (1402,1446,1507)],.92,WELT,G,6)

def floor():
    # Two latch locations per rail. The inner floor loops are especially
    # visible with the seats stowed. Each bolt stays with the floor.
    with part('Rear seat lock striker','Cargo','estimated',45,'floor hook plates','',(0,0,1)):
        for x in CATCH:
            for y in RAIL:
                box('striker seat',(x-47,y-31,775.6),(x+47,y+31,778.5),TRIM,G,1,True)
                box('recess',(x-33,y-22,778),(x+33,y+22,779.4),RECESS,G,.6,True)
                pipe('lock loop',[(x-22,y,778),(x-17,y,790),(x+17,y,790),(x+22,y,778)],4.6,STEEL,G,10,True,4)
                for dx in (-38,38):bolt((x+dx,y,778.5),6,'z',1,G,STEEL,'hook bolt',True)

def lockgear():
    # Legs, latches, side rails. Foldable inboard leg and fixed outer
    # latch are separate to show both interfaces of the seat frame.
    for i,y in enumerate(RAIL):
        name=S+' leg' if not i else S+' outer leg'
        with part(name,S,'estimated',40,'brackets and stays','',(0,0,-1),S+' cushion'):
            box('stay',(2912,y-11,800),(3238,y+11,819),TRIM,G,5,True)
            for x in CATCH:
                box('latch',(x-33,y-14,794),(x+33,y+14,825),CLIP,G,5,True)
                for dx in (-14,14):
                    box('pawl',(x+dx-9,y+6,783),(x+dx+9,y+13,810),STEEL,G,2,True)
                for dy in (-16,16):
                    box('stay end',(x-32,y+dy-3,796),(x+32,y+dy+3,821),DASH,G,2,True)
                lathe('bush',[(.5,-20),(10,-20),(10,20),(.5,20)],STEEL,(x,y,810),G,14,True)
                bolt((x,y-20,810),8,'y',-1,G,SATIN,'bolt',True)
            for x in (2911,3239):
                box('leg cover',(x-13,y-19,784),(x+13,y+19,822),TRIM,G,5,True)
            if i:
                box('outer slider',(2900,y-26,783),(3250,y-20,810),STEEL,G,2,True)
                pipe('release rod',[(3214,y-28,799),(3263,y-28,804),(3279,y-20,817),(3281,y,821)],4,BLACK,G,9,True)
    with part(S+' hook covers',S,'estimated',45,'stored in the cushion base','',(0,0,-1)):
        for x in CATCH:
            box('striker cap',(x-38,138,820),(x+38,198,827),TRIM,G,3,True)
            for k in (-37,36):
                box('lip',(x+k-2,139,804),(x+k+2,197,821),TRIM,G,1.2,True)
            for k in (141,196):
                box('flange',(x-35,k-1,804),(x+35,k+1,821),TRIM,G,.65,True)
            box('panel',(x-35,142,819),(x+35,195,823),DASH,G,2,True)
    with part(S+' stopper strap',S,'estimated',50,'stopper band','',(0,0,-1)):
        # Compact webbing in the underside recess. On the stowed inspection
        # pose the unrolled section reaches the third-row grab handle.
        box('webbing',(2890,53,814),(2913,129,816),WEB,G,.65,True)
        box('tail',(2892,46,813),(2911,62,814),BLACK,G,.35,True)
    with part(S+' release handle',S,'estimated',35,'under the cushion','',(1,0,0)):
        for y in (150,372):
            box('plinth',(3261,y-12,840),(3285,y+12,886),TRIM,G,4,True)
        pipe('strap handle',[(3280,149,862),(3301,162,862),(3312,199,862),
              (3312,323,862),(3301,360,862),(3280,373,862)],10,DASH,G,12,True,10)
        tube('leather sleeve',[(3312,195,862),(3312,327,862)],10.8,WELT,G,14,True)
        pipe('control cable',[(3280,156,854),(3276,209,827),(3192,233,820),(2993,233,820),(2932,202,821)],2.5,BLACK,G,8,True)

def base():
    with part(S+' cushion',S,'estimated',35,'seat frame','',(0,0,1)):
        box('cushion under cover',(2859,28,828),(3262,496,844),TRIM,G,7,True)
        box('frame inset',(2875,40,826),(3245,481,830),DASH,G,1.9,True)
        for y in (58,216,297,441):
            box('stiffener',(2882,y-3,823),(3241,y+3,828),TRIM,G,1.1,True)
        for y in (56,466):
            box('rail',(2868,y-13,842),(3255,y+13,874),STEEL,G,3,True)
        for x in (2900,3208):
            box('pan rail',(x-10,69,843),(x+10,452,873),BLACK,G,3,True)
        box('strap well',(2884,41,820),(2919,137,826),RECESS,G,2,True)
        # Rear moulding, return flange and folding handle.
        box('valance',(3243,41,838),(3268,483,928),TRIM,G,6,True)
        for y in (31,489):
            box('shoulder',(3179,y-11,845),(3250,y+11,963),DASH,G,5,True)
        for x in (2950,3200):
            box('hook cover well',(x-41,132,824),(x+41,202,828),RECESS,G,1.5,True)
    with part(S+' reclining adjuster',S,'estimated',30,'pivot brackets','',(0,-1,0),S+' back'):
        for y in (13,511):
            lathe('cover',[(.1,-8),(36,-8),(41,-5),(42,3),(38,7),(.1,7)],TRIM,(3201,y,961),G,28,True)
            lathe('cap',[(.1,-10),(17,-10),(18,-7),(18,9),(17,10),(.1,10)],DASH,(3201,y,961),G,24,True)
            pipe('hinge plate',[(3201,y,961),(3209,y,917),(3232,y,894)],9,STEEL,G,9,True)
        pipe('side release',[(3200,524,962),(3189,527,983),(3177,527,1025)],8,TRIM,G,10,True,8)
        box('grip',(3166,518,1008),(3189,535,1052),DASH,G,5,True)
    with part(S+' back',S,'estimated',30,'reclining adjuster','',(0,0,1),S+' headrest'):
        # Third seat back is covered in upholstery down to the hinge.
        p=BX+76+TILT*256,262,BZ+256
        panel('stitched rear cover',p,437,444,-1,2,LEATHER,TILT,20,True)
        for y in (47,477):
            pipe('piping',[(BX+TILT*z+79,y,BZ+z) for z in (58,210,330,463)],1.1,WELT,G,6,True)
        for y in (150,374):
            tube('hide seam',[(BX+TILT*z+78.4,y,BZ+z) for z in (33,77,300,476)],.78,THREAD,G,5,True)
        for y in (132,392):
            z=BZ+80
            panel('grip base',(BX+TILT*80+78,y,z),32,46,-1,10,TRIM,TILT,10,True)
        pipe('back release',[(BX+TILT*80+84,132,BZ+80),(BX+TILT*80+106,154,BZ+80),
              (BX+TILT*80+109,368,BZ+80),(BX+TILT*80+84,392,BZ+80)],8,TRIM,G,10,True)
    lockgear()

def belts(strap,belt):
    for s,side in ((1,'L'),(-1,'R')):
        with part(S+' inner belt '+side,'Seat belt','estimated',44,'inner anchorage','',(0,0,1)):
            buckle((3155,s*201,H3+10))
        with part('Rear No.2 lap belt '+side,'Seat belt','estimated',45,'center belt and inner anchorage','',(0,0,1)):
            if s>0:
                buckle((3130,126,H3+20))
            else:
                strap('lap belt',[(3180,-128,H3+2),(3154,-140,H3+36),(3104,-88,H3+34),
                        (3108,-57,H3+32),(3112,-31,H3+30)],42,(1,0,0),belt)
                box('tongue',(3098,-42,1005),(3126,-9,1010),SATIN,G,1.5)
                box('tongue slot',(3106,-25,1009),(3118,-14,1010.5),DARK,G,.5)


def quarter(yq,pill):
    # The upper garnish wraps around both D pillars. Inboard returns
    # cover the fixed harnesses and join the rear edge of the headliner.
    with part('Quarter trim panel, upper','Trim','estimated',35,'clips','',(0,-1,0),'Roof headlining rear trim'):
        def profile(z,x0,x1,y0,y1):
            return [(x0,y0+20,z),(x0+8,y0+1,z),(x0+28,y0-8,z),
                    (x1-55,y1+14,z),(x1-25,y1+5,z),(x1-8,y1,z),
                    (x1,y1+2,z),(x1+4,y1+14,z)]
        sections=[(1227,3398,3679,711,668),(1285,3401,3661,720,665),
                  (1390,3398,3608,714,639),(1500,3378,3559,685,611),
                  (1590,3340,3503,652,587),(1650,3308,3471,632,557),
                  (1705,3272,3438,626,547),(1722,3245,3406,627,546)]
        loft('D pillar garnish',[profile(*p) for p in sections],pill,G,mirror=True,closed=False,caps=False,sharp=55)
        # Return along the trailing edge of the quarter glass.
        loft('glass frame',[[(a+dx,b+dy,z) for dx,dy in ((-12,3),(-9,-1),(2,-3),(4,9))]
             for z,a,_,b,_ in sections],TRIM,G,mirror=True,closed=False,caps=False)
        for x,y,z in ((3444,624,1578),(3565,665,1361)):
            lathe('trim clip',[(.1,-5),(7,-5),(9,-1),(9,4)],TRIM,(x,y,z),G,14,True)
    with part('Quarter trim panel','Trim','estimated',35,'clips and retainers','',(0,-1,0),'Rear No.2 seat cushion; Quarter trim panel, upper'):
        loft('cargo sill',[[(x,yq(x,1232)+a,1232+b) for a,b in
             ((0,-2),(-2,4),(4,10),(43,11),(58,6),(66,2))]
             for x in np.linspace(2620,3630,24)],pill,G,mirror=True,sharp=46)
        loft('lower return',[[(x,yq(x,775)+d,z) for d,z in
             ((-24,776),(-6,777),(3,787),(4,810))] for x in np.linspace(3266,3776,23)],
             pill,G,mirror=True,closed=False,caps=False)
        loft('edge',[[(x-d,yq(x,z)+a,z) for d,a in ((22,-1),(0,-2),(-6,4),(-9,24))]
            for z,x in ((778,3772),(896,3774),(978,3773),(1100,3717),(1236,3642))],
            pill,G,mirror=True,closed=False,caps=False)
        for x,z in ((3678,1001),(3506,1189)):
            y=yq(x,z)
            lathe('mount',[(.1,-5),(8,-5),(11,-1),(11,1)],SATIN,(x,y,z),G,16,True)
    import lc_gate_shell
    lc_gate_shell.trim_duct()
    with part('Rear cup holder','Trim','estimated',42,'clips','',(0,-1,0)):
        if Y99:
            # 1999: the cup holders of the third seat are behind a lid in the trim at each side, and the sill has no open holder (OM60850U, printed page 148).
            # The lids are closed here. The left lid opens to the side and the right lid folds down. Their places, sizes and grips are estimates from the drawings
            # and from a photo of a US truck of the 1998 model year.
            def lid(x0,x1,z0,z1,side,grip):
                def e(x,z,d):return (x,yq(x,z)+d,z)
                loft('cup holder lid',[[e(x,z,-5) for z in np.linspace(z0,z1,9)]+[e(x,z,-1.5) for z in np.linspace(z1,z0,9)]
                     for x in np.linspace(x0,x1,10)],pill,G,sharp=45,mirror=side)
                for x in (x0-1,x1+1):tube('reveal',[e(x,z,-4.6) for z in np.linspace(z0,z1,8)],.9,RECESS,G,6,mirror=side)
                for z in (z0-1,z1+1):tube('reveal',[e(x,z,-4.6) for x in np.linspace(x0,x1,8)],.9,RECESS,G,6,mirror=side)
                (gx0,gx1),(gz0,gz1)=grip
                loft('finger grip',[[e(x,z,-5.4) for z in (gz0,gz1)]+[e(x,z,-3) for z in (gz1,gz0)] for x in np.linspace(gx0,gx1,5)],RECESS,G,sharp=45,mirror=side)
            lid(3192,3322,1032,1162,'L',((3300,3314),(1072,1122)))
            lid(3512,3668,1018,1174,'R',((3560,3620),(1158,1168)))
        else:
            # Molded tray with two open tapered wells, rolled edges, bottom
            # liners and retaining fingers below the window sill.
            from lc_lib import mesh,triangulate,resample
            def body(x,y):return yq(float(x),1200)+y
            px=(2787,2893)
            holes=[]
            for x in px:
                y=body(x,-50)
                loop=[(x+37*math.cos(a),y+37*math.sin(a)) for a in np.linspace(0,math.tau,36,endpoint=False)]
                holes.append(loop)
                lathe_v('well',(x,y,1243),[(.1,-58),(31,-58),(34,-55),(37,-4),(40,-2),
                        (41,0),(40.6,1.3),(38,2),(36.4,1),(35,-4),(31,-53),(28,-55),(.1,-55)],TRIM,G,36,True)
                lathe_v('liner',(x,y,1243),[(.1,-54.8),(29,-54.8),(29,-54),(.1,-54)],RECESS,G,32,True)
                for a in np.arange(0,math.tau-.1,math.pi*2/3):
                    finger=[]
                    for z,r in ((1197,31),(1201,28),(1210,28),(1223,32),(1231,35)):
                        finger.append([(x+(r+t)*math.cos(a+u),y+(r+t)*math.sin(a+u),z)
                             for u,t in ((-.17,3),(-.17,1),(-.12,0),(.12,0),(.17,1),(.17,3))])
                    loft('tab',finger,TRIM,G,mirror=True)
            edge=resample(fillet([(2726,-5),(2726,-86),(2736,-100),(2942,-100),
                                 (2957,-88),(2957,-5)],12),7)
            rim=np.array([(x,body(x,y)) for x,y in edge])
            v,f=triangulate([rim]+holes,12)
            mesh('tray',np.c_[v,np.full(len(v),1242)],f,pill,G,mirror=True)
            rings=[]
            for k,h,i in [(1,1242,0),(1,1239,-1),(.98,1216,0),(.95,1191,4),(.84,1179,8)]:
                rings.append([(2841+k*(x-2841),y+i,h) for x,y in rim])
            loft('tray shell',rings,pill,G,mirror=True,caps=False,sharp=44)
            mesh('bottom',rings[-1],[tuple(range(len(rim)))[::-1]],pill,G,mirror=True)
    with part('Rear cooler intake grille','Trim','estimated',38,'clips','',(0,1,0),'Quarter trim panel R'):
        grille(yq,3524,3671,810,987,-1,pill)
    with part('Jack storage cover','Trim','estimated',40,'latch','',(0,-1,0)):
        def edge(x,z,d):return (x,yq(x,z)+d,z)
        loft('door',[ [edge(x,z,-5.5) for z in np.linspace(794,1122,15)]+
            [edge(x,z,-2) for z in np.linspace(1122,794,15)] for x in np.linspace(3496,3664,14)],pill,G,sharp=45)
        for x in (3495,3665):
            tube('reveal',[edge(x,z,-5.4) for z in np.linspace(797,1120,12)],.85,RECESS,G,6)
        for z in (797,1120):
            tube('reveal',[edge(x,z,-5.4) for x in np.linspace(3496,3665,12)],.85,RECESS,G,6)
        grille(yq,3512,3650,806,908,1,pill)
        y=yq(3581,1099)
        lathe('latch',[(.1,-13),(10,-13),(14,-9),(14,-2)],DARK,(3581,y,1099),G,16)
        box('thumb',(3575,y-18,1091),(3587,y-12,1107),TRIM,G,2)
        loft('label',[[edge(x,964,-7),edge(x,1059,-7)]
              for x in np.linspace(3524,3638,11)],PRINT,G,caps=False,closed=False)
        ctl.label('JACK',edge(3580,1044,-8.5),9,66,INK,(1,0,0))
    with part('Jack storage lining','Trim','estimated',35,'formed in quarter trim','',(0,-1,0),'Jack storage cover'):
        # Recessed return around the access door and shaded back of the well.
        for x in (3505,3654):
            loft('lip', [[(x,yq(x,z),z),(x,704,z)] for z in np.linspace(803,1114,18)],
                pill,G,caps=False,closed=False)
        for z in (803,1114):
            loft('edge', [[(x,yq(x,z),z),(x,704,z)] for x in np.linspace(3505,3654,13)],
                pill,G,caps=False,closed=False)
        loft('well', [[(x,707,798),(x,818,796),(x,818,1032),(x,816,1110),(x,810,1156),(x,702,1156)]
              for x in (3500,3659)],RECESS,G,caps=True,closed=False)
    jack()
    with part('Rear power outlet','Trim','estimated',40,'clips','',(0,-1,0),'Quarter trim panel L'):
        x,z=3645,1164
        y=yq(x,z)
        lathe('body',[(.1,23),(14,23),(15,-5),(21,-5),(22,0)],DARK,(x,y,z),G,22)
        lathe('cap',[(.1,-11),(16,-11),(19,-8),(19,-4)],TRIM,(x,y,z),G,22)
        ctl.label('12V',(x,y-11.5,z),4,21,INK,(1,0,0))

def grille(yq,a,b,z0,z1,s,pill):
    # Narrow slats follow the quarter contour, offset toward the cabin.
    def strip(z0,z1,d,m):
        loft('vent',[[ (x,s*(yq(x,z)-d-dz),z) for dz,z in ((0,z0),(2,z0),(2,z1),(0,z1))]
            for x in np.linspace(a,b,9)],m,G,sharp=27)
    strip(z0,z1,5.7,RECESS)
    for z in np.arange(z0+1,z1-1,7):
        strip(z,z+3.3,8,pill)

def jack():
    # Jack and bag behind the LH cover, OM60B63U p.277.
    x,y=3592,753
    with part('Vehicle jack','Cargo','estimated',40,'retaining bracket','',(0,-1,0),'Jack storage cover'):
        box('plate',(x-42,y-34,800),(x+45,y+34,812),DARK,G,3)
        lathe_v('barrel',(x,y,811),[(.1,0),(33,0),(32,13),(27,25),(27,128),(23,136),(.1,136)],DARK,G,20)
        lathe_v('ram',(x,y,942),[(.1,0),(19,0),(19,31),(12,35),(12,57),
               (23,57),(23,65),(.1,65)],STEEL,G,20)
        lathe_v('saddle',(x,y,1008),[(.1,-4),(25,-4),(25,5),(19,5),(14,2),(.1,2)],BLACK,G,16)
        lathe('jack screw',[(.1,-46),(9,-46),(10,-28),(10,-21)],STEEL,(x,y,842),G,14)
        box('tag',(x-17,y-28,876),(x+17,y-26,917),INK,G,.7)
    with part('Wheel tool bag','Cargo','estimated',40,'strap','',(0,-1,0),'Jack storage cover'):
        box('bag',(3513,754,805),(3550,806,1120),WEB,G,6)
        box('flap',(3512,751,1024),(3551,755,1116),BLACK,G,2)
        for z in (829,1010):
            box('keeper',(3510,749,z),(3553,808,z+15),TRIM,G,2)
        pipe('end',[(3525,780,1106),(3521,780,1127),(3530,780,1145),(3541,780,1149)],5,STEEL,G,8)
    with part('Jack holder','Cargo','estimated',45,'bracket','',(0,-1,0),'Vehicle jack; Wheel tool bag'):
        for z in (793,1013):
            box('stop',(3549,711,z),(3639,807,z+6),TRIM,G,2)
        box('support',(3550,801,794),(3639,811,1017),STEEL,G,2)
