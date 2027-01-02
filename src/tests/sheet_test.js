// checks the job sheet in viewer/_t.html: it holds each step of the repair with its fasteners, and the repair is as before after it closes. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; }, tick = () => new Promise(r => setTimeout(r)), H = document.documentElement;
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  try {
    if (!$('sheet').hidden) bad('the sheet shows at the start');
    for (const [k, n, at] of [['exh', 'Replace a front pipe with its converter', 3], ['brk', 'Replace the front pads', 1], ['drv', 'Change the oil of both differentials', 0], ['coo', 'Change the coolant', 2]]) {
      T.nav(k); await tick(); T.openTab('fix'); T.startJob(n); await tick(); T.step(at); await tick(); const text = $('jt').textContent, len = T.job.length, fast = $('jf').textContent;
      $('jsb').click(); await tick(); c('sheets');
      if (!H.classList.contains('sheet') || $('sheet').hidden) { bad(n+' did not open'); continue; }
      const S = $('sheetb'), li = [...S.querySelectorAll('.steps > li')];
      if (li.length !== len) bad(`${n} steps ${li.length} of ${len}`); if (!S.querySelector('h1').textContent.startsWith(n)) bad(n+' title');
      li.forEach((l, i) => { c('steps'); if (!l.querySelector('p').textContent.trim()) bad(`${n} step ${i+1} is empty`); if (!l.querySelector('.tick')) bad(`${n} step ${i+1} has no box`); });
      if (li[at].querySelector('p').textContent !== text) bad(n+' step text differs from the panel');
      const S9 = T.Y99.systems[k], want = (S9.repairs || {})[n] || S9.note; if (S.querySelector('.box').textContent !== want) bad(n+' 1999 fact'); if (/2006|RM00/.test(S.textContent)) bad(n+' names another year');
      R.n.fasteners = (R.n.fasteners || 0)+S.querySelectorAll('.steps ul li').length;
      if (S.querySelector('button, a')) bad(n+' has a control in the sheet'); if (S.textContent.includes('blue bolts')) bad(n+' has a note about the 3D model'); if (!S.textContent.includes('RM661U')) bad(n+' has no 1999 note');
      if ($('play').offsetParent || document.querySelector('main').offsetParent) bad(n+' the manual shows behind the sheet');
      if (H.scrollWidth > innerWidth+1) bad(n+' too wide');
      $('sheetx').click(); await tick();
      if (H.classList.contains('sheet') || !$('sheet').hidden) bad(n+' did not close'); if (T.ji !== at || $('jt').textContent !== text) bad(n+' step moved'); if ($('jf').textContent !== fast) bad(n+' fasteners of the step changed');
      if (!document.querySelector('main').offsetParent) bad(n+' the manual did not come back');
    }
    if (!R.n.fasteners) bad('no fastener in a sheet');
    $('jsb').click(); await tick(); dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape'})); if (!$('sheet').hidden) bad('Escape does not close'); $('je').click(); await tick(); T.wholeTruck();
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
