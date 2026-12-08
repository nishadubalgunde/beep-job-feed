
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search


class JobHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_error(404, "Endpoint not found")
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        query = params.get("q", [None])[0]

        jobs = load()

        results = search(
            jobs,
            city=city,
            role_contains=query,
            fresher_only=True
        )

        response = {
            "count": len(results),
            "jobs": results
        }

        body = json.dumps(response).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), JobHandler)
    print("Job API running at http://127.0.0.1:8000")
    server.serve_forever()
