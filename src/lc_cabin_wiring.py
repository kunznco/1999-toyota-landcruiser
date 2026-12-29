"""EM0011U cabin junctions and electronic module terminations, US 2006.

The EWD groups the repeated letters on a junction insert. It does not
identify a unique member of a group for a specific wire. Back shells,
pitch, fasteners, breakouts and routing are illustrative.
"""
import numpy as np
import lc_connectors as plugs
from lc_engine_plugs import lead, COLOR
from lc_lib import box, curve, loft, part, tube, bolt
from lc_mat import BLACK, DARK, STEEL, SATIN, ALLOY, mat

X,Y,Z=np.eye(3)
G='Wiring'
NODES={'JC22':(2438,689,775.5),'J22':(2438,678,775.5),
       'IQ2':(941,-389,1037)}

def floor_joint(wires=False):
    """Floor No.1 wire at the LH second row, BodyL-P1.
    A/B RWW 1, C DLC 4, D/F AC-REA 3 and 5, E GP 4 and ECS 5.
    """
    f=plugs.frame((2438,657,775.5),-X,Z)
    if not wires:
        with part('Connector J22',G,'estimated',100,'junction cap and lock tab','',(0,-1,0)):
            plugs.collar(f,'junction housing',-6.8,5.9,42,14,1.7,plugs.SHELL)
            plugs.collar(f,'joint cap',-10,-4.8,43.5,15,2,plugs.LOCK)
            plugs.collar(f,'lock plate',5,7,40.3,12.3,1.3,plugs.SOCKET)
            plugs.blank(f,'J22',38,10.5,7)
            for x in (-18,15):
                box('retainer',(2438+x,648,781),(2441+x,659,784.6),DARK,G,.65)
            # Clip under the binding on the outboard side of the bundle.
            box('clip',(2432,650,766.3),(2444,689,768.3),plugs.INS,G,.8)
        return
    colors={'A':'L-Y','B':'L-O','C':'R-L','D':'Y-G','E':'W-B','F':'L-B'}
    # The diagram records groups and colors only. Keep a representative
    # fan-out and leave surplus positions blank.
    remaining=dict(A=2,B=2,C=2,D=3,E=4,F=2)
    for (group,*_), (x,y) in zip(plugs.CAV['J22'][0][2],plugs.centers('J22',38,10.5)[0]):
        if not remaining[group]:continue
        remaining[group]-=1
        path=curve([f(x,y,7),f(x,y,9.4),f(.83*x,y,13),f(.26*x,.76*y,20.6),
                    f(.16*x,.65*y,24.8)],1.8)
        lead('J22 '+group,path,colors[group],np.sign(y)*Z,.87)
    tube('breakout tape',[f(0,0,18.9),f(0,0,24.9)],5.6,plugs.TAPE,G,11)

NODES.update({
    'EU5':(884,-367,1016),
    'EU6':(884,-367,987),
    'EU7':(884,-367,958),
    'EU8':(884,-367,929),
    'EU9':(884,-367,900),
    'TP25':(878,-407,1039),
    'TP26':(878,-407,1069),
    'DGR':(880,-527,1012),
    'EH':(873,-536,988),
    'IPG':(905,-541,919),
    'IN2':(878,-559,978),
    'If1':(878,-599,978),
    'IX1':(878,-559,951),
    'IX2':(878,-599,951),
    'IU1':(888,-561,922),
    'IU2':(888,-602,922),
    'IU4':(888,-561,893),
    'IU3':(879,-634,956),
    'IM2':(828,-569,1149),
    'IW3':(888,-602,893),
    'EHI':(877,-581,1010),
    'DGD':(880,-536,927),
    'IXA':(866,-539,951),
    'IPA':(891,-537,951),
    'ITR':(941,-541,1040),
    'IF2':(981,558,1021),
    'T27':(1014,687.5,988),
    'Id4':(879,-472,1014),
    'Ii1':(734,687,800),
    'Ij1':(734,-682,800),
    'FDL':(772,836,922),
    'FDR':(772,-836,922),
    'T30':(797,833,1113),
    'T31':(797,-833,1113),
    'IPC':(1003,596,1010),
})

# Colors below are inspected exterior conductors, indexed by the actual
# diagram terminal number. Dots do not establish an unused cavity. The
# printed EWD, including any shields, remains the identification source.
# EM0011U ECS, SS, ECT, AC-FRO, IS, CDL and MPX-CAN. InpaneL-P2, sheet 4.
ECOL={
    'E5':'L B-W W W R W-B W-B B L-B G L B-Y Y B-L R . . B Y-B R-Y G-B Y-B L-R B-W B-R W-R W-G BR G-W L-Y . W-L W L-B',
    'E6':'Y R W-B W-B R-B W-B W-B B-W G W R G-B G-W B P-G P-L P-B R-W R-L B W B R G-Y Y-G G W R G W G L W R L',
    'E7':'BR Y B L R G R-L . W-B . B-R B-W B-L R-W R-B W R W R G L . . B W . . B G G-W . .',
    'E8':'B . . . . . . V R-L G-B R-B . . Y-B . . . . G G-R G-Y G-R G-W W-G L-B . L-R . . W L-W . B W W-B',
    'E9':'B-Y B-Y B-R R L B-R Y-B B-W B-R B-W . . W . G-W R-G . R R-B BR-W W-R L-B P-B . L L-R W . . . .',
}
# Terminal order top to bottom from InpaneL-P2. RM000000SXP005X shows
# the mating side of the engine controller itself.
EPLUG={'E5':27,'E6':29,'E7':26,'E8':29,'E9':26}
ECLIP=mat('ECM harness red binding',(155,41,38),0,.48)
PBT=mat('Engine harness ivory nylon',(219,210,178),0,.48)
TAG=mat('Module inspection label',(224,220,202),0,.65)

def ecm_frame(code):
    return plugs.frame((908,-391,NODES['EU'+code[1]][2]),-Z,-X)

def ecm():
    """RM0000018TO000X and 17GE001X. The three bracket-to-body
    screws have the service torque. The case hardware is independent."""
    import lc_controls as ctl
    g='Engine electrical'
    box('ECM casting',(894,-534,885),(919,-391,1031),ALLOY,g,3.5)
    box('turned flange',(918,-535,884),(921,-390,1032),SATIN,g,2.3)
    box('pressed lid',(920,-533,886),(923,-392,1030),ALLOY,g,2.9)
    box('identification',(923,-452,926),(923.55,-403,991),TAG,g,.85)
    box('print',(923.56,-444,941),(923.76,-407,955),DARK,g,.4)
    ctl.label('ENGINE CONTROL',(923.81,-425.5,950),3,33,plugs.SOCKET,group=g)
    ctl.label('2UZ-FE',(923.81,-425.5,945),3.4,29,plugs.SOCKET,group=g)
    # The actual calibration depends on build date. No part number is
    # printed on this generic cover.
    for y,z in ((-397,892),(-397,1025),(-526,892),(-526,1025),(-465,891),(-465,1025)):
        bolt((923,y,z),4,'x',1,g,STEEL,'lid fixing')
    for y,z,sign in ((-486,1040,1),(-424,1040,1),(-459,876,-1)):
        box('mounting ear',(917,y-10,z-9),(920,y+10,z+9),STEEL,g,1.6)
        box('bent bracket',(895,y-10,z-sign*9.5-1.5),(919,y+10,z-sign*9.5+1.5),STEEL,g,.6)
        bolt((920,y,z),6,'x',1,g,SATIN,'mounting screw')
        for yy in (y-6,y+6):
            bolt((904,yy,z-sign*8),3.3,'z',sign,g,STEEL,'flange fixing')
    box('bracket web',(897,-498,1030),(910,-412,1033),STEEL,g,1.2)
    for code,w in EPLUG.items():
        f=ecm_frame(code)
        plugs.collar(f,'socket '+code,-3,4,w,21,1.5,PBT)
        plugs.collar(f,'rim '+code,3.8,5.2,w+.15,21.2,1.1,TAG)
        plugs.collar(f,'seal '+code,5,6,w-.75,20,1.1,plugs.LOCK)

def ecm_end(code):
    f=ecm_frame(code)
    w=EPLUG[code]
    target=np.array(NODES['EU'+code[1]],float)
    plugs.collar(f,'shell '+code,5.7,13.5,w-.6,19.8,1.1,PBT)
    plugs.collar(f,'retainer '+code,13,14.6,w-1.8,18.4,.6,TAG)
    plugs.blank(f,code,w-2,17,14.6)
    loft('release lever',[[f(x,y,z) for x,y in ((-2,9.5),(2,9.5),(2,a),(-2,a))]
            for z,a in ((3.5,10.8),(8,11.6),(12,13),(14,13))],PBT,G)
    # Confirmed leads follow the staggered rows of the wire-entry face.
    xy,_=plugs.centers(code,w-2,17)
    cols=ECOL[code].split()
    for (n,*_), (a,b) in zip(plugs.CAV[code][0][2],xy):
        col=cols[n-1]
        if col=='.':continue
        points=[f(a,b,14.6),f(a,b,16.1),
                f(.94*a,.94*b+1.3,20),f(.72*a,.77*b+6.8,25.5),
                target+(-a*.40*Z-b*.44*X+10*X+Y*3.5),
                target+(-a*.29*Z-b*.34*X)]
        lead(code+' lead '+str(n),curve(points,3.5),col,np.sign(a or 1)*Z,.77)
    # Red tape at the fan-outs in the 2006 glove-box photograph.
    for dx,r in ((0,5.65),(3.7,5.95)):
        c=target+X*dx+Y*(dx*.27)
        tube('loom binding',[c-X*1.95-Y*.7,c+X*1.95+Y*.7],r,ECLIP,G,13,transport=True)

def tpms():
    """Two plugs at the TPMS ECU. T25 main and T26 antenna pair per
    EM0011U TPWS 1 and InpaneL-P4. The RM terminal chart covers T25."""
    import lc_controls as ctl
    from lc_engine_plugs import connector
    # Aft of the blower screen and tucked under the IP support.
    g='Cabin'
    box('receiver',(867,-499,1024),(889,-437,1085),BLACK,g,2.8)
    box('lid',(888,-498,1026),(890,-438,1083),DARK,g,1.4)
    box('mark',(890,-480,1064),(890.25,-451,1075),TAG,g,.75)
    ctl.label('TPWS',(890.28,-465,1069),4.3,24,DARK,group=g)
    # Two mounting points, RM000001BJA000X.
    box('strap',(890,-496,1029),(892,-484,1081),STEEL,g,.8)
    for h in (1040,1078):
        box('ear',(890,-501,h-5.5),(893,-479,h+5.5),STEEL,g,.9)
        bolt((893,-490,h),5,'x',1,g,STEEL)
    connector('T25','Dash wire',(878,-431,1039),-Z,-X,NODES['TP25'],23,15,
              {1:'B-W',3:'V-W',4:'V-W',5:'G-R',7:'G',8:'G-W',9:'W-B',10:'P-B'},
              depth=8,wire_radius=.87,insert_color=BLACK)
    connector('T26','Dash wire',(878,-431,1069),-Z,-X,NODES['TP26'],23,14,
              {2:'GR',3:'GR'},depth=8,wire_radius=1.09,insert_color=plugs.SHELL)

def reset_button():
    """T27 in the driver side knee panel. EM0011U TPWS sheet 1.
    The MAIN/2nd selector at the glove box is a different switch."""
    from lc_engine_plugs import connector
    box('SET body',(1045,678.7,976),(1061,696.3,999),BLACK,'Cabin',1.4)
    loft('SET guide',[[(x,y,z) for x,y in
          ((1052,678.5),(u,678.5),(u,696.5),(1052,696.5))]
          for z,u in ((976,1062.5),(999,1070.32))],BLACK,'Cabin')
    for y in (678.5,696.5):
        box('spring tab',(1047,y-.7,982),(1059,y+.7,995),DARK,'Cabin',.6)
    connector('T27','Dash wire',(1038,687.5,988),-Y,Z,NODES['T27'],17,11,
              {3:'G-W',4:'W-B'},depth=9,wire_radius=.97,insert_color=BLACK)

# Wire-to-wire connections behind the glove box. InpaneL-W1 sheet 5,
# W2 sheets 2 to 4. Leave a visible gap to the screen on the blower.
# Width, height, contact depth and row spacing estimated. The two
# insert faces are independently numbered in the connector index.
BANK={
    #        case length,width,height, face 0 at +X?, housing, known wire colors
    'Ii1':(21,10,10,True,plugs.LOCK,'GR'),
    'Ij1':(21,10,10,True,plugs.LOCK,'GR'),
    'Id4':(18,12,10,False,PBT,'G-W G'),
    'IF2':(24,35,16,False,PBT,'. . . . . . . W-R . . W-B G-W . . . . . . . . . .'),
    'IN2':(18,29,16,False,PBT,'BR G-W L-R . G-R B-Y BR L-Y . Y-B B-R B-R G R-L'),
    'If1':(18,29,16,False,PBT,'R-B B-L . . . B-W B-R . B-W Y-G . B-R G-W .'),
    'IX1':(18,31,16,True,PBT,'. P-B . . B-L R-G . BR BR . . . . . . . . .'),
    'IX2':(18,21,16,True,PBT,'B-Y . . . . . . . . .'),
    'IU1':(24,35,16,True,plugs.LOCK,'. . . . . . . . B . . . W-G G G-W . . . . . . .'),
    'IU2':(24,22,16,True,PBT,'. . Y-R Y-B Y . . . . .'),
    'IU3':(23,31,16,True,PBT,'. . . . . . . . . . . . . . . BR Y R'),
    'IM2':(22,21,12,True,PBT,'R Y BR . .'),
    'IU4':(24,27,16,True,COLOR['L'],'. . . . . . . . . . . L-B B-R .'),
    'IW3':(24,26,19,False,PBT,'. . . . G-W L-Y BR Y-B . . . . .'),
}

def bank():
    for code,(length,w,h,af,col,cols) in BANK.items():
        p=NODES[code]
        with part('Connector '+code,G,'estimated',100,'lock tab','',(1,0,0)):
            base=plugs.frame(p,Y,Z)
            plugs.collar(base,'mating seam',-.8,.8,w-.75,h-.75,1.3,plugs.INS)
            for side in (-1,1):
                f=plugs.frame(p,Y*side,Z)
                m=col if side<0 else (TAG if col==PBT else col)
                plugs.collar(f,'shroud',.6,.4*length,w,h,1.1,m)
                plugs.collar(f,'retainer',.39*length,.5*length,.93*w,.91*h,.9,m)
                first=(side==1)==af
                plugs.blank(f,code,.88*w,.84*h,length*.5,0 if first else 1)
            loft('lock tab',[[base(i,j,k) for i,j in ((-3.8,h*.5-1),(3.8,h*.5-1),
                 (3.8,h*.5+a),(-3.8,h*.5+a))] for k,a in ((-6,1.3),(-4,2.6),(4,2.6),(6,1))],col,G)
            for i in (-2,0,2):
                tube('grip',[base(j,h*.5+2.7,i) for j in (-3.5,3.5)],.5,col,G,7)

def fanout(code,P):
    """Trim only the wrapped end. Use the diagram for mating-face order.
    Draw short colored tails outside each of the two shells."""
    size,w,h,af,col,colors=BANK[code]
    p=np.array(NODES[code],float)
    sign=int(np.sign(P[1][0]-p[0]))
    assert sign,code
    which=int((sign==1)!=af)
    face=plugs.frame(p,sign*Y,Z)
    slots=plugs.centers(code,.88*w,.84*h,which)[0]
    colors=colors.split()
    end=size*.5+(2.15 if size==18 else 2.6)
    for (n,*_), (a,b) in zip(plugs.CAV[code][0][2+which],slots):
        codecolor=colors[n-1]
        if codecolor=='.':continue
        if ((code.startswith(('IX','IU')) or code=='IM2') and sign>0) or (code=='IF2' and sign<0):codecolor='SB'
        lead(code+' tap '+str(n),[face(a,b,size*.5),face(a,b,size*.5+.8),
              face(a*.56,b*.67,end-.1),face(a*.14,b*.22,end+.85)],
             codecolor,np.sign(b or 1)*Z,.72)
    # First point beyond the exit. The leader is straight inside the plug.
    i=next((i for i,v in enumerate(P) if (v[0]-p[0])*sign>=end+.4),None)
    if i is None:
        i=next(i for i,v in enumerate(P) if np.linalg.norm(v-p)>end+1)
    return np.vstack([face(0,0,end),np.asarray(P[i:])])

def add_wires(N,SEG):
    for (a,b),(k,r,q,R) in LEGS.items():
        SEG.append((k,r,a,q,b))

def wires(name):
    if name in ('Dash wire','Engine wire'):
        for code in (('E8','E9') if name=='Dash wire' else ('E5','E6','E7')):
            ecm_end(code)

def antenna_wire(door=False):
    """TPWS 1 and EM0011U BodyL. The single GR leads to T30 and T31
    follow the hinge sleeves. Keep the two halves on the moving door.
    The service location within the door and connector size are estimates.
    """
    from lc_mat import RUBBER,BRASS
    g='Cabin'
    def pin(z1,z2,r,m):
        tube('antenna coupling',[(797,833,z1),(797,833,z2)],r,m,g,12,True)
    if door:
        r=LEGS['FDL','T30'][2]
        path=curve([NODES['FDL'],*r,(797,833,1102)],11)
        tube('monitor wire',path,1.9,COLOR['GR'],g,9,True,transport=True)
        for z in (1048,1071):
            x,y,h=min(path,key=lambda v:abs(v[2]-z))
            tube('sleeve',[(x,y,h-2),(x,y,h+2)],2.55,BLACK,g,10,True)
        pin(1098,1104,2.8,BLACK)
        box('T30 T31 wire end',(791.8,828,1102),(802.2,838,1113),PBT,g,1.8,True)
        box('secondary lock',(793,828,1100),(801,838,1103),TAG,g,.8,True)
        box('release',(794,837,1105),(800,839.3,1118),TAG,g,.6,True)
        pin(1112,1115,1.2,BRASS)
        return
    box('antenna socket',(792,828.3,1113.15),(802,837,1122),DARK,g,1.35,True)
    pin(1121,1125,3.65,RUBBER)
    pin(1124,1130,2.8,BLACK)
    # Pass through the fixed sail, ahead of the moving glass.
    q=[(797,833,1126),(797,833,1133),(797,821,1145),(798,814,1168),
       (803,805,1200),(802,793,1221),(805,811,1236),(811,842,1236),
       (842,859,1237),(872,876,1240),(887,885,1266),(891,893,1314),
       (903,898,1362),(908,906,1378)]
    tube('antenna lead',curve(q,9),2.1,BLACK,g,9,True,transport=True)
    tube('grommet',[(809,831,1236),(810.3,838,1236)],4.6,RUBBER,g,12,True)

def exit_from_door(points):
    # The gray lead follows the front door sleeve back to the main
    # bundle and then bypasses IC2/IY2 en route to Ii1/Ij1.
    i=next(i for i,p in enumerate(points) if p[0]>=667)
    return points[i:]

D='Dash wire'
E='Engine wire'
I='Instrument panel integration wire'
R='Engine room No.2 wire, right'

# Each line names an existing loom and a pair of endpoints.
# The last value controls only the rounded bends on the installed model.
LEGS={
    ('DR','DGR'):(D,6.5,[(911,-543,1111),(893,-532,1105),(874,-524,1084),(875,-524,1045)],14),
    ('DGR','EU8'):(D,5.6,[(887,-504,1004),(885,-475,976),(886,-435,938),(883,-399,926)],13),
    ('EU8','EU9'):(D,4.6,[],9),
    ('EU','EU5'):(E,6.4,[(881,-381,1017)],11),
    ('EU','EU6'):(E,6.8,[(881,-384,991)],11),
    ('EU6','EU7'):(E,5.2,[],12),
    ('EU','EH'):(E,7.1,[(871,-446,991),(868,-504,984)],19),
    ('EH','EHI'):(E,6.4,[(872,-554,1003)],13),
    ('EHI','J6D'):(E,6.4,[(887,-591,1018),(902,-598,1023)],12),
    ('DGR','TP25'):(D,3.35,[(878,-514,1019),(867,-498,1016),(862,-473,1020),(867,-449,1019),(880,-436,1020),(889,-425,1018),(889,-403,1033),(883,-399,1039)],8),
    ('DR','ITR'):(I,5,[(937,-547,1100),(949,-546,1087),(949,-545,1060)],10),
    ('ITR','IQ2'):(I,2.55,[(934,-524,1038),(931,-496,1038),(930,-412,1038),(925,-389,1037)],7),
    ('DGR','DGD'):(D,4,[(886,-526,1009),(887,-523,981),(887,-526,944)],10),
    ('EH','IXA'):(E,3,[(866,-538,972)],6),
    ('IPG','IPA'):(I,3.2,[(903,-541,937),(895,-541,949)],6),
    ('EH','IN2'):(E,2.5,[(865,-542,985),(865,-554,978),(865,-559,978)],3),
    ('DGR','IN2'):(D,2.5,[(888,-537,998),(891,-541,981),(891,-559,978)],3),
    ('EH','If1'):(E,2.5,[(867,-555,993),(865,-582,993),(865,-593,984),(865,-599,978)],3),
    ('EHI','If1'):(E,2.5,[(888,-587,1000),(891,-593,991),(891,-599,978)],3),
    ('IXA','IX1'):(E,2.5,[(865,-559,951)],3),
    ('IPA','IX1'):(I,2.5,[(891,-559,951)],3),
    ('IXA','IX2'):(E,2.3,[(866,-555,963),(865,-579,964),(865,-591,955),(865,-599,951)],3),
    ('IPA','IX2'):(I,2.3,[(891,-555,963),(891,-578,963),(891,-589,953),(891,-599,951)],3),
    ('DGD','IU1'):(D,3,[(871,-538,926),(870,-561,922)],4),
    ('IPG','IU1'):(I,3,[(906,-549,923),(906,-561,922)],4),
    ('DGD','IU2'):(D,2.6,[(866,-535,916),(866,-560,912),(866,-584,916),(870,-602,922)],4),
    ('IPG','IU2'):(I,2.6,[(909,-552,909),(909,-586,909),(907,-602,922)],4),
    # EM0011U ALC pp. 1, 4. The three integration conductors are
    # sky blue. Red, brown and yellow continue on the No.3 panel lead.
    ('DGD','IU3'):(D,2.7,[(863,-541,926),(852,-566,937),(853,-603,947),
                         (854,-628,956),(861,-634,956)],6),
    ('IPG','IU3'):(I,2.7,[(913,-552,935),(914,-601,939),(907,-629,951),
                         (897,-634,956)],7),
    ('DR','IM2'):(I,2.65,[(930,-565,1135),(918,-583,1143),(898,-583,1150),(862,-569,1150),
                         (847,-569,1149)],9),
    ('A31','IM2'):('Instrument panel No.3 wire',2.42,[(727,-550,1170),
                       (747,-550,1171),(766,-554,1165),(792,-565,1149),(810,-569,1149)],9),
    ('DGD','IU4'):(D,2.6,[(876,-542,903),(871,-549,893),(871,-561,893)],4),
    ('IPG','IU4'):(I,2.6,[(904,-545,903),(907,-561,893)],4),
    ('GRI','IW3'):(R,2.7,[(655,-604,941),(675,-610,923),(723,-655,927),(784,-656,920),(836,-646,896),(865,-630,892),(870,-602,893)],15),
    ('DGD','IW3'):(D,2.7,[(886,-538,901),(889,-542,879),(905,-548,881),(908,-585,881),(908,-602,893)],5),
    ('ITR','IPG'):(I,4.6,[(936,-541,953),(914,-543,925)],11),
    ('J5','IF2'):(I,2.5,[(960,485,1055),(958,537,1039),(958,558,1021)],7),
    ('DGR','TP26'):(D,2.5,[(865,-519,1018),(861,-515,1048),(861,-508,1070),(861,-438,1073),(863,-414,1070)],8),
    ('TP25','Id4'):(D,1.9,[(873,-407,1038),(865,-414,1029),(862,-425,1014),(867,-451,1011),(866,-472,1014)],5),
    ('DGR','Id4'):(D,1.9,[(888,-516,1016),(892,-487,1014),(892,-472,1014)],5),
    ('JL','Ii1'):(D,1.8,[(775,697,778),(761,687,788),(752,687,800)],6),
    ('JR','Ij1'):(D,1.8,[(775,-685,778),(761,-682,788),(752,-682,800)],6),
    ('DML','Ii1'):(D,1.8,[(640,836,922),(624,829,922),(625,791,914),(665,770,880),(680,757,866),(684,724,841),(694,699,821),(712,687,800)],9),
    ('DMR','Ij1'):(D,1.8,[(640,-836,922),(624,-829,922),(625,-791,914),(665,-770,880),(680,-757,866),(684,-724,841),(694,-699,821),(712,-684,800)],9),
    ('DML','FDL'):('Front door wire sleeve L',1.8,[],8),
    ('DMR','FDR'):('Front door wire sleeve R',1.8,[],8),
    ('FDL','T30'):('Front door wire L',2.1,[(782,836,946),(796,833,1017),(797,833,1090)],11),
    ('FDR','T31'):('Front door wire R',2.1,[(782,-836,946),(796,-833,1017),(797,-833,1090)],11),
    ('IPC','T27'):(D,2.4,[(1001,635,1001),(1001,683,988)],9),
    ('IPC','IF2'):(D,3.4,[(1001,558,1021)],7),
}
BLOWER=[(887,-512,990),(887,-504,956),(884,-501,924),(885,-501,870),(899,-501,858)]
