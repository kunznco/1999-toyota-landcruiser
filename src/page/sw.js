// The service worker of the manual. It keeps a copy of the page and of the 3D model on the device, so the manual opens with no network.
// src/page/assemble.py writes this file to viewer/sw.js and puts in the list of files. Each file has a short hash of its content.
// So a new build takes only the files that changed, and a file in the copy is always the one that its page expects.
// A newer build takes its files first, while the older build still serves the reader. It takes over when the reader says so, or when no page of the manual is open.
// The copy holds only the files of the manual. It holds nothing about the reader.
const FILES = @@FILES@@, CACHE = 'lc100-copy', ROOT = new URL('./', location).pathname;
const key = p => ROOT+p+'?copy='+FILES[p], good = r => r.status === 200 && r.type === 'basic' && !r.redirected;
const net = p => fetch(ROOT+(p === 'index.html' ? '' : p));
function pathOf(url) {                            // the name of a file of the manual, or null for each other address
  const u = new URL(url); if (u.origin !== location.origin || !u.pathname.startsWith(ROOT)) return null;
  const p = u.pathname.slice(ROOT.length) || 'index.html'; return Object.hasOwn(FILES, p) ? p : null;
}
async function take(p, wait) {                    // the file from the copy. If it is not there, or the cache does not answer: from the network, and then into the copy
  let c = null;
  try { c = await caches.open(CACHE); const hit = await c.match(key(p)); if (hit) return hit; } catch (err) { c = null; console.warn('Manual copy: the cache did not answer.', err); }
  const r = await net(p); if (c && good(r)) wait(c.put(key(p), r.clone()).catch(err => console.warn('Manual copy: a file did not go into the copy.', err)));
  return r;
}
async function fill(c, say = () => {}) {          // take each file that the copy does not have. True when the copy is complete
  const all = Object.keys(FILES); let saved = 0;
  for (const p of all) {
    try { if (!await c.match(key(p))) { const r = await net(p); if (!good(r)) throw Error(p+' answered '+r.status); await c.put(key(p), r); } say({of: all.length, saved: ++saved}); }
    catch (err) { console.warn('Manual copy: not complete.', err); say({of: all.length, saved, failed: true}); return false; }
  }
  say({of: all.length, saved, ready: true}); return true;
}
addEventListener('install', e => e.waitUntil((async () => {                      // a newer build takes its changed files now. If one does not arrive, the older build stays
  const c = await caches.open(CACHE); if ((await c.keys()).length && !await fill(c)) throw Error('The files of the newer build did not all arrive.');
})()));
addEventListener('activate', e => e.waitUntil((async () => {                     // remove the files of older builds
  const c = await caches.open(CACHE), keep = new Set(Object.keys(FILES).map(p => new URL(key(p), location).href));
  for (const q of await c.keys()) if (!keep.has(q.url)) await c.delete(q);
  await clients.claim();
})()));
addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const p = pathOf(e.request.url); if (p) e.respondWith(take(p, x => e.waitUntil(x)));
});
addEventListener('message', e => {
  if (e.data === 'lc100-skip') return skipWaiting();                             // the reader asked for the newer build
  if (e.data !== 'lc100-fill' || !e.source) return;                              // the page asks for the rest of the files after it has its model
  e.waitUntil(caches.open(CACHE).then(c => fill(c, d => e.source.postMessage({lc100: 'copy', ...d}))).catch(err => { console.warn('Manual copy: the cache did not open.', err); e.source.postMessage({lc100: 'copy', of: Object.keys(FILES).length, saved: 0, failed: true}); }));
});
