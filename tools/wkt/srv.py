# local server for tests in a real WebKit: python3 srv.py port
import sys,os,http.server,socketserver,mimetypes
S='/tmp/claude-0/s/820588600785/scratchpad';H='/home/user/horrer'
class Q(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def translate_path(self,p):
        p=p.split('?')[0].split('#')[0];p=os.path.normpath(p)
        if p.startswith('/n/') or p.startswith('/wkt/') or (p.endswith('.html') and os.path.exists(S+p)): return S+p
        return H+p
    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy','same-origin');self.send_header('Cross-Origin-Embedder-Policy','require-corp');self.send_header('Cache-Control','no-store');super().end_headers()
    def log_message(self,*a): pass
class T(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True;allow_reuse_address=True
T(('127.0.0.1',int(sys.argv[1])),Q).serve_forever()
