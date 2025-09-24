import http.server
import socketserver
import json
import urllib.request
import urllib.error
import os
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=os.path.dirname(os.path.abspath(__file__)), **kwargs)

    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path == '/api/games':
            self.handle_api_games()
        else:
            super().do_GET()

    def handle_api_games(self):
        try:
            url = "https://www.freetogame.com/api/games?platform=pc"
            with urllib.request.urlopen(url, timeout=10) as response:
                data = json.loads(response.read().decode())
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
        except urllib.error.URLError as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            error_data = {"error": f"Failed to fetch games: {str(e)}"}
            self.wfile.write(json.dumps(error_data).encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            error_data = {"error": f"Unexpected error: {str(e)}"}
            self.wfile.write(json.dumps(error_data).encode())

if __name__ == '__main__':
    # Change to the web_interface directory to serve files correctly
    web_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'web_interface')
    os.chdir(web_dir)

    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"Starting server at http://localhost:{PORT}")
        print("Open your browser and go to: http://localhost:8000")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

 