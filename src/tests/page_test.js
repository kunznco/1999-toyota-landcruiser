// runs every repair step, walkthrough sample, circuit, code, symptom and search entry in viewer/_t.html. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; }, cls = document.body.classList;
  // a tab in the background runs a timer once a second or less, and this test waits about 1000 times. A message has no such limit
  const port = new MessageChannel(), turns = []; port.port1.onmessage = () => turns.shift()(); const tick = () => new Promise(r => { turns.push(r); port.port2.postMessage(0); });
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason)); const wide = w => { if (document.documentElement.scrollWidth > innerWidth+1) bad('too wide: '+w+' '+document.documentElement.scrollWidth); };
  const vis = p => p.o.visible;
  try {
    for (const k in T.VW) {
      T.nav(k); await tick(); c('systems'); if (T.here().v !== k) bad(k+' place'); if (!$('hgt').hidden) bad(k+' height box'); if ($('t-wire').hidden !== !T.WIR[k]) bad(k+' wiring tab');
      for (const t of ['learn', 'fix', 'find', 'wire']) { if ($('t-'+t).hidden) continue; $('t-'+t).click(); await tick(); c('tabs'); const on = [...document.querySelectorAll('[role=tabpanel]')].filter(e => e.offsetParent); if (on.length !== 1 || on[0].id !== 'p-'+t) bad(k+' '+t+' panels '+on.map(e => e.id)); if (!on[0].innerText.trim()) bad(k+' '+t+' empty'); wide(k+' '+t); }
      $('t-learn').click(); for (const b of $('st').children) { b.click(); c('states'); await tick(); }
      for (const n in T.VW[k].J) {
        T.startJob(n); const ws = $('jc').options.length ? [...$('jc').options].map(o => o.value) : ['']; 
        for (const w of ws) {
          if (w) { $('jc').value = w; $('jc').onchange(); } const N = T.job.length; if (w && !$('pt').textContent.includes(',')) bad(k+' '+n+' no wheel in title');
          for (let i = 0; i < N; i++) {
            c('steps'); if (!cls.contains('play')) { bad(`${k} ${n} ${i} not in play`); break; } if (!$('pc').textContent.startsWith(`Step ${i+1} of ${N}`)) bad(`${k} ${n} ${i} count ${$('pc').textContent}`); if (!$('jt').textContent.trim()) bad(`${k} ${n} ${i} no text`); const s = T.job[i];
            for (const q of [...Object.keys(s.m || {}), ...s.s || []]) { const l = T.find(q); if (!l.length) bad(`${k} ${n} ${i} unknown part ${q}`); else if (l.every(T.never99)) bad(`${k} ${n} ${i} part of another year ${q}`); else if (!l.some(vis)) bad(`${k} ${n} ${i} hidden ${q}`); }
            if (!$('jf').hidden) c('steps with fasteners'); if (i % 4 === 0) { wide(`${k} ${n} ${i}`); await tick(); } if (i < N-1) $('jn').click();
          }
          if ($('jn').textContent !== 'Finish') bad(`${k} ${n} no finish`); if (w !== ws.at(-1)) T.startJob(n, w);
        }
        $('jn').click(); if (cls.contains('play') || T.job) bad(`${k} ${n} did not close`); if (T.FM.children.length) bad(`${k} ${n} marks left`); if (T.parts.some(p => p.lit)) bad(`${k} ${n} lit left`);
      }
      if (T.WIR[k]) { $('t-wire').click(); for (const w in T.WIR[k]) { $('wsel').value = w; $('wsel').onchange({target: $('wsel')}); c('circuits'); if (!T.WG || !T.WG.children.length) bad(`${k} ${w} no wires`); wide(k+' '+w); await tick(); } $('t-learn').click(); if (T.WG) bad(k+' wires left'); $('t-wire').click(); if (!T.WG) bad(k+' wires not back'); }
      $('t-find').click(); for (const o of [...$('co').options].slice(1)) { $('co').value = o.value; $('co').onchange({target: $('co')}); c('codes'); if (!$('coo').textContent) bad(k+' code '+o.value); } if (!$('cow').hidden) { $('cow').click(); if ($('p-wire').hidden) bad(k+' code to wires'); }
    }
    T.nav('sus'); await tick(); if (!cls.contains('sus') || !$('hgt').hidden || T.here().v !== 'sus') bad('sus'); $('home').click(); if (!T.SU) bad('home leaves sus'); T.nav(''); if (T.SU || cls.contains('sus')) bad('sus stays');
    const PS = T.parts.filter((p, i) => !T.never99(p) && (i % 40 === 0 ||
      (p.d.side!=='right' && ['Spark plugs','Torque converter','Radio receiver'].includes(p.d.part))));
    for(const p of PS){
      T.goPart(p);
      c('parts found');
      if(T.sel!==p || !vis(p)) bad('find '+p.d.part);
      $('rem').click();
      if(!cls.contains('play'))bad('walk '+p.d.part);
      const expected=T.steps?.length || 0;
      if(!expected || expected>T.parts.length || new Set(T.steps).size!==expected || T.steps.at(-1)!==p)
        bad('exploded view plan '+p.d.part);
      for(let i=0;i<expected;i++){
        if(!cls.contains('play') || !T.steps || $('pb').value!==i+1){
          bad('walk progress '+p.d.part+' step '+(i+1));
          break;
        }
        c('removal steps');
        $('jn').click();
      }
      if(cls.contains('play'))bad('walk open '+p.d.part);
      if(T.FM.children.length)bad('walk marks '+p.d.part);
      await tick(); }
    const kinds = {}; for (const q of ['front pads', 'P0171', 'C1252', 'coil', 'hard', 'cooling', '04465-60220', 'suspension', 'whole truck', 'coolant', 'oil', 'relay']) { $('q').value = q; $('q').oninput(); const n = document.querySelectorAll('#ql [role=option]').length; if (!n) bad('search '+q); for (let i = 0; i < Math.min(n, 9); i++) { $('q').value = q; $('q').oninput(); const o = document.getElementById('o'+i), h = o.textContent; o.click(); c('search results'); wide('search '+h); await tick(); if (cls.contains('play')) T.closePlay(); } }
    for (const q of ['globe', 'C1762', 'E5-21', 'navigation', 'VVT', 'ACIS', 'air injection pump']) for (const r of T.lookup(q).all ? T.lookup(q).l : []) bad('the search finds '+r.e.t+' for '+q);
    T.nav('');
  } catch (e) { bad('THROW '+e.stack.slice(0, 400)); }
  R.done = true;
})(); 'started'
