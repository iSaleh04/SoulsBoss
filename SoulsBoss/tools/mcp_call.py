# -*- coding: utf-8 -*-
"""Minimal MCP streamable-HTTP client for the Unreal editor MCP server."""
import json, sys, urllib.request

URL = 'http://127.0.0.1:8000/mcp'


class Client:
    def __init__(self):
        self.sid = None
        self.n = 0
        self.call('initialize', {'protocolVersion': '2025-03-26', 'capabilities': {}, 'clientInfo': {'name': 'soulsboss-tools', 'version': '1'}})
        self.notify('notifications/initialized')

    def _post(self, payload):
        req = urllib.request.Request(URL, data=json.dumps(payload).encode(), method='POST')
        req.add_header('Content-Type', 'application/json')
        req.add_header('Accept', 'application/json, text/event-stream')
        if self.sid:
            req.add_header('Mcp-Session-Id', self.sid)
        with urllib.request.urlopen(req, timeout=120) as r:
            self.sid = r.headers.get('Mcp-Session-Id') or self.sid
            body = r.read().decode('utf-8', 'replace')
            ctype = r.headers.get('Content-Type', '')
        if not body.strip():
            return None
        if 'text/event-stream' in ctype:
            msgs = [json.loads(l[5:]) for l in body.splitlines() if l.startswith('data:') and l[5:].strip()]
            return msgs[-1] if msgs else None
        return json.loads(body)

    def notify(self, method, params=None):
        self._post({'jsonrpc': '2.0', 'method': method, 'params': params or {}})

    def call(self, method, params=None):
        self.n += 1
        res = self._post({'jsonrpc': '2.0', 'id': self.n, 'method': method, 'params': params or {}})
        if res and 'error' in res:
            raise RuntimeError(res['error'])
        return res.get('result') if res else None

    def tool(self, name, args=None):
        return self.call('tools/call', {'name': name, 'arguments': args or {}})


if __name__ == '__main__':
    c = Client()
    if sys.argv[1] == 'list':
        res = c.call('tools/list')
        for t in res.get('tools', []):
            if len(sys.argv) < 3 or sys.argv[2].lower() in t['name'].lower():
                print(t['name'])
                if len(sys.argv) >= 3:
                    print(json.dumps(t.get('inputSchema'), ensure_ascii=False)[:3000])
    else:
        print(json.dumps(c.tool(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}), ensure_ascii=False)[:6000])
