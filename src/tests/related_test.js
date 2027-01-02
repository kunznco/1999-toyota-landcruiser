// Run in _t.html after both viewer meshes are loaded.
(() => {
  const T=window.T, $=id=>document.getElementById(id);
  const btn=kind=>[...$('jo').querySelectorAll('[data-repair="'+kind+'"]')];
  const check=(v,label)=>{if(!v)throw Error('Related repairs · '+label)};
  const checkStep=(sys,n,i)=>{
    check(T.SY===sys && $('pt').textContent.startsWith(n),n);
    check($('pc').textContent.startsWith('Step '+(i+1)+' of '),n+' step '+(i+1));
    check($('jt').textContent===T.job[i].t,n+' content');
  };
  let count=0;
  for(const [sys,group] of Object.entries(T.PROC))for(const [n,rec] of Object.entries(group)){
    for(const [k,other,side] of rec[3]?.related||[]){
      const S=T.Y99.systems;
      if(S[k].gone || S[sys].gone || S[k].hold?.includes(other) || S[sys].hold?.includes(n))continue;
      check(T.VW[k].J[other],n+' → '+other);
      check(!side||side==='front L'||side==='rear L',other+' side');
      count++;
    }
  }
  T.nav('air');T.openTab('fix');
  const ac='Replace the compressor',shaft='Replace a front drive shaft';
  const idx=T.VW.air.J[ac]().findIndex(s=>s.t.includes(shaft));
  check(idx>0,'shaft reference');
  T.startJob(ac,'',idx);checkStep('air',ac,idx);
  btn('open').find(b=>b.textContent.includes(shaft)).click();
  checkStep('drv',shaft,0);
  check($('jc').value==='front L','LH shaft');
  check(T.jobTrail.length===1,'nested');
  $('jc').value='front R';$('jc').onchange();T.step(4);
  const next='Change the oil of both differentials';
  btn('open').find(b=>b.textContent.includes(next)).click();
  checkStep('drv',next,0);check(T.jobTrail.length===2,'depth');
  btn('back')[0].click();
  checkStep('drv',shaft,4);
  check($('jc').value==='front R','remember side');
  T.step(T.job.length-1);$('jn').click();
  checkStep('air',ac,idx);
  check(!T.jobTrail.length && !btn('back').length,'empty trail');
  check(!btn('open').some(b=>T.Y99.systems.air.hold.some(h=>b.textContent.includes(h))),'a repair that waits has a link');
  const cool='Find out why it does not cool';
  btn('open').find(b=>b.textContent.includes(cool)).click();
  checkStep('air',cool,0);
  check(!btn('open').some(b=>b.textContent.includes(ac)),'no recursive loop');
  $('je').click();checkStep('air',ac,idx);
  $('je').click();check(!T.job && !T.jobTrail.length,'closed');
  T.nav('');
  console.log('Related repairs',count,'links, LH preselection, RH restore, nesting, finish and back passed');
})();
