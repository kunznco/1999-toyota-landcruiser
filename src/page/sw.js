// The service worker of the manual. It keeps a copy of the page and of the 3D model on the device, so the manual opens with no network.
// src/page/assemble.py writes this file to viewer/sw.js and puts in the list of files. Each file has a short hash of its content.
// So a new build takes only the files that changed, and a file in the copy is always the one that its page expects.
// The copy holds only the files of the manual. It holds nothing about the reader.
const FILES = @@FILES@@, CACHE = 'lc100-copy', ROOT = new URL('./', location).pathname;
const key = p => ROOT+p+'?copy='+FILES[p], good = r => r.status === 200 && r.type === 'basic' && !r.redirected;
const net = p => fetch(ROOT+(p === 'index.html' ? '' : p));
function pathOf(url) {                            // the name of a file of the manual, or null for each other address
  const u = new URL(url); if (u.origin !== location.origin || !u.pathname.startsWith(ROOT)) return null;
  const p = u.pathname.slice(ROOT.length) || 'index.html'; return Object.hasOwn(FILES, p) ? p : null;
}
async function take(p, wait) {                    // the file from the copy. If it is not there: from the network, and then into the copy
  const c = await caches.open(CACHE), hit = await c.match(key(p)); if (hit) return hit;
  const r = await net(p); if (good(r)) wait(c.put(key(p), r.clone()).catch(() => {}));
  return r;
}
addEventListener('install', () => skipWaiting());
addEventListener('activate', e => e.waitUntil((async () => {                     // remove the files of older builds
  const c = await caches.open(CACHE), keep = new Set(Object.keys(FILES).map(p => new URL(key(p), location).href));
  for (const q of await c.keys()) if (!keep.has(q.url)) await c.delete(q);
  await clients.claim();
})()));
addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const p = pathOf(e.request.url); if (p) e.respondWith(take(p, x => e.waitUntil(x)));
});
addEventListener('message', e => {                // the page asks for the rest of the files after it has its model
  if (e.data !== 'lc100-fill' || !e.source) return;
  e.waitUntil((async () => {
    const c = await caches.open(CACHE), all = Object.keys(FILES), say = d => e.source.postMessage({lc100: 'copy', of: all.length, ...d}); let saved = 0;
    for (const p of all) {
      try { if (!await c.match(key(p))) { const r = await net(p); if (!good(r)) throw 0; await c.put(key(p), r); } say({saved: ++saved}); }
      catch { return say({saved, failed: true}); }
    }
    say({saved, ready: true});
  })());
});
