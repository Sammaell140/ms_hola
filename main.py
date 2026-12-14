import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError
from urllib.request import urlopen


CHAO_URL = os.environ.get("CHAO_URL", "").rstrip("/")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/live":
            self.respond(200, b"ok")
            return

        if self.path != "/hola":
            self.respond(404, b"not found")
            return

        if not CHAO_URL:
            self.respond(500, b"CHAO_URL is not configured")
            return

        try:
            with urlopen(f"{CHAO_URL}/chao", timeout=3) as response:
                chao = response.read().decode("utf-8")
            self.respond(200, f"hola -> {chao}".encode("utf-8"))
        except (URLError, TimeoutError, OSError) as error:
            print(f"ms-chao request failed: {error}", flush=True)
            self.respond(502, b"ms-chao is unavailable")

    def respond(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("ms_hola escuchando en el puerto 8000", flush=True)
    server.serve_forever()