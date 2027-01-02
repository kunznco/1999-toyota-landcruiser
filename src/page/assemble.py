"""Puts the page together: shell.html (page, style, main script) + one .txt file for each system + the data files.
run: python -I -X utf8 assemble.py [test]     "test" also writes viewer/_t.html, which opens the inner functions to the test scripts"""
import re, os, sys, csv, json, gzip, zlib, base64, hashlib, subprocess
D = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); V = D+'/../../viewer/'; r = lambda n: open(D+'/'+n, encoding='utf-8').read()
def y1999():                      # the page gets no text about a system or a part that a 1999 does not have: only the fact that it is gone
    y = json.loads(r('y1999.json'))
    for k, s in y['systems'].items():
        if s.get('gone'): y['systems'][k] = {'gone': True}
    y['parts'] = [{k: v for k, v in g.items() if g['fit'] != 'absent' or k not in ('note', 'src')} for g in y['parts']]
    return json.dumps(y, ensure_ascii=False, separators=(',', ':'))
MARK = {'@@TORQUE_CHECKS@@':'../knowledge/torque_checks.json', '@@DOCS@@':'evidence.json', '@@FUSES@@':'fuses.json', '@@PINS@@':'connectors.json', '@@LINES@@': {'ahc': 'lines.txt', 'brk': 'brk_lines.json'}, '@@WIR@@': 'wir_lines.json', '@@SLINES@@': 'str_lines.json', '@@CLINES@@': 'coo_lines.json', '@@FLINES@@': 'fue_lines.json', '@@PLANETS@@': 'planets.json', '@@ALINES@@': 'air_lines.json', '@@AMAP@@': 'air_map.json', '@@ELINES@@': 'exh_lines.json', '@@FAST@@': 'fast.json', '@@FADD@@': 'fast_add.json', '@@MOT@@': 'motion.json', '@@PCS@@': 'pieces.json', '@@BDIR@@': 'fast_dir.json', '@@SERVICE@@': 'service.json'}
sys.path.insert(0,os.path.dirname(D))
import lc_belt,lc_camprofile
drive=json.dumps(dict(path=lc_belt.PATH, length=lc_belt.LENGTH,
                      pitch=lc_belt.PITCH,gear=lc_belt.GEAR,teeth=lc_belt.COUNT,
                      pump=lc_belt.PUMP_Z,ratio=lc_belt.SPROCKET/(lc_belt.PUMP_RADIUS+lc_belt.BACK)),
                  separators=(',',':'),allow_nan=False)
def part(m):
    n = m[1]; t = r(n).replace('@@BELT@@',drive).replace('@@CAM_PROFILE@@',json.dumps(lc_camprofile.viewer(),allow_nan=False))
    if '@@Y1999@@' in t: t = t.replace('@@Y1999@@', y1999())
    for k, f in MARK.items():
        if k in t: t = t.replace(k, r(f[n[:-4]] if isinstance(f, dict) else f))
    assert '@@' not in t, n; return t
h = re.sub(r'\n?//@@FILE:(\S+)\n', part, r('shell.html')); h = re.sub(r'/\*@@DATA:(\S+)\*/', lambda m: r(m[1]), h)
# the page needs only the related repairs and the precautions of a repair. Its sources stay in proc.json, for the tables in knowledge
proc = {k: {n: [0, 0, 0, {f: v[3][f] for f in ('related', 'safety') if f in v[3]}] for n, v in g.items() if len(v) > 3} for k, g in json.loads(r('proc.json')).items()}
h = h.replace('/*@@PROC@@*/', json.dumps(proc, ensure_ascii=False, separators=(',', ':')))
# The project is distributed as the page and two GLBs. Keep the small
# reference decoder in the page to support offline execution and a no-WASM CSP.
vendor = '../vendor/meshoptimizer/'
decoder = r(vendor+'meshopt_decoder_reference.mjs')
assert decoder.count('export { MeshoptDecoder };') == 1
h = h.replace('@@MIT@@', r(vendor+'LICENSE.md')).replace('@@CODEC@@', decoder.replace('export { MeshoptDecoder };',''))
def packed(f):                    # the page downloads the gzip copy of each model file. Make a new copy when the model changed
    b = open(V+f, 'rb').read(); z = V+f+'.gz'; mark = zlib.crc32(b).to_bytes(4, 'little')+(len(b) & 0xffffffff).to_bytes(4, 'little')
    if not os.path.exists(z) or open(z, 'rb').read()[-8:] != mark:
        d = gzip.compress(b, 9, mtime=0); assert gzip.decompress(d) == b; open(z, 'wb').write(d); print('packed', f, len(b), '->', len(d))
    return dict(f=f+'.gz', n=os.path.getsize(z))
def split():                      # outside.glb, inside.glb and inside2.glb come from parts.glb and parts2.glb. Make them again when the model or the list of outside parts changed
    key = [zlib.crc32(open(p, 'rb').read()) for p in (V+'parts.glb', V+'parts2.glb', D+'/outside.json')]; note = D+'/split.json'; names = ['outside.glb', 'inside.glb', 'inside2.glb']
    if not os.path.exists(note) or json.load(open(note)) != key or not all(os.path.exists(V+n) for n in names):
        subprocess.run(['node', D+'/../tools/split_view.mjs'], check=True); json.dump(key, open(note, 'w'))
    return names
if os.path.exists(V+'parts.glb'): files = [packed(n) for n in split()]
else:                             # a fresh copy from GitHub has only the .gz files. The large sources are in the release
    files = [dict(f=n, n=os.path.getsize(V+n)) for n in ('outside.glb.gz', 'inside.glb.gz', 'inside2.glb.gz')]
model = json.dumps(files)
poster = base64.b64encode(open(D+'/poster.webp', 'rb').read()).decode()          # still picture of the opening view, see src/tools/make_poster.py
n = sum(1 for _ in csv.reader(open(D+'/../../model/parts.csv', encoding='utf-8-sig')))-1; h = h.replace('@@MODEL@@', model).replace('@@POSTER@@', poster).replace('@@COUNT@@', str(n)); assert '@@' not in h
open(V+'index.html', 'w', encoding='utf-8', newline='\n').write(h); print('page', len(h), 'parts', n)
# viewer/sw.js keeps a copy of these files on the device. A short hash of each file tells it which files changed
keep = ['index.html']+[f['f'] for f in files]+sorted(os.path.relpath(os.path.join(a, x), V).replace('\\', '/') for a, _, l in os.walk(V+'vendor') for x in l if x.endswith('.js'))+['manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png']
sw = r('sw.js').replace('@@FILES@@', json.dumps({k: hashlib.sha256(open(V+k, 'rb').read()).hexdigest()[:12] for k in keep})); assert '@@' not in sw
open(V+'sw.js', 'w', encoding='utf-8', newline='\n').write(sw)
if 'test' in sys.argv:
    a = 'comments().catch('; assert h.count(a) == 1
    clock = '<script>if (new URLSearchParams(location.search).has("clock")) window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 16); if (new URLSearchParams(location.search).has("cm")) window.claude = {use: async () => ({customAnchors: async h => { window.CH = h; return {placed: m => { window.PL = m; }, compose: async (a, at) => { window.CO = [a, at]; return {opened: true}; }}; }})};</script>\n'   # a hidden browser pane gives no animation frames
    i = h.index('<script'); h = h[:i]+clock+h[i:]
    open(V+'_t.html', 'w', encoding='utf-8', newline='\n').write(h.replace(a, "window.T = {Y99, O99, t99, BLANK, name99, never99, factOpen, fitPart, gone, gone99, pn99, pnText, torque99, F99, f99Open, lookup, WIR, label, SVC, svcDue, svcStops, svcOpen, svcMem, SVK, offOn, sheetOpen, sheetClose, get ji() { return ji; }, off, show, GHOST, ghosted, render3, OUT3, seatOpen, R, scene, THREE, wholeTruck, wake, explode, walk, get steps() { return steps; }, get si() { return si; }, get AP() { return AP; }, apart, apartAt, stopApart, canApart, kit, trav, loose, PCS, MOT, FM, get FX() { return FX; }, fastOf, SG, SN, seatSet, seatOf, seatLimit, SEATS, wireIndex, partWires, wiresNear, plainWire, plugWords, isLoom, get LAB() { return LAB; }, labPlace, labelsNow, wirePick, wireRuns, get ww() { return ww; }, at: (x, y) => { aim(x, y); const h = hit(); return h && h.object.userData.p; }, get later() { return later; }, poster: () => { const w = stage.clientWidth, a = cam.aspect; R.setPixelRatio(1); R.setSize(1440, 900, false); cam.aspect = 1.6; home(); cam.updateProjectionMatrix(); aimLight(); R.render(scene, cam); const d = new Promise(r => R.domElement.toBlob(r, 'image/webp', .82)); R.setPixelRatio(Math.min(devicePixelRatio, 2)); fit(); home(); return d.then(b => fetch('http://127.0.0.1:8472/', {method: 'POST', body: new Blob([b], {type: 'text/plain'})}).then(r => r.text())); }, CG, compTo, moveTogether, get jobTrail() { return jobTrail; }, EC, advanceEngine, liftAt, strokeAt, PROC, safetyNotes, advanceDoors, open, goal, setOpen, place, crankTo, turnBelt, timingDrive, get timingMesh() { return timingMesh; }, fuseOpen, fuseFind, fuseData, fuseParts, fuseShow, fuseIds, fuseName, pinOpen, PIN, pinLinks, plugUnits, partPins, wirePins, inspectView, inspectionViews, VW, WIR, WU, find, fits, pick, repairsOf, circuitsOf, here, sync, travel, closeUp, browse, AREAS, viewAt, get HS() { return HS; }, get hi() { return hi; }, FAST, wway, wplaces, parts, mode, step, wireSet, cam, ctl, draw, FM, nav, openTab, startJob, lookup, goPart, closePlay, choose, results, player, get SY() { return SY; }, get SU() { return SU; }, get WG() { return WG; }, get job() { return job; }, get steps() { return steps; }, get H() { return H; }, get sel() { return sel; }};\n"+a))
s = re.search(r'<script type="module">(.*?)</script>', h, re.S)[1]; open(os.environ.get('TEMP', '.')+'/lc_page_check.mjs', 'w', encoding='utf-8').write(s)
