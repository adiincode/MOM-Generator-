"""Run: python app.py  then open http://127.0.0.1:8000"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from minutes import ai_minutes, offline_minutes

PAGE = Path(__file__).with_name("index.html")


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, kind="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send(200, PAGE.read_bytes(), "text/html")
        else:
            self.send(404, b"Not found", "text/plain")

    def do_POST(self):
        if self.path != "/generate":
            return self.send(404, b"Not found", "text/plain")
        # Only accept JSON, so other websites cannot post here using your API key.
        if not self.headers.get("Content-Type", "").startswith("application/json"):
            return self.send(415, b'{"error": "JSON only"}')
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 200_000:
                raise ValueError("Transcript is empty or too large.")
            data = json.loads(self.rfile.read(length))
            transcript = str(data.get("transcript", "")).strip()
            if not transcript:
                raise ValueError("Please paste a transcript first.")
            make = ai_minutes if data.get("mode") == "ai" else offline_minutes
            self.send(200, json.dumps(make(transcript)).encode())
        except (ValueError, AttributeError) as error:
            self.send(400, json.dumps({"error": str(error)}).encode())


if __name__ == "__main__":
    print("Open http://127.0.0.1:8000  (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
