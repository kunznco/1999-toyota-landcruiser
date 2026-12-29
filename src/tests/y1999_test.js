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
    T.wholeTruck(); await tick(); if (!$('y99sys').hidden) bad('note stays on the whole truck'); if ($('y99sus').hidden || !$('y99sus').textContent.includes(T.FIT[T.fitOf('sus').fit][0])) bad('suspension note'); if (!rows[0].querySelector('.fit')) bad('suspension tag');
    $('y99b').click(); await tick(); if (!$('y99').open) bad('notes did not open'); if ($('y99body').querySelectorAll('.ys > li').length !== Object.keys(T.VW).length+1) bad('notes list'); c('dialog');
    const first = $('y99body').querySelector('.ys button'); first.click(); await tick(); if ($('y99').open) bad('notes did not close'); if (!document.body.classList.contains('sus')) bad('notes did not go to the suspension view');
    T.fitOpen('trn'); await tick(); if (!$('y99').open || !$('y99-trn')) bad('notes for one system'); $('y99x').click(); if ($('y99').open) bad('close button'); T.wholeTruck();
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
