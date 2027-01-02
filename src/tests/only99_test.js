// walks through each screen of viewer/_t.html and reads the text a person sees. It fails on a word about another model year, on a value
// that no 1999 source gives (the owner's manual of 1999 itself lists three AHC fuses with no circuit), and on text that is empty or broken. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, seen = new Set(), c = k => { R.n[k] = (R.n[k] || 0)+1; }, bad = m => { if (R.err.length < 60 && !R.err.includes(m)) R.err.push(m); };
  const port = new MessageChannel(), turns = []; port.port1.onmessage = () => turns.shift()(); const tick = () => new Promise(r => { turns.push(r); port.port2.postMessage(0); });
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  const OTHER = /\b200[3-9]\b|VVT|\bACIS\b|\bAHC\b|height control|\bVSC\b|\bTRAC\b|A750|\bRM0|\bNCF2|\bEM00|EWD5|air[- ]fuel|navigation|air injection|tire pressure (?:valve|warn|trans)|undefined|\[object/i, CASED = /\bCAN\b|\bNaN\b|\bA\/F\b/;
  const scan = at => { c('screens'); for (const l of document.body.innerText.split('\n')) if (!seen.has(l)) { seen.add(l); if ((OTHER.test(l) || CASED.test(l)) && !/^#\d+ · AHC/.test(l)) bad(at+': '+l.slice(0, 170)); } };
  const values = (at, t) => { const keep = [...T.O99.keep, ...Object.values(T.O99.torque)]; for (const k in T.Y99.systems) keep.push(...T.Y99.systems[k].keep || []); for (const m of t.match(/\d[\d.,]* ?(?:N·m|ft·lbf|kPa|MPa|psi|Ω|mm\b)[^.;]{0,24}/g) || []) if (!keep.some(v => v.includes(m.trim()) || m.startsWith(v) || v.includes(m.split(')')[0]))) bad(at+' has a value: '+m); };
  const unfold = () => document.querySelectorAll('aside details').forEach(d => { d.open = true; });
  try {
    T.wholeTruck(); await tick(); unfold(); scan('home');
    T.nav('sus'); await tick(); unfold(); scan('suspension');
    for (const k in T.VW) {
      T.nav(k); await tick(); unfold(); scan(k); c('systems');
      for (const b of [...$('st').children]) { b.click(); await tick(); scan(k+' state '+b.textContent); if (b.checkVisibility() && !$('cap').textContent) bad(k+' state with no text: '+b.textContent); }
      for (const t of ['fix', 'find']) { if ($('t-'+t).hidden) continue; $('t-'+t).click(); await tick(); unfold(); scan(k+' '+t); }
      for (const o of [...$('co').options]) if (o.value) { $('co').value = o.value; $('co').onchange({target: $('co')}); scan('code '+o.value); if (!$('coo').textContent) bad('code with no text '+o.value); c('codes'); }
      if (!$('t-wire').hidden) bad(k+' shows the Wiring tab');
      for (const n in T.VW[k].J) {
        T.nav(k); T.startJob(n); c('repairs'); const N = +$('pb').max;
        for (let i = 0; i < N; i++) { const t = $('jt').textContent; c('steps'); if (t.length < 12) bad(`${k} ${n} step ${i+1} is empty`); values(`${k} ${n} step ${i+1}`, t); scan(`${k} ${n} step ${i+1}`); if (i < N-1) $('jn').click(); }
      }
    }
    T.wholeTruck(); const held = Object.entries(T.Y99.systems).flatMap(([k, s]) => s.hold || []); R.n['repairs that wait'] = held.length;
    for (const p of T.parts) { if (T.never99(p)) continue; T.goPart(p); c('part cards'); scan('part '+p.d.part); values('part '+p.d.part, $('info').textContent.replace(/Tolerance±[\d.]+ mm/, '')); if (!p.o.visible) bad('a part does not show: '+p.d.part); }
    T.pick(null); T.wholeTruck(); await tick();
    for (const p of T.parts) if (T.never99(p) && p.o.visible) bad('a part of another year shows: '+p.d.part);
    T.factOpen(); await tick(); document.querySelectorAll('#y99 details').forEach(d => { d.open = true; }); scan('facts'); $('y99x').click();
    T.fuseOpen(); await tick(); scan('fuse map'); $('fuseClose').click(); T.svcOpen(); await tick(); document.querySelectorAll('#svc details').forEach(d => { d.open = true; }); scan('service plan'); $('svcx').click();
    for (const v in T.inspectionViews) { T.inspectView(v); c('close-ups'); scan('close-up '+v); if (!T.parts.some(p => p.o.visible)) bad('empty close-up '+v); }
    T.wholeTruck(); await tick();
  } catch (e) { bad('stopped: '+e.stack.slice(0, 300)); }
  R.done = true;
})();
