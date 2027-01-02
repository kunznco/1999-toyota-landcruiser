"""Frame, suspension, drivetrain, exhaust, fuel and brakes. The frame is traced from Toyota BRM080E pages DI-14 to DI-17,
which are drawn to one scale (2.171 mm per pixel of the sheet) and calibrated on the published dimensions."""
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe, pocket, cut
from lc_mat import BRASS as BRASS_
import lc_points as M
import lc_mounts
import lc_lateral
XF, ZF, FRAME = M.XF, M.ZF, M.FRAME; TAU = 2*math.pi; K = 2.171
fx = lambda p: XF+(p-1260)*K; hy = lambda p: (495-p)*K; hz = lambda p: ZF+(1505-p)*K
G = 'Frame'
RP = np.array([(149,282,314),(360,285,315),(540,287,318),(590,287,317),(690,271,303),(900,235,266),(1000,214,248),(1095,193,234),(1255,193,231),(1388,193,228),(1560,195,227),(1660,204,227),(1870,205,240),(2282,205,236)], float)
RS_ = np.array([(149,1318,1370),(235,1317,1370),(400,1309,1370),(480,1309,1370),(545,1322,1388),(690,1356,1427),(755,1375,1451),(1000,1376,1451),(1388,1376,1451),(1440,1374,1450),(1510,1362,1446),(1640,1328,1402),(1715,1304,1372),(1750,1300,1366),(1860,1308,1370),(1925,1318,1377),(2040,1338,1395),(2282,1341,1395)], float)
def sect(p): return tuple(np.interp(p, RP[:, 0], RP[:, i]) for i in (1, 2))+tuple(np.interp(p, RS_[:, 0], RS_[:, i]) for i in (1, 2))
def rrect(a0, a1, b0, b1, r=9, n=3):
    P = []
    for cx, cy, t0 in ((a1-r,b1-r,0),(a0+r,b1-r,math.pi/2),(a0+r,b0+r,math.pi),(a1-r,b0+r,1.5*math.pi)):
        for k in range(n+1): t = t0+k*math.pi/2/n; P.append((cx+r*math.cos(t), cy+r*math.sin(t)))
    return P
def cross(name, st, mat=BLACK, n=25, r=10):
    """lateral member: st = (half y, x0, x1, z0, z1) from the centre outward, in mm"""
    st = np.array(st, float); ys = np.r_[-st[::-1, 0], st[1:, 0]] if st[0, 0] == 0 else st[:, 0]; Y = np.linspace(-st[-1, 0], st[-1, 0], n*2+1); R = []
    f = pchip(st[:, 0], st[:, 1:])
    for y in Y: x0, x1, z0, z1 = f(np.array([abs(y)]))[0]; R.append([(a, y, b) for a, b in rrect(x0, x1, z0, z1, min(r, (x1-x0)*.4, (z1-z0)*.4))])
    loft(name, R, mat, G)
def plate(name, px, y0, y1, mirror=True, mat=BLACK, bevel=3): return prism(name, np.array([(fx(a), hz(b)) for a, b in px]), y0, y1, mat, G, bevel, mirror)
def frame():
    import lc_ride, lc_lower_arm
    import lc_trans_mount as tm
    import lc_impact
    F_ = FRAME
    P = np.unique(np.r_[np.linspace(149, 2282, 90), RP[:, 0], RS_[:, 0]])
    with part('Frame side rail', 'Frame', 'traced', 10, out=(0, 0, -1)):
        R = []
        for p in P: o, i, t, b = sect(p); R.append([(fx(p), y, z) for y, z in rrect(hy(i), hy(o), hz(b), hz(t), 8)])
        rails=loft('rail', R, BLACK, G, mirror=True)
        lc_mounts.land(rails)
        import lc_height_plugs
        lc_height_plugs.rail_eyes(rails)
        # standard holes, traced from both sheets
        def hole(p, q, top): 
            o, i, t, b = sect(p); z = hz(t)+.6 if top else hz(b)-.6; prism('hole', np.array([(fx(p)+8*math.cos(t_), hy(q)+8*math.sin(t_)) for t_ in np.linspace(0, TAU, 14, endpoint=False)]), z-.5, z+.5, DARK, G, 0, True, lambda a, c, d: np.stack([a, c, d], -1))
        for p, q in ((165,298),(355,300),(370,300),(498,300),(608,302),(640,297),(656,297),(690,292),(993,231),(1006,230),(1052,224),(1086,213),(1103,213),(1137,213),(1210,213),(1308,213),(1342,213),(1388,213),(1408,215),(1425,215),(1575,214),(1840,220),(2012,217),(2119,220)): hole(p, q, True)
        for p, q in ((165,296),(202,296),(231,296),(320,297),(743,275),(796,265),(875,250),(1003,225),(1033,220),(1054,220),(1214,209),(1337,214),(1759,216),(1818,216),(2117,220),(2152,220),(2230,220),(2258,221)): hole(p, q, False)
        lc_impact.front_ends()
        plate('rear end', [(2270,1341),(2292,1341),(2297,1350),(2297,1395),(2270,1395)], hy(236), hy(205))
        tm.frame_bores()
    y9 = lambda p: hy(sect(p)[1])
    X = [('Front crossmember', [(0,fx(200),fx(222),hz(1366),hz(1335)),(250,fx(199),fx(222),hz(1366),hz(1335)),(y9(205),fx(194),fx(222),hz(1366),hz(1330))]),
         ('Engine crossmember', [(0,fx(411),fx(444),hz(1436),hz(1392)),(120,fx(418),fx(448),hz(1438),hz(1388)),(230,fx(420),fx(452),hz(1441),hz(1378)),(318,fx(420),fx(464),hz(1441),hz(1362)),(345,fx(419),fx(464),hz(1441),hz(1354)),(y9(410),fx(419),fx(464),hz(1441),hz(1330))]),
         ('Front suspension crossmember', [(0,fx(568),fx(594),hz(1474),hz(1446)),(208,fx(568),fx(594),hz(1474),hz(1444)),(222,147.6,202,356,416),(231,147.2,183,365,414),(241,146.1,153.1,371,411),(303,146.1,153.1,374,413)]),
         ('Transmission crossmember', [(0,fx(910),fx(975),hz(1469),hz(1440)),(330,fx(910),fx(975),hz(1469),hz(1440)),(385,fx(901),fx(986),hz(1469),hz(1432)),(y9(945),fx(901),fx(986),hz(1464),hz(1410))]),
         ('Center crossmember', [(0,fx(1155),fx(1184),hz(1446),hz(1414)),(240,fx(1150),fx(1184),hz(1446),hz(1414)),(330,fx(1118),fx(1180),hz(1444),hz(1388)),(y9(1140),fx(1099),fx(1179),hz(1448),hz(1378))]),
         ('Upper link crossmember', [(0,fx(1655),fx(1696),hz(1392),hz(1338)),(330,fx(1651),fx(1696),hz(1392),hz(1335)),(y9(1670),fx(1644),fx(1700),hz(1398),hz(1322))]),
         ('Spring crossmember', [(0,fx(1877),fx(1917),hz(1372),hz(1318)),(300,fx(1875),fx(1917),hz(1372),hz(1316)),(520,fx(1870),fx(1918),hz(1373),hz(1312)),(y9(1890),fx(1870),fx(1925),hz(1374),hz(1312))]),
         ('Spare tire crossmember', [(0,fx(2064),fx(2110),hz(1388),hz(1345)),(130,fx(2060),fx(2112),hz(1388),hz(1345)),(300,fx(2045),fx(2127),hz(1390),hz(1343)),(y9(2085),fx(2043),fx(2129),hz(1391),hz(1342))])]
    for n, st in X:
        with part(n, 'Frame', 'traced', 30 if n in ('Center crossmember','Transmission crossmember') else 10, out=(0, 0, -1)):
            if n=='Transmission crossmember': tm.beam()
            elif n=='Engine crossmember':
                import lc_rack
                lc_rack.crossmember()
            elif n=='Center crossmember':
                import lc_torsion
                lc_torsion.center_member()
            elif n=='Upper link crossmember':
                lc_mounts.link_member(st)
            else: cross(n, st)
            if n=='Engine crossmember':
                import lc_engine_mount
                tm.front_eye_pad()
                lc_engine_mount.saddles()
            if n=='Front suspension crossmember':
                # No. 3 beam, 51230-60010. Four frame bolts and a transverse
                # bolt through the left tube support (RM0010U ADB plate 2).
                # The stamped end tabs seat against the fixed frame wings.
                for y in (-169,-84,6,94):
                    cut(tube('drain slot',[(175,y,341),(175,y,430)],11,BLACK,G,20,squash=(.83,1)))
                for side in (-1,1):
                    for y in (259,291):
                        p=(139,side*y,392)
                        cut(tube('bolt hole',[p,(157,side*y,392)],6.8,BLACK,G,18))
                        bolt((159.6,side*y,392),12,'x',1,G,STEEL)
                        turn('stud',(135,side*y,392),(1,0,0),[(0,.1),(0,5.9),(25,5.9),(25,.1)],STEEL,18)
                        turn('washer',(146,side*y,392),(1,0,0),[(-2,6),(-2,13),(0,13),(0,6)],STEEL,18)
                        turn('nut',(144,side*y,392),(1,0,0),[(-9,6),(-9,11.3),(0,11.3),(0,6)],STEEL,6)
                # Keep the clevis concentric through the final frame pitch.
                zc = 319 + M.drop(111)
                box('fold',(76,154,zc-37),(154,234,zc-32),BLACK,G,2)
                edge = np.array([(76,zc-35),(155,zc-35),(155,zc+20),
                                 (119,zc+29),(99,zc+28),(76,zc+11)])
                for y in (154,229):
                    prism('clevis',edge,y,y+5,BLACK,G,1.3)
                cut(tube('eye hole',[(111,151,zc),(111,237,zc)],8.3,BLACK,G,20))
    import lc_torsion
    lc_torsion.support()
    with part('Rear crossmember', 'Frame', 'traced', 10, out=(1, 0, 0)):
        R = []
        for y in np.linspace(-560, 560, 41): e = np.interp(abs(y), [0, 175, 250, 560], [2316, 2316, 2316, 2284]); d = np.interp(abs(y), [0, 180, 400, 560], [25, 25, 60, 78]); R.append([(a, y, b) for a, b in rrect(fx(e-d), fx(e), hz(1395), hz(1343), 9)])
        loft('rear', R, BLACK, G)
    with part('Front shock tower', 'Frame', 'traced', 12, 'welded'):
        plate('front wall', [(392,1318),(394,1260),(402,1226),(440,1234),(436,1262),(432,1275),(438,1318)], 390, 396); plate('mid wall', [(445,1318),(448,1283),(462,1243),(508,1253),(503,1298),(500,1318)], 430, 436); plate('rear wall', [(500,1324),(503,1298),(517,1258),(550,1267),(545,1324)], 390, 396)
        c = M.FRAME['C']; seats=loft('shock seat', [[(x, y, z+q) for x, y, z in ((c[0]-46,432,c[2]+4),(c[0]+50,432,c[2]-4),(c[0]+40,528,c[2]+2),(c[0]-22,528,c[2]+7.7),(c[0]-37,513,c[2]+8.3))] for q in (-3, 3)], BLACK, G, mirror=True)
        lc_ride.bore_seat(seats,True)
        [plate('gusset', [(p, 1318), (p, 1262), (p+3, 1262), (p+3, 1318)], 432, 500) for p in (446, 499)]
        import lc_rig as RG
        for q, w in ((RG.HP['u1'], 33), (RG.HP['u2'], 33)):
            lc_mounts.tower_ears(q,w)
    with part('Lower arm bracket, front', 'Frame', 'traced', 12, 'welded'):
        lc_lower_arm.lower_bracket()
    with part('Lower arm bracket, rear', 'Frame', 'traced', 12, 'welded'):
        plate('arm support',[(540,1350),(590,1350),(590,1401),
                (556,1405),(543,1410)],312,374)
        pocket((122,303,591),(178,323,635))
        lc_lower_arm.rear_bracket()
        # Welded ears on the frame stay in place when No. 3 is removed.
        # Local return folds and RH bolt boss are estimated from the mount.
        wing = np.array([(250,370),(260,369),(309,371),(313,378),
                         (313,525),(291,504),(273,452),(250,407)])
        prism('frame wing',wing,153.35,159.35,BLACK,G,1.35,True,
              lambda y,z,x:np.stack([x,y,z],-1))
        for y in (259,291):
            for tool in tube('wing bore',[(149,y,392),(162,y,392)],6.8,BLACK,G,18,True):
                cut(tool)
        # Only the right side carries the second upright differential mount.
        zc=406.6+M.drop(191)
        box('RH seat',(156,246,zc),(220,311.8,zc+6),BLACK,G,2,'R')
        for x in (157,214):
            edge=np.array([(247,zc+4),(311.8,zc+4),(311.8,zc+53),(282,zc+41),(248,zc+18)])
            prism('gusset',edge,x,x+5,BLACK,G,1.4,'R',lambda y,z,x:np.stack([x,y,z],-1))
        turn('weld nut',(191,277,zc+6),(0,0,1),[(0,7),(0,14),(12,14),(12,7)],STEEL,6,'R')
        cut(tube('RH mount bore',[(191,277,zc-2),(191,277,zc+21)],7.6,BLACK,G,22,'R')[0])
    with part('Rear lower link bracket', 'Frame', 'traced', 10, 'welded'): plate('c', [(1393,1440),(1510,1440),(1498,1457),(1470,1487),(1430,1487),(1395,1457)], 498, 568); pocket((F_['G'][0]-60,506,200), (2300,560,F_['G'][2]+38))
    with part('Rear upper link bracket','Frame','traced',16):lc_mounts.upper_link()
    with part('Rear lateral rod bracket','Frame','traced',10,'welded'):
        lc_lateral.frame()
    import lc_spring_seat as springs06
    springs06.seat()
    lc_mounts.mounts()

def turn(name, o, d, prof, mat, seg=24, mirror=False):
    """round body about any axis: (distance along d, radius)"""
    d = np.array(d, float); d /= np.linalg.norm(d); s = np.cross((0, 0, 1), d); s = np.array([1., 0, 0]) if np.linalg.norm(s) < 1e-6 else s/np.linalg.norm(s); u = np.cross(d, s); o = np.array(o, float)
    ring = prof[0][1] > 1 and prof[0][1] == prof[-1][1]; prof = list(prof)+[prof[0]]*int(ring)          # a hollow body: join the last ring to the first
    return loft(name, [[o+d*t+max(r, .1)*(math.cos(w)*s+math.sin(w)*u) for w in np.linspace(0, TAU, seg, endpoint=False)] for t, r in prof], mat, G_, caps=not ring, mirror=mirror)
G_ = 'Suspension'
def bush(o, d, r, h, mirror=True, bolt_=0, tip=28):
    """steel sleeve, rubber and inner tube of a pivot; bolt_ = bolt size, with head and nut"""
    turn('sleeve', o, d, [(-h,r*.62),(-h,r),(h,r),(h,r*.62)], BLACK, 26, mirror); turn('rubber', o, d, [(-h-3,8),(-h-3,r*.6),(h+3,r*.6),(h+3,8)], RUBBER, 24, mirror)
    if bolt_: b = bolt_/2; turn('bolt', o, d, [(-h-20,.1),(-h-20,b*1.8),(-h-10,b*1.8),(-h-10,b*2.2),(-h-8,b*2.2),(-h-8,b),(h+8,b),(h+8,b*2.1),(h+10,b*1.8),(h+min(22,tip-2),b*1.8),(h+min(22,tip-2),b),(h+tip,b),(h+tip,.1)], STEEL, 18, mirror)
def ears(name, o, w, ylo, yhi, zlo, zhi, t=6, mirror=True):
    """two plates across x, w either side of the joint o"""
    for s in (-1, 1): x = o[0]+s*w; box(name, (min(x, x+s*t), ylo, zlo), (max(x, x+s*t), yhi, zhi), BLACK, G_, 2, mirror)
def joint_name(top):
    return 'Front '+('upper' if top else 'lower')+' ball joint '

def ball_seat(p,k,top):
    # Upper and lower boots are renewed with their retaining wire.
    # The ball sits at the articulation point of the arm, not at the
    # center of the knuckle eye. Clear the arm before adding the boot.
    r=(13.4 if top else 14.1)+.36
    orad=25 if top else 27
    turn('socket shell',p,k,[(-14.85,.1),(-14.85,18),(-14.1,orad-2),
         (-12,orad),(9,orad),(16,orad-6),(18,17),(18,.1)],BLACK,32,True)
    shape=[(-28,.1),(-28,13.4),(-13.3,11.9)]
    shape.extend((r*math.sin(a),r*math.cos(a))
          for a in np.linspace(-.66,math.pi/2-.001,19))
    for tool in turn('socket bore',p,k,shape,STEEL,32,True):cut(tool)
    with part(joint_name(top)+'dust cover','Front suspension','traced',20,
              out=-k,move=joint_name(top)+'nut and cotter pin #'):
        t=-33.7 if top else -31.5
        lip=9.23 if top else 10.25
        # Two rolled lips, an expanding bellows and a tied wire band.
        profile=[(-15.2,14.65),(-15.2,19.2),(-16,20),(-17,20),
              (-17.2,18.8),(-19,18.8),(-19.3,20),(-20,20),
              (-21.9,21.45),(-23,21.3),(-24.4,20.25),
              (t+4.8,16),(t+3,15),(t+2,16),(t,15),(t,lip),
              (t+2.5,lip),(t+4,13.6),(-22.9,19.4),(-20.1,15.2),(-15.62,14.65)]
        turn('dust cover',p,k,profile,RUBBER,32,True)
        turn('wire',p,k,[(-18.08+.81*math.sin(a),19.51+.81*math.cos(a))
             for a in np.linspace(-TAU*5/11,TAU*5/11,11)],STEEL,28,True)
        u=np.cross(k,np.array([0,1,0]))
        u/=np.linalg.norm(u)
        v=np.cross(k,u)
        tube('wire tie',[p-18.1*k+j*u+l*v for j,l in
              ((19.22,-4),(20.6,-1.6),(23,-1),(24.1,.2),(20.3,2),(19.2,4))],.73,STEEL,G_,8,True)

def joint_nut(center,axis,top=True):
    # A pressed ball seat remains part of the control arm. The stud
    # follows the knuckle. Its upper end rolls inside the spherical bore.
    from lc_rig import HP
    axis=np.array(axis,float)
    p=np.array(center,float)
    r=7.6 if top else 8.6
    name=joint_name(top)
    h=np.dot(HP['bu' if top else 'bl']-p,axis)
    u=13.4 if top else 14.1
    # Open the tapered passage in both the knuckle eye and forged neck.
    for tool in turn('taper',p,axis,[(-18,.1),(-18,r+.38),(16,r+1.76),
            (h-12,13.86),(h-12,.1)],DARK,26,True):
        cut(tool)
    z=-15.0 if top else -14.0
    for tool in turn('nut clearance',p,axis,[(-53,.1),(-53,22.8),(z,22.8),(z,.1)],DARK,28,True):
        cut(tool)
    with part(name+'stud','Front suspension','estimated',20,
              out=axis,move=name+'nut and cotter pin #'):
        shape=[(-35,.1),(-35,r-.9),(-33,r),(-14,r),(15,r+1.3),
                (h-13,r+.6)]
        shape.extend((h+u*math.sin(a),u*math.cos(a))
                for a in np.linspace(-math.acos((r+.6)/u),math.pi/2-.001,19))
        turn('joint stud',p,axis,shape,STEEL,32,True)
        for d in (-34,-32,-30):
            turn('thread',p+axis*d,axis,[(0,r-.8),(.6,r+.4),(1.1,r-.8)],STEEL,16,True)
    with part(name+'nut and cotter pin','Front suspension','traced',20,out=-axis):
        castellated(p,axis,r,top)

def castellated(p,axis,r,top):
    nut_r=13.1 if top else 15.2
    shoulder=-15.1 if top else -14.1
    z=shoulder-9.7
    turn('castle nut',p,axis,[(z,r+.3),(z,nut_r),(shoulder-2,nut_r),(shoulder-2,nut_r+.75),(shoulder,nut_r+.75),(shoulder,r+.3)],STEEL,6,True)
    ex=np.array([1,0,0])
    ey=np.cross(axis,ex)
    ey/=np.linalg.norm(ey)
    ex=np.cross(ey,axis)
    for a in np.linspace(0,TAU,6,endpoint=False):
        u=math.cos(a)*ex+math.sin(a)*ey
        v=np.cross(axis,u)
        rings=[[p+axis*h+u*i+v*j for i,j in ((r+.2,-3.3),(nut_r-.8,-4),(nut_r-.8,4),(r+.2,3.3))] for h in (z-5,z+.1)]
        loft('castellation',rings,STEEL,G_,mirror=True)
    v=math.cos(math.pi/6)*ex+math.sin(math.pi/6)*ey
    # Use a broad loop on one end and turn down the longer leg.
    tube('cotter pin',[p+v*x+axis*(z+h) for x,h in ((-nut_r-2,-13),(-nut_r-1,-6),(-nut_r+2,-3.3),
         (nut_r,-3.3),(nut_r+3,-5.6),(nut_r+6,-4.6),(nut_r+6,-1),(nut_r+3,.2),
         (nut_r,-1.7),(-nut_r-2,-1.7),(-nut_r-4,2.7),(-nut_r-4,7.3))],.85,STEEL,G_,8,True)

def susp():
    import lc_shock, lc_stabilizer
    G = 'Suspension'; import lc_rig as RG; H = RG.HP; asm = 'Front suspension'; AX = RG.AX; Dr = M.drop; hub = RG.HUB; v = lambda *a: np.array(a, float)
    a, b, bl, bu, u1, u2, c, sb, te, ri = (H[k] for k in ('a','b','bl','bu','u1','u2','st','sb','te','ri')); KP = (bu-bl)/np.linalg.norm(bu-bl)
    import lc_lower_arm, lc_torsion
    lc_lower_arm.lower_bushes()
    with part('Front lower suspension arm', asm, 'traced', 15, 'pivot bolts', out=(0, 1, -.3)):
        lc_lower_arm.stamping()
        lc_lower_arm.pivot_stacks()
        lc_shock.front_ears()
        lc_stabilizer.front_tabs()
        ball_seat(bl,KP,False)
    with part('Front upper suspension arm', asm, 'traced', 15, 'pivot bolts', out=(0, 1, .3)):
        ua = (u2-u1)/np.linalg.norm(u2-u1)
        for q, dx in ((u1, -12), (u2, 10)): P_ = curve([q+[0,20,0], q+[dx*.6,64,(bu[2]-q[2])*.2], (q+bu)/2+[dx*2.2,14,4], bu+[(q[0]-bu[0])*.13,-16,2], bu], 14); tube('leg', P_, 16, BLACK, G, 14, True, (1.15, .8)); bush(q, ua, 25, 27, True, 14)
        ball_seat(bu,KP,True)
        import lc_ride
        lc_ride.slotted(True)
        import lc_abs_leads
        lc_abs_leads.mounts(True)
    kz = lambda z: bl+KP*(z-bl[2])/KP[2]
    with part('Steering knuckle', asm, 'traced', 15, 'ball joints', out=(0, 1, 0)):
        import lc_knuckle
        lc_knuckle.neck(kz)
        lc_knuckle.eye(kz(690),KP,True)
        joint_nut(kz(690),KP,True)
        lc_knuckle.fork(kz)
        lc_knuckle.eye(kz(225),KP,False)
        joint_nut(kz(225),KP,False)
        import lc_brakes; lc_brakes.spindle()
        lc_abs_leads.mounts(False)
    with part('Steering knuckle arm', asm, 'traced', 20, '2 bolts', out=(0, 1, 0)):
        e = te+[0,0,34]
        riser = curve([(-97,746,376),(-100,748,392),(-116,751,415),e+[18,0,2]],10)
        tube('arm',riser,np.linspace(15,10.5,len(riser)),DARK,G,16,True)
        lathe_v('eye',e,[(10.42,-10.6),(20,-10.6),(20,12),(9.29,12),(10.42,-10.6)],DARK,G,32,True)
        # Outboard mounting pads sit flat on the knuckle instead of
        # passing through its hub. Both fastener heads face the shield.
        for s in (-1,1):
            z=hub+s*42
            mc=lambda x,h:(x,hub+s*h)
            wing=np.array([mc(x,h) for x,h in ((-39,40),(-44,53),(-58,57),(-72,50),(-98,12),(-98,-5),(-77,-4),(-53,24),(-48,28))])
            lc_brakes.slab('steering arm flange',fillet(wing,3,3),[lc_brakes.ring((-52,z),6.5,20)],756.35,765.9,DARK,.8)
            turn('bolt shank',(-52,756.4,z),(0,1,0),[(0,.1),(0,5.9),(9.6,5.9),(9.6,.1)],STEEL,14,True)
            bolt((-52,766,z),12,'y',1,G,STEEL,'bolt',True)
    ds = (c-sb)/np.linalg.norm(c-sb); Ls = np.linalg.norm(c-sb)
    with part('Front shock absorber', asm, 'traced', 15, 'nut above, bolt below', out=(0, 0, 1)):
        lc_shock.eye(True)
        turn('tube', sb, ds, [(23.45,.1),(23.45,18),(34,24),(Ls*.58,24),(Ls*.58,.1)], DARK, 26, True)
        turn('cover', sb, ds, [(Ls*.42,25.5),(Ls*.42,31),(Ls*.86,31),(Ls*.90,24),(Ls*.90,.1)], BLACK, 28, True)
        lc_ride.shock_top(c,ds,True)
    lc_torsion.torque_arm()
    lc_torsion.spring()
    lc_torsion.anchor()
    rb_ = lambda x: hz(sect(1260+(x-XF)/K)[3])-Dr(x)          # underside of the rail
    lc_stabilizer.front()
    with part('Front bump stopper', asm, 'estimated', 60, 'bolt', out=(0, 0, -1)): z = rb_(150); box('bracket', (126, 412, z-44), (174, 452, z), BLACK, G, 3, True); lathe_v('bs', (150,432,z-44), [(.1,0),(21,0),(21,-8),(15,-26),(17,-36),(9,-46),(.1,-47)], RUBBER, G, 22, True)
    RX, RZ = ri[0], ri[2]                                                                                            # rack ahead of the axle, on the engine crossmember
    # rear axle: four links, lateral rod, coils, stabilizer clamped to the axle and hung from the frame
    asm = 'Rear suspension'; ax = H['rax'][0]; RY = -100; g, ga, i, ia, j, ja, rst, rsb = (H[k] for k in ('g','ga','i','ia','j','ja','rst','rsb'))
    with part('Rear axle housing', asm, 'published', 10, 'links and springs', out=(0, 0, -1)):
        tube('tube', [(ax,-741.2,hub),(ax,-260,hub),(ax,260,hub),(ax,741.2,hub)], 43, BLACK, G, 28); R = []
        for y, r in ((-210,45),(-165,72),(-105,120),(-50,134),(0,137),(50,138),(80,128),(112,76),(160,45)): R.append([(ax+r*math.cos(t)*(.99 if math.cos(t) > 0 else 1), y+RY, hub+r*math.sin(t)) for t in np.linspace(0, TAU, 32, endpoint=False)])
        loft('banjo', R, BLACK, G)
        cut(tube('cutter', [(ax,-800,hub),(ax,800,hub)], 35, BLACK, G, 24)); C = [(y, r-8) for y, r in ((-190,56),(-165,72),(-105,120),(-50,134),(0,137),(50,138),(80,128),(108,76),(130,60))]; cut(loft('cutter', [[(ax+r*math.cos(t)*(.99 if math.cos(t) > 0 else 1.06), y+RY, hub+r*math.sin(t)) for t in np.linspace(0, TAU, 32, endpoint=False)] for y, r in C], BLACK, G))
        # Carrier register. Open the front face before fitting the flange,
        # leaving clearance for the pinion, shafts and final-drive parts.
        cut(box('carrier face',(ax-180,RY-211,hub-170),(ax-53.72,RY+211,hub+170),BLACK,G))
        cut(tube('carrier opening',[(ax-70,RY,hub),(ax-27,RY,hub)],122.1,BLACK,G,64))
        turn('carrier flange',(ax-53.82,RY,hub),(1,0,0),
             [(0,122.6),(0,149.85),(5,149.85),(9,145),(16,136),(16,122.6)],BLACK,64)
        for t in np.linspace(0,TAU,10,endpoint=False):
            y=RY+140*math.cos(t)
            z=hub+140*math.sin(t)
            cut(tube('stud bore',[(ax-55,y,z),(ax-33,y,z)],5.3,BLACK,G,16))
        # Separate machined lands for the two plugs and their gaskets.
        turn('filler boss',(ax+128,RY,hub+4),(1,0,0),[(0,9.4),(0,17.5),(8,17.5),(10.5,15.6),(10.5,9.4)],BLACK,32)
        turn('drain boss',(ax+20,RY,hub-126),(0,0,-1),[(0,9.4),(0,17.5),(9,17.5),(11.3,15.6),(11.3,9.4)],BLACK,32)
        cut(tube('filler bore',[(ax+110,RY,hub+4),(ax+150,RY,hub+4)],9.2,BLACK,G,32))
        cut(tube('drain bore',[(ax+20,RY,hub-147),(ax+20,RY,hub-101)],9.2,BLACK,G,32))
        for s in (1, -1):
            e = lambda q: np.array(q, float)*[1, s, 1]; bx = lambda n, p, q, bv=3: box(n, np.minimum(e(p), e(q)), np.maximum(e(p), e(q)), BLACK, G, bv)
            # Rear wheel stations, mm from centre. The removable bearing
            # cases enter this register. Leave the live axle ends hollow
            # and clear the ABS pickup above the 48-tooth rotor.
            turn('bearing flange',(ax,s*738,hub),(0,s,0),
                 [(0,34.7),(0,43),(6.4,50.5),(19.9,52),(20,78.4),(29,78.4),(29,47.8),(7,47.8),(3,34.7)],BLACK,56)
            ray=np.array((math.cos(math.radians(52)),0,math.sin(math.radians(52))))
            axis=np.array([ax,s*715,hub])
            turn('sensor boss',axis+ray*39,ray,[(0,7.95),(0,11),(17,11),(17,7.95)],BLACK,18)
            cut(tube('pickup bore',[axis+ray*32,axis+ray*58],7.85,BLACK,G,16))
            tang=np.array([ray[2],0,-ray[0]])
            turn('sensor mount',axis+ray*36+tang*18,ray,[(0,3.1),(0,7),(20,7),(20,3.1)],BLACK,16)
            for a in (55,125,235,305):
                cx,cz=lc_brakes.at(ax,64,a)
                cut(tube('stud bore',[(cx,s*755,cz),(cx,s*770,cz)],6.6,BLACK,G,16))
            bx('spring pad', (2736,392,hub+38), (2886,528,hub+50)); turn('spring boss', (2811,s*460,hub+50), (0,0,1), [(0,46),(14,42),(14,.1)], BLACK, 28)
            if s > 0: lc_brakes.axle_ears()
            # Bent ears wrap around the tube without entering the bore.
            saddle=[(ax+39*math.cos(t),hub+39*math.sin(t)) for t in np.linspace(-.31,-2.94,13)]
            link_profile=[(ga[0]-32,ga[2]-26),(ga[0]+20,ga[2]-30),(ga[0]+48,hub-26)]+saddle
            for y in (ga[1]-33,ga[1]+28):
                prism('lower link ear',np.array(link_profile),*sorted((s*y,s*(y+5))),BLACK,G,1)
            for y in (ia[1]-33, ia[1]+28): prism('upper link ear', np.array([(ia[0]-28,ia[2]+22),(ia[0]+24,ia[2]+24),(ia[0]+62,hub+30),(ia[0]+34,hub+20),(ia[0]-6,hub+18)]), *sorted((s*y, s*(y+5))), BLACK, G, 1)
            lc_shock.rear_mount(s)
            lc_stabilizer.rear_seat(s)
        lc_lateral.axle(ja)
    with part('Rear differential carrier', asm, 'estimated', 40, '10 nuts', out=(-1, 0, 0)): lathe_x('dc', (ax, RY, hub), [(122,-54),(150,-54),(150,-72),(140,-76),(112,-100),(76,-170),(50,-215),(50,-225),(24,-225),(24,-216),(42,-206),(66,-166),(95,-94),(122,-74),(122,-54)], DARK, G, 32); [bolt((ax-73, RY+140*math.cos(t), hub+140*math.sin(t)), 10, 'x', -1, G, STEEL) for t in np.linspace(0, TAU, 10, endpoint=False)]
    for n, p, q, r in (('Rear lower control arm', g, ga, 22), ('Rear upper control arm', i, ia, 18)):
        with part(n, asm, 'traced', 12, 'bolt and nut each end', out=(0, 1, -.4)):
            u = (q-p)/np.linalg.norm(q-p); tube('rod', [p+u*(r+4), q-u*(r+4)], r, BLACK, G, 20, True); [bush(e, (0,1,0), r+9, 22, True, 14, 19) for e in (p, q)]
            if 'upper' in n:
                lc_ride.slotted(False,p+(q-p)*.68)
    with part('Rear lateral control rod',asm,'estimated',35,
              'New frame nut and axle bolt',out=(1,0,0)):
        lc_lateral.rod(j,ja)
    import lc_spring_seat as springs06
    springs06.springs(hub)
    with part('Rear bump stopper', asm, 'Toyota', 10, 'nut'): p = M.lo(-1043, 589, 298); p = (p[0], p[1], p[2]-Dr(p[0])); lathe_v('bs', p, [(.1,0),(34,0),(34,-10),(26,-26),(28,-40),(16,-56),(.1,-58)], RUBBER, G, 22, True)
    ds = (rst-rsb)/np.linalg.norm(rst-rsb); Ls = np.linalg.norm(rst-rsb)
    with part('Rear shock absorber', asm, 'traced', 40, 'nut above, bolt below', out=(0, 1, 0)):
        lc_shock.eye(False)
        turn('tube', rsb, ds, [(20.55,.1),(20.55,15),(36,23),(Ls*.6,23),(Ls*.6,.1)], DARK, 26, True)
        turn('cover', rsb, ds, [(Ls*.42,24.5),(Ls*.42,30),(Ls*.85,30),(Ls*.89,23),(Ls*.89,.1)], BLACK, 28, True)
        lc_ride.shock_top(rst,ds,False)
    lc_stabilizer.rear()
def seats():
    G = 'Body'
    lc_mounts.seats()
    with part('Transmission mount','Driveline','estimated',45,
              '4 bolts to extension, 2 nuts at crossmember','59 and 74',out=(0,0,-1)):
        # 2006 RM0010U 8ZB, 8ZD, and 12371-50180. Rear-facing mark,
        # two lower studs and four angled upper bolts. Dimensions estimated.
        z = hz(1440)-M.drop(955)
        foot = [(x,y) for x,y in rrect(912,997,-72,72,8)]
        loft('foot',[[(x,y,hz(1440)-M.drop(x)+h) for x,y in foot]
             for h in (.18,6.6)],BLACK,G)
        for s in (1,-1):
            p = (955,s*49,z)
            turn('stud',p,(0,0,-1),[(-.5,.1),(-.5,5.8),(20,5.8),(22,4.8),(22,.1)],STEEL,14)
        turns = [(955,32,37,z+6.6),(953,33,40,z+11),(942,35,42,z+24),
                 (930,32,39,z+42),(911,30,33,437),(903,28,30,448)]
        loft('cushion',[[(u,v,h) for u,v in rrect(x-a,x+a,-b,b,8)]
                        for x,a,b,h in turns],RUBBER,G,sharp=38)
        cut(turn('relief',(929,-60,412),(0,1,0),
            [(0,.1),(0,12),(120,12),(120,.1)],BLACK,24))
        turn('center stop',(955,0,z),(0,0,1),
             [(5,.1),(5,24),(16,24),(26,18),(26,.1)],BLACK,24)
        top = [(-77,506.8),(-46,494.4),(-40,489),(-32,457),(-29,454),
               (29,454),(32,457),(40,489),(46,494.4),(77,506.8)]
        prof = top+[(y,h-6) for y,h in top[::-1]]
        loft('formed saddle',[[(x,y,h) for y,h in prof] for x in (863,928)],BLACK,G)
        for s in (-1,1):
            d = np.array((0,-s*.4,1.0))
            d /= np.linalg.norm(d)
            for x in (877,914):
                p = np.array((x,s*60,500))
                turn('washer',p,-d,[(5.6,5.4),(5.6,11.8),(7.2,11.8),(7.2,5.4)],STEEL,20)
                turn('bolt',p,-d,[(7.2,.1),(7.2,9.8),(14.8,9.8),(15.4,9),(15.4,.1)],STEEL,6)
        turn('stop nut',(895,0,454),(0,0,1),[(0,.1),(0,13),(11,13),(11,.1)],STEEL,6)
        # Embossed M on the rear web identifies the installed orientation.
        box('tab',(924,-40,463),(928,-36,485),BLACK,G,1)
        box('mark land',(924,-44,466),(928,-29,483),BLACK,G,1.4)
        tube('stamp',[(928,-42,469),(928,-42,480),(928,-36.5,473),
                        (928,-31,480),(928,-31,469)],.85,STEEL,G,7)
def driveline():
    G = 'Driveline'; from lc_engine import CZ, ENDX; z0 = CZ
    import lc_hubs
    lc_hubs.drive_shaft()
    # exhaust: two front pipes with converters, one muffler
    with part('Fuel tank', 'Fuel', 'estimated', 50, 'strap bolts', out=(0, 0, -1)):
        V = [(1575,70),(2380,70),(2440,130),(2440,430),(2380,470),(1575,470),(1530,430),(1530,110)]; loft('ft', [[(x+(1960-x)*e, y+(270-y)*e, z) for x, y in V] for z, e in ((372,.1),(392,.02),(470,0),(568,0),(584,.05))], DARK, G); cut(loft('cutter', [[(x+(1960-x)*e+(5 if x < 1960 else -5), y+(270-y)*e+(5 if y < 270 else -5), z) for x, y in V] for z, e in ((379,.1),(397,.02),(470,0),(565,0),(578,.05))], DARK, G)); cut(lathe_v('cutter', (2230,300,0), [(.1,540),(62,540),(62,640),(.1,640)], DARK, G, 48))
    import lc_shields as shields
    shields.fuel()
    # The hoist hangs from the spare-tire crossmember. All parts here
    # use the same frame datum and pitch correction (lc_parts.lower).
    from lc_detail import spare_shell
    sx,sz=3444,391
    with part('Spare tire','Rear body','estimated',30,'carrier chain',out=(0,0,-1)):
        spare_shell(sx,sz)
    with part('Spare tire carrier','Frame','estimated',35,'crossmember mounting','',(0,0,-1),'Spare tire'):
        box('carrier bracket',(sx-49,-69,523),(sx+49,69,538),BLACK,G,4)
        lathe_x('hoist',(sx,0,508),[(.1,-29),(25,-29),(29,-21),(29,21),(24,27),(.1,28)],DARK,G,32)
        lathe_x('winder socket',(sx,0,508),[(7,24),(14,24),(13,52),(9,58),(7,59),(7,26)],STEEL,G,12)
        # U-shaped wheel retainer under the mounting pad, suspended from
        # interlinked oval links. The excess chain hangs through the bore.
        loft('retainer',[[(sx+u,y,h+z) for u,z in ((-12,0),(-11,4),(11,4),(12,0),(11,-5),(-11,-5))]
               for y,h in ((-79,446),(-59,446),(-44,438),(-19,432),(19,432),(44,438),(59,446),(79,446))],STEEL,G,mirror=False)
        for k in range(7):
            a=math.pi/2*(k%2)
            tube('link',[(sx+math.sin(a)*math.sin(t)*5,math.cos(a)*math.sin(t)*5,438+10.7*k+9*math.cos(t)) for t in np.linspace(0,TAU,17)],1.85,STEEL,G,7)
        for y in (-50,50):
            bolt((sx+18,y,523),8,'z',-1,G,STEEL)
    shields.carrier()
    import lc_impact
    lc_impact.impact()
    with part('Rear bumper reinforcement', 'Rear body', 'estimated', 30, '6 bolts', out=(1, 0, 0)): loft('rb', [[(x-22,y,642),(x+22,y,642),(x+22,y,662),(x-22,y,662)] for y in np.linspace(-640, 640, 21) for x in [3896-30*(abs(y)/640)**2]], STEEL, G); box('stay', (3780,566,624), (3876,628,662), BLACK, G, 4, True)
    with part('Tow hitch receiver','Rear body','estimated',65,out=(0,0,-1)):
        lc_mounts.receiver()
    if Y99: lc_mounts.towing_hooks()      # 1999: the emergency towing hooks of the owner's manual
SECTIONS = [frame, susp, seats, driveline]
