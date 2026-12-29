// checks the copy on the device. Open viewer/_t.html?offline for this test, because the copy does not start on a test page without it.
// The service worker must hold each file of its list, answer for the page from the copy, and hold nothing else. The test removes the copy at its end. Result in window.RES
window.RES = {done: false, err: [], n: {}}; (async () => {
  const $ = i => document.getElementById(i), R = RES, bad = m => { if (R.err.length < 60) R.err.push(m); }, c = (k, n = 1) => { R.n[k] = (R.n[k] || 0)+n; }, wait = ms => new Promise(r => setTimeout(r, ms));
  addEventListener('error', e => bad('error '+e.message)); addEventListener('unhandledrejection', e => bad('reject '+e.reason));
  try {
    if (!T.offOn) bad('open the test page with ?offline in the address');
    else {
      const reg = await navigator.serviceWorker.ready; c('worker');
      for (let i = 0; i < 1200 && !$('offs').textContent.startsWith('Saved on this device'); i++) await wait(250);
      if (!$('offs').textContent.startsWith('Saved on this device') || $('offs').hidden) bad('the copy is not complete: '+$('offs').textContent);
      const files = JSON.parse((await (await fetch('sw.js', {cache: 'no-store'})).text()).match(/const FILES = (\{.*?\}), CACHE/)[1]), names = Object.keys(files);
      for (const n of ['index.html', 'outside.glb.gz', 'inside.glb.gz', 'inside2.glb.gz', 'vendor/three/build/three.module.js', 'manifest.webmanifest']) if (!files[n]) bad('the list has no '+n);
      const cache = await caches.open('lc100-copy'), keys = (await cache.keys()).map(q => new URL(q.url)), root = new URL('./', location).pathname;
      for (const n of names) { if (keys.some(u => u.pathname === root+n && u.search === '?copy='+files[n])) c('files in the copy'); else bad('not in the copy: '+n); }
      if (keys.length !== names.length) bad('the copy holds '+keys.length+' files, and the list has '+names.length);
      const mine = (await caches.keys()).filter(k => /lc100/i.test(k)); if (mine.join() !== 'lc100-copy') bad('other stores of the manual: '+mine);
      let size = 0; for (const q of await cache.keys()) size += (await (await cache.match(q)).arrayBuffer()).byteLength; R.n.megabytes = Math.round(size/1e6); if (size < 2e7 || size > 6e7) bad('size of the copy '+size);
      const page = await (await fetch('./')).text(); if (!page.startsWith('<!DOCTYPE html>') || !page.includes('<title>1999 Land Cruiser 100 manual</title>')) bad('the page from the copy'); c('page from the copy');
      // the server is up, so prove that the worker answers and not the network: put a mark in the copy, ask for the file, then put the file back
      for (const [n, ask] of [['index.html', './?pin=1#x'], ['index.html', 'index.html'], ['manifest.webmanifest', 'manifest.webmanifest']]) {
        const k = root+n+'?copy='+files[n], was = await cache.match(k); await cache.put(k, new Response('mark of the test'));
        const got = await (await fetch(ask)).text(); await cache.put(k, was); if (got !== 'mark of the test') bad('the worker did not answer for '+ask); else c('answers from the copy');
      }
      if (!navigator.serviceWorker.controller) bad('the page has no worker');
      const model = await fetch('inside.glb.gz'); if (!model.ok || (await model.arrayBuffer()).byteLength !== MODEL.find(m => m.f === 'inside.glb.gz').n) bad('the model from the copy');
      if (keys.some(u => /_t\.html|_test/.test(u.pathname))) bad('a test file is in the copy'); if (sessionStorage.length) bad('sessionStorage is in use');
      await reg.unregister(); await caches.delete('lc100-copy'); if ((await caches.keys()).some(k => /lc100/i.test(k))) bad('the copy was not removed'); c('removed');
    }
  } catch (e) { bad('stopped: '+e.message); }
  R.done = true;
})();
