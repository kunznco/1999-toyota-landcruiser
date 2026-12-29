"""Open just the local 3D manual on the loopback interface. No cloud service required."""
import argparse, functools, http.server, pathlib, threading, webbrowser
from urllib.parse import urlsplit, unquote

ROOT=pathlib.Path(__file__).resolve().parents[2]/'viewer'
class Viewer(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.glb':'model/gltf-binary','.js':'text/javascript'}
    def send_head(self):
        path=unquote(urlsplit(self.path).path)
        # Serve only the viewer assets, never the manuals or application source.
        allow=path in ('/','/index.html','/outside.glb.gz','/inside.glb.gz','/inside2.glb.gz','/sw.js','/manifest.webmanifest','/icon-180.png','/icon-192.png','/icon-512.png') or path.startswith('/vendor/three/')
        if getattr(self.server,'allow_tests',False): allow |= path in ('/_t.html','/_test.js','/_status.html')
        try:
            candidate=pathlib.Path(self.translate_path(path)).resolve()
            if not allow or not candidate.is_relative_to(ROOT) or (candidate.is_dir() and candidate!=ROOT):
                return self.send_error(404)
        except (OSError,ValueError):
            return self.send_error(400)
        return super().send_head()
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Cache-Control','no-cache')
        self.send_header('Referrer-Policy','no-referrer')
        super().end_headers()
    def log_message(self,*args): pass
    def copyfile(self,source,outputfile):
        try: super().copyfile(source,outputfile)
        except (ConnectionResetError,ConnectionAbortedError,BrokenPipeError):pass

def main():
    opt=argparse.ArgumentParser()
    opt.add_argument('--port',type=int,default=0)
    opt.add_argument('--no-open',action='store_true')
    opt.add_argument('--test',action='store_true')
    args=opt.parse_args()
    for name in ['index.html','outside.glb.gz','inside.glb.gz','inside2.glb.gz','vendor/three/build/three.module.js']:
        if not (ROOT/name).is_file():raise FileNotFoundError(ROOT/name)
    with http.server.ThreadingHTTPServer(('127.0.0.1',args.port), functools.partial(Viewer,directory=str(ROOT))) as server:
        server.allow_tests=args.test
        url='http://127.0.0.1:'+str(server.server_port)+'/'
        print('Land Cruiser 100 manual at '+url, flush=True)
        print('Leave this window open while using the manual. Press Ctrl+C to stop.',flush=True)
        if not args.no_open:threading.Timer(.1,webbrowser.open,args=[url]).start()
        try:server.serve_forever()
        except KeyboardInterrupt:pass
if __name__=='__main__': main()
