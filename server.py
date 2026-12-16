#!/usr/bin/env python3
"""
매튜의 큐브몬 빌더즈 — 로컬 실행 서버 (파이썬 표준 라이브러리만 사용, 설치 없음)

  python3 server.py            → http://localhost:8000
  PORT=9000 python3 server.py  → 포트 변경

.env 파일에 GEMINI_API_KEY 를 넣어 두면 브라우저에 키를 입력하지 않아도
/api/gemini 프록시를 통해 AI 대사·AI 부탁·AI 편지가 켜진다.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MODEL = "gemini-2.5-flash"
MAX_PROMPT = 4000


def load_env():
    """같은 폴더의 .env 를 읽어 환경변수로 올린다(이미 있는 값은 건드리지 않음)."""
    path = os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        return
    try:
        with open(path, encoding="utf-8") as fp:
            for line in fp:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and k not in os.environ:
                    os.environ[k] = v
    except OSError:
        pass


def call_gemini(key, prompt, system, model):
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.95,
            "topP": 0.95,
            "maxOutputTokens": 520,
            "thinkingConfig": {"thinkingBudget": 0},
        },
    }
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        + model
        + ":generateContent?key="
        + urllib.parse.quote(key)
    )
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            data = json.loads(e.read().decode("utf-8"))
        except Exception:
            return {"ok": False, "error": "http-%s" % e.code}
        msg = ((data.get("error") or {}).get("status")) or ((data.get("error") or {}).get("message")) or "http-error"
        return {"ok": False, "error": str(msg)[:120]}
    except Exception as e:  # noqa: BLE001 - 네트워크 오류는 게임이 알아서 기본 대사로 넘어간다
        return {"ok": False, "error": "upstream-failed: %s" % type(e).__name__}

    cand = (data.get("candidates") or [{}])[0]
    parts = ((cand.get("content") or {}).get("parts")) or []
    text = "".join(p.get("text", "") for p in parts if isinstance(p, dict)).strip()
    if not text:
        return {"ok": False, "error": "empty-answer"}
    return {"ok": True, "text": text, "model": model}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def _send_json(self, obj, status=200):
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(raw)

    def end_headers(self):
        # 게임 화면이 이 헤더를 보고 "AI 서버가 있음"을 자동으로 알아챈다(vercel.json 과 같은 방식)
        self.send_header("X-MCB-AI", "server")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_HEAD(self):
        if self.path.split("?")[0].rstrip("/").endswith("/api/gemini"):
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            return
        super().do_HEAD()

    def do_POST(self):
        if self.path.split("?")[0].split("#")[0] != "/api/gemini":
            self._send_json({"ok": False, "error": "not-found"}, 404)
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
        except Exception:
            self._send_json({"ok": False, "error": "bad-json"}, 400)
            return

        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not key:
            self._send_json({"ok": False, "mode": "no-key", "error": "GEMINI_API_KEY-not-set"})
            return

        prompt = str(payload.get("prompt") or "")[:MAX_PROMPT]
        system = str(payload.get("system") or "")[:MAX_PROMPT]
        model = payload.get("model") or DEFAULT_MODEL
        if not prompt:
            self._send_json({"ok": False, "error": "no-prompt"}, 400)
            return
        self._send_json(call_gemini(key, prompt, system, model))

    def log_message(self, fmt, *args):
        sys.stderr.write("[cubemon] " + (fmt % args) + "\n")


def main():
    load_env()
    port = int(os.environ.get("PORT") or 8000)
    httpd = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    has_key = "있음" if os.environ.get("GEMINI_API_KEY", "").strip() else "없음"
    print("매튜의 큐브몬 빌더즈 — http://localhost:%d" % port)
    print("GEMINI_API_KEY: %s (.env 파일에 넣으면 AI 기능이 켜집니다)" % has_key)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n서버를 멈췄습니다.")


if __name__ == "__main__":
    main()
