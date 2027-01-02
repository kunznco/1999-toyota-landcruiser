// Take apart, removal directions, plain wire texts, labels and seats in viewer/_t.html. Result in window.RES5
window.RES5 = {done: false, err: [], n: {}, info: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES5, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = (k, n = 1) => { R.n[k] = (R.n[k] || 0)+n; }, W = (ms = 0) => new Promise(r => setTimeout(r, ms)), vis = e => e.checkVisibility(), num = v => Number.isFinite(v);
  addEventListener('error', e => bad('error '+e.message)); const tri = p => { let n = 0; p.o.traverse(m => { if (m.isMesh) n += (m.geometry.index || m.geometry.attributes.position).count/3; }); return n; };
  try {
    T.nav(''); T.sync(); await W(30); let one = 0, all = 0;
    for (const p of T.parts) { all++; if (![p.out.x, p.out.y, p.out.z].every(num) || Math.abs(p.out.length()-1) > .01) bad('direction '+p.d.part); if (!T.canApart(p)) one++; }
    R.info.onePiece = one+' of '+all;
    const list = T.parts.filter((p, i) => !T.never99(p) && T.canApart(p) && (T.kit(p).length || i % 6 === 0));
    for (const p of list) {
      const was = tri(p), at0 = p.o.position.clone(); T.pick(p); T.apart(p); if (!T.AP) { bad('no take apart '+p.d.part); continue; } c('taken apart'); if (!T.AP.items.length) bad('nothing moves '+p.d.part);
      T.apartAt(1); T.apartAt(.5); T.stopApart(); if (T.AP) bad('stays apart '+p.d.part); if (tri(p) !== was) bad(`triangles ${p.d.part} ${was} ${tri(p)}`); if (p.o.position.distanceTo(at0) > 1e-5) bad('moved '+p.d.part); if (R.n['taken apart'] % 12 === 0) await W();
    }
    T.pick(null);
    for (const p of T.parts.filter((p, i) => i % 9 === 0 && !T.never99(p))) {
      T.pick(p); T.explode(p); if (!T.steps.length) { bad('no steps '+p.d.part); continue; } T.walk(T.steps.length-1); c('removals'); const t = $('jt').textContent; if (!/\bMove it\b/.test(t)) bad('no direction '+p.d.part+': '+t.slice(0, 60)); if (/undefined|NaN|\bnull\b/.test(t)) bad('text '+p.d.part+': '+t);
      if (T.FM.children.length && !$('jf').innerText.trim()) bad('bolts without a list '+p.d.part); T.closePlay(); if (T.FM.children.length) bad('bolts left '+p.d.part); if (T.parts.some(q => q.pull)) { bad('not back '+p.d.part); } if (R.n.removals % 10 === 0) await W();
    }
    T.nav(''); let raw = 0; for (const e of T.wireIndex().all) { const s = T.plainWire(e.w, e.k, e.c); c('wire sentences'); if (!s || s.length < 12 || !/[.]$/.test(s) || /undefined|null|NaN/.test(s)) bad('sentence '+e.k+' '+e.c+': '+s); if (/\b[A-Z]{1,2}\d{1,2}-\d+\b/.test(s)) raw++; } R.info.pinCodes = raw;
    for (const k in T.WIR) { T.nav(k); T.openTab('wire'); for (const w in T.WIR[k]) { $('wsel').value = w; $('wsel').onchange({target: $('wsel')}); c('circuits'); if (!T.LAB.length) bad('no labels '+k+' '+w); const n = T.wireRuns ? $('wlist').children.length+$('wlist2').children.length : 0; if (!n) bad('no list '+k+' '+w); T.wirePick(0); if (!$('wplain').textContent || !vis($('wplain'))) bad('no sentence '+k+' '+w); T.wirePick(0); if (vis($('wplain'))) bad('sentence stays '+k+' '+w); } await W(); }
    T.nav(''); if (T.LAB.length) bad('labels stay'); if (vis($('wplain'))) bad('sentence stays');
    for (const p of T.parts.filter(T.isLoom)) { T.pick(p); c('harnesses'); if (!T.LAB.length) (R.info.noLabels ??= []).push(p.d.part); if (T.LAB.some(l => !l.t || /undefined/.test(l.t))) bad('label '+p.d.part); await W(); } T.pick(null);
    const pos = () => { T.scene.updateMatrixWorld(true); return T.parts.filter(T.seatOf).map(p => p.m[0][0].matrixWorld.toArray()); }, rest = pos(), same = (a, b) => a.every((x, i) => x.every((v, j) => Math.abs(v-b[i][j]) < 1e-5));
    for (const k of Object.keys(T.SG)) { for (const v of k[1] === '1' ? [{s: -500}, {s: 500, r: 90}] : k[1] === '2' ? [{f: 1}, {f: 1, t: 1}] : [{f: 1}, {f: 1, u: 1}]) { T.seatSet(k, v); await W(1500); T.sync(); c('seat positions'); if (same(rest, pos())) bad('seat stands still '+k); if (pos().flat().some(x => !num(x))) bad('seat number '+k); const L = T.seatLimit(k); if (k[1] === '1' && L && (T.SG[k].s < L.s0-1e-6 || T.SG[k].s > L.s1+1e-6)) bad('seat past the limit '+k); } $('seat0').click(); await W(1600); if (!same(rest, pos())) bad('seat not back '+k); }
    const row = T.parts.filter(p => /^Rear No\.2 (seat (?!outer belt)|lap belt)/.test(p.d.part)), seen = () => row.filter(p => p.o.visible).length; c('third row parts', row.length);
    $('seatOut').click(); await W(50); if (seen()) bad('third row still there '+seen()); if (!T.find('Rear No.2 seat outer belt L')[0].o.visible) bad('outer belt gone'); if (!$('seatOut').textContent.startsWith('Put')) bad('third row button');
    T.nav('seat'); await W(50); T.nav(''); await W(50); if (seen()) bad('third row comes back by itself');
    T.pick(T.find('Quarter trim panel L')[0]); T.explode(); if (T.steps.some(q => row.includes(q))) bad('removed seats in the steps'); if (seen()) bad('third row in the steps'); T.closePlay();
    T.goPart(T.find('Rear No.2 seat back R')[0]); await W(50); if (T.OUT3.R || !T.OUT3.L || seen() !== row.length/2) bad('right half not back '+seen()); $('seat0').click(); await W(50); if (seen() !== row.length || T.OUT3.L) bad('third row not back');
    $('seatSel').value = 'R3'; $('seatSel').dispatchEvent(new Event('change')); $('seatB').children[3].click(); await W(50); if (seen() !== row.length/2 || !T.OUT3.R) bad('one half'); $('seatB').children[0].click(); await W(50); if (seen() !== row.length) bad('half not back'); T.nav('');
    $('seatAll').click(); await W(1800); if (same(rest, pos())) bad('fold all'); T.nav('seat'); await W(50); if (!same(rest, pos())) bad('seats folded on a system page'); T.nav(''); await W(50); $('seat0').click(); await W(1600); if (!same(rest, pos())) bad('seats not back at the end');
  } catch (e) { bad('stopped '+(e.stack || e)); } R.done = true;
})();
