import { fileURLToPath } from 'node:url';
// Reads the finished page (viewer/index.html) without a browser and writes its repair data as one JSON file.
// run: node dump_page.mjs <out.json>
import fs from 'node:fs';
const ROOT = fileURLToPath(new URL('../..', import.meta.url)).replace(/\\/g, '/').replace(/\/$/, ''), html = fs.readFileSync(ROOT+'/viewer/index.html', 'utf8');
let js = html.slice(html.indexOf('<script type="module">')+22, html.lastIndexOf('</script>')).replace(/^import .*$/gm, '');
js = js.slice(0, js.lastIndexOf('R.setAnimationLoop('));                           // stop before the drawing loop and the loading of the model
const csv = fs.readFileSync(ROOT+'/model/parts.csv', 'utf8').replace(/^\ufeff/, '').trim().split(/\r?\n/).map(l => { const o = []; let c = '', q = false; for (let i = 0; i < l.length; i++) { const k = l[i]; if (q) { if (k === '"') { if (l[i+1] === '"') { c += '"'; i++; } else q = false; } else c += k; } else if (k === '"') q = true; else if (k === ',') { o.push(c); c = ''; } else c += k; } o.push(c); return o; });
const H = csv.shift(), rows = csv.map(r => Object.fromEntries(H.map((h, i) => [h, r[i]])));
const stub = () => { const f = function () {}; const p = new Proxy(f, {get: (t, k) => k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? function* () {} : k === 'then' ? undefined : k === 'length' ? 0 : p, set: () => true, apply: () => p, construct: () => p, has: () => true}); return p; };
const load = n => JSON.parse(fs.readFileSync(ROOT+'/src/page/'+n, 'utf8')), data = {pn: load('pn.json'), proc: load('proc.json'), docs: load('evidence.json')};   // the other model year, for the tables only
const S = stub(), args = ['THREE', 'OrbitControls', 'GLTFLoader', 'RoomEnvironment', 'document', 'window', 'matchMedia', 'devicePixelRatio', 'ResizeObserver', 'addEventListener', 'scrollX', 'scrollY', 'Option', '__rows', '__data', 'performance', 'requestAnimationFrame'];
const tail = `
;for (const r of __rows) { const side = r.Side || undefined; parts.push({d: {part: r.Part, side, asm: r.Assembly, fix: r.Fasteners, tq: r['Torque N.m'], page: r['Torque source page'], first: r['Likely in the way']}, m: []}); }
const out = {systems: {}, wiring: {}, units: Object.fromEntries(Object.entries(WU).map(([k, v]) => [k, {name: v[0], part: v[1]}])), codeCircuit: CW, partText: {}, pn: __data.pn, fast: typeof FAST === 'object' ? Object.fromEntries(Object.entries(FAST).map(([k, l]) => [k, l.length])) : {}, fadd: FADD, fk: FK};
out.sources=__data.docs; out.safety=safetyNotes; out.articleBase='';
for (const [k, D] of Object.entries(VW)) {
  const J = {};
  for (const [n,f] of Object.entries(D.J)) {
    const side = D.side?.[n] || ((D.wheel || []).includes(n) ? 'any' : '');
    const w = side==='rear' ? 'rear L' : 'front L';
    const stepsFor = which => f(which).map(s => ({
      t:s.t, off:Object.keys(s.m||{}), show:s.s||[], hide:s.o||[],
      restore:s.r||[], reset:!!s.b, angle:s.a, frame:s.v||[],
      context:s.context, cam:s.cam, acis:s.acis, throttle:s.throttle, eye:s.eye, close:s.close,
      isolated:s.isolated, original:s.original, see:s.see, section:s.section
    }));
    J[n]={source:__data.proc[k]?.[n] || null,side,steps:stepsFor(w),warn:D.jobWarn?.[n] || D.warn || ''};
    if(side) {
      if(D.sideLabel)J[n].choices=D.sideLabel;
      J[n].right=stepsFor(w.replace(' L',' R'));
      if(side==='any'){
        J[n].rearLeft=stepsFor('rear L');
        J[n].rearRight=stepsFor('rear R');
      }
    }
  }
  out.systems[k] = {name: D.n, how: D.h, intro: D.i, warn: D.warn || '', states: Object.values(D.S || (k === 'ahc' ? STATES : {})).filter(s => s.n).map(s => [s.n, s.t]), extra: D.x || '', src: D.src || '', repairs: J, symptoms: D.SYM, codes: D.CODE || {}, codePart: D.CP || {}};
}
// Preserve the original row, including its single diagram label, and
// export the same ordered color changes as the interactive viewer.
for (const s in WIR) {
  out.wiring[s] = {};
  for (const c in WIR[s]) {
    const C = WIR[s][c];
    const wires = C.l.map((w,i) => {
      if (![WU[w.a]?.[0],w.p,WU[w.b]?.[0],w.e].every(v=>v?.trim()))
        throw new Error('Missing wire endpoint '+s+'.'+c+' row '+(i+1));
      const changes=wireChanges[wireKey(w)] || {};
      const transitions=w.k.filter(ref=>changes[ref]).map(ref=>[ref,changes[ref]]);
      return {...w,colors:wireCode(w),transitions};
    });
    out.wiring[s][c] = {name: C.n, text: C.t, hv: !!C.hv, wires, tests: C.c};
  }
}
for (const n of new Set(parts.map(p => p.d.part))) { const w = what(n); if (w) out.partText[n] = w; }
return out;`;
const out = new Function(...args, js+tail)(S, S, S, S, S, S, () => ({matches: true}), 1, S, () => {}, 0, 0, S, rows, data, {now: () => 0}, () => {});
const ah = [...html.matchAll(/<section class="ah">[\s\S]*?<\/section>/g)].map(m => m[0]), src = ah.find(s => /<h2>[^<]*Sources|<summary>[^<]*(Sources|come from)/i.test(s)) || ah.at(-1); if (ah.length < 3) throw new Error('AHC sections not found'); out.html = {ahc: ah.filter(s => s !== src).join('\n'), ahcsrc: src}; out.parts = rows;
fs.writeFileSync(process.argv[2], JSON.stringify(out)); console.log(Object.entries(out.systems).map(([k, s]) => `${k}: ${Object.keys(s.repairs).length} repairs, ${Object.keys(s.symptoms).length} symptoms, ${Object.keys(s.codes).length} codes, ${Object.keys(out.wiring[k] || {}).length} circuits`).join('\n'));
