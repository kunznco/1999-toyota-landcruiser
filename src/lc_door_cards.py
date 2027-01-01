"""U.S. 2006 front and rear door trims.

Card outline, elbow pad, map pocket, saddle and return profiles traced
visually from the inside and jamb views of a 10/05 UZJ100L. Dimensions
are illustrative. Service split and counts follow RM0010U 8PC to 8PH.
See lc_doors for the hardware behind the trim.
"""
import math
import numpy as np
import lc_doors as door
from lc_lib import part,mesh,tube,loft,lathe,box,curve,fillet,smooth
from lc_gate_shell import passage
from lc_mat import mat,BLACK,SATIN,RUBBER,STEEL,LEATHER
from lc_doors import G,LINING,TRIM,EDGE,SHADE,MESH,GRILL
from lc_controls import label,INK
from lc_year import Y99

SEAM=mat('Door welt',(67,52,42),0,.88)
DOT=mat('Door perforation',(80,66,57),0,.83)
SEW=mat('Door top stitch',(207,187,161),0,.62)
PAD=mat('Door elbow pad',(103,86,75),0,.59)
# 1999: photos of a US truck of this body show the gathered panel in the darker color of the band around it. An estimate
GATHER=mat('Door gathered panel',(112,94,82),0,.56) if Y99 else LEATHER
POCKET=mat('Door pocket recess',(90,72,59),0,.87)
# 1999: the same photos show the cover of the door speaker in a darker color than the trim board around it. An estimate
SPEAKER=mat('Door speaker cover',(112,94,82),0,.8) if Y99 else GRILL
def blend(a,b,t):
    return a+(b-a)*t
def ramp(lo,hi,x):
    t=max(0,min(1,(x-lo)/(hi-lo)))
    return t*t*(3-2*t)

# Rows across the card, from the underside to the shoulder. The arm
# shelf and the step under it are part of one continuous molded face.
# Height, leading edge, trailing edge of each door, crown depth.
LOW=[
 (582,851,1492,1916,2187,842),(582,851,1492,1916,2187,816),
 (585,828,1519,1891,2209,811),(589,808,1548,1875,2223,808),
 (595,796,1570,1866,2238,807),(604,784,1584,1855,2248,805),
 (612,778,1593,1849,2258,801),(618,773,1599,1844,2264,793),
 (629,765,1607,1838,2272,779),(651,754,1616,1826,2284,765),
 (671,747,1622,1821,2293,760),(685,742,1626,1818,2301,758),
 (698,738,1629,1816,2309,758),(713,734,1632,1814,2318,759),
 (727,731,1635,1813,2328,765),(744,728,1638,1813,2341,780),
 (760,726,1640,1813,2356,791),(780,724,1643,1813,2377,795),
 (804,723,1646,1813,2401,796),(831,723,1648,1813,2430,796),
 (849,723,1651,1813,2452,794),(864,723,1653,1813,2473,786),
 (874,723,1654,1813,2489,776),(881,723,1655,1813,2502,760),
 (888,723,1656,1813,2517,746),(898,723,1657,1813,2530,736),
 (911,723,1658,1813,2543,730),(931,723,1659,1813,2554,724),
 (956,723,1661,1813,2564,722),(979,723,1663,1813,2571,724),
 (991,723,1664,1813,2574,726),(997,723,1665,1813,2577,731),
 (1000,723,1665,1813,2578,737),(1001,723,1665,1813,2579,745),
 (1001,723,1665,1813,2579,760),(1001,723,1665,1813,2579,778),
 (1001,723,1665,1813,2579,790),(1001,723,1665,1813,2579,795),
 (1006,723,1665,1813,2579,798),(1016,723,1665,1813,2579,799),
 (1034,723,1665,1813,2579,797),(1050,723,1665,1813,2579,794),
 (1068,723,1665,1813,2579,788),(1087,723,1665,1813,2580,783),
 (1105,723,1666,1813,2581,778),(1121,723,1667,1813,2582,771),
 (1133,723,1667,1813,2583,761),(1146,723,1668,1813,2584,750),
 (1151,726,1668,1814,2584,748),(1151,726,1668,1814,2584,765)]

# Trailing edge by height. It follows the door weatherstrip (see
# lc_door_seals.track) about 12 mm inside the bulb. Above the arch it stops
# short of the body-side seal and pillar trim. The lock striker sets the limit
# from 900 to 1000 mm, because the edge passes it as the door opens.
TAIL_R=[(582,2236),(585,2252),(589,2268),(595,2284),(604,2297),(612,2305),
 (629,2316),(671,2339),(698,2352),(727,2364),(760,2380),(804,2408),(849,2452),
 (874,2489),(888,2523),(898,2550),(911,2576),(931,2590),(956,2594),
 (1001,2597),(1034,2602),(1087,2604),(1121,2600),(1151,2596)]
TAIL_F=[(582,1545),(585,1563),(589,1578),(595,1600),(604,1612),(612,1620),
 (629,1631),(671,1649),(698,1656),(727,1661),(760,1666),(804,1675),(849,1679),
 (911,1681),(1001,1683),(1151,1684)]
def kick_relief(x,z):
    """Shallow hollow of the front card beside the cowl junction block. The
    outer wall of the kick panel passes here when the door is closed."""
    return 14*smooth(828,852,x)*(1-smooth(930,992,x))*smooth(738,776,z)*(1-smooth(900,945,z))
def tail_edge(rear,z):
    return float(np.interp(z,*zip(*(TAIL_R if rear else TAIL_F))))

def line(rear,i):
    z,f0,f1,r0,r1,y=LOW[i]
    a,b=r0 if rear else f0,tail_edge(rear,z)
    ts=np.r_[0,3,9,18,31,np.linspace(50,b-a-52,34 if rear else 41),b-a-np.array([31,18,9,3,0])]
    def point(x):
        H=z
        # First form the thigh hollow and the raised lip of the map pocket.
        # The round loudspeaker end is always shallower than the pocket wall.
        lead=ramp(1874 if rear else 856,2046 if rear else 1045,x)
        tail=ramp(b-(132 if rear else 173),b-15,x)
        side=min(x-a,b-x)
        Y=y
        if 622<z<892:
            cx=1914 if rear else 908
            k=ramp(624,681,z)*(1-ramp(835,903,z))
            pocket=(1-lead)*k
            Y=blend(Y,756+9*ramp(766,860,z),pocket)
            Y-=min(25,max(0,Y-763))*tail*k
            Y+=ramp(2017,2098,x)*ramp(618,649,z)*(1-ramp(700,747,z))*22
            if not rear:Y+=18*(1-ramp(823,877,x))*ramp(618,645,z)*(1-ramp(716,751,z))
        # A short rise into the window switch plate, tapering behind it
        # towards the heel of the dark elbow pad.
        if 818<=z<=1034:
            pad=ramp(2012 if rear else 1130,2165 if rear else 1260,x)
            bend=ramp(850,989,z)*(1-ramp(1002,1054,z))
            H-=pad*bend*(23+9*tail)
            Y-=5*pad*bend
        if not rear:
            # Roll the leading edge above the kick panel and into the
            # instrument beam relief. The switch shelf fades into this rib.
            p=ramp(635,724,z)*(1-ramp(1120,1162,z))
            hinge=1-ramp(839+3*ramp(819,954,z),945-6*ramp(833,955,z),x)
            Y=blend(Y,787.1,p*hinge*.99)
            if z>=1034:
                Y=blend(Y,794,ramp(900,929,x)*(1-ramp(1069,1100,x))*(1-ramp(1125,1147,z)))
        else:
            if i>=35:
                Y=blend(Y,787.5,ramp(40,41,i)*(1-ramp(1125,1148,z))*(1-ramp(1997,2084,x)))
            if 651<=z<=902:Y+=ramp(2270,2401,x)*ramp(632,677,z)*(1-ramp(771,862,z))*10
        if rear and x>b-85 and i>=26:
            Y-=ramp(b-85,b-3,x)*19*ramp(32,36,i)*(1-ramp(42,46,i))
        if 9<=i<46:
            # Edge radius into the inboard-facing bead. The rear edge
            # must leave space for the mechanism below the waist.
            rise=blend(16,26,ramp(829,914,z))*(1-ramp(995,1080,z)*.48)
            if rear:
                end=1-ramp(0,37 if x-a<b-x else 71,side)
                level=784 if x-a<b-x else 778
                Y=blend(Y,level,.79*end*ramp(849,916,z)*(1-ramp(994,1020,z)))
            elif x-a>b-x:
                Y=blend(Y,781,.82*(1-ramp(1,62,side))*ramp(849,912,z)*(1-ramp(990,1017,z)))
            if x-a<b-x:
                rise=11 if not rear else 16
            Y+=rise*(1-ramp(-6,31,side))
        if i>=36 and i<=40:
            # Positive return behind the switch, clear of both socket backs.
            Y+=ramp(35,37,i)*(1-ramp(38,41,i))*5
        if not rear and 26<i<43:
            # Continue the hinge-side molding past the shelf without a
            # collapsed stack of coplanar returns through the lower cap.
            q=(1-ramp(826,932,x))*ramp(26,29,i)*(1-ramp(40,43,i))
            H=blend(H,911+(1068-911)*(i-26)/16,q)
            Y=blend(Y,787.1+9.4*(1-ramp(-6,31,x-a)),q)
        if rear and i>=30 and i<=38 and 1840<x<2010:
            H=min(1001,H) if i<37 else H
        if not rear and z>1106:
            wrap=(1-ramp(852,915,x))*ramp(1106,1145,z)
            Y=blend(Y,788+2*ramp(1146,1151,z),wrap)
            H-=27*wrap
        if not rear:Y+=float(kick_relief(x,H))
        return (x,Y,H)
    return [point(a+d) for d in ts]

def lining(rear):
    rows=[line(rear,i) for i in range(len(LOW))]
    m=len(rows[0]); n=len(rows)
    # Leave the back open. The metal and service film are separate.
    face=mesh('molded trim',np.vstack(rows),[(k,k+1,k+1+m,k+m)
               for i in range(n-1) for k in range(i*m,i*m+m-1)],LINING,G,60,True)
    for side,k in ((-1,0),(1,-1)):
        edge=[]
        for j,row in enumerate(rows):
            x,y,z=row[k]
            if rear:
                end=809 if side<0 else 821-20*ramp(926,989,z)
                end-=24*ramp(1050,1140,z)
                if side>0:end+=12*(1-ramp(880,930,z))+5*ramp(750,790,z)*(1-ramp(860,885,z))
            else:
                end=800
                end-=14*ramp(1020,1144,z)
                if side>0:
                    end+=13*(1-ramp(802,858,z))+9*(1-ramp(760,800,z))
            end=max(y+1.7,blend(842,end,ramp(585,627,z)))
            # Return around the edge on the lead and latch faces.
            edge.append([(x,y,z),(x+side*1.2,y+.47*(end-y),z),(x+side*1.2,end,z)])
        loft('trim return',edge,LINING,G,closed=False,caps=False,mirror=True,sharp=53)
    # Lower fasteners, release handle, window switches and lamp all
    # need a real opening before the removable device is seated.
    hx=1925 if rear else 1000
    for s,o in zip((1,-1),face):
        passage(o,(hx,s*786,1087),(62,31),36,lateral=True,corners=13)
        passage(o,(1914 if rear else 913,s*769,735),(78,75),38,lateral=True)
    switch_well(face,rear)
    return face,rows


# Front master and lockout use a single bezel. The front passenger door
# has separate D20 and P18 switches. The ash receptacle rides in the rear
# trim beside the removable window switch.
def boxloop(x,y,w,h,r,z):
    p=fillet([(-w,-h),(w,-h),(w,h),(-w,h)],r,5)
    return [(x+u,y+v,z)for u,v in p]

def switch_well(face,rear):
    x,y,w,h=(1892.5,774,29,16) if rear else (1026,773,86,21)
    for s,o in zip((1,-1),face):
        passage(o,(x,s*y,990),(w,h),20,vertical=True,corners=5)
    tray=loft('switch well',[boxloop(x,y,w+d,h+d,5,z) for d,z in ((.04,1001),(0,972),(-2,970))],SHADE,G,mirror=True,caps=False)
    door.loom.access(tray,rear)
    loft('switch landing',[boxloop(x,y,w-1,h-1,5,z)for z in (968,970)],SHADE,G,mirror=True)
    door.cross_head(1876 if rear else 964,774,970,normal=3)

def buttons(rear):
    # use the actual motor housing openings. Distinct rockers sit low
    # in the recessed finger wells.
    x,y,w,h=(1892.5,774,34,19) if rear else (1026,773,95,23)
    nm='Rear door' if rear else 'Front door'
    with part(nm+' power window switch',nm,'estimated',28,'spring tabs','',(0,0,1)):
        for tag in (('Rswitch',)if rear else ('Fswitch','Fwindow','Fswitch2')):door.loom.device(tag)
        for side in ('L','R'):
            master=side=='L' and not rear
            face,=loft('switch surround',[boxloop(x,y,w-d,h-d,11,z)for d,z in [(2,1001.15),(0,1001.7),(1,1003),(2.62,1004)]],
                      TRIM,G,mirror=side)
            def circle(a,b,n):
                # Paint a small backlit window pictogram on the rocker.
                tube('lock',[(a+u,b+v,1009.6)for u,v in ((-3,-3),(2,-3),(2,3),(-3,3),(-3,-3),(-5,-3),(-7,-1),(-7,1),(-5,3),(-3,3))],
                     .5,INK,G,5,side)
            def key(a,b,l,w,symbol=''):
                u=l/2; v=w/2
                # Two full-depth finger wells in front of the paired
                # window rockers. Keep the group wall between them.
                extra=1.5 if symbol else (8.1 if rear else 13.85)
                xc=a-extra/2
                wh=(u+.73+extra/2,v+.69)
                hole=2.05
                passage(face,(xc,b*(1 if side=='L' else -1),1003),wh,7,vertical=True,corners=hole)
                def surround(dx,dz,k,r):
                    return boxloop(xc+dx,b,wh[0]-k,wh[1]-k,r,1004+dz)
                loft('finger groove',[surround(0,.07,-.08,hole),surround(0,-.16,.15,hole),
                           surround(.48,-1.11,.65,1.45),surround(2.3 if not symbol else .06,-5.8,1.7,1.6)],
                          LINING,G,caps=False,mirror=side,sharp=54)
                loft('shadow under rocker',[surround(2.3 if not symbol else .06,-5.8,1.68,1.5),
                        surround(2.3 if not symbol else .06,-7.14,1.76,1.5)],SHADE,G,mirror=side)
                loft('rocker',[[(a+dx*(1-.048*t),b+sy*v,1004.4+dz-.49*t) for dx,dz in
                    ((-u+.85,-5.9),(-u,.66),(-u+.65,1.88),(-u*.39,3.36),(u*.52,5.2),(u-1,5.4),(u,4.5),(u-.31,-5.9))]
                    for sy,t in ((-1,1),(-.962,.35),(-.888,0),(.888,0),(.962,.35),(1,1))],BLACK,G,mirror=side,sharp=44)
                if symbol=='lock':
                    circle(a+2,b,0)
                elif symbol=='lockout':
                    for path in (((-4,-4),(3,-4),(3,4),(-2,4),(-4,1),(-4,-4)),((-5,5),(4,-5))):
                        tube('window lock',[(a+dx,b+dy,1009.31+dx*.134)for dx,dy in path],
                             .48,INK,G,6,side)
                    box('witness',(a+u-2,b-4,1009.5),(a+u-1,b+4,1010),door.RING,G,.21,side)
                else:
                    box('mark',(a+5,b-3,1009.45),(a+7,b+3,1009.77),INK,G,.12,side)
            if rear:
                key(x-2,y,27,17)
            elif master:
                # The printed ALL AUTO legend is beside the four rockers,
                # not repeated on four individual window buttons.
                key(964,783,21,13,'lock')
                key(964,763,20,13,'lockout')
                for a in (1015,1060):
                    for b in (763,783):key(a,b,27,16)
                # 1999: only the driver's window opens and closes by itself (OM60850U, pages 19 and 20), so the words ALL AUTO are not there
                if not Y99: label('ALL AUTO',(1086,773,1004.3),4.45,34,INK,(0,-1,0),(-1,0,0))['pid']=nm+' power window switch L'
            else:
                key(980,y,25,16,'lock')
                key(1044,y,28,17)
    if rear:
        with part(nm+' trim board',nm,'estimated',25,'screws and clips','',(0,-1,0)):
            loft('ash receiver',[boxloop(1972,773,44-d,22-d,6,z)for d,z in [(1,1001.1),(0,1002),(3,1004)]],
                 SHADE,G,mirror=True)
            loft('ash lid',[boxloop(1972,773,42-d,20-d,5,z)for d,z in [(0,1003),(1,1005)]],TRIM,G,mirror=True)
            box('lid tab',(1960,753,1004),(1980,758,1009),TRIM,G,1.5,True)


def at(rows):
    grid=np.array(rows[1:29]).transpose(1,0,2)
    heights=grid[0,:,2]
    def many(p):
        xa=np.asarray(p,float)
        q=xa.reshape(-1,2)
        if q[:,1].max()>816:
            # At the top of the hollow the arm pad changes the row
            # heights slightly. Use the local station for the lens.
            return np.array([np.interp(z,[np.interp(x,r[:,0],r[:,2])for r in grid.transpose(1,0,2)],
                              [np.interp(x,r[:,0],r[:,1])for r in grid.transpose(1,0,2)])for x,z in q]).reshape(xa.shape[:-1])
        ix=np.clip(np.searchsorted(heights,q[:,1]),1,len(heights)-1)
        out=[]
        for i in (-1,0):
            y=np.empty(len(q))
            for j in np.unique(ix):
                m=ix==j
                y[m]=np.interp(q[m,0],grid[:,j+i,0],grid[:,j+i,1])
            out.append(y)
        t=(q[:,1]-heights[ix-1])/(heights[ix]-heights[ix-1])
        return blend(out[0],out[1],t).reshape(xa.shape[:-1])
    return many

def pocket(rear,face,Y):
    # Tall rounded ends and a shallow top return, with a full-depth
    # pocket behind the lower lip. Its lining follows the sill.
    x,z,w,h=(2144,706,96,24) if rear else (1275,702,218,25)
    for s,o in zip((1,-1),face):
        passage(o,(x,s*777,z),(w,h),47,lateral=True,corners=h)
    def loop(d,depth,base=None):
        result=[]
        # Midpoint normals of the 24-plane aperture.
        for t in np.linspace(0,math.tau,24,endpoint=False)+math.pi/24:
            r=(h+d)/math.cos(math.pi/24)
            u=np.sign(math.cos(t))*(w-h)+r*math.cos(t)
            v=r*math.sin(t)
            result.append((x+u,z+v))
        y=Y(result)
        return [(a,b+depth if base is None else base,l)for (a,l),b in zip(result,y)]
    loft('pocket roll',[loop(1.8,1.8),loop(1,-.5),loop(.1,-.6),loop(-1,0),
          loop(-2,2),loop(-3,3)],LINING,G,caps=False,mirror=True,sharp=54)
    lip=loop(-3,2.8)
    inner=[(a,797 if rear else 795,c-1)for a,b,c in lip]
    loft('pocket well',[lip,inner],POCKET,G,caps=False,mirror=True,sharp=46)
    low=[(a,797 if rear else 795,c-1-(53 if c<z else 0))for a,b,c in lip]
    loft('map pocket back',[low,[(a,b+2,c) for a,b,c in low]],SHADE,G,mirror=True)
    # The wrap at the bottom is closed behind the outer panel.
    mid=[p for p in inner if p[-1]<z]
    take=[(a,b,c-52) for a,b,c in mid]
    loft('map pocket floor',[take,[(a,b-1,c) for a,b,c in take]],SHADE,G,caps=False,closed=False,mirror=True)

def acoustic(rear,face,Y):
    # Photo outline: broad at the front, fading into two tangent slopes
    # at the pointed end next to the pocket.
    x,z=(1914,738) if rear else (913,735)
    u,v=(93,96) if rear else (107,103)
    t=np.linspace(0,math.tau,52,endpoint=False)
    def project(a,b):
        return np.stack([x+u*(a+.116*a*a+.035),z+v*b*(1-.33*a)],axis=-1)
    p=project(np.cos(t),np.sin(t))
    def surface(p,d):
        q=Y(p)
        return np.stack((p[:,0],q-d,p[:,1]),axis=-1)
    # The grille and seam sit over the port in the molding.
    def rim(k,d):
        return surface([x,z]+(p-[x,z])*k,d)
    loft('acoustic seam',[rim(1.03,.2),rim(1.004,2.6),rim(.966,2.7),rim(.95,1)],SHADE,G,mirror=True,caps=False)
    def fabric(a,b):
        p=project(a,b)
        # A tilted, gently domed cloth grille. Blend into the roll
        # at its perimeter, without flattening the bottom corner.
        d=3.4+3.6*np.clip(1-a*a-b*b,0,1)
        q=surface(p,d)
        env=745+10*np.maximum(-a,0)**2+14*np.maximum(-b,0)**3
        if not rear:env+=4-17*a+5*b+kick_relief(p[:,0],p[:,1])
        q[:,1]=blend(q[:,1],env,.88*(1-smooth(.45,1,a*a+b*b)))
        if not rear:
            lim=780-36*smooth(824,949,p[:,0])-28*(1-smooth(635,865,p[:,1]))+kick_relief(p[:,0],p[:,1])
            q[:,1]=np.maximum(q[:,1],lim)
        return q
    loft('speaker grille',[fabric(k*np.cos(t),k*np.sin(t)) for k in (1,.982,.92,.84,.77,.68,.55,.42,.26,.12)],
         SPEAKER,G,mirror=True,caps=False,sharp=56)
    mesh('center grille',fabric(.12*np.cos(t),.12*np.sin(t)),[tuple(range(len(t)))],SPEAKER,G,0,True)
    # Staggered textile darks at service-view scale.
    uv=np.array([((i+.5*(j%2))*.061,j*.053) for i in range(-16,17) for j in range(-18,19)])
    uv=uv[np.linalg.norm(uv,axis=1)<.94]
    pts=uv[:,None,:]+np.asarray([(-1,-1),(1,-1),(1,1),(-1,1)])[None,:,:]*.0105
    a,b=pts.reshape(-1,2).T
    q=fabric(a,b)
    q[:,1]-=.44
    mesh('grille perforation',q,np.arange(len(q)).reshape(-1,4),DOT if Y99 else door.WEAVE,G,0,True)


def rail(rear):
    # Top pad has a uniform daylight reveal and a narrow wiping edge
    # against the lower glass. Roll the front corner under the sail.
    if rear:
        guide=[(1813,773,1164),(1815,760,1180),(1822,744,1194),(1837,738,1198),
               (1902,733,1199),(2072,731,1199),(2341,730,1200),(2506,733,1200),
               (2574,735,1200),(2589,741,1197),(2596,749,1191),(2598,758,1172)]
    else:
        guide=[(723,787,1146),(726,783,1153),(737,778,1156),(754,775,1156),(780,772,1156),(798,769,1156),
               (824,764,1156),(846,760,1156),(852,757,1159),(857,754,1165),
               (865,747,1178),(873,742,1186),(890,737,1192),
               (935,733,1195),(1134,731,1196),(1388,730,1196),(1608,733,1196),
               (1668,736,1195),(1678,741,1192),(1683,753,1181),(1684,761,1166)]
    rings=[]
    for x,y,h in guide:
        base=1147 if rear else 1122+25*ramp(852,915,x)
        upper=(h-base)
        end=782 if rear or x>860 else 789
        end=max(y+4,end)
        rings.append([(x,blend(y,end,a),base+b*upper) for a,b in
                      ((1,0),(.53,-.02),(.23,0),(.10,.052),(.04,.13),(0,.28),(0,.66),
                       (.04,.83),(.11,.94),(.26,1),(.49,1.025),(.93,1.025),(1,.94))])
    pad=loft('upper door pad',rings,EDGE,G,mirror=True,sharp=53)
    tube('welt',[row[2] for row in rings],1.4,SEAM,G,7,True)
    if not rear:
        # Curved black lip under the separate tweeter garnish.
        foundation=[]
        for x,y,h in guide[1:7]:
            fit=1160 if x<757 else 1157.5
            foundation.append([(x,y+1,h-.3),(x,y-.5,h+1.2),(x,y-3,h+1.8),(x,757.48,fit)])
        loft('garnish cushion',foundation,RUBBER,G,caps=False,closed=False,mirror=True)
    # Window wiping lip sits in the raised step under the glass,
    # separate from the outer belt moulding and perimeter bulb.
    a,b=(1824,2574) if rear else (866,1660)
    y=802
    z=1203 if rear else 1199
    ring=[]
    for x,h in [(a,4),(a+5,1),(a+42,0),(b-93,0),(b-7,1),(b,5)]:
        ring.append([(x,y+d,z+e-h)for d,e in ((-25,-9),(-1,-8),(2,-1),(1,2),(-1,3),(-3,-2),(-25,-4))])
    loft('window sweep',ring,RUBBER,G,mirror=True)
    return pad

def elbow(rear):
    # Each station gives outer and inner edges of the continuous grip,
    # followed by depth of the thumb face and its back. The leading
    # diagonal is clear underneath. The rear closes into the elbow pad.
    def trans(x):
        if not rear:return x
        return 1925+(x-1000)*.976
    guides=[
       (1182,1185,1198,1137,718,765),(1469,1185,1469,1138,719,765),
       (1616,1185,1550,1137,721,765),(1640,1184,1563,1136,722,767),
       (1653,1180,1574,1132,723,769),(1660,1171,1580,1124,723,772),
       (1663,1155,1581,1111,723,775),(1660,1091,1577,1086,721,779),
       (1655,1017,1570,1056,716,780),(1650,990,1564,1044,713,778),
       (1641,972,1555,1036,709,776),(1627,962,1540,1032,706,775),
       (1606,958,1513,1031,703,773),(1531,957,1463,1032,701,773),
       (1396,958,1394,1032,700,773),(1311,959,1321,1031,700,773),
       (1256,961,1281,1029,700,773),(1222,969,1254,1028,701,772),
       (1196,982,1237,1031,702,755),(1174,1001,1223,1037,702,741),
       (1140,1038,1193,1064,702,739),(1108,1083,1164,1103,703,740),
       (1094,1110,1155,1114,705,742),(1090,1130,1154,1122,707,745),
       (1094,1149,1157,1128,709,751),(1105,1165,1164,1133,711,756),
       (1123,1176,1172,1136,714,761),(1147,1183,1182,1137,717,764)]
    rings=[]
    # Soft rolled edges, fuller at the front, broad on the armrest.
    for j,(u,v,x,z,a,b) in enumerate(guides):
        if rear:
            a+=13*ramp(1500,1610,u)
            if j<=7 or j>=23:a+=4
        def point(k,d):
            return trans(blend(u,x,k)),blend(a,b,d),blend(v,z,k)
        rings.append([point(k,d) for k,d in
                     ((0,.54),(.01,.33),(.055,.18),(.16,.076),(.30,.017),(.51,0),
                      (.70,.017),(.83,.064),(.94,.18),(.99,.36),(1,.57),(.97,.84),
                      (.89,.964),(.73,1),(.30,1),(.12,.96),(.034,.81))])
    loft('padded door pull',rings+rings[:1],PAD,G,mirror=True,caps=False,sharp=58)
    # Shallow binding under the leather insert. Avoid crossing the
    # open hand space behind the forward sloping leg.
    island=np.array([row[11]for row in rings])
    loft('seat for insert',[island, np.c_[island[:,0],np.full(len(island),784),island[:,2]]],
         SEAM,G,mirror=True,caps=False)
    # Short staggered perforation cues in the grip face. Width, height
    # and pitch stay in millimetres around the curved corners.
    verts=[]; faces=[]
    path=np.array([r[5] for r in rings]+[rings[0][5]])
    arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    for i in range(3,8):
        for t in np.arange(1.5+(i%2)*2.6,arc[-1]-.05,5.2):
            j=np.searchsorted(arc,t)-1
            h=(t-arc[j])/(arc[j+1]-arc[j])
            m0,m1=np.asarray([rings[j],rings[(j+1)%len(rings)]])
            p=blend(m0,m1,h)
            e=(m1[i]-m0[i]); e/=np.linalg.norm(e)
            v=p[i+1]-p[i-1]; v/=np.linalg.norm(v)
            k=len(verts)
            for s,w in ((-1,0),(0,-1),(1,0),(0,1)):
                verts.append(p[i]+.62*(e*s+v*w)-[0,.55,0])
            faces.append((k,k+1,k+2,k+3))
    mesh('grip dimples',verts,faces,DOT,G,0,True)
    # Four stitched gathers lean toward the trailing edge at the bottom.
    # Seat them on the loft, using the very same seam stations.
    rings=[]
    seams=(.18,.399,.616,.833)
    levels=np.r_[0,.018,.059,np.linspace(.12,.88,13),.94,.984,1]
    cols=np.unique(np.r_[0,.014,.032,np.arange(.064,.947,.074),.966,.986,1,
              [s+e for s in seams for e in (-.046,-.012,0,.012,.046)]])
    cols=[t for j,t in enumerate(cols)if j==0 or t-cols[j-1]>.002]
    for h in levels:
        v=(2*h-1)
        row=[]
        for k in cols:
            u=2*k-1
            f=1-abs(u)**5
            xa=1206-74*h+15*v**8
            xb=1580+13*h-14*v**8
            x=blend(xa,xb,k)-24*(h-.5)*f
            z=1011+133*h-v*12*u**10
            y=741+10*h+14*(u**8+v**8)
            y+=sum(4.8*math.exp(-((k-s)/.025)**2) for s in seams)
            y-=7*(1-u**8)*(1-v**6)
            row.append((trans(x),y,z))
        rings.append(row+[(row[-1][0],779,row[-1][2]),(row[0][0],779,row[0][2])])
    loft('gathered leather',rings,GATHER,G,mirror=True,sharp=50)
    for s in seams:
        index=int(np.argmin(abs(np.array(cols)-s)))
        path=[(x,y-1,z)for x,y,z in (r[index]for r in rings[2:-2])]
        tube('gather channel',path,.86,SHADE,G,5,True)
        pts=curve(path,4)
        for u,v in zip(pts[::2],pts[1::2]):
            tube('stitch',np.array([u,v])-[0,.82,0],.53,SEW,G,4,True)


def release(rear,hx,face):
    """Two bezel pieces come off before the trim. The release carrier
    and its own screw stay at the door with the two cable barrels."""
    asm='Rear door' if rear else 'Front door'
    H=asm+' inside handle'
    B=H+' bezel'
    C=asm+' bezel cap'
    z=1087
    back=776.37 if rear else 785.12
    slot=back-5
    def ring(w,h,r,y):
        return [(hx+x,y,z+k) for x,k in fillet([(-w,-h),(w-3,-h),(w,h),(-w+1,h)],r,6)]
    with part(H,asm,'estimated',25,'1 screw','',(0,-1,0),asm+' trim board'):
        # The two barrels seat in the back of the carrier. The steel
        # strap below it appears when the trim board is lifted away.
        loft('inside handle cup',[ring(54,24,10,slot),ring(54.4,24.3,10,slot+2),ring(53.5,24,10,back)],SHADE,G,mirror=True)
        depth=822.69 if rear else 818.71
        y=811 if rear else 805
        strap=[[(hx+u+32,b,h) for b,h in ((slot+2,z-17),(slot+2,z-23),(y-2,z-28),
               (y,z-51),(depth,z-51),(depth,z-33),(y+4,z-25),(back,z-19))]for u in (-11,11)]
        loft('handle carrier',strap,door.EDGE,G,mirror=True)
        door.cross_head(hx+32,y-.55,z-41)
        # Distinct pivot, locking tab, red witness and release lever.
        loft('release lever',[[(hx+x,slot-d-e,z-k+h*r) for e,h in
            ((-4,-8),(-1,-9),(5,-7),(6,-3),(6,4),(4,7),(-1,9),(-4,8))]
            for x,d,k,r in ((-48,7,4,.55),(-46.5,8,4,.7),(-43.6,10,6,.87),(-35,13,8,.93),(-26,15,9,.96),
                             (1,17,10,1),(19,17,9,1.05),(29,15,8,1.08),(34,13.2,7.8,1.13),
                             (40,10,6,1.22),(42,5,5,1.17))],TRIM,G,mirror=True,sharp=43)
        box('lever pivot',(hx+34,slot-10,z-12),(hx+45,slot+.2,z+4),TRIM,G,2.2,True)
        box('lock flag',(hx+18,slot-14,z+4),(hx+36,slot+.03,z+19),door.RING,G,1.8,True)
        box('lock slider',(hx+23,slot-19,z+2),(hx+45,slot+.04,z+21),TRIM,G,3,True)
    with part(B,asm,'estimated',25,'1 screw and retaining claws','',(0,-1,0),C):
        outer=792.0 if not rear else 786
        rings=[ring(w,h,r,y) for w,h,r,y in
                   ((68,36,14,outer),(70,38,15,outer-3),(70,38,15,slot-7),(68,36,14,slot-11),
                   (65,34,13,slot-13),(58,28,12,slot-13),(55,26,10,slot-11),(53,24,10,slot-7),(52,23,9,slot-.08))]
        loft('inside handle bezel',rings,TRIM,G,mirror=True,caps=False,sharp=52)
        box('bezel retainer',(hx-45,slot-2.3,z+5),(hx-22,slot-.1,z+21),TRIM,G,.9,True)
        door.cross_head(hx-33,slot-2.35,z+13)
    with part(C,asm,'estimated',25,'retaining claw','',(0,-1,0)):
        # Snap-on cover, tucked into the corner of the bezel. A small
        # molded lip remains visible around the recess for the service tool.
        def cover(depth,r):
            return [(hx-33.5+(a+33.5)*r,slot+depth,z+13+(b-13)*r)for a,b in
                fillet([(-46,5),(-22,5),(-20.4,20.72),(-44.7,20.72),(-46.3,17.8)],2,4)]
        loft('cover plate',[cover(d,r)for d,r in ((-5.53,1),(-6.9,1.022),(-7.6,.976),(-7.9,.82))],
             LINING,G,mirror=True,sharp=44)
        box('cover hook',(hx-25,slot-5.7,z+8),(hx-23,slot-2.41,z+17),SHADE,G,.42,True)
        box('tang',(hx-44,slot-5.6,z+8),(hx-42,slot-2.39,z+18),SHADE,G,.45,True)


def hardware(rear,face,rows,pad):
    """Leading and trailing clips are on the returns. All four front
    lower screws and both rear lower screws point upward from below."""
    for x in ([1946,2152] if rear else [873,1058,1264,1464]):
        y,z=827,582
        p=np.asarray([x,y,z])
        tube('lower screw',[p-[0,0,2.3],p-[0,0,.08]],5,STEEL,G,14,True)
        for k in (0,1):
            box('cross drive',(x-.55-k*2,y-2.55+k*2,z-2.66),(x+.55+k*2,y+2.55-k*2,z-2.3),BLACK,G,0,True)
        tube('cup',[p-[0,0,.6],p-[0,0,.04]],6,SEAM,G,14,True)
    for k,levels in ((0,[841,995] if rear else [812]),(-1,[748,875] if rear else [716,827])):
        # Normal of the rim changes around the rear wheel arch.
        path=np.array([r[k] for r in rows[8:33]])
        for z in levels:
            sign=1 if k else -1
            i=np.searchsorted(path[:,2],z)
            dx,_,dz=path[i]-path[i-1]
            x=np.interp(z,path[:,2],path[:,0])
            y=np.interp(z,path[:,2],path[:,1])
            n=np.array([dz,0,-dx])*sign/math.hypot(dz,dx)
            p=np.array([x+1.2*sign,y+8,z])
            tube('edge clip',[p+n*d for d in (-3,-.2,.05,.56,1.3,1.56)],
                 [2.75,2.75,5.9,5.9,5.3,3.3],TRIM,G,14,True)
            tube('center pin',[p+n*1.57,p+n*1.94],3.1,LINING,G,12,True)
    if rear:return
    bosses=[(779,787.1,1035,face,LINING),(780,772,1138,pad,EDGE)]
    for x,y,z,surface,color in bosses:
        for s,o in zip((1,-1),surface):
            passage(o,(x,s*y,z),(10.1,10.1),13,lateral=True)
        # Recess and a screw held below the push-on cap.
        lathe('screw cup',[(10.8,-.28),(11,.2),(10.5,1),(9.8,1.5),(8.9,6.1),
              (0,6.1),(0,6.9),(9.6,6.9),(10.8,.78)],SHADE,(x,y,z),G,22,True)
        door.cross_head(x,y+6,z)
    with part('Front door trim screw caps','Front door','estimated',25,'push in','',(0,-1,0)):
        for x,y,z,surface,color in bosses:
            lathe('trim cap',[(0,-1.5),(6,-1.4),(8.3,-1.1),(9.2,-.64),(9.7,.1),
              (9.7,1),(9.4,1.7),(8.7,2.8),(8.35,2.8),(8.45,.8),(0,.45)],
              color,(x,y,z),G,24,True)


def light(rear,face,Y):
    # Oval courtesy lamp in the hollow below the armrest. Its rear
    # extension rises under the D10/11 or D12/13 plug on the loom.
    tag='Rcourtesy' if rear else 'Fcourtesy'
    x,y,z=door.loom.PINS[tag][0]
    cx=x+(22 if rear else 38)
    h=862
    w=47
    for s,o in zip((1,-1),face):
        passage(o,(cx,s*791,h),(w,11.6),40,lateral=True)
    name='Rear door' if rear else 'Front door'
    with part(name+' courtesy lamp',name,'estimated',36,'clip','',(0,-1,0)):
        door.loom.device(tag)
        t=np.linspace(0,math.tau,40,endpoint=False)
        def rim(r,d,flat=None):
            p=np.c_[cx+r*w*np.cos(t),h+r*11.6*np.sin(t)]
            return [(a,b-d if flat is None else flat,q)for (a,q),b in zip(p,Y(p))]
        loft('bulb holder',[rim(.79,0,801),rim(.84,0,795),rim(.88,1.4),rim(.99,1.78)],
             BLACK,G,mirror=True)
        loft('lamp edge',[rim(1.05,.95),rim(1.08,1.98),rim(1.04,3.1),rim(.949,3.75),rim(.91,3.55)],
             SATIN,G,caps=False,mirror=True)
        loft('lens',[rim(.92,3.43),rim(.86,4.4),rim(.75,5),rim(.46,5.48),rim(.12,5.6)],
             door.LENS,G,mirror=True)
        for d in np.arange(-35,36,4.55):
            e=7.2*math.sqrt(1-(d/37)**2)
            path=np.array([[cx+d,h+v]for v in np.linspace(-e,e,6)])
            line=[(a,b-5.84+.00055*d*d+.014*(q-h)**2,q) for (a,q),b in zip(path,Y(path))]
            tube('optic',line,.52,door.LENS,G,5,True)
        # The two-pin plug bears on this step. The bulb carrier and
        # connector come out of the trim together.
        box('lamp socket',(x-6.2,800.5,h-5),(x+7.5,y+4,z-9.3),SHADE,G,1.1,True,2)
        box('lamp diffuser',(cx-35,797.5,h-6),(cx+30,808,h+4),SHADE,G,1.3,True,2)


def trim(nm,hx,Y):
    rear=nm=='Rear'
    asm=nm+' door'
    with part(asm+' trim board',asm,'estimated',25,'screws and clips','',(0,-1,0),asm+' power window switch; '+asm+' courtesy lamp; '+asm+' inside handle bezel'+('' if rear else '; Front door frame bracket garnish, lower; Front door trim screw caps')):
        face,rows=lining(rear)
        skin=at(rows)
        pocket(rear,face,skin)
        acoustic(rear,face,skin)
        pad=rail(rear)
        elbow(rear)
        hardware(rear,face,rows,pad)
        light(rear,face,skin)
    door.sail(hx,Y)
    buttons(rear)
    release(rear,hx,face)
