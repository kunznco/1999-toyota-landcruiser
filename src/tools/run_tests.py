"""Run the page tests in a Chrome with no window. Build the page first: python3 -X utf8 src/page/assemble.py test
run: python3 src/tools/run_tests.py [--port 4191] [only99 fuse y1999 page ...]     a name is a file src/tests/<name>_test.js
Each test gets its own Chrome with a fresh page, and up to three run at the same time. One line for each test: pass or fail, the time and the counts.
The exit code is 0 when each test passed, 1 when one failed and 2 when the tests did not start.
It needs only Python and Google Chrome, on macOS or Linux. It writes nothing in the repository."""
import argparse, collections, concurrent.futures, fcntl, functools, http.server, json, os, pathlib, select, shutil, signal, subprocess, sys, tempfile, threading, time
import open_manual

ROOT = pathlib.Path(__file__).resolve().parents[2]; VIEWER = ROOT/'viewer'; PAGE = VIEWER/'_t.html'; TESTS = ROOT/'src'/'tests'
CHROME = [os.environ.get('CHROME'), '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', shutil.which('google-chrome'), shutil.which('chromium')]
QUERY = {'offline': '?offline'}          # the copy on the device starts on a test page only with this
LOAD, WAIT = 90, 300                     # seconds for the model to load, and for one test
FLAGS = ['--headless=new', '--remote-debugging-pipe', '--window-size=1280,900', '--no-first-run', '--no-default-browser-check', '--use-mock-keychain', '--password-store=basic',
         '--disable-extensions', '--disable-background-networking', '--disable-component-update', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows']

class Failed(Exception): pass

class Chrome:
    """One Chrome with its own empty profile. It talks over a pipe, so it needs no port and no library, and it stops when this script stops."""
    def __init__(self, exe):
        self.dir = tempfile.mkdtemp(prefix='lc100-test-'); self.buf = b''; self.id = 0; self.events = []; self.session = None; self.proc = None
        ends = []
        for fd in (*os.pipe(), *os.pipe()):                      # Chrome reads on 3 and writes on 4, so keep our own ends away from these two
            ends.append(fcntl.fcntl(fd, fcntl.F_DUPFD_CLOEXEC, 10)); os.close(fd)
        give, self.w, self.r, take = ends
        try:
            self.proc = subprocess.Popen(['/bin/sh', '-c', f'exec "$0" "$@" 3<&{give} 4>&{take}', exe, *FLAGS, '--user-data-dir='+self.dir, 'about:blank'],
                                         pass_fds=(give, take), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        finally: os.close(give); os.close(take)
    def call(self, method, timeout=60, **params):
        self.id += 1; d = {'id': self.id, 'method': method, 'params': params}; end = time.monotonic()+timeout
        if self.session: d['sessionId'] = self.session
        data = json.dumps(d).encode()+b'\0'
        try:
            while data: data = data[os.write(self.w, data):]
        except OSError: raise Failed('Chrome stopped')
        while True:
            while b'\0' in self.buf:
                one, self.buf = self.buf.split(b'\0', 1); o = json.loads(one)
                if o.get('id') == self.id:
                    if 'error' in o: raise Failed(f"{method}: {o['error'].get('message')}")
                    return o['result']
                self.events.append(o)
            if not select.select([self.r], [], [], max(0, end-time.monotonic()))[0]: raise Failed(f'no answer from the page for {timeout} s')
            more = os.read(self.r, 1 << 20)
            if not more: raise Failed('Chrome stopped')
            self.buf += more
    def open(self, url):
        t = self.call('Target.createTarget', url='about:blank')['targetId']; self.session = self.call('Target.attachToTarget', targetId=t, flatten=True)['sessionId']
        self.call('Runtime.enable'); self.call('Page.enable'); self.call('Inspector.enable'); self.call('Page.navigate', url=url)
    def run(self, js, timeout=60):
        r = self.call('Runtime.evaluate', timeout, expression=js, returnByValue=True)
        if 'exceptionDetails' in r: raise Failed(words(r['exceptionDetails']))
        return r['result'].get('value')
    def errors(self):                    # each error that the page did not catch, from the first moment of the load
        return [words(e['params']['exceptionDetails']) for e in self.events if e['method'] == 'Runtime.exceptionThrown'] + ['the page crashed' for e in self.events if e['method'] == 'Inspector.targetCrashed']
    def logs(self):
        return [' '.join(str(a.get('value', a.get('description', ''))) for a in e['params']['args']) for e in self.events if e['method'] == 'Runtime.consoleAPICalled' and e['params']['type'] == 'log']
    def close(self):
        if self.proc:
            self.session = None
            try: self.call('Browser.close', 5); self.proc.wait(5)
            except (Failed, subprocess.TimeoutExpired): self.proc.kill(); self.proc.wait()
            self.proc = None; os.close(self.w); os.close(self.r)
        for _ in range(20):              # a helper of Chrome can still write for a moment
            shutil.rmtree(self.dir, ignore_errors=True)
            if not os.path.exists(self.dir): break
            time.sleep(.1)

def words(d): return ' '.join((d.get('exception', {}).get('description') or str(d.get('exception', {}).get('value', '')) or d.get('text', 'error')).split())[:400]

def test(name, base, exe, open_now):
    """Returns (errors, counts, seconds). No error is a pass."""
    start = time.monotonic(); c = Chrome(exe); open_now.append(c); said = ''
    try:
        c.open(base+'_t.html'+QUERY.get(name, ''))
        while not c.run("!!window.T && T.parts.length > 0 && !document.getElementById('load')"):
            if c.errors(): return c.errors(), 'the page did not load', time.monotonic()-start
            gone = c.run("document.readyState !== 'loading' && document.getElementById('load') && !document.getElementById('prog') ? document.getElementById('msg').textContent : ''")      # the page says so itself when a model file fails
            if gone: return [gone], 'the page did not load', time.monotonic()-start
            if time.monotonic()-start > LOAD: return [f'the 3D model did not load in {LOAD} s'], '', time.monotonic()-start
            time.sleep(.1)
        before = len(c.logs()); c.run((TESTS/f'{name}_test.js').read_text('utf-8')+'\n;0', WAIT)
        # a test has one of two forms: it throws at the first error and logs one line, or it fills window.RES (or RES2, RES3 ...) until done
        key = c.run(r"Object.keys(window).find(k => /^RES\d*$/.test(k)) || ''"); bad = []
        if key:
            end = time.monotonic()+WAIT
            while True:
                r = c.run(f'({{done: {key}.done, err: {key}.err.map(String), n: {key}.n}})'); n = r['n']; said = ', '.join(f'{v} {k}' for k, v in n.items()) if isinstance(n, dict) else str(n)
                if r['done']: break
                if time.monotonic() > end: r['err'].append(f'not done after {WAIT} s'); break
                time.sleep(.1)
            bad = r['err']
        time.sleep(.3); c.run('0')       # the page draws the last state, and an error in it counts too
        return bad+c.errors(), said or ' '.join(c.logs()[before:]), time.monotonic()-start
    except Failed as e: return [str(e)]+c.errors(), said, time.monotonic()-start
    finally: c.close()

def main():
    opt = argparse.ArgumentParser(description='Run the page tests in a Chrome with no window.')
    opt.add_argument('tests', nargs='*', default=['only99', 'fuse', 'y1999', 'page'], help='names of tests in src/tests, for example: page sheet service'); opt.add_argument('--port', type=int, default=0, help='port of the test server. With none, a free one')
    opt.add_argument('--jobs', type=int, default=3, help='tests at the same time'); args = opt.parse_args(); stop = lambda m: (print(m, file=sys.stderr), sys.exit(2))
    names = [n[:-8] if n.endswith('_test.js') else n for n in (os.path.basename(t) for t in args.tests)]; names = list(dict.fromkeys(names))
    for n in names:
        if not (TESTS/f'{n}_test.js').is_file(): stop(f'No test {n}. There are: '+' '.join(sorted(p.name[:-8] for p in TESTS.glob('*_test.js'))))
    build = 'Build the page first: python3 -X utf8 src/page/assemble.py test'
    if not PAGE.is_file(): stop('viewer/_t.html is not there. '+build)
    newer = [p for p in [VIEWER/'index.html', *(ROOT/'src'/'page').glob('*')] if p.suffix in ('.html', '.txt', '.json', '.js', '.py') and p.stat().st_mtime > PAGE.stat().st_mtime]
    if newer: stop(f'viewer/_t.html is older than {newer[0].relative_to(ROOT)}. '+build)
    exe = next((c for c in CHROME if c and os.path.exists(c)), None) or stop('Google Chrome is not there. Set CHROME to its path.')
    try: server = http.server.ThreadingHTTPServer(('127.0.0.1', args.port), functools.partial(open_manual.Viewer, directory=str(VIEWER)))
    except OSError as e: stop(f'Port {args.port}: {e.strerror}. Another server uses it.')
    server.allow_tests = True; server.daemon_threads = True; threading.Thread(target=server.serve_forever, daemon=True).start()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); start = time.monotonic(); failed = []; open_now = []
    pool = concurrent.futures.ThreadPoolExecutor(max(1, args.jobs))
    try:
        jobs = {pool.submit(test, n, f'http://127.0.0.1:{server.server_port}/', exe, open_now): n for n in names}
        for j in concurrent.futures.as_completed(jobs):
            err, said, sec = j.result(); n = jobs[j]; print(f"{'FAIL' if err else 'pass'}  {n}  {sec:.0f} s  {said}", flush=True)
            if err: failed.append(n)
            many = collections.Counter(err)
            for e, k in list(many.items())[:20]: print('      '+e+(f'  ({k} times)' if k > 1 else ''), flush=True)
            if len(many) > 20: print(f'      and {len(many)-20} more', flush=True)
    except KeyboardInterrupt: print('Stopped.', file=sys.stderr); sys.exit(130)
    finally:
        for c in open_now:
            if c.proc: c.proc.kill()     # only after Ctrl+C or an error here: the thread of the test then removes its profile
        pool.shutdown(); server.shutdown(); server.server_close()
    print(f"{len(names)-len(failed)} of {len(names)} passed in {time.monotonic()-start:.0f} s"); sys.exit(1 if failed else 0)
if __name__ == '__main__': main()
