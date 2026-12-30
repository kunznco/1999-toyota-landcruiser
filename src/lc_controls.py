"""Cabin markings and controls on the navigation/AHC truck.
OM60B63U, printed pp. 2-6. Face and trim shapes are visual estimates from the
US 2006 reference vehicle (see knowledge/MODEL.md). No electronic readings
or warning states are simulated by these static parts.
"""
from functools import lru_cache
import math
import bpy
import numpy as np
from lc_lib import mesh, box, loft, tube, lathe_x, lathe_v, fillet, part
from lc_year import Y99
from lc_mat import mat, BLACK, SATIN, CHROME, DARK, RUBBER, LED, STEEL

G = 'Cabin'
INK = mat('Fascia lettering', (222,224,218), 0, .48, emit=.18)
BLUE = mat('Metric gauge scale', (128,181,219), 0, .50, emit=.28)
PRINT = mat('Switch ink', (38,39,40), 0, .64)
FACE = mat('Matte gauge dial', (22,26,32), .12, .50)
HOOD = mat('Meter recess', (31,31,32), .03, .68)
LCD = mat('Unlit odometer', (91,98,84), .06, .44)
TRIM = mat('Graphite fascia', (83,80,76), .30, .39)
GLOW = mat('Instrument marking', (219,226,238), 0, .55, emit=.38)
NEEDLE = mat('Meter needle', (243,74,33), .02, .32, emit=.28)
CLEAR = mat('Anti-glare meter lens', (210,219,223), .04, .22, 0, 0, 1.42, None, .045)
DIAL = mat('Button edging', (134,133,130), .57, .34)
THREAD = mat('Rim thread', (104,94,83), .05, .8)
GEAR = mat('Shift marking green', (77,168,133), 0, .5)
T = math.tau

@lru_cache(None)
def glyph(letter):
    # Convert one flat Bfont glyph once. These are ink on the part, not
    # overlapping extruded letters or external font/texture dependencies.
    cu = bpy.data.curves.new('ink', 'FONT')
    cu.body = letter
    cu.size, cu.resolution_u, cu.fill_mode = 1., 4, 'FRONT'
    ob = bpy.data.objects.new('ink', cu)
    bpy.context.scene.collection.objects.link(ob)
    deps = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(deps)
    me = ev.to_mesh()
    pts = np.array([(p.co.x, p.co.y) for p in me.vertices])
    faces = [tuple(f.vertices) for f in me.polygons]
    ev.to_mesh_clear()
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.curves.remove(cu)
    if not len(pts):
        return np.empty((0,2)), [], .4
    pts[:,0] -= pts[:,0].min()
    return pts, faces, pts[:,0].max()

def label(text, center, size, width, color=INK, right=(0,-1,0), up=(0,0,1), group=G):
    verts, faces, advance, n = [], [], 0., 0
    for c in text:
        if c==' ':
            advance += .38
            continue
        pts, fs, w = glyph(c)
        verts.extend(pts+[advance,0])
        faces.extend([tuple(n+j for j in f) for f in fs])
        n += len(pts)
        advance += w+.105
    if not verts: return
    v = np.array(verts)
    v -= (v.max(axis=0)+v.min(axis=0))*.5
    scale = size/max(.1,np.ptp(v[:,1]))
    verts = center + v[:,:1]*np.array(right)*min(scale,width/max(.1,np.ptp(v[:,0]))) + v[:,1:]*np.array(up)*scale
    # Blender swaps x and y in to_b(). The driver reads towards negative y.
    return mesh('print', verts, [f[::-1] for f in faces], color, group, sharp=0)

def top_label(text, x, y, z, size, width, color=INK, slope=.055, group=G):
    return label(text, (x,y,z), size, width, color, (0,-1,0),(-1,0,-slope), group)

def bezel_label(text, y, z, d, size, width, color=INK):
    label(text, (1108-(z-905)*.13+d, y, z), size, width, color, up=(-.13,0,1))

def ring(name, x, y, z, radius, gauge, color, arc=(0,T), sides=64):
    tube(name, [(x,y+radius*math.cos(t),z+radius*math.sin(t)) for t in np.linspace(*arc,sides+1)],gauge,color,G,7)

def face06(x, zc, needle):
    """The 2006 face: 5 speed selector, height control lamps in the tachometer."""
    for sg,y in ((1,512),(-1,232)):
        lathe_x('minor face',(x,y,zc-1),[(.31,1),(40,1),(40,0)], FACE,G,48)
        ring('minor bezel',x+1.6,y,zc-1,39.7,.8,SATIN)
        for h,labels in ((16,('19V','14','9') if sg>0 else ('H','','L')),(-16,('F','','E') if sg>0 else ('H','','C'))):
            yc=y-7*sg
            z=zc+h
            for k,ang in enumerate(np.linspace(.59,-.59,9)):
                c,s=math.cos(ang)*sg,math.sin(ang)
                u=lambda r,d:(x+d,yc+r*c,z+r*s)
                tube('tick',[u(14,1.5),u(17.7 if k%2==0 else 16,1.5)],.36 if k%2==0 else .24,INK,G,4)
                if k%4==0 and labels[k//4]:
                    label(labels[k//4],u(22,1.6),3.25,9,INK)
            needle(yc,z,19,(-.42 if sg>0 else math.pi+.42),3)
    box('selector bridge',(x,340,1096),(x+1.75,404,1166),DIAL,G,1)
    for i,t in enumerate('PRNDL432'):
        y=367 if i<5 else 377
        z=[1158,1147.5,1137,1126.5,1105.5,1126.5,1116,1105.5][i]
        lathe_x('indicator',(x,y,z),[(.05,2.3),(4.7,2.3),(4.8,1.8)],BLACK,G,16)
        label(t,(x+2.65,y,z),4,6,GEAR if t=='P' else DIAL)
    for y,speed in ((435,True),(309,False)):
        radius=53
        lathe_x('dial',(x,y,zc),[(.29,3.5),(radius,3.5),(radius,1.5),(.29,1.5)], FACE,G,80)
        ring('rolled bezel',x+4.2,y,zc,radius,1.12,CHROME)
        angle=lambda k: -.44+k*(math.pi+.83)
        n=26 if speed else 35
        for i in range(n+1):
            t=angle(i/n)
            at=lambda r,d:(x+d,y+r*math.cos(t),zc+r*math.sin(t))
            major=i%(2 if speed else 5)==0
            tube('gauge tick',[at(43 if major else 46.4,3.94),at(49,3.94)],.59 if major else .35,
                 NEEDLE if not speed and i>=30 else GLOW,G,5)
            if major:
                label(str(i*5 if speed else i//5),at(37.4,4.12),5.25,11,GLOW)
        if speed:
            for v in range(20,201,20):
                t=angle(v/1.609344/130)
                label(str(v),at(26.8,4.1),3.15,7.5,BLUE)
            label('MPH',(x+4.2,y+21,zc-17),3,11,GLOW)
            label('km/h',(x+4.2,y-20,zc-12.5),2.5,9,BLUE)
            box('odo window',(x+3.5,y-20,zc-32),(x+4.3,y+20,zc-24),LCD,G,.35)
            label('ODO',(x+4.65,y+14,zc-28),2.6,8,PRINT)
            lathe_x('reset',(x,y,zc-49),[(.1,17),(3.3,17),(4,15),(3.6,4)],BLACK,G,18)
        else:
            label('x1000RPM',(x+4.3,y+19,zc-16),2.65,20,INK)
            label('HEIGHT CONTROL',(x+4.3,y-10,zc-16),2.4,25,INK)
            for j,mode in enumerate(('HI','N','LO')):
                label(mode,(x+4.2,y+5,zc-16-j*6),3.3,5.5,INK)
                lathe_x('lamp',(x,y+11,zc-16-j*6),[(.1,4.2),(1.3,4.2),(1.3,3.6)],GEAR if j==1 else BLACK,G,10)
            body=[(-6,0),(-4,1),(-2,3),(4,3),(6,0),(6,-1),(4,-1),(3,-2),(-2,-2),(-3,-1),(-6,-1),(-6,0)]
            tube('height symbol',[(x+4.1,y-11+a,zc-24+b) for a,b in body],.45,INK,G,5)
        needle(y,zc,46,angle(0),6.2)
    for i in range(6):
        y=351+i*8.4
        box('tell-tale',(x+1,y-3,1171),(x+1.7,y+3,1177),PRINT,G,.28)
    for y,d in ((364,-1),(380,1)):
        p=[(-3,1),(0,1),(0,3),(3,0),(0,-3),(0,-1),(-3,-1)]
        mesh('arrow',[(x+2.1,y+a*d,1174+b) for a,b in p],[tuple(range(len(p)))],DIAL,G)

def face99(x, zc, needle):
    """The 1999 face, an estimate after the drawings in the 1999 owner's manual
    OM60850U, printed pp. 5 and 91 to 94. Speedometer left and tachometer right,
    a column of six selector lamps between them with the turn arrows above and
    three lamps below, a strip of warning lamps under the dials, voltmeter over
    fuel in the left pod, oil pressure over coolant in the right pod. No height
    control lamps. The drawings give no numbers for the two large scales, so
    the numbers are those of the 2006 face. Nobody measured a 1999 meter."""
    zd, R = zc+6, 46
    f = R/53
    pod = [(54.6,36),(59.5,37.4),(80,33),(97,21),(104.2,2.3),(107.6,-18),(106.6,-31.5),(99.2,-36),
           (57,-36),(53.1,-29),(57,-15.8),(58.5,0),(56,15.8),(53.1,29.3)]
    edge = fillet(np.array(pod, float), 5, 5)
    for sg,yd,gauges in ((1,435,((12,('18V','','')),(-20,('F','','E')))),
                         (-1,309,((12,('H','','L')),(-20,('H','','C'))))):
        at = lambda o,dz,d: (x+d, yd+sg*o, zd+dz)
        loft('minor face', [[at(o,dz,d) for o,dz in (edge if sg>0 else edge[::-1])] for d in (0,1)], FACE, G)
        tube('minor bezel', [at(o,dz,1.6) for o,dz in list(edge)+[tuple(edge[0])]], .8, SATIN, G, 7)
        for dz,labels in gauges:
            yc, z = yd+sg*64.5, zd+dz
            for k,ang in enumerate(np.linspace(.59,-.59,9)):
                c,s = math.cos(ang)*sg, math.sin(ang)
                u = lambda r,d: (x+d, yc+r*c, z+r*s)
                tube('tick', [u(15,1.5), u(18.5 if k%2==0 else 17,1.5)], .36 if k%2==0 else .24, INK, G, 4)
                if k%4==0 and labels[k//4]:
                    label(labels[k//4], u(22.5,1.6), 3, 8, INK)
            needle(yc, z, 19, (-.42 if sg>0 else math.pi+.42), 3)
    for i,t in enumerate('PRND2L'):
        z = zd+29-i*9.4
        box('indicator', (x,368,z-3.3), (x+2.3,376,z+3.3), BLACK, G, 1)
        label(t, (x+2.65,372,z), 4, 6, GEAR if t=='P' else DIAL)
    for y in (385,372,359):
        box('tell-tale', (x,y-4.5,zd-35), (x+1.7,y+4.5,zd-28.5), PRINT, G, .28)
    box('tell-tale', (x,368,zd+38.7), (x+1.7,376,zd+45.3), PRINT, G, .28)
    for y,d in ((387,1),(357,-1)):
        a = [(-3,1),(0,1),(0,3),(3,0),(0,-3),(0,-1),(-3,-1)]
        mesh('arrow', [(x+2.1,y+q*d,zd+42+b) for q,b in a], [tuple(range(len(a)))], DIAL, G)
    for y0,y1,lamps in ((375.5,537,(528,513,498.5,470,411,397,383)), (207,369.5,(362,332,318.5,274,245.5,217))):
        box('lamp strip', (x,y0,zc-53.5), (x+1,y1,zc-43.5), BLACK, G, .3)
        for y in lamps:
            box('tell-tale', (x+.6,y-4.5,zc-51.5), (x+1.5,y+4.5,zc-45.5), PRINT, G, .28)
    for y,speed in ((435,True),(309,False)):
        lathe_x('dial', (x,y,zd), [(.29,3.5),(R,3.5),(R,1.5),(.29,1.5)], FACE, G, 80)
        ring('rolled bezel', x+4.2, y, zd, R, 1.12, CHROME)
        angle = lambda k: -.44+k*(math.pi+.83)
        n = 26 if speed else 35
        for i in range(n+1):
            t = angle(i/n)
            at = lambda r,d: (x+d, y+r*f*math.cos(t), zd+r*f*math.sin(t))
            major = i%(2 if speed else 5)==0
            tube('gauge tick', [at(43 if major else 46.4,3.94), at(49,3.94)], .55 if major else .32,
                 NEEDLE if not speed and i>=30 else GLOW, G, 5)
            if major:
                label(str(i*5 if speed else i//5), at(37.4,4.12), 4.6, 9.5, GLOW)
        if speed:
            for v in range(20,201,20):
                t = angle(v/1.609344/130)
                label(str(v), at(26.8,4.1), 2.75, 6.5, BLUE)
            label('MPH', (x+4.2,y+12,zd-9), 2.6, 9.5, GLOW)
            label('km/h', (x+4.2,y-12,zd-9), 2.2, 8, BLUE)
            box('odo window', (x+3.5,y-23,zd-30), (x+4.3,y+19,zd-22), LCD, G, .35)
            lathe_x('reset', (x,y+29,zd-26), [(.1,17),(3.3,17),(4,15),(3.6,4)], BLACK, G, 18)
        needle(y, zd, 40, angle(0), 6.2)

def cluster():
    """Nested dials with a bridged shift indicator in the gap, US face."""
    x, zc = 1078,1130
    with part('Combination meter', 'Instrument panel', 'estimated', 25, '4 screws', '', (1,0,0), 'Cluster finish panel'):
        outlines = [(-186,-64),(-186,4),(-182,31),(-161,46),(-95,61),(-40,64),(40,64),(95,61),(161,46),(182,31),(186,4),(186,-64)]
        # Column, lock and telescope drive pass below the dial bridge.
        # The case and lens step up there. The bezel tail climbs further
        # as the column rises towards the wheel. All dimensions estimated.
        outlines += [(70,-64),(55,-63),(41,-58),(27,-56),(0,-55),
                     (-31,-56),(-62,-59),(-94,-61),(-127,-64)]
        edge = fillet(np.array(outlines,float),13,6)
        # Remove sub-pixel corners on the long flanks. A corner
        # only a few microns off the chord can collapse in the GLB.
        while True:
            a,b=np.roll(edge,1,axis=0),np.roll(edge,-1,axis=0)
            d=b-a
            u=edge-a
            h=np.abs(d[:,0]*u[:,1]-d[:,1]*u[:,0])/np.linalg.norm(d,axis=1)
            if h.min()>.022:break
            edge=np.delete(edge,np.argmin(h),axis=0)
        loft('meter enclosure', [[(depth,372+y*scale,zc+z*scale) for y,z in edge]
                                 for depth,scale in ((1034,.96),(1042,1),(1075,1),(1078,.995))], HOOD, G)
        import lc_lock_wires
        lc_lock_wires.meter_sockets()
        def needle(y,z,r,t,d):
            c,s = math.cos(t),math.sin(t)
            tip = (y+c*r,z+s*r)
            loft('needle',[[(x+q,y-s*w,z+c*w),(x+q,*tip),(x+q,y+s*w,z-c*w)]
                           for q,w in ((d,1.4),(d+.75,1.15))], NEEDLE, G)
            lathe_x('pivot',(x,y,z),[(.05,d+1.9),(r*.122,d+1.9),(r*.16,d+.5),(r*.17,1)],PRINT,G,18)
        (face99 if Y99 else face06)(x, zc, needle)
    with part('Meter lens','Instrument panel','estimated',30,'clips','',(1,0,0)):
        loft('lens',[[(x0,372+y*.99,zc+z*.99) for y,z in edge] for x0 in (1090,1090.9)],CLEAR,G)
    with part('Cluster finish panel','Instrument panel','estimated',25,'clips','',(1,0,0)):
        # A narrow scalloped return around the lock, then the higher
        # arch over the tilt column. Keep the two screw seats on the flat.
        Ys=[187,213,220,227,233,238,243,252,268,283,299,311,324,334,343,
            357,371,386,396,403,411,419,426,435,445,454,464,478,510,564]
        back=[1040,1040,1042,1046,1053,1058,1060,1061,1063,1064,1065,
              1066,1067,1069,1070,1070,1070,1070,1070,1067,1064,1062,
              1059,1052,1046,1042,1040,1040,1040,1040]
        front=[1045,1045,1046,1050,1056,1061,1064,1066,1066,1066,1067,
               1068,1070,1075,1081,1083,1084,1083,1081,1075,1069,1064,
               1061,1055,1049,1046,1045,1045,1045,1045]
        def foot(y):
            return float(np.interp(y,Ys,back)),float(np.interp(y,Ys,front))
        def jamb(y):
            b,a=foot(y)
            h=float(np.interp(y,[220,250,305,342,397,424,448],
                                [1065,1068,1070,1073,1073,1068,1065]))
            f=max(h+1,a+3.2)
            return [(1078.8,y,b),(1087.7,y,b),
                (1101.5,y,a),(1103.6,y,a+1.7),(1104,y,f-1.3),(1102.4,y,f),
                (1093,y,h+.7),(1083,y,h),(1078.8,y,h-.55)]
        loft('sill',[jamb(y) for y in Ys],HOOD,G,sharp=33)
        def hood(x,k):
            pts=[]
            for u,v in edge:
                y=max(186.6,372+u*k)
                z=zc+v*k
                if v<-51:
                    b,a=foot(y)
                    # Use the common edge shape on the inside of the
                    # reveal and stop the underside short of the lens.
                    z=max(z,b+(a-b)*np.clip((x-1086)/15,0,1)+.93)
                pts.append((x,y,z))
            return pts
        loft('shroud',[hood(x,k) for x,k in ((1077,1.01),(1094,1.015),
                     (1100,1.06),(1084,1.095),(1060,1.08))],HOOD,G,closed=True,caps=False)
        for y in (192,553):
            lathe_x('fastener seat',(1092,y,1055),[(.1,3),(4.5,3),(5,1)],BLACK,G,14)

def mark(y,z,d,points,color=INK,r=.47):
    tube('legend',[(1108-(z+v-905)*.13+d,y-u,z+v) for u,v in points],r,color,G,5)

def demist(y, z, d, mirror=False):
    mark(y,z,d,[(-5,-3),(-5,4),(5,4),(5,-3),(-5,-3)])
    for i in (-2.7,0,2.7):
        mark(y,z,d,[(i,-4.4),(i-.5,-2),(i+.4,.2),(i,2)],r=.36)
    if mirror: mark(y,z,d,[(-5,-1),(-7,-1),(-7,-4)])

def vent_symbols(s):
    for k in range(-6,7):
        y=s*(151+1.56*k)
        mark(y,1056,4.32-(y-s*151)**2/35.5,[(0,-2.6),(0,2.6)],DIAL,.28)
    for v in (-2.3,0,2.3):
        mark(s*130,1056+v,.46,[(-3,.25),(-1,.5),(1,-.35),(3,0)],r=.32)
    mark(s*172,1056,.46,[(-2,-2),(2,2),(2,-2),(-2,2),(-2,-2),(2,-2)],r=.34)

def center_switches(side):
    if side=='R':
        vent_symbols(-1)
        if Y99: return                            # 1999: no lamp for the passenger airbag here
        bezel_label('PASSENGER',-153,1005,4.34,2.35,22)
        for z in (1000,998): mark(-153,z,4.3,[(-7,0),(7,0)],DIAL,.22)
        return
    vent_symbols(1)
def stack_key(z):
    if z==970:
        mark(151,z,4.44,[(-2.3,2.7),(0,0),(2.3,2.7),(-2.3,2.7),(0,0),(0,-3)],r=.39)
        for x in (-7,7):
            k=1 if x<0 else -1
            mark(151+x,z,4.43,[(-1.7,k),(0,-k),(1.7,k)],r=.39)
        return
    # White locked-differential symbol on knob 84725-60090.
    for k in (-1,1):
        mark(151,z,4.41,[(-3,k*3),(3,k*3)],r=.36)
        mark(151,z,4.41,[(0,k*3),(0,k*1.7)],r=.36)
        mark(151,z,4.41,[(-1.45,-1.4*k),(1.45,1.4*k)],r=.38)
        for x in (-3,3):mark(151+x,z+k*3,4.41,[(0,-1.15),(0,1.15)],r=.57)

def nav_labels():
    for k,(z,word) in enumerate(zip(np.linspace(1175,1102,6),('MAP','DEST','MENU','DISPLAY','INFO','AUDIO'))):
        bezel_label(word,101,z+(1.85 if not k else 0),3.86,3.32,22)
        if not k: bezel_label('VOICE',101,z-2.5,3.9,2.05,13)
        if k<5: mark(101,z-6.05,3.5,[(-5,0),(5,0)],DIAL,.49)

def climate():
    for y,txt in zip(np.linspace(64,-64,6),('TEMP','AUTO','OFF','','CLIMATE','')):
        if txt: bezel_label(txt,y,1082,4.32,3.05,18)
    for x,h in ((72,-1),(56,1)): mark(x,1082,4.34,[(-2,-h),(0,h),(2,-h)],r=.43)
    demist(-12.8,1082,4.36)
    for y in (-59,-69):
        mark(y,1082,4.35,[(-4,0),(-3,1),(-1,2),(1,2),(2,1),(4,.5),(4,-1),(-4,-1),(-4,0)],r=.31)
    for y in (38,-13,-59,-69):
        mark(y,1087.5,4.34,[(-3,0),(3,0)],BLACK,.63)
    bezel_label('SECURITY',78,1057,2.16,2.9,22)
    lathe_x('security lamp',(1108-.13*146+1.9,78,1051),[(.1,1.3),(1.35,1.3),(1.6,.3)],PRINT,G,12)
    for y,h in ((-58,'H'),(-72,'M'),(-86,':00')): bezel_label(h,y,1051,2.25,2.65,10)

def radio(d):
    for y,name in zip((32,10,-12,-34),('AM SAT','FM','TAPE','DISC')): bezel_label(name,y,970,d+3.61,3.2,14)
    for y,t,u in ((55,'SEEK','TRACK'),(-55,'CH','DISC')):
        bezel_label(t,y,972,d+3.61,3.25,11)
        bezel_label(u,y,967,d+3.61,3.25,11)
        for s in (1,-1): mark(y,969+s*9,d+3.61,[(-3,0),(0,s*1.7),(3,0)])
    for y,t in ((80,'PWR - VOL'),(-80,'TUNE')):
        bezel_label(t,y,991,d+.48,3.2,20)
        ring('knob edge',1108-.13*68+d+13.74,y,973,8.4,.34,CHROME,sides=24)
    bezel_label('JBL',-80,999,d+.52,4.7,14,DIAL)
    bezel_label('THEFT DETERRENT DESIGN',-2,996.45,d+1.71,2.4,46)
    bezel_label('SCAN',-42,996,d+3.62,2.3,8)
    mark(40,996,d+3.62,[(-2,0),(0,2),(2,0),(-2,0)])
    mark(40,994.6,d+3.62,[(-2,0),(2,0)])

def lower_controls():
    for y in (63,-23,-67): mark(y-12,928,0.65,[(0,-3),(0,3)],BLACK,.8)
    demist(64,928,0.69)
    demist(-66,928,0.69,True)
    bezel_label('REAR',-25,928,0.66,3.9,13)
    for a in np.linspace(0,T,5,endpoint=False):
        mark(-14,928,0.66,[(.5*math.cos(a),.5*math.sin(a)),(3*math.cos(a+.32),3*math.sin(a+.32))],INK,.85)

def steering_details(c,ax,e1,e2,p):
    # Ring joints with a narrow welt and stitch impressions on the inside.
    for t in (.64,math.pi-.64,4.32,5.10):
        v=e1*math.cos(t)+e2*math.sin(t)
        tube('rim welt',[p(190,t)+15.97*(v*math.cos(a)+ax*math.sin(a)) for a in np.linspace(0,T,26)],.57,PRINT,G,5)
    for a0,a1 in ((.19,math.pi-.19),(3.35,3.82),(4.19,5.24),(5.61,6.1)) if Y99 else ((.19,math.pi-.19),(3.35,4.05),(4.4,5.01),(5.4,6.1)):       # 1999: the lower spokes stand further apart
        for t in np.arange(a0,a1,.0395):
            tube('rim stitch',[p(175.8,t,7.5),p(174.6,t+.018,4.9)],.61,THREAD,G,5)
    # The arc follows the cut-outs in the airbag pad. Three separated
    # rocker groups, with two audio keys in the upper left and push-to-talk
    # lower right. Control legend face follows the wheel plane.
    rows=np.array([(-90,93,106),(-73,86,104),(-55,85,104),(-37,87,108),
                   (-22,92,114),(-6,102,126),(6,114,137),(16,127,143),(23,132,142)])
    for sg in (1,-1):
        def q(a,b,d):return c+ax*d+e1*a*sg+e2*b
        def bounds(b):return [np.interp(b,rows[:,0],rows[:,j]) for j in (1,2)]
        def panel(name,start,end,z0,z1,gap,col):
            rings=[]
            for b in np.linspace(start,end,9):
                l,r=bounds(b)
                l+=gap; r-=gap
                rings.append([q(l,b,z0),q(r,b,z0),q(r,b,z1-1.7),
                              q(r-1.8,b,z1),q(l+1.8,b,z1),q(l,b,z1-1.7)])
            loft(name,rings,col,G,sharp=44)
        if Y99: continue                          # 1999: no audio switches on the wheel (OM60850U). The space between the spokes is open, as the photo of the dash in the 1999 brochure shows
        panel('switch housing',-90,23,-10,4.6,-1.2,HOOD)
        for a,b in ((-88,-56),(-53,-18),(-15,21.5)):
            panel('rocker',a,b,3.6,8.8,.65,PRINT if a==-53 and sg<0 else TRIM)
        def mark(path,r=.72):
            tube('key legend',[q(a,b,9.4) for a,b in path],r,INK,G,6)
        def symbol(s,b,size,w):
            label(s,q(sum(bounds(b))*.5,b,9.25),size,w,INK,-e1,e2)
        if sg>0:
            symbol('+',10,5.8,7); symbol('-',-6,1.36,7)
            for b,v in ((-27,1),(-43,-1)):
                u=sum(bounds(b))*.5
                mark([(u-3.1,b-v),(u,b+v*1.8),(u+3.1,b-v)])
            symbol('MODE',-66,3.05,13)
        else:
            for b,v in ((10,-1),(-6,1)):
                u=sum(bounds(b))*.5
                mark([(u-4,b-v),(u-3,b+v*1.5),(u,b+v*2),(u+3,b+v*1.5),(u+4,b-v)],.88)
            mark([(92,-69),(94,-68),(95,-65),(94,-63),(92,-64),(92,-67),(93,-71),(96,-73)])
            for a in (97,99):
                mark([(a,-65),(a+1,-67),(a,-69)],.5)

def lever_stitch(curve):
    for sg in (1,-1):
        path=[]
        for (x,y,z,r),(xx,yy,zz,rr) in zip(curve,curve[1:]):
            for k in np.linspace(0,1,max(3,round((zz-z)/2.6)),endpoint=False):
                d=r+(rr-r)*k
                path.append((x+(xx-x)*k+d*.605,y+sg*d*.902,z+(zz-z)*k+d*.099))
        for j,pt in enumerate(path):
            a=np.array(pt)
            tube('cross stitch',[a+[1.25,-sg*.94,-.76],a+[-1.12,sg*1.03,.75]],.43,THREAD,G,5)

def tems(group):
    # OM60B63U pp. 158,166. One damping dial, one OFF key, one rocker.
    box('plug',(1145,18,847),(1180,41,867),DARK,group,1.3)
    box('control surround',(1126,11,874.6),(1186,49,882.6),BLACK,group,3)
    lathe_v('dial',(1144,30,882),[(.1,6),(10,6),(11,4),(11,.3),(12,.3),(12,1.3)],PRINT,group,32)
    box('selector',(1134,27,887),(1154,33,891),DARK,group,1.6)
    box('index',(1135,29.3,890.4),(1139,30.7,891.3),INK,group,.3)
    top_label('COMFORT',1129,37,883.02,1.85,13,slope=0,group=group)
    top_label('SPORT',1129,22.5,883.02,1.85,10,slope=0,group=group)
    for k in (-1.5,-.5,.5,1.5):
        lathe_v('mode mark',(1131.6+abs(k),30+5*k,882.9),[(.01,.4),(.74,.4),(.74,-.42)],INK,group,8)
    box('off',(1157,20,882.1),(1165,40,886.1),PRINT,group,1.2)
    top_label('OFF',1161,30,886.4,3.1,13,slope=0,group=group)
    box('height rocker',(1166,18,882.3),(1184,42,887.4),DARK,group,2)
    for u in (-1,1):
        tube('arrow',[(1175+5*u,33,887.9),(1175+7*u,30,887.9),(1175+5*u,27,887.9)],.55,INK,group,5)
    tube('car',[(1175+a,30+b,887.9) for a,b in [(1,-5),(-1,-5),(-1,-3),(-2,-2),(-2,2),(-1,3),(-1,5),(1,5),(1,-5)]],.45,INK,group,5)


def knee_switches(xl):
    """Left knee bolster, OM60B63U fig. 1C5158 (with navigation).
    The US car has separate left and right quarter-light rockers, one
    TPWS reset switch and an optional RSCA cutoff, not the selectable
    second set of wheels switch fitted in the glove compartment.
    """
    up=(.34,0,1)
    def pos(y,z,d):
        return (xl(z)+d,y,z)
    def bezel(y,z,w,h,f,mat=PRINT,b=2.55,r=2.5):
        def rim(k,d):
            u,v=w*.5-k,h*.5-k
            q=fillet(np.array([(-u,-v),(u,-v),(u,v),(-u,v)]),r,3)
            return [pos(y+a,z+t,d) for a,t in q]
        loft('key', [rim(0,b),rim(0,f-.8),rim(.7,f)],mat,G,sharp=44)
    def legend(y,z,txt,f=6.9,h=3.3,w=20):
        label(txt,pos(y,z,f),h,w,INK,up=up)
    def icon(y,z,pts,rad=.4,d=6.98):
        tube('switch legend',[pos(y+a,z+b,d) for a,b in pts],rad,INK,G,6)
    bezel(635,1001,144,69,2.5,BLACK,-6,8)
    for y in (610,583):
        bezel(y,986,25,31,4.8,PRINT)
    for s,side in ((1,'L'),(-1,'R')):
        y=659+s*21
        with part('Power quarter window switch '+side, 'Instrument panel','estimated',20,'snap tabs','',(1,0,-.34),'Lower No.1 panel'):
            bezel(y,1019,39,17,4.4,HOOD)
            for k in (-1,1):
                a=y+9*k
                bezel(a,1019,17.5,14,6.45,PRINT,4,1.8)
                icon(a,1019,[(3,-2.3),(3,2.4),(-3,2.4),(-3,-2.3),(3,-2.3)])
                icon(a,1019,[(k,-1),(k,.9),(-1.25*k,.9)],.34)
    with part('Instrument panel rheostat','Instrument panel','estimated',20,'snap tabs','',(1,0,-.34),'Lower No.1 panel'):
        import lc_seat_power
        lc_seat_power.dimmer()
        bezel(611,1019,12,17,4.8)
        # Serrated vertical thumbwheel.
        for dz in range(-6,7,2):
            q=8.5-dz*dz*.068
            bezel(611,1019+dz,9,1.82,q,TRIM,3,.35)
        icon(623,1019,[(2,-2.4),(3,1),(1,3),(-1,3),(-3,1),(-2,-2.4),(2,-2.4)],.33,4.1)
        icon(623,1019,[(0,0),(-2,2)],.33,4.1)
        icon(623,1019,[(-1.4,-4),(1.4,-4)],.33,4.1)
    with part('Roll sensing curtain switch (if equipped)','Airbag','estimated',25,'snap tabs','',(1,0,-.34),'Lower No.1 panel'):
        bezel(584,1019,29,17,6.55)
        legend(584,1021.7,'RSCA')
        legend(584,1016,'OFF')
    with part('Tire pressure warning reset switch','Instrument panel','estimated',22,'snap tabs','',(1,0,-.34),'Lower No.1 panel'):
        bezel(687.5,986,21.5,31,6.6)
        icon(687.5,990,[(4,3),(5,0),(4,-3),(2,-4),(-2,-4),(-4,-3),(-5,0),(-4,3)],.5)
        legend(687.5,990,'!',h=5)
        legend(687.5,982,'SET')
        import lc_cabin_wiring
        lc_cabin_wiring.reset_button()
    with part('Remote control mirror switch','Instrument panel','estimated',20,'snap tabs','',(1,0,-.34),'Lower No.1 panel'):
        bezel(653.5,986,42,31,5.2)
        bezel(654,983,28,20,7.4,HOOD,4.9,4.3)
        legend(654,983,'MIRROR',7.9,2.5,15)
        bezel(654,997,21,5.7,6.55,BLACK,5,1.4)
        bezel(654,997,7,4.9,8.65,TRIM,6.1,.86)
        for s in (-1,1):
            legend(654+s*14,997,'L' if s==1 else 'R',5.7)
            icon(654+s*10,983,[(-s,1.4),(s,0),(-s,-1.4)],.36,7.9)
            icon(654,983+s*5,[(1.6,-s),(0,s),(-1.6,-s)],.36,7.9)
