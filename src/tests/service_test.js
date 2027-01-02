// checks the 1999 service plan in viewer/_t.html: the data names real systems and repairs, the stops hold the right items, and the plan opens. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = k => { R.n[k] = (R.n[k] || 0)+1; }, tick = () => new Promise(r => setTimeout(r));
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  try {
    localStorage.clear();
    const S = T.SVC, at = (stop, use) => S.items.filter(it => T.svcDue(it, stop, use)).map(it => it.t), set = (m, u) => { $('svcm').value = m; $('svcu').value = u; $('svcm').oninput(); };
    for (const it of S.items) {
      c('items'); if (!it.t || !['do', 'look'].includes(it.kind)) bad('item '+JSON.stringify(it));
      for (const u of ['n', 'h']) if (!Number.isInteger(it[u]) || it[u] < 0 || it[u] % 2500) bad(it.t+' miles '+u); if (!it.n && !it.h) bad(it.t+' is never due');
      if (it.n && it.n % 7500) bad(it.t+' is not on a normal stop'); if (it.job && !it.sys) bad(it.t+' has a repair and no system');
      if (it.sys && !T.VW[it.sys]) bad(it.t+' unknown system '+it.sys); if (it.job && !(T.VW[it.sys] || {J: {}}).J[it.job] && !(T.Y99.systems[it.sys].hold || []).includes(it.job)) bad(it.t+' unknown repair '+it.job);
    }
    for (const s of S.sources) if (!s[0] || (s[1] && !/^https:\/\//.test(s[1]))) bad('source '+s);
    // the stops of Toyota's guide
    const has = (l, t) => l.some(x => x.includes(t));
    if (at(7500, 'n').join('|') !== 'Replace the engine oil and the oil filter|Rotate the tires') bad('7,500 normal: '+at(7500, 'n'));
    if (at(5000, 'n').length) bad('5,000 is not a normal stop');
    let l = at(90000, 'n'); for (const t of ['timing belt', 'spark plugs', 'coolant', 'air filter', 'Drive belt', 'propeller']) if (!has(l, t)) bad('90,000 normal has no '+t); if (has(l, 'Valve') || has(l, 'automatic transmission fluid')) bad('90,000 normal has too much');
    l = at(60000, 'n'); for (const t of ['Valve clearance', 'Charcoal', 'Drive belt', 'coolant']) if (!has(l, t)) bad('60,000 normal has no '+t); if (has(l, 'timing belt')) bad('60,000 has the timing belt');
    l = at(30000, 'n'); if (has(l, 'Drive belt')) bad('30,000 has the drive belt'); if (!has(l, 'Transfer case oil')) bad('30,000 has no transfer case oil');
    l = at(15000, 'h'); for (const t of ['Replace the automatic transmission fluid', 'Replace the oil of both differentials', 'Engine air filter', 'Nuts and bolts']) if (!has(l, t)) bad('15,000 hard has no '+t);
    l = at(30000, 'h'); if (l.filter(t => t.includes('air filter')).length !== 1) bad('30,000 hard: the air filter is there twice'); if (!has(l, 'Replace the transfer case oil')) bad('30,000 hard has no transfer case oil');
    if (T.svcStops(380000, 'n', 2).join() !== '382500,390000' || T.svcStops(380000, 'h', 1)[0] !== 380000 || T.svcStops(0, 'n', 1)[0] !== 7500) bad('stops'); c('stops');
    // the screen
    $('svch').click(); await tick(); if (!$('svc').open) bad('plan did not open'); c('screen');
    if (!$('svco').querySelector('h2').textContent.includes('First stop: 7,500')) bad('first stop');
    set('380000', 'n'); await tick(); if (!$('svco').querySelector('h2').textContent.includes('Next stop: 382,500')) bad('next stop'); if ($('svco').querySelector('.svs').querySelectorAll('li').length !== 2) bad('next stop items');
    if (!$('svco').textContent.includes('stops at 120,000')) bad('no note past 120,000'); const row = [...$('svco').querySelectorAll('tr')].find(r => r.textContent.includes('timing belt')); if (!row || !row.textContent.includes('360,000') || !row.textContent.includes('450,000')) bad('timing belt row');
    set('90000', 'h'); await tick(); if (!$('svco').querySelector('h2').textContent.includes('Due now: 90,000')) bad('due now');
    if (document.documentElement.scrollWidth > innerWidth+1 || $('svc').scrollWidth > $('svc').clientWidth+1) bad('too wide');
    const go = [...$('svco').querySelectorAll('.svs li')].find(li => li.textContent.includes('timing belt')).querySelector('button'); go.click(); await tick(); await tick();
    if ($('svc').open) bad('plan did not close'); if (T.SY !== 'eng') bad('did not open the engine'); c('opens a repair');
    $('svch').click(); await tick(); if ($('svcm').value !== '90000') bad('the form lost the miles'); $('svcx').click(); if ($('svc').open) bad('close button'); T.wholeTruck();
    // the reader's truck stays in this browser: one entry, and a button that removes it
    $('svch').click(); await tick(); let mem = T.svcMem(); if (!mem || mem.miles !== 90000 || mem.use !== 'h' || mem.done.length) bad('kept '+JSON.stringify(mem));
    const li = $('svco').querySelector('.svs li'), box = li.querySelector('.svd input'); box.click(); await tick(); mem = T.svcMem();
    if (mem.done.length !== 1 || !mem.done[0].startsWith('90000|') || !li.classList.contains('done')) bad('done mark'); if (!$('svck').textContent.includes('90,000 miles, 1 done')) bad('kept line: '+$('svck').textContent); c('keeps the truck');
    set('90000', 'h'); await tick(); if (!$('svco').querySelector('.svs li .svd input').checked) bad('the done mark did not stay');
    if (localStorage.length !== 1 || sessionStorage.length) bad('more than one entry in the browser'); if (/[^\x20-\x7e]/.test(localStorage.getItem(T.SVK)) || Object.keys(JSON.parse(localStorage.getItem(T.SVK))).sort().join() !== 'at,done,miles,use') bad('the entry holds other things');
    localStorage.setItem(T.SVK, '{"miles":"x","use":"zz","done":7,"at":5}'); mem = T.svcMem(); if (mem.miles !== null || mem.use !== 'n' || mem.done.length || mem.at) bad('a bad entry is not made safe'); localStorage.setItem(T.SVK, 'not json'); if (T.svcMem() !== null) bad('a broken entry'); localStorage.setItem(T.SVK, '{"miles":5,"use":"constructor"}'); if (T.svcMem().use !== 'n') bad('a use that is not in the plan');
    set('90000', 'h'); await tick(); $('svck').querySelector('button').click(); await tick();
    if (localStorage.length || $('svcm').value !== '' || $('svcu').value !== 'n' || $('svck').textContent !== S.private || $('svco').querySelector('.svd input').checked) bad('forget did not remove all'); c('forgets the truck');
    $('svcx').click(); T.wholeTruck();
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
