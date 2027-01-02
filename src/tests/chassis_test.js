// Run after both meshes load in viewer/_t.html. Exercise the installed form
// handlers, diagram paths and steering linkage. Use the metric limits from RM0010U.
(() => {
  const T=window.T, $=id=>document.getElementById(id);
  function check(value,why){if(!value) throw Error('Chassis test failed · '+why);}
  const input=(id,v)=>{
    const s=$(id);
    s.value=String(v);
    s.oninput({target:s});
  };
  const unit=(id,v)=>{
    const s=$(id);
    s.value=String(v);
    s.oninput?.({target:s});
    s.onchange({target:s});
  };
  const has=(id,s)=>check($(id).innerHTML.includes(s),id+' missing '+s);
  const near=(id,v)=>check(Math.abs(+$(id).value-v)<1e-7,id+' conversion '+$(id).value+' vs '+v);

  // The CAN line tree disconnects T29. Keep its boundary warning separate
  // from RM000000PDJ00EX §5 and RM000001A5N000X §2.
  const dlc=T.WIR.ahc.dlc;
  check(dlc===T.WIR.brk.dlc,'D7 test panel in AHC and Brakes');
  for(const [name,limit] of [['SFI','54 to 69 Ω'],['VSC','54 to 67 Ω'],['CAN Bus Line','54 to 67 Ω']]){
    const row=dlc.c.find(([pins,how])=>pins==='D7-6 to D7-14' && how.startsWith(name));
    check(row && /ignition OFF/i.test(row[1]) && row[2].startsWith(limit),name+' CAN range');
    if(name==='CAN Bus Line'){
      check(/T29 disconnected/.test(row[1]) && /≤54.*≥67.*recheck/.test(row[2]),'T29 boundary warning');
    }
  }

  // RM000001ADW000X and RM000001AEI000X §4. The eye bush press is
  // conditional per RM000001DT1000X and RM000001AEF000X on both sides.
  const ahc=T.VW.ahc;
  for(const side of ['L','R'])for(const axle of ['Front','Rear']){
    const label='Replace a '+axle.toLowerCase()+' shock absorber', corner=ahc.side[label]+' '+side;
    const steps=ahc.J[label](corner), bush=axle+' shock lower bush '+side, bolt=axle+' shock lower bolt '+side;
    const at=f=>steps.findIndex(f), text=re=>at(q=>re.test(q.t));
    const support=text(/(?:support|secure) the frame on stands/i), drain=at(q=>q.s?.includes('AHC bleeder plug, '+corner) && /8\.3 N·m/.test(q.t));
    const hose=at(q=>q.m?.['AHC pressure hose, '+corner]), out=at(q=>q.o?.includes(bolt));
    const press=text(/skip both press operations/i), fit=text(/seat a new bush/i), seat=at(q=>q.r?.includes(bush));
    check(support>=0 && support<drain && drain<out && out<hose,corner+' pressure release');
    const cap='AHC bleeder cap, '+corner, screw='AHC bleeder plug, '+corner;
    check(steps[drain-1].m?.[cap]?.[2]<0 && !steps[drain-1].m[screw],corner+' open cap only');
    check(steps[drain].s.includes(cap) && !steps[drain].m?.[cap],corner+' cap back on');
    check(hose<press && press<fit && fit<seat && steps[press].s?.includes(bush) && steps[fit].s?.includes(bush),corner+' optional bush service');
    const refit=at(q=>q.r?.includes(bolt)), bleed=text(/complete Bleed the system/i);
    check(seat<refit && refit<bleed,corner+' lower mount');
    if(axle==='Front'){
      const nut='Front shock lower nut '+side;
      const remove=at(q=>q.o?.includes(nut)), install=at(q=>q.r?.includes(nut) && /135 N·m/.test(q.t));
      check(drain<remove && remove<out,corner+' nut off first');
      check(refit<install && install<bleed,corner+' nut torque');
    }else{
      check(/new bolt/i.test(steps[refit].t) && text(/stabilized.*98 N·m/i)>bleed,corner+' loaded rear bolt');
    }
  }

  // The central accumulator has its own drain and torque. The bleed
  // operation goes to the rear actuator on the selected side next.
  check(ahc.side['Bleed the system']==='front','AHC starting side selector');
  for(const side of ['L','R']){
    const corner='front '+side, central='AHC bleeder cap, accumulator';
    const cap='AHC bleeder cap, '+corner, rear='AHC bleeder cap, rear '+side;
    const sequence=ahc.J['Bleed the system'](corner), moves=sequence.flatMap(q=>Object.keys(q.m||{}));
    check(moves.length===2 && moves[0]===cap && moves[1]===rear,side+' actuator order');
    const release=ahc.J['Release the pressure'](corner);
    check(release.some(q=>q.m?.[cap] && !q.m[central]),side+' independent corner drain');
    check(release.some(q=>q.m?.[central] && !q.m[cap] && /6\.9 N·m/.test(q.t)),side+' central drain');
    check(release.some(q=>q.s?.includes(cap) && /8\.3 N·m/.test(q.t)),side+' corner bleed torque');
  }

  // RM000001DW8002X §§7 to 10, RM000001DWA000X §3, RM000001DUI000X §1.
  T.nav('ahc');
  unit('cu',1);
  for(const id of ['cf','cr','ca','cb'])input(id,'');
  input('ca',12);
  input('cb',5);
  has('cres','Globe result pending');
  for(const [front,rear] of [[6.4,5.6],[6.6,6.1],[7.2,6.1],[7.4,6.7]]){
    input('cf',front);
    input('cr',rear);
    for(const u of [145.038,1]){
      unit('cu',u);
      near('cf',front*u);near('cr',rear*u);near('ca',12);near('cb',5);
      has('cres','Front meets inspection');
      has('cres','Rear meets inspection');
      has('cres','class="ok">Lo minus Hi = 7 marks');
      check($('cres').innerHTML.includes('Also within')===(front>=6.6 && front<=7.2),'adjustment target');
    }
  }
  input('cb',5.01);has('cres','class="bad">Lo minus Hi');
  input('cf',7.401);has('cres','Globe result pending');
  input('cf',6.9);input('cr',5.599);has('cres','Globe result pending');
  input('cr','');unit('cu',145.038);check(!$('cr').value,'blank pressure converted');
  unit('cu',1);
  for(const id of ['cf','cr','ca','cb'])input(id,'');
  check(!$('cres').innerHTML,'pressure reset');

  // The 1999 brake drawing: one box for the ABS valves, one line to the rear axle, and no state for a system that a 1999 does not have.
  T.nav('brk');
  const B=T.VW.brk, names=Object.keys(B.S);
  check(names.join()==='rest,pump,brake,abs,lock,fail,park','brake states '+names);
  check(!('Bleed the brakes' in B.J),'the bleed waits for a 1999 source');
  const flow=id=>+$('f_'+id).dataset.v, lit=()=>[...document.querySelectorAll('#dia .lampon')].map(e=>e.dataset.on).join();
  B.go('brake');check(['mo','rl','w0','w1','w2','w3'].every(k=>flow(k)===1) && !lit(),'normal braking');
  B.go('abs');check(flow('w2')===-1 && flow('w3')===1 && lit()==='valves','ABS lowers the front left pressure');
  B.go('lock');check(lit()==='abs' && flow('w0')===1,'ABS light with the rear lock on');
  B.go('fail');check(lit()==='brake,buzz' && flow('ar')===0,'no booster pressure');
  B.go('rest');check(!lit(),'lights off at rest');
  // Each row enters measurements directly in both units, then converts back.
  // Near-limit values must preserve the distinction between < and <=.
  const limits=[
    ['bpf',1,false],['bpf',1.00001,true],['bpr',1,false],['bpr',1.00001,true],['bsh',1,false],['bsh',1.00001,true],
    ['bpp',1,true],['bpp',6,true],['bpp',.99999,false],['bpp',6.00001,false],['bprv',116,true],['bprv',115.999,false]
  ];
  for(const [id,mm,ok] of limits)for(const u of [1,25.4]){
    unit('bu',u);input(id,mm/u);
    for(const v of [u,u===1?25.4:1,u]){
      unit('bu',v);near(id,mm/v);has('bres','class="'+(ok?'ok':'bad')+'"');
    }
    input(id,'');
  }
  input('bcl',3);has('bres','class="bad"');input('bcl',6);has('bres','class="ok"');input('bcl',7);has('bres','class="bad"');
  input('bcl',4);unit('bu',1);near('bcl',4);has('bres','class="ok"');
  input('bcl',4.5);has('bres','class="bad"');
  input('bcl','');check(!$('bres').innerHTML,'brake reset');

  // The gear of a 1999 has a constant ratio. The page shows the way of the rack, and no angle or length.
  T.nav('str');
  // Vehicle left is positive scene X. Compare the actual mounted mesh
  // parents, before the rim rotates past its first half-turn.
  const offsetX=(name,x,y,z)=>{
    const e=T.find(name)[0].o.parent.matrix.elements;
    return e[0]*x+e[4]*y+e[8]*z+e[12]-x;
  };
  for(const sign of [-1,1]){
    input('stq',-10*sign);
    const rim=offsetX('Steering wheel',.37,1.105+.19*Math.cos(.42),-1.235+.19*Math.sin(.42));
    check(rim*sign>.15,'driver rim direction');
    for(const [side,x] of [['L',.81],['R',-.81]]){
      check(offsetX('Front wheel and tire '+side,x,.382,.39)*sign>.01,'front tire direction '+side);
      check(T.find('Steering wheel pad screw '+side)[0].o.parent===T.find('Steering wheel')[0].o.parent,
            'captive screw follows wheel '+side);
    }
    check(Math.sign(parseFloat($('stw').getAttribute('transform').slice(7)))===-sign,
          'diagram and wheel direction');
    input('stq',-50*sign);has('stqv','50% of the way');
  }
  const gear=T.VW.str.J['Remove the steering gear']();
  const atSpec=f=>gear.findIndex(f);
  const isolate=atSpec(q=>q.s?.includes('Negative battery cable') && /90 seconds/.test(q.t));
  const loosen=atSpec(q=>q.m?.['Steering wheel pad screw'] && q.o?.includes('Steering wheel lower cover No.2'));
  const pad=atSpec(q=>q.o?.includes('Steering wheel pad (airbag)'));
  const hub=atSpec(q=>q.o?.includes('Steering wheel nut'));
  const center=atSpec(q=>q.s?.includes('Spiral cable') && /resistance increases/.test(q.t));
  const nut=atSpec(q=>q.r?.includes('Steering wheel nut') && /Tighten its nut to the torque in the 1999/.test(q.t));
  const close=atSpec(q=>q.r?.includes('Steering wheel pad (airbag)') && /two screws to the torque in the 1999/.test(q.t));
  const power=atSpec(q=>q.s?.includes('Negative battery cable') && /reconnect battery/.test(q.t));
  check(isolate>=0 && isolate<loosen && loosen<pad && pad<hub,'isolate before pad and wheel');
  check(hub<center && center<nut && nut<close && close<power,'steering and SRS refit order');
  check(T.moveTogether('Steering wheel').filter(p=>p.d.part==='Steering wheel pad screw').length===2,
        'wheel retains both pad screws');
  for(const [x,side,inside,outside] of [[-100,'left','sal','sar'],[100,'right','sar','sal']]){
    input('stq',x);has('stm','100% of the way to the '+side);has('stqv','100% of the way to the '+side);
    has(inside,'to the '+side+', more');has(outside,'to the '+side+', less');
  }
  T.VW.str.beforeJob();
  has('stqv','straight ahead');has('sal','straight');has('sar','straight');
  check(Math.abs(offsetX('Steering wheel',.37,1.29,-1.16))<1e-6,'center wheel before disassembly');
  T.nav('');
  console.log('DLC3, shock mount sequences, chassis pressure checks, unit conversions, brake limits, brake states and rack travel passed.');
})();
