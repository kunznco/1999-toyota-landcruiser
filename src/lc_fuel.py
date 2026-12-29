"""2006 US fuel delivery and evaporative emissions, built in 2005.

RM0010U fuel and emissions, Toyota NCF275U pp. 75 to 86 and EM0011U
engine control. See lc_filter, lc_evap, lc_filler, lc_pump and lc_rails.
Coordinates use the installed tank height. The hand-fitted bends in
lc_fuel_lines.json drive both the meshes and the viewer paths.
"""
import json, os
import numpy as np
from lc_lib import part, box, bolt, pipe, tube
from lc_mat import STEEL
from lc_engine import HOSE, BOLT
from lc_frame import turn
import lc_elec as EL
import lc_rails as rails
import lc_return as ret
import lc_evap as evap
import lc_filter as filters
import lc_filler as filler
G='Fuel'
HERE=os.path.dirname(os.path.abspath(__file__))
P_=lambda *a:np.array(a,float)
N_=lambda v:np.array(v,float)/np.linalg.norm(v)
PU = P_(2230,300,549)                             # centre of the pump opening, on top of the tank (final height)
FI = P_(470,690,938)                              # fuel filter, on the left wheel well
RES = P_(364,725,975)                             # fuel pump resistor, behind the battery
REG,DMP,U1,U2=rails.REG,rails.DMP,rails.U1,rails.U2
CAN = P_(3318,96,712)                             # vapor canister, above the spare tire, across the truck; its ports point to the right side
CPM, RFV, CFI = CAN+[-46,-152,2], CAN+[58,-146,2], P_(3318,-250,714)  # canister pump module, refueling valve, canister filter
CPMC = evap.CPMC                             # connector of the pump module
SVP = P_(17,437,1014)                             # early purge tee beside the LH cover
VSV = EL.VSV; PMC = PU+[-34,46,26]                # connector of the pump
LINES = {'Fuel main tube': (4, [PU+[12,-22,22], PU+[-40,-22,34], P_(1480,470,570), P_(1000,470,600), P_(700,520,640), FI+[123,0,-60], FI+[110,0,-4], filters.IN]),
         'Fuel main hose': (6, [filters.OUT, filters.OUT+[0,0,16], P_(395,685,993), P_(270,330,1050), DMP+[42,21,2]]),
         'Fuel return hose': (5.2, rails.HOSE),
         'Fuel return tube': (4, [P_(262,250,1052), P_(330,420,1000), P_(716,550,595), P_(905,511,554), P_(1036,462,575), P_(1480,453,567), PU+[-52,8,34], PU+[-2,8,22]]),
         'EVAP line, tank to canister': (6, [P_(2392,250,574), P_(2460,250,660), P_(2800,250,712), P_(3150,-60,722), RFV+[-20,-44,4], RFV+[0,-44,4], RFV+[0,-22,4]]),
         'EVAP line, canister to purge valve': (5, [CAN+[0,-118,16], CAN+[0,-150,20], CAN+[-120,-150,22], P_(2800,220,712), P_(2460,220,660), P_(1480,438,568), P_(1036,447,576), P_(904,496,555), P_(722,521,592), P_(344,462,971), P_(103,445,975), P_(33,449,998), SVP, P_(1,425,1030), P_(-27,394,1051), P_(-51,350,1059), P_(-66,243,1074), P_(-81,186,1069), P_(-118,179,1066), P_(-139,164,1075)]),
         'EVAP hose, purge valve to manifold': (5, [P_(-163,140,1075), P_(-180,155,1098), P_(-226,64,1140), P_(-232,52,1123)]),
         'EVAP vent hose, pump module to filter': (6, [CPM+[0,-34,4], CPM+[0,-60,4], CFI+[14,58,0], CFI+[14,36,0]]),
         'EVAP fresh air line': (7, [CFI+[-14,36,0], CFI+[-14,60,2], P_(3166,-143,728), P_(3104,308,693), P_(3212,650,737), P_(3233,791,875), P_(3246,845,1006)])}
LINES = {k: (r, [[round(float(x), 1) for x in p] for p in q]) for k, (r, q) in LINES.items()}
FILL = filler.FILL
def route(n): f = HERE+'/lc_fuel_lines.json'; r = json.load(open(f)).get(n) if os.path.exists(f) else None; return r or LINES[n][1]
def tank_top():
    import lc_pump
    lc_pump.make(PU)
def bay():
    filters.can(FI)
    filters.resistor()
    with part('Fuel pressure regulator', G, 'estimated', 50, '2 bolts, new O-ring', '7.5', (0, 0, 1), 'V-bank cover'):
        # Diaphragm is horizontal on the right rail, RM0000018RD000X.
        turn('can',REG+[0,0,19],(1,0,0),[(-18,.1),(-18,12),(-17,14),(-14,14),
             (-13,16.5),(-10,16.5),(-9,15),(9,15),(12,14),(16,10),(16,.1)],STEEL,30)
        rails.regulator_spigot()
        turn('vacuum nipple',REG+[0,0,19],(-1,0,0),[(16,1.8),(16,3),(31,3),
                (32,3.5),(34,3.5),(34,1.8)],STEEL,12)
        box('ear',tuple(REG+[-24,-11,-3]),tuple(REG+[24,6,1]),STEEL,G,1)
        for h in (-21,21):bolt(tuple(REG+[h,-4,1]),6,'z',1,G,BOLT)
        ret.regulator(rails.HOSE[0])
    with part('Fuel pressure pulsation damper', G, 'estimated', 50, 'threads in, 2 new gaskets', '39 (33 with the special tool)', (0, 0, 1), 'V-bank cover'):
        rails.feed_eye()
    rails.crossover()
    rails.return_pipe()
def vapor():
    evap.rear(CAN,CPM,RFV,CFI)
    evap.service(np.array(route('EVAP line, canister to purge valve'),float),SVP)
    evap.clips()
    filler.build()
def lines():
    for n, (r, _) in LINES.items():
        h='hose' in n
        q=np.asarray(route(n),float)
        if n==ret.LINE:
            import lc_pump
            # The same split is used for the in-viewer flow traces.
            hose,hard=ret.split_return(q)
            ret.hose(hose)
            with part(n,G,'estimated',80,'line connections','',(0,0,1)):
                ret.hard_line(hard,r)
                lc_pump.tube_end(hard[-1])
            continue
        with part(n,G,'estimated',80,'clips' if h else 'line connections','',(0,0,1)):
            if n=='Fuel return hose':
                ret.short_hose(q)
                continue
            if n.startswith('EVAP'):
                evap.line(n,q,r)
                continue
            # The first 16 mm of the outlet hose are the hollow Type B
            # fitting, leaving its retaining windows and guide visible.
            p=q[1:] if n=='Fuel main hose' else q
            # The quick connector elbow spans the end of the tube.
            # Stop at the elbow so the bore stays clear for the nipple.
            if n=='Fuel main tube':p=p[1:]
            pipe('line',p,r,HOSE if h else STEEL,G,12,step=8)
            for a,b in ((q[0],q[1]),(q[-1],q[-2])):
                d=N_(b-a)
                if n=='Fuel main tube' and a[0]>2100:
                    import lc_pump
                    lc_pump.tube_end(a)
                elif n=='Fuel main tube':
                    filters.flare(a)
                elif n=='Fuel main hose' and a[0]<240:
                    turn('swaged end',a,d,[(0,4.9),(0,7.6),(12,7.6),(14,6.7),
                         (14,5.9)],STEEL,16)
                elif n=='Fuel main hose':
                    filters.socket(a)
SECTIONS=[tank_top,bay,vapor,lines]
