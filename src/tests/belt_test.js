// Run after _t.html has loaded both viewer meshes. Tests a physical
// movement of the actual geometry rather than the slider label.
(() => {
  const T=window.T, {crankTo,turnBelt,timingDrive,find}=T;
  function check(v,...msg) {if(!v)throw new Error('Timing check failed '+msg.join(' '));}
  check(timingDrive.teeth===211 && timingDrive.pitch===8 && timingDrive.gear===24,'wrong belt data');
  const l=timingDrive.path.reduce((sum,r)=>sum+r[0],0);
  check(Math.abs(l-1688)<.00001,'pitch length',l);
  for(const code of ['Timing belt','Timing belt idler No.1','Timing belt idler No.2',
    'Timing belt tensioner','Crankshaft position sensor rotor','Water pump',
    'Front A/C amplifier','Radio receiver bracket L','Radio receiver bracket R']){
    check(find(code).length===1,'missing or duplicated',code);
  }
  crankTo(7.5);
  const m=T.timingMesh;
  check(m && m.groups.size>=211*6,'missing cogs');
  const {xy,pos,norm,scale,groups}=m;
  const test=step=>{
    let max=0,min=Infinity;
    for(let i=0;i<pos.count;i++){
      const delta=scale*Math.hypot(pos.getX(i)-xy[2*i],pos.getY(i)-xy[2*i+1]);
      max=Math.max(max,delta);min=Math.min(min,delta);
      const n=Math.hypot(norm.getX(i),norm.getY(i),norm.getZ(i));
      check(n>.97 && n<1.03,'normal',n,i);
    }
    check(max<step*1.13+.03 && min>step*.87-.03,'travel',step,min,max);
  };
  test(4);
  for(const a of [14.6,15,30.1,45,90,171,350,359,363,540,675,719.2,720]){
    crankTo(a);test(a%15*8/15);
  }
  turnBelt(0);
  check(m.last===0,'not reset');
  console.log('Timing path',Math.round(l),'mm. Tooth cross-sections',groups.size,'at',pos.count,'vertices. Cycle passed.');
})();

// Check the 2006 US removal setting and the independent return of the
// camshaft marks during refitting. Exercise actual buttons and meshes.
(() => {
  const T=window.T, $=s=>document.getElementById(s), {find,EC}=T;
  function check(v,m){if(!v)throw Error('2006 service animation · '+m);}
  T.nav('eng');
  const rot=(name,a)=>{
    const p=find(name)[0];
    let delta=p.o.quaternion.clone().multiply(p.q0.clone().invert());
    check(Math.abs(Math.abs(delta.w)-Math.abs(Math.cos(a*Math.PI/360)))<.00001,name+' rotation');
  };
  const move=(n,v=true)=>check(find(n).every(p=>!!p.mv===v),'assembly move '+n);
  $('eva').value='23';$('eva').oninput({target:$('eva')});
  $('ekb').click();
  check(EC.th===675 && EC.va===0 && $('ekv').textContent.includes('45° BTDC'),'BTDC button');
  rot('Crankshaft',675);rot('Camshaft timing pulley L',337.5);
  for(const [cyl,deg] of Object.entries(EC.fire)){
    check(Math.abs(T.strokeAt(+cyl,deg)-(EC.l+EC.r))<.00001,'firing TDC '+cyl);
    for(const [ex,lo,hi] of [[1,134,363],[0,375,599]]){
      for(const v of [0,45]){
        EC.va=v;
        const s=deg-(ex?0:v),lift=d=>T.liftAt(+cyl,ex,d+s);
        check(!lift(lo-.1)&&!lift(hi+.1)&&lift(lo+.1)>0&&lift(hi-.1)>0,'valve events '+cyl);
      }
    }
  }
  $('ekz').click();
  check(EC.th===0&&EC.va===0,'TDC button');
  if(T.VW.eng.J['Replace the timing belt']){                              // this repair waits for the 1999 manual
  T.startJob('Replace the timing belt');
  const j=T.job;
  const align=j.findIndex(q=>q.cam===0), remove=j.findIndex(q=>q.m?.['Timing belt tensioner']);
  check(align>remove && remove>0,'ordered angles');
  const rcover='Timing belt cover No.3 R';
  const rseal='Timing belt cover No.3 gasket R', lseal='Timing belt cover No.3 gasket L';
  check(find(rseal).length===1&&find(lseal).length===1,'upper seals');
  const atCover=j.findIndex(q=>q.m?.[rcover]);
  T.step(atCover);move(rseal);move(lseal,false);
  T.step(atCover+1);check(find(rseal)[0].hid&&!find(lseal)[0].hid,'gasket side');
  T.step(remove);check(EC.th===675&&EC.camAngle===675,'release point');
  T.step(align);check(EC.th===675&&EC.camAngle===0,'independent cam setting');
  rot('Crankshaft',675);rot('Camshaft timing pulley L',0);
  check(find('Timing belt')[0].hid,'belt removed');
  T.step(align+1);check(EC.th===0&&EC.camAngle===0,'TDC for install');
  T.step(align-1);check(EC.th===675&&EC.camAngle===675,'previous step');
  T.step(j.findIndex(q=>q.m?.['Power steering pump']));move('Power steering pump pulley');
  T.step(j.findIndex(q=>q.m?.['A/C compressor']));move('A/C clutch pressure plate');
  T.step(j.length-1);
  for(const n of [rseal,lseal,'Timing belt','Drive belt','Fan','Fan pulley','Engine under cover','Radiator','V-bank cover','A/C clutch pressure plate']){
    check(find(n).length===1&&!find(n)[0].hid,'restore '+n);
  }
  T.closePlay();
  }
  T.startJob('Measure the compression');
  const plate=find('Throttle valve')[0], n=T.job.findIndex(q=>q.throttle);
  T.step(n);rot('Throttle valve',90);
  check(plate.sp && Math.abs(plate.o.quaternion.x)>.65,'butterfly open');
  T.step(n-1);rot('Throttle valve',0);
  T.step(n+1);T.closePlay();rot('Throttle valve',0);
  T.nav('');
  console.log('Timing marks, firing order, valve events and compression setup passed.');
})();
