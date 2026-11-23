from http.server import SimpleHTTPRequestHandler, HTTPServer

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        return super().do_GET()

PORT = 8000
server = HTTPServer(('localhost', PORT), MyHandler)
print("Server running at http://localhost:8000")
server.serve_forever()