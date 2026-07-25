# main.py

import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

from calculate import calculate

HOST = "0.0.0.0"
PORT = 8000


class AppHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if urlparse(self.path).path != "/api/sum":
            self.send_error(404, "Not Found")
            return

        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or "{}")
            result = calculate(float(payload["number1"]), float(payload["number2"]))
        except (ValueError, TypeError, KeyError):
            self._send_json(400, {"error": "number1 and number2 must be numbers"})
            return

        self._send_json(200, {"result": result})

    def _send_json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    print(f"Serving on http://{HOST}:{PORT}")
    HTTPServer((HOST, PORT), AppHandler).serve_forever()
