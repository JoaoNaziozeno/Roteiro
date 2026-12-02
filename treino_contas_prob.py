# -*- coding: utf-8 -*-
"""
Geradores de conta do Treino: Matemática, Módulo 4 do site (Probabilidade, Estatística & Teoria da Informação).

Mesmo formato de treino_contas.py (que define as ferramentas TR.H usadas aqui), com a explicação detalhada:
passos (o passo a passo com os números sorteados), x (a ideia) e det em cada errada (o erro explicado).
As respostas são refeitas em treino_checagem.py por outro caminho (contagens, NumPy, math.erf).
"""

TR_GEN_JS = r"""
// =================== TREINO: geradores de conta (Probabilidade, Estatística e Informação) ===================
(() => {
  const G = TR.GEN;
  const { n, V, M, N1, P, nt, $, dot, sum, sub, r2, pctF, milhar, soma, prods, lin } = TR.H;
  const lista = arr => arr.map(x => n(x, 3)).join(",\\ ");
  const media = a => sum(a) / a.length;
  const mediana = a => { const s = a.slice().sort((x, y) => x - y), k = s.length; return k % 2 ? s[(k - 1) / 2] : (s[k / 2 - 1] + s[k / 2]) / 2; };
  const lg2 = Math.log2, ln = Math.log;
  // partes inteiras positivas que somam 'total' (para probabilidades em décimos)
  const partes = (R, k, total) => {
    const cuts = R.shuffle(Array.from({ length: total - 1 }, (_, i) => i + 1)).slice(0, k - 1).sort((a, b) => a - b);
    return cuts.concat([total]).map((c, i) => c - (i ? cuts[i - 1] : 0));
  };
  const pct2 = x => $(n(x, 2) + "\\%");
  const pc = x => $(n(100 * x, 1) + "\\%");                                   // probabilidade (0 a 1) em porcentagem
  const P3 = x => (x < 0 ? "(" + n(x, 3) + ")" : n(x, 3));
  const dsv = k => k + " desvio" + (k > 1 ? "s" : "") + " padrão";
  // valor em reais por extenso: o cifrão do símbolo do real abriria uma fórmula no KaTeX
  const reais = x => (x < 0 ? "perde " : "ganha ") + nt(Math.abs(x), 2) + " reais por aposta, em média";

  // ---------------- Variáveis aleatórias ----------------
  G.pmffalta = { t: "Probabilidade que falta na tabela", f: (R, p) => {
    const k = R.int(3, 4), dez = partes(R, k, 10), ps = dez.map(x => x / 10), i = R.int(0, k - 1), falta = ps[i];
    const mostra = ps.map((x, j) => (j === i ? "?" : n(x))), outras = ps.filter((_, j) => j !== i), so = r2(sum(outras));
    return { q: "A variável X vale " + Array.from({ length: k }, (_, j) => j + 1).join(", ") + " com probabilidades " + $(mostra.join(",\\ ")) + ". Quanto vale o ponto de interrogação?",
      v: falta, d: { ps, i },
      ops: [{ v: r2(1 - falta), why: "deu a soma das outras",
              det: "O " + $(n(so)) + " é a soma das probabilidades que aparecem. Falta o último passo: o que sobra até 1, " + $("1 - " + n(so) + " = " + n(falta)) + "." },
            { v: r2(1 / k), why: "achou que todas são iguais",
              det: "Seria " + $("1/" + k) + " se os " + k + " valores fossem igualmente prováveis. Aqui as probabilidades são diferentes, e as que aparecem já somam " + $(n(so)) + "." },
            { v: 0, why: "achou que não sobra nada",
              det: "As probabilidades que aparecem somam " + $(n(so)) + ", menos que 1. Ainda sobra " + $(n(falta)) + " para o valor que falta." }],
      passos: ["Toda distribuição de probabilidade soma 1: " + $(mostra.join(" + ") + " = 1") + ".",
               "Some as que aparecem: " + $(soma(outras) + " = " + n(so)) + ".",
               "O que falta é o que sobra até 1: " + $("1 - " + n(so) + " = " + n(falta)) + "."],
      x: "Numa distribuição de probabilidade, as probabilidades de todos os valores possíveis somam 1 (ou 100%). Se uma está faltando, ela é exatamente o que sobra." };
  } };

  G.pmfcum = { t: "Probabilidade acumulada", f: (R, p) => {
    const ps = partes(R, 4, 10).map(x => x / 10), k = R.int(0, 2), tipo = R.pick(["le", "gt"]);
    const v = r2(tipo === "le" ? sum(ps.slice(0, k + 1)) : sum(ps.slice(k + 1)));
    const le = tipo === "le", sim = le ? "\\leq" : ">", idx = le ? Array.from({ length: k + 1 }, (_, j) => j) : Array.from({ length: 3 - k }, (_, j) => j + k + 1);
    const PX = j => "P(X = " + j + ")";
    const somaP = idx.length === 1 ? $(PX(idx[0]) + " = " + n(ps[idx[0]])) : $(idx.map(PX).join(" + ") + " = " + soma(idx.map(j => ps[j])) + " = " + n(v));
    return { q: "X vale 0, 1, 2 ou 3 com probabilidades " + $(lista(ps)) + ", nessa ordem. Quanto vale " + $("P(X " + sim + " " + k + ")") + "?",
      v, d: { ps, k, tipo },
      ops: [{ v: ps[k], why: "pegou só P(X = " + k + ")",
              det: "É só " + $(PX(k) + " = " + n(ps[k])) + ". " + (le ? "O " + $("\\leq") + " pede todos os valores de 0 até " + k + ", somados."
                                                                  : "O " + $(">") + " pede os valores maiores que " + k + ", e o próprio " + k + " fica de fora.") },
            { v: r2(1 - v), why: "calculou o complemento",
              det: "É " + $("1 - " + n(v) + " = " + n(r2(1 - v))) + ", a probabilidade do contrário, " + $("P(X " + (le ? ">" : "\\leq") + " " + k + ")") + ". A pergunta pede " + $("P(X " + sim + " " + k + ")") + "." },
            { v: r2(le ? sum(ps.slice(0, k)) : sum(ps.slice(k))), why: le ? "deixou o " + k + " de fora (fez <)" : "incluiu o " + k + " (fez ≥)",
              det: le ? "É " + $("P(X \\lt " + k + ")") + ": o " + k + " ficou de fora, mas o " + $("\\leq") + " inclui o próprio " + k + "."
                      : "É " + $("P(X \\geq " + k + ")") + ": o " + k + " entrou, mas o " + $(">") + " é estrito e deixa o " + k + " de fora." },
            le ? { v: r2(sum(ps.slice(k))), why: "somou do " + k + " para cima (fez ≥)",
                   det: "É " + $("P(X \\geq " + k + ")") + ": a soma foi para o lado errado. O " + $("\\leq") + " pede os valores de 0 até " + k + "." }
               : { v: r2(sum(ps.slice(0, k))), why: "somou os menores que " + k + " (fez <)",
                   det: "É " + $("P(X \\lt " + k + ")") + ": a soma foi para o lado errado. O " + $(">") + " pede os valores acima de " + k + "." },
            le ? { v: r2(sum(ps.slice(0, k + 2))), why: "foi até o " + (k + 1), det: "A soma foi até o " + (k + 1) + ". O " + $("\\leq " + k) + " para no próprio " + k + "." }
               : { v: ps[k + 1], why: "pegou só P(X = " + (k + 1) + ")", det: "É só " + $(PX(k + 1) + " = " + n(ps[k + 1])) + ". Todos os valores acima de " + k + " entram: " + idx.join(", ") + "." }],
      passos: [le ? "Os valores que entram são os de 0 até " + k + ": " + idx.join(", ") + ". O " + k + " entra, porque o " + $("\\leq") + " inclui a igualdade."
                  : "Os valores que entram são os maiores que " + k + ": " + idx.join(", ") + ". O " + k + " fica de fora, porque o " + $(">") + " é estrito.",
               "Some as probabilidades deles: " + somaP + "."],
      x: "A probabilidade acumulada soma as probabilidades de todos os valores que satisfazem a condição. Atenção à desigualdade: " + $("\\leq") + " e " + $("\\geq") + " incluem o próprio valor; " + $("\\lt") + " e " + $(">") + " não incluem." };
  } };

  G.unifarea = { t: "Probabilidade numa distribuição uniforme", f: (R, p) => {
    const b = R.pick([4, 5, 8, 10, 20]); let lo, hi; do { lo = R.int(0, b - 1); hi = R.int(1, b); } while (hi <= lo || (lo === 0 && hi === b));
    const v = (hi - lo) / b;
    return { q: "X é uniforme entre 0 e " + b + ". Quanto vale " + $("P(" + lo + " \\leq X \\leq " + hi + ")") + "?", v, casas: 3, d: { b, lo, hi },
      ops: [{ v: hi - lo, why: "esqueceu de dividir pelo tamanho do intervalo",
              det: "O " + $(String(hi - lo)) + " é só o comprimento do pedaço, " + $(hi + " - " + lo) + ". Falta multiplicar pela altura da densidade, " + $("1/" + b) + " (ou seja, dividir por " + b + ")." },
            { v: 1 / b, why: "deu a altura da densidade, não a área",
              det: "O " + $("1/" + b) + " é a altura da densidade, igual no intervalo todo. Probabilidade é área: a altura vezes o comprimento do pedaço, " + $(String(hi - lo)) + "." },
            { v: hi / b, why: "calculou P(X ≤ " + hi + ")",
              det: "É " + $("P(X \\leq " + hi + ") = " + hi + "/" + b) + ": a área começou no 0, e não no " + lo + ". Desconte o pedaço de 0 a " + lo + "." },
            { v: 1 - v, why: "calculou a chance de cair fora",
              det: "É " + $("1 - " + n(v, 3)) + ", a chance de X cair fora do pedaço. A pergunta pede a chance de cair dentro." },
            { v: (hi + lo) / b, why: "somou os limites em vez de subtrair",
              det: "É " + $("(" + hi + " + " + lo + ")/" + b) + ": os limites foram somados. O comprimento do pedaço é a diferença, " + $(hi + " - " + lo + " = " + (hi - lo)) + "." }],
      passos: ["A densidade uniforme é plana: " + $("f(x) = 1/" + b) + " entre 0 e " + b + " (assim a área total é " + $(b + "\\cdot \\tfrac{1}{" + b + "} = 1") + ").",
               "Comprimento do pedaço pedido: " + $(hi + " - " + lo + " = " + (hi - lo)) + ".",
               "Probabilidade é área, comprimento vezes altura: " + $((hi - lo) + "\\cdot \\tfrac{1}{" + b + "} = " + n(v, 3)) + "."],
      x: "Numa distribuição contínua, probabilidade é área sob a densidade. Na uniforme a densidade é plana, então a probabilidade de um pedaço é proporcional ao comprimento dele." };
  } };

  // ---------------- Média, mediana, variância ----------------
  G.media = { t: "Média", f: (R, p) => {
    const k = R.pick([4, 5]), xs = R.vec(k, 1, 20), m = media(xs), S = sum(xs);
    return { q: "Qual é a média de " + $(lista(xs)) + "?", v: m, d: { xs },
      ops: [{ v: mediana(xs), why: "calculou a mediana",
              det: "É a mediana, " + $(n(mediana(xs))) + ": o valor do meio depois de ordenar. A média soma tudo e divide pela quantidade." },
            { v: S / (k - 1), why: "dividiu por n − 1",
              det: "É " + $("\\dfrac{" + S + "}{" + (k - 1) + "}") + ": dividiu por " + (k - 1) + ". São " + k + " valores, então a soma é dividida por " + k + "." },
            { v: S, why: "esqueceu de dividir", det: "É só a soma, " + $(String(S)) + ": falta dividir pela quantidade de valores, " + k + "." }],
      passos: ["Some todos os valores: " + $(xs.join(" + ") + " = " + S) + ".",
               "Divida pela quantidade, " + k + ": " + $("\\dfrac{" + S + "}{" + k + "} = " + n(m)) + "."],
      x: "A média é o ponto de equilíbrio dos dados: a soma dividida pela quantidade. Ela é puxada por valores extremos, ao contrário da mediana." };
  } };

  G.mediana = { t: "Mediana", f: (R, p) => {
    const k = R.pick([5, 6, 7]), xs = R.vec(k, 1, 30), s = xs.slice().sort((a, b) => a - b), md = mediana(xs), mid = Math.floor(k / 2);
    return { q: "Qual é a mediana de " + $(lista(xs)) + "?", v: md, d: { xs },
      ops: [{ v: r2(media(xs)), why: "calculou a média",
              det: "É a média, " + $(n(r2(media(xs)))) + ": a soma dividida pela quantidade. A mediana é o valor do meio, depois de ordenar." },
            { v: xs[mid], why: "pegou o do meio sem ordenar",
              det: "É o valor do meio da lista como ela veio, " + $(n(xs[mid])) + ". Primeiro ordene: " + $(lista(s)) + "." },
            { v: k % 2 ? s[mid + 1] : s[mid], why: k % 2 ? "contou a posição errada" : "com quantidade par, faltou tirar a média dos dois do meio",
              det: k % 2 ? "É o " + (mid + 2) + "º valor da lista ordenada. Com " + k + " valores, o do meio é o " + (mid + 1) + "º: ficam " + mid + " antes dele e " + mid + " depois."
                         : "É só o de cima dos dois do meio, " + $(n(s[mid])) + ". Com uma quantidade par, a mediana é a média dos dois: " + $("(" + s[mid - 1] + " + " + s[mid] + ")/2") + "." },
            { v: s[mid - 1], why: k % 2 ? "pegou o vizinho de baixo" : "pegou só o de baixo dos dois do meio",
              det: k % 2 ? "É o " + mid + "º valor da lista ordenada, um antes do meio. O do meio é o " + (mid + 1) + "º."
                         : "É só o de baixo dos dois do meio, " + $(n(s[mid - 1])) + ". Com uma quantidade par, a mediana é a média dos dois." },
            { v: (s[0] + s[k - 1]) / 2, why: "fez a média do menor com o maior",
              det: "É o meio entre o menor e o maior, " + $("(" + s[0] + " + " + s[k - 1] + ")/2") + ". A mediana olha o meio da lista ordenada, e não as pontas." }],
      passos: ["Ordene os valores: " + $(lista(s)) + ".",
               k % 2 ? "Com " + k + " valores (quantidade ímpar), a mediana é o do meio, o " + (mid + 1) + "º: ficam " + mid + " antes e " + mid + " depois. É o " + $(n(md)) + "."
                     : "Com " + k + " valores (quantidade par), há dois no meio, o " + mid + "º e o " + (mid + 1) + "º: " + $(String(s[mid - 1])) + " e " + $(String(s[mid])) +
                       ". A mediana é a média deles: " + $("\\dfrac{" + s[mid - 1] + " + " + s[mid] + "}{2} = " + n(md)) + "."],
      x: "A mediana divide os dados ao meio: metade fica abaixo dela, metade acima. Ela não liga para o tamanho dos extremos, por isso é mais robusta a outliers que a média." };
  } };

  G.variancia = { t: "Variância e desvio padrão", f: (R, p) => {
    const dv = R.pick([[-3, -1, 0, 1, 3], [-2, -2, 0, 2, 2], [-4, 0, 0, 0, 4], [-1, -1, 1, 1], [-3, -1, 1, 3], [-2, 0, 0, 2], [-6, -2, 2, 6], [-5, -1, 1, 5]]);
    const mu = R.int(3, 20), xs = R.shuffle(dv.map(x => x + mu)), k = xs.length, sq = sum(dv.map(x => x * x)), vr = sq / k, sd = Math.sqrt(vr), tipo = R.pick(["var", "dp"]);
    const v = tipo === "var" ? vr : sd, des = xs.map(x => x - mu), ab = sum(dv.map(Math.abs)) / k;
    return { q: "Calcule " + (tipo === "var" ? "a variância" : "o desvio padrão") + " populacional (dividindo por n) de " + $(lista(xs)) + ".", v, d: { xs, tipo },
      ops: [{ v: tipo === "var" ? sd : vr, why: tipo === "var" ? "deu o desvio padrão (a raiz)" : "esqueceu a raiz (isso é a variância)",
              det: tipo === "var" ? "É o desvio padrão, " + $("\\sqrt{" + n(vr) + "} \\approx " + n(sd)) + ". A variância vem antes da raiz: " + $(n(vr)) + "."
                                  : "É a variância, " + $(n(vr)) + ": falta tirar a raiz. O desvio padrão é " + $("\\sqrt{" + n(vr) + "} \\approx " + n(sd)) + "." },
            { v: tipo === "var" ? sq / (k - 1) : Math.sqrt(sq / (k - 1)), why: "dividiu por n − 1 (a amostral)",
              det: "Dividiu a soma dos quadrados por " + (k - 1) + " (" + $("n - 1") + "), como na versão amostral. A pergunta pede a populacional: divide por " + $("n = " + k) + "." },
            { v: ab, why: "usou o módulo em vez do quadrado",
              det: "É a média dos módulos dos desvios, " + $(n(ab)) + ". A variância eleva cada desvio ao quadrado antes de tirar a média." }],
      passos: ["Média: " + $("\\mu = \\dfrac{" + soma(xs) + "}{" + k + "} = " + mu) + ".",
               "Desvios até a média: " + $(lista(des)) + ". Ao quadrado: " + $(lista(des.map(x => x * x))) + ".",
               "Variância, a média dos quadrados: " + $("\\sigma^2 = \\dfrac{" + sq + "}{" + k + "} = " + n(vr)) + "."]
              .concat(tipo === "dp" ? ["Desvio padrão, a raiz da variância: " + $("\\sigma = \\sqrt{" + n(vr) + "} \\approx " + n(sd)) + "."] : []),
      x: "A variância mede o espalhamento: a média dos quadrados das distâncias até a média. O desvio padrão é a raiz dela e volta para a unidade dos dados." };
  } };

  G.zscore = { t: "Escore z (padronização)", f: (R, p) => {
    const mu = R.pick([50, 60, 70, 100, 500]), sd = R.pick([2, 4, 5, 10, 15, 20]), z = R.pick([-2, -1.5, -1, 0.5, 1, 1.5, 2, 2.5, 3]), x = mu + z * sd;
    return { q: "Com média " + $(String(mu)) + " e desvio padrão " + $(String(sd)) + ", qual é o escore " + $("z = \\dfrac{x - \\mu}{\\sigma}") + " de " + $("x = " + n(x)) + "?", v: z, d: { mu, sd, x },
      ops: [{ v: x - mu, why: "não dividiu pelo desvio padrão",
              det: "É só a distância até a média, " + $(n(x) + " - " + mu + " = " + n(x - mu)) + ". Falta dividir pelo desvio padrão, " + sd + ", para medir essa distância em desvios." },
            { v: r2(x / sd), why: "esqueceu de subtrair a média",
              det: "É " + $(n(x) + "/" + sd) + ": faltou subtrair a média antes. O z mede a distância até a média, e não até o zero." },
            { v: r2((x - mu) / (sd * sd)), why: "dividiu pela variância",
              det: "Dividiu por " + $(sd + "^2 = " + sd * sd) + ", a variância. O z divide pelo desvio padrão, " + $(String(sd)) + "." }],
      passos: ["Distância até a média: " + $(n(x) + " - " + mu + " = " + n(x - mu)) + ".",
               "Divida pelo desvio padrão: " + $("z = \\dfrac{" + n(x - mu) + "}{" + sd + "} = " + n(z)) + ".",
               "Leitura: o valor está a " + nt(Math.abs(z)) + " " + (Math.abs(z) === 1 ? "desvio" : "desvios") + " padrão " + (z > 0 ? "acima" : "abaixo") + " da média."],
      x: "O escore z mede a distância até a média em unidades de desvio padrão. Isso deixa comparáveis grandezas de escalas diferentes; a padronização dos dados e a LayerNorm fazem essa conta." };
  } };

  // ---------------- Esperança, covariância e correlação ----------------
  G.esper = { t: "Esperança (valor esperado)", f: (R, p) => {
    const k = R.int(3, 4), xs = R.shuffle([0, 1, 2, 3, 5, 10]).slice(0, k).sort((a, b) => a - b), ps = partes(R, k, 10).map(x => x / 10), E = r2(dot(xs, ps));
    const mo = xs[ps.indexOf(Math.max(...ps))];
    return { q: "X vale " + $(lista(xs)) + " com probabilidades " + $(lista(ps)) + ". Quanto vale " + $("\\mathbb{E}[X]") + "?", v: E, d: { xs, ps },
      ops: [{ v: r2(media(xs)), why: "fez a média simples, ignorando as probabilidades",
              det: "É a média simples dos valores, " + $(n(r2(media(xs)))) + ", como se todos tivessem a mesma chance. Na esperança, cada valor pesa a sua probabilidade." },
            { v: 1, why: "somou as probabilidades", det: "O 1 é a soma das probabilidades, que sempre dá 1. A esperança soma cada valor vezes a probabilidade dele." },
            { v: mo, why: "pegou o valor mais provável",
              det: "O " + $(n(mo)) + " é o valor mais provável (a moda). A esperança é a média ponderada de todos os valores, e pode nem ser um valor possível." },
            { v: sum(xs), why: "somou os valores, sem as probabilidades",
              det: "É a soma dos valores, " + $(soma(xs) + " = " + sum(xs)) + ": faltou pesar cada um pela sua probabilidade." }],
      passos: ["Multiplique cada valor pela sua probabilidade: " + $(xs.map((x, i) => n(x) + "\\cdot " + n(ps[i]) + " = " + n(x * ps[i])).join(",\\quad ")) + ".",
               "Some os produtos: " + $(soma(xs.map((x, i) => r2(x * ps[i]))) + " = " + n(E)) + "."],
      x: "A esperança é a média ponderada pelas probabilidades: o valor médio que se obteria repetindo o sorteio muitas vezes. Ela não precisa ser um dos valores possíveis." };
  } };

  G.esperjogo = { t: "Ganho esperado de uma aposta", f: (R, p) => {
    const pw = R.pick([0.1, 0.2, 0.25, 0.4, 0.5]), W = R.pick([10, 20, 50, 100]), Lo = R.pick([5, 10, 20]), v = r2(pw * W - (1 - pw) * Lo);
    const pl = r2(1 - pw), gw = r2(pw * W), gl = r2((1 - pw) * Lo);
    return { q: "Uma aposta paga " + W + " reais com probabilidade " + nt(pw) + "; senão, você perde " + Lo + " reais. Qual é o ganho esperado por aposta?", v, fmt: reais, d: { pw, W, Lo },
      ops: [{ v: pw * W, why: "esqueceu as perdas",
              det: "Contou só o lado bom: " + $(n(pw) + "\\cdot " + W + " = " + n(gw)) + ". Com probabilidade " + nt(pl) + ", você perde " + Lo + " reais, e isso entra subtraindo." },
            { v: r2(pw * W + (1 - pw) * Lo), why: "somou a perda em vez de subtrair",
              det: "A perda entrou somando: " + $(n(gw) + " + " + n(gl)) + ". Perder dinheiro é um ganho negativo, então ela entra subtraindo." },
            { v: W - Lo, why: "ignorou as probabilidades",
              det: "É " + $(W + " - " + Lo) + ": o ganho menos a perda, sem considerar as chances. Cada resultado pesa a sua probabilidade." }],
      passos: ["Os dois resultados: ganhar " + W + " reais (probabilidade " + nt(pw) + ") ou perder " + Lo + " reais (probabilidade " + $("1 - " + n(pw) + " = " + n(pl)) + ").",
               "Valor vezes probabilidade, com a perda negativa: " + $(n(pw) + "\\cdot " + W + " - " + n(pl) + "\\cdot " + Lo + " = " + n(gw) + " - " + n(gl) + " = " + n(v)) + ".",
               v < 0 ? "Deu negativo: em média, você perde " + nt(-v) + " reais por aposta." : v > 0 ? "Deu positivo: em média, você ganha " + nt(v) + " reais por aposta." : "Deu zero: em média, a aposta empata."],
      x: "O ganho esperado é a esperança do resultado: cada ganho ou perda vezes a sua probabilidade. Se ele é negativo, repetir a aposta muitas vezes faz perder dinheiro, mesmo que às vezes se ganhe." };
  } };

  G.cov = { t: "Covariância", f: (R, p) => {
    const k = R.pick([4, 5]), pats = k === 4 ? [[-3, -1, 1, 3], [-2, -1, 1, 2], [-1, -1, 1, 1]] : [[-2, -1, 0, 1, 2], [-3, -1, 0, 1, 3], [-2, -2, 0, 2, 2]];
    const dx = R.shuffle(R.pick(pats)), dy = R.shuffle(R.pick(pats)).map(x => x * R.pick([1, 1, -1, 2]));
    const mx = R.int(2, 9), my = R.int(2, 9), xs = dx.map(x => x + mx), ys = dy.map(y => y + my), s = dot(dx, dy), cv = s / k;
    const corr = s / Math.sqrt(dot(dx, dx) * dot(dy, dy));
    return { q: "Calcule a covariância populacional de " + $("x = " + V(xs)) + " e " + $("y = " + V(ys)) + ".", v: cv, d: { xs, ys },
      ops: [{ v: s / (k - 1), why: "dividiu por n − 1",
              det: "Dividiu por " + (k - 1) + " (" + $("n - 1") + "), como na covariância amostral. A populacional divide por " + $("n = " + k) + "." },
            { v: r2(dot(xs, ys) / k), why: "esqueceu de subtrair as médias",
              det: "É " + $("\\tfrac{1}{" + k + "}\\sum x_i y_i") + ", sem subtrair as médias. A covariância multiplica os desvios até a média, " + $("(x_i - \\bar x)(y_i - \\bar y)") + "." },
            { v: r2(corr), why: "calculou a correlação",
              det: "É a correlação, " + $(n(r2(corr))) + ": a covariância dividida pelos dois desvios padrão, o que a prende entre −1 e 1. A pergunta pede a covariância, sem essa divisão." }],
      passos: ["Médias: " + $("\\bar x = " + mx) + " e " + $("\\bar y = " + my) + ".",
               "Desvios até a média: " + $("x - \\bar x = " + V(dx)) + " e " + $("y - \\bar y = " + V(dy)) + ".",
               "Multiplique os desvios par a par e some: " + $(prods(dx, dy) + " = " + n(s)) + ".",
               "Divida por " + $("n = " + k) + ": " + $("\\dfrac{" + n(s) + "}{" + k + "} = " + n(cv)) + "."],
      x: "A covariância mede se x e y andam juntos: positiva quando um sobe com o outro, negativa quando um sobe enquanto o outro desce. O tamanho dela depende das unidades; a correlação é a versão padronizada." };
  } };

  G.corrsinal = { t: "Correlação de Pearson", f: (R, p) => {
    const sh = R.int(0, 3), xs = [-2, -1, 0, 1, 2].map(x => x + sh), curva = R.rnd() < 0.3;
    const a = R.pick([-3, -2, -0.5, 0.5, 2, 3, -1, 1]), b = R.int(-3, 5), mx = media(xs);
    const ys = curva ? xs.map(x => (x - mx) * (x - mx)) : xs.map(x => a * x + b), r = curva ? 0 : Math.sign(a);
    const reta = $("y = " + lin([a], ["x"]) + (b ? (b < 0 ? " - " + n(-b) : " + " + n(b)) : "")), sobe = a > 0 ? "subindo" : "descendo";
    return { q: "Os pontos têm " + $("x = " + V(xs)) + " e " + $("y = " + V(ys)) + ". Quanto vale a correlação de Pearson entre x e y?", v: r, fmt: v => $(n(v)), d: { xs, ys },
      ops: (curva ? [{ v: 1, why: "existe relação, mas ela não é linear",
                       det: "Correlação 1 exige os pontos numa reta subindo. Aqui y sobe dos dois lados do centro (os pontos formam um U): a relação existe, mas não é linear." },
                     { v: -1, why: "não há reta descendo",
                       det: "Correlação −1 exige os pontos numa reta descendo. Aqui y desce até o centro e depois sobe de novo: as duas metades se cancelam." },
                     { v: 0.5, why: "a curva é simétrica",
                       det: "Uma correlação positiva diria que y tende a subir junto com x. Aqui a curva é simétrica: o que sobe de um lado compensa o que desce do outro, e a correlação zera." }]
                  : [{ v: -r, why: "errou o sentido da relação",
                       det: "O sinal saiu trocado. Os pontos estão numa reta " + sobe + " (" + reta + "): x e y andam " + (a > 0 ? "no mesmo sentido" : "em sentidos opostos") + "." },
                     { v: 0, why: "achou que não há relação",
                       det: "Correlação zero indicaria ausência de relação linear. Aqui os pontos estão exatamente numa reta: a relação linear é perfeita." },
                     { v: a, why: "confundiu correlação com inclinação",
                       det: "O " + $(n(a)) + " é a inclinação da reta. A correlação vai só de −1 a 1 e não liga para a inclinação: reta subindo dá 1, e descendo dá −1." },
                     { v: r / 2, why: "achou que a relação é fraca",
                       det: "Uma correlação de " + $(n(r / 2)) + " indicaria pontos espalhados em volta de uma reta. Aqui eles estão exatamente nela: a correlação é " + $(n(r)) + "." }]),
      passos: curva
        ? ["Olhe os pares: " + $(xs.map((x, i) => "(" + x + ",\\ " + ys[i] + ")").join(",\\ ")) + ".",
           "O y é o quadrado da distância até o centro, " + $("\\bar x = " + n(mx)) + ": ele desce até o meio e sobe de novo, de forma simétrica.",
           "Na conta da correlação, os pontos à esquerda do centro (produtos de desvios negativos) cancelam os da direita (positivos): " + $("r = 0") + "."]
        : ["Veja se os pontos caem numa reta: cada passo de 1 em x muda y em " + $(n(a)) + ", sempre igual. Todos estão em " + reta + ".",
           "Reta perfeita " + sobe + ": a correlação é " + $("r = " + n(r)) + ". A inclinação, " + $(n(a)) + ", não muda isso."],
      x: "A correlação de Pearson mede o quanto os pontos se alinham numa reta, de −1 (reta descendo) a 1 (reta subindo). Ela só enxerga relação linear: uma curva em U pode dar correlação zero mesmo com y dependendo totalmente de x." };
  } };

  // ---------------- Probabilidade condicional e Bayes ----------------
  G.bayes = { t: "Teorema de Bayes (teste médico)", f: (R, p) => {
    const prev = R.pick([0.01, 0.02, 0.05, 0.1]), sens = R.pick([0.9, 0.95, 0.99]), fp = R.pick([0.05, 0.1, 0.02]);
    const N = 10000, doentes = N * prev, vp = sens * doentes, falsos = fp * (N - doentes), post = vp / (vp + falsos);
    return { q: "Uma doença atinge " + nt(prev * 100) + "% das pessoas. O teste detecta " + nt(sens * 100) + "% dos doentes e dá falso positivo em " + nt(fp * 100) +
             "% dos saudáveis. Se o teste deu positivo, qual a chance de a pessoa estar doente?", v: 100 * post, fmt: pctF, casas: 1, d: { prev, sens, fp },
      ops: [{ v: 100 * sens, why: "confundiu P(+ | doente) com P(doente | +)",
              det: "O " + pc(sens) + " é " + $("P(+ \\mid \\text{doente})") + ": a chance de o teste acusar quem está doente. A pergunta é o inverso, " + $("P(\\text{doente} \\mid +)") +
                   ", e para ela contam também os positivos que vêm de pessoas saudáveis." },
            { v: 100 * sens * prev, why: "esqueceu de dividir por P(+)",
              det: "É " + $(n(sens) + "\\cdot " + n(prev)) + ": a fração de todas as pessoas que estão doentes e dão positivo. Falta dividir pela fração de todos os positivos, " +
                   $("P(+) \\approx " + n((vp + falsos) / N, 4)) + "." },
            { v: 100 * (1 - fp), why: "usou a especificidade",
              det: "O " + pc(1 - fp) + " é a especificidade: a chance de o teste dar negativo em quem está saudável. Ela não responde a chance de doença depois de um positivo." },
            { v: 100 * prev, why: "ficou com a chance antes do teste",
              det: "O " + pc(prev) + " é a chance de doença antes do teste. O positivo aumenta essa chance, e a conta de Bayes mede quanto." },
            { v: 100 * (1 - post), why: "calculou a chance de o positivo ser falso",
              det: "É a fração dos positivos que são falsos, " + $("\\dfrac{" + milhar(falsos) + "}{" + milhar(vp) + " + " + milhar(falsos) + "}") + ". A pergunta pede a fração de doentes." }],
      passos: ["Imagine " + milhar(N) + " pessoas: " + milhar(doentes) + " doentes (" + nt(prev * 100) + "%) e " + milhar(N - doentes) + " saudáveis.",
               "Positivos verdadeiros: " + nt(sens * 100) + "% dos doentes, " + milhar(vp) + " pessoas. Falsos positivos: " + nt(fp * 100) + "% dos saudáveis, " + milhar(falsos) + " pessoas.",
               "Entre todos os positivos, a fração de doentes: " + $("\\dfrac{" + milhar(vp) + "}{" + milhar(vp) + " + " + milhar(falsos) + "} \\approx " + n(100 * post, 1) + "\\%") + "."],
      x: "O teorema de Bayes inverte a condicional: de " + $("P(+ \\mid \\text{doente})") + " para " + $("P(\\text{doente} \\mid +)") + ". Quando a doença é rara, os falsos positivos dos muitos saudáveis pesam muito, e a chance depois do positivo fica bem menor do que a sensibilidade do teste sugere." };
  } };

  G.condtab = { t: "Probabilidade condicional numa tabela", f: (R, p) => {
    const a = R.int(10, 60), b = R.int(5, 40), c = R.int(5, 40), d0 = R.int(40, 200), N = a + b + c + d0;
    // tabela em bloco ($$), numa linha só dela; ``…'' são as aspas do LaTeX
    const tab = "\\begin{array}{l|cc} & \\text{tem ``grátis''} & \\text{não tem} \\\\ \\hline \\text{spam} & " + a + " & " + b + " \\\\ \\text{normal} & " + c + " & " + d0 + " \\end{array}";
    return { q: "Contagem de e-mails: $$" + tab + "$$ Qual é " + $("P(\\text{spam} \\mid \\text{tem ``grátis''})") + "?", v: 100 * a / (a + c), fmt: pctF, casas: 1, d: { a, b, c, d0 },
      ops: [{ v: 100 * a / N, why: "calculou P(spam e grátis), a conjunta",
              det: "É " + $("\\dfrac{" + a + "}{" + N + "}") + ": a fração de todos os e-mails que são spam e têm a palavra. A condição (depois da barra) restringe o total à coluna da palavra, " + (a + c) + " e-mails." },
            { v: 100 * a / (a + b), why: "calculou P(grátis | spam), a inversa",
              det: "É " + $("\\dfrac{" + a + "}{" + (a + b) + "}") + ", a fração dos spams que têm a palavra. A pergunta é o inverso: entre os e-mails com a palavra, quantos são spam." },
            { v: 100 * (a + c) / N, why: "calculou P(grátis)",
              det: "É " + $("\\dfrac{" + (a + c) + "}{" + N + "}") + ", a chance de um e-mail qualquer ter a palavra. A pergunta pede a fração de spam entre esses." }],
      passos: ["A condição, depois da barra, diz onde olhar: só a coluna “tem grátis”, com " + $(a + " + " + c + " = " + (a + c)) + " e-mails.",
               "Dentro dela, os spams são " + $(String(a)) + ".",
               "Divida: " + $("\\dfrac{" + a + "}{" + (a + c) + "} \\approx " + n(100 * a / (a + c), 1) + "\\%") + "."],
      x: "Na probabilidade condicional " + $("P(A \\mid B)") + ", o B vira o novo universo: conte só os casos em que B acontece e veja em quantos deles A também acontece. Trocar a ordem, " + $("P(B \\mid A)") + ", muda o universo e a resposta." };
  } };

  G.odds = { t: "Bayes na forma de chances", f: (R, p) => {
    const k = R.pick([1, 3, 4, 9, 19]), LR = R.pick([2, 3, 4, 9]), post = LR / (LR + k);
    return { q: "A priori, as chances de um e-mail ser spam são de 1 para " + k + ". A palavra \"grátis\" aparece " + LR + " vezes mais em spam do que em e-mail normal. Vendo a palavra, qual a probabilidade de ser spam?",
      v: 100 * post, fmt: pctF, casas: 1, d: { k, LR },
      ops: [{ v: 100 * LR / k, why: "leu as chances como se fossem a probabilidade",
              det: "É " + $("\\dfrac{" + LR + "}{" + k + "}") + ": as chances de " + LR + " para " + k + " lidas como uma fração. Chances de a para b viram a probabilidade " + $("\\dfrac{a}{a + b}") + "." },
            { v: 100 * Math.min(1, LR / (1 + k)), why: "multiplicou a probabilidade a priori pela razão",
              det: "Multiplicou a probabilidade a priori, " + $("\\tfrac{1}{" + (1 + k) + "}") + ", pela razão " + LR + ". Bayes multiplica as chances, e não a probabilidade; só no fim as chances viram probabilidade." },
            { v: 100 / (1 + k), why: "ficou com a probabilidade a priori",
              det: "É a probabilidade antes de ver a palavra, " + $("\\tfrac{1}{" + (1 + k) + "}") + ". A palavra é uma evidência: ela multiplica as chances por " + LR + "." }],
      passos: ["Chances a priori: 1 para " + k + ".",
               "Multiplique pela razão de verossimilhança: " + $("1 : " + k + " \\times " + LR + " = " + LR + " : " + k) + ".",
               "Converta chances em probabilidade: " + $("\\dfrac{" + LR + "}{" + LR + " + " + k + "} \\approx " + n(100 * post, 1) + "\\%") + "."],
      x: "Na forma de chances, Bayes vira uma multiplicação: chances a posteriori = chances a priori × razão de verossimilhança. É assim que um filtro de spam acumula evidências, palavra por palavra." };
  } };

  G.pelomenos = { t: "Pelo menos um sucesso", f: (R, p) => {
    const pr = R.pick([0.5, 0.1, 0.2, 0.3]), m = R.int(2, 4), v = 1 - Math.pow(1 - pr, m), q1 = r2(1 - pr), nenhuma = Math.pow(1 - pr, m);
    return { q: "Cada tentativa dá certo com probabilidade " + nt(pr) + ", de forma independente. Em " + m + " tentativas, qual a chance de pelo menos uma dar certo?", v: 100 * v, fmt: pct2, d: { pr, m },
      ops: [{ v: 100 * m * pr, why: "somou as probabilidades",
              det: "Somou as probabilidades: " + $(m + "\\cdot " + n(pr) + " = " + n(m * pr)) + ". Isso conta duas vezes os casos em que mais de uma tentativa dá certo (com tentativas suficientes, passaria de 100%)." },
            { v: 100 * Math.pow(pr, m), why: "calculou a chance de todas darem certo",
              det: "É " + $(n(pr) + "^{" + m + "} = " + n(Math.pow(pr, m), 4)) + ", a chance de todas as " + m + " darem certo. “Pelo menos uma” também conta os casos em que só uma ou algumas dão certo." },
            { v: 100 * nenhuma, why: "calculou a chance de nenhuma dar certo",
              det: "É " + $(n(q1) + "^{" + m + "} = " + n(nenhuma, 4)) + ", a chance de nenhuma dar certo. Falta o complemento: 1 menos isso." },
            { v: 100 * (1 - Math.pow(pr, m)), why: "fez 1 − (todas dão certo)",
              det: "É 1 menos a chance de todas darem certo, ou seja, a chance de pelo menos uma falhar. O contrário de “pelo menos um sucesso” é “nenhum sucesso”." },
            { v: 100 * m * pr * Math.pow(1 - pr, m - 1), why: "calculou exatamente uma",
              det: "É a chance de exatamente uma dar certo, " + $(m + "\\cdot " + n(pr) + "\\cdot " + n(q1) + "^{" + (m - 1) + "}") + ". “Pelo menos uma” também inclui duas ou mais." }],
      passos: ["Use o complemento: pelo menos uma = 1 − nenhuma.",
               "Uma tentativa falha com probabilidade " + $("1 - " + n(pr) + " = " + n(q1)) + ". Todas as " + m + " falharem (independentes, então multiplica): " + $(n(q1) + "^{" + m + "} = " + n(nenhuma, 4)) + ".",
               "Complemento: " + $("1 - " + n(nenhuma, 4) + " = " + n(v, 4)) + ", ou seja, " + $(n(100 * v, 2) + "\\%") + "."],
      x: "“Pelo menos um” tem muitos jeitos de acontecer, mas o contrário dele, “nenhum”, só tem um. Por isso a conta fácil é pelo complemento: 1 menos a chance de tudo falhar." };
  } };

  // ---------------- Normal, amostragem e testes ----------------
  const REGRA = { 1: 68, 2: 95, 3: 99.7 }, QUAL = { 68: 1, 95: 2, 99.7: 3 };
  G.regra689 = { t: "Regra 68-95-99,7", f: (R, p) => {
    const mu = R.pick([100, 70, 50, 170]), sd = R.pick([5, 10, 15, 2]), k = R.int(1, 3), v = REGRA[k];
    const outras = [v / 2, 68, 95, 99.7, 50].filter(x => x !== v);
    return { q: "Uma grandeza segue uma normal com média " + mu + " e desvio padrão " + sd + ". Que porcentagem fica entre " + (mu - k * sd) + " e " + (mu + k * sd) + "?", v, fmt: pctF, casas: 1, d: { k },
      ops: outras.map(x => (x === v / 2 ? { v: x, why: "contou só um lado da média",
                                            det: "É a metade de " + pctF(v) + ": só o pedaço entre a média e um dos limites. O intervalo vai dos dois lados da média." }
                            : x === 50 ? { v: x, why: "é só um lado da média",
                                           det: "50% é o que fica de um lado da média (abaixo ou acima dela). O intervalo pega um pedaço dos dois lados." }
                            : { v: x, why: "é a faixa de ± " + dsv(QUAL[x]),
                                det: pctF(x) + " é a faixa da média ± " + dsv(QUAL[x]) + ". Aqui o intervalo é de ± " + dsv(k) + "." })),
      passos: ["Veja quantos desvios padrão o intervalo tem de cada lado da média: " + $("(" + (mu + k * sd) + " - " + mu + ") / " + sd + " = " + k) + ".",
               "Regra 68-95-99,7: a média ± 1 desvio padrão guarda cerca de 68% dos valores; ± 2, 95%; e ± 3, 99,7%.",
               "Com ± " + dsv(k) + ": cerca de " + pctF(v) + "."],
      x: "Na distribuição normal, a fração dos valores perto da média depende só de quantos desvios padrão você se afasta, e não da média ou do desvio em si. A regra 68-95-99,7 resume isso para 1, 2 e 3 desvios." };
  } };

  G.normtail = { t: "Cauda da distribuição normal", f: (R, p) => {
    const k = R.int(1, 2), mu = R.pick([100, 50, 70]), sd = R.pick([5, 10, 15]), cima = R.rnd() < 0.5, v = (100 - REGRA[k]) / 2;
    const lado = cima ? "a de cima" : "a de baixo";
    return { q: "Numa normal com média " + mu + " e desvio padrão " + sd + ", que porcentagem fica " + (cima ? "acima de " + (mu + k * sd) : "abaixo de " + (mu - k * sd)) + "?", v, fmt: pctF, casas: 1, d: { k },
      ops: [{ v: 100 - REGRA[k], why: "somou as duas caudas",
              det: "São as duas caudas juntas, a de cima e a de baixo: " + pctF(100 - REGRA[k]) + ". A pergunta pede só " + lado + ", a metade disso." },
            { v: REGRA[k] / 2, why: "pegou o pedaço entre a média e o corte",
              det: "É " + pctF(REGRA[k] / 2) + ", o pedaço entre a média e o corte. A pergunta pede o que fica além do corte." },
            { v: (100 + REGRA[k]) / 2, why: "pegou o lado de dentro",
              det: "É " + pctF((100 + REGRA[k]) / 2) + ", tudo o que fica " + (cima ? "abaixo" : "acima") + " do corte. A pergunta pede o outro lado, a cauda." }],
      passos: ["O corte, " + (cima ? mu + k * sd : mu - k * sd) + ", está a " + dsv(k) + " " + (cima ? "acima" : "abaixo") + " da média.",
               "Entre a média ± " + dsv(k) + " ficam " + pctF(REGRA[k]) + ". Sobram " + pctF(100 - REGRA[k]) + " nas duas caudas juntas.",
               "A normal é simétrica: cada cauda fica com a metade, " + pctF(v) + "."],
      x: "A normal é simétrica em torno da média: o que fica fora de uma faixa se divide igualmente entre as duas caudas. É isso que separa os testes bilaterais dos unilaterais." };
  } };

  G.bernoulliL = { t: "Verossimilhança de uma sequência", f: (R, p) => {
    const m = R.int(2, 4), h = R.int(0, m), pr = R.pick([0.5, 0.2, 0.8, 0.6, 0.4]), seq = R.shuffle(Array(h).fill("cara").concat(Array(m - h).fill("coroa")));
    const v = Math.pow(pr, h) * Math.pow(1 - pr, m - h), q1 = r2(1 - pr);
    return { q: "Numa moeda com " + $("P(\\text{cara}) = " + n(pr)) + ", qual é a verossimilhança da sequência " + seq.join(", ") + "?", v, casas: 4, fmt: x => $(n(x, 4)), d: { m, h, pr },
      ops: [{ v: Math.pow(pr, h), why: "esqueceu as coroas",
              det: "Contou só as caras" + (h ? ": " + $(n(pr) + "^{" + h + "} = " + n(Math.pow(pr, h), 4)) : " (e não há nenhuma, então sobrou 1)") + ". Cada coroa também entra, multiplicando por " + $(n(q1)) + "." },
            { v: h / m, why: "deu a proporção de caras",
              det: "É a proporção de caras na sequência, " + $(h + "/" + m) + ". A verossimilhança é a probabilidade de essa sequência sair, usando a " + $("P(\\text{cara}) = " + n(pr)) + " dada." },
            { v: Math.pow(1 - pr, h) * Math.pow(pr, m - h), why: "trocou cara e coroa",
              det: "Usou " + $(n(q1)) + " para cara e " + $(n(pr)) + " para coroa. Cara tem probabilidade " + $(n(pr)) + ", e coroa, " + $(n(q1)) + "." },
            { v: Math.pow(1 - pr, m - h), why: "esqueceu as caras",
              det: "Contou só as coroas" + (m - h ? ": " + $(n(q1) + "^{" + (m - h) + "} = " + n(Math.pow(1 - pr, m - h), 4)) : " (e não há nenhuma, então sobrou 1)") + ". Cada cara também entra, multiplicando por " + $(n(pr)) + "." },
            { v: h * pr + (m - h) * (1 - pr), why: "somou em vez de multiplicar",
              det: "Somou as probabilidades dos lançamentos. Lançamentos independentes se combinam multiplicando: a chance de tudo acontecer junto é o produto." }],
      passos: ["Os lançamentos são independentes: a probabilidade da sequência inteira é o produto das probabilidades de cada lançamento.",
               "Cara vale " + $(n(pr)) + " e coroa vale " + $("1 - " + n(pr) + " = " + n(q1)) + ".",
               "Multiplique na ordem da sequência: " + $(seq.map(s => (s === "cara" ? n(pr) : n(q1))).join(" \\cdot ") + " = " + n(v, 4)) + "."],
      x: "A verossimilhança é a probabilidade de os dados observados saírem, dado um valor do parâmetro. Com lançamentos independentes ela é um produto; por isso, na prática, usa-se o log, que transforma o produto em soma." };
  } };

  G.erropadrao = { t: "Erro padrão da média", f: (R, p) => {
    const sd = R.pick([2, 5, 10, 12, 20]), m = R.pick([4, 16, 25, 100, 400]), v = sd / Math.sqrt(m), rq = Math.sqrt(m);
    return { q: "Uma medida tem desvio padrão " + sd + ". Qual é o erro padrão da média de " + m + " medidas?", v, casas: 3, d: { sd, m },
      ops: [{ v: sd / m, why: "dividiu por n, não por √n",
              det: "Dividiu por " + $("n = " + m) + ". O erro padrão divide pela raiz: " + $("\\sqrt{" + m + "} = " + rq) + "." },
            { v: sd * rq, why: "multiplicou pela raiz",
              det: "Multiplicou pela raiz de n, e o erro cresceu. Mais medidas deixam a média mais precisa: o erro padrão divide por " + $("\\sqrt{n}") + "." },
            { v: sd * sd / m, why: "usou a variância",
              det: "É " + $(sd + "^2/" + m) + ", a variância da média. O erro padrão é a raiz dela: " + $("\\sigma/\\sqrt{n}") + "." }],
      passos: ["Fórmula: " + $("SE = \\dfrac{\\sigma}{\\sqrt{n}}") + ".",
               "Raiz do tamanho da amostra: " + $("\\sqrt{" + m + "} = " + rq) + ".",
               "Divida: " + $("\\dfrac{" + sd + "}{" + rq + "} = " + n(v, 3)) + "."],
      x: "O erro padrão mede quanto a média de uma amostra varia de uma amostra para outra. Ele cai com a raiz do tamanho: para dividir o erro por 2, é preciso 4 vezes mais dados." };
  } };

  G.amostra4x = { t: "Quanto aumentar a amostra", f: (R, p) => {
    const k = R.pick([2, 3, 4, 10]), v = k * k;
    return { q: "Para o erro padrão da média cair para 1/" + k + " do atual, por quanto é preciso multiplicar o tamanho da amostra?", v, d: { k },
      ops: [{ v: k, why: "achou que o erro cai na mesma proporção que n cresce",
              det: "Multiplicar n por " + k + " divide o erro só por " + $("\\sqrt{" + k + "} \\approx " + n(Math.sqrt(k))) + ", porque o erro depende da raiz de n." },
            { v: 2 * k, why: "dobrou o fator",
              det: "É " + $("2\\cdot " + k) + ": o fator foi dobrado. A relação é com a raiz, então o fator vai ao quadrado: " + $(k + "^2 = " + v) + "." },
            { v: r2(Math.sqrt(k)), why: "inverteu a relação da raiz",
              det: "É " + $("\\sqrt{" + k + "}") + ": a raiz foi aplicada no fator, e não em n. Para o erro " + $("\\sigma/\\sqrt{n}") + " cair " + k + " vezes, a raiz de n precisa crescer " + k + " vezes." },
            { v: r2(1 / (k * k)), why: "diminuiu a amostra",
              det: "Isso diminuiria a amostra, e menos dados aumentam o erro padrão. Para reduzir o erro, a amostra cresce: " + $(k + "^2 = " + v) + " vezes." }],
      passos: ["O erro padrão é " + $("\\sigma/\\sqrt{n}") + ": ele cai com a raiz de n.",
               "Para o erro ficar " + k + " vezes menor, " + $("\\sqrt{n}") + " precisa ficar " + k + " vezes maior.",
               "Então n fica " + $(k + "^2 = " + v) + " vezes maior."],
      x: "Precisão custa caro: como o erro padrão cai com a raiz do tamanho da amostra, um erro 10 vezes menor exige 100 vezes mais dados." };
  } };

  G.ic95 = { t: "Intervalo de confiança de 95%", f: (R, p) => {
    const [sd, m] = R.pick([[10, 100], [20, 100], [15, 25], [8, 16], [12, 36], [30, 225]]), xb = R.int(20, 120), se = sd / Math.sqrt(m), mg = 1.96 * se;
    const fmt = v => $("[" + n(v[0]) + ";\\ " + n(v[1]) + "]");
    return { q: "Uma amostra de " + m + " medidas tem média " + xb + ", e o desvio padrão é " + sd + ". Qual é o intervalo de 95% para a média (use 1,96)?", v: [xb - mg, xb + mg], fmt, d: { xb, sd, m },
      ops: [{ v: [xb - 1.96 * sd, xb + 1.96 * sd], why: "esqueceu de dividir por √n",
              det: "A margem usou o desvio padrão de uma medida, " + $("1{,}96 \\cdot " + sd + " = " + n(1.96 * sd)) + ", sem dividir por " + $("\\sqrt{" + m + "}") + ". Esse seria o intervalo para uma medida isolada, e não para a média." },
            { v: [xb - se, xb + se], why: "esqueceu o 1,96",
              det: "A margem ficou em " + $(n(se)) + ", um erro padrão só, sem o 1,96. Um erro padrão para cada lado dá só uns 68% de confiança." },
            { v: [xb - 1.96 * sd / m, xb + 1.96 * sd / m], why: "dividiu por n",
              det: "Dividiu por " + $("n = " + m) + " em vez de " + $("\\sqrt{n} = " + Math.sqrt(m)) + ": a margem ficou estreita demais." }],
      passos: ["Erro padrão da média: " + $("SE = \\dfrac{" + sd + "}{\\sqrt{" + m + "}} = \\dfrac{" + sd + "}{" + Math.sqrt(m) + "} = " + n(se)) + ".",
               "Margem de 95%: " + $("1{,}96 \\cdot " + n(se) + " = " + n(mg)) + ".",
               "Intervalo, a média ± a margem: " + $("[" + xb + " - " + n(mg) + ";\\ " + xb + " + " + n(mg) + "] = " + "[" + n(xb - mg) + ";\\ " + n(xb + mg) + "]") + "."],
      x: "O intervalo de confiança dá uma faixa plausível para a média verdadeira: a média da amostra ± 1,96 erros padrão. Repetindo o experimento muitas vezes, cerca de 95% desses intervalos conteriam a média verdadeira." };
  } };

  const PV = { rej: "Rejeita H₀: a diferença é estatisticamente significativa", nrej: "Não rejeita H₀: os dados são compatíveis com nenhum efeito",
               prova: "Prova que H₀ é verdadeira", certeza: "Mostra a chance de H₀ ser verdadeira" };
  G.pvalor = { t: "Decisão com o p-valor", f: (R, p) => {
    const pv = R.pick([0.001, 0.01, 0.03, 0.04, 0.06, 0.2, 0.5]), alpha = R.pick([0.05, 0.01]), cat = pv < alpha ? "rej" : "nrej";
    const cmp = $(n(pv, 3) + (pv < alpha ? " \\lt " : " \\geq ") + n(alpha));
    const W = { rej: "o p-valor não ficou abaixo de α", nrej: "o p-valor ficou abaixo de α", prova: "um teste nunca prova H₀", certeza: "o p-valor não é a chance de H₀ ser verdadeira" };
    const D = { rej: "Para rejeitar H₀, o p-valor precisa ficar abaixo de α. Aqui " + cmp + ".",
                nrej: "Como " + cmp + ", dados assim seriam raros demais se H₀ fosse verdadeira: H₀ é rejeitada.",
                prova: "Um teste nunca prova H₀. No máximo, ele não encontra evidência suficiente contra ela: não rejeitar é diferente de provar.",
                certeza: "O p-valor não é a chance de H₀ ser verdadeira. É a chance de ver dados tão extremos quanto esses supondo que H₀ é verdadeira." };
    return { q: "Num teste com nível de significância " + $("\\alpha = " + n(alpha)) + ", o p-valor deu " + $(n(pv, 3)) + ". O que se conclui?", v: cat, fmt: c => PV[c], d: { pv, alpha },
      ops: ["rej", "nrej", "prova", "certeza"].filter(c => c !== cat).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Compare o p-valor com o nível de significância: " + cmp + ".",
               pv < alpha ? "Ficou abaixo: dados tão extremos seriam raros se H₀ fosse verdadeira. Rejeita-se H₀."
                          : "Não ficou abaixo: dados assim não são raros sob H₀. Não se rejeita H₀, o que não prova que ela seja verdadeira."],
      x: "O p-valor é a chance de observar dados tão extremos quanto os seus <b>se</b> H₀ fosse verdadeira. Se essa chance fica abaixo do α combinado antes, a explicação “foi só acaso” fica pouco convincente, e H₀ é rejeitada." };
  } };

  G.zteste = { t: "Estatística z de um teste", f: (R, p) => {
    const mu0 = R.pick([100, 50, 70]), sd = R.pick([10, 15, 20]), m = R.pick([25, 100, 16, 36]), se = sd / Math.sqrt(m), z = R.pick([-2.5, -1.5, -1, 0.5, 1, 1.5, 2, 2.5, 3]), xb = mu0 + z * se;
    return { q: "H₀ diz que a média é " + mu0 + ". Uma amostra de " + m + " medidas (desvio padrão " + sd + ") deu média " + nt(xb) + ". Quanto vale " + $("z = \\dfrac{\\bar x - \\mu_0}{\\sigma/\\sqrt{n}}") + "?",
      v: z, d: { mu0, sd, m, xb },
      ops: [{ v: r2((xb - mu0) / sd), why: "esqueceu o √n",
              det: "Dividiu pelo desvio padrão de uma medida, " + sd + ". A média de " + m + " medidas varia menos: o denominador é " + $("\\sigma/\\sqrt{n} = " + n(se)) + "." },
            { v: r2((xb - mu0) / (sd / m)), why: "dividiu por n",
              det: "Usou " + $(sd + "/" + m) + " no denominador, dividindo por n. O erro padrão divide pela raiz: " + $(sd + "/\\sqrt{" + m + "} = " + n(se)) + "." },
            { v: r2(xb - mu0), why: "não dividiu pelo erro padrão",
              det: "É só a diferença, " + $(n(xb) + " - " + mu0 + " = " + n(xb - mu0)) + ". O z mede essa diferença em erros padrão: falta dividir por " + $(n(se)) + "." }],
      passos: ["Erro padrão: " + $("\\sigma/\\sqrt{n} = " + sd + "/\\sqrt{" + m + "} = " + sd + "/" + Math.sqrt(m) + " = " + n(se)) + ".",
               "Diferença até o valor de H₀: " + $(n(xb) + " - " + mu0 + " = " + n(xb - mu0)) + ".",
               "Divida: " + $("z = \\dfrac{" + n(xb - mu0) + "}{" + n(se) + "} = " + n(z)) + (Math.abs(z) > 1.96 ? ". Passa de 1,96: significativo a 5%." : ". Não passa de 1,96: não é significativo a 5%.")],
      x: "A estatística z mede a quantos erros padrão a média observada está do valor de H₀. Longe demais (mais de 1,96, a 5%) é improvável por acaso, e H₀ é rejeitada." };
  } };

  // ---------------- Máxima verossimilhança, viés e variância, comparar modelos ----------------
  G.mlebern = { t: "Máxima verossimilhança de uma moeda", f: (R, p) => {
    const m = R.pick([8, 10, 20, 25, 50]), h = R.int(1, m - 1);
    return { q: "Em " + m + " lançamentos saíram " + h + " caras. Qual é a estimativa de máxima verossimilhança de " + $("P(\\text{cara})") + "?", v: h / m, casas: 3, d: { m, h },
      ops: [{ v: (h + 1) / (m + 2), why: "usou a correção de Laplace, que não é a máxima verossimilhança",
              det: "É " + $("\\dfrac{" + h + " + 1}{" + m + " + 2}") + ", a correção de Laplace: soma uma cara e uma coroa imaginárias (um jeito bayesiano de suavizar). A máxima verossimilhança usa só os dados, " + $(h + "/" + m) + "." },
            { v: (m - h) / m, why: "pegou a proporção de coroas", det: "É a proporção de coroas, " + $((m - h) + "/" + m) + ". A pergunta pede a probabilidade de cara." },
            { v: 0.5, why: "supôs a moeda honesta",
              det: "Supor a moeda honesta ignora os dados. A máxima verossimilhança escolhe o valor de p que torna o resultado observado o mais provável." }],
      passos: ["A verossimilhança de " + h + " caras e " + (m - h) + " coroas é " + $("L(p) = p^{" + h + "}(1-p)^{" + (m - h) + "}") + ".",
               "Ela é máxima onde a derivada do log zera: " + $("\\dfrac{" + h + "}{p} - \\dfrac{" + (m - h) + "}{1 - p} = 0") + ", o que dá " + $("p = \\dfrac{" + h + "}{" + m + "}") + ".",
               "Resultado: " + $("\\hat p = " + h + "/" + m + " = " + n(h / m, 3)) + "."],
      x: "A estimativa de máxima verossimilhança escolhe o parâmetro que deixa os dados observados mais prováveis. Para uma moeda, isso é simplesmente a proporção de caras." };
  } };

  G.nll = { t: "Log-verossimilhança negativa (NLL)", f: (R, p) => {
    const ps = Array.from({ length: 3 }, () => R.pick([1, 0.5, 0.25, 0.8, 0.9, 0.1])), v = -sum(ps.map(ln)), pr = ps.reduce((a, b) => a * b, 1);
    return { q: "O modelo deu às respostas certas de 3 exemplos as probabilidades " + $(lista(ps)) + ". Quanto vale a NLL, " + $("-\\sum \\ln p_i") + "?", v, d: { ps },
      ops: [{ v: sum(ps.map(ln)), why: "esqueceu o sinal de menos",
              det: "Saiu negativo: faltou o sinal de menos. O log de uma probabilidade é negativo (ou zero), e o menos deixa a perda positiva." },
            { v: pr, why: "calculou a verossimilhança, sem log",
              det: "É o produto das probabilidades, " + $(n(pr, 3)) + ": a verossimilhança. A NLL tira o log de cada uma, soma e troca o sinal." },
            { v: 3 - sum(ps), why: "somou 1 − p em vez de usar o log",
              det: "Somou " + $("1 - p_i") + ". A perda usa o log, " + $("-\\ln p_i") + ", que pune muito mais as probabilidades baixas." }],
      passos: ["Tire o log natural de cada probabilidade: " + $(ps.map(x => "\\ln " + n(x) + " \\approx " + n(ln(x))).join(",\\quad ")) + ".",
               "Some e troque o sinal: " + $("-(" + ps.map(x => P(r2(ln(x)))).join(" + ") + ") \\approx " + n(v)) + "."],
      x: "A log-verossimilhança negativa é a perda que se minimiza ao treinar um classificador: cada exemplo custa " + $("-\\ln p") + " da classe certa. Probabilidade 1 custa zero; perto de zero, o custo dispara." };
  } };

  G.mlemu = { t: "Máxima verossimilhança da média", f: (R, p) => {
    const k = R.pick([4, 5]), xs = R.vec(k, 0, 12), m = media(xs), s = xs.slice().sort((a, b) => a - b);
    return { q: "Os dados " + $(lista(xs)) + " vieram de uma normal com desvio padrão conhecido. Qual " + $("\\mu") + " maximiza a verossimilhança?", v: m, d: { xs },
      ops: [{ v: mediana(xs), why: "pegou a mediana (ela minimiza o erro absoluto, não o quadrático)",
              det: "É a mediana, " + $(n(mediana(xs))) + ". Ela minimiza a soma dos erros absolutos; a verossimilhança da normal depende dos quadrados, e quem minimiza a soma dos quadrados é a média." },
            { v: (s[0] + s[k - 1]) / 2, why: "pegou o meio entre o menor e o maior",
              det: "É o meio entre o menor e o maior, " + $("(" + s[0] + " + " + s[k - 1] + ")/2") + ". Ele só olha as pontas; a verossimilhança usa todos os dados." },
            { v: sum(xs) / (k - 1), why: "dividiu por n − 1", det: "Dividiu a soma por " + (k - 1) + ". A média divide pela quantidade de valores, " + k + "." }],
      passos: ["Na normal, " + $("\\ln L(\\mu) = \\text{const} - \\dfrac{1}{2\\sigma^2}\\sum (x_i - \\mu)^2") + ": maximizar a verossimilhança é minimizar a soma dos quadrados dos desvios.",
               "Quem minimiza essa soma é a média: a derivada, " + $("-2\\sum (x_i - \\mu)") + ", zera em " + $("\\mu = \\bar x") + ".",
               "Média: " + $("\\dfrac{" + soma(xs) + "}{" + k + "} = " + n(m)) + "."],
      x: "Para dados de uma normal, a estimativa de máxima verossimilhança da média é a média amostral. É a mesma conta do erro quadrático: por isso treinar uma regressão com MSE equivale a supor ruído normal." };
  } };

  G.biasvar = { t: "Erro = viés² + variância + ruído", f: (R, p) => {
    const b = R.pick([0.5, 1, 1.5, 2]), va = R.pick([0.5, 1, 2, 3]), ru = R.pick([0.25, 0.5, 1]), v = b * b + va + ru;
    return { q: "Um modelo tem viés " + nt(b) + ", variância " + nt(va) + " e ruído irredutível " + nt(ru) + ". Qual é o erro quadrático esperado?", v, d: { b, va, ru },
      ops: [{ v: b + va + ru, why: "esqueceu de elevar o viés ao quadrado",
              det: "Somou o viés sem elevar ao quadrado: " + $(n(b) + " + " + n(va) + " + " + n(ru)) + ". O viés entra ao quadrado, " + $(n(b) + "^2 = " + n(b * b)) + "." },
            { v: b * b + va, why: "esqueceu o ruído", det: "Faltou o ruído irredutível, " + $(n(ru)) + ": ele sempre entra no erro, por melhor que seja o modelo." },
            { v: (b + va) * (b + va), why: "elevou a soma ao quadrado",
              det: "Elevou a soma do viés com a variância ao quadrado. Só o viés vai ao quadrado; a variância e o ruído entram como estão." },
            { v: b * b + ru, why: "esqueceu a variância", det: "Faltou a variância, " + $(n(va)) + ": o quanto o modelo muda de um conjunto de treino para outro." },
            { v: va + ru, why: "esqueceu o viés", det: "Faltou o viés ao quadrado, " + $(n(b * b)) + ": o erro sistemático do modelo." }],
      passos: ["Decomposição do erro esperado: viés² + variância + ruído.",
               "Viés ao quadrado: " + $(n(b) + "^2 = " + n(b * b)) + ".",
               "Some as três partes: " + $(n(b * b) + " + " + n(va) + " + " + n(ru) + " = " + n(v)) + "."],
      x: "O erro de um modelo tem três fontes: viés (erro sistemático, de modelo simples demais), variância (sensibilidade ao conjunto de treino, de modelo complexo demais) e ruído (que nenhum modelo remove). Diminuir um costuma aumentar o outro." };
  } };

  const DIAG = { under: "Underfitting (viés alto): o modelo é simples demais", over: "Overfitting (variância alta): o modelo decorou o treino",
                 bom: "Bom ajuste: erros baixos e parecidos", dados: "Os dados de validação estão errados" };
  G.diagfit = { t: "Diagnóstico pelo erro de treino e validação", f: (R, p) => {
    const cat = R.pick(["under", "over", "bom"]);
    const tr = cat === "under" ? R.int(28, 40) : cat === "over" ? R.int(1, 5) : R.int(3, 8);
    const va = cat === "over" ? tr + R.int(15, 30) : tr + R.int(1, 3), gap = va - tr;
    const W = { under: "o treino teria erro alto", over: "a validação teria erro bem maior que o treino",
                bom: cat === "under" ? "o treino já erra muito" : "a validação erra muito mais", dados: "nada aponta para os dados" };
    const D = { under: "Underfitting aparece como erro alto já no treino: o modelo não aprende nem os exemplos que viu. Aqui o treino erra só " + tr + "%.",
                over: "Overfitting aparece como erro baixo no treino e bem maior na validação. Aqui a diferença é de " + gap + (gap === 1 ? " ponto" : " pontos") + (cat === "under" ? ", e o treino já erra muito." : ", pequena."),
                bom: cat === "under" ? "Bom ajuste exige erros baixos. Aqui o treino já erra " + tr + "%." : "Bom ajuste exige erros parecidos. Aqui a validação erra " + gap + " pontos a mais que o treino.",
                dados: "Os números seguem o padrão clássico de " + (cat === "under" ? "underfitting" : cat === "over" ? "overfitting" : "um bom ajuste") + ". Não há sinal de problema nos dados de validação." };
    return { q: "Erro no treino: " + tr + "%. Erro na validação: " + va + "%. Qual é o diagnóstico mais provável?", v: cat, fmt: c => DIAG[c], d: { tr, va },
      ops: ["under", "over", "bom", "dados"].filter(c => c !== cat).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Olhe o erro de treino: " + tr + "%. " + (cat === "under" ? "Alto: o modelo erra até nos exemplos que viu." : "Baixo: o modelo aprendeu os exemplos que viu."),
               "Compare com a validação: " + va + "%, uma diferença de " + gap + (gap === 1 ? " ponto" : " pontos") + ". " + (cat === "over" ? "Grande: o desempenho não se repete em dados novos." : "Pequena: o desempenho se repete em dados novos."),
               cat === "under" ? "Erro alto nos dois: underfitting (viés alto). Use um modelo maior ou mais atributos."
               : cat === "over" ? "Treino bom e validação ruim: overfitting (variância alta). Use regularização, mais dados ou early stopping."
               : "Erros baixos e próximos: bom ajuste. O modelo generaliza bem."],
      x: "Os dois erros juntos contam a história: erro alto no treino indica viés (modelo simples demais); erro baixo no treino e alto na validação indica variância (o modelo decorou). O ideal são os dois baixos e próximos." };
  } };

  G.amostrasn = { t: "Quantas perguntas de teste são necessárias", f: (R, p) => {
    const pr = R.pick([0.5, 0.8, 0.9, 0.7]), d = R.pick([0.02, 0.05, 0.1]), v = 16 * pr * (1 - pr) / (d * d), vb = pr * (1 - pr);
    return { q: "Para detectar uma diferença de " + nt(d * 100) + " pontos percentuais entre dois modelos com acurácia perto de " + nt(pr * 100) + "%, use " + $("n \\approx 16\\,p(1-p)/d^2") + ". Quantas perguntas são necessárias?",
      v, fmt: x => milhar(x) + " perguntas", d: { pr, d },
      ops: [{ v: 16 * pr * (1 - pr) / d, why: "esqueceu de elevar d ao quadrado",
              det: "Dividiu por " + $("d = " + n(d)) + " sem elevar ao quadrado. É o " + $("d^2 = " + n(d * d, 4)) + " no denominador que faz diferenças pequenas exigirem tantas perguntas." },
            { v: 16 * pr / (d * d), why: "usou p em vez de p(1 − p)",
              det: "Usou só " + $("p = " + n(pr)) + " no lugar de " + $("p(1 - p) = " + n(vb, 2)) + ". O " + $("p(1-p)") + " é a variância de um acerto ou erro." },
            { v: 16 / (d * d), why: "esqueceu o p(1 − p)",
              det: "Faltou o " + $("p(1 - p) = " + n(vb, 2)) + ". Com ele a conta fica bem menor, porque a variância de um acerto ou erro é no máximo 0,25." }],
      passos: ["Variância de um acerto ou erro: " + $("p(1-p) = " + n(pr) + "\\cdot " + n(r2(1 - pr)) + " = " + n(vb, 2)) + ".",
               "Quadrado da diferença: " + $(n(d) + "^2 = " + n(d * d, 4)) + ".",
               "Junte: " + $("n \\approx \\dfrac{16 \\cdot " + n(vb, 2) + "}{" + n(d * d, 4) + "} = " + milhar(v)) + " perguntas."],
      x: "Para separar dois modelos parecidos, o teste precisa de muitas perguntas: o número cresce com " + $("1/d^2") + ", então dividir a diferença por 2 exige 4 vezes mais perguntas. Comparar modelos em benchmarks pequenos engana." };
  } };

  const ICD = { pos: "A diferença é real: o modelo B é melhor", neg: "A diferença é real: o modelo A é melhor", acaso: "Pode ser acaso: o intervalo contém o zero",
                media: "B é melhor, porque o centro do intervalo é positivo" };
  G.icdiff = { t: "Bootstrap: a diferença é real?", f: (R, p) => {
    const tipo = R.pick(["pos", "neg", "acaso", "acaso"]);
    let lo, hi; if (tipo === "pos") { lo = R.int(1, 15) / 10; hi = lo + R.int(5, 40) / 10; } else if (tipo === "neg") { hi = -R.int(1, 15) / 10; lo = hi - R.int(5, 40) / 10; }
    else { lo = -R.int(2, 20) / 10; hi = R.int(5, 30) / 10; }
    const faixa = "de " + $(n(lo)) + " a " + $(n(hi));
    const W = { pos: tipo === "neg" ? "o intervalo está abaixo de zero" : "o intervalo contém o zero", neg: tipo === "pos" ? "o intervalo está acima de zero" : "o intervalo contém o zero",
                acaso: "o zero está fora do intervalo", media: "o que importa é o intervalo inteiro, e não o centro" };
    const D = { pos: tipo === "neg" ? "O intervalo inteiro é negativo (" + faixa + "): B − A é menor que zero, então o melhor é o A."
                                    : "O intervalo vai " + faixa + " e contém o zero: não dá para afirmar que B é melhor.",
                neg: tipo === "pos" ? "O intervalo inteiro é positivo (" + faixa + "): B − A é maior que zero, então o melhor é o B."
                                    : "O intervalo vai " + faixa + " e contém o zero: não dá para afirmar que A é melhor.",
                acaso: "Para ser acaso, o zero precisaria estar dentro do intervalo. Aqui ele vai " + faixa + ", todo do mesmo lado do zero.",
                media: tipo === "acaso" ? "O centro positivo não basta: o intervalo inteiro precisaria ficar acima de zero. Como ele contém o zero, a diferença pode ser acaso."
                     : tipo === "pos" ? "A conclusão (B é melhor) até bate, mas o motivo não: o que garante é o intervalo inteiro acima de zero, e não o centro."
                     : "O centro nem é positivo: o intervalo inteiro está abaixo de zero, e o melhor é o A." };
    return { q: "No bootstrap pareado, o intervalo de 95% para (acurácia de B − acurácia de A) deu " + $("[" + n(lo) + ";\\ " + n(hi) + "]") + " pontos percentuais. O que concluir?",
      v: tipo, fmt: c => ICD[c], d: { lo, hi },
      ops: ["pos", "neg", "acaso", "media"].filter(c => c !== tipo).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Veja onde está o zero: o intervalo vai " + faixa + ".",
               tipo === "acaso" ? "O zero está dentro: uma diferença zero (modelos iguais) é plausível. Não dá para descartar o acaso."
                                : "O intervalo inteiro está " + (tipo === "pos" ? "acima" : "abaixo") + " de zero: o modelo " + (tipo === "pos" ? "B" : "A") + " é melhor em quase todos os sorteios do bootstrap."],
      x: "No bootstrap, os dados de teste são reamostrados muitas vezes para ver quanto a diferença varia. Se o intervalo de 95% contém o zero, a diferença observada pode ser só sorte do conjunto de teste." };
  } };

  G.acuraciase = { t: "Margem de erro de uma acurácia", f: (R, p) => {
    const [pr, m] = R.pick([[0.9, 100], [0.8, 400], [0.5, 100], [0.9, 400], [0.5, 400], [0.8, 100], [0.5, 2500]]), se = Math.sqrt(pr * (1 - pr) / m), v = 200 * se, va = pr * (1 - pr) / m;
    return { q: "Um modelo acertou " + nt(pr * 100) + "% de " + m + " perguntas. Qual é a margem de erro de 95% (≈ 2 erros padrão), em pontos percentuais?", v, fmt: x => "± " + nt(x, 2) + " pontos percentuais", d: { pr, m },
      ops: [{ v: 100 * se, why: "esqueceu o fator 2 (≈ 1,96)", det: "É um erro padrão só, " + nt(100 * se, 2) + " pontos. A margem de 95% usa cerca de 2 erros padrão." },
            { v: 200 * pr * (1 - pr) / m, why: "esqueceu a raiz",
              det: "Faltou a raiz: " + $("\\dfrac{p(1-p)}{n}") + " é a variância da acurácia, e o erro padrão é a raiz dela." },
            { v: 200 * Math.sqrt(pr / m), why: "usou p em vez de p(1 − p)",
              det: "Usou " + $("p") + " no lugar de " + $("p(1-p)") + ". A variância de um acerto ou erro é " + $("p(1-p)") + "." }],
      passos: ["Variância da acurácia: " + $("\\dfrac{p(1-p)}{n} = \\dfrac{" + n(pr) + "\\cdot " + n(r2(1 - pr)) + "}{" + m + "} = " + n(va, 5)) + ".",
               "Erro padrão, a raiz: " + $("\\sqrt{" + n(va, 5) + "} = " + n(se, 3)) + ".",
               "Margem de 95%: " + $("2 \\cdot " + n(se, 3) + " = " + n(2 * se, 3)) + ", ou seja, ± " + nt(v, 2) + " pontos percentuais."],
      x: "Acurácia medida em poucas perguntas tem margem de erro grande: com 100 perguntas, uma acurácia de 90% vale algo como 90 ± 6 pontos. Diferenças menores que a margem podem ser só sorte." };
  } };

  // ---------------- Teoria da informação ----------------
  const DIST = [[0.5, 0.5], [0.5, 0.25, 0.25], [0.25, 0.25, 0.25, 0.25], [0.5, 0.25, 0.125, 0.125], [0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125], [0.5, 0.125, 0.125, 0.125, 0.125], [0.25, 0.25, 0.5]];
  G.entropia = { t: "Entropia de Shannon", f: (R, p) => {
    const ps = R.shuffle(R.pick(DIST)), H = -sum(ps.map(x => x * lg2(x))), k = ps.length;
    const uni = Array.from(new Set(ps)).sort((a, b) => b - a), cnt = u => ps.filter(x => x === u).length;
    const Hn = -sum(ps.map(x => x * ln(x))), Su = sum(ps.map(x => -lg2(x)));
    return { q: "Qual é a entropia, em bits, da distribuição " + $(lista(ps)) + "?", v: H, casas: 3, d: { ps },
      ops: [{ v: -H, why: "esqueceu o sinal de menos",
              det: "Saiu negativo: faltou o sinal de menos. O log de uma probabilidade é negativo, e o menos da fórmula deixa a entropia positiva." },
            { v: lg2(k), why: "usou o máximo, como se fosse uniforme",
              det: "É " + $("\\log_2 " + k + " = " + n(lg2(k), 3)) + ", a entropia máxima, que só vale para a distribuição uniforme. Aqui as probabilidades são diferentes, e a entropia fica menor." },
            { v: k, why: "contou os resultados",
              det: "É o número de resultados, " + k + ". A entropia mede bits de incerteza; com " + k + " resultados, o máximo seria " + $("\\log_2 " + k + " = " + n(lg2(k), 3)) + "." },
            { v: Hn, why: "usou log natural (nats)", det: "Usou log natural e deu a entropia em nats, " + $(n(Hn, 3)) + ". Em bits, o log é na base 2." },
            { v: Su, why: "somou as surpresas sem pesar",
              det: "Somou as surpresas " + $("-\\log_2 p_i") + " sem pesar pelas probabilidades. A entropia é a surpresa média: cada termo vai vezes " + $("p_i") + "." }],
      passos: ["Surpresa de cada resultado, " + $("-\\log_2 p") + ": " + $(uni.map(u => "-\\log_2 " + n(u, 3) + " = " + n(-lg2(u))).join(",\\quad ")) + ".",
               "Pese cada surpresa pela sua probabilidade e some" + (uni.length < k ? " (valores iguais agrupados)" : "") + ": " +
               $(uni.map(u => (cnt(u) > 1 ? cnt(u) + "\\cdot " : "") + n(u, 3) + "\\cdot " + n(-lg2(u))).join(" + ") + " = " + n(H, 3)) + " bits."],
      x: "A entropia é a surpresa média de uma distribuição: quantos bits, em média, são precisos para dizer qual resultado saiu. Ela é máxima quando tudo é igualmente provável e zero quando o resultado é certo." };
  } };

  G.surpresa = { t: "Surpresa (autoinformação)", f: (R, p) => {
    const k = R.int(1, 10), den = Math.pow(2, k);
    return { q: "Um evento tem probabilidade " + $("\\tfrac{1}{" + den + "}") + ". Quanto vale a surpresa " + $("I = -\\log_2 p") + ", em bits?", v: k, d: { den },
      ops: [{ v: -k, why: "esqueceu o sinal de menos",
              det: "Saiu negativo: " + $("\\log_2 \\tfrac{1}{" + den + "} = -" + k) + ", e o sinal de menos da fórmula deixa a surpresa positiva." },
            { v: den, why: "deu 1/p, sem o log", det: "É " + $("1/p = " + den) + ", sem o log. A surpresa é o log disso: " + $("\\log_2 " + den + " = " + k) + "." },
            { v: r2(k * Math.log(2)), why: "usou log natural (nats)", det: "Usou log natural: " + $("\\ln " + den + " \\approx " + n(r2(k * Math.log(2)))) + " nats. Em bits, a base é 2." }],
      passos: ["Use a regra do log para tirar a fração: " + $("-\\log_2 \\tfrac{1}{" + den + "} = \\log_2 " + den) + ".",
               "2 elevado a quanto dá " + den + "? " + $("2^{" + k + "} = " + den) + ", então a surpresa é " + $(String(k)) + (k === 1 ? " bit." : " bits.")],
      x: "A surpresa mede o quanto um evento é inesperado: " + $("-\\log_2 p") + ". Evento certo (p = 1) não surpreende; cada vez que a probabilidade cai pela metade, a surpresa sobe 1 bit." };
  } };

  G.entmax = { t: "Entropia máxima", f: (R, p) => {
    const k = R.pick([2, 4, 8, 16, 32, 64, 256, 1024]), L = lg2(k);
    return { q: "Há " + k + " resultados igualmente prováveis. Qual é a entropia, em bits?", v: lg2(k), d: { k },
      ops: [{ v: k, why: "deu o número de resultados",
              det: "É o número de resultados. A entropia conta bits: " + $("\\log_2 " + k) + ", o número de perguntas de sim ou não para descobrir o resultado." },
            { v: k / 2, why: "dividiu por 2 em vez de tirar o log",
              det: "É " + $(k + "/2") + ": dividir por 2 não é tirar o log. O " + $("\\log_2") + " conta quantas vezes é preciso dividir por 2 até chegar a 1." },
            { v: r2(Math.log(k)), why: "usou log natural (nats), não bits", det: "Usou log natural: " + $("\\ln " + k + " \\approx " + n(r2(Math.log(k)))) + " nats. Em bits, a base é 2." },
            { v: r2(Math.log10(k)), why: "usou log na base 10", det: "Usou log na base 10: " + $("\\log_{10} " + k + " \\approx " + n(r2(Math.log10(k)))) + ". Em bits, a base é 2." }],
      passos: ["Cada resultado tem " + $("p = 1/" + k) + ", e todos têm a mesma surpresa: " + $("-\\log_2 \\tfrac{1}{" + k + "} = \\log_2 " + k) + ".",
               "A média de valores iguais é o próprio valor: " + $("H = \\log_2 " + k + " = " + L) + " bits, porque " + $("2^{" + L + "} = " + k) + "."],
      x: "Com k resultados, a entropia é no máximo " + $("\\log_2 k") + " bits, e esse máximo só acontece quando todos são igualmente prováveis. É o número de perguntas de sim ou não para identificar um resultado." };
  } };

  G.softmax = { t: "Softmax", f: (R, p) => {
    let z; do { z = [R.int(0, 4), R.int(0, 4), R.int(0, 4)]; } while (z.filter(x => x === Math.max(...z)).length > 1 || sum(z) === 0);
    const i = z.indexOf(Math.max(...z)), ex = z.map(Math.exp), v = ex[i] / sum(ex);
    return { q: "Os logits de 3 classes são " + $("z = " + V(z)) + ". Qual é a probabilidade da classe " + (i + 1) + " depois da softmax?", v, d: { z, i },
      ops: [{ v: z[i] / sum(z), why: "dividiu os logits sem exponenciar",
              det: "É " + $("\\dfrac{" + z[i] + "}{" + sum(z) + "}") + ": os logits foram divididos sem exponenciar. A softmax aplica " + $("e^{z}") + " antes, o que deixa tudo positivo e aumenta a vantagem do maior." },
            { v: 1 / 3, why: "achou que fica uniforme",
              det: "Ficaria uniforme só se os três logits fossem iguais. Aqui o " + z[i] + " é o maior, então a classe " + (i + 1) + " fica com mais de 1/3." },
            { v: r2(ex[i]), why: "não dividiu pela soma",
              det: "É " + $("e^{" + z[i] + "} \\approx " + n(ex[i])) + ": faltou dividir pela soma das exponenciais, " + $(n(sum(ex))) + ". Sem isso, não é uma probabilidade." }],
      passos: ["Exponencie cada logit: " + $(z.map(x => "e^{" + x + "} \\approx " + n(Math.exp(x))).join(",\\quad ")) + ".",
               "Some as exponenciais: " + $(ex.map(x => n(x)).join(" + ") + " \\approx " + n(sum(ex))) + ".",
               "Divida a da classe " + (i + 1) + " pela soma: " + $("\\dfrac{" + n(ex[i]) + "}{" + n(sum(ex)) + "} \\approx " + n(v)) + "."],
      x: "A softmax transforma logits em probabilidades: exponencia (tudo fica positivo) e divide pela soma (tudo soma 1). Cada 1 a mais num logit multiplica a chance daquela classe por " + $("e \\approx 2{,}72") + " em relação às outras." };
  } };

  G.ce = { t: "Entropia cruzada de um exemplo", f: (R, p) => {
    const pr = R.pick([0.5, 0.25, 0.1, 0.9, 0.8, 0.6, 0.05]);
    return { q: "O modelo deu probabilidade " + nt(pr) + " à classe certa. Quanto vale a perda de entropia cruzada " + $("-\\ln p") + " desse exemplo?", v: -ln(pr), d: { pr },
      ops: [{ v: 1 - pr, why: "usou 1 − p, sem o log",
              det: "É " + $("1 - " + n(pr) + " = " + n(1 - pr)) + ". A entropia cruzada usa o log, " + $("-\\ln p") + ", que pune muito mais as probabilidades baixas." },
            { v: r2(-lg2(pr)), why: "usou log na base 2 (o PyTorch usa ln)",
              det: "Usou log na base 2 (o resultado sai em bits). A perda das bibliotecas, como a do PyTorch, usa log natural: " + $("-\\ln " + n(pr)) + "." },
            { v: r2(ln(pr)), why: "esqueceu o sinal de menos",
              det: "Saiu negativo: faltou o sinal de menos. Como " + $("\\ln p") + " é negativo para " + $("p \\lt 1") + ", o menos deixa a perda positiva." }],
      passos: ["A perda de um exemplo é " + $("-\\ln p") + ", com p a probabilidade dada à classe certa.",
               "Calcule: " + $("\\ln " + n(pr) + " \\approx " + n(ln(pr))) + ", então " + $("-\\ln " + n(pr) + " \\approx " + n(-ln(pr))) + "."],
      x: "A entropia cruzada cobra caro por dar probabilidade baixa à resposta certa: " + $("-\\ln 0{,}9 \\approx 0{,}11") + ", mas " + $("-\\ln 0{,}05 \\approx 3") + ". É a perda padrão da classificação." };
  } };

  G.cegrad = { t: "Gradiente de softmax + entropia cruzada", f: (R, p) => {
    const ps = partes(R, 3, 10).map(x => x / 10), c = R.int(0, 2), y = [0, 1, 2].map(j => (j === c ? 1 : 0)), g = ps.map((x, j) => r2(x - y[j]));
    return { q: "Depois da softmax, as probabilidades são " + $("p = " + V(ps)) + " e a classe certa é a " + (c + 1) + "ª. Qual é o gradiente da perda em relação aos logits?", v: g, d: { ps, c },
      ops: [{ v: g.map(x => -x), why: "fez y − p",
              det: "O sinal saiu trocado: fez " + $("y - p") + ". O gradiente é " + $("p - y") + ": positivo nas classes erradas (para o logit delas descer) e negativo na certa (para subir)." },
            { v: ps.slice(), why: "esqueceu de subtrair y",
              det: "É o próprio " + $("p") + ": faltou subtrair o one-hot " + $("y = " + V(y)) + ". Na classe certa, sobra " + $(n(ps[c]) + " - 1 = " + n(g[c])) + "." },
            { v: ps.map((x, j) => (j === c ? r2(x - 1) : 0)), why: "mexeu só na classe certa",
              det: "Só a classe certa mudou. As outras também recebem gradiente, o valor delas em " + $("p") + ", porque ali " + $("y = 0") + "." }],
      passos: ["O one-hot da classe certa: " + $("y = " + V(y)) + ".",
               "Com softmax e entropia cruzada juntas, o gradiente nos logits é " + $("p - y") + ".",
               "Subtraia posição por posição: " + $(V(ps) + " - " + V(y) + " = " + V(g)) + "."],
      x: "O gradiente da softmax com entropia cruzada é simples: " + $("p - y") + ". Na classe certa ele é negativo (a descida aumenta o logit dela); nas outras, é positivo e proporcional à probabilidade que elas tiraram da certa." };
  } };

  G.kl = { t: "Divergência KL", f: (R, p) => {
    const k = R.int(2, 3); let Pd, Qd;
    do { Pd = partes(R, k, 10).map(x => x / 10); Qd = partes(R, k, 10).map(x => x / 10); } while (Pd.every((x, i) => x === Qd[i]));
    const kl = (a, b) => sum(a.map((x, i) => x * lg2(x / b[i]))), v = kl(Pd, Qd), hpq = -sum(Pd.map((x, i) => x * lg2(Qd[i]))), lr = Pd.map((x, i) => lg2(x / Qd[i]));
    return { q: "Calcule " + $("D_{KL}(P \\parallel Q) = \\sum p_i \\log_2 \\dfrac{p_i}{q_i}") + " para " + $("P = " + V(Pd)) + " e " + $("Q = " + V(Qd)) + ".", v, casas: 3, d: { P: Pd, Q: Qd },
      ops: [{ v: kl(Qd, Pd), why: "inverteu P e Q (a KL não é simétrica)",
              det: "É " + $("D_{KL}(Q \\parallel P) \\approx " + n(kl(Qd, Pd), 3)) + ": P e Q trocados. A KL não é simétrica: os pesos vêm de P, e a razão é " + $("p_i/q_i") + "." },
            { v: hpq, why: "calculou a entropia cruzada H(P, Q)",
              det: "É a entropia cruzada, " + $("H(P, Q) = -\\sum p_i \\log_2 q_i \\approx " + n(hpq, 3)) + ". A KL é ela menos a entropia de P." },
            { v: 0, why: "achou que dá zero", det: "A KL só dá zero quando P = Q. Aqui as distribuições são diferentes, e a KL é positiva." }],
      passos: ["Log de cada razão " + $("p_i/q_i") + ": " + $(Pd.map((x, i) => "\\log_2 \\tfrac{" + n(x) + "}{" + n(Qd[i]) + "} \\approx " + n(lr[i], 3)).join(",\\quad ")) + ".",
               "Pese cada log pela " + $("p_i") + " e some: " + $(Pd.map((x, i) => n(x) + "\\cdot " + P3(lr[i])).join(" + ") + " \\approx " + n(v, 3)) + " bits."],
      x: "A divergência KL mede quantos bits a mais se gasta ao usar Q para descrever dados que vêm de P. Ela é sempre ≥ 0, só zera quando P = Q e não é simétrica." };
  } };

  G.ceent = { t: "Entropia cruzada = entropia + KL", f: (R, p) => {
    const HP = R.pick([0.8, 1, 1.5, 2]), KL = R.pick([0.1, 0.2, 0.3, 0.5]), HPQ = HP + KL;
    return { q: "A entropia de P é " + nt(HP) + " bits e a entropia cruzada " + $("H(P, Q)") + " é " + nt(HPQ) + " bits. Quanto vale " + $("D_{KL}(P \\parallel Q)") + "?", v: KL, d: { HP, HPQ },
      ops: [{ v: HP + HPQ, why: "somou",
              det: "Somou as duas: " + $(n(HP) + " + " + n(HPQ)) + ". A entropia cruzada já contém a entropia, " + $("H(P, Q) = H(P) + D_{KL}") + ", então a KL é a diferença." },
            { v: r2(HPQ / HP), why: "dividiu", det: "Dividiu: " + $(n(HPQ) + "/" + n(HP)) + ". A relação é de soma: a KL é o que a entropia cruzada tem a mais que a entropia." },
            { v: -KL, why: "subtraiu na ordem errada",
              det: "Saiu negativo: a subtração está invertida. A KL nunca é negativa, porque a entropia cruzada é sempre maior ou igual à entropia." }],
      passos: ["Relação: " + $("H(P, Q) = H(P) + D_{KL}(P \\parallel Q)") + ".",
               "Isole a KL: " + $("D_{KL} = H(P, Q) - H(P) = " + n(HPQ) + " - " + n(HP) + " = " + n(KL)) + " bits."],
      x: "A entropia cruzada é a entropia dos dados mais o custo extra de usar o modelo Q no lugar da distribuição verdadeira P. Como H(P) é fixa, minimizar a entropia cruzada é o mesmo que minimizar a KL." };
  } };

  // ---------------- Funções de perda ----------------
  const erros = R => { const y = R.vec(4, 0, 10); let e; do { e = R.vec(4, -3, 3); } while (e.every(x => x === 0)); return { y, yh: y.map((v, i) => v + e[i]), e }; };
  G.mse = { t: "Erro quadrático médio (MSE)", f: (R, p) => {
    const { y, yh, e } = erros(R), mse = media(e.map(x => x * x)), q2 = e.map(x => x * x), mae = media(e.map(Math.abs));
    return { q: "Alvos " + $("y = " + V(y)) + " e previsões " + $("\\hat y = " + V(yh)) + ". Quanto vale o MSE?", v: mse, d: { y, yh },
      ops: [{ v: mae, why: "calculou o MAE", det: "É o MAE, a média dos módulos: " + $(n(mae)) + ". O MSE eleva cada erro ao quadrado antes da média." },
            { v: sum(q2), why: "esqueceu de dividir por n", det: "É a soma dos quadrados, " + $(String(sum(q2))) + ": faltou dividir por " + $("n = 4") + "." },
            { v: r2(Math.sqrt(mse)), why: "tirou a raiz (isso é o RMSE)", det: "É o RMSE, a raiz do MSE: " + $("\\sqrt{" + n(mse) + "} \\approx " + n(r2(Math.sqrt(mse)))) + ". O MSE é antes da raiz." }],
      passos: ["Erros, previsão menos alvo: " + $("\\hat y - y = " + V(e)) + ".",
               "Eleve ao quadrado: " + $(V(q2)) + ".",
               "Tire a média: " + $("\\dfrac{" + soma(q2) + "}{4} = " + n(mse)) + "."],
      x: "O MSE eleva os erros ao quadrado: erros grandes pesam muito mais que os pequenos, e o sinal não importa. É a perda padrão da regressão." };
  } };

  G.mae = { t: "Erro absoluto médio (MAE)", f: (R, p) => {
    const { y, yh, e } = erros(R), mae = media(e.map(Math.abs)), ab = e.map(Math.abs), mse = media(e.map(x => x * x));
    return { q: "Alvos " + $("y = " + V(y)) + " e previsões " + $("\\hat y = " + V(yh)) + ". Quanto vale o MAE?", v: mae, d: { y, yh },
      ops: [{ v: mse, why: "elevou ao quadrado (MSE)", det: "É o MSE: os erros foram elevados ao quadrado. O MAE usa o módulo, " + $("|e_i|") + "." },
            { v: Math.abs(media(e)), why: "fez a média com sinal: os erros se cancelam",
              det: "Fez a média dos erros com sinal, e os positivos cancelaram os negativos: " + $("|" + n(media(e)) + "|") + ". O MAE tira o módulo de cada erro antes." },
            { v: sum(ab), why: "esqueceu de dividir por n", det: "É a soma dos módulos, " + $(String(sum(ab))) + ": faltou dividir por " + $("n = 4") + "." },
            { v: Math.sqrt(mse), why: "calculou o RMSE", det: "É o RMSE, a raiz do MSE: " + $("\\sqrt{" + n(mse) + "}") + ". O MAE não eleva nada ao quadrado: é a média dos módulos." }],
      passos: ["Erros, previsão menos alvo: " + $("\\hat y - y = " + V(e)) + ".",
               "Tire o módulo: " + $(V(ab)) + ".",
               "Tire a média: " + $("\\dfrac{" + soma(ab) + "}{4} = " + n(mae)) + "."],
      x: "O MAE é a distância média entre previsão e alvo. Ao contrário do MSE, ele pesa todos os erros na mesma proporção, por isso é menos sensível a outliers." };
  } };

  G.huber = { t: "Perda de Huber", f: (R, p) => {
    const r = R.pick([0.5, -0.5, 0.2, 2, -3, 4, 1.5, -2.5]), a = Math.abs(r), v = a <= 1 ? 0.5 * r * r : a - 0.5;
    return { q: "Com " + $("\\delta = 1") + ", quanto vale a perda de Huber para um erro de " + $(n(r)) + "?", v, casas: 3, d: { r },
      ops: [{ v: 0.5 * r * r, why: "usou a parte quadrática mesmo com erro grande",
              det: "Usou a parte quadrática, " + $("\\tfrac{1}{2}r^2 = " + n(0.5 * r * r, 3)) + ", mas o erro é grande (" + $("|r| = " + n(a) + " > 1") + "). Acima de " + $("\\delta") + ", a Huber é linear." },
            { v: a - 0.5, why: "usou a parte linear mesmo com erro pequeno",
              det: "Usou a parte linear, " + $(n(a) + " - 0{,}5") + ", mas o erro é pequeno (" + $("|r| \\leq 1") + "). Até " + $("\\delta") + ", a Huber é quadrática." },
            { v: a, why: "usou o erro absoluto puro",
              det: "É o erro absoluto puro, " + $(n(a)) + ". A Huber suaviza: é quadrática perto do zero e, longe dele, linear com um desconto de " + $("\\tfrac{1}{2}\\delta") + "." },
            { v: r * r, why: "usou o quadrado sem o ½", det: "É o quadrado sem o ½: " + $(n(r * r, 3)) + ". A parte quadrática da Huber é " + $("\\tfrac{1}{2}r^2") + "." }],
      passos: ["Compare o tamanho do erro com " + $("\\delta = 1") + ": " + $("|r| = " + n(a) + (a <= 1 ? " \\leq 1" : " > 1")) + ".",
               a <= 1 ? "Erro pequeno: use a parte quadrática, " + $("\\tfrac{1}{2}r^2 = \\tfrac{1}{2}\\cdot " + P(r) + "^2 = " + n(v, 3)) + "."
                      : "Erro grande: use a parte linear, " + $("\\delta(|r| - \\tfrac{1}{2}\\delta) = " + n(a) + " - 0{,}5 = " + n(v, 3)) + "."],
      x: "A perda de Huber junta o melhor do MSE e do MAE: quadrática para erros pequenos (gradiente suave perto do zero) e linear para erros grandes (um outlier não domina o gradiente)." };
  } };
})();
"""
