from http.server import HTTPServer, BaseHTTPRequestHandler


def run(abc):
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, abc)
    httpd.serve_forever()

class myhttphandler(BaseHTTPRequestHandler):
    def execute_request(self):
        pass
    
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(self.execute_request())
        
    def do_POST(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

