import os, http.server, socketserver
port = int(os.environ.get("PORT", "8000"))
handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("0.0.0.0", port), handler) as httpd:
    print(f"Serving TOGO by LOR on http://0.0.0.0:{port}")
    httpd.serve_forever()
