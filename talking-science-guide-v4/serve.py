# -*- coding: utf-8 -*-
"""يشغّل النسختين على جهازك: python3 serve.py ثم افتح الرابط الظاهر."""
import http.server, socketserver, os, sys, webbrowser

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
    def log_message(self, *a):
        pass

with socketserver.TCPServer(('127.0.0.1', PORT), H) as httpd:
    url = 'http://localhost:%d/website/' % PORT
    print('الموقع: %s' % url)
    print('الكتاب: http://localhost:%d/book/' % PORT)
    print('اترك هذه النافذة مفتوحة، وللإيقاف اضغط Ctrl+C')
    try:
        webbrowser.open(url)
    except Exception:
        pass
    httpd.serve_forever()
