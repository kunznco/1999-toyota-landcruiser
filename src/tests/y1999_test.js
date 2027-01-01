// checks the 1999 marks in viewer/_t.html: the data names real systems and repairs, the lists show the tags, and the notes open. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; };
  const port = new MessageChannel(), turns = []; port.port1.onmessage = () => turns.shift()(); const tick = () => new Promise(r => { turns.push(r); port.port2.postMessage(0); });   // no timers: a tab in the background runs them once a second or less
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
    // the 1999 fuses and specifications: the list is whole, each fuse has one position, and the list opens at a fuse
    const F = Y.fuses, pos = F.boxes.flatMap(b => b.rows.flat()).filter(x => x > 0).sort((a, b) => a-b); R.n['1999 fuses'] = F.list.length;
    if (F.list.some((f, i) => f.n !== i+1 || !f.name || !(f.amps > 0))) bad('1999 fuse list'); if (pos.join() !== F.list.map(f => f.n).join()) bad('1999 fuse positions'); if (!(F.src || []).length) bad('1999 fuses without a source');
    T.f99Open(27); await tick(); if (!$('f99').open) bad('1999 fuses did not open'); const on = $('f99body').querySelector('li.on'); if (!on || !on.textContent.includes('DIFF') || !on.textContent.includes('Rear differential lock')) bad('1999 fuse 27');
    if ($('f99body').querySelectorAll('.f99g button').length !== F.list.length || $('f99body').querySelectorAll('.f99l li').length !== F.list.length) bad('1999 fuse cells'); $('f99body').querySelector('.f99g button[data-n="43"]').click(); await tick(); if (!$('f99body').querySelector('li.on').textContent.includes(F.none)) bad('1999 fuse with no circuit');
    if (document.documentElement.scrollWidth > innerWidth+1) bad('1999 fuses too wide'); $('f99x').click(); if ($('f99').open) bad('1999 fuses did not close'); c('1999 fuse list opens');
    for (const g of Y.specs) { c('spec groups'); if (!g.h || !(g.src || []).length) bad('spec group '+g.h); for (const r of g.rows) { c('spec values'); if (r.length !== 2 || !r[0] || !r[1]) bad('spec row '+r); } }
    T.fitOpen('specs'); await tick(); if (![...$('y99body').querySelectorAll('h2')].some(h => h.textContent === '1999 specifications') || $('y99body').querySelectorAll('h3').length !== Y.specs.length) bad('specs in the notes'); $('y99x').click();
    T.fitOpen('fuses'); await tick(); [...$('y99body').querySelectorAll('button')].find(b => b.textContent === 'Open the fuse map').click(); await tick(); if (!$('fuseDialog').open || !$('fuseTitle').textContent.includes('1999')) bad('the notes do not open the fuse map');
    $('fuseAll').click(); await tick(); if (!$('f99').open) bad('the fuse map does not open the list'); $('f99x').click(); $('fuseClose').click(); $('y99x').click(); c('fuse map opens from the notes');
    { const e = T.lookup('throttle fuse').l.map(r => r.e).find(x => x.t === '#12 · THROTTLE · 15 A'); if (!e) bad('search: no 1999 fuse'); else { e.f(); await tick(); if (!$('fuseDialog').open || $('fuseList').value !== '12') bad('the search does not open the map at the fuse'); $('fuseClose').click(); c('search opens the fuse map'); } }
    if (T.lookup('fuse').l.concat(T.lookup('VGRS').l).some(r => r.e.k === 'Fuse map')) bad('the search still lists a 2006 fuse position');
    // the search marks what a 1999 does not have
    const hit = (q, t) => T.lookup(q).l.map(r => r.e).find(e => e.t === t), tagged = (q, t, y) => { const e = hit(q, t); if (!e) bad('search: no '+t+' for '+q); else if ((e.y || '') !== y) bad(`search: ${t} has the tag "${e.y}"`); else c('search tags'); };
    tagged('C1761', 'C1761', 'no'); tagged('P0010', 'P0010', 'no'); tagged('P0412', 'P0412', 'no'); tagged('C1249', 'C1249', ''); tagged('roof rack', T.label(T.parts.find(p => p.d.asm === 'Roof rack')), 'op'); tagged('side step', T.label(T.parts.find(p => p.d.part === 'Side step')), 'op'); tagged('navigation ecu', T.label(T.parts.find(p => p.d.part === 'Navigation ECU')), 'no'); tagged('throttle fuse', '#12 · THROTTLE · 15 A', '');
    const q = $('q'); q.value = 'C1761'; q.oninput(); await tick(); if (![...$('ql').querySelectorAll('.fit.no')].length) bad('the search list shows no tag'); q.value = ''; q.oninput(); await tick();
    const X = T.wireIndex(), w99 = X.all.filter(e => T.wire99(e.w, e.k)); R.n['wires not on a 1999'] = w99.length; if (!w99.length || w99.length > X.all.length/2) bad('wires not on a 1999: '+w99.length+' of '+X.all.length);
    T.fitOpen('trn'); await tick(); if (!$('y99').open || !$('y99-trn')) bad('notes for one system'); $('y99x').click(); if ($('y99').open) bad('close button'); T.wholeTruck();
    // the trouble codes: each marked code is a code of the page, a new code is not, and the picker shows the note
    const all = new Set(Object.values(T.VW).flatMap(D => Object.keys(D.CODE || {}))), K9 = Y.codes, srcs = (l, m) => { if (!(l || []).length) bad(m+' has no source'); for (const s of l || []) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad(m+' source '+s); }, marked = new Set();
    for (const g of K9.groups) { if (!kinds.includes(g.fit) || !g.note) bad('code group '+g.codes[0]); srcs(g.src, 'code group '+g.codes[0]); for (const x of g.codes) { c('codes with a 1999 note'); if (!all.has(x)) bad('unknown code '+x); if (marked.has(x)) bad('code in two groups '+x); marked.add(x); } }
    for (const k in K9.add) for (const a of K9.add[k]) { c('1999 codes'); if (!T.VW[k] || all.has(a.c)) bad('1999 code '+a.c); if (!a.t) bad('1999 code with no text '+a.c); if (a.part && !T.parts.some(p => p.d.part === a.part)) bad('1999 code with an unknown part '+a.c); srcs(a.src, '1999 code '+a.c); }
    const pickCode = async (k, x) => { T.nav(k); $('t-find').click(); $('co').value = x; $('co').onchange({target: $('co')}); await tick(); return $('coy').hidden ? '' : $('coy').textContent; };
    for (const [k, x, w] of [['ign', 'P1340', 'igniter No. 8'], ['ign', 'P0351', 'P1300'], ['ign', 'P1128', '1999 code'], ['brk', 'C1231', 'Not on a 1999'], ['ahc', 'C1761', 'Not on a 1999'], ['trn', 'P0748', 'A343F'], ['ign', 'P0300', '']]) { const t = await pickCode(k, x); if (w ? !t.includes(w) : t) bad('note of code '+x+': '+t.slice(0, 60)); if (!$('coo').textContent) bad('no text for code '+x); c('code notes'); if (document.documentElement.scrollWidth > innerWidth+1) bad('code note too wide '+x); }
    await pickCode('ign', ''); if (!$('coy').hidden) bad('the code note stays'); tagged('P1340', 'P1340', 'df'); tagged('P1128', 'P1128', 'new'); tagged('C1231', 'C1231', 'no'); tagged('P0300', 'P0300', '');
    T.fitOpen('codes'); await tick(); if (!$('y99-codes')) bad('no codes in the notes'); $('y99x').click(); T.wholeTruck(); await tick();
    // the 1999 part numbers: each name is a part name of the page, the card names the year of each number, and the search finds a 1999 number
    const L9 = Y.pn.list, names = new Set(T.parts.map(p => p.d.part)); R.n['1999 part numbers'] = Object.keys(L9).length; if (Object.keys(L9).length < 50) bad('1999 part numbers: '+Object.keys(L9).length);
    for (const [k, e] of Object.entries(L9)) { if (!T.PN[k]) bad('1999 number for a name with no catalog entry: '+k); if (![e.n, e.L, e.R].some(x => /^[0-9A-Z]{5}-[0-9A-Z]{5}(-[0-9A-Z]{2})?$/.test(x || ''))) bad('1999 number is not a part number: '+k); if (names.has(k)) c('1999 numbers on a part of the model'); }
    const card9 = async (name, words) => { const p = T.parts.find(q => q.d.part === name); if (!p) return bad('no part '+name); T.goPart(p); await tick(); const t = $('info').textContent; for (const w of words) if (!t.includes(w)) bad('card of '+name+' has no "'+w+'"'); c('cards with a year on the number'); };
    await card9('Front brake pads', ['Part number (1999)', '04465-60220', 'Part number (2006)', '04465-60230']); await card9('Air cleaner element', ['Part number (1999)', '17801-50040', 'The 2006 truck has the same number.']); await card9('Radiator grille', ['Part number (2006)', 'Nobody compared this number with a 1999 catalog yet.']);
    const tie = T.parts.find(q => q.d.part === 'Tie rod end' && q.d.side === 'left'); if (!tie || T.pn99(tie) !== '45047-69100') bad('the left tie rod end has the wrong 1999 number');
    if (!T.lookup('04465-60220').l.some(r => /Front brake pads/.test(r.e.t))) bad('the search does not find a 1999 part number');
    T.pick(null); T.wholeTruck(); await tick();
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
