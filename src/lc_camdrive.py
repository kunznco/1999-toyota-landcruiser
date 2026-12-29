"""US 2006 VVT-i 2UZ-FE timing tubes, sealing surfaces and camshaft gears.

RM0010U SMV003X, SM0004X, SLX004X, SM1004X, SMR003X. NCF275U
pp.47 and 66, EPC 130850C. Nominal T1349 oil seal 71 × 85 × 10 mm.
The pin, passage and chamber shapes, tooth form and axial stations are
illustrative. Always use the engine and Toyota diagrams for timing marks.
"""
import math
import numpy as np
from lc_lib import part,loft,lathe_x,tube,cut
from lc_mat import BLACK,CHROME,RUBBER,STEEL,DARK,mat
from lc_engine import BK,OFF,SIDE_,ALU,BOLT
from lc_inner import FORGE,CU,CI,CE,at
from lc_compressor import turn,sleeve,X,Y,Z

G='Engine'
TAU=math.tau
BODY=mat('Controller body',(121,119,111),.73,.35)
BOSS=mat('Timing tube front plate',(149,147,140),.67,.31)
PLUG=mat('Timing plug zinc finish',(156,149,126),.63,.45)
WASH=mat('Timing plug seal',(161,156,147),.64,.37)
LOCK=mat('Controller setting screws',(53,51,49),.76,.36)
WALL,REAR=-343.,-318.
# 45 crank degrees = 22.5 cam degrees. Leave a running gap at each stop.
VANE,SWEEP=30.,22.5
INTAKE_R=15.496
JOURNAL_R=19.98
# One drive and one spring-loaded driven gear per bank.
FRONT=-240.28
BACK=-231.12
CENTRE='Camshaft timing tube bolt'
CAP='Camshaft timing tube screw plug'
WASHER='Camshaft timing tube seal washer'
TUBE='Camshaft timing tube'
GEAR='Camshaft drive gear'
SCREWS='Camshaft drive gear screws'
SEAL='Camshaft oil seal'
END='Camshaft housing plug'


def ring(n,c,a,b,ri,ro,m,N=36):
    lathe_x(n,c,[(ri,a),(ro,a),(ro,b),(ri,b),(ri,a)],m,G,N)


def socket(n,q,d,h,across,r,m):
    # Axial work surface is at q. An open recess with six flats,
    # six land segments and a circular outside avoids a painted hex.
    rr=across/math.sqrt(3)
    for i in range(6):
        u=at(60*i)
        z=at(60*(i+1))
        rings=[]
        for j in range(6):
            a=j*.2
            outer=at((i+a)*60)
            inner=(1-a)*u+a*z
            rings.append([q+d*x+t for x,t in
                [(0,rr*inner),(0,(r-.34)*outer),(-.44,r*outer),
                 (-h,r*outer),(-h,rr*inner)]])
        loft(n,rings,m,G,sharp=25)
    sleeve('hex socket floor',q,d,-h-.05,-h+.11,.06,rr+.05,LOCK,6)


def sector(n,c,x0,x1,a,b,r0,r1,m,res=14):
    w=np.linspace(a,b,res)
    loft(n,[[c+x*X+at(t)*r1 for t in w]+[c+x*X+at(t)*r0
            for t in w[::-1]] for x in (x0,x1)],m,G)


def phaser(c,s):
    side=' '+SIDE_[s]
    corners=[45+90*k for k in range(4)]
    lock=c+at(corners[0]+VANE/2)*30
    with part(TUBE+side,G,'estimated',28,out=-X,
              move='Camshaft timing pulley'+side+'; '+CENTRE+side):
        # The small dark heads hold the housing together. They have
        # deliberately been kept integral with the non-serviceable tube.
        turn('nose',c,X,[(-353,13.72),(-353,18),(-352,18.7),
             (-350,18.7),(-349,30),(-347,33.6),(-344,33.6),
             (WALL,32.5),(WALL,13.72)],BOSS,60)
        ring('housing lip',c,-346.5,WALL,32.6,41.8,BOSS,60)
        ring('machined edge',c,-344.3,WALL,41.7,42.6,STEEL,60)
        cut(tube('lock socket',[lock-346.7*X,lock-342.5*X],4.28,BOSS,G,22))
        for a in corners:
            b=a+VANE+SWEEP
            sector('port wall',c,WALL,REAR,b+.66,a+90-.66,20.52,42.3,BODY)
            sector('chamber rim',c,WALL,REAR,a-.66,b+.66,39.83,42.3,BODY)
            q=c+at((b+a+90)*.5)*37.3
            ring('boss',q,-349.5,-317.1,2.4,5.65,BODY,20)
            ring('flange',q,-350.44,-349.5,.08,5.42,LOCK,20)
            socket('setting screw',q-354.2*X,-X,3.78,4.5,4.75,LOCK)
        # Timing pulley seats over this flange. Its four fixing bolts
        # are on the larger outer circle of the timing pulley.
        ring('pulley land',c,-330,-320,42.25,46.04,STEEL,60)
        # The locating pin projects into the open cam pulley groove.
        # These bores are for its OUTER bolts, independent of the
        # four integral screws in the front cover.
        import lc_belt as belt
        flange=lathe_x('drive flange',c,[(42.15,-324.76),(51.55,-324.76),
               (54.31,-324.06),(54.31,-319.02),(52.73,-318.64),
               (44.78,-317.3),(42.15,-317.3),(42.15,-324.76)],BOSS,G,72)
        for u,v in belt.PULLEY_HOLES:
            q=c+u*Y+v*Z
            cut(tube('tapped bore',[q-326*X,q-316*X],3.12,BOSS,G,18),[flange])
        u,v=belt.PULLEY_PIN
        turn('locator',c+u*Y+v*Z,X,[(-332.54,.1),(-332.54,1.94),
             (-332.14,2.36),(-324.37,2.36),(-324.37,.1)],PLUG,22)
        for a in (17,59,105,152,196,241,289,333):
            q=c+at(a)*44.1
            ring('flute',q,-329.61,-322,.1,1.31,LOCK,14)
        # Rear wall merges into the seal land, the 40 mm cam journal,
        # and the stepped four-hole flange for the drive gear.
        turn('tube',c,X,[(REAR,16.02),(REAR,42.9),(-315,44.9),(-302,44.9),
             (-299,42.9),(-298,38.8),(-296,37.7),(-294,37.7),(-294,35.46),
             (-266.5,35.46),(-263,35.46),(-261.85,33),(-261.85,21.4),
             (-261,21.4),(-260,JOURNAL_R),(-243.2,JOURNAL_R),(-243.2,26.5),
             (-242.53,27.4),(-240.39,27.4),(-240.39,17.2),(-238,17.2),
             (-237.4,16.81),(-237.4,16.02)],STEEL,64)
        for x in (-257.3,-249.3):
            ring('oil groove',c,x,x+1.45,JOURNAL_R-.22,JOURNAL_R+.035,DARK,44)
            for a in (50.,230.):
                q=c+x*X+at(a)*JOURNAL_R
                sleeve('oil drilling',q,at(a),-.08,.1,.05,1.76,LOCK,16)
        ring('knock pin',c+at(90)*22.15,-242.8,-236.66,.11,2.32,PLUG,16)
    with part('VVT-i vane rotor'+side,G,'estimated',26,out=-X,move=TUBE+side):
        turn('hub',c,X,[(-342.68,13.78),(-342.68,19.52),
             (-341.7,20.05),(-319,20.05),(-318.34,19.4),(-318.34,15.79),
             (-321,15.79),(-321,13.78)],FORGE,48)
        for k,a in enumerate(corners):
            sector('vane',c,WALL+.5,REAR-.5,a+.57,a+VANE-.57,19.4,38.77,FORGE)
            sector('seal',c,WALL+.79,REAR-.79,a+12,a+18,38.66,39.42,BLACK,6)
            q=c+at(a+15)*30
            if not k:
                cut(tube('pin bore',[lock-344*X,lock-317*X],4.82,FORGE,G,24))
                ring('guide sleeve',q,-342.45,-318.7,4.27,4.78,PLUG,22)
                continue
            for w in (a+5,a+25):
                ring('port',c+at(w)*24.3,-342.66,-342.48,.12,1.05,DARK,12)
    with part('VVT-i lock pin'+side,G,'estimated',26,out=-X,move=TUBE+side):
        # Modeled in its released position. The viewer seats the pin in
        # the front wall at the parked, fully retarded stop.
        turn('pin',lock,X,[(-342.32,.12),(-342.32,3.64),(-341.86,4.01),
             (-332.4,4.01),(-332.4,3.2),(-339.5,3.2),(-339.5,.12)],CHROME,24)
        tube('lock spring',[lock+X*(-339+18.2*t)+2.39*at(t*360*7)
              for t in np.linspace(0,1,97)],.5,STEEL,G,7,transport=True)
    with part(CAP+side,G,'estimated',26,out=-X,move='Camshaft timing pulley'+side):
        ring('screw seat',c,-357.75,-354.27,.1,15.76,PLUG,36)
        ring('thread',c,-354.3,-350.8,.1,12.32,STEEL,36)
        for x in (-354.1,-352.72,-351.36):
            ring('crest',c,x,x+.55,12.22,13.33,BOSS,36)
        ring('plug hex',c,-364.6,-357.64,.11,12.16,PLUG,6)
        ring('face',c,-364.76,-364.58,.08,8.92,STEEL,32)
        ring('dimple',c,-364.83,-364.75,.08,3.5,BOSS,18)
    with part(WASHER+side,G,'estimated',26,out=-X,move=CAP+side):
        turn('seal washer',c,X,[(-354.22,13.55),(-354.22,16.89),
             (-354,17.27),(-353.18,17.27),(-353.07,16.96),(-353.07,13.55)],WASH,42)
    with part(CENTRE+side,G,'estimated',26,out=-X,move=CAP+side+'; '+WASHER+side):
        socket('10 mm hexagon recess',c-350.33*X,-X,6.5,10.,10.25,BOLT)
        ring('bolt shoulder',c,-343.83,-340.08,.1,11.98,BOLT)
        ring('bolt body',c,-340.15,-311.3,.1,5.44,STEEL,24)
        for t in np.arange(-329.,-312.,1.5):
            turn('crest',c,X,[(t,5.33),(t+.4,5.94),
                 (t+.88,5.94),(t+1.15,5.33)],BOLT,16)
    with part(SEAL+side,G,'estimated',26,out=X,move=GEAR+side):
        # Direction is shown in SM1004X, step 2a. Rubber lips, case and
        # garter spring share one orderable part. Front of truck is -X.
        turn('radial oil seal',c,X,[(-273.8,36.5),(-273.8,42.02),(-273.4,42.5),
             (-264.2,42.5),(-263.8,42.11),(-263.8,40.66),(-271.7,40.66),
             (-271.7,38.5),(-270.32,37.55),(-269,38.05),(-266.8,37.8),
             (-265.7,37.87),(-265.46,36.5),(-266.8,35.54),(-270.2,36.66),
             (-272.61,35.54),(-272.97,36.21)],RUBBER,64)
        turn('spring',c,X,[(-267.2+math.sin(t)*.76,38.47+math.cos(t)*.76)
             for t in np.linspace(0,TAU,10,endpoint=False)],STEEL,54)
        ring('face ring',c,-273.97,-273.79,39.2,40.03,BLACK,64)

def nose(c):
    # RM SLX004X §12: main journal 26.954 to 26.970, stub 30.984 to 31.000.
    # Oil grooves on the portion inside the timing tube.
    turn('journal',c,X,[(-340,6.29),(-340,13.4),(-320.92,13.4),
       (-320.76,15.17),(-319,INTAKE_R),(-301,INTAKE_R),(-300,14.6),
       (-295,14.6),(-294,INTAKE_R),(-280,INTAKE_R),(-279,14.6),
       (-274,14.6),(-273,INTAKE_R),(-230.75,INTAKE_R),(-230.34,13.45),
       (-230.34,.1),(-308,.1),(-308,6.29)],FORGE,44)
    for x in (-298.,-277.):
        ring('oil groove',c,x-1.4,x+1.4,14.5,14.73,DARK,36)
        for a in (0,90,180,270):
            n=at(a)
            sleeve('feed',c+x*X+14.71*n,n,-.2,.08,.1,1.24,LOCK,14)
    ring('dowel',c+12.56*at(108),-339.72,-333,.1,1.0,PLUG,14)


def cog(c,x0,x1,offset,bore,name,color):
    # Pair of 36-tooth spur approximations on 61.8 mm centers. The
    # shaped flanks leave lash over a complete tooth cycle.
    prof=[]
    for k in range(36):
        for f,r in ((-.5,28.65),(-.335,28.65),(-.277,29.25),
                    (-.203,31.25),(-.114,32.33),(.114,32.33),
                    (.203,31.25),(.277,29.25),(.335,28.65)):
            n=at(10*(k+offset+f))
            prof.append([c+x0*X+bore*n,c+x0*X+r*n,c+x1*X+r*n,c+x1*X+bore*n])
    loft(name,prof+[prof[0]],color,G,caps=False,sharp=31)


def driver(s,c):
    side=' '+SIDE_[s]
    with part(GEAR+side,G,'estimated',35,out=X,
              move=SCREWS+side):
        cog(c,FRONT,BACK,0.,17.4,'drive teeth',FORGE)
        for k in range(4):
            p=c+at(45+90*k)*22.38
            cut(tube('through hole',[p+(FRONT-.1)*X,p+(BACK+1)*X],3.25,STEEL,G,20))
            cut(tube('counterbore',[p-236.81*X,p-230.95*X],5.1,STEEL,G,24))
        p=c+at(90)*22.15
        cut(tube('dowel bore',[p-241*X,p-236*X],2.49,STEEL,G,20))
        ring('web',c,-237.3,-231.08,15.83,17.46,STEEL,40)
        # The mark on each bank identifies the gear pair, not crank TDC.
        for a in ((129.,141.) if s==1 else (225.,)):
            ring('dot',c+at(a)*28.02,BACK-.07,BACK+.1,.08,.687,LOCK,16)
    with part(SCREWS+side,G,'estimated',35,out=X,move=TUBE+side):
        for k in range(4):
            p=c+at(45+90*k)*22.38
            ring('shank',p,-240.18,-236.7,.1,2.95,STEEL,18)
            ring('seat',p,-236.72,-235.6,.1,4.85,PLUG,24)
            socket('5 mm socket',p-231.01*X,X,4.6,5.,4.73,BOLT)


def service_axis(c):
    return c+at(42)*22.96


def driven(s,c):
    # SM1004X, step 1. On each side the rear gear belongs to the
    # exhaust camshaft. The matching marks are on its exposed rear face.
    cog(c,-234.95,BACK,.5,13.36,'driven main gear',FORGE)
    ring('hub',c,-240.74,-234.8,13.4,16.,FORGE)
    for a in ((313.,321.) if s==1 else (45.,)):
        ring('dot',c+at(a)*26.82,BACK-.08,BACK+.11,.12,1.12,LOCK,16)
    q=service_axis(c)
    cut(tube('service access',[q-236*X,q-230*X],3.35,FORGE,G,22))
    ring('service hole lip',q,BACK-.05,BACK+.16,3.43,4.41,BODY,24)
    ring('fixed pin',c+at(54)*21.16,-235.79,-234.66,.1,1.62,BOSS,16)


def scissor(s,c):
    with part('Camshaft sub gear '+SIDE_[s],G,'estimated',35,out=-X,
              move='Camshaft, exhaust '+SIDE_[s]):
        # Spring between the main gear and sub-gear, then the wave washer
        # and the circlip toward the front. Service bolt shown as a bore.
        cog(c,-238.65,-235.92,.5,16.24,'sub gear',STEEL)
        q=service_axis(c)
        cut(tube('service hole',[q-239*X,q-235*X],3.14,STEEL,G,22))
        ring('thread',q,-238.61,-235.98,2.83,3.23,LOCK,24)
        ring('driven pin',c+at(30)*21.16,-236.47,-235.04,.1,1.62,BOSS,18)
        sector('gear spring',c,-235.79,-235.04,62.,382.,19.12,22.46,BODY,72)
        for a in (62,22):
            ring('spring end',c+at(a)*21.16,-235.77,-235.06,.1,1.22,BODY,18)
        arc=[]
        for a in np.linspace(0,360,65):
            off=.24*math.sin(4*math.radians(a))
            arc.append([c+x*X+off*X+r*at(a) for x,r in
                        [(-239.33,16.21),(-239.33,18.99),(-238.97,18.99),(-238.97,16.21)]])
        loft('wave washer',arc,BOSS,G,caps=False)
        sector('snap ring',c,-240.53,-239.69,19.,336.,16.05,17.8,LOCK,55)
        for a in (19,336):
            ring('circlip ear',c+17.96*at(a),-240.56,-239.68,.78,1.84,LOCK,16)


def saddle(s,upper):
    # Split bearing at the front of the head supports the large oil
    # seal. The parting line lies in the cam plane. Model the counterbore
    # explicitly rather than cutting portions away from the rubber seal.
    def pt(x,a,r,v=CI):
        return BK(s,x-OFF[s],CU+r*math.sin(a),v+r*math.cos(a))
    sweep=np.linspace(.004,math.pi-.004,41)*(1 if upper else -1)
    section=[(-274.74,42.74),(-274.74,44.77),(-273.5,45.38),(-262.5,45.38),
             (-262,41.),(-260,37.1),(-258.21,35.9),(-258.21,35.78),
             (-263.52,35.78),(-263.52,42.74)]
    loft('seal pocket',[[pt(x,a,r) for x,r in section] for a in sweep],ALU,G)
    section=[(-261.58,21.64),(-261.58,35.7),(-260,35.48),
             (-258.2,33.2),(-258.2,22.13),(-257.97,20.22),(-259.87,20.22),(-261.1,21.64)]
    loft('shoulder',[[pt(x,a,r) for x,r in section] for a in sweep],ALU,G)
    if not upper:
        # Front cast wall of the head ends at -250.02. Provide the
        # 40 mm journal bore and exhaust plug seat before fitting.
        from lc_engine import bank
        cut(bank('front register',s,[(x-OFF[s],[(349.49,-82),(363,-82),
                     (363,82),(349.49,82)]) for x in (-258.16,-249.9)],ALU))
        for v,r in ((CI,20.3),(CE,14.11)):
            q=BK(s,0,CU,v)*[0,1,1]
            cut(tube('bore',[q-258.11*X,q-243*X],r,ALU,G,48))
        for v,r in ((CI,20.3),(CE,14.11)):
            loft('lower front bearing',[[pt(x,a,j,v) for x,j in
                [(-250.4,r),(-250.4,r+4.85),(-243.42,r+4.85),(-243.42,r)]]
                for a in sweep],ALU,G)
    else:
        for v,r in ((CI,20.39),(CE,14.14)):
            ledge=1.88 if v==CE else 4.53
            loft('upper front bearing',[[pt(x,a,j,v) for x,j in
                [(-258.12,r),(-258.12,r+ledge),(-253.79,r+ledge),(-253.79,r)]]
                for a in sweep],ALU,G)


def housing_plug(s,c):
    with part(END+' '+SIDE_[s],G,'estimated',32,out=-X,move='Camshaft bearing caps '+SIDE_[s]):
        turn('housing plug',c,X,[(-263.62,1),(-263.62,12.1),(-263.25,14.9),
             (-259.1,15.4),(-258.25,15.4),(-258.25,13.69),(-254.8,13.69),
             (-254.4,13.5),(-254.4,1)],ALU,30)
        ring('land',c,-263.9,-263.54,.11,6.4,BOSS,20)
