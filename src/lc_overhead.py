"""US 2006 trim. RM0010U CM3 headlining and 8PS rear cooler.
Positions follow the roof skin and the reference truck on the model sheet.
"""
import numpy as np
import lc_navroof as nr
from lc_lib import loft, tube, pipe, box, lathe, lathe_x, lathe_v, bolt, part
from lc_mat import BLACK,DARK,DASH,REFL,WHITEL,SATIN,RUBBER
from lc_controls import INK, PRINT, label, TRIM, HOOD
from lc_year import Y99
G='Cabin'

def hvac(pill,cloth):
    import lc_rear_duct
    lc_rear_duct.beam(pill,cloth)

def forward(zr,pill,cloth):
    import lc_roofliner
    lc_roofliner.visors(pill,cloth)
    nr.overhead(zr,pill)
    nr.drive(zr)
    nr.quarter()
    with part('Inner rear view mirror','Roof trim','estimated',30,'1 screw','',(0,0,-1)):
        h=zr(1190,0)
        tube('stay',[(1140,0,h-4),(1152,0,h-68)],8,BLACK,G,12)
        if Y99:
            # 1999: a plain mirror with a lever at its lower edge for day and night (OM60850U, printed page 79). It has no automatic function and no compass,
            # so the model draws no wire to it. The round ends and the sizes are estimates from the drawing and from photos of a 1998 truck.
            box('shell',(1142,-128,h-137),(1174,128,h-67),pill,G,15)
            box('glass seal',(1171,-123,h-132),(1176,123,h-72),DARK,G,2.4)
            box('mirror',(1174,-119,h-128),(1177,119,h-76),REFL,G,1.3)
            box('day and night lever',(1158,-9,h-143),(1168,9,h-134),BLACK,G,2)
        else:
            nr.socket('I22')
            pipe('loom',[(1180,31,1740),(1169,31,1732),(1158,30,1719),(1146,25,h-26),(1155,36,h-58),(1160,21,h-76)],2.6,BLACK,G,9)
            box('shell',(1142,-130,h-143),(1174,130,h-63),pill,G,12)
            box('glass seal',(1171,-124,h-135),(1176,124,h-67),DARK,G,2.4)
            box('mirror',(1174,-120,h-131),(1177,120,h-70),REFL,G,1.3)
            box('power',(1174,-27,h-142),(1179,27,h-133),PRINT,G,1.5)
            for y in (-17,17):box('pad',(1179,y-7,h-140),(1181,y+7,h-134),TRIM,G,.8)

def edges(zr,pill,cloth):
    import lc_roofliner
    lc_roofliner.rear_header(pill)
