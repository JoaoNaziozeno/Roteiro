# -*- coding: utf-8 -*-
"""
Agenda de revisões (review_js.RV): o cálculo roda no Node com um localStorage falso e datas fixas.
As verificações das páginas leem as páginas GERADAS:

    python -X utf8 build_ecosystem.py
    python -X utf8 -m unittest test_revisoes
"""
import json
import re
import unittest
from pathlib import Path

from review_js import REVIEW_JS
from test_contadores import node

BASE = Path(__file__).resolve().parent

# 27/11/2026, 10h no horário local: "hoje" = 2026-11-27
PREAMBULO = r"""
const store = {};
const localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } };
const NOW = new Date(2026, 10, 27, 10).getTime(), DAY = 86400000;
const R = () => JSON.parse(store["roteiro-review-v1"] || "{}");
const P = () => JSON.parse(store["roteiro-ia-v1"] || "{}");
const limpa = () => { for (const k in store) delete store[k]; };
""" + REVIEW_JS + "\nconst out = {};\n"


def rodar(cenario):
    return node(PREAMBULO + cenario + "\nconsole.log(JSON.stringify(out));")


class AgendaDeRevisoes(unittest.TestCase):
    def test_datas(self):
        r = rodar("""
out.hoje = RV.today(NOW);
out.virada = [RV.addDays("2026-11-30", 1), RV.addDays("2026-12-31", 1), RV.addDays("2026-03-01", -1)];
out.entre = [RV.between("2026-12-31", "2027-01-02"), RV.between("2026-11-27", "2026-11-20")];
out.quando = ["2026-11-26", "2026-11-20", "2026-11-27", "2026-11-28", "2026-11-30", "2026-12-10"].map(d => RV.when(d, NOW));
""")
        self.assertEqual(r["hoje"], "2026-11-27")
        self.assertEqual(r["virada"], ["2026-12-01", "2027-01-01", "2026-02-28"])
        self.assertEqual(r["entre"], [2, -7])
        self.assertEqual(r["quando"], ["atrasada desde ontem", "atrasada desde 20/11", "hoje", "amanhã", "em 3 dias", "10/12"])

    def test_formato_antigo_do_quiz_entra_na_agenda(self):
        r = rodar("""
store["roteiro-review-v1"] = JSON.stringify({
  "ia-0-0-0": { score: 3, total: 3, passedAt: NOW - 2 * DAY, last: NOW - 2 * DAY, next: [NOW - DAY, NOW + DAY, NOW + 5 * DAY, NOW + 19 * DAY] },
  "ia-0-0-1": { score: 3, total: 3, passedAt: NOW - 3 * DAY, done: NOW - DAY, last: NOW - DAY, next: [NOW - 2 * DAY, NOW + DAY, NOW + 4 * DAY, NOW + 18 * DAY] },
  "ia-0-0-2": { score: 3, total: 3, passedAt: NOW - 40 * DAY, done: NOW - DAY, last: NOW - DAY, next: [NOW - 39 * DAY, NOW - 37 * DAY, NOW - 33 * DAY, NOW - 19 * DAY] }
});
out.agenda = RV.agenda(NOW);
out.contagem = RV.counts(NOW);
""")
        self.assertEqual([(i["id"], i["due"], i["step"], i["src"]) for i in r["agenda"]],
                         [("ia-0-0-0", "2026-11-26", 0, "quiz"), ("ia-0-0-1", "2026-11-28", 1, "quiz")])   # a 3ª já fez tudo
        self.assertEqual(r["contagem"], {"late": 1, "hoje": 0, "due": 1, "soon": 1, "total": 2})

    def test_marca_antiga_entra_como_hoje_e_sai_ao_agendar(self):
        r = rodar("""
store["roteiro-ia-v1"] = JSON.stringify({ "mat-3-0-1": { s: "e", n: "", d: "", rv: NOW - 5 * DAY }, "ia-0-0-0": { s: "e" } });
out.antes = RV.agenda(NOW);
const token = RV.schedule("mat-3-0-1", "2026-11-30", NOW);
out.depois = RV.agenda(NOW);
out.flag = P()["mat-3-0-1"].rv === undefined;
out.status = P()["mat-3-0-1"].s;
RV.restore("mat-3-0-1", token, NOW + 1000);
out.desfeito = RV.agenda(NOW);
limpa();
store["roteiro-ia-v1"] = JSON.stringify({ "mat-3-0-2": { s: "e", rv: NOW - DAY } });
RV.complete("mat-3-0-2", "m", NOW);                         // revisou direto a aula da marca antiga
out.origem = RV.stateOf(R()["mat-3-0-2"]).src;
""")
        self.assertEqual([(i["id"], i["due"], i["src"]) for i in r["antes"]], [("mat-3-0-1", "2026-11-27", "manual")])
        self.assertEqual([(i["id"], i["due"], i["src"]) for i in r["depois"]], [("mat-3-0-1", "2026-11-30", "manual")])
        self.assertTrue(r["flag"])
        self.assertEqual(r["status"], "e")   # a situação da aula não muda
        self.assertEqual([(i["id"], i["due"]) for i in r["desfeito"]], [("mat-3-0-1", "2026-11-27")])
        self.assertEqual(r["origem"], "manual")   # continua "agendada por você", não "pelo quiz"

    def test_intervalos_crescem_e_a_aula_fica_dominada(self):
        r = rodar("""
RV.schedule("ia-0-1-0", "2026-11-27", NOW);
out.passos = [];
let t = NOW;
for (let i = 0; i < 5; i++) { RV.complete("ia-0-1-0", "f", t); const st = RV.stateOf(R()["ia-0-1-0"]); out.passos.push(st ? [st.step, st.due] : null); }
out.dominada = Boolean(R()["ia-0-1-0"].mastered);
limpa();
RV.schedule("ia-0-1-1", "2026-11-27", NOW);
RV.complete("ia-0-1-1", "f", NOW); RV.complete("ia-0-1-1", "f", NOW);   // passo 2 (7 dias)
RV.complete("ia-0-1-1", "m", NOW); out.esforco = RV.stateOf(R()["ia-0-1-1"]);
RV.complete("ia-0-1-1", "z", NOW); out.esqueci = RV.stateOf(R()["ia-0-1-1"]);
for (let i = 0; i < 20; i++) RV.complete("ia-0-1-1", "m", NOW + i);
out.hist = R()["ia-0-1-1"].hist.length;
out.previa = ["z", "m", "f"].map(g => RV.preview("ia-0-1-1", g, NOW));
""")
        self.assertEqual(r["passos"], [[1, "2026-11-30"], [2, "2026-12-04"], [3, "2026-12-18"], [4, "2027-01-26"], None])
        self.assertTrue(r["dominada"])
        self.assertEqual((r["esforco"]["step"], r["esforco"]["due"]), (2, "2026-12-11"))   # com esforço: meio passo (7 → 14 dias)
        self.assertEqual((r["esqueci"]["step"], r["esqueci"]["due"]), (0, "2026-11-28"))   # não lembrei: amanhã
        self.assertEqual(r["hist"], 12)
        self.assertEqual(r["previa"], ["2026-11-28", "2027-01-26", None])   # no topo: com esforço repete 60 dias; fácil domina

    def test_quiz_agenda_a_primeira_e_refazer_no_dia_conta_como_revisao(self):
        r = rodar("""
RV.quizPassed("ia-0-0-0", 2, 3, NOW);
out.primeira = R()["ia-0-0-0"];
RV.quizPassed("ia-0-0-0", 3, 3, NOW + 3600e3);              // antes do dia: só atualiza a nota
out.antesDoDia = RV.stateOf(R()["ia-0-0-0"]);
RV.quizPassed("ia-0-0-0", 3, 3, NOW + DAY);                 // no dia da revisão, tudo certo = fácil
out.noDia = RV.stateOf(R()["ia-0-0-0"]);
out.notas = R()["ia-0-0-0"].hist.map(h => h[1]);
limpa();
RV.schedule("ia-0-0-1", "2026-12-05", NOW);                 // você já tinha marcado uma data
RV.quizPassed("ia-0-0-1", 3, 3, NOW);
out.manual = RV.stateOf(R()["ia-0-0-1"]);
""")
        p = r["primeira"]
        self.assertEqual((p["due"], p["step"], p["src"], p["score"], p["total"]), ("2026-11-28", 0, "quiz", 2, 3))
        self.assertTrue(p["passedAt"])
        self.assertEqual(r["antesDoDia"]["due"], "2026-11-28")
        self.assertEqual((r["noDia"]["step"], r["noDia"]["due"]), (1, "2026-12-01"))
        self.assertEqual(r["notas"], ["f"])
        self.assertEqual((r["manual"]["due"], r["manual"]["src"]), ("2026-12-05", "manual"))

    def test_tirar_e_desfazer(self):
        r = rodar("""
RV.quizPassed("ia-0-2-0", 3, 3, NOW);
const tk = RV.remove("ia-0-2-0", NOW);
out.semAgenda = RV.agenda(NOW).length;
RV.restore("ia-0-2-0", tk, NOW + 5);
out.volta = RV.stateOf(R()["ia-0-2-0"]);
const tk2 = RV.schedule("ia-0-2-9", "2026-12-01", NOW);      // aula que não estava na agenda
RV.restore("ia-0-2-9", tk2, NOW + 5);
out.someDeNovo = RV.stateOf(R()["ia-0-2-9"]);
out.last = R()["ia-0-2-9"].last;
""")
        self.assertEqual(r["semAgenda"], 0)
        self.assertEqual(r["volta"]["due"], "2026-11-28")
        self.assertIsNone(r["someDeNovo"])
        self.assertGreater(r["last"], 0)

    def test_numeros_da_semana(self):
        r = rodar("""
store["roteiro-review-v1"] = JSON.stringify({
  "ia-0-0-0": { due: "2026-11-30", step: 1, hist: [[NOW - 2 * DAY, "z"], [NOW - DAY, "m"], [NOW - 20 * DAY, "z"]] },
  "mat-0-0-0": { due: null, step: 4, mastered: NOW - DAY, hist: [[NOW, "f"]] }
});
out.s = RV.stats(NOW);
""")
        s = r["s"]
        self.assertEqual((s["feitas"], s["f"], s["m"], s["z"], s["dominadas"], s["streak"]), (3, 1, 1, 1, 1, 3))
        self.assertEqual(s["hard"], [["ia-0-0-0", 2]])


class MetaDiariaEFila(unittest.TestCase):
    # 20 vencidas (14 atrasadas + 6 de hoje) e mais 3 por dia nos próximos dias
    AGENDA = r"""
const rec = {};
for (let i = 0; i < 20; i++) rec["ia-1-0-" + i] = { due: RV.addDays("2026-11-27", i < 14 ? -(14 - i) : 0), step: 1, src: "quiz" };
for (let d = 1; d <= 20; d++) for (let k = 0; k < 3; k++) rec["mat-" + d + "-0-" + k] = { due: RV.addDays("2026-11-27", d), step: 2, src: "quiz" };
store["roteiro-review-v1"] = JSON.stringify(rec);
"""

    def test_preferencia_padrao_e_valores_aceitos(self):
        r = rodar("""
out.padrao = RV.prefs().porDia;
RV.setPrefs({ porDia: 8 }, NOW); out.oito = RV.prefs();
store["roteiro-rev-prefs"] = JSON.stringify({ porDia: 7 }); out.invalida = RV.prefs().porDia;
store["roteiro-rev-prefs"] = JSON.stringify({ porDia: 0, t: 5 }); out.semLimite = RV.prefs().porDia;
""")
        self.assertEqual(r["padrao"], 5)
        self.assertEqual(r["oito"]["porDia"], 8)
        self.assertGreater(r["oito"]["t"], 0)                    # o instante decide a junção com a nuvem
        self.assertEqual((r["invalida"], r["semLimite"]), (5, 0))

    def test_meta_de_hoje_e_fila(self):
        r = rodar(self.AGENDA + """
out.zero = RV.dose(NOW);
const R0 = R();
R0["ia-1-0-0"].hist = [[NOW - 3600e3, "f"]]; R0["ia-1-0-1"].hist = [[NOW - 7200e3, "m"], [NOW - 30 * DAY, "f"]];
store["roteiro-review-v1"] = JSON.stringify(R0);
out.duas = RV.dose(NOW);
out.semLimite = RV.dose(NOW, 0);
out.filtro = RV.dose(NOW, 5, id => id !== "ia-1-0-2");
""")
        z = r["zero"]
        self.assertEqual((z["porDia"], z["feitas"], z["rest"], len(z["hoje"]), len(z["fila"])), (5, 0, 5, 5, 15))
        self.assertEqual([i["id"] for i in z["hoje"]], ["ia-1-0-0", "ia-1-0-1", "ia-1-0-2", "ia-1-0-3", "ia-1-0-4"])   # as mais antigas
        d = r["duas"]
        self.assertEqual((d["feitas"], d["rest"], len(d["fila"])), (2, 3, 17))      # só as feitas HOJE contam
        self.assertEqual((r["semLimite"]["rest"], len(r["semLimite"]["fila"])), (20, 0))
        self.assertNotIn("ia-1-0-2", [i["id"] for i in r["filtro"]["hoje"] + r["filtro"]["fila"]])

    def test_projecao_diz_quando_a_fila_acaba(self):
        r = rodar(self.AGENDA + """
out.cinco = RV.project(NOW, 5, 30);
out.tres = RV.project(NOW, 3, 20);
out.oito = RV.project(NOW, 8, 14);
""")
        c = r["cinco"]
        # hoje faz 5 (fila 15); depois entram 3 e saem 5 por dia: 15 → 13 → ... → 1 → 0 no 8º dia
        self.assertEqual(c["plano"][0]["n"], 5)
        self.assertEqual([p["n"] for p in c["plano"][1:4]], [5, 5, 5])
        self.assertEqual((c["fila"], c["fim"]), (15, 8))
        self.assertAlmostEqual(c["media"], 3 * 20 / 29, places=3)
        self.assertIsNone(r["tres"]["fim"])          # 3 por dia = 3 que vencem por dia: a fila não diminui
        self.assertEqual(r["oito"]["fim"], 3)


class EscalaDeMeioPassoEInglesLeve(unittest.TestCase):
    def test_com_esforco_avanca_meio_passo_e_so_facil_nos_60_domina(self):
        r = rodar("""
RV.schedule("ia-0-1-0", "2026-11-27", NOW);
out.dias = [];
for (let i = 0; i < 10; i++) { RV.complete("ia-0-1-0", "m", NOW); const x = R()["ia-0-1-0"]; out.dias.push(x.due ? RV.between("2026-11-27", x.due) : null); }
out.rec = R()["ia-0-1-0"];
RV.complete("ia-0-1-0", "f", NOW); out.dominada = Boolean(R()["ia-0-1-0"].mastered);
limpa();
RV.schedule("ia-0-1-1", "2026-11-27", NOW);
for (let i = 0; i < 4; i++) RV.complete("ia-0-1-1", "f", NOW);      // 3 → 7 → 21 → 60
out.f4 = R()["ia-0-1-1"];
limpa();
store["roteiro-review-v1"] = JSON.stringify({ "ia-0-1-2": { due: "2026-11-27", step: 3, src: "quiz", next: [] } });   // registro antigo (21 dias)
out.antigaM = RV.preview("ia-0-1-2", "m", NOW); out.antigaF = RV.preview("ia-0-1-2", "f", NOW);
""")
        self.assertEqual(r["dias"], [2, 3, 5, 7, 14, 21, 40, 60, 60, 60])   # com esforço nunca domina
        self.assertEqual((r["rec"]["nivel"], r["rec"]["step"]), (8, 4))     # step antigo continua gravado
        self.assertTrue(r["dominada"])
        self.assertEqual((r["f4"]["nivel"], r["f4"]["step"], r["f4"]["due"]), (8, 4, "2027-01-26"))
        self.assertEqual((r["antigaM"], r["antigaF"]), ("2027-01-06", "2027-01-26"))   # 21 dias: +1 → 40; +2 → 60

    def test_ingles_leve_3_14_45_e_so_nao_lembrei_recomeca(self):
        r = rodar("""
RV.quizPassed("ing-0-0-0", 3, 3, NOW);
out.primeira = R()["ing-0-0-0"];
RV.complete("ing-0-0-0", "m", NOW); out.m1 = R()["ing-0-0-0"].due;
RV.complete("ing-0-0-0", "z", NOW); out.z = R()["ing-0-0-0"].due;
RV.complete("ing-0-0-0", "f", NOW); RV.complete("ing-0-0-0", "m", NOW); out.topo = R()["ing-0-0-0"];
RV.complete("ing-0-0-0", "m", NOW); out.dominada = Boolean(R()["ing-0-0-0"].mastered);
RV.quizPassed("ing-6-0-0", 3, 3, NOW); out.modulo7 = R()["ing-6-0-0"].due;    // Inglês para IA: agenda normal
out.escala = [RV.scaleOf("ing-5-3-1"), RV.scaleOf("ing-6-0-0"), RV.scaleOf("mat-0-0-0")];
""")
        p = r["primeira"]
        self.assertEqual((p["due"], p["nivel"], p["esc"]), ("2026-11-30", 0, "leve"))
        self.assertEqual((r["m1"], r["z"]), ("2026-12-11", "2026-11-30"))   # com esforço avança; não lembrei recomeça
        self.assertEqual((r["topo"]["nivel"], r["topo"]["due"], r["topo"]["step"]), (2, "2027-01-11", 3))
        self.assertTrue(r["dominada"])
        self.assertEqual(r["modulo7"], "2026-11-28")
        self.assertEqual(r["escala"], [[3, 14, 45], [1, 2, 3, 5, 7, 14, 21, 40, 60], [1, 2, 3, 5, 7, 14, 21, 40, 60]])

    def test_modo_normal_e_sem_agenda_no_ingles(self):
        r = rodar("""
RV.quizPassed("ing-0-0-0", 3, 3, NOW); RV.complete("ing-0-0-0", "f", NOW);    // leve: 14 dias
RV.quizPassed("ing-6-0-0", 3, 3, NOW);
RV.setPrefs({ ingles: "normal" }, NOW);
out.normalF = RV.preview("ing-0-0-0", "f", NOW);                           // 14 dias na escala normal: +2 → 40
out.ids = RV.agenda(NOW).map(it => it.id);
RV.setPrefs({ ingles: "off" }, NOW);
out.semAgenda = RV.agenda(NOW).map(it => it.id);
out.guardado = Boolean(R()["ing-0-0-0"].due);
RV.setPrefs({ ingles: "leve" }, NOW);
out.volta = RV.agenda(NOW).map(it => it.id);
store["roteiro-rev-prefs"] = JSON.stringify({ porDia: 5, ingles: "xx" }); out.invalido = RV.prefs().ingles;
""")
        self.assertEqual(r["normalF"], "2027-01-06")
        self.assertEqual(r["ids"], ["ing-6-0-0", "ing-0-0-0"])
        self.assertEqual(r["semAgenda"], ["ing-6-0-0"])     # só as aulas de vídeo somem
        self.assertTrue(r["guardado"])                      # nada é apagado
        self.assertEqual(r["volta"], r["ids"])
        self.assertEqual(r["invalido"], "leve")

    def test_intervalos_longos_vao_para_o_dia_mais_vazio(self):
        r = rodar("""
const rec = { "ia-0-1-0": { due: "2026-11-27", step: 2, nivel: 4, src: "quiz", next: [] } };   // 7 dias: com esforço → 14
for (let k = 0; k < 3; k++) rec["mat-0-0-" + k] = { due: "2026-12-11", step: 2, src: "quiz" };   // o dia certo está cheio
rec["mat-0-1-0"] = { due: "2026-12-12", step: 2, src: "quiz" };
rec["ia-0-2-0"] = { due: "2026-11-27", step: 0, nivel: 0, src: "quiz", next: [] };              // 1 dia: não se mexe
rec["mat-0-2-0"] = { due: "2026-11-28", step: 2, src: "quiz" };
store["roteiro-review-v1"] = JSON.stringify(rec);
out.previa = RV.preview("ia-0-1-0", "m", NOW);
RV.complete("ia-0-1-0", "m", NOW); out.longo = R()["ia-0-1-0"].due;
RV.complete("ia-0-2-0", "z", NOW); out.curto = R()["ia-0-2-0"].due;
""")
        self.assertEqual((r["previa"], r["longo"]), ("2026-12-10", "2026-12-10"))   # 11/12 tem 3, 10/12 nenhuma
        self.assertEqual(r["curto"], "2026-11-28")


class PaginasComAgenda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ler = lambda self, n: (BASE / n).read_text(encoding="utf-8")

    def test_pagina_revisoes_existe_e_vai_para_o_deploy(self):
        s = self.ler("revisoes.html")
        self.assertIn('<body data-track="rev">', s)
        self.assertIn("const RV = (() => {", s)
        self.assertIn("awsRealtimePullFromDynamoDB", s)          # sincroniza com a nuvem como as outras
        self.assertIn('id="rv-lista"', s)
        self.assertTrue((BASE / "dist_deploy" / "revisoes.html").exists())
        import zipfile
        self.assertIn("revisoes.html", zipfile.ZipFile(BASE / "roteiro_aws_deploy.zip").namelist())

    def test_menu_tem_revisoes_com_contador_em_todas_as_paginas(self):
        for nome in ("index.html", "ia.html", "matematica.html", "ingles.html", "projetos.html", "revisoes.html",
                     "Roteiro de Estudo_ do zero à IA.html"):
            s = self.ler(nome)
            nav = s[s.index('<nav class="nav-links"'):s.index("</nav>")]
            self.assertEqual(nav.count('href="revisoes.html"'), 1, nome)
            self.assertIn('id="nav-rv-badge"', nav, nome)
            self.assertLess(s.index("const RV = (() => {"), s.index('<nav class="nav-links"'), nome)   # contador antes da 1ª pintura
            self.assertIn("rvNavBadge()", s[s.index("</nav>"):s.index("</nav>") + 4000], nome)
        self.assertIn('href="revisoes.html" class="nav-link active"', self.ler("revisoes.html"))

    def test_trilhas_hub_e_quiz_usam_a_agenda(self):
        for nome in ("ia.html", "matematica.html", "ingles.html"):
            s = self.ler(nome)
            self.assertNotIn("toggleTopicReview", s, nome)
            self.assertIn("openReviewMenu(CURRENT_MODAL_TOPIC_ID, this)", s, nome)
            self.assertIn("RV.byId()", s, nome)
            self.assertIn("RV.quizPassed(", s, nome)
            self.assertNotIn("LV2_REVIEW_DAYS", s, nome)
        hub = self.ler("index.html")
        self.assertIn('id="av-hoje"', hub)              # as revisões de hoje aparecem no cartão "Hoje" (avisos)
        self.assertNotIn("function cqReviewDone", hub)

    def test_pagina_mostra_meta_fila_e_ajustes(self):
        s = self.ler("revisoes.html")
        self.assertIn('id="rv-leg"', s)                          # legenda do calendário da fila
        self.assertIn("function rvpAjustes(anchor)", s)          # 3, 5, 8, 10 ou sem limite
        self.assertIn("RV.dose(null, null, RV_KEEP)", s)
        self.assertIn('"Na fila<small>', s)
        self.assertIn('data-ing="', s)                           # agenda das aulas de vídeo de Inglês
        self.assertIn("1 → 2 → 3 → 5 → 7 → 14 → 21 → 40 → 60 dias", s)
        self.assertNotIn('rvpSection("Atrasadas"', s)
        ia = self.ler("ia.html")
        self.assertIn('rev_prefs: awsReadJson("roteiro-rev-prefs", null)', ia)   # a meta vai para a nuvem
        self.assertIn('"roteiro-rev-prefs"', ia[ia.index("const STUDY_KEYS"):ia.index("const STUDY_PREFIXES")])

    def test_sincronizacao_avisa_as_paginas(self):
        s = self.ler("ia.html")
        pull = s[s.index("async function awsRealtimePullFromDynamoDB"):]
        pull = pull[:pull.index("\n}\n")]
        self.assertIn('new CustomEvent("rv:change")', pull)


if __name__ == "__main__":
    unittest.main()
