from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread


def test_preview_cannot_fetch_non_preview_local_paths():
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = b"private metadata"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        from fastapi.testclient import TestClient
        from main import app

        with TestClient(app) as client:
            response = client.post(
                "/ssrf/preview",
                params={"url": f"http://127.0.0.1:{server.server_port}/private"},
            )
            assert response.status_code == 400
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
