from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        message = b"Hello from the interns' CI/CD pipeline! - V2 \n"

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(message)))
        self.end_headers()
        self.wfile.write(message)


server = ThreadingHTTPServer(("0.0.0.0", 8080), Handler)
print("App listening on port 8080")
server.serve_forever()

