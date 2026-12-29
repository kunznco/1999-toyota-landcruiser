"""Measured points. Toyota BRM080E body dimension pages DI-3 to DI-6 (3D distances) and DI-14 to DI-17 (frame).
Distances are held to 1 mm. Position on the vehicle is fixed by weak starting positions, so points in one group are accurate
to each other (about 2 mm) and less accurate to the axles (see tol)."""
import numpy as np, math
XF, ZF = 1650.0, 285.0                 # frame datum F behind the front axle; frame base line above ground (from sill height, engine pan and hood clearance, about 25 mm)
def drop(x):
    """Normal height in the physical model. RM000001DWA000X (AHC)
    specifies 82.7 front and 71.2 rear. Retain the whole-mm geometry
    used for the arm pivots. DI-9 B and G are the frame-side pivots.
    The general alignment article uses a different pair of dimensions.
    """
    a, b = (-201.0, 374-(382-83.0)), (2055.0, 353-(382-71.0)); return a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0])
# ---- solver: points are (x, z) with half width y known or assumed; distances join same side (+) or opposite side (-)
def solve(P0, half, D, sig=40, it=60):
    n = list(P0); X = np.array([P0[k] for k in n], float).ravel(); X0 = X.copy(); ix = {k: 2*i for i, k in enumerate(n)}
    for _ in range(it):
        r, J = [(X-X0)/sig], [np.eye(len(X))/sig]; rr, JJ = [], []
        for a, b, s, d in D:
            i, j = ix[a], ix[b]; v = X[i:i+2]-X[j:j+2]; w = half[a]-s*half[b]; L = math.sqrt(v@v+w*w); g = np.zeros(len(X)); g[i:i+2] = v/L; g[j:j+2] = -v/L; rr.append(L-d); JJ.append(g)
        r = np.r_[r[0], rr]; J = np.vstack([J[0], JJ]); X = X-np.linalg.lstsq(J, r, rcond=None)[0]
    return {k: (X[ix[k]], half[k], X[ix[k]+1]) for k in n}, np.array(rr), float(np.sqrt(np.mean((X-X0)**2)))
S, O = 1, -1
# DI-4 supplies only c to l and d to m on the same vehicle side. Their lateral
# stations are estimates at the mounting faces of the modeled hinges.
half = dict(a=664.5, b=796, c=851, d=838, e=719, f=799.5, g=804, h=807, i=670, j=736, k=805, l=870, m=852, n=736, o=806.5, p=809.5, q=665, r=721, s=803.5)
start = dict(a=(1160,1712), b=(585,1185), c=(690,1000), d=(734,650), e=(1105,1535), f=(690,780), g=(955,556), h=(1270,545), i=(1500,1712), j=(1733,1530), k=(1555,790), l=(1775,1000), m=(1769,650), n=(1790,1530), o=(1762,800), p=(2100,556), q=(2100,1716), r=(2545,1580), s=(2375,920))
dist = [('a','b',S,848),('a','b',O,1684),('e','j',S,628),('e','k',S,912),('e','h',S,1009),('h','i',S,1187),('f','j',S,1253),('f','k',S,860),('c','l',S,1088),('d','m',S,1035),('e','f',O,1757),('e','h',O,1827),('e','j',O,1585),('f','j',O,1980),('f','k',O,1821),('g','p',O,1979),('h','i',O,1890),('i','q',O,1459),('j','k',O,1706),
        ('n','r',S,771),('o','r',S,1118),('n','s',S,899),('p','q',S,1167),('o','s',S,642),('p','r',S,1124),('n','r',O,1649),('n','s',O,1782),('o','s',O,1734),('p','q',O,1875),('r','s',O,1692)]
SIDE, r_side, m_side = solve(start, half, dist)
bh = dict(A=778, B=782.5, C=786, D=0); BAY, r_bay, m_bay = solve(dict(A=(-385,1090), B=(-75,1130), C=(525,1185), D=(560,1235)), bh, [('A','C',S,912),('A','C',O,1811),('D','B',S,1009),('B','C',O,1680),('D','A',S,1227),('B','C',S,601)])
# DI-6 C retains the previous lateral station at ±749 mm. Its longitudinal estimate
# now places the upper M8 striker attachment on the jamb return.
th = dict(A=350, B=714, C=749, D=576.2); TAIL, r_tail, m_tail = solve(dict(A=(3480,1785), B=(3650,1400), C=(3766,1010), D=(3870,735)), th, [('A','D',S,1123),('A','D',O,1438)])
# ---- list for the model
PTS = []
def add(grp, key, name, xyz, hole, src, tol, both=True):
    x, y, z = xyz; z -= drop(x) if grp == 'Frame' else 0
    for s, t in (((1, 'L'), (-1, 'R')) if both and y else ((1, ''),)): PTS.append(dict(group=grp, key=key, name=(name+' '+t).strip(), x=round(x, 1), y=round(s*y, 1), z=round(z, 1), hole=hole, src=src, tol=tol))
up = lambda f, y, h: (XF+278-f, y, ZF+h); lo = lambda f, y, h: (XF+167-f, y, ZF+h); f9 = lambda f, y, h: (XF-f, y, ZF+h)
for k, n, p, h in (('A','Winch installation nut',up(2655,412,398),'M12'),('B','Accumulator installation nut',up(1527,442,329),'M8'),('C','Frame standard hole, upper',up(0,610,285),'16 x 16'),('D','Side rail working hole',up(-980,598,423),''),('E','Wire harness hole',up(-1594,590,356),'')): add('Frame', 'DI-14 '+k, n, p, h, 'Toyota', 10)
for k, n, p, h in (('A','Tow hook installation nut, front',lo(2470,418,290),'M14'),('B','Engine under cover nut',lo(1002,532,118),'M8'),('C','Frame standard hole, lower',lo(0,611,118),''),('D','Bump stopper nut',lo(-1043,589,298),'M8'),('E','Tow hook installation nut, rear',lo(-2000,586,241),'M14')): add('Frame', 'DI-16 '+k, n, p, h, 'Toyota', 10)
FRAME = dict(A=f9(2276,486,393), B=f9(1851,292,89), C=f9(1699,481,544), D=f9(1454,343,111), E=f9(1038,609,269), F=f9(0,673,276), G=f9(-405,533,68), H=f9(-594,669,307), I=f9(-831,312,217), J=f9(-1352,586,183), K=f9(-2049,677,356))
for i, k in enumerate('AEFHK'): add('Frame', 'DI-9 '+k, f'Body mount {i+1}', FRAME[k], '', 'Toyota', 10)
for k, n in (('B','Lower arm pivot, front'),('D','Lower arm pivot, rear'),('C','Front shock absorber upper mount'),('G','Rear lower link pivot'),('I','Rear upper link pivot')): add('Frame', 'DI-9 '+k, n, FRAME[k], '', 'Toyota', 10)
x, y, z = FRAME['J']; PTS.append(dict(group='Frame', key='DI-9 J', name='Rear lateral rod pivot R', x=x, y=-y, z=round(z-drop(x), 1), hole='', src='Toyota', tol=10))
for k, n in (('A','Front fender nut, front'),('B','Front fender nut, middle'),('C','Front fender nut, rear')): add('Engine bay', 'DI-3 '+k, n, BAY[k], 'M6', 'Toyota', 25)
add('Engine bay', 'DI-3 D', 'Cowl top center mark', BAY['D'], '', 'Toyota', 25, False)
# DI-3 specifies F to H (524 mm) in three dimensions. Estimate the
# longitudinal offset of H at the front of the lower support, then
# solve the vertical component to retain that published diagonal.
RAD = dict(F=(-585, 410, 985), G=(-585, 410.5, 724),
           H=(-662, 0, 985-math.sqrt(524**2-410**2-77**2)))
add('Engine bay', 'DI-3 F', 'Radiator hole, upper', RAD['F'], '12', 'Toyota', 30); add('Engine bay', 'DI-3 G', 'Radiator hole, lower', RAD['G'], '9', 'Toyota', 30); add('Engine bay', 'DI-3 H', 'Hood lock support nut', RAD['H'], 'M6', 'Toyota DI-3 length, estimated fore-aft position', 30, False)
for k, n, h in (('a','Roof and windshield pillar joint',''),('b','Hood hinge nut, rear','M8'),('c','Front door hinge nut, upper','M8'),('d','Front door hinge nut, lower','M8'),('e','Front pillar mark, upper',''),('f','Front pillar mark, lower',''),('g','Rocker mark, front',''),('h','Rocker mark, front door',''),('i','Roof side rail mark, front door',''),('j','Center pillar mark, upper front',''),('k','Center pillar mark, lower front',''),('l','Rear door hinge hole, upper','13'),('m','Rear door hinge nut, lower','M8'),('n','Center pillar mark, upper rear',''),('o','Center pillar mark, lower rear',''),('p','Rocker mark, rear door',''),('q','Roof side rail mark, rear door',''),('r','Quarter panel mark, upper',''),('s','Quarter panel mark, lower','')):
    hinge=k in 'cdlm'
    add('Body openings', ('DI-5 ' if k in 'noprqs' else 'DI-4 ')+k, n, SIDE[k], h,
        'Toyota DI-4 length, estimated width' if hinge else 'Toyota',45 if hinge else 25)
for k, n, h in (('A','Back door hinge hole, outer','8.2'),('B','Back door damper stay nut','M8'),('C','Tail gate striker nut','M8'),('D','Tail gate hinge nut, outer','M8')): add('Tail gate opening', 'DI-6 '+k, n, TAIL[k], h, 'Toyota', 30)
# Four paired roof stations. The US Toyota carrier exposes 1, 3 and 4.
# Paired-hole spacing from field measurements. Positions are estimates
# from the moonroof, roof scan spacing and side views. See MODEL.md.
ROOFM = [(1,1640,71),(2,2124,81),(3,2556,81),(4,3262,81)]
def roof_y(x):
    return 626-(x-1640)*31/1622
if __name__ == '__main__':
    print('side  worst', abs(r_side).max().round(2), 'mm, rms move from start', round(m_side, 1)); print('bay   worst', abs(r_bay).max().round(2), round(m_bay, 1)); print('tail  worst', abs(r_tail).max().round(2), round(m_tail, 1))
    for (a, b, s, d), e in zip(dist, r_side): print(a, b, '+' if s > 0 else '-', d, round(e, 2), end=' | ')
    print()
    for k, v in {**{'side '+k: v for k, v in SIDE.items()}, **{'bay '+k: v for k, v in BAY.items()}, **{'tail '+k: v for k, v in TAIL.items()}}.items(): print(k, *[round(t) for t in v], end=' ; ')
