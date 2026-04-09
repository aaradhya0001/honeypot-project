from http.server import SimpleHTTPRequestHandler, HTTPServer
import urllib.parse

class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length'))
        data = self.rfile.read(length).decode()
        parsed = urllib.parse.parse_qs(data)

        username = parsed.get('username', [''])[0]
        password = parsed.get('password', [''])[0]

        with open("log.txt", "a") as f:
            f.write(f"User: {username}, Pass: {password}\n")

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Login Failed")

server = HTTPServer(("0.0.0.0", 8080), Handler)
print("Running honeypot on port 8080...")
server.serve_forever()
