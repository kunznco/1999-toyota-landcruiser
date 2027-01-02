// The rest of the truck must show as a ghost in each view that singles out parts. Load in _t.html?clock=1. Result: window.RES6
(async () => {
  const R = window.RES6 = {done: false, err: [], n: {}, ms: {}}, bad = t => R.err.push(t), c = (k, v = 1) => { R.n[k] = (R.n[k] || 0)+v; }, $ = i => document.getElementById(i), W = (t = 0) => new Promise(r => setTimeout(r, t));
  const T = window.T, G = T.GHOST, all = T.parts.filter(p => p.d.asm !== 'Wiring'), gl = T.R.getContext();
  const look = (what, need = true) => {
    const before = T.parts.map(p => p.o.visible); try { T.render3(); } catch (e) { bad(what+' THROW '+e.message); return; }
    if (T.parts.some((p, i) => p.o.visible !== before[i])) bad(what+' changes what is visible'); if (T.scene.overrideMaterial || !T.R.autoClear || !T.scene.matrixWorldAutoUpdate) bad(what+' leaves the renderer changed');
    const solid = T.parts.filter(p => p.o.visible && !G.set.has(p)).length, lost = all.filter(p => !p.o.visible && !G.set.has(p) && !p.hid && !T.gone(p) && !(T.AP && (T.AP.p === p || T.AP.kit.has(p))));
    if (need && lost.length) bad(what+' without a ghost: '+lost.length+' '+lost[0].d.part); if (need && !G.set.size && solid < all.filter(p => !T.gone(p)).length*.95) bad(what+' has no ghost'); if (!solid && !T.AP) bad(what+' has only ghosts');
  };
  const time = async k => { const px = new Uint8Array(4), t = performance.now(); for (let i = 0; i < 5; i++) { T.render3(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); } R.ms[k] = Math.round((performance.now()-t)/5); await W(); };
  try {
    T.wholeTruck(); await W(300); look('whole truck', false); if (G.set.size) bad('ghost in the whole truck'); await time('whole truck');
    for (const n of ['Alternator', 'Starter motor', 'Fuel pump', 'Brake pads L', 'Rear No.2 seat back L', 'Headliner']) { const p = T.find(n)[0]; if (!p) continue; T.goPart(p); $('only').click(); look('only '+n); if (G.set.size < 1500) bad('few ghosts '+n); if (!$('only').textContent.includes('whole')) bad('button text'); if (n === 'Alternator') await time('only one part'); if (T.canApart(p)) { T.apart(p); look('apart '+n); T.stopApart(); } if ($('only').textContent.includes('whole')) $('only').click(); look('back '+n, false); if (G.set.size) bad('ghost stays '+n); c('single parts'); await W(); }
    T.wholeTruck(); for (const a of T.AREAS) for (const g of a.groups) for (const v of g.l) { T.closeUp(v.k); look('close-up '+v.k); c('close-ups'); if (R.n['close-ups']%25 === 0) await W(); }
    await time('close-up'); T.wholeTruck();
    for (const k in T.VW) { T.nav(k); await W(20); look('system '+k); c('systems'); if (k === 'brk' || k === 'ahc') { await time(k); G.k = 0; await time(k+' off'); G.k = 1; } for (const n in T.VW[k].J || {}) { T.nav(k); T.startJob(n); const s = T.job ? T.job.length : 0; look('repair '+n); c('repairs'); for (let i = 1; i < s; i += 4) { T.step(i); look('step '+n+' '+i); c('steps'); } await W(); } }
    T.nav(''); T.wholeTruck(); T.goPart(T.find('Alternator')[0]); $('only').click(); const sl = v => { $('ghost').value = v; $('ghost').dispatchEvent(new Event('input')); T.render3(); }; look('slider'); if ($('gbox').hidden) bad('slider hidden'); sl(0); if (G.k || $('gbox').hidden) bad('slider at 0'); if (T.parts.filter(p => p.o.visible).length !== 1) bad('visible at 0'); sl(100); sl(50); look('slider again'); if (G.k !== 1) bad('slider middle'); T.off.add('Engine'); T.show(); T.render3(); T.off.delete('Engine'); T.wholeTruck(); T.render3(); if (!$('gbox').hidden) bad('slider in the whole truck');
  } catch (e) { bad('THROW '+e.stack.slice(0, 500)); }
  R.done = true;
})();
