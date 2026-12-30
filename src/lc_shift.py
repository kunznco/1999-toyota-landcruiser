"""A750F selector and HF2A transfer lever service joints.

2006 U.S. Land Cruiser RM0010U RM0000018Z7000X plate 1,
RM0000018Z6000X steps 1 to 2, RM0000018ZD000X steps 10 to 11 and
the transfer lever and retainer plate. The selectors are shown in
their installed positions. Shell contours, motion envelopes, pivot
diameters, seals, cable clearances and fastener locations are estimates.
"""
import math
import numpy as np
from lc_lib import mesh,pipe,loft,tube,fillet,cut,box,triangulate,bolt
from lc_mat import STEEL, ALLOY, BLACK, DARK, BRASS, RUBBER, SATIN, CHROME
from lc_frame import turn,rrect

X=np.array((1.,0.,0.))
Y=np.array((0.,1.,0.))
Z=np.array((0.,0.,1.))
G='Cabin'
UNDER='Driveline'
def at(x,y,z):
    return np.array([x,y,z],float)

def rail(x0,x1,y0,y1,r=6):
    return np.array(rrect(x0,x1,y0,y1,r,5))

AUTO_AP=rail(1178,1227,15,60,8)
RANGE_AP=rail(1201,1239,-87,-41,7)
AUTO_PLATE=fillet(np.array([(1157,-6),(1257,-6),(1257,-97),(1318,-97),
                            (1318,-38),(1283,-12),(1277,74),(1157,74)],float),7,5)
RANGE_PLATE=rail(1176,1250,-104,-14,9)
AUTO_MOUNTS=[(1167,5),(1167,63),(1267,5),(1267,63),(1269,-86),(1306,-86)]
RANGE_MOUNTS=[(x,y) for x in (1187,1239) for y in (-93,-25)]

def tunnel(vertices,faces,zfloor,carpet=False):
    """Cut through the two one-sided sheets without adding Boolean caps."""
    p=np.asarray(vertices,float)
    x,y=p[:,:2].T
    x0=x[x<1144].max();x1=x[x>1333].min()
    local=(x>=x0)&(x<=x1)
    y0=y[local & (y<-112)].max();y1=y[local & (y>86)].min()
    local&=(y>=y0)&(y<=y1)
    def edge(mask,axis,sign):
        ids=np.flatnonzero(local&mask)
        return p[ids[np.argsort(sign*p[ids,axis])],:2]
    border=np.vstack((edge((y==y0)&(x<x1),0,1),edge((x==x1)&(y<y1),1,1),
                      edge((y==y1)&(x>x0),0,-1),edge((x==x0)&(y>y0),1,-1)))
    holes=([rail(1154,1321,-107,77,5)] if carpet else [AUTO_AP,RANGE_AP])
    points,tris=triangulate([border]+holes,7)
    left=[face for face in faces if not all(local[i] for i in face)]
    used=sorted({i for face in left for i in face})
    index={k:i for i,k in enumerate(used)}
    verts=[vertices[i] for i in used]
    fs=[tuple(index[i] for i in face) for face in left]
    def key(v):
        return (round(float(v[0]),3),round(float(v[1]),3))
    existing={key(v):i for i,v in enumerate(verts)}
    ids=[]
    for a,b in points:
        k=key((a,b))
        if k not in existing:
            existing[k]=len(verts)
            z=zfloor(float(a),float(b))
            verts.append((a,b,z if carpet else z-14))
        ids.append(existing[k])
    fs.extend(tuple(ids[i] for i in f[::-1]) for f in tris)
    return verts,fs

def sleeve(name,p,d,t0,t1,rin,rout,m=STEEL,seg=24):
    return turn(name,p,d,[(t0,rin),(t0,rout),(t1,rout),(t1,rin)],m,seg)
def pin(p,d,r,span,mat=STEEL):
    return turn('pin',p,d,[(0,.05),(0,r),(span-.8,r),(span,r-.7),(span,.05)],mat,18)
def clip(p,d):
    # Spring leg through the clevis pin and curled return leg.
    w=1 if d[1]>0 else -1
    line=[(-9,0,0),(10,0,0),(13,.1,1.6),(12.5,.4,4.2),
          (10,.8,6.1),(7,.8,6.2),(3,1.2,6.6),(-3,1,6.6),(-8,.4,5.6)]
    pipe('clip',[p+at(x,y*w,z) for x,y,z in line],1.12,BRASS,UNDER,8,False,1.6)

def opening(poly,low,high):
    cut(loft('opening',[[(x,y,h) for x,y in poly] for h in (low,high)],BLACK,G))

def console_apertures():
    opening(rail(1195,1325,17,57,5),835,900)
    opening(rail(1159,1255,-77,-24,12),835,900)

def gate(slot):
    # Keep the stepped black trim as a narrow lip around the aperture.
    opening(fillet(np.asarray(slot,float),1.8,4),841,902)

def transfer_boot(material,zc):
    rings=[]
    # Gather the leather around the shaft. No closed face across the knob.
    for h,s,x0,y0 in ((10.5,1,1207,-49),(15,.97,1207,-49),(19,.91,1207,-49),
                      (22,.82,1207,-50),(26,.86,1208,-51),(31,.73,1209,-52),
                      (38,.62,1210,-54),(42,.55,1212,-55),(46,.54,1213,-57),
                      (53,.38,1213,-58),(59,.285,1213,-59),(61,.265,1213,-59)):
        ring=[]
        for i in range(40):
            a=math.tau*i/40
            g=lambda v:math.copysign(abs(v)**(.53+.46*(1-s)),v)
            relief=1+.038*math.sin(5*a+h*.12)*(1-s)
            x=x0+50.5*s*g(math.cos(a))*relief
            y=y0+(21*s+4.5)*g(math.sin(a))*relief
            ring.append((x,y,zc(1212)+h))
        rings.append(ring)
    loft('range boot',rings,material,G,caps=False,sharp=62)
    # Stitched front and rear seams.
    for i in (0,20):
        tube('seam',[q[i] for q in rings[1:]],.57,BLACK,G,7)
    sleeve('collar',at(1212.7,-59,zc(1212)+59.4),Z,0,2.2,7.5,10.3,BLACK)

def flange(zfloor,transfer=False):
    # Stamped flange follows the sloped tunnel. Use separate plates
    # around the automatic and high/low lever passages.
    outer=RANGE_PLATE if transfer else AUTO_PLATE
    hole=RANGE_AP if transfer else AUTO_AP
    bolts=RANGE_MOUNTS if transfer else AUTO_MOUNTS
    def h(x,y):
        return zfloor(float(x),float(y))-13.35
    from lc_shields import stamp,circle
    def subdivide(loop):
        seg=[]
        for i,a in enumerate(loop):
            b=loop[(i+1)%len(loop)]
            n=max(1,math.ceil(np.linalg.norm(b-a)/7))
            seg.extend(a+(b-a)*j/n for j in range(n))
        return np.array(seg)
    holes=[subdivide(hole)]+[circle(x,y,4.3 if transfer else 3.45,n=14) for x,y in bolts]
    level=np.vectorize(h)
    stamp('base seal',subdivide(outer),holes,level,1,RUBBER,7,G)
    stamp('retainer',subdivide(outer),holes,lambda x,y:level(x,y)+1,4.5,STEEL,7,G)
    for x,y in bolts:
        p=at(x,y,h(x,y)+5.6)
        sleeve('washer',p,Z,0,1.3,3.3 if not transfer else 4.1,
               8.8 if not transfer else 9.7,BRASS,18)
        pin(p+Z*1.35,-Z,3.95 if transfer else 2.95,6.75)
        bolt(tuple(p+Z*1.2),8 if transfer else 6,'z',1,G,STEEL)
    # Rolled edge at the sheet-metal opening.
    edge=[at(x,y,h(x,y)+6.3) for x,y in hole]
    tube('seal lip',edge+[edge[0]],1.3,RUBBER,G,9)

def automatic_lever(zfloor):
    flange(zfloor)
    # Twin cheeks, trunnion and guide plate. The front carrier is open
    # from below so the floor swivel can be identified from either side.
    p=at(1228,40,807)
    for y0 in (7,63):
        points=fillet(np.array([(1178,761),(1188,799),(1208,827),
                               (1251,827),(1262,798),(1262,753)],float),6,4)
        body=[[(x,y,max(z,zfloor(x,y)-9)) for x,z in points] for y in (y0,y0+5)]
        loft('housing',body,DARK,G)
        for x,z in ((1197,779),(1250,791)):
            sleeve('boss',at(x,y0-1,z),Y,0,7,2.8,6.1,STEEL,16)
    sleeve('pivot',p,Y,-33,28,5,12,DARK)
    pin(p-Y*33,Y,5,63)
    for s in (-1,1):
        sleeve('bush',p,Y,s*12,s*22,12.2,14.7,ALLOY)
    # Lower arm and swivel below the tunnel opening.
    joint=at(1195,41,728)
    tube('link arm',[p,joint+Z*12],8.0,STEEL,G,14,squash=(.58,1))
    sleeve('swivel',joint,Z,5,17,4.3,10.5,DARK)
    tube('stem',[joint+Z*16,joint-Z*16],4.0,STEEL,G,18)
    points=[(1228,40,807),(1216,41,842),(1210,41,869),
            (1209,41,885),(1208.1,41,947.0)]
    tube('selector stem',points,[8.7,7.1,6.5,6.5,6.7],CHROME,G,24)
    # Spring and lower black sliding dust cover.
    wire=[p+Y*(11+2.25*a/math.tau)+(X*math.cos(a)+Z*math.sin(a))*15.4
          for a in np.linspace(0,math.tau*4.5,67)]
    tube('return spring',wire,.94,STEEL,G,7)
    box('slider',(1196.5,20,850),(1320,55,853),BLACK,G,1.3)
    # Give the assembly a rear bridge without covering the swivel.
    box('bridge',(1240,8,770),(1259,67,783),DARK,G,4)
    for x in (1245,1252):
        box('web',(x,8,783),(x+2.3,67,793),BLACK,G,.8)

# 1999: the knob of the shift lever, from the bottom up: height, center x, half width across the truck, half width along it.
# The shape is an estimate from photos of a US truck of the 1998 model year. OM60850U, page 100, shows the two buttons.
KNOB99=[(948,1207.6,9.8,9.8),(953,1206.6,11.3,11),(964,1204.4,13.8,13),(982,1201.2,17.5,16),(1002,1197.8,21.4,19.2),
        (1020,1195,24.2,21.6),(1034,1193.2,25.4,22.8),(1042,1192.4,24.8,22.3),(1046.5,1192,22.6,20.3),(1049,1191.8,18.8,17),(1050.4,1191.7,11,10)]
def knob_point(a,z,x,w,d,n=2.35):
    c,s=math.cos(a),math.sin(a)
    g=lambda v:math.copysign(abs(v)**(2/n),v)
    return np.array((x+d*g(c),41+w*g(s),z))

def knob99():
    from lc_cabin import BLEA
    from lc_controls import THREAD
    loft('knob leather',[[knob_point(math.tau*i/44,*r) for i in range(44)] for r in KNOB99],BLEA,G,sharp=50)
    z,x,w,d=np.array(KNOB99).T
    at99=lambda h:(h,float(np.interp(h,z,x)),float(np.interp(h,z,w)),float(np.interp(h,z,d)))
    for sg in (1,-1):                                  # a seam along each rear corner
        for h in np.arange(956,1038,2.7):
            p=knob_point(sg*1.0,*at99(h)); o=np.array((.54,sg*.84,0.))
            t=np.array((-.84*sg,.54,0.))
            tube('cross stitch',[p+o*.1-t*1.5-Z*.8,p+o*.1+t*1.5+Z*.8],.45,THREAD,G,5)
    h=1030; side=41+at99(h)[2]
    turn('lock release button',np.array((at99(h)[1]-1,side-3,h)),Y,[(0,.05),(0,8.2),(3.4,8.2),(3.4,7.3),(8,7.3),(9,6.2),(9,.05)],BLACK,28)
    h=1010; side=41+at99(h)[2]; x0=at99(h)[1]
    box('overdrive switch surround',(x0-8.5,side-4,h-6.5),(x0+8.5,side+1,h+6.5),DARK,G,1.6)
    box('overdrive switch',(x0-6.5,side-3,h-4.7),(x0+6.5,side+3.4,h+4.7),BLACK,G,1.4)

def range_lever(zfloor):
    flange(zfloor,True)
    p=at(1225,-59,781)
    for y in (-77,-32):
        base=at(1225,y,zfloor(1225,y)-9)
        box('bearing tower',tuple(base+at(-16,-3,0)),tuple(p+at(16,y+62,0)),DARK,G,2.7)
        sleeve('boot',at(1225,y,781),Y,-6.7,6.7,7.5,13.8,RUBBER)
        sleeve('bush',at(1225,y,781),Y,-7,7,6.15,7.5,BRASS)
    pin(p-Y*42,Y,6,77)
    for side in (-1,1):
        sleeve('wave washer',p,side*Y,16.5,17.6,6.5,10.6,STEEL,20)
    q=at(1225,-59,716)
    arm=[(1225,-59,781),(1227,-59,739),(1225,-59,716)]
    tube('arm',arm,9,STEEL,G,14,squash=(.51,1))
    sleeve('eye',q,Y,-5,5,5.2,10.5,STEEL)
    pin(q+Y*6,-Y,4.7,37)
    cut(tube('pin passage',[q-Y*25.2-X*6,q-Y*25.2+X*6],1.87,STEEL,G,16))
    tube('lever',[p,(1221,-59,840),(1216,-59,878),(1212.2,-59,934.58)],
         [9,7.2,6.4,6.5],CHROME,G,20)
    sleeve('yoke',p,Y,-12,11,6.2,13.5,DARK)
    for h,r in ((37,10),(41,9),(45,8)):
        sleeve('dust rib',p-X*2.8,Z,h,h+2,7.3,r,RUBBER,18)

def transmission_arm():
    from lc_drive import at_
    p=at_(323,144,-10)
    q=at_(339,166,52)
    # A stamped lever clears the heater return alongside the left wall.
    # The pin stays with the rod in the exploded illustration.
    sleeve('seal lip',p,Y,.4,9.8,6.7,13.3,RUBBER)
    sleeve('hub',p,Y,10,25,6.6,12.2,STEEL)
    pin(p,Y,6.1,37)
    sleeve('washer',p,Y,25,26.4,6.5,12,BRASS,22)
    sleeve('nut',p,Y,26.4,35,7.3,10.5,STEEL,6)
    outline=fillet(np.array([(p[0]-11,p[2]+6),(p[0]+1,p[2]+36),
              (q[0]-10,q[2]+.3),(q[0]+10,q[2]+.3),
              (p[0]+16,p[2]+26),(p[0]+11,p[2]+3)]),3,4)
    loft('arm', [[(x,y,z) for x,z in outline] for y in (163,169)],STEEL,UNDER)
    sleeve('lug',q,Y,-3.4,3.4,5.9,10.4,STEEL)
    cut(tube('pin bore',[q-Y*5,q+Y*5],5.6,STEEL,UNDER,18))
    tube('crease',[p+Y*25+Z*9,p+at(6,25,32),q+at(0,2.3,-9)],
         1.03,BRASS,UNDER,9)

def transmission_rod():
    from lc_drive import at_
    q=at_(339,166,52)
    pin(q-Y*5,Y,5.25,31)
    sleeve('head',q,Y,-7,-4,5.1,8.6,STEEL)
    sleeve('thrust washer',q,Y,3.8,5,5.6,9.5,STEEL)
    sleeve('bushing',q,Y,5.25,16.75,5.65,7.8,DARK)
    sleeve('eye',q,Y,5.3,16.7,7.8,11,STEEL)
    sleeve('plate washer',q,Y,17,18.3,5.6,10,BRASS)
    clip(q+Y*21.7,Y)
    # The floor end swivels through a slotted eye. Only this nut takes
    # the separate floor-lever torque.
    end=at(1195,41,728)
    route=[q+Y*11+X*9-Z*4,q+Y*9+X*32-Z*14,q+Y*9+X*59-Z*13,at_(485,178,50),at_(640,155,39),
           (987,132,686),(1076,111,709),(1141,69,722),(1174,45,728)]
    pipe('rod',route,5.6,STEEL,UNDER,12,False,14)
    flat=rail(1170,1213,31.2,50.8,7)
    loft('flat end',[[(x,y,z) for x,y in flat] for z in (725,731)],STEEL,UNDER)
    opening(rail(1183,1207,36,46,4),720,740)
    sleeve('washer',end,-Z,3.3,4.9,4.7,10.5,BRASS,22)
    sleeve('swivel nut',end,-Z,5,12.5,5.1,8.6,STEEL,6)

def range_rod():
    # The transfer outer lever uses the ball-stud nut. Its unverified
    # value is on hold. The transfer lever end has a pin and spring clip.
    p=at(1097,-164.25,636.4)
    pin(p,Z,6.7,30)
    sleeve('socket',p,Z,8,27,6.5,10.5,STEEL)
    q=at(1117,-139,689)
    c=q-Z*12
    tube('bridge',[p+Z*19,c],8.5,STEEL,UNDER,14,squash=(1,.52),up=Z)
    sleeve('ball seat',c,Z,-3.5,3.5,4.4,9.5,STEEL)
    pin(q,-Z,4,26)
    sleeve('washer',c,-Z,3.5,4.7,4.4,9,BRASS)
    sleeve('nut',c,-Z,4.7,12.3,4.9,8.5,STEEL,6)
    turn('ball joint',q,Z,[(-7,.1),(-7,7.4),(-4,9.2),(4,9.2),(7,6.2),(7,.1)],DARK,22)
    b=at(1225,-59,716)
    pipe('range rod',[q+at(5,3,0),at(1145,-111,695),at(1184,-93,699),
         at(1203,-77,712),b+at(-7,-15,0)],5.2,STEEL,UNDER,12,False,13)
    sleeve('wave washer',b,-Y,5.2,6.7,5.2,9.2,STEEL)
    sleeve('bush',b,-Y,6.8,20.8,5.2,7.1,RUBBER)
    sleeve('end',b,-Y,7.3,20.5,7.1,10.2,STEEL)
    sleeve('plate washer',b,-Y,21,22.5,5,9.2,BRASS)
    clip(b-Y*25.2,-Y)
