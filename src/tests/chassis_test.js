// Run after both meshes load in viewer/_t.html. Exercise the steering slider, the
// linkage and the order of the steps around the steering wheel airbag.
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

  // This rack moves 89 mm per side. These angles are model behavior only.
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
    input('stq',-50*sign);has('stqv','% to the ');
  }
  const gear=T.VW.str.J['Remove the steering gear']();
  const atSpec=f=>gear.findIndex(f);
  const isolate=atSpec(q=>q.s?.includes('Negative battery cable') && /90 seconds/.test(q.t));
  const loosen=atSpec(q=>q.m?.['Steering wheel pad screw'] && q.o?.includes('Steering wheel lower cover No.2'));
  const pad=atSpec(q=>q.o?.includes('Steering wheel pad (airbag)'));
  const hub=atSpec(q=>q.o?.includes('Steering wheel nut'));
  const center=atSpec(q=>q.s?.includes('Spiral cable') && /resistance increases/.test(q.t));
  const nut=atSpec(q=>q.r?.includes('Steering wheel nut'));
  const close=atSpec(q=>q.r?.includes('Steering wheel pad (airbag)'));
  const power=atSpec(q=>q.s?.includes('Negative battery cable') && /reconnect battery/.test(q.t));
  check(isolate>=0 && isolate<loosen && loosen<pad && pad<hub,'isolate before pad and wheel');
  check(hub<center && center<nut && nut<close && close<power,'steering and SRS refit order');
  check(T.moveTogether('Steering wheel').filter(p=>p.d.part==='Steering wheel pad screw').length===2,
        'wheel retains both pad screws');
  for(const [x,side,inside,outside] of [[-100,'left','sal','sar'],[100,'right','sar','sal']]){
    input('stq',x);has('stqv','100% to the '+side);
    check(parseFloat($(inside).textContent)>parseFloat($(outside).textContent),'inside wheel turns more');
  }
  T.VW.str.beforeJob();
  has('stqv','straight ahead');has('sal','straight');has('sar','straight');
  check(Math.abs(offsetX('Steering wheel',.37,1.29,-1.16))<1e-6,'center wheel before disassembly');
  T.nav('');
  console.log('Steering: rim, wheels, rack, and the order of the airbag steps passed.');
})();
