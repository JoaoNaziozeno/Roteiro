# -*- coding: utf-8 -*-
"""
Treino: questões de marcar para fixar cada aula, principalmente de código e de contas.

Tipos de questão ("k"):
  saida     "Qual é a saída?": codigo, opcoes (texto da tela), correta, porques (opcional), x
  lacuna    "Complete o código": codigo com "____", pergunta, opcoes (pedaços de código), correta, saida, x
  erro      "Ache o erro": codigo, linha (1 = primeira), correcao (a linha certa), saida (opcional), pergunta (opcional), x
  conceito  múltipla escolha: pergunta (HTML, aceita $LaTeX$), opcoes, correta, porques (opcional), codigo (opcional), x
  conta     "Faça a conta": g (id do gerador em treino_contas.py) e p (parâmetros, opcional). Os números mudam a cada vez.
Todos aceitam "tema" (rótulo curto para a lista de erros) e "fixa": true (não embaralhar as alternativas).

Explicação detalhada (depois de responder): com "passos" (lista de etapas, HTML com $LaTeX$), a caixa mostra
  "Sua resposta"  por que a alternativa marcada está errada: porques[i] (nas contas, o "det" de cada errada)
  "Passo a passo" as etapas, numeradas
  "A ideia"       o x: o conceito por trás da conta ou do código
Sem "passos", a caixa mostra só o x (e o porquê da errada, quando houver), como antes.

As questões de código são conferidas rodando o Python (treino.py / test_treino.py): o gabarito é o que o
Python imprime de verdade. Os geradores de conta são sorteados centenas de vezes nos testes e conferidos com o NumPy.

TR_JS     cálculo, sem tela (sorteio, alternativas, gravação do resultado); roda no Node nos testes
TR_UI_JS  a sessão na tela: o treino de cada aula fica no fim da Aula Visual (uma questão por vez, sem janela por cima)
          e o treino misto por módulo, na página Revisões, abre numa janela como a revisão ativa.
          O treino aprovado (RM.TR_MIN% de acertos) vale parte dos pontos da aula (RM.TR_SHARE, metrics_js.py).
TR_CSS    estilos
"""

TR_JS = r"""
// =================== TREINO: questões de marcar (sem tela; testado no Node) ===================
const TR = (() => {
  const KIND = { saida: "🐍 Qual é a saída?", lacuna: "🧩 Complete o código", erro: "🐞 Ache o erro",
                 conta: "🔢 Faça a conta", conceito: "🧠 Conceito" };
  const SHORT = { saida: "saída", lacuna: "completar", erro: "erro", conta: "conta", conceito: "conceito" };
  const ICON = { saida: "🐍", lacuna: "🧩", erro: "🐞", conta: "🔢", conceito: "🧠" };
  const ASK = { saida: "O que aparece na tela?", erro: "Este programa tem um erro. Em qual linha ele está?" };
  const ANS_KEY = "roteiro-answers-v1";   // o resultado fica junto das respostas da aula (vai para a nuvem com elas)
  const PER_SESSION = 10;

  // Números pseudoaleatórios com semente (os testes repetem o mesmo sorteio); na página, Math.random
  function rng(seed) {
    let a = seed >>> 0;
    return () => {
      a = (a + 0x6D2B79F5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function shuffle(arr, rnd) {
    rnd = rnd || Math.random;
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }

  // ---- números em LaTeX (vírgula decimal, nunca "-0") ----
  function n(x, casas) {
    if (typeof x !== "number") return String(x);
    const c = casas == null ? 2 : casas, p = Math.pow(10, c);
    let v = Math.round(x * p) / p;
    if (v === 0) v = 0;
    let s = String(v);
    if (s.indexOf("e") >= 0) s = v.toFixed(c);
    return s.replace(".", "{,}");
  }
  const vec = (v, c) => "(" + v.map(x => n(x, c)).join(",\\ ") + ")";
  const mat = (M, c) => "\\begin{bmatrix}" + M.map(r => r.map(x => n(x, c)).join(" & ")).join(" \\\\ ") + "\\end{bmatrix}";
  const isMat = v => Array.isArray(v) && v.length > 0 && Array.isArray(v[0]);
  function fmtVal(v, c) {   // valor -> HTML da alternativa
    if (typeof v === "number") return "$" + n(v, c) + "$";
    if (isMat(v)) return "$" + mat(v, c) + "$";
    if (Array.isArray(v)) return "$" + vec(v, c) + "$";
    return String(v);
  }

  // Ferramentas dos geradores de conta
  function tools(rnd) {
    const R = {
      rnd,
      int: (a, b) => a + Math.floor(rnd() * (b - a + 1)),            // inteiro de a até b
      nz: (a, b) => { let x; do { x = R.int(a, b); } while (x === 0); return x; },   // idem, sem o zero
      pick: arr => arr[Math.floor(rnd() * arr.length)],
      sign: () => (rnd() < 0.5 ? -1 : 1),
      vec: (k, a, b) => Array.from({ length: k }, () => R.int(a, b)),
      shuffle: arr => shuffle(arr, rnd),
      n, v: vec, m: mat, fmtVal                                        // formatação em LaTeX
    };
    return R;
  }

  // Alternativa "vizinha" quando o gerador não trouxe erradas suficientes
  function near(v, R) {
    if (typeof v === "number") {
      if (Number.isInteger(v)) return v + R.pick([-3, -2, -1, 1, 2, 3]);
      // números pequenos (0,0006) também ganham vizinhos visíveis: arredonda conforme a ordem de grandeza
      const casas = Math.max(2, 2 - Math.floor(Math.log10(Math.abs(v)))), p = Math.pow(10, casas);
      const d = Math.max(1 / p, Math.abs(v) * R.pick([0.1, 0.2, 0.3]));
      return Math.round((v + R.pick([-1, 1]) * d) * p) / p;
    }
    if (isMat(v)) { const M = v.map(r => r.slice()), i = R.int(0, M.length - 1), j = R.int(0, M[0].length - 1); M[i][j] = near(M[i][j], R); return M; }
    if (Array.isArray(v)) { const w = v.slice(), i = R.int(0, w.length - 1); w[i] = near(w[i], R); return w; }
    return null;
  }

  // geradores de conta: GEN[id] = { t: "título curto", f: (R, p) => ({ q, v, ops: [{ v, why, det }], passos, x, d, casas, h }) }
  //   why = rótulo curto da errada (aparece ao lado dela); det = o erro explicado com os números ("Sua resposta")
  //   passos = a resolução, etapa por etapa, com os números sorteados; x = a ideia por trás da conta
  const GEN = {};

  // Errada "vizinha" (o gerador não trouxe erradas suficientes): mostra onde ela difere da certa
  function nearDet(v, certa) {
    if (typeof v === "number") return "Esse valor fica " + (v > certa ? "acima" : "abaixo") + " da resposta certa e não vem de nenhum erro típico desta conta: " +
      "costuma aparecer quando escapa um detalhe de aritmética no caminho (um sinal, uma soma, um arredondamento). Compare a sua conta com cada linha do passo a passo para achar onde ela muda.";
    if (isMat(v)) {
      for (let i = 0; i < v.length; i++) for (let j = 0; j < v[i].length; j++) {
        if (v[i][j] !== certa[i][j]) return "Quase tudo bate, menos o elemento da linha " + (i + 1) + ", coluna " + (j + 1) + ". Refaça só essa conta no passo a passo.";
      }
    }
    if (Array.isArray(v)) {
      const i = v.findIndex((x, k) => x !== certa[k]);
      if (i >= 0) return "As outras coordenadas estão certas, menos a " + (i + 1) + "ª. Refaça só essa conta no passo a passo.";
    }
    return "Esse resultado não vem de um erro típico. Refaça seguindo o passo a passo.";
  }

  function conta(q, rnd) {
    const G = GEN[q.g];
    if (!G) return null;
    const R = tools(rnd), r = G.f(R, q.p || {}), c = r.casas;
    const fmt = r.fmt || (v => fmtVal(v, c));          // o gerador pode escrever as alternativas do seu jeito
    const hOf = o => o.h || fmt(o.v);
    const right = { h: hOf(r), v: r.v, why: "", det: "", ok: true };
    const seen = new Set([right.h]), wrong = [];      // alternativas com o mesmo texto na tela não se repetem
    (r.ops || []).forEach(o => { const h = hOf(o); if (!seen.has(h)) { seen.add(h); wrong.push({ h, v: o.v, why: o.why || "", det: o.det || "" }); } });
    for (let t = 0; wrong.length < 3 && t < 80; t++) {
      const v = near(r.v, R); if (v == null) break;
      const h = hOf({ v }); if (!seen.has(h)) { seen.add(h); wrong.push({ h, v, why: "", det: nearDet(v, r.v), near: true }); }
    }
    const opts = shuffle([right].concat(wrong.slice(0, 3)), rnd);
    return { k: "conta", g: q.g, t: G.t, q: r.q, opts, c: opts.findIndex(o => o.ok), x: r.x || "",
             passos: Array.isArray(r.passos) && r.passos.length ? r.passos : null, d: r.d, casas: c, src: q };
  }

  // Uma questão pronta para a tela: alternativas embaralhadas (ou números sorteados, nas contas)
  function inst(q, rnd) {
    rnd = rnd || Math.random;
    if (!q) return null;
    if (q.k === "conta") return conta(q, rnd);
    const base = { k: q.k, q: q.pergunta || ASK[q.k] || "", x: q.x || "", src: q,
                   passos: Array.isArray(q.passos) && q.passos.length ? q.passos : null,
                   out: q.saida == null ? null : String(q.saida) };
    if (q.k === "erro") {
      return Object.assign(base, { lines: String(q.codigo || "").split("\n"), c: q.linha - 1, fix: q.correcao || "" });
    }
    const mono = q.k === "saida" || q.k === "lacuna" || !!q.mono;
    const idx = (q.opcoes || []).map((_, i) => i), order = q.fixa ? idx : shuffle(idx, rnd);
    const opts = order.map(i => ({ h: q.opcoes[i], why: (q.porques || [])[i] || "", mono, ok: i === q.correta }));
    return Object.assign(base, { code: q.codigo || null, opts, c: opts.findIndex(o => o.ok) });
  }

  // Sessão de uma aula: até 10 questões, revezando os tipos (nada de 4 contas seguidas)
  function pick(qs, max, rnd) {
    rnd = rnd || Math.random; max = max || PER_SESSION;
    const by = {};
    shuffle(qs || [], rnd).forEach(q => { (by[q.k] = by[q.k] || []).push(q); });
    const kinds = shuffle(Object.keys(by), rnd), out = [];
    for (let r = 0; out.length < max; r++) {
      let any = false;
      for (const k of kinds) if (out.length < max && by[k][r]) { out.push(by[k][r]); any = true; }
      if (!any) break;
    }
    return out;
  }
  // Treino misto: as aulas se revezam (misturar matérias fixa mais) e, de cada aula, vem a questão do tipo
  // menos usado até ali (para não cair, por acaso, 5 "Qual é a saída?" num treino de 10) -> [{id, q}]
  function pickMixed(lessons, max, rnd) {
    rnd = rnd || Math.random; max = max || PER_SESSION;
    const L = shuffle(lessons || [], rnd).map(l => ({ id: l.id, qs: pick(l.qs, max, rnd) })).filter(l => l.qs.length);
    const out = [], usados = {};
    for (let r = 0; out.length < max; r++) {
      let any = false;
      for (const l of L) {
        if (out.length >= max || !l.qs.length) continue;
        let best = 0;
        l.qs.forEach((q, i) => { if ((usados[q.k] || 0) < (usados[l.qs[best].k] || 0)) best = i; });
        const q = l.qs.splice(best, 1)[0];
        usados[q.k] = (usados[q.k] || 0) + 1;
        out.push({ id: l.id, q });
        any = true;
      }
      if (!any) break;
    }
    return out;
  }
  function byKind(items, res) {
    const o = {};
    items.forEach((it, i) => { const k = (it.q || it).k; o[k] = o[k] || [0, 0]; o[k][1]++; if (res[i]) o[k][0]++; });
    return o;
  }

  // ---- resultado por aula, dentro das respostas da aula: a.tr = {b: melhor %, s: "8/10", n: vezes, l: quando} ----
  function readAns() { try { return JSON.parse(localStorage.getItem(ANS_KEY) || "{}") || {}; } catch (e) { return {}; } }
  function stats(id) { const a = readAns()[id]; return (a && a.tr) || null; }
  function record(id, ok, total, now) {
    now = now || Date.now();
    const all = readAns(), a = all[id] || {}, prev = a.tr || null, pct = total ? Math.round(ok / total * 100) : 0;
    a.p = a.p || {}; a.c = a.c || {}; a.q = a.q || {};
    a.tr = { b: Math.max(prev ? prev.b || 0 : 0, pct), s: ok + "/" + total, n: (prev ? prev.n || 0 : 0) + 1, l: now };
    a.t = now;
    all[id] = a;
    try { localStorage.setItem(ANS_KEY, JSON.stringify(all)); } catch (e) {}
    return { prev, cur: a.tr };
  }

  // Rótulos curtos (lista de erros, caderno da aula e revisão ativa)
  const strip = h => String(h == null ? "" : h).replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/\$/g, "").replace(/\s+/g, " ").trim();
  const short = (s, k) => { s = strip(s); return s.length > k ? s.slice(0, k - 1).trimEnd() + "…" : s; };
  // 1ª linha que diz algo (pula linhas em branco e os imports, iguais em todas as questões de NumPy)
  const firstLine = code => {
    const ls = String(code || "").split("\n").map(l => l.trim()).filter(Boolean);
    return ls.find(l => !/^(import|from)\s/.test(l)) || ls[0] || "";
  };
  function labelOf(q) {
    if (!q) return "";
    if (q.tema) return q.tema;
    if (q.k === "conta") return (GEN[q.g] && GEN[q.g].t) || "Conta";
    if (q.k === "saida") return "Saída de " + short(firstLine(q.codigo), 50);
    if (q.k === "erro") return "Erro em " + short(firstLine(q.codigo), 50);
    return short(q.pergunta, 90);
  }
  function answerOf(q) {
    if (!q || q.k === "conta") return "";
    if (q.k === "erro") return "linha " + q.linha + ": " + String(q.correcao || "").trim();
    return short((q.opcoes || [])[q.correta], 120);
  }

  return { KIND, SHORT, ICON, PER_SESSION, GEN, rng, shuffle, tools, n, vec, mat, fmtVal, near, inst, pick, pickMixed, byKind,
           stats, record, strip, labelOf, answerOf };
})();
if (typeof module !== "undefined") module.exports = TR;
"""

TR_UI_JS = r"""
// =================== TREINO: a sessão na tela ===================
// Uma aula: bloco no fim da Aula Visual (trAulaHTML / trAulaInit). Misto por módulo (página Revisões): janela #tr.
const TR_INDEX = __TR_INDEX__;   // {id da aula: nº de questões}
const TR_MODS = __TR_MODS__;     // módulos com treino, para o treino misto: [{k, tr, nome, ids}]
const TR_BANKS = {};             // trilha -> {id: [questões]} (baixado na primeira vez: treino_<trilha>.json)
const TR_COLOR = { ia: "--t-ia", mat: "--t-mat", ing: "--t-ing" };
const TR_OK = ["Isso!", "Certo!", "Mandou bem!", "Exato!"], TR_NO = ["Quase!", "Não foi dessa vez.", "Ainda não."];
let TR_S = null;                 // sessão da janela do treino misto (a do bloco da aula fica no próprio bloco: el.__tr)

function trEsc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
function trTrack(id) { return String(id || "").split("-")[0]; }
function trTitle(id) {
  if (typeof TOPICS_MAP !== "undefined" && TOPICS_MAP[id]) return TOPICS_MAP[id].title;
  if (typeof RV_TOPICS !== "undefined" && RV_TOPICS[id]) return RV_TOPICS[id][1];
  const row = (window.DS_TOPICS || []).find(r => r[0] === id);
  return row ? row[2] : id;
}
async function trLoadBank(track) {
  if (TR_BANKS[track]) return TR_BANKS[track];
  const r = await fetch("treino_" + track + ".json", { cache: "no-cache" });
  if (!r.ok) throw new Error("erro " + r.status);
  return (TR_BANKS[track] = await r.json());
}
// Aulas que você já começou ou concluiu (para o treino misto)
function trStudied() {
  let pr = {};
  try { pr = JSON.parse(localStorage.getItem("roteiro-ia-v1") || "{}") || {}; } catch (e) {}
  return new Set(Object.keys(pr).filter(id => pr[id] && (pr[id].s === "e" || pr[id].s === "r")));
}

// Realce do Python (o mesmo da Aula Visual; aqui também na página Revisões)
const TR_PY_RE = /(#[^\n]*)|("{3}[\s\S]*?"{3}|'{3}[\s\S]*?'{3}|[fFrRbB]?"(?:\\.|[^"\\\n])*"|[fFrRbB]?'(?:\\.|[^'\\\n])*')|\b(\d+(?:\.\d+)?(?:e-?\d+)?)\b|\b(import|from|as|def|return|for|in|if|elif|else|while|class|with|lambda|and|or|not|is|None|True|False|try|except|finally|raise|yield|pass|break|continue|global|assert|async|await)\b|([A-Za-z_]\w*)(?=\()/g;
function trHL(src) {
  const s = String(src == null ? "" : src);
  let out = "", last = 0, m;
  TR_PY_RE.lastIndex = 0;
  while ((m = TR_PY_RE.exec(s))) {
    out += trEsc(s.slice(last, m.index));
    const cls = m[1] ? "c" : m[2] ? "s" : m[3] ? "n" : m[4] ? "k" : "f";
    out += '<span class="tk-' + cls + '">' + trEsc(m[0]) + "</span>";
    last = TR_PY_RE.lastIndex;
  }
  return out + trEsc(s.slice(last));
}
function trMath(el) {
  if (!window.renderMathInElement) return;
  try {
    window.renderMathInElement(el, { delimiters: [{ left: "$$", right: "$$", display: true }, { left: "$", right: "$", display: false }],
      throwOnError: false, ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"] });
  } catch (e) {}
}

// Questão pronta (inst) -> HTML. a = alternativa marcada (null = ainda não respondeu). Também usada na revisão ativa.
function trQHTML(inst, a) {
  const done = a != null, right = done && a === inst.c;
  let h = '<div class="tr-kind">' + TR.KIND[inst.k] + (inst.k === "conta" ? "<small>🎲 números novos a cada vez</small>" : "") + "</div>";
  h += '<div class="tr-q">' + inst.q + "</div>";
  if (inst.k === "erro") {
    h += '<div class="tr-lines">' + inst.lines.map((ln, i) => {
      const cls = done ? (i === inst.c ? " ok" : i === a ? " no" : "") : "";
      return '<button type="button" class="tr-ln' + cls + '" data-o="' + i + '"' + (done || !ln.trim() ? " disabled" : "") + ">" +
             '<span class="tr-n">' + (i + 1) + "</span><code>" + (trHL(ln) || " ") + "</code></button>";
    }).join("") + "</div>";
  } else {
    if (inst.code) {
      let code = trHL(inst.code);
      if (inst.k === "lacuna") {
        const fill = done ? '<span class="tr-gap ok">' + trEsc(inst.opts[inst.c].h) + "</span>" : '<span class="tr-gap">____</span>';
        code = code.replace("____", fill);
      }
      h += '<pre class="tr-code"><code>' + code + "</code></pre>";
    }
    h += '<div class="tr-opts">' + inst.opts.map((o, i) => {
      const cls = done ? (i === inst.c ? " ok" : i === a ? " no" : "") : "";
      const mark = done ? (i === inst.c ? "✓" : i === a ? "✗" : "") : String(i + 1);
      const why = done && o.why && inst.k === "conta" ? '<small class="tr-why">' + o.why + "</small>" : "";
      return '<button type="button" class="tr-opt' + (o.mono ? " mono" : "") + cls + '" data-o="' + i + '"' + (done ? " disabled" : "") + ">" +
             '<span class="tr-r" aria-hidden="true">' + mark + '</span><span class="tr-ot">' +
             (o.mono ? '<code class="tr-mono">' + trEsc(o.h) + "</code>" : o.h) + "</span>" + why + "</button>";   // em <code>, o KaTeX ignora (ex.: "R$" numa saída)
    }).join("") + "</div>";
  }
  if (done) {
    if (inst.m == null) inst.m = Math.floor(Math.random() * 4);
    let head = inst.k === "erro" ? (right ? "Achou! Linha " + (inst.c + 1) + "." : "O erro está na linha " + (inst.c + 1) + ".")
                                 : (right ? TR_OK[inst.m % TR_OK.length] : TR_NO[inst.m % TR_NO.length]);
    if (!right && inst.k === "conta" && inst.opts[inst.c]) head += " A certa é " + inst.opts[inst.c].h + ".";
    h += '<div class="tr-fb ' + (right ? "ok" : "no") + '"><b class="tr-fb-h">' + head + "</b>";
    const marcada = !right && inst.k !== "erro" ? inst.opts[a] : null;
    const sua = marcada ? (inst.k === "conta" ? marcada.det || marcada.why : marcada.why) : "";
    if (inst.passos) {          // explicação detalhada: sua resposta, passo a passo e a ideia
      const sec = (t, body) => '<div class="tr-fb-sec"><b class="tr-fb-t">' + t + "</b>" + body + "</div>";
      if (marcada) h += sec(inst.k === "conta" ? "Sua resposta, " + marcada.h : "Sua resposta",
                            "<div>" + (sua || "Essa não é a certa: compare com o passo a passo para ver onde o caminho muda.") + "</div>");
      h += sec("Passo a passo", '<ol class="tr-steps">' + inst.passos.map(s => "<li>" + s + "</li>").join("") + "</ol>");
      if (inst.x) h += sec("A ideia", "<div>" + inst.x + "</div>");
    } else {
      if (sua && inst.k !== "conta") h += '<div class="tr-fb-why">' + sua + "</div>";
      h += "<div>" + inst.x + "</div>";
    }
    if (inst.k === "erro") h += '<code class="tr-fix">✓ ' + trEsc(String(inst.fix).trim()) + "</code>";
    if ((inst.k === "erro" || inst.k === "lacuna") && inst.out != null && inst.out !== "") {
      h += '<div class="tr-out"><span>Saída do programa certo:</span><pre>' + trEsc(inst.out) + "</pre></div>";
    }
    h += "</div>";
  }
  return h;
}

// ---- a sessão: o mesmo código desenha no bloco do fim da Aula Visual e na janela do treino misto ----
// v = onde a sessão aparece: { root, body, count, bar, inline } (inline = dentro da aula, sem janela por cima)
function trBegin(o, v) {
  const items = o.items.map(it => ({ id: it.id, q: it.q, inst: TR.inst(it.q) })).filter(it => it.inst);
  if (!items.length) { v.body.innerHTML = '<div class="tr-wait">Nenhuma questão disponível.</div>'; if (v.inline) v.root.__tr = null; return null; }
  const S = Object.assign({}, o, { v, items, i: 0, answered: null, res: [] });
  if (v.inline) v.root.__tr = S; else TR_S = S;
  trRender(S);
  return S;
}
// A sessão ainda é a da tela? (a aula pode ter fechado, ou outro treino começado)
const trLive = S => Boolean(S) && (S.v.inline ? S.v.root.__tr === S && S.v.root.isConnected : TR_S === S);
const trPtsTxt = v => { const r = Math.round(v * 10) / 10; return r.toLocaleString("pt-BR") + (r === 1 ? " ponto" : " pontos"); };
// Pontos da aula (topo do estúdio, listing_generator.py): só nas páginas de trilha; null nas outras
const trPtsOf = id => (typeof lessonPointsInfo === "function" ? lessonPointsInfo(id) : null);

function trRender(S) {
  if (!trLive(S)) return;
  if (S.i >= S.items.length) return trResult(S);
  const v = S.v, it = S.items[S.i], ok = S.res.filter(Boolean).length;
  v.count.textContent = (S.i + 1) + " de " + S.items.length + (ok ? " · ✔ " + ok : "");
  v.bar.style.width = (S.i / S.items.length * 100) + "%";
  let h = "";
  if (S.note && S.i === 0) h += '<p class="tr-note">' + trEsc(S.note) + "</p>";
  if (!v.inline) h += '<div class="tr-chip" style="--c:var(' + (TR_COLOR[trTrack(it.id)] || "--t-hub") + ')"><i></i><span>' + trEsc(trTitle(it.id)) + "</span>" +
       (S.mode === "redo" ? "<small>refazendo as que errou</small>" : "") + "</div>";
  else if (S.mode === "redo") h += '<div class="tr-chip"><small>refazendo as que você errou</small></div>';
  h += '<div class="tr-card">' + trQHTML(it.inst, S.answered) + "</div>";
  h += S.answered == null ? '<p class="tr-tip">' + (it.inst.k === "erro" ? "Toque na linha com o erro (ou tecle o número dela)." : "Toque na resposta (ou tecle o número).") + "</p>"
    : '<div class="tr-actions"><button type="button" class="tr-btn pri" data-next>' + (S.i + 1 < S.items.length ? "Próxima →" : "Ver resultado") + "</button></div>";
  v.body.innerHTML = h; trMath(v.body);
  if (!v.inline) v.body.scrollTop = 0;
  v.body.querySelectorAll("[data-o]").forEach(b => { b.onclick = () => trAnswer(S, +b.dataset.o); });
  const nx = v.body.querySelector("[data-next]");
  if (nx) nx.onclick = () => trNext(S);
  if (v.inline && S.i === 0 && S.answered == null) trAulaPts(v.root);
}
// A alternativa i existe? (no "Ache o erro", linha em branco não conta)
function trCanAnswer(inst, i) { return inst.k === "erro" ? !!String(inst.lines[i] || "").trim() : !!inst.opts[i]; }
function trAnswer(S, i) {
  if (!trLive(S) || S.answered != null || S.i >= S.items.length) return;
  const inst = S.items[S.i].inst;
  if (!trCanAnswer(inst, i)) return;
  S.answered = i; S.res[S.i] = i === inst.c;
  trRender(S);
  const nx = S.v.body.querySelector("[data-next]");
  if (nx) { try { nx.focus({ preventScroll: true }); } catch (e) {} }   // Enter já vai para a próxima
  // Na aula, a explicação aparece embaixo das alternativas: a tela acompanha, sem pular. Se a explicação e o
  // "Próxima" cabem juntos na tela, mostra os dois; se não, a explicação a partir do começo
  const fb = S.v.inline && S.v.body.querySelector(".tr-fb"), act = fb && S.v.body.querySelector(".tr-actions");
  if (fb && act) {
    const sc = typeof getGuideScrollContainer === "function" ? getGuideScrollContainer() : null;
    const head = S.v.root.closest("#pt-guide-box") && S.v.root.closest("#pt-guide-box").querySelector(".guide-shell-head");
    const box = sc ? sc.getBoundingClientRect() : { top: 0, bottom: window.innerHeight || 800 };
    const cabe = act.getBoundingClientRect().bottom - fb.getBoundingClientRect().top <= box.bottom - box.top - (head ? head.offsetHeight : 0) - 16;
    try { (cabe ? act : fb).scrollIntoView({ block: cabe ? "nearest" : "start", behavior: "smooth" }); } catch (e) {}
  }
}
function trNext(S) {
  if (!trLive(S)) return;
  S.i++; S.answered = null; trRender(S);
  if (S.v.inline) trTopInView(S.v.root);
}
// Se o começo do bloco do treino ficou para cima da tela (explicação longa), a próxima questão volta para o topo dele
function trTopInView(el) {
  const sc = typeof getGuideScrollContainer === "function" ? getGuideScrollContainer() : null;
  const head = el.closest("#pt-guide-box") && el.closest("#pt-guide-box").querySelector(".guide-shell-head");   // fica fixo no topo
  const top = (sc ? Math.max(0, sc.getBoundingClientRect().top) : 0) + (head ? head.getBoundingClientRect().height : 0);
  if (el.getBoundingClientRect().top < top) { try { el.scrollIntoView({ behavior: "smooth", block: "start" }); } catch (e) {} }
}

// O que o treino fez pelos pontos da aula (só no treino completo de uma aula, e só nas páginas com os pontos)
function trPtsResultHTML(S) {
  if (S.mode === "redo" && S.from === "one") {
    const x = trPtsOf(S.ids[0]);
    return x && x.tr && !x.trOk ? '<p class="tr-sub">Refazer as erradas fixa o conteúdo, mas quem vale pontos é o treino completo.</p>' : "";
  }
  const a = S.ptsAntes, d = S.ptsDepois;
  if (S.mode !== "one" || !a || !d || !a.tr) return "";
  const pts = trPtsTxt(d.trPts), n = S.items.length;
  if (!a.trOk && d.trOk) return '<p class="tr-pts ok">🏆 Treino aprovado: <b>+' + pts + "</b> nesta aula, na sua Jornada.</p>";
  if (a.trOk) return '<p class="tr-pts ok">✓ O treino desta aula já estava aprovado: a parte dele (' + pts + ") continua na Jornada.</p>";
  return '<p class="tr-pts">Com pelo menos ' + d.min + "% de acertos (" + Math.ceil(d.min / 100 * n) + " de " + n + "), o treino soma <b>+" + pts +
         "</b> nesta aula. Bora de novo?</p>";
}

function trResult(S) {
  const v = S.v, body = v.body;
  const ok = S.res.filter(Boolean).length, n = S.items.length, pct = n ? Math.round(ok / n * 100) : 0;
  v.count.textContent = "Resultado";
  v.bar.style.width = "100%";
  // Só o treino completo de uma aula grava o resultado dela: refazer as erradas ou o misto (1 ou 2 questões por aula)
  // não são comparáveis com o treino de 10 questões e mudariam o "seu melhor" à toa
  if (!S.saved && S.mode === "one") {
    S.saved = true; S.prev = {};
    S.ptsAntes = trPtsOf(S.ids[0]);
    S.ids.forEach(id => {
      const idx = S.items.map((it, i) => (it.id === id ? i : -1)).filter(i => i >= 0);
      if (idx.length) S.prev[id] = TR.record(id, idx.filter(i => S.res[i]).length, idx.length).prev;
    });
    S.ptsDepois = trPtsOf(S.ids[0]);
    if (typeof scheduleAwsRealtimeSync === "function") { try { scheduleAwsRealtimeSync(); } catch (e) {} }
    try { window.dispatchEvent(new CustomEvent("tr:change")); } catch (e) {}
  }
  const miss = S.items.filter((_, i) => !S.res[i]);
  const msg = pct === 100 ? "Gabaritou! 🏆" : pct >= 80 ? "Mandou bem!" : pct >= 60 ? "Bom treino! Vale rever os erros abaixo." : "Esse custou, e tudo bem: é errando aqui que você acerta depois.";
  let h = '<div class="tr-end"><div class="tr-score">' + ok + "/" + n + '</div><p class="tr-msg">' + msg + "</p>";
  if (S.mode === "one" && S.prev && S.prev[S.ids[0]]) h += '<p class="tr-sub">Antes, seu melhor nesta aula era ' + S.prev[S.ids[0]].b + "%.</p>";
  h += trPtsResultHTML(S);
  const bk = TR.byKind(S.items, S.res);
  h += '<div class="tr-chips">' + Object.keys(bk).map(k => '<span class="tr-chip2">' + TR.ICON[k] + " " + TR.SHORT[k] + " " + bk[k][0] + "/" + bk[k][1] + "</span>").join("") + "</div>";
  if (S.mode === "mix") {
    h += '<div class="tr-rows">' + S.ids.filter(id => S.items.some(it => it.id === id)).map(id => {
      const idx = S.items.map((it, i) => (it.id === id ? i : -1)).filter(i => i >= 0), a = idx.filter(i => S.res[i]).length;
      return '<div class="tr-row"><span>' + trEsc(trTitle(id)) + "</span><b>" + a + "/" + idx.length + "</b></div>";
    }).join("") + "</div>";
  }
  if (miss.length) {
    h += '<div class="tr-miss"><b>Para rever (' + miss.length + "):</b><ul>" + miss.map(it => "<li>" + trEsc(TR.labelOf(it.q)) +
         (S.mode === "mix" ? ' <small>· ' + trEsc(trTitle(it.id)) + "</small>" : "") + "</li>").join("") + "</ul></div>";
  }
  h += '<div class="tr-actions wrap">';
  if (miss.length) h += '<button type="button" class="tr-btn pri" data-redo>Refazer só ' + (miss.length === 1 ? "a que errei" : "as " + miss.length + " que errei") + "</button>";
  h += '<button type="button" class="tr-btn' + (miss.length ? "" : " pri") + '" data-again>Treinar de novo</button>';
  const id1 = S.ids.length === 1 ? S.ids[0] : null, ag = id1 && typeof RV !== "undefined" ? RV.byId()[id1] : null;
  if (id1 && typeof RV !== "undefined" && pct < 80 && !ag) h += '<button type="button" class="tr-btn" data-rev>↻ Pôr na revisão</button>';
  if (!v.inline) h += '<button type="button" class="tr-btn" data-close>Fechar</button>';
  h += "</div>";
  if (id1 && ag) h += '<p class="tr-sub">↻ Esta aula já está na sua agenda de revisões: ' + trEsc(RV.when(ag.due)) + ".</p>";
  h += "</div>";
  body.innerHTML = h; trMath(body);
  if (!v.inline) body.scrollTop = 0;
  const on = (sel, fn) => { const b = body.querySelector(sel); if (b) b.onclick = fn; };
  const base = S.from || S.mode;   // de onde veio (uma aula ou misto), também ao refazer as erradas
  on("[data-redo]", () => { trBegin({ mode: "redo", from: base, key: S.key, ids: S.ids, items: miss.map(it => ({ id: it.id, q: it.q })) }, v); if (v.inline) trTopInView(v.root); });
  on("[data-again]", () => { if (base === "mix") trOpenMixed(S.key); else { trAulaStart(v.root); trTopInView(v.root); } });
  on("[data-rev]", () => {
    RV.schedule(id1, RV.addDays(RV.today(), 1));
    if (typeof rvToast === "function") rvToast("Revisão marcada para amanhã.");
    if (typeof rvNavBadge === "function") rvNavBadge();
    if (typeof updateModalReviewBtn === "function") { try { updateModalReviewBtn(); } catch (e) {} }
    const b = body.querySelector("[data-rev]"); if (b) { b.disabled = true; b.textContent = "✓ Na revisão de amanhã"; }
  });
  on("[data-close]", () => trClose(false));
  if (v.inline) { trAulaPts(v.root); trTopInView(v.root); }
}

// ---- Treino da aula: um bloco no fim da Aula Visual, logo depois do quiz de saída ----
// O lugar já vem no HTML da aula (trAulaHTML, em renderPtGuideV2Body) e lv2Init chama trAulaInit:
// na primeira vez a 1ª questão já aparece; depois de treinar, um resumo com o seu melhor e "Treinar de novo".
function trAulaHTML(id) {
  const n = TR_INDEX[id];
  if (!n) return "";
  const k = Math.min(n, TR.PER_SESSION);
  return '<section class="tr-aula" data-tr="' + id + '" style="--tc:var(' + (TR_COLOR[trTrack(id)] || "--t-hub") + ')" aria-label="Treino da aula">' +
    '<header class="tr-a-head"><div><div class="tr-a-kick">🏋️ Treino da aula</div><div class="tr-a-sub">' + k +
    ' questões de marcar, uma por vez, com a explicação na hora.</div></div><span class="tr-a-count" aria-live="polite"></span></header>' +
    '<div class="tr-prog"><i></i></div><div class="tr-a-pts" hidden></div><div class="tr-a-body"><div class="tr-wait">Preparando as questões…</div></div></section>';
}
const trAulaView = el => ({ root: el, inline: true, body: el.querySelector(".tr-a-body"), count: el.querySelector(".tr-a-count"), bar: el.querySelector(".tr-prog i") });

// Quanto o treino vale nesta aula (a mesma conta dos pontos do topo e da Jornada)
function trAulaPts(el) {
  const box = el.querySelector(".tr-a-pts");
  if (!box) return;
  const x = trPtsOf(el.dataset.tr);
  let h = "";
  if (x && x.group === "opt") h = "🧠 Aula opcional: o treino não entra na meta, mas fixa o conteúdo.";
  else if (x && x.tr && x.trOk) h = "✓ Treino aprovado: a parte dele nos pontos desta aula (" + trPtsTxt(x.trPts) + ") já está na Jornada.";
  else if (x && x.tr) h = "⭐ Acerte pelo menos " + x.min + "% e o treino soma <b>+" + trPtsTxt(x.trPts) + "</b> nesta aula.";
  const S = el.__tr, resultado = Boolean(S && S.items && S.i >= S.items.length);   // o resultado já diz o que o treino fez pelos pontos
  box.innerHTML = h; box.hidden = !h || resultado;
  box.classList.toggle("ok", Boolean(x && x.trOk));
}

async function trAulaStart(el) {
  const id = el.dataset.tr, v = trAulaView(el);
  el.__tr = "carregando";
  v.count.textContent = ""; v.bar.style.width = "0%";
  v.body.innerHTML = '<div class="tr-wait">Preparando as questões…</div>';
  let bank;
  try { bank = await trLoadBank(trTrack(id)); }
  catch (e) {
    if (el.__tr !== "carregando") return;
    el.__tr = null;
    v.body.innerHTML = '<div class="tr-wait">Não consegui carregar as questões (' + trEsc(e.message) + ').<br><button type="button" class="tr-btn" data-retry>Tentar de novo</button></div>';
    const b = v.body.querySelector("[data-retry]"); if (b) b.onclick = () => trAulaStart(el);
    return;
  }
  if (el.__tr !== "carregando" || !el.isConnected) return;   // a aula fechou (ou o treino recomeçou) enquanto as questões chegavam
  const qs = bank[id] || [];
  if (!qs.length) { el.__tr = null; v.body.innerHTML = '<div class="tr-wait">Esta aula ainda não tem treino.</div>'; return; }
  trBegin({ mode: "one", ids: [id], items: TR.pick(qs).map(q => ({ id, q })) }, v);
}

function trAulaSummary(el) {
  const id = el.dataset.tr, v = trAulaView(el), st = TR.stats(id), x = trPtsOf(id);
  if (!st) return trAulaStart(el);
  el.__tr = null;
  v.count.textContent = ""; v.bar.style.width = "0%";
  const tentar = Boolean(x && x.tr && !x.trOk);
  v.body.innerHTML = '<div class="tr-a-sum"><div class="tr-a-best"><b>' + st.b + "%</b><span>seu melhor</span></div>" +
    '<div class="tr-a-info"><span>Última vez: ' + trEsc(st.s) + " · treinou " + st.n + (st.n === 1 ? " vez" : " vezes") + "</span>" +
    "<span>Cada treino sorteia as questões de novo, e as contas vêm com números novos.</span></div>" +
    '<button type="button" class="tr-btn pri" data-start>' + (tentar ? "Tentar de novo" : "Treinar de novo") + "</button></div>";
  v.body.querySelector("[data-start]").onclick = () => trAulaStart(el);
}

function trAulaInit(root) {
  const el = root && root.querySelector(".tr-aula[data-tr]");
  if (!el || el.__trInit) return;
  el.__trInit = true;
  const go = root.querySelector("[data-tr-go]");   // o chip "🏋️ treino" do topo da aula leva até aqui
  if (go) go.onclick = () => { try { el.scrollIntoView({ behavior: "smooth", block: "start" }); } catch (e) {} };
  trAulaPts(el);
  if (TR.stats(el.dataset.tr)) trAulaSummary(el); else trAulaStart(el);
}

// "🏋️ Treinar" na lista de aulas: abre a aula e desce direto até o treino, quando as questões já estão na tela
// (rolar antes faz o bloco sair do lugar quando ele cresce; por isso confere de novo logo depois)
function trGoLesson(id) {
  if (typeof openStudyModal !== "function") return;
  openStudyModal(id, false, 1);
  if (typeof lessonTab === "function") {   // página da aula: o treino tem aba própria
    lessonTab("treino", { noScroll: true });
    setTimeout(() => { const t = document.querySelector("#note-modal .lp-tabs"); if (t) t.scrollIntoView({ block: "start", behavior: "smooth" }); }, 60);
    return;
  }
  const ir = () => { const el = document.querySelector('.tr-aula[data-tr="' + id + '"]'); if (el) { try { el.scrollIntoView({ block: "start" }); } catch (e) {} } return el; };
  let n = 0;
  const tenta = () => {
    const el = document.querySelector('.tr-aula[data-tr="' + id + '"]');
    if (el && (el.__tr !== "carregando" || n >= 30)) { ir(); setTimeout(ir, 300); return; }
    if (++n <= 30) setTimeout(tenta, 100);
  };
  setTimeout(tenta, 50);
}

// Treino gravado (aqui ou vindo de outro aparelho): a linha dos pontos acompanha, e o resumo se refaz se não há sessão na tela
window.addEventListener("tr:change", () => {
  document.querySelectorAll(".tr-aula[data-tr]").forEach(el => {
    if (!el.__trInit) return;
    try { trAulaPts(el); if (!el.__tr && TR.stats(el.dataset.tr)) trAulaSummary(el); } catch (e) {}
  });
});

// ---- a janela do treino misto (página Revisões; criada na primeira vez) ----
function trBox() {
  let el = document.getElementById("tr");
  if (el) return el;
  el = document.createElement("div");
  el.className = "tr"; el.id = "tr"; el.hidden = true;
  el.setAttribute("role", "dialog"); el.setAttribute("aria-modal", "true"); el.setAttribute("aria-labelledby", "tr-title");
  el.innerHTML = '<div class="tr-box"><div class="tr-top"><button type="button" class="tr-x" aria-label="Sair do treino" title="Sair (Esc)">✕</button>' +
    '<b id="tr-title">🏋️ Treino</b><span id="tr-count"></span></div><div class="tr-prog"><i id="tr-bar"></i></div><div class="tr-body" id="tr-body"></div></div>';
  el.querySelector(".tr-x").onclick = () => trClose(true);
  document.body.appendChild(el);
  return el;
}
const trBoxView = () => ({ root: trBox(), inline: false, body: document.getElementById("tr-body"), count: document.getElementById("tr-count"), bar: document.getElementById("tr-bar") });
function trShow(track, title) {
  const el = trBox();
  el.style.setProperty("--tc", "var(" + (TR_COLOR[track] || "--t-hub") + ")");
  el.hidden = false; document.body.classList.add("tr-on");
  document.getElementById("tr-title").textContent = title;
  document.getElementById("tr-count").textContent = "";
  document.getElementById("tr-bar").style.width = "0%";
  document.getElementById("tr-body").innerHTML = '<div class="tr-wait">Preparando as questões…</div>';
}
function trClose(ask) {
  const S = TR_S;
  if (ask && S && S.i > 0 && S.i < S.items.length && !confirm("Sair do treino? As questões que você já respondeu não serão contadas.")) return;
  const el = document.getElementById("tr");
  if (el) el.hidden = true;
  document.body.classList.remove("tr-on");
  TR_S = null;
}
// Treino misto de um módulo: questões das aulas que você já começou ou concluiu
async function trOpenMixed(key) {
  const m = TR_MODS.find(x => x.k === key);
  if (!m) return;
  TR_S = null;
  trShow(m.tr, "🔀 Treino misto");
  let bank;
  try { bank = await trLoadBank(m.tr); }
  catch (e) { document.getElementById("tr-body").innerHTML = '<div class="tr-wait">Não consegui carregar as questões (' + trEsc(e.message) + ").</div>"; return; }
  if (document.getElementById("tr").hidden) return;   // fechou enquanto as questões chegavam
  const st = trStudied();
  let ids = m.ids.filter(id => st.has(id) && bank[id]), note = "";
  if (!ids.length) { ids = m.ids.filter(id => bank[id]); note = "Você ainda não estudou aulas deste módulo, então o treino usa todas."; }
  trBegin({ mode: "mix", key, ids, note, items: TR.pickMixed(ids.map(id => ({ id, qs: bank[id] }))) }, trBoxView());
}

// Teclado: 1 a 9 respondem e Enter vai para a próxima.
// Janela do treino misto: na fase de captura, para o Esc do treino não fechar também o que está por baixo.
// Treino da aula: vale para o bloco que está na tela, fora dos campos de texto (as anotações continuam livres).
window.addEventListener("keydown", e => {
  const box = document.getElementById("tr");
  if (box && !box.hidden) {
    if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); trClose(true); return; }
    const S = TR_S;
    if (!S || S.i >= S.items.length || (e.target.closest && e.target.closest("input,textarea"))) return;
    if (S.answered == null && /^[1-9]$/.test(e.key)) { e.preventDefault(); e.stopPropagation(); trAnswer(S, +e.key - 1); }
    else if (S.answered != null && (e.key === "Enter" || e.key === " ")) {
      e.stopPropagation();
      if (!(e.target.closest && e.target.closest("button"))) { e.preventDefault(); trNext(S); }   // num botão, o próprio clique resolve
    }
    return;
  }
  const t = e.target;
  if (e.ctrlKey || e.metaKey || e.altKey || !t || t.isContentEditable || (t.closest && t.closest("input,textarea,select,[contenteditable]"))) return;
  const el = Array.from(document.querySelectorAll(".tr-aula")).find(x => {
    if (!x.__tr || !x.__tr.items) return false;
    const r = x.getBoundingClientRect();
    return r.height > 0 && r.bottom > 60 && r.top < (window.innerHeight || 800) - 60;
  });
  const S = el && el.__tr;
  if (!S || S.i >= S.items.length) return;
  if (S.answered == null && /^[1-9]$/.test(e.key)) { e.preventDefault(); trAnswer(S, +e.key - 1); }
  else if (S.answered != null && e.key === "Enter" && !(t.closest && t.closest("button,a"))) { e.preventDefault(); trNext(S); }
}, true);
"""

TR_CSS = r"""
/* ===== Treino (questões de marcar) ===== */
/* .tr = a janela do treino misto; .tr-aula = o treino no fim da Aula Visual; .tr-in = uma questão dentro de outra tela (revisão ativa) */
.tr,.tr-in,.tr-aula{--tc:var(--t-hub);--code-bg:#0b1218;--code-line:rgba(148,178,190,.14);--code-tx:#d6dee1;
  --code-c:#6f8590;--code-s:#9fdcae;--code-n:#f2b872;--code-k:#c8a8ff;--code-f:#7fc8f8}
:root[data-theme="light"] :is(.tr,.tr-in,.tr-aula){--code-bg:#f6f8fa;--code-line:#e1e7eb;--code-tx:#1f2b31;--code-c:#6e7f88;--code-s:#116329;--code-n:#a04f00;--code-k:#7c3aed;--code-f:#0550ae}
.tr{position:fixed;inset:0;z-index:99995;display:flex;align-items:center;justify-content:center;padding:18px;
  background:color-mix(in srgb,var(--bg) 84%,transparent);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.tr[hidden]{display:none}
body.tr-on{overflow:hidden}
.tr-box{width:min(680px,100%);max-height:100%;display:flex;flex-direction:column;border:1px solid var(--bd);border-radius:22px;
  background:var(--card);color:var(--tx);box-shadow:0 40px 100px rgba(0,0,0,.5);overflow:hidden;font-size:15px;line-height:1.55}
.tr-top{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px}
.tr-top b{font-size:.95rem}
.tr-x{width:36px;height:36px;border-radius:50%;border:1px solid var(--bd);background:transparent;color:var(--tx);cursor:pointer;font:inherit}
.tr-top span{min-width:36px;text-align:right;color:var(--mu);font-size:.82rem;font-variant-numeric:tabular-nums;white-space:nowrap}
.tr-prog{height:4px;background:var(--bd)}
.tr-prog i{display:block;height:100%;width:0;background:var(--tc);box-shadow:0 0 10px var(--tc);transition:width .25s}
.tr-body{padding:16px 20px 22px;overflow:auto}
.tr-wait{padding:40px 10px;text-align:center;color:var(--mu);line-height:1.6}
.tr-note{margin:0 0 10px;padding:8px 12px;border-radius:10px;background:color-mix(in srgb,var(--tc) 10%,transparent);font-size:.84rem;color:var(--mu)}
.tr-chip{display:flex;align-items:center;gap:8px;margin-bottom:10px;font-size:.8rem;color:var(--mu)}
.tr-chip i{flex:none;width:8px;height:8px;border-radius:50%;background:var(--c)}
.tr-chip span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tr-chip small{margin-left:auto;flex:none;font-size:.72rem}
.tr-card{padding:16px;border-radius:18px;border:1px solid color-mix(in srgb,var(--tc) 28%,var(--bd));
  background:linear-gradient(180deg,color-mix(in srgb,var(--tc) 7%,var(--card)),var(--card))}
.tr-kind{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;font-size:.74rem;font-weight:800;letter-spacing:.04em;color:var(--tc)}
.tr-kind small{font-weight:600;letter-spacing:0;color:var(--mu)}
.tr-q{margin-top:8px;font-size:1.02rem;font-weight:650;line-height:1.5}
.tr-q code,.tr-fb code:not(.tr-fix),.tr-opt:not(.mono) code{background:rgba(74,92,106,.25);padding:1px 5px;border-radius:4px;font-size:.88em}
.tr-code{margin:12px 0 0;padding:12px 14px;background:var(--code-bg);color:var(--code-tx);border:1px solid var(--code-line);border-radius:10px;
  font:13.5px/1.6 ui-monospace,"JetBrains Mono","Cascadia Code",SFMono-Regular,Consolas,monospace;overflow-x:auto;tab-size:4}
.tr-code code{background:none;padding:0;white-space:pre;font:inherit;color:inherit}
:is(.tr,.tr-in,.tr-aula) .tk-c{color:var(--code-c);font-style:italic}:is(.tr,.tr-in,.tr-aula) .tk-s{color:var(--code-s)}:is(.tr,.tr-in,.tr-aula) .tk-n{color:var(--code-n)}
:is(.tr,.tr-in,.tr-aula) .tk-k{color:var(--code-k);font-weight:500}:is(.tr,.tr-in,.tr-aula) .tk-f{color:var(--code-f)}
.tr-gap{display:inline-block;min-width:4.5ch;padding:0 4px;border-bottom:2px dashed var(--tc);color:var(--tc);text-align:center}
.tr-gap.ok{border-bottom-style:solid;border-color:#2fa36b;color:#2fa36b;font-weight:700}
.tr-opts{display:flex;flex-direction:column;gap:8px;margin-top:14px}
.tr-opt{display:flex;align-items:center;gap:10px;width:100%;padding:10px 12px;border-radius:12px;border:1px solid var(--bd);background:var(--bg);
  color:var(--tx);font:inherit;font-size:.93rem;text-align:left;cursor:pointer;line-height:1.45}
.tr-opt.mono .tr-ot{font:13.5px/1.5 ui-monospace,"JetBrains Mono",Consolas,monospace;white-space:pre-wrap}
.tr-opt .tr-mono{background:none!important;border:0!important;padding:0!important;border-radius:0!important;font:inherit!important;color:inherit;white-space:pre-wrap}
.tr-opt:hover:not([disabled]){border-color:var(--tc)}
.tr-opt[disabled]{cursor:default}
.tr-r{flex:none;width:22px;height:22px;border-radius:50%;border:2px solid var(--bd);display:grid;place-items:center;font:700 .7rem/1 Inter,system-ui;color:var(--mu)}
.tr-ot{min-width:0;overflow-wrap:anywhere}
.tr-why{margin-left:auto;padding-left:8px;font-size:.74rem;color:var(--mu);text-align:right}
.tr-opt.ok{border-color:#2fa36b;background:color-mix(in srgb,#2fa36b 14%,var(--bg))}
.tr-opt.ok .tr-r{border-color:#2fa36b;background:#2fa36b;color:#06221a}
.tr-opt.no{border-color:#ef6b5b;background:color-mix(in srgb,#ef6b5b 12%,var(--bg))}
.tr-opt.no .tr-r{border-color:#ef6b5b;background:#ef6b5b;color:#2a0808}
.tr-lines{margin-top:12px;border:1px solid var(--code-line);border-radius:10px;overflow:hidden;background:var(--code-bg)}
.tr-ln{display:flex;align-items:baseline;gap:10px;width:100%;padding:6px 12px;border:0;border-top:1px solid var(--code-line);background:transparent;
  color:var(--code-tx);font:13.5px/1.55 ui-monospace,"JetBrains Mono",Consolas,monospace;text-align:left;cursor:pointer}
.tr-ln:first-child{border-top:0}
.tr-ln code{background:none;padding:0;white-space:pre;font:inherit;color:inherit;overflow-x:auto}
.tr-ln:hover:not([disabled]){background:color-mix(in srgb,var(--tc) 12%,transparent)}
.tr-ln[disabled]{cursor:default}
.tr-n{flex:none;width:18px;text-align:right;color:var(--code-c);font-size:.78rem}
.tr-ln.ok{background:color-mix(in srgb,#2fa36b 18%,transparent);box-shadow:inset 3px 0 0 #2fa36b}
.tr-ln.no{background:color-mix(in srgb,#ef6b5b 16%,transparent);box-shadow:inset 3px 0 0 #ef6b5b}
.tr-fb{margin-top:14px;padding:11px 13px;border-radius:12px;border:1px solid var(--bd);background:var(--bg);font-size:.9rem;line-height:1.6}
.tr-fb.ok{border-color:color-mix(in srgb,#2fa36b 50%,var(--bd))}.tr-fb.no{border-color:color-mix(in srgb,#ef6b5b 50%,var(--bd))}
.tr-fb-h{display:block;margin-bottom:3px}.tr-fb.ok .tr-fb-h{color:#2fa36b}.tr-fb.no .tr-fb-h{color:#ef6b5b}
.tr-fb-why{margin-bottom:6px;color:var(--mu)}
.tr-fb ol,.tr-fb ul{margin:.3em 0 0;padding-left:1.3em}
/* explicação detalhada: "Sua resposta", "Passo a passo" e "A ideia" */
.tr-fb-sec{margin-top:10px;padding-top:9px;border-top:1px dashed var(--bd)}
.tr-fb-t{display:block;margin-bottom:4px;font-size:.7rem;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:var(--mu)}
.tr-fb .tr-steps{margin:.15em 0 0;padding-left:1.45em}
.tr-steps li{margin:.3em 0;padding-left:.15em}
.tr-steps li::marker{color:var(--mu);font-weight:700}
.tr-fix{display:block;margin-top:8px;padding:6px 10px;border-radius:8px;background:color-mix(in srgb,#2fa36b 12%,transparent);color:#2fa36b;
  font:13px/1.5 ui-monospace,Consolas,monospace;white-space:pre-wrap}
.tr-out{margin-top:8px;font-size:.8rem;color:var(--mu)}
.tr-out pre{margin:4px 0 0;padding:6px 10px;border-radius:8px;background:var(--code-bg);color:var(--code-tx);font:12.5px/1.5 ui-monospace,Consolas,monospace;white-space:pre-wrap}
.tr-tip{margin:12px 0 0;text-align:center;font-size:.8rem;color:var(--mu)}
.tr-actions{display:flex;justify-content:center;gap:8px;margin-top:16px}
.tr-actions.wrap{flex-wrap:wrap}
.tr-btn{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:9px 18px;border-radius:99px;border:1px solid var(--bd);
  background:transparent;color:var(--tx);font:inherit;font-weight:700;cursor:pointer}
.tr-btn.pri{background:var(--tc);border-color:var(--tc);color:#04121a}
.tr-btn[disabled]{opacity:.7;cursor:default}
.tr-end{text-align:center}
.tr-score{font-size:2.6rem;font-weight:800;letter-spacing:-.03em;line-height:1.1;margin-top:6px}
.tr-msg{margin:6px 0 0;font-weight:650}
.tr-sub{margin:6px 0 0;font-size:.84rem;color:var(--mu)}
.tr-chips{display:flex;justify-content:center;flex-wrap:wrap;gap:6px;margin:12px 0 4px}
.tr-chip2{font-size:.74rem;font-weight:700;padding:3px 10px;border-radius:99px;border:1px solid var(--bd);color:var(--mu)}
.tr-rows{margin:10px 0 0;text-align:left;font-size:.86rem}
.tr-row{display:flex;justify-content:space-between;gap:10px;padding:6px 0;border-top:1px solid var(--bd)}
.tr-miss{margin-top:12px;padding-top:10px;border-top:1px solid var(--bd);text-align:left;font-size:.86rem}
.tr-miss ul{margin:4px 0 0;padding-left:1.2em;color:var(--mu)}
.tr-miss small{color:var(--mu)}
/* Treino da aula: bloco no fim da Aula Visual, logo depois do quiz de saída (uma questão por vez) */
.tr-aula{border:1px solid color-mix(in srgb,var(--tc) 38%,var(--bd));border-radius:14px;padding:13px 15px 16px;color:var(--tx);
  background:linear-gradient(180deg,color-mix(in srgb,var(--tc) 7%,var(--card)),var(--card) 140px);font-size:15px;line-height:1.55;scroll-margin-top:64px}   /* abaixo do cabeçalho fixo da Aula Visual (.guide-shell-head) */
.tr-a-head{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.tr-a-kick{font-size:.72rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--tc)}
.tr-a-sub{margin-top:2px;font-size:.82rem;color:var(--mu)}
.tr-a-count{flex:none;padding-top:1px;color:var(--mu);font-size:.8rem;font-variant-numeric:tabular-nums;white-space:nowrap}
.tr-aula .tr-prog{margin:10px 0;border-radius:99px;overflow:hidden}
.tr-a-pts{margin:0 0 12px;padding:7px 11px;border-radius:10px;font-size:.84rem;line-height:1.45;background:color-mix(in srgb,var(--tc) 10%,transparent)}
.tr-a-pts.ok{background:color-mix(in srgb,#2fa36b 13%,transparent)}
.tr-a-pts[hidden]{display:none}
.tr-aula .tr-fb{scroll-margin-top:64px}.tr-aula .tr-actions{scroll-margin-bottom:14px}
.tr-aula .tr-wait{padding:22px 10px}
.tr-aula .tr-wait .tr-btn{margin-top:10px}
.tr-aula .tr-chip small{margin-left:0}
.tr-a-sum{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.tr-a-best{display:flex;flex-direction:column;align-items:center;min-width:66px}
.tr-a-best b{font-size:1.7rem;font-weight:800;line-height:1.1;letter-spacing:-.02em;color:var(--tc)}
.tr-a-best span{font-size:.72rem;color:var(--mu)}
.tr-a-info{flex:1;min-width:190px;display:flex;flex-direction:column;gap:3px;font-size:.86rem}
.tr-a-info span+span{font-size:.78rem;color:var(--mu)}
.tr-pts{margin:10px auto 0;max-width:470px;padding:8px 12px;border-radius:10px;font-size:.86rem;line-height:1.5;background:color-mix(in srgb,var(--tc) 10%,transparent)}
.tr-pts.ok{background:color-mix(in srgb,#2fa36b 14%,transparent)}
/* Dentro da Aula Visual o estúdio (#note-modal .lv2) estiliza todo p, code e pre: aqui o treino volta ao estilo dele */
#note-modal .tr-aula .tr-tip{margin:12px 0 0}
#note-modal .tr-aula .tr-note{margin:0 0 10px}
#note-modal .tr-aula :is(.tr-msg,.tr-sub){margin:6px 0 0}
#note-modal .tr-aula .tr-pts{margin:10px auto 0}
#note-modal .tr-aula .tr-ln code{background:none;border:0;padding:0;border-radius:0;font-size:inherit}
#note-modal .tr-aula .tr-code{margin:12px 0 0;padding:12px 14px;border-radius:10px;font-size:13.5px}
#note-modal .tr-aula code.tr-fix{border:0;padding:6px 10px;border-radius:8px;font-size:13px;background:color-mix(in srgb,#2fa36b 12%,transparent)}
#note-modal .tr-aula .tr-out pre{margin:4px 0 0;padding:6px 10px;border:0;border-radius:8px;font-size:12.5px}
#note-modal .tr-aula .tr-fb .tr-steps{margin:.15em 0 0;padding-left:1.45em}
#note-modal .tr-aula .tr-steps li{margin:.3em 0;padding-left:.15em}
/* o chip "🏋️ treino" do topo da aula desce até o bloco */
.lv2-chip-go{font-family:inherit;line-height:inherit;cursor:pointer;border-color:color-mix(in srgb,var(--t-hub) 45%,var(--bd))}
.lv2-chip-go:hover{color:var(--tx)}
@media (max-width:600px){.tr{padding:0}.tr-box{height:100%;max-height:none;border-radius:0;border:0}.tr-body{padding:12px 12px 20px}
  .tr-card{padding:13px}.tr-q{font-size:.97rem}.tr-aula{padding:12px 11px 14px}.tr-a-sum .tr-btn{width:100%;justify-content:center}}
"""
