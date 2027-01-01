from lc_panels import *
import random
TAU = 2*math.pi
def ell(c, a, b, n=48, rot=0): t = np.linspace(0, TAU, n, endpoint=False); p = np.c_[a*np.cos(t), b*np.sin(t)]; r = np.array([[math.cos(rot), -math.sin(rot)], [math.sin(rot), math.cos(rot)]]); return p@r.T+c
def rrect(c, w, h, r, n=6): x, y = c; return fillet(np.array([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)], float), r, n)
def clip_v(P, lo, hi):
    """cut a polygon to the band lo < v < hi"""
    for lim, sg in ((lo, 1), (hi, -1)):
        out = []
        for a, b in zip(P, np.roll(P, -1, 0)):
            ia, ib = (a[1]-lim)*sg >= 0, (b[1]-lim)*sg >= 0
            if ia: out.append(a)
            if ia != ib: t = (lim-a[1])/(b[1]-a[1]); out.append(a+(b-a)*t)
        P = np.array(out)
    k = [i for i in range(len(P)) if np.linalg.norm(P[i]-P[i-1]) > .5]; return P[k]
def emblem(name, c, w, mat, group, ax=(0,1,0), up=(0,0,1), thick=.055):
    """Toyota mark: three ellipses swept as tubes. ax = lateral axis, up = vertical axis"""
    ax, up = np.array(ax, float), np.array(up, float); c = np.array(c, float); h = w*.66; t = np.linspace(0, TAU, 49)[:-1]
    for i, (cx, cz, a, b) in enumerate(((0,0,.5,.5), (0,.235,.315,.2), (0,.0,.135,.44))):
        P = [c+ax*(cx+a*math.cos(q))*w+up*(cz+b*math.sin(q))*h for q in t]; P = np.array(P); T = np.roll(P, -1, 0)-np.roll(P, 1, 0); n = np.cross(ax, up); R = []
        for p, d in zip(P, T): d = d/np.linalg.norm(d); s = np.cross(d, n); R.append([p+s*w*thick*math.cos(k)+n*w*thick*.8*math.sin(k) for k in np.linspace(0, TAU, 8, endpoint=False)])
        R = np.array(R); m, k = R.shape[:2]; F = [(i0*k+j, i0*k+(j+1) % k, ((i0+1) % m)*k+(j+1) % k, ((i0+1) % m)*k+j) for i0 in range(m) for j in range(k)]
        mesh(name+' %d' % (i+1), R.reshape(-1, 3), F, mat, group, 40, False, True)
def text(name, s, c, height, mat, group, facing='rear', depth=2.0, space=1.05, slant=0):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.size = height*.001*1.4; cu.extrude = depth*.0005; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = space; cu.shear = slant; cu.offset = .0004
    o = bpy.data.objects.new(name, cu); coll(group).objects.link(o); o.location = to_b(c); o.rotation_euler = (0, 0, 0) if facing == 'top' else (math.pi/2, 0, math.pi if facing == 'rear' else 0); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.materials.clear(); me.materials.append(mat)
    q = bpy.data.objects.new(name, me); q.matrix_world = o.matrix_world.copy(); q.location = o.location; q.rotation_euler = o.rotation_euler; coll(group).objects.link(q); bpy.data.objects.remove(o)
    from lc_lib import CUR
    if CUR: q['pid'] = CUR[-1]
    return q
def strip(name, patch, uv, w, mat, group, off, mirror=True, step=14):
    p = resample(np.asarray(uv, float), step, False); t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.c_[-t[:, 1], t[:, 0]]; a, b = p+n*w/2, p-n*w/2; lim = [patch.U, patch.V]
    a, b = np.clip(a, 0, lim), np.clip(b, 0, lim); V = np.vstack([patch(a)+patch.normal(a)*off, patch(b)+patch.normal(b)*off]); k = len(p); return mesh(name, V, [(i, i+1, k+i+1, k+i) for i in range(k-1)], mat, group, 0, mirror)
def ledge(name, patch, rg, poly, mat, group, prof, step=16., mirror=True):
    """a band on a patch with its own section. poly is the outline in side-view pixels, and the ends of the band follow it.
    prof = (part of the height from the top, mm out of the patch) from the top edge to the bottom edge"""
    a = np.array(poly, float); v0, v1 = a[:, 1].min(), a[:, 1].max(); E = [(p, q) for p, q in zip(a, np.roll(a, -1, 0)) if abs(p[1]-q[1]) > 1e-9]
    def span(v): xs = [p[0]+(q[0]-p[0])*(v-p[1])/(q[1]-p[1]) for p, q in E if (p[1]-v)*(q[1]-v) <= 0]; return min(xs), max(xs)
    n = max(3, int((a[:, 0].max()-a[:, 0].min())*S0/step)+2); V = []; e = 3/S0           # the end walls are 3 mm long
    for t, d in prof:
        v = v0+(v1-v0)*min(max(t, .004), .996); xl, xr = span(v); xs = np.r_[xl, np.linspace(xl+e, xr-e, n), xr]; uv = s_poly(patch, [(x, v) for x in xs], 0, rg, close=False)
        V.append(patch(uv)+patch.normal(uv)*(d*np.r_[0, np.ones(n), 0])[:, None])
    m = n+2; F = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(prof)-1) for j in range(m-1)]; V = np.vstack(V)
    q = V[list(F[(len(prof)//2-1)*(m-1)+m//2])]; c = q.mean(0); uvc = patch.inv(c[None, [0, 2]], (0, 2), rg)
    if np.cross(q[1]-q[0], q[3]-q[0]) @ patch.normal(uvc)[0] < 0: F = [f[::-1] for f in F]
    return mesh(name, V, F, mat, group, 40, mirror)
# ================================================================ wheels: traced from NCF229E p.145 (18 x 8JJ, PCD 150, offset 60), tyre 275/60R18
from lc_year import Y99, DR, DW, RT
WZ = 382.0
from functools import lru_cache

@lru_cache(maxsize=1)
def wheel_shells():
    import lc_rim
    port=lc_rim.hub_relief()
    s = 492/2/236.5; W = lambda pts: np.array([((x-242)*s, -(y-240)*s) for x, y in pts])
    win = curve([(190,418),(205,385),(222,352),(241,340),(260,352),(277,385),(292,418),(268,425),(242,427),(214,425)], 6, True); win = W(win)
    rot = lambda p, k: p@np.array([[math.cos(k), math.sin(k)], [-math.sin(k), math.cos(k)]])
    # 1999 wheel, from Toyota's press photo of the 1999 truck: five wide spokes, and a window in line with each nut. Radius in mm and angle in degrees from the window axis. Estimated, not measured.
    if Y99: win = curve([(r*math.sin(math.radians(a)), -r*math.cos(math.radians(a))) for r, a in [(175,-19),(178,-10),(178,0),(178,10),(175,19),(160,17.5),(140,14.5),(122,10.5),(111,5.5),(108,0),(111,-5.5),(122,-10.5),(140,-14.5),(160,-17.5)]], 6, True)
    SA = math.pi/2+(TAU/10 if Y99 else 0); FR = 226-DR      # SA: the angle of a spoke. FR: the radius of the wheel face
    wide = lambda r: np.where(r > 100, 100+(r-100)*126/(FR-100), r)      # the radius on the 18 inch face that has the same place
    holes = [rot(win, TAU/5*i+(TAU/10 if Y99 else 0)) for i in range(5)]
    outer = ell((0,0), FR, FR, 150); lugc = [np.array([75*math.cos(math.pi/2+TAU/5*i), 75*math.sin(math.pi/2+TAU/5*i)]) for i in range(5)]; P, F = triangulate([outer,port]+[resample(ccw(h), 6) for h in holes]+[ell(c, 19.5, 19.5, 36) for c in lugc]+[ell((0,0),55.5,55.5,48)], 5)
    def face(p, hub=True):
        r = np.hypot(p[:, 0], p[:, 1]); th = np.arctan2(p[:, 1], p[:, 0]); k = np.round((th-SA)/(TAU/5)); d = np.abs(r*np.sin(th-SA-k*TAU/5)); r = wide(r)
        crown = 0-10*smooth(60, 130, r)*0+6*smooth(150, 60, r)-16*smooth(170, 226, r)**1.5; fac = 17*smooth(31, 62, d)*smooth(85, 120, r); surface=crown-fac-14*smooth(192,216,r)*smooth(25,44,d)
        # Taper into the inside of the rim. Leave a flat seat through
        # the casting near the valve window instead of burying the cap.
        return np.maximum(surface,-42.5)+(-42-np.maximum(surface,-42.5))*smooth(169-DR,187-DR,-p[:,1])*smooth(31,11,np.abs(p[:,0]))
    back = lambda p: -30.5-14.5*smooth(128, 158, np.hypot(p[:, 0], p[:, 1]))          # hollow behind the hub, for the rear drum
    n = len(P); V = [np.c_[P[:, 0], face(P), P[:, 1]]]; F = [tuple(f) for f in F]; k = n
    for h in holes:
        L = resample(ccw(h), 6); m = len(L); In = offset(L, 5); A = np.c_[L[:, 0], face(L), L[:, 1]]; Bq = np.c_[In[:, 0], np.maximum(face(L)-9,-44.), In[:, 1]]; C = np.c_[In[:, 0], back(In), In[:, 1]]; V += [A, Bq, C]
        for a in (0, 1): F += [(k+a*m+i, k+a*m+(i+1) % m, k+(a+1)*m+(i+1) % m, k+(a+1)*m+i) for i in range(m)]
        k += 3*m
    for c in lugc:                                                                                       # nut pockets
        top = ell(c, 19.5, 19.5, 36); y0 = face(top); yf_ = y0.mean()-11; ringL = [np.c_[top[:, 0], y0, top[:, 1]]]+[np.c_[q[:, 0], np.full(36, yv) if yv is not None else y0-1.2, q[:, 1]] for q, yv in ((ell(c, 18.3, 18.3, 36), None), (ell(c, 17.6, 17.6, 36), yf_), (ell(c, 8, 8, 36), yf_))]; V += ringL
        F += [(k+a*36+i, k+a*36+(i+1) % 36, k+(a+1)*36+(i+1) % 36, k+(a+1)*36+i) for a in range(3) for i in range(36)]; k += 144
    Pb, Fb = triangulate([outer,port]+[offset(resample(ccw(h), 6), 5) for h in holes]+[ell((0, 0), 55.5, 55.5, 48)]+[ell(c,8,8,36) for c in lugc], 12)
    # Stud passages continue through the rear mounting surface. Keep a
    # true centre bore so the hub and the spare carrier can pass through.
    for c in [*lugc,(0,0)]:
        centre=tuple(c)==(0,0)
        r,m=(55.5,48) if centre else (8.,36)
        xy=ell(c,r,r,m)
        y=face(xy) if centre else np.full(m,face(ell(c,19.5,19.5,m)).mean()-11)
        V += [np.c_[xy[:,0],y,xy[:,1]],np.c_[xy[:,0],back(xy),xy[:,1]]]
        F += [(k+i,k+(i+1)%m,k+m+(i+1)%m,k+m+i) for i in range(m)]
        k+=2*m
    V.extend([np.c_[port[:,0],face(port),port[:,1]],np.c_[port[:,0],back(port),port[:,1]]])
    m=len(port)
    F.extend((k+i,k+(i+1)%m,k+m+(i+1)%m,k+m+i) for i in range(m))
    V = np.vstack(V); w = 101.6                                      # half rim width
    rim = [(r-DW-(DR-DW)*min(1., max(0., (r-205)/19.)), y) for r, y in [(224,-19),(228,-10),(233,0),(238,9),(243,14),(246,12),(246,5),(236,-2),(231,-14),(228,-34),(205,-60),(205,-120),(228,-170),(231,-190),(246,-196),(246,-203),(224,-200),(198,-124),(198,-58),(218,-30)]]
    tr = lambda x: RT-6*np.abs(x/112)**2.6                             # tread crown
    prof = [(244,-6),(252,6),(262,16),(266,18.5),(270,18),(290,32),(296,36.5),(301,36),(320,41),(338,39),(342,41),(346,37.5),(362,30),(374,21),(382,13)]; ins = [(382,-210),(366,-224),(345,-234),(318,-238),(285,-230),(258,-212),(244,-191)]
    tall = lambda r: 244-DR+(r-244)*(RT-11.6-244+DR)/138      # the side wall of the 16 inch tire is taller
    prof = [(tall(r), y) for r, y in prof]; ins = [(tall(r), y) for r, y in ins]
    yc = -98.5; na = 200; tx = np.array([-112,-104,-78,-74,-70,-66,-42,-38,-34,-30,-8,-5,-2,2,5,8,30,34,38,42,66,70,74,78,104,112])
    ob = {}
    ang = np.linspace(0, TAU, na, endpoint=False); T = []
    for q, a in enumerate(ang):
        ring = [(r, y) for r, y in prof]
        for x in tx[::-1]:
            g = max(float(np.exp(-((abs(x)-c)/3.2)**4)) for c in (0, 36, 72)); lat = (q+int(3*math.sin(x/14))) % 5 == 0 and abs(x) > 8; ring.append((tr(x)-9*g-(6 if lat else 0)*(1-g), yc+x))
        ring += ins; T.append([(r*math.cos(a), y, r*math.sin(a)) for r, y in ring])
    T = np.array(T); m = T.shape[1]; TF = [(i*m+j, i*m+j+1, ((i+1) % na)*m+j+1, ((i+1) % na)*m+j) for i in range(na) for j in range(m-1)]
    R=[(r*math.cos(a),y,r*math.sin(a)) for a in np.linspace(0,TAU,120,endpoint=False) for r,y in rim]
    mr=len(rim)
    RF=[(i*mr+j,i*mr+(j+1)%mr,((i+1)%120)*mr+(j+1)%mr,((i+1)%120)*mr+j) for i in range(120) for j in range(mr)]
    RF=lc_rim.pierce(R,RF,rim)
    return (T.reshape(-1,3),TF),(V-[0,8,0],F),(np.array(R),RF),(np.c_[Pb[:,0],back(Pb)-8,Pb[:,1]],[f[::-1] for f in Fb])

def wheels():
    (T,TF),(V,F),(R,RF),(Pb,Fb)=wheel_shells()
    for nm, cx, tk in (('Front', 0, 1620), ('Rear', 2850, 1615)):
        for sd, sg in (('L', 1), ('R', -1)):
            yf = tk/2+60+38                                             # outer face plane; hub face sits 60 mm outboard of the rim centre
            yo = tk/2+98.5; loc = lambda Q: np.c_[Q[:, 0]*sg+cx, sg*(Q[:, 1]+yo), Q[:, 2]+WZ]
            TV = loc(T.reshape(-1, 3)); TV[:, 2] = np.maximum(TV[:, 2], 0)
            mesh(f'{nm} tyre {sd}', TV, TF, RUBBER, 'Wheels', 28, False, True); mesh(f'{nm} wheel {sd}', loc(V), F, ALLOY, 'Wheels', 32, False, True)
            mesh(f'{nm} rim {sd}', loc(R), RF, ALLOY, 'Wheels', 30, False, True)
            def lt(name, pr, mt, c=(0, 0), seg=48, hexa=None):
                Q = []; 
                for a in np.linspace(0, TAU, seg, endpoint=False): hx = math.cos(math.pi/6)/math.cos(a % (math.pi/3)-math.pi/6); Q += [(c[0]+r*(hx if hexa and i_ in hexa else 1)*math.cos(a), y, c[1]+r*(hx if hexa and i_ in hexa else 1)*math.sin(a)) for i_, (r, y) in enumerate(pr)]
                mm = len(pr); mesh(name, loc(np.array(Q)), [(i*mm+j, i*mm+j+1, ((i+1) % seg)*mm+j+1, ((i+1) % seg)*mm+j) for i in range(seg) for j in range(mm-1)], mt, 'Wheels', 30, False, True)
            lt(f'{nm} centre cap {sd}', [(.1,14),(22,13.5),(38,11.5),(47,8),(52,2),(53,-8)], ALLOY); emblem(f'{nm} cap mark {sd}', loc(np.array([[0, 14.5, 0]]))[0], 46, CHROME, 'Wheels', (1, 0, 0), thick=.035)
            for i in range(5):
                a = math.pi/2+TAU/5*i; c = (75*math.cos(a), 75*math.sin(a)); lt(f'{nm} lug nut {sd}{i+1}', [(.1,11),(4,10.6),(7,9.2),(9,7),(9.8,4.6),(12.2,3.6),(12.2,-3.5),(15.4,-4.5),(16,-9)], CHROME, c, 48, (5, 6))
            mesh(f'{nm} wheel back {sd}', loc(Pb), Fb, ALLOY, 'Wheels', 32, False, True)

def spare_shell(x,z):
    # Full-size spare stows with the face up. The inner barrel, hub bore
    # and spokes must remain open when seen from under the rear axle.
    for k,((v,f),m) in enumerate(zip(wheel_shells(),(RUBBER,ALLOY,ALLOY,ALLOY))):
        p=np.c_[x+v[:,0],-v[:,2],z+v[:,1]+98.5]
        mesh('spare shell '+str(k),p,f,m,'Wheels',30,False,True)

# ================================================================ front end
GX = lambda y, z: -702-55*(1-np.clip(np.abs(y)/500, 0, 1)**2)-72*smooth(1085, 870, z)            # grille face
def grille_mounts():
    # Three upper screws, RM0010U X3S003X. Ear profiles and the spacing
    # on this tie bar are estimates from the fitted 2006 grille.
    for y in (-396,-124,396):
        yield -650+78*(y/640)**2,y,1077.34-26*(y/640)**2

def grille_bores():
    from lc_lib import cut, lathe_v
    from lc_shields import circle
    # Perforate just the tie plate before adding its other hardware.
    for x,y,z in grille_mounts():
        cut(prism('bore',circle(x,y,3.4),z-6,z+3,BLACK,'Grille',
                  frame=lambda a,b,d:np.stack([a,b,d],-1)))
        lathe_v('receiver',(x,y,z),[(3.05,-3.85),(5.9,-3.85),(5.9,-5.35),
                (4.2,-5.35),(4.2,-10.5),(3.05,-10.5),(3.05,-3.85)],BLACK,'Grille',20)

def grille_tabs():
    from lc_shields import stamp, outline, circle
    from lc_lib import part, lathe_v
    from lc_mat import STEEL
    g='Grille'
    with part('Radiator grille','Front body','traced',15,out=(-1,0,0)):
        for x,y,z in grille_mounts():
            f=float(GX(y,1062))+16
            rim=outline([(f,y-24),(f+15,y-24),(x-23,y-15),(x+4,y-15),
                         (x+12,y-8),(x+12,y+8),(x+4,y+15),(x-23,y+15),
                         (f+15,y+24),(f,y+24)],3,5)
            def level(a,b):
                h=1077.34-26*(b/640)**2
                return h+(1062-2*(b/380)**2-h)*(1-smooth(f+10,x-18,a))
            stamp('tab',rim,[circle(x,y,3.7)],level,2.7,BLACK,5,g)
            for side in (-1,1):
                spine=[(a,y+side*np.interp(a,[f+10,x-23],[21,12])) for a in np.linspace(f+4,x,18)]
                loft('rib',[[(a,b+v,level(a,b)+2.7+t*w) for v,t in
                     [(-1.2,-.15),(1.2,-.15),(1,1),(-1,1)]]
                     for a,b in spine for w in [1+6*(1-smooth(f+12,x,a))]],BLACK,g)
            # Captive washer face and a cross-drive head.
            lathe_v('shank',(x,y,z+2.7),
                    [(.04,-14.7),(1.9,-14.7),(2.6,-12.9),(2.6,0)],STEEL,g,16)
            lathe_v('tapping screw',(x,y,z+2.7),
                    [(2.6,0),(7.6,0),(7.6,1.1),(7.2,1.5),(5,1.5),(5,3.2),
                     (4.3,4.2),(3.4,4.6),(.04,4.6)],STEEL,g,24)
            for a,b in ((3,.65),(.65,3)):
                box('drive',(x-a,y-b,z+7.22),(x+a,y+b,z+7.38),DARK,g,.06)

def front_header():
    # Center panel and outer mounts. U.S. 530604F, 530598C.
    from lc_lib import part,lathe_x
    g='Grille'
    def x(y):return -758+28*(abs(y)/433)**2
    with part('Front end panel','Front body','estimated',40,out=(-1,0,0),
              move='Radiator grille'):
        import lc_impact
        lc_impact.receivers()
        ys=np.linspace(-433,433,111)
        loft('channel',[[(x(y)+a,y,z) for a,z in [(12,801),(4,801),
             (-1,804),(-2,808),(-2,811),(0,812),(0,826),(-2,827),
             (-2,831),(0,834),(10,834),(10,832),(1,832),(0,830),
             (2,827),(2,811),(0,809),(0,807),(5,803),(12,803)]]
             for y in ys],BLACK,g,sharp=29)
        for s in (-1,1):
            for y in np.array((104,248,304,349))*s:
                lathe_x('stamp',(x(y),y,819),[(.2,-.1),(4.5,-.1),(5.5,-.9),(7,-.5),(7,1)],DARK,g,20)
            # The original outer filler laps the end of the channel.
            loft('side tab',[[(u,s*y,z) for u,z in [(-728,806),(-723,808),
                 (-723,841),(-727,846),(-729,845),(-725,840),(-725,809),(-729,808)]]
                 for y in (420,435,451)],BLACK,g,sharp=24)
            rows=[(x(411)+4,411,820),(-716,411,824),(-693,432,833),
                  (-679,435,835),(-639,435,842),(-617.85,435,846)]
            loft('support',[[(u,s*(y+t),z+h) for t,h in [(-11,-5),
                 (-11,6),(-9,8),(9,8),(11,6),(11,-5),(9,-5),
                 (9,4),(7,6),(-7,6),(-9,4),(-9,-5)]]
                 for u,y,z in rows],BLACK,g,sharp=25)
            # Two clip seats. The two clip positions are inferred.
            p=(x(383),s*383,822)
            lathe_x('receiver',p,[(4.7,-3),(10,-3),(10,1),(5,2),(4.7,-3)],BLACK,g,18)
    with part('Radiator grille','Front body','traced',15,out=(-1,0,0)):
        for s in (-1,1):
            a=x(383)
            front=GX(383,822)
            loft('foot',[[(u,s*(383+v),822+h) for v,h in [
                 (-8,-4),(-8,4),(-6,4),(-6,-2),(6,-2),(6,4),
                 (8,4),(8,-4)]] for u in (front-8,front+7,a-7)],DARK,g,sharp=25)
            lathe_x('clip',(a,s*383,822),[(.1,-11),(5,-11),(6,-7),(9,-6),
                 (9,-3),(4.1,-3),(4.1,3),(5.5,4),(2,9),(.1,9)],BLACK,g,18)

def front():
    front_header()
    grille_tabs()
    def rad(p, tight): a, b = p-np.roll(p, 1, 0), np.roll(p, -1, 0)-p; c = (a*b).sum(1)/np.linalg.norm(a, axis=1)/np.linalg.norm(b, axis=1); return np.where(c > .9, 300, tight)      # gentle bends get a long curve
    outer = sym([(0,1090),(342,1089),(440,1085),(503,1072),(508,1062),(478,840),(468,815),(436,800),(0,799)]); outer = fillet(outer, rad(outer, 42), 14)
    inner = sym([(0,1064),(400,1062),(470,1040),(486,1018),(462,888),(440,858),(405,845),(0,843)])
    # 1999 grille, from Toyota's press photo of the 1999 truck: a bright frame with a wider top band, a black field, three slim black bars
    # with round ends that stop short of the frame, and a small emblem on the middle bar. The sizes are estimates from the photo.
    if Y99: inner = sym([(0,1070),(340,1069),(435,1065),(486,1055),(491,1047),(464,843),(456,826),(431,814),(0,813)])
    inner = fillet(inner, rad(inner, 34), 14)
    def gpanel(name, loops, mat, dx, hem, crown=0, sp=14):
        L = [resample(ccw(q), 8) for q in loops]; P, F = triangulate(L, sp); d = np.minimum.reduce([dist(P, q) for q in L]); X = GX(P[:, 0], P[:, 1])+dx-crown*np.sqrt(1-(1-np.clip(d/16, 0, 1))**2); V = [np.c_[X, P]]; k = len(P)
        for q in L: m = len(q); V += [np.c_[GX(q[:, 0], q[:, 1])+dx, q], np.c_[GX(q[:, 0], q[:, 1])+dx+hem, q]]; F = list(F)+[(k+i, k+(i+1) % m, k+m+(i+1) % m, k+m+i) for i in range(m)]; k += 2*m
        mesh(name, np.vstack(V), F, mat, 'Grille', 40, False, True)
    def gband(name, ho, hi, ko, ki, mat, crown, hem, rnd=16):
        """chrome frame as one band around the opening. ho, hi = right half of each outline from top center to bottom center; ko, ki = matching corners"""
        def run(h, ks, ns):
            h = resample(np.array(h, float), 1, False); cut = [0]+[int(np.argmin(np.hypot(*(h-k).T))) for k in ks]+[len(h)-1]; return np.vstack([resample(h[a:b+1], 1e-3+np.linalg.norm(np.diff(h[a:b+1], axis=0), axis=1).sum()/n, False)[:n+1][(1 if i else 0):] for i, (a, b, n) in enumerate(zip(cut, cut[1:], ns))])
        ns = (90, 60, 80); o, i = run(ho, ko, ns), run(hi, ki, ns); k = np.exp(-np.linspace(-2, 2, 13)**2/2); k /= k.sum()
        full = lambda h: np.vstack([h, (h[::-1]*[-1, 1])[1:-1]]); o, i = full(o), full(i); g = i-o; g = np.stack([np.convolve(np.r_[g[-6:, c], g[:, c], g[:6, c]], k, 'valid') for c in (0, 1)], 1); n = len(o)
        W = np.linalg.norm(i-o, axis=1); W = np.convolve(np.r_[W[-6:], W, W[:6]], k, 'valid'); R = np.minimum(rnd, W/2)
        # Shallow outboard returns clear the tapered headlamp housings.
        depth = lambda p: (hem-9*smooth(431,479,np.abs(p[:,0]))
                           -25*(1-smooth(38,48,np.abs(p[:,0]-29)))*smooth(1060,1080,p[:,1]))
        rows = [np.c_[GX(o[:, 0], o[:, 1])+depth(o), o]]
        for a in np.r_[np.linspace(0, math.pi/2, 9), np.linspace(math.pi/2, math.pi, 9)]:
            t = R*(1-math.cos(a))/W if a <= math.pi/2 else 1-R*(1+math.cos(a))/W
            if len(rows) == 10: t = 1-R/W                                                                  # flat middle between the two rounded edges
            p = o+(i-o)*t[:, None]; rows.append(np.c_[GX(p[:, 0], p[:, 1])-crown*math.sin(a), p])
        rows.append(np.c_[GX(i[:, 0], i[:, 1])+depth(i), i]); mesh(name, np.vstack(rows), [(q*n+j, q*n+(j+1) % n, (q+1)*n+(j+1) % n, (q+1)*n+j) for q in range(len(rows)-1) for j in range(n)], mat, 'Grille', 50, False, True)
    half = lambda q: (lambda h: h if h[0, 1] > h[-1, 1] else h[::-1])((lambda c: np.vstack([[(0, np.interp(0, *np.array(sorted(map(tuple, q[(q[:, 1] > 950) & (abs(q[:, 0]) < 420)]))).T))], c, [(0, np.interp(0, *np.array(sorted(map(tuple, q[(q[:, 1] < 950) & (abs(q[:, 0]) < 420)]))).T))]]))((lambda u: u[np.argsort(-np.arctan2(u[:, 1]-950, u[:, 0]))])(q[q[:, 0] > 1])))
    gband('Grille surround', half(outer), half(inner), [(503,1072), (455,808)], [(489,1060), (450,820)] if Y99 else [(478,1028), (440,858)], CHROME, 5 if Y99 else 9, 40)
    # Each rib reaches the inner return on both sides. Sample GX down
    # each upright to follow the curved face between the horizontal bars.
    border = inner[inner[:,0]>365]
    border = border[np.argsort(border[:,1])]
    def bar(name,z,h,dx,mat,th,inset=-.7):
        def node(u,a,v):
            w=np.interp(z,border[:,1],border[:,0])-inset
            e=h/2/w                                   # a positive inset gives a bar that stops short of the frame, with round ends
            k=1 if inset<0 else math.sqrt(max(1e-4,1-max(0,(abs(u)-1+e)/e)**2))
            b=z+h*v*k
            y=u*(np.interp(b,border[:,1],border[:,0])-inset if inset<0 else w)
            return GX(y,b)+dx+a,y,b
        U=np.linspace(-1,1,63)
        if inset>0:
            e=h/2/(np.interp(z,border[:,1],border[:,0])-inset); t=1-e*(1-np.cos(np.linspace(0,math.pi/2,7)))[::-1]; U=np.r_[-t,np.linspace(-1+e,1-e,61)[1:-1],t[::-1]]
        R=[[node(u,a,v) for a,v in [(th,-.42),(4,-.5),(0,-.3),(-2,0),
                                    (0,.3),(4,.5),(th,.42)]] for u in U]
        loft(name,R,mat,'Grille')
    # U.S. 05/2005-on grille. The seven fine ribs run vertically
    # behind the three horizontal bars. Service views RM000000X2A003X
    # and RM000000X3S003X show the emblem as an adhesive-backed part.
    for i,z in enumerate((1016,946,874) if Y99 else (1010,953,896)):
        if Y99: bar(f'Grille bar {i+1}',z,15,6,BLACK,23,26)
        else: bar(f'Grille bar {i+1}',z,19 if i==1 else 35,6,SATIN,23)
    if Y99: gpanel('Grille screen',[offset(resample(ccw(inner),8),-6)],DARK,30,2,0,22)       # the black field behind the bars
    for i,y in enumerate(() if Y99 else (0,-130,130,-257,257,-374,374)):
        loft(f'Grille upright {i+1}',[[(GX(y+a,z)+b,y+a,z) for a,b in
             ((-1.3,23),(1.3,23),(1.7,41),(-1.7,41))]
             for z in np.linspace(841,1064,37)],DARK,'Grille')
    # An elliptical return ties the three louvers together. The black
    # adhesive bed is slightly recessed behind its silver rim.
    t=np.arange(96)*TAU/96
    def oval(a,b,d):
        y=a*np.cos(t)
        z=953+b*np.sin(t)
        return np.c_[GX(y,z)+d,y,z]
    r=[(109,81,19),(108,80,3),(103,77,-2),(97,70,-6),
       (94,66,-7),(92,64,-5),(91,63,7)]
    EK,EZ=(.76,946) if Y99 else (1,953)      # the 1999 emblem is smaller and has no rim. It sits on the middle bar
    if not Y99:
        loft('Grille badge rim',[oval(*a) for a in r],SATIN,'Grille',caps=False,sharp=28)
        e=ell((0,953),92,64,96)
        gpanel('Emblem base',[e],BLACK,-5.3,17,0,9)
    from lc_lib import part
    with part('Radiator grille emblem','Front body','estimated',13,out=(-1,0,0)):
        # Width 170 mm from the 05/2005-on replacement badge.
        # Shallow chromed sections and their tape land follow the face.
        for a,b,dz,w in [(EK*a,EK*b,EK*dz,EK*w) for a,b,dz,w in [(79,53,0,6),(48,22,24,5),(19,44,0,5.2)]]:
            def sweep(radius,depth):
                nz=np.sin(t)*a
                ny=np.cos(t)*b
                length=np.hypot(nz,ny)
                y=a*np.cos(t)+ny*radius/length
                z=EZ+dz+b*np.sin(t)+nz*radius/length
                return np.c_[GX(y,z)-depth,y,z]
            for name,m,prof in [
                ('adhesive',BLACK,[(w-1,5.4),(w-1,6.9),(1-w,6.9),(1-w,5.4),(w-1,5.4)]),
                ('chrome',CHROME,[(w-.8,6.7),(w,9),(w-.85,12),(w-2,13.2),
                 (0,14),(1.5-w,13.5),(-w,12),(-w,8),(.8-w,6.7)])]:
                loft(name,[sweep(*p) for p in prof],m,'Grille',caps=False,sharp=27)
    # headlamps
    top = [(507,1073),(640,1074),(785,1074)]; lam = FRW.inv(resample(np.array(top, float), 9, False), (1, 2), (0, FRW.uk[7]))
    lampT = [(66,233),(80,234.5),(95,237),(104,242),(107,248),(105.5,255),(97,265),(80,282),(66,296),(59,300)]; sd = s_poly(FRW, lampT, 0, (FRW.uk[5], FRW.uk[14]), close=False)
    bot = FRW.inv(resample(np.array([(853,858),(700,857),(468,857)], float), 9, False), (1, 2), (0, FRW.uk[9])); lens = offset(resample(ccw(np.vstack([lam, sd, bot])), 8), 2)
    # 1999 lamps, from Toyota's press photo of the 1999 truck: a clear rectangular headlamp and an amber corner lamp with a joint between them. YD is the place of the joint, an estimate: the headlamp takes about 0.6 of the width of the two lamps.
    YD = 772 if Y99 else 785; inv = lambda pts, k: FRW.inv(resample(np.array(pts, float), 9, False), (1, 2), (0, FRW.uk[k]))
    if Y99:
        clear = offset(resample(ccw(np.vstack([inv([(507,1073),(640,1074),(YD,1074)], 7), inv([(YD,1066),(YD+3,868)], 9), inv([(YD+3,858),(600,857),(468,857)], 9)])), 8), 2)
        amber = offset(resample(ccw(np.vstack([inv([(YD+2,1074),(785,1074)], 7), sd, inv([(853,858),(YD+5,858)], 9), inv([(YD+5,868),(YD+2,1066)], 9)])), 8), 2)
        panel('Headlamp lens', FRW, [clear], LENS, 'Lights', off=1, spacing=18, hem=8, crown=3); panel('Headlamp lens corner', FRW, [amber], AMBER99, 'Lights', off=1, spacing=18, hem=8, crown=3)
    else: panel('Headlamp lens', FRW, [lens], LENS, 'Lights', off=1, spacing=18, hem=8, crown=3)
    body = offset(lens, 3)
    # Lamp wells and connector clearances are part of the rear molding.
    k = len(body); rim = resample(body, 4); g = np.exp(-np.linspace(-2, 2, 25)**2/2); g /= g.sum(); nr = FRW.normal(rim); nr = np.stack([np.convolve(np.r_[nr[-12:, c], nr[:, c], nr[:12, c]], g, 'valid') for c in range(3)], 1); nr /= np.linalg.norm(nr, axis=1, keepdims=True); A=FRW(rim)-6*nr
    import lc_lamps
    lc_lamps.rear(A)
    tu = FRW.inv([(YD,1066),(YD+3,868)], (1, 2), (0, FRW.uk[9])); strip('Headlamp divider', FRW, tu, 7, SATIN, 'Lights', -5)
    o = offset(resample(ccw(np.vstack([FRW.inv(resample(np.array([(YD+11,870),(YD+11,1062)], float), 9, False), (1, 2), (0, FRW.uk[9])), sd+[-8, 0]])), 8), 7)
    lc_lamps.details(A,sd,o)
    # bumper: intake, fog lamps, number plate plinth
    X = lambda y: np.interp(np.abs(y), [p[1] for p in FPLAN], [p[0] for p in FPLAN])
    # 520905-A. One open horizontal vane, five vertical webs and
    # two captive plate nuts molded into the bumper opening.
    from lc_lib import lathe_x
    if Y99:
        # 1999: two horizontal bars and three webs in the slot. Estimated from Toyota's press photos
        ys=np.linspace(-446,446,87)
        for zc in (624,663):
            loft('Intake vane',[[(X(y)+t,y,zc+d) for t,d in [
                (49,-5),(29,-7),(21,-7),(17,-5),(16,-2),(16,3),
                (18,6),(21,7.5),(33,7),(49,5)]]
                for y in ys],BLACK,'Bumpers',sharp=32)
        for y in (-240,0,240):
            loft('Intake upright',[[(X(y)+t,y+d,z) for t,d in
                [(20,-2.3),(19,-1),(19,1),(20,2.3),(46,2.6),(46,-2.6)]]
                for z in (586,600,624,644,663,683,702)],BLACK,'Bumpers',sharp=30)
        rim=fillet(sym([(0,702),(454,702),(445,591),(0,591)]),
                   [0,14,14,0,14,14],9)
        def surround(d,depth):
            y,z=rim.T
            y=y*(1-d/448.)
            return np.c_[X(y)+depth,y,646.5+(z-646.5)*(1-d/55.)]
        loft('Intake edging',[surround(d,t) for d,t in
            [(0,21),(2,19),(5,19),(9,22),(10,38),(10,48),(7,48),(7,29),(0,29)]],
            BLACK,'Bumpers',caps=False,sharp=28)
    else:
        ys=np.linspace(-473,473,91)
        loft('Intake vane',[[(X(y)+t,y,647+d) for t,d in [
            (49,-5),(29,-7),(21,-7),(17,-5),(16,-2),(16,3),
            (18,6),(21,7.5),(33,7),(49,5)]]
            for y in ys],BLACK,'Bumpers',sharp=32)
        for y in (-322,-174,0,174,322):
            loft('Intake upright',[[(X(y)+t,y+d,z) for t,d in
                [(20,-2.3),(19,-1),(19,1),(20,2.3),(46,2.6),(46,-2.6)]]
                for z in (579,593,641,655,691,712)],BLACK,'Bumpers',sharp=30)
        # Dark reveal inside the painted aperture. The condenser and
        # reinforcement remain visible through the opening.
        rim=fillet(sym([(0,712),(477,712),(465,581),(0,581)]),
                   [0,18,21,0,21,18],9)
        def surround(d,depth):
            y,z=rim.T
            y=y*(1-d/470.)
            return np.c_[X(y)+depth,y,646+(z-646)*(1-d/65.)]
        loft('Intake edging',[surround(d,t) for d,t in
            [(0,21),(2,19),(5,19),(9,22),(10,38),(10,48),(7,48),(7,29),(0,29)]],
            BLACK,'Bumpers',caps=False,sharp=28)
    # Integral crosspiece and two captive nuts.
    import lc_impact
    lc_impact.plate_trim(X)
    for z,h,depth in [(648,56,25) if Y99 else (614,40,25)]:
        loft('Intake plinth',[[(X(y)+depth+t,y,z+d) for t,d in [
             (0,3-h/2),(2,-h/2),(27,-h/2),(30,1-h/2),(30,h/2-1),
             (27,h/2),(3,h/2),(0,h/2-3)]]
             for y in np.linspace(-177,177,39)],BLACK,'Bumpers',sharp=29)
    # Illustrative blank U.S. plate. A separate slotted backing plate
    # shows the adaptation to the two captive nuts. Confirm local fit.
    from lc_shields import circle
    def plate(name,x,thick,cz,w,h,r,holes,m):
        edge=rrect((0,cz),w,h,r)
        p,faces=triangulate([edge]+holes,14)
        n=len(p)
        a=np.c_[np.full(n,x),p]
        b=a+np.array([thick,0,0])
        f=list(faces)+[tuple(n+i for i in t[::-1]) for t in faces]
        for loop in [edge]+holes:
            q=[np.argmin(np.linalg.norm(p-z,axis=1)) for z in loop]
            f.extend((u,v,v+n,u+n) for u,v in zip(q,q[1:]+q[:1]))
        mesh(name,np.vstack([a,b]),f,m,'Bumpers',sharp=35,recalc=True)
    tabs=[circle(y,652,3.6) for y in (-111,111)]
    holes=[rrect((y,z),15.4,7,3.3) for y in (-89,89) for z in (652,531)]
    plate('Front plate backing',-903,4,652,285,27,4,
          tabs+[circle(y,652,3.6) for y in (-89,89)],BLACK)
    plate('Front plate',-910,1.6,591.5,304.8,152.4,7,holes,PLATE)
    for s in (-1,1):
        q=(-899,s*111,652)
        lathe_x('Front plate spacer',q,[(3.2,0),(8.1,0),(8,10),(3.1,13.7),(3.2,0)],BLACK,'Bumpers',20)
        lathe_x('Front plate post',q,[(.1,-6.2),(5,-6.2),(6,-4),(3,-4),(3,17),(.1,17)],STEEL,'Bumpers',16)
        q=(-910,s*89,652)
        lathe_x('Front plate knob',q,[(.1,-3.9),(4,-3.9),(6.6,-1.9),(6.6,0),(3,0),(3,16),(.1,16)],STEEL,'Bumpers',16)
        lathe_x('Front plate collar',q,[(3.1,1.6),(6,1.6),(6,7),(3.1,7),(3.1,1.6)],BLACK,'Bumpers',16)
    fog, lam = fp(FOG), fp(FOG_LENS); R = (FBF.U/2, FBF.U)
    f = FBF.inv(resample(ccw(fog), 3), (1, 2), R); l = FBF.inv(resample(ccw(lam), 3), (1, 2), R)
    lc_impact.cover()
    pocket=lc_impact.Recess(FBF)
    f=offset(f,1.4)
    l=offset(l,1.7)
    panel('Fog lamp bezel', pocket, [f, l], BLACK, 'Bumpers', off=-9, spacing=9, hem=26, step=4); panel('Fog lamp lens', pocket, [offset(l, 1)], LENS, 'Lights', off=-13, spacing=9, hem=6, crown=3, step=4)
    lc_lamps.fog(l,pocket)
# ================================================================ body side trim
def trim():
    cr = CAB_SIDE; fr = (FRW.uk[9], FRW.U)
    aft = lambda y0, y1, arch, sx, d: [(np.interp(q, [p[1] for p in arch], [p[0] for p in arch])+sx*d, q) for q in np.linspace(y0, y1, 9)]
    fa = [p for p in ARCH_F if p[0] > 330]; ra = sorted([p for p in ARCH_R if p[0] < 1100], key=lambda p: p[1])
    dr = sorted([(1064,302),(1050,311),(1030,332),(1012,357),(1000,380)], key=lambda p: p[1]); rb = [p for p in ARCH_R if 1215 <= p[0] <= 1262]
    # 1999: a slim band with a sloped upper face and a flat face below it, and no ribs. Estimates from Toyota's press photos of 1998 to 2001 and from photos of a US truck of the 1998 model year
    mt, mb = (321, 356) if Y99 else (323, 369)
    seg = [('Fender moulding', FRW, fr, aft(mt, mb, fa, 1, 3)+[(454.6,mb),(454.6,mt)]), ('Front door moulding', CAB, cr, [(459.6,mt),(459.6,mb),(791.5,mb),(792.5,mt)]), ('Rear door moulding', CAB, cr, [(796,mt),(795,mb)]+aft(mb, mt, dr, -1, 3.5)),
           ('Quarter moulding', CAB, (0, CAB.uk[17]), [(1237,318),(1261,344),(1386,343),(1386,317)])]
    for n, p, rg, L in seg:
        if Y99: ledge(n, p, rg, L, PAINT2, 'Trim', ((0,0),(.03,2.4),(.40,9.5),(.94,9.5),(1,5),(1,0))); continue
        a = np.array(L, float); panel(n, p, [s_poly(p, fillet(a, 1.2), 0, rg)], PAINT2, 'Trim', off=3.2, spacing=14, hem=2.8 if 'door' in n else 8, r=2, crown=1); x0, x1 = a[:, 0].min(), a[:, 0].max()
        rows = ((330,344,0),(349,353.5,8),(357.5,362,12)) if n != 'Quarter moulding' else ((325,337,0),)
        for i, (u, w, e) in enumerate(rows):
            lft = x0+(32+e if n == 'Fender moulding' else 3.5) if n != 'Quarter moulding' else 1258; rgt = x1-(4 if 'Rear' not in n else 40+e) if n != 'Quarter moulding' else 1383; tl = 6 if n in ('Fender moulding','Quarter moulding') else 0; tr_ = 7 if 'Rear' in n else 0
            panel(f'{n} rib {i+1}', p, [s_poly(p, [(lft,u),(lft+tl,w),(rgt-tr_,w),(rgt,u)], 0, rg)], PAINT2, 'Trim', off=6, spacing=16, hem=5, r=1.2, crown=.6)
    # belt mouldings
    for n, a, b in (('front', (471,190.6), (796.5,186.4)), ('rear', (800.5,186.4), (1074,183.6))): strip('Belt moulding '+n, CAB, s_poly(CAB, resample(np.array([a, b], float), 6, False), 0, cr, close=False), 13, GLOSSBLK, 'Trim', 4)
    import lc_door_keys as door_keys
    # handles: outline from the side drawing
    for n, x0, x1 in (('Front', 696, 782), ('Rear', 986, 1072)):
        cup = rcorner([(x0,225.7),(x1,223.3),(x1-.5,243.7),(x0,244.7)], [9.4,7,7,9.4]); bezel=panel(n+' handle bezel', CAB, [s_poly(CAB, cup, 0, cr, dense=3)], PAINT, 'Trim', off=5, spacing=7, hem=4.25, r=2.5, crown=2, step=3)
        rec = rcorner([(x0+11.5,228),(x0+65.5,227.8),(x0+65.5,240.1),(x0+11.5,240.5)], [6,6,6,6]); panel(n+' handle recess', CAB, [s_poly(CAB, rec, 0, cr, dense=3)], BLACK, 'Trim', off=7.6, spacing=7, hem=2, r=.6, step=3)
        uv = s_poly(CAB, [(x0+9+i*5.2, 233.2-.3*i*.4) for i in range(12)], 0, cr, close=False); c = CAB(uv)+CAB.normal(uv)*np.interp(np.arange(12), [0,1.5,3,8,9.5,11], [6,17,24,24,17,6])[:, None]; tube(n+' door handle', c, [9,11,12,12,12,12,12,12,12,12,11,9], PAINT, 'Trim', 14, True, (.62, 1.05))
        door_keys.handle(n,bezel)
    # D-pillar vent
    v = np.array(VENT, float); rg = (0, CAB.uk[18]); panel('Pillar vent frame', CAB, [s_poly(CAB, v, 0, rg, dense=3)], PAINT, 'Trim', off=3, spacing=8, hem=6, crown=1.5, step=4)
    for i in range(6): y = 157+i*3.6; panel(f'Pillar vent slat {i+1}', CAB, [s_poly(CAB, [(1343-(y-157)*.75,y),(1379+(y-157)*.35,y),(1379.5+(y-157)*.35,y+1.7),(1342-(y-157)*.75,y+1.7)], 0, rg, dense=1.8)], BLACK, 'Trim', off=4.6, spacing=8, hem=3, r=.5, step=1.8)
    # side step: painted, integrated US type with a black tread
    xs = np.r_[505+135*np.linspace(0, 1, 16)**2, np.linspace(700,2200,14), 2368-108*np.linspace(1, 0, 16)**2]; R = []; TR = []
    for x in xs:
        e = min(1, (x-505)/110 if x < 1000 else (2368-x)/105); e = math.sqrt(max(0, 1-(1-max(0, e))**2)); yo = 880+86*e; z0 = 322-18*e; z1 = 430-14*e-26*(1-float(smooth(628, 662, x)))      # low where the fender comes down in front of the door
        R.append([(x,800,z0+14),(x,yo-24,z0),(x,yo-6,z0+8),(x,yo,z0+30),(x,yo-2,z1-34),(x,yo-10,z1-14),(x,yo-26,z1-7),(x,870,z1),(x,800,z1)])
    loft('Side step', R, PAINT2, 'Trim', mirror=True, sharp=50)
    for x in np.linspace(660, 2215, 12): TR.append([(x,886,414),(x,888,421),(x,944,415.5),(x,948,407)])
    loft('Side step tread', TR, RUBBER, 'Trim', mirror=True)
    for i in range(5): y = 895+i*10.5; R = [[(x,y-2,420.5-i),(x,y-1,423.5-i),(x,y+1,423.5-i),(x,y+2,420.5-i)] for x in (672, 2205)]; loft(f'Step rib {i+1}', R, RUBBER, 'Trim', mirror=True)
    # mud flaps
    for n, pts, y0, y1 in (('Front mud flap', [(408,446),(447,441),(436,470),(424,494),(417,496),(412,488)], 770, 935), ('Rear mud flap', [(1292,439),(1345,434),(1318,452),(1307,470),(1303,484),(1297,484)], 770, 940)):
        pr = fillet(sv(pts, 900), 12); prism(n, pr, y0, y1, RUBBER, 'Trim', 6, True)
# ================================================================ mirrors, wipers, cowl, roof rack
def hardware():
    R = []; n = 112; prof = [(.12*w, .93+.07*math.sqrt(1-(1-w)**2)) for w in (0,.03,.1,.22,.4,.65)]+[(.12+.88*math.sin(q)**(2/3), max(.02, math.cos(q)**(2/3))) for q in np.linspace(0, math.pi/2, 30)]      # rim, then a rounded shell
    sp = lambda v: math.copysign(abs(v)**(2/3.6), v)
    for f, sc in prof:
        x = 947-158*f; ring = []
        for t in np.linspace(0, TAU, n, endpoint=False):
            c, s_ = sp(math.cos(t)), sp(math.sin(t)); y = 968+107*sc*c; w = 940-y; k = .5*(w+math.sqrt(w*w+900)); h = sc*s_                                          # the inner side gets lower toward the door
            ring.append((x-(y-968)*.10, y, 1322+98*h-k*(.435*h+.115*(math.sqrt(h*h+.04)-.2))*1.25*float(smooth(0, .6, sc))))
        R.append(ring)
    shell=loft('Mirror housing', R, PAINT, 'Trim', mirror=True, sharp=50)
    g = np.array(R[0]); c = g.mean(0); gl = c+(g-c)*.9+[2.5, 0, 0]; mesh('Mirror glass', np.vstack([gl, gl-[4, 0, 0]]), [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], CHROME, 'Glass', 30, True, True)
    from lc_door_keys import mirror_arm,case_port
    case_port(shell)
    mirror_arm()
    import lc_hood
    lc_hood.cowl()
    lc_hood.blades()
    import lc_roofrack
    lc_roofrack.carrier()
    if Y99: antenna()
def antenna():
    """1999: the power antenna on the passenger side front fender, with its mast down. The owner's manual describes the mast and its switch (OM60850U, printed pages 112 and 113).
    Photos of a US truck of the 1998 model year show the place. The place and all sizes are estimates. Only the parts above the fender are drawn."""
    rg = (FRW.uk[9], FRW.U); uv = FRW.inv(np.array([[430., 828.]]), (0, 1), rg); c = FRW(uv)[0]*[1, -1, 1]; n = FRW.normal(uv)[0]*[1, -1, 1]
    def lathe(name, o, d, pr, mat, seg=20):
        d = np.array(d, float); d /= np.linalg.norm(d); s = np.cross(d, (1, 0, 0)); s /= np.linalg.norm(s); u = np.cross(d, s)
        return loft(name, [[o+d*t+max(r, .1)*(math.cos(w)*s+math.sin(w)*u) for w in np.linspace(0, TAU, seg, endpoint=False)] for r, t in pr], mat, 'Trim')
    with part('Power antenna', 'Audio', 'estimated', 40, 'Nut on the fender', out=(0, 0, 1)):
        lathe('antenna base', c, n, [(.1,-1.5),(15,-1.5),(15,1.5),(13.5,4.5),(10,7),(6,8),(.1,8)], BLACK)
        lathe('antenna mast', c+n*6, (0, 0, 1), [(.1,0),(4.2,0),(4.2,12),(3.3,13),(3.3,16),(4.6,17.5),(4.6,21),(3.2,22.5),(.1,22.5)], GLOSSBLK, 14)
def lathe_z(name, c, pr, mat, group='Trim', seg=20, mirror=False):
    R = np.array([[(c[0]+r*math.cos(t), c[1]+r*math.sin(t), c[2]+d) for r, d in pr] for t in np.linspace(0, TAU, seg, endpoint=False)]); n, m = R.shape[:2]; return mesh(name, R.reshape(-1, 3), [(i*m+j, i*m+j+1, ((i+1) % n)*m+j+1, ((i+1) % n)*m+j) for i in range(n) for j in range(m-1)], mat, group, 30, mirror, True)
# ================================================================ tail
def tail():
    Rg = (0, REAR.U/2); C = lambda yz, n=9, cl=True: REAR.inv(resample(np.asarray(yz, float), n, cl), (1, 2), Rg)
    fwd = [(1391,316),(1389.5,304),(1391,285),(1394,262),(1399,244),(1404,232),(1410,227)]; S = s_poly(CAB, fwd, 0, (0, CAB.uk[17]), close=False); xyz = CAB(S); fw = REAR.inv(xyz[:, [0, 2]], (0, 2), (0, REAR.uk[8]))
    seamU = lambda z: float(REAR.inv([(753.5, z)], (1, 2), Rg)[0, 0]); vz = lambda z: float(REAR.inv([(753.5, z)], (1, 2), Rg)[0, 1])
    inner = rp([(141,484.5),(222,484),(231,478),(234,468),(232,458),(222,430),(212,400),(205,384),(196,374),(186,367),(176,365),(141,364.5)]); inn = C(fillet(inner, [0]+[70]*(len(inner)-2)+[0], 10), 4, False)
    out = np.vstack([fw, [[seamU(1093), vz(1093)]], [[seamU(808), vz(808)]]]); out = fillet(out, [16]+[90]*(len(fw)-2)+[40, 3, 3], 10); O = offset(resample(ccw(out), 4), 2.5); I = offset(resample(ccw(inn), 4), 2.5)
    from lc_gate_shell import seam_backing
    seam_backing(REAR,REAR.inv(resample(rp(SEAM),14,False),(1,2),(0,REAR.U/2)),DARK)
    panel('Tail lamp body outer', REAR, [O], RED, 'Lights', off=2, spacing=14, hem=22, r=3, crown=3, step=4)
    # The inner lamp moves as a single unit with the lower gate, including
    # the red upper corner that follows the outside of the upper gate.
    Il=I
    panel('Tail lamp body inner', REAR, [Il], RED, 'Lights', off=2, spacing=14, hem=22, r=3, crown=3, step=4)
    def band(name, L, z0, z1, mat, inset=9):
        P = resample(ccw(L), 3); a, b = vz(z0), vz(z1); lo, hi = min(a, b), max(a, b); Q = offset(P, inset); Q = Q[dist(Q, P) > inset-.4]; Q = resample(ccw(clip_v(Q, lo, hi)), 1.5); g = np.exp(-np.linspace(-2, 2, 11)**2/2); g /= g.sum(); Q = np.stack([np.convolve(np.r_[Q[-5:, c], Q[:, c], Q[:5, c]], g, 'valid') for c in (0, 1)], 1);      # drops folded points, then rounds the corners
        return panel(name, REAR, [Q], mat, 'Lights', off=6.5, spacing=12, hem=4, r=1, crown=1, step=3)
    patch_z = lambda P: P
    from lc_mat import mat as newmat
    prism=newmat('Clear prismatic lens',(205,211,214),.54,.23)
    zb = ((1016,1088),(936,1006),(815,926))
    # 1999 lamps have bulbs. The 1999 owner's manual gives the order in the body lamp, from the top: back-up light, rear turn signal light, stop and tail light. Toyota's 1999 brochure and a photo of the rear of a US truck show a clear band inside a red frame, an amber band below it and a red lamp below that, across the body lamp and the lamp in the back door. The heights of the bands are estimates from the photo.
    z99 = ((1024,1074),(954,1010)); white = newmat('Clear back-up lens',(238,240,236),.1,.3)
    if Y99: band('Reverse lamp outer', O, *z99[0], white, 14); band('Turn signal rear', O, *z99[1], AMBER, 14); band('Reverse lamp inner', Il, *z99[0], white, 14); band('Tail lamp body inner turn', Il, *z99[1], AMBER, 14)
    else: band('Turn signal rear', O, *zb[0], RED); band('Reverse lamp outer', O, *zb[1], prism); band('Reverse lamp inner', Il, *zb[1], prism)
    for lname, L, rows in (() if Y99 else (('outer', O, (840, 868, 896)), ('inner', Il, (840, 868, 896, 1034, 1062)))):
        V, F = [], []; k = 0; hexa = np.linspace(0, TAU, 20, endpoint=False); dome = ((7, 5), (6.8, 6.6), (5.6, 8), (3.4, 8.9))
        P = offset(resample(ccw(L), 5), 16)
        for z in rows:
            for u in np.arange(P[:, 0].min(), P[:, 0].max(), 27):
                p = np.array([[u, vz(z)]])
                if not inside(p, P)[0]: continue
                c, n = REAR(p)[0], REAR.normal(p)[0]; a = np.cross(n, (0, 0, 1)); a /= np.linalg.norm(a); b = np.cross(n, a); V += [c+n*h+q*(a*math.cos(t)+b*math.sin(t)) for q, h in dome for t in hexa]; F += [(k+j*20+i, k+j*20+(i+1) % 20, k+(j+1)*20+(i+1) % 20, k+(j+1)*20+i) for j in range(3) for i in range(20)]+[tuple(k+60+i for i in range(20))]; k += 80
        mesh('Tail lamp LEDs '+lname, V, F, LED, 'Lights', 50, True, True)
    # tailgate furniture
    X = lambda y, z: float(REAR(REAR.inv([(y, z)], (1, 2)))[0, 0])
    import lc_gate_locks
    lc_gate_locks.garnish()
    # 1999: the back door reads "TOYOTA LAND CRUISER", the first word in smaller letters. Photos of a US truck of the 1998 model year
    # show this. The sizes and the places are estimates from those photos. The "V8" mark at the left end is in lc_hatch.py.
    gy = -62 if Y99 else 0
    gx = X(gy, 1040)+21; tx_ = text('LAND CRUISER lettering', 'LAND CRUISER', (gx, gy, 1040), 31, CHROME, 'Trim', space=1.3, depth=5)
    import lc_hatch
    lc_hatch.curve_text(tx_,gy,1040,gx,True)
    if Y99:
        ty = 272; tx2 = X(ty, 1040)+21; t2 = text('LAND CRUISER name, TOYOTA', 'TOYOTA', (tx2, ty, 1040), 19, CHROME, 'Trim', space=1.3, depth=5)
        lc_hatch.curve_text(t2,ty,1040,tx2,True)
    emblem('Tailgate emblem', (X(0, 1168)+6, 0, 1168), 104, CHROME, 'Trim', (0, 1, 0), (-.12, 0, .993))
    x=X(0,915)-25
    box('Rear plate bracket',(x-5,-156,831),(x+6,156,989),BLACK,'Trim',3)
    box('Rear plate',(x+6,-152,834),(x+8,152,986),PLATE,'Trim',2)
    for z in (850,970):
        for y in (-89,89):
            tube('Rear plate fastener',[(x+7,y,z),(x+11,y,z)],5,STEEL,'Trim',6)
    st = fillet(np.array([(-274,1764),(274,1764),(282,1786),(268,1800),(-268,1800),(-282,1786)], float), 9); panel('High-mounted stop lamp', REAR, [REAR.inv(resample(ccw(st), 8), (1, 2))], RED, 'Lights', mirror=False, off=9, spacing=14, hem=16, r=4, crown=3)
    w = lambda y, z, o: np.array([X(y, z)+o, y, z]); tube('Rear wiper arm', [w(140,1196,8), w(128,1206,24), w(30,1258,24), w(-40,1290,22)], [13, 12, 8, 6], BLACK, 'Trim', 10); tube('Rear wiper blade', [w(yy, 1276+31*(t_:=(60-yy)/470)*(1.65-t_), 18) for yy in np.linspace(60, -410, 21)], 5+3*np.sin(np.linspace(0, math.pi, 21)), BLACK, 'Trim', 10)
    # rear step pad
    y = np.linspace(-590, 590, 31); _rp = cubic([-p[1] for p in RPLAN[7:0:-1]]+[p[1] for p in RPLAN[:8]], [p[0] for p in RPLAN[7:0:-1]]+[p[0] for p in RPLAN[:8]]); xx = lambda v: float(_rp(v))-5; R = [[(xx(v)-66, v, 668), (xx(v)-60, v, 676), (xx(v)-20, v, 675), (xx(v)-12, v, 668)] for v in y]; loft('Rear step pad', R, RUBBER, 'Bumpers')
    for i in range(4): R = [[(xx(v)-54+i*9, v, 675), (xx(v)-52+i*9, v, 678.5), (xx(v)-50+i*9, v, 675)] for v in y[1:-1]]; loft(f'Step pad rib {i+1}', R, RUBBER, 'Bumpers')
SECTIONS = [wheels, front, trim, hardware, tail]
