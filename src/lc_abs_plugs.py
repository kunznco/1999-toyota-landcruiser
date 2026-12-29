"""Hydraulic booster plugs and exposed wire ends, U.S. UZJ100.

EM0011U ABS 1 to 3 and the four connector face drawings define the
terminals. RM0010U B114963E11, B114963E12 and B114963E10 show the
actuator face and positions. A40 clips to the reservoir bracket.
Pitch, installed angle, bend radii and terminal lengths are estimates.
"""
import numpy as np
from lc_connectors import CAV,frame,LOCK,INS,SEAL,SOCKET,SHELL
from lc_engine_plugs import lead
from lc_frame import turn,rrect
from lc_lib import box,loft,tube
from lc_mat import BLACK,BRASS,STEEL
from lc_plenum import drill

G='Brakes'
# Datum at the molded cable exit. The lower 5-way sits forward of
# the taller 8-way. Toyota illustrates their mirrored actuator faces.
LOCATION={'A37':(418,462,974),'A38':(446,462,1010),
          'A39':(491,482,1006),'A40':(377,373,1058)}
SIZE={'A37':(26,23,23,6.1),'A38':(28,27,23,6.2),
      'A39':(44,21,23,4.9),'A40':(19,15,22,6.27)}
# Colors in EWD terminal-number order. A39 pins 9,10 carry SFRR
# and SFRH per ABS 1 despite the repeated pin 1 in the C0226 table.
COLORS={'A37':('W-B','R','O','L-B','W-B'),
        'A38':('R-Y','W-B','L-R','W','L','W-B','B-R','GR'),
        'A39':('B-O','W','R-G','R-W','G-W','G-Y','B-Y','Y','B-W','LG','B','G'),
        'A40':('W-B','Y-G')}
# BA → BF is the A37 pigtail. Keep the overlay on each wire exit.
OPEN={'BF':10.25,'A38':9,'A39':11.5,'A40':9.6}

def layout(code):
    f=frame(LOCATION[code],(0,0,-1),(-1,0,0)) if code=='A40' else \
      frame(LOCATION[code],(-1,0,0),(0,0,1))
    return f,*SIZE[code]

def terminals(code):
    # Local positive u faces forward. The low-fluid switch is upright
    # on its clip and has two positions running vertically.
    xy=np.array(CAV[code][0][2],float)
    scale={'A37':(14,7.6),'A38':(15.4,14.2),'A39':(33.1,6.87),'A40':(5.8,0)}[code]
    uv=xy[:,1:];span=np.ptp(uv,axis=0)
    uv=(uv-uv.min(0)-span/2)*scale/np.maximum(1,span)
    for (n,_,_),(x,y) in zip(xy,uv):
        pin=int(n)
        heavy=(code=='A37' and pin in (1,2,4)) or (code=='A38' and pin in (3,6))
        yield x,-y,3.84 if heavy else 1.79,COLORS[code][pin-1]

def pad(f,name,a,b,col,r=0):
    u,v=f(*a),f(*b)
    return box(name,np.minimum(u,v),np.maximum(u,v),col,G,r,seg=2)

def housing(code,name,profile,col,hollow=False):
    f,w,h,l,r=layout(code)
    layers=[]
    for t,b in profile:
        edge=rrect(-w/2+b,w/2-b,-h/2+b,h/2-b,max(.48,r-b),4)
        layers.append([f(x,y,t-l) for x,y in edge])
    return loft(name,layers+layers[:1]*hollow,col,G,caps=not hollow)

def socket(code):
    """Male tabs are recessed inside a keyed shroud on the unit."""
    f,w,h,l,r=layout(code)
    shell=SHELL if code=='A40' else BLACK
    housing(code,'base '+code,[(-19,1.1),(-17.7,0),(-13.45,0)],shell)
    housing(code,'cavity floor',[(-13.6,1.72),(-12.74,1.72)],INS)
    housing(code,'shroud '+code,[(-13.51,0),(4.35,0),(4.77,.29),(4.77,1.31),
                 (4.37,1.68),(-13.51,1.68)],shell,True)
    for x,y,b,_ in terminals(code):
        pad(f,'terminal shoulder',(x-b/2-.52,y-1.15,-l-12.8),
            (x+b/2+.52,y+1.15,-l-11.83),INS,.24)
        # Separate tapered blade, exposed only on an unplugged actuator.
        loft('terminal blade',[[f(x+a*dx,y+c*dy,t-l)
            for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))]
            for t,dx,dy in ((-12,b/2,.39),(-3.61,b/2,.39),(-2.99,b*.43,.22))],BRASS,G)
    # Two mating rails and a locking ramp. Leave a gap for the tongue.
    for x in (-.25*w,.25*w):
        pad(f,'index ridge',(x-.8,-h/2-1.08,-l-12),(x+.8,-h/2+.27,-l+4.14),shell,.24)
    loft('locking ramp',[[f(x,h/2+j,t-l)for j,t in
         ((-.2,-4.25),(1.71,-4.25),(1.71,-3.3),(.34,.3),(-.2,.3))]
         for x in (-2.85,2.85)],shell,G)
    if code=='A40':
        # Both conductors on the detachable switch side are black.
        for x,y,_,__ in terminals(code):
            o=f(x,y,0)
            turn('switch sleeve',o,(0,1,0),[(-l-21.2,1.77),(-l-21.2,2.68),
                 (-l-18.68,2.68),(-l-18.68,1.77)],SHELL,16)
            tube('level lead',[f(x*.18,y,-l-22.5),f(x,y,-l-21),f(x,y,-l-18.96)],
                1.24,BLACK,G,10)

def plug(code):
    f,w,h,l,r=layout(code)
    col=SOCKET if code=='A40' else LOCK
    core=housing(code,'nose '+code,[(-10.81,2.88),(-10.31,2.38),
                    (5.69,2.38),(6.03,2.72)],SOCKET)
    # The open passages are cut only in the cable-side insert.
    for x,y,b,color in terminals(code):
        drill(pad(f,'passage',(x-b/2-.64,y-1.23,-l-11.89),
            (x+b/2+.64,y+1.23,-l-.34),STEEL),core)
        for s in (-1,1):
            pad(f,'spring contact',(x-b/2-.23,y+.73*s,-l-9.26),
                (x+b/2+.23,y+1.07*s,-l-.31),BRASS)
        pad(f,'contact bed',(x-b/2-.42,y-1.17,-l-2.45),
            (x+b/2+.42,y+1.17,-l-.31),INS)
        # Distinct colors and tracers remain visible between the cable
        # seals and the end of the corrugated or bound harness sheath.
        large=b>3
        rd=1.23 if large else .88
        pathlen=OPEN['BF' if code=='A37' else code]
        turn('lead seal',f(x,y,0),(0,1,0),[(-.25,2.32 if large else 2.02),
            (1.77,2.26 if large else 1.96),(2.24,rd+.56)],SEAL,13)
        squeeze={'A37':.33,'A38':.28,'A39':.257,'A40':.54}[code]
        lead('wire '+code,[f(x*k,y*k,t)for t,k in
            ((2.08,1),(3.79,.94),(.73*pathlen,.55+.36*squeeze),
             (pathlen-.23,squeeze),(pathlen+1,squeeze*.88))],
            color,(-1,0,0)if code=='A40'else (0,0,1),r=rd)
    housing(code,'insert seal',[(-.84,2.41),(-.18,1.99),(2,1.99),
            (2.19,2.17),(3.08,2.17),(3.37,1.99),(4.4,1.99),(4.7,2.41)],SEAL,True)
    housing(code,'loom shell '+code,[(5.21,.5),(5.94,-.42),(8.4,-.42),
            (9.02,.35),(l-2.2,.35),(l-1.52,1.17),(l,1.17)],col)
    for side in (-1,1):
        # Slots behind the latch, molded side keys and finger guards.
        pad(f,'side fin',(side*(w/2-.55),-2.7,-l+5.72),
            (side*(w/2+1.47),2.46,-l+12.8),col,.45)
        pad(f,'tongue rail',(side*3.06,h/2+2.1,-l-4.9),
            (side*4.31,h/2+3.49,-l+10.13),col,.28)
        pad(f,'wing',(side*5.13,h/2-.73,-l+6),
            (side*6.34,h/2+4.32,-3.76),col,.31)
    pad(f,'lock heel',(-3.87,h/2+2.12,-l-5.08),(3.87,h/2+3.7,-l-2.7),col,.23)
    pad(f,'hinge',(-4.14,h/2-.58,-l+6.6),(4.14,h/2+2.74,-l+8.47),col,.21)
    pad(f,'thumb',(-4.37,h/2+2.06,-l+8.4),(4.37,h/2+4.27,-2.55),col,.53)
    for z in (-9.3,-7.2,-5.1):
        pad(f,'grip',(-3.93,h/2+4.21,z-.39),(3.93,h/2+4.7,z+.39),col,.19)
