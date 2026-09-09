from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer
import os

HOST = "127.0.0.1"
PORT = 8000

FRONTEND_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "frontend"
)

os.chdir(FRONTEND_DIR)

server = TCPServer((HOST, PORT), SimpleHTTPRequestHandler)

print(f"Server started on http://{HOST}:{PORT}")

server.serve_forever()
