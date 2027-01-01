// checks the 1999 data in viewer/_t.html: it names real systems, repairs and parts, each fact has a source, the page leaves out what a 1999
// does not have, and the facts, the codes, the specifications and the part numbers open. only99_test.js reads the text. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; };
  const port = new MessageChannel(), turns = []; port.port1.onmessage = () => turns.shift()(); const tick = () => new Promise(r => { turns.push(r); port.port2.postMessage(0); });   // no timers: a tab in the background runs them once a second or less
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  try {
    const Y = T.Y99, O = T.O99, srcs = (l, m) => { if (!(l || []).length) bad(m+' has no source'); for (const s of l || []) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad(m+' source '+s); };
    const named = new Set(T.parts.map(p => p.d.part)), groups = new Set(T.parts.map(p => p.d.asm)), heads = () => [...$('y99body').querySelectorAll('h2')].map(h => h.textContent);
    // the systems and the repairs
    for (const k in Y.systems) {
      const S = Y.systems[k]; if (S.gone) { c('systems left out'); if (T.VW[k]) bad('the page has '+k); continue; }
      c('systems in the data'); if (!T.VW[k] && k !== 'sus') { bad('unknown system '+k); continue; } if (!S.note) bad(k+' has no note'); srcs(S.src, k);
      for (const n in S.repairs || {}) { c('repair facts'); if (!T.VW[k].J[n] && !(S.hold || []).includes(n)) bad(k+' unknown repair '+n); if (typeof S.repairs[n] !== 'string') bad(k+' '+n+' fact'); }
      for (const n of S.hold || []) { c('repairs that wait'); if (T.VW[k].J[n]) bad(k+' shows a repair that waits: '+n); }
      for (const n of S.drop || []) if (T.VW[k].SYM[n] || T.VW[k].states().some(q => q[1] === n)) bad(k+' shows '+n);
    }
    for (const k in T.VW) if (!Y.systems[k]) bad('no 1999 facts for '+k);
    if (Object.keys(T.WIR).length || Object.keys(T.PIN).length) bad('the page has circuits with no 1999 wiring book');
    for (const g of Y.glance) { c('facts'); if (!g.k || !g.v) bad('fact '+JSON.stringify(g)); } srcs(Y.sources, 'the edition');
    const rows = [...$('go').children].map(l => l.firstChild); if (rows.length !== Object.keys(T.VW).length+1) bad('home list '+rows.length);
    for (const k in T.VW) {
      T.nav(k); await tick(); const e = $('y99sys'), held = Y.systems[k].hold || []; if (e.hidden || !e.textContent.startsWith(Y.systems[k].note)) bad(k+' facts'); $('t-fix').click(); await tick();
      if ($('jb').children.length !== Object.keys(T.VW[k].J).length) bad(k+' repair list'); if ($('y99fix').hidden !== !held.length || $('y99fix').querySelectorAll('li').length !== held.length) bad(k+' list of repairs that wait'); c('repair lists');
      if (document.documentElement.scrollWidth > innerWidth+1) bad('too wide: '+k);
    }
    // the parts: a part that a 1999 does not have never shows, and a part of an option shows only when it is open
    for (const g of Y.parts) {
      c('part groups'); if (!['absent', 'option', 'differs'].includes(g.fit)) bad('parts fit '+g.fit); if (g.fit !== 'absent') { if (!g.note) bad('parts without a note'); srcs(g.src, 'parts: '+g.note); }
      for (const n of g.names || []) if (!named.has(n)) bad('unknown part '+n); for (const n of g.groups || []) if (!groups.has(n)) bad('unknown group '+n);
    }
    T.wholeTruck(); await tick(); const never = T.parts.filter(T.never99), option = T.parts.filter(p => (T.fitPart(p) || {}).fit === 'option'); R.n['parts left out'] = never.length; R.n['parts of an option'] = option.length; if (never.length < 200 || option.length < 20) bad('parts left out '+never.length+' '+option.length);
    const out = [...never, ...option]; if (out.some(p => p.o.visible)) bad('the whole truck shows '+out.find(p => p.o.visible).d.part); if (out.some(p => T.ghosted(p))) bad('a part that is left out is in the ghost');
    if (T.parts.filter(p => !T.fitPart(p) && p.o.visible).length < 1500) bad('the whole truck lost other parts');
    const rack = option.find(p => p.d.asm === 'Roof rack'); T.goPart(rack); await tick(); if (!rack.o.visible) bad('an opened part does not show'); if (option.some(p => p.d.asm === 'Roof rack' && !p.o.visible)) bad('the parts of the same group do not show'); if (option.some(p => p.d.part === 'Side step' && p.o.visible)) bad('an opened part shows another group'); if (never.some(p => p.o.visible)) bad('an opened part shows a part that is left out');
    if (!$('info').textContent.includes(T.fitPart(rack).note)) bad('the card of an option has no note'); T.pick(null); T.wholeTruck(); await tick(); if (rack.o.visible) bad('the part stays after it is closed');
    const dif = T.parts.filter(p => (T.fitPart(p) || {}).fit === 'differs'), meter = dif.find(p => p.d.part === 'Combination meter'); R.n['parts with a note'] = dif.length; if (!meter || dif.some(p => !p.o.visible)) bad('a part with a note does not show');
    if (meter) { T.goPart(meter); await tick(); if (!$('info').textContent.includes(T.fitPart(meter).note)) bad('the card has no note'); T.pick(null); T.wholeTruck(); await tick(); }
    for (const k in T.VW) { T.nav(k); await tick(); const p = never.find(q => q.o.visible); if (p) bad(k+' shows '+p.d.part); }
    for (const v in T.inspectionViews) { T.inspectView(v); const p = never.find(q => q.o.visible); if (p) bad('close-up '+v+' shows '+p.d.part); c('close-ups'); } T.wholeTruck(); await tick();
    for (const n in O.torque) if (!named.has(n)) bad('torque of an unknown part '+n); for (const n of O.views) if (T.inspectionViews[n]) bad('close-up '+n+' is still there');
    // the facts window
    if (!$('y99sys').hidden) bad('the facts stay on the whole truck'); if ($('y99sus').hidden || !$('y99sus').textContent.includes(Y.systems.sus.note)) bad('suspension facts');
    $('y99b').click(); await tick(); if (!$('y99').open) bad('the facts did not open'); if ($('y99body').querySelectorAll('.ys > li').length !== Object.keys(T.VW).length+1) bad('list of systems'); if (document.documentElement.scrollWidth > innerWidth+1) bad('facts too wide');
    $('y99body').querySelector('.ys button').click(); await tick(); if ($('y99').open) bad('the facts did not close'); if (!document.body.classList.contains('sus')) bad('the facts did not go to the suspension view');
    T.factOpen('trn'); await tick(); if (!$('y99').open || !$('y99-trn')) bad('facts of one system'); $('y99x').click(); if ($('y99').open) bad('close button'); T.wholeTruck();
    // the fuses and the specifications: the list is whole, each fuse has one position, and the list opens at a fuse
    const F = Y.fuses, pos = F.boxes.flatMap(b => b.rows.flat()).filter(x => x > 0).sort((a, b) => a-b); R.n.fuses = F.list.length;
    if (F.list.some((f, i) => f.n !== i+1 || !f.name || !(f.amps > 0))) bad('fuse list'); if (pos.join() !== F.list.map(f => f.n).join()) bad('fuse positions'); srcs(F.src, 'the fuses');
    T.f99Open(27); await tick(); if (!$('f99').open) bad('the fuses did not open'); const on = $('f99body').querySelector('li.on'); if (!on || !on.textContent.includes('DIFF') || !on.textContent.includes('Rear differential lock')) bad('fuse 27');
    if ($('f99body').querySelectorAll('.f99g button').length !== F.list.length || $('f99body').querySelectorAll('.f99l li').length !== F.list.length) bad('fuse cells'); $('f99body').querySelector('.f99g button[data-n="43"]').click(); await tick(); if (!$('f99body').querySelector('li.on').textContent.includes(F.none)) bad('fuse with no circuit');
    if (document.documentElement.scrollWidth > innerWidth+1) bad('fuses too wide'); $('f99x').click(); if ($('f99').open) bad('the fuses did not close');
    for (const g of Y.specs) { c('spec groups'); if (!g.h) bad('spec group'); srcs(g.src, g.h); for (const r of g.rows) { c('spec values'); if (r.length !== 2 || !r[0] || !r[1]) bad('spec row '+r); } }
    T.factOpen('specs'); await tick(); if (!heads().includes('Specifications') || $('y99body').querySelectorAll('h3').length !== Y.specs.length) bad('specifications'); $('y99x').click();
    T.factOpen('fuses'); await tick(); [...$('y99body').querySelectorAll('button')].find(b => b.textContent === 'Open the fuse map').click(); await tick(); if (!$('fuseDialog').open) bad('the facts do not open the fuse map');
    $('fuseAll').click(); await tick(); if (!$('f99').open) bad('the fuse map does not open the list'); $('f99x').click(); $('fuseClose').click(); $('y99x').click();
    { const e = T.lookup('throttle fuse').l.map(r => r.e).find(x => x.t === '#12 · THROTTLE · 15 A'); if (!e) bad('search: no fuse'); else { e.f(); await tick(); if (!$('fuseDialog').open || $('fuseList').value !== '12') bad('the search does not open the map at the fuse'); $('fuseClose').click(); c('search opens the fuse map'); } }
    // the trouble codes: only the codes of the list and the 1999 codes, each with its note
    const all = Object.values(T.VW).flatMap(D => Object.keys(D.CODE || {})); for (const x of all) { c('general codes'); if (!O.codes.includes(x)) bad('code that is not on the list '+x); } for (const x of O.codes) if (!all.includes(x)) bad('the list names an unknown code '+x);
    for (const k in Y.codes.add) for (const a of Y.codes.add[k]) { c('Toyota codes'); if (!T.VW[k] || all.includes(a.c)) bad('Toyota code '+a.c); if (!a.t) bad('code with no text '+a.c); if (a.part && !named.has(a.part)) bad('code with an unknown part '+a.c); srcs(a.src, 'code '+a.c); }
    const pickCode = async (k, x) => { T.nav(k); $('t-find').click(); $('co').value = x; $('co').onchange({target: $('co')}); await tick(); return $('coy').hidden ? '' : $('coy').textContent; };
    for (const [k, x, w, v] of [['ign', 'P1340', 'igniter No. 8', Y.codes.owner], ['ign', 'P0300', 'misfire', Y.codes.generic], ['brk', 'C1252', '', Y.codes.notes.C1252.note]]) { const t = await pickCode(k, x); if (!t.startsWith(v)) bad('note of code '+x+': '+t.slice(0, 60)); if (!$('coo').textContent.includes(w)) bad('text of code '+x); c('code notes'); }
    await pickCode('ign', ''); if (!$('coy').hidden) bad('the code note stays'); T.factOpen('codes'); await tick(); if (!$('y99-codes')) bad('no codes in the facts'); $('y99x').click(); T.wholeTruck(); await tick();
    // the search leaves out what the page leaves out, and marks an option
    const hit = (q, t) => T.lookup(q).l.map(r => r.e).find(e => e.t === t); for (const q of ['C1761', 'P0010', 'P0412', 'C1249']) if (T.lookup(q).l.some(r => r.e.t === q)) bad('the search finds '+q);
    for (const [q, t] of [['roof rack', T.label(rack)], ['side step', T.label(option.find(p => p.d.part === 'Side step'))]]) { const e = hit(q, t); if (!e || e.y !== 'op') bad('search: option '+t); else c('options in the search'); }
    // the part numbers
    const L9 = Y.pn.list; R.n['part numbers'] = Object.keys(L9).length; if (R.n['part numbers'] < 50) bad('part numbers: '+R.n['part numbers']);
    for (const [k, e] of Object.entries(L9)) { if (![e.n, e.L, e.R].some(x => /^[0-9A-Z]{5}-[0-9A-Z]{5}(-[0-9A-Z]{2})?$/.test(x || ''))) bad('not a part number: '+k); if (!named.has(k)) bad('number for an unknown part '+k); else c('numbers on a part of the model'); }
    const card = async (name, words) => { const p = T.parts.find(q => q.d.part === name); if (!p) return bad('no part '+name); T.goPart(p); await tick(); const t = $('info').textContent, s = $('pl').textContent; for (const w of words) if (!t.includes(w)) bad('card of '+name+' has no "'+w+'"'); if (/\d{5}-\d{5}/.test(words[0]) && !s.includes(words[0])) bad('label of '+name); c('cards'); };
    await card('Front brake pads', ['04465-60220', "Toyota's parts site"]); await card('Air cleaner element', ['17801-50040']); await card('Radiator grille', [Y.edition.nopn]); await card('Front hub nuts', ['131 N·m']); { const p = T.parts.find(q => !T.never99(q) && !O.torque[q.d.part] && T.torque99(q) === Y.edition.look); if (!p) bad('no torque to look up'); else await card(p.d.part, [Y.edition.look]); }
    const tie = T.parts.find(q => q.d.part === 'Tie rod end' && q.d.side === 'left'); if (!tie || T.pn99(tie) !== '45047-69100') bad('the left tie rod end has the wrong number');
    if (!T.lookup('04465-60220').l.some(r => /Front brake pads/.test(r.e.t))) bad('the search does not find a part number'); if (T.lookup('04465-60230').l.some(r => r.e.k === 'Part')) bad('the search finds a number of another year');
    T.pick(null); T.wholeTruck(); await tick();
  } catch (e) { bad('stopped: '+e.stack.slice(0, 300)); }
  R.done = true;
})();
