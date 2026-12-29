"""60/40 second row. RM0010U A8N/A8S, A8O/A8T, 18Y5, OM60B63U pp. 41 to 43.
Each section has two covered pivot feet and four body bolts. The
movable hook caps are stored on the seat. Leave the striker surrounds
on the floor when the base is swung up. Pivots, hook pitch and bracket
profiles are estimates. See the matching inspection poses in third.txt.
"""
import numpy as np
from lc_lib import box,tube,pipe,loft,lathe,lathe_v,part,bolt,prism,cut
from lc_mat import STEEL,SATIN,BLACK,DASH,RUBBER,DARK
from lc_cargo import TRIM,RECESS,WEB

G='Cabin'
L='Rear No.1 seat'
PIVOT=(2132,761)
STRIKE=2420
# Driver and passenger sections. Locations are inside the edge rails.
ROW=[('L',-92,646,(-44,594),(-44,519)),('R',-646,-98,(-594,-148),(-148,))]
def plate(name,x,y,dx,dy,lo,hi,m,r=1):
    return box(name,(x-dx/2,y-dy/2,lo),(x+dx/2,y+dy/2,hi),m,G,r)
def seatname(label,sd,vec=(0,0,1),first=''):
    return part(L+' '+label+' '+sd,L,'estimated',40,out=vec,move=first)
def pin(x,y,z,ro=11,length=45):
    a=length/2
    lathe('shaft',[(.1,-a),(ro,-a),(ro,-a+2),(ro*.68,-a+2),
        (ro*.68,a-2),(ro,a-2),(ro,a),(.1,a)],SATIN,(x,y,z),G,20)
def feet(side,ys,floor):
    u,v=PIVOT
    with seatname('hinge',side,(0,0,1),L+' leg cover '+side):
        for y in ys:
            # Stamped foot follows the change of level in the carpet.
            for k in (-1,1):
                x=2142+35*k
                z=floor(x,y)
                plate('boss',x,y,36,41,z-7,z+7,BLACK,3)
                plate('washer',x,y,26,26,z+6,z+8,SATIN,4)
                bolt((x,y,z+8),10,'z',1,G,STEEL)
            q=[(x,floor(x,y)+2) for x in (2090,2108,2132,2151,2177,2193)]
            for k in (-1,1):
                yp=y+13*k
                prof=q+[(2193,q[-1][1]+9),(2180,707),(2152,743),
                        (2144,765),(2139,772),(2126,773),(2118,764),
                        (2115,701),(2090,q[0][1]+14)]
                prism('riser',prof,yp-2.5,yp+2.5,DARK,G,1)
            loft('anchor plate',[[(x,y+j,z+d) for j,d in
                  ((-20,-1),(20,-1),(20,4),(-20,4))] for x,z in q],STEEL,G)
            pin(u,y,v,12,43)
            for k in (-1,1):
                lathe('bush',[(6.6,-2.4),(13,-2.4),(13,2.4),(6.6,2.4)],BLACK,
                     (u,y+k*9,v),G,20)
    with seatname('leg cover',side,(-.75,0,.6)):
        for y in ys:
            sections=[]
            for x,r,h in ((2082,20,28),(2091,24,33),(2117,25,34),(2143,25,31),
                          (2164,25,29),(2184,24,28),(2199,20,14)):
                z=floor(x,y)
                # Inverted U. The top has a raised spine behind the trim clips.
                yz=[(-r,1),(-r,h-7),(4-r,h-1),(r-4,h-1),(r,h-7),(r,1),
                    (r-3,1),(r-3,h-8),(r-5,h-4),(5-r,h-4),(3-r,h-8),(3-r,1)]
                sections.append([(x,y+j,z+b) for j,b in yz])
            shell=loft('foot shell',sections,TRIM,G)
            # Clearance for the two pressed ears through the top of the cap.
            from lc_lib import TOOLS
            for k in (-1,1):
                y0=y+k*13
                tool=box('ear slot',(2096,y0-3.4,592),(2183,y0+3.4,762),BLACK,G)
                tool.hide_render=True
                del tool['pid']
                TOOLS.append(tool)
                mod=shell.modifiers.new('leg relief','BOOLEAN')
                mod.operation='DIFFERENCE'
                mod.solver='EXACT'
                mod.object=tool
            z=floor(2087,y)
            plate('nose',2085,y,6,41,z+2,z+28,TRIM,2)
            plate('clip slot',2081,y,2,16,z+4,z+9,RECESS,1)
    with seatname('cushion',side):
        for y in ys:
            # Ears attached to the cushion frame pivot around the fixed pin.
            prism('pivot ear',[(2119,757),(2125,751),(2136,750),(2144,758),
                (2172,781),(2197,782),(2197,795),(2121,795)],y-6,y+6,DARK,G,2)
            plate('attachment',2153,y,88,30,780,785,BLACK,2)
            for x in (2130,2181):bolt((x,y,780),8,'z',-1,G,STEEL)
def strikers():
    with part(L+' floor striker','Floor','estimated',40,out=(0,0,1),move=L+' lock cover'):
        for _,_,_,_,ys in ROW:
            for y in ys:
                plate('reinforcement',STRIKE,y,86,53,687,692,STEEL,3)
                plate('cup',STRIKE,y,70,41,691,693,BLACK,3)
                pipe('floor loop',[(2402,y,692),(2402,y,710),(2407,y,715),
                     (2433,y,715),(2438,y,710),(2438,y,692)],4.8,STEEL,G,14,step=4)
                for x in (2387,2453):bolt((x,y,692),7,'z',1,G,SATIN)
    # One outer surround and the shared two-opening center surround.
    for side,yy in (('L',[519]),('R',[-44,-148])):
        with seatname('lock cover',side,(0,0,1),L+' lock '+side):
            for y in yy:
                for s in (-1,1):
                    plate('trim',STRIKE,y+s*33,99,18,690.4,698,TRIM,3)
                    plate('end',STRIKE+44*s,y,12,59,690.4,698,TRIM,3)
                plate('reveal',STRIKE,y+22,68,3,692,695,RECESS,1)
            if side=='R':plate('center web',STRIKE,-96,99,19.6,690.4,697.8,TRIM,3)
def locks(side,ys):
    mid=sum(ys)/len(ys)
    with seatname('lock',side):
        for y in ys:
            plate('latch housing',STRIKE,y,47,31,722,783,RECESS,5)
            for k in (-1,1):
                yp=y+10*k
                prism('fork',[(2398,733),(2401,712),(2408,706),(2414,706),
                       (2415,717),(2421,722),(2427,717),(2427,705),(2434,706),
                       (2440,714),(2442,777),(2405,777)],yp-2,yp+2,STEEL,G,1)
            pin(2419,y,736,8,35)
            plate('pad',2420,y,68,40,774,779,DARK,2)
            plate('release clevis',2445,y,7,17,743,761,BLACK,2)
        if len(ys)==2:tube('cross shaft',[(2428,ys[0],764),(2428,ys[1],764)],4,DARK,G,12)
        pipe('release cable',[(2427,mid,764),(2452,mid,761),(2506,mid,763),
             (2559,mid,783),(2570,mid,812)],3.5,BLACK,G,10,step=6)
        plate('release trim',2567,mid,9,94,785,835,TRIM,4)
        plate('slot',2572,mid,4,76,794,825,RECESS,2)
        pipe('handle',[(2572,mid-28,812),(2585,mid-22,804),(2585,mid+22,804),
             (2572,mid+28,812)],4.5,TRIM,G,10,step=4)
def stored(side,ys):
    # Three caps are clipped in the under-trays. Transfer them individually
    # in the inspection pose. The rear stay and loop remain with the base.
    for i,(y,yh) in enumerate(zip(ys,((-44,519) if side=='L' else (-148,)))):
        x=2291
        with seatname('hook cover '+('outer' if abs(yh)>300 else 'inner'),side,(0,0,-1)):
            plate('lid',x,y,84,56,762,768,TRIM,2)
            for k in (-1,1):
                plate('cap end',x+39*k,y,5,53,767,793,TRIM,1.6)
                plate('cap edge',x,y+k*25,75,5,767,793,TRIM,1)
            plate('thumb catch',x-35,y,8,19,760,764,RECESS,1)
            plate('flat',x,y,67,44,761,763,DASH,.8)
    with seatname('cushion',side):
        for y in ys:
            plate('stowage recess',2291,y,99,68,790,797,RECESS,3)
            for k in (-1,1):
                plate('spring finger',2291+44*k,y,5,30,769,796,BLACK,1.7)
        y=381 if side=='L' else -381
        plate('band pocket',2492,y,53,58,761,781,RECESS,3)
        plate('band slot',2492,y,21,39,760,763,BLACK,1)
        # Soft strap pulled out of the pocket by its short tab.
        tube('loop',[(x,y,z) for x,z in ((2490,762),(2490,752),(2476,746),
             (2461,746),(2456,751),(2458,756),(2480,758),(2499,761))],2.3,
             WEB,G,8,squash=(5.4,.7),up=(0,0,1),transport=True)
TETHER='Child restraint tether bracket'
# The 2006 US owner’s manual, pp. 94 to 97, identifies three top tether
# locations and only two lower pairs. All positions are approximate.
# No.1 is the second row. Both lower pairs are on the wider left section.
CRS=[(2726,387),(2773,44),(2726,-387)]
PAIRS=[(-42,238),(303,583)]

def tether_holes():
    for x,y in CRS:
        cut(tube('floor piercing',[(x,y,749),(x,y,781)],6.8,BLACK,G,16))

def tether_floor():
    # RM000001904001X. Keep each top strap eye separate from the luggage
    # hooks. Its foot and spacer bear on the floor, not on the trim.
    from lc_controls import PRINT
    with part(TETHER,'Seat belt','estimated',80,out=(0,0,1),move=TETHER+' cover'):
        for x,y in CRS:
            lathe_v('collar',(x,y,761),[(5.6,.1),(6.5,.1),(6.5,14.2),(12,14.2),(12,17.7),(5.6,17.7),(5.6,.1)],STEEL,G,28)
            lathe_v('base',(x,y,778.8),[(5.55,0),(15,0),(15,4.2),(5.55,4.2),(5.55,0)],DARK,G,24)
            bolt((x,y,783.1),10,'z',1,G,STEEL)
            tube('shank',[(x,y,750),(x,y,784)],5,STEEL,G,16)
            # Rectangular forged eye faces the back of the second row.
            p=[(x-5,y-11,781),(x-14,y-15,782),(x-24,y-15,788),(x-25,y-9,789),
               (x-25,y+9,789),(x-24,y+15,788),(x-14,y+15,782),(x-5,y+11,781)]
            pipe('anchor',p,3.1,STEEL,G,14,step=1.9)
    with part(TETHER+' cover','Seat belt','estimated',80,out=(0,0,1)):
        for u,y in CRS:
            x=u-6
            plate('cap',x,y,55,52,794,798,BLACK,1.8)
            for s in (-1,1):
                plate('cheek',x,y+24*s,51,2,776,796,BLACK,.85)
                plate('end',x+26*s,y,2,47,776,796,BLACK,.85)
            plate('thumb',x+29,y,5,18,792,796,BLACK,1.5)
            # Tether pictogram, child and anchorage behind the seat.
            def icon(p):
                tube('tether marking',[(x-b,y-a,798.25) for a,b in p],.73,PRINT,G,7)
            icon([(-10,-7),(-3,-7),(-1,6),(5,-4),(10,-4)])
            icon([(0,4),(8,6),(9,2)])
            icon([(-4,6),(-7,0),(-3,-3)])
            lathe_v('head',(x-6,y+7,798.15),[(.1,0),(1.85,0),(1.85,.5),(.1,.5)],PRINT,G,12)

def lower_anchors():
    # The folding gap cover conceals two pairs of lower anchor bars.
    # Use the 280 mm nominal CRF spacing for this orientation diagram.
    # This is not a manufacturing or retrofit template.
    from lc_mat import LEATHER
    from lc_controls import PRINT
    with seatname('lower anchors','L'):
        for yy in PAIRS:
            tube('reinforcement',[(2544,yy[0]-20,919),(2544,yy[1]+20,919)],7.5,STEEL,G,16)
            for y in yy:
                pts=[(2544,y-18,919),(2528,y-18,935),(2490,y-18,950),(2480,y-12.5,952),
                     (2480,y+12.5,952),(2490,y+18,950),(2528,y+18,935),(2544,y+18,919)]
                pipe('lower bar',pts,3,STEEL,G,12,step=3.7)
    with seatname('lower anchor cover','L',(-1,0,-.2)):
        # Leave room for the center belt exit instead of running a
        # continuous pad through the webbing.
        for y0,y1 in ((-42,91),(199,238),PAIRS[1]):
            def flap(y):
                return [(x,y,z) for x,z in ((2426,975),(2462,977),(2467,982),(2471,986),
                         (2476,985),(2473,981),(2467,970),(2427,969))]
            loft('flap',[flap(y0-23),flap(y1+23)],LEATHER,G)
            tube('stitch',[(2426.2,y0-20,973),(2426.2,y1+20,973)],.7,TRIM,G,7)
def markers(shell,y0,w,start,h):
    # OM60B63U p. 96. Round lower-anchor symbols lie on the upholstery,
    # directly above each loop. Solve for (u,v) on the curved cover.
    from lc_controls import PRINT
    def patch(y,z,d):
        u,v=(y-y0)/w,(z-start)/h
        for _ in range(4):
            q=shell(u,v)
            u=u+(y-q[...,1])/w
            v=v+(z-q[...,2])/h
        return q-np.array([d,0,0])
    angle=np.linspace(0,np.pi*2,25,endpoint=False)
    for y in PAIRS[0]+PAIRS[1]:
        z=992
        loft('marker', [patch(y+r*np.cos(angle),z+r*np.sin(angle),d)
             for r,d in ((8.6,-1),(9.18,1),(8.84,1.6),(6,1.66),(3,1.7))],TRIM,G)
        for a in [[(-5,4),(-3,-3),(5,-3)], [(-2,1),(0,-1),(3,0)]]:
            tube('seat symbol',[patch(y+dy,z+dz,2) for dy,dz in a],.67,PRINT,G,8)
        tube('symbol',[patch(y-1,z+3,d) for d in (1.61,2.25)],1.54,PRINT,G,14)

def make(floor):
    lower_anchors()
    tether_floor()
    strikers()
    for side,a,b,ys,latches in ROW:
        feet(side,ys,floor)
        locks(side,latches)
        stored(side,[230,315] if side=='L' else [-338])
        with seatname('cushion',side):
            plate('undertray',2310,(a+b)/2,382,b-a-92,796,804,TRIM,4)
            for x in (2211,2254,2314,2359,2400):
                plate('rib',x,(a+b)/2,6,b-a-112,792,799,TRIM,2)
            for y in (a+57,b-57):
                plate('outer rail',2307,y,379,24,779,799,RECESS,4)
                for x in (2178,2440):bolt((x,y,779),8,'z',-1,G,SATIN)
