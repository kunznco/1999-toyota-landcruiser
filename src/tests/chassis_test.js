// Run after both meshes load in viewer/_t.html. Exercise the installed form
// handlers, diagram paths and steering linkage.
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
  console.log('Unit conversions, brake limits, brake states and rack travel passed.');
})();
