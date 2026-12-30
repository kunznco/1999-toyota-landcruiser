// checks the 1999 marks in viewer/_t.html: the data names real systems and repairs, the lists show the tags, and the notes open. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; }, tick = () => new Promise(r => setTimeout(r));
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  try {
    const Y = T.Y99, kinds = Object.keys(T.FIT);
    for (const k in Y.systems) {
      const S = Y.systems[k]; c('systems in the data'); if (!T.VW[k] && k !== 'sus') { bad('unknown system '+k); continue; } if (!kinds.includes(S.fit)) bad(k+' fit '+S.fit); if (S.fit !== 'check' && !S.note) bad(k+' has no note'); if (S.fit !== 'check' && !(S.src || []).length) bad(k+' has no source'); if (S.all && !kinds.includes(S.all)) bad(k+' all '+S.all);
      for (const n in S.repairs || {}) { c('repairs in the data'); if (!T.VW[k] || !T.VW[k].J[n]) bad(k+' unknown repair '+n); if (!kinds.includes(S.repairs[n].fit)) bad(k+' '+n+' fit'); if (!S.repairs[n].note) bad(k+' '+n+' has no note'); }
      for (const s of S.src || []) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad(k+' source '+s);
    }
    for (const g of Y.glance) { c('facts'); if (!g.k || !g.v) bad('fact '+JSON.stringify(g)); }
    for (const s of Y.sources) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad('source '+s);
    const rows = [...$('go').children].map(l => l.firstChild), gone = rows.map(b => b.classList.contains('gone')); if (gone.lastIndexOf(false) > gone.indexOf(true) && gone.includes(true)) bad('a system that a 1999 does not have is not at the end of the list');
    if (rows.length !== Object.keys(T.VW).length+1) bad('home list '+rows.length);
    for (const k in T.VW) {
      T.nav(k); await tick(); c('system notes'); const f = T.fitOf(k), e = $('y99sys'); if (e.hidden || !e.textContent.includes(T.FIT[f.fit][0])) bad(k+' note'); $('t-fix').click(); await tick(); if ($('y99fix').hidden) bad(k+' repair note');
      const tags = [...$('jb').querySelectorAll('.fit')].length, want = Object.keys(T.VW[k].J).filter(n => T.fitOf(k, n).fit !== 'check').length; if (tags !== want) bad(`${k} repair tags ${tags} of ${want}`); c('repair lists');
      if (document.documentElement.scrollWidth > innerWidth+1) bad('too wide: '+k);
    }
    // the parts that a 1999 does not have: the data names real parts, the whole truck leaves them out, and a system that a 1999 does not have shows them
    const named = new Set(T.parts.map(p => p.d.part)), groups = new Set(T.parts.map(p => p.d.asm));
    for (const g of Y.parts) {
      c('part groups'); if (!kinds.includes(g.fit) || g.fit === 'check' || g.fit === 'same') bad('parts fit '+g.fit); if (!g.note) bad('parts without a note'); if (!(g.src || []).length) bad('parts without a source: '+g.note);
      for (const s of g.src || []) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad('parts source '+s);
      for (const n of g.names || []) if (!named.has(n)) bad('unknown part '+n); for (const n of g.groups || []) if (!groups.has(n)) bad('unknown group '+n);
    }
    T.wholeTruck(); await tick(); const out99 = T.parts.filter(p => ['absent', 'option'].includes((T.fitPart(p) || {}).fit)); R.n['parts left out'] = out99.length; if (out99.length < 100) bad('parts left out '+out99.length);
    if (out99.some(p => p.o.visible)) bad('the whole truck shows a part that a 1999 does not have: '+out99.find(p => p.o.visible).d.part); if (out99.some(p => T.ghosted(p))) bad('a part that a 1999 does not have is in the ghost');
    if (T.parts.filter(p => !T.fitPart(p) && !p.o.visible).length > 0 && T.parts.filter(p => !T.fitPart(p) && p.o.visible).length < 1500) bad('the whole truck lost other parts');
    const rackPart = out99.find(p => p.d.asm === 'Roof rack'); T.goPart(rackPart); await tick(); if (!rackPart.o.visible) bad('an opened part does not show'); if (out99.some(p => p.d.asm === 'Roof rack' && !p.o.visible)) bad('the parts of the same group do not show'); if (out99.some(p => p.d.part === 'Side step' && p.o.visible)) bad('an opened part shows another group'); if (!$('info').textContent.includes('On a 1999')) bad('the part card has no 1999 line'); if (!$('info').textContent.includes('Only with the option')) bad('the card of the roof rack does not say that it is an option'); c('part card');
    T.pick(null); T.wholeTruck(); await tick(); if (rackPart.o.visible) bad('the part stays after it is closed');
    const dif = T.parts.filter(p => (T.fitPart(p) || {}).fit === 'differs'), meter = dif.find(p => p.d.part === 'Combination meter'); R.n['parts drawn as 1999'] = dif.length; if (!meter || dif.some(p => !p.o.visible)) bad('the whole truck does not show a part that differs');
    if (meter) { T.goPart(meter); await tick(); const t = $('info').textContent; if (!t.includes('Differs on a 1999') || !t.includes('Part number (2006)')) bad('the card of a part that differs'); if (out99.some(p => p.o.visible)) bad('a part that differs brings back the parts left out'); T.pick(null); T.wholeTruck(); await tick(); c('card of a part that differs'); }
    T.nav('ahc'); await tick(); if (!out99.some(p => p.d.asm === 'Height control (AHC)' && p.o.visible)) bad('the AHC view does not show the AHC parts'); c('absent system shows its parts');
    T.nav('brk'); await tick(); if (out99.some(p => /^(Front|Rear) tire pressure/.test(p.d.part) && p.o.visible)) bad('the brake view shows the tire pressure parts');
    T.wholeTruck(); await tick(); if (!$('y99sys').hidden) bad('note stays on the whole truck'); if ($('y99sus').hidden || !$('y99sus').textContent.includes(T.FIT[T.fitOf('sus').fit][0])) bad('suspension note'); if (!rows[0].querySelector('.fit')) bad('suspension tag');
    $('y99b').click(); await tick(); if (!$('y99').open) bad('notes did not open'); if ($('y99body').querySelectorAll('.ys > li').length !== Object.keys(T.VW).length+1) bad('notes list'); if (![...$('y99body').querySelectorAll('h2')].some(h => h.textContent === 'Left out of the 1999 truck')) bad('no list of the parts left out'); if (![...$('y99body').querySelectorAll('h2')].some(h => h.textContent === 'Drawn as the 1999 part')) bad('no list of the parts drawn as 1999'); c('dialog');
    const first = $('y99body').querySelector('.ys button'); first.click(); await tick(); if ($('y99').open) bad('notes did not close'); if (!document.body.classList.contains('sus')) bad('notes did not go to the suspension view');
    T.fitOpen('trn'); await tick(); if (!$('y99').open || !$('y99-trn')) bad('notes for one system'); $('y99x').click(); if ($('y99').open) bad('close button'); T.wholeTruck();
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
