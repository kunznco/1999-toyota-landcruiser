"""2006 U.S. Land Cruiser hydraulic booster, front fixed and rear sliding calipers.

RM0010U RM0000018DU000X / 8DO000X / 8DZ000X / 9ZC000X / 8DH000X
component plates, 2006 parts listings and EWD EM0011U. Nominal disc thickness,
pad lining, drum ID and pedal setup from RM0010U. Disc OD and section informed
by Toyota NCF pp.175 to 179 and Brembo 09.9143 / 09.9086. Estimated late front
piston diameters follow 47732-60010 and 47731-60030, rear 47731-60070.
The larger pair is uppermost. Hub planes follow the wheel offset. Cable topology
follows 46-01, with complementary rear branches and a shared equalizer.
Approximate line routing in lc_brakes_lines.json. Never use as a bending template.
"""
import json, os
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe
from lc_mat import RESERV, BRASS, mat as brake_finish
from lc_frame import turn
import lc_rig as RG
A = 'Brakes'; G = 'Brakes'; TAU = 2*math.pi; HERE = os.path.dirname(os.path.abspath(__file__)); HUB = RG.HUB; D = math.radians; RAX = 2850.
CAST = mat_ = DARK
# Approximate service finishes. Keep the swept iron, coated hat, castings
# and zinc hardware distinguishable even under flat workshop lighting.
HAT = brake_finish('Coated iron', (89,101,112), .42, .54)
ROTOR = brake_finish('Turned brake track', (188,195,204), .55, .36)
LIP = brake_finish('Rotor edge', (123,136,145), .55, .48)
SHIELD = brake_finish('Brake backing enamel', (56,65,73), .26, .54)
CAL = brake_finish('Caliper zinc', (202,189,154), .48, .50)
CALRIB = brake_finish('Caliper casting land', (168,155,121), .52, .52)
TORQUE_PLATE = brake_finish('Caliper bracket', (103,103,90), .40, .48)
SHOE = brake_finish('Shoe yellow passivate', (200,163,87), .43, .48)
LINING = brake_finish('Composite lining', (147,119,88), .03, .86)
LINK = brake_finish('Parking brake lever plate', (178,106,68), .43, .49)
SPRING = brake_finish('Spring wire', (156,188,194), .50, .36)
CLIP = brake_finish('Clip zinc', (216,220,212), .46, .37)
AXLE = brake_finish('Machined hub', (132,126,118), .53, .44)
YF, YR = 870.0, 867.5            # hub faces: half track + 60 mm wheel offset
FI, FO = 770.0, 802.0            # front rotor faces
RI, RO = 765.0, 783.0            # 18 mm disc, 102.5 mm overall including hat
def at(cx, r, a): return cx+r*math.cos(D(a)), HUB+r*math.sin(D(a))
def sec(cx, r0, r1, a0, a1, n=None):
    """annular sector in the wheel plane as (x, z) points; angles in degrees from the rear, up positive"""
    n = n or max(3, int(abs(a1-a0)/3)+1); q = np.linspace(a0, a1, n); return np.array([at(cx, r1, a) for a in q]+[at(cx, r0, a) for a in q[::-1]])
def ring(c, r, n=28): return np.array([(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in np.linspace(0, TAU, n, endpoint=False)])
def slab(name, outer, holes, y0, y1, mat, bev=0, mirror=True, spacing=60, horizontal=False):
    """plate across y with holes"""
    L = [ccw(outer)]+[ccw(h) for h in holes]; P, F = triangulate(L, spacing); n = len(P); V = [np.c_[P[:, 0], np.full(n, y), P[:, 1]] for y in (y0, y1)]; F = [tuple(f) for f in F]; Q = F+[tuple(n+i for i in f[::-1]) for f in F]; k = 2*n
    for l in L: m = len(l); V += [np.c_[l[:, 0], np.full(m, y), l[:, 1]] for y in (y0, y1)]; Q += [(k+i, k+(i+1) % m, k+m+(i+1) % m, k+m+i) for i in range(m)]; k += 2*m
    if horizontal:
        V = [v[:,[0,2,1]] for v in V]
        Q = [tuple(reversed(f)) for f in Q]
    o = mesh(name, np.vstack(V), Q, mat, G, 35, mirror, True)
    for q in (o if mirror else [o]):
        w = q.modifiers.new('weld', 'WELD'); w.merge_threshold = 1e-5
        if bev: b = q.modifiers.new('bevel', 'BEVEL'); b.width = bev*.001; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = D(50)
    return o
def coil(name, a, b, R, r, n, mat, mirror=False, hook=True, seg=8):
    """tension or compression spring from a to b, n turns, with hooks at the ends"""
    a, b = np.array(a, float), np.array(b, float); d = b-a; L = np.linalg.norm(d); d /= L; s = np.cross((0, 0, 1), d); s = np.array([1., 0, 0]) if np.linalg.norm(s) < .05 else s/np.linalg.norm(s); u = np.cross(d, s); h = L*.14 if hook else 0
    P = [a+d*(h+(L-2*h)*t)+R*(math.cos(TAU*n*t)*s+math.sin(TAU*n*t)*u) for t in np.linspace(0, 1, int(n*12)+1)]
    if hook: P = [a, a+d*h*.7]+P+[b-d*h*.7, b]
    return tube(name, P, r, mat, G, seg, mirror)
def nut(p, d, h, r, mat=STEEL, mirror=True, name='nut'): return turn(name, p, d, [(0,.1),(0,r),(h,r),(h,.1)], mat, 6, mirror)
Yv = lambda s=1: (0, s, 0)
def lathe_(name, prof, mat, cx, mirror=True, seg=72): return lathe(name, prof, mat, (cx, 0, HUB), G, seg, mirror)
def fan(name, cx, r0, r1, y0, y1, n, t, mat, sweep=0):
    V, F = [], []
    for i in range(n):
        a = TAU*i/n; c, s = math.cos(a), math.sin(a); k = len(V)
        for y in (y0, y1):
            for r, w, e in ((r0, -t, 0), (r0, t, 0), (r1, t, sweep), (r1, -t, sweep)): V.append((cx+r*c-(w+e)*s, y, HUB+r*s+(w+e)*c))
        F += [(k, k+1, k+2, k+3), (k+7, k+6, k+5, k+4)]+[(k+j, k+(j+1) % 4, k+4+(j+1) % 4, k+4+j) for j in range(4)]
    return mesh(name, V, F, mat, G, 30, True, True)
LUG = [(75*math.cos(math.pi/2+TAU/5*i), 75*math.sin(math.pi/2+TAU/5*i)) for i in range(5)]
def studs(cx, y0, y1): [turn('stud', (cx+x, y0, HUB+z), Yv(), [(0,.1),(0,9),(3,9),(3,6.6),(y1-y0-2,6.6),(y1-y0,5.4),(y1-y0,.1)], STEEL, 14, True) for x, z in LUG]
def rotor_plate(name,profile,cx,seg=96):
    # Split the revolved section at the actual rubbing faces. The colour
    # joins are coplanar edges, not overlays on the rotor.
    faces=(FI,FO) if not cx else (RI,RO)
    r0,r1=(104.,154.) if not cx else (127.5,162.5)
    shell=[]
    for (r,y),(a,b) in zip(profile,profile[1:]):
        if not shell:shell.append((r,y))
        if b==y and y in faces and abs(r-a)>25:
            inner,outer=(r0,r1) if a>r else (r1,r0)
            if len(shell)>1:lathe_(name,shell,HAT,cx,seg=seg)
            lathe_('track lip',[(r,y),(inner,y)],LIP,cx,seg=seg)
            lathe_('turned brake track',[(inner,y),(outer,y)],ROTOR,cx,seg=seg)
            lathe_('track lip',[(outer,y),(a,y)],LIP,cx,seg=seg)
            shell=[]
        else:shell.append((a,b))
    if len(shell)>1:lathe_(name,shell,HAT,cx,seg=seg)

def split_cone(x, y, z):
    p = [(0,5.18), (0,6.02), (4.4,7.66), (5,7.66), (5,5.18)]
    vv, ff = [], []
    m = len(p)
    for i, a in enumerate(np.linspace(.065,TAU-.065,24)):
        vv.extend((x+r*math.cos(a),y+d,z+r*math.sin(a)) for d,r in p)
        if i:
            j=i*m
            ff.extend((j-m+k,j-m+(k+1)%m,j+(k+1)%m,j+k) for k in range(m))
    ff.extend([tuple(range(m)),tuple(range(len(vv)-1,len(vv)-m-1,-1))])
    mesh('split cone washer',vv,ff,STEEL,G,30,True,True)

def disc_port(p,d=5.4):
    # Visible hollow nipple and two replacement gaskets.
    x,y,z=p
    turn('banjo', (x,y,z), Yv(), [(0,5.2),(0,10),(9.4,10),(9.4,5.2)], BRASS, 22, True)
    for yo in (-1.1,9.5):
        turn('gasket',(x,y+yo,z),Yv(),[(0,d),(0,9),(1,9),(1,d)],BRASS,20,True)
    turn('union bolt',(x,y-8.1,z),Yv(),[(0,.1),(0,8),(6,8),(6,9),(6.9,9),(6.9,4.9),(18.2,4.9),(18.2,.1)],STEEL,6,True)

def brake_shield():
    # Stamped offset at the hub clears the knuckle and steering-arm fasteners.
    # The inner seal has its own gasket and four through holes.
    a0,a1=41,319
    locs=[at(0,69,a) for a in (52,123,242,310)]
    holes=[ring(c,4.5,16) for c in locs]
    slab('mounting face', ring((0,HUB),87,72), [ring((0,HUB),53.4,88)]+holes,777,778.2,STEEL)
    slab('oil seal',ring((0,HUB),77,64),[ring((0,HUB),52.73,88)]+holes,778.25,780,BLACK)
    slab('gasket',ring((0,HUB),76,64),[ring((0,HUB),53.4,88)]+holes,780,780.5,BRASS)
    for x,z in locs:
        turn('boss',(x,756.35,z),Yv(),[(0,.1),(0,7.5),(20.6,7.5),(20.6,.1)],STEEL,20,True)
        bolt((x,780.5,z),8,'y',1,G,STEEL,'bolt',True)
    outer=[at(0,151-38*math.exp(-((a-171)/13.8)**4),a) for a in np.linspace(a0,a1,108)]
    inner=[at(0,93,a) for a in np.linspace(a1,a0,108)]
    slab('shield',outer+inner,[],767,768.1,STEEL)
    for a,b in ((43,146),(195,316)):
        slab('hem',sec(0,149.2,151,a,b),[],764.5,767,STEEL)
        for aa in np.linspace(a+8,b-8,3):
            slab('rib',sec(0,101,139,aa-1.6,aa+1.6),[],765.6,767.1,STEEL,.4)
    # Formed shoulder follows the annular cutout. The return is continuous.
    v=[]
    for a in np.linspace(a0,a1,88):
        for r,y in ((86,777),(92.2,767),(94,767),(94,768.1),(93,768.1),(86.8,778.2)):
            x,z=at(0,r,a)
            v.append((x,y,z))
    f=[(i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j) for i in range(87) for j in range(6)]
    f.extend([tuple(range(6)),tuple(range(len(v)-1,len(v)-7,-1))])
    mesh('step',v,f,STEEL,G,30,True,True)
def wheel_bleeder(front):
    # RM0000018DU000X and RM0000018DO000X, first plates. Both nipples
    # face inboard. 47547B and 47547C are different Toyota plugs. The
    # gallery, thread and cast boss dimensions are illustrative.
    from lc_lib import cut
    axle='Front' if front else 'Rear'
    p=np.array([145.,696.4,473.] if front else [2698.,698.,450.5])
    d=np.array([.04,-1.,.15] if front else [-.12,-1.,.15])
    d/=np.linalg.norm(d)
    i=0. if front else 1.3
    for tool in tube('gallery', [p-(17.3+i)*d,p+2*d],5.64,CAL,G,28,True):
        cut(tool)
    turn('bleed seat',p,d,[(-21.8-i,1.65),(-21.8-i,9.6),(-14.3-i,10.2),
         (-8.5,9.4),(-.72,8.6),(0,7.95),(0,5.42),(-11.3-i,5.42),
         (-12.65-i,3.76),(-15.3-i,3.76),(-17.9-i,1.65)],CALRIB,32,True)
    with part(axle+' brake bleeder plug',A,'estimated',11,'Bleed screw','11',tuple(d)):
        # Drill the side entry through to the outlet. The conical tip
        # seats below it and stays closed while the plug is tight.
        shank=turn('bleed stem',p,d,[(-16.6-i,.1),(-16.6-i,1.05),(-14.7-i,3.02),
             (-11.8-i,3.02),(-10.64-i,4.62),(-.4,4.62),(-.06,4.48),
             (2.,4.46),(2.,1.26),(-14.36-i,1.26),(-14.36-i,.1)],CLIP,28,True)
        u=np.cross(d,[0.,0.,1.])
        for tool in tube('bleed port',[p-(13.18+i)*d+a*u for a in (-4.,4.)],
                         .86,CLIP,G,16,True):
            cut(tool,targets=shank)
        for h in np.arange(-10.1-i,-.62,1.):
            turn('thread',p,d,[(h-.38,4.58),(h,4.98),(h+.34,4.58)],STEEL,22,True)
        turn('hex',p,d,[(1.22,1.49),(1.22,5.05),(1.96,5.78),
             (6.85,5.78),(7.33,5.02),(7.33,1.49)],CLIP,6,True)
        turn('outlet',p,d,[(6.85,1.26),(6.85,3.2),(7.95,2.83),(11.,2.83),
             (11.86,3.57),(12.45,3.57),(15.65,2.61),(15.93,2.36),
             (15.93,1.26)],CLIP,26,True)
    with part(axle+' brake bleeder cap',A,'estimated',11,
              'Push-on cap',out=tuple(d)):
        turn('dust cap',p,d,[(7.83,3.99),(7.83,6.2),(8.18,6.53),(9.28,6.53),
             (9.6,5.84),(10.12,5.57),(16.1,5.09),(17.15,4.49),
             (17.73,3.27),(17.73,.1),(16.42,.1),(16.42,3.46),
             (14.12,3.85),(13.04,3.99)],RUBBER,26,True)


# ================================================================ front wheel brake
PF = ((-12.1,22.7),(12.1,25.5)); RP_ = 131.8; PIN = (-13.5,13.5); RPIN = 163.5; CBF = (-29.5,29.5)
def front():
    out = (0, 1, 0)
    with part('Front brake disc', A, 'published', 10, '5 bolts to the hub', '74', out):
        rotor_plate('inner plate', [(97,FI),(154.5,FI),(156.5,FI+2),(156.5,FI+10.5),(97,FI+10.5),(97,FI)], 0, seg=96)
        rotor_plate('outer plate', [(88,831.5),(88,812),(90,FO-10.5),(156.5,FO-10.5),(156.5,FO-2),(154.5,FO),(99,FO),(97,FO+2),(97,837.5),(95,839.5),(88,839.5),(88,831.5)], 0, seg=96)
        fan('vanes', 0, 99, 153, FI+10.3, FO-10.3, 40, 2.4, HAT)
        seats = [at(0,72,126+i*72) for i in range(5)]
        slab('rotor hat', ring((0,HUB),89,84),[ring((0,HUB),57.5,72)]+[ring(c,5.6,20) for c in seats],831.5,839.5,HAT)
        for x,z in seats: bolt((x,831.5,z),10,'y',-1,G,CLIP,'bolt',True)
    import lc_hubs
    lc_hubs.assembly()
    with part('Front brake dust cover', A, 'estimated', 15, '4 bolts and gasket', '18', (0, -1, 0), 'Front axle hub'):
        brake_shield()
    core = lambda r0, r1, a, r2=0: np.vstack([sec(0, r0, r1, -a, a, 25)]) if not r2 else np.array([at(0, r2, q) for q in np.linspace(-a, -a+13, 6)]+[at(0, r1, q) for q in np.linspace(-a+15, a-15, 12)]+[at(0, r2, q) for q in np.linspace(a-13, a, 6)]+[at(0, r0, q) for q in np.linspace(a, -a, 25)])
    body = fillet(core(100, 171, 35.5, 182), 9, 5); pins = [ring(at(0, RPIN, a), 3.7, 14) for a in PIN]; bores = [ring(at(0, RP_, a), r+.15, 40) for a, r in PF]; cb = [ring(at(0, 109, a), 7.25, 18) for a in CBF]
    with part('Front brake caliper', A, 'estimated', 12, '2 mounting bolts with washers', '123', out, 'Front wheel and tire'):
        slab('inner half', body, pins+bores+cb, 722, 748, CAL); slab('inner back', body, pins+cb, 712, 722, CAL, 3); slab('outer half', body, pins+bores, 824, 846, CAL); slab('outer back', body, pins, 846, 848.6, CAL, 1.2)
        for a,r in PF:
            x,z=at(0,RP_,a)
            turn('outer casting',(x,848.4,z),Yv(),
                 [(0,.1),(0,r+2),(.8,r+2),(2.9,r+.2),(3.1,r-2.2),(2.4,r-4),(2.4,.1)],CALRIB,40,True)
            turn('casting center',(x,850.9,z),Yv(),[(0,.1),(0,r-4.3),(.5,r-5.4),(.5,.1)],CAL,32,True)
        for a in (-29, 29): slab('outer rib', fillet(sec(0, 104, 170, a-2.2, a+2.2, 4), 2, 3), [], 848.4, 851.4, CALRIB, 1)
        for s in (-1, 1):
            slab('bridge', fillet(sec(0, 161.5, 182, *sorted((s*21, s*35.5))), 5, 4), [], 746, 826, CAL, 2)
            x, z = at(0, 109, CBF[(s+1)//2]); turn('bolt', (x, 684, z), Yv(), [(0,.1),(0,11.5),(9,11.5),(9,14),(12.6,14),(12.6,7),(50,7),(50,.1)], STEEL, 18, True)
        for a, r in PF: x, z = at(0, RP_, a); turn('cylinder', (x, 703, z), Yv(), [(0,.1),(0,r-4),(4,r-.8),(9.2,r+.6),(9.2,.1)], CAL, 36, True)
        wheel_bleeder(True)
    with part('Front brake pistons', A, 'estimated', 3, 'Two piston pairs, square seals and boots', '', (0, -1, 0), 'Front brake caliper; Front brake pads'):
        for a, r in PF:
            x, z = at(0, RP_, a)
            for y, s in ((750.4, -1), (821.6, 1)):
                turn('piston', (x, y, z), Yv(s), [(0,r-5),(0,r),(5,r),(5.4,r-1.5),(7,r-1.5),(7.4,r),(24.2,r),(24.2,.1),(20,.1),(20,r-5),(0,r-5)], CHROME, 40, True); turn('boot', (x, y+s*.6, z), Yv(s), [(0,r+.3),(0,r+2.5),(.5,r+3.0),(1.2,r+2.5),(1.6,r+2.4),(1.6,r+.3),(0,r+.3)], RUBBER, 40, True)
    pl = lambda n: fillet(np.array([at(0, 159, a) for a in np.linspace(-28, -18, 4)]+[at(0, 169, a) for a in np.linspace(-17, -10, 4)]+[at(0, 158, a) for a in np.linspace(-9, 9, 6)]+[at(0, 169, a) for a in np.linspace(10, 17, 4)]+[at(0, 159, a) for a in np.linspace(18, 28, 4)]+[at(0, 102, a) for a in np.linspace(28, -28, 15)]), 3, 3)
    lin = [fillet(sec(0, 104, 154, *q), 3, 3) for q in ((-26.7, -.8), (.8, 26.7))]; ph = [ring(at(0, RPIN, a), 3.9, 12) for a in PIN]
    with part('Front brake pads', A, 'published', 12, '2 pins and a clip', '', (.9, 0, .5), 'Front pad pins and clip'):
        for (l0, l1), (p0, p1) in (((FI-11.8, FI-.3), (FI-17.5, FI-11.8)), ((FO+.3, FO+11.8), (FO+11.8, FO+17.5))): [slab('lining', l, [], l0, l1, LINING, 1) for l in lin]; slab('back plate', pl(0), ph, p0, p1, DARK, .8)
    slots = [fillet(sec(0, 111, 148, a-1.6, a+1.6, 3), 1.6, 3) for a in (-21, -14, -7, 0, 7, 14, 21)]
    with part('Front pad shims and retainers', A, 'estimated', 12, 'pad retainer clips', '', (.9, 0, .5), 'Front pad pins and clip'):
        for y0, y1, y2, y3 in ((751.3, 752.4, 750.5, 751.2), (819.6, 820.7, 820.8, 821.5)):
            slab('shim', pl(0), ph+slots, y0, y1, BLACK); slab('retainer', pl(0), ph+[ring(at(0, RP_, a), r*.55, 24) for a, r in PF], y2, y3, CHROME)
            direction=-1 if y2<780 else 1
            for a,r in PF:
                x,z=at(0,RP_,a)
                for angle in (0,120,240):
                    u=math.cos(D(angle)); w=math.sin(D(angle))
                    p=(x+u*(r-6.9), (y2+y3)/2, z+w*(r-6.9))
                    tube('retainer tab',[p,(p[0]+u*.8,p[1]+direction*2,p[2]+w*.8),(p[0]+u*.4,p[1]+direction*3.8,p[2]+w*.4)],.55,CHROME,G,8,True)
    with part('Front pad pins and clip', A, 'estimated', 12, 'clip', '', (0, 1, 0), 'Front wheel and tire'):
        for a in PIN:
            x,z=at(0,RPIN,a)
            turn('pad pin',(x,705,z),Yv(),[(0,.1),(0,2.6),(1.2,3.2),(147.6,3.2),(147.6,5.2),(150.1,5.2),(150.1,.1)],CHROME,16,True)
            # Each spring engages a pin and bears against both pad ears.
            u = -1 if a<0 else 1
            for y in (755,817):
                edge=at(0,159.7,a+u*8.5)
                tube('leaf tab',[(edge[0],y,edge[1]),(x-4,y,z+u*12),(x+2,y,z+u*3),(x+4.5,y,z),(x+2.5,y,z-u*3.5)],.8,CHROME,G,8,True)
            tube('retainer clip',[(x+4.5,755,z),(x+6,762,z-u*3),(x+9,786,z-u*1.5),(x+6,810,z-u*3),(x+4.5,817,z)],1.0,CHROME,G,8,True)
        x,z=at(0,RPIN,PIN[0])
        _,zt=at(0,RPIN,PIN[1])
        tube('wire clip',[(x-6,708,z),(x+6,708,z),(x+8,708,z+6),(x+1,708,HUB-13),(x+6,708,HUB),(x+1,708,HUB+13),(x+8,708,zt-6),(x+6,708,zt),(x-6,708,zt)],1.02,CHROME,G,9,True)
def spindle():
    """the hollow shaft of the knuckle that carries the hub bearings, and the ears for the caliper (called from lc_frame)"""
    import lc_hubs
    lc_hubs.spindle_core()
    for a in CBF:
        x,z=at(0,109,a)
        tube('caliper lug',[(42,742,HUB+(z-HUB)*.62),(66,709,HUB+(z-HUB)*.91),(x-15,704,HUB+(z-HUB)*.97)], [16,12,8], DARK,G,12,True)
        turn('caliper eye',(x,697,z),Yv(),[(0,7.4),(0,15.5),(14.8,15.5),(14.8,7.4)],DARK,32,True)
    f=np.array([math.cos(D(115)),0,math.sin(D(115))])
    g=np.array([f[2],0,-f[0]])
    center=np.array([0.,709,HUB])
    turn('speed pickup boss',center+f*61,f,[(0,7.9),(0,10.8),(19,10.8),(19,7.9)],DARK,22,True)
    turn('speed pickup lug',center+f*61-g*18,f,[(0,3.2),(0,7.5),(19,7.5),(19,3.2)],DARK,16,True)
    tube('speed pickup root',[center+f*67-g*18,center+f*67-g*18+[0,18,0]],6.9,DARK,G,12,True)
    turn('brake hose boss',(22,671.5,550),Yv(),[(0,4.4),(0,9.4),(27.5,9.4),(27.5,4.4)],DARK,20,True)
# ================================================================ rear wheel brake
CA = 165.; PRr, RPr = 24.0, 144; SP, RSP = 27.5, 152; TB, RTB = 27.5, 104      # caliper direction, piston, sliding pins, torque plate bolts
def rear():
    cx = RAX; out = (0, 1, 0); S = lambda r0, r1, a0, a1, n=None: sec(cx, r0, r1, CA+a0, CA+a1, n); Q = lambda r, a: at(cx, r, CA+a)
    with part('Rear brake disc', A, 'published', 10, 'held by the wheel', '', out, 'Rear brake caliper; Rear caliper torque plate'):
        rotor_plate('disc', [(115,RI),(163,RI),(164.7,RI+1.5),(164.7,RI+5.6),(127,RI+5.6),(127,RO-5.6),(164.7,RO-5.6),(164.7,RO-1.5),(163,RO),(125,RO),(123,RO+2),(123,YR-3.5),(119.5,YR-.32),(113,YR-.12),(112,YR-.06),(112,YR-8),(115,YR-8),(115,RI)], cx, seg=96); fan('vanes', cx, 128.6, 162, RI+5.4, RO-5.4, 48, 1.8, HAT)
        access=at(cx,97.9,266.7)
        slab('hat',ring((cx,HUB),112.6,80),[ring((cx,HUB),55.25,52)]+[ring((cx+x,HUB+z),8.3,20) for x,z in LUG]+[ring(access,8.0,26)],YR-8,YR-.06,HAT)
        x,z=access
        turn('hole plug',(x,YR-8.9,z),Yv(),[(0,.1),(0,8.8),(1.1,8.8),(1.1,7.9),(8.7,7.9),(8.7,.1)],RUBBER,26,True)
    with part('Rear axle hub', 'Wheels', 'estimated', 10, 'axle shaft, 4 nuts at the bearing case', '', out, 'Rear brake disc'):
        # The reduced part of the shaft ends just inboard of this flange.
        lathe_('flange',[(.1,742),(23.9,742),(23.9,790.8),(30.8,791.5),(30.8,801.5),
                         (37.8,806),(40,838),(43,840.5),(54.5,842.1),(54.5,YR+9),
                         (52,YR+11),(46.8,YR+11),(44,YR+8),(44,853),(38,850),(12,850),(8,853),(.1,853)],CAST,cx)
        access_holes=[ring(at(cx,71,126+i*72),8.6,20) for i in range(5)]
        slab('axle flange',ring((cx,HUB),88.6,80),[ring((cx,HUB),54.45,72)]+access_holes+[ring((cx+x,HUB+z),6.8,20) for x,z in LUG],842.1,YR-8.05,AXLE,.5)
        lathe_('pilot lip',[(46.8,YR+11),(52,YR+11),(52,YR+11.2),(46.8,YR+11.2)],AXLE,cx)
        studs(cx,837.05,910)
        lathe_('bearing land',[(17.2,688),(19,688),(22.45,694),(22.45,728.3),(21.7,728.4),
                                (21.7,731.5),(23.9,731.5),(23.9,741.95),(17.2,741.95),(17.2,688)],STEEL,cx)
        lathe_('inner retainer',[(22.6,695),(27.8,695),(28.8,696),(28.8,705),(27.8,706),(22.6,706),(22.6,695)],STEEL,cx)
        lathe_('ABS speed sensor rotor',[(22.625,707),(27.8,707),(27.8,723),(25.5,723),(25.5,727.7),
                                         (22.625,727.7),(22.625,707)],STEEL,cx,seg=96)
        for i in range(48):
            a=7.5*i
            z0=HUB
            prism('ABS tooth',sec(cx,27.6,30,a-1.9,a+1.9,3),709,721,STEEL,G,.12,True)
        slab('snap ring',sec(cx,21.8,26,8,352,64),[],728.8,731,STEEL)
        lathe_('retainer',[(24,732),(29.5,732),(29.5,743),(24,743),(24,732)],STEEL,cx)
        lathe_('plate washer',[(24,743.2),(33,743.2),(33,746.2),(24,746.2),(24,743.2)],STEEL,cx)
        lathe_('bearing inner race',[(24,746.4),(29.6,746.4),(30.1,749),(28.2,757),(30.1,765),(30.1,771),
                                      (28.2,779),(30.1,787),(29.6,790.4),(24,790.4),(24,746.4)],CHROME,cx)
        for yb in (757,779):
            for a in np.linspace(0,360,14,endpoint=False):
                x,z=at(cx,34.9,a)
                turn('bearing ball',(x,yb,z),Yv(),[(6.5*math.cos(t),max(.1,6.5*math.sin(t))) for t in np.linspace(math.pi,0,10)],CHROME,12,True)
        holes=[ring((cx+x,HUB+z),7.3,18) for x,z in LUG]+access_holes
        slab('gasket',ring((cx,HUB),86,64),[ring((cx,HUB),44,40)]+holes,841.7,842,RUBBER)
        slab('oil deflector',ring((cx,HUB),86,64),[ring((cx,HUB),44,40)]+holes,840.1,841.6,STEEL)
        lathe_('deflector lip',[(43,829),(45,829),(49,833),(50,840.4),(49,840.4),(47,834),(43,830),(43,829)],STEEL,cx)
    with part('Rear brake backing plate', A, 'estimated', 12, 'Four pressed studs in the bearing case', '123 at the axle housing', (0, -1, 0), 'Rear axle hub; Parking brake shoes'):
        a0, a1 = CA+36-360, CA-36
        center=np.array(at(cx,94,230))
        bolt_centers=[center+s*np.array([-14.,11.8]) for s in (-1,1)]
        clearances=[ring(center,9,24)]+[ring(b,3.45,18) for b in bolt_centers]
        clearances.extend([ring(at(cx,98,a),2.5,12) for a in (0,180)])
        clearances.extend([ring(at(cx,64,a),6.45,20) for a in (55,125,235,305)])
        slab('plate',ring((cx,HUB),112,72),[ring((cx,HUB),49.8,54)]+clearances,767.4,769.4,SHIELD)
        slab('dust shield', np.vstack([[at(cx, 160, a) for a in np.linspace(a0, a1, 70)], [at(cx, 108, a) for a in np.linspace(a1, a0, 60)]]), [], 762, 763.4, SHIELD); lathe_('step', [(108,763.4),(112,767.4),(112,769.4),(106.6,763.4),(108,763.4)], SHIELD, cx)
        # Swaged lip and shallow stiffening ribs of the stamped shield.
        slab('rim',sec(cx,157,160,a0,a1,76),[],763.35,764.35,HAT,.4)
        for a in (-127,-66,5,65,112):
            rib=fillet(sec(cx,114,151,a-3,a+3,5),2.4,3)
            slab('stamp',rib,[],763.35,764.15,HAT,.35)
        x, z = at(cx, 98, 90); turn('anchor pin', (x, 768, z), Yv(), [(0,.1),(0,15),(4,15),(4,9),(56,9),(56,12),(57.5,12),(57.5,.1)], STEEL, 22, True)
        # The case stays against the backing plate. Serrated stud heads are
        # visible inside the drum and the nuts are inboard at the housing.
        lathe_('bearing case',[(44.7,746),(47.1,746),(47.1,762),(45.9,762),(45.9,765),(47.2,765),
                               (47.2,770),(52,770),(52,793),(48,795),(48,800),(45.5,800),(45.5,790.7),
                               (44.7,790.7),(44.7,746)],CAST,cx)
        lathe_('O-ring',[(46,762.2),(47.4,762.6),(47.6,763.7),(47.1,764.6),(46,764.8),(46,762.2)],RUBBER,cx)
        lathe_('bearing outer race',[(39,746.4),(44.5,746.4),(44.5,790.4),(39,790.4),(41.9,779),
                                      (39,771),(39,765),(41.9,757),(39,746.4)],CHROME,cx)
        lathe_('outer oil seal',[(31.1,792),(45.3,792),(45.3,799),(38,799),(35,797),(31.1,799),(31.1,792)],RUBBER,cx)
        lathe_('axle oil seal',[(29,696),(34.3,696),(34.3,705),(32.2,705),(29,701),(29,696)],RUBBER,cx)
        for a in (55,125,235,305):
            x,z=at(cx,64,a)
            slab('case ear',fillet(sec(cx,48,78,a-14,a+14),4,3),[ring((x,z),6.4,16)],769.8,777,CAST,.6)
            turn('serration bolt',(x,744,z),Yv(),[(0,.1),(0,5.7),(21,5.7),(21,6.2),(33.2,6.2),(33.2,9.1),(37,9.1),(37,.1)],STEEL,18,True)
            turn('flange nut',(x,748,z),Yv(),[(0,5.8),(0,10),(8,10),(8,11),(9.7,11),(9.7,5.8)],STEEL,6,True)
    shoe = lambda a: (a+6, a+134)
    with part('Parking brake shoes', A, 'published', 12, 'hold-down springs and return springs', '', out, 'Rear brake disc; Parking brake shoe springs'):
        for c in (0, 180):
            slab('lining', sec(cx, 110.6, 114.6, c-52, c+52, 40), [], 798, 843, LINING, .6); slab('shoe rim', sec(cx, 108.5, 110.6, c-66, c+66, 48), [], 797, 844, SHOE)
            x,z=at(cx,98,c)
            web=fillet(np.vstack([[at(cx,108.6,c+a) for a in np.linspace(-67,67,48)],[at(cx,91-6*math.sin(D(abs(a))),c+a) for a in np.linspace(67,-67,40)]]),3,3)
            eyes = [ring((x,z),4.5,14),ring(at(cx,98,c+(47 if c==0 else -47)),2.35,14),ring(at(cx,96,c+(-51 if c==0 else 51)),2,14)]
            if c: eyes.append(ring(at(cx,95,118),4.8,18))
            slab('web',web,eyes,819,823,SHOE)
            sign=1 if c==0 else -1
            amap=lambda pts: [(cx+sign*d,HUB+h) for d,h in pts]
            slab('anchor tab',fillet(np.array(amap([(9.3,104),(9.3,92),(46,80),(48,94)])),2,3),[],819,823,SHOE)
            slab('adjuster tab',fillet(np.array(amap([(34.5,-99),(34.5,-89),(45,-79),(49,-92)])),1.5,3),[],819,823,SHOE)
    with part('Parking brake shoe strut and adjuster', A, 'estimated', 15, 'held by the shoes', '', out, 'Rear brake disc; Parking brake shoe springs'):
        z = HUB+70; slab('strut', fillet(np.array([(cx-46,z-6),(cx-46,z+2),(cx-34,z+9),(cx+34,z+9),(cx+46,z+2),(cx+46,z-6),(cx+30,z-8),(cx-30,z-8)]), 3, 3), [], 813, 817, CLIP, 1); coil('strut spring', (cx+12,813,z+11), (cx+34,813,z+10), 4.0, .8, 6, SPRING, True, False)
        z = HUB-96; turn('adjuster', (cx-34, 821, z), (1, 0, 0), [(0,.1),(0,5),(8,5),(8,7.5),(26,7.5),(26,14),(31,14),(31,6),(48,6),(48,8),(60,8),(60,5),(68,5),(68,.1)], CLIP, 20, True); fan_ = [box('tooth', (cx-8, 821+13.2*math.cos(t)-1.4, z+13.2*math.sin(t)-1.4), (cx-3, 821+13.2*math.cos(t)+1.4, z+13.2*math.sin(t)+1.4), SHOE, G, 0, True) for t in np.linspace(0, TAU, 14, endpoint=False)]
    with part('Parking brake shoe springs', A, 'estimated', 15, 'hooked in the shoes', '', out, 'Rear brake disc'):
        for sign in (-1,1):
            a=at(cx,94,90+sign*7)
            b=at(cx,98,90+sign*43)
            coil('return spring',(a[0],831,a[1]+4),(b[0],831,b[1]),4.2,1.0,9,SPRING,True)
            tube('shoe hook',[(b[0],831,b[1]),(b[0],825,b[1]),(b[0],819,b[1]),(b[0]+sign*3,817,b[1]+1)],.92,SPRING,G,8,True)
            tube('anchor hook',[(a[0],831,a[1]+4),(cx-sign*1.5,830,HUB+95),(cx+sign*4,827,HUB+90),(a[0],825,a[1])],.92,SPRING,G,8,True)
        a,b=at(cx,96,231),at(cx,96,309)
        coil('tension spring',(a[0],830,a[1]),(b[0],830,b[1]),4.4,1.1,14,SPRING,True)
        for x,z in (a,b):tube('spring hook',[(x,830,z),(x,819,z),(x+3,817,z)],1,SPRING,G,8,True)
        # Rear-shoe anti-chatter spring and retaining hook.
        a,b=at(cx,98,33),at(cx,98,23)
        coil('shoe tension spring',(a[0],779,a[1]),(b[0],818,b[1]),3.4,.9,8,SPRING,True)
        tube('retaining spring',[(a[0],779,a[1]),(a[0],771,a[1]),(a[0]+5,770,a[1]-3)],1,SPRING,G,8,True)
        for c in (0, 180): x, z = at(cx, 98, c); coil('hold-down spring', (x, 825, z), (x, 838, z), 7, 1.1, 4, SPRING, True, False); turn('cup', (x, 838.6, z), Yv(), [(0,.1),(0,10),(2,10),(4,5),(4,.1)], CLIP, 18, True); turn('pin', (x, 766, z), Yv(), [(0,.1),(0,6),(1.3,6),(1.3,2),(77,2),(77,.1)], SPRING, 10, True); turn('inner cup', (x, 823.3, z), Yv(), [(0,2.4),(0,10),(1.4,10),(1.4,2.4),(0,2.4)], SPRING, 18, True)
        for a in (0,180):
            x,z=at(cx,98,a)
            turn('cup lip',(x,840,z),Yv(),[(0,8.4),(0,9.9),(1.1,9.9),(1.1,8.4)],HAT,20,True)
            box('pin head',(x-4.2,842.7,z-1.15),(x+4.2,844.1,z+1.15),LINK,G,.35,True)
    with part('Parking brake shoe lever', A, 'estimated', 15, 'pin and C-washer', '', out, 'Parking brake shoes'):
        profile = np.vstack([[at(cx,103,a) for a in np.linspace(114,223,32)], [at(cx,99,233), at(cx,88,234)], [at(cx,78.5,a) for a in np.linspace(226,114,32)]])
        x,z=at(cx,95,118)
        slab('lever',fillet(profile,3,3),[ring((x,z),4.6,20),ring(at(cx,94,230),2.9,14)],807,811,LINK,.6)
        turn('pivot pin',(x,804,z),Yv(),[(0,.1),(0,4.2),(19.2,4.2),(19.2,5.8),(21,5.8),(21,.1)],CLIP,18,True)
        turn('lever shim',(x,806.25,z),Yv(),[(0,4.4),(0,7),(.55,7),(.55,4.4)],BRASS,18,True)
        slab('C washer',sec(x,3.95,7.0,34,326,24)+[0,z-HUB],[],804.9,806.1,LINK)
    with part('Parking brake bellcrank',A,'estimated',20,'Bracket bolts and stopper locknut','bracket 13, locknut 5.4',(0,-1,0)):
        # RM0000018DZ000X and 8E1000X. Slotted mounting plate, a
        # through pin with C-washer at the pivot and a separate cable pin.
        x,z=center
        t=np.array([.76604444,-.64278761])
        s=np.array([.64278761,.76604444])
        profile=np.array([center+t*u+s*v for u,v in
                  ((-25,-7),(-19,-9.6),(0,-11.8),(19,-9.6),(25,-7),
                   (25,7),(19,9.6),(0,12),(-19,9.6),(-25,7))])
        slab('bracket',fillet(profile,5,4),[ring(center,8.1)]+
             [ring(b,3.3,18) for b in bolt_centers],763.5,767.04,STEEL,.5)
        for u,v in bolt_centers:
            bolt((u,769.76,v),6,'y',1,G,CLIP,'bolt',True)
            turn('shank',(u,760.4,v),Yv(),[(0,.1),(0,2.8),(9.4,2.8),(9.4,.1)],STEEL,14,True)
            turn('collar',(u,760.6,v),Yv(),[(0,3.15),(0,5.3),(3,5.3),(3,3.15)],STEEL,18,True)
        for sign in (-1,1):
            ears=np.array([(-20,741),(-6,741),(-5,752),(-5,764),(-9,764),(-18,756)])+[x,0]
            if sign<0:ears[3:5,0]+=3
            y0,y1=sorted((z+sign*7.5,z+sign*10.3))
            slab('pivot ear',fillet(ears,3,3),[ring((x-13,748),4.25,18)],y0,y1,STEEL,.65,horizontal=True)
        def clip(p,r0,r1,h):
            poly=np.vstack([ring(p,r1,30)[2:-1],ring(p,r0,30)[2:-1][::-1]])
            slab('retaining clip',poly,[],h,h+1.18,BRASS,.12,horizontal=True)
        def pin(p,r,h):
            turn('pin',(*p,z+h),(0,0,-1),[(-2.2,.1),(-2.2,r+1.9),(-1.8,r+2.3),(0,r+2.3),
                 (0,r),(2*h,r),(2*h,r-.55),(2*h+1.6,r-.55),
                 (2*h+1.6,r),(2*h+2.8,r),(2*h+3.2,r-.45),(2*h+3.2,.1)],CLIP,20,True)
            clip(p,r-.32,r+2,z-h-1.4)
        pin((x-13,748),3.86,10.65)
        pin((x-41,716),3.27,8.25)
        arm=np.array([(-48,715),(-43,708.5),(-37,709),(-31,715),(-15,718),
                      (-11,721),(-10,735),(-2,741),(5,746),(5,753),(-7,756),
                      (-16,755),(-21,750),(-24,730),(-30,725),(-44,723)])+[x,0]
        slab('bellcrank',fillet(arm,3.3,4),[ring((x-41,716),3.7,18),ring((x-13,748),4.2,18)],
             z-4.8,z+4.8,LINK,.85,horizontal=True)
        turn('pivot bush',(x-13,748,z-7.2),(0,0,1),[(0,4.1),(0,6.3),(14.4,6.3),(14.4,4.1)],LINK,20,True)
        turn('boot',(x-10.6,742.8,z),(.51,1,0),[(0,4.4),(0,8.4),(3,10.1),(7,8.1),
             (11,10.3),(14,8),(18,10.4),(20,8.3),(23,8.7),(23,4.4)],RUBBER,26,True)
        pipe('short brake wire',[(x-2,750,z),(x,770,z),(x+1,791,z),(x,808,z)],2.4,STEEL,G,10,True,4)
        turn('wire end',(x,801,z),Yv(),[(0,.1),(0,5),(5,5),(5,.1)],BRASS,14,True)
        turn('stopper adjuster',(x-18,714,z),Yv(),[(0,.1),(0,5.6),(3.5,5.6),(3.5,2.85),
             (23,2.85),(23,4.2),(25,4.2),(25,.1)],CLIP,16,True)
        nut((x-18,731,z),Yv(),4.6,5.5,STEEL,True,'stopper lock nut')
        for sign in (-1,1):
            coil('bellcrank spring',(x-31,721,z+sign*4),(x-18,752,z+sign*9),3,.76,9,SPRING,True)
    # sliding caliper on its torque plate
    with part('Rear caliper torque plate', A, 'estimated', 12, '2 bolts to the axle', '103', out, 'Rear brake caliper; Rear brake pads'):
        for s in (-1, 1):
            q = lambda a, b: sorted((s*a, s*b)); hp = ring(Q(RSP, s*SP), 5.6, 18); hb = ring(Q(RTB, s*TB), 7.2, 18)
            slab('inner arm', fillet(S(92, 174, *q(21.8, 35)), 6, 4), [hp, hb], 746.4, 764, TORQUE_PLATE, 2); slab('bridge', fillet(S(167.6, 178, *q(21.8, 33)), 3, 3), [], 763, 789, TORQUE_PLATE, 1.5); slab('outer arm', fillet(S(127, 178, *q(21.8, 32)), 6, 4), [], 788, 801.5, TORQUE_PLATE, 2)
            x, z = Q(RTB, s*TB); turn('bolt', (x, 722, z), Yv(), [(0,.1),(0,10.5),(8,10.5),(8,13),(11,13),(11,6.8),(40,6.8),(40,.1)], STEEL, 18, True)
        slab('tie bar', S(94, 106, -23, 23), [], 748, 758, TORQUE_PLATE, 2)
    ear = lambda s: [ring(Q(RSP, s*SP), 5.2, 16)]
    out_ = fillet(np.vstack([[Q(178, a) for a in np.linspace(-17, 17, 12)], [Q(115, a) for a in np.linspace(17, -17, 12)]]), 8, 4)
    with part('Rear brake caliper', A, 'estimated', 12, '2 bolts to the sliding pins', '26', out, 'Rear wheel and tire'):
        # A square-section piston seal sits in the casting, separately
        # from the outer dust boot. Bridge scallop clears the boot lip.
        x,z=Q(RPr,0)
        r=PRr
        slab('housing',out_,[ring((x,z),r+3.25,44)],715,741.5,CAL)
        slab('housing back',out_,[],712,715,CAL,4)
        turn('bore',(x,715,z),Yv(),[(0,r+.22),(0,r+3.4),(26.5,r+3.4),(26.5,r+1.7),
             (23.3,r+1.7),(23.3,r+.22),(19.5,r+.22),(19.5,r+2.9),
             (15,r+2.9),(15,r+.22)],CALRIB,44,True)
        turn('cylinder',(x,700,z),Yv(),[(0,.1),(0,r-6),(5,r+1),(12.5,r+4),(12.5,.1)],CAL,40,True)
        def inboard(a):
            c=RPr*math.cos(D(a))
            h=RPr*math.sin(D(a))
            return Q(max(168.4,c+math.sqrt(max(0,(r+4.65)**2-h*h))),a)
        bridge=np.array([Q(185,a) for a in np.linspace(-17,17,21)]+
                        [inboard(a) for a in np.linspace(17,-17,35)])
        slab('bridge',fillet(bridge,3,4),[ring(Q(178.8,0),4.65,20)],724,826,CAL,2)
        fg = np.vstack([[Q(185, a) for a in np.linspace(-17, 17, 12)], [Q(126, a) for a in np.linspace(17, 7, 5)], [Q(148, 5.5), Q(150, 0), Q(148, -5.5)], [Q(126, a) for a in np.linspace(-7, -17, 5)]]); slab('fingers', fillet(fg, 5, 3), [], 802.8, 826, CAL, 2.5)
        for s in (-1,1):
            aa=sorted((s*10.5,s*14.5))
            slab('finger rib',fillet(S(131,179,*aa,6),2.4,3),[],825.6,827.5,CALRIB,.75)
        for s in (-1, 1): slab('ear', fillet(S(140, 164, *sorted((s*14, s*32))), 6, 4), ear(s), 722, 732, CAL, 1.5); x, z = Q(RSP, s*SP); turn('caliper bolt', (x, 712, z), Yv(), [(0,.1),(0,7.5),(6,7.5),(6,9.5),(9.6,9.5),(9.6,4.9),(20,4.9),(20,3.6),(29,3.6),(29,.1)], STEEL, 18, True)
        wheel_bleeder(False)
    with part('Rear brake piston', A, 'estimated', 12, 'press fit in the seal', '', (0, 1, 0), 'Rear brake caliper'):
        x,z=Q(RPr,0)
        r=PRr
        turn('piston',(x,745.2,z),Yv(-1),[(0,r-5),(0,r),(4,r),(4.4,r-1.5),
             (6,r-1.5),(6.4,r),(29,r),(29,.1),(24,.1),(24,r-5)],CHROME,44,True)
        turn('piston seal',(x,730.25,z),Yv(),[(0,r+.15),(0,r+2.6),(4,r+2.6),(4,r+.15)],RUBBER,44,True)
        turn('boot',(x,744.7,z),Yv(-1),[(0,r+.36),(0,r+3.55),(.55,r+4),
             (1.8,r+4),(2.7,r+3.5),(2.7,r+1.38),(5,r+1.38),(5.15,r-.95),
             (4.28,r-.95),(4.25,r+.36)],RUBBER,44,True)
        path=[(x+(r+3)*math.cos(a),742.15,z+(r+3)*math.sin(a))
              for a in np.linspace(.08,TAU-.08,64)]
        tube('set ring',path,.56,CLIP,G,7,True)
    with part('Rear caliper sliding pins', A, 'estimated', 12, 'caliper bolts', '26', (0, -1, 0), 'Rear brake caliper'):
        for s in (-1,1):
            x,z=Q(RSP,s*SP)
            # Lower pin has the additional damper bushing on plate C115185.
            shape=[(11.2,.1),(11.2,3.94),(0,3.94),(0,8),(4,8),(4,5.2)]
            if s==1:
                shape.extend([(19.6,5.2),(19.6,4.2),(28.5,4.2),(28.5,5.2)])
                turn('bushing',(x,752.3,z),Yv(),[(0,4.32),(0,5.31),(8.3,5.31),(8.3,4.32)],RUBBER,22,True)
            shape.extend([(30,5.2),(30,.1)])
            turn('pin',(x,732.4,z),Yv(),shape,STEEL,22,True)
            turn('boot',(x,737,z),Yv(),[(0,5.6),(0,9),(3,11),(6,8.6),
                 (9.2,11),(9.2,5.6)],RUBBER,20,True)
    ear2 = lambda y: fillet(np.vstack([[Q(164, a) for a in np.linspace(-19.2, 19.2, 9)], [Q(155, 21.4), Q(139, 21.4)], [Q(126.5, a) for a in np.linspace(19.2, -19.2, 9)], [Q(139, -21.4), Q(155, -21.4)]]), 2.5, 3); lr = fillet(S(127.5, 162.5, -19.2, 19.2), 3, 3)
    with part('Rear brake pads', A, 'published', 12, 'held by the caliper', '', (-.9, 0, .4), 'Rear brake caliper'):
        for (l0, l1), (p0, p1) in (((RI-12.3, RI-.3), (RI-17.5, RI-12.3)), ((RO+.3, RO+12.3), (RO+12.3, RO+17.5))): slab('lining', lr, [], l0, l1, LINING, 1); slab('back plate', ear2(0), [], p0, p1, DARK, .8)
        # Narrow folded wear indicator at the leading edge of the inner pad.
        r1=Q(147,-18)
        r2=Q(142,-20)
        tube('wear indicator',[(r1[0],749,r1[1]),(r2[0],748,r2[1]),(r2[0],762,r2[1])],.85,STEEL,G,8,True,(.65,1.9))
    with part('Rear pad shims and support plates', A, 'estimated', 12, 'clipped to the pads', '', (-.9, 0, .4), 'Rear brake caliper'):
        sl = [fillet(S(132, 156, a-1.7, a+1.7, 3), 1.7, 3) for a in (-11, -5.5, 5.5, 11)]
        for a, b, c, d in ((746.5,747.4,745.5,746.4), (800.6,801.5,801.6,802.5)): slab('inner shim', ear2(0), sl, a, b, CHROME); slab('shim', ear2(0), [], c, d, BLACK)
        for s in (-1, 1): [slab('support plate', S(137, 157, *sorted((s*21.45, s*21.68))), [], a, b, CHROME) for a, b in ((746, 756.5), (791, 801))]
def axle_ears():
    """ears on the axle for the torque plate (called from lc_frame)"""
    for s in (-1, 1):
        x,z=at(RAX,RTB,CA+s*TB)
        outer=fillet(sec(RAX,66,122,*sorted((CA+s*19,CA+s*36))),8,4)
        # Both weldments belong to the single axle housing. Mirroring a
        # nested mesh here would create two phantom housing part names.
        for start,end in ((733.4,746),(-746,-733.4)):
            slab('caliper ear',outer,[ring((x,z),7.2,18)],start,end,BLACK,2,False)
# ================================================================ booster, reservoir, pump, accumulator, pedal
BY, BZ = 330., 985.
from lc_mat import mat as newmat
ACCU = newmat('Accumulator gold', (150,120,62), .6, .45)
import lc_brake_pipes as hydraulic
PORT = hydraulic.PORT
def booster():
    # RM0000019ZC000X plate 2, RM0000019ZE000X and RM0000019ZF000X.
    # Service layout follows 47050-60043 views and installed US 2006 images.
    # Bracket shimming, reservoir level and pressure are not modeled.
    import lc_underhood as service
    from lc_plenum import drill
    from lc_lib import curve
    from lc_lube import hollow
    V=lambda *p:np.array(p,float)
    X=(1,0,0);Z=(0,0,1)
    clean=service.CAST
    dark=service.PHOS
    lid=brake_finish('Brake cap rubber',(38,36,34),.05,.74)
    ox=brake_finish('Actuator pipe enamel',(141,56,44),.31,.44)
    can=brake_finish('Accumulator zinc',(158,144,115),.7,.4)
    cups=((428,308),(428,352),(522,334))
    def drill_z(x,y,z0,z1,r,*parts):
        drill(tube('passage',[(x,y,z0),(x,y,z1)],r,ALLOY,G,22),*parts)
    def drill_x(x0,x1,y,z,r,*parts):
        drill(tube('passage',[(x0,y,z),(x1,y,z)],r,ALLOY,G,20),*parts)
    def drill_y(x,y0,y1,z,r,*parts):
        drill(tube('passage',[(x,y0,z),(x,y1,z)],r,ALLOY,G,22),*parts)
    def stub(p,d,L,r,m):
        turn('stem',p,d,[(0,.1),(0,r),(L-1,r),(L,r-.65),(L,.1)],m,20)
    def screw(p,d):
        # Cross recess and captive broad washer on the three reservoir screws.
        turn('bearing disc',p,d,[(0,2.5),(0,5.75),(.72,5.75),(1,5.25),(1,2.5)],STEEL,22)
        obj=turn('reservoir screw',p,d,[(0,.1),(0,4.6),(2.35,4.6),
                 (3.1,3.95),(3.7,2.3),(3.7,.1)],CLIP,20)
        for k in (-1,1):
            ext=np.array([3 if k<0 else .57, .57 if k<0 else 3, 1.25])
            if d[0]:ext=ext[[2,1,0]]
            a=np.array(p)+np.array(d)*3.15
            drill(box('opening',a-ext,a+ext,ALLOY,G),obj)
        stub(p,-np.asarray(d),16.5,2.21,CLIP)
    f = (-1, 0, .3)
    with part('Brake master cylinder and booster', A, 'estimated', 40, '4 nuts, pin and clip', '15', f, 'Brake fluid reservoir'):
        turn('cylinder',(606,BY,BZ),(-1,0,0),[(0,15),(0,40),(8,40),
            (8,33),(60,33),(64,29),(150,29),(150,34),(176,34),(180,26),
            (196,26),(196,.1),(90,.1),(90,15),(0,15)],ALLOY,36)
        face=box('front block',(398,292,930),(462,374,1022),ALLOY,G,7)
        # The pressure sender threads into a recessed bore in this face.
        drill_x(396,408,360,1006,8.43,face)
        drill_x(407,415,360,1006,2.6,face)
        block=box('solenoid block',(462,300,940),(572,372,1026),ALLOY,G,5)
        for x,y in cups:
            z=1021 if x==428 else 1025
            lathe_v('grommet housing',(x,y,0),[(9.6,z),(12.6,z),(12.6,1028),
                (11.8,1029.8),(9.6,1029.8),(9.6,z)],ALLOY,G,28)
            drill_z(x,y,1013,z+4,9.59,face if x==428 else block)
        # Cast rear screw support. Both vertical screws are grouped here.
        shelf=box('rear shelf',(552,304,1015),(595,354,1020),clean,G,2)
        for y in (317,341):
            box('rib',(566,y-2,1000),(589,y+2,1016),clean,G,1.4)
            drill_z(584,y,1015.1,1022,2.73,shelf)
        box('actuator connector block',(458,372.5,926),(584,436,1034),BLACK,G,6)
        box('cover',(464,436,932),(578,442,1028),BLACK,G,3)
        service.master()
        # The front reservoir screw and front switch bracket bolt are
        # separate fasteners in the exploded assembly.
        turn('front seat',(401,313,1016),(-1,0,0),[(0,2.5),(0,7),
            (6.6,7),(7,6),(7,2.5)],ALLOY,20)
        drill_x(392,410,313,1016,2.6,face)
        turn('switch seat',(405,296,1008),(-1,0,0),[(0,3.4),(0,7.6),
                 (10,7.6),(11,6.5),(11,3.4)],clean,22)
        drill_x(390,414,296,1008,3.5,face)
        for y,z in ((314,949),(349,992),(331,1003)):
            turn('raised plug',(399,y,z),(-1,0,0),[(0,3),(0,5.6),
                 (2.4,5.6),(3.7,4.2),(3.7,3)],clean,16)
            turn('plug',(398,y,z),(-1,0,0),[(0,.1),(0,3),(2.3,3),(2.3,.1)],dark,16)
        # Rearward end of the No.1 actuator tube and two band mounts.
        turn('tube socket',(473,303,972),Yv(-1),[(0,3.52),(0,9),
            (3,9),(3.5,7.7),(3.5,3.52)],clean,22)
        for x in (403,466):
            seat=box('strap seat',(x-6,284,1011.85),(x+6,307,1024),clean,G,1.75)
            drill_y(x,282,293,1017,3.3,seat)
        bridge=box('pump support',(403,300,929.35),(460,345,934),clean,G,2)
        rear=box('rear stay',(532,276,927),(567,340,945),clean,G,3)
        drill_z(451,336,928,945,3.32,bridge,face)
        for x,y in ((544,284),(558,323)):drill_z(x,y,925,939,3.32,rear)
        drill_x(513,578,BY,BZ,15.2,block)
        hydraulic.master_outlets()
        # Cowl gasket and four studs. The threads and piston section
        # illustrate engagement only. The lock nut sets pedal height.
        mounting=box('mount plate',(599.4,284,940),(603.4,376,1030),STEEL,G,2)
        gasket=box('gasket',(603.5,284,940),(605.8,376,1030),DARK,G,.7)
        drill_x(598,607,BY,BZ,19.96,mounting,gasket)
        for a in (292,368):
            for b in (950,1020):
                drill_x(598,607,a,b,4.38,mounting,gasket)
                turn('stud',(602,a,b),X,[(0,.1),(0,3.94),(26.8,3.94),
                     (28,3.12),(28,.1)],STEEL,20)
                for x in range(612,628,2):
                    turn('thread',(x,a,b),X,[(0,3.91),(.6,4.22),
                          (1.15,3.91),(0,3.91)],CLIP,16)
        c=(0,BY,BZ)
        turn('piston',c,X,[(524,.76),(524,11),(525,13.4),(529,13.4),
             (529,11.2),(533,11.2),(533,14.6),(537,14.6),(538,10.4),
             (549,10.4),(551,14.6),(564,14.6),(565,12.1),(569,12.1),
             (570,14.6),(579,14.6),(580,12.8),(595,12.8),(597,14.4),
             (600,14.4),(600,9),(607,8.3),(609,7.2),(609,.76)],STEEL,28)
        for x in (529,565):
            turn('seal',(x,BY,BZ),X,[(0,11.33),(.14,14.72),(1,14.66),
                (1.4,13.51),(3.4,13.51),(3.6,14.65),(3.7,11.33),(0,11.33)],RUBBER,26)
        a=np.linspace(.08,TAU-.08,39)
        tube('snap ring',[(601,BY+13.7*math.sin(t),BZ-13.7*math.cos(t))
              for t in a],1,STEEL,G,8)
        # A corrugated boot covers the metal pushrod and seat.
        turn('push rod',c,X,[(607,.1),(607,7),(614,7),(617,4.83),
             (658,4.83),(659,4.1),(659,.1)],STEEL,24)
        boot=[(603.8,15.2),(603.8,19.35),(607.6,19.35),(610,17)]
        for x,r in ((611,19.3),(617,18.1),(623,17.1),(629,15.3)):
            boot.extend([(x,r-2.9),(x+1.4,r),(x+3.3,r),(x+4.9,r-2.9)])
        boot.extend([(635,9),(636,8.4),(636,5.3),(634,5.3),
                     (631,10),(611,12.8),(608,15.2),(603.8,15.2)])
        turn('bellows',c,X,boot,RUBBER,32)
        for a in range(637,650,2):
            turn('push rod thread',(a,BY,BZ),X,[(0,4.78),(.4,5.65),
                  (.9,4.78),(0,4.78)],CLIP,14)
        turn('lock nut',c,X,[(650,5.92),(650,8.3),(650.7,9),
              (655.3,9),(656,8.3),(656,5.92),(650,5.92)],STEEL,6)
        cross=box('clevis',(656,BY-13,BZ-10),(664,BY+13,BZ+10),STEEL,G,1.6)
        drill_x(655,666,BY,BZ,5.17,cross)
        for j in (-1,1):
            y=BY+j*11
            ear=box('clevis ear',(662,y-2,BZ-10),(690,y+2,BZ+10),STEEL,G,1.8)
            drill_y(680,y-3,y+3,985,5.28,ear)
        pin=tube('clevis pin',[(680,BY-17,BZ),(680,BY+17,BZ)],5,STEEL,G,20)
        drill_z(680,345,978,992,1.34,pin)
        turn('clevis pin head',(680,BY-20,BZ),Yv(),[(0,.1),(0,7.3),(3,7.3),(3,.1)],STEEL,18)
        tube('clevis retaining clip',[(673,345,991),(673,345,981),(675,345,978),
             (678,345,977),(680,345,978),(680,345,991),(682,345,993)],.92,CLIP,G,8)
    with part('Brake fluid reservoir',A,'estimated',40,'3 screws','1.7',(0,0,1)):
        # Differently shaped lower and upper molds, joined at a rolled lip.
        shell=service.MOLDED
        def ring(x0,x1,y0,y1,z):
            p=np.array([(x0,y0),(x1,y0),(x1,y1),(x0+25,y1),(x0,y1-25)],float)
            return [(x,y,z)for x,y in fillet(p,11.5,5)]
        roof=lambda x0,k,z:ring(x0+k,548-k,264+k,384-k,z)
        walls=[ring(402,547,294,371,1032.4),ring(394,552,285,379,1038),
            ring(392,556,284,382,1056),roof(388,0,1066),roof(388,0,1086),
            roof(388,-3.7,1086.5),roof(388,-3.7,1091.6),roof(388,0,1092.2),
            roof(388,.45,1139),roof(388,5.3,1146),roof(436,5.3,1146),
            roof(437,5.3,1155),roof(437,11.5,1161.5)]
        inner=[ring(405,544,297,368,1035.3),ring(397,549,288,376,1039.4),
            ring(395,553,287,379,1057),roof(388,3.4,1068),roof(388,3.4,1138),
            roof(388,7.1,1143),roof(437,7.1,1143),roof(437,7.1,1154),roof(437,13,1159.4)]
        body=loft('molded tank',walls,shell,G)
        drill(loft('void',inner,shell,G),body)
        drill_z(480,327,1158,1165,20.55,body)
        for x,y in cups:
            drill_z(x,y,1029,1041,5.05,body)
            lathe_v('socket',(x,y,1020),[(6.05,0),(8.55,0),(9.15,1.25),
               (9.15,9.9),(10.5,10),(10.6,12),(6.05,12),(6.05,0)],RUBBER,G,24)
            lathe_v('feed neck',(x,y,1018),[(5,0),(5.8,0),(5.8,14.2),(8.7,14.4),
               (8.7,15),(5,15),(5,0)],shell,G,22)
        # The front compartments have internal screens low in the
        # reservoir. Shape and mesh are schematic after 2001LC's
        # exposed reservoir on IH8MUD, thread 1319794 post 16195317.
        filter_mat=brake_finish('Integral filter mesh',(133,128,113),.57,.55)
        box('tank divider',(395,328,1035.2),(462,330,1132),shell,G,.62)
        for a,b in ((289,327),(331,373)):
            box('crosswall',(460,a,1035.2),(462,b,1128),shell,G,.63)
        box('overflow',(412,337,1035.4),(413.8,359,1112),shell,G,.72)
        box('screen rib',(412,289,1039.2),(413.6,326,1042),shell,G,.42)
        for x,y in cups:
            for d in (-1,1):
                a=(x+14*d,y-12,1037)
                b=(x+14*d+1,y+12,1039)
                box('screen edge',a,b,shell,G,.36)
            lathe_v('formed lip',(x,y,0),[(5,1035),(7,1035),(7.6,1038),
                 (7,1039),(5,1039),(5,1035)],shell,G,22)
            for u,v in ((1,0),(0,1)):
                for off in np.arange(-11.,11.1,1.45):
                    cutout=math.sqrt(max(0,7.1**2-off**2))
                    intervals=[(-12,12)] if not cutout else [(-12,-cutout),(cutout,12)]
                    for a,b in intervals:
                        tube('screen thread',[(x+t*u+v*off,y+t*v+u*off,1038.23+.12*v)
                              for t in (a,b)],.19,filter_mat,G,5)
        # The cap lifts off the raised filler neck.
        c=(480,327,1161.5)
        lathe_v('neck',c,[(20.6,-2),(24,-2),(25,0),(25,2),(23.6,2),
               (23.6,10),(25.5,10),(25.5,12),(20.6,12),(20.6,-2)],shell,G,32)
        for xx in (410,434,458,482,506,530):
            box('seam rib',(xx,381,1084),(xx+4.7,387,1094),shell,G,1.4)
        for zz in (1085.6,1091.2):
            loft('weld ridge',[roof(388,-3.95,zz),roof(388,-4.1,zz+.8),
                  roof(388,-3.5,zz+1.1)],shell,G,caps=False)
        # Two screws on the rear shelf, located by the molded ribs.
        for y in (317,341):
            foot=box('rear lug',(542,y-11,1032.18),(593,y+11,1038.6),shell,G,1.9)
            drill_z(584,y,1027,1040,2.76,foot)
            screw((584,y,1038.7),Z)
        for y in (306,329,352):
            loft('gusset',[[(547,q,1037),(590,q,1037),(580,q,1040),
                (556,q,1055),(548,q,1055)]for q in (y-1.25,y+1.25)],shell,G)
        # Separate mounting for A40 and its retaining bolt.
        foot=box('front lug',(388,307,1010),(393.9,319,1042),shell,G,1.35)
        drill_x(387,397,313,1016,2.78,foot)
        box('front web',(389,307,1032.25),(410,319,1039),shell,G,1)
        screw((387.96,313,1016),(-1,0,0))
        lug=box('switch stay',(391.2,288,1001),(393.9,305,1016),dark,G,.7)
        drill_x(387,397,296,1008,3.45,lug)
        bolt((391.1,296,1008),6,'x',-1,G,STEEL,'switch bracket bolt')
        stub((391,296,1008),X,13.3,2.88,STEEL)
        box('switch stay',(378,300,1001),(393,305,1008),dark,G,.8)
        box('switch strap',(378,300,1001),(381,310,1048),dark,G,1.1)
        box('switch flange',(378,306,1045),(385,338,1048),dark,G,.8)
        # The reservoir outlet bends down between the two line fittings.
        elbow=curve([(434,297,1045),(434,287,1045),(434,278,1043),
               (434,277,1034),(434,277,1020)],2)
        hollow('takeoff',elbow,5,7.6,shell,G,20)
        lathe_v('hose tail',(434,277,0),[(5,1000),(6.2,1000),(7.15,1002),
             (7.15,1004),(6.3,1005),(6.3,1017),(7.65,1018),(7.65,1025),
             (5,1025),(5,1000)],shell,G,24)
        for y,word in ((307,'CLOSE'),(347,'OPEN')):
            service.label(word,(451,y,1161.65),3.25,17,shell,(0,1,0),(1,0,0),G)
        service.reservoir()
    with part('Brake fluid reservoir cap',A,'estimated',30,
              'Remove by hand with pedal released','',(0,0,1)):
        lathe_v('cap',c,[(25.65,1),(28,1),(29.1,2),(29.1,13.3),(27,16),
               (24,17),(.05,17),(.05,13),(25.65,13),(25.65,1)],lid,G,40)
        lathe_v('rim',c,[(23.1,16.9),(25.3,16.3),(24.8,17.65),
               (23.4,17.65),(23.1,16.9)],DARK,G,38)
        for t in np.linspace(0,TAU,16,endpoint=False):
            frame=np.array([math.cos(t),math.sin(t),0])
            v=np.array([-frame[1],frame[0],0])
            loft('grip',[[np.array(c)+frame*r+v*a+[0,0,h]
                for r,h in ((28,1.6),(30,2.7),(30,13.2),(28,14.3))]
                for a in (-2.15,2.15)],BLACK,G)
        service.top('BRAKE',480,327,1178.72,5.5,37)
    with part('Brake booster pump motor',A,'estimated',60,
              'Two pump bolts and separate brackets','',(-.4,0,-1),
              'Brake booster pump brackets; Brake booster pump wire; Brake booster pump hose and tube'):
        # Motor barrel and spun rear cover. The elastomer collar supporting
        # the end of the motor stays with the No. 2 bracket.
        c=(0,300,893)
        barrel=lathe_x('motor',c,[(.1,442),(30,442),(33,444),(33.6,448),
              (33.6,524),(33,527),(29,533),(20,534),(18,536),
              (12,538),(7,538),(7,549),(.1,549),(.1,442)],dark,G,44)
        for x,h,r in ((444,3.3,34.1),(450,1.6,34.2),(522,2,34.1)):
            lip=lathe_x('crimp lip',c,[(32,x),(r,x+.3),(r,x+h-.3),
                (32,x+h),(32,x)],clean,G,36)
        lathe_x('rear cover',c,[(6.9,532),(26.5,532),(26,534),
              (19,536),(15,537.5),(8,538),(6.9,538),(6.9,532)],DARK,G,36)
        for t in np.linspace(math.pi*.15,TAU+math.pi*.15,7,endpoint=False):
            u=V(0,math.cos(t),math.sin(t));v=V(0,-u[2],u[1])
            loft('vent',[[V(x,300,893)+u*r+v*w for x,r in
                  ((532,23),(532.5,26),(534.5,24),(535.4,21.5))]
                  for w in (-3.5,3.5)],BLACK,G)
        for y in (279,321):
            turn('ribbed land',(533,y,893),X,[(0,.1),(0,4),(2,4),(2,2.45),
                 (3,2.25),(3,.1)],STEEL,12)
        # Machined pump body, horizontal gallery and vertical threaded socket.
        housing=box('pump',(404,268,863),(443,331.32,919),ALLOY,G,5)
        bridge=box('gallery',(408,330,877),(440,350.42,895),ALLOY,G,3)
        drill_y(512,316,346,890,14.42,barrel,lip)
        drill(box('opening',(493,332.05,883.74),(531,345,896.4),ALLOY,G),barrel,lip)
        drill_y(426,336,354,886,14.38,bridge)
        # Separate sleeves support the short replacement pump harness.
        turn('collar',(512,320,890),Yv(),[(0,14.66),(0,16),(6,16),
                (8,15.6),(8,14.66),(0,14.66)],DARK,20)
        for yy in (299,318):
            turn('cover land',(404,yy,880),(-1,0,0),[(0,.1),(0,8),
                (1.4,8),(2.1,7),(2.1,.1)],clean,22)
            turn('plug',(402,yy,880),(-1,0,0),[(0,.1),(0,5.4),
                (4,5.4),(4.4,4),(4.4,.1)],STEEL,6)
        turn('inlet',(404,284,897),(-1,0,0),[(0,4.8),(0,9.1),
             (4.8,9.1),(5.5,6.55),(18,6.55),(19,7.14),(21,7.14),
             (22,6.5),(22,4.8),(0,4.8)],ALLOY,24)
        drill_x(402,420,284,897,4.9,housing)
        for a in (411,433):
            box('web',(a,273,863),(a+4,327,865),clean,G,1)
        tube('accumulator gallery',[(429,270,892),(430,239,892),(430,228,895),
             (430,222,903),(430,222,916)],13,ALLOY,G,20)
        box('gallery rib',(416,234,888),(443,272,896),clean,G,2.4)
        turn('accumulator seat',(430,222,909),Z,[(0,8.7),(0,15),(6,16),
             (25,16),(27,18),(36,18),(37,17.4),(37,12.9),
             (22,12.9),(22,8.7),(0,8.7)],ALLOY,32)
        turn('machined rim',(430,222,943.5),Z,[(0,17.9),(0,18.2),
               (1,18.3),(2,18.2),(2,17.7),(0,17.9)],clean,28)
        turn('tube seat',(411,269,886),Yv(-1),[(0,3.1),(0,7),(7,7),
             (7,3.1),(0,3.1)],ALLOY,20)
        # Through-bore for the opposed cushions on the front bracket.
        turn('pivot',(422,267.5,916),Yv(),[(0,10.47),(0,12.8),(6,12.8),
             (8,11.4),(56,11.4),(58,12.8),(64,12.8),(64,10.47),(0,10.47)],
             clean,28)
        drill_y(422,258,343,916,10.48,housing)
        for x,y,z in ((407,322,903),(437,324,903),(439,278,870)):
            turn('end cap',(x,y,z),Z,[(0,2),(0,4.6),(1.15,4.6),(1.15,2)],STEEL,16)
    import lc_booster
    lc_booster.pump_wire()
    with part('Brake booster accumulator',A,'estimated',60,'Thread into the pump. New O-ring.','54',(0,0,1),'Brake booster pump brackets'):
        lathe_v('accumulator',(430,222,946),[(.1,.08),(14,.08),(14,6),
             (29.5,8),(33,10),(35,14),(35,60),(34,63),(32,66),(32,82),
             (34.7,88),(34.7,136),(33.2,141),(28,148),(15,151.5),
             (.1,151.5),(.1,.08)],can,G,48)
        turn('threaded stem',(430,222,933),(0,0,1),[(0,5.4),(0,11.2),(12.8,11.2),(12.8,5.4)],STEEL,20)
        for zz in range(934,943,2):
            turn('thread',(430,222,zz),(0,0,1),[(0,11.1),(.55,12.3),(1.25,11.1)],STEEL,18)
        turn('O-ring',(430,222,943.2),(0,0,1),[(0,11.28),(.3,12),(1.5,12.5),(2.6,12),(2.9,11.28)],RUBBER,20)
        coil('silencer spring',(430,222,922),(430,222,933),4.5,.72,6,STEEL,False,False)
        turn('silencer tube',(430,222,918),(0,0,1),[(0,2.5),(0,7.1),(2.8,7.1),(3.5,3.2),(15,3.2),(15,2.5)],STEEL,16)
        service.accumulator()
    with part('Brake booster pump brackets',A,'estimated',60,
              'Accumulator bracket, No. 1 stay and No. 2 end support','',(0,-1,-.3)):
        # The central strap locates the accumulator. Three pads are shown
        # with a visible gap. See Toyota step 4(f) before any service.
        def strap(r,h):
            return [(430+r*math.cos(t),222+r*math.sin(t),h)
                for t in np.linspace(2.07,7.355,56)]
        loft('accumulator band',[strap(r,z)for r,z in
             ((35.6,1010),(37.9,1010),(37.9,1026),(35.6,1026),(35.6,1010))],
             dark,G,closed=False)
        for t in (0,math.pi,math.pi*1.5):
            a=V(math.cos(t),math.sin(t),0)
            turn('cushion',V(430,222,1018)+a*33,a,[(0,.1),(0,4.6),(2,4.6),
                (2.5,3.6),(6,3.6),(6.9,5),(8.2,5),(8.2,.1)],RUBBER,20)
        for x,x0 in ((403,412),(466,448)):
            p=[(x0,252,1018),(x0,261,1018),(x,274,1018),(x,283,1018)]
            tube('band arm',p,5.6,dark,G,12,False,(.3,1.38),up=(0,0,1))
            flange=box('band ear',(x-7,280,1010),(x+7,283.82,1024),dark,G,.8)
            drill_y(x,278,286,1017,3.31,flange)
            bolt((x,279.92,1017),6,'y',-1,G,STEEL,'strap bolt')
            stub((x,280,1017),Yv(),11.8,2.88,STEEL)
        # Folded loom tab on the inboard side of the strap.
        box('loom tab',(420,176,1012),(432,179,1052),dark,G,.8)
        box('loom foot',(420,176,1014),(432,186,1020),dark,G,.8)
        for z in (1033,1041,1049):
            box('retainer',(420,167,z-1.55),(432,177,z+1.55),BLACK,G,.6)
        # No. 1 stay. The long sleeve spans two shouldered rubber bushes.
        c=V(422,0,916)
        turn('sleeve',c,Yv(),[(277.6,3.58),(277.6,5.86),(321.4,5.86),
                (321.4,3.58),(277.6,3.58)],STEEL,24)
        for y,sg in ((267.5,1),(331.5,-1)):
            q=c+V(0,y,0)
            d=Yv(sg)
            turn('cushion',q,d,[(-4,5.98),(-4,11),(-.2,11),(-.2,10),
                 (10,10),(10,5.98),(-4,5.98)],RUBBER,24)
            turn('collar',q,d,[(-4,3.58),(-4,5.86),(10,5.86),
                 (10,3.58),(-4,3.58)],CLIP,22)
            turn('washer face',q,d,[(-5.45,3.58),(-5.45,10.45),
                 (-4,10.45),(-4,3.58),(-5.45,3.58)],STEEL,24)
            y0=y-6.95*sg
            ear=box('stay',(412,y0-1.3,906),(430,y0+1.3,926),dark,G,1.3)
            drill_y(422,y0-3,y0+3,916,3.6,ear)
            bolt((422,y0-1.31*sg,916),6,'y',-sg,G,STEEL,'pump bolt')
            stub((422,y0-1.31*sg,916),d,17,2.94,STEEL)
            box('stay end',(427,y0-1.25,916),(442,y0+1.25,927.5),dark,G,1)
        box('stay crown',(434,259.4,926.3),(441,339.6,929.14),dark,G,.9)
        pad=box('foot',(434,328,925.8),(460,344,929.24),dark,G,.85)
        drill_z(451,336,924,931,3.28,pad)
        bolt((451,336,925.75),6,'z',-1,G,STEEL,'stay bolt')
        stub((451,336,925.8),Z,15.5,2.9,STEEL)
        # No. 2 bracket. The central pin locates in a rubber cushion.
        turn('end cushion',(539,300,893),X,[(0,7.3),(0,14),(3,14),
             (4,11.7),(8.5,11.7),(9.2,14),(12,14),(12,7.3),(0,7.3)],RUBBER,24)
        wall=box('rear flange',(543,283,877),(547,318,925),dark,G,2)
        drill_x(542,548,300,893,12.03,wall)
        for x,y in ((544,284),(558,323)):
            tab=box('bracket foot',(x-9,y-8,923),(x+9,y+8,926.8),dark,G,1.2)
            drill_z(x,y,922,928,3.28,tab)
            bolt((x,y,922.94),6,'z',-1,G,STEEL,'bracket bolt')
            stub((x,y,923),Z,14.45,2.9,STEEL)
            box('web',(min(x,545),min(y,300),916),(max(x,545),max(y,300),924),
                dark,G,.85)
    with part('Brake booster pump hose and tube', A, 'estimated', 60, 'hose clamps, flare nuts', '15', (-1, 0, 0)):
        # Molded reservoir hose around the pump body, with one clamp
        # close to each barb. Keep the spring ears clear of both line ports.
        p=[(398,284,897),(380,284,897),(366,284,901),(361,282,914),
           (362,280,932),(372,278,947),(395,277,952),(417,277,958),
           (431,277,967),(434,277,982),(434,277,998),(434,277,1016)]
        from lc_front_coolers import sleeved_hose
        sleeved_hose(curve(p,3.5),8.66,7.41,10,((-1,0,0),19),((0,0,-1),18),
            name='actuator hose',g=G)
        for a,d,u in ((V(390,284,897),V(-1,0,0),V(0,0,1)),
                      (V(434,277,1009),V(0,0,-1),V(-1,0,0))):
            turn('clamp',a,d,[(-4,8.8),(-4,10.2),(4,10.2),
                (4,8.8),(-4,8.8)],CLIP,24)
            for k in (-1,1):
                tube('tab',[a+u*9.6+d*k*1.4,a+u*15+d*k*2.5],1.15,
                     CLIP,G,8,False,(.85,1.75))
        # Single hard line between the pump and booster, with the service
        # loop visible at the front in the Toyota disassembly drawing.
        p=[(411,261.91,886),(411,247,886),(399,231,884),(386,222,891),
           (386,222,921),(382,226,937),(370,231,944),(358,231,934),
           (358,226,907),(360,229,890),(371,246,880),(373,280,878),
           (373,312,881),(376,325,894),(385,326,913),(394,310,922),
           (397,286,926),(417,281,933),(437,279,938),(454,270,940),
           (471,266,950),(473,269,967),(473,277,972),(473,299.4,972)]
        hollow('No. 1 actuator tube',curve(p,3),1.94,3,ox,G,18)
        for a in (p[0],p[-1]):
            turn('flare nut',a,Yv(-1),[(0,3.7),(0,6.5),(9.6,6.5),
                  (9.6,3.7),(0,3.7)],BRASS,6)
            turn('flare shoulder',a,Yv(-1),[(9.5,3.12),(9.5,5.56),
                  (11.3,5.56),(11.3,3.12)],dark,18)
    with part('Master cylinder pressure sensor', A, 'estimated', 40, 'thread', '81', (-1, 0, 0)):
        service.master_sensor()
def pedal_support():
    # RM0000018DH000X. Keep the four booster nuts on the cabin side.
    # Give the pedal support its own pushrod and stud holes so its
    # hardware survives independently when the booster is removed.
    points=[(a,b) for a in (292,368) for b in (950,1020)]
    outline=fillet(np.asarray([(284,936),(376,936),(376,1056),(284,1056)]),4,4)
    holes=[ring((BY,BZ),22,36)]+[ring(q,4.62,24) for q in points]
    foot=slab('foot',outline,holes,612.8,615.6,STEEL,.45,False,20)
    # slab is normal to vehicle Y. Orient the flange normal to vehicle X.
    for v in foot.data.vertices:v.co.x,v.co.y=v.co.y,v.co.x
    foot.data.flip_normals()
    foot.data.update()
    theta=np.arange(24)*(TAU/24)
    flat=math.cos(TAU/12)/np.cos(theta%(TAU/6)-TAU/12)
    for y,z in points:
        turn('bearing face',(615.6,y,z),(1,0,0),
             [(0,4.43),(0,8.55),(.9,8.55),(1.4,7.85),(1.4,4.43)],CLIP,24)
        profiles=[]
        for x,r in ((617,4.43),(617,7.8*flat),(623.4,7.8*flat),
                    (624,6.9*flat),(624,4.43),(617,4.43)):
            profiles.append(np.c_[np.full(24,x),y+r*np.cos(theta),z+r*np.sin(theta)])
        loft('nut',profiles,CLIP,G,caps=False)
    # Clearance notches at both rows of exposed nuts.
    for q in (292,360):
        edge=[(615.4,1056),(740,1052),(742,1012),(724,984),
              (687,947) if q==292 else (700,1000),(633,941),(633,961),
              (615.4,961),(615.4,1009),(634,1009),(634,1031),(615.4,1031)]
        holes=[ring((700,1004),6.1,22)] if q==292 else []
        slab('side',fillet(np.array(edge),3.6,4),holes,q,q+3,STEEL,.4,False)
    box('top', (615.4,292,1053),(738,363,1056),STEEL,G,1)
# the pedal: pad height 188.7 mm above the floor under it (Toyota: 183.7 to 193.7), measured square to the sloped floor
def pedal():
    from lc_cabin import zfloor, cushion, DASH as _d
    y = 330; xs = 842.; s = (zfloor(xs+5, y)-zfloor(xs-5, y))/10; n = np.array([-s, 0, 1])/math.hypot(s, 1); F0 = np.array([xs, y, zfloor(xs, y)-10]); Pd = F0+n*188.7; t = np.array([1, 0, s])/math.hypot(s, 1); PV = np.array([700., y-26, 1004]); global PEDAL; PEDAL = dict(pad=Pd, n=n)
    with part('Brake pedal', 'Pedals', 'Toyota', 25, 'pin, bushes and clip', '', (1, 0, 0)):
        c = curve([PV+[4,6,-8], PV+[60,8,-70], Pd+[-34,0,48], Pd-n*26+t*-6, Pd-n*7], 8); tube('arm', c, 6, STEEL, G, 12, False, (.7, 2.2)); turn('hub', PV-[0,8.7,0], Yv(), [(0,6.3),(0,13),(15.9,13),(15.9,6.3)], STEEL, 24)
        R=[[Pd+n*d+t*a*k+np.array([0,1,0])*b*k for a,b in fillet(np.array([(-24,-42),(24,-42),(28,42),(-28,42)],float),8,4)] for d,k in ((-7,.94),(-5,1),(1,1),(4,.95))]
        loft('pad',R,RUBBER,G)
        for yy in range(-34,35,4):
            a=Pd+n*4+np.array([0,yy,0])
            tube('pedal tread',[a-t*22,a+t*21],.81,BLACK,G,7)
        for sg in (-1,1):
            turn('pivot bush',PV+np.array([0,sg*2,0]),Yv(sg),[(0,5.2),(0,6),(7.1,6),(7.1,9.8),(8.3,9.8),(8.3,5.2)],BRASS,18)
        box('stop arm',(733,295,957),(749,319,965),STEEL,G,1.8)
        turn('switch cushion',(746,304,968),(-.75,0,-.66),[(0,.1),(0,7),(3,7),(3,4),(8,4),(8,.1)],RUBBER,16)
        coil('return spring',(757,326,1032),(742,324,954),8.6,1.2,16,STEEL)
        tube('spring tang',[(742,324,954),(743,314,954),(745,314,962)],1.2,STEEL,G,8)
    with part('Brake pedal lever and link', 'Pedals', 'estimated', 40, 'pins and clips', '', (1, 0, 0), 'Brake pedal'):
        L0 = np.array([700., y, 1034.]); [slab('lever', fillet(np.array([(L0[0]-12,L0[2]+10),(L0[0]+14,L0[2]+8),(L0[0]+16,1010),(691,BZ-7),(668,BZ-7),(668,BZ+10)]), 5, 3), [ring((680, BZ), 5.3, 14)], y+q, y+q+3, STEEL, 0, False) for q in (-5, 3)]; tube('pivot', [L0-[0,34,0], L0+[0,30,0]], 6, STEEL, G, 14); tube('link', [(708,y+9,1010),(744,y+9,962)], 5, STEEL, G, 10, False, (.6, 1.5)); [tube('link pin', [(a,y-9,b),(a,y+14,b)], 4, STEEL, G, 12) for a, b in ((708,1010),(744,962))]
    with part('Brake pedal bracket', 'Pedals', 'estimated', 40, '2 mounting bolts and 4 booster nuts', '20 and 15 respectively', (1, 0, 0), 'Brake pedal'):
        pedal_support()
        box('upper support',(740,289,1035),(753,358,1056),STEEL,G,2)
        for yy in (303,343):bolt((753,yy,1045),8,'x',1,G,STEEL,'bracket bolt')
        turn('hook',(750,326,1031),(1,0,0),[(0,.1),(0,3.5),(9,3.5),(9,.1)],STEEL,12)
        turn('pedal pivot',(700,282,1004),Yv(),[(0,.1),(0,8),(5,8),(5,5),(37,5),(37,.1)],STEEL,16)
    with part('Stop light switch', 'Pedals', 'estimated', 40, 'lock nut', '', (1, 0, 0)):
        d = np.array([-.75, 0, -.66]); o = np.array([782, y-26, 1000.]); turn('switch', o, d, [(0,.1),(0,9),(18,9),(18,7),(40,7),(40,4),(48,4),(48,.1)], BLACK, 20); turn('lock nut', o+d*24, d, [(0,7.2),(0,12),(5,12),(5,7.2),(0,7.2)], STEEL, 6); box('holder', (755, y-40, 975), (760, y-11, 1023), STEEL, G, 1); box('holder arm', (734, y-38, 1019), (760, y-11, 1023), STEEL, G, 1)
        # S5 faces the console side of the bracket. A right-angle exit
        # keeps this four-lead dash plug clear of the column reinforcement.
        from lc_engine_plugs import connector, COLOR
        box('switch cap',(773,293,995),(786,306,1009),BLACK,G,1.8)
        connector('S5','Dash wire',(780,291,1002),np.array([1,0,0]),np.array([0,0,1]),
                  (780,267,998),17,14,{1:'G-W',2:'G-R',3:'B-R',4:'R-G'},
                  depth=8,wire_radius=.88,insert_color=COLOR['L'])
def lever():
    with part('Parking brake lever', A, 'estimated', 30, '3 bolts', '', (0, 0, 1), 'Rear console box'):
        y = 82
        c = curve([(1486,y,772),(1462,96,821),(1443,96,884),(1410,96,917),(1300,96,950)],7)
        tube('lever',c,np.interp(np.linspace(0,1,len(c)),[0,.45,1],[12,9,8]),STEEL,G,14,False,(.72,1.20))
        tube('grip',[(1421,96,910),(1405,96,919),(1300,96,950),(1290,96,953)],[10,15,14,9],BLACK,G,20)
        tube('button',[(1290,96,953),(1277,96,956.8)],5,CHROME,G,14)
        for d in (0,8,16,24,32,40,48,56,64,72):
            k=(1314+d,96,946-d*.295)
            turn('grip rib',k,(1,0,-.295),[(0,13.6),(0,14.4+d*.012),(.9,14.4+d*.012),(1.5,13.6)],DARK,20)
        # The pleated seal occupies the lever recess in the console.
        loft('gaiter',[[(x+b*math.cos(t),96+w*math.sin(t),z) for t in np.linspace(0,TAU,24,endpoint=False)]
              for x,z,b,w in ((1446,896.5,49,13),(1446,898,48,12.7),(1441,899,39,10.8),
                              (1440,902,40,11.8),(1438,904,28,9.5),(1435,907,30,10.5),
                              (1434,909,17,8.8),(1430,912,18,9.4),(1427,915,11,8.3))],RUBBER,G)
        slab('base plate', fillet(np.array([(1420,744),(1511,744),(1524,750),(1543,756),(1546,770),(1510,806),(1462,812),(1424,784)]), 8, 4), [], y-17, y-14, STEEL, 0, False); a = np.linspace(20, 120, 24); slab('ratchet', np.array([(1486+(44+(3 if i % 2 else 0))*math.cos(D(q)), 772+(44+(3 if i % 2 else 0))*math.sin(D(q))) for i, q in enumerate(a)]+[(1486+30*math.cos(D(q)), 772+30*math.sin(D(q))) for q in a[::-1]]), [], y-13.6, y-10, STEEL, 0, False)
        slab('cable retractor', fillet(np.array([(1486+34*math.cos(D(q)), 768+30*math.sin(D(q))) for q in np.linspace(180, 380, 20)]+[(1486,790)]), 2, 2), [], y+13, y+19, STEEL, 0, False); turn('pivot', (1486,y-18,772), Yv(), [(0,.1),(0,7),(40,7),(40,.1)], STEEL, 16); [box('foot', (a, y-18 if a==1420 else y+1, 739), (a+26, y+24, 743), STEEL, G, 1) for a in (1420, 1514)]
        for x0,y0 in ((1430,73),(1430,96),(1529,96)):
            bolt((x0,y0,743),8,'z',1,G,STEEL,'mount bolt')
        # One clevis at the hand lever. The two equalizer plates sit outside
        # the cab at the axle end of the forward run.
        slab('clevis cheek',fillet(np.array([(1499,741),(1519,741),(1519,768),(1504,779),(1497,764)]),3,3),
             [ring((1510,750),4.2,18)],78,82,STEEL,.5,False)
        turn('clevis pin',(1510,62,750),Yv(),[(0,.1),(0,5.5),(2,5.5),(2,3.7),(20.5,3.7),(20.5,5),(22,5),(22,.1)],STEEL,16)
        tube('clevis clip',[(1505,83,754),(1506,83,745),(1513,83,744),(1515,83,748),(1512,83,750),(1514,83,756)],.8,STEEL,G,8)
        pipe('release rod',[(1473,y-8,798),(1458,91,844),(1440,93,886),(1426,95,903)],2.3,STEEL,G,9)
        block=fillet(np.array([(1461,797),(1479,793),(1486,801),(1484,811),(1478,805),(1466,809)]),1.2,3)
        slab('pawl',block,[],y-14,y-9,STEEL,.3,False)
        turn('pawl pin',(1468,y-16,802),Yv(),[(0,.1),(0,3),(11,3),(11,.1)],STEEL,12)
        coil('pawl spring',(1457,y-7,803),(1453,y-7,817),3,.75,5,STEEL)
        box('parking brake switch',(1435,53,765),(1458,67,778),BLACK,G,2)
        turn('plunger',(1458,60,770),(1,0,0),[(0,.1),(0,4),(6,4),(6,3),(11,3),(11,.1)],STEEL,14)
# ================================================================ sensors and control units
def wheel_pickup(front):
    # Sensor ends face the tone wheels. Connector boots terminate at the
    # corresponding SFL/SFR and SRL/SRR points on the chassis harness.
    a=D(115 if front else 52)
    f=np.array([math.cos(a),0,math.sin(a)])
    g=np.array([f[2],0,-f[0]])*(-1 if front else 1)
    c=np.array([0.,709,HUB] if front else [RAX,715,HUB])
    seat=80 if front else 56
    t=c+f*(seat+.25)
    d=52.4 if front else 31.3
    turn('speed pickup',c+f*d,f,[(0,.1),(0,5.9),(2,7.2),(seat+.25-d,7.2),(seat+.25-d,9),(seat+11-d,9),(seat+15-d,6.7),(seat+15-d,.1)],BLACK,20,True)
    turn('sealing ring',t-f*3.6,f,[(0,7.2),(.7,7.7),(1.7,7.7),(2.4,7.2)],RUBBER,16,True)
    turn('eye',t+g*18,f,[(0,3.2),(0,7.5),(3,7.5),(3,3.2)],STEEL,16,True)
    tube('mount flange',[t+g*6+f*1.5,t+g*13.5+f*1.5],1.5,STEEL,G,8,True,(3.5,1))
    turn('flange bolt',t+g*18+f*3,f,[(0,.1),(0,7.2),(1.2,7.2),(1.2,5.8),(6.7,5.8),(6.7,.1)],STEEL,6,True)
    p=t+f*12
    if front:
        import lc_abs_leads as front_pickup
        q,pairs,clips=front_pickup.route(p)
        front_pickup.through()
        front_pickup.sleeve(q,clips[0])
    else:
        # RM000001B2F/G/E000X. Axle clips, a bolted support on the
        # upper link ear, arm clips and a flex loop rising to the frame.
        # Stay inboard of the over-axle exhaust bend on the right.
        import lc_abs_leads as rear_pickup
        q=[p,(2916,670,471),(2897,606,445),(2897,550,447),(2896,456,449),
           (2891,362,440),(2889,336,454),(2869,299,484),(2856,291,524),
           (2822,287,549),(2794,273,532),(2751,272,511),(2666,276,501),
           (2644,285,521),(2633,308,566),(2641,368,582),(2646,423,586),
           (2638,462,586),(2641,539,594),(2671,553,597),(2732,550,601),
           (2810,549,605),(2840,549,604),(2870,541,586),(2883,540,582),
           (2892,540,588),rear_pickup.REAR-[0,0,15]]
        pairs=[(7,(2849,317.9,484))]
        lands={2:(2875.9,606,416.6),5:(2875,362,417.4),11:(2751,276.3,506.8),
               12:(2666,280.4,496),20:(2732,568.2,601),22:(2840,561.4,604)}
        clips=list(lands)
        rear_pickup.rear_sensor()
    pipe('sensor harness',q,3.3,RUBBER,G,9,True,7)
    for i in ((1,len(q)-2) if front else (1,)):
        p=np.array(q[i],float)
        d=np.array(q[i+1],float)-p
        turn('strain relief',p,d,[(0,3.4),(0,4.8),(4,4.8),(6,4.1),(9,4.8),(12,4.8),(12,3.4)],BLACK,14,True)
    for i in clips+[i for i,_ in pairs]:
        d=np.array(q[i+1],float)-q[i-1]
        d/=np.linalg.norm(d)
        p=np.array(q[i],float)
        m=BLACK if i in clips else STEEL
        turn('clip',p-d*5,d,[(0,3.45),(0,5.8),(10,5.8),(10,3.45)],m,12,True)
        if i in clips and not front:
            t=np.array(lands[i],float)
            a=(t-p)/np.linalg.norm(t-p)
            tube('resin tab',[p+a*3.8,t-a*2.3],2.7,m,G,8,True,(1.5,.55))
            turn('resin barb',t,a,[(-2.6,.1),(-2.6,3.5),(-1,3.5),(0,2.1),(0,.1)],m,12,True)
    for i,b in pairs:
        a=np.array(q[i],float)
        b=np.array(b,float)
        if front:
            front_pickup.support(a,b)
        else:
            d=np.array([0,-1.,0])
            # Turn the pressed support inboard clear of the axle ear.
            tube('harness support',[a,b+[8,-9,0],b+[2,-3,0],b+d*1.65],
                 1.35,STEEL,G,8,True,(1,3.6))
            turn('support eye',b,d,[(0,4.1),(0,8),(2.4,8),(2.4,4.1)],STEEL,18,True)
            turn('support bolt',b,d,[(2.4,.1),(2.4,7.5),(3.6,7.5),(3.6,6.8),
                 (9.1,6.8),(9.1,.1)],STEEL,6,True)
def sensors():
    with part('Front speed sensor', A, 'estimated', 30, 'Sensor bolt and four harness clamps', '8.0 sensor, 13 clamps', (0, 0, 1)):
        wheel_pickup(True)
    with part('Rear speed sensor', A, 'estimated', 30, 'Sensor bolt, clamp and six clips', '8.0 sensor, 13 clamp', (0, -1, .3)):
        wheel_pickup(False)
    with part('Yaw rate and deceleration sensor', A, 'estimated', 100, '2 bolts', '', (0, 0, 1), 'Rear console box'):
        box('sensor', (1640, -34, 704), (1712, 34, 734), BLACK, G, 4); box('foot', (1630, -44, 700), (1722, 44, 704), STEEL, G, 1); box('plug', (1712, -14, 710), (1726, 14, 728), DARK, G, 2)
        for x,y in ((1636,-37),(1716,37)):
            bolt((x,y,704),6,'z',1,G,STEEL,'mount bolt')
        for j in range(4):
            box('terminal',(1723,-9+5*j,714),(1728,-7.5+5*j,715.5),BRASS,G)
        box('connector catch',(1713,-5,727),(1720,5,731),BLACK,G,1)
        for s in (-1,1):tube('orientation arrow',[(1668,0,734.4),(1677,s*5,734.4)],.75,STEEL,G,6)
        tube('arrow',[(1668,0,734.4),(1690,0,734.4)],.75,STEEL,G,6)
# ================================================================ tubes, hoses, cables
HF, RH, RB = hydraulic.FRONT, hydraulic.TOP, hydraulic.BASE
CF = (142, 697, 425); CX_, CZ_ = at(RAX, RPr, CA); CR = (CX_, 694.1, CZ_)      # unions at the calipers
AXE = hydraulic.AXLE
BC = (at(RAX, 94, 230)[0]-41,716,at(RAX,94,230)[1])                 # parking cable at the bellcrank
def rail(x, dz, dy=8):
    """a point beside the inner face of the left frame rail, dz below its top edge, in final height"""
    from lc_frame import sect, XF, K, hy, hz; import lc_points as M
    p = 1260+(x-XF)/K; o, i, t, b = sect(p); return (float(x), float(hy(i)-dy), float(hz(t)-M.drop(x)-dz))
CLX = hydraulic.RAIL_CLIPS

def parking_equalizer():
    # Two stacked plates. The outer pins connect the LH casing and the
    # transverse run. The adjustable fork pulls on their centre pin.
    with part('Parking brake equalizer',A,'estimated',90,'Pins, bushes and clips','',out=(0,0,-1)):
        poly=fillet(np.array([(2627,531),(2642,531),(2644,583),(2627,586),(2624,573),(2610,565),(2610,552),(2624,544)]),4,3)
        for z in (396,411):
            prism('equalizer plate',poly,z,z+3,STEEL,G,.7,frame=lambda x,y,w: np.stack([x,y,w],-1))
        for x,y in ((2619,559),(2635,579),(2635,539)):
            turn('pin',(x,y,392),(0,0,1),[(0,.1),(0,5.2),(4,5.2),(4,3.9),(22,3.9),(22,5.8),(25,5.8),(25,.1)],STEEL,16)
            for z in (394,414):
                turn('bush',(x,y,z),(0,0,1),[(0,4),(0,6),(1.8,6),(1.8,4)],BRASS,16)
            tube('pin clip',[(x-6,y+3,392),(x-6,y-2,392),(x-2,y-5,392),(x+4,y-4,392),(x+3,y,392),(x+6,y+3,392)],.8,STEEL,G,8)

def parking_run(name,p):
    # Each rear cable end has a protected section, free wire and a clevis.
    front=name.endswith(', front')
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    length=u[-1]
    pos=lambda t: np.array([np.interp(t,u,f) for f in p.T])
    def segment(a,b,r,m,tag):
        if b>a:
            pts=np.vstack([pos(a),p[(u>a+.35)&(u<b-.35)],pos(b)])
            tube(tag,pts,r,m,G,10,transport=True)
    def ferrule(t,r=7):
        a=pos(t)
        d=pos(t+4)-a
        turn('swage',a,d,[(0,.1),(0,r),(3,r),(3,r-.8),(10,r-.8),(10,r),(13,r),(13,.1)],STEEL,16)
    def eye(q,axis=(0,0,1),h=4.8,r=3.45):
        turn('eye',q-np.array(axis)*h,axis,[(0,r),(0,7.8),(2*h,7.8),(2*h,r)],STEEL,20)
    if front:
        eye(p[0],Yv(),3.4,4.1)
        segment(6.8,69,1.9,STEEL,'inner wire')
        segment(69,length-143,4.8,RUBBER,'outer casing')
        ferrule(66,6.6)
        turn('floor seal',(1540,42,692),(0,0,1),[(0,4.9),(0,9),(3,10),(3,7),(11,7),(11,10),(14,9),(14,4.9)],RUBBER,18)
        for t in (.48*length,length-169):ferrule(t)
        a=pos(length-143)
        d=p[-1]-a
        d/=np.linalg.norm(d)
        turn('sleeve',a,d,[(0,.1),(0,6.7),(4,7.8),(7,7.8),(9,5),(30,5),(30,.1)],STEEL,16)
        turn('cable thread',a+d*28,d,[(0,.1),(0,3.7),(43,3.7),(43,.1)],STEEL,16)
        for t in range(32,56,3):turn('thread',a+d*t,d,[(0,3.6),(.7,4.3),(1.3,3.6)],STEEL,12)
        nut(a+d*56,d,6,6.9,BRASS,False,'locknut')
        nut(a+d*62,d,49,7.4,STEEL,False,'turnbuckle')
        # The final eye is level with the space between equalizer cheeks.
        axis=d.copy()
        axis[2]=0
        axis/=np.linalg.norm(axis)
        pipe('fork',[a+d*110,p[-1]-axis*16+[0,0,1.1],p[-1]-axis*6.8],3.3,STEEL,G,12,False,3)
        eye(p[-1],r=4.25)
        return
    eye(p[0],r=4.25)
    segment(6,length-99,2.0,STEEL,'cable')
    if name.endswith(' R'):
        segment(42,length-123,4.7,RUBBER,'outer casing')
        for t in (42,length-135):ferrule(t)
        for anchor,boss in (((2761,365,393),(2807,365,390)),
                            ((2790,-85,550),(2805,-85,531.9)),
                            ((2758,-471,411),(2808,-471,394))):
            i=np.argmin(np.linalg.norm(p-anchor,axis=1))
            v=p[i+1]-p[i-1]
            v/=np.linalg.norm(v)
            turn('cable clamp',p[i]-v*8,v,[(0,4.9),(0,7.5),(16,7.5),(16,4.9)],STEEL,16)
            g=np.array(boss,float)
            d=p[i]-g
            d/=np.linalg.norm(d)
            tube('clamp tab',[g,p[i]-d*7],3,STEEL,G,8,False,(2.3,.48))
            nut(g,d if g[2]<520 else (0,0,1),5.5,6.6,STEEL,False,'clamp bolt')
    segment(length-99,length-28,1.8,STEEL,'protected wire')
    for t in range(10):
        a=pos(length-99+7*t)
        d=pos(length-92+7*t)-a
        turn('dust boot',a,d,[(0,1.9),(0,4.3),(3.5,6.2),(7.2,4.2),(7.2,1.9)],RUBBER,12)
    segment(length-28,length-13,2.2,STEEL,'cable end')
    a=p[-1]
    d=pos(length-14)-a
    d[2]=0
    d/=np.linalg.norm(d)
    for z in (-7.88,6.42):
        turn('clevis',a+[0,0,z],(0,0,1),[(0,3.7),(0,6.45),(1.46,6.45),(1.46,3.7)],STEEL,20)
        link=[pos(length-14),a+d*10.5+[0,0,z+.73],a+d*5.15+[0,0,z+.73]]
        tube('clevis link',link,1.12,STEEL,G,10,False,(1.8,.8))

def lines():
    with open(os.path.join(HERE,'lc_brakes_lines.json')) as stream:
        routes = json.load(stream)
    hydraulic.build(routes,CF,CR)
    parking_equalizer()
    for name,points in routes.items():
        if 'cable' not in name:
            continue
        with part(name,A,'estimated',100,'pin and clip, clamps',out=(0,0,-1)):
            parking_run(name,np.asarray(points,float))

def vsc_buzzer():
    """V8, 86652-51010, on the left side of the skid control ECU.
    Position follows RM0010U parts location and EWD InpaneL-P4. Socket
    and grille follow the Denso housing. Clip dimensions are illustrative.
    """
    from lc_frame import rrect
    from lc_connectors import frame, collar, LOCK, INK, INS
    case=brake_finish('Buzzer case',(51,52,51),0,.45)
    feed=brake_finish('Buzzer return lead',(44,85,151),0,.52)
    with part('VSC warning buzzer',A,'estimated',12,'Case clips and two-pin plug','',(0,1,-.3),'Lower No.1 panel'):
        # Two rails grip the ECU edge, with the back of the buzzer clear
        # of its rolled seam. The face points out toward the left cowl.
        for x in (777,801):
            box('slide clip',(x-4,568.2,879),(x+4,571.3,898.3),DARK,G,.55)
            box('retainer',(x-2,570.5,872.7),(x+2,574.5,880),BLACK,G,.45)
            box('spring tab',(x-3,571,873.8),(x+3,575.6,876),LOCK,G,.3)
        box('buzzer base',(768.5,571,875),(809.5,573,905),BLACK,G,.95)
        box('buzzer capsule',(768.3,573,874.8),(809.7,586.1,905.2),case,G,1.4)
        vent=(782,889.5)
        slab('buzzer face',np.array(rrect(768.4,809.6,874.9,905.1,1.7,4)),
             [ring(vent,4.9,40)],586.0,587.1,case,.13,False)
        turn('diaphragm',(vent[0],586.15,vent[1]),Yv(),
             [(0,.04),(0,3.1),(.14,3.1),(.14,.04)],BRASS,32)
        turn('sound port',(vent[0],586.1,vent[1]),Yv(),
             [(0,2.55),(0,3.85),(1.2,3.85),(1.3,2.55),(0,2.55)],DARK,36)
        for a in (0,90,180,270):
            u,v=math.cos(D(a)),math.sin(D(a))
            tube('grille rib',[(vent[0]+u*q,586.75,vent[1]+v*q) for q in (3.6,5.25)],.42,case,G,8)
        # The two way connector is rotated on this side of the ECU.
        f=frame((801,587,895),(0,0,1),(1,0,0))
        collar(f,'socket root',-.1,2.4,16,15,2,case)
        collar(f,'V8 socket',2.15,7.4,14.8,10.7,1.6,DARK)
        collar(f,'socket rim',6.3,7.65,15.35,11.2,1.3,case)
        collar(f,'two way V8 housing',7.6,15,13.8,9.7,1.3,BLACK)
        box('V8 lock',(793.7,591,891.9),(796.8,601,898.1),case,G,.35)
        box('thumb ramp',(792.4,598.3,891.7),(793.9,601.4,898.3),LOCK,G,.32)
        for v,m in ((-3.05,feed),(3.05,BLACK)):
            box('wire entry',f(v-1.95,-1.9,14.8),f(v+1.95,1.9,15.35),INK,G,.35)
            tube('V8 lead',[f(v,0,15.2),f(v*.85,0,17.6),f(v*.38,0,20.5)],1,m,G,10)
        turn('V8 jacket',f(0,0,19.9),Yv(),[(0,.1),(0,2.65),(.9,2.6),(1.6,2.2),(1.6,.1)],INS,16)
SECTIONS = [front, rear, booster, pedal, lever, sensors, lines, vsc_buzzer]
