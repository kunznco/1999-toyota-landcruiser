from lc_body import *
from lc_body import _dense
from lc_mat import *
# ---------------------------------------------------------------- symmetric (full width) versions of the centre patches
def mir_first(net): n = np.asarray(net, float); m = n[1:][::-1].copy(); m[..., 1] *= -1; return np.concatenate([m, n], 0)      # centre is index 0 of axis 0
def mir_second(net): n = np.asarray(net, float); m = n[:, 1:][:, ::-1].copy(); m[..., 1] *= -1; return np.concatenate([m, n], 1)
_c = np.asarray(cabin_net(), float)[12:]; _m = _c[:-1][::-1].copy(); _m[..., 1] *= -1
REAR = Patch(np.concatenate([_c, _m], 0), bump)                 # quarter - back door - quarter
FRONT = Patch(mir_first(front_net()[:8]), None)
HOODF, ROOFF, WSF = Patch(mir_second(hood_net()), kv='cubic'), fit_roof(Patch(mir_second(roof_net()))), Patch(mir_first(ws_net()))
def _bn(p): return p.net
FBF, RBF = Patch(mir_first(FB.net)), Patch(mir_first(RB.net))
# ---------------------------------------------------------------- turning traced lines into patch parameters
def s_poly(patch, px, gap=0, region=None, dense=9, close=True):
    """side-view pixels -> patch parameters, shrunk by gap/2 millimetres"""
    y = np.full(len(px), 905.)
    for _ in range(3): P = np.array([side(a, b, w) for (a, b), w in zip(px, y)]); uv = patch.inv(P, (0, 2), region); y = np.abs(patch(uv)[:, 1])
    if gap: P = offset(resample(ccw(P), dense), gap/2)
    elif close: P = resample(P, dense)
    return patch.inv(P, (0, 2), region)
def r_poly(patch, pts, axes=(1, 2), gap=0, region=None, dense=9, closed=True):
    P = resample(np.asarray(pts, float), dense, closed); P = offset(P, gap/2) if gap else P; return patch.inv(P, axes, region)
def sym(half): h = np.asarray(half, float); m = h[::-1].copy(); m[:, 0] *= -1; return np.vstack([h, m[(1 if abs(h[-1, 0]) < 1e-6 else 0):(-1 if abs(h[0, 0]) < 1e-6 else None)]])
CAB_SIDE = (0, float(CAB.uk[13]))
def rz(v): return float(np.interp(v, [98,111,138,319,364,397,484,518,548,560,624], [1850,1812,1737,1238,1095,1012,806,716,664,640,436]))
def rp(pts): return np.array([(ry(u), rz(v)) for u, v in pts])                                       # rear drawing -> (y, z)
def fz_(v): return float(np.interp(v, [364,375,452,467,494,541,593], [1098,1077,858,793,712,571,415]))
def fp(pts): return np.array([(fy(u), fz_(v)) for u, v in pts])                                      # front drawing -> (y, z)
BELT = lambda px: float(np.interp(px, [470,560,799,1064,1300], [192,190,187,184.5,182]))
SEAM = [(143,516),(141,490),(140.5,450),(140,400),(141.5,364),(144,340),(150,300),(160,250),(175,196),(190,150),(200,122)]
LAMP_IN = [(98,484.5),(222,484),(231,478),(234,468),(232,458),(222,430),(212,400),(205,384),(196,374),(186,367),(176,365),(110,364)]
from lc_year import Y99
FK = 1.
fk = lambda pts: [(153+(u-153)*FK, 518+(v-518)*FK) for u, v in pts]
# The opening in the front bumper, as y and z of its right half. 1999: a slot with two bars, about 0.4 of the height of the grille. Estimated from Toyota's press photos
INTAKE = [(0,702),(458,702),(449,585),(0,585)] if Y99 else [(0,712),(481,712),(468.8,571),(0,571)]
FOG = rcorner(fk([(104.5,496),(191.6,496),(203.8,541),(110.5,538)]), [r*FK for r in [7,8,5,27]]); FOG_LENS = rcorner(fk([(107.3,498),(183.6,498),(187.6,536),(111.5,534.8)]), [r*FK for r in [6,6,6,24]])      # front drawing
if Y99:
    # 1999: wide fog lamps with round corners beside the slot, about as tall as the slot. Estimated from Toyota's press photos. fq: millimeters -> front drawing
    fq = lambda pts: [(435-y/FS, float(np.interp(z, [415,571,712,793,858,1077,1098], [593,541,494,467,452,375,364]))) for y, z in pts]
    FOG = rcorner(fq([(817,688),(617,688),(617,590),(817,590)]), [5,5,5,5]); FOG_LENS = rcorner(fq([(809,680),(625,680),(625,598),(809,598)]), [4,4,4,4])
def arch_rim(kind):
    """the wheel opening as x, y, z points on the body skin, from its rear end over the top to its front end"""
    p, reg, a = (FRW, (FRW.uk[8], FRW.U), ARCH_F) if kind == 'Front' else (CAB, (0, float(CAB.uk[17])), ARCH_R)
    px = resample(np.array(a, float), 3, False); y = np.clip(np.abs(p(s_poly(p, px, 0, reg, close=False))[:, 1]), 900, 968); q = sv([tuple(v) for v in px], lambda u, v, it=iter(y): next(it)); q = np.c_[q[:, 0], y, q[:, -1]]
    return q if q[0, 0] > q[-1, 0] else q[::-1]
def bumper_loop(p, arch, keep, xr, sg):
    """full bumper outline whose ends follow the wheel-arch line"""
    pts = [q for q in arch if keep(q)]; pts = sorted(pts, key=lambda q: q[1]); g = p.g[:, :, 0]; mid = p.nus//2; side_u = [i for i in range(mid, p.nus) if xr[0] <= g[80, i] <= xr[1]]
    reg = (p.uu[side_u[0]], p.U); e = s_poly(p, resample(np.array(pts, float), 3, False), 0, reg, close=False); e[:, 0] = np.minimum(e[:, 0], p.U-1); e[:, 1] = np.clip(e[:, 1], 2, p.V-2); e = e[np.argsort(e[:, 1])]
    e = np.vstack([[e[0, 0], 2], e, [e[-1, 0], p.V-2]]); m = e.copy(); m[:, 0] = p.U-m[:, 0]; return np.vstack([m, e[::-1]])
# ================================================================ build
def build_body():
    cr = CAB_SIDE; half = GAP_DOOR/2
    # --- doors
    lowF = [p for p in DOOR_F if p[1] > 189]+[(799,187)]; i = lowF.index((470,192)); lowF = lowF[:i+1]+[(560,190),(700,188.5),(799,187)]+[p for p in DOOR_F[DOOR_F.index((797,222)):]]
    import lc_door_keys as door_keys
    # Return the exterior skin to the jamb depth, leaving a slot for
    # the pane 7 mm behind the traced surface. The black frame starts
    # 1.5 mm farther inboard and has a correspondingly shorter return.
    panel('Front door skin', CAB, [s_poly(CAB, lowF, GAP_DOOR, cr)], PAINT, 'Doors',hem=5.6,perforations=door_keys.holes(CAB,False))
    upF = [(799,186),(700,187.5),(560,189),(470.5,191)]+DOOR_F[DOOR_F.index((470,192))+1:DOOR_F.index((803,130))+1]
    mirror_frame=panel('Front door frame', CAB, [s_poly(CAB, upF, GAP_DOOR, cr), s_poly(CAB, GLASS_F, 0, cr)], GLOSSBLK, 'Doors', off=-1.5, spacing=14,hem=4.4)
    door_keys.mirror_passages(mirror_frame)
    k = DOOR_R.index((1075,183)); lowR = [(793,414),(795,300),(797,222),(799,187),(950,185.5),(1075,184)]+DOOR_R[k+1:]
    import lc_checks as jc
    rear_skin=panel('Rear door skin', CAB, [s_poly(CAB, lowR, GAP_DOOR, cr)], PAINT, 'Doors',hem=5.6,perforations=door_keys.holes(CAB,True))
    jc.arch(rear_skin)
    upR = [(1075,183.5),(950,184.5),(799,186)]+DOOR_R[DOOR_R.index((803,130)):k]
    panel('Rear door frame', CAB, [s_poly(CAB, upR, GAP_DOOR, cr), s_poly(CAB, GLASS_R1, 0, cr), s_poly(CAB, GLASS_R2, 0, cr)], GLOSSBLK, 'Doors', off=-1.5, spacing=14,hem=4.4)
    for n, g, m in (('Front door glass', GLASS_F, GLASS), ('Rear door glass', GLASS_R1, PRIVACY), ('Rear quarter light', GLASS_R2, PRIVACY)):
        L = s_poly(CAB, g, 0, cr); panel(n, CAB, [offset(resample(ccw(L), 9), -5)], m, 'Glass', off=-7, spacing=40, hem=3, r=.5)
    sail=panel('Mirror sail', CAB, [s_poly(CAB, SAIL, 0, cr)], BLACK, 'Doors', off=3, hem=2.72)
    door_keys.open_pair(sail,(818,849,1235.5),(7.5,4.1),9)
    # --- body side: pillar, roof rail, quarter
    seam = REAR.inv(rp(SEAM), (1, 2), (0, REAR.U/2)); shift = CAB.uk[12]
    def cab_rear(yz): return CAB.inv(np.asarray(yz, float), (1, 2), (CAB.uk[17], CAB.U))
    sp = np.array(rp(SEAM)); sm = resample(sp, 9, False); seamC = cab_rear(np.c_[sm[:, 0]+half, sm[:, 1]])
    lampS = [(1391,316),(1389.5,304),(1391,285),(1394,262),(1399,244),(1404,232),(1410,227)]
    lo = seamC[sm[:, 1] < rz(484.5)-2]; hi = seamC[sm[:, 1] > rz(364)+2]
    lampE = s_poly(CAB, lampS, 0, (0, CAB.uk[17]), close=False)
    top_u = np.linspace(hi[-1, 0], CAB.uk[2], 200); pil_v = np.linspace(CAB.V, CAB.inv([(654,1242)], (0, 2), (0, 200))[0, 1], 90)
    path = [p for p in ARCH_R if p[0] <= 1262 and p[1] <= 437]
    arch = s_poly(CAB, resample(np.array(path, float), 3, False), 0, cr, close=False)
    bot = s_poly(CAB, resample(np.array([(1264,351),(1330,351),(1385,350.5)], float), 3, False), 0, (0, CAB.uk[17]), close=False)
    j0, j1 = DOOR_R.index((814,31)), DOOR_F.index((470,192)); g = half/3.2
    rd = [(p[0]+(g if p[1] > 33 else 0), p[1]-(g if p[1] <= 31 or (p[1] > 285 and p[1] < 415) else 0)) for p in DOOR_R[j0:]][::-1]
    fd = [(p[0]-g*.7, p[1]-g*.8) for p in DOOR_F[j1:DOOR_F.index((814,31))]][::-1]
    door = s_poly(CAB, resample(np.array([(994,414)]+rd[1:]+fd, float), 3, False), 0, cr, close=False)
    pillar = np.c_[np.full(90, 1.5), pil_v][::-1]; topl = np.c_[top_u, np.full(200, CAB.V-1.5)]
    # walk: door line rear->front, pillar base up, rail front->rear, seam down with lamp cut-out, bumper line, arch
    loop = np.vstack([door, pillar[:-1], topl[::-1][1:-1], hi[::-1], lampE[::-1], lo[::-1], bot[::-1], arch[::-1]])
    qg = s_poly(CAB, fillet(np.array(QGASK, float), 14), 0, cr)                     # the fuel door is on the left side only
    panel('Body side', CAB, [loop, qg, s_poly(CAB, fillet(np.array(FUEL, float), 6), -4.5, cr)], PAINT, 'Body', hem=14, spacing=11, mirror='L')
    panel('Body side', CAB, [loop, qg], PAINT, 'Body', hem=14, spacing=11, mirror='R')
    panel('Quarter window gasket', CAB, [s_poly(CAB, fillet(np.array(QGASK, float), 14), 0, cr), s_poly(CAB, fillet(np.array(QWIN, float), 9), 0, cr)], BLACK, 'Glass', off=.5, spacing=14)
    panel('Quarter glass', CAB, [offset(resample(ccw(s_poly(CAB, fillet(np.array(QWIN, float), 9), 0, cr)), 9), -4)], PRIVACY, 'Glass', off=-3, spacing=40, hem=3, r=.5)
    panel('Fuel door', CAB, [s_poly(CAB, fillet(np.array(FUEL, float), 6), 0, cr)], PAINT, 'Body', mirror=False)
    panel('Rocker', CAB, [s_poly(CAB, [(459,437),(459,416),(987,416),(990,404),(994,404),(996,437)], 0, cr)], PAINT if Y99 else PAINT2, 'Body')      # 1999: the rocker has the body color (press photo of a 2000 truck, photos of a US truck of the 1998 model year)
    # --- front fender, lamp opening, filler
    foot = FRW.inv(resample(np.array([(651.5,1240.5),(690.5,1201)], float), 4, False), (0, 2), (FRW.uk[14], FRW.U))                # seam under the A-pillar, from the hood corner to the door corner
    top = np.c_[np.linspace(FRW.uk[6]+2, foot[0, 0]-1, 180), np.full(180, FRW.V-2.1)]; foot = foot[1:]; foot[:, 1] = np.minimum(foot[:, 1], FRW.V-2.1)
    lampT = [(66,233),(80,234.5),(95,237),(104,242),(107,248),(105.5,255),(97,265),(80,282),(66,296),(59,300)]
    lam = s_poly(FRW, lampT, 0, (FRW.uk[5], FRW.uk[14]), close=False)
    A = [p for p in ARCH_F if p[0] >= 143]; ar = s_poly(FRW, resample(np.array(A, float), 3, False), 0, (FRW.uk[8], FRW.U), close=False)
    dr = [(457.4-g,441)]+[(p[0]-.6-g, p[1]) for p in DOOR_F[:DOOR_F.index((470,192))] if p[1] > 196]; dl = s_poly(FRW, resample(np.array(dr, float), 3, False), 0, (FRW.uk[14], FRW.U), close=False)
    c1 = FRW.inv([(859.5, 854), (865.5, 800)], (1, 2), (FRW.uk[5], FRW.uk[11])); c2 = s_poly(FRW, [(70,319),(140,319)], 0, (FRW.uk[7], FRW.uk[14]), close=False)
    panel('Front fender', FRW, [np.vstack([top, foot, dl[::-1], ar[::-1], c2[::-1], c1[::-1], lam[::-1][1:]])], PAINT, 'Body', hem=14, spacing=13)
    panel('Lamp filler', FRW, [FRW.inv(resample(np.array([(432,853),(855,853),(861,800),(432,800)], float), 9), (1, 2), (0, FRW.uk[11]))], PAINT, 'Body')
    # --- hood, roof, windshield, back door
    import lc_hood
    lc_hood.skin()
    U, V = ROOFF.U, ROOFF.V; sun = ROOFF.inv(resample(fillet(np.array([(1335,-440),(1800,-440),(1800,440),(1335,440)], float), 60), 9), (0, 1))
    import lc_roofrack
    lc_roofrack.roof(np.array([(1,1.5),(U-1,1.5),(U-1,V-1.5),(1,V-1.5)]),sun)
    import lc_roofslider
    lc_roofslider.glazing(PRIVACY)
    U, V = WSF.U, WSF.V; e = 14
    panel('Windshield', WSF, [fillet(np.array([(e,44),(U-e,44),(U-e,V-26),(e,V-26)]), 40)], GLASS, 'Glass', mirror=False, off=-3, spacing=40, hem=4)
    o = fillet(np.array([(2,20),(U-2,20),(U-2,V-14),(2,V-14)]), 30); i = fillet(np.array([(e+14,60),(U-e-14,60),(U-e-14,V-52),(e+14,V-52)]), 60)
    panel('Windshield surround', WSF, [o, i], GLOSSBLK, 'Glass', mirror=False, off=-6, spacing=16)
    # moulding that closes the gap between the glass and the front edge of the roof
    def edge(p, k, d): t = np.linspace(3, (p.V if p is ROOFF else p.U)-3, 161); c = np.full(161, k); q = np.c_[c, t] if p is ROOFF else np.c_[t, c]; e = p(q)-p.normal(q, 1)*d; return e[np.argsort(e[:, 1])]      # the roof runs front to rear along u, the glass runs side to side
    rows = [edge(ROOFF, 9, 10), edge(ROOFF, 2.5, 9), edge(WSF, V-15, 7.5), edge(WSF, V-19, 12)]; w = min(r[-1, 1] for r in rows)-1; yy = np.linspace(-w, w, 121); n = len(yy)
    mesh('Windshield moulding, upper', np.vstack([np.c_[np.interp(yy, r[:, 1], r[:, 0]), yy, np.interp(yy, r[:, 1], r[:, 2])] for r in rows]), [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(3) for i in range(n-1)], BLACK, 'Glass', 35, False, True)
    out = rp(SEAM); lampi = rp(LAMP_IN); up = [p for p in out if p[1] > rz(364)+2]; dn = [p for p in out if p[1] < rz(484.5)-2]
    inner = [tuple(v) for v in fillet(rp(LAMP_IN), [0]+[70]*(len(LAMP_IN)-2)+[0], 10)[1:-1]]
    halfo = np.array([(0, rz(549))]+[(ry(170), rz(548)), (ry(157), rz(541)), (ry(149), rz(526))]+[(p[0], p[1]) for p in dn]+[(752, rz(485))]+inner+[(752, rz(363.5))]+[(p[0], p[1]) for p in up]+[(ry(240), rz(117)), (ry(320), rz(112.5)), (0, rz(111))])
    glass = _dense([(0, rz(319)), (ry(184), rz(319)), (ry(174), rz(315)), (ry(169), rz(306)), (ry(168.5), rz(290)), (ry(173), rz(255)), (ry(182), rz(210)), (ry(192), rz(180)), (ry(202), rz(162)), (ry(213), rz(150)), (ry(228), rz(143)), (ry(270), rz(140)), (0, rz(138))], (ry(184), rz(319)), (ry(270), rz(140))); glass = np.array(glass)
    R = (0, REAR.U); gg = REAR.inv(resample(ccw(sym(glass)), 9), (1, 2), R); full = ccw(sym(halfo)); zs = rz(397.5)      # split line from the rear drawing: hatch above, tail gate below
    def cut(p, keep):
        out = []
        for a, b in zip(p, np.roll(p, -1, 0)):
            ia, ib = keep*(a[1]-zs) > 0, keep*(b[1]-zs) > 0
            if ia: out.append(a)
            if ia != ib: out.append(a+(b-a)*(zs-a[1])/(b[1]-a[1]))
        return np.array(out)
    hatch=panel('Back door', REAR, [REAR.inv(offset(resample(cut(full, 1), 4), 2.75), (1, 2), R), gg], PAINT, 'Doors', mirror=False, hem=14, step=5)
    import lc_gate_shell
    lc_gate_shell.coordinates(hatch,lc_gate_shell.upper_return)
    gate=panel('Tail gate', REAR, [REAR.inv(offset(resample(cut(full, -1), 4), 2.75), (1, 2), R)], PAINT, 'Doors', mirror=False, hem=14, step=5, spacing=12)
    # Draw in the metal under the plate. Keep the upper lamp shelf proud
    # and avoid overlaying a second, almost coplanar piece of paint.
    co=np.empty(len(gate.data.vertices)*3,np.float32)
    gate.data.vertices.foreach_get('co',co)
    y,x,z=co.reshape(-1,3).T*1000
    width=np.interp(z,[782,796,811,957,1012],[209,244,267,342,392])
    co[1::3]-=.025*smooth(0,48,width-np.abs(y))*smooth(775,837,z)
    gate.data.vertices.foreach_set('co',co)
    gate.data.update()
    import lc_gate_locks
    lc_gate_locks.upper_cut(hatch)
    lc_gate_locks.lower_cut(gate)
    panel('Back door glass', REAR, [offset(resample(ccw(gg), 9), 2)], PRIVACY, 'Glass', mirror=False, off=-1, spacing=40, hem=6)
    # --- roof end strip above the back door and dark liner behind every gap
    for n, p, a in (('CAB liner', CAB, 16), ):
        pass
    # --- bumpers
    ink = fillet(sym(INTAKE), [0,20,26,0,26,20] if not Y99 else [0,16,16,0,16,16], 10); fog = fp(FOG)
    F = (0, FBF.U); fl = [FBF.inv(resample(ccw(ink), 4), (1, 2), F)]+[FBF.inv(resample(ccw(fog*[s, 1]), 3), (1, 2), F) for s in (1, -1)]
    import lc_impact
    panel('Front bumper', lc_impact.Recess(FBF), [bumper_loop(FBF, ARCH_F, lambda p: p[0] <= 143, (-700, -200), 1)]+fl, PAINT2, 'Bumpers', mirror=False, hem=34, r=3, step=4)
    rr = [REAR]; ref = fillet(rp([(131,581),(190,581),(190,597),(138,597)]), 9, 10); Rr = (0, RBF.U)
    lr = [RBF.inv(resample(ccw(ref*[s, 1]), 2.5), (1, 2), Rr) for s in (1, -1)]
    panel('Rear bumper', RBF, [bumper_loop(RBF, ARCH_R, lambda p: p[0] >= 1262, (3190, 3700), -1)]+lr, PAINT2, 'Bumpers', mirror=False, hem=16, r=3, step=4)
    for s, l in zip('LR', lr): panel('Rear reflector '+s, RBF, [offset(resample(ccw(l), 2.5), 1)], RED, 'Lights', mirror=False, off=-3, spacing=12, hem=5, step=2.5)
