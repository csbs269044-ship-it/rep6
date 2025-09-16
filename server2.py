from http.server import BaseHTTPRequestHandler, HTTPServer

class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Set response code to 200 (OK)
        self.send_response(200)
        # Set the headers
        self.send_header("Content-type", "text/html")
        self.end_headers()
        # Send the HTML content
        self.wfile.write(b"<h1>Hello, World!</h1>")

# Server settings
host = "localhost"
port = 8080

# Create and start the server
server = HTTPServer((host, port), HelloHandler)
print(f"Serving on http://{host}:{port}")
server.serve_forever()
