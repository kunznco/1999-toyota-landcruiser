"""US 2006 tire pressure system. Location refs RM0010U
8KY, BJ9, BJB + OM60B63U pp. 2, 3 and 154. Dimensions estimated.
Valve is shown at the bottom window for repeatable inspection.
"""
import math
import numpy as np
from lc_lib import part, box, lathe_x, tube, pipe, loft, bolt, fillet
from lc_mat import mat, BLACK, RUBBER, SATIN, STEEL, DARK
import lc_controls as ctl
G='Cabin'
POT=mat('TPWS transmitter',(68,71,71),0,.68)
SEAL=mat('TPWS valve seal',(37,37,36),0,.82)
WHITE=mat('PBT shell',(204,201,182),.02,.55)

def cabin():
    # Selector, clips and its connector live in lc_glove.fixed_panel.
    with part('Tire pressure monitor ECU','Instrument panel','estimated',60,'2 bolts','',(1,0,0),'Glove compartment door'):
        import lc_cabin_wiring
        lc_cabin_wiring.tpms()
    with part('Tire pressure antenna','Front door','estimated',40,'inside mirror housing','',(1,0,0),'Outer rear view mirror'):
        # Both antennas move with their respective front doors.
        box('moulding',(903,917,1369),(919,1018,1387),POT,G,3,True)
        for y in (922,1005):
            box('clip',(899,y,1368),(919,y+6,1390),BLACK,G,1,True)
        box('cable socket',(903,905,1373),(917,922,1383),WHITE,G,1.4,True)
        lc_cabin_wiring.antenna_wire()

def valve(name,c,axis):
    # Local axial dimension is measured from a lug-hole datum on the
    # wheel. A pitched stem comes through the rim above the sensor box.
    u=np.array([1.,0.,0.])
    v=np.array(axis,float)
    r=np.cross(v,u)
    c=np.array(c)
    G='Wheels'
    def pt(a,y,d):return c+a*u+y*v+d*r
    import lc_rim as rim
    tip=pt(0,rim.Y,rim.D)
    stem=v*rim.A-r*rim.B
    with part(name+' tire pressure valve and transmitter','Wheels','estimated',25,'nut','4.0',
              tuple(-stem),'Spare tire' if name=='Spare' else name+' wheel and tire'):
        def turn(m,g,segments=18):
            t=(v*rim.B+r*rim.A)
            loft('valve',[[tip+h*stem+rad*(u*math.sin(a)+t*math.cos(a))
                for a in np.linspace(0,math.tau,segments,endpoint=False)] for rad,h in g],m,G,sharp=25,mirror=name!='Spare')
        turn(SATIN,[(.1,-27),(4.1,-27),(4.1,30),(.1,30)])
        turn(SEAL,[(3.8,-12),(8.8,-10),(9,-6),(5.3,-5.6),(5.3,3.8),(4.1,4)])
        turn(STEEL,[(4,4.5),(9,4.5),(9,6.5),(4,6.5)])
        turn(SATIN,[(4,6.5),(7,6.5),(7,15),(4,15)],6)
        turn(SATIN,[(3.9,24),(5.4,24),(5.4,33),(4.3,35),(.1,35)])
        for h in (24.7,27.6,31.5):turn(STEEL,[(5.2,h),(5.65,h+.2),(5.65,h+.9),(5.2,h+1)])
        def shell(n,m,a,b,f):
            loft(n,[[pt(x,y-h,d-x*x/485)
               for x,h in fillet(np.array([(-a,-b),(a,-b),(a,b),(-a,b)]),3,3)]
               for d,y in f],m,G,sharp=38,mirror=name!='Spare')
        from lc_year import DW      # the parts follow the rim of the model year
        shell('transmitter',POT,31,14,[(208.4-DW,-76),(211-DW,-75),(224-DW,-73),(226-DW,-73)])
        shell('cover',BLACK,29,12,[(225-DW,-73),(227-DW,-73)])
        for sign in (-1,1):
            loft('molded pad',[[pt(x+sign*16,-74-y,d-(x+sign*16)**2/485)
              for x,y in fillet(np.array([(-10,-7),(10,-7),(10,7),(-10,7)]),3,3)]
              for d in (226.8-DW,228.3-DW)],POT,G,sharp=30,mirror=name!='Spare')
        turn(DARK,[(4,-25),(6,-25),(7,-19),(7,-17),(4,-16)],12)
        tube('vent',[pt(0,-77,226),pt(0,-77,230)],3,STEEL,G,10,name!='Spare')
        tube('vent hole',[pt(0,-77,229),pt(0,-77,230.2)],1.6,BLACK,G,10,name!='Spare')

    from lc_year import Y99
    if Y99 and name!='Spare':      # 1999: a plain rubber valve in the rim. It belongs to the wheel, and the 2006 valve and transmitter stay out of the 1999 truck
        t=(v*rim.B+r*rim.A)
        loft(name+' rim valve',[[tip+h*stem+rad*(u*math.sin(a)+t*math.cos(a))
            for a in np.linspace(0,math.tau,16,endpoint=False)] for rad,h in
            [(.1,-9),(9.6,-9),(9.6,-6),(6.2,-4.4),(5.7,2.6),(7.6,3.6),(7.6,5.6),(5.2,8.6),(4.3,23),(3.7,25),(3.7,34),(.1,34)]],
            SEAL,G,sharp=25,mirror=True)

def wheels(wz):
    valve('Front',(0,810+98.5,wz),(0,1,0))
    valve('Rear',(2850,807.5+98.5,wz),(0,1,0))
    valve('Spare',(3444,0,391+98.5),(0,0,1))
