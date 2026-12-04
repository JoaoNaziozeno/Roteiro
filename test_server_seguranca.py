# -*- coding: utf-8 -*-
"""Segurança do server.py local: API só com sessão, CORS restrito e nada de arquivo sensível pela web.

    python -X utf8 -m unittest test_server_seguranca
"""
import http.client
import json
import os
import shutil
import sys
import tempfile
import threading
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="roteiro-test-")
SECRET = "s" * 48

# Configuração do teste: SQLite temporário, nada do .env real
os.environ.update({
    "DB_TYPE": "sqlite", "SQLITE_PATH": os.path.join(TMP, "teste.db"), "TOKEN_SECRET": SECRET,
    "ALLOWED_ORIGINS": "http://localhost:8000", "HOST": "127.0.0.1",
})
sys.path.insert(0, HERE)
import server  # noqa: E402
import aws_lambda_dynamodb as L  # noqa: E402


def token(email="aluno@roteiro.test", aud="app"):
    return L.make_token({"email": email, "role": "student"}, aud)[0]


class ServerSegurancaTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.ReusableServer(("127.0.0.1", 0), server.RoteiroHandler)
        cls.port = cls.httpd.server_address[1]
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        try:
            server.DB.conn.close()
        except Exception:
            pass
        shutil.rmtree(TMP, ignore_errors=True)

    def req(self, method, path, body=None, headers=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        data = json.dumps(body).encode() if body is not None else None
        c.request(method, path, body=data, headers=headers or {})
        r = c.getresponse()
        out = (r.status, dict(r.getheaders()), r.read())
        c.close()
        return out

    def auth(self, email="aluno@roteiro.test", **extra):
        return dict({"Authorization": "Bearer " + token(email)}, **extra)

    # ---------------------------------------------------------------- API
    def test_api_sem_sessao_recusa(self):
        for method, path in (("GET", "/api/status"), ("GET", "/api/progress"), ("GET", "/api/phases"),
                             ("POST", "/api/progress"), ("POST", "/api/progress/clear")):
            st, _, _ = self.req(method, path, {} if method == "POST" else None)
            self.assertEqual(st, 401, (method, path))

    def test_token_invalido_ou_adulterado(self):
        t = token()
        for bad in ("abc", t[:-2] + "xx", t.split(".")[0] + ".", "Bearer"):
            st, _, _ = self.req("GET", "/api/status", headers={"Authorization": "Bearer " + bad})
            self.assertEqual(st, 401, bad)
        outro = L.make_token({"email": "x@y.z", "role": "student"}, "invite")[0] if "invite" in L.TOKEN_TTL else None
        if outro:
            st, _, _ = self.req("GET", "/api/status", headers={"Authorization": "Bearer " + outro})
            self.assertEqual(st, 401)

    def test_progresso_separado_por_usuario(self):
        st, _, body = self.req("POST", "/api/progress", {"topic_id": "ia-0-0-0", "s": "e", "n": "nota da ana", "user_id": 99},
                               self.auth("ana@roteiro.test", **{"Content-Type": "application/json"}))
        self.assertEqual(st, 200, body)
        st, _, body = self.req("GET", "/api/progress", headers=self.auth("ana@roteiro.test"))
        self.assertEqual(json.loads(body)["ia-0-0-0"]["n"], "nota da ana")
        # user_id enviado pelo cliente é ignorado: outra conta não vê nada
        st, _, body = self.req("GET", "/api/progress?user_id=1", headers=self.auth("bruno@roteiro.test"))
        self.assertNotIn("ia-0-0-0", json.loads(body))
        st, _, body = self.req("GET", "/api/status", headers=self.auth("ana@roteiro.test"))
        self.assertNotIn("user_id", json.loads(body))

    def test_json_invalido_e_corpo_grande(self):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        c.request("POST", "/api/progress", body=b"{nao e json", headers=self.auth())
        self.assertEqual(c.getresponse().status, 400)
        c.close()
        st, _, _ = self.req("POST", "/api/progress", None, self.auth(**{"Content-Length": str(50 * 1024 * 1024)}))
        self.assertEqual(st, 413)

    # ---------------------------------------------------------------- CORS
    def test_cors_restrito(self):
        _, h, _ = self.req("OPTIONS", "/api/status", headers={"Origin": "https://evil.example"})
        self.assertNotIn("Access-Control-Allow-Origin", h)
        _, h, _ = self.req("OPTIONS", "/api/status", headers={"Origin": "http://localhost:8000"})
        self.assertEqual(h.get("Access-Control-Allow-Origin"), "http://localhost:8000")
        _, h, _ = self.req("GET", "/index.html", headers={"Origin": "https://evil.example"})
        self.assertNotIn("Access-Control-Allow-Origin", h)
        self.assertNotEqual(h.get("Access-Control-Allow-Origin"), "*")

    # ---------------------------------------------------------------- arquivos
    def test_arquivos_sensiveis_bloqueados(self):
        for path in ("/.env", "/.env.example", "/roteiro.db", "/server.py", "/aws_lambda_dynamodb.py",
                     "/roteiro_aws_deploy.zip", "/Firefox%20Installer.exe", "/.git/config", "/.gitignore",
                     "/dev_accounts.json", "/schema.sql", "/../server.py", "/%2e%2e/%2e%2e/Windows/win.ini",
                     "/__pycache__/server.cpython-315.pyc", "/.claude/launch.json"):
            st, _, body = self.req("GET", path)
            self.assertEqual(st, 404, path)
            self.assertNotIn(b"DB_PASSWORD", body)

    def test_site_continua_servido(self):
        for path in ("/", "/ia.html", "/treino_ia.json"):
            if path != "/" and not os.path.exists(os.path.join(HERE, path.lstrip("/"))):
                continue
            st, _, _ = self.req("GET", path)
            self.assertEqual(st, 200, path)

    def test_erro_nao_vaza_detalhes(self):
        st, _, body = self.req("GET", "/nao-existe.html")
        self.assertEqual(st, 404)
        self.assertNotIn(HERE.encode(), body)
        st, _, body = self.req("POST", "/api/nada", {}, self.auth(**{"Content-Type": "application/json"}))
        self.assertEqual(st, 404)
        self.assertNotIn(b"Traceback", body)


if __name__ == "__main__":
    unittest.main()
