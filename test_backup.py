# -*- coding: utf-8 -*-
"""
Backup do progresso (BK): o cálculo roda no Node com um localStorage falso; as verificações das
páginas leem as páginas GERADAS:

    python -X utf8 build_ecosystem.py
    python -X utf8 -m unittest test_backup
"""
import json
import unittest

from backup_js import BACKUP_JS
from test_contadores import ler, node

BASE_JS = r"""
const store = {};
const localStorage = {
  getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); },
  removeItem: k => { delete store[k]; }, key: i => Object.keys(store)[i] || null,
  get length() { return Object.keys(store).length; }
};
const put = (k, v) => { store[k] = typeof v === "string" ? v : JSON.stringify(v); };
""" + BACKUP_JS + "\nconst out = {};\n"


def rodar(js):
    return node(BASE_JS + js + "\nconsole.log(JSON.stringify(out));")


ESTUDO = r"""
put("roteiro-ia-v1", { "ia-0-0-0": { s: "e" }, "ia-0-0-1": { s: "r" }, "mat-0-0-0": { s: "e" } });
put("roteiro-review-v1", { "ia-0-0-0": { last: 1 }, "mat-0-0-0": { last: 2 } });
put("roteiro-answers-v1", { "ia-0-0-0": { t: 1 } });
put("roteiro-sessions-v1", [{ t: 1, sec: 60 }, { t: 2, sec: 30 }, { t: 3, sec: 10 }]);
put("roteiro-note-ia-0-0-0", "minha nota");
put("roteiro-theme", "light");
put("roteiro_auth_user", { token: "segredo" });
put("roteiro_saved_email", "a@b.c");
put("roteiro-sync-base", {});
put("outra-coisa", "x");
"""


class Backup(unittest.TestCase):
    def test_leva_o_estudo_e_deixa_login_de_fora(self):
        r = rodar(ESTUDO + "out.b = BK.build('João', new Date(2026, 11, 22, 14).getTime());")
        b = r["b"]
        self.assertEqual(b["arquivo"], "roteiro-backup-2026-12-22.json")
        self.assertEqual((b["pacote"]["app"], b["pacote"]["tipo"], b["pacote"]["versao"], b["pacote"]["nome"]),
                         ("roteiro", "backup", 1, "João"))
        self.assertEqual(sorted(b["pacote"]["dados"]), [
            "roteiro-answers-v1", "roteiro-ia-v1", "roteiro-note-ia-0-0-0", "roteiro-review-v1",
            "roteiro-sessions-v1", "roteiro-theme"])

    def test_resumo(self):
        r = rodar(ESTUDO + "out.s = BK.summary(BK.collect());")
        self.assertEqual(r["s"], {"aulas": 2, "revisoes": 2, "notas": 2, "sessoes": 3})

    def test_ida_e_volta(self):
        r = rodar(ESTUDO + r"""
const texto = JSON.stringify(BK.build("João").pacote);
for (const k of Object.keys(store)) delete store[k];
put("roteiro-ia-v1", { "ing-0-0-0": { s: "e" } });   // progresso que estava aqui antes
put("roteiro-effort-v1", { x: 1 });                   // só existe aqui: some ao importar
put("roteiro_auth_user", "fica");
const p = BK.parse(texto);
BK.apply(p.pacote.dados);
out.ok = p.ok; out.store = store;
""")
        self.assertTrue(r["ok"])
        st = r["store"]
        self.assertEqual(json.loads(st["roteiro-ia-v1"]), {"ia-0-0-0": {"s": "e"}, "ia-0-0-1": {"s": "r"}, "mat-0-0-0": {"s": "e"}})
        self.assertEqual(st["roteiro-note-ia-0-0-0"], "minha nota")
        self.assertNotIn("roteiro-effort-v1", st)
        self.assertEqual(st["roteiro_auth_user"], "fica")

    def test_recusa_arquivos_errados(self):
        r = rodar(r"""
out.a = BK.parse("isto não é json");
out.b = BK.parse(JSON.stringify({ app: "outro", tipo: "backup", dados: {} }));
out.c = BK.parse(JSON.stringify({ app: "roteiro", tipo: "backup", versao: 9, dados: { "roteiro-ia-v1": "{}" } }));
out.d = BK.parse(JSON.stringify({ app: "roteiro", tipo: "backup", versao: 1, dados: { "roteiro_auth_user": "x", "lixo": "y" } }));
out.e = BK.parse(JSON.stringify({ app: "roteiro", tipo: "backup", versao: 1, dados: { "roteiro-ia-v1": "{}", "roteiro_auth_user": "x" } }));
""")
        self.assertEqual([r[k]["ok"] for k in "abcde"], [False, False, False, False, True])
        self.assertEqual(list(r["e"]["pacote"]["dados"]), ["roteiro-ia-v1"])


class Paginas(unittest.TestCase):
    def test_menu_da_conta_tem_exportar(self):
        for nome in ["index.html", "ia.html", "matematica.html", "ingles.html", "projetos.html", "revisoes.html"]:
            h = ler(nome)
            self.assertIn('onclick="exportarProgresso()"', h, nome)
            self.assertIn("var BK = (function", h, nome)
            self.assertIn("async function exportarProgresso()", h, nome)


if __name__ == "__main__":
    unittest.main()
