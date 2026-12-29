"""US 2006 washer tank and its LH front apron attachments.

Toyota 850440F and W1 on EM0011U FWW, RWW and 2UZFEL-P2.
Compare IH8MUD 1338764, posts 33 to 35 (stock configuration before
modification) and the loose 85336-60280 shield. Shell, mount and
hose geometry is estimated. These are not drilling locations.
"""
import math
import numpy as np
from lc_lib import part,lathe_v,loft,tube,pipe,box,bolt,cut,prism,fillet,curve
from lc_frame import turn,rrect
from lc_engine_plugs import connector,lead
from lc_mat import mat,STEEL,SATIN,BLACK,DARK,ALLOY,RUBBER
from lc_engine import HOSE
from lc_bay_detail import plate,TIN
X,Y,Z=np.eye(3)
G='Engine bay'
J='Washer'
MOLD=mat('Washer bottle HDPE',(193,195,177),0,.6)
SHIELD=mat('Washer protector',(57,58,56),.07,.78)
TRUNK=mat('Washer loom',(42,41,40),.11,.63)
PLUG=mat('Washer plug housing',(166,166,155),.04,.56)
# Both pumps face forward next to the LH fog lamp. The two-way
# plugs stay with the short 85327 harness. W1 is above this pair.
PUMPS=(('Front washer motor',732.),('Rear washer motor',665.))
W1=np.array([-669.,673.,699.])

def tank():
    with part('Windshield washer jar',J,'estimated',46,out=(0,1,-.75),
              move='Washer jar protector; Washer jar filler; Washer wiring (W1)'):
        def wall(k,z):
            q=[(-605+k,559+k),(-529-k,559+k),(-466-k,572+k),(-466-k,656),
               (-488-k,757-k),(-507-k,806-k),(-558,807-k),(-613+k,771-k)]
            # Uniform station count around nearly collinear corners.
            arc=fillet(np.array(q,float),14,4)
            arc=np.vstack((arc,arc[0]))
            dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(arc,axis=0),axis=1))]
            v=np.linspace(0,dist[-1],68,endpoint=False)
            section=np.c_[np.interp(v,dist,arc[:,0]),np.interp(v,dist,arc[:,1])]
            return [(x+max(0,min(1.,(z-665)/58))*max(0,min(1.,(661-y)/42))*.78*max(0,(-526-x)),y,z) for x,y in section]
        body=loft('body',[wall(k,z)for k,z in ((22,539),(13,541),(9,547),(2,599),
            (1,674),(-3,677),(-3,682),(1,685),(2,714),(9,743),(16,748))],
            MOLD,G,sharp=30)
        loft('upper shoulder',[wall(k,z)for k,z in ((20,743),(23,764),(31,770))],MOLD,G)
        # Recess for the low, forward fixing reached with an extension.
        cut(box('service channel',(-640,591,488),(-431,640,585),BLACK,G,13),[body])
        # Low inboard shoulder below the sheet-metal return. The
        # removable neck seats vertically via 85336D into the tank.
        shoulder=loft('inlet shoulder', [[(x,y,z)for x,z in rrect(x0,x1,z0,z1,r,5)]for y,x0,x1,z0,z1,r in (
              (467,-506,-470,587,632,10),(472,-514,-463,578,636,10),
              (492,-514,-462,576,636,9),(503,-511,-462,576,636,8),
              (510,-501,-462,576,636,7),(547,-501,-462,576,636,7),
              (557,-505,-462,576,636,7),(574,-511,-463,576,636,7),
              (590,-511,-474,575,635,7))],MOLD,G)
        cut(tube('inlet bore',[(-488,492,586),(-488,492,649)],18.6,BLACK,G,32),[shoulder])
        lathe_v('neck seal',(-488,492,636),[(15.45,-8),(18.48,-8),(18.48,-.1),
                (21.5,-.1),(21.5,2.5),(20.2,5.2),(15.45,5.2)],RUBBER,G,32)
        for _,y in PUMPS:
            # Bored collars under the motors. 85330M in the EPC.
            block=plate('pump socket',(-598,y,583),(26,37,72),MOLD,8)
            cut(tube('socket',[(-629,y,575),(-578,y,575)],10.66,BLACK,G,30),[body,block])
            turn('bush',(-616.8,y,575),X,[(0,5.4),(0,7),(1,10),(3,11.3),
                 (5.8,11.3),(5.8,10.14),(24,10.14),(24,5.4)],RUBBER,26)
        # Molded lands alongside the two pump recesses.
        for y in (637,697,758):
            plate('divider',(-614,y,619),(43,12,71),MOLD,5.6)
            if y!=637:plate('socket shoulder',(-615,y,568),(47,15,29),MOLD,6)
            else:plate('end shoulder',(-615,643,575),(46,7,37),MOLD,3.36)
        # Transverse witness ribs at the molded seam.
        for y in (588,632,657):
            plate('seam',(-465,y,679),(6,5.5,17),MOLD,1.4)
        lugs()
    motors()

def outlet(y):
    return np.array([-648.,y-30,577.])

def motors():
    for name,y in PUMPS:
        with part(name,J,'estimated',42,out=(-1,0,0),move='Washer wiring (W1); Washer jar protector'):
            p=(-636,y,554)
            lathe_v('pump',p,[(.1,0),(16,2),(18,7),(18,16),(15,18),(16,21),(16,60),
               (14,65),(12,68),(.1,68)],BLACK,G,24)
            for z in [565,577,611]:
                lathe_v('band',(-636,y,z),[(16,-1),(17,-1),(17,1),(16,1),(16,-1)],DARK,G,24)
            turn('inlet',(-626,y,575),X,[(0,2.5),(0,5),(32,5),(33,4),(33,2.5)],BLACK,20)
            pipe('elbow',[(-643,y-9,564),(-648,y-23,564),(-648,y-28,565),
                 (-648,y-30,569),(-648,y-30,573)],4.72,BLACK,G,16,False,2.6)
            turn('outlet',outlet(y),Z,[(-5.3,1.5),(-5.3,4.92),(-4,5.07),
                 (-3.6,3.9),(-.86,3.9),(0,3.2),(0,1.5)],PLUG,20)
            # RM000001BA1000X and 19VY000X, two pins at each motor.
            plate('socket',(-632.2,y,623.5),(15.8,19,11.4),BLACK,2.3)
            plate('catch',(-632.2,y-9,622),(9,3,12),STEEL,1)
            for dy in (-3.8,3.8):plate('contact',(-632.2,y+dy,629),(3,1.5,1.7),TIN,.18)
    with part('Washer wiring (W1)',J,'estimated',48,out=(-1,0,0)):
        for (name,y),cols in zip(PUMPS,[('B','R'),('L','GR')]):
            nose=plate('motor plug',(-632.2,y,634.6),(15.6,18.6,10.4),PLUG,1.6)
            plate('lock',(-640,y,634.5),(2,10,10),PLUG,.6)
            plate('latch',(-642,y,633),(1.6,6,11.8),TRUNK,.56)
            for dy,col in zip((-3.8,3.8),cols):
                cut(box('pocket',(-634.2,y+dy-1.19,629),(-630.2,y+dy+1.19,630.5),
                    BLACK,G,.14),[nose])
                turn('gland',(-632.2,y+dy,639),Z,[(0,1.17),(0,2.51),(7,2.51),
                     (8,2.07),(8,1.17)],PLUG,14)
                join=np.array([-651,695,675])
                # Visible motor tails follow the photographed short
                # harness. Trace the body-side colors at W1 in the EWD.
                lead('motor tail',curve([(-632.2,y+dy,645),(-632.7,y+dy,649),
                    (-635,y+dy*.95,655),(-642,y*.7+695*.3+dy*.88,666),
                    join+.32*dy*Y+(-1 if y>695 else 1)*X],3),col,X)
        pipe('sheath',[(-650,695,674),(-660,691,676),(-666,684,678),
             (-669,677,680),W1-Z*15],4.4,TRUNK,G,12,False,4)
        # FWW/RWW p.1. W1-2 is the blue feed common to both pumps.
        connector('W1','Engine room main wire',W1,X,Y,W1+26*Z,
                  23,16,{1:'P',2:'L',3:'L-Y'},16,wells=True)

def feed(which,route,r,step):
    # Straight end at the pump. The differently colored hose joints
    # above the motors identify the two disconnections in the well.
    root=outlet(PUMPS[which][1])+.22*Z
    x,y,z=((-647,635,719),(-628,645,719))[which]
    pos=np.array([x,y,z])
    low=[root,root+8*Z,root+39*Z,root+62*Z,pos+[0,0,-30],pos+[0,0,-10],pos+[0,0,-5]]
    high=[pos+[0,0,5],pos+[0,0,13]]+route
    for pts in (low,high):
        tube('feed',curve(pts,step),r,HOSE,G,10,transport=True)
    turn('union',pos,Z,[(-5.1,1.6),(-5.1,4.35),(-3.6,4.35),(-3.6,4.05),
        (3.6,4.05),(3.6,4.35),(5.1,4.35),(5.1,1.6)],(MOLD,DARK)[which],16)

# Bolt axes estimated from the vehicle and loose-part photographs.
# The bottom fixing is reached from behind through the long groove.
JAR_FIXINGS=(((-429,534.65,676),Y),((-421,705,815.35),-Z),((-603.92,615,555),X))
CLIPS=((-551,576),(-542,759))
def pierce(parts,j,r=3.49,mirror=False):
    p,d=JAR_FIXINGS[j]
    q=tube('through bore',[p-25*d,p+4*d],r,BLACK,G,24,mirror)
    cut(q[0]if mirror else q,parts)
def xface(y,z,d):return np.stack([d,y,z],-1)
def zface(x,y,d):return np.stack([x,y,d],-1)
def apron(m):
    # Formed returns behind the three washer seats. Keep the published
    # apron openings and wheel arch station fixed. Left side only.
    a=box('rear seat',(-445,516,656),(-412,518.4,695),m,G,.9,'L')
    for z in (658,691):
        tube('return',[(-441,515.4,z),(-441,518,z),(-417,518,z)],1.4,m,G,10,'L')
    b=box('shelf seat',(-441,684,835.5),(-405,717,838),m,G,1,'L')
    c=prism('forward return',np.array([(538,647),(550,573),(584,539),(622,539),
          (628,547),(628,562),(580,664),(562,686),(538,686)]),
          -623,-620.7,m,G,.96,'L',xface)
    prism('front support web',np.array([(-623,538),(-616,531),(-583,531),
        (-566,515),(-553,515),(-553,517),(-565,517),(-582,533),
        (-615,533),(-621,540)]),646,685,m,G,.69,'L',zface)
    tube('bead',[(-624,546,655),(-624,561,592),(-624,590,551)],
         [2.36,3.6,2.36],m,G,12,'L')
    for i,face in enumerate((a,b,c)):
        pierce(face,i,3.42,'L')
        p,d=JAR_FIXINGS[i]
        h=(16.9,20.55,17.32)[i]
        turn('captive insert',p,d,[(-h,3.31),(-h,7.8),(-9.8,7.1),
             (-8.68,7.1),(-8.68,3.31)],m,20,'L')
        turn('insert flange',p,d,[(-9.83,3.34),(-9.83,9.64),(-8.68,9.64),(-8.68,3.34)],m,24,'L')

def lugs():
    # Upright white fork with a ledge bearing on the underside of the
    # fender apron and the inboard ear sharing the shield's open slot.
    a=prism('rear ear',np.array([(-468,664),(-444,664),(-430,661),(-417,670),
        (-421,684),(-441,690),(-468,691)]),526.2,531.1,MOLD,G,1.14)
    prism('web',np.array([(-468,526.2),(-459,526.2),(-459,542),
         (-471,556),(-477,581),(-491,581),(-485,551),(-468,537)]),
        667,687,MOLD,G,1.5,frame=zface)
    b=prism('upper ear',np.array([(-464,681),(-417,681),(-409,688),
        (-409,718),(-418,728),(-465,728)]),819.15,823.79,MOLD,G,1.54,frame=zface)
    for y in (683,722):
        prism('upper rib',np.array([(-489,675),(-479,676),(-476,699),
            (-469,755),(-438,820),(-461,820),(-481,737)]),
            y,y+4.04,MOLD,G,.9)
    c=prism('front ear',np.array([(603,545),(616,543),(627,548),
        (627,599),(604,600)]),-612.34,-607.46,MOLD,G,1.2,frame=xface)
    plate('root',(-602,615,599),(20,20,25),MOLD,3)
    for i,face in enumerate((a,b,c)):pierce([face],i)
    # Two snap-through clips below the tank and an upturned outer hook.
    for x,y in CLIPS:
        turn('peg',(x,y,521),Z,[(3.52,1.28),(3.52,6.5),(26,7),
             (35,5.1),(35,1.28)],MOLD,18)
        for k in (-1,1):
            prism('clip',np.array([(x+k*u,z)for u,z in ((.31,514),(1.43,514),
                (4.42,520.63),(2.95,520.63),(2.95,534),(.31,534))]),y-1.5,y+1.5,MOLD,G,.35)
    box('outer lug',(-593,770,669),(-566,808,686),MOLD,G,2)
    box('hook',(-582,806,674),(-575,823,678),MOLD,G,.65)
    box('hook',(-582,819,674),(-575,823,687),MOLD,G,.69)

def shield():
    # 85336J. The groove in the bottom leads to the low bolt.
    # One wall turns up toward the arch. Pump side remains open.
    def rear(y,z):
        return -447.-max(0,y-650)*.275+max(0,z-619)*.066
    def arc(y):
        rise=np.interp(y,[588,592,598,603,627,632,638,642],[0,5,45,50,50,45,5,0])
        stop=np.interp(y,[527,660,695,715,769,814],[709,748,741,743,741,718])
        front=np.interp(y,[527,555,588,593,637,644,763,814],
                        [-601,-605,-605,-606,-606,-660,-660,-591])
        z=521+rise
        return [(front,z),(rear(y,z)-32,z),
                (rear(y,z)-17,z+3),(rear(y,z)-7,z+10),(rear(y,z)-2,z+22),
                (rear(y,584),max(z+27,582)),(rear(y,620),620),
                (rear(y,695),695),(rear(y,stop)-.8,stop)]
    with part('Washer jar protector',J,'estimated',48,
              '3 shared bolts, molded clips and tab','',(0,0,-1),'Washer jar bolts'):
        def wall(y):
            q=arc(y)
            inner=[(x+dx,z+dz)for (x,z),(dx,dz)in zip(q,[
                  (0,3.2),(0,3.2),(-.4,3.15),(-2.11,2.38),
                  (-3,.97),(-3.2,0),(-3.2,0),(-3.2,0),(-3.2,0)])]
            return [(x,y,z)for x,z in q+inner[::-1]]
        YS=[532,542,555,577,588,592,598,603,627,632,638,642,644,650,
            667,677,694,705,729,743,759,765,790,810,814]
        sh=loft('guard',[wall(y)for y in YS],SHIELD,G,sharp=23)
        for x,y in CLIPS:
            cut(tube('opening',[(x,y,513),(x,y,533)],3.79,BLACK,G,24),[sh])
        # Ribs on the inside of the return, hidden when installed.
        for y in (554,572,588,615,642,660,678,703,741,763,786,803):
            path=arc(y)
            q=[(x-3.4,y,z) for x,z in path[-4:]]
            tube('wall rib',q,1.9,SHIELD,G,8,squash=(1,.5))
        for x in (-488,-522,-569):
            pipe('bottom rib',[(x,y,arc(y)[0][1]+3.18)for y in YS if y>=545],
                    1.54,SHIELD,G,8,False,5)
        for y in (551,567,584,647,666,692,716,741,778,803):
            tube('floor rib',[(x,y,524.1)for x in (arc(y)[0][0]+8,rear(y,521)-33)],
                    1.78,SHIELD,G,8,squash=(.52,.9))
        # The top tab passes through the paired slots in the shell.
        tab=prism('shield tab',np.array([(-454,694),(-445,695),(-432,815.6),
            (-438,817.9),(-448,755)]),697,713,SHIELD,G,.74)
        b=prism('top ear',np.array([(-438,697),(-420,697),(-413,700),
            (-413,710),(-420,713),(-438,713)]),815.57,818.91,SHIELD,G,.72,frame=zface)
        pierce([b],1,3.81)
        # Inboard open keyway. The forward return has a round bolt hole.
        a=prism('open slot',np.array([(-447,649),(-417,663),(-417,671.5),(-429,671.5),
              (-433,673.6),(-433,678.4),(-429,680.5),(-417,680.5),(-417,696),
              (-444,705),(-447,695)]),531.33,534.46,SHIELD,G,.87)
        c=prism('groove end',np.array([(596,548),(603,540),(627,540),
             (634,550),(631,572),(601,572)]),-607.22,-604.14,SHIELD,G,.76,frame=xface)
        pierce([c],2,4.11)
        # Outboard shield return and aperture for the white snap hook.
        wing=prism('side return',np.array([(-589,522),(-505,522),(-491,541),
             (-489,590),(-483,704),(-490,718),(-570,718),(-602,702),
             (-608,568)]),811,814,SHIELD,G,1)
        cut(box('hook slot',(-584,807,667),(-573,821,679.12),BLACK,G,.57),[wing])
    with part('Washer jar bolts',J,'estimated',30,'3 flanged bolts',out=(.8,.4,-.6)):
        for p,d in JAR_FIXINGS:
            v=int(np.argmax(abs(d)))
            bolt(p,6,'xyz'[v],int(d[v]),G,STEEL)
            turn('shank',p,d,[(-17,.12),(-17,2.3),(-16.1,2.94),
                (0,2.94),(0,.12)],SATIN,16)

def header(m):
    # LH-only support tongue for the filler retainer. Leave the
    # upper tie bar and lamp cover in their published positions.
    box('neck bracket',(-582,467,1016.4),(-577,477,1021.2),m,G,.7,'L')
    tongue=box('neck bracket',(-582,466,1016.3),(-516,490,1018.5),m,G,1,'L')
    cut(box('aperture',(-531,471.8,1014),(-524,484.2,1022),m,G,.4,'L')[0],tongue)

def filler():
    import lc_bay_detail as detail
    with part('Washer jar filler',J,'estimated',40,
              'press-in seal and upper clip','',(0,0,1),'Washer jar cap; Washer jar filter'):
        # Hold the cap in its owner’s manual location. The dogleg runs
        # inboard at the top and keeps the lower end off the frame.
        rings=[]
        for z,r,y in ((610,13,492),(610,14.6,492),(616,15.1,492),(642,15.1,492),
               (643,19.4,492),(646,19.4,492),(646,16,492),(654,16.7,492),
               (676,16.7,489),(728,16.7,479),(741,16.7,478),(973,17,478),
               (1015,17,478),(1019,19.3,478),(1022.45,19.3,478),
               (1022.65,16.5,478),(1027.35,16.5,478),(1028,20,478),
               (1033.8,20,478),(1033.8,15.37,478),(1017,14.7,478),
               (741,14,478),(728,14,479),(676,14,489),(654,14,492),(610,13,492)):
            rings.append([(-488+r*math.cos(a),y+r*math.sin(a),z)
                          for a in np.linspace(0,math.tau,32,endpoint=False)])
        loft('filler neck',rings,MOLD,G,caps=False)
        tab=plate('molded ear',(-520.9,478,1020.52),(34.2,23,3.6),MOLD,1.7)
        cut(box('aperture',(-531.1,471.6,1018),(-523.9,484.4,1024),BLACK,G,.4),[tab])
        for side in (-1,1):
            x=-527.5
            prism('clip',np.array([(x+side*u,h)for u,h in ((.6,1012),(2.35,1012),
                 (4.23,1015.7),(4.23,1016.05),(2.76,1016.05),(2.76,1022.6),
                 (4.41,1022.6),(4.41,1023.9),(.6,1023.9))]),473.6,482.4,PLUG,G,.25)
    with part('Washer jar cap',J,'estimated',24,'snap lip and tether ring','',(0,0,1)):
        detail.washer()
        lathe_v('cap',(-488,478,1034),[(.1,15),(23.7,15),(25.9,14.2),
             (28,12),(28,3),(28.9,.5),(28.9,-1.5),(20.6,-1.5),
             (20.6,8),(18.3,10),(14.8,10),(13,9.2),(.1,9.2)],BLACK,G,44)
        lathe_v('rim',(-488,478,1034),[(23.4,14),(24,15.7),
             (24.8,15.7),(25.8,14),(23.4,14)],DARK,G,40)
        tab=np.array([(-521,472),(-510,464),(-504,478),(-510,492),(-521,484)])
        prism('pull tab',tab,1035,1043,BLACK,G,1.4,
              frame=lambda a,b,d:np.stack([a,b,d],-1))

