"""Physical harness model for a US 2006 Land Cruiser built during 2005.
EM0011U (local folder EM0010U), especially InpaneL-G, BodyL-G/P2/W1, SeatL-W, 2UZFEL-WG, and the
connector index, control identification and topology. Supplemental dimensions
and layout estimates use EWD602E. Routes, junction coordinates, profiles,
slack and attachment points are approximations, not installation templates.
N uses mm rearward, left and up. SEG describes the harness graph. Run
tools/sync_wires.py in Blender to reconcile routes and viewer overlays.
"""
import json, os
from lc_panels import *
from lc_lib import part, lathe_v, lathe_x, bolt, pipe
from lc_mat import BRASS, RESERV as WHITE
from lc_engine import HOSE
import lc_connectors as plugs
import lc_defrost as demist
import lc_cabin_wiring as cabin06
import lc_power_leads as leads
import lc_abs_leads as pickups
import lc_kick_looms as kick
import lc_dash_centers as taps
import lc_column_wire as column06
import lc_tail_leads as tail
import lc_floor_junctions as floor06
import lc_av as av
import lc_console_audio as caudio
import lc_navroof as nr
import lc_elec as EL, lc_cooling as CO, lc_vvti as VT
from lc_engine import CZ
import lc_ignition as ignition
import lc_bay_detail as bay_detail
import lc_inlet
import lc_lamps
import lc_hatch
import lc_stack as stack
from lc_ahc import at, FA, FD, RA, RD, ACC, VAL
A = 'Wiring'; G = 'Wiring'; HERE = os.path.dirname(os.path.abspath(__file__)); TAPE = BLACK
P_ = lambda *a: np.array(a, float)
mir = lambda p: (p[0], -p[1], p[2])
# ---- places (x rearward, y left, z up). The bundles start and end here
N = {'AE': (866,236,858), 'SE': (800,500,826), 'TE': (866,644,868), 'DJ': (936,336,1068), 'J5': (978,462,1078), 'KL': (846,694,800), 'JL': (812,704,778), 'MR': (894,280,884),
 'DC': (922,0,1160), 'DR': (932,-550,1119), 'J7': (950,-602,1126), 'JR': (812,-704,778), 'HS': (1156,30,847), 'CS': (1096,330,1016), 'CC': (936,280,1012), 'IG': (1010,300,1032), 'MT': (1001,426,1098), 'DL': (1001,294,837), 'SL': (780,267,998),
 'TRE': (852,494,951), 'GWE': (852,494,979), 'CJC': (760,-712,802), 'YR': (1730,0,719), 'I4': (866,504,1012), 'TM': (954,398,926), 'TL': (1000,446,1008), 'PW': (900,340,700),
 'GL': (590,644,956), 'GR': (590,-602,956), 'GLI': (640,644,956), 'GRI': (640,-602,956), 'EL': (400,704,1090), 'RB': (128,690,1000), 'EE': (300,716,1040), 'BA': (460,455,930), 'MP': (387,352,990), 'BF': (470,392,1010), 'SFL': pickups.NODES['SFL'], 'HFL': (254,484,578), 'FB': (-214,472,1044),
 'FL': (-560,660,1010), 'FR': (-560,-660,1010), 'ER': (250,-704,1060), 'PM': (440,-600,930), 'PS': (374,-506,932), 'TS': (430,-530,954), 'SFR': pickups.NODES['SFR'], 'HFR': (254,-484,578), 'CK': (150,-716,973),
 'SI': (1202,738,608.0), 'SO': (2098,738,615.6), 'BM': (3440,703,862), 'BMs': (3446,698,828), 'RT': (2960,560,712), 'HR': (2641,252,610), 'CPMC': (3208,-62,722), 'BD': (2420,566,620), 'BG': (2420,-566,620),
 'ARL': at(RA, RD, (-100,0,0)), 'AS': (1228,716,478), 'AFL': at(FA, FD, (-100,0,0)), 'CV': (1045,398,502),
 'SRX': (2968,524,664), 'SRY': (2968,-524,664), 'SRL': pickups.NODES['SRL'], 'SRR': pickups.NODES['SRR']}
# engine wire, alternator wire
N |= {'EU': (880,-395,1010), 'EGI': (640,-330,1124), 'EG': (590,-330,1124), 'HR0': (262,-90,1072), 'HL0': (262,150,1066), 'RR': (214,-222,CZ+366), 'LR': (214,222,CZ+366), 'RF': (-222,-196,CZ+368), 'LF': (-222,196,CZ+368), 'VC': (236,20,900),
 'ALT': (-276,-290,674), 'ALF': (-228,420,1032), 'ECT': tuple(P_(CO.JF+13,-63,CO.JZ+65)), 'STA': (190.7,73,856), 'AFM': bay_detail.MAF, 'THR': lc_inlet.T16, 'PED': (783,227,960), 'RES': (351,682,930), 'FPC': (2198,338,592), 'BC1': (2200,690,704), 'NSW': (637,-155,652), 'EB3': (480,-44,816), 'ED1': (-60,440,978), 'EE2': (-200,610,992)} | {k: tuple(v) for k, v in [*EL.CON.items(), *VT.CON.items()]}
N |= {'EO': tuple(EL.EO+[-20,0,60]), 'EN': tuple(EL.EN+[0,-10,50]), 'EA': (-460,-722,926)}      # ground points on the engine and on the right fender apron
N['ARR'], N['AFR'] = mir(N['ARL']), mir(N['AFL'])
# transmission, transfer case, shift lever
N |= {'E1P': (607,161,644), 'NTP': (508,159,638), 'SPP': (923,-159,642), 'VSS': (1218,-90,558), 'LKM': (1140,-240,645), 'LKI': (950,-218,647), 'SWL': (1147,-174,697), 'SWN': (1147,-133,685), 'TH1': (810,-66,767), 'TH2': (1018,-111,729), 'TH3': (1102,-189,698), 'DLR': (880,-640,1070), 'SLE': (1330,86,786), 'PSS': (1201,89,856), 'ACP': stack.C, 'DISP': stack.D, 'RADIO': stack.R}
# air conditioning: front units, engine bay, roof, right rear quarter, rear heater
N |= {'BLW': (884,-404,867), 'INS': (744,-634,1056), 'EVS': (932,-238,942), 'SOL': demist.lead_end(1), 'A31':demist.lead_end(-1), 'CMC': (-319,225,810), 'PSW': (-560,486,832), 'AMB': (-700,-330,626),
 'RSI': (1202,-738,608.0), 'RSO': (2098,-738,615.6), 'RQ': (3343,-722,797), 'RAM': (3564,-836,1038), 'RPT': (3548,-804,1010), 'RRL': (3596,-802,1014), 'RVL': (3462,-845,1034), 'RES2': (3490,-800,1078), 'RHU': (1560,470,664), 'RMX': (1626,352,716), 'RIN': (1470,268,703), 'RHB': (1420,330,622), 'RHT': (1565,442,662), 'RCS': (2325,425,1792), 'RRS': (2680,0,1796), 'PIL': (1200,649,1678)}
# Kick panels, center pillars, roof, front seat leads and rear quarter.
N |= {'BR': (1263,176,1753), 'OC': (1243,54,1762),
      'VISL': (1216,548,1696), 'VISR': (1216,-548,1696),
      'BI1': (3514,-753,1184), 'BP3': (3482,734,914),
      'DML': (660,836,922), 'DMR': (660,-836,922),
      'DWL': (1756,848,933), 'DWR': (1756,-848,933),
      'BPL': (1780,738,613), 'BPR': (1780,-738,613),
      'STM': (1398,227,658), 'STO': (1398,-227,658),
      'BJ': (1594,470,606), 'BK': (1594,-470,606),
      'IN1': (763,734,916), 'INR': (841,-734,911)}
N.update(cabin06.NODES)
N['ED']=(214,202,CZ+292)
# ---- pieces: part name, radius, from, points between, to
SEG = [('Dash wire', 9, 'AE', [], 'DJ'), ('Dash wire', 11, 'DJ', [], 'J5'), ('Dash wire', 11, 'J5', [(900,620,1090)], 'KL'), ('Dash wire', 8, 'KL', [], 'JL'), ('Engine room No.2 wire, left', 8, 'SE', [], 'KL'), ('Dash wire', 6, 'TE', [], 'KL'), ('Dash wire', 4, 'MR', [], 'AE'),
 ('Dash wire', 4, 'SL', [], 'AE'), ('Instrument panel integration wire', 6.1, 'MT', [(995,451,1092),(987,462,1083)], 'J5'), ('Dash wire', 4, 'I4', [], 'J5'), ('Dash wire', 10, 'DJ', [(936,200,1130),(936,120,1144)], 'DC'), ('Dash wire', 10, 'DC', [], 'DR'), ('Dash wire', 6, 'DR', [], 'J7'), ('Dash wire', 8, 'DR', [(880,-690,960)], 'JR'), ('Dash wire', 4, 'DL', [], 'AE'),
 ('Instrument panel integration wire', 6, 'DC', [(960,-60,1000),(1000,-96,820)], 'HS'), ('Instrument panel integration wire', 4, 'HS', [(1300,-60,800)], 'YR'),
 ('Engine room No.2 wire, left', 11, 'KL', [], 'GLI'), ('Engine room No.2 wire, left', 11, 'GLI', [], 'GL'), ('Engine room No.2 wire, left', 11, 'GL', [], 'EL'), ('Engine room No.2 wire, left', 10, 'EL', [], 'RB'), ('Engine room No.2 wire, left', 8, 'EL', [], 'BA'), ('Engine room No.2 wire, left', 5, 'BA', [], 'BF'), ('Engine room No.2 wire, left', 3.5, 'BA', [], 'MP'), ('Engine room No.2 wire, left', 4, 'EL', [], 'EE'), ('Engine room No.2 wire, left', 3.5, 'EL', [], 'SFL'), ('Engine room No.2 wire, left', 3.5, 'EL', [], 'HFL'),
 ('Engine room main wire', 9, 'RB', [(-250,723,1000),(-450,723,1000)], 'FL'), ('Engine room main wire', 9, 'FL', [], 'FH'), ('Engine room main wire',9,'FH',[],'Horns'), ('Engine room main wire', 6, 'FR', [(-250,-716,1010)], 'EA2'), ('Engine room No.2 wire, left', 8, 'RB', [], 'FB'),
 ('Engine room No.2 wire, right', 9, 'DR', [], 'GRI'), ('Engine room No.2 wire, right', 9, 'GRI', [], 'GR'), ('Engine room No.2 wire, right', 9, 'GR', [], 'ER'), ('Engine room No.2 wire, right', 6, 'ER', [], 'PM'), ('Engine room No.2 wire, right', 3.5, 'ER', [], 'PS'), ('Engine room No.2 wire, right', 3.5, 'ER', [], 'TS'), ('Engine room No.2 wire, right', 3.5, 'ER', [], 'SFR'), ('Engine room No.2 wire, right', 3.5, 'ER', [], 'HFR'),
 ('Floor No.1 wire', 10, 'ID', [], 'SI'), ('Floor No.1 wire', 10, 'SI', [], 'BPL'), ('Floor No.1 wire', 10, 'BPL', [], 'SO'), ('Floor No.1 wire', 10, 'SO', [], 'JC22'),
 ('Floor No.1 wire',10,'JC22',[],'BF45'), ('Floor No.1 wire',5,'JC22',[],'J22'), ('Floor No.1 wire', 7, 'BF45', [], 'BMs'), ('Floor No.1 wire', 3, 'BMs', [(3442,698,848)], 'BM'),
 ('Frame wire', 9, 'BI', [], 'RT'), ('Frame wire', 9, 'RT', [], 'BD'), ('Frame wire', 3.5, 'RT', [], 'SRX'),
 ('Frame wire', 4, 'SRX', [(2974,300,686),(2974,-300,686)], 'SRY'),
 ('Frame wire', 3.6, 'SRX', [], 'SRL'), ('Frame wire', 3.6, 'SRY', [], 'SRR'),
 ('Frame wire', 7, 'BD', [(2560,400,672),(2560,-400,672)], 'BG'), ('Frame wire', 3.5, 'BD', [], 'HR'),
 ('Frame wire',5,'BD',[],'Bb1'),('Frame wire',4,'BD',[],'Bb2'),
 ('Frame wire',4,'BG',[],'Bc1'),('Frame wire',3.2,'BG',[],'Bc2'),
 ('Frame No.2 wire',5,'Bb1',[],'JM2'),('Frame No.2 wire',4,'Bb2',[],'JM2'),
 ('Frame No.3 wire',4,'Bc1',[],'JM3'),('Frame No.3 wire',3.2,'Bc2',[],'JM3'),
 ('Frame No.2 wire',7,'JM2',[],'R2L'),('Frame No.2 wire',4,'R2L',[],'ARL'),
 ('Frame No.2 wire',7,'R2L',[],'A2L'),('Frame No.2 wire',3,'A2L',[],'AS'),
 ('Frame No.2 wire',4,'A2L',[],'AFL'),('Frame No.2 wire',4,'A2L',[],'CV'),
 ('Frame No.3 wire',6,'JM3',[],'R2R'),('Frame No.3 wire',4,'R2R',[],'ARR'),
 ('Frame No.3 wire',4,'R2R',[],'AFR'),
 ('Engine wire', 4.6, 'LR', [], 'ED'), ('Engine wire', 13, 'EU', [], 'EGI'), ('Engine wire', 13, 'EGI', [], 'EG'), ('Engine wire', 13, 'EG', [], 'HR0'), ('Engine wire', 12, 'HR0', [], 'HL0'), ('Engine wire', 9, 'HR0', [], 'RR'), ('Engine wire', 9, 'HL0', [], 'LR'),
 ('Engine wire', 4, 'RF', [], 'ECT'),
 ('Engine wire', 7, 'LF', [], 'LCam'), ('Engine wire', 4, 'LCam', [], 'cmp'),
 ('Engine wire', 4.8, 'LCam', [], 'Lcomp'), ('Engine wire', 4.8, 'Lcomp', [], 'LOil'), ('Engine wire', 3.6, 'LOil', [], 'ckp'),
 ('Engine wire', 4, 'LOil', [], 'ops'), ('Engine wire', 4, 'LF', [], 'vsv'), ('Engine wire', 3.4, 'bank7', [], 'noi'), ('Engine wire', 3.4, 'bank2', [], 'noi5'),
 ('Engine wire', 6, 'HR0', [], 'ECout'), ('Engine No.2 wire', 6, 'ECin', [], 'VC'), ('Engine No.2 wire', 2.72, 'ECin', [], 'STA'), ('Engine No.2 wire', 4, 'VC', [], 'k1'), ('Engine No.2 wire', 4, 'VC', [], 'k2'), ('Engine wire', 4, 'HL0', [], 'o11'), ('Engine wire', 4, 'HR0', [], 'o21'), ('Engine wire', 4, 'LF', [], 'EO'), ('Engine No.2 wire', 4, 'VC', [], 'EN'), ('Engine room main wire', 4, 'FR', [], 'EA'),
 ('Alternator wire', 8, 'ALF', [(-452,380,1064),(-470,-230,1064)], 'ALT'),
 ('Engine room No.2 wire, right', 4, 'ER', [], 'AFM'), ('Engine wire', 5, 'LF', [], 'THR'), ('Dash wire', 4, 'PED', [], 'AE'), ('Engine room No.2 wire, left', 3.5, 'EL', [], 'RES'), ('Engine room No.2 wire, left', 5, 'RB', [], 'ED1'), ('Alternator wire', 4, 'EE2', [], 'ALF'),
 ('Floor No.1 wire', 5, 'SO', [], 'BC1'), ('Fuel pump wire', 4, 'BC1', [(2150,360,694)], 'FPC'), ('Engine wire', 8, 'HR0', [], 'EBin'), ('Engine wire', 4, 'EBin', [], 'o22'), ('Transmission wire', 4, 'EBout', [], 'o12'),
 ('Transmission wire', 6, 'EBout', [], 'E1P'), ('Transmission wire', 4, 'EBout', [], 'NTP'), ('Transmission wire', 7, 'EBout', [], 'TH1'),
 ('Transfer wire', 6, 'TH1', [], 'TH2'),
 ('Transfer wire', 5.4, 'TH2', [], 'TH3'), ('Transfer wire', 4.4, 'TH3', [], 'LKM'),
 ('Transfer wire', 3.6, 'TH3', [], 'SWL'), ('Transfer wire', 3.6, 'TH3', [], 'SWN'), ('Transfer wire', 4, 'TH3', [], 'VSS'),
 ('Dash wire', 5, 'JR', [], 'DLR'), ('Instrument panel integration wire', 4, 'HS', [], 'PSS'), ('Instrument panel integration wire', 4, 'HS', [], 'SLE'), ('Instrument panel integration wire', 6, 'DC', [], 'ACP'), ('Instrument panel integration wire', 6, 'DC', [], 'DISP'), ('Instrument panel integration wire', 6, 'DC', [], 'RADIO'),
 ('Dash wire', 5, 'DGR', [], 'BLW'), ('Dash wire', 4, 'DR', [], 'INS'), ('Dash wire', 4, 'DC', [], 'EVS'), ('Dash wire', 4, 'EVS', [], 'AMX'), ('Dash wire', 4, 'DJ', [], 'AOS'), ('Instrument panel integration wire', 2.55, 'DC', [], 'SOL'), ('Dash wire', 3.5, 'DJ', [], 'RMS'),
 ('Engine wire', 4, 'Lcomp', [], 'CMC'), ('Engine room main wire', 4, 'FL', [], 'PSW'), ('Engine room main wire', 3.5, 'FR', [], 'AMB'),
 ('Floor No.2 wire', 8, 'IV', [], 'RSI'), ('Floor No.2 wire', 8, 'RSI', [], 'BPR'), ('Floor No.2 wire', 8, 'BPR', [], 'RSO'), ('Floor No.2 wire',8,'RSO',[],'RQSill'), ('Floor No.2 wire',8,'RQSill',[(2620,-562,842),(2850,-562,840),(3170,-566,840)],'Qcam'), ('Floor No.2 wire',8,'Qcam',[(3304,-708,801)],'RQ'), ('Floor No.2 wire', 6, 'BL', [], 'RQ'), ('A/C sub wire', 6, 'RQ', [], 'RAM'), ('A/C sub wire', 4, 'RPT', [], 'RRL'), ('A/C sub wire', 4, 'RAM', [], 'RES2'), ('A/C sub wire', 4, 'RES2', [], 'RVL'),
 ('Rear heater wire', 6, 'SI', [], 'RHU'), ('Rear heater wire', 4, 'RHU', [], 'RMX'), ('Rear heater wire', 3, 'RHB', [], 'RIN'), ('Rear heater wire', 4, 'RHU', [], 'RHT'), ('Rear heater wire', 4, 'RHT', [], 'RHB'),
 ('Floor No.2 wire', 5, 'RQ', [], 'BI1'),
 ('A/C sub wire', 5, 'RAM', [(3560,-705,1498),(3404,-520,1758),(2400,-510,1800)], 'RRS'),
 ('A/C sub wire', 4, 'RRS', [], 'RCS'),
 ('Pillar No.1 wire', 7, 'BP3', [], 'Pup'), ('Floor No.1 wire', 7, 'BMs', [], 'BP3'),
 ('Dash wire', 8, 'JL', [], 'DML'), ('Dash wire', 8, 'JR', [], 'DMR'),
 ('Dash wire', 3, 'JL', [], 'IN1'), ('Dash wire', 3, 'JR', [], 'INR'),
 ('Floor No.1 wire', 7, 'BPL', [], 'DWL'), ('Floor No.2 wire', 7, 'BPR', [], 'DWR'),
 ('Floor No.1 wire', 5, 'SI', [], 'STM'), ('Floor No.2 wire', 5, 'RSI', [], 'STO'),
 ('Floor No.1 wire', 4, 'BPL', [], 'BJ'), ('Floor No.2 wire', 4, 'BPR', [], 'BK'),
 ('Engine wire', 3.4, 'LF', [], 'ocl'), ('Engine wire', 3.45, 'LF', [], 'vtl'), ('Engine wire', 3.4, 'RF', [], 'ocr'), ('Engine wire', 3.45, 'RF', [], 'vtr'), ('Engine wire', 4, 'RF', [], 'as2'), ('Engine wire', 3.5, 'as2', [], 'as1'), ('Engine wire', 4, 'HR0', [], 'acv'),
 ('Engine No.2 wire', 5.3, 'VC', [], 'Vsplit'), ('Engine No.2 wire', 3.5, 'Vsplit', [], 'aps'),
 ('Engine No.2 wire', 4.7, 'Vsplit', [], 'Vctrl'), ('Engine No.2 wire', 3.75, 'Vctrl', [], 'aiv'),
 ('Engine No.2 wire', 4.25, 'Vctrl', [], 'aip'), ('Engine room No.2 wire, left', 6, 'EL', [], 'aidj'),
 ('Engine room No.2 wire, left', 4.8, 'aidj', [], 'aid'), ('Engine room No.2 wire, left', 4.5, 'aidj', [], 'aid6'),
 ('Dash wire', 4, 'TRE', [], 'J5'), ('Dash wire', 4, 'GWE', [], 'J5'), ('Dash wire', 4, 'JR', [], 'CJC')]
ignition.wiring(N,SEG)
lc_lamps.wiring(N,SEG)
# Capture the full split at both sides. EB1, EB2 and EB3 are three
# parallel couplers. A wire via EB2 must light EB2, not the adjacent plug.
N.update(EBin=(421,-44,849),EBout=(537,-44,806),EB1=(480,-82,811),EB2=(480,-6,820))
for key_,radius in (('EB1',4.1),('EB2',4.45),('EB3',4.95)):
    SEG.extend([('Engine wire',radius,'EBin',[],key_),
                ('Transmission wire',radius,key_,[],'EBout')])
for s_,stem,main,side_ in ((1,'BM','STM','Floor No.1 wire'),(-1,'BO','STO','Floor No.2 wire')):
    N[main]=(1352,227*s_,627)
    for e_,z_,r_ in (('2',658,4.75),('3',686,3.4)):
        N[stem+e_]=(1398,227*s_,z_)
        SEG.append((side_,r_,main,[],stem+e_))
# EM0011U F20, 68. R/B 8 sits behind the larger engine room block.
# The EM0011U connector names distinguish EE2 at the battery from
# EG1 by the LH suspension tower. ED1 is the old graph key for ED2.
N.update(ERB=(548,0,1156),FH=(-680,20,1012),RB8=(213,566,947),EG1=(147,547,950),EF1=(41,681,943),
         A15=(-493,719.5,940),A16=(-493,-719.5,940),
         EA1=(182,-678,1003),EA2=(182,-643,1003),EB=(315,-716,1000),
         EC1=(280,62,923),EC2=(280,102,923),ECin=(319,86,955),
         BP4=(3482,734,950),Pup=(3554,713,1411))
SEG.extend([('Engine room R/B assembly wire',5,'EG1',[],'RB8'),
    ('Engine room No.2 wire, left',5,'RB',[],'EG1'),
    # One No.2 wire crosses the rear of the bay, EM0011U
    # 2UZFEL-WG p.1. Neither G1 nor A49 routes through a yellow pair.
    ('Engine room No.2 wire, left',8.5,'GL',[],'ERB'),
    ('Engine room No.2 wire, right',8.5,'ERB',[],'GR'),
    ('Engine room No.2 wire, left',3.45,'EL',[],'EF1'),
    ('Engine room main wire',3.45,'EF1',[],'A15'),
    ('Engine room main wire',5,'RB',[],'EE2'),
    ('Engine room No.2 wire, right',4,'ER',[],'EB'),
    ('Engine room main wire',3.45,'EA1',[],'A16'),
    ('Engine room No.2 wire, right',4.8,'ER',[],'CK'),
    ('Engine room No.2 wire, right',3.45,'EA1',[],'ER'),
    ('Engine room No.2 wire, right',5,'EA2',[],'ER'),
    ('Engine No.2 wire',6,'ED1',[],'ECin'),
    ('Engine No.2 wire',4,'ECin',[],'EC1'),
    ('Engine No.2 wire',4,'ECin',[],'EC2'),
    ('Engine wire',4,'EC1',[],'ECout'),('Engine wire',4,'EC2',[],'ECout'),
    ('Floor No.1 wire',5,'BMs',[],'BP4'),('Pillar No.1 wire',5,'BP4',[],'D27tap')])
lc_hatch.wiring(N,SEG)
# EM0011U ECT 3, CDL 1, 2UZFEL-WG, InpaneL-W1 and W2. The P1,
# V3 and D4 branches run past the EB plugs. Their terminals do not
# pass through EB1, EB2 or EB3. The dash-to-engine bundle behind
# the glovebox is distinct from the knock sensor and starter looms.
N.update(ETP=(540,-69,815),ETV=(806,-86,764),ETD=(977,-106,751))
SEG.extend([('Engine wire',5.5,'EBin',[],'ETP'),
            ('Engine wire',4.35,'ETP',[],'ETV'),
            ('Engine wire',3.4,'ETV',[],'ETD'),
            ('Engine wire',4.25,'ETP',[],'NSW'),
            ('Engine wire',3.75,'ETV',[],'SPP'),
            ('Engine wire',2.9,'ETD',[],'LKI'),
            ])
cabin06.add_wires(N,SEG)
# EM0011U F 52, 56, 60, 64. A/B/C use the dash wire. D comes
# from the engine (6D) or engine room No.2 on the respective side.
N.update(J4C=(916,0,1175),J5D=(978,462,1168),J6=(930,-600,932),
         J6D=(930,-600,1022),J7D=(950,-602,1036))
SEG.extend([
    ('Dash wire',7,'DC',[],'J4C'),('Dash wire',7,'JR',[],'J6'),
    ('Engine room No.2 wire, left',7,'KL',[],'J5D'),
    ('Engine room No.2 wire, right',7,'GRI',[],'J7D')])
# EWD H9 and H10 sit at the support, W1 feeds two pump motors via
# the short washer sublead. The booster terminals are separate plugs.
N.update(W1=(-669,673,725),F5=(520,-545,1132),Horns=(-684,-125,1005),
         H9=(-689,-159,939),H10=(-681,-360,939),BA=(449,490,968),
         BF=(418,462,974),MP=(341,360,1006),
         A38=(446,462,1010),A39=(491,482,1006),A40=(377,373,1058))
SEG.extend([
    ('Engine room main wire',9,'Horns',[],'FR'),
    ('Engine room main wire',3.6,'Horns',[],'H9'),
    ('Engine room main wire',3.6,'Horns',[],'H10'),
    ('Engine room main wire',4,'FL',[],'W1'),
    ('Engine room No.2 wire, left',5.5,'BA',[],'A38'),
    ('Engine room No.2 wire, left',6,'BA',[],'A39'),
    ('Engine room No.2 wire, left',3.2,'BA',[],'A40'),
    ('Engine room No.2 wire, right',5,'GR',[],'F5')])
# Combination switch plug backs share the column loom. CS is the C17
# end used by both steering angle circuits. C16 lights, C18 horn and
# wheel functions, C19 wipers. Keep plug locations on the column.
from lc_column import p as column_point
def column_end(y,z,d):
    return tuple(round(float(k),1) for k in column_point(y,z,d))
N.update(CS=column_end(-14,-43,-109),COL16=column_end(43,-27,-102),
    COL18=column_end(13,-43,-94),COL19=column_end(-43,-27,-102),
    COL=column_end(0,-55,-135))
SEG.extend([('Column wire',4.6,'COL',[],'COL16'),('Column wire',4.4,'COL',[],'COL19'),
            ('Column wire',3.8,'COL',[],'COL18'),('Column wire',4.2,'COL',[],'CS')])
N.update(LCam=(-384,116,970),Lcomp=(-356,144,828),LOil=(-349,119,623))
# Engine valley, early single-driver system. Match the plug positions
# to the modeled housings and keep the mating pairs above the gallery.
import lc_airpump
N.update(lc_airpump.NODES)
N.update(VC=(200,20,920),EC1=(281,75,971),EC2=(281,106,971),ECin=(325,88,987),
         ECout=(208,47,970),Vsplit=(37,62,956),Vctrl=(18,68,939))
N['RBL']=(3552,-779,961)
SEG.append(('A/C sub wire',3.25,'RPT',[(3547,-786,1008),(3552,-778,982)],'RBL'))
N['C28']=stack.C28
SEG.append((stack.C28WIRE,4,'DC',[],'C28'))
N['V8']=(801,608.4,895)
SEG.append(('Engine room No.2 wire, left',2.2,'V8',[],'SE'))
# Frame attachments were laid out at datum height. Routes use the
# installed rail instead, just like lc_parts.lower does for the units.
from lc_points import drop
N.update(AS=(1221,716,478),CV=(1045,392,502),PM=(305,-525,927),
         PS=(374,-495,932),TS=(412,-511,954),
         P8=(1420,60,770),R2L=(1736,660,545),R2R=(1736,-660,545),
         A2L=(1228,666,526),Bb1=(2364,598,634),Bb2=(2364,553,633),
         Bc1=(2364,-598,634),Bc2=(2364,-553,633),
         JM2=(2315,579,613),JM3=(2315,-579,613))
for key_ in ('ARL','ARR','AFL','AFR','AS','CV'):
    x_,y_,z_=N[key_]
    N[key_]=(x_,y_,z_-drop(x_))
SEG.append(('Floor No.1 wire',2.25,'STM',[],'P8'))
# High-current lugs have their own geometry, separate from taped
# harnesses. Include them in the same selectable circuit paths.
import lc_alternator as generator
TERMINALS=generator.terminal_routes()
for key_,(r_,p_) in TERMINALS.items():
    N[key_]=tuple(p_[-1])
    SEG.append(('Alternator wire',r_,'ALT',p_[1:-1].tolist(),key_))
N.update(BPOS=bay_detail.BPOS,STB=bay_detail.BPLUS[-1])
# EM0011U PS 1 and SS 1. A rigid eye feeds the internal strips at
# the battery stud. The only long positive cable here goes to S2.
SEG.append(('Positive battery cable',7.9,'BPOS',bay_detail.FEED[1:]+bay_detail.BPLUS[:-1],'STB'))
import lc_fusible as link06
N.update(link06.N)
SEG.extend(link06.SEG)
import lc_seat_power as seats06
seats06.wiring(N,SEG)
# EM0011U SRS-BE 1 to 3 and BodyL-P2. The yellow retainers stay
# with the floor harness when the sealed restraint units are removed.
N.update(P21=(1714,769,686),P22=(1714,-769,686),
         S11=(1730,838,662),S12=(1730,-838,662))
for h,p,q,s in (('Floor No.1 wire','BPL','P21','S11'),('Floor No.2 wire','BPR','P22','S12')):
    SEG.extend([(h,3.1,p,[],q),(h,3.1,p,[],s)])
import lc_seat_heater_unit as heater06
N.update(heater06.N)
import lc_rear_cooling as rear06
rear06.wiring(N,SEG)
import lc_front_ac as fc06
import lc_glove as glove
N.update(fc06.N)
import lc_front_heater as heat06
N.update(heat06.N)
glove.wiring(N,SEG)
kick.wiring(N,SEG)
SEG.append(('Dash wire',5,'DC',[],'ANT30'))
taps.wiring(N,SEG)
column06.wiring(N,SEG)
tail.wiring(N,SEG)
av.wiring(N,SEG)
floor06.wiring(N,SEG)
import lc_door_seals as doors66
doors66.wiring(N,SEG)
caudio.wiring(N,SEG)
nr.wiring(N,SEG)
import lc_lock_wires as locks68
locks68.wiring(N,SEG)
key = lambda i: f'{SEG[i][0]}#{SEG[i][2]}>{SEG[i][4]}'
LINES = {key(i): (r, [N[a], *p, N[b]]) for i, (n, r, a, p, b) in enumerate(SEG) if (a, b) not in (('GLI','GL'), ('GRI','GR'), ('EGI','EG'))}      # these three pass straight through the firewall
def paths():
    with open(HERE+'/lc_wiring_lines.json') as f: L = json.load(f)
    return [L[key(i)] if key(i) in LINES else [list(N[s[2]]), list(N[s[4]])] for i, s in enumerate(SEG)]
FROM = {'Instrument panel No.3 wire':'from IM2 to A31 at the right side of the dash', 'Engine room No.4 wire':'from the hood lock brace to both front fog lights', 'Engine room R/B assembly wire':'from EG1 to the small No.8 box near the left suspension tower', 'Dash wire': 'in the dash, from the left side panel to the right side panel', 'Column wire': 'on the steering column', 'Instrument panel integration wire': 'center of the dash and console', 'Engine room No.2 wire, left': 'left side of the engine bay and the crossover at the firewall', 'Engine room No.2 wire, right': 'right side of the engine bay',
        'Engine room main wire': 'around the front of the engine bay', 'Floor No.1 wire': 'under the left door sills', 'Frame wire': 'at the rear axle', 'Engine No.2 wire': 'from ED2 to S1 and into the valley, including branches to both knock sensors and air injection', 'Fuel pump wire': 'on the floor, under the left rear seat', 'Transmission wire': 'over the transmission', 'Transfer wire': 'over the transfer case', 'Floor No.2 wire': 'under the right door sills', 'A/C sub wire': 'from the right rear quarter connector BW1 to the rear cooler. R8 and R34 branch separately from the rear amplifier', 'Rear heater wire': 'under the left front seat, shown as the local heater branch of the floor wire', 'Roof No.1 wire': 'from the left kick panel up the left front pillar to the header',
        'Roof No.3 wire':'from BR1 to center and cargo lamps around the sliding roof',
        'Roof No.2 wire':'from BI1 to the RH rear quarter window motor',
        'Pillar No.1 wire': 'from the left rear quarter to the roof opening',
        lc_hatch.END: 'from the upper boot to BH1 and BH2 on the left side of the hatch (with navigation)',
        lc_hatch.FEED: 'left rear quarter, BQ2 to the lower hinge',
        lc_hatch.UP: 'BH1/BH2 to wiper, defogger, locks, lamps and camera',
        lc_hatch.LOW: 'tailgate lamps and key switch',
        'Floor No.3 wire': 'across the rear floor crossmember', 'Engine wire': 'on top of the engine, and through the firewall to the engine ECU', 'Alternator wire': 'from the fusible link block, over the fan shroud, to the alternator', 'Frame No.2 wire': 'along the left frame rail', 'Frame No.3 wire': 'along the right frame rail'}
FROM[nr.COAX]='navigation aerial under the top pad to the navigation ECU under the passenger seat'
FROM[caudio.WIRE]='from IP3 at the right of the console to the rear controls and accessory socket'
FROM[stack.C28WIRE]='instrument panel integration branch to the navigation bezel, LH side'
def open_jacket(path,exposed):
    # Stop the outer sleeve where the insulated leads separate. The
    # viewer's route keeps its endpoint at the connector face.
    p=np.asarray(path,float)
    lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[::-1],axis=0),axis=1))]
    if not 0 < exposed < lengths[-1]:
        raise ValueError('Terminal fan-out must fit inside its branch')
    i=int(np.searchsorted(lengths,exposed))
    a,b=p[-i],p[-i-1]
    q=a+(b-a)*(exposed-lengths[i-1])/(lengths[i]-lengths[i-1])
    return np.vstack((p[:-i],q))

def wires():
    f = HERE+'/lc_wiring_lines.json'
    if not os.path.exists(f): return
    L = paths()
    housings={code:size for code,_,size,_ in CON}
    for n in dict.fromkeys(s[0] for s in SEG):
        if n=='Positive battery cable':continue  # modeled with the terminals in lc_bay_detail
        # Front door sleeves animate with the hinges. The two GR tails
        # are emitted on the moving leaf by lc_doors and lc_tpws.
        if n.startswith('Front door wire '):continue
        if n in lc_hatch.BOOT:
            asm,pts=lc_hatch.BOOT[n]
            with part(n,asm,'estimated',32,out=(-1,0,0),strut=pts):lc_hatch.bellows(n)
            continue
        with part(n, A, 'estimated', 100, 'clamps and clips', '', (0, 0, 1)):
            for i, s in enumerate(SEG):
                if s[0] == n:
                    # The clip-to-G1/G2 branch meshes come from
                    # lc_alternator.leads alongside the matching sockets.
                    if s[4] in TERMINALS or s[4]=='FL19':continue
                    if s[2]=='BMs' and s[4]=='BM':continue  # on the eye
                    if locks68.branch(s[2],s[4],L[i],s[1]):continue
                    if kick.branch(s[2],s[4],L[i],s[1]):continue
                    if taps.branch(s[2],s[4],L[i],s[1]):continue
                    if column06.branch(s[2],s[4],L[i],s[1]):continue
                    if nr.branch(s[2],s[4],L[i],s[1]):continue
                    if tail.branch(s[2],s[4],L[i],s[1]):continue
                    if floor06.branch(s[2],s[4],L[i],s[1]):continue
                    if av.branch(s[2],s[4],L[i],s[1]):continue
                    if s[4]=='T20':
                        av.camera_lead(L[i])
                        continue
                    if s[4] in ('DWL','DWR'):
                        import lc_pillar
                        lc_pillar.branch(s[4],L[i],s[1],CON)
                        continue
                    p=leads.ends(s[2],s[4],L[i],s[1],housings)
                    if s[4] in doors66.N:p=open_jacket(p,13.41)
                    if s[4]=='C28':p=leads.free_length(p,17.8)
                    if s[4] in cabin06.BANK:p=cabin06.fanout(s[4],p[::-1])[::-1]
                    if s[2] in ('DML','DMR'):p=cabin06.exit_from_door(p)
                    if s[4] in pickups.NODES:p=pickups.body_end(s[4],p[::-1],s[1])
                    if s[4] in ('MP','BF','A38','A39','A40'):
                        import lc_abs_plugs
                        p=open_jacket(p,lc_abs_plugs.OPEN.get(s[4],10.5))
                    if s[4] in ('HFL','HFR','HR'):
                        import lc_height_plugs
                        p=open_jacket(p,10.45)
                        lc_height_plugs.plug(s[4],N[s[4]],p[-1])
                    if s[4] in ('AFL','AFR','ARL','ARR'):
                        # D29 to 32 have individual insulated tails into
                        # the frame loom. The overlay retains the port.
                        p=open_jacket(p,11.7)
                    shell=leads.jacket(s[2],s[4],TAPE if s[1]>5 else HOSE)
                    if s[4] in ('A27','C25','C26','C27'):shell=glove.srs.LOCK
                    tube('w%d' % i,p,s[1],shell,G,12 if s[1]>5 else 9,transport=True)
                    plugs.binding(p,s[1],n.startswith(('Frame','Engine','Transmission','Transfer','Alternator','Fuel')))
            import lc_ride
            lc_ride.harness(n,N)
            seats06.terminations(n,N)
            taps.tails(n)
            doors66.terminals(n)
            if n=='Floor No.1 wire':cabin06.floor_joint(wires=True)
            cabin06.wires(n)
            import lc_grips
            lc_grips.terminals(n)
            glove.srs.center_lead(n)
            if n=='Engine room No.2 wire, left':
                import lc_booster
                lc_booster.harness()
            link06.jackets(n)
            if n=='Engine room main wire':leads.fittings()
            if n=='Engine room No.2 wire, right':leads.check_lead()
            if n in ('Engine room main wire','Engine room No.4 wire'):
                for side in (-1,1):lc_lamps.plugs(n=='Engine room No.4 wire',side)
            if n=='Fuel pump wire':
                import lc_pump
                lc_pump.fuel_wire()
            if n in ('Transmission wire','Engine wire'):EL.probes.harness(n)
            if n == 'Engine wire':
                ignition.plugs()
                lc_inlet.plug()
                leads.coolant(CO.JF,CO.JZ,N['ECT'])
                leads.compressor(N['CMC'])
                from lc_frame import turn
                turn('O2 boot',EL.OPS,EL.OPD,[(44,5.9),(44,8),(56,8),(63,6),(63,4),
                        (58,4),(58,5.9),(44,5.9)],RUBBER,17)

            if n == 'Engine room No.2 wire, right': bay_detail.maf_plug()
            from lc_underhood import loom_grommet
            loom_grommet(n,N)
# ---- connectors between bundles: code, place, size, pins, name of the place
CON = kick.CON+[
 ('IG4', (866,504,1012), (26,40,24), 'behind the dash, left of the column'), ('IG1', (894,532,1030), (24,40,24), 'behind the dash, left of the column'),
 ('BD4',N['BD4'],floor06.BANK['BD4'][3:6], 'behind the left rear quarter trim'), ('BD3',N['BD3'],floor06.BANK['BD3'][3:6], 'behind the left rear trim'),
 ('BF4',N['BF4'],floor06.BANK['BF4'][3:6], 'left end of the rear floor crossmember'), ('BF3',N['BF3'],floor06.BANK['BF3'][3:6], 'left end of the rear floor crossmember'), ('BF2',N['BF2'],floor06.BANK['BF2'][3:6], 'left side, at the crossmember of the rear floor'),
 ('EB3', (480,-44,816), (24,30,22), 'on top of the transmission'), ('EB1', (480,-82,811), (24,30,22), 'on top of the transmission'), ('EB2', (480,-6,820), (24,30,22), 'on top of the transmission'), ('IG5', (924,556,1016), (24,34,22), 'behind the dash, left of the column'), ('BW1',N['BW1'],floor06.BANK['BW1'][3:6], 'behind the right rear trim'), ('ED2', N['ED1'], (30,26,24), 'beside the battery, toward the engine'), ('EE2', N['EE2'], (30,26,22), 'behind the battery'), ('BB1', N['BC1'], floor06.BANK['BB1'][3:6], 'on the floor, beside the left rear seat'), ('Bb1', N['Bb1'], (36,30,26), 'left frame rail, ahead of the axle'), ('Bb2', N['Bb2'], (32,30,24), 'left frame rail, ahead of the axle'), ('BL1',N['BL1'],floor06.BANK['BL1'][3:6], 'right end of the rear floor crossmember'), ('BL4',N['BL4'],floor06.BANK['BL4'][3:6], 'right end of the rear floor crossmember'), ('Bc1', N['Bc1'], (32,30,24), 'right frame rail, ahead of the axle'), ('Bc2', N['Bc2'], (28,26,22), 'right frame rail, ahead of the axle'), ('EC1', N['EC1'], (24,28,20), 'behind the engine, in the valley'), ('EC2', N['EC2'], (22,22,20), 'behind the engine, in the valley')]
CON += [
 ('EG1',N['EG1'],(30,32,21),'near the front left suspension tower'),
 ('EF1',N['EF1'],(31,22,19),'under the engine room junction block'),
 ('EA1',N['EA1'],(31,22,19),'right side of the engine compartment'),
 ('EA2',N['EA2'],(24,25,21),'right side of the engine compartment'),
 ('EH1',N['EH1'],(26,24,16),'hood lock brace'),
 ('IQ2',N['IQ2'],(25,25,14),'glove box light and pressure select switch'),
 ('IE2',N['IE2'],(29,16,26),'left kick panel, roof harness'),
 ('IC2',(718,743,841),(29,38,24),'left kick panel, driver door lead'),
 ('IY2',(718,-743,841),(29,38,24),'right kick panel, passenger door lead'),
 ('BA3',(1768,775,766),(33,28,22),'left center pillar'),
 ('BA4',(1768,807,779),(30,24,22),'left center pillar'),
 ('BC3',(1768,-775,766),(33,28,22),'right center pillar'),
 ('BC4',(1768,-807,779),(30,24,22),'right center pillar'),
 ('BR1',N['BR1'],(22,23,13),'front of roof'),
 ('BI1',N['BI1'],(15,10,20),'right rear quarter'),
 ('BD2',N['BD2'],floor06.BANK['BD2'][3:6],'left rear quarter'),
 ('BL3',N['BL3'],floor06.BANK['BL3'][3:6],'right end of the rear floor crossmember'),
 ('BL5',N['BL5'],floor06.BANK['BL5'][3:6],'right end of the rear floor crossmember'),
 ('BP3',(3482,734,914),(30,27,26),'left rear quarter'),
 ('BP4',(3482,734,950),(30,27,26),'left rear quarter'),
 ('BH1',N['BH1'],(30,36,21),'inside upper gate on left, with navigation'),
 ('BH2',N['BH2'],(30,34,20),'inside upper gate on left, with navigation'),
 ('BY1',N['BY1'],(18,10,21),'left rear quarter, navigation'),
 ('BZ1',N['BZ1'],(25,14,14),'right rear crossmember, navigation'),
 ('BQ2',N['BQ2'],(29,35,20),'left rear quarter to lower gate'),
 # SeatL-W labels BM4 and BO4 as January 2006 and later only.
 ('BM2',(1398,227,658),(30,25,22),'front under the driver seat'),
 ('BM3',(1398,227,686),(28,23,19),'front under the driver seat'),
 ('BN1',(1752,471,702),(26,26,18),'rear under the driver seat'),
 ('BO2',(1398,-227,658),(30,25,22),'front under the passenger seat'),
 ('BO3',(1398,-227,686),(28,23,19),'front under the passenger seat'),
 ('Ba1',(1752,-471,702),(26,26,18),'rear under the passenger seat')]
CON.extend((code,N[code],row[1:4],'near the ignition switch') for code,row in column06.BANK.items())
CON.append(('IP3',N['IP3'],floor06.BANK['IP3'][3:6],'right side of rear console, by the changer'))
CON.append(('Ig1',N['Ig1'],floor06.BANK['Ig1'][3:6],'right side of front console'))
def connectors():
    taps.connectors()
    cabin06.floor_joint()
    cabin06.bank()
    for c, p, s, w in CON:
        with part(f'Connector {c}', A, 'estimated', 100, 'lock tab', '', (0, 0, 1)):
            if c in kick.BANK:kick.connector(c)
            elif c in ('IC2','IY2'):kick.door_pair(c)
            elif c in tail.BANK:tail.connector(c,p)
            elif c in floor06.BANK:floor06.connector(c)
            elif c in nr.BANK:nr.inline(c)
            elif c in column06.BANK:column06.connector(c)
            elif c in ('BA3','BA4','BC3','BC4'):
                import lc_pillar
                lc_pillar.connector(c,p,s)
            else:plugs.connector(c,p,s)
def units():
    av.build()
    locks68.key_switch()
    locks68.receiver()
    with part('Skid control ECU', 'Brakes', 'estimated', 80, '2 nuts', '5.0', (0, 0, -1), 'Lower No.1 panel'):
        x,y,z=800,500,890
        box('ecu',(x-64,y-68,z-18),(x+64,y+68,z+18),ALLOY,G,3)
        box('rolled edge',(x-65,y-69,z+9),(x+65,y+69,z+13),STEEL,G,1.5)
        plugs.bank((x,y,z-18),(1,0,0),(0,-1,0),
             [('A41',32),('A42',27),('A43',29),('A44',24)],23,N['SE'],'Engine room No.2 wire, left')
        for a,b in ((-40,50),(40,50)):
            box('stay', (x+a-9,y+b-2,z+17),(x+a+9,y+b+2,z+40),STEEL,G,1)
        for ox,oy in ((-54,-58),(54,-58),(-54,58),(54,58)):
            bolt((x+ox,y+oy,z-18),5,'z',-1,G,STEEL)
    for n, z, w in (('Translate ECU', 951, 'between the skid control ECU and the CAN network'), ('Gateway ECU', 979, 'between the CAN network and the meter')):
        with part(n, 'Brakes' if n[0] == 'T' else A, 'traced', 80, '1 nut', '', (0, 0, -1), 'Lower No.1 panel'): x, y = 798, 500; box('ecu', (x-38, y-46, z-11), (x+38, y+46, z+11), BLACK, G, 3); box('plug', (x+37, y-28, z-8), (x+50, y+14, z+8), WHITE, G, 1.5)
    with part('CAN junction connector', A, 'traced', 100, 'clip', '', (0, 1, 0)):
        plugs.can_joint()
    with part('AHC control unit (ECU)', 'Height control (AHC)', 'estimated', 80, 'bolts', '', (0, 0, -1)):
        x,y,z=866,236,944
        box('ecu',(x-18,y-32,z-62),(x+18,y+32,z+66),ALLOY,G,3)
        box('seam',(x-19,y-33,z+48),(x+19,y+33,z+52),STEEL,G,1)
        plugs.bank((x,y,z-62),(0,-1,0),(-1,0,0),[('S20',26),('S21',17),('S22',14)],18,N['AE'])
        box('stay',(x-20,y+31,z-20),(x+20,y+34,z+60),STEEL,G,1)
        for a in (-21,21):
            bolt((x+18,y+a,z+37),5,'x',1,G,STEEL)
    with part('Tilt and telescopic ECU', 'Steering', 'estimated', 80, '2 bolts', '', (0, 0, -1)):
        x,y,z=866,644,954
        box('ecu',(x-16,y-44,z-54),(x+16,y+44,z+54),ALLOY,G,3)
        plugs.bank((x,y,z-54),(0,-1,0),(-1,0,0),[('T7',25),('T8',39)],19,N['TE'])
        for a in (-33,33):
            box('tab',(x-20,y+a-7,z+36),(x+18,y+a+7,z+39),STEEL,G,.8)
            bolt((x+16,y+a,z+24),5,'x',1,G,STEEL)
    import lc_junctions
    lc_junctions.dashboard()
    with part('AHC main relay', A, 'estimated', 80, 'plugs in', '', (0, 0, -1)): x, y, z = 894, 280, 900; box('relay', (x-13, y-13, z-10), (x+13, y+13, z+18), BLACK, G, 2); box('socket', (x-15, y-15, z-22), (x+15, y+15, z-8), WHITE, G, 1.5)
    with part('Diagnostic connector (DLC3)', A, 'estimated', 80, 'panel claws', '', (0, 0, -1)):
        plugs.dlc3()
    with part('Check connector', A, 'traced', 80, 'bracket', '', (0, 0, 1)):
        plugs.check()
    with part('Check connector cover', A, 'estimated', 81, 'hinged cap', '', (0, 0, 1)):
        plugs.check_lid()
    with part('Center differential lock relay', 'Driveline', 'estimated', 100, 'plugs in', '', (0, 1, 0), 'Lower No.2 panel'): x, y, z = 926, -640, 1078; box('relay', (x-15, y-14, z-10), (x+15, y+14, z+22), BLACK, G, 2); box('socket', (x-17, y-16, z-22), (x+17, y+16, z-8), WHITE, G, 1.5)
    with part('Shift lock control ECU', 'Driveline', 'estimated', 100, '1 screw', '', (0, 0, 1), 'Front console panel'): x, y, z = 1330, 104, 800; box('ecu', (x-34, y-10, z-22), (x+34, y+10, z+24), BLACK, G, 3); box('plug', (x-22, y-9, z-32), (x+22, y+9, z-21), WHITE, G, 1.5)
    with part('Pattern select switch (PWR, 2nd)', 'Driveline', 'estimated', 100, 'clips', '', (0, 0, 1), 'Front console panel'):
        import lc_controls as ctl
        box('plug',(1194,81,855),(1208,95,884),DARK,G,1.2)
        box('housing',(1181,77,878),(1221,99,886),BLACK,G,2)
        for x,word in ((1192,'PWR'),(1210,'2nd')):
            box('rocker',(x-8,78,885),(x+8,98,889),ctl.PRINT,G,1.6)
            ctl.top_label(word,x,88,889.34,3.9,14,slope=0,group=G)
    for n, p, w in (('Ground point BJ', (1640,470,597), 'floor, under the left front seat'), ('Ground point BK', (1640,-470,597), 'floor, under the right front seat')):
        with part(n, A, 'estimated', 100, '1 bolt', '', (0, 0, 1)): [tube('eye', [(p[0],p[1],p[2]+h), (p[0],p[1],p[2]+h+2)], 12, BRASS, G, 20) for h in (0, 2)]; bolt((p[0],p[1],p[2]+4), 8, 'z', 1, G, STEEL); pipe('tail', [(p[0]-10,p[1],p[2]+4),(p[0]-26,p[1],p[2]+9),(p[0]-46,p[1],p[2]+9)], 3, HOSE, G, 8)
    # grounds
    for n, p, w in (('Ground point IF', (757,742,960), 'left kick panel'), ('Ground point IG', (835,742,960), 'left kick panel'),
                    ('Ground point IH', (757,-742,955), 'right kick panel'), ('Ground point II', (835,-742,955), 'right kick panel'), ('Ground point EE', (300,722,1034), 'left front fender apron, near the suspension tower'), ('Ground point EB', (309,-724,1044), 'right front fender apron, near the suspension tower'), ('Ground point EA', (-460,-735,960), 'front right side of the fender apron'), ('Ground point BM', (3440,706,872), 'left rear quarter panel')):
        with part(n, A, 'estimated', 80, '1 bolt', '', (0, -1 if p[1] > 0 else 1, 0)):
            s = -1 if p[1] > 0 else 1
            for r0, h0, h1, m in ((12, 0, 2, BRASS), (12, 2, 4, BRASS)): tube('eye', [(p[0], p[1]+s*h0, p[2]), (p[0], p[1]+s*h1, p[2])], r0, m, G, 20)
            bolt((p[0], p[1]+s*4, p[2]), 8, 'y', s, G, STEEL); pipe('tail', [(p[0], p[1]+s*3, p[2]-10), (p[0]+2, p[1]+s*8, p[2]-24), (p[0]+6, p[1]+s*8, p[2]-44)], 3, HOSE, G, 8)
SECTIONS = [units, connectors, wires]
