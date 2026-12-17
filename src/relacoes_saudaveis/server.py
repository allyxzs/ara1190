"""Local JSON API + page server (127.0.0.1:11900 only)."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import DEMO, analyze
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path.startswith("/api/health"):
            self._send(200, "application/json", '{"ok":true,"agente":"ara1190","porta":11900}')
        elif self.path.startswith("/api/demo"):
            self._send(200, "application/json", json.dumps(analyze(DEMO)))
        elif self.path in ("/", "/index.html"):
            self._send(200, "text/html; charset=utf-8", PAGE)
        else:
            self._send(404, "application/json", '{"error":"not found"}')
    def do_POST(self):
        if not self.path.startswith("/api/relationships"):
            self._send(404, "application/json", '{"error":"not found"}')
            return
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(analyze(data)))
        except Exception as exc:
            self._send(400, "application/json", json.dumps({"error": str(exc)}))
    def log_message(self, *args):
        pass

def serve():
    print("ARA 1190 Healthy Relationships Companion at http://127.0.0.1:11900")
    HTTPServer(("127.0.0.1", 11900), Handler).serve_forever()
