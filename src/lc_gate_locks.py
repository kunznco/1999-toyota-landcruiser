"""Split rear gate hardware for the U.S. 2006 Land Cruiser.

The upper and lower doors have separate handles and mechanisms. Toyota
RM000001BLG000X plates 1 to 3 and RM000001BLH000X steps 10 to 14 and 19 to 25.
The B3 lead is electrical. Only the two lateral release cables operate
the lower side catches. The forks are shown open for the illustrated
gate motion. The exact pivot, cable and spring geometry is estimated.
"""
import math
import numpy as np
from lc_lib import (part,prism,fillet,lathe,lathe_v,lathe_x,box,bolt,tube,
                    pipe,smooth,loft)
from lc_hatch import (H,T,G,hp,rx,PLATE,SHOE,TAB,STEEL,BLACK,RUBBER,
                      DARK,CHROME,SATIN)
import lc_gate_shell as shell
import lc_points as M
from lc_mat import mat, PAINT
from lc_year import Y99
GARNISH=PAINT if Y99 else SATIN      # 1999: a photo of the rear of a US truck of 1998 or 1999 shows no bright strip over the license plate, and the small rear view in the 1999 brochure agrees. So the strip has the body color, an estimate. Its shape is still the 2006 shape
CABLE=mat('Tail gate stay cable',(34,35,34),.04,.58)

def zplate(name,p,z0,z1,m,r=.5,mirror=False):
    return prism(name,fillet(np.array(p,float),2.8,3),z0,z1,m,G,r,mirror,
                 lambda x,y,z:np.stack([x,y,z],-1))

def star(x,y,z,sg=1,size=6):
    # T30 at the latch and stay. Recess indicated by a dark insert.
    lathe('Torx screw',[(.2,0),(size,0),(size,sg*1.3),
             (size-.8,sg*2.35),(.2,sg*2.35)],STEEL,(x,y,z),G,20,True)
    p=np.array([(x+r*math.cos(t),z+r*math.sin(t)) for i,t in enumerate(
                 np.linspace(0,2*math.pi,12,endpoint=False))
                 for r in (3.08 if not i%2 else 1.76,)])
    a=y+sg*2.42
    prism('star recess',p,a-.045,a+.045,BLACK,G,0,True)

def lower_control():
    # 69212-60030-C0 lies along the top edge to vehicle right of center.
    # The separate spacer sits between the handle and control.
    x,y=3878.,-77.
    with part('Tail gate inside handle',T,'estimated',23,'1 screw and spacer',out=(0,0,1)):
        lathe_v('spacer',(x,y,1000),[(4,-.25),(9,-.25),(9,1.75),(4,1.8),(4,-.25)],
                SATIN,G,24)
        lathe_v('pivot',(x,y,1000),[(2.7,1.7),(11,1.7),(11.2,4.5),
                (9.8,6),(2.7,6)],BLACK,G,24)
        zplate('handle',[(3867,-79),(3875,-83),(3877,-99),(3866,-162),
                       (3856,-164),(3855,-155),(3860,-121),(3867,-82)],1001.6,1006.4,BLACK,1.)
        lathe_v('screw',(x,y,1005.9),[(.1,-.25),(4.6,-.25),
                   (4.35,.65),(3.1,1),(.1,1)],STEEL,G,18)
        for a in [1,0]:
            c=np.array([x,y,1006.94]);d=np.array([2.62, .51,.06])
            if a:d=d[[1,0,2]]
            box('recess',c-d,c+d,BLACK,G)
    with part('Tail gate lock control',T,'estimated',31,out=(0,-.1,-1),
              move='Tail gate trim panel; Tail gate inside handle'):
        # 69690-60030. A stamped bracket holds a vertical operating shaft
        # and two opposite release levers, just under the top return.
        zplate('pressing',[(3858,-92),(3898,-92),(3900,-73),(3893,-62),
               (3889,-56),(3863,-56),(3856,-67)],992.3,994.8,PLATE)
        lathe_v('guide',(x,y,993),[(5,-11),(9.7,-11),(12,-5),
             (12,-1),(10,4.8),(10,6.5),(5,6.5),(5,-11)],PLATE,G,26)
        lathe_v('pin',(x,y,992),[(.12,-17),(4.6,-17),(4.6,7.6),(.12,7.6)],STEEL,G,16)
        for dx in (-15,15):
            # The two mounting screws are distinct from the single handle screw.
            lathe_v('screw',(x+dx,y,1000.13),[(.1,-.7),(4.5,-.7),(5,0),
                      (4,1.4),(2,1.7),(.1,1.7)],BLACK,G,16)
            tube('shaft',[(x+dx,y,992),(x+dx,y,999.8)],2.9,STEEL,G,12)
        zplate('bell crank',[(3861,-95),(3880,-90),(3892,-72),(3890,-61),
                              (3875,-62),(3863,-76)],977.4,980,STEEL)
        for sign,a,b in ((1,3885,-66),(-1,3867,-88)):
            lathe_v('cable pin',(a,b,975),[(1,-2.4),(3.8,-2.4),(4,-.5),(2,.4),(2,5.7),
                    (3,5.8),(3,6.5),(.1,6.5)],STEEL,G,14)
            # A folded guide captures each cable sheath below the return.
            y0=b+sign*18.
            box('arm',(a-5,min(y0,b)-2,986),(a+5,max(y0,b)+3,992.5),PLATE,G,1)
            box('cable abutment',(a-5,y0-1.2,969),(a+5,y0+1.2,988),PLATE,G,.5)
            lathe('socket',[(3.3,-1.5),(6,-1.5),(6,1.5),(3.3,1.5),(3.3,-1.5)],
                  SHOE,(a,y0,975),G,14)

def barrel():
    # B3 (90980-11490) on the back-door key lock and unlock switch.
    # RM000001BLH000X step 22 disconnects the plug before the two bolts.
    with part('Tail gate key cylinder',T,'estimated',22,out=(1,0,0),
              move='Tail gate trim panel'):
        x,y,z=hp(-279,950,25)
        c=x,y,z
        lathe_x('barrel',c,[(.12,-33),(10,-33),(11,-22),(14,-18),(14,-8),
                   (17,-6),(17,3),(15,4),(.1,4)],STEEL,G,24)
        lathe_x('rim',c,[(10,4),(11,6),(15,6),(17,4),(17,2)],CHROME,G,24)
        lathe_x('key shutter',c,[(.2,4.5),(10,4.5),(10,2)],SATIN,G,22)
        box('keyway',(x+4,y-1.3,z-7),(x+5.1,y+1.3,z+7),BLACK,G,.3)
        # Two ears on the back of the unit with heads on the interior side.
        ear=[(-28,-6),(-15,-7),(-9,-13),(8,-14),(14,-8),(26,-8),
             (26,8),(15,8),(9,14),(-8,14),(-15,8),(-28,7)]
        prism('mounting flange',fillet(np.array(ear,float),4,3),x-20,x-16,PLATE,
              G,.55,False,lambda u,v,d:np.stack([d,u+y,v+z],-1))
        for s in (-1,1):
            bolt((x-20,y+20*s,z),6,'x',-1,G,STEEL,'bolt')
            tube('standoff',[(x-16,y+s*20,z),(x-8+s*2.5,y+s*20,z)],5.3,PLATE,G,14)
        lathe_x('switch',c,[(.1,-36.85),(11.7,-36.85),(12,-27),(10,-24),(.1,-24)],
                SHOE,G,20)
        box('switch cover',(x-36,y-8,z-14),(x-22,y+8,z+6),DARK,G,2)
        box('socket B3',(x-43.7,y-8,933.2),(x-31,y+8,941.1),TAB,G,1.4)
        box('latch',(x-44.,y-3,934),(x-43.2,y+3,938),SHOE,G,.3)

def cables():
    # Spring ends at the rotary control, sheath anchors and wire ends at
    # the two lower catches. L and R start at different lever arms.
    for sign,name,x,y in ((1,'L',3885,-66),(-1,'R',3867,-88)):
        with part('Tail gate lock cable '+name,T,'estimated',26,out=(-1,0,0),
                  move='Tail gate trim panel'):
            c=y+sign*18
            path=[(x,c+sign*3.5,975),(x,c+sign*11,975),
                  *(([hp(45,920,55)] if sign>0 else [])),
                  hp(150*sign,907,57),hp(230*sign,902,54),
                  hp(365*sign,909,54),hp(419*sign,918,55),
                  hp(441*sign,918,45),hp(466*sign,925,33),
                  hp(503*sign,944,32),hp(552*sign,953,36),
                  hp(633*sign,953,42),(3798,660*sign,954),
                  (3793.1,683*sign,954),(3791.5,692*sign,954)]
            tube('core',[(x,y+sign*4.1,975),(x,c-sign*1.64,975)],1.14,STEEL,G,8)
            pipe('sheath',path,3.42,BLACK,G,10,False,7)
            lathe('stop',[(1.,-3),(4.4,-3),(5,2.7),(.1,2.7)],SHOE,
                  (x,c+sign*6.7,975),G,14)
            for i in (3.,6.3,9.6,12.9):
                lathe('boot',[(3.18,-.8),(3.84,-.8),(3.84,.8),(3.18,.8)],
                      RUBBER,(3791.5+i*.165,(692-i)*sign,954),G,12)
            for p,q,r in path[-11:-8]:
                lathe('retainer',[(3.6,-4),(5.42,-4),(5.42,4),(3.6,4)],
                      TAB,(p,q,r),G,12)


def side_locks():
    # A three-screw plate sits on each recessed end of the lower panel.
    # Open throat toward the front allows the stationary striker to leave
    # the claw as the gate swings aft about the common hinge line.
    with part('Tail gate lock',T,'estimated',23,out=(0,-1,0),
              move='Tail gate service hole cover #'):
        plate=[(3769,944),(3793,944),(3796,957),(3796,1008),
               (3790,1017),(3773,1017),(3767,1012),(3767,999),
               (3782.5,999),(3783.4,973),(3769,967)]
        prism('latch plate',fillet(np.array(plate,float),2.6,3),731,734,PLATE,G,.82,True)
        for x,z in ((3778,957),(3789.6,984),(3777,1008.5)):
            star(x,734,z)
        a=[(3782,945),(3794.7,945),(3794.7,1012),
           (3775,1012),(3775,1001),(3784,998),(3784,971),(3781,966)]
        prism('body',fillet(np.array(a,float),1.4,3),716,731.7,SHOE,G,.7,True)
        tube('jaw cover',[(3785,726,974),(3785,726,997)],2.5,BLACK,G,10,True)
        # Cable sheath seat and external lever.
        box('link arm',(3786,699,949),(3795,719,963),PLATE,G,1.5,True)
        lathe('lever pivot',[(.15,0),(5,0),(5,5),(.15,5)],
              STEEL,(3791,712,961),G,16,True)
        lathe('cable ferrule',[(.1,.93),(5,.93),(5,4),(4,7),
              (4,9),(.1,9)],TAB,(3791.48,692,954),G,16,True)
        for z in (966,1006):
            lathe('rivet',[(.2,0),(4,0),(4,1.6),(.2,1.8)],
                  STEEL,(3789.6,734,z),G,14,True)

def side_strikes():
    # Body point C is the outboard mounting face at the upper fastener.
    # Keep its Toyota transverse station while following the local gutter.
    x,y,z=M.TAIL['C']
    def land(a,b):return y+.335*(a-x)-.29-.85*np.clip((990.-b)/34.,0.,1.)
    def mapped(a,b,t):return np.stack([a,land(a,b)+t,b],-1)
    body=[(3757,964),(3764,956),(3784,956),(3785.,975),
          (3785.,1002),(3780,1016),(3761,1019),(3757,1016)]
    with part('Back door striker','Body shell','Toyota',29,'2 bolts','11.5',(0,-1,0)):
        prism('base',fillet(np.array(body,float),5,3),-3.9,0.,BLACK,G,.6,True,mapped)
        prism('reinforcement',fillet(np.array([(3764,976),(3773,971),(3785,971),
                     (3785,998),(3765,998)],float),3,3),-5.,-3.6,DARK,G,.34,True,mapped)
        for p,h in ((x,z),(x+10,z-45)):
            bolt((p,land(p,h)-3.9,h),8,'y',-1,G,BLACK,'bolt',True)
        pipe('loop',[(3774,749,977),(3774,733,977),(3774,728,980),
              (3774,728,991),(3774,732,993),(3774,749,993)],
              3.96,BLACK,G,14,True,2.4)


def striker():
    # Support on the top face of the lower gate, centered between the
    # release lever and the left-hand end of the lamp garnish.
    with part('Upper back door striker',T,'estimated',21,out=(0,0,1)):
        seat=[(3859,-3),(3876,-28),(3884,-28),(3899,-3),
              (3899,4),(3884,28),(3876,28),(3859,4)]
        zplate('foot',seat,999.5,1002.7,BLACK,.65)
        for s in (1,-1):
            bolt((3879,18*s,1002.55),6,'z',1,G,BLACK,'bolt')
        pipe('striker',[(3867,0,1002),(3867,0,1015),(3870,0,1019),
                 (3885,0,1019),(3889,0,1015),(3889,0,1002)],
                 3.72,STEEL,G,12,False,1.8)

def upper_latch():
    # 69350-60120. The middle of the lock is open to the front for
    # the striker to clear as the upper door lifts about the roof axis.
    with part('Back door lock',H,'estimated',26,out=(0,0,-1),move='Hatch trim panel'):
        for sg in (1,-1):
            y=sg*5.8
            box('foot',(3850,min(y,sg*48),1016.1),(3898,max(y,sg*48),1019.2),PLATE,G,1)
            lo,hi=sorted((y,sg*34))
            box('cheek',(3853,lo,1018.7),(3890,hi,1045.9),SHOE,G,2)
            box('rim',(3852,lo,1014.7),(3890,hi,1017.9),BLACK,G,1.)
            for x in (3859,3888):
                bolt((x,40*sg,1016.2),6,'z',-1,G,BLACK,'bolt')
            # Mechanical guides on each side of the fork.
            for x in (3861,3880):
                lathe_v('jaw pivot',(x,sg*21,1015),[(.1,-1.2),(4,-1),
                       (4,1.5),(.1,1.5)],STEEL,G,16)
        box('bridge',(3855,-34,1026),(3887,34,1049),DARK,G,3)
        box('latch back',(3894,-25,1017),(3898,25,1033),BLACK,G,1)
        # B2 courtesy circuit and the independent child-protection tab.
        px,py,pz=hp(31,1055,36)
        box('switch',(px-9,py-8,1040),(px+5,py+10,1051.61),TAB,G,1.6)
        box('child lock slide',(3859,-188,1015),(3875,-151,1022),RUBBER,G,3)
        box('lock tab',(3864,-172,1012),(3872,-156,1016),SHOE,G,1)
        # Short engagement tabs on the input lever above the throat.
        lathe('link pin',[(.1,-7),(4,-7),(4,4),(.1,4)],STEEL,(3865,-32,1041),G,12)

def outside():
    with part('Back door outside handle',H,'estimated',26,out=(0,0,-1),
              move='Back door outside garnish'):
        # Right of center on the vehicle, beyond the RH plate light.
        x=rx(281,1036)
        box('surround',(x-26,-351,1013),(x+3,-213,1025),BLACK,G,3)
        box('well',(x-23,-342,1012.8),(x+3,-222,1014),DARK,G,.5)
        box('pull',(x-4,-335,1011),(x+4,-229,1016),SHOE,G,2)
        box('mechanism',(x-29,-326,1022),(x-19,-237,1061),PLATE,G,4)
        for y in (-222,-342):
            bolt((x-13,y,1014),6,'z',-1,G,BLACK,'bolt')
        bolt((x-27,-283,1044),6,'x',-1,G,STEEL,'bolt')
        pipe('link',[(x-24,-241,1046),(x-34,-202,1065),(3876,-180,1078),
              (3876,-156.4,1078)],2,STEEL,G,8,False,6)
        box('bushing',(3872,-163,1074),(3880,-154.23,1082),TAB,G,1)

def license_lights():
    from lc_hatch import LAMP
    # At either side of the rear camera. Lens and bulb carrier face down.
    with part('License plate light',H,'estimated',26,out=(0,0,-1),
              move='Back door outside garnish'):
        box('frame',(3892,62,1016.4),(3926,130,1034),BLACK,G,3,True)
        box('lip',(3916,62,1015.4),(3921,130,1017),BLACK,G,.25,True)
        box('lens',(3895,66,1014.7),(3923,126,1020),LAMP,G,2,True)
        for y in range(68,125,5):
            box('flute',(3896,y,1014.44),(3922,y+1.17,1016),SATIN,G,.4,True)
        lathe_v('twist base',(3904,96,1033),[(.1,-3),(10,-3),(11,5),(9,9),
                (7,13),(.1,13)],SHOE,G,16,True)
        box('socket',(3897,89,1045),(3911,103,1051),TAB,G,1,True)

def inside(pill):
    from lc_hatch import RIM,PRINT
    # The bezel comes off before the upper trim panel. Two bolts retain
    # the handle bracket behind that panel.
    with part('Back door inside handle',H,'estimated',32,out=(-1,0,0),
              move='Hatch trim panel'):
        x,y,z=hp(-201,1108,65)
        box('bezel',(x-9,y-67,z-23),(x+7,y+67,z+22),RIM,G,7)
        box('recess',(x-11,y-58,z-16),(x-7,y+58,z+16),PRINT,G,4)
        box('lever',(x-18,y-48,z-4),(x-10,y+41,z+6),pill,G,3)
        lathe_x('pivot',(x,y-48,z),[(.1,-17),(8,-17),(10,-12),(8,14),(.2,14)],pill,G,14)
        # The two short links pass behind the trim to separate pivots.
        for h in (-1,1):
            z0=1092+9*h
            pipe('rod',[(x+12,y-49,z+6*h),(x+24,y-48,z+6*h),
                 (3850,-189,z0+5),(3850,-171,z0),(3852,-160,z0)],
                 1.81,STEEL,G,9,False,4)
        for y1 in (-148,-258):
            bolt((x-8,y1,z+10),4,'x',-1,G,PLATE,'bolt')

def upper_control():
    with part('Back door lock control',H,'estimated',36,out=(-1,0,0),
              move='Hatch trim panel'):
        box('body',(3852,-154,1071),(3888,-48,1110),DARK,G,4)
        box('motor',(3857,-150,1098),(3882,-68,1124),SHOE,G,4)
        box('B4',(3866,-122,1114),(3890,-90,1130.15),TAB,G,2)
        box('foot',(3849,-158,1073),(3855,-44,1091),SATIN,G,2)
        for h in (-1,1):
            lathe('link end',[(2,-5.5),(4.45,-5.5),(4.45,.2),(2,.2),(2,-5.5)],
                  TAB,(3852,-154,1092+9*h),G,16)
        for y in (-150,-114,-51):bolt((3849,y,1083),6,'x',-1,G,STEEL)
        for t in (-1,1):
            pipe('link',[(3859+t*3,-94,1084+6*t),(3865+t*3,-57,1084+6*t),
                 (3865+t*3,-44,1067),(3865+t*3,-42,1055),(3865+t*2,-40.92,1041)],
                 1.56,STEEL,G,8,False,4)

def camera():
    from lc_hatch import CAM
    import lc_av
    with part('Television camera (rear)',H,'estimated',26,out=(0,0,-1),
              move='Back door outside garnish'):
        box('surround',(3915,-26.72,1014.7),(3926,26.72,1017.3),BLACK,G,.2)
        box('base',(3901,-23,1014),(3926,23,1042),DARK,G,4)
        c=np.array((3920,0,1017));a=np.array((.86,0,-.51))
        tube('lens hood',[c+a*t for t in (-9,0,4,6,7)],[13,13,11,10,8],BLACK,G,20)
        tube('lens',[c+a*t for t in (6,7,8.3,9)],[8,8,6,3],CAM,G,20)
        for y in (-16,16):bolt((3926,y,1035),4,'x',1,G,STEEL,'bolt')
        lc_av.camera_body()

def garnish():
    """Thin polished saddle above the release, camera and number plate."""
    def shape(y):
        e=8*smooth(412.,436.,abs(y))
        p=rx(y,1014)+16-e
        q=rx(y,1040)+20-e
        r=rx(y,1066)+14-e
        return [(p-4,y,1014),(p,y,1018),(q,y,1040),(r,y,1061),
                (r-4,y,1064),(rx(y,1065)+1,y,1066),
                (rx(y,1065)+1,y,1064),(r-5,y,1062),
                (r-2,y,1060),(q-2.1,y,1040),(p-1.9,y,1019),(p-5,y,1016)]
    loft('Tailgate garnish',[shape(y)for y in np.linspace(-436,436,67)],
         GARNISH,'Trim',sharp=47)
    # Lower folded return with apertures for the camera, both license
    # plate lights and the outer handle. Raised relief on the RH end.
    for a,b in [(-435,-351.3),(-212.6,-130.36),(-61.62,-27.1),(27.1,61.62),
                (130.36,435)]:
        sections=[]
        for y in np.linspace(a,b,max(3,math.ceil((b-a)/18))):
            x=rx(y,1014)
            e=8*smooth(412.,436.,abs(y))
            sections.append([(x+.45,y,1014.35),(x+13-e,y,1014.35),
                             (x+13.9-e,y,1016.2),(x+.45,y,1016.2)])
        loft('Tailgate garnish underside',sections,GARNISH,'Trim',sharp=40)


def trim(pill,carpet,fc):
    with part('Hatch trim panel','Hatch','estimated',28,'clips','',(-1,0,0)):
        def shape(y):
            rise=84*float(smooth(554,649,abs(y)))
            shoulder=1.-float(smooth(45.,126.,abs(y)))
            motor=float(smooth(-72.,7.,y)*(1.-smooth(178.,263.,y)))
            stations=[(1023,54+29*shoulder,1),(1036,70+16*shoulder,1),
                      (1082,73+11*motor,.63),(1117,74+23*motor,.4),
                      (1158,70+27*motor,.22),(1193,65+15*motor,.04),
                      (1207,60,0),(1225,52,0)]
            recess=float(1-smooth(101.,126.,abs(y+373)))
            return [hp(y,z+rise*f,d+1.8*recess*(1-smooth(1090,1121,z)))for z,d,f in stations]
        q=loft('ht',[shape(y)for y in np.linspace(-661,661,73)],pill,G,
               closed=False,caps=False)
        shell.passage(q,hp(-201,1108,68),(67.75,23.6),37,corners=7)
    with part('Tail gate trim panel','Tail gate','estimated',29,'clips','',(-1,0,0)):

        def base(y):
            x=backing(y)
            return [(x+d,y,z)for z,d in ((fc+8,16),(fc+8.5,9),
                (fc+10,4),(fc+13,1.2),(fc+17,0),(979,0),(986,.8),
                (991,3.),(994,7.2),(995.45,11.),(996.,14.5))]
        for y in (-380.,380.):
            x=backing(y)
            tip=rx(y,900)-45.55-x
            lathe_x('retention',(x,y,900),[(.2,1.6),(6.8,1.6),(7.,2.6),
                    (4.,4.),(4.,tip),(.1,tip)],DARK,G,14)
        # A broad carpeted insert, flat where it meets the rear mat.
        span=np.linspace(-640,640,73)
        loft('tt',[base(y)for y in span],carpet,G,closed=False,caps=False)
        for z in (fc+12,991.):
            tube('welt',[(backing(y)+2.,y,z) for y in span],
                 1.75,carpet,G,8,transport=True)
        for s in (-1,1):
            p=base(640*s)
            loft('carpet edge',[p,[(x+4,y+2*s,z)for x,y,z in p]],
                  carpet,G,closed=False,caps=False)

# Gate cable lengths are inferred from the anchors on the opened door.
# The illustrated unloaded bow is a smooth curve of that length. The
# exact deflection of an unloaded wire rope varies from vehicle to vehicle.
S0=np.array([3765.7,734.,920.])
S1=np.array([3776.,689.,988.])
def gate_point(angle):
    p=M.TAIL['D']
    pivot=np.array([p[0]-28,0,p[2]])
    r=math.radians(angle)
    c,s=math.cos(r),math.sin(r)
    R=np.array([[c,0,s],[0,1,0],[-s,0,c]])
    return pivot+R@(S1-pivot)

def lead(end,keep=48):
    t=np.linspace(0,1,keep+1)[:,None]
    base=S0+(end-S0)*t
    arc=4.*t*(1.-t)
    length=np.linalg.norm(gate_point(88)-S0)
    x0,_,z0=M.TAIL['D']
    u=S1-[x0-28,0,z0]
    w=end-[x0-28,0,z0]
    angle=math.atan2(w[0],w[2])-math.atan2(u[0],u[2])
    angle*=.665
    direction=np.array([-math.sin(angle),0.,-math.cos(angle)])
    def rise(u,v):
        k=np.clip((t-u)/(v-u),0.,1.)
        return k*k*(3.-2.*k)
    # Round the bottom of the fold to keep the strand from doubling
    # through itself as the gate closes across the wiring boot.
    bunch=734+6.1*rise(.02,.34)-18.5*rise(.31,.578)+5.5*rise(.56,.73)-38.1*rise(.75,1.)-base[:,1:2]
    drift=np.c_[np.interp(t,[0,.28,.52,.79,1.],[0,-.5,-2.4,-4.55,0]),bunch,np.zeros_like(t)]
    def points(a):return base+arc*a*direction+drift*(a/146.)
    lo=0.
    hi=length*.586
    for i in range(22):
        a=.5*(lo+hi)
        if np.linalg.norm(np.diff(points(a),axis=0),axis=1).sum()>length:hi=a
        else:lo=a
    return points(lo)

def stays():
    with part('Tail gate stay',T,'estimated',32,out=(0,-1,0),
              strut=[tuple(S0),tuple(S1)]):
        p=lead(S1)
        tube('cable',p,3.18,CABLE,G,12,True,transport=True)
        for j,(x,y,z) in enumerate((S0,S1)):
            lathe('eye',[(.1,-4.4),(7,-4.4),(8.55,-3),
                 (8.55,3),(7,4.4),(.1,4.4)],DARK,(x,y,z),G,18,True)
            if not j:
                # Body clevis reaches the gutter skin, behind the fixed eye.
                lathe('boss',[(.1,4),(6,4),(6.7,6.1),(5.2,10.95),(.1,10.95)],
                      BLACK,(x,y,z),G,16,True)
            sg=1 if j else -1
            star(x,y+sg*4.4,z,sg,6.4)


def quarter(v):
    # Preserve the feed opening below the striker pocket.
    x,y,z=v.T
    k=smooth(751.,786.,z)*(1-smooth(1030.,1088.,z))
    x-=25.6*k*smooth(3728.,3780.,x)

def side_pockets(obj):
    # Apertures in the returns. The lamp and painted outer lens stay
    # behind the latch. Keep the formed skin beyond the mount intact.
    for s in (-1,1):
        shell.passage(obj,(3775,732*s,981),(24,39.5),23,lateral=True,corners=5)
        shell.passage(obj,(3774,744*s,986),(13,31),11,lateral=True,corners=4)

def lower_cut(obj):
    side_pockets(obj)
    # Service lever and lower center striker attach to separate formed seats.
    shell.passage(obj,(3871,-98,1002),(33,84),10,vertical=True,corners=6)
    shell.passage(obj,(3880,-76,984),(20.5,33),17,vertical=True,corners=5)
    shell.passage(obj,(3881,0,1002),(20,29),11,vertical=True,corners=4)

    shell.passage(obj,(3880,-279,950),(17.6,17.6),12)

def upper_cut(obj):
    # Recess the receiver and make a forward-open escape path for the
    # center post, extending past the lower edge of the lining.
    shell.passage(obj,(3875,0,1026),(26.1,49.),16,vertical=True,corners=3)
    shell.passage(obj,(3869,-170,1019),(12.,20.),6.,vertical=True,corners=2)
    shell.passage(obj,(3890,-282,1018),(24.,71.),9.,vertical=True,corners=4)
    shell.passage(obj,(3878,-281,1043),(11.,50.),20.,vertical=True,corners=4)

    # Bulb openings and release-handle bores.
    for s in (-1,1):
        shell.passage(obj,(3910,96*s,1031),(21.,34.7),20,vertical=True,corners=3)
    shell.passage(obj,(3850,-172,1093),(19.5,21.),16,corners=3)
    shell.passage(obj,(3913,0,1029),(17.,27.1),17,vertical=True,corners=4)


def backing(y):
    # Use the sill as the flat load surface datum. Only the ears follow
    # the pronounced outer curvature of the tail panel.
    return min(3806.,rx(y,900)-72.)

def lower_seats():
    from lc_mat import PAINT
    # Fold the sheet back under the carpeted insert. The center of this
    # land takes the striker and the two adjacent screw heads belong to
    # the latch control. The clear side of the slot admits the lever.
    def row(y):
        x=backing(y)
        d=rx(y,900)
        lip=d-26.+max(0.,min(14.,(325.-abs(y))*.125))
        return [(x+15.5,y,987.),(x+16.5,y,995.2),(x+17,y,997.1),
              (x+21,y,998.45),(d-50,y,999.2),(lip-5.,y,999.34),
              (lip,y,999.2),(lip,y,997.27),
              (lip-5.,y,997.59),(d-50,y,997.2),(x+21,y,996.52),
              (x+18.5,y,995.),(x+17.5,y,987.)]
    q=loft('upper flange',[row(y)for y in np.linspace(-640,640,81)],PAINT,G)
    for dx,r in ((0,10.62),(-15,3.51),(15,3.51)):
        shell.passage(q,(3878+dx,-77,998),(r,r),5.,vertical=True)
    # A doubled flange inside the aperture supports the lower assembly.
    for s in (-1,1):
        y0,y1=sorted((s*679.5,s*684.42))
        box('end stay support',(3768,y0,978),(3785.3,y1,997),PLATE,G,1.22)
        y0,y1=sorted((s*667,s*681))
        box('end reinforcement',(3783,y0,979),(3787,y1,997),PLATE,G,1.)

def upper_seats():
    for s in (-1,1):
        box('latch reinforcement',(3851,s*44-5.6,1019.41),(3896,s*44+5.6,1022.6),
            PLATE,G,1.)
    box('handle land',(3885,-342,1025.35),(3902,-214,1028.1),PLATE,G,1.2)
