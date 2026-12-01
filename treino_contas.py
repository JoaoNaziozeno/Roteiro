# -*- coding: utf-8 -*-
"""
Geradores de conta do Treino (Matemática: Álgebra Linear para IA & Tensores).

Cada gerador sorteia números que dão resultado "redondo" (inteiro ou com até 2 casas), monta as alternativas
erradas a partir dos erros mais comuns e escreve a explicação com os mesmos números. A cada treino os números mudam.

Formato: TR.GEN[id] = { t: "título curto", f: (R, p) => ({ q, v, ops: [{v, why, det}], passos, x, d, casas?, h?, fmt? }) }
  q       enunciado (HTML com $LaTeX$)       v     resposta certa (número, vetor, matriz ou texto)
  ops     erradas: why = o erro em poucas palavras (aparece ao lado da alternativa);
          det = o erro explicado com os números ("Sua resposta", quando a pessoa marca essa)
  passos  a resolução, etapa por etapa, com os números sorteados ("Passo a passo")
  x       a ideia por trás da conta ("A ideia")
  d       dados sorteados: test_treino.py refaz a conta com o NumPy a partir deles e confere v
  fmt     como escrever uma alternativa (padrão: número, vetor ou matriz em LaTeX)
"""

TR_GEN_JS = r"""
// =================== TREINO: geradores de conta (Álgebra Linear) ===================
(() => {
  const G = TR.GEN, n = TR.n, V = TR.vec, M = TR.mat;
  const N1 = x => n(x);
  const P = x => (typeof x === "number" && x < 0 ? "(" + n(x) + ")" : n(x));   // negativo entre parênteses nos produtos
  const nt = (x, c) => n(x, c).replace("{,}", ",");                             // número fora do LaTeX
  const $ = s => "$" + s + "$";
  const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
  const sum = a => a.reduce((s, x) => s + x, 0);
  const add = (a, b) => a.map((x, i) => x + b[i]);
  const sub = (a, b) => a.map((x, i) => x - b[i]);
  const mul = (k, a) => a.map(x => k * x);
  const mv = (A, x) => A.map(r => dot(r, x));
  const mm = (A, B) => A.map(r => B[0].map((_, j) => r.reduce((s, x, k) => s + x * B[k][j], 0)));
  const tr = A => A[0].map((_, j) => A.map(r => r[j]));
  const had = (A, B) => A.map((r, i) => r.map((x, j) => x * B[i][j]));
  const r2 = x => Math.round(x * 100) / 100;
  const nrm = v => Math.sqrt(dot(v, v));
  const prods = (a, b) => a.map((x, i) => P(x) + "\\cdot " + P(b[i])).join(" + ");
  // contas abertas, para o passo a passo: "(-2·1, -2·0)", "(-3 + (-2), 4 + 0)", "(5 - 2, 1 - (-3))", "3 + (-1) + 4"
  const cmul = (k, w) => "(" + w.map(x => n(k) + "\\cdot " + P(x)).join(",\\ ") + ")";
  const csum = (a, b) => "(" + a.map((x, i) => n(x) + " + " + P(b[i])).join(",\\ ") + ")";
  const csub = (a, b) => "(" + a.map((x, i) => n(x) + " - " + P(b[i])).join(",\\ ") + ")";
  const soma = a => a.map((x, i) => (i ? P(x) : n(x))).join(" + ");
  const li = arr => "<ol>" + arr.map(s => "<li>" + s + "</li>").join("") + "</ol>";
  const signed = (R, v) => v.map(x => (x === 0 ? 0 : x * R.sign()));
  const dimOf = (R, p) => p.dim || R.pick([2, 3]);
  const ord = i => (i + 1) + "ª";
  // "2x - y", "a + 3b": coeficientes 1 e 0 somem
  const lin = (cs, vs) => {
    let s = "";
    cs.forEach((c, i) => {
      if (!c) return;
      const t = (Math.abs(c) === 1 ? "" : n(Math.abs(c))) + vs[i];
      s += s ? (c < 0 ? " - " : " + ") + t : (c < 0 ? "-" : "") + t;
    });
    return s || "0";
  };
  const par = (x, y, a, b) => $(a + " = " + n(x) + ",\\ " + b + " = " + n(y));
  const lamPair = v => { const s = v.slice().sort((p, q) => p - q); return $("\\lambda = " + n(s[0]) + " \\text{ e } " + n(s[1])); };
  const PIT2 = [[[3, 4], 5], [[6, 8], 10], [[5, 12], 13], [[8, 15], 17], [[9, 12], 15]];
  const PIT3 = [[[1, 2, 2], 3], [[2, 3, 6], 7], [[1, 4, 8], 9], [[4, 4, 7], 9], [[2, 6, 9], 11], [[6, 6, 7], 11], [[2, 10, 11], 15]];
  const PIT5 = [[3, 4], [4, 3], [0, 5], [5, 0], [6, 8], [8, 6], [0, 10], [10, 0]];   // normas 5 e 10: divisões exatas

  // ---------------- Vetores ----------------
  G.vsoma = { t: "Soma de vetores", f: (R, p) => {
    const k = dimOf(R, p), u = R.vec(k, -6, 6), v = R.vec(k, -6, 6), s = add(u, v);
    const e1 = sub(u, v), e2 = u.map((x, i) => x * v[i]), e3 = sum(u) + sum(v);
    return { q: "Calcule " + $("u + v") + " para " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + ".", v: s, d: { u, v },
      ops: [{ v: e1, why: "fez u − v",
              det: "É o resultado de " + $("u - v = " + csub(u, v) + " = " + V(e1)) + ": as coordenadas de " + $("v") + " foram subtraídas. Na soma, cada coordenada de " + $("v") + " é somada à de " + $("u") + " na mesma posição." },
            { v: e2, why: "multiplicou as coordenadas",
              det: "É o resultado de multiplicar posição por posição: " + $("(" + u.map((x, i) => n(x) + "\\cdot " + P(v[i])).join(",\\ ") + ") = " + V(e2)) + ". Somar vetores é somar, e não multiplicar: cada coordenada de " + $("u") + " mais a de " + $("v") + "." },
            { v: e3, why: "somou tudo num número só",
              det: "É o resultado de somar todos os números dos dois vetores: " + $(soma(u.concat(v)) + " = " + n(e3)) + ". Mas a soma de dois vetores é outro vetor, com uma coordenada para cada posição." }],
      passos: u.map((x, i) => ord(i) + " coordenada: " + $(n(x) + " + " + P(v[i]) + " = " + n(s[i])) + ".")
                .concat(["Junte as coordenadas, na ordem: " + $("u + v = " + V(s)) + "."]),
      x: "Somar vetores é somar posição com posição: a 1ª coordenada com a 1ª, a 2ª com a 2ª, e assim por diante. No desenho, é pôr o começo de " + $("v") + " na ponta de " + $("u") + ": a soma vai do começo de " + $("u") + " até a ponta de " + $("v") + "." };
  } };

  G.vescala = { t: "Número vezes vetor", f: (R, p) => {
    const k = dimOf(R, p), a = R.pick([-3, -2, 2, 3, 4, 5]), u = R.vec(k, -5, 5), s = mul(a, u);
    const e1 = u.map(x => x + a), e2 = [a * u[0]].concat(u.slice(1)), e3 = mul(-a, u);
    return { q: "Calcule " + $(n(a) + "\\,u") + " para " + $("u = " + V(u)) + ".", v: s, d: { a, u },
      ops: [{ v: e1, why: "somou o número em cada coordenada",
              det: "É o resultado de somar " + $(n(a)) + " em cada coordenada: " + $("(" + u.map(x => n(x) + " + " + P(a)).join(",\\ ") + ") = " + V(e1)) + ". O número na frente do vetor multiplica, e não soma." },
            { v: e2, why: "multiplicou só a 1ª coordenada",
              det: "Só a 1ª coordenada foi multiplicada por " + $(n(a)) + "; as outras ficaram como estavam. O número multiplica todas as coordenadas." },
            { v: e3, why: "errou o sinal",
              det: "É o resultado de " + $(n(-a) + "\\,u = " + V(e3)) + ": o sinal do número trocou. Cuidado com as regras de sinal: negativo vezes negativo dá positivo, e negativo vezes positivo dá negativo." }],
      passos: u.map((x, i) => ord(i) + " coordenada: " + $(n(a) + "\\cdot " + P(x) + " = " + n(s[i])) + ".")
                .concat(["Junte: " + $(n(a) + "\\,u = " + V(s)) + "."]),
      x: "Multiplicar um vetor por um número (um escalar) multiplica cada coordenada por ele. No desenho, o vetor fica " + Math.abs(a) + " vezes mais comprido" +
         (a < 0 ? " e passa a apontar para o lado oposto." : ", na mesma direção e no mesmo sentido.") };
  } };

  G.vcomb = { t: "Combinação linear", f: (R, p) => {
    const a = R.nz(-3, 3), b = R.nz(-3, 3), u = R.vec(2, -4, 4), v = R.vec(2, -4, 4);
    const au = mul(a, u), bv = mul(b, v), s = add(au, bv);
    const e1 = add(au, v), e2 = add(mul(b, u), mul(a, v)), e3 = sub(au, bv), tv = lin([b], ["v"]);
    return { q: "Calcule " + $("w = " + lin([a, b], ["u", "v"])) + " para " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + ".", v: s, d: { a, b, u, v },
      ops: [{ v: e1, why: "esqueceu o número que multiplica v",
              det: "É o resultado de " + $(lin([a, 1], ["u", "v"]) + " = " + V(e1)) + ": o " + $(n(b)) + " que multiplica " + $("v") + " ficou de fora" +
                   (b < 0 ? " (o número e o sinal de menos)" : "") + ". Na conta, o termo é " + $(tv) + ": cada coordenada de " + $("v") + " vezes " + $(n(b)) + "." },
            { v: e2, why: "trocou os números de u e v",
              det: "É o resultado de " + $(lin([b, a], ["u", "v"]) + " = " + V(e2)) + ": os números trocaram de vetor. O " + $(n(a)) + " multiplica " + $("u") + ", e o " + $(n(b)) + " multiplica " + $("v") + "." },
            { v: e3, why: "errou o sinal do 2º termo",
              det: "É o resultado de " + $(lin([a, -b], ["u", "v"]) + " = " + V(e3)) + ": o termo de " + $("v") + " entrou com o sinal trocado. Na conta, ele é " + $(tv) + ", e não " + $(lin([-b], ["v"])) + "." },
            { v: add(u, bv), why: "esqueceu o número que multiplica u",
              det: "É o resultado de " + $(lin([1, b], ["u", "v"]) + " = " + V(add(u, bv))) + ": o " + $(n(a)) + " que multiplica " + $("u") + " ficou de fora. Na conta, o termo é " + $(lin([a], ["u"])) + ": cada coordenada de " + $("u") + " vezes " + $(n(a)) + "." },
            { v: sub(bv, au), why: "errou o sinal do 1º termo",
              det: "É o resultado de " + $(lin([-a, b], ["u", "v"]) + " = " + V(sub(bv, au))) + ": o termo de " + $("u") + " entrou com o sinal trocado. Na conta, ele é " + $(lin([a], ["u"])) + "." }],
      passos: ["Multiplique " + $("u") + " por " + $(n(a)) + ", coordenada por coordenada: " + $(n(a) + "\\,u = " + cmul(a, u) + " = " + V(au)) + ".",
               "Multiplique " + $("v") + " por " + $(n(b)) + ": " + $(n(b) + "\\,v = " + cmul(b, v) + " = " + V(bv)) + ".",
               "Some os dois resultados, coordenada com coordenada: " + $("w = " + csum(au, bv) + " = " + V(s)) + "."],
      x: "Uma combinação linear estica (ou encolhe, ou inverte) cada vetor pelo seu número e depois soma os resultados. Multiplicar um vetor por um número multiplica cada coordenada; somar vetores soma as coordenadas da mesma posição." };
  } };

  G.vdesloc = { t: "Vetor de A até B", f: (R, p) => {
    const k = dimOf(R, p), A = R.vec(k, -5, 6), B = R.vec(k, -5, 6), s = sub(B, A);
    const e1 = sub(A, B), e2 = add(A, B);
    return { q: "Qual é o vetor que leva o ponto " + $("A = " + V(A)) + " até o ponto " + $("B = " + V(B)) + "?", v: s, d: { A, B },
      ops: [{ v: e1, why: "fez A − B (o vetor ao contrário)",
              det: "É o resultado de " + $("A - B = " + csub(A, B) + " = " + V(e1)) + ": esse vetor vai de " + $("B") + " até " + $("A") + ", o caminho ao contrário. O deslocamento é sempre chegada menos saída: " + $("B - A") + "." },
            { v: e2, why: "somou os pontos",
              det: "É o resultado de " + $("A + B = " + V(e2)) + ": somar os pontos não dá o caminho entre eles. Para saber quanto se anda, subtraia: chegada menos saída." },
            { v: B.slice(), why: "usou só o ponto B",
              det: "Esse é o próprio ponto " + $("B") + ", ou seja, o vetor que sai da origem e chega em " + $("B") + ". Mas o caminho começa em " + $("A") + ": desconte o ponto de partida, " + $("B - A") + "." }],
      passos: ["O vetor de " + $("A") + " até " + $("B") + " é chegada menos saída: " + $("\\overrightarrow{AB} = B - A") + "."]
                .concat(B.map((x, i) => ord(i) + " coordenada: " + $(n(x) + " - " + P(A[i]) + " = " + n(s[i])) + "."))
                .concat(["Resultado: " + $("\\overrightarrow{AB} = " + V(s)) + ". Confira: " + $("A + \\overrightarrow{AB} = " + V(add(A, s))) + ", que é o ponto " + $("B") + "."]),
      x: "Um vetor é um deslocamento: quanto se anda em cada eixo. Para ir de " + $("A") + " até " + $("B") + ", anda-se a diferença entre as coordenadas de chegada e as de saída." };
  } };

  // ---------------- Combinações, span e bases ----------------
  G.combcoef = { t: "Coeficientes de uma combinação linear", f: (R, p) => {
    const bases = [[[1, 0], [1, 1]], [[1, 1], [0, 1]], [[2, 1], [1, 1]], [[1, 2], [0, 1]], [[1, 1], [1, -1]], [[1, 0], [2, 1]], [[3, 1], [1, 0]], [[1, -1], [0, 1]]];
    const [b1, b2] = R.pick(bases);
    let a, b; do { a = R.nz(-4, 4); b = R.nz(-4, 4); } while (a === b);
    const w = add(mul(a, b1), mul(b, b2));
    const com = (x, y) => add(mul(x, b1), mul(y, b2));
    return { q: "Escreva " + $("w = " + V(w)) + " como " + $("w = a\\,b_1 + b\\,b_2") + ", com " + $("b_1 = " + V(b1)) + " e " + $("b_2 = " + V(b2)) +
             ". Quanto valem " + $("a") + " e " + $("b") + "?",
      v: [a, b], fmt: v => par(v[0], v[1], "a", "b"), d: { b1, b2, w },
      ops: [{ v: [b, a], why: "trocou a e b",
              det: "Com " + par(b, a, "a", "b") + ", a conta dá " + $(n(b) + "\\cdot " + V(b1) + " + " + P(a) + "\\cdot " + V(b2) + " = " + V(com(b, a))) + ", e não " + $(V(w)) +
                   ": os valores trocaram de lugar. O " + $("a") + " acompanha " + $("b_1") + ", e o " + $("b") + " acompanha " + $("b_2") + "." },
            { v: w.slice(), why: "usou as coordenadas de w",
              det: "Essas são as coordenadas de " + $("w") + " nos eixos de sempre. A pergunta pede outra coisa: quantas vezes usar " + $("b_1") + " e " + $("b_2") +
                   " para chegar em " + $("w") + ". Para isso, é preciso resolver o sistema." },
            { v: [a, -b], why: "errou o sinal de b",
              det: "Com " + par(a, -b, "a", "b") + ", a conta dá " + $(V(com(a, -b))) + ", e não " + $(V(w)) + ": o sinal de " + $("b") + " está trocado." }],
      passos: ["Escreva a conta coordenada por coordenada: " + $(lin([b1[0], b2[0]], ["a", "b"]) + " = " + n(w[0])) + " e " + $(lin([b1[1], b2[1]], ["a", "b"]) + " = " + n(w[1])) + ".",
               "Resolva esse sistema: isole uma letra numa equação e substitua na outra. Sai " + par(a, b, "a", "b") + ".",
               "Confira: " + $(n(a) + "\\cdot " + V(b1) + " + " + P(b) + "\\cdot " + V(b2) + " = " + V(mul(a, b1)) + " + " + V(mul(b, b2)) + " = " + V(w)) + "."],
      x: "Escrever um vetor numa base é descobrir a receita: quanto de cada vetor da base é preciso para chegar nele. Como os dois vetores da base não são paralelos, a receita existe e é única." };
  } };

  G.base2 = { t: "Base do R² pelo determinante", f: (R, p) => {
    const u = [R.nz(-5, 5), R.int(-5, 5)];
    let v;
    if (R.rnd() < 0.45) v = mul(R.pick([-3, -2, -1, 2, 3]), u);              // paralelos: não formam base
    else do { v = [R.int(-5, 5), R.nz(-5, 5)]; } while (u[0] * v[1] - u[1] * v[0] === 0);
    const det = u[0] * v[1] - u[1] * v[0];
    const fmt = d => (d !== 0 ? "Sim: " + $("\\det = " + n(d) + " \\neq 0") : "Não: " + $("\\det = 0") + ", um é múltiplo do outro");
    const e1 = u[0] * v[1] + u[1] * v[0], e2 = u[0] * u[1] - v[0] * v[1];
    return { q: "Monte a matriz com " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + " nas colunas. Quanto vale o determinante, e os dois formam uma base do " + $("\\mathbb{R}^2") + "?",
      v: det, fmt, d: { u, v },
      ops: [{ v: e1, why: "somou os produtos em vez de subtrair",
              det: "É o resultado de " + $(P(u[0]) + "\\cdot " + P(v[1]) + " + " + P(u[1]) + "\\cdot " + P(v[0]) + " = " + n(e1)) + ": os dois produtos foram somados. No determinante 2×2, o segundo produto é subtraído: " + $("ad - bc") + "." },
            { v: e2, why: "multiplicou dentro de cada vetor",
              det: "É o resultado de " + $(P(u[0]) + "\\cdot " + P(u[1]) + " - " + P(v[0]) + "\\cdot " + P(v[1]) + " = " + n(e2)) + ": cada produto usou as duas coordenadas do mesmo vetor. No determinante, os produtos cruzam os vetores, em diagonal na matriz." },
            { v: -det, why: "subtraiu na ordem errada",
              det: "O sinal saiu trocado: a subtração foi feita na ordem inversa, " + $("bc - ad") + ". A ordem é diagonal principal menos a outra diagonal." },
            { v: u[0] * v[0] - u[1] * v[1], why: "multiplicou ao longo das linhas",
              det: "É o resultado de " + $(P(u[0]) + "\\cdot " + P(v[0]) + " - " + P(u[1]) + "\\cdot " + P(v[1]) + " = " + n(u[0] * v[0] - u[1] * v[1])) + ": cada produto juntou os números de uma mesma linha da matriz. No determinante, os produtos seguem as diagonais." },
            { v: dot(u, v), why: "calculou o produto escalar",
              det: "É o produto escalar, " + $("u \\cdot v = " + n(dot(u, v))) + ", que mede o quanto os vetores apontam para o mesmo lado. O determinante é outra conta: " + $("ad - bc") + ", a área do paralelogramo." }],
      passos: ["Monte a matriz com os vetores nas colunas: " + $(M([[u[0], v[0]], [u[1], v[1]]])) + ".",
               "Determinante 2×2, diagonal principal menos a outra: " + $("\\det = " + P(u[0]) + "\\cdot " + P(v[1]) + " - " + P(v[0]) + "\\cdot " + P(u[1]) + " = " + n(u[0] * v[1]) + " - " + P(v[0] * u[1]) + " = " + n(det)) + ".",
               det !== 0 ? "Como deu diferente de zero, os vetores não estão na mesma reta e geram o plano inteiro: formam uma base."
                         : "Como deu zero, um vetor é múltiplo do outro (" + $(V(v) + " = " + n(v[0] / u[0]) + "\\cdot " + V(u)) + "): os dois ficam na mesma reta e não formam base."],
      x: "Dois vetores formam uma base do plano quando não estão na mesma reta. O determinante mede a área do paralelogramo que eles formam: área zero significa que estão alinhados." };
  } };

  // ---------------- Produto escalar e projeções ----------------
  G.dot = { t: "Produto escalar", f: (R, p) => {
    const k = p.dim || R.pick([2, 3, 3, 4]), u = R.vec(k, -5, 5), v = R.vec(k, -5, 5), s = dot(u, v), pr = u.map((x, i) => x * v[i]);
    const e2 = sum(u) + sum(v), e3 = sum(pr.map(Math.abs));
    return { q: "Calcule " + $("u \\cdot v") + " para " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + ".", v: s, d: { u, v },
      ops: [{ v: pr, why: "multiplicou e não somou",
              det: "Esses são os produtos posição por posição, " + $(V(pr)) + ": falta somar tudo. O produto escalar é um número só." },
            { v: e2, why: "somou todos os números",
              det: "É o resultado de somar todos os números dos dois vetores: " + $(soma(u.concat(v)) + " = " + n(e2)) + ". O produto escalar multiplica posição por posição e só depois soma." },
            { v: e3, why: "ignorou os sinais",
              det: "É o resultado de somar os produtos sem o sinal: " + $(pr.map(x => n(Math.abs(x))).join(" + ") + " = " + n(e3)) + ". Produtos negativos descontam: some cada um com o seu sinal." }],
      passos: ["Multiplique posição por posição: " + $(u.map((x, i) => P(x) + "\\cdot " + P(v[i]) + " = " + n(pr[i])).join(",\\quad ")) + ".",
               "Some os produtos, cada um com o seu sinal: " + $("u \\cdot v = " + soma(pr) + " = " + n(s)) + "."],
      x: "O produto escalar resume quanto dois vetores apontam para o mesmo lado: positivo quando apontam parecido, negativo quando apontam para lados opostos e zero quando são perpendiculares. É a conta por trás da atenção dos Transformers e da similaridade de cosseno." };
  } };

  G.dotang = { t: "Sinal do produto escalar e o ângulo", f: (R, p) => {
    const u = [R.nz(-5, 5), R.nz(-5, 5)];
    let v;
    if (R.rnd() < 0.34) v = mul(R.pick([-2, -1, 1, 2]), [-u[1], u[0]]);      // perpendicular
    else do { v = R.vec(2, -5, 5); } while (dot(u, v) === 0);
    const s = dot(u, v), cat = s > 0 ? "agudo" : s < 0 ? "obtuso" : "reto";
    const H = { agudo: "Agudo (menor que 90°)", reto: "Reto (exatamente 90°)", obtuso: "Obtuso (maior que 90°)", nd: "Não dá para saber sem medir com transferidor" };
    const aqui = "aqui " + $("u \\cdot v = " + n(s)) + ".";
    const W = { agudo: "agudo pede u·v > 0", reto: "reto pede u·v = 0", obtuso: "obtuso pede u·v < 0", nd: "o sinal de u·v já responde" };
    const D = { agudo: "Agudo exigiria " + $("u \\cdot v > 0") + ", mas " + aqui, reto: "Reto exigiria " + $("u \\cdot v = 0") + ", mas " + aqui,
                obtuso: "Obtuso exigiria " + $("u \\cdot v < 0") + ", mas " + aqui,
                nd: "Dá para saber sem medir: o sinal do produto escalar já diz se o ângulo é agudo, reto ou obtuso. E " + aqui };
    return { q: "Sem calcular o ângulo: o ângulo entre " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + " é…", v: cat, fmt: c => H[c], d: { u, v },
      ops: ["agudo", "reto", "obtuso", "nd"].filter(c => c !== cat).map(c => ({ v: c, why: W[c], det: D[c] })),
      passos: ["Calcule o produto escalar: " + $("u \\cdot v = " + prods(u, v) + " = " + n(s)) + ".",
               "Olhe só o sinal: " + (s > 0 ? "positivo, então o ângulo é agudo (menor que 90°)." : s < 0 ? "negativo, então o ângulo é obtuso (maior que 90°)." : "zero, então o ângulo é reto (90°).")],
      x: "Como " + $("u \\cdot v = \\lVert u \\rVert\\,\\lVert v \\rVert \\cos\\theta") + " e os comprimentos são positivos, o sinal do produto escalar é o sinal do cosseno: positivo abaixo de 90°, zero em 90° e negativo acima." };
  } };

  G.projesc = { t: "Projeção escalar", f: (R, p) => {
    const v = signed(R, R.pick(PIT5)), u = R.vec(2, -6, 6), L = nrm(v), s = dot(u, v), c = s / L;
    return { q: "Qual é a projeção escalar de " + $("u = " + V(u)) + " sobre " + $("v = " + V(v)) + "? Use " + $("\\text{comp}_v\\,u = \\dfrac{u \\cdot v}{\\lVert v \\rVert}") + ".",
      v: c, d: { u, v },
      ops: [{ v: s, why: "esqueceu de dividir por ‖v‖",
              det: "É só o produto escalar, " + $("u \\cdot v = " + n(s)) + ". Falta dividir pelo comprimento de " + $("v") + ", " + $("\\lVert v \\rVert = " + n(L)) + "." },
            { v: s / (L * L), why: "dividiu por ‖v‖² (o fator do vetor projeção)",
              det: "É o resultado de " + $("\\dfrac{" + n(s) + "}{" + n(L * L) + "}") + ": dividiu por " + $("\\lVert v \\rVert^2") + ". Esse é o fator que multiplica " + $("v") + " no vetor projeção; a projeção escalar divide por " + $("\\lVert v \\rVert") + " uma vez só." },
            { v: s * L, why: "multiplicou em vez de dividir",
              det: "É o resultado de " + $(n(s) + "\\cdot " + n(L) + " = " + n(s * L)) + ": o comprimento de " + $("v") + " multiplicou, mas ele divide." }],
      passos: ["Produto escalar: " + $("u \\cdot v = " + prods(u, v) + " = " + n(s)) + ".",
               "Comprimento de " + $("v") + ": " + $("\\lVert v \\rVert = \\sqrt{" + P(v[0]) + "^2 + " + P(v[1]) + "^2} = \\sqrt{" + n(L * L) + "} = " + n(L)) + ".",
               "Divida: " + $("\\text{comp}_v\\,u = \\dfrac{" + n(s) + "}{" + n(L) + "} = " + n(c)) + "."],
      x: "A projeção escalar diz quanto de " + $("u") + " anda na direção de " + $("v") + ": é o tamanho da sombra de " + $("u") + " sobre a reta de " + $("v") + " (negativa se a sombra cai para o lado oposto). Dividir por " + $("\\lVert v \\rVert") + " tira o efeito do tamanho de " + $("v") + ": só a direção dele importa." };
  } };

  G.ortok = { t: "Valor que deixa dois vetores perpendiculares", f: (R, p) => {
    const k0 = R.nz(-5, 5), c = R.nz(-4, 4), m = R.pick([1, 1, -1, 2]), u = [m * c, -m * k0];
    const prodCom = kk => $(n(u[0]) + "\\cdot " + P(kk) + " + " + P(u[1]) + "\\cdot " + P(c) + " = " + n(u[0] * kk + u[1] * c));
    return { q: "Para qual valor de " + $("k") + " os vetores " + $("u = " + V(u)) + " e " + $("w = (k,\\ " + n(c) + ")") + " são perpendiculares?",
      v: k0, d: { u, c },
      ops: [{ v: -k0, why: "errou o sinal ao isolar k",
              det: "Com " + $("k = " + n(-k0)) + ", o produto escalar dá " + prodCom(-k0) + ", e não 0: o sinal se perdeu ao passar o termo para o outro lado da equação." },
            { v: c, why: "copiou a outra coordenada de w",
              det: "Com " + $("k = " + n(c)) + ", o produto escalar dá " + prodCom(c) + ", e não 0. O " + $(n(c)) + " já é a 2ª coordenada de " + $("w") + "; o " + $("k") + " é o número que zera a conta." },
            { v: 0, why: "achou que k = 0 sempre resolve",
              det: "Com " + $("k = 0") + ", o produto escalar dá " + prodCom(0) + ", que não é 0. Zerar uma coordenada não deixa os vetores perpendiculares." }],
      passos: ["Perpendiculares têm produto escalar zero: " + $(n(u[0]) + "\\cdot k + " + P(u[1]) + "\\cdot " + P(c) + " = 0") + ".",
               "Faça a conta que já tem números: " + $(n(u[0]) + "k + " + P(u[1] * c) + " = 0") + ".",
               "Passe o número para o outro lado, com o sinal trocado, e divida: " + $(n(u[0]) + "k = " + n(-u[1] * c)) + ", então " + $("k = \\dfrac{" + n(-u[1] * c) + "}{" + n(u[0]) + "} = " + n(k0)) + "."],
      x: "Dois vetores são perpendiculares (formam 90°) exatamente quando o produto escalar deles é zero. Por isso a condição vira uma equação de 1º grau em " + $("k") + "." };
  } };

  // ---------------- Normas e distâncias ----------------
  G.l2 = { t: "Norma L2 (comprimento)", f: (R, p) => {
    const [base, L] = R.pick(R.rnd() < 0.5 ? PIT2 : PIT3), v = signed(R, R.shuffle(base));
    const e1 = sum(v.map(Math.abs)), e3 = sum(v);
    return { q: "Calcule a norma L2 (o comprimento) de " + $("v = " + V(v)) + ".", v: L, d: { v },
      ops: [{ v: e1, why: "calculou a norma L1 (soma dos módulos)",
              det: "É a soma dos módulos, " + $(v.map(x => "|" + n(x) + "|").join(" + ") + " = " + n(e1)) + ": essa é a norma L1. A L2 eleva cada coordenada ao quadrado, soma e tira a raiz." },
            { v: L * L, why: "esqueceu a raiz quadrada",
              det: "É a soma dos quadrados, " + $(n(L * L)) + ": faltou a raiz quadrada no fim, " + $("\\sqrt{" + n(L * L) + "} = " + n(L)) + "." },
            { v: e3, why: "somou as coordenadas com sinal",
              det: "É a soma das coordenadas, " + $(soma(v) + " = " + n(e3)) + ": isso nem é um comprimento (pode até dar negativo). Eleve cada coordenada ao quadrado antes de somar." }],
      passos: ["Eleve cada coordenada ao quadrado (o sinal some): " + $(v.map(x => P(x) + "^2 = " + n(x * x)).join(",\\quad ")) + ".",
               "Some os quadrados: " + $(v.map(x => n(x * x)).join(" + ") + " = " + n(L * L)) + ".",
               "Tire a raiz: " + $("\\lVert v \\rVert_2 = \\sqrt{" + n(L * L) + "} = " + n(L)) + "."],
      x: "A norma L2 é o comprimento do vetor, pelo teorema de Pitágoras: as coordenadas são os catetos. Os quadrados apagam os sinais, e a raiz volta para a unidade de comprimento." };
  } };

  G.l1 = { t: "Norma L1", f: (R, p) => {
    let v; do { v = R.vec(R.int(3, 5), -9, 9); } while (!v.some(x => x < 0) || !v.some(x => x > 0));
    const s = sum(v.map(Math.abs)), e1 = sum(v), e2 = Math.max(...v.map(Math.abs)), e3 = sum(v.map(x => x * x));
    return { q: "Calcule a norma L1 de " + $("v = " + V(v)) + ".", v: s, d: { v },
      ops: [{ v: e1, why: "esqueceu o módulo (os negativos descontaram)",
              det: "É a soma com sinal, " + $(soma(v) + " = " + n(e1)) + ": os números negativos descontaram. Na L1, cada coordenada entra pelo módulo, sem o sinal." },
            { v: e2, why: "calculou a norma L∞ (o maior módulo)",
              det: "É o maior módulo, " + $(n(e2)) + ": essa é a norma L∞. A L1 soma os módulos de todas as coordenadas." },
            { v: e3, why: "somou os quadrados",
              det: "É a soma dos quadrados, " + $(n(e3)) + ": isso aparece na L2, antes da raiz. A L1 soma os módulos, sem elevar nada." }],
      passos: ["Tire o sinal de cada coordenada (o módulo): " + $(v.map(x => "|" + n(x) + "| = " + n(Math.abs(x))).join(",\\quad ")) + ".",
               "Some: " + $("\\lVert v \\rVert_1 = " + v.map(x => n(Math.abs(x))).join(" + ") + " = " + n(s)) + "."],
      x: "A norma L1 soma quanto o vetor anda em cada eixo, sem descontar nada, como um táxi andando pelas ruas de uma cidade em grade. Na regularização Lasso, é ela que empurra pesos para zero." };
  } };

  G.dist2 = { t: "Distância euclidiana", f: (R, p) => {
    const [base, L] = R.pick(R.rnd() < 0.6 ? PIT2 : PIT3.slice(0, 4)), dl = signed(R, R.shuffle(base)), A = R.vec(dl.length, -4, 6), B = add(A, dl);
    const e1 = sum(dl.map(Math.abs)), e3 = Math.abs(sum(dl)), mx = Math.max(...dl.map(Math.abs));
    return { q: "Qual é a distância euclidiana entre " + $("A = " + V(A)) + " e " + $("B = " + V(B)) + "?", v: L, d: { A, B },
      ops: [{ v: e1, why: "calculou a distância Manhattan",
              det: "É a soma dos módulos das diferenças, " + $(dl.map(x => n(Math.abs(x))).join(" + ") + " = " + n(e1)) + ": essa é a distância Manhattan (L1). A euclidiana usa Pitágoras: quadrados, soma e raiz." },
            { v: L * L, why: "esqueceu a raiz quadrada",
              det: "É a soma dos quadrados das diferenças, " + $(n(L * L)) + ": faltou a raiz, " + $("\\sqrt{" + n(L * L) + "} = " + n(L)) + "." },
            { v: e3, why: "somou as diferenças com sinal",
              det: "É o resultado de somar as diferenças com sinal, " + $("|" + soma(dl) + "| = " + n(e3)) + ": diferenças positivas e negativas se cancelaram. Eleve cada uma ao quadrado antes de somar." },
            { v: mx, why: "usou só a maior diferença",
              det: "É só a maior diferença, " + $(n(mx)) + ": essa é a distância de Chebyshev (o máximo). A euclidiana junta todas as diferenças: quadrados, soma e raiz." },
            { v: Math.sqrt(e1), why: "tirou a raiz sem elevar ao quadrado",
              det: "É " + $("\\sqrt{" + dl.map(x => n(Math.abs(x))).join(" + ") + "} = \\sqrt{" + n(e1) + "}") + ": as diferenças entraram na raiz sem ir ao quadrado. Cada uma é elevada ao quadrado antes da soma." }],
      passos: ["Calcule as diferenças, coordenada por coordenada: " + $("B - A = " + csub(B, A) + " = " + V(dl)) + ".",
               "Eleve ao quadrado e some: " + $(dl.map(x => P(x) + "^2").join(" + ") + " = " + dl.map(x => n(x * x)).join(" + ") + " = " + n(L * L)) + ".",
               "Tire a raiz: " + $("d = \\sqrt{" + n(L * L) + "} = " + n(L)) + "."],
      x: "A distância euclidiana é o comprimento do vetor que liga os dois pontos: a norma L2 de " + $("B - A") + ". É a distância em linha reta, usada no KNN e no K-Means." };
  } };

  G.manh = { t: "Distância Manhattan", f: (R, p) => {
    const k = R.pick([2, 3]);
    let A, B, dl; do { A = R.vec(k, -5, 6); B = R.vec(k, -5, 6); dl = sub(B, A); } while (!dl.some(x => x < 0) || !dl.some(x => x > 0));
    const s = sum(dl.map(Math.abs)), e1 = r2(nrm(dl)), e2 = Math.abs(sum(dl)), e3 = Math.max(...dl.map(Math.abs));
    return { q: "Qual é a distância Manhattan (L1) entre " + $("A = " + V(A)) + " e " + $("B = " + V(B)) + "?", v: s, d: { A, B },
      ops: [{ v: e1, why: "calculou a distância euclidiana",
              det: "É a distância em linha reta, " + $("\\sqrt{" + dl.map(x => P(x) + "^2").join(" + ") + "} \\approx " + n(e1)) + ": essa é a euclidiana. A Manhattan soma quanto se anda em cada eixo." },
            { v: e2, why: "somou as diferenças com sinal",
              det: "É o resultado de somar as diferenças com sinal, " + $("|" + soma(dl) + "| = " + n(e2)) + ": ir para um lado e voltar se cancelaram. Na Manhattan, todo trecho andado conta: use o módulo de cada diferença." },
            { v: e3, why: "pegou só a maior diferença",
              det: "É a maior diferença, " + $(n(e3)) + ": essa é a distância de Chebyshev (L∞). A Manhattan soma as diferenças de todos os eixos." }],
      passos: ["Diferença em cada eixo: " + $("B - A = " + csub(B, A) + " = " + V(dl)) + ".",
               "Tire o sinal (o módulo) e some: " + $(dl.map(x => "|" + n(x) + "|").join(" + ") + " = " + dl.map(x => n(Math.abs(x))).join(" + ") + " = " + n(s)) + "."],
      x: "A distância Manhattan conta o caminho andando só na horizontal e na vertical, como nas ruas de uma cidade em grade. É a norma L1 de " + $("B - A") + "." };
  } };

  // ---------------- Ângulo e cosseno ----------------
  G.cos = { t: "Similaridade de cosseno", f: (R, p) => {
    let u, v, c; do { u = signed(R, R.pick(PIT5)); v = signed(R, R.pick(PIT5)); c = dot(u, v) / (nrm(u) * nrm(v)); } while (Math.abs(c) > 0.999);
    const s = dot(u, v), Lu = nrm(u), Lv = nrm(v);
    return { q: "Calcule a similaridade de cosseno entre " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + ".", v: c, d: { u, v },
      ops: [{ v: s, why: "esqueceu de dividir pelas normas",
              det: "É só o produto escalar, " + $(n(s)) + ". Falta dividir pelos comprimentos: " + $("\\lVert u \\rVert\\cdot\\lVert v \\rVert = " + n(Lu) + "\\cdot " + n(Lv) + " = " + n(Lu * Lv)) + "." },
            { v: r2(s / Lu), why: "dividiu só por ‖u‖",
              det: "É o resultado de " + $("\\dfrac{" + n(s) + "}{" + n(Lu) + "}") + ": faltou dividir também por " + $("\\lVert v \\rVert = " + n(Lv)) + "." },
            { v: r2(1 - c), why: "calculou a distância de cosseno (1 − cos)",
              det: "É " + $("1 - \\cos\\theta") + ": essa é a distância de cosseno. A similaridade é o próprio cosseno, " + $(n(c)) + "." }],
      passos: ["Produto escalar: " + $("u \\cdot v = " + prods(u, v) + " = " + n(s)) + ".",
               "Comprimentos: " + $("\\lVert u \\rVert = \\sqrt{" + P(u[0]) + "^2 + " + P(u[1]) + "^2} = " + n(Lu)) + " e " + $("\\lVert v \\rVert = \\sqrt{" + P(v[0]) + "^2 + " + P(v[1]) + "^2} = " + n(Lv)) + ".",
               "Divida: " + $("\\cos\\theta = \\dfrac{" + n(s) + "}{" + n(Lu) + "\\cdot " + n(Lv) + "} = \\dfrac{" + n(s) + "}{" + n(Lu * Lv) + "} = " + n(c)) + "."],
      x: "A similaridade de cosseno compara só a direção dos vetores, de −1 (opostos) a 1 (mesma direção), passando por 0 (perpendiculares). Dividir pelas normas tira o efeito do tamanho: é assim que se comparam embeddings." };
  } };

  G.cosesp = { t: "Cosseno em casos especiais", f: (R, p) => {
    const u = [R.nz(-4, 4), R.nz(-4, 4)], t = R.pick(["mesmo", "oposto", "perp"]), k = R.pick([2, 3, 4]);
    const v = t === "mesmo" ? mul(k, u) : t === "oposto" ? mul(-k, u) : mul(R.pick([1, 2, -1]), [-u[1], u[0]]);
    const c = t === "mesmo" ? 1 : t === "oposto" ? -1 : 0;
    const fmt = x => (x === "dep" ? "Depende do tamanho dos vetores" : $(n(x)));
    const mult = t === "mesmo" ? k : -k;
    const aqui = t === "perp" ? "Aqui " + $("u \\cdot v = 0") + ": eles são perpendiculares." : "Aqui " + $("v = " + n(mult) + "\\,u") + (mult > 0 ? ": o múltiplo é positivo." : ": o múltiplo é negativo.");
    const W = { "1": "pede a mesma direção e sentido", "-1": "pede sentidos opostos", "0": "pede u·v = 0" };
    const D = { "1": "Cosseno 1 é para vetores na mesma direção e no mesmo sentido (um é múltiplo positivo do outro). " + aqui,
                "-1": "Cosseno −1 é para vetores na mesma direção, mas em sentidos opostos (um é múltiplo negativo do outro). " + aqui,
                "0": "Cosseno 0 é para vetores perpendiculares, com produto escalar zero. Aqui " + $("u \\cdot v = " + n(dot(u, v))) + ", que não é zero." };
    return { q: "Sem fazer a conta inteira: qual é a similaridade de cosseno entre " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + "?",
      v: c, fmt, d: { u, v },
      ops: [1, -1, 0].filter(x => x !== c).map(x => ({ v: x, why: W[String(x)], det: D[String(x)] }))
             .concat([{ v: "dep", why: "o tamanho não muda o cosseno",
                        det: "O cosseno não depende do tamanho: esticar um vetor não muda a direção dele. Por isso dá para responder sem fazer a conta inteira." }]),
      passos: t === "perp"
        ? ["Calcule o produto escalar: " + $("u \\cdot v = " + prods(u, v) + " = 0") + ".", "Produto escalar zero: os vetores são perpendiculares, e o cosseno é 0."]
        : ["Compare as coordenadas: " + $(V(v) + " = " + n(mult) + "\\cdot " + V(u)) + ", então " + $("v") + " é múltiplo de " + $("u") + ".",
           "O número " + $(n(mult)) + " é " + (mult > 0 ? "positivo: mesma direção e mesmo sentido, cosseno 1." : "negativo: mesma direção, mas sentido oposto, cosseno −1.")],
      x: "O cosseno só olha a direção. Múltiplo positivo: cosseno 1; múltiplo negativo: cosseno −1; perpendiculares: cosseno 0. O tamanho dos vetores não muda nada." };
  } };

  G.angesp = { t: "Ângulo entre vetores", f: (R, p) => {
    const T = [[[1, 0], [1, 1], 45], [[1, 0], [0, 1], 90], [[1, 1], [-1, 1], 90], [[1, 0], [-1, 1], 135], [[1, 0], [-1, 0], 180],
               [[1, 1], [2, 2], 0], [[1, 0], [1, -1], 45], [[1, 1], [0, 1], 45], [[1, 1], [-1, 0], 135], [[0, 1], [1, -1], 135]];
    const [a, b, ang] = R.pick(T), op = R.int(0, 3);
    const f = w => (op === 1 ? [w[1], w[0]] : op === 2 ? [-w[0], w[1]] : op === 3 ? [w[0], -w[1]] : w);   // o mesmo espelho nos dois: ângulo igual
    const u = f(mul(R.pick([1, 2, 3]), a)).map(x => x || 0), v = f(mul(R.pick([1, 2, 3]), b)).map(x => x || 0);
    const s = dot(u, v), c = s / (nrm(u) * nrm(v));
    const cosDe = g => Math.cos(g * Math.PI / 180);
    return { q: "Qual é o ângulo entre " + $("u = " + V(u)) + " e " + $("v = " + V(v)) + "?", v: ang, fmt: x => $(n(x) + "^\\circ"), d: { u, v },
      ops: R.shuffle([0, 45, 60, 90, 135, 180].filter(x => x !== ang)).slice(0, 3).map(x => ({ v: x, why: "cos " + x + "° ≈ " + nt(cosDe(x), 3),
        det: "O cosseno de " + $(n(x) + "^\\circ") + " é " + $(n(cosDe(x), 3)) + ", mas aqui o cosseno do ângulo dá " + $(n(c, 3)) + "." })),
      passos: ["Produto escalar: " + $("u \\cdot v = " + prods(u, v) + " = " + n(s)) + ".",
               "Comprimentos: " + $("\\lVert u \\rVert = \\sqrt{" + n(dot(u, u)) + "}") + " e " + $("\\lVert v \\rVert = \\sqrt{" + n(dot(v, v)) + "}") + ".",
               "Cosseno: " + $("\\cos\\theta = \\dfrac{" + n(s) + "}{\\sqrt{" + n(dot(u, u)) + "}\\cdot\\sqrt{" + n(dot(v, v)) + "}} \\approx " + n(c, 3)) + ".",
               "Que ângulo tem esse cosseno? " + $("\\cos " + n(ang) + "^\\circ \\approx " + n(cosDe(ang), 3)) + ", então " + $("\\theta = " + n(ang) + "^\\circ") + "."],
      x: "Vale decorar os cossenos dos ângulos mais comuns: " + $("\\cos 0^\\circ = 1") + ", " + $("\\cos 45^\\circ \\approx 0{,}707") + ", " + $("\\cos 60^\\circ = 0{,}5") + ", " +
         $("\\cos 90^\\circ = 0") + ", " + $("\\cos 135^\\circ \\approx -0{,}707") + " e " + $("\\cos 180^\\circ = -1") + "." };
  } };

  // ---------------- Matrizes como transformações ----------------
  G.matvec = { t: "Matriz vezes vetor", f: (R, p) => {
    const k = p.dim || 2, A = Array.from({ length: k }, () => R.vec(k, -3, 4)), x = R.vec(k, -3, 4), y = mv(A, x);
    const e1 = mv(tr(A), x), e2 = A.map((r, i) => r[i] * x[i]), e3 = A.map(r => sum(r) * x[0]);
    return { q: "Calcule " + $("A\\,x") + " para " + $("A = " + M(A)) + " e " + $("x = " + V(x)) + ".", v: y, d: { A, x },
      ops: [{ v: e1, why: "usou as colunas como se fossem linhas (Aᵀx)",
              det: "É o resultado de " + $("A^T x = " + V(e1)) + ": cada coluna de " + $("A") + " fez produto com " + $("x") + ". Em " + $("A\\,x") + ", são as linhas de " + $("A") + " que fazem produto escalar com " + $("x") + "." },
            { v: e2, why: "usou só a diagonal",
              det: "É o resultado de usar só a diagonal, " + $(V(e2)) + ": cada linha tem " + k + " números, e todos entram no produto com " + $("x") + "." },
            { v: e3, why: "multiplicou a soma de cada linha só por x₁",
              det: "É o resultado de somar cada linha e multiplicar por " + $("x_1 = " + n(x[0])) + ". Cada número da linha multiplica a coordenada de " + $("x") + " na mesma posição." }],
      passos: A.map((r, i) => ord(i) + " linha de " + $("A") + " com " + $("x") + ": " + $("y_" + (i + 1) + " = " + prods(r, x) + " = " + n(y[i])) + ".")
                .concat(["Junte: " + $("A\\,x = " + V(y)) + "."]),
      x: "Multiplicar uma matriz por um vetor é fazer o produto escalar de cada linha da matriz com o vetor. Outra leitura: o resultado é a combinação das colunas de " + $("A") + " com os pesos de " + $("x") + ". É o que uma camada de rede neural faz com cada entrada." };
  } };

  G.matcol = { t: "Para onde vai um vetor da base", f: (R, p) => {
    const A = [R.vec(2, -4, 5), R.vec(2, -4, 5)], j = R.int(0, 1), e = j === 0 ? [1, 0] : [0, 1], y = mv(A, e);
    const ej = "e_" + (j + 1), eo = "e_" + (2 - j);
    return { q: "A matriz " + $("A = " + M(A)) + " transforma o plano. Para onde ela leva " + $(j === 0 ? "e_1 = (1,\\ 0)" : "e_2 = (0,\\ 1)") + "?", v: y, d: { A, e },
      ops: [{ v: A[j].slice(), why: "pegou a linha em vez da coluna",
              det: "Essa é a " + ord(j) + " linha de " + $("A") + ", " + $(V(A[j])) + ". Multiplicar por " + $(ej) + " separa a " + ord(j) + " coluna." },
            { v: mv(A, j === 0 ? [0, 1] : [1, 0]), why: "pegou a outra coluna",
              det: "Essa é a " + ord(1 - j) + " coluna, o destino de " + $(eo) + ". O vetor " + $(ej) + " tem o 1 na posição " + (j + 1) + ", e por isso separa a coluna " + (j + 1) + "." },
            { v: e.slice(), why: "achou que o vetor não muda",
              det: "A matriz move o vetor (só a identidade deixa tudo como está). " + $("A\\," + ej) + " dá a " + ord(j) + " coluna de " + $("A") + "." }],
      passos: ["Faça " + $("A\\," + ej) + " linha por linha: " + $("y_1 = " + prods(A[0], e) + " = " + n(y[0])) + " e " + $("y_2 = " + prods(A[1], e) + " = " + n(y[1])) + ".",
               "Repare: o 0 de " + $(ej) + " apaga uma coluna, e o 1 copia a outra. Sobra a " + ord(j) + " coluna: " + $(V(y)) + "."],
      x: "As colunas de uma matriz mostram para onde vão os vetores da base: a 1ª coluna é o destino de " + $("e_1") + ", e a 2ª, o de " + $("e_2") + ". Sabendo isso, dá para ler a transformação olhando a matriz." };
  } };

  G.transf = { t: "Matriz de uma transformação", f: (R, p) => {
    const k = R.pick([2, 3]);
    const L = [["rot90", "gira o plano 90° no sentido anti-horário", [[0, -1], [1, 0]]], ["rot-90", "gira o plano 90° no sentido horário", [[0, 1], [-1, 0]]],
               ["refx", "espelha no eixo x: (x, y) vira (x, −y)", [[1, 0], [0, -1]]], ["refy", "espelha no eixo y: (x, y) vira (−x, y)", [[-1, 0], [0, 1]]],
               ["esc", "aumenta tudo " + k + " vezes", [[k, 0], [0, k]]], ["estx", "estica só o eixo x, " + k + " vezes", [[k, 0], [0, 1]]],
               ["rot180", "gira o plano 180°", [[-1, 0], [0, -1]]]];
    const i = R.int(0, L.length - 1), [nome, desc, A] = L[i], cols = tr(A);
    return { q: "Qual matriz " + desc + "?", v: A, d: { nome, k },
      ops: R.shuffle(L.filter((_, j) => j !== i)).map(o => ({ v: o[2], why: "esta " + o[1],
        det: "Essa matriz " + o[1] + ": ela leva " + $("e_1") + " para " + $(V(tr(o[2])[0])) + " e " + $("e_2") + " para " + $(V(tr(o[2])[1])) + ". Aqui, a transformação leva " + $("e_1") + " para " + $(V(cols[0])) + "." })),
      passos: ["Descubra para onde a transformação leva " + $("e_1 = (1,\\ 0)") + ": " + $("e_1 \\to " + V(cols[0])) + ".",
               "E para onde leva " + $("e_2 = (0,\\ 1)") + ": " + $("e_2 \\to " + V(cols[1])) + ".",
               "Esses destinos são as colunas da matriz: " + $(M(A)) + "."],
      x: "Para montar a matriz de uma transformação, basta saber o que ela faz com os vetores da base: o destino de " + $("e_1") + " vira a 1ª coluna, e o de " + $("e_2") + ", a 2ª." };
  } };

  // ---------------- Multiplicação de matrizes ----------------
  G.matmulij = { t: "Um elemento do produto AB", f: (R, p) => {
    const k = p.dim || R.pick([2, 3]), A = Array.from({ length: k }, () => R.vec(k, -3, 4)), B = Array.from({ length: k }, () => R.vec(k, -3, 4));
    const i = R.int(0, k - 1), j = R.int(0, k - 1), C = mm(A, B), col = B.map(r => r[j]);
    const e1 = A[i][j] * B[i][j], e2 = dot(A[i], B[j]), e3 = mm(B, A)[i][j], pos = (i + 1) + "," + (j + 1);
    const colA = A.map(r => r[i]), e4 = dot(colA, col);
    return { q: "Com " + $("A = " + M(A)) + " e " + $("B = " + M(B)) + ", quanto vale o elemento da linha " + (i + 1) + ", coluna " + (j + 1) + " de " + $("AB") + "?",
      v: C[i][j], d: { A, B, i, j },
      ops: [{ v: e1, why: "multiplicou elemento a elemento (Hadamard)",
              det: "É o resultado de " + $(P(A[i][j]) + "\\cdot " + P(B[i][j]) + " = " + n(e1)) + ": só a mesma posição das duas matrizes. No produto de matrizes, cada elemento soma " + k + " produtos: a linha de " + $("A") + " com a coluna de " + $("B") + "." },
            { v: e2, why: "fez linha de A com linha de B",
              det: "É o resultado de " + $(prods(A[i], B[j]) + " = " + n(e2)) + ": usou a " + ord(j) + " linha de " + $("B") + ". O elemento " + pos + " usa a " + ord(j) + " coluna de " + $("B") + ", " + $(V(col)) + "." },
            { v: e3, why: "calculou BA (a ordem importa)",
              det: "É o elemento " + pos + " de " + $("BA") + ", " + $(n(e3)) + ": linha de " + $("B") + " com coluna de " + $("A") + ". Em " + $("AB") + ", a linha vem de " + $("A") + " e a coluna vem de " + $("B") + "." },
            { v: e4, why: "usou a coluna de A no lugar da linha",
              det: "É o resultado de " + $(prods(colA, col) + " = " + n(e4)) + ": usou a " + ord(i) + " coluna de " + $("A") + ". O elemento " + pos + " usa a " + ord(i) + " linha de " + $("A") + ", " + $(V(A[i])) + "." },
            { v: sum(A[i]) * sum(col), why: "somou antes de multiplicar",
              det: "É " + $("(" + soma(A[i]) + ")\\cdot (" + soma(col) + ") = " + n(sum(A[i]) * sum(col))) + ": somou a linha e a coluna e depois multiplicou os totais. O certo é multiplicar posição por posição e só então somar." }],
      passos: ["Separe a linha " + (i + 1) + " de " + $("A") + ", " + $(V(A[i])) + ", e a coluna " + (j + 1) + " de " + $("B") + ", " + $(V(col)) + ".",
               "Multiplique posição por posição e some: " + $(prods(A[i], col) + " = " + soma(A[i].map((x, t) => x * col[t])) + " = " + n(C[i][j])) + "."],
      x: "Cada elemento de " + $("AB") + " é um produto escalar: a linha i de " + $("A") + " com a coluna j de " + $("B") + ". Por isso o número de colunas de " + $("A") + " precisa ser igual ao número de linhas de " + $("B") + "." };
  } };

  G.matmul2 = { t: "Produto de matrizes 2×2", f: (R, p) => {
    const A = [R.vec(2, -3, 4), R.vec(2, -3, 4)], B = [R.vec(2, -3, 4), R.vec(2, -3, 4)], C = mm(A, B);
    const e1 = had(A, B), e2 = mm(B, A), e3 = mm(A, tr(B));
    return { q: "Calcule " + $("AB") + " para " + $("A = " + M(A)) + " e " + $("B = " + M(B)) + ".", v: C, d: { A, B },
      ops: [{ v: e1, why: "multiplicou elemento a elemento",
              det: "É o resultado de multiplicar posição por posição, " + $(M(e1)) + ": esse é o produto de Hadamard (o <code>*</code> do NumPy). No produto de matrizes, cada elemento é uma linha de " + $("A") + " com uma coluna de " + $("B") + "." },
            { v: e2, why: "calculou BA",
              det: "Esse é " + $("BA = " + M(e2)) + ": as matrizes foram multiplicadas na ordem inversa. Matrizes não comutam: " + $("AB") + " e " + $("BA") + " costumam dar resultados diferentes." },
            { v: e3, why: "fez linha com linha",
              det: "É o resultado de fazer cada linha de " + $("A") + " com cada linha de " + $("B") + ", " + $(M(e3)) + ". O certo é linha de " + $("A") + " com coluna de " + $("B") + "." }],
      passos: [0, 1].flatMap(i => [0, 1].map(j => "Elemento " + (i + 1) + "," + (j + 1) + ", linha " + (i + 1) + " de " + $("A") + " com coluna " + (j + 1) + " de " + $("B") + ": " +
                                                    $("c_{" + (i + 1) + (j + 1) + "} = " + prods(A[i], [B[0][j], B[1][j]]) + " = " + n(C[i][j])) + "."))
                .concat(["Junte: " + $("AB = " + M(C)) + "."]),
      x: "No produto de matrizes, o elemento da linha i, coluna j é o produto escalar da linha i de " + $("A") + " com a coluna j de " + $("B") + ". A ordem importa: " + $("AB") + " em geral é diferente de " + $("BA") + "." };
  } };

  G.hada = { t: "Produto elemento a elemento (Hadamard)", f: (R, p) => {
    const A = [R.vec(2, -3, 4), R.vec(2, -3, 4)], B = [R.vec(2, -3, 4), R.vec(2, -3, 4)], H = had(A, B);
    const e1 = mm(A, B), e2 = A.map((r, i) => r.map((x, j) => x + B[i][j])), e3 = had(A, tr(B));
    return { q: "Calcule " + $("A \\odot B") + " (o <code>A * B</code> do NumPy) para " + $("A = " + M(A)) + " e " + $("B = " + M(B)) + ".", v: H, d: { A, B },
      ops: [{ v: e1, why: "fez o produto de matrizes (A @ B)",
              det: "Esse é o produto de matrizes, " + $("AB = " + M(e1)) + " (o <code>@</code> do NumPy). O " + $("\\odot") + " só multiplica cada posição pela mesma posição." },
            { v: e2, why: "somou",
              det: "Essa é a soma, " + $("A + B = " + M(e2)) + ". O " + $("\\odot") + " multiplica, posição por posição." },
            { v: e3, why: "transpôs B sem querer",
              det: "É o resultado de multiplicar " + $("A") + " por " + $("B") + " transposta (as linhas de " + $("B") + " viraram colunas). No " + $("\\odot") + ", cada posição de " + $("A") + " encontra a mesma posição de " + $("B") + ", sem girar nada." }],
      passos: ["Multiplique cada posição de " + $("A") + " pela mesma posição de " + $("B") + ": " + $(M(A.map((r, i) => r.map((x, j) => P(x) + "\\cdot " + P(B[i][j]))))) + ".",
               "Faça as contas: " + $("A \\odot B = " + M(H)) + "."],
      x: "O produto de Hadamard é a multiplicação simples, posição por posição: as duas matrizes precisam ter o mesmo formato. No NumPy, é o <code>A * B</code>; o produto de matrizes é o <code>A @ B</code>." };
  } };

  G.forma = { t: "Shape de um produto (A @ W)", f: (R, p) => {
    const DIMS = [3, 10, 16, 64, 128], m = R.pick([2, 8, 32, 64, 100]), k1 = R.pick(DIMS), c = R.pick([1, 2, 5, 10, 256]);
    const bate = R.rnd() < 0.75, k2 = bate ? k1 : R.pick(DIMS.filter(x => x !== k1));
    const sh = (a, b) => "<code>(" + a + ", " + b + ")</code>";
    const fmt = v => (v === "erro" ? "Dá erro: as dimensões não batem" : sh(...String(v).split("x")));
    const fora = "O resultado fica com as dimensões de fora: as linhas de <code>A</code> e as colunas de <code>W</code>.";
    const mais = [{ v: k1 + "x" + k2, why: "juntou as dimensões de dentro", det: "Essas são as dimensões de dentro, as que precisam bater e que somem no resultado. " + fora },
                  { v: m + "x" + k1, why: "copiou o shape de A", det: "Esse é o shape de <code>A</code>. Depois de multiplicar por <code>W</code>, as colunas passam a ser as de <code>W</code>." },
                  { v: k2 + "x" + c, why: "copiou o shape de W", det: "Esse é o shape de <code>W</code>. " + fora },
                  { v: c + "x" + m, why: "inverteu a ordem", det: "A ordem está invertida: o resultado tem primeiro as linhas de <code>A</code> e depois as colunas de <code>W</code>." },
                  { v: m + "x" + m, why: "repetiu as linhas de A", det: "As linhas de <code>A</code> ficam, mas as colunas do resultado são as de <code>W</code>, e não as linhas de <code>A</code> de novo." }];
    const ops = (bate ? [{ v: "erro", why: "as dimensões de dentro (" + k1 + " e " + k2 + ") batem",
                           det: "Não dá erro: o número de colunas de <code>A</code> (" + k1 + ") é igual ao de linhas de <code>W</code> (" + k2 + "), então a multiplicação funciona." }]
                      : [{ v: m + "x" + c, why: "só olhou as pontas: as de dentro (" + k1 + " e " + k2 + ") não batem",
                           det: "Esse seria o shape se a multiplicação funcionasse, mas as dimensões de dentro (" + k1 + " e " + k2 + ") são diferentes: o NumPy dá erro antes." }]).concat(mais);
    return { q: "No NumPy, <code>A</code> tem shape " + sh(m, k1) + " e <code>W</code> tem shape " + sh(k2, c) + ". Qual é o shape de <code>A @ W</code>?",
      v: bate ? m + "x" + c : "erro", fmt, d: { a: [m, k1], w: [k2, c] }, ops,
      passos: ["Escreva os shapes lado a lado: " + sh(m, k1) + " <code>@</code> " + sh(k2, c) + ".",
               bate ? "As dimensões de dentro são " + k1 + " e " + k2 + ": iguais, então a multiplicação funciona." : "As dimensões de dentro são " + k1 + " e " + k2 + ": diferentes, então não dá para multiplicar.",
               bate ? "Elas somem, e ficam as de fora: " + sh(m, c) + "." : "O NumPy para com um <code>ValueError</code>, avisando que as dimensões não batem."],
      x: "Em <code>A @ W</code>, cada linha de <code>A</code> faz produto escalar com cada coluna de <code>W</code>, e para isso as duas precisam ter o mesmo tamanho. Regra do shape: <code>(m, k) @ (k, c)</code> dá <code>(m, c)</code>." };
  } };

  // ---------------- Sistemas e determinantes ----------------
  G.det2 = { t: "Determinante 2×2", f: (R, p) => {
    const A = [R.vec(2, -6, 6), R.vec(2, -6, 6)], [[a, b], [c, d]] = A, det = a * d - b * c;
    return { q: "Calcule " + $("\\det A") + " para " + $("A = " + M(A)) + ".", v: det, d: { A },
      ops: [{ v: a * d + b * c, why: "somou os produtos das diagonais",
              det: "É o resultado de " + $(n(a * d) + " + " + P(b * c) + " = " + n(a * d + b * c)) + ": os produtos das diagonais foram somados. No determinante, o da diagonal secundária é subtraído: " + $("ad - bc") + "." },
            { v: b * c - a * d, why: "subtraiu na ordem errada",
              det: "É o resultado de " + $(n(b * c) + " - " + P(a * d) + " = " + n(b * c - a * d)) + ": a subtração está na ordem inversa. É a diagonal principal menos a secundária: " + $("ad - bc") + "." },
            { v: a * b - c * d, why: "multiplicou as linhas, não as diagonais",
              det: "É o resultado de " + $(P(a) + "\\cdot " + P(b) + " - " + P(c) + "\\cdot " + P(d) + " = " + n(a * b - c * d)) + ": os produtos foram feitos dentro de cada linha. No determinante, eles cruzam: " + $("a") + " com " + $("d") + ", e " + $("b") + " com " + $("c") + "." },
            { v: a * c - b * d, why: "multiplicou as colunas, não as diagonais",
              det: "É o resultado de " + $(P(a) + "\\cdot " + P(c) + " - " + P(b) + "\\cdot " + P(d) + " = " + n(a * c - b * d)) + ": os produtos foram feitos dentro de cada coluna. No determinante, eles cruzam: " + $("a") + " com " + $("d") + ", e " + $("b") + " com " + $("c") + "." },
            { v: a + d, why: "somou a diagonal (isso é o traço)",
              det: "É " + $(n(a) + " + " + P(d) + " = " + n(a + d)) + ": a soma da diagonal é o traço, outra medida da matriz. O determinante multiplica as diagonais e subtrai: " + $("ad - bc") + "." }],
      passos: ["Dê nome aos números: " + $("a = " + n(a) + ",\\ b = " + n(b) + ",\\ c = " + n(c) + ",\\ d = " + n(d)) + ".",
               "Diagonal principal: " + $("ad = " + P(a) + "\\cdot " + P(d) + " = " + n(a * d)) + ". Diagonal secundária: " + $("bc = " + P(b) + "\\cdot " + P(c) + " = " + n(b * c)) + ".",
               "Subtraia: " + $("\\det A = ad - bc = " + n(a * d) + " - " + P(b * c) + " = " + n(det)) + "."],
      x: "O determinante de uma 2×2 mede quanto a matriz estica as áreas (e o sinal diz se ela espelha). Se ele é zero, a matriz achata o plano numa reta e não tem inversa." };
  } };

  G.det3 = { t: "Determinante 3×3 (Sarrus)", f: (R, p) => {
    const A = Array.from({ length: 3 }, () => R.vec(3, -2, 3)), [[a, b, c], [d, e, f], [g, h, i]] = A;
    const pos = [a * e * i, b * f * g, c * d * h], neg = [c * e * g, a * f * h, b * d * i], det = sum(pos) - sum(neg);
    const p3 = (x, y, z, r) => $(P(x) + "\\cdot " + P(y) + "\\cdot " + P(z) + " = " + n(r));
    return { q: "Calcule " + $("\\det A") + " para " + $("A = " + M(A)) + " (regra de Sarrus).", v: det, d: { A },
      ops: [{ v: a * e * i, why: "multiplicou só a diagonal principal",
              det: "É só o produto da diagonal principal, " + $(n(a * e * i)) + ". A regra de Sarrus soma três diagonais que descem e subtrai três que sobem." },
            { v: sum(pos), why: "esqueceu os três termos que subtraem",
              det: "É a soma das diagonais que descem, " + $(n(sum(pos))) + ": faltou subtrair a soma das que sobem, " + $(n(sum(neg))) + "." },
            { v: sum(pos) + sum(neg), why: "somou os termos que deviam subtrair",
              det: "É o resultado de " + $(n(sum(pos)) + " + " + P(sum(neg)) + " = " + n(sum(pos) + sum(neg))) + ": as diagonais que sobem foram somadas, mas elas entram com o sinal de menos." }],
      passos: ["Diagonais que descem: " + p3(a, e, i, pos[0]) + ", " + p3(b, f, g, pos[1]) + " e " + p3(c, d, h, pos[2]) + ". Soma: " + $(soma(pos) + " = " + n(sum(pos))) + ".",
               "Diagonais que sobem: " + p3(c, e, g, neg[0]) + ", " + p3(a, f, h, neg[1]) + " e " + p3(b, d, i, neg[2]) + ". Soma: " + $(soma(neg) + " = " + n(sum(neg))) + ".",
               "As que descem menos as que sobem: " + $("\\det A = " + n(sum(pos)) + " - " + P(sum(neg)) + " = " + n(det)) + "."],
      x: "Na regra de Sarrus, imagine as duas primeiras colunas repetidas ao lado da matriz: as três diagonais que descem entram com sinal +, e as três que sobem, com sinal −. Ela só vale para matrizes 3×3." };
  } };

  G.sist2 = { t: "Sistema 2×2", f: (R, p) => {
    let a, b, c, d; do { a = R.int(-4, 4); b = R.int(-4, 4); c = R.int(-4, 4); d = R.int(-4, 4); } while (a * d - b * c === 0 || !a || !b || (!c && !d));
    const x = R.int(-5, 5), y = R.int(-5, 5), e = a * x + b * y, f = c * x + d * y;
    const eq = (p1, p2, rhs) => lin([p1, p2], ["x", "y"]) + " = " + n(rhs);
    const subst = (p1, p2) => P(p1) + "\\cdot " + P(x) + " + " + P(p2) + "\\cdot " + P(y);
    const D = a * d - b * c, Dx = e * d - b * f, Dy = a * f - e * c;
    const testa = (xx, yy) => {
      const l1 = a * xx + b * yy, l2 = c * xx + d * yy;
      return l1 !== e ? "a 1ª equação dá " + $(P(a) + "\\cdot " + P(xx) + " + " + P(b) + "\\cdot " + P(yy) + " = " + n(l1)) + ", e não " + $(n(e))
                      : "a 1ª equação até bate, mas a 2ª dá " + $(P(c) + "\\cdot " + P(xx) + " + " + P(d) + "\\cdot " + P(yy) + " = " + n(l2)) + ", e não " + $(n(f));
    };
    return { q: "Resolva o sistema " + $("\\begin{cases} " + eq(a, b, e) + " \\\\ " + eq(c, d, f) + " \\end{cases}"),
      v: [x, y], fmt: v => par(v[0], v[1], "x", "y"), d: { A: [[a, b], [c, d]], b: [e, f] },
      ops: [{ v: [y, x], why: "trocou x e y", det: "Com " + par(y, x, "x", "y") + ", " + testa(y, x) + ". Os valores trocaram de letra." },
            { v: [-x, y], why: "errou o sinal de x", det: "Com " + par(-x, y, "x", "y") + ", " + testa(-x, y) + ". O sinal de " + $("x") + " está trocado." },
            { v: [x + b, y - a], why: "serve só na 1ª equação", det: "Com " + par(x + b, y - a, "x", "y") + ", " + testa(x + b, y - a) + ". A solução precisa servir nas duas equações ao mesmo tempo." }],
      passos: ["Determinante do sistema (regra de Cramer): " + $("D = " + P(a) + "\\cdot " + P(d) + " - " + P(b) + "\\cdot " + P(c) + " = " + n(D)) + ".",
               "Troque a coluna de " + $("x") + " pelos resultados: " + $("D_x = " + P(e) + "\\cdot " + P(d) + " - " + P(b) + "\\cdot " + P(f) + " = " + n(Dx)) + ", então " + $("x = \\dfrac{" + n(Dx) + "}{" + n(D) + "} = " + n(x)) + ".",
               "Troque a coluna de " + $("y") + ": " + $("D_y = " + P(a) + "\\cdot " + P(f) + " - " + P(e) + "\\cdot " + P(c) + " = " + n(Dy)) + ", então " + $("y = \\dfrac{" + n(Dy) + "}{" + n(D) + "} = " + n(y)) + ".",
               "Confira nas duas equações: " + $(subst(a, b) + " = " + n(e)) + " ✓ e " + $(subst(c, d) + " = " + n(f)) + " ✓."],
      x: "Resolver o sistema é achar o ponto em que as duas retas se cruzam. Como o determinante não é zero, as retas não são paralelas e se cruzam num ponto só. A regra de Cramer acha esse ponto com determinantes; isolar uma variável e substituir na outra equação dá o mesmo resultado." };
  } };

  G.detarea = { t: "Determinante e área", f: (R, p) => {
    let A; do { A = [R.vec(2, -4, 5), R.vec(2, -4, 5)]; } while (A[0][0] * A[1][1] - A[0][1] * A[1][0] === 0);
    const [[a, b], [c, d]] = A, det = a * d - b * c, e3 = Math.abs(a * d + b * c);
    return { q: "Um quadrado de área 1 passa pela transformação " + $("A = " + M(A)) + ". Qual é a área da figura que sai?", v: Math.abs(det), d: { A },
      ops: [{ v: det, why: "área não é negativa: use o módulo do det",
              det: "É o próprio determinante, " + $(n(det)) + ". Ele pode ser negativo (quando a figura sai espelhada), mas área não: use o módulo, " + $("|" + n(det) + "| = " + n(Math.abs(det))) + "." },
            { v: a + d, why: "somou a diagonal (isso é o traço)",
              det: "É " + $(n(a) + " + " + P(d) + " = " + n(a + d)) + ": a soma da diagonal é o traço, e não a área. A área vem do determinante." },
            { v: e3, why: "somou os produtos das diagonais",
              det: "É " + $("|" + n(a * d) + " + " + P(b * c) + "| = " + n(e3)) + ": os produtos das diagonais foram somados. No determinante, o segundo é subtraído." },
            { v: Math.abs(a * d), why: "usou só a diagonal principal",
              det: "É " + $("|" + P(a) + "\\cdot " + P(d) + "| = " + n(Math.abs(a * d))) + ": faltou subtrair o produto da outra diagonal, " + $("bc = " + n(b * c)) + "." },
            { v: Math.abs(a * b - c * d), why: "multiplicou as linhas, não as diagonais",
              det: "É " + $("|" + P(a) + "\\cdot " + P(b) + " - " + P(c) + "\\cdot " + P(d) + "| = " + n(Math.abs(a * b - c * d))) + ": os produtos foram feitos dentro de cada linha. No determinante, eles cruzam: " + $("a") + " com " + $("d") + ", e " + $("b") + " com " + $("c") + "." }],
      passos: ["Calcule o determinante: " + $("\\det A = " + P(a) + "\\cdot " + P(d) + " - " + P(b) + "\\cdot " + P(c) + " = " + n(a * d) + " - " + P(b * c) + " = " + n(det)) + ".",
               "A área nova é a antiga vezes o módulo do determinante: " + $("1 \\cdot |" + n(det) + "| = " + n(Math.abs(det))) + (det < 0 ? ". O sinal negativo só indica que a figura foi espelhada." : ".")],
      x: "O módulo do determinante é o fator de escala das áreas: toda figura que passa pela transformação tem a área multiplicada por ele. Determinante zero achata tudo numa reta (área zero)." };
  } };

  G.detsing = { t: "Quando a matriz não tem inversa", f: (R, p) => {
    const a = R.pick([1, 2, 3, -1, -2]), k = R.nz(-4, 4), c = R.nz(-4, 4), b = a * k, sol = k * c;
    const detCom = t => $(n(a) + "\\cdot " + P(t) + " - " + P(b) + "\\cdot " + P(c) + " = " + n(a * t - b * c));
    return { q: "Para qual valor de " + $("t") + " a matriz " + $(M([[a, b], [c, "t"]])) + " não tem inversa?", v: sol, d: { a, b, c },
      ops: [{ v: -sol, why: "errou o sinal", det: "Com " + $("t = " + n(-sol)) + ", o determinante dá " + detCom(-sol) + ", e não 0: o sinal se perdeu ao passar o termo para o outro lado." },
            { v: b * c, why: "esqueceu de dividir por " + nt(a),
              det: "Com " + $("t = " + n(b * c)) + ", o determinante dá " + detCom(b * c) + ", e não 0: faltou dividir por " + $(n(a)) + ", o número que multiplica " + $("t") + "." },
            { v: 0, why: "achou que t = 0 zera o determinante", det: "Com " + $("t = 0") + ", o determinante dá " + detCom(0) + ", que não é 0." }],
      passos: ["A matriz não tem inversa quando o determinante é zero: " + $(n(a) + "\\cdot t - " + P(b) + "\\cdot " + P(c) + " = 0") + ".",
               "Faça o produto conhecido: " + $(n(a) + "t - " + P(b * c) + " = 0") + ".",
               "Isole " + $("t") + ": " + $(n(a) + "t = " + n(b * c)) + ", então " + $("t = \\dfrac{" + n(b * c) + "}{" + n(a) + "} = " + n(sol)) + "."],
      x: "Uma matriz só tem inversa se o determinante for diferente de zero. Com determinante zero, as linhas ficam proporcionais (aqui, a 2ª linha vira um múltiplo da 1ª), e a matriz achata o plano numa reta." };
  } };

  // ---------------- Inversa ----------------
  G.inv2 = { t: "Inversa 2×2", f: (R, p) => {
    let A = mm(mm([[1, R.int(-2, 2)], [0, 1]], [[R.pick([1, 1, -1, 2]), 0], [0, 1]]), [[1, 0], [R.int(-2, 2), 1]]);   // det 1, -1 ou 2
    if (R.rnd() < 0.4) A = A.map(r => [r[1], r[0]]);
    const [[a, b], [c, d]] = A, det = a * d - b * c, inv = [[d / det, -b / det], [-c / det, a / det]];
    const confira = " Para conferir, multiplique por " + $("A") + ": o resultado precisa ser a identidade.";
    return { q: "Calcule " + $("A^{-1}") + " para " + $("A = " + M(A)) + ".", v: inv, d: { A },
      ops: [{ v: [[d, -b], [-c, a]], why: "esqueceu de dividir pelo det",
              det: "A diagonal e os sinais foram trocados certo, mas faltou dividir tudo por " + $("\\det A = " + n(det)) + "." },
            { v: [[d / det, b / det], [c / det, a / det]], why: "trocou a diagonal, mas esqueceu os sinais",
              det: "A diagonal principal trocou de lugar, mas " + $("b") + " e " + $("c") + " ficaram com o sinal original. Eles precisam trocar de sinal." + confira },
            { v: [[a / det, -b / det], [-c / det, d / det]], why: "trocou os sinais, mas não a diagonal",
              det: "Os sinais de " + $("b") + " e " + $("c") + " foram trocados, mas " + $("a") + " e " + $("d") + " ficaram no lugar. Eles precisam trocar de posição." + confira },
            { v: [[-d / det, b / det], [c / det, -a / det]], why: "errou o sinal de tudo",
              det: "Todos os sinais saíram invertidos: isso é " + $("-A^{-1}") + "." + confira }],
      passos: ["Calcule o determinante: " + $("\\det A = " + P(a) + "\\cdot " + P(d) + " - " + P(b) + "\\cdot " + P(c) + " = " + n(det)) + ".",
               "Troque " + $("a") + " e " + $("d") + " de lugar e troque o sinal de " + $("b") + " e " + $("c") + ": " + $(M([[d, -b], [-c, a]])) + ".",
               "Divida tudo pelo determinante: " + $("A^{-1} = \\dfrac{1}{" + n(det) + "}" + M([[d, -b], [-c, a]]) + " = " + M(inv)) + ".",
               "Confira: " + $("A\\,A^{-1} = " + M(mm(A, inv))) + ", a identidade."],
      x: "A inversa desfaz o que a matriz faz: " + $("A\\,A^{-1} = I") + ". Na 2×2 há uma fórmula pronta (trocar a diagonal, trocar os sinais da outra e dividir pelo determinante), que só funciona se o determinante não for zero." };
  } };

  G.invdiag = { t: "Inversa de matriz diagonal", f: (R, p) => {
    const vals = R.shuffle([2, 4, 5, 10, -2, -4, -5]).slice(0, R.pick([2, 3]));
    const D = vals.map((x, i) => vals.map((_, j) => (i === j ? x : 0))), inv = D.map((r, i) => r.map((x, j) => (i === j ? 1 / x : 0)));
    return { q: "Calcule a inversa de " + $("D = " + M(D)) + ".", v: inv, d: { D },
      ops: [{ v: D.map(r => r.map(x => -x)), why: "só trocou os sinais",
              det: "Trocar o sinal não desfaz a multiplicação: " + $("D") + " vezes essa matriz não dá a identidade. Inverter é trocar cada número da diagonal por 1 dividido por ele." },
            { v: inv.map(r => r.map(x => -x)), why: "inverteu e também trocou os sinais",
              det: "Os números foram invertidos certo, mas o sinal não muda: o inverso de " + $(n(vals[0])) + " é " + $(n(1 / vals[0])) + ", com o mesmo sinal." },
            { v: D, why: "achou que a diagonal não muda",
              det: "Essa é a própria " + $("D") + ": uma matriz diagonal só é a sua própria inversa quando a diagonal tem apenas 1 e −1. Aqui, cada número precisa virar 1 dividido por ele." }],
      passos: ["Na matriz diagonal, cada número da diagonal age sozinho. Inverta um por um: " + vals.map(x => $("\\tfrac{1}{" + n(x) + "} = " + n(1 / x))).join(", ") + ".",
               "Fora da diagonal, os zeros continuam zeros: " + $("D^{-1} = " + M(inv)) + ".",
               "Confira: " + $("D\\,D^{-1} = I") + ", porque cada número da diagonal vezes o seu inverso dá 1."],
      x: "Uma matriz diagonal estica cada eixo por um número. Para desfazer, basta encolher cada eixo pelo mesmo número: por isso a inversa só troca cada número da diagonal pelo seu inverso." };
  } };

  G.axb = { t: "Resolver Ax = b com a inversa", f: (R, p) => {
    let A = mm([[1, R.int(-2, 2)], [0, 1]], [[1, 0], [R.int(-2, 2), 1]]);   // det 1: inversa inteira
    if (R.rnd() < 0.5) A = A.map(r => [r[1], r[0]]);
    const x = R.vec(2, -4, 4), b = mv(A, x), [[a, bb], [c, d]] = A, det = a * d - bb * c, inv = [[d / det, -bb / det], [-c / det, a / det]];
    const e1 = mv(A, b), tr3 = [x[1], x[0]];
    return { q: "Resolva " + $("A\\,x = b") + " para " + $("A = " + M(A)) + " e " + $("b = " + V(b)) + ".", v: x, d: { A, b },
      ops: [{ v: e1, why: "multiplicou b por A em vez de A⁻¹",
              det: "É o resultado de " + $("A\\,b = " + V(e1)) + ": aplicar " + $("A") + " de novo leva para mais longe. Para voltar, use a inversa: " + $("x = A^{-1} b") + "." },
            { v: b.slice(), why: "achou que x = b",
              det: "Esse é o próprio " + $("b") + ". Ele é o resultado de aplicar " + $("A") + " em " + $("x") + "; para achar " + $("x") + ", é preciso desfazer " + $("A") + "." },
            { v: tr3, why: "trocou as coordenadas",
              det: "As coordenadas estão na ordem invertida. Confira: " + $("A" + V(tr3) + " = " + V(mv(A, tr3))) + ", e não " + $(V(b)) + "." }],
      passos: ["Calcule a inversa: " + $("\\det A = " + n(det)) + " e " + $("A^{-1} = \\dfrac{1}{" + n(det) + "}" + M([[d, -bb], [-c, a]]) + " = " + M(inv)) + ".",
               "Multiplique a inversa por " + $("b") + ", linha por linha: " + $(prods(inv[0], b) + " = " + n(x[0])) + " e " + $(prods(inv[1], b) + " = " + n(x[1])) + ", então " + $("x = " + V(x)) + ".",
               "Confira: " + $("A\\,x = " + V(mv(A, x))) + ", que é o " + $("b") + "."],
      x: "Se " + $("A") + " leva " + $("x") + " até " + $("b") + ", a inversa faz o caminho de volta: " + $("x = A^{-1} b") + ". Na prática, os computadores resolvem o sistema direto (como o <code>np.linalg.solve</code>), sem calcular a inversa, que é mais lento e menos preciso." };
  } };

  // ---------------- Autovalores e autovetores ----------------
  G.eigtri = { t: "Autovalores de matriz triangular", f: (R, p) => {
    let a, d; do { a = R.int(-5, 6); d = R.int(-5, 6); } while (a === d);
    const b = R.nz(-5, 5), A = R.rnd() < 0.6 ? [[a, b], [0, d]] : [[a, 0], [b, d]];
    const AL = A.map((r, i) => r.map((x, j) => (i === j ? n(x) + " - \\lambda" : n(x))));
    return { q: "Quais são os autovalores de " + $("A = " + M(A)) + "?", v: [Math.min(a, d), Math.max(a, d)], fmt: lamPair, d: { A },
      ops: [{ v: [a, b], why: "pegou números fora da diagonal",
              det: "O " + $(n(b)) + " está fora da diagonal. Na matriz triangular, os autovalores são os dois números da diagonal: " + $(n(a)) + " e " + $(n(d)) + "." },
            { v: [a + d, a * d], why: "calculou o traço e o det",
              det: "Esses são o traço (" + $(n(a + d)) + ") e o determinante (" + $(n(a * d)) + "). Os autovalores somam o traço e multiplicam o determinante, mas não são eles." },
            { v: [-a, -d], why: "errou o sinal",
              det: "Os sinais estão trocados. Em " + $("(" + n(a) + " - \\lambda)(" + n(d) + " - \\lambda) = 0") + ", cada parêntese zera quando " + $("\\lambda") + " é igual ao número da diagonal, com o mesmo sinal." }],
      passos: ["Monte " + $("A - \\lambda I") + ", subtraindo " + $("\\lambda") + " da diagonal: " + $(M(AL)) + ".",
               "Como a matriz é triangular, o determinante é o produto da diagonal: " + $("(" + n(a) + " - \\lambda)(" + n(d) + " - \\lambda) = 0") + ".",
               "Um produto é zero quando um dos fatores é zero: " + lamPair([a, d]) + "."],
      x: "Em matrizes triangulares (com zeros de um lado da diagonal), os autovalores são os números da própria diagonal: o determinante de " + $("A - \\lambda I") + " vira só o produto da diagonal." };
  } };

  G.eigtd = { t: "Autovalores pelo traço e o determinante", f: (R, p) => {
    let l1, l2; do { l1 = R.int(-4, 7); l2 = R.int(-4, 7); } while (l1 === l2);
    const T = l1 + l2, D = l1 * l2;
    const poly = "\\lambda^2" + (T ? (T > 0 ? " - " : " + ") + (Math.abs(T) === 1 ? "" : n(Math.abs(T))) + "\\lambda" : "") + (D ? (D > 0 ? " + " : " - ") + n(Math.abs(D)) : "") + " = 0";
    return { q: "Uma matriz 2×2 tem traço " + $(n(T)) + " e determinante " + $(n(D)) + ". Quais são os autovalores?", v: [Math.min(l1, l2), Math.max(l1, l2)], fmt: lamPair, d: { T, D },
      ops: [{ v: [T, D], why: "usou o traço e o det como se fossem os autovalores",
              det: "Esses são o próprio traço e o próprio determinante. Os autovalores são dois números que somam " + $(n(T)) + " e multiplicam " + $(n(D)) + "." },
            { v: [-l1, -l2], why: "errou o sinal",
              det: "A soma deles dá " + $(n(-T)) + ", e não " + $(n(T)) + ": os sinais estão trocados." },
            { v: [l1 + 1, l2 - 1], why: "a soma bate, mas o produto não",
              det: "A soma dá " + $(n(T)) + ", certo, mas o produto dá " + $(n((l1 + 1) * (l2 - 1))) + ", e não " + $(n(D)) + "." }],
      passos: ["Os autovalores somam o traço e multiplicam o determinante: " + $("\\lambda_1 + \\lambda_2 = " + n(T)) + " e " + $("\\lambda_1 \\lambda_2 = " + n(D)) + ".",
               "Então eles são as raízes de " + $(poly) + ".",
               "Procure dois números com soma " + $(n(T)) + " e produto " + $(n(D)) + ": " + lamPair([l1, l2]) + ". Confira: " + $(n(l1) + " + " + P(l2) + " = " + n(T)) + " e " + $(n(l1) + "\\cdot " + P(l2) + " = " + n(D)) + "."],
      x: "Numa 2×2, o polinômio característico é " + $("\\lambda^2 - (\\text{traço})\\,\\lambda + \\det = 0") + ". Por isso o traço e o determinante bastam para achar os autovalores." };
  } };

  G.eigvec = { t: "É autovetor? Qual o autovalor?", f: (R, p) => {
    const v = R.pick([[1, 1], [1, -1], [1, 2], [2, 1]]), lam = R.nz(-4, 5), eig = R.rnd() < 0.7;
    const row = t => { for (let k = 0; k < 200; k++) { const r0 = R.int(-4, 5), rest = t - r0 * v[0]; if (rest % v[1] === 0 && Math.abs(rest / v[1]) <= 9) return [r0, rest / v[1]]; } return null; };
    const paralelo = w => w[0] * v[1] === w[1] * v[0];
    let A = null;
    if (eig) { const l1 = row(lam * v[0]), l2 = row(lam * v[1]); if (l1 && l2) A = [l1, l2]; }   // linhas com A·v = λ·v
    if (!A) do { A = [R.vec(2, -4, 5), R.vec(2, -4, 5)]; } while (paralelo(mv(A, v)));             // ou uma A qualquer em que v não é autovetor
    const w = mv(A, v), par1 = paralelo(w), L = par1 ? w[0] / v[0] : null;
    const fmt = x => (x === "nao" ? "Não é autovetor" : "Sim, com " + $("\\lambda = " + n(x)));
    const naoMult = $("A\\,v = " + V(w)) + " não é múltiplo de " + $(V(v)) + ", então não existe autovalor para ele.";
    const razoes = $("\\dfrac{" + n(w[0]) + "}{" + n(v[0]) + "}") + " e " + $("\\dfrac{" + n(w[1]) + "}{" + n(v[1]) + "}");
    const chute = l => "Com " + $("\\lambda = " + n(l)) + ", " + $("A\\,v") + " teria de ser " + $(V(mul(l, v))) + ", mas é " + $(V(w)) + ". " + naoMult;
    const ops = par1
      ? [{ v: "nao", why: "Av ficou na mesma direção de v", det: "É autovetor, sim: " + $("A\\,v = " + V(w) + " = " + n(L) + "\\cdot " + V(v)) + ", na mesma direção de " + $("v") + "." },
         { v: A[0][0], why: "pegou o 1º número de A", det: "O " + $(n(A[0][0])) + " é só o 1º número da matriz. O autovalor sai de comparar " + $("A\\,v") + " com " + $("v") + ": " + $(V(w) + " = " + n(L) + "\\cdot " + V(v)) + "." },
         { v: -L, why: "errou o sinal", det: "Com " + $("\\lambda = " + n(-L)) + ", daria " + $(V(mul(-L, v))) + ", e não " + $(V(w)) + ": o sinal está trocado." },
         { v: w[0], why: "não dividiu pela coordenada de v", det: "O " + $(n(w[0])) + " é a 1ª coordenada de " + $("A\\,v") + ". Para achar " + $("\\lambda") + ", divida pela coordenada de " + $("v") + ": " + $("\\dfrac{" + n(w[0]) + "}{" + n(v[0]) + "} = " + n(L)) + "." }]
      : [{ v: r2(w[0] / v[0]), why: "dividiu só a 1ª coordenada", det: "A 1ª coordenada sugere " + $("\\dfrac{" + n(w[0]) + "}{" + n(v[0]) + "}") + ", mas a 2ª dá " + $("\\dfrac{" + n(w[1]) + "}{" + n(v[1]) + "}") + ": números diferentes. " + naoMult },
         { v: A[0][0], why: "pegou o 1º número de A", det: "O " + $(n(A[0][0])) + " é só o 1º número de " + $("A") + ". E " + naoMult },
         { v: A[0][0] + A[1][1], why: "usou o traço", det: "O traço (" + $(n(A[0][0] + A[1][1])) + ") é a soma dos autovalores, e não um autovalor. E " + naoMult },
         { v: r2(w[1] / v[1]), why: "dividiu só a 2ª coordenada", det: "A 2ª coordenada sugere " + $("\\dfrac{" + n(w[1]) + "}{" + n(v[1]) + "}") + ", mas a 1ª dá " + $("\\dfrac{" + n(w[0]) + "}{" + n(v[0]) + "}") + ": números diferentes. " + naoMult },
         { v: A[1][1], why: "pegou o último número de A", det: "O " + $(n(A[1][1])) + " é só o último número de " + $("A") + ". E " + naoMult },
         { v: 1, why: "chutou λ = 1", det: chute(1) },
         { v: -1, why: "chutou λ = −1", det: chute(-1) }];
    return { q: "Seja " + $("A = " + M(A)) + ". O vetor " + $("v = " + V(v)) + " é autovetor de A? Se for, com qual autovalor?", v: par1 ? L : "nao", fmt, d: { A, v },
      ops,
      passos: ["Multiplique " + $("A") + " por " + $("v") + ", linha por linha: " + $("A\\,v = (" + prods(A[0], v) + ",\\ " + prods(A[1], v) + ") = " + V(w)) + ".",
               par1 ? "Compare com " + $("v") + ": " + $(V(w) + " = " + n(L) + "\\cdot " + V(v)) + " (as duas coordenadas foram multiplicadas pelo mesmo número)."
                    : "Compare com " + $("v") + ": " + razoes + " dão números diferentes, então " + $("A\\,v") + " não é um múltiplo de " + $("v") + ".",
               par1 ? "Então " + $("v") + " é autovetor, com " + $("\\lambda = " + n(L)) + "." : "Então " + $("v") + " não é autovetor de " + $("A") + "."],
      x: "Um autovetor é uma direção que a matriz só estica (ou encolhe, ou inverte), sem girar: " + $("A\\,v = \\lambda\\,v") + ". O número " + $("\\lambda") + ", o autovalor, diz quanto ela estica." };
  } };

  G.eigpot = { t: "Potência de matriz num autovetor", f: (R, p) => {
    const lam = R.pick([-3, -2, 2, 3, 4]), v = R.vec(2, -3, 3).map(x => x || 1), k = R.pick([2, 2, 3]), lk = Math.pow(lam, k);
    return { q: "Sabendo que " + $("A\\,v = " + n(lam) + "\\,v") + " para " + $("v = " + V(v)) + ", quanto vale " + $("A^{" + k + "}\\,v") + "?", v: mul(lk, v), d: { lam, v, k },
      ops: [{ v: mul(lam, v), why: "aplicou A uma vez só",
              det: "Isso é " + $("A\\,v = " + n(lam) + "\\,v = " + V(mul(lam, v))) + ": " + $("A") + " foi aplicada uma vez só. Em " + $("A^{" + k + "}v") + ", ela age " + k + " vezes, e cada vez multiplica por " + $(n(lam)) + "." },
            { v: mul(k * lam, v), why: "multiplicou λ por " + k + " em vez de elevar",
              det: "É o resultado de " + $(n(k) + "\\cdot " + P(lam) + " = " + n(k * lam)) + " vezes " + $("v") + ": o " + k + " multiplicou " + $("\\lambda") + ", mas ele é expoente. Aplicar " + $("A") + " " + k + " vezes multiplica por " + $("\\lambda") + " " + k + " vezes: " + $(P(lam) + "^{" + k + "} = " + n(lk)) + "." },
            { v: lk, why: "esqueceu o vetor (ficou só o número)",
              det: "O " + $(n(lk)) + " é o fator certo, mas o resultado continua sendo um vetor: " + $(n(lk) + "\\cdot " + V(v)) + "." }],
      passos: ["Cada vez que " + $("A") + " age em " + $("v") + ", ele é multiplicado por " + $(n(lam)) + ": " + $("A\\,v = " + n(lam) + "\\,v") + ".",
               "Aplicando " + k + " vezes, o fator se repete " + k + " vezes: " + $("A^{" + k + "}v = " + P(lam) + "^{" + k + "}\\,v = " + n(lk) + "\\,v") + ".",
               "Multiplique o vetor: " + $(n(lk) + "\\cdot " + V(v) + " = " + V(mul(lk, v))) + "."],
      x: "Num autovetor, potência de matriz vira potência de número: " + $("A^k v = \\lambda^k v") + ". É isso que torna os autovetores tão úteis para entender o que acontece quando uma transformação se repete muitas vezes." };
  } };

  // ---------------- SVD e PCA ----------------
  const pctF = x => $(n(x, 1) + "\\%");
  G.varexp = { t: "Variância explicada pelos autovalores", f: (R, p) => {
    const S = R.pick([10, 20, 25, 40, 50]);
    let l; do { const a = R.int(Math.ceil(S * 0.35), Math.floor(S * 0.8)), b = R.int(1, Math.max(1, S - a - 1)); l = [a, b, S - a - b].sort((x, y) => y - x); } while (l[2] <= 0 || l[0] === l[1] || l[1] === l[2]);
    const pct = 100 * l[0] / S;
    return { q: "A PCA achou os autovalores da covariância " + $("\\lambda = " + l.map(N1).join(",\\ ")) + ". Que porcentagem da variância a 1ª componente explica?",
      v: pct, fmt: pctF, d: { l },
      ops: [{ v: 100 * l[0] / l[1], why: "dividiu pelo 2º autovalor",
              det: "É " + $("\\dfrac{" + n(l[0]) + "}{" + n(l[1]) + "}") + " em porcentagem: comparou a 1ª componente só com a 2ª. A variância explicada divide pela soma de todos os autovalores." },
            { v: 100 * l[0] / (l[0] + l[1]), why: "esqueceu a 3ª componente",
              det: "É " + $("\\dfrac{" + n(l[0]) + "}{" + n(l[0]) + " + " + n(l[1]) + "}") + " em porcentagem: a 3ª componente ficou fora da soma. O total da variância soma todos os autovalores." },
            { v: l[0], why: "usou o autovalor direto como porcentagem",
              det: "O autovalor " + $(n(l[0])) + " é a variância da 1ª componente, e não a porcentagem. Divida pelo total, " + $(n(S)) + ", para saber a fração." }],
      passos: ["Some todos os autovalores (a variância total): " + $(l.map(N1).join(" + ") + " = " + n(S)) + ".",
               "Divida o 1º pelo total: " + $("\\dfrac{" + n(l[0]) + "}{" + n(S) + "} = " + n(l[0] / S, 3)) + ".",
               "Passe para porcentagem: " + $(n(l[0] / S, 3) + "\\cdot 100 = " + n(pct, 1) + "\\%") + "."],
      x: "Na PCA, cada autovalor da matriz de covariância é a variância dos dados naquela componente. A fração de cada um no total diz quanto da variação dos dados a componente guarda." };
  } };

  const SV = [[4, 3], [5, 4, 3], [7, 1], [6, 3, 2, 1], [5, 4, 2, 2, 1], [9, 4, 1, 1, 1], [7, 5, 4, 3, 1], [8, 4, 4, 2], [6, 6, 4, 2, 2, 2]];
  G.varsing = { t: "Variância explicada pelos valores singulares", f: (R, p) => {
    const s = R.pick(SV), sq = s.map(x => x * x), S2 = sum(sq), pct = 100 * sq[0] / S2;
    return { q: "A SVD dos dados (já centralizados) deu os valores singulares " + $("\\sigma = " + s.map(N1).join(",\\ ")) + ". Que porcentagem da variância a 1ª componente explica?",
      v: pct, fmt: pctF, d: { s },
      ops: [{ v: 100 * s[0] / sum(s), why: "usou σ sem elevar ao quadrado",
              det: "É " + $("\\dfrac{" + n(s[0]) + "}{" + s.map(N1).join(" + ") + "}") + " em porcentagem: usou os valores singulares direto. A variância de cada componente é proporcional a " + $("\\sigma^2") + ": eleve ao quadrado antes de dividir." },
            { v: 100 * sq[0] / (sum(s) * sum(s)), why: "elevou a soma ao quadrado",
              det: "É " + $("\\dfrac{" + n(s[0]) + "^2}{(" + s.map(N1).join(" + ") + ")^2}") + " em porcentagem: elevou a soma ao quadrado. O certo é somar os quadrados de cada um." },
            { v: 100 * s[0] / S2, why: "esqueceu de elevar o σ₁",
              det: "O denominador está certo (a soma dos quadrados), mas o numerador ficou " + $(n(s[0])) + ", sem elevar: o certo é " + $(n(s[0]) + "^2 = " + n(sq[0])) + "." }],
      passos: ["Eleve cada valor singular ao quadrado: " + $(s.map(x => n(x) + "^2 = " + n(x * x)).join(",\\quad ")) + ".",
               "Some os quadrados: " + $(sq.map(N1).join(" + ") + " = " + n(S2)) + ".",
               "Divida o 1º pelo total e passe para porcentagem: " + $("\\dfrac{" + n(sq[0]) + "}{" + n(S2) + "} \\approx " + n(pct, 1) + "\\%") + "."],
      x: "Na SVD de dados centralizados, a variância de cada componente é proporcional ao quadrado do seu valor singular. Por isso a conta usa " + $("\\sigma^2") + ", e não " + $("\\sigma") + "." };
  } };

  G.ncomp = { t: "Quantas componentes manter", f: (R, p) => {
    const meta = R.pick([80, 90, 95]);
    let l, k, cum;
    do {
      l = Array.from({ length: R.int(4, 6) }, () => R.int(1, 12)).sort((a, b) => b - a);
      const S = sum(l); let acc = 0; cum = l.map(x => (acc += x, 100 * acc / S));
      k = cum.findIndex(c => c >= meta - 1e-9) + 1;
    } while (k < 2 || cum.some(c => Math.abs(c - meta) < 0.05));   // nada de empate na meta
    const cand = [...new Set([k - 1, k + 1, k + 2, l.length, 1, 2])].filter(x => x >= 1 && x <= l.length && x !== k);
    const comp = x => x + (x === 1 ? " componente" : " componentes");
    return { q: "Os autovalores da covariância são " + $(l.map(N1).join(",\\ ")) + ". Qual é o menor número de componentes que explica pelo menos " + meta + "% da variância?",
      v: k, fmt: comp, d: { l, meta },
      ops: cand.slice(0, 3).map(x => ({ v: x, why: x < k ? "ainda não chega a " + meta + "%" : "passa do necessário",
        det: x < k ? "Com " + comp(x) + ", o acumulado é " + nt(cum[x - 1], 1) + "%, ainda abaixo de " + meta + "%."
                   : "Com " + comp(x) + ", o acumulado passa de " + meta + "%, mas " + k + " já bastavam: a pergunta pede o menor número." })),
      passos: ["Some todos os autovalores: " + $(l.map(N1).join(" + ") + " = " + n(sum(l))) + ".",
               "Acumule do maior para o menor, em porcentagem do total: " + cum.map((c, i) => (i + 1) + " → " + nt(c, 1) + "%").join(" · ") + ".",
               "A primeira vez que o acumulado chega a " + meta + "% é com " + comp(k) + "."],
      x: "Manter só as componentes que explicam a maior parte da variância reduz a dimensão dos dados perdendo pouca informação. O critério mais comum é parar quando o acumulado atinge a meta (como 90% ou 95%)." };
  } };

  G.svdshape = { t: "Shapes da SVD no NumPy", f: (R, p) => {
    const m = R.pick([30, 50, 100, 200]), k = R.pick([5, 10, 20]), full = R.rnd() < 0.5, what = R.pick(["U", "S", "Vt"]);
    const sh = a => "<code>(" + a.join(", ") + (a.length === 1 ? "," : "") + ")</code>";
    const ans = what === "U" ? (full ? [m, m] : [m, k]) : what === "S" ? [k] : [k, k];
    const pool = [[m, m], [m, k], [k, k], [k], [m], [k, m]].filter(a => a.join("x") !== ans.join("x"));
    const qual = a => {
      const t = a.join("x");
      if (t === m + "x" + m) return "Esse é o shape de <code>U</code> com <code>full_matrices=True</code> (quadrada, " + m + " × " + m + ").";
      if (t === m + "x" + k) return "Esse é o shape da própria <code>A</code>, e também o de <code>U</code> na SVD reduzida (<code>full_matrices=False</code>).";
      if (t === k + "x" + k) return "Esse é o shape de <code>Vt</code>: " + k + " × " + k + ".";
      if (t === String(k)) return "Esse é o shape de <code>S</code>: um vetor com os " + k + " valores singulares.";
      if (t === String(m)) return "Esse shape não aparece na SVD: <code>S</code> tem um número por valor singular, e eles são " + k + ".";
      return "Esse é o shape de <code>A</code> transposta, e não de um dos fatores.";
    };
    return { q: "<code>A</code> tem shape " + sh([m, k]) + " e você roda <code>U, S, Vt = np.linalg.svd(A, full_matrices=" + (full ? "True" : "False") + ")</code>. Qual é o shape de <code>" + what + "</code>?",
      v: ans.join("x"), fmt: v => sh(String(v).split("x").map(Number)), d: { m, k, full, what },
      ops: R.shuffle(pool).slice(0, 3).map(a => ({ v: a.join("x"), why: "", det: qual(a) + " A pergunta pede o shape de <code>" + what + "</code>." })),
      passos: ["<code>A</code> tem shape " + sh([m, k]) + ": " + m + " linhas (as amostras) e " + k + " colunas (os atributos).",
               full ? "Com <code>full_matrices=True</code>, <code>U</code> é quadrada: " + sh([m, m]) + "." : "Com <code>full_matrices=False</code> (SVD reduzida), <code>U</code> fica com " + k + " colunas: " + sh([m, k]) + ".",
               "<code>S</code> vem como vetor, com os " + k + " valores singulares: " + sh([k]) + ". E <code>Vt</code> é " + sh([k, k]) + ".",
               "Então <code>" + what + "</code> tem shape " + sh(ans) + "."],
      x: "A SVD escreve " + $("A = U\\,\\Sigma\\,V^T") + ". O NumPy devolve " + $("\\Sigma") + " como um vetor (só a diagonal). A versão reduzida descarta as colunas de " + $("U") + " que só multiplicariam zeros, e economiza memória quando há muito mais linhas que colunas." };
  } };

  G.pcaproj = { t: "Coordenada na 1ª componente (PCA)", f: (R, p) => {
    const w = R.pick([[0.6, 0.8], [0.8, 0.6], [-0.6, 0.8], [0.8, -0.6], [1, 0], [0, 1]]), mu = R.vec(2, -3, 5), x = R.vec(2, -3, 8), c = sub(x, mu), s = r2(dot(c, w));
    const e1 = r2(dot(x, w)), e2 = r2(dot(c, [w[1], w[0]])), e3 = r2(nrm(c));
    return { q: "Na PCA, a 1ª componente é " + $("w = " + V(w, 1)) + " e a média dos dados é " + $("\\mu = " + V(mu)) + ". Qual é a coordenada do ponto " + $("x = " + V(x)) + " nessa componente?",
      v: s, d: { w, mu, x },
      ops: [{ v: e1, why: "esqueceu de centralizar (subtrair a média)",
              det: "É " + $("x \\cdot w = " + prods(x, w) + " = " + n(e1)) + ": faltou subtrair a média antes. A PCA mede as posições a partir do centro dos dados." },
            { v: e2, why: "trocou as coordenadas de w",
              det: "É " + $(prods(c, [w[1], w[0]]) + " = " + n(e2)) + ": as coordenadas de " + $("w") + " trocaram de lugar. A 1ª coordenada de " + $("x - \\mu") + " multiplica a 1ª de " + $("w") + "." },
            { v: e3, why: "calculou a distância até a média",
              det: "É " + $("\\lVert x - \\mu \\rVert \\approx " + n(e3)) + ", a distância do ponto até a média. A coordenada na componente é a projeção: o produto escalar com " + $("w") + "." }],
      passos: ["Centralize o ponto, subtraindo a média: " + $("x - \\mu = " + csub(x, mu) + " = " + V(c)) + ".",
               "Projete na componente (produto escalar com " + $("w") + "): " + $("(x - \\mu)\\cdot w = " + prods(c, w) + " = " + n(s)) + "."],
      x: "Na PCA, as componentes são direções de comprimento 1 que partem do centro dos dados. A coordenada de um ponto numa componente é a projeção dele, já centralizado, nessa direção." };
  } };
  // Ferramentas compartilhadas com os outros arquivos de geradores (treino_contas_*.py)
  const milhar = x => String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  TR.H = { n, V, M, N1, P, nt, $, dot, sum, add, sub, mul, mv, mm, tr, had, r2, nrm, prods, cmul, csum, csub, soma, ord, li, signed, dimOf, lin, par, lamPair, pctF, milhar };
})();
"""
