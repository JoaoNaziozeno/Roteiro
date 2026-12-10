# -*- coding: utf-8 -*-
"""Meta personalizada no hub: meses ou data final, a calculadora pelas horas por semana e a sincronização."""
import json
import os
import subprocess
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))


def ler(nome):
    with open(os.path.join(AQUI, nome), encoding="utf-8") as f:
        return f.read()


def trecho_meta():
    s = ler("index.html")
    return s[s.index("let hubCustom = null"):s.index("function loadPaceSettings()")]


PREAMBULO = r"""
const store = {};
const localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); } };
const PACE_KEY = "roteiro-hub-pace";
const HUB_PRESETS = { sprint: { months: 4, days: 120 }, optimistic: { months: 6, days: 180 }, standard: { months: 14, days: 420 },
                      none: { days: null } };
let currentPace = "optimistic", currentStartDate = "2026-11-01", pintou = 0;
const formatDateBR = d => String(d.getDate()).padStart(2, "0") + "/" + String(d.getMonth() + 1).padStart(2, "0") + "/" + d.getFullYear();
const jrEl = () => null, triggerPulse = () => {}, calcAndPaint = () => { pintou++; };
const out = {};
"""


def rodar(corpo):
    js = PREAMBULO + trecho_meta() + corpo + "\nconsole.log(JSON.stringify(out));"
    r = subprocess.run(["node", "-e", js], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise AssertionError(r.stderr)
    return json.loads(r.stdout)


class MetaPersonalizada(unittest.TestCase):
    def test_le_meses_data_e_atalhos(self):
        r = rodar("""
out.p = ["custom:9m", "custom:2027-09-30", "custom:0m", "custom:99m", "custom:abc", "std"].map(hubParseCustom);
out.a = [hubApplyPace("custom:12m"), currentPace, hubApplyPace("standard"), currentPace, hubApplyPace("std"), currentPace,
         hubApplyPace("custom"), currentPace];
""")
        self.assertEqual(r["p"], [{"months": 9}, {"date": "2027-09-30"}, None, None, None, None])
        self.assertEqual(r["a"], [True, "custom", True, "standard", False, "standard", False, "standard"])

    def test_meta_em_meses_acompanha_o_inicio_e_data_e_fixa(self):
        r = rodar("""
hubSetCustom({ months: 9 });
out.salvo = store[PACE_KEY]; out.meses = hubCustomPreset(); out.pintou = pintou;
currentStartDate = "2026-12-01"; out.outroInicio = hubCustomPreset().days;
hubSetCustom({ date: "2027-09-30" });
out.salvoData = store[PACE_KEY]; out.data = hubCustomPreset();
""")
        self.assertEqual(r["salvo"], "custom:9m")
        self.assertEqual((r["meses"]["months"], r["meses"]["days"], r["meses"]["nome"], r["meses"]["botao"]),
                         (9, 273, "sua meta de 9 meses", "✏️ 9 meses"))
        self.assertEqual(r["pintou"], 1)
        self.assertEqual(r["outroInicio"], 274)                       # a meta acompanha o início: 01/12 → 01/09
        self.assertEqual(r["salvoData"], "custom:2027-09-30")
        self.assertEqual((r["data"]["days"], r["data"]["nome"], r["data"]["botao"]), (303, "sua meta de 30/09/2027", "✏️ até 30/09"))

    def test_calculadora_pelas_horas_por_semana(self):
        r = rodar("""
const ini = new Date("2026-11-01T00:00:00").getTime(), now = new Date("2026-12-09T12:00:00").getTime();
const J = { remaining: 900, hpp: null, now, T: { points: 1031, topics: 298 } };
out.semHist = hubGoalCalc(10, J, ini);
out.comHist = hubGoalCalc(10, Object.assign({}, J, { hpp: 0.5 }), ini);
out.vinte = hubGoalCalc(20, J, ini).sug;
""")
        a = r["semHist"]
        rev = 6.4 * 0.1 / (1031 / 298)
        self.assertAlmostEqual(a["rev"], rev, places=6)
        self.assertAlmostEqual(a["aulasH"], 10 * 0.3 / (0.3 + rev), places=6)
        semanas = 900 / (10 / (0.3 + rev))
        self.assertAlmostEqual(a["meses"], (38.5 + semanas * 7) / 30.44, places=2)
        self.assertEqual(a["sug"], 12)                                  # 11,3 meses: arredonda para cima
        self.assertGreater(r["comHist"]["sug"], a["sug"])               # mais tempo por ponto, mais meses
        self.assertLess(r["vinte"], a["sug"])


class PaginaDoHub(unittest.TestCase):
    def test_hub_tem_botao_painel_e_frases_da_meta(self):
        s = ler("index.html")
        for trecho in ('id="btn-pace-custom"', 'id="jr-goal"', "function hubGoalPaint()", "hubGoalPaint();",
                       '(currentPace === "custom" ? hubCustomPreset() : HUB_PRESETS[currentPace])',
                       'const metaNome = preset.nome || "meta de "'):
            self.assertIn(trecho, s, trecho)

    def test_nuvem_aplica_a_meta_personalizada(self):
        s = ler("index.html")
        self.assertIn('if (typeof hubApplyPace === "function") hubApplyPace(cloud.pace);', s)


if __name__ == "__main__":
    unittest.main()
