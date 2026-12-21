raise RuntimeError("boom-test: intentional break for BotKeep startup test")
import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
try:
    VERSION = open(os.path.join(HERE, "version.txt")).read().strip()
except Exception:
    VERSION = "unknown"


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/plain"):
        b = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        p = self.path.split("?")[0]
        if p == "/":
            self._send(200, "ok")
        elif p == "/status":
            self._send(200, json.dumps({
                "uptime_s": int(time.time() - T0),
                "build": VERSION,
                "refusal": {"code": None, "detail": "", "at": None, "count": 0},
            }), "application/json")
        else:
            self._send(404, "not found")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT") or 8080)
    ThreadingHTTPServer(("0.0.0.0", port), H).serve_forever()
