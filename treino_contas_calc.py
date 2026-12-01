# -*- coding: utf-8 -*-
"""
Geradores de conta do Treino: Matemática, Módulo 1 do site (Fundamentos: funções, logaritmos, notação e distâncias)
e Módulo 3 (Cálculo: limites, derivadas, regra da cadeia, gradiente, descida do gradiente e otimizadores).

Mesmo formato de treino_contas.py (que define as ferramentas TR.H usadas aqui), com a explicação detalhada:
passos (o passo a passo com os números sorteados), x (a ideia) e det em cada errada (o erro explicado).
As respostas são refeitas com o NumPy em treino_checagem.py.
"""

TR_GEN_JS = r"""
// =================== TREINO: geradores de conta (Fundamentos e Cálculo) ===================
(() => {
  const G = TR.GEN;
  const { n, V, M, N1, P, nt, $, dot, sum, sub, mul, r2, nrm, prods, soma, li, signed, lin } = TR.H;
  const P3 = x => (x < 0 ? "(" + n(x, 3) + ")" : n(x, 3));
  const sg = k => (k < 0 ? "- " + n(-k) : "+ " + n(k));                 // "+ 3" / "- 2"
  const aff = (a, b, v) => lin([a], [v || "x"]) + (b ? " " + sg(b) : "");   // "2x - 3"
  // polinômio em LaTeX a partir dos coeficientes (do maior grau para o menor)
  const poly = (cs, v) => {
    v = v || "x"; const g = cs.length - 1; let s = "";
    cs.forEach((c, i) => {
      if (!c) return;
      const e = g - i, ab = Math.abs(c), coef = ab === 1 && e > 0 ? "" : n(ab);
      const t = coef + (e === 0 ? "" : e === 1 ? v : v + "^{" + e + "}");
      s += s ? (c < 0 ? " - " : " + ") + t : (c < 0 ? "-" : "") + t;
    });
    return s || "0";
  };
  const pval = (cs, x) => cs.reduce((a, c) => a * x + c, 0);
  const pder = cs => cs.slice(0, -1).map((c, i) => c * (cs.length - 1 - i));
  const termo = (c, e) => (e === 0 ? n(c) : (c === 1 ? "" : c === -1 ? "-" : n(c)) + (e === 1 ? "x" : "x^{" + e + "}"));
  const sci = x => { if (x === 0) return "0"; const e = Math.floor(Math.log10(Math.abs(x))), m = x / Math.pow(10, e);
    return n(Math.round(m * 10) / 10, 1) + " \\times 10^{" + e + "}"; };
  const pick2 = (R, arr) => { const a = R.shuffle(arr); return [a[0], a[1]]; };
  const ponto = (x0, y0) => $("(" + n(x0) + ",\\ " + n(y0) + ")");

  // ================= Módulo 1 · Fundamentos =================
  G.linz = { t: "Pontuação de um classificador linear", f: (R, p) => {
    const w = [R.pick([-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 3]), R.pick([-2, -1, -0.5, 0.5, 1, 2, 2.5])], x = R.vec(2, -3, 5), b = R.nz(-6, 6);
    const wx = dot(w, x), z = wx + b, e3 = sum(w) + sum(x) + b;
    return { q: "Um classificador linear tem pesos " + $("w = " + V(w)) + " e viés " + $("b = " + n(b)) + ". Qual é a pontuação " +
             $("z = w \\cdot x + b") + " do ponto " + $("x = " + V(x)) + "?", v: z, d: { w, x, b },
      ops: [{ v: wx, why: "esqueceu de somar o viés", det: "É só " + $("w \\cdot x = " + n(wx)) + ": faltou somar o viés, " + $("b = " + n(b)) + "." },
            { v: wx - b, why: "subtraiu o viés", det: "É " + $(n(wx) + " - " + P(b) + " = " + n(wx - b)) + ": o viés foi subtraído, mas na fórmula ele é somado, " + $("z = w \\cdot x + b") + "." },
            { v: e3, why: "somou tudo em vez de multiplicar", det: "É a soma de todos os números, " + $(n(e3)) + ". O " + $("w \\cdot x") + " multiplica cada peso pela sua coordenada antes de somar." }],
      passos: ["Multiplique cada peso pela sua coordenada e some: " + $("w \\cdot x = " + prods(w, x) + " = " + soma(w.map((wi, i) => wi * x[i])) + " = " + n(wx)) + ".",
               "Some o viés: " + $("z = " + n(wx) + " + " + P(b) + " = " + n(z)) + "."],
      x: "Um classificador linear dá uma nota a cada ponto: a soma das coordenadas ponderada pelos pesos, mais o viés. O sinal da nota decide a classe; o viés desloca a fronteira sem mudar a inclinação dela." };
  } };

  G.linlado = { t: "De que lado da fronteira fica o ponto", f: (R, p) => {
    let w, x, b, z;
    do { w = [R.nz(-3, 3), R.nz(-3, 3)]; x = R.vec(2, -4, 4); b = R.nz(-5, 5); z = dot(w, x) + b; } while (Math.abs(z) > 12 || dot(w, x) === 0);
    const wx = dot(w, x);
    const fmt = v => (v > 0 ? "Classe positiva: " + $("z = " + n(v) + " > 0") : v < 0 ? "Classe negativa: " + $("z = " + n(v) + " < 0") : "Em cima da fronteira: " + $("z = 0"));
    return { q: "A fronteira de decisão é " + $(lin(w, ["x_1", "x_2"]) + " " + sg(b) + " = 0") + ". Onde fica o ponto " + $("x = " + V(x)) + "?", v: z, fmt, d: { w, x, b },
      ops: [{ v: wx, why: "esqueceu o viés", det: "Sem o termo constante, sobra " + $(n(wx)) + ". A equação da fronteira tem o " + $(sg(b)) + ": " + $("z = " + n(wx) + " " + sg(b) + " = " + n(z)) + "." },
            { v: -z, why: "errou o sinal na conta", det: "O sinal saiu trocado, e o ponto foi parar do lado errado. Refaça a conta: " + $("z = " + n(z)) + "." },
            { v: wx - b, why: "subtraiu o viés", det: "É " + $(n(wx) + " - " + P(b) + " = " + n(wx - b)) + ": o termo constante entrou com o sinal trocado. Ele entra como está na equação, " + $(sg(b)) + "." }],
      passos: ["Substitua o ponto no lado esquerdo da equação: " + $("z = " + prods(w, x) + " " + sg(b)) + ".",
               "Calcule: " + $("z = " + soma(w.map((wi, i) => wi * x[i])) + " " + sg(b) + " = " + n(z)) + ".",
               z > 0 ? "Deu positivo: o ponto fica do lado da classe positiva (para onde " + $("w") + " aponta)."
               : z < 0 ? "Deu negativo: o ponto fica do lado da classe negativa (oposto ao de " + $("w") + ")." : "Deu zero: o ponto está exatamente em cima da fronteira."],
      x: "A fronteira de decisão é onde a nota " + $("z") + " vale zero: de um lado ela é positiva e, do outro, negativa. Basta substituir o ponto na equação e olhar o sinal." };
  } };

  G.distplano = { t: "Distância até a fronteira", f: (R, p) => {
    const w = signed(R, R.pick([[3, 4], [4, 3], [6, 8], [8, 6], [5, 12], [12, 5]])), L = nrm(w);
    let x, b, z; do { x = R.vec(2, -3, 4); b = R.int(-10, 10); z = dot(w, x) + b; } while (z === 0);
    const d = Math.abs(z) / L, wx = dot(w, x);
    return { q: "Qual é a distância do ponto " + $("x = " + V(x)) + " até a reta " + $(lin(w, ["x_1", "x_2"]) + (b ? " " + sg(b) : "") + " = 0") +
             "? Use " + $("d = \\dfrac{|w \\cdot x + b|}{\\lVert w \\rVert}") + ".", v: d, d: { w, x, b },
      ops: [{ v: Math.abs(z), why: "esqueceu de dividir por ‖w‖",
              det: "É só " + $("|w \\cdot x + b| = " + n(Math.abs(z))) + ": faltou dividir por " + $("\\lVert w \\rVert = " + n(L)) + ". Sem a divisão, o valor depende do tamanho de " + $("w") + ", e não só da posição do ponto." },
            { v: Math.abs(z) / (L * L), why: "dividiu por ‖w‖²",
              det: "É " + $("\\dfrac{" + n(Math.abs(z)) + "}{" + n(L * L) + "}") + ": dividiu por " + $("\\lVert w \\rVert^2") + ". A fórmula divide pela norma uma vez só." },
            { v: Math.abs(wx) / L, why: "esqueceu o viés",
              det: "É " + $("\\dfrac{|" + n(wx) + "|}{" + n(L) + "}") + ": o viés " + $(n(b)) + " ficou fora da conta. Ele desloca a reta e muda a distância." }],
      passos: ["Substitua o ponto: " + $("w \\cdot x + b = " + prods(w, x) + " + " + P(b) + " = " + n(z)) + ".",
               "Calcule a norma de " + $("w") + ": " + $("\\lVert w \\rVert = \\sqrt{" + P(w[0]) + "^2 + " + P(w[1]) + "^2} = " + n(L)) + ".",
               "Divida o módulo pela norma: " + $("d = \\dfrac{|" + n(z) + "|}{" + n(L) + "} \\approx " + n(d)) + "."],
      x: "O valor " + $("w \\cdot x + b") + " diz de que lado da reta o ponto está, mas vem multiplicado pelo tamanho de " + $("w") + ". Dividindo pela norma, sobra a distância de verdade. É essa margem que as SVMs tentam aumentar." };
  } };

  G.inequa = { t: "Inequação do 1º grau", f: (R, p) => {
    const a = R.pick([-4, -3, -2, 2, 3, 4]), k = R.nz(-5, 5), b = R.nz(-9, 9), op = R.pick([">", "<", "\\geq", "\\leq"]), c = a * k + b;
    const flip = { ">": "<", "<": ">", "\\geq": "\\leq", "\\leq": "\\geq" }, res = a > 0 ? op : flip[op];
    const fmt = v => { const [o, kk] = String(v).split("|"); return $("x " + o + " " + n(+kk)); };
    const certo = $("x " + res + " " + n(k));
    return { q: "Resolva " + $(n(a) + "x " + sg(b) + " " + op + " " + n(c)) + ".", v: res + "|" + k, fmt, d: { a, b, c, op },
      ops: [{ v: (a > 0 ? flip[op] : op) + "|" + k, why: a < 0 ? "esqueceu de inverter a desigualdade ao dividir por negativo" : "inverteu sem precisar",
              det: a < 0 ? "O número está certo, mas o sentido precisava inverter: ao dividir os dois lados por um número negativo (" + $(n(a)) + "), a desigualdade troca de sentido."
                         : "O número está certo, mas o sentido não precisava inverter: o " + $(n(a)) + " é positivo, e dividir por positivo mantém o sentido." },
            { v: res + "|" + (-k), why: "errou o sinal ao isolar x",
              det: "O sentido está certo, mas o número saiu com o sinal trocado: " + $(n(c - b) + " \\div " + P(a) + " = " + n(k)) + "." },
            { v: res + "|" + r2((c + b) / a), why: "somou o " + nt(b) + " em vez de subtrair",
              det: "O " + $(n(b)) + " mudou de lado sem trocar de sinal: " + $(n(c) + " + " + P(b) + " = " + n(c + b)) + ". Ao passar para o outro lado, ele troca de sinal: " + $(n(c) + " - " + P(b) + " = " + n(c - b)) + "." },
            { v: (a > 0 ? flip[op] : op) + "|" + (-k), why: "errou o sinal e o sentido da desigualdade",
              det: "Dois erros juntos: o número saiu com o sinal trocado, e o sentido da desigualdade também. O certo é " + certo + "." },
            { v: res + "|" + (c - b), why: "esqueceu de dividir por " + nt(a),
              det: "O " + $(n(c - b)) + " ainda é o valor de " + $(n(a) + "x") + ": falta dividir por " + $(n(a)) + "." }],
      passos: ["Passe o " + $(n(b)) + " para o outro lado, trocando o sinal: " + $(n(a) + "x " + op + " " + n(c) + " " + sg(-b)) + ", ou seja, " + $(n(a) + "x " + op + " " + n(c - b)) + ".",
               "Divida os dois lados por " + $(n(a)) + (a < 0 ? ". Como ele é negativo, <b>inverta</b> o sentido da desigualdade" : ". Como ele é positivo, o sentido não muda") + ": " + certo + "."],
      x: "Inequações se resolvem como equações, com uma regra a mais: multiplicar ou dividir os dois lados por um número negativo inverte o sentido da desigualdade (por exemplo, " + $("2 < 3") + ", mas " + $("-2 > -3") + ")." };
  } };

  G.logprop = { t: "Propriedades do logaritmo", f: (R, p) => {
    const m = R.int(1, 6), k = R.int(1, 5), tipo = R.pick(["prod", "div", "pot"]), a = Math.pow(2, m), b = Math.pow(2, k);
    const exps = $(a + " = 2^{" + m + "}") + ", então " + $("\\log_2 " + a + " = " + m);
    if (tipo === "prod") return { q: "Quanto vale " + $("\\log_2(" + a + " \\cdot " + b + ")") + "?", v: m + k, d: { tipo, a, b, k },
      ops: [{ v: m * k, why: "multiplicou os logaritmos", det: "É " + $(m + "\\cdot " + k + " = " + (m * k)) + ": os logaritmos foram multiplicados. O log de um produto é a soma dos logs: " + $("\\log_2 " + a + " + \\log_2 " + b) + "." },
            { v: r2(Math.log2(a + b)), why: "somou os números antes do log", det: "É " + $("\\log_2(" + a + " + " + b + ")") + ": os números foram somados dentro do log, mas na conta eles se multiplicam." },
            { v: a * b, why: "esqueceu o logaritmo", det: "É o próprio produto, " + $(a + "\\cdot " + b + " = " + (a * b)) + ": faltou aplicar o logaritmo, " + $("\\log_2 " + (a * b) + " = " + (m + k)) + "." }],
      passos: ["Log de produto vira soma de logs: " + $("\\log_2(" + a + " \\cdot " + b + ") = \\log_2 " + a + " + \\log_2 " + b) + ".",
               "Cada um é um expoente de 2: " + exps + "; e " + $(b + " = 2^{" + k + "}") + ", então " + $("\\log_2 " + b + " = " + k) + ".",
               "Some: " + $(m + " + " + k + " = " + (m + k)) + "."],
      x: "O logaritmo transforma multiplicação em soma: " + $("\\log(ab) = \\log a + \\log b") + ". É por isso que se somam log-probabilidades, em vez de multiplicar probabilidades minúsculas." };
    if (tipo === "div") return { q: "Quanto vale " + $("\\log_2\\left(\\dfrac{" + a + "}{" + b + "}\\right)") + "?", v: m - k, d: { tipo, a, b, k },
      ops: [{ v: r2(m / k), why: "dividiu os logaritmos", det: "É " + $("\\dfrac{" + m + "}{" + k + "}") + ": os logaritmos foram divididos. O log de uma divisão é a diferença dos logs." },
            { v: m + k, why: "somou em vez de subtrair", det: "É " + $(m + " + " + k + " = " + (m + k)) + ": os logs foram somados, mas a divisão vira subtração." },
            { v: k - m, why: "subtraiu na ordem errada", det: "É " + $(k + " - " + m + " = " + (k - m)) + ": a subtração está invertida. É o log de cima menos o log de baixo." }],
      passos: ["Log de divisão vira subtração: " + $("\\log_2\\left(\\dfrac{" + a + "}{" + b + "}\\right) = \\log_2 " + a + " - \\log_2 " + b) + ".",
               "Como " + exps + "; e " + $(b + " = 2^{" + k + "}") + ", então " + $("\\log_2 " + b + " = " + k) + ".",
               "Subtraia: " + $(m + " - " + k + " = " + (m - k)) + "."],
      x: "O logaritmo transforma divisão em subtração: " + $("\\log(a/b) = \\log a - \\log b") + ". O resultado pode ser negativo: o log de um número entre 0 e 1 é negativo." };
    return { q: "Quanto vale " + $("\\log_2(" + a + "^{" + k + "})") + "?", v: m * k, d: { tipo, a, b, k },
      ops: [{ v: m + k, why: "somou o expoente em vez de multiplicar", det: "É " + $(m + " + " + k) + ": o expoente foi somado. Ele sai do log multiplicando: " + $(k + "\\cdot " + m) + "." },
            { v: Math.pow(m, k), why: "elevou o log ao expoente", det: "É " + $(m + "^{" + k + "} = " + Math.pow(m, k)) + ": o log foi elevado ao expoente. O expoente sai da frente multiplicando, e não elevando." },
            { v: m, why: "ignorou o expoente", det: "É só " + $("\\log_2 " + a + " = " + m) + ": o expoente " + k + " foi esquecido." }],
      passos: ["O expoente sai da frente, multiplicando: " + $("\\log_2(" + a + "^{" + k + "}) = " + k + "\\cdot \\log_2 " + a) + ".",
               "Como " + exps + ".",
               "Multiplique: " + $(k + "\\cdot " + m + " = " + (m * k)) + "."],
      x: "O logaritmo transforma potência em multiplicação: " + $("\\log(a^k) = k \\log a") + ". Faz sentido: " + $("a^k") + " é " + $("a") + " multiplicado " + $("k") + " vezes, e cada multiplicação vira uma soma." };
  } };

  G.logeq = { t: "Equação exponencial", f: (R, p) => {
    const c = R.pick([1, 2, 3, 5]), k = R.int(2, 7), rhs = c * Math.pow(2, k), y = rhs / c;
    return { q: "Resolva " + $((c === 1 ? "" : n(c) + "\\cdot ") + "2^x = " + n(rhs)) + ".", v: k, d: { c, rhs },
      ops: [{ v: rhs / c / 2, why: "dividiu por 2 em vez de usar o log",
              det: "É " + $(n(y) + " \\div 2 = " + n(y / 2)) + ": dividir por 2 não desfaz a potência. A pergunta é: 2 elevado a quanto dá " + $(n(y)) + "? Isso é o logaritmo." },
            { v: r2(Math.log2(rhs)), why: "esqueceu de dividir por " + c + " antes",
              det: "É " + $("\\log_2 " + n(rhs)) + ": o " + $(n(c)) + " que multiplica " + $("2^x") + " ficou junto. Primeiro isole " + $("2^x") + ", dividindo por " + $(n(c)) + "." },
            { v: Math.pow(2, k), why: "achou o valor de 2ˣ, não o x",
              det: "O " + $(n(Math.pow(2, k))) + " é o valor de " + $("2^x") + ". A pergunta pede o expoente: " + $("2^{" + k + "} = " + n(Math.pow(2, k))) + ", então " + $("x = " + k) + "." },
            { v: k - 1, why: "contou um fator 2 a menos",
              det: "Com " + $("x = " + (k - 1)) + ", " + $("2^{" + (k - 1) + "} = " + n(Math.pow(2, k - 1))) + ", que é a metade de " + $(n(y)) + ". Falta mais um fator 2." },
            { v: k + 1, why: "contou um fator 2 a mais",
              det: "Com " + $("x = " + (k + 1)) + ", " + $("2^{" + (k + 1) + "} = " + n(Math.pow(2, k + 1))) + ", que é o dobro de " + $(n(y)) + ". Sobra um fator 2." }],
      passos: [c !== 1 ? "Isole a potência, dividindo por " + $(n(c)) + ": " + $("2^x = " + n(rhs) + " \\div " + n(c) + " = " + n(y)) + "." : "A potência já está isolada: " + $("2^x = " + n(rhs)) + ".",
               "Pergunte: 2 elevado a quanto dá " + $(n(y)) + "? " + $(Array(k).fill("2").join("\\cdot ") + " = " + n(y)) + ": são " + k + " fatores 2.",
               "Então " + $("x = \\log_2 " + n(y) + " = " + k) + "."],
      x: "O logaritmo é a operação inversa da exponencial: " + $("\\log_2 y") + " responde a quanto é preciso elevar 2 para chegar em " + $("y") + ". Para resolver " + $("c \\cdot 2^x = y") + ", isole a potência e aplique o log." };
  } };

  G.lse = { t: "LogSumExp sem estourar", f: (R, p) => {
    const a = R.pick([100, 500, 1000, 2000]), k = R.pick([2, 4, 8, 10]), val = a + Math.log(k);
    return { q: "Os " + k + " logits valem todos " + $(n(a)) + ". Quanto dá " + $("\\ln \\sum_i e^{z_i}") + "? (Calcular " + $("e^{" + a + "}") +
             " direto estoura o float.)", v: val, d: { a, k },
      ops: [{ v: k * a, why: "somou os expoentes",
              det: "É " + $(k + "\\cdot " + n(a) + " = " + n(k * a)) + ": os logits foram somados. Mas a soma está fora das exponenciais: somar " + k + " termos iguais multiplica o termo por " + k + ", e esse " + k + " vira " + $("\\ln " + k) + " no fim." },
            { v: a, why: "ignorou a soma",
              det: "É só o maior logit, " + $(n(a)) + ": faltou o " + $("\\ln " + k + " \\approx " + n(Math.log(k))) + ", que vem de somar " + k + " termos iguais." },
            { v: a * Math.log(k), why: "multiplicou por ln k em vez de somar",
              det: "É " + $(n(a) + "\\cdot \\ln " + k) + ": o " + $("\\ln " + k) + " multiplicou, mas ele soma: " + $("\\ln(k\\,e^{a}) = a + \\ln k") + "." }],
      passos: ["Tire o maior logit, " + $("m = " + n(a)) + ", de dentro da soma: " + $("\\ln \\sum_i e^{z_i} = m + \\ln \\sum_i e^{z_i - m}") + ".",
               "Como todos os logits valem " + $(n(a)) + ", cada " + $("z_i - m") + " é 0, e " + $("e^0 = 1") + ": a soma de dentro dá " + $(String(k)) + ".",
               "Resultado: " + $(n(a) + " + \\ln " + k + " \\approx " + n(a) + " + " + n(Math.log(k)) + " = " + n(val)) + "."],
      x: "O truque do LogSumExp tira o maior valor antes de exponenciar: as exponenciais ficam entre 0 e 1, e nada estoura. O softmax e a entropia cruzada das bibliotecas fazem isso por dentro." };
  } };

  G.expdecay = { t: "Decaimento exponencial", f: (R, p) => {
    const L0 = R.pick([4, 8, 16, 32, 64]), t = R.int(2, 4), Lt = L0 * Math.pow(0.5, t);
    return { q: "A cada época, a perda cai pela metade: " + $("L_t = L_0 \\cdot 0{,}5^t") + ". Com " + $("L_0 = " + L0) + ", quanto vale " + $("L_" + t) + "?",
      v: Lt, casas: 3, d: { L0, t },
      ops: [{ v: L0 - 0.5 * t, why: "subtraiu 0,5 por época (queda linear)",
              det: "É " + $(L0 + " - 0{,}5\\cdot " + t + " = " + n(L0 - 0.5 * t, 3)) + ": uma queda em linha reta. Na exponencial, cada época multiplica por 0,5 (corta pela metade)." },
            { v: L0 * 0.5 * t, why: "multiplicou 0,5 por t em vez de elevar",
              det: "É " + $(L0 + "\\cdot 0{,}5 \\cdot " + t + " = " + n(L0 * 0.5 * t, 3)) + ": o " + t + " multiplicou, mas ele é expoente: " + $("0{,}5^{" + t + "} = " + n(Math.pow(0.5, t), 4)) + "." },
            { v: L0 / Math.pow(2, t - 1), why: "contou uma época a menos",
              det: "É o valor de " + $("L_{" + (t - 1) + "}") + ", " + $(n(L0 / Math.pow(2, t - 1), 3)) + ": faltou cortar pela metade mais uma vez." }],
      passos: ["Elevar 0,5 a " + t + " é cortar pela metade " + t + " vezes: " + $("0{,}5^{" + t + "} = " + n(Math.pow(0.5, t), 4)) + ".",
               "Multiplique pelo valor inicial: " + $("L_" + t + " = " + L0 + "\\cdot " + n(Math.pow(0.5, t), 4) + " = " + n(Lt, 3)) + ".",
               "Época a época: " + $(Array.from({ length: t + 1 }, (_, i) => n(L0 * Math.pow(0.5, i), 3)).join(" \\to ")) + "."],
      x: "No decaimento exponencial, a perda cai por um fator fixo a cada passo (aqui, pela metade): rápido no começo e cada vez mais devagar. É diferente de cair um valor fixo por passo." };
  } };

  G.soma = { t: "Somatório", f: (R, p) => {
    const a = R.nz(-3, 4), b = R.nz(-5, 5), N = R.int(3, 6), termos = [];
    for (let i = 1; i <= N; i++) termos.push(a * i + b);
    const s = sum(termos), e2 = a * N * (N + 1) / 2 + b;
    return { q: "Calcule " + $("\\sum_{i=1}^{" + N + "} (" + aff(a, b, "i") + ")") + ".", v: s, d: { a, b, N },
      ops: [{ v: s - termos[N - 1], why: "parou em i = " + (N - 1) + ", mas o último índice entra",
              det: "É a soma só até " + $("i = " + (N - 1)) + ": o último termo, " + $(n(termos[N - 1])) + ", também entra, porque o índice vai até " + N + ", inclusive." },
            { v: e2, why: "somou o " + nt(b) + " uma vez só",
              det: "É " + $(n(e2)) + ": o " + $(n(b)) + " foi somado uma vez só, mas ele aparece em cada um dos " + N + " termos: " + $(N + "\\cdot " + P(b) + " = " + n(N * b)) + "." },
            { v: s + b, why: "começou em i = 0",
              det: "É a soma começando em " + $("i = 0") + ", que acrescenta o termo " + $(n(b)) + ". O índice começa em " + $("i = 1") + "." }],
      passos: ["Escreva cada termo, de " + $("i = 1") + " até " + $("i = " + N) + ": " + $(termos.map((t, j) => (a === 1 ? "" : P(a) + "\\cdot ") + (j + 1) + " " + sg(b) + " = " + n(t)).join(",\\quad ")) + ".",
               "Some tudo: " + $(soma(termos) + " = " + n(s)) + "."],
      x: "O " + $("\\sum") + " é uma forma curta de escrever uma soma: o índice percorre todos os valores, do de baixo até o de cima (os dois inclusive), e cada valor gera um termo." };
  } };

  G.prod = { t: "Produtório", f: (R, p) => {
    const k = R.int(3, 4), x = Array.from({ length: k }, () => R.pick([-3, -2, -1, 2, 3, 4, 0.5])), pr = x.reduce((a, b) => a * b, 1);
    const neg = x.filter(v => v < 0).length;
    let acc = x[0]; const parc = [];
    for (let i = 1; i < k; i++) { parc.push($(P(acc) + "\\cdot " + P(x[i]) + " = " + n(acc * x[i], 3))); acc *= x[i]; }
    return { q: "Calcule " + $("\\prod_{i=1}^{" + k + "} x_i") + " para " + $("x = " + V(x)) + ".", v: pr, casas: 3, d: { x },
      ops: [{ v: sum(x), why: "somou em vez de multiplicar", det: "É a soma, " + $(soma(x) + " = " + n(sum(x), 3)) + ". O " + $("\\prod") + " multiplica os termos." },
            { v: pr / x[k - 1], why: "esqueceu o último termo", det: "É o produto sem o último termo, " + $(n(pr / x[k - 1], 3)) + ": o índice vai até " + k + ", inclusive." },
            { v: Math.abs(pr), why: "ignorou os sinais", det: "É o valor sem o sinal. Há " + neg + (neg === 1 ? " fator negativo" : " fatores negativos") + " (um número ímpar), então o produto é negativo." },
            { v: -pr, why: "errou o sinal do produto", det: "O valor está certo, mas o sinal não. Há " + (neg === 0 ? "nenhum fator negativo" : neg + (neg === 1 ? " fator negativo" : " fatores negativos")) +
                   (neg % 2 ? " (um número ímpar), então o produto é negativo." : " (um número par), então o produto é positivo: cada par de negativos vira positivo.") },
            { v: pr / x[0], why: "esqueceu o primeiro termo", det: "É o produto sem o primeiro termo, " + $(n(pr / x[0], 3)) + ": o índice começa em " + $("i = 1") + ", então " + $("x_1 = " + n(x[0])) + " também entra." }],
      passos: ["Multiplique da esquerda para a direita: " + parc.join(", depois ") + ".",
               "Confira o sinal: " + (neg === 0 ? "nenhum fator negativo, resultado positivo." : neg + (neg === 1 ? " fator negativo" : " fatores negativos") + (neg % 2 ? " (ímpar), resultado negativo." : " (par), resultado positivo."))],
      x: "O " + $("\\prod") + " é a versão do " + $("\\sum") + " para a multiplicação. Ele aparece na verossimilhança (o produto das probabilidades), e por isso se usa o log, que transforma o produto em soma." };
  } };

  G.argmax = { t: "arg max", f: (R, p) => {
    let x; do { x = R.vec(R.int(4, 6), -5, 12); } while (x.filter(v => v === Math.max(...x)).length > 1 || x.filter(v => v === Math.min(...x)).length > 1);
    const mx = Math.max(...x), mn = Math.min(...x), i = x.indexOf(mx) + 1, imin = x.indexOf(mn) + 1;
    const fmt = v => (String(v).startsWith("val:") ? $(n(+String(v).slice(4))) + " (o valor)" : $("i = " + v));
    return { q: "Para " + $("x = " + V(x)) + ", quanto vale " + $("\\arg\\max_i\\, x_i") + " (posições contadas a partir de 1)?", v: i, fmt, d: { x },
      ops: [{ v: "val:" + mx, why: "deu o maior valor, não a posição", det: "O " + $(n(mx)) + " é o maior valor. O " + $("\\arg\\max") + " devolve onde ele está: a posição " + i + "." },
            { v: i - 1, why: "contou a partir do zero", det: "Essa é a posição contada a partir do zero, como no Python. A pergunta conta a partir de 1: o maior está na posição " + i + "." },
            { v: imin, why: "pegou a posição do menor (arg min)", det: "Essa é a posição do menor valor, " + $(n(mn)) + ": isso é o " + $("\\arg\\min") + "." }],
      passos: ["Ache o maior valor de " + $("x") + ": " + $(n(mx)) + ".",
               "Veja em que posição ele está, contando de 1: " + x.map((v, j) => $((j + 1) + "\\!:\\ " + n(v))).join(", ") + ". Está na posição " + i + ".",
               "O " + $("\\arg\\max") + " é essa posição: " + $("i = " + i) + ". No NumPy, <code>np.argmax</code> daria " + (i - 1) + ", porque conta do zero."],
      x: "O " + $("\\max") + " responde qual é o maior valor; o " + $("\\arg\\max") + " responde onde ele está. Na classificação, a classe prevista é o " + $("\\arg\\max") + " das probabilidades." };
  } };

  G.indic = { t: "Acurácia com a função indicadora", f: (R, p) => {
    const N = R.pick([4, 5, 8, 10]), y = R.vec(N, 0, 2);
    let yh, hits; do { yh = y.map(v => (R.rnd() < 0.65 ? v : (v + R.int(1, 2)) % 3)); hits = y.filter((v, i) => v === yh[i]).length; } while (hits === 0 || hits === N);
    const acc = hits / N;
    return { q: "Rótulos " + $("y = " + V(y)) + " e previsões " + $("\\hat y = " + V(yh)) + ". Quanto vale " + $("\\frac{1}{N}\\sum_{i=1}^{N} \\mathbb{I}[y_i = \\hat y_i]") + "?",
      v: acc, casas: 3, d: { y, yh },
      ops: [{ v: hits, why: "contou os acertos e não dividiu por N", det: "É o número de acertos, " + $(String(hits)) + ". A fórmula tem " + $("\\frac{1}{N}") + " na frente: divida por " + $("N = " + N) + "." },
            { v: 1 - acc, why: "calculou a taxa de erro", det: "É " + $("1 - " + n(acc, 3) + " = " + n(1 - acc, 3)) + ", a fração de erros. A indicadora vale 1 onde " + $("y_i = \\hat y_i") + ", ou seja, nos acertos." },
            { v: hits / (N - 1), why: "dividiu por N − 1", det: "É " + $("\\dfrac{" + hits + "}{" + (N - 1) + "}") + ": dividiu por " + $("N - 1") + ". A média divide pelo número de exemplos, " + $("N = " + N) + "." }],
      passos: ["Compare cada rótulo com a previsão. A indicadora vale 1 onde eles são iguais e 0 onde são diferentes: " + $(y.map((v, i) => (v === yh[i] ? "1" : "0")).join(" + ") + " = " + hits) + ".",
               "Divida por " + $("N = " + N) + ": " + $("\\dfrac{" + hits + "}{" + N + "} = " + n(acc, 3)) + "."],
      x: "A função indicadora " + $("\\mathbb{I}[\\cdot]") + " vale 1 quando a condição é verdadeira e 0 quando é falsa. A média dela é a fração de acertos: é a fórmula da acurácia." };
  } };

  G.knn = { t: "Vizinho mais próximo", f: (R, p) => {
    const metr = R.pick(["euclidiana", "Manhattan"]), dE = (a, b) => nrm(sub(a, b)), dM = (a, b) => sum(sub(a, b).map(Math.abs));
    const dist = metr === "euclidiana" ? dE : dM, outra = metr === "euclidiana" ? dM : dE, nomes = ["A", "B", "C"];
    let q, Pt, ds; do { q = R.vec(2, 0, 6); Pt = [R.vec(2, 0, 8), R.vec(2, 0, 8), R.vec(2, 0, 8)]; ds = Pt.map(x => dist(q, x)); }
    while (new Set(ds.map(r2)).size < 3 || Pt.some(x => x[0] === q[0] && x[1] === q[1]));
    const best = ds.indexOf(Math.min(...ds)), dsO = Pt.map(x => outra(q, x)), bestO = dsO.indexOf(Math.min(...dsO));
    const fmt = v => (v === "empate" ? "Há empate entre dois pontos" : "Ponto " + v);
    const conta = i => { const dl = sub(Pt[i], q);
      return metr === "euclidiana" ? $(nomes[i] + ":\\ \\sqrt{" + P(dl[0]) + "^2 + " + P(dl[1]) + "^2}" + (Number.isInteger(ds[i]) ? " = " : " \\approx ") + n(ds[i]))
                                   : $(nomes[i] + ":\\ |" + n(dl[0]) + "| + |" + n(dl[1]) + "| = " + n(ds[i])); };
    return { q: "Pela distância " + metr + ", qual é o vizinho mais próximo de " + $("q = " + V(q)) + "? " + nomes.map((nm, i) => $(nm + " = " + V(Pt[i]))).join(", ") + ".",
      v: nomes[best], fmt, d: { q, P: Pt, metr },
      ops: nomes.filter((_, i) => i !== best).map(nm => { const i = nomes.indexOf(nm);
        return { v: nm, why: i === bestO ? "é o mais perto pela outra distância" : "fica mais longe",
                 det: "A distância " + metr + " de " + nm + " até " + $("q") + " é " + $(n(ds[i])) + ", maior que a de " + nomes[best] + " (" + $(n(ds[best])) + ")." +
                      (i === bestO ? " Pela outra distância, " + nm + " seria o mais perto: a métrica escolhida muda o vizinho." : "") }; })
        .concat([{ v: "empate", why: "as distâncias são diferentes", det: "Não há empate: as três distâncias são diferentes (" + nomes.map((nm, i) => nm + " = " + $(n(ds[i]))).join(", ") + ")." }]),
      passos: ["Calcule a distância " + metr + " de cada ponto até " + $("q") + " (diferenças em cada eixo): " + nomes.map((_, i) => conta(i)).join("; ") + ".",
               "A menor é a de " + nomes[best] + ": ele é o vizinho mais próximo." + (bestO !== best ? " Repare que, pela outra distância, o mais perto seria " + nomes[bestO] + "." : "")],
      x: "O KNN classifica um ponto olhando os vizinhos mais próximos, e o que é \"próximo\" depende da distância escolhida: a euclidiana mede em linha reta; a Manhattan soma o caminho em cada eixo." };
  } };

  // ================= Módulo 3 · Cálculo =================
  G.secante = { t: "Inclinação da secante", f: (R, p) => {
    const a = R.pick([1, 2, 3, -1, 0.5]), x0 = R.int(-2, 3), h = R.pick([1, 0.5, 0.1]), f = x => a * x * x, m = (f(x0 + h) - f(x0)) / h;
    const dif = f(x0 + h) - f(x0);
    return { q: "Para " + $("f(x) = " + termo(a, 2)) + ", qual é a inclinação da secante entre " + $("x = " + n(x0)) + " e " + $("x = " + n(x0 + h)) + "? Use " +
             $("\\dfrac{f(x+h) - f(x)}{h}") + ".", v: m, casas: 3, d: { a, x0, h },
      ops: [{ v: 2 * a * x0, why: "calculou a derivada (a tangente), não a secante",
              det: "É " + $("f'(" + n(x0) + ") = " + n(2 * a * x0)) + ", a inclinação da tangente. A secante usa os dois pontos, separados por " + $("h = " + n(h)) + "." },
            { v: dif, why: "esqueceu de dividir por h",
              det: "É só a variação de " + $("f") + ", " + $(n(dif, 3)) + ": falta dividir pela variação de " + $("x") + ", " + $("h = " + n(h)) + "." },
            { v: (f(x0 + h) + f(x0)) / h, why: "somou em vez de subtrair",
              det: "É " + $("\\dfrac{" + n(f(x0 + h), 3) + " + " + P3(f(x0)) + "}{" + n(h) + "}") + ": as alturas foram somadas. A inclinação é a diferença de altura dividida pela diferença de " + $("x") + "." },
            { v: -m, why: "subtraiu na ordem errada",
              det: "É " + $("\\dfrac{f(" + n(x0) + ") - f(" + n(x0 + h) + ")}{" + n(h) + "}") + ": a subtração está invertida, e o sinal saiu trocado. É a altura no ponto da direita menos a do ponto da esquerda." },
            { v: 2 * a * (x0 + h), why: "calculou a tangente no outro ponto",
              det: "É " + $("f'(" + n(x0 + h) + ") = " + n(2 * a * (x0 + h), 3)) + ", a inclinação da tangente no ponto da direita. A secante liga os dois pontos." }],
      passos: ["Calcule " + $("f") + " nos dois pontos: " + $("f(" + n(x0 + h) + ") = " + n(a) + "\\cdot " + P(x0 + h) + "^2 = " + n(f(x0 + h), 3)) + " e " +
               $("f(" + n(x0) + ") = " + n(a) + "\\cdot " + P(x0) + "^2 = " + n(f(x0), 3)) + ".",
               "Diferença de altura: " + $(n(f(x0 + h), 3) + " - " + P3(f(x0)) + " = " + n(dif, 3)) + ".",
               "Divida por " + $("h = " + n(h)) + ": " + $("\\dfrac{" + n(dif, 3) + "}{" + n(h) + "} = " + n(m, 3)) + "."],
      x: "A secante liga dois pontos do gráfico, e a inclinação dela é a variação de " + $("f") + " dividida pela variação de " + $("x") + ". Com " + $("h") + " cada vez menor, ela vira a tangente: aqui, " + $("f'(" + n(x0) + ") = " + n(2 * a * x0)) + "." };
  } };

  G.derivlim = { t: "Derivada como limite", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-5, 5), x0 = R.int(-3, 3), d = 2 * a * x0 + b;
    const fx0 = a * x0 * x0 + b * x0;
    return { q: "Usando " + $("f'(x) = \\lim_{h \\to 0} \\dfrac{f(x+h) - f(x)}{h}") + ", quanto vale " + $("f'(" + n(x0) + ")") + " para " + $("f(x) = " + poly([a, b, 0])) + "?",
      v: d, d: { a, b, x0 },
      ops: [{ v: fx0, why: "calculou f(x₀), não a derivada", det: "É " + $("f(" + n(x0) + ") = " + n(fx0)) + ", o valor da função. A derivada é a inclinação: " + $("f'(x) = 2ax + b") + "." },
            { v: 2 * a * x0, why: "esqueceu o termo " + nt(b) + "x", det: "É " + $("2\\cdot " + P(a) + "\\cdot " + P(x0) + " = " + n(2 * a * x0)) + ": faltou a derivada do termo " + $(lin([b], ["x"])) + ", que é " + $(n(b)) + "." },
            { v: a * x0 + b, why: "esqueceu o 2 que vem do quadrado", det: "É " + $(P(a) + "\\cdot " + P(x0) + " + " + P(b) + " = " + n(a * x0 + b)) + ": faltou o 2. A derivada de " + $("x^2") + " é " + $("2x") + "." },
            { v: 2 * a + b, why: "calculou a derivada em x = 1", det: "É " + $("2\\cdot " + P(a) + " + " + P(b) + " = " + n(2 * a + b)) + ", a derivada em " + $("x = 1") + ". Substitua " + $("x = " + n(x0)) + " em " + $("2ax + b") + "." },
            { v: a * x0 * x0 + b, why: "não derivou o termo ax²", det: "É " + $(P(a) + "\\cdot " + P(x0) + "^2 + " + P(b) + " = " + n(a * x0 * x0 + b)) + ": o termo " + $(lin([a], ["x^2"])) + " ficou sem derivar. A derivada dele é " + $(n(2 * a) + "x") + "." }],
      passos: ["Monte o quociente: " + $("\\dfrac{f(x+h) - f(x)}{h} = \\dfrac{a(x+h)^2 + b(x+h) - ax^2 - bx}{h}") + ".",
               "Expanda, com " + $("(x+h)^2 = x^2 + 2xh + h^2") + ", e simplifique: " + $("\\dfrac{2axh + ah^2 + bh}{h} = 2ax + b + ah") + ".",
               "Faça " + $("h \\to 0") + ": o termo " + $("ah") + " some, e fica " + $("f'(x) = 2ax + b") + ".",
               "Substitua " + $("a = " + n(a)) + ", " + $("b = " + n(b)) + " e " + $("x = " + n(x0)) + ": " + $("2\\cdot " + P(a) + "\\cdot " + P(x0) + " + " + P(b) + " = " + n(d)) + "."],
      x: "A derivada é o limite da inclinação da secante quando os dois pontos se aproximam. A conta com o limite confirma a regra da potência: " + $("(x^2)' = 2x") + " e " + $("(x)' = 1") + "." };
  } };

  G.limfrac = { t: "Limite do tipo 0/0", f: (R, p) => {
    const c = R.nz(-5, 6), k = R.pick([1, 2, 3]), v = 2 * k * c;
    const den = c > 0 ? "x - " + n(c) : "x + " + n(-c), outro = "x " + sg(c), kp = k === 1 ? "" : String(k), kx = k === 1 ? "" : k + "\\cdot ";
    const fmt = x => (x === "nao" ? "Não existe, porque dá 0/0" : $(n(x)));
    return { q: "Quanto vale " + $("\\lim_{x \\to " + n(c) + "} \\dfrac{" + kp + "x^2 - " + n(k * c * c) + "}{" + den + "}") + "?", v, fmt, d: { c, k },
      ops: [{ v: 0, why: "trocou 0/0 por 0", det: "0/0 não vale 0: é uma forma indeterminada, que pede para simplificar a fração antes de substituir." },
            { v: "nao", why: "0/0 pede para simplificar antes", det: "O limite existe: o 0/0 aparece só porque o fator " + $("(" + den + ")") + " está em cima e embaixo. Cancelado esse fator, a conta sai." },
            { v: k * c, why: "esqueceu um dos fatores c", det: "Depois de cancelar, sobra " + $(kp + "(" + outro + ")") + ", e nele o " + $("x") + " também vale " + $(n(c)) + ": " + $(kp + "(" + n(c) + " " + sg(c) + ") = " + n(v)) + ", e não " + $(n(k * c)) + "." },
            { v: k * c * c, why: "usou só o x² de cima", det: "É " + $(kx + P(c) + "^2 = " + n(k * c * c)) + ": só o primeiro termo de cima, em " + $("x = " + n(c)) + ". O limite sai depois de cancelar o fator comum." }],
      passos: ["Substitua " + $("x = " + n(c)) + ": em cima dá " + $(kx + P(c) + "^2 - " + n(k * c * c) + " = 0") + ", e embaixo também dá 0. É a forma indeterminada " + $("\\tfrac{0}{0}") + ".",
               "Fatore o de cima (diferença de quadrados): " + $(kp + "(x^2 - " + n(c * c) + ") = " + kp + "(" + den + ")(" + outro + ")") + ".",
               "Cancele o fator " + $("(" + den + ")") + ", que aparece em cima e embaixo. Sobra " + $(kp + "(" + outro + ")") + ".",
               "Agora substitua: " + $(kp + "(" + n(c) + " " + sg(c) + ") = " + n(v)) + "."],
      x: "Quando a substituição direta dá 0/0, o limite ainda pode existir: há um fator que zera em cima e embaixo. Simplificando a fração, o limite aparece. É a mesma situação da derivada pela definição." };
  } };

  G.diffnum = { t: "Derivada numérica (diferença central)", f: (R, p) => {
    const x0 = R.pick([1, 2, 3, -1, -2]), h = 0.1, f = x => x * x * x, cen = (f(x0 + h) - f(x0 - h)) / (2 * h), fw = (f(x0 + h) - f(x0)) / h;
    const dif = f(x0 + h) - f(x0 - h);
    return { q: "Para conferir um gradiente, calcule " + $("\\dfrac{f(x+h) - f(x-h)}{2h}") + " para " + $("f(x) = x^3") + ", " + $("x = " + n(x0)) + " e " + $("h = 0{,}1") + ".",
      v: cen, d: { x0, h },
      ops: [{ v: fw, why: "usou a diferença para a frente, (f(x+h) − f(x))/h",
              det: "É " + $("\\dfrac{f(" + n(x0 + h) + ") - f(" + n(x0) + ")}{0{,}1} = " + n(fw)) + ": a diferença para a frente. A central usa " + $("x + h") + " e " + $("x - h") + " e divide por " + $("2h") + "." },
            { v: 2 * cen, why: "dividiu por h em vez de 2h",
              det: "É o dobro do certo: a diferença central divide por " + $("2h = 0{,}2") + ", porque os dois pontos estão a " + $("2h") + " de distância um do outro." },
            { v: 3 * x0 * x0, why: "deu a derivada exata, sem fazer a conta numérica",
              det: "Essa é a derivada exata, " + $("3x^2 = " + n(3 * x0 * x0)) + ". A conta numérica dá um valor bem perto, mas não igual: " + $(n(cen)) + "." }],
      passos: ["Calcule " + $("f") + " um pouco à frente e um pouco atrás: " + $("f(" + n(x0 + h) + ") = " + P(x0 + h) + "^3 = " + n(f(x0 + h), 3)) + " e " +
               $("f(" + n(x0 - h) + ") = " + P(x0 - h) + "^3 = " + n(f(x0 - h), 3)) + ".",
               "Subtraia: " + $(n(f(x0 + h), 3) + " - " + P3(f(x0 - h)) + " = " + n(dif, 3)) + ".",
               "Divida por " + $("2h = 0{,}2") + ": " + $("\\dfrac{" + n(dif, 3) + "}{0{,}2} = " + n(cen)) + ". Compare com a derivada exata, " + $("3x^2 = " + n(3 * x0 * x0)) + ": bem perto."],
      x: "A diferença central estima a derivada sem fórmula, só avaliando a função. Ela é bem mais precisa que a diferença para a frente, e serve para conferir se um backpropagation feito à mão está certo (o gradient check)." };
  } };

  G.dpoly = { t: "Derivada de um polinômio", f: (R, p) => {
    const cs = [R.nz(-3, 3), R.int(-4, 4), R.nz(-5, 5), R.int(-5, 5)], x0 = R.int(-2, 3), df = pder(cs), d = pval(df, x0);
    const e2 = pval(cs.slice(0, 3), x0);
    const parts = cs.map((c, i) => ({ c, e: 3 - i })).filter(t => t.c && t.e > 0).map(t => $("(" + termo(t.c, t.e) + ")' = " + termo(t.c * t.e, t.e - 1)));
    const subst = df.map((c, i) => { const e = df.length - 1 - i; return e === 0 ? P(c) : P(c) + "\\cdot " + P(x0) + (e > 1 ? "^{" + e + "}" : ""); }).join(" + ");
    return { q: "Quanto vale " + $("f'(" + n(x0) + ")") + " para " + $("f(x) = " + poly(cs)) + "?", v: d, d: { cs, x0 },
      ops: [{ v: pval(cs, x0), why: "calculou f(x₀), não f'(x₀)", det: "É " + $("f(" + n(x0) + ") = " + n(pval(cs, x0))) + ", o valor da função. Primeiro derive, depois substitua: " + $("f'(x) = " + poly(df)) + "." },
            { v: e2, why: "baixou o grau sem multiplicar pelo expoente",
              det: "É o valor de " + $(poly(cs.slice(0, 3))) + " em " + $("x = " + n(x0)) + ": os expoentes baixaram, mas cada termo também precisa ser multiplicado pelo expoente antigo, como em " + $("(x^3)' = 3x^2") + "." },
            { v: d - cs[2], why: "derivou o termo em x como se fosse constante",
              det: "Faltou a derivada do termo " + $(termo(cs[2], 1)) + ", que é " + $(n(cs[2])) + ". Só os números soltos (as constantes) somem na derivada." }],
      passos: ["Derive termo a termo, pela regra da potência (" + $("(x^n)' = n\\,x^{n-1}") + "): " + parts.join(", ") + (cs[3] ? "; a constante some" : "") + ".",
               "Junte: " + $("f'(x) = " + poly(df)) + ".",
               "Substitua " + $("x = " + n(x0)) + ": " + $("f'(" + n(x0) + ") = " + subst + " = " + n(d)) + "."],
      x: "Para derivar um polinômio, derive cada termo pela regra da potência: o expoente desce multiplicando e diminui 1, e as constantes viram zero. Só depois substitua o valor de " + $("x") + "." };
  } };

  G.dpot = { t: "Regra da potência", f: (R, p) => {
    const a = R.pick([2, 3, 4, 5, -2, -3, 0.5]), k = R.pick([2, 3, 4, 5, -1, -2]);
    return { q: "Derive " + $("f(x) = " + termo(a, k)) + ".", v: [a * k, k - 1], fmt: v => $("f'(x) = " + termo(v[0], v[1])), d: { a, k },
      ops: [{ v: [a * k, k], why: "não diminuiu o expoente", det: "O expoente desceu multiplicando, certo, mas ele também precisa diminuir 1: de " + $(n(k)) + " para " + $(n(k - 1)) + "." },
            { v: [a, k - 1], why: "esqueceu de multiplicar pelo expoente", det: "O expoente diminuiu, mas também precisa descer multiplicando: " + $(P(k) + "\\cdot " + P(a) + " = " + n(a * k)) + "." },
            { v: [a * k, k + 1], why: "aumentou o expoente em vez de diminuir", det: "O expoente subiu para " + $(n(k + 1)) + ", o que lembra a integral. Na derivada, ele diminui 1." }],
      passos: ["Regra da potência: " + $("\\dfrac{d}{dx}\\,a\\,x^n = n\\,a\\,x^{n-1}") + ". Aqui " + $("a = " + n(a)) + " e " + $("n = " + n(k)) + ".",
               "O expoente desce multiplicando: " + $(P(k) + "\\cdot " + P(a) + " = " + n(a * k)) + ".",
               "O expoente diminui 1: " + $(n(k) + " - 1 = " + n(k - 1)) + ". Resultado: " + $("f'(x) = " + termo(a * k, k - 1)) + "."],
      x: "A regra da potência vale para qualquer expoente, inclusive negativo (como " + $("x^{-1} = 1/x") + ") ou fracionário. Uma constante na frente só acompanha: ela multiplica a derivada da potência." };
  } };

  G.dprod = { t: "Regra do produto", f: (R, p) => {
    const a = R.nz(-4, 4), b = R.nz(-5, 5), x0 = R.int(-2, 3), u = x0 + a, v = x0 * x0 + b, dv = 2 * x0, d = v + u * dv;
    return { q: "Use a regra do produto para calcular " + $("f'(" + n(x0) + ")") + " com " + $("f(x) = (x " + sg(a) + ")(x^2 " + sg(b) + ")") + ".", v: d, d: { a, b, x0 },
      ops: [{ v: dv, why: "multiplicou as derivadas (u'·v')", det: "É " + $("u'v' = 1\\cdot " + P(dv) + " = " + n(dv)) + ": as derivadas foram multiplicadas. A regra do produto soma dois termos, " + $("u'v + uv'") + "." },
            { v: v, why: "fez só u'v", det: "É só " + $("u'v = " + n(v)) + ": faltou o termo " + $("uv' = " + P(u) + "\\cdot " + P(dv) + " = " + n(u * dv)) + "." },
            { v: u * dv, why: "fez só uv'", det: "É só " + $("uv' = " + n(u * dv)) + ": faltou o termo " + $("u'v = " + n(v)) + "." },
            { v: u * v, why: "calculou f(x₀), não a derivada", det: "É " + $("f(" + n(x0) + ") = " + P(u) + "\\cdot " + P(v) + " = " + n(u * v)) + ", o valor da função. A pergunta pede a derivada." },
            { v: 1 + dv, why: "somou as derivadas (u' + v')", det: "É " + $("u' + v' = 1 + " + P(dv) + " = " + n(1 + dv)) + ": as derivadas foram somadas. A regra do produto é " + $("u'v + uv'") + "." }],
      passos: ["Separe os fatores: " + $("u = x " + sg(a)) + " e " + $("v = x^2 " + sg(b)) + ", com derivadas " + $("u' = 1") + " e " + $("v' = 2x") + ".",
               "Em " + $("x = " + n(x0)) + ": " + $("u = " + n(u)) + ", " + $("v = " + n(v)) + ", " + $("u' = 1") + " e " + $("v' = " + n(dv)) + ".",
               "Regra do produto: " + $("f' = u'v + uv' = 1\\cdot " + P(v) + " + " + P(u) + "\\cdot " + P(dv) + " = " + n(v) + " + " + P(u * dv) + " = " + n(d)) + "."],
      x: "Na regra do produto, cada fator tem a sua vez de ser derivado enquanto o outro fica parado: " + $("(uv)' = u'v + uv'") + ". Multiplicar as derivadas não funciona." };
  } };

  G.dmse = { t: "Derivada do erro quadrático", f: (R, p) => {
    const w = R.pick([-1, 0.5, 1, 1.5, 2, 3]), x = R.nz(-3, 4), y = R.int(-5, 8), r = w * x - y, d = 2 * r * x;
    return { q: "Para " + $("L(w) = (w x - y)^2") + " com " + $("x = " + n(x)) + " e " + $("y = " + n(y)) + ", quanto vale " + $("\\dfrac{dL}{dw}") + " em " + $("w = " + n(w)) + "?",
      v: d, d: { w, x, y },
      ops: [{ v: 2 * r, why: "esqueceu a derivada de dentro (o x)", det: "É " + $("2\\cdot " + P(r) + " = " + n(2 * r)) + ": faltou multiplicar pela derivada de dentro, " + $("\\dfrac{d}{dw}(wx - y) = x = " + n(x)) + "." },
            { v: r * r, why: "calculou a perda, não a derivada", det: "É " + $("L = " + P(r) + "^2 = " + n(r * r)) + ", o valor da perda. A pergunta pede a inclinação dela." },
            { v: -d, why: "errou o sinal do resíduo", det: "O sinal saiu trocado. O resíduo é " + $("wx - y = " + n(r)) + " (o previsto menos o real), com esse sinal." },
            { v: r * x, why: "esqueceu o 2 que vem do quadrado", det: "É " + $(P(r) + "\\cdot " + P(x) + " = " + n(r * x)) + ": faltou o 2. A derivada de " + $("u^2") + " é " + $("2u") + "." },
            { v: r, why: "parou no resíduo", det: "O " + $(n(r)) + " é só o resíduo, " + $("wx - y") + ". A derivada ainda multiplica por 2 e por " + $("x = " + n(x)) + "." }],
      passos: ["Calcule o resíduo: " + $("wx - y = " + n(w) + "\\cdot " + P(x) + " - " + P(y) + " = " + n(r)) + ".",
               "Derive pela regra da cadeia: a parte de fora, o quadrado, dá " + $("2(wx - y)") + "; a de dentro, " + $("wx - y") + ", dá " + $("x") + ".",
               "Multiplique: " + $("\\dfrac{dL}{dw} = 2\\cdot " + P(r) + "\\cdot " + P(x) + " = " + n(d)) + "."],
      x: "Esse é o gradiente que treina uma regressão linear: o tamanho do erro (o resíduo) vezes a entrada. A descida anda contra ele, e com isso a previsão se aproxima do valor real." };
  } };

  G.cadeia = { t: "Regra da cadeia", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.int(-3, 4), k = R.pick([2, 3]), x0 = R.int(-2, 2), u = a * x0 + b, fora = k * Math.pow(u, k - 1), d = fora * a;
    const ex = k === 2 ? "" : "^{" + (k - 1) + "}";
    return { q: "Calcule " + $("\\dfrac{dy}{dx}") + " em " + $("x = " + n(x0)) + " para " + $("y = (" + aff(a, b) + ")^{" + k + "}") + ".", v: d, d: { a, b, k, x0 },
      ops: [{ v: fora, why: "esqueceu de multiplicar pela derivada de dentro (" + nt(a) + ")", det: "É só a derivada de fora, " + $(n(fora)) + ": faltou multiplicar pela de dentro, " + $("u' = " + n(a)) + "." },
            { v: k * Math.pow(x0, k - 1) * a, why: "avaliou a de fora em x, não em u",
              det: "A derivada de fora foi calculada em " + $("x = " + n(x0)) + ", mas ela vale no valor de dentro, " + $("u = " + n(u)) + "." },
            { v: Math.pow(u, k), why: "calculou y, não a derivada", det: "É " + $("y = " + P(u) + "^{" + k + "} = " + n(Math.pow(u, k))) + ", o valor da função. A pergunta pede a inclinação." },
            { v: Math.pow(u, k - 1) * a, why: "esqueceu de baixar o expoente " + k,
              det: "Faltou o " + k + " que desce na derivada de fora: " + $("(u^{" + k + "})' = " + k + "u" + ex) + ". Sem ele, sobra " + $(P(u) + ex + "\\cdot " + P(a) + " = " + n(Math.pow(u, k - 1) * a)) + "." },
            { v: fora + a, why: "somou as derivadas em vez de multiplicar",
              det: "É " + $(n(fora) + " + " + P(a) + " = " + n(fora + a)) + ": as duas derivadas foram somadas. Na regra da cadeia, elas se multiplicam." }],
      passos: ["Chame a parte de dentro de " + $("u = " + aff(a, b)) + ". Em " + $("x = " + n(x0)) + ": " + $("u = " + n(u)) + ", e a derivada de dentro é " + $("u' = " + n(a)) + ".",
               "Derivada de fora, calculada em " + $("u") + ": " + $("\\dfrac{dy}{du} = " + k + "u" + ex + " = " + k + "\\cdot " + P(u) + ex + " = " + n(fora)) + ".",
               "Multiplique as duas: " + $("\\dfrac{dy}{dx} = " + n(fora) + "\\cdot " + P(a) + " = " + n(d)) + "."],
      x: "Na regra da cadeia, a derivada de uma função dentro de outra é a derivada de fora (calculada no valor de dentro) vezes a derivada de dentro. O backpropagation é essa regra aplicada camada por camada." };
  } };

  G.cadeialn = { t: "Regra da cadeia com logaritmo", f: (R, p) => {
    let a, b, x0, u; do { a = R.pick([1, 2, 3, 4, -1, -2]); b = R.int(-3, 6); x0 = R.int(-2, 3); u = a * x0 + b; } while (u <= 0);
    return { q: "Calcule " + $("\\dfrac{dy}{dx}") + " em " + $("x = " + n(x0)) + " para " + $("y = \\ln(" + aff(a, b) + ")") + ".", v: a / u, casas: 3, d: { a, b, x0 },
      ops: [{ v: 1 / u, why: "esqueceu a derivada de dentro (" + nt(a) + ")", det: "É " + $("\\dfrac{1}{" + n(u) + "}") + ": faltou multiplicar pela derivada de dentro, " + $("u' = " + n(a)) + "." },
            { v: Math.log(u), why: "calculou y, não a derivada", det: "É " + $("y = \\ln " + n(u) + " \\approx " + n(Math.log(u), 3)) + ", o valor da função. A pergunta pede a derivada." },
            { v: u / a, why: "inverteu a fração", det: "É " + $("\\dfrac{" + n(u) + "}{" + n(a) + "}") + ": a fração está de cabeça para baixo. A derivada do ln é " + $("\\dfrac{u'}{u}") + ", com a derivada de dentro em cima." }],
      passos: ["Regra: " + $("\\dfrac{d}{dx}\\ln u = \\dfrac{u'}{u}") + ", com " + $("u = " + aff(a, b)) + ".",
               "Em " + $("x = " + n(x0)) + ": " + $("u = " + n(u)) + " e " + $("u' = " + n(a)) + ".",
               "Divida: " + $("\\dfrac{" + n(a) + "}{" + n(u) + "} \\approx " + n(a / u, 3)) + "."],
      x: "A derivada de " + $("\\ln x") + " é " + $("1/x") + "; com a regra da cadeia, a de " + $("\\ln u") + " vira " + $("u'/u") + ". Essa conta aparece na derivada da entropia cruzada e da log-verossimilhança." };
  } };

  G.cadeia3 = { t: "Regra da cadeia com três elos", f: (R, p) => {
    const m = R.pick([2, 3, -1, -2]), pp = R.pick([2, 3, -2]), qq = R.int(-3, 3), x0 = R.int(-2, 2), v = m * x0, u = pp * v + qq, d = 2 * u * pp * m;
    return { q: "Com " + $("y = u^2") + ", " + $("u = " + aff(pp, qq, "v")) + " e " + $("v = " + n(m) + "x") + ", quanto vale " + $("\\dfrac{dy}{dx}") + " em " + $("x = " + n(x0)) + "?",
      v: d, d: { m, pp, qq, x0 },
      ops: [{ v: 2 * u * pp, why: "esqueceu o último elo (dv/dx)", det: "É " + $(n(2 * u) + "\\cdot " + P(pp) + " = " + n(2 * u * pp)) + ": faltou o último elo, " + $("\\dfrac{dv}{dx} = " + n(m)) + "." },
            { v: 2 * u + pp + m, why: "somou os elos em vez de multiplicar", det: "É " + $(n(2 * u) + " + " + P(pp) + " + " + P(m) + " = " + n(2 * u + pp + m)) + ": os elos foram somados. Na regra da cadeia, eles se multiplicam." },
            { v: 2 * x0 * pp * m, why: "avaliou o 2u em x, não em u", det: "É " + $("2\\cdot " + P(x0) + "\\cdot " + P(pp) + "\\cdot " + P(m) + " = " + n(2 * x0 * pp * m)) + ": o " + $("2u") + " foi calculado com " + $("x = " + n(x0)) + ", mas precisa do valor de " + $("u = " + n(u)) + "." }],
      passos: ["Ida, calculando os valores: " + $("v = " + n(m) + "\\cdot " + P(x0) + " = " + n(v)) + " e " + $("u = " + n(pp) + "\\cdot " + P(v) + (qq ? " " + sg(qq) : "") + " = " + n(u)) + ".",
               "Volta, com a derivada de cada elo: " + $("\\dfrac{dy}{du} = 2u = " + n(2 * u)) + ", " + $("\\dfrac{du}{dv} = " + n(pp)) + " e " + $("\\dfrac{dv}{dx} = " + n(m)) + ".",
               "Multiplique os elos: " + $("\\dfrac{dy}{dx} = " + n(2 * u) + "\\cdot " + P(pp) + "\\cdot " + P(m) + " = " + n(d)) + "."],
      x: "Com vários elos, a regra da cadeia multiplica as derivadas de todos eles. É exatamente o que o backpropagation faz: uma ida para calcular os valores e uma volta multiplicando as derivadas locais." };
  } };

  G.passo1 = { t: "Um passo de treino de um neurônio", f: (R, p) => {
    const w = R.pick([0, 0.5, 1, 2, -1]), b = R.pick([0, 1, -1]), x = R.pick([1, 2, 3, -1]), y = R.int(-2, 6), eta = R.pick([0.1, 0.05, 0.01]);
    const yh = w * x + b, r = yh - y, g = 2 * r * x, wn = w - eta * g;
    return { q: "Um neurônio linear faz " + $("\\hat y = wx + b") + " com perda " + $("L = (\\hat y - y)^2") + ". Com " + $("w = " + n(w)) + ", " + $("b = " + n(b)) + ", " +
             $("x = " + n(x)) + ", " + $("y = " + n(y)) + " e " + $("\\eta = " + n(eta)) + ", quanto vale w depois de um passo de descida do gradiente?", v: wn, casas: 3, d: { w, b, x, y, eta },
      ops: [{ v: w + eta * g, why: "somou o gradiente (subiu a ladeira)",
              det: "É " + $(n(w) + " + " + n(eta) + "\\cdot " + P(g) + " = " + n(w + eta * g, 3)) + ": andou a favor do gradiente, ou seja, morro acima. A descida subtrai: " + $("w - \\eta\\,g") + "." },
            { v: w - g, why: "esqueceu a taxa de aprendizado",
              det: "É " + $(n(w) + " - " + P(g) + " = " + n(w - g, 3)) + ": o gradiente inteiro, sem a taxa. O passo é " + $("\\eta = " + n(eta)) + " vezes o gradiente." },
            { v: w - eta * 2 * r, why: "esqueceu o x no gradiente",
              det: "O gradiente ficou " + $("2(\\hat y - y) = " + n(2 * r)) + ", sem o " + $("x") + ". Pela regra da cadeia, " + $("\\dfrac{\\partial \\hat y}{\\partial w} = x = " + n(x)) + " entra multiplicando." },
            { v: w - eta * r * x, why: "esqueceu o 2 da derivada",
              det: "O gradiente ficou " + $("(\\hat y - y)\\,x = " + n(r * x)) + ", sem o 2: a derivada de " + $("(\\hat y - y)^2") + " é " + $("2(\\hat y - y)") + ", vezes a derivada de dentro." },
            { v: w - eta * 2 * (w * x - y) * x, why: "esqueceu o viés na previsão",
              det: "A previsão ficou " + $("wx = " + n(w * x)) + ", sem o viés " + $("b = " + n(b)) + ". O certo é " + $("\\hat y = wx + b = " + n(yh)) + ", e o gradiente sai dele." }],
      passos: ["Previsão: " + $("\\hat y = " + n(w) + "\\cdot " + P(x) + " + " + P(b) + " = " + n(yh)) + ".",
               "Gradiente: " + $("\\dfrac{\\partial L}{\\partial w} = 2(\\hat y - y)\\,x = 2\\cdot (" + n(yh) + " - " + P(y) + ")\\cdot " + P(x) + " = " + n(g)) + ".",
               "Passo de descida: " + $("w \\leftarrow " + n(w) + " - " + n(eta) + "\\cdot " + P(g) + " = " + n(wn, 3)) + "."],
      x: "Um passo de treino é sempre igual: prever, medir o erro, calcular o gradiente (pela regra da cadeia) e andar um pouquinho no sentido contrário a ele. A taxa de aprendizado decide o tamanho do passo." };
  } };

  G.sigd = { t: "Derivada da sigmoide", f: (R, p) => {
    const s = R.pick([0.5, 0.1, 0.2, 0.25, 0.4, 0.6, 0.75, 0.8, 0.9]);
    return { q: "Se " + $("\\sigma(z) = " + n(s)) + ", quanto vale a derivada " + $("\\sigma'(z)") + "?", v: s * (1 - s), casas: 4, d: { s },
      ops: [{ v: s, why: "repetiu o σ(z)", det: "É o próprio " + $("\\sigma(z)") + ". A derivada ainda multiplica ele por " + $("1 - \\sigma(z) = " + n(1 - s)) + "." },
            { v: 1 - s, why: "fez só 1 − σ", det: "É só " + $("1 - \\sigma(z) = " + n(1 - s)) + ": falta multiplicar por " + $("\\sigma(z) = " + n(s)) + "." },
            { v: s * s, why: "elevou σ ao quadrado", det: "É " + $(n(s) + "^2 = " + n(s * s, 4)) + ". A fórmula é " + $("\\sigma(1 - \\sigma)") + ", e não " + $("\\sigma^2") + "." }],
      passos: ["Use a fórmula da derivada da sigmoide: " + $("\\sigma'(z) = \\sigma(z)\\,(1 - \\sigma(z))") + ".",
               "Substitua: " + $(n(s) + "\\cdot (1 - " + n(s) + ") = " + n(s) + "\\cdot " + n(1 - s) + " = " + n(s * (1 - s), 4)) + "."],
      x: "A derivada da sigmoide sai dela mesma, sem precisar de " + $("z") + ". O maior valor possível é 0,25 (quando " + $("\\sigma = 0{,}5") + "): por isso a sigmoide enfraquece o gradiente a cada camada em redes fundas." };
  } };

  G.relud = { t: "Derivada da ReLU", f: (R, p) => {
    let z; do { z = R.vec(4, -3, 3).map(v => (v === 0 ? 1 : v) + R.pick([0, 0.5])); } while (!z.some(v => v < 0) || !z.some(v => v > 0));
    const d = z.map(v => (v > 0 ? 1 : 0));
    return { q: "Para " + $("z = " + V(z)) + ", qual é a derivada da ReLU em cada posição?", v: d, d: { z },
      ops: [{ v: z.map(v => Math.max(0, v)), why: "calculou a ReLU, não a derivada", det: "Esse é o valor da ReLU em cada posição. A derivada é a inclinação: 1 onde " + $("z > 0") + " e 0 onde " + $("z < 0") + "." },
            { v: z.map(v => Math.sign(v)), why: "pôs −1 onde z é negativo", det: "Onde " + $("z < 0") + ", a ReLU é constante (vale 0), e a inclinação de uma constante é 0, e não −1." },
            { v: z.map(() => 1), why: "achou que a derivada é sempre 1", det: "A inclinação 1 vale só onde " + $("z > 0") + ". Na parte negativa, a ReLU é plana: derivada 0." }],
      passos: ["A ReLU é " + $("\\max(0, z)") + ": igual a " + $("z") + " quando " + $("z > 0") + " (inclinação 1) e igual a 0 quando " + $("z < 0") + " (inclinação 0).",
               "Posição por posição: " + $(z.map(v => n(v) + " \\to " + (v > 0 ? "1" : "0")).join(",\\quad ")) + ".",
               "Resultado: " + $(V(d)) + "."],
      x: "A derivada da ReLU é 1 ou 0: o gradiente passa inteiro pelos neurônios ativos e é bloqueado nos inativos. Isso evita o gradiente que some das sigmoides, mas um neurônio sempre negativo para de aprender (a ReLU morta)." };
  } };

  G.tanhd = { t: "Derivada da tangente hiperbólica", f: (R, p) => {
    const t = R.pick([0, 0.2, 0.5, 0.6, 0.8, 0.9, -0.5, -0.8]);
    return { q: "Se " + $("\\tanh(z) = " + n(t)) + ", quanto vale " + $("\\tanh'(z)") + "?", v: 1 - t * t, d: { t },
      ops: [{ v: 1 - t, why: "esqueceu de elevar ao quadrado", det: "É " + $("1 - " + P(t) + " = " + n(1 - t)) + ": faltou elevar ao quadrado. A fórmula é " + $("1 - \\tanh^2(z)") + "." },
            { v: t * (1 - t), why: "usou a fórmula da sigmoide", det: "É " + $(n(t) + "\\cdot (1 - " + n(t) + ")") + ": essa é a fórmula da sigmoide. A da tangente hiperbólica é " + $("1 - \\tanh^2") + "." },
            { v: t * t, why: "fez só tanh²", det: "É " + $(P(t) + "^2 = " + n(t * t)) + ": falta subtrair de 1." }],
      passos: ["Use a fórmula: " + $("\\tanh'(z) = 1 - \\tanh^2(z)") + ".",
               "Eleve ao quadrado: " + $(P(t) + "^2 = " + n(t * t)) + ". Subtraia de 1: " + $("1 - " + n(t * t) + " = " + n(1 - t * t)) + "."],
      x: "Como a sigmoide, a derivada da tangente hiperbólica sai dela mesma. O máximo é 1 (em " + $("z = 0") + "), quatro vezes o da sigmoide, mas ela também satura nas pontas, onde a derivada vai a zero." };
  } };

  G.vanish = { t: "Gradiente que some (vanishing gradient)", f: (R, p) => {
    const k = R.pick([2, 3, 4, 5, 6]), v = Math.pow(0.25, k);
    const fv = x => (x < 0.01 ? sci(x) : n(x, 4));
    return { q: "A derivada da sigmoide é no máximo 0,25. Numa rede com " + k + " camadas sigmoide, por quanto o gradiente que chega à 1ª camada fica multiplicado, no melhor caso?",
      v, casas: 6, fmt: x => $(fv(x)), d: { k },
      ops: [{ v: 0.25 * k, why: "somou em vez de multiplicar", det: "É " + $("0{,}25\\cdot " + k + " = " + n(0.25 * k)) + ": os fatores foram somados. Pela regra da cadeia, as derivadas das camadas se multiplicam." },
            { v: 0.25, why: "considerou só uma camada", det: "É o fator de uma camada só. Com " + k + " camadas, ele se multiplica " + k + " vezes." },
            { v: Math.pow(0.25, k - 1), why: "contou uma camada a menos", det: "É " + $("0{,}25^{" + (k - 1) + "} = " + fv(Math.pow(0.25, k - 1))) + ": faltou uma camada. São " + k + " fatores." }],
      passos: ["Pela regra da cadeia, o gradiente que chega à 1ª camada é o produto das derivadas de todas as camadas.",
               "No melhor caso, cada sigmoide contribui com 0,25: são " + k + " fatores, " + $("0{,}25^{" + k + "}") + ".",
               "Calcule: " + $("0{,}25^{" + k + "} = " + fv(v)) + "."],
      x: "Multiplicar muitos números menores que 1 faz o resultado sumir rápido: é o gradiente que some (vanishing gradient). Por isso redes fundas usam ReLU (derivada 1 na parte ativa), conexões residuais e normalização." };
  } };

  G.parcial = { t: "Derivada parcial", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-4, 4), c = R.nz(-3, 3), x0 = R.int(-2, 3), y0 = R.int(-2, 3), qual = R.pick(["x", "y"]);
    const fx = 2 * a * x0 + b * y0, fy = b * x0 + 2 * c * y0, v = qual === "x" ? fx : fy, outra = qual === "x" ? "y" : "x";
    const semCruz = qual === "x" ? 2 * a * x0 : 2 * c * y0, cruz = qual === "x" ? b * y0 : b * x0;
    return { q: "Para " + $("f(x, y) = " + lin([a, b, c], ["x^2", "xy", "y^2"])) + ", quanto vale " + $("\\dfrac{\\partial f}{\\partial " + qual + "}") + " no ponto " + ponto(x0, y0) + "?",
      v, d: { a, b, c, x0, y0, qual },
      ops: [{ v: qual === "x" ? fy : fx, why: "derivou em relação à outra variável",
              det: "Essa é a derivada em relação a " + $(outra) + ", " + $(n(qual === "x" ? fy : fx)) + ". A pergunta pede a derivada em relação a " + $(qual) + "." },
            { v: semCruz, why: "esqueceu o termo cruzado",
              det: "Faltou a parte do termo " + $(lin([b], ["xy"])) + ": derivando em " + $(qual) + ", o " + $(outra) + " fica como número, e esse termo vira " + $(n(b) + outra) + ", que no ponto vale " + $(n(cruz)) + "." },
            { v: fx + fy, why: "derivou nas duas variáveis",
              det: "É a soma das duas parciais, " + $(n(fx) + " + " + P(fy) + " = " + n(fx + fy)) + ". A parcial deriva só em " + $(qual) + ", com a outra variável congelada." }],
      passos: qual === "x"
        ? ["Congele " + $("y") + " (trate como número) e derive em " + $("x") + ": " + $(lin([a], ["x^2"]) + " \\to " + n(2 * a) + "x") + ", " + $(lin([b], ["xy"]) + " \\to " + n(b) + "y") + " e " + $(lin([c], ["y^2"]) + " \\to 0") + ".",
           "Então " + $("\\dfrac{\\partial f}{\\partial x} = " + n(2 * a) + "x " + sg(b) + "y") + ".",
           "No ponto " + ponto(x0, y0) + ": " + $(n(2 * a) + "\\cdot " + P(x0) + " + " + P(b) + "\\cdot " + P(y0) + " = " + n(fx)) + "."]
        : ["Congele " + $("x") + " (trate como número) e derive em " + $("y") + ": " + $(lin([a], ["x^2"]) + " \\to 0") + ", " + $(lin([b], ["xy"]) + " \\to " + n(b) + "x") + " e " + $(lin([c], ["y^2"]) + " \\to " + n(2 * c) + "y") + ".",
           "Então " + $("\\dfrac{\\partial f}{\\partial y} = " + n(b) + "x " + sg(2 * c) + "y") + ".",
           "No ponto " + ponto(x0, y0) + ": " + $(n(b) + "\\cdot " + P(x0) + " + " + P(2 * c) + "\\cdot " + P(y0) + " = " + n(fy)) + "."],
      x: "A derivada parcial mede como " + $("f") + " muda quando só uma variável se mexe e as outras ficam paradas. Na prática, trate as outras variáveis como números e derive normalmente." };
  } };

  G.grad = { t: "Vetor gradiente", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-3, 3), c = R.int(-3, 3), x0 = R.int(-2, 3), y0 = R.int(-2, 3);
    const g = [2 * a * x0 + c * y0, 2 * b * y0 + c * x0];
    return { q: "Calcule " + $("\\nabla f") + " no ponto " + ponto(x0, y0) + " para " + $("f(x, y) = " + lin([a, b, c], ["x^2", "y^2", "xy"])) + ".", v: g, d: { a, b, c, x0, y0 },
      ops: [{ v: [g[1], g[0]], why: "trocou as componentes",
              det: "As componentes estão invertidas: a 1ª é " + $("\\partial f/\\partial x = " + n(g[0])) + ", e a 2ª, " + $("\\partial f/\\partial y = " + n(g[1])) + "." },
            { v: [a * x0 + c * y0, b * y0 + c * x0], why: "esqueceu o 2 dos quadrados",
              det: "Faltou o 2 na derivada dos quadrados: " + $("(x^2)' = 2x") + ", então " + $(lin([a], ["x^2"])) + " dá " + $(n(2 * a) + "x") + ", e " + $(lin([b], ["y^2"])) + " dá " + $(n(2 * b) + "y") + "." },
            { v: [2 * a * x0, 2 * b * y0], why: "esqueceu o termo cruzado xy",
              det: "Faltou o termo " + $(lin([c], ["xy"])) + ": ele contribui com " + $(n(c) + "y") + " na 1ª componente e com " + $(n(c) + "x") + " na 2ª." }],
      passos: ["Derive em " + $("x") + ", com " + $("y") + " congelado: " + $("\\dfrac{\\partial f}{\\partial x} = " + n(2 * a) + "x" + (c ? " " + sg(c) + "y" : "")) + ".",
               "Derive em " + $("y") + ", com " + $("x") + " congelado: " + $("\\dfrac{\\partial f}{\\partial y} = " + n(2 * b) + "y" + (c ? " " + sg(c) + "x" : "")) + ".",
               "No ponto " + ponto(x0, y0) + ": " + $("\\nabla f = (" + n(2 * a) + "\\cdot " + P(x0) + (c ? " + " + P(c) + "\\cdot " + P(y0) : "") + ",\\ " +
               n(2 * b) + "\\cdot " + P(y0) + (c ? " + " + P(c) + "\\cdot " + P(x0) : "") + ") = " + V(g)) + "."],
      x: "O gradiente junta as derivadas parciais num vetor: cada componente diz quanto " + $("f") + " cresce ao mexer numa variável. Ele aponta para onde " + $("f") + " sobe mais rápido." };
  } };

  G.graddir = { t: "Direção da descida mais rápida", f: (R, p) => {
    const g = [R.nz(-6, 6), R.nz(-6, 6)], v = g.map(x => -x);
    return { q: "Num ponto, " + $("\\nabla L = " + V(g)) + ". Em que direção andar para a perda <b>cair</b> o mais rápido possível?", v, d: { g },
      ops: [{ v: g.slice(), why: "esse é o sentido da subida mais rápida", det: "Esse é o próprio gradiente: ele aponta para onde a perda sobe mais rápido. Para descer, ande no sentido oposto." },
            { v: [-g[1], g[0]], why: "perpendicular: anda pela curva de nível, sem descer",
              det: "Essa direção é perpendicular ao gradiente (o produto escalar com ele dá zero): por ela, a perda quase não muda, como andar em volta de um morro sem subir nem descer." },
            { v: [g[1], g[0]], why: "trocou as componentes", det: "As componentes trocaram de lugar, e a direção mudou. A descida mais rápida é exatamente " + $("-\\nabla L") + ": troque só os sinais." }],
      passos: ["O gradiente, " + $("\\nabla L = " + V(g)) + ", aponta para a subida mais íngreme.",
               "A descida mais rápida é o sentido oposto: troque o sinal das duas componentes, " + $("-\\nabla L = " + V(v)) + "."],
      x: "A descida do gradiente anda sempre contra o gradiente, porque essa é a direção em que a perda cai mais rápido perto do ponto. O tamanho do passo fica por conta da taxa de aprendizado." };
  } };

  G.hess = { t: "Matriz Hessiana", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-4, 4), c = R.nz(-3, 3);
    return { q: "Qual é a Hessiana de " + $("f(x, y) = " + lin([a, b, c], ["x^2", "xy", "y^2"])) + "?", v: [[2 * a, b], [b, 2 * c]], d: { a, b, c },
      ops: [{ v: [[a, b], [b, c]], why: "esqueceu o 2 das derivadas segundas", det: "Na diagonal faltou o 2: a derivada segunda de " + $(lin([a], ["x^2"])) + " é " + $(n(2 * a)) + ", e não " + $(n(a)) + "." },
            { v: [[2 * a, 2 * b], [2 * b, 2 * c]], why: "dobrou o termo cruzado", det: "Fora da diagonal, o certo é " + $(n(b)) + ": derivando " + $(lin([b], ["xy"])) + " em " + $("x") + " e depois em " + $("y") + ", sobra só o " + $(n(b)) + "." },
            { v: [[2 * a, 0], [0, 2 * c]], why: "ignorou o termo cruzado", det: "Faltou o termo cruzado, " + $("f_{xy} = " + n(b)) + ", que vai fora da diagonal (nas duas posições)." }],
      passos: ["Derivadas primeiras: " + $("f_x = " + n(2 * a) + "x " + sg(b) + "y") + " e " + $("f_y = " + n(b) + "x " + sg(2 * c) + "y") + ".",
               "Derivadas segundas: " + $("f_{xx} = " + n(2 * a)) + ", " + $("f_{yy} = " + n(2 * c)) + " e " + $("f_{xy} = f_{yx} = " + n(b)) + ".",
               "Monte a matriz: " + $("H = " + M([[2 * a, b], [b, 2 * c]])) + "."],
      x: "A Hessiana guarda as derivadas segundas: a curvatura da função em cada direção. Ela é simétrica (" + $("f_{xy} = f_{yx}") + ") e, num ponto crítico, os autovalores dela dizem se o ponto é mínimo, máximo ou sela." };
  } };

  const SELA = { min: "Mínimo local: curva para cima em todas as direções", max: "Máximo local: curva para baixo em todas as direções",
                 sela: "Ponto de sela: sobe numa direção e desce em outra", nd: "Não dá para saber sem derivadas de ordem maior" };
  G.sela = { t: "Mínimo, máximo ou ponto de sela", f: (R, p) => {
    let H, det; do { const q = R.int(-3, 3); H = [[R.nz(-5, 5), q], [q, R.nz(-5, 5)]]; det = H[0][0] * H[1][1] - q * q; } while (det === 0);
    const cat = det < 0 ? "sela" : H[0][0] > 0 ? "min" : "max";
    const aqui = "Aqui " + $("\\det H = " + n(det)) + (det > 0 ? " e " + $("H_{11} = " + n(H[0][0])) : "") + ".";
    const W = { min: "pede det > 0 e H₁₁ > 0", max: "pede det > 0 e H₁₁ < 0", sela: "pede det < 0", nd: "com det ≠ 0, a Hessiana decide" };
    const D = { min: "Mínimo exigiria " + $("\\det H > 0") + " e " + $("H_{11} > 0") + ". " + aqui, max: "Máximo exigiria " + $("\\det H > 0") + " e " + $("H_{11} < 0") + ". " + aqui,
                sela: "Ponto de sela exigiria " + $("\\det H < 0") + " (autovalores com sinais opostos). " + aqui,
                nd: "Dá para saber: como " + $("\\det H \\neq 0") + ", a Hessiana sozinha decide. Só quando o determinante é zero é que ela não basta." };
    return { q: "Num ponto crítico (gradiente zero), a Hessiana é " + $("H = " + M(H)) + ". Que tipo de ponto é?", v: cat, fmt: c => SELA[c], d: { H },
      ops: ["min", "max", "sela", "nd"].filter(c => c !== cat).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Calcule o determinante: " + $("\\det H = " + P(H[0][0]) + "\\cdot " + P(H[1][1]) + " - " + P(H[0][1]) + "^2 = " + n(H[0][0] * H[1][1]) + " - " + n(H[0][1] * H[0][1]) + " = " + n(det)) + ".",
               det < 0 ? "Negativo: os dois autovalores têm sinais opostos (a função sobe numa direção e desce na outra). É ponto de sela."
                       : "Positivo: os dois autovalores têm o mesmo sinal. Olhe " + $("H_{11} = " + n(H[0][0])) + ": " + (H[0][0] > 0 ? "positivo, então os dois são positivos, e é mínimo." : "negativo, então os dois são negativos, e é máximo.")],
      x: "Num ponto crítico, a Hessiana faz o papel da segunda derivada: autovalores todos positivos dão um vale (mínimo), todos negativos dão um topo (máximo), e sinais misturados dão uma sela. Em redes neurais, as selas são bem mais comuns que os mínimos ruins." };
  } };

  G.jacob = { t: "Matriz Jacobiana", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-3, 3), x0 = R.int(-2, 3), y0 = R.int(-2, 3);
    const J = [[2 * x0, a], [b * y0, b * x0]];
    return { q: "Para " + $("F(x, y) = (x^2 " + sg(a) + "y,\\ " + n(b) + "xy)") + ", qual é a Jacobiana no ponto " + ponto(x0, y0) + "?", v: J, d: { a, b, x0, y0 },
      ops: [{ v: [[J[0][0], J[1][0]], [J[0][1], J[1][1]]], why: "montou a transposta (colunas no lugar das linhas)",
              det: "Linhas e colunas estão trocadas. Na Jacobiana, cada linha é uma saída (" + $("F_1") + ", " + $("F_2") + ") e cada coluna é uma variável (" + $("x") + ", " + $("y") + ")." },
            { v: [[2 * x0, a], [b * x0, b * y0]], why: "trocou as derivadas de xy",
              det: "Na 2ª linha, as derivadas de " + $(n(b) + "xy") + " estão trocadas: em relação a " + $("x") + " sobra " + $(n(b) + "y") + ", e em relação a " + $("y") + " sobra " + $(n(b) + "x") + "." },
            { v: [[x0 * x0, a * y0], [b * x0 * y0, b * x0 * y0]], why: "calculou os valores, não as derivadas",
              det: "Esses são valores das próprias funções no ponto, e não as derivadas. A Jacobiana guarda as derivadas parciais de cada saída." }],
      passos: ["1ª linha, derivadas de " + $("F_1 = x^2 " + sg(a) + "y") + ": " + $("\\dfrac{\\partial F_1}{\\partial x} = 2x") + " e " + $("\\dfrac{\\partial F_1}{\\partial y} = " + n(a)) + ".",
               "2ª linha, derivadas de " + $("F_2 = " + n(b) + "xy") + ": " + $("\\dfrac{\\partial F_2}{\\partial x} = " + n(b) + "y") + " e " + $("\\dfrac{\\partial F_2}{\\partial y} = " + n(b) + "x") + ".",
               "No ponto " + ponto(x0, y0) + ": " + $("J = " + M(J)) + "."],
      x: "A Jacobiana generaliza o gradiente para funções com várias saídas: uma linha por saída e uma coluna por variável. O backpropagation multiplica Jacobianas, camada por camada." };
  } };

  G.gdpasso = { t: "Um passo de descida do gradiente", f: (R, p) => {
    const c = R.nz(-3, 6), w0 = R.int(-4, 6), eta = R.pick([0.1, 0.2, 0.25, 0.5, 0.05]), g = 2 * (w0 - c), w1 = w0 - eta * g;
    return { q: "Para " + $("L(w) = (w " + sg(-c) + ")^2") + ", com " + $("w_0 = " + n(w0)) + " e " + $("\\eta = " + n(eta)) + ", quanto vale " + $("w_1") + "?", v: w1, casas: 3, d: { c, w0, eta },
      ops: [{ v: w0 + eta * g, why: "somou o gradiente (subiu)", det: "É " + $(n(w0) + " + " + n(eta) + "\\cdot " + P(g) + " = " + n(w0 + eta * g, 3)) + ": andou a favor do gradiente, morro acima. A descida subtrai." },
            { v: w0 - g, why: "esqueceu a taxa de aprendizado", det: "É " + $(n(w0) + " - " + P(g) + " = " + n(w0 - g, 3)) + ": o gradiente inteiro, sem a taxa " + $("\\eta = " + n(eta)) + "." },
            { v: w0 - eta * (w0 - c), why: "esqueceu o 2 da derivada", det: "O gradiente ficou " + $(n(w0 - c)) + ", sem o 2: a derivada de " + $("(w " + sg(-c) + ")^2") + " é " + $("2(w " + sg(-c) + ")") + "." }],
      passos: ["Derive a perda: " + $("L'(w) = 2(w " + sg(-c) + ")") + ".",
               "No ponto " + $("w_0 = " + n(w0)) + ": " + $("L'(" + n(w0) + ") = 2\\cdot (" + n(w0) + " " + sg(-c) + ") = " + n(g)) + ".",
               "Dê o passo: " + $("w_1 = w_0 - \\eta\\,L'(w_0) = " + n(w0) + " - " + n(eta) + "\\cdot " + P(g) + " = " + n(w1, 3)) + "."],
      x: "A descida do gradiente anda contra a inclinação: se a perda sobe para a direita (derivada positiva), o passo vai para a esquerda, e vice-versa. O mínimo de " + $("(w " + sg(-c) + ")^2") + " está em " + $("w = " + n(c)) + ", e cada passo chega mais perto dele." };
  } };

  G.gd2 = { t: "Dois passos de descida do gradiente", f: (R, p) => {
    const c = R.nz(-2, 5), w0 = R.int(-3, 6), eta = R.pick([0.1, 0.25, 0.5]), g = w => 2 * (w - c);
    const w1 = w0 - eta * g(w0), w2 = w1 - eta * g(w1);
    const s1 = w0 - eta * (w0 - c), s2 = s1 - eta * (s1 - c), u1 = w0 + eta * g(w0), u2 = u1 + eta * g(u1);   // sem o 2 / subindo
    return { q: "Para " + $("L(w) = (w " + sg(-c) + ")^2") + ", " + $("w_0 = " + n(w0)) + " e " + $("\\eta = " + n(eta)) + ", quanto vale " + $("w_2") + " (dois passos)?", v: w2, casas: 3, d: { c, w0, eta },
      ops: [{ v: w1, why: "deu um passo só", det: "Esse é " + $("w_1 = " + n(w1, 3)) + ", depois de um passo. A pergunta pede dois." },
            { v: w0 - 2 * eta * g(w0), why: "repetiu o gradiente do 1º passo",
              det: "O 2º passo usou o gradiente antigo, " + $(n(g(w0))) + ". Depois do 1º passo, o gradiente muda: em " + $("w_1") + ", ele vale " + $(n(g(w1), 3)) + "." },
            { v: w1 + eta * g(w1), why: "no 2º passo, subiu em vez de descer",
              det: "No 2º passo o gradiente foi somado: " + $(n(w1, 3) + " + " + n(eta) + "\\cdot " + P3(g(w1)) + " = " + n(w1 + eta * g(w1), 3)) + ". A descida sempre subtrai." },
            { v: s2, why: "esqueceu o 2 da derivada",
              det: "Sem o 2, o gradiente vira " + $("w " + sg(-c)) + ", e cada passo anda a metade: " + $("w_1 = " + n(s1, 3)) + " e " + $("w_2 = " + n(s2, 3)) + ". A derivada de " + $("(w " + sg(-c) + ")^2") + " é " + $("2(w " + sg(-c) + ")") + "." },
            { v: u2, why: "subiu nos dois passos",
              det: "Os dois passos andaram a favor do gradiente, morro acima: " + $("w_1 = " + n(u1, 3)) + " e " + $("w_2 = " + n(u2, 3)) + ". A descida subtrai " + $("\\eta\\,L'(w)") + "." }],
      passos: ["Derivada: " + $("L'(w) = 2(w " + sg(-c) + ")") + ".",
               "1º passo: " + $("L'(" + n(w0) + ") = " + n(g(w0))) + ", então " + $("w_1 = " + n(w0) + " - " + n(eta) + "\\cdot " + P(g(w0)) + " = " + n(w1, 3)) + ".",
               "2º passo, com o gradiente novo: " + $("L'(" + n(w1, 3) + ") = " + n(g(w1), 3)) + ", então " + $("w_2 = " + n(w1, 3) + " - " + n(eta) + "\\cdot " + P3(g(w1)) + " = " + n(w2, 3)) + "."],
      x: "A cada passo o gradiente é calculado de novo, no ponto atual. Perto do mínimo ele fica pequeno, e os passos encolhem sozinhos, mesmo com a taxa fixa." };
  } };

  const REGIME = { suave: "Converge para o mínimo, sem passar dele", oscila: "Converge, mas passa do mínimo e volta (oscila)",
                   diverge: "Diverge: cada passo fica pior", parado: "Fica parado no lugar" };
  G.gdlr = { t: "Taxa de aprendizado grande ou pequena", f: (R, p) => {
    const a = R.pick([0.5, 1, 2]), fat = R.pick([0.4, 0.8, 1.5, 1.8, 2.5, 3]), eta = fat / (2 * a), r = 1 - fat;
    const cat = Math.abs(r) > 1 ? "diverge" : r < 0 ? "oscila" : "suave";
    const aqui = " Aqui o fator é " + $(n(r)) + ".", dw = (2 * a === 1 ? "" : n(2 * a)) + "w";
    const W = { suave: "pede fator entre 0 e 1", oscila: "pede fator entre −1 e 0", diverge: "pede fator com módulo > 1", parado: "pede fator 1 (η = 0)" };
    const D = { suave: "Convergir sem passar do mínimo exige o fator entre 0 e 1." + aqui, oscila: "Oscilar convergindo exige o fator entre −1 e 0." + aqui,
                diverge: "Divergir exige o fator com módulo maior que 1." + aqui, parado: "Ficar parado exigiria o fator igual a 1 (taxa zero)." + aqui + " O w muda a cada passo." };
    return { q: "Para " + $("L(w) = " + n(a) + "w^2") + " (mínimo em w = 0) e " + $("\\eta = " + n(eta, 3)) + ", o que a descida do gradiente faz a partir de w = 1?", v: cat, fmt: c => REGIME[c], d: { a, eta },
      ops: ["suave", "oscila", "diverge", "parado"].filter(c => c !== cat).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Derivada: " + $("L'(w) = " + dw) + ". O passo faz " + $("w \\leftarrow w - " + n(eta, 3) + "\\cdot " + dw + " = (1 - " + n(fat) + ")\\,w") + ".",
               "Calcule o fator: " + $("1 - " + n(fat) + " = " + n(r)) + ". A cada passo, w é multiplicado por " + $(n(r)) + ".",
               "Partindo de " + $("w = 1") + ": " + $([0, 1, 2, 3].map(i => n(Math.pow(r, i), 3)).join(" \\to ") + " \\to \\ldots") + ".",
               cat === "suave" ? "Fator entre 0 e 1: w encolhe sempre do mesmo lado e converge suavemente."
               : cat === "oscila" ? "Fator entre −1 e 0: w troca de sinal a cada passo, mas encolhe. Converge oscilando."
               : "Fator com módulo maior que 1: w cresce a cada passo. A taxa está grande demais, e o treino diverge."],
      x: "Numa parábola, cada passo multiplica a distância até o mínimo por um fator fixo. Taxa pequena: aproximação lenta e suave. Taxa um pouco grande: passa do mínimo e volta. Taxa grande demais: cada passo piora, e a perda explode." };
  } };

  G.minibatch = { t: "Passos por época com mini-batch", f: (R, p) => {
    const N = R.pick([1000, 1200, 2500, 5000, 50000, 60000]), B = R.pick([32, 64, 100, 128, 256]), v = Math.ceil(N / B);
    return { q: "Com " + $(String(N)) + " exemplos de treino e lotes de " + $(String(B)) + ", quantas atualizações de peso acontecem numa época?", v,
      fmt: x => $(Number.isInteger(x) ? String(x) : String(x).replace(".", "{,}")), d: { N, B },
      ops: [{ v: Math.floor(N / B), why: "esqueceu o último lote, que vem incompleto",
              det: "É " + $("\\lfloor " + N + " / " + B + " \\rfloor = " + Math.floor(N / B)) + ": o último lote, com " + (N % B) + " exemplos, ficou de fora. Ele também gera uma atualização." },
            { v: r2(N / B), why: "deixou a divisão quebrada",
              det: "Não existe uma fração de atualização. Cada lote, completo ou não, gera uma atualização: arredonde para cima." },
            { v: N, why: "contou uma atualização por exemplo (SGD puro)",
              det: "Uma atualização por exemplo seria o SGD puro, com lotes de tamanho 1. Com lotes de " + B + ", cada atualização usa " + B + " exemplos de uma vez." }],
      passos: ["Cada lote gera uma atualização de peso: o número de atualizações é o número de lotes.",
               "Divida: " + $(N + " / " + B + (N % B ? " \\approx " : " = ") + n(N / B, 2)) + ".",
               N % B ? "Sobra um lote incompleto, com " + (N % B) + " exemplos, que também conta: arredonde para cima, " + $("\\lceil " + n(N / B, 2) + " \\rceil = " + v) + "."
                     : "A divisão é exata: " + $(String(v)) + " lotes completos."],
      x: "Uma época é uma passada por todos os exemplos de treino. Com mini-batches, cada lote produz um gradiente e uma atualização dos pesos: lotes menores dão mais atualizações por época, porém mais ruidosas." };
  } };

  G.momentum = { t: "Momentum", f: (R, p) => {
    const beta = 0.9, vp = R.pick([0, 1, 2, -1, 0.5]), g = R.pick([1, 2, 3, 4, -2, 5]), v = beta * vp + (1 - beta) * g;
    return { q: "No Momentum, " + $("v_t = \\beta\\,v_{t-1} + (1 - \\beta)\\,g_t") + ". Com " + $("\\beta = 0{,}9") + ", " + $("v_{t-1} = " + n(vp)) + " e " + $("g_t = " + n(g)) + ", quanto vale " + $("v_t") + "?",
      v, casas: 3, d: { vp, g },
      ops: [{ v: beta * vp + g, why: "esqueceu o (1 − β) no gradiente",
              det: "É " + $("0{,}9\\cdot " + P(vp) + " + " + P(g) + " = " + n(beta * vp + g, 3)) + ": o gradiente entrou inteiro. Na média, ele entra com o peso " + $("1 - \\beta = 0{,}1") + "." },
            { v: (1 - beta) * vp + beta * g, why: "trocou os pesos",
              det: "É " + $("0{,}1\\cdot " + P(vp) + " + 0{,}9\\cdot " + P(g) + " = " + n((1 - beta) * vp + beta * g, 3)) + ": os pesos trocaram. O " + $("\\beta = 0{,}9") + " vai na velocidade anterior (a memória), e o 0,1, no gradiente novo." },
            { v: beta * (vp + g), why: "multiplicou tudo por β",
              det: "É " + $("0{,}9\\cdot (" + n(vp) + " + " + P(g) + ") = " + n(beta * (vp + g), 3)) + ": o " + $("\\beta") + " multiplicou tudo. Ele multiplica só a velocidade anterior; o gradiente leva " + $("1 - \\beta") + "." }],
      passos: ["Parte da memória: " + $("\\beta\\,v_{t-1} = 0{,}9\\cdot " + P(vp) + " = " + n(beta * vp, 3)) + ".",
               "Parte do gradiente novo: " + $("(1 - \\beta)\\,g_t = 0{,}1\\cdot " + P(g) + " = " + n(0.1 * g, 3)) + ".",
               "Some: " + $("v_t = " + n(beta * vp, 3) + " + " + P3(0.1 * g) + " = " + n(v, 3)) + "."],
      x: "O momentum é uma média móvel dos gradientes: 90% do que vinha antes e 10% do gradiente novo. Ele dá inércia ao passo, acelera em direções consistentes e amortece o zigue-zague." };
  } };

  G.rmsprop = { t: "RMSprop", f: (R, p) => {
    const beta = 0.9, s = R.pick([0, 1, 2, 4, 0.5]), g = R.pick([1, 2, 3, -2, 4]), v = beta * s + (1 - beta) * g * g;
    return { q: "No RMSprop, " + $("s_t = \\beta\\,s_{t-1} + (1 - \\beta)\\,g_t^2") + ". Com " + $("\\beta = 0{,}9") + ", " + $("s_{t-1} = " + n(s)) + " e " + $("g_t = " + n(g)) + ", quanto vale " + $("s_t") + "?",
      v, casas: 3, d: { s, g },
      ops: [{ v: beta * s + (1 - beta) * g, why: "esqueceu de elevar g ao quadrado",
              det: "É " + $("0{,}9\\cdot " + P(s) + " + 0{,}1\\cdot " + P(g) + " = " + n(beta * s + (1 - beta) * g, 3)) + ": o gradiente entrou sem elevar. O RMSprop acompanha o tamanho do gradiente, por isso usa " + $("g_t^2") + " (que é sempre positivo)." },
            { v: beta * s + g * g, why: "esqueceu o (1 − β)",
              det: "É " + $("0{,}9\\cdot " + P(s) + " + " + P(g) + "^2 = " + n(beta * s + g * g, 3)) + ": o quadrado entrou inteiro, mas na média ele leva o peso 0,1." },
            { v: (1 - beta) * s + beta * g * g, why: "trocou os pesos",
              det: "É " + $("0{,}1\\cdot " + P(s) + " + 0{,}9\\cdot " + P(g) + "^2 = " + n((1 - beta) * s + beta * g * g, 3)) + ": os pesos trocaram. O 0,9 vai na média anterior." }],
      passos: ["Eleve o gradiente ao quadrado: " + $(P(g) + "^2 = " + n(g * g)) + ".",
               "Misture com a média anterior: " + $("s_t = 0{,}9\\cdot " + P(s) + " + 0{,}1\\cdot " + n(g * g) + " = " + n(beta * s, 3) + " + " + n(0.1 * g * g, 3) + " = " + n(v, 3)) + "."],
      x: "O RMSprop guarda uma média dos gradientes ao quadrado e divide cada passo por " + $("\\sqrt{s_t}") + ": direções com gradiente grande andam menos, e as com gradiente pequeno andam mais. É metade da ideia do Adam." };
  } };

  G.adambias = { t: "Adam: correção de viés", f: (R, p) => {
    const b1 = 0.9, g = R.pick([1, 2, 4, 5, -3, 10]), m1 = (1 - b1) * g, mh = m1 / (1 - b1);
    return { q: "No 1º passo do Adam (" + $("m_0 = 0") + ", " + $("\\beta_1 = 0{,}9") + "), o gradiente é " + $("g_1 = " + n(g)) + ". Quanto valem " + $("m_1 = \\beta_1 m_0 + (1 - \\beta_1) g_1") +
             " e a versão corrigida " + $("\\hat m_1 = m_1 / (1 - \\beta_1^1)") + "?", v: [m1, mh], fmt: v => $("m_1 = " + n(v[0], 2) + ",\\ \\hat m_1 = " + n(v[1], 2)), d: { g },
      ops: [{ v: [m1, m1], why: "esqueceu a correção de viés", det: "O " + $("m_1 = " + n(m1, 2)) + " está certo, mas faltou corrigir: dividir por " + $("1 - \\beta_1^1 = 0{,}1") + " dá " + $(n(mh, 2)) + "." },
            { v: [b1 * g, b1 * g / (1 - b1)], why: "trocou β e 1 − β", det: "Os pesos trocaram: o gradiente novo leva " + $("1 - \\beta_1 = 0{,}1") + ", e não 0,9, porque " + $("\\beta_1") + " é o peso da memória (que começa em zero)." },
            { v: [g, g / (1 - b1)], why: "não multiplicou g por (1 − β)", det: "O " + $("m_1") + " ficou igual a " + $("g_1") + ": faltou multiplicar por " + $("1 - \\beta_1 = 0{,}1") + ". E a correção, aplicada em cima dele, inflou o valor." }],
      passos: ["Primeiro momento: " + $("m_1 = 0{,}9\\cdot 0 + 0{,}1\\cdot " + P(g) + " = " + n(m1, 2)) + ".",
               "Ele saiu pequeno demais, porque a média começou do zero. A correção divide por " + $("1 - 0{,}9^1 = 0{,}1") + ".",
               "Corrigido: " + $("\\hat m_1 = " + n(m1, 2) + " / 0{,}1 = " + n(mh, 2)) + ", que é o próprio gradiente."],
      x: "As médias do Adam começam em zero, e nos primeiros passos ficam puxadas para zero. A correção de viés divide por " + $("1 - \\beta^t") + ", que é pequeno no início e vai para 1 com o tempo: ela só pesa nos primeiros passos." };
  } };

  G.warmup = { t: "Aquecimento (warmup) da taxa", f: (R, p) => {
    const em = R.pick([0.001, 0.003, 0.0006, 0.002]), Tw = R.pick([1000, 2000, 500]), t = R.pick([0.1, 0.25, 0.5, 0.75]) * Tw, v = em * t / Tw;
    return { q: "No warmup linear, " + $("\\eta_t = \\eta_{\\max} \\cdot t / T_w") + ". Com " + $("\\eta_{\\max} = " + n(em, 4)) + " e " + $("T_w = " + Tw) + ", quanto vale a taxa no passo " + $("t = " + t) + "?",
      v, casas: 7, fmt: x => $(n(x, 7)), d: { em, Tw, t },
      ops: [{ v: em, why: "usou a taxa cheia, sem aquecimento", det: "É a taxa máxima, " + $(n(em, 4)) + ". No warmup, ela só é alcançada em " + $("t = T_w = " + Tw) + "; antes disso, cresce aos poucos." },
            { v: em * Tw / t, why: "inverteu a fração", det: "É " + $(n(em, 4) + "\\cdot " + Tw + " / " + t) + ": a fração está invertida e deu uma taxa maior que a máxima. É " + $("t / T_w") + ", que vai de 0 a 1." },
            { v: em * t, why: "não dividiu por T_w", det: "É " + $(n(em, 4) + "\\cdot " + t + " = " + n(em * t, 4)) + ": faltou dividir por " + $("T_w = " + Tw) + "." }],
      passos: ["Que fração do aquecimento já passou: " + $("t / T_w = " + t + " / " + Tw + " = " + n(t / Tw, 2)) + ".",
               "Multiplique pela taxa máxima: " + $("\\eta_{" + t + "} = " + n(em, 4) + "\\cdot " + n(t / Tw, 2) + " = " + n(v, 7)) + "."],
      x: "No aquecimento, a taxa começa perto de zero e sobe em linha reta até o máximo. Isso evita passos enormes no início, quando os pesos ainda são aleatórios e os gradientes, instáveis." };
  } };

  G.cosdecay = { t: "Decaimento por cosseno", f: (R, p) => {
    const em = R.pick([0.008, 0.004, 0.0012]), T = R.pick([1200, 3000, 6000]), fr = R.pick([0, 1 / 3, 0.5, 2 / 3, 1]), t = Math.round(fr * T);
    const v = 0.5 * em * (1 + Math.cos(Math.PI * fr)), cs = Math.cos(Math.PI * fr);
    const frTex = fr === 0 ? "0" : fr === 1 ? "1" : fr === 0.5 ? "\\tfrac{1}{2}" : fr < 0.5 ? "\\tfrac{1}{3}" : "\\tfrac{2}{3}";
    return { q: "No cosine decay, " + $("\\eta_t = \\tfrac{1}{2}\\,\\eta_{\\max}\\,(1 + \\cos(\\pi t / T))") + ". Com " + $("\\eta_{\\max} = " + n(em, 4)) + " e " + $("T = " + T) + ", quanto vale " + $("\\eta_{" + t + "}") + "?",
      v, casas: 7, fmt: x => $(n(x, 7)), d: { em, T, t },
      ops: [{ v: em * (1 - fr), why: "fez a queda em linha reta", det: "É " + $(n(em, 4) + "\\cdot (1 - " + frTex + ")") + ": uma queda linear. O cosseno cai devagar no começo e no fim, e mais rápido no meio." },
            { v: 0.5 * em * (1 - cs), why: "trocou o sinal do cosseno", det: "Com o sinal trocado, a taxa começaria em zero e subiria. A fórmula soma o cosseno: " + $("1 + \\cos") + "." },
            { v: em, why: "não aplicou o decaimento", det: "É a taxa máxima, " + $(n(em, 4)) + ": ela só vale em " + $("t = 0") + "." },
            { v: em / 4, why: "é a taxa em 2/3 do treino", det: "Essa seria a taxa em dois terços do treino, quando o cosseno vale " + $("-0{,}5") + ". Aqui " + $("t / T = " + frTex) + ", e o cosseno vale " + $(n(cs, 2)) + "." },
            { v: 0, why: "achou que a taxa zera", det: "A taxa só chega a zero no fim, em " + $("t = T") + "." },
            { v: em * (1 + cs), why: "esqueceu o ½ da fórmula", det: "É " + $(n(em, 4) + "\\cdot (1 " + sg(r2(cs)) + ")") + ", sem o " + $("\\tfrac{1}{2}") + ": no começo do treino, a taxa daria o dobro do máximo." },
            { v: 0.5 * em * (1 + Math.cos(fr)), why: "esqueceu o π dentro do cosseno",
              det: "Faltou o " + $("\\pi") + " dentro do cosseno. O argumento é " + $("\\pi t / T") + ", que vai de 0 a " + $("\\pi") + " ao longo do treino; sem o " + $("\\pi") + ", ele só chega a 1, e a taxa cai pouco." }],
      passos: ["Fração do treino: " + $("t / T = " + t + " / " + T + " = " + frTex) + ".",
               "Cosseno: " + $("\\cos(\\pi \\cdot " + frTex + ") = " + n(cs, 2)) + ".",
               "Taxa: " + $("\\eta = \\tfrac{1}{2}\\cdot " + n(em, 4) + "\\cdot (1 " + sg(r2(cs)) + ") = " + n(v, 7)) + "."],
      x: "O decaimento por cosseno começa na taxa máxima, cai devagar, acelera no meio e pousa suavemente em zero no fim. Junto com o warmup, é o agendamento mais usado para treinar Transformers." };
  } };
})();
"""
