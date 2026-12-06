#!/usr/bin/env python3
"""Local preview with live reload. Not used by the live site.

    python3 dev.py            # serves this folder on http://localhost:4545

Every page reloads itself a moment after any file in this folder is saved.
sw.js is swapped for a stub that removes the service worker, so the
offline cache never shows you an old version while you edit.
"""
import http.server, os, socketserver, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4545

RELOAD = b"""<script>(()=>{let last=null;setInterval(async()=>{try{const t=await (await fetch('/__mtime',{cache:'no-store'})).text();if(last&&t!==last)location.reload();last=t}catch(e){}},400)})()</script>"""
SW_STUB = b"""self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.map(c=>caches.delete(c)))).then(()=>self.registration.unregister())));"""


def newest_mtime():
    m = 0.0
    for dirpath, dirnames, files in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        for f in files:
            try:
                m = max(m, os.path.getmtime(os.path.join(dirpath, f)))
            except OSError:
                pass
    return m


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, *a):
        pass

    def send_body(self, body, ctype):
        self.send_response(200)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split('?')[0]
        if path == '/__mtime':
            return self.send_body(str(newest_mtime()).encode(), 'text/plain')
        if path == '/sw.js':
            return self.send_body(SW_STUB, 'application/javascript')
        if path in ('/', '/index.html') or path.endswith('.html'):
            file = os.path.join(ROOT, 'index.html' if path == '/' else path.lstrip('/'))
            if os.path.isfile(file):
                with open(file, 'rb') as fh:
                    html = fh.read()
                html = html.replace(b'</body>', RELOAD + b'</body>', 1)
                return self.send_body(html, 'text/html; charset=utf-8')
        return super().do_GET()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('127.0.0.1', PORT), Handler) as httpd:
    print(f'Streaks preview: http://localhost:{PORT}  (live reload on save)')
    httpd.serve_forever()
