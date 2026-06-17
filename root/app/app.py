#!/usr/bin/python
import html
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "80"))


class WebsiteHandler(BaseHTTPRequestHandler):
    server_version = "alpine-python-http/1.0"

    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(HTTPStatus.NOT_FOUND, "Page not found")
            return

        author = html.escape(os.environ.get("AUTHOR", "Hacking-Lab"))
        username = html.escape(os.environ.get("HL_USER_USERNAME", "hacker"))
        body = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Alpine Python</title>
  <style>
    :root {{
      color-scheme: dark;
      font-family: "Courier New", Courier, monospace;
      --bg: #070a0f;
      --panel: #101722;
      --panel-strong: #151f2e;
      --line: #2f8f6f;
      --text: #d7ffe8;
      --muted: #8fb3a0;
      --accent: #34f5a6;
      --warn: #ffd166;
    }}
    body {{
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background:
        linear-gradient(rgba(52, 245, 166, 0.06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(52, 245, 166, 0.04) 1px, transparent 1px),
        radial-gradient(circle at top, #132034 0, var(--bg) 52%);
      background-size: 24px 24px, 24px 24px, auto;
      color: var(--text);
    }}
    main {{
      width: min(860px, calc(100% - 32px));
      border: 1px solid var(--line);
      border-radius: 8px;
      background: rgba(16, 23, 34, 0.96);
      box-shadow: 0 0 0 1px rgba(52, 245, 166, 0.12), 0 24px 80px rgba(0, 0, 0, 0.5);
      overflow: hidden;
    }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      gap: 16px;
      padding: 12px 16px;
      border-bottom: 1px solid rgba(52, 245, 166, 0.35);
      background: var(--panel-strong);
      color: var(--muted);
      font-size: 0.9rem;
    }}
    .signal {{
      color: var(--accent);
      font-weight: 700;
    }}
    .content {{
      padding: 32px;
    }}
    h1 {{
      margin: 0 0 12px;
      font-size: clamp(2.1rem, 7vw, 4.8rem);
      line-height: 1;
      letter-spacing: 0;
      color: var(--accent);
      text-transform: uppercase;
      text-shadow: 0 0 22px rgba(52, 245, 166, 0.45);
    }}
    p {{
      margin: 0;
      font-size: 1rem;
      line-height: 1.6;
    }}
    .subtitle {{
      max-width: 680px;
      color: var(--muted);
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-top: 24px;
    }}
    .tile {{
      min-height: 96px;
      padding: 14px;
      border: 1px solid rgba(52, 245, 166, 0.28);
      border-radius: 6px;
      background: rgba(7, 10, 15, 0.5);
    }}
    .label {{
      margin-bottom: 10px;
      color: var(--muted);
      font-size: 0.8rem;
      text-transform: uppercase;
    }}
    .value {{
      color: var(--text);
      overflow-wrap: anywhere;
    }}
    .console {{
      margin-top: 24px;
      padding: 18px;
      border: 1px solid rgba(52, 245, 166, 0.28);
      border-radius: 6px;
      background: #05070b;
      color: var(--accent);
      line-height: 1.7;
      overflow-x: auto;
    }}
    .prompt {{
      color: var(--warn);
    }}
    footer {{
      padding: 14px 16px;
      border-top: 1px solid rgba(52, 245, 166, 0.24);
      background: rgba(7, 10, 15, 0.75);
      color: var(--muted);
      font-size: 0.85rem;
    }}
    @media (max-width: 720px) {{
      body {{
        align-items: stretch;
      }}
      main {{
        width: 100%;
        min-height: 100vh;
        border-radius: 0;
        border-left: 0;
        border-right: 0;
      }}
      .content {{
        padding: 24px 18px;
      }}
      .topbar {{
        flex-direction: column;
        gap: 6px;
      }}
      .grid {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
</head>
<body>
  <main>
    <div class="topbar">
      <span>CTF NODE :: alpine-python-hl</span>
      <span class="signal">ONLINE</span>
    </div>
    <section class="content">
      <h1>Access Ready</h1>
      <p class="subtitle">This offline challenge node is served by Python's standard library HTTP server. No Flask, no CDN, no external assets.</p>
      <div class="grid">
        <div class="tile">
          <div class="label">Operator</div>
          <div class="value">{author}</div>
        </div>
        <div class="tile">
          <div class="label">Runtime User</div>
          <div class="value">{username}</div>
        </div>
        <div class="tile">
          <div class="label">Service</div>
          <div class="value">python_http :80</div>
        </div>
      </div>
      <div class="console" aria-label="service console">
        <div><span class="prompt">$</span> nc 127.0.0.1 80</div>
        <div>HTTP/1.0 200 OK</div>
        <div>Server: alpine-python-http/1.0</div>
        <div>Status: challenge surface initialized</div>
      </div>
    </section>
    <footer>Static single-file UI. Works without network access.</footer>
  </main>
</body>
</html>
"""
        payload = body.encode("utf-8")

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_HEAD(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(HTTPStatus.NOT_FOUND, "Page not found")
            return

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()


if __name__ == "__main__":
    with ThreadingHTTPServer((HOST, PORT), WebsiteHandler) as server:
        print(f"Serving website on http://{HOST}:{PORT}", flush=True)
        server.serve_forever()
