"""Secondary air injection on the 2006 U.S. 2UZ-FE.

Toyota RM0010U, air pump component plates and removal/installation,
NCF275U pp. 70 to 73, EM0011U EC 4 to 7 and the IH8MUD UZJ100 valley photos
in the model notes. Dimensions, fittings hidden by the castings and
tube bends are estimates. X points aft and Y points to vehicle left.
"""
import math
from contextlib import contextmanager

import numpy as np

from lc_lib import REG, bolt, box, curve, lathe_v, loft, mesh, part, pipe, tube
from lc_mat import ALLOY, BLACK, BRASS, DARK, RUBBER, STEEL, mat
from lc_engine import ALU, BK, BOLT, CAST, COPPER, CYL, HOSE, SIDE_

ASM = 'Air injection'
G = 'Engine'
TAU = math.tau
X, Y, Z = np.eye(3)
P = lambda *x: np.array(x, float)
U = lambda v: np.array(v, float) / np.linalg.norm(v)
CAP = mat('Air cleaner cap resin', (35, 35, 37), 0, .43)
PAPER = mat('Air pump inlet foam', (107, 97, 76), 0, .96)
SHELL = mat('Air pump steel shell', (115, 118, 122), .68, .37)
SEAL = mat('Air tube gasket coating', (167, 106, 76), .6, .4)
CLAMP = mat('Zinc spring band', (155, 155, 149), .67, .33)
HOUSING = mat('A55 connector resin', (160, 158, 143), 0, .55)
IRON = mat('Air injection solenoid', (65, 68, 70), .42, .52)

# The pump outlet is tangent to the impeller. The solenoid and the two
# rear diaphragm cans are transverse. No. 2 hose goes UNDER the water
# tube into a separate air gallery on the same casting.
PMP = P(-159, 1, 810)
EV = P(-38, 4, 906)
SW = {s:P(283, s*52, 898) for s in (1,-1)}
AIV = {s:P(-130+s*22, -192, 1058) for s in (1,-1)}
DRV = P(455, 737, 1031)
RAIL = {s:[BK(s, CYL[0]-26, 334, 116), BK(s, CYL[3]+44, 334, 116)] for s in (1,-1)}
E1 = {s:RAIL[s][1]+[30,0,2] for s in (1,-1)}
AIR_IN = P(160,-51,884)
ASV_IN = {s:P(255,s*52,898) for s in (1,-1)}
ASV_OUT = {s:P(283,s*81,898) for s in (1,-1)}
VAC_END = {s:SW[s]+[6,-s*29,39] for s in (1,-1)}
NODES = dict(aip=(-2,-45,925), aiv=(-41,75,911), aps=(-32,61,942),
             as1=(-108,-192,1030), as2=(-152,-192,1030),
             aidj=(362,710,1047), aid=(383,720,1006), aid6=(383,720,1045))
GUIDES = {
    ('EL','aidj'):[(382,707,1075),(365,710,1060)],
    ('aidj','aid'):[(365,712,1028),(366,716,1011),(374,720,1006)],
    ('aidj','aid6'):[(371,715,1045)],
    ('VC','Vsplit'):[(197,5,956),(133,45,955)],
    ('Vsplit','aps'):[(-12,68,957),(-28,68,953)],
    ('Vsplit','Vctrl'):[(23,61,950)],
    ('Vctrl','aiv'):[(-10,85,918),(-31,88,915),(-41,86,911)],
    ('Vctrl','aip'):[(21,47,929),(21,15,929),(21,-34,929),(14,-45,925)],
}
# Guide points double as flow paths for the service view.
SHORT = [P(-111,31,906),P(-90,31,906),P(-70,31,906)]
LONG = [P(-5.2,-21.6,906),P(12,-34.5,905),P(26,-45,901),
        P(43,-51,898),P(124,-51,887),P(156,-51,884),P(179,-51,884)]
EXHAUST = {
    s:[ASV_OUT[s]+s*Y*7, P(283,119*s,898), P(287,167*s,889),
       P(285,223*s,880),P(276,273*s,861), P(253,309*s,828),
       E1[s]+[28,0,2],E1[s]+[7,0,0]]
    for s in (1,-1)
}
SUPPLY = P(-246,-63,1105)
LINES = {
    'Air injection vacuum hose L': (2.6, [AIV[1]+[0,-4,22],P(-86,-184,1097),
        P(-44,-185,1093),P(46,-182,1093),P(112,-182,1089),P(133,-177,1072),
        P(157,-164,1035),P(189,-130,991),P(217,-117,977),P(241,-83,961),
        P(272,-42,956),P(289,5,955),P(289,23,948),VAC_END[1]]),
    'Air injection vacuum hose R': (2.6, [AIV[-1]+[0,-4,22],P(-130,-198,1094),
        P(-59,-194,1094),P(55,-194,1094),P(118,-190,1093),P(137,-184,1076),
        P(179,-175,1030),P(202,-158,995),P(229,-128,976),P(253,-102,965),
        P(281,-67,952),P(289,-30,952),P(289,-23,948),VAC_END[-1]]),
    'Air injection vacuum hose, supply': (2.6, [AIV[-1]+[0,4,22],
        P(-176,-173,1098),P(-200,-135,1107),P(-224,-90,1117),P(-244,-72,1114),SUPPLY]),
}


@contextmanager
def _existing(name,*args,**kwargs):
    """Add features without replacing the metadata of the owning component."""
    saved={k:REG[k] for k in (name,name+' L',name+' R') if k in REG}
    try:
        with part(name,*args,**kwargs):
            yield
    finally:
        REG.update(saved)


def _body(name, c, size, material, bevel=1):
    d = P(*size)*.5
    return box(name, c-d, c+d, material, G, bevel, seg=2)


def _spin(name, p, d, profile, material, n=20):
    """Profile points are (distance along the axis, radius)."""
    d=U(d)
    v=U(np.cross(Y if abs(d[2])>.9 else Z,d))
    w=np.cross(d,v)
    radial=np.array([math.cos(a)*v+math.sin(a)*w
                     for a in np.linspace(0,TAU,n,endpoint=False)])
    return loft(name,[p+d*x+r*radial for x,r in profile], material,G,
                caps=profile[0]!=profile[-1], sharp=36)


def _band(name, p, d, r, width, material, thick=1, n=20):
    return _spin(name,p,d,[(0,r),(0,r+thick),(width,r+thick),(width,r),(0,r)],
                 material,n)


def _head(p, size, axis, sign, nut=False):
    if nut:
        d=np.eye(3)['xyz'.index(axis)]*sign
        _spin('nut washer',p,d,[(0,.1),(0,size*1.27),(1.3,size*1.27),(1.3,.1)],BOLT,18)
        _spin('flange nut',p,d,[(1.3,.1),(1.3,size*1.07),(6,size*1.07),
                                 (7,size*.93),(7,.1)],BOLT,6)
        _spin('stud end',p,d,[(6,.1),(6,size*.5),(10,size*.5),(11,size*.42),(11,.1)],STEEL,14)
    else:
        bolt(p,size,axis,sign,G,BOLT)


def _plug(p, direction, count, color):
    """Plug with an unlocking tang, keyed nose and individual cable seals."""
    d=U(direction)
    side=U(np.cross(X,d)) if abs(d[2])>.9 else U(np.cross(Z,d))
    up=np.cross(d,side)
    rows=2 if count>3 else 1
    wide=8+(count//rows)*4
    def rect(name,start,length,w,h,z,material,b=1):
        size=abs(d)*length+abs(side)*w+abs(up)*h
        _body(name,p+d*(start+length*.5)+up*z,size,material,b)
    rect('connector body',-20,18,wide,13,0,color,1.7)
    rect('plug shoulder',-17,3,wide+2,15,0,color)
    rect('release latch',-15,12,6,2.6,7,color,.65)
    rect('key',-6,2,7,2,8.5,color,.55)
    for i in range(count):
        nose=p+side*((i%(count//rows)-(count//rows-1)*.5)*4.5)+up*(i//(count//rows)*4-(rows-1)*2)
        _spin('seal',nose,d,[(-2.4,.1),(-2.4,1.9),(-.1,1.9),(0,.1)],DARK,10)


def _spring_band(p, d, r):
    d=U(d)
    up=U(Z-np.dot(Z,d)*d)
    v=np.cross(up,d)
    _band('hose clip',p-3.1*d,d,r+.05,6.2,CLAMP,.8,24)
    for sign in (-1,1):
        q=p+up*(r+.3)+sign*1.4*v
        tube('pinch tab',[q,q+up*3,q+up*5+sign*1.4*v],1.25,CLAMP,G,6,
             squash=(1.5,.65),up=tuple(v))


def _hose(name,path):
    with part(name,ASM,'estimated',48,'2 spring clips','',(0,0,1),'Intake manifold'):
        q=np.array(curve(path,5))
        # A hollow sleeve leaves a visible bore and accepts the spigots.
        n=22
        angles=np.linspace(0,TAU,n,endpoint=False)
        rings=[]
        for pt,tan in zip(q,np.gradient(q,axis=0)):
            u=U(tan)
            v=U(np.cross(u,Z))
            e=np.cross(v,u)
            radius=np.array([math.cos(a)*v+math.sin(a)*e for a in angles])
            rings.append((pt+radius*13.3,pt+radius*11.45))
        points=[p for p,_ in rings]+[p for _,p in rings[::-1]]
        loops=len(points)
        faces=[]
        for j in range(loops):
            for i in range(n):
                k=(j+1)%loops
                t=(i+1)%n
                faces.append((j*n+i,k*n+i,k*n+t,j*n+t))
        mesh('reinforced rubber',np.vstack(points),faces,HOSE,G,recalc=True)
        for p,q in ((path[0],path[1]),(path[-1],path[-2])):
            d=U(q-p)
            _band('hose lip',p,d,13.26,2.4,HOSE,.5)
            _spring_band(p+d*8,d,13.3)


# Three isolated pump feet. Two body studs and two bolt holes in the
# carrier are a separate four-point mounting (RM air pump plate 3).
FEET = [P(-203,-27,886), P(-205,26,886), P(-113,-22,886)]
MOUNTS = [P(-194,-48,873),P(-130,63,873),P(-79,-54,873),P(-9,81,873)]


def bracket():
    with part('Air pump bracket',ASM,'traced',45,'2 nuts and 2 bolts','16',
              (0,0,1),'Intake manifold'):
        c=PMP+76*Z
        _band('drawn rim',c-4*Z,Z,38.1,4,IRON,5.4,36)
        for foot in FEET:
            v=U((foot-c)*[1,1,0])
            _band('isolator seat',foot-Z*4,Z,6,4,IRON,4)
            tube('isolator ear',[c+v*40-2*Z,foot-2*Z-v*5],8.3,IRON,G,8,
                 squash=(1,.24))
        # The pressing sweeps under the solenoid with folded side ribs.
        for side in (-1,1):
            y=side*36
            tube('pressing rail',[(-126,y,884),(-99,y,880),(-72,y,878),(-33,y,878)],
                 9,IRON,G,8,squash=(1,.22))
            tube('hem',[(-120,y-7*side,884),(-100,y-7*side,881),
                        (-72,y-7*side,880),(-36,y-7*side,880)],2,IRON,G,8,squash=(.65,1.5))
        _body('saddle',P(-52,6,878),(62,72,4),IRON,1.3)
        for x,y in [(-59,4),(-21,4)]:
            _spin('raised pad',P(x,y,878),Z,[(0,.1),(0,10),(5,8),(5,.1)],IRON,14)
        for i,p in enumerate(MOUNTS):
            q=P(p[0],math.copysign(37,p[1]),884 if i<2 else 878)
            if i==0:q=P(-182,-38,884)
            if i==1:q=P(-130,34,884)
            if i==3:q=P(-34,36,878)
            tube('formed outrigger',[q,(q+p)/2+Z*2,p-Z*2],10,IRON,G,8,squash=(1,.2))
            _band('ear',p-Z*4,Z,4,4,IRON,8)
            _head(p,8,'z',1,nut=i in (0,3))


def pump_body():
    c=PMP
    with part('Air injection pump',ASM,'traced',45,'3 rubber mounts on pump bracket',
              '',(0,0,1),'Intake manifold; Air injection hose No.2'):
        lathe_v('motor cup',c,[(.12,0),(18,0),(29,5),(34,14),(36,34),
             (36,71),(38,74),(38,81),(42,83),(42,87),(36,87),
             (33,81),(33,34),(31,14),(26,8),(17,3),(.12,3)],
             SHELL,G,36)
        lathe_v('scroll',c,[(35,83),(43,83),(48,88),(48,103),(46,106),
             (46,109),(42,109),(42,105),(44,102),(44,90),(35,87),(35,83)],
             ALU,G,40)
        _band('housing seam',c+98*Z,Z,47.7,2,ALU,1.9,36)
        for p in FEET:
            _spin('rubber isolator',p,Z,[(-12,3.5),(-12,8),(-5,8),(-4,5.8),(0,5.8),
                   (1,8),(8,8),(8,3.5),(-12,3.5)],RUBBER,16)
            _band('distance collar',p-12*Z,Z,2.8,21,BOLT,.65,14)
            _head(p+9*Z,6,'z',1)
            q=U((c-p)*[1,1,0])
            tube('mount lug',[p+Z*5+q*6,p+Z*11+q*13],6.5,ALU,G,8,squash=(1,.57))
        # Ribbed domed cover, inlet spigot and scroll outlet.
        lathe_v('filter cover',c,[(.12,151),(9,151),(26,149),(43,146),(47,141),
             (49,130),(49,109),(47,106),(42,106),(42,108),(45,111),
             (45,131),(42,141),(29,145),(8,147),(.12,147)],CAP,G,44)
        for a in np.linspace(0,TAU,16,endpoint=False):
            n=P(math.cos(a),math.sin(a),0)
            path=[c+n*r+Z*z for r,z in [(8,151),(26,149),(43,146),
                    (47,141),(49,131),(49,114)]]
            tube('radial rib',path,1.48,BLACK,G,6)
        for r,z in [(8,151),(23,149.6),(42,146.3)]:
            _band('ring rib',c+Z*(z-.8),Z,r,2.1,BLACK,1.9,36)
        _head(c+151*Z,5,'z',1)
        intake=c+[5,-29,126]
        _spin('inlet neck',intake,X,[(34,10),(34,14),(50,14),(53,13),(53,10),(34,10)],CAP,22)
        _spin('inlet screen',intake,X,[(40,.1),(40,10),(41,10),(41,.1)],DARK)
        _spin('discharge neck',P(-123,31,906),X,
              [(0,9),(0,15),(7,14),(10,11),(21,11),(21,9),(0,9)],ALU,24)
        # Captive A55 lead and retainer. The main loom lands at the
        # opposite half of the connector.
        lead=[P(-166,36,872),P(-161,54,884),P(-126,58,888),P(-102,54,910),
              P(-96,47,937),P(-90,18,947),P(-84,-28,946),
              P(-57,-47,934),P(-22,-45,925)]
        pipe('pump lead',lead,4.2,DARK,G,10,step=5)
        for a,b in zip(lead[2:-1],lead[3:]):
            d=U(b-a)
            for r in np.arange(3,np.linalg.norm(b-a)-2,4.5):
                _band('loom corrugation',a+d*r,d,3.5,1.35,BLACK,1.15,10)
        _plug(P(*NODES['aip']),X,2,HOUSING)
    with part('Air pump motor and impeller',ASM,'estimated',50,
              'inside pump assembly','',(0,0,1),'Air injection pump'):
        lathe_v('rotor',c,[(.1,8),(5,8),(5,15),(24,19),(26,22),
             (26,64),(23,68),(6,70),(6,88),(.1,88)],SHELL,G,28)
        lathe_v('shaft',c,[(.1,8),(4,8),(4,104),(.1,104)],STEEL,G,18)
        for a in np.linspace(0,TAU,12,endpoint=False):
            n=P(math.cos(a),math.sin(a),0)
            tube('winding',[c+13*n+16*Z,c+26*n+21*Z,c+26*n+64*Z,c+13*n+69*Z],
                 2.8,COPPER,G,8)
        lathe_v('impeller backplate',c,[(4,88),(39,88),(39,90),(4,90),(4,88)],
                IRON,G,32)
        for a in np.linspace(0,TAU,20,endpoint=False):
            def blade(r,h):
                ang=a+.39*(r-10)/29
                return c+P(r*math.cos(ang),r*math.sin(ang),h)
            loft('back-swept vane',[[p+[0,0,0],p+[0,0,h],p+d+[0,0,h],p+d]
                 for r,h in ((10,12),(21,10),(31,9),(38,8))
                 for p in [blade(r,90)] for d in [P(-math.sin(a),math.cos(a),0)*1.55]],
                 IRON,G)
        lathe_v('filter',c,[(17,108),(39,108),(39,135),(33,140),(17,140),(17,108)],
                PAPER,G,36)


def electric():
    with part('Air injection control valve, electric',ASM,'traced',45,
              '2 valve bolts to air pump bracket','16',(0,0,1),'Intake manifold'):
        _body('valve casting',EV,(45,44,39),ALU,6.5)
        _spin('barrel',EV,Y,[(-32,.1),(-32,18),(-29,22),(-5,24),(15,23),
                              (21,22),(21,.1)],ALU,26)
        _spin('electric actuator',EV,Y,[(15,.1),(15,24),(20,25),(21,22),
              (39,22),(42,20),(42,.1)],SHELL,28)
        _spin('terminal cap',EV,Y,[(41,.1),(41,21),(44,21),(47,18),(47,.1)],CAP,28)
        for k in (23,38):
            _band('rolled lip',EV+k*Y,Y,21.7,2,ALU,1.5,26)
        _plug(P(*NODES['aiv']),Y,2,DARK)
        _body('terminal throat',EV+[-2,49,5],(16,13,15),CAP,2)
        for x in (-59,-21):
            _spin('mounting foot',P(x,4,883),Z,[(0,.1),(0,8),(6,8),(6,.1)],ALU,15)
            _head(P(x,4,889),8,'z',1)
        _spin('port A',P(-57,31,906),-X,[(0,9),(0,14),(7,13),(11,11),(24,11),(24,9),(0,9)],ALU)
        _spin('port B',P(-34,0,906),P(20,-15,0),
              [(0,9),(0,13),(29,13),(34,11),(54,11),(54,9),(0,9)],ALU)
        _body('sensor seat',P(-39,27,928),(45,7,14),ALU,2)
        _band('pressure tap',P(-56,8,918),-X,1.4,10,ALU,1.3,12)
    with part('Air pressure sensor (air injection)',ASM,'traced',48,
              '2 bolts to electric valve','5.0',(0,1,0),'Intake manifold'):
        _body('sensor pad',P(-39,33,929),(53,6,13),DARK,2)
        _body('A54',P(-33,36,938),(28,12,17),BLACK,3)
        for x in (-58,-20):
            _head(P(x,36,929),5,'y',1)
        _plug(P(*NODES['aps']),Y,3,CAP)
        _band('sensor port',P(-45,41,941),Y,1.4,8,BLACK,1.3,12)
    with part('Air pressure sensor hose',ASM,'traced',42,'pressure pickoff to A54 sensor',
              '',(0,1,0),'Intake manifold'):
        pipe('sensor hose',[(-45,48,941),(-45,59,941),(-55,62,935),
             (-65,54,928),(-68,28,925),(-70,11,921),(-65,8,918)],3.35,HOSE,G,12,step=3)
    _hose('Air injection hose No.1',SHORT)
    _hose('Air injection hose No.2',LONG)


def gallery():
    # The cast rear water joint supports a separate, dry air gallery.
    # The large hose under the coolant passage supplies both seats.
    with _existing('Water bypass joint, rear','Cooling','traced',45,
              '4 nuts','18',(1,0,.3)):
        tube('cast air passage',[(237,-56,898),(237,56,898)],12.8,ALU,'Cooling',20)
        _spin('air inlet pipe',AIR_IN,X,[(0,8.7),(0,10.5),(2,11.3),
              (5,11.3),(8,10.4),(56,10.4),(56,8.7),(0,8.7)],STEEL,22)
        pipe('cast elbow',[(202,-51,884),(216,-51,884),(230,-51,889),(237,-51,898)],
             12.6,ALU,'Cooling',18,step=5)
        for s in (1,-1):
            origin=ASV_IN[s]
            _body('casting web',origin+[-19,0,13],(17,14,20),ALU,4)
            _spin('air port',origin,-X,[(6,9),(6,13),(20,14),(20,9),(6,9)],ALU,20)
            _flange(origin,-X,Z,7,ALU)


def _flange(center, axis, along, thickness, material, gasket=False, manifold=False):
    """Two-ear flange about the port, with press tabs on valve gaskets."""
    d=U(axis)
    v=U(along)
    w=np.cross(d,v)
    p=center+d*thickness
    radius=9.5 if gasket else 9.2
    ring=np.linspace(0,TAU,30,endpoint=False)
    inner=np.array([radius*(math.sin(a)*v+math.cos(a)*w) for a in ring])
    outer=np.array([26.5*math.sin(a)*v+14.6*math.cos(a)*w for a in ring])
    loft('air gasket' if gasket else 'port flange',
         [center+inner,center+outer,p+outer,p+inner,center+inner],material,G,caps=False)
    for s in (1,-1):
        q=center+v*s*19.5
        _band('fastener boss',q,d,3.3,thickness,material,3.7,16)
        if gasket and not manifold:
            a=q+w*11.1
            tube('folded keeper',[a-w*1.7+d*.55,a+d*.55,a+w*1.2+d*(thickness+2.6)],
                 .85,material,G,6,squash=(1.8,.45),up=tuple(v))


def _gaskets(s):
    with part('Air tube gaskets '+SIDE_[s],ASM,'traced',48,
              '3 new seals per bank','',(0,s,.3),
              'Air injection pipe '+SIDE_[s]+'; Air switching valve '+SIDE_[s]):
        _flange(ASV_IN[s],X,Z,1.2,SEAL,True)
        _flange(ASV_OUT[s],s*Y,Z,1.2,SEAL,True)
        _flange(E1[s],X,Z,1.2,SEAL,True,True)


def _valve(s):
    side=SIDE_[s]
    c=SW[s]
    with part('Air switching valve '+side,ASM,'traced',48,
              '2 bolts and a new gasket at rear water joint','10',
              (1,s*.2,0),'Air injection pipe '+side):
        _spin('valve body',c,s*Y,[(-26,.1),(-26,21),(-24,25),(-20,26),
              (5,26),(13,24),(16,18),(16,.1)],ALU,30)
        _spin('diaphragm dome',c,-s*Y,[(24,.1),(24,26),(26,26),
              (27,27),(30,27),(31,25),(41,23),(46,18),(47,.1)],SHELL,32)
        _band('crimp',c-s*Y*26,-s*Y,26.8,4,CLAMP,1.4,30)
        _band('outlet',c+s*Y*12,s*Y,9,14,ALU,4.2)
        _flange(ASV_OUT[s],-s*Y,Z,6.2,ALU)
        _flange(ASV_IN[s]+1.2*X,X,Z,6.4,ALU)
        for j in (-1,1):
            _body('through boss',c+[-7,0,j*19.5],(31,14,14),ALU,5)
            _head(c+[8.5,0,19.5*j],6,'x',1)
        for j in (-1,1):
            _body('cast land',c+[14,-s*5,j*6],(21,15,16),ALU,4)
            _head(c+[22,-s*5,j*6],4,'x',1)
        p=VAC_END[s]
        pipe('vacuum nipple',[p+[-6,3*s,-17],p+[-3,0,-13],p],2.8,BRASS,G,12,step=3)
        _band('beaded end',p-4*Z,Z,2.7,1.8,BRASS,.6,12)


def _pipe(s):
    side=SIDE_[s]
    with part('Air injection pipe '+side,ASM,'traced',55,
              '2 bolts at valve, 2 nuts at manifold','10',(1,s*.35,.2)):
        q=EXHAUST[s]
        pipe('formed tube',q,9.2,STEEL,G,18,step=9)
        for origin,axis,ax,sg,nut in [(ASV_OUT[s],s*Y,'y',s,False),(E1[s],X,'x',1,True)]:
            p=origin+axis*1.2
            _flange(p,axis,Z,6,STEEL)
            _band('tube weld',p+axis*6,axis,9,3,STEEL,2)
            for j in (-1,1):
                _head(p+6*axis+j*19.5*Z,6,ax,sg,nut)
        _gaskets(s)
    # Cast air rail feeds four head ports on each bank.
    with part('Air injection rail on exhaust manifold '+side,'Exhaust',
              'traced',40,'part of the exhaust manifold','',
              (0,s,.2),'Exhaust manifold '+side):
        a,b=RAIL[s]
        axis=[BK(s,x,346,121) for x in (CYL[0]-25,CYL[1],CYL[2],CYL[3],CYL[3]+22)]
        pipe('cast rail',axis+[b],7.82,CAST,G,18,step=6)
        # Four drilled unions beside the studs in 17198/17173.
        from lc_exh_joint import barrel
        for i,x in enumerate(CYL):
            x=x+(-19 if i<2 else 19)
            q=BK(s,x,317.5,107.9)
            barrel('rail foot',[q,BK(s,x,317.5,115),BK(s,x,322,120),
                   BK(s,x,331,121),BK(s,x,345,121)],6.52,CAST,4.76)
        _spin('manifold stub',b,X,[(0,.1),(0,12),(4,12),(6,9.8),
              (23,9.8),(24,11),(26,11),(26,.1)],CAST,18)
        _flange(E1[s]-.21*X,-X,Z,6,CAST)


def _vsv(s):
    c=AIV[s]
    side=SIDE_[s]
    with part('Air injection vacuum valve (VSV) '+side,ASM,'traced',50,
              'part of valve set. 2 bolts for both VSVs','7.5',
              (0,-1,.5),'V-bank cover'):
        _body('VSV solenoid',c,(25,24,22),CAP,3)
        _body('wire bail',c+[0,0,6],(27,25,5),SHELL,1)
        _spin('port block',c,Z,[(7,.1),(7,10),(8,12),(14,12),(16,10),(16,.1)],DARK,18)
        for h in (-4,4):
            _band('vacuum port',c+h*Y+14*Z,Z,1.8,10,BLACK,1,12)
        _plug(c-28*Z,-Z,2,BLACK)
        _body('retainer',c+[0,14,-1],(38,3,25),STEEL,1.4)
        _body('mount tab',c+[0,21,-5],(20,18,3),STEEL,.8)
        _head(c+[0,23,-3.5],6,'z',1)


def _driver():
    with part('Air injection control driver','Engine electrical','estimated',65,
              '2 apron bracket bolts','19.5',(0,-1,1)):
        c=DRV
        # RM0000018C2000X, RM0000017XF001X. Single-row A53 on top,
        # two large contacts in A52 below. EM0011U ECS 4 shows that
        # EG1-7 changes W to L on the live 50 A feed to A52-1.
        _body('cast heat sink',c+[0,-17,0],(75,23,74),ALLOY,2)
        _body('resin back',c+[1,-5,0],(76,5,73),CAP,1.5)
        for x in (-31,-25,21,27):
            _body('longitudinal rib',c+[x,-29,0],(3,3,73),ALU,.9)
        from lc_engine_plugs import connector
        loom='Engine room No.2 wire, left'
        connector('A53',loom,c+[-45,-17,14],-Z,-Y,P(*NODES['aid6']),35,15,
                  {1:'W-B',2:'W',3:'R',4:'L',5:'B-Y',6:'B-L'},11)
        connector('A52',loom,c+[-45,-17,-25],-Z,-Y,P(*NODES['aid']),23,18,
                  {1:'L',2:'R'},11,1.8)
        _body('apron support',c+[0,0,6],(67,4,78),STEEL,2)
        _body('top flange',c+[0,-4,43],(76,18,4),STEEL,1)
        for x in (-26,26):
            _head(c+[x,-5,45],8,'z',1)


def supports():
    with _existing('Cylinder block','Engine','traced',40,'','',(0,0,-1)):
        for i,p in enumerate(MOUNTS):
            # Follow the slopes of the valley casting. These four pads
            # remain on the engine when the bracket is lifted off.
            q=p-Z*4
            h=q[2]-(768+abs(q[1])*113/118)
            _spin('valley boss',q,-Z,[(0,4),(0,9),(4,9),(h-4,12),
                  (h+12,12),(h+12,4),(0,4)],CAST,18)
            if i in (0,3):
                _spin('carrier stud',q,Z,[(0,.1),(0,3.9),(12,3.9),(12,.1)],BOLT,14)
    with _existing('Intake manifold','Intake','traced',40,'6 bolts, 4 nuts',
                   '18',(0,0,1),'V-bank cover; Throttle body; Intake air connector'):
        for s,c in AIV.items():
            q=c+[0,23,-6.5]
            _spin('VSV mounting boss',q,-Z,[(0,3),(0,8),(15,9),(15,3),(0,3)],CAP,16)
            a=P(-108 if s>0 else -161,-127,1054)
            tube('molded support',[a,(a+q)/2-Z*7,q-Z*8],7.3,CAP,G,10)
    with _existing('Throttle body','Intake','estimated',35,out=(-1,0,0),
                   move='Intake air connector; Throttle body water hose, joint; Throttle body water hose, pipe'):
        pipe('VSV feed nipple',[P(-245,-41,1091),P(-246,-55,1099),SUPPLY],3.3,ALU,G,12,step=3)


def build():
    supports()
    bracket()
    pump_body()
    electric()
    gallery()
    for s in (1,-1):
        _valve(s)
        _pipe(s)
        _vsv(s)
    _driver()
