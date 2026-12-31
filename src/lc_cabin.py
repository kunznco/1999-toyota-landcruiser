"""Cabin as separate parts. Part names and fasteners follow Toyota RM970E / RM793E exploded views, which carry no dimensions.
Outer limits come from the traced body, Toyota's measured openings and the published US room figures (inches):
head 39.2 / 39.1 / 36.4, shoulder 62.4 / 61.2 / 61.2, hip 58.6 / 58.6 / 56.3, leg 42.3 / 34.3 / 27.3. Surfaces between those are estimates."""
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe
from lc_mat import mat as newmat
import bpy
from lc_frame import rrect
import lc_controls as ctl
import lc_srs as srs
import lc_grips as grips
import lc_tpws as tpws
import lc_glove as glove
import lc_cargo as cargo
import lc_overhead as overhead
import lc_upholstery as us
import lc_seat_power as seats06
import lc_stack as stack
import lc_junctions as junctions
import lc_points as M
TAU = 2*math.pi; G = 'Cabin'; IN = 25.4
HEADL = newmat('Headliner cloth', (184,166,142), 0, .95); PILL = newmat('Upper trim', (174,154,130), 0, .7); BELT = newmat('Seat belt', (150,132,110), 0, .85); DARKP = newmat('Dark plastic', (40,39,37), 0, .6); SCREEN = newmat('Screen', (12,16,20), 0, .12, .5); MARK = newmat('Dial marks', (235,236,230), 0, .5, 0, 0, 1.5, .5); FOAM = newmat('Bare metal', (118,121,124), .6, .5)
# 1999: the center of the dash and the plate around the shift lever are black in the photos of the 1999 brochure
UPPER = newmat('Interior upper, dark', (74,67,61), 0, .62); CONS = newmat('Center panel, black' if Y99 else 'Center panel, charcoal', (25,24,24) if Y99 else (50,46,43), 0, .5); SILV = newmat('Console panel, black' if Y99 else 'Center panel, silver', (33,32,31) if Y99 else (148,145,141), 0 if Y99 else .35, .78 if Y99 else .42); KEYS = newmat('Center buttons', (112,108,104), .2, .5); WLEA = newmat('Steering wheel leather', (60,54,50), 0, .5); BLEA = newmat('Black leather', (18,18,19), 0, .42)
Sx = lambda x, z: (251+x/S0, 257-(z-995.6)/(S0*1.003))
def SP(P): return [Sx(*p) for p in P]
def side_panel(name, P, mat, off, holes=(), r=18, hem=14, crown=0, spacing=26, mirror=True, group=G, raw=False):
    """inside trim: off is negative, in mm from the outer skin. The face looks into the cabin and the edge folds back toward the body."""
    f = lambda q, rr: s_poly(CAB, fillet(np.array(q if raw else SP(q), float), rr), 0, (0, CAB.uk[17])); return panel(name, CAB, [f(P, r/S0)]+[f(h, r/S0) for h in holes], mat, group, off=-off, flip=-1, spacing=spacing, hem=hem, r=3, crown=crown, mirror=mirror, step=12)
def yin(x, z, inset): p = CAB(CAB.inv([(x, z)], (0, 2), (0, CAB.uk[17])))[0]; return abs(p[1])-inset
def cushion(name, x0, x1, y0, y1, z0, z1, mat, tilt=0, n=5, puff=.07, mirror=False, k=13, m=36, tap=None):
    """soft box with rounded, slightly domed faces"""
    R = []
    for f in 1-np.cos(np.linspace(0, math.pi, k)): 
        f = f/2; e = (1-abs(2*f-1)**5)**.2 if 0 < f < 1 else .5; y = y0+(y1-y0)*f; ring = []
        for t in np.linspace(0, TAU, m, endpoint=False): c, s = math.cos(t), math.sin(t); q = (abs(c)**n+abs(s)**n)**(-1/n); x = (x0+x1)/2+(x1-x0)/2*q*c*(1-puff+puff*e); z = (z0+z1)/2+(z1-z0)/2*q*s*(1-2*puff+2*puff*e); ring.append((x+tilt*(z-z0), y if tap is None else tap[0]+(y-tap[0])*(1-tap[3]*min(max((z-tap[1])/tap[2], 0), 1.05)**2), z))
        R.append(ring)
    return loft(name, R, mat, G, mirror=mirror, sharp=60)
def strap(name, pts, w, ax, mat, mirror=False, t=1.4):
    """flat belt: ax = direction of its width"""
    p = curve(pts, 25); a = np.array(ax, float); a /= np.linalg.norm(a); d = np.gradient(p, axis=0); n = np.cross(d, a); n /= np.linalg.norm(n, axis=1, keepdims=True); return loft(name, [[c-a*w/2-q*t, c+a*w/2-q*t, c+a*w/2+q*t, c-a*w/2+q*t] for c, q in zip(p, n)], mat, G, mirror=mirror, sharp=50)
XF = lambda z: 1108-(z-905)*.13                    # face of the center stack: the top leans to the front of the truck
def face(name, pts, d0, d1, mat, r=5, e=2, mirror=False):
    """flat piece on the center stack. pts = (y, z), d0 to d1 = depth from the face"""
    P = ccw(fillet(np.array(pts, float), r, 5)); I = min((offset(P, k*e) for k in (-1, 1)), key=lambda q: abs(area(q))); q = lambda T, d: [(XF(z)+d, y, z) for y, z in T]; return loft(name, [q(P, d0), q(P, d1-e), q(I, d1)], mat, G, sharp=40, mirror=mirror)
def rect(y0, y1, z0, z1): return [(y0,z0),(y1,z0),(y1,z1),(y0,z1)]
FL, FL2, FC = 605.0, 690.0, 775.0      # carpet height: front, under the third-row feet, cargo
def zfloor(x, y):
    if x < 1330 and y < 0:
        # HF2A projects under the right-hand shoulder. The shaped rise
        # leaves room for the range switch pair, harness and lock motor.
        # Keep the flat selector seat and the passenger seat mounts.
        b0=zfloor(x,-y)
        if x<861 and -700<y<-138:
            # Passenger toe board follows the pan below the evaporator,
            # then drops more steeply ahead of the removable blower. The
            # former planar ramp crossed the fan's withdrawal envelope.
            # The exact pressing is estimated, including the bend line.
            w=float(smooth(135,184,-y))*(1-float(smooth(365,441,-y)))
            b0+=w*(min(b0,810)-b0)
            v=float(smooth(333,396,-y))*(1-float(smooth(615,698,-y)))
            lower=np.interp(x,[604,640,690,756,796,860],[812,782,718,647,613,FL])
            return b0+v*(min(lower,b0)-b0)
        flare=float(smooth(918,968,x))*(1-float(smooth(1164,1260,x)))
        hump=676+34*flare
        k=(1-float(smooth(276,330,-y)))*float(smooth(830,930,x))*(1-float(smooth(1240,1330,x)))
        shoulder=zfloor(x,max(0,-y-50*flare))
        return max(shoulder,b0+(hump-b0)*k)
    # A pressed-up, level shelf around the pump opening. The rise
    # between the seat anchors is local to the left service cover.
    base = np.interp(x,[600,650,700,860,2090,2180,2470,2560],[930,860,790,FL,FL,FL2,FL2,FC])
    if 2040<x<2180 and 116<y<516:
        d=math.hypot(x-2240,y-316)
        base+=(FL2-base)*(1-smooth(128,190,d))
    tun=np.interp(x,[600,700,900,1250,1600,2050,2200],[850,830,792,760,690,640,FL2])
    return max(base,base+(tun-base)*(1-float(smooth(120,215,abs(y))))) if x<2200 else base
def over_wires(vertices):
    """Shape the mat around floor looms. Trunks hug the sills and follow
    the seat-step ramp. Drop the relief as branches leave the carpet."""
    import json
    from pathlib import Path
    paths = json.loads(Path(__file__).with_name('lc_wiring_lines.json').read_text())
    vertices=np.asarray(vertices)
    xy=vertices[:,:2]
    # The floor bundles descend behind the cowl trim before passing
    # under the mat. Turn the carpet edge inboard at both bends.
    toe=smooth(764,805,xy[:,0])*(1-smooth(845,900,xy[:,0]))
    xy[:,1]-=np.sign(xy[:,1])*np.maximum(abs(xy[:,1])-670,0)*toe*.56
    lift=np.zeros(len(vertices))
    for name, line in paths.items():
        if name.startswith(('Floor No.1 wire','Floor No.2 wire','Rear heater wire#SI','Fuel pump wire')):
            radius=10 if '#S' in name or '#ID' in name else 8
            if any(j in name for j in ('>BJ','>BK','>STM','>STO','>RHU')):radius=5
            # Console leads ride above the tunnel shoulder. Shaping the
            # carpet over Ig1 here would bury its middle while leaving
            # both ends above the surface.
            if name.endswith(('>C25','>C27','#Ig1>STO')):continue
            if name.endswith(('#BPL>SO','#BPR>RSO')):radius=12
            for start, end in zip(line,line[1:]):
                a,b=np.asarray(start,float),np.asarray(end,float)
                if min(a[0],b[0])>2460 or min(a[2],b[2])>717: continue
                va=a[2]-zfloor(*a[:2])
                vb=b[2]-zfloor(*b[:2])
                if min(va,vb)>16 or max(va,vb)<-16:continue
                d=b[:2]-a[:2]
                if d@d<.0001:continue
                mask=np.all((xy>np.minimum(a,b)[:2]-50)&(xy<np.maximum(a,b)[:2]+50),axis=1)
                q=xy[mask]-a[:2];t=np.clip((q@d)/(d@d),0,1)
                dist=np.linalg.norm(q-d*t[:,None],axis=1)
                fade=1-smooth(radius+12,radius+38,dist)
                rise=np.clip((1-t)*va+t*vb+radius+6,0,radius+16)
                lift[mask]=np.maximum(lift[mask],fade*rise)
    # Short molded rise where the passenger-side edge of the tunnel
    # rolls down to the footwell over the transfer extension.
    x,y=xy.T
    pad=13*smooth(1176,1199,x)*(1-smooth(1230,1274,x))
    pad*=smooth(-234,-204,y)*(1-smooth(-192,-154,y))
    vertices[:,2]+=np.maximum(lift,pad)
    return vertices
def floor():
    import lc_column
    lc_column.floor(zfloor)
    fw = lambda x, w: float(np.interp(x, [2355, 2400], [w, 589]))                              # the floor narrows between the rear wheel wells
    # The leading flange follows the pressed dash panel. Hold the
    # second row at a fixed station so the column and evaporator drain
    # apertures remain round in their own planes.
    from lc_underhood import wall_x
    def leading(points,carpet):
        for j in range(m):
            _,y,_=points[j]
            x=float(wall_x(y))+ (5.0 if carpet else .42)
            points[j]=(x,y,zfloor(x,y)-(0 if carpet else 14))
        return points
    with part('Front floor panel', 'Floor', 'estimated', 25, 'welded', '', (0, 0, -1)):
        X=np.r_[604.,620.,np.linspace(604,900,12)[1:],np.linspace(920,1280,19),
                np.linspace(1320,1970,10),np.linspace(1990,2355,22),np.linspace(2400,2580,7)]
        Y=np.array(sorted({*np.linspace(-774,774,61),*np.arange(-322,-123,12)}))
        m=len(Y)
        # Beside the cowl the sheet ends inside the wall of the kick trim.
        def edge(x,y):
            lim=774-19*float(smooth(742,768,x)*(1-smooth(862,890,x)))
            return float(np.clip(y,-lim,lim))
        V=leading([(x,edge(x,y),zfloor(x,y)-14) for x in X for y in Y*fw(x,774)/774],False)
        import lc_pump
        lc_pump.floor_opening(V,m,zfloor,FOAM)
    import lc_dash_support
    lc_dash_support.floor_brackets(zfloor)
    with part('Front floor carpet', 'Floor', 'estimated', 25, 'clips', '', (0, 0, 1), 'Front seat adjuster; Rear No.1 seat hinge; Rear No.1 seat lock cover; Rear console box; Front console box'):
        Y=np.linspace(-768,768,129)
        m=len(Y)
        X=np.r_[612.,620.,np.linspace(612,900,18)[1:],np.linspace(918,2005,60),
                np.linspace(2014,2355,28),2367.,np.linspace(2400,2470,4)]
        V=leading([(x,y,zfloor(x,y)) for x in X for y in Y*fw(x,768)/768],True)
        from lc_shift import tunnel
        faces=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j)
               for i in range(len(X)-1) for j in range(m-1)]
        # Two short cut-outs for the floor-to-seat takeoffs. The mat
        # stays intact over the crossover. The exact cut shape is estimated.
        seat_row=int(np.searchsorted(X,1352))-1
        faces=[f for f in faces if not (f[0]//m==seat_row and
               abs(abs((Y[f[0]%m]+Y[f[1]%m])*.5)-227)<11)]
        for j,y in enumerate(Y):
            if abs(abs(y)-227)<14:
                q=(seat_row+1)*m+j
                V[q]=(1365,y,V[q][2])
        # The rear heater lead rises from beneath the lining to the
        # fan below the driver seat. Shape a small local exit in the
        # carpet alone. The sheet metal remains continuous.
        heater_row=int(np.searchsorted(X,1536))-1
        faces=[f for f in faces if not (f[0]//m==heater_row and
               456<.5*(Y[f[0]%m]+Y[f[1]%m])<480)]
        for j,y in enumerate(Y):
            if 456<=y<=480:
                for i,x in ((heater_row,1522),(heater_row+1,1550)):
                    q=i*m+j
                    V[q]=(x,y,V[q][2])
        faces=lc_dash_support.carpet_relief(faces,Y,X)
        V,faces=tunnel(over_wires(V),faces,zfloor,carpet=True)
        import lc_front_ac
        V,faces=lc_front_ac.foot_opening(V,faces,zfloor,True)
        from lc_rack import toe_opening
        V,faces=toe_opening(V,faces,zfloor,True)
        mesh('fc',V,faces,CARPET,G,40)
    import lc_row2
    with part('Rear floor panel', 'Floor', 'estimated', 25, 'welded', '', (0, 0, -1)):
        box('rf', (2570,-589,FC-20), (3326,589,FC-14), FOAM, G)
        box('rfb', (3326,-700,FC-20), (3800,700,FC-14), FOAM, G)
        box('rfc', (3326,-770,FC-26), (3790,770,FC-15), CARPET, G)
        lc_row2.tether_holes()
        import lc_rear_cooling
        lc_rear_cooling.floor_pan(FOAM,G)
    with part('Cargo floor carpet', 'Cargo', 'estimated', 25, 'hooks and clips', '', (0, 0, 1), 'Rear No.2 seat leg'): loft('cc', [[(x,-w,FC-10),(x,w,FC-10),(x,w,FC),(x,-w,FC)] for x in np.r_[2470:3211:45,3220:3390:6,3390:3771:10] for w in (yq(x,FC)-4,)], CARPET, G, sharp=30); lc_row2.tether_holes()
    with part('Cargo tie-down hook', 'Cargo', 'estimated', 40, '1 bolt', '', (0, 0, 1)):
        for x, y in ((2650, 505), (3700, 600)): pipe('h', [(x-22,y,FC+6),(x-20,y,FC+16),(x,y,FC+24),(x+20,y,FC+16),(x+22,y,FC+6)], 3.5, CHROME, G, 10, True, 5); box('b', (x-32,y-13,FC+.4), (x+32,y+13,FC+4), DARKP, G, 2, True)
    cargo.floor()
    grips.threshold(FC,DARKP)
    for nm, x0, x1 in (('Front', 770, 1690), ('Rear', 1800, 2330)):
        with part(nm+' door scuff plate', 'Floor', 'estimated', 25, 'clips', '', (0, 0, 1)): loft('sp', [[(x,770,FL+1),(x,773,FL+6),(x,796,FL+4),(x,802,FL-6),(x,803,540),(x,799,540),(x,797,FL-4)] for x in np.linspace(x0, x1, 12)], PILL, G, mirror=True); [box('rib', (x0+60,y,FL+3), (x1-60,y+3,FL+7), DARKP, G, 0, True) for y in (776,783,790)]
    with part('Rear step plate','Floor','estimated',36,out=(0,0,1),move='Rear door scuff plate #'):
        # RM0000018Y5000X. Inner tread, distinct from the sill molding.
        # The two screws fasten a separate plate on top of the carpet.
        # Its crown clears the side wiring channel.
        # Match the carpet grid at the steep edges of the loom relief.
        # The mirrored plates clear whichever floor bundle sits higher.
        X=np.r_[1854,np.linspace(918,2005,60)[-9:],np.linspace(2014,2355,28)[:9],2118]
        Y=[655,660,672,684,696,708,720,732,744,756,768]
        base=over_wires([(x,s*y,zfloor(x,s*y)) for s in (1,-1) for x in X for y in Y])
        p,r=np.reshape(base,(2,len(X),len(Y),3))
        p[:,:,2]=np.maximum(p[:,:,2],r[:,:,2])
        skirt=lambda row:[tuple(x+[0,0,10]) for x in row]+[tuple(x+[0,0,3]) for x in row[::-1]]
        loft('tread',[skirt(row) for row in p],PILL,G,mirror=True)
        for j in range(1,len(Y)-1):
            for x in np.arange(1871,2090,22):
                y=Y[j];x=x+6*(j%2)
                z=np.interp(x,X,p[:,j,2])+10.4
                box('grip',(x-7,y-2,z-.9),(x+7,y+2,z+1.7),DARKP,G,1.05,True)
        for x in (1888,2072):
            z=np.interp(x,X,.5*(p[:,4,2]+p[:,5,2]))+10.2
            lathe_v('screw',(x,702,z),[(.1,-.4),(6,-.4),(5,2),(.1,2)],STEEL,G,16,True)
def trims():
    yb = lambda x, z: yin(x, z, 62)
    junctions.kickpanel(PILL)
    import lc_checks
    lc_checks.front_trim(PILL)
    grips.trim(PILL)
    rear_trim()

ys = lambda x, z: yin(x, max(z, 700), 74)
WW0, WW1, WY, WZ = 2470, 3270, 42.25*IN/2, 985       # wheel wells: 42 to 42.5 in apart (owner and vendor tape measurements)
def yq(x, z): w0 = WW0+float(np.interp(z, [800,930], [0,110])); h = float(smooth(w0-70, w0+40, x)*(1-smooth(WW1-40, WW1+90, x))*(1-smooth(WZ-55, WZ+45, z))); a = min(ys(x, z), np.interp(x,[2580,2690,3080,3340,3440,3530,3610,3700,3780],[716,746,732,669,655,662,662,696,719])); return a-(a-WY)*h
def rear_trim():
    with part('Quarter trim panel, upper', 'Trim', 'estimated', 25, 'clips', '', (0, -1, 0)): side_panel('qu', [(1036,184),(1030,46),(1100,40),(1262,42),(1292,54),(1330,150),(1332,184)], PILL, -56, holes=[], r=12, raw=True, spacing=22) if 0 else panel('qu', CAB, [s_poly(CAB, fillet(np.array(SP([(2604,1250),(2592,1384),(2577,1499),(2562,1640),(2560,1690)])+[(1100,40),(1262,43),(1290,56),(1326,150),(1328,184)], float), 6), 0, (0, CAB.uk[17])), s_poly(CAB, fillet(np.array(QWIN, float), 9), 0, (0, CAB.uk[17]))], PILL, G, off=62, flip=-1, spacing=22, hem=8)
    import lc_aux_boxes as bins
    X=np.array(sorted({*np.linspace(2400,3780,62),3503,3655,3530,3665,
             2967,3198,3469,2961,3204,3475,2953,2957,3212,3484}))
    Z=np.array(sorted({*np.linspace(FC-6,900,9),*np.linspace(920,1050,10),
             *np.linspace(1075,1232,8),802,1116,819,978,1018,1118,1132,1214,1220,1227}))
    m=len(Z)
    xf = lambda z: float(np.interp(z, [760,786,828,857,882,934,1045,1161,1232], [2440,2482,2526,2578,2632,2652,2645,2631,2612]))
    with part('Quarter trim panel', 'Trim', 'estimated', 30, 'clips and 3 bolts', '', (0, -1, 0), 'Rear No.2 seat cushion; Quarter trim panel, upper'):
        V = []
        for x in X:
            for z in Z:
                xe=float(np.interp(z,[980,1232],[3780,3670]))
                u=xf(z)+(x-2400)/(2840-2400)*(2840-xf(z)) if x<=2840 else min(x,3665)+max(x-3665,0)/(3780-3665)*(xe-3665)
                V.append((u,yq(u,z),z))
        q=np.array(V)
        for sign,k in ((1,'L'),(-1,'R')):
            grid=q if sign==1 else bins.panel(q)
            F=[]
            for i in range(len(X)-1):
                for j in range(m-1):
                    n=i*m+j
                    x,_,z=(q[n]+q[n+m+1])*.5
                    # Separate access panel and cooler inlet. Keep the lip
                    # covered all round but leave an actual opening.
                    if sign==1 and 3503<x<3655 and 802<z<1116:continue
                    if sign<0 and 3530<x<3654 and 819<z<978:continue
                    if sign<0 and any(a<x<b and lo<z<hi for a,b,lo,hi in (bins.UPPER,bins.LOWER)):continue
                    F.append((n,n+m,n+m+1,n+1)[::sign])
            with part('Quarter trim panel '+k,'Trim','estimated',35,'clips and retainers','',(0,-sign,0),'Rear No.2 seat cushion; Quarter trim panel, upper'):
                mesh('qt',grid*[1,sign,1],F,PILL,G,45)
    cargo.quarter(yq,PILL)
    bins.build(PILL)
    rear_gate_trim()

def rear_gate_trim():
    import lc_hatch, lc_gate_locks
    lc_gate_locks.trim(PILL,CARPET,FC)
    lc_hatch.build(PILL)
def roof():
    import lc_roofliner as liner
    with part('Roof headlining','Roof trim','estimated',25,
              'Clips and removable trim',out=(0,0,-1),
              move='Sun visor; Double visor; Visor holder; Assist grip, front; Assist grip, rear; Assist grip, third row; Overhead console; Room lamp, center; Room lamp, rear; Front pillar garnish; Center pillar garnish, upper; Roof headlining rear trim'):
        liner.headliner(PILL,HEADL)
    zr = lambda x, y: float(ROOFF(ROOFF.inv([(x, y)], (0, 1)))[0, 2])-44
    liner.shade(PILL,HEADL)
    overhead.forward(zr,PILL,HEADL)
    overhead.edges(zr,PILL,HEADL)
    overhead.nr.room_lamps(zr,PILL)
    overhead.hvac(PILL,HEADL)
    for i, (x, lab) in enumerate(((1520, 'Assist grip, front'), (2260, 'Assist grip, rear'), (2980, 'Assist grip, third row'))):
        with part(lab,'Roof trim','estimated',40,'Two covered mountings',out=(0,-1,-.4)):
            liner.grip(x,zr(x,618)-22,PILL)
    import lc_checks
    lc_checks.front_grip(PILL)
def open_knee_return(sheet):
    # This removable trim spans the gap. Keep the little returns at
    # either end. Repeating the pad behind it would cover the diagnostic
    # recess, steering aperture, key, TPWS and pull handles.
    import bmesh
    bm=bmesh.new()
    bm.from_mesh(sheet.data)
    low,high=.2078,.7013
    for y in (low,high):
        bmesh.ops.bisect_plane(bm,geom=[*bm.verts,*bm.edges,*bm.faces],
                               plane_co=(y,0,0),plane_no=(1,0,0),dist=1e-7)
    remove=[f for f in bm.faces if low<f.calc_center_median()[0]<high]
    bmesh.ops.delete(bm,geom=remove,context='FACES')
    bm.to_mesh(sheet.data)
    bm.free()


def dash():
    A = 'Instrument panel'
    import lc_dash_support
    lc_dash_support.build()
    with part('Instrument panel', A, 'traced', 25, '6 bolts and 2 nuts plus 2 bolts to passenger airbag', 'passenger airbag bolts 20', (1, 0, .2), 'Combination meter; Multi-display (navigation); Glove compartment door; Lower No.1 panel; Steering column'):      # shape after photos of a 2006 US truck
        side = [(628,1206),(640,1234),(760,1246),(900,1240),(1000,1216),(1058,1172),(1088,1112),(1092,1066),(1082,1046)]; mid = [(628,1206),(640,1238),(760,1252),(900,1250),(1010,1238),(1066,1222),(1084,1208),(1066,1198),(1040,1046)]; low = [(1080,1046),(1070,1034),(1050,1000),(1010,960),(930,900)]
        # Narrow the end caps below the registers for clearance at the
        # door switch shelf. Both caps follow the same edge as the dash.
        def edge(y,z):
            return y*(1-.055*float(smooth(960,1120,z))-.062*float(smooth(616,764,abs(y)))*(1-float(smooth(1010,1120,z))))
        def row(p,y):
            b=1-.05*(abs(y)/762)**3
            dz=-14*(abs(y)/762)**2
            return [(max(640+(x-640)*b,600+72*(abs(y)/762)**2),edge(y,z),z+(dz if z>1100 else 0)) for x,z in p]
        Y = sorted({-616,616,609,610,611,613,614,617,618.5,620,-585,-576,-239,-230,*np.linspace(-764, 764, 41).tolist(), *np.linspace(-240, 240, 97).tolist(), *np.linspace(554,606,14).tolist()}); w = lambda y: float(smooth(236, 176, abs(y))); R = [row([(a[0]+(b[0]-a[0])*w(y), a[1]+(b[1]-a[1])*w(y)) for a, b in zip(side, mid)], y) for y in Y]; R2 = [row([(x+(m-x)*w(y), z) for (x, z), m in zip(low, (1042,1040,1036,1032,1028))], y) for y in Y]
        # A single return on the pad arches around the meter. It tapers
        # into the upper and side sections without an overlapping cap.
        upper=[]
        for row_,yp in zip(R,Y):
            y=row_[6][1]
            k=float(smooth(152,187,y)*smooth(585.85,575.85,y))
            h=1-min(1,abs(y-372)/224)**2
            v=1177+30*h
            shapes=[(row_[i][0],row_[i][2]) for i in range(6)]
            shapes += [(1091,1215+23*h),(1108,1205+22*h),(1117,v+7),
                       (1112,v),(1080,v-1),(1015,v-2),(1015,1066),(1031,1046)]
            stock=row_[:6]+[tuple(row_[5][j]*(1-u)+row_[6][j]*u for j in range(3)) for u in (.22,.45,.68,.84,.96)]+row_[6:]
            current=[]
            for i,((xx,yy,zz),(u,vv)) in enumerate(zip(stock,shapes)):
                if i in (3,4,5):
                    vv=(1244+19*h,1248+22*h,1236+22*h)[i-3]
                current.append((xx+(u-xx)*k,yy if i<5 else y,zz+(vv-zz)*k))
            upper.append(current)
        # The pad turns down on the two sides of the center stack only.
        # Leave a genuine service opening behind the receiver and display.
        lb=min(range(len(Y)),key=lambda j:abs(Y[j]+125))
        rb=min(range(len(Y)),key=lambda j:abs(Y[j]-125))
        import lc_registers
        lc_registers.pad(upper,lb-19,rb+20,UPPER)
        lc_dash_support.pad_support()
        a,b=Y.index(-585),Y.index(-230)
        for part_ in (slice(None,a+1),slice(b,lb-4),slice(rb+5,None)):
            lower=loft('lower',R2[part_],DASH,G,closed=False,caps=False,sharp=45)
            if part_.start==rb+5:
                open_knee_return(lower)
        # Keep the recess behind the glove compartment door accessible.
        loft('lintel',[r[:2]+[(1040,r[1][1],1030)] for r in R2[a:b+1]],DASH,G,closed=False,caps=False,sharp=45)
        glove.liner(DASH)
        ex = ((782,905),(782,1040),(676,1040))
        for k,sg in ((0,-1),(-1,1)):
            end=ex if sg==1 else ((859,905),(856,916),(825,916),(817,905),*ex)
            pts=upper[k]+R2[k][1:]+[(x,edge(sg*764,z),z) for x,z in end]
            mesh('ip end',pts,[tuple(range(len(pts)))],UPPER,G,45)
        legend=ctl.label('SRS AIRBAG',(1084.,-510,1076),5.14,56,ctl.PRINT)
        yz=np.array([(p.co.x,p.co.z) for p in legend.data.vertices])*1000.
        xx=lc_registers.surface(yz[:,0],yz[:,1])
        for p,u in zip(legend.data.vertices,xx):p.co.y=(u+.39)*.001
        stack.aperture('surround, upper',[(1046,184),(1120,184),(1172,183),(1204,166)],121,-57,-40.5,UPPER,XF)
        stack.aperture('surround, lower',[(858,142),(896,150),(901,153),(930,172),(988,198),(1045,206)],lambda z:139 if z>=930 else (130 if z<900 else 121),-90,-5,UPPER if Y99 else DASH,XF)
        stack.cheeks(XF,glove.front_x,DASH,UPPER,upper)
        face('display hood',rect(-124,124,1195,1205),-92,-42 if Y99 else -5,UPPER,3)
    stack.brackets()
    stack.amplifier()
    import lc_defrost as demist
    demist.nozzle()
    demist.side_ducts()
    demist.sensors()
    ctl.cluster()
    with part('Multi-display (navigation)', 'Audio', 'traced', 25, '2 screws and 2 bolts', '', (1, 0, 0), 'Front A/C amplifier'):
        import lc_center_face as center
        if not Y99: center.screen()               # 1999: no display. Only the 2006 housing behind the dash stays in this part
        stack.display()
    with part('Center register', A, 'traced', 25, 'clips', '', (1, 0, 0)):
        # 1999: round upper corners, an estimate from photos of a US truck of the 1998 model year
        face('side', stack.RIM99[3:] if Y99 else [(122,904),(151,920),(170,948),(181,994),(186,1060),(181,1130),(170,1172),(152,1194),(122,1194)], -40, 0, CONS, 6, 3, True)
        # Short coupler leads from both registers to the lower panel.
        from lc_lib import cut
        cut(face('switch opening',rect(134,168,937,1019),-59,-6,BLACK,3,1,'L')[0])
        if not Y99: cut(face('lamp opening',rect(135,167,991,1017),-49,-9,BLACK,2,1,'R')[0])      # 1999: no lamp for the passenger airbag beside the right vent. View B in OM60850U names none
        for c in box('lead exit',(1037,108,1009),(1073,157,1030),BLACK,G,2,True): cut(c)
        # 1999: two switches, the hazard switch above the one for the center differential lock (OM60850U, view B). The antenna switch is in the clock strip
        for z,r,w in ((960,7.7,14.2),(1001,11.5,13.5)) if Y99 else ((947,6,13),(970,6,13),(1001,8,16)):
            cut(face('switch recess',rect(151-w,151+w,z-r,z+r),-18,12,BLACK,r-.7,1,'L')[0])
        center.outlets()
        center.clips()
        if not Y99: face('airbag lamp', rect(139,167,994,1014), -2, 4, BLACK, 7, 1.5, 'R')
    stack.panel_switch(XF)
    for label,z in (('Center differential lock switch',960 if Y99 else 947),('Antenna switch knob',970),('Hazard warning switch knob',1001)):
        with part(label,A,'traced',20,out=(1,0,0),move='' if Y99 and z==970 else stack.SW1):
            if Y99 and z==970:
                center.antenna99()
            elif Y99 and z==1001:
                face('hazard switch',rect(138.1,163.9,990.1,1011.9),-3,4,BLACK,4,1.5)
                face('hazard mark',[(143.6,994.8),(158.4,994.8),(151,1007.4)],3,4.6,RED,1,.4)
            elif Y99:
                face('oval switch',rect(137.4,164.6,z-7.1,z+7.1),-5,4,BLACK,6.4,1.4)
                ctl.stack_key(z)
            elif z==1001:
                face('hazard switch',rect(135.6,166.4,993.6,1008.4),-3,4,BLACK,6,1.5)
                face('hazard mark',[(145,997),(157,997),(151,1006)],3,4.6,RED,1,.4)
            else:
                face('oval switch',rect(138.4,163.6,z-5.6,z+5.6),-5,4,BLACK,5.4,1.4)
                ctl.stack_key(z)
    # Keep both sets of legends attached during an exploded view.
    for side in ('L','R'):
        with part('Center register '+side,A,'traced',25,'clips','',(1,0,0)):
            ctl.center_switches(side)
    stack.integration()
    with part(stack.PANEL, 'Air conditioning', 'traced', 25, out=(1,0,0),move='Radio receiver bracket R'):
        center.control_panel99() if Y99 else center.control_panel()
    with part(stack.KNOBS, 'Air conditioning','traced',28,out=(1,0,0),move=stack.PANEL):
        [face('oval key', rect(y-15.5,y+15.5,921,936), -8.45, .25, center.CAP, 6, 1.4) for y in (63, 20, -23, -67)]
        ctl.lower_controls()
    with part('Center lower cluster finish panel', A, 'traced', 25, 'clips', '', (1, 0, 0)):
        face('bay', [(-108,862),(108,862),(132,892),(-132,892)], -40, -4, UPPER if Y99 else BLACK, 7, 2); [lathe_x('o', (XF(876)-4,y,876), [(.1,6),(10,6),(13,3),(13,0)], SATIN, G, 22) for y in (-16, -88)]
        face('ash tray',rect(15,91,864,888),-7,-.6,UPPER if Y99 else BLACK,5,1)
        face('handle',rect(30,76,871,877),-1,3,ctl.PRINT,1,.3)
        lathe_x('lighter',(XF(876),-16,876),[(.05,7),(7,7),(8,4),(8,0)],BLACK,G,20)
        lathe_x('12V cover',(XF(876),-88,876),[(.05,4),(10,4),(11,3),(11,1)],BLACK,G,20)
        ctl.bezel_label('12V',-88,876,4.57,3,14)
    with part('Radio receiver', 'Audio', 'traced', 25, '4 bolts', '', (1, 0, 0), stack.PANEL):
        if Y99: center.frame99(); center.receiver99()               # 1999: the radio sits between the center vents. Its surround and the clock strip belong to this part
        else: center.receiver(); stack.receiver()
    lc_registers.registers()
    overhead.nr.gps()
    glove.assembly(DASH)
    with part('Lower No.1 panel', A, 'traced', 30, '2 bolts, clips', '', (1, 0, -.3)):
        skin=loft('l1', [[(1074+d-(1040-z)*.34, y, z) for y, d in ((208,-14),(220,6),(686,6),(701,-23))] for z in (846, 860, 1030, 1039.4)], DASH, G); xl = lambda z: 1080-(1040-z)*.34
        from lc_lib import cut
        # Factory panel has a broad U-return under the column, a key
        # barrel aperture and separate sockets for both release pulls.
        cut(prism('column relief',fillet([(302,1091),(302,958),(317,936),(429,936),
            (445,955),(445,1091)],11),923,1121,DASH,G,
            frame=lambda y,z,x:np.stack([x,y,z],-1)))
        cut(lathe_x('key bore',(1085,258,1012),[(.1,-87),(22,-87),(22,40),(.1,40)],DASH,G,28))
        cut(box('lever aperture',(964,607,849.35),(1058,683,896),DASH,G))
        # Recess for the cable bending forward from the top of DLC3.
        cut(box('DLC3 exit',(979,281,837),(1011,301,859),DASH,G,2))
        # Lower return and clip recess for the downward-facing DLC3.
        # Side retainers are on the socket, so removing the connector
        # leaves an aperture behind in the trim.
        loft('knee return',[[(x,y,z) for x,z in
             ((1002,856),(1015,851),(1022,827),(1022,815),
              (1013,814),(1012,824),(1006,846))]
             for y in (223,274,322,357)],DASH,G,sharp=48)
        for y in (254,319):
            box('socket surround',(976,y,814),(1016,y+16,819),DASH,G,1.4)
        box('back edge',(976,254,814),(989,335,819),DASH,G,1)
        for y in (259,326):
            box('knee rib',(984,y,819),(1013,y+3,848),DASH,G,1)
        ctl.knee_switches(xl)
        # SET button and T27 connector through the driver trim and bezel.
        cut(box('dimmer aperture',(1028,600.06,1009.1),(1088,621.94,1028.9),DASH,G,.95))
        cut(box('TPWS aperture',(994,677.2,974.5),(1080,697.8,1000),DASH,G,.8))
        # R7 and its duct sit immediately behind a slotted section.
        cut(prism('R7 seat',[(966,932),(xl(932)-2,932),(xl(996)-2,996),
              (966,996)],218,256,DASH,G),[skin])
        for y in range(228,246,4):
            cut(box('sensor slot',(1027,y,944),(1060,y+2,960),DASH,G,.6),[skin])
        import lc_column
        lc_column.releases(xl)
        lathe_x('key bezel',(1085,258,1012),[(20,-14),(23,-14),(32,-10),(34,0),(32,11),(25,15),(20,14),(20,-14)],DASH,G,36)
    srs.passenger()
    tpws.cabin()
    from lc_detail import WZ
    tpws.wheels(WZ)
    for sign in (1,-1): junctions.junction(sign)
def steering():
    import lc_handwheel
    import lc_column
    lc_handwheel.build(WLEA,DARKP)
    lc_column.covers(WLEA)
    lc_column.switches()
    lc_column.pedal()
    lc_column.rest()

def console():
    import lc_shift
    A = 'Console'
    def handle_opening():
        from lc_lib import cut
        cut(box('brake lever slot',(1399,85,813),(1492,108,912),BLACK,G,8))
    with part('Front console box', A, 'estimated', 30, '4 screws', '', (0, 0, 1), 'Front console panel'):
        loft('fc', [
            # Molded inverted U-section. Leave the yaw sensor, loom and
            # selector in the cavity instead of cutting them into a block.
            [(x,y,h) for y,h in ((-b,z0),(-w,z0+19),(-w,z-11),(-w+11,z),
                 (w-11,z),(w,z-11),(w,z0+19),(b,z0),
                 (b-7,z0),(w-7,z0+21),(w-7,856),
                 (7-w,856),(7-w,z0+21),(7-b,z0))] for x, w, z in ((1105,137,860),(1120,136,861),(1300,132,873),(1499,128,885)) for b,z0 in ((118,zfloor(x,0)+3),)], DASH, G)
        handle_opening()
        lc_shift.console_apertures()
        seats06.heater_switch_openings()
    with part('Front console panel', A, 'traced', 25, 'clips', '', (0, 0, 1), 'Shift lever knob; Transfer shift lever knob'):      # silver plate in a black panel, steel shift gate (photos)
        zc = lambda x: 862+(x-1036)*.055; top = lambda n, P, d0, d1, m, r=5, e=1.5: (lambda Q: loft(n, [[(a, b, zc(a)+d) for a, b in T] for T, d in ((Q, d0), (Q, d1-e), (min((offset(Q, k*e) for k in (-1, 1)), key=lambda q: abs(area(q))), d1))], m, G, sharp=40))(ccw(fillet(np.array(P, float), r, 5)))
        top('panel', [(1119.6,-114),(1500,-114),(1500,114),(1119.6,114)], 0, 7, BLACK, 8)
        top('brake recess',[(1395,83),(1496,83),(1496,110),(1395,110)],5,9,BLACK,11,1)
        handle_opening()
        top('plate rim', [(1122,-92),(1392,-100),(1392,100),(1122,92)], 4, 9, BLACK if Y99 else SATIN, 34); top('plate', [(1129,-85),(1385,-93),(1385,93),(1129,85)], 5, 10.4, SILV, 30)
        top('gate frame', [(1184,2),(1334,2),(1334,80),(1184,80)], 8, 13.5, BLACK if Y99 else CHROME, 12, 2.5); top('gate plate', [(1192,10),(1326,10),(1326,72),(1192,72)], 11, 14.4, SILV if Y99 else SATIN, 8, .6); W = [(1200,32),(1222,32),(1222,24),(1250,24),(1250,32),(1272,32),(1272,40),(1294,40),(1294,42),(1318,42),(1318,54),(1282,54),(1282,50),(1262,52),(1262,46),(1236,46),(1236,50),(1200,50)]
        if Y99: W = [(1200,35),(1318,35),(1318,47),(1200,47)]               # 1999: a straight slot, P R N D 2 L (OM60850U)
        top('gate slot', W, 13.6, 15, BLACK, 2, .3)
        lc_shift.gate(W)
        for x,word in zip((1208,1233,1251,1270,1290,1309),('P','R','N','D','2','L') if Y99 else ('P','R','N','4-D','3','2-L')):
            top('range',[(x-4,56),(x+4,56),(x+4,70),(x-4,70)],14,15.2,BLACK,1.2,.25)
            ctl.top_label(word,x,63,zc(x)+15.6,5.3,12,ctl.NEEDLE if word=='R' else ctl.GEAR if word=='N' else ctl.INK)
        top('release',[(1196,57),(1201,57),(1201,69),(1196,69)],14,16,BLACK,2,.3)
        if Y99:                                    # 1999: the driving pattern button and, behind it, the second start button, on the driver's side of the front end of the gate (OM60850U, pages 2 and 100). The word 2nd is in the drawing of page 100. The base and the sizes are estimates
            top('button base', [(1187,82),(1237,82),(1237,103),(1187,103)], 4, 12.4, BLACK, 6, 1)
            for x, word in ((1201,''),(1223,'2nd')):
                top('button', [(x-8,86),(x+8,86),(x+8,99),(x-8,99)], 12, 14.8, ctl.PRINT, 2.6, .5)
                if word: ctl.top_label(word, x, 92.5, zc(x)+15.1, 4.2, 11)
        top('transfer opening', [(1148,-84),(1266,-84),(1266,-14),(1148,-14)], 9, 11.4, BLACK, 14, .6)
        lc_shift.opening(lc_shift.rail(1161,1253,-74,-27,12),840,896)
        lc_shift.transfer_boot(BLEA,zc)
        seats06.heater_switch_openings()
        for s,L in ((1,'L'),(-1,'R')):
            seats06.heater_switch(s,L,top,zc)
        top('rear lid', [(1404,-108),(1494,-108),(1494,79),(1404,79)], 5, 9.5, BLACK, 8)
    with part('Shift lever knob', A, 'traced', 25, 'threads on', '', (0, 0, 1)):
        if Y99: lc_shift.knob99()                  # 1999: a tall leather knob with a flat top, the lock release button and the overdrive switch on the driver's side
        else: tube('kn', [(1207,41,956),(1204,41,966),(1201,41,985),(1197,41,1010),(1193,41,1030),(1190,41,1040),(1189,41,1045)], [11,14,18,21.5,21.5,16,6], BLEA, G, 22, False, (1, 1.15))
        if not Y99: ctl.lever_stitch([(1207,41,956,11),(1204,41,966,14),(1201,41,985,18),(1197,41,1010,21.5),(1193,41,1030,21.5),(1190,41,1040,16)])
        if not Y99: tube('ferrule',[(1208,41,948),(1207,41,957)],[10,11],SATIN,G,24)
    with part('Shift lever', A, 'estimated', 30, '6 bolts', '8.3', (0,0,1),
              'Front console panel; Transmission shift control rod'):
        lc_shift.automatic_lever(zfloor)
    with part('Transfer shift lever knob', A, 'estimated', 30, 'threads on', '', (0, 0, 1)):
        tube('kn', [(1212,-59,936),(1210,-59,948),(1207,-59,966),(1204,-59,984),(1203,-59,990)], [11,14,18,18,12], BLEA, G, 20)
        lathe_v('pattern',(1203,-59,990),[(.1,1.7),(11,1.7),(12,1),(12,-1)],BLACK,G,28)
        for x,mark in ((1197,'H'),(1203,'N'),(1209,'L')):
            ctl.top_label(mark,x,-61,992.02,4,6,slope=0)
            lathe_v('dot',(x,-54,992),[(.05,.4),(1,.4),(1,-.4)],ctl.INK,G,10)
        tube('slot',[(1197,-54,992),(1209,-54,992)],.41,ctl.INK,G,5)
    with part('Transfer shift lever', A, 'estimated', 30, '4 bolts', '19', (0,0,1),
              'Front console panel; Transfer shift lever rod'):
        lc_shift.range_lever(zfloor)
    import lc_console_audio as caudio
    caudio.rear(zfloor,cushion,CONS,SILV,SCREEN)
def net(n, L, a, b, x, bz, back, t):
    """pocket with a net on the back of a front seat"""
    y0, y1, z0, z1 = a+92, b-92, bz+104, bz+350; X = lambda z, d=0: x+d+t*(z-bz); fr = fillet(np.array([(y0,z0),(y1,z0),(y1-10,z1),(y0+10,z1)], float), 26); tube('pocket rim', [(X(z, 4), y, z) for y, z in np.vstack([fr, fr[:1]])], 7, PILL, G, 10)
    for sg in (1, -1):
        for c in np.arange(-300, 640, 30.):
            p = []
            for q in np.linspace(0, 1, 9):
                z = z0+6+(z1-z0-12)*q; y = y0+c+(z-z0)*sg if sg > 0 else y0+c+(z1-z)
                if y0+8 < y < y1-8: p.append((X(z, 7), y, z))
            if len(p) > 2: tube('net', p, 1.5, BELT, G, 5)
def one_seat(n, asm, s, y0, y1, x, zt, depth, back, tilt=.36, bolster=62, fc='4 bolts', ft='42', heads=1, floor_z=FL, power=False, headh=150, need=''):
    """s: +1 left, -1 right; y0 < y1 are absolute distances from the centre line"""
    L = 'L' if s > 0 else 'R'; a, b = sorted((s*y0, s*y1)); w = b-a; bz = zt-20; xb = x+depth-72
    with part(f'{n} cushion {L}', asm, 'estimated', 30, fc, ft, (0, 0, 1)):
        us.draw_pad(n,s,a,b,x,zt,depth,0,False)
        # Open rail frame so that the electrical subassemblies are visible
        # individually when the pad is lifted.
        if n not in (cargo.S,'Front seat'):
            for yy in (a+42,b-42):
                box('frame',(x+17,yy-15,zt-178),(x+depth-13,yy+15,zt-140),DARKP,G,6)
            for xx in (x+40,x+depth-38):
                box('cross bar',(xx-9,a+46,zt-175),(xx+9,b-46,zt-141),DARKP,G,3)
    with part(f'{n} back {L}', asm, 'estimated', 30, '4 bolts', '43' if 'Front' in n else '41', (0, 0, 1), f'{n} headrest {L}'):
        t=tilt
        us.draw_pad(n,s,a,b,xb,bz,back,t,True)
    if n=='Front seat':
        with part(f'Front seat back board {L}',asm,'estimated',32,
                  'two upper claws and two lower hooks','',(1,0,.15),'Front seat headrest '+L):
            cushion('board',xb+96,xb+122,a+12,b-12,bz+10,bz+back-60,DASH,t,n=8,tap=((a+b)/2,bz+60,back-60,.2))
            net(n,L,a,b,xb+122,bz,back,t)
            for y in [(a+b)*.5-142,(a+b)*.5+142]:
                # RM0000019Z7000X step 2. The upper pair pop free
                # first, then lifting the board releases the lower pair.
                for side in (-1,1):
                    tube('upper claw',[(xb+264,y+side*6,bz+425),
                         (xb+243,y+side*6,bz+425),(xb+234,y+side*8,bz+425),
                         (xb+225,y+side*2.8,bz+425)],2.7,us.CLIP,G,9)
                box('retainer shelf',(xb+245,y-13,bz+417),(xb+264,y+13,bz+433),DASH,G,1.5)
                tube('lower hook',[(xb+136,y,bz+79),(xb+104,y,bz+79),
                     (xb+98,y,bz+74),(xb+94,y,bz+58)],4.2,us.CLIP,G,9)
                box('lower land',(xb+120,y-15,bz+70),(xb+140,y+15,bz+88),DASH,G,1.9)
    hs = [((a+b)/2, headh, 128)] if heads == 1 else [(26,headh*.60,111),(389,headh,128)]
    with part(f'{n} headrest {L}', asm, 'estimated', 30, 'press the button and lift', '', (tilt, 0, 1)):
        for yh, headh, hw in hs:
            zz=bz+back+13
            xx=xb+7+tilt*(zz-bz)
            cushion('head restraint',xx-6,xx+100,yh-hw,yh+hw,zz,zz+headh+18,LEATHER,tilt*.50,n=3.4,puff=.10,k=21,m=48)
            us.rest_piping(xx,yh,zz,hw,headh+18,tilt*.5)
            for q in (-58,58):
                tube('post',[(xx+42-tilt*64,yh+q,zz-64),(xx+46,yh+q,zz+22)],6,SATIN,G,14)
                lathe_v('escutcheon',(xx+40,yh+q,zz-12),[(6,3),(12,3),(13,-5),(6,-6)],PILL,G,20)
    return a, b, xb, bz, L
def seats():
    H1 = 905
    for s in (1, -1):
        a, b, xb, bz, L = one_seat('Front seat', 'Front seat', s, 129, 618, 1300, H1, 515, 600, fc='4 bolts', ft='21', headh=165)
        us.seat_hardware(s,L,FL)
        seats06.feet(s,L)
        seats06.power_train(s,L)
        seats06.pan(s,L)
        seats06.controls(s,L)
        seats06.heaters(s,L)
        seats06.backframe(s,L)
        with part(f'Front seat armrest {L}','Front seat','estimated',35,'pivot bolt','37',(0,-s,0)):
            y=s*101
            cushion('armrest',1485,1854,y-25,y+25,981,1049,LEATHER,n=3.3,puff=.115,k=17)
            lathe('pivot',[(.1,-7),(15,-7),(15,11),(.1,11)],us.CLIP,(1838,s*129,1013),G,20)
            for k in (-1,1):
                x=np.linspace(1494,1845,51)
                r=1-abs((x-1669.5)/183)**3.3
                tube('seam',[(xx,y+21*k,1015+32.0*rr**(1/3.3)) for xx,rr in zip(x,r)],.9,us.WELT,G,6)
        with part(f'Front seat inner belt {L}','Seat belt','estimated',40,'1 bolt','42',(0,0,1)):
            us.buckle((1685,s*134,H1+22))
            seats06.buckle_bracket(s)
        if s<0:seats06.reminder_pad()
    grips.belts(PILL,BELT)
    H2 = 960; S2 = 'Rear No.1 seat'
    one_seat(S2, S2, 1, -92, 646, 2085, H2, 484, 590, bolster=48, fc='hinges and locks', ft='41', heads=2, headh=140); one_seat(S2, S2, -1, 98, 646, 2085, H2, 484, 590, bolster=48, fc='hinges and locks', ft='41', headh=140)
    import lc_armrest
    lc_armrest.build()
    import lc_row2
    lc_row2.make(zfloor)
    with part('Rear No.1 seat outer belt', 'Seat belt', 'estimated', 40, '3 bolts', '43', (0, -1, 0), 'Quarter trim panel; Quarter trim panel, upper'): x = 2672; yt = yin(x, 1590, 92); yl = yin(x, 1235, 90); strap('bs', [(x,yt-6,1584),(x-8,yl-10,1300),(x-50,yl-16,1110),(x-160,yl-60,H2-60)], 46, (1,0,0), BELT, True); box('anc', (x-24,yt-14,1566), (x+24,yt+10,1630), PILL, G, 6, True); box('tng', (x-52,yl-24,1096), (x-20,yl-12,1140), CHROME, G, 3, True)
    for side,ys in (('L',(-79,157)),('R',(-143,))):
        with part('Rear No.1 seat inner belt '+side, 'Seat belt', 'estimated', 40, out=(0,0,1)):
            for y in ys: us.buckle((2450,y,H2+8))
    cargo.second()
    third()

def third():
    H3=cargo.H3; S3=cargo.S
    for s in (1, -1):
        one_seat(S3, S3, s, 14, 510, 2850, H3, 420, 520, bolster=40, fc='4 lock hooks, 2 bolts', ft='37', floor_z=FC, headh=130)
    cargo.base()
    with part('Rear No.2 seat outer belt','Seat belt','estimated',40,'3 bolts','43',(0,-1,0),'Quarter trim panel; Quarter trim panel, upper'):
        x=3440
        box('anchor',(x-23,607,1547),(x+23,631,1606),PILL,G,5,True)
        lathe('knob',[(.1,-9),(13,-9),(17,0),(12,12)],PILL,(x,603,1577),G,20,True)
        strap('shoulder',[(3440,599,1560),(3430,615,1455),(3404,624,1228),(3412,617,1165),(3380,611,926),(3358,595,808)],46,(1,0,0),BELT,True)
        # Shoulder belt passes through the hanger beside the window.
        # OM60B63U p. 45. Keep the face of the upper RH flap free.
        pipe('hanger',[(3370,687,1244),(3370,630,1248),(3373,613,1249),
             (3384,612,1249),(3424,612,1249),(3435,613,1249),
             (3435,630,1248),(3435,683,1245)],4.1,PILL,G,12,True,5)
        box('tongue',(3391,606,1086),(3426,619,1133),SATIN,G,3,True)
        box('tongue cover',(3394,603,1108),(3425,618,1133),PILL,G,2,True)
        box('foot',(3337,585,783),(3386,615,827),DARKP,G,3,True)
    cargo.belts(strap,BELT)
def doors():
    import lc_doors as door
    import lc_checks as jc
    def edge(D):
        P = CAB(s_poly(CAB, np.array(D, float), 0, (0, CAB.uk[17])))[:, [0, 2]]; q = offset(resample(ccw(P), 14), 42); out = []       # stays inside the door seal
        for a, b in zip(q, np.roll(q, -1, 0)):
            if a[1] <= 1206: out.append(tuple(a))
            if (a[1] <= 1206) != (b[1] <= 1206): out.append(tuple(a+(b-a)*(1206-a[1])/(b[1]-a[1])))
        q = [(a, max(b, 632.)) for a, b in out]                          # clear of the sill, the hinges and the striker
        q = [(max(a, 1808.) if D is DOOR_R else a, b) if a < 2200 else (min(a, float(np.interp(b, [780,830,980,1030], [9e3,2578,2578,9e3]))), b) for a, b in q]; return [p for p, o in zip(q, q[-1:]+q[:-1]) if math.hypot(p[0]-o[0], p[1]-o[1]) > 3]
    F, R = edge(DOOR_F), edge(DOOR_R)
    for nm, P, hx, ax0, ax1, sx, wx0, wx1 in (('Front', F, 1000, 1080, 1600, 922, 1090, 1640), ('Rear', R, 1925, 2020, 2440, 1914, 2030, 2500)):
        rear = nm == 'Rear'; Y = lambda x, z, d=0: yin(x, z, 112)-d; asm = nm+' door'
        # Inner stampings. The speaker basket and regulator use different
        # openings. The rear arm slides into the channel on the glass.
        if not rear:
            # Lower the top edge just under the triangular mirror trim.
            P=[(x,min(z,1154+max(x-859,0)*1.35)) for x,z in P]
            P=[p for p,o in zip(P,P[-1:]+P[:-1]) if math.hypot(p[0]-o[0],p[1]-o[1])>4]
        def relieve(points,trim):
            # Recess the trailing door edge for the lock cassette.
            x0=(2515 if trim else 2502) if rear else (1657 if trim else 1613)
            z0=876 if trim and not rear else 813
            z1=994 if rear else 967
            edge=[]
            for x,z in points:
                stop=x0+max(0,z0-z,z-z1)*1.9
                if not trim and z<1136:
                    x=max(x,jc.data(nm)[1]+4-max(0,z-1070)*.85)
                if z<891:
                    # Fold the lower corner inboard of the bulb. Keep a
                    # narrow welded flange on the arch side of the service hole.
                    arc=([620,649,704,752,781,814,845,860,884,891],
                         [2270,2280,2324,2360,2382,2417,2454,2486,2503,2504]) if rear else (
                         [620,660,717,768,813,891],[1595,1610,1638,1646,1652,1660])
                    stop=min(stop,float(np.interp(z,*arc)))
                q=min(x,stop),z
                if not edge or math.dist(edge[-1],q)>5:edge.append(q)
            while len(edge)>4 and math.dist(edge[0],edge[-1])<5:edge.pop()
            return edge
        service_holes=door.stamping(rear,sx)
        with part(f'{nm} door panel', asm, 'traced', 12, '', '', (0, 1, 0)):
            stamp=side_panel('box', relieve(P,False), bpy.data.materials.get('Body inner') or newmat('Body inner', (166,169,172), .85, .3, 1), -97, holes=service_holes, r=9, hem=11, spacing=26)
            jc.service_return(stamp,nm)
            _,edge_x,_,(_,wire_y,wire_z),_=jc.data(nm)
            for side,ob in zip((1,-1),stamp):
                door.loom.passage(ob,(edge_x+5,wire_y*side,wire_z),(9.1,9.1),9)
            jc.latch_relief(stamp,nm)
            door.speaker_land(stamp,rear)
            import lc_window
            lc_window.service_seats(stamp,rear)
            if rear:door.loom.open_pair(stamp,(2492,827,1000),(4.5,4.5),10)
        import lc_door_cards as cards
        cards.trim(nm,hx,Y)
        door.service(nm,hx,Y,side_panel)
        lc_window.regulator(nm)
        jc.hardware(nm)
        with part(f'{nm} door lock striker', asm, 'estimated', 30, '2 screws', '', (0,-1,0)):
            lc_window.striker(*jc.striker(nm))
SECTIONS = [floor, trims, roof, dash, steering, console, seats, doors, srs.restraints]
