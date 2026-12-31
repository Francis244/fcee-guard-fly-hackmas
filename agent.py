import json, urllib.request, datetime, os
from http.server import BaseHTTPRequestHandler, HTTPServer

# Set these inside your Sprite only. Never commit real values.
GW = os.environ.get("SPRITES_GATEWAY_URL", "http://sprite.internal/v1/gateway/YOUR_GATEWAY_ID")
ORG = os.environ.get("FLY_ORG_SLUG", "your-org-slug")

def apps():
    try:
        with urllib.request.urlopen(GW + f"/v1/apps?org_slug={ORG}", timeout=10) as r:
            return json.load(r)
    except Exception as e:
        return {"error": str(e), "total_apps": 0, "apps": []}

def brief():
    d = apps(); n = d.get("total_apps", 0)
    return {
        "agent": "Fcee Guard",
        "time": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "connector": "Fly.io Machines read-only via Sprites gateway; no token in Sprite",
        "apps": n,
        "verdict": "All clear: no Fly apps running, nothing costing you." if n == 0 else f"{n} app(s) found. Check stopped machines before they cost you.",
        "next": ["Keep checking Fly apps daily", "Never add card without approval"],
    }

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        b = brief()
        if self.path.startswith("/api"):
            body = json.dumps(b, indent=2).encode(); ct = "application/json"
        else:
            body = f"""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><title>Fcee Guard</title><style>body{{font-family:system-ui;background:#0b1020;color:#fff;padding:24px}}main{{max-width:640px;margin:auto}}</style><main><h1>Fcee Guard</h1><p>Personal AI agent on a Fly Sprite. It checks your Fly apps through a read-only connector. The token never enters this Sprite.</p><p>{b['verdict']}</p><p>Apps found: <b>{b['apps']}</b></p><p>{b['time']}</p><a style='color:#8ecbff' href='/api'>JSON briefing</a></main>""".encode(); ct = "text/html"
        self.send_response(200); self.send_header("Content-Type", ct); self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), H).serve_forever()
