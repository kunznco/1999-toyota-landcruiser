"""Reconcile harness and viewer paths. Run with Blender -b -P src/tools/sync_wires.py.
After re-running route.py keep these shaped paths for the console, seats,
pillars, roof and transmission. These are model guides, not service measurements.
Pass -- check for a read-only consistency test.
"""
import json, sys
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D))
import lc_wiring as W

def bend(points, radius):
    """Fillet the corners while keeping both terminations in place."""
    p=np.asarray(points,float)
    if np.any(np.linalg.norm(np.diff(p,axis=0),axis=1)<.001):raise ValueError(points)
    result=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        u=a-b; v=c-b; sa=np.linalg.norm(u); sb=np.linalg.norm(v)
        d=min(radius,.45*sa,.45*sb)
        u=b+u*d/sa; v=b+v*d/sb
        result.extend(u*(1-k)**2+b*(2*k*(1-k))+v*k*k for k in np.linspace(0,1,6))
    return result+[p[-1]]

guides={}
def guide(a,b,points,r=25):
    if (a,b) in guides:raise ValueError("Duplicate wire path "+a+">"+b)
    guides[a,b]=bend([W.N[a],*points,W.N[b]],r)

# EM0011U, BodyL-G, InpaneL-G and BodyL-W1. Do not short-cut across glass.
for _,r,a,p,b in W.nr.SEG:guide(a,b,p,8 if r<4 else 16)
for _,r,a,p,b in W.locks68.SEG:guide(a,b,p,9 if r<4 else 18)
guide('BP3','Pup',[(3482,756,940),(3482,759,957),(3480,763,987),(3480,749,1122),
      (3485,758,1178),(3525,752,1214),(3559,749,1299)],15)
guide('BP4','D27tap',[(3501,734,975),(3505,728,1000),(3485,725,1034),(3485,728,1128),(3489,734,1174),
      (3513,734,1196),(3547,734,1262)],16)
for args in W.lc_hatch.PATHS:guide(*args)
for _,r,a,p,b in W.tail.SEG:guide(a,b,p,25 if r>6 else 13)
for _,r,a,p,b in W.av.SEG:guide(a,b,p,11)
for _,r,a,p,b in W.caudio.SEG:guide(a,b,p,10)
for _,r,a,p,b in W.doors66.SEG:guide(a,b,p,7)
for _,r,a,p,b in W.floor06.SEG:guide(a,b,p,6 if a in W.floor06.BANK or b in W.floor06.BANK else 14)
guide('BF45','BMs',[(3313,665,733),(3310,660,762),(3343,676,793),(3414,688,817)],11)
guide('BMs','BM',[(3442,698,848)],4)
guide('BMs','BP3',[(3461,706,868),(3482,714,887)],12)
guide('BMs','BP4',[(3456,716,858),(3454,723,892),(3457,734,917),(3464,734,926)],10)
guide('RQ','BI1',[(3377,-702,813),(3453,-699,862),(3464,-698,952),
         (3470,-709,1051),(3479,-716,1091),(3505,-712,1142)],18)
for (a,b),p in W.rear06.GUIDES.items():
    guide(a,b,p,12)
guide('RAM','RRS',[(3337,-697,1044),(3366,-691,1067),(3488,-691,1067),(3548,-691,1067),
        (3567,-693,1082),(3569,-706,1123),(3566,-713,1170),(3568,-743,1203),
      (3571,-743,1308),(3566,-732,1363),(3555,-710,1445),(3544,-701,1480),(3505,-672,1583),
      (3483,-645,1650),(3457,-618,1696),(3432,-596,1720),(3430,-583,1733),(3432,-565,1758),
      (3434,-550,1768),(3424,-536,1775),(3408,-528,1778),(3335,-508,1779),(3170,-468,1797),(3132,-459,1803),
      (3101,-450,1801),(2810,-281,1805),(2789,-262,1806),(2772,-240,1808),(2692,-100,1816),
      (2681,-78,1812)],22)
guide('RRS','RCS',[(2650,-47,1810),(2623,33,1814),(2438,187,1815),(2340,251,1812),(2325,272,1811)],28)
guide('BL','RQ',[(3379,-621,714),
      (3345,-663,729),(3320,-701,744),(3316,-715,757),(3319,-719,766)],13)
guide('JL','IN1',[(763,706,778),(742,711,806),(741,703,867),(762,709,899)])
guide('KL','GLI',[(816,680,811),(788,690,802),(770,688,803),(726,690,840),(720,705,863),(717,706,893),(688,669,927)])
guide('KL','JL',[(826,706,787)])
guide('JR','INR',[(841,-709,801),(839,-705,873),(842,-717,901)])
guide('JR','CJC',[(798,-695,803),(786,-696,816),(760,-704,823)],11)
guide('JR','DLR',[(840,-691,788),(839,-710,835),(840,-706,884),(850,-659,917),(854,-647,975),(881,-663,1007),(903,-672,1021),(924,-665,1044),(926,-652,1047)])
for s,(kick,door,sill,pillar,rear,seat,point,end,quarter) in [
 (1,('JL','DML','SI','BPL','DWL','STM','BJ','SO','BF45')),
 (-1,('JR','DMR','RSI','BPR','DWR','STO','BK','RSO','RQ'))]:
    def mirror(points): return [(x,s*y,z) for x,y,z in points]
    guide(kick,door,mirror([(753,698 if s>0 else 684,778),(730,705 if s>0 else 693,785),
          (721,721,819),(718,743,841),(700,753,844),(665,770,880),
          (625,791,914),(624,829,922),(640,836,922)]),18)
    guide(sill,pillar,[]); guide(pillar,end,[])
    guide(pillar,'P21' if s>0 else 'P22',mirror([(1749,749,603.5),(1714,762,604),
          (1704,772,620),(1704,774,647),(1714,769,666)]),11)
    # Run below the washer hose beside the door feed before rising
    # toward the side impact sensor. Keep the breakouts mirrored.
    guide(pillar,'S11' if s>0 else 'S12',mirror([(1768,747,601),(1765,767,602),
          (1762,798,608),(1760,822,620),(1757,826,652),(1750,831,662)]),9)
    guide(pillar,rear,mirror([(1779,748,601.7),(1778,760,601.7),(1777,777,606.5),
          (1766,782,617),(1766,782,693),(1768,790,765),(1770,796,844),
          (1778,801,851),(1778,809,885),(1777,832,897),(1770,846,900),
          (1746,845,904),(1735,846,914),(1736,847,928),(1742,848,933)]),15)
    # Right seat lead skirts the transfer-case relief in the RH footwell.
    seatway=[(1202,701,605),(1220,651,605),(1225,276,605),(1237,234,605),(1268,230,605)] if s==1 else [
              (1232,685,605),(1234,398,605),(1256,351,605),(1312,341,605),
              (1340,324,605),(1352,276,605)]
    guide(sill,seat,mirror([*seatway,(1350,232,607)]),13)
    plug='BM' if s>0 else 'BO'
    guide(seat,plug+'2',mirror([(1362,227,642),(1376,227,658)]),9)
    guide(seat,plug+'3',mirror([(1351,221,655),(1363,222,685),(1377,227,686)]),12)
    guide(pillar,point,mirror([(1738,697,604),(1713,508,603),(1680,486,603),
       (1594,489,603)]),15)
    # Stay low beneath the carpet until its outer edge turns inboard.
    # The LH floor loom has a short tap to junction J22.
    front=[(2155,738,671),(2181,738,694),(2312,736,694),
           (2377,736,692),(2400,716,753)]
    aft=[(2476,662,798),(2560,644,814),(2610,585,834),(2692,568,841),
         (2850,562,840),(3124,566,840),(3214,589,811)]
    if s>0:
        guide(end,'JC22',front,21)
        guide('JC22',quarter,aft+[(3267,624,752),(3311,655,740)],13)
        guide('JC22','J22',[])
    else:
        guide(end,'RQSill',mirror(front),21)
        guide('RQSill','Qcam',mirror(aft),21)
        guide('Qcam',quarter,mirror([(3304,708,801)]),21)
for (a,b),q in W.heater06.PATH.items():
    guide(a,b,q,14)
guide('SI','RHU',[(1232,700,606),(1246,694,606),(1248,491,605),(1280,462,605),(1450,461,605),
                  (1522,467,609),(1549,469,637)],18)
# Branches to the two three-plug units under the center stack, yaw sensor,
# shift-lock solenoid, mode switch, and transfer/shift housing.
guide('V8','SE',[(801,616,891),(805,615,859),(802,580,834),(790,528,828)],9)
guide('HS','PSS',[(1179,55,838),(1193,80,842),(1201,89,848)],10)
guide('HS','SLE',[(1158,75,833),(1174,99,819),(1240,104,788),(1307,83,785)],18)
guide('HS','YR',[(1142,-26,828),(1162,-86,810),(1296,-82,789),
 (1430,-62,766),(1664,-64,745),(1745,-55,735),(1756,-15,721),(1747,0,719)],23)
# Follow the openings in the IP, particularly at the center stack.
guide('DC','ACP',[(934,-6,1156)],6)
guide('DC','C28',[(951,34,1157),(971,51,1113),(978,55,1080),
      (972,60,1041),(940,85,1024),(912,121,1010),(913,154,1017),(921,166,1020)],13)
guide('DC','DISP',[(931,-29,1138),(952,-40,1118),(968,-31,1098)],12)
guide('DC','RADIO',[(935,26,1140),(970,16,1117),(981,6,1072),
                     (973,18,1031),(942,0,1025),(911,-8,1012)],20)
guide('J5','KL',[(978,485,1072),(939,551,1079),(922,585,1089),
               (903,621,1082),(890,662,1049),(886,702,1005),
               (886,702,968),(880,701,918),(861,701,883),(850,692,819)],22)
guide('GWE','J5',[(869,475,1006),(912,451,1087),(929,449,1090),(954,457,1081)],14)
guide('TRE','J5',[(868,475,961),(913,451,1063),(939,458,1076)],16)
# The four skid ECU couplers and buzzer share the LH engine-room loom.
guide('SE','KL',[(815,548,828),(820,585,828),(877,640,833),(889,665,843),(885,691,840),(872,703,805)],13)
guide('SL','AE',[(780,266,954),(797,266,909),(819,248,872),(853,238,847)],12)
guide('AE','DJ',[(880,238,848),(903,245,886),(903,254,958),(904,336,1042),(926,350,1064)],19)
guide('LR','ED',[(224,220,1000)],10)
# DR is above the reinforcement and just inboard of No.7. Dress
# the kick-panel leg around the No.6 / No.7 connector backs.
guide('DR','JR',[(948,-540,1110),(962,-526,1091),(966,-538,1057),
                 (970,-571,1044),(968,-633,1020),(926,-671,1001),
                 (894,-691,972),(872,-699,935),(866,-702,909),
                 (861,-700,813),(849,-701,792)],15)
guide('DGR','BLW',W.cabin06.BLOWER,12)
guide('DR','INS',[(901,-538,1129),(877,-569,1143),(868,-593,1137),
                  (860,-604,1116),(846,-624,1098),(829,-632,1082),
                  (808,-633,1051),(769,-626,1025),(744,-626,1020)],11)
guide('DC','J4C',[])
# Follow the top/front side of the center ducts above the cross-car
# tube. Stay between the airbag envelope and the upper dash surface.
for _,__,a,q,b in W.taps.SEGMENTS:
    guide(a,b,q,8 if b in W.taps.SINGLE or a in W.taps.INLINE else 14)
guide('DC','SOL',[(915,3,1183),(913,24,1194),(908,71,1198),(885,109,1194),(839,136,1176),
    (821,270,1173),(780,425,1170),(749,546,1168),(739,580,1175)],17)
guide('DC','HS',[(951,-7,1164),(954,-57,1179),(950,-118,1180),(959,-159,1181),
      (983,-186,1153),(993,-192,1124),(991,-197,1106),(988,-196,1091),(974,-194,1062),
      (970,-170,1036),(954,-125,1014),(928,-97,1009),(927,-82,1004),
      (927,-71,978),(925,-85,934),(916,-93,908),(913,-98,880),
      (921,-98,819),(935,-98,802),(985,-98,802),(1041,-94,810),
      (1086,-80,821),(1126,-86,842),(1153,-65,844),(1155,-8,845)],19)
# Clear the blower case and differential lock relay. Follow the
# outside wall to the engine-room grommet, ahead of the blower.
guide('DR','GRI',[(911,-575,1128),(892,-610,1132),(857,-662,1132),
                  (831,-670,1093),(773,-662,1046),(729,-639,962),
                  (677,-640,943),(632,-629,944),(628,-614,957)],13)
# The lamp subwire feeds both the compartment lamp and T28. The
# A27/C26 pair runs inside the instrument-panel harness (SRS-BE p.2).
guide('IQ2','T28',[(960,-389,1037),(963,-408,1019),(960,-435,992)],11)
guide('IQ2','G3',[(960,-389,1037),(963,-408,1019),(963,-486,1019),
      (960,-509,1011)],9)
guide('DC','C26',[(922,0,1146),(975,-23,1083),(1050,-97,1012),(1065,-102,937),
      (1061,-100,861),(1104,-93,805),(1136,-83,801),(1168,-58,807.5),
      (1171,-39,816),(1172,-11,812),(1162,0,802.5),(1152,0,802.5)],13)
# EM0011U SRS-BE sheets 1 to 4 and InpaneL-W1. C25 and C27 are
# on the floor harnesses. The dash branch above reaches C26.
guide('STM','C25',[(1348,221,638),(1324,219,645),(1260,219,648),
      (1182,179,719),(1134,153,756),(1098,126,780),(1104,108,795),
      (1138,80,801),(1157,53,803),(1157,38,802.5)],14)
guide('STO','C27',[(1348,-222,638),(1323,-219,650),(1263,-216,686),
      (1155,-180,780),(1092,-138,790),(1104,-108,795),(1138,-82,792),
      (1157,-59,792),(1157,-38,802.5)],14)
guide('EVS','AMX',[(943,-245,891),(940,-234,872),(924,-210,854),
      (906,-196,824),(898,-179,793),(878,-168,793),(821,-168,798),
      (767,-191,815),(742,-198,828)],10)
guide('DJ','AOS',[(921,347,1066),(837,272,980),(823,224,976),
      (818,185,970),(817,184,925),(794,186,916)],12)
guide('DJ','RMS',[(953,331,1050),(970,296,1016),(971,268,993),
      (960,246,981),(965,237,981)],11)
guide('DR','J7',[(956,-543,1109),(954,-560,1128)],16)
guide('JR','J6',[(857,-700,806),(880,-695,849),(901,-669,920),(911,-636,932)],24)
guide('KL','J5D',[(828,705,824),(845,713,855),(839,704,957),(860,695,1041),(874,655,1127),
                   (899,605,1154),(914,542,1156),(929,487,1162),(953,471,1168)],23)
for (a,b),(name,r,q,R) in W.cabin06.LEGS.items():
    guide(a,b,q,R)
guide('GRI','J7D',[(697,-629,990),(747,-666,1002),(783,-675,1013),(810,-680,1016),(899,-647,1019),(928,-615,1028)],23)
guide('BD','BG',[(2411,548,634),(2538,419,666),(2566,371,650),
                   (2567,328,662),(2567,133,663),(2559,90,673),(2559,-373,672),
                   (2533,-432,662)],20)
guide('BI','RT',[(3388,536,665),(3350,548,668),(3062,557,701),
                 (3017,555,720)],19)
guide('DL','AE',[(1000,294,847),(976,282,858),(924,255,851),(898,244,847)])
# EB1, EB2 and EB3 are over the transmission. Keep the sensor branches
# outside the transmission case jacket. H6/H12 run on the exhaust sides.
guide('HR0','EBin',[(288,-112,994),(319,-79,948),(353,-57,912),(386,-53,886)],28)
for code in ('EB1','EB2','EB3'):
    x,y,z=W.N[code]
    guide('EBin',code,[(434,y,826),(450,y,z),(465,y,z)],11)
    guide(code,'EBout',[(504,y,z),(516,y,z),(523,y,807)],11)
# A/F pickups are in the manifolds above the pipe flanges. Keep their
# lead bends away from the elbows and reach them behind the heads.
guide('HL0','o11',[(280,170,1021),(280,186,973),(285,201,930),
        (308,216,883),(339,217,860),(343,214,836)],18)
guide('HR0','o21',[(277,-137,1032),(284,-193,966),(315,-224,927),
        (324,-224,891)],18)
# H6 runs through EB3. H12 is on the engine side of that junction.
guide('EBout','o12',[(565,51,795),(577,112,776),(600,138,770),
                    (654,151,768),(685,151,759)],13)
guide('EBin','o22',[(462,-128,822),(515,-166,793),(557,-149,763),
                   (595,-137,741),(628,-160,729),(666,-201,727),
                   (704,-231,711),(725,-235,692)],17)
# One wrapped trunk with distinct take-offs. The short power lead on
# the motor itself returns to the C2 joint on the rear extension.
guide('TH1','TH2',[(901,-69,755),(938,-73,758),(964,-83,752),(987,-94,740)],14)
guide('TH2','TH3',[(1049,-117,716),(1083,-146,707)],23)
# Parallel leg from the engine loom with no EB couplers. The D4
# switch tail tucks between the center lock motor and the tunnel.
guide('EBin','ETP',[(446,-65,841),(490,-61,838),(519,-64,834)],14)
guide('ETP','ETV',[(591,-72,797),(718,-79,787),(764,-84,781)],14)
guide('ETV','ETD',[(855,-82,762),(897,-85,755),(931,-93,757)],17)
guide('ETD','LKI',[(974,-133,705),(972,-155,672),(968,-167,658),
                   (962,-188,655),(952,-207,654),(950,-217,653)],6)
guide('TH3','LKM',[(1108,-220,688),(1115,-246,674),(1154,-247,663),(1151,-240,645)],11)
guide('TH3','SWL',[(1123,-187,708),(1146,-174,709)],10)
guide('TH3','SWN',[(1115,-149,707),(1131,-134,709),(1147,-133,702)],11)
guide('TH3','VSS',[(1125,-172,721),(1164,-147,717),(1187,-117,661),
                 (1204,-87,608),(1216,-77,568),(1218,-76,558)],18)
guide('ETP','NSW',[(559,-94,788),(635,-114,766),(656,-146,721),(674,-153,661),(660,-154,652)],18)
guide('EBout','NTP',[(536,34,797),(523,95,775),(485,129,744),(479,151,699),(477,161,634),(505,160,616)],15)
guide('EBout','E1P',[(561,31,798),(590,99,769),(616,145,717),(625,157,686),(609,161,662)])
guide('EBout','TH1',[(582,-51,799),(720,-61,787),(792,-65,774)],14)
guide('ETV','SPP',[(834,-96,756),(862,-108,736),(885,-128,707),(918,-150,678),(924,-159,652),(926,-159,644)],6)
for _,__,a,points,b in W.kick.BUNDLE:guide(a,b,points,10)
guide('ID','SI',[(831,739,658),(832,739,648),(843,735,630),(855,732,615),
      (863,732,609),(881,730,606),(1164,730,606),(1183,732,606)],13)
guide('IV','RSI',[(844,-738,667),(843,-737,631),(847,-735,622),(861,-725,611),
      (881,-721,606),(976,-722,604),(1023,-730,608)],13)
# BB1 is the 8-cavity link between No.1 floor and tank harness.
# Grommet location is approximate. Both the aperture and branch use it.
guide('BC1','FPC',[(2209,666,693),(2227,641,683),(2236,577,683),
      (2236,494,683),(2236,470,683),(2236,470,660),(2225,451,624),
      (2202,410,602),(2198,360,599)],9)
guide('SO','BC1',[(2155,721,671),(2182,712,695)],15)

# Short leads between the taped trunk and the latch housings. Keep the
# molded end positions identical to those in lc_ignition.
for n,r,a,mid,b in W.SEG:
    if n=='Engine wire' and a.startswith('bank') and mid: guide(a,b,mid,8)
# The LH trunk has individual routes past the EVAP purge valve and N1.
guide('RR','bank8',[(215,-247,1030),(185,-258,1033)],12)
guide('bank2','RF',[(-201,-251,1041),(-216,-232,1042)],14)
# 2UZFEL-WG. The alternator loom meets the main harness by the
# battery. The separate No.8 relay box branch ends at EG1.
guide('EG1','RB8',[(178,547,950),(186,552,934),(190,566,929),(213,566,929)],9)
guide('RB','EG1',[(158,681,1000),(171,658,979),(151,622,953),(107,578,952),(104,547,950),
     (118,547,950)],14)
# The yellow EF1 and EA1 pairs serve only the two front restraint
# sensors. Run them separately from the charging and headlamp leads.
guide('EL','EF1',[(378,694,1082),(326,692,1080),(281,692,1055),
     (181,692,961),(126,684,943),(73,681,943)],15)
guide('EF1','A15',[(5,681,943),(-79,699,942),(-177,699,934),(-241,710,935),
     (-301,719,940),(-398,719,940),(-434,706,940),(-462,699,940),
     (-481,702,940),(-487,717,940)],8)
guide('RB','EE2',[(156,667,978),(117,646,948),(70,646,944),
     (9,646,944),(-124,658,960),(-157,649,977),(-176,611,992)],18)
guide('EE2','ALF',[(-230,610,992),(-226,574,1011),(-224,468,1014),(-228,435,1014)],14)
for _,r,a,q,b in W.link06.SEG: guide(a,b,q,6)
# Preserve the original route to the last taped breakout beside the
# positive post. The four receptacles each have their own branch.
guide('RB','FB',[(134,680,1009),(138,661,1025),(138,647,988),
      (110,610,949),(74,580,946),(-50,512,981),(-156,499,1011),
      (-178,487,1016)],24)
guide('ER','CK',[(234,-712,1012),(206,-721,961),(159,-716,948),(150,-716,956)],12)
guide('EA1','A16',[(147,-678,1003),(138,-687,992),(131,-709,957),(92,-723,944),
     (-124,-723,944),(-249,-722,944),(-407,-725,944),(-445,-716,947),
     (-474,-715,954),(-485,-721,944)],10)
guide('EA1','ER',[(216,-678,1003),(234,-698,1028)],10)
guide('EA2','ER',[(209,-643,1003),(235,-665,1027)],12)
guide('ER','EB',[(272,-698,1049),(290,-698,1006)])
# ED1 is the route key for coupler ED2. The two sleeves leave opposite
# ends of this mated connector near the engine room junction block.
guide('RB','ED1',[(133,667,978),(114,650,972),(101,635,971),(60,587,972),
      (-49,480,987),(-96,463,984),(-99,440,978),(-80,440,978)],16)
guide('ED1','ECin',[(-24,440,978),(8,424,950),(137,422,935),(160,398,939),
      (180,361,930),(195,348,938),(222,343,970),(251,325,1007),
      (260,310,1012),(276,250,998),(301,213,965),(307,172,946),
      (292,137,950),(306,120,957)],16)
# The sensor has an integral lead through the LH No.3 cover grommet.
# C31 mates outside it. The pressure switch and CKP branch passes
# between the accessory belt and timing cover, clear of the fan hub.
guide('bank7','noi',[(109,255,1048),(85,254,1048),(76,260,1040)],9)
guide('bank2','noi5',[(-151,-265,1048),(-116,-261,1048),(-108,-260,1041)],8)
guide('bank1','LF',[(-194,234,1033),(-208,217,1024),(-217,204,1024)],12)
guide('bank4','bank2',[(-95,-259,1041),(-130,-264,1042),(-153,-262,1042)],12)
guide('LF','vsv',[(-198,188,1035),(-152,188,1040),(-121,177,1038)],13)
guide('HR0','RR',[(259,-119,1093),(245,-150,1075),(226,-179,1056),(213,-207,1045)],16)
guide('LR','bank7',[(218,246,1020),(201,266,1021),(166,257,1033)],14)
# Independent branches, each VVT pickup carries a shielded pair.
guide('LF','vtl',[(-212,179,1029),(-196,156,1027),(-188,145,1013),
     (-187,144,1004),(-149,145,1002),(-123,145,1001),(-85,144,1001)],13)
guide('RF','vtr',[(-203,-185,1030),(-192,-170,1032),(-192,-152,1024),
     (-187,-144,1004),(-152,-144,1001),(-102,-145,1001),(-65,-144,1000)],13)
guide('LF','EO',[(-250,195,1034),(-259,207,1044),(-260,236,1043),
      (-268,298,974),(-268,302,915),(-271,283,871)],12)
guide('LF','LCam',[(-246,187,1038),(-273,163,1045),(-303,142,1042),(-327,146,1037),(-352,149,1033),
      (-367,148,1017),(-378,144,994),(-383,137,978)],15)
guide('LF','THR',[(-248,183,1047),(-271,151,1045),(-303,116,1046),
      (-325,108,1045),(-342,97,1042),(-343,87,1041)],12)
guide('LCam','cmp',[(-391,125,967),(-392,132,965)],7)
guide('LCam','Lcomp',[(-366,110,940),(-358,114,917),(-356,116,886),
      (-356,122,865),(-356,136,844)],13)
guide('Lcomp','LOil',[(-355,144,805),(-354,141,780),(-355,142,727),
      (-354,141,681),(-354,130,640)],13)
guide('LOil','ckp',[(-343,115,637),(-335,104,650)],10)
guide('LOil','ops',[(-344,152,594),(-324,172,569),(-290,190,557),
      (-230,212,562),(-201,215,578),(-201,211,591)],15)
guide('Lcomp','CMC',[(-357,158,817),(-356,175,804),(-343,199,802),
      (-332,218,804),(-325,224,811),(-319,225,814)],9)
guide('RF','ECT',[(-232,-176,1031),(-244,-152,1029),(-244,-112,1032),
      (-240,-84,1013),(-239,-68,998),(-243,-63,994)],13)
# Rear bridge over the air switching valves. The V-shaped gasket
# casting has separate passages for coolant and secondary air.
guide('VC','k1',[(180,29,918),(144,53,913),(52,64,915),(23,83,903),
      (30,84,878),(24,72,856),(20,54,844),(6,44,837),(-12,44,837)],10)
guide('VC','k2',[(175,-22,916),(188,-65,904),(184,-85,896),(160,-85,896),
      (70,-89,896),(-70,-91,894),(-126,-84,893),(-145,-57,888),(-120,-47,858),(-100,-28,844),(-75,-26,839),(-62,-42,837)],11)
guide('VC','EN',[(179,40,906),(158,43,899),(137,48,895),(105,50,894),(61,51,894),(38,51,892)],10)
# S1 branches from the same loom as EC1 and EC2. No electrical
# connection to their pins. S2 is on the independent battery cable.
guide('ECin','STA',[(350,101,947),(339,109,917),(315,111,916),
      (267,121,918),(230,106,893),(215,83,862),(209,73,856)],14)
# ECU harness runs to the EC1 and EC2 halves. No.2 wire carries both
# knock leads and the pressure sensor toward the valley. ED2 also has
# direct routes into that loom which do not pass through either coupler.
# Leave the full rod sweep free behind the intake.
import lc_acis
guide('HR0','ECout',lc_acis.HR_DOWN,26)
guide('ECin','EC1',[(316,74,974),(301,75,971)],9)
guide('ECin','EC2',[(318,106,976),(300,106,971)],10)
guide('EC1','ECout',[(251,75,971),(218,63,969)],10)
guide('EC2','ECout',[(251,106,971),(211,95,971)],10)
guide('ECin','VC',[(318,65,957),(291,65,949),(264,70,954),
                   (237,69,956),(216,65,956),(204,55,939),(193,37,927)],12)
for (a,b),q in W.lc_airpump.GUIDES.items():
    guide(a,b,q,10)
guide('LF','ocl',[(-251,176,1034),(-257,146,1035),(-257,122,1031),(-254,112,1024)],12)
guide('RF','ocr',[(-251,-176,1034),(-257,-146,1035),(-257,-122,1031),(-254,-112,1024)],12)
guide('ER','AFM',[(161,-693,1067),(69,-595,1034),(18,-474,1041),(-93,-441,1033),
                 (-139,-428,1058),(-176,-428,1083),(-200,-436,1086)],14)
guide('FR','EA2',[(-510,-703,994),(-466,-722,1033),(-407,-731,1062),
                 (-334,-731,1066),(-178,-730,1063),(-126,-725,1045),
                 (-82,-714,1003),(-37,-710,990),(108,-709,981),
                 (115,-682,976),(123,-643,1002),(151,-643,1003)],17)
# One continuous No.2 harness, common to both apron branches.
guide('GL','ERB',[(592,640,1021),(592,640,1124),(584,584,1156),
     (584,416,1156),(580,276,1144),(576,236,1144),(556,216,1144),
     (548,164,1160)],16)
guide('ERB','GR',[(548,-172,1156),(564,-208,1154),
     (580,-232,1168),(578,-316,1167),(542,-343,1154),(519,-367,1158),
     (504,-390,1159),(502,-422,1169),(504,-467,1177),
     (517,-516,1166),(592,-596,1136),(600,-604,1000),(590,-602,974)],16)
# Keep the two horns and EH1 on the front side of the condenser.
guide('FL','FH',[(-535,611,995),(-545,501,997),(-556,466,1000),(-588,463,1001),
     (-642,462,1003),(-663,397,1005),(-676,304,1016),
     (-676,136,1020)],18)
guide('FH','Horns',[(-679,-20,1007),(-668,-88,1000)],17)
guide('Horns','FR',[(-688,-260,1008),(-701,-289,1007),(-668,-388,1004),
     (-636,-421,1003),(-630,-461,1002),(-566,-463,1001),(-548,-496,995),
     (-535,-609,993)],17)
guide('Horns','H9',[(-689,-171,976),(-689,-176,939)],13)
guide('Horns','H10',[(-680,-170,991),(-677,-243,993),
     (-664,-285,996),(-671,-332,995),(-681,-370,968),(-681,-377,939)],12)
guide('FL','W1',[(-539,641,991),(-526,618,936),(-524,597,882),
                 (-529,594,849),(-529,594,819),(-524,638,811),
                 (-532,706,806),(-542,734,795),(-590,746,771),
                 (-639,731,747),(-667,704,741),(-669,673,738)],12)
guide('GR','F5',[(565,-593,965),(510,-544,1016),(494,-547,1067),
                 (497,-563,1115),(516,-561,1132)],12)
guide('EL','BA',[(416,672,1100),(422,653,1104),(424,633,1104),(423,624,1101),(427,592,1078),
      (435,559,1063),(440,532,1039),(443,516,1017)],14)
# RM0010U B114963E11. BF is the offset lower 5-way plug A37.
guide('BA','BF',[(432,492,972),(418,483,974)],8)
guide('BA','A38',[(435,497,992),(446,493,1011),(446,478,1010)],10)
guide('BA','A39',[(467,507,993),(491,516,1006),(491,501,1006)],11)
guide('BA','A40',[(423,482,997),(397,457,1025),(385,429,1058),(377,393,1058)],15)
guide('BA','MP',[(403,487,990),(370,452,1018),(346,431,1030),
                 (318,415,1031),(311,379,1015),(318,361,1006)],14)
# The forward run follows the shroud and turns down at the resonator.
# Re-use the routed approach at the alternator under the compressor.
guide('ALF','ALT',[(-247,375,1026),(-281,359,1032),(-408,356,1055),(-481,352,1060),
       (-540,311,1068),(-556,255,1079),(-560,182,1088),(-558,80,1088),
       (-543,-13,1086),(-538,-109,1083),(-539,-161,1089),(-549,-194,1091),
       (-531,-222,1078),(-511,-243,1048),(-487,-260,1009)],19)
# OEM main loom to the two headlight units. The low bumper harness
# crosses the hood lock brace at EH1 (EM0011U routing sheet 1).
guide('FH','EH1',[(-680,-4,980),(-681,-5,920),(-682,-7,876)],17)
guide('EH1','FGB',[(-682,-7,800),(-704,-8,788)],10)
guide('FR','AMB',[(-574,-651,976),(-640,-497,800),(-653,-475,738),(-670,-398,693),
                  (-679,-348,663),(-683,-333,631)],22)
for side,fr,a,b,c,d in ((1,'FL','H1','H2','F3','F1'),(-1,'FR','H3','H4','F4','F2')):
    def at(points):return [(x,side*y,z) for x,y,z in points]
    guide(fr,'lamp'+a,at([(-544,614,967),(-551,560,899),(-568,546,880),(-587,546,880)]),16)
    guide(fr,'lamp'+b,at([(-536,676,964),(-538,680,897),(-553,680,888),(-564,680,889)]),12)
    guide(fr,'lamp'+c,at([(-524,695,996),(-509,728,992),(-509,748,992),
            (-501,757,976),(-497,747,957)]),20)
    start=[(-724,65,787),(-721,162,731),(-695,397,701)] if side==1 else [
           (-717,70,760),(-708,135,692),(-703,337,678),(-702,397,654)]
    guide('FGB','lamp'+d,at(start+[(-703,565,688),(-709,664,650),
            (-706,702,574),(-690,721,567)]),24)
# A12 and A13 are accessible inside the engine bay. Their integral
# sensor leads continue through the two aprons to the knuckle.
guide('GL','EL',[(532,657,998),(466,677,1041),(431,684,1065)],18)
guide('EL','HFL',[(357,665,1035),(340,652,1012),(340,620,948),
      (308,564,892),(278,544,862),(274,535,818)],12)
guide('EL','SFL',[(365,683,1061),(320,668,1028),(200,604,988),
      (184,577,958),(170,545,931),(175,516,921)],11)
guide('ER','SFR',[(222,-677,1042),(211,-624,986),(194,-573,966),
      (175,-516,955),(175,-516,941)],15)
def compact(o):return json.dumps(o,separators=(',',':'),allow_nan=False)
check='check' in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else False
def update(f,obj,format=compact):
    if check:
        if json.loads(f.read_text())!=obj:raise ValueError('Rebuild '+str(f))
    else:
        f.write_text(format(obj),encoding='utf8',newline='\n')
linesfile=D/'lc_wiring_lines.json'
# One trunk along the column, then separate short tails into the
# four plugs. CS is C17 only. The loom branches at COL before CS.
cp=W.column_end
guide('COL','COL16',[cp(28,-46,-122),cp(39,-43,-113),cp(43,-38,-102)],8)
guide('COL','COL18',[cp(13,-55,-112),cp(13,-53,-94)],7)
guide('COL','COL19',[cp(-28,-46,-122),cp(-39,-43,-113),cp(-43,-38,-102)],8)
guide('COL','CS',[cp(-14,-54,-120),cp(-14,-53.3,-109)],7)
for _,__,a,q,b in W.column06.MID:
    guide(a,b,q,8 if (a in W.column06.BANK or b in W.column06.BANK) else 12)
# Feed each damper via a short branch. The main harness runs along
# the rail, never through one connector to reach another one.
for side,rear,front,source,hanger in ((1,'ARL','AFL','BD','R2L'),(-1,'ARR','AFR','BG','R2R')):
    point=lambda x,y,z:(x,side*y,z)
    joint='JM2' if side==1 else 'JM3'
    for key,y in (('Bb1' if side==1 else 'Bc1',598),('Bb2' if side==1 else 'Bc2',553)):
        guide(source,key,[point(2411,576 if y>570 else 556,631),point(2391,y,634)],14)
        guide(key,joint,[point(2337,y,633)],12)
    guide(joint,hanger,[point(*q) for q in [
          (2264,580,595),(2202,584,580),(2155,589,565),(2076,614,547),
          (1984,632,552),(1884,632,553),(1788,642,552)]],29)
    guide(hanger,rear,[point(*q) for q in [
        (1724,694,521),(1719,716,488),(1730,716,446),(1743,716,445.5)]],19)
    frontpts=[point(*q) for q in [(1136,660,539),(1004,667,540),
          (920,660,524),(855,635,512),(829,624,492),(827,622,455),
          (840,629,433),(852,632,433)]]
    aft=[point(*q) for q in [(1706,617,552),(1689,592,553),
        (1606,592,557),(1570,625,542),(1529,660,533),(1392,674,531),(1266,674,526)]]
    if side==1:
        guide('R2L','A2L',aft,19)
        guide('A2L',front,frontpts,25)
    else:
        guide('R2R',front,aft+frontpts,22)
guide('A2L','AS',[(1223,701,516),(1185,718,498),(1189,716,424),(1204,716,424)],18)
guide('A2L','CV',[(1213,626,537),(1162,580,539),(1138,526,539),
      (1104,467,526),(1097,386,508),(1077,356,479),
      (1045,359,447),(1045,377,445)],24)
# The pump assembly's plugs sit behind the reservoir lip.
guide('ER','PM',[(260,-695,1036),(254,-663,977),(257,-592,915),
      (276,-517,904),(296,-504,918),(305,-505,927)],18)
guide('ER','PS',[(254,-687,1091),(268,-662,1126),(317,-594,1157),
      (356,-516,1150),(378,-502,1102),(379,-500,1022),(374,-466,966),(374,-471,932)],22)
guide('ER','TS',[(249,-667,993),(249,-603,909),(251,-532,894),(300,-489,883),
      (380,-487,893),(407,-480,921),(412,-484,954)],23)
# The sensor tails rise through the narrow space between the spring
# supports and the front lip of the crossmember. Carry the main branch
# across the top of the beam, below the filler pipe on the left.
guide('RT','SRX',[(2957,542,704),(2965,527,698),(2968.5,524,681)],13)
guide('SRX','SRY',[(2968.5,504,671),(2968.5,487,686),(2977,414,686),
      (2974,310,686),(2974,-310,686),(2977,-414,686),
      (2968.5,-487,686),(2968.5,-504,671)],16)
for s,a,b in [(1,'SRX','SRL'),(-1,'SRY','SRR')]:
    guide(a,b,[(2969.1,524*s,619),(2961,524*s,615),(2946,531*s,618),
               (2934,539*s,638),(2915,540*s,645),(2892,540*s,645)],8)
guide('BD','HR',[(2437,542,620),(2475,500,607),(2488,399,638),
      (2526,331,641),(2597,279,645),(2621,262,650),(2641,252,628)],16)
# The parking switch spur follows the floor underlay ahead of the inboard
# seat anchor, then rises inside the console at the lever.
guide('STM','P8',[(1338,218,611),(1302,218,607),(1262,218,606),(1245,213,606),
      (1245,207,607),(1245,196,619),(1245,185,636.5),(1245,175,657.7),
      (1245,155,705.8),(1245,144,726.1),(1245,134,743),(1245,126,751),
      (1245,116,753),(1246,101,753),(1262,99,750),(1326,99,738),(1355,94,732),
      (1382,60,726.6),(1398,60,724),(1401,60,743),(1401,60,770)],8)
# The plug for the under-manifold ACIS valve is on the upper
# bracket. Its short separate lead continues down to the valve.
guide('HR0','acv',lc_acis.HR_GUIDE,11)
prev=json.loads(linesfile.read_text())
places={n:[round(float(v),3) for v in p] for n,p in W.N.items()}
segments=[];paths={};used=set()
for i,(n,r,a,mid,b) in enumerate(W.SEG):
    k=W.key(i)
    if k in paths: raise ValueError('Duplicate segment '+k)
    fixed=guides.get((a,b))
    if n.startswith(('Front seat wire ','Seat No.2 wire ')) or a in ('JC18','JC20','SHTB') or b in ('JC6','RHE','JC18','JC20','SQBL','SQBR'):
        fixed=bend([W.N[a],*mid,W.N[b]],12)
    if fixed:used.add((a,b))
    if (a,b)==('BPOS','STB'):
        from lc_lib import curve
        fixed=W.bay_detail.FEED+list(curve(W.bay_detail.BPLUS[:-1],16))+[W.N[b]]
    if a=='ALT' and b in W.TERMINALS:
        fixed=[W.N[a],*mid,W.N[b]]
    if (a,b)==('ALF','ALT'):
        anchors=[[-456.1,-295.5,938.9],[-421,-347,891],[-378,-373,866],
                 [-332,-390,841],[-289,-380,817],[-254,-365,792],
                 [-221,-350,753],[-209,-340,720],[-236,-307,658],[-277,-302,643],[-276,-291,651],W.N[b]]
        fixed=fixed[:-1]+bend(anchors,17)
    points=fixed or prev.get(k) or [W.N[a],*mid,W.N[b]]
    points=[[round(float(x),1) for x in pt] for pt in points]
    points[0]=[round(v,1) for v in places[a]]
    points[-1]=[round(v,1) for v in places[b]]
    if not np.isfinite(points).all() or np.min(np.linalg.norm(np.diff(points,axis=0),axis=1))<.001:raise ValueError(k)
    if k in W.LINES:paths[k]=points
    q=[points[0]]
    for v in points[1:-1]:
        if sum((a-b)**2 for a,b in zip(v,q[-1]))>36:q.append(v)
    segments.append([a,b,r,[[round(x) for x in p] for p in q+[points[-1]]]])
if set(guides)-used: raise ValueError('Unused guides '+str(set(guides)-used))
if set(W.LINES)!=set(paths):raise ValueError('Harness mismatch')
W.locks68.overlay(places,segments)
update(linesfile,paths,lambda d:json.dumps(d,indent=0,allow_nan=False))
update(D/'page'/'places.json',places)
from lc_exhaust_path import points as gas_paths
update(D/'page'/'exh_lines.json',gas_paths())
# Follow the installed power-steering paths, sampled as in the mesh.
# All five overlays point in the direction of the fluid. The rack
# return pipe and cooling loop are modeled from the opposite ends.
import lc_steering as steering
import lc_front_coolers as cooler
import lc_lib
steer={name:lc_lib.curve(steering.route(name),10) for name in steering.LINES}
steer['Power steering return hose']=steer['Power steering return hose'][::-1]
steer[cooler.P]=lc_lib.curve(cooler.PS_LOOP,6)[::-1]
steer[cooler.P+' return hose']=lc_lib.curve(cooler.PS_RETURN,6)
steer={key:path.round(2).tolist() for key,path in steer.items()}
update(D/'page'/'str_lines.json',steer)
# The loop constrains the pump center, which also moves the coolant
# overlay and the two ends of the bypass pipe.
import lc_belt
import lc_cooling as cooling
ends=D/'page'/'coo_ends.json'
info=json.loads(ends.read_text())
info.update(PZ=lc_belt.PUMP_Z,OUT=cooling.OUT.tolist(),INL=cooling.INL.tolist())
update(ends,info,lambda d:json.dumps(d))
cool=D/'page'/'coo_lines.json'
flows=json.loads(cool.read_text())
import lc_lib
flows['Water bypass pipe']=np.rint(lc_lib.curve(cooling.BYPASS,8)[::-1]).astype(int).tolist()
# Keep rubber hose and metal pipe paths separate. Display the
# direction into the cooler from the engine on the supply segment.
hoses=D/'lc_cooling_lines.json'
routes=json.loads(hoses.read_text())
# Snapshot the same vacuum paths used by the model. The ACIS
# supply line and diaphragm line terminate on different nipples.
import lc_vvti
out_vac={k:q for k,(r,q) in lc_vvti.LINES.items()}
out_vac.update({k:lc_acis.bent(pts,12.8).round(3).tolist()
                for k,pts in lc_acis.ROUTES.items()})
update(D/'lc_vvti_lines.json',out_vac,lambda d:json.dumps(d,indent=0,allow_nan=False))
# Airflow is metered at the heater. Both cores share the two tees.
import lc_heating as heating
for store in (routes,flows):
    for k in list(store):
        if k.startswith(('Heater hose,','Rear heater','Throttle body water hose,','Oil cooler hose,')):
            del store[k]
for name,path in heating.PATHS.items():
    flows[name]=path.round(2).tolist()
for name,path in cooling.COOLERLINES.items():
    routes[name]=np.asarray(bend(path,16)).round(2).tolist()
update(hoses,routes)
for k,path in routes.items():
    flows[k]=np.asarray(path).round().astype(int).tolist()
flows['Oil cooler hose, block side'].reverse()
flows['Throttle body water hose, pipe'].append(cooling.OCTEE.tolist())
flows['Radiator hose, upper']=np.rint(lc_lib.curve(cooling.UPPER,8)).astype(int).tolist()
# Small circuit from the front crossover into the housing. The
# bypass never traverses the closed radiator inlet. Continue the
# heater overlays along the two hidden extensions below the floor.
flows['Bypass']=[[-264,91,931],[-241,39,932],[-252,39,941],
                 cooling.SPIGOT.tolist(),[-306,39,951],[-313,3,964],
                 [-315,-18,964],[-297,-9,950],cooling.INPORT.tolist()]
for k,path in [('Front core inlet',heating.FRONT_TUBES[0]),('Front core return',heating.FRONT_TUBES[1][::-1]),
               ('Rear core inlet',heating.OUTLETS[0][::-1]),('Rear core return',heating.OUTLETS[1])]:
    flows[k]=np.round(heating.bend(path,19 if k.startswith('Rear') else 16),2).tolist()
flows['Radiator hose, lower']=np.rint(lc_lib.curve(cooling.LOWER,8)[::-1]).astype(int).tolist()
flows[cooling.PIPENAME]=np.rint(lc_lib.curve(cooling.OCPIPE,6)).astype(int).tolist()
update(D/'page'/'coo_part.json',routes)
update(cool,flows)
# Both branches of dual A/C follow the same pipe sections drawn in the model.
import lc_refrigerant as ref
sys.path.insert(0,str(D/'page'))
from air_paths import circuit
pipe_lines=ref.model_paths()
air_paths,air_map=circuit(pipe_lines)
update(D/'lc_air_lines.json',pipe_lines)
update(D/'page'/'air_lines.json',air_paths)
update(D/'page'/'air_map.json',air_map)
# 2UZ-FE. Reuse the installed underfloor portions, but keep the two
# sides of each fuel connection and the front crossover explicit.
import lc_rails as rails,lc_fuel as fuel
fm=D/'lc_fuel_lines.json'
fr=json.loads(fm.read_text())
fr['Fuel return hose']=np.asarray(rails.HOSE).round(2).tolist()
fr['Fuel return tube'][0]=rails.END.tolist()
first=next(i for i,p in enumerate(fr['Fuel main hose']) if p[1]<480)
# Clear the forward face of M4 and the separate A40 fluid switch lead.
fr['Fuel main hose']=fr['Fuel main hose'][:first]+np.asarray(bend([(363,447,978),
    (373,391,977),(365,348,976),(349,326,996),(312,321,1026),(290,330,1036),(250,300,1054),
    (208,246,1056),(209,214,1038),rails.DMP+[42,21,2]],16)).round(2).tolist()
# The EVAP tube and refueling hose profiles are defined in lc_fuel_lines.json.
update(fm,fr)
ff={k:np.rint(q).astype(int).tolist() for k,q in fr.items()}
# Toyota 221766G and 771712-A distinguish 23273C above 77255D.
hose,hard=fuel.ret.split_return(fr[fuel.ret.LINE])
ff[fuel.ret.HOSE]=np.rint(hose).astype(int).tolist()
ff[fuel.ret.LINE]=np.rint(hard).astype(int).tolist()
ff[rails.FRONT]=np.rint(lc_lib.curve(rails.ARCH,8)).astype(int).tolist()
ff[rails.RETURN]=np.rint(lc_lib.curve(rails.TUBE,8)).astype(int).tolist()
update(D/'page'/'fue_lines.json',ff)
# The flow display and the meshes share the same anchors, fillets
# and normal-height datum, including the pump end in the engine bay.
import lc_ahc as H,lc_points as datum
ride={}
for key,p in json.loads((D/'lc_ahc_lines.json').read_text()).items():
    a,b,r=H.LINES[key]
    p=np.array(p,float)
    if max(np.linalg.norm(p[0]-a),np.linalg.norm(p[-1]-b))>.11:
        raise ValueError('AHC anchors '+key)
    q=np.array(H.fil(p,26 if 'hose' in key else 18))
    blend=np.clip((q[:,2]-745)/230,0,1) if key.endswith('pump to attenuator') else 0
    q[:,2]-=datum.drop(q[:,0])*(1-blend**2*(3-2*blend))
    ride[key]=q.round(1).tolist()
update(D/'page'/'lines.txt',ride)
update(D/'page'/'wir_lines.json',{'seg':segments})
print('CHECK' if check else 'SYNC',len(segments),'branches',len(places),'locations',len(paths),'fitted paths')
