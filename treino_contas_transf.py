# -*- coding: utf-8 -*-
"""
Geradores de conta do Treino: Matemática, Módulo 5 do site (Matemática dos Transformers & Geometria de Embeddings).

Mesmo formato de treino_contas.py (que define as ferramentas TR.H usadas aqui), com a explicação detalhada:
passos (o passo a passo com os números sorteados), x (a ideia) e det em cada errada (o erro explicado).
As respostas são refeitas com o NumPy em treino_checagem.py.
"""

TR_GEN_JS = r"""
// =================== TREINO: geradores de conta (Transformers e embeddings) ===================
(() => {
  const G = TR.GEN;
  const { n, V, M, P, nt, $, dot, sum, add, mul, mv, r2, nrm, prods, signed, milhar, csum } = TR.H;
  const V3 = x => V(x, 3);
  const sh = a => "<code>(" + a.join(", ") + ")</code>";
  const shStr = v => sh(String(v).split("x"));

  // ---------------- Alta dimensão ----------------
  G.quaseort = { t: "Quase-ortogonalidade em alta dimensão", f: (R, p) => {
    const d = R.pick([16, 64, 100, 256, 1024, 4096, 10000]), v = 1 / Math.sqrt(d), rd = Math.sqrt(d);
    return { q: "Dois vetores aleatórios em " + $("\\mathbb{R}^{" + d + "}") + " têm cosseno com média 0 e desvio padrão de cerca de " + $("1/\\sqrt{d}") + ". Quanto dá esse desvio?",
      v, casas: 4, fmt: x => $("\\approx " + n(x, 4)), d: { d },
      ops: [{ v: 1 / d, why: "dividiu por d, sem a raiz", det: "É " + $("1/" + d) + ": faltou a raiz. O desvio é " + $("1/\\sqrt{d}") + ", bem maior que " + $("1/d") + "." },
            { v: rd, why: "esqueceu de inverter", det: "É " + $("\\sqrt{" + d + "} = " + n(rd, 2)) + ": faltou inverter. Um cosseno nunca passa de 1." },
            { v: 0.5, why: "chutou um cosseno médio",
              det: "Um cosseno de 0,5 seria típico de vetores a 60°. Em dimensão alta, vetores aleatórios ficam bem mais perto de 90°: o desvio do cosseno é " + $("1/\\sqrt{" + d + "}") + "." }],
      passos: ["Raiz da dimensão: " + $("\\sqrt{" + d + "} = " + n(rd, 2)) + ".",
               "Inverta: " + $("1/" + n(rd, 2) + " \\approx " + n(v, 4)) + ".",
               "Leitura: o cosseno entre dois vetores aleatórios quase sempre fica entre " + $("-" + n(2 * v, 3)) + " e " + $(n(2 * v, 3)) + " (dois desvios), muito perto de zero: os vetores são quase perpendiculares."],
      x: "Em dimensão alta, quase todo par de vetores aleatórios é quase perpendicular: o cosseno se concentra perto de zero, com desvio " + $("1/\\sqrt{d}") + ". Por isso cabem muitas direções praticamente independentes num espaço de embeddings." };
  } };

  G.normsq = { t: "Comprimento típico de um vetor aleatório", f: (R, p) => {
    const d = R.pick([16, 64, 100, 256, 1024, 4096]), v = Math.sqrt(d);
    return { q: "Um vetor tem " + d + " coordenadas, cada uma com média 0 e variância 1. Qual é o comprimento (norma L2) típico dele?", v, d: { d },
      ops: [{ v: d, why: "esqueceu a raiz (isso é a norma ao quadrado)",
              det: "É a norma ao quadrado: a soma de " + d + " quadrados, cada um com média 1. O comprimento é a raiz disso, " + $("\\sqrt{" + d + "} = " + n(v)) + "." },
            { v: 1, why: "achou que ele já é unitário",
              det: "Comprimento 1 só depois de normalizar. Com " + d + " coordenadas de variância 1, o vetor fica bem mais comprido." },
            { v: d / 2, why: "dividiu por 2 em vez de tirar a raiz", det: "É " + $(d + "/2") + ": dividir por 2 não é tirar a raiz. O comprimento típico é " + $("\\sqrt{" + d + "}") + "." }],
      passos: ["A norma ao quadrado soma os quadrados das " + d + " coordenadas. Cada quadrado tem média 1 (a variância), então a soma fica perto de " + d + ".",
               "Tire a raiz: " + $("\\sqrt{" + d + "} = " + n(v)) + "."],
      x: "O comprimento de um vetor aleatório cresce com a raiz da dimensão: em 4096 dimensões, fica perto de 64. Por isso os embeddings costumam ser normalizados antes de serem comparados." };
  } };

  G.paramsffn = { t: "Pesos da camada feed-forward", f: (R, p) => {
    const dm = R.pick([256, 512, 768, 1024, 4096]), dff = 4 * dm, v = 2 * dm * dff;
    return { q: "Uma camada feed-forward de Transformer tem " + $("d_{model} = " + dm) + " e " + $("d_{ff} = 4\\,d_{model} = " + dff) +
             " (uma matriz sobe para " + dff + " e outra desce de volta). Quantos pesos ela tem, sem contar os vieses?", v, fmt: x => milhar(x) + " pesos", d: { dm },
      ops: [{ v: dm * dff, why: "contou uma matriz só",
              det: "É " + $(dm + " \\cdot " + dff) + ": uma matriz só. A camada tem duas, uma que sobe de " + dm + " para " + dff + " e outra que desce de volta." },
            { v: dm * dm, why: "usou d × d",
              det: "É " + $(dm + "^2") + ": usou " + $("d \\times d") + ". As matrizes da feed-forward são " + $(dm + " \\times " + dff) + " e " + $(dff + " \\times " + dm) + "." },
            { v: 2 * dm + 2 * dff, why: "somou as dimensões em vez de multiplicar",
              det: "Somou as dimensões. Uma matriz " + $("a \\times b") + " tem " + $("a \\cdot b") + " pesos: um para cada par (entrada, saída)." }],
      passos: ["A camada tem duas matrizes: " + $(dm + " \\times " + dff) + " (sobe) e " + $(dff + " \\times " + dm) + " (desce).",
               "Cada uma tem " + $(dm + " \\cdot " + dff + " = " + milhar(dm * dff)) + " pesos.",
               "Juntas: " + $("2 \\cdot " + milhar(dm * dff) + " = " + milhar(v)) + " pesos."],
      x: "Uma matriz a × b tem a·b pesos. A feed-forward de um Transformer sobe para 4 vezes a dimensão e desce de volta, então tem " + $("8\\,d^2") + " pesos: boa parte dos parâmetros de um LLM mora nessas camadas." };
  } };

  // ---------------- Normalização de embeddings ----------------
  G.normaliza = { t: "Normalizar um embedding", f: (R, p) => {
    const [base, L] = R.pick([[[3, 4], 5], [[6, 8], 10], [[5, 12], 13], [[1, 2, 2], 3], [[2, 3, 6], 7], [[8, 15], 17]]);
    const v = signed(R, R.shuffle(base)), u = v.map(x => x / L), s1 = sum(v.map(Math.abs)), mx = Math.max(...v.map(Math.abs));
    return { q: "Normalize " + $("v = " + V(v)) + " para comprimento 1, como se faz com embeddings.", v: u, casas: 3, fmt: x => $(V3(x)), d: { v },
      ops: [{ v: v.map(x => x / s1), why: "dividiu pela soma dos módulos (norma L1)",
              det: "Dividiu pela soma dos módulos, " + $(String(s1)) + " (a norma L1). Para comprimento 1 na norma usual, divida pela norma L2, " + $("\\lVert v \\rVert = " + L) + "." },
            { v: v.map(x => x / (L * L)), why: "dividiu por ‖v‖²",
              det: "Dividiu por " + $("\\lVert v \\rVert^2 = " + L * L) + ". O vetor fica com comprimento " + $("1/" + L) + ", e não 1: divida pela norma uma vez só." },
            { v: v.map(x => x / mx), why: "dividiu pelo maior valor",
              det: "Dividiu pelo maior módulo, " + $(String(mx)) + ". Isso deixa a maior coordenada em ±1, mas o comprimento não fica 1." }],
      passos: ["Comprimento: " + $("\\lVert v \\rVert = \\sqrt{" + v.map(x => P(x) + "^2").join(" + ") + "} = \\sqrt{" + L * L + "} = " + L) + ".",
               "Divida cada coordenada por " + L + ": " + $("\\dfrac{v}{" + L + "} = " + V3(u)) + ".",
               "Confira, somando os quadrados: " + $("\\dfrac{" + v.map(x => x * x).join(" + ") + "}{" + L * L + "} = 1") + "."],
      x: "Normalizar um vetor é dividi-lo pelo próprio comprimento: a direção fica, e o comprimento vira 1. Com embeddings normalizados, o produto escalar vira o cosseno." };
  } };

  G.dist2cos = { t: "Distância e cosseno na esfera unitária", f: (R, p) => {
    const c = R.pick([0.9, 0.8, 0.6, 0.5, 0.2, 0, -0.5]), D = 2 - 2 * c, tipo = R.pick(["d", "c"]);
    const ideia = "Para vetores de comprimento 1, distância e cosseno são duas faces da mesma conta: " + $("\\lVert u - v \\rVert^2 = 2 - 2\\cos\\theta") +
                  ". Por isso, com embeddings normalizados, os dois ordenam os vizinhos do mesmo jeito.";
    if (tipo === "d") return { q: "Dois embeddings normalizados (comprimento 1) têm cosseno " + $(n(c)) + ". Quanto vale " + $("\\lVert u - v \\rVert^2") + "?", v: D, d: { c, tipo },
      ops: [{ v: 1 - c, why: "esqueceu o fator 2", det: "É " + $("1 - " + P(c)) + ": faltou o fator 2. A fórmula é " + $("2 - 2\\cos\\theta") + "." },
            { v: 2 + 2 * c, why: "trocou o sinal",
              det: "É " + $("2 + 2\\cdot " + P(c)) + ": o sinal saiu trocado. Vetores parecidos (cosseno alto) ficam perto, então a distância cai quando o cosseno sobe: " + $("2 - 2\\cos\\theta") + "." },
            { v: Math.sqrt(D), why: "deu a distância, sem elevar ao quadrado",
              det: "É a distância, " + $("\\sqrt{" + n(D) + "} \\approx " + n(Math.sqrt(D))) + ". A pergunta pede a distância ao quadrado, sem a raiz." }],
      passos: ["Expanda: " + $("\\lVert u - v \\rVert^2 = \\lVert u \\rVert^2 + \\lVert v \\rVert^2 - 2\\,u \\cdot v") + ".",
               "Com comprimento 1, " + $("\\lVert u \\rVert^2 = \\lVert v \\rVert^2 = 1") + " e " + $("u \\cdot v = \\cos\\theta") + ": fica " + $("2 - 2\\cos\\theta") + ".",
               "Substitua: " + $("2 - 2\\cdot " + P(c) + " = " + n(D)) + "."],
      x: ideia };
    return { q: "Dois embeddings normalizados estão a uma distância ao quadrado " + $("\\lVert u - v \\rVert^2 = " + n(D)) + ". Quanto vale o cosseno entre eles?", v: c, d: { c, tipo },
      ops: [{ v: r2(1 - D), why: "esqueceu de dividir por 2",
              det: "É " + $("1 - " + n(D)) + ": faltou dividir a distância por 2. De " + $("D = 2 - 2\\cos\\theta") + ", sai " + $("\\cos\\theta = 1 - D/2") + "." },
            { v: r2(D / 2), why: "esqueceu de subtrair de 1",
              det: "É " + $(n(D) + "/2") + ": falta subtrair de 1. De " + $("D = 2 - 2\\cos\\theta") + ", sai " + $("\\cos\\theta = 1 - D/2") + "." },
            { v: r2(2 - D), why: "parou antes de dividir por 2",
              det: "É " + $("2 - " + n(D)) + ", que vale " + $("2\\cos\\theta") + ": falta dividir por 2." }],
      passos: ["Com vetores de comprimento 1: " + $("\\lVert u - v \\rVert^2 = 2 - 2\\cos\\theta") + ".",
               "Isole o cosseno: " + $("\\cos\\theta = 1 - \\dfrac{\\lVert u - v \\rVert^2}{2}") + ".",
               "Substitua: " + $("1 - \\dfrac{" + n(D) + "}{2} = " + n(c)) + "."],
      x: ideia };
  } };

  G.rmsnorm = { t: "RMSNorm", f: (R, p) => {
    const [b, rms] = R.pick([[[1, 1, 3, 5], 3], [[1, 5, 5, 7], 5], [[1, 1, 7, 7], 5], [[2, 2, 2, 2], 2], [[1, 7], 5], [[7, 17], 13], [[3, 3, 3, 3], 3]]);
    const x = signed(R, R.shuffle(b)), k = x.length, v = x.map(t => t / rms), mu = sum(x) / k, sd = Math.sqrt(sum(x.map(t => (t - mu) * (t - mu))) / k);
    const ma = sum(x.map(Math.abs)) / k, sq = sum(x.map(q => q * q)), L2 = Math.sqrt(sq), mxa = Math.max(...x.map(Math.abs));
    return { q: "Aplique a RMSNorm (sem o ganho aprendido) em " + $("x = " + V(x)) + ": divida cada coordenada pela raiz da média dos quadrados.", v, casas: 3, fmt: t => $(V3(t)), d: { x },
      ops: [{ v: x.map(t => t / (sum(x.map(Math.abs)) / k)), why: "dividiu pela média dos módulos",
              det: "Dividiu pela média dos módulos, " + $(n(ma)) + ". A RMSNorm usa a raiz da média dos quadrados, " + $(n(rms)) + ", que pesa mais os valores grandes." },
            { v: x.map(t => t / Math.sqrt(sum(x.map(q => q * q)))), why: "dividiu pela norma L2 (faltou a média)",
              det: "Dividiu pela norma L2, " + $("\\sqrt{" + sq + "} \\approx " + n(L2)) + ": faltou a média, ou seja, dividir a soma dos quadrados por " + k + " antes da raiz." },
            { v: sd ? x.map(t => (t - mu) / sd) : x.map(() => 0), why: "subtraiu a média: isso é a LayerNorm",
              det: "Subtraiu a média e dividiu pelo desvio padrão: isso é a LayerNorm. A RMSNorm só divide pelo RMS, sem centralizar." },
            { v: x.map(t => t / (rms * rms)), why: "esqueceu a raiz",
              det: "Dividiu pela média dos quadrados, " + $(n(rms * rms)) + ", sem tirar a raiz. O RMS é " + $("\\sqrt{" + n(rms * rms) + "} = " + n(rms)) + "." },
            { v: x.map(t => t / mxa), why: "dividiu pelo maior valor",
              det: "Dividiu pelo maior módulo, " + $(String(mxa)) + ". A RMSNorm divide pela raiz da média dos quadrados, " + $(n(rms)) + "." }],
      passos: ["Média dos quadrados: " + $("\\dfrac{" + x.map(t => P(t) + "^2").join(" + ") + "}{" + k + "} = \\dfrac{" + sq + "}{" + k + "} = " + n(rms * rms)) + ".",
               "Raiz: " + $("\\text{RMS} = \\sqrt{" + n(rms * rms) + "} = " + n(rms)) + ".",
               "Divida cada coordenada por " + $(n(rms)) + ": " + $(V3(v)) + "."],
      x: "A RMSNorm reescala o vetor para que a raiz da média dos quadrados fique 1, sem subtrair a média. É mais barata que a LayerNorm e funciona tão bem quanto: é a normalização usada no Llama." };
  } };

  // ---------------- Query, Key, Value ----------------
  G.qkvshape = { t: "Shapes de Q, de QKᵀ e da saída da atenção", f: (R, p) => {
    const nt0 = R.pick([5, 10, 128, 512]), dm = R.pick([64, 512, 768]), dk = R.pick([16, 32, 48]), what = R.pick(["Q", "S", "O"]);
    const ans = what === "S" ? [nt0, nt0] : [nt0, dk];
    const pool = [...new Set([[nt0, dk], [nt0, nt0], [dm, dk], [dk, dk], [nt0, dm], [dk, nt0], [dm, dm]].map(a => a.join("x")))].filter(t => t !== ans.join("x"));
    const qual = { Q: "de " + $("Q = X W_Q"), S: "das pontuações " + $("Q K^\\top"), O: "da saída " + $("\\text{softmax}(QK^\\top/\\sqrt{d_k})\\,V") }[what];
    const vezes = (a, b, c) => sh(a) + " vezes " + sh(b) + " dá " + sh(c);
    const regra = { Q: "A query é " + $("X W_Q") + ": " + vezes([nt0, dm], [dm, dk], [nt0, dk]) + ".",
                    S: "As pontuações são " + $("QK^\\top") + ": " + vezes([nt0, dk], [dk, nt0], [nt0, nt0]) + ".",
                    O: "A saída são os pesos vezes V: " + vezes([nt0, nt0], [nt0, dk], [nt0, dk]) + "." }[what];
    const SIG = [[[nt0, dk], "é o shape de Q, K e V", sh([nt0, dk]) + " é o shape de Q, K e V: um vetor de " + dk + " números por token."],
                 [[nt0, nt0], "é o shape das pontuações QKᵀ", sh([nt0, nt0]) + " é o shape de " + $("QK^\\top") + ": uma pontuação para cada par de tokens."],
                 [[dm, dk], "é o shape da matriz de pesos", sh([dm, dk]) + " é o shape de " + $("W_Q") + ", a matriz de pesos, que não depende do tamanho da frase."],
                 [[nt0, dm], "é o shape de X, a entrada", sh([nt0, dm]) + " é o shape de X, os embeddings de entrada. A projeção troca a dimensão " + dm + " por " + dk + "."],
                 [[dk, nt0], "é o shape de Kᵀ", sh([dk, nt0]) + " é o shape de " + $("K^\\top") + ", a key transposta."],
                 [[dk, dk], "nenhuma matriz da conta tem esse shape", "Nenhuma matriz da conta tem shape " + sh([dk, dk]) + "."],
                 [[dm, dm], "nenhuma matriz da conta tem esse shape", "Nenhuma matriz da conta tem shape " + sh([dm, dm]) + ": os pesos são " + sh([dm, dk]) + "."]];
    const info = t => SIG.find(s => s[0].join("x") === t);
    return { q: "Uma frase tem " + nt0 + " tokens: " + $("X") + " tem shape " + sh([nt0, dm]) + " e " + $("W_Q, W_K, W_V") + " têm shape " + sh([dm, dk]) + ". Qual é o shape " + qual + "?",
      v: ans.join("x"), fmt: shStr, d: { n: nt0, dm, dk, what },
      ops: R.shuffle(pool).slice(0, 3).map(t => ({ v: t, why: info(t)[1], det: info(t)[2] + " " + regra })),
      passos: ["Regra da multiplicação de matrizes: " + vezes(["a", "b"], ["b", "c"], ["a", "c"]) + ". As dimensões de dentro precisam ser iguais, e somem.",
               "Projeções: " + $("Q = X W_Q") + ", e " + vezes([nt0, dm], [dm, dk], [nt0, dk]) + ". K e V ficam com o mesmo shape."]
              .concat(what !== "Q" ? ["Pontuações: " + $("QK^\\top") + ", e " + vezes([nt0, dk], [dk, nt0], [nt0, nt0]) + "."] : [])
              .concat(what === "O" ? ["Saída: os pesos vezes V, e " + vezes([nt0, nt0], [nt0, dk], [nt0, dk]) + "."] : []),
      x: "Para acompanhar shapes, use a regra (a, b) · (b, c) = (a, c). Na atenção, Q, K e V têm um vetor por token, e " + $("QK^\\top") + " tem uma pontuação por par de tokens: por isso o custo da atenção cresce com o quadrado do tamanho da frase." };
  } };

  G.qproj = { t: "Projetar um embedding na query", f: (R, p) => {
    const x = R.vec(2, -2, 3), W = [R.vec(2, -2, 3), R.vec(2, -2, 3)], q = [x[0] * W[0][0] + x[1] * W[1][0], x[0] * W[0][1] + x[1] * W[1][1]];
    const c1 = [W[0][0], W[1][0]], c2 = [W[0][1], W[1][1]];
    return { q: "Um token tem embedding " + $("x = " + V(x)) + " (vetor-linha). Calcule a query " + $("q = x\\,W_Q") + " com " + $("W_Q = " + M(W)) + ".", v: q, d: { x, W },
      ops: [{ v: mv(W, x), why: "usou as linhas de W (fez W x)",
              det: "Usou as linhas de W, como em " + $("W x") + ". Com x como vetor-linha, " + $("x W") + " combina x com as <b>colunas</b> de W." },
            { v: [x[0] * W[0][0], x[1] * W[1][1]], why: "usou só a diagonal",
              det: "Usou só a diagonal: " + $(P(x[0]) + "\\cdot " + P(W[0][0])) + " e " + $(P(x[1]) + "\\cdot " + P(W[1][1])) + ". Cada coordenada de q soma dois produtos: x com uma coluna inteira de W." },
            { v: [x[0] + W[0][0] + W[1][0], x[1] + W[0][1] + W[1][1]], why: "somou em vez de multiplicar",
              det: "Somou os números em vez de multiplicar. Cada coordenada de q é um produto escalar: x com uma coluna de W." },
            { v: [x[0] * W[0][0], x[0] * W[0][1]], why: "esqueceu a parte de x₂",
              det: "Faltou a contribuição de " + $("x_2 = " + n(x[1])) + ": cada coordenada de q soma os dois produtos, " + $("x_1 W_{1j} + x_2 W_{2j}") + "." },
            { v: [q[1], q[0]], why: "trocou as coordenadas",
              det: "As coordenadas estão trocadas: a 1ª coordenada de q usa a 1ª coluna de W, e a 2ª usa a 2ª." }],
      passos: ["Separe as colunas de W: " + $(V(c1)) + " e " + $(V(c2)) + ".",
               "1ª coordenada, x com a 1ª coluna: " + $("q_1 = " + prods(x, c1) + " = " + n(q[0])) + ".",
               "2ª coordenada, x com a 2ª coluna: " + $("q_2 = " + prods(x, c2) + " = " + n(q[1])) + "."],
      x: "Projetar um embedding é multiplicá-lo por uma matriz de pesos. Com x como vetor-linha, cada coordenada da query é o produto escalar de x com uma coluna de " + $("W_Q") + "; a mesma conta, com " + $("W_K") + " e " + $("W_V") + ", dá a key e o value." };
  } };

  G.paramsqkv = { t: "Pesos de W_Q, W_K e W_V", f: (R, p) => {
    const dm = R.pick([512, 768, 1024]), v = 3 * dm * dm;
    return { q: "Num bloco de atenção com " + $("d_{model} = " + dm) + ", quantos pesos têm " + $("W_Q") + ", " + $("W_K") + " e " + $("W_V") + " juntas (cada uma " + $(dm + " \\times " + dm) + ", sem vieses)?",
      v, fmt: x => milhar(x) + " pesos", d: { dm },
      ops: [{ v: dm * dm, why: "contou uma matriz só",
              det: "É uma matriz só, " + $(dm + "^2 = " + milhar(dm * dm)) + ". São três: " + $("W_Q") + ", " + $("W_K") + " e " + $("W_V") + "." },
            { v: 3 * dm * (dm / 8), why: "contou só uma cabeça (d_k = d/8)",
              det: "Contou só a fatia de uma cabeça (" + $("d_k = " + dm + "/8") + "). As matrizes completas, com todas as cabeças, são " + $(dm + " \\times " + dm) + "." },
            { v: 4 * dm * dm, why: "incluiu a W_O",
              det: "Incluiu a " + $("W_O") + ", a projeção de saída. A pergunta é só sobre " + $("W_Q") + ", " + $("W_K") + " e " + $("W_V") + "." }],
      passos: ["Cada matriz é " + $(dm + " \\times " + dm) + ": " + $(dm + "^2 = " + milhar(dm * dm)) + " pesos.",
               "São três matrizes: " + $("3 \\cdot " + milhar(dm * dm) + " = " + milhar(v)) + " pesos."],
      x: "As matrizes de projeção têm tamanho " + $("d_{model} \\times d_{model}") + ", qualquer que seja o tamanho da frase: o mesmo conjunto de pesos processa qualquer quantidade de tokens." };
  } };

  // ---------------- Scaled dot-product attention ----------------
  G.attscore = { t: "Pontuação de atenção com escala", f: (R, p) => {
    const tipo = R.pick(["vet", "num"]);
    const ideia = "Na atenção, a pontuação entre uma query e uma key é o produto escalar dividido por " + $("\\sqrt{d_k}") + ". Essa escala impede que as pontuações cresçam com a dimensão e saturem a softmax.";
    if (tipo === "vet") {
      const q = R.vec(4, -2, 3), k = R.vec(4, -2, 3), s = dot(q, k), v = s / 2;
      return { q: "Com " + $("d_k = 4") + ", calcule " + $("\\dfrac{q \\cdot k}{\\sqrt{d_k}}") + " para " + $("q = " + V(q)) + " e " + $("k = " + V(k)) + ".", v, d: { s, dk: 4 },
        ops: [{ v: s, why: "esqueceu de dividir por √d_k", det: "É só " + $("q \\cdot k = " + n(s)) + ": faltou dividir por " + $("\\sqrt{d_k} = 2") + "." },
              { v: s / 4, why: "dividiu por d_k, sem a raiz", det: "Dividiu por " + $("d_k = 4") + ". A escala é a raiz: " + $("\\sqrt{4} = 2") + "." },
              { v: s * 2, why: "multiplicou em vez de dividir", det: "Multiplicou por " + $("\\sqrt{d_k} = 2") + ". A escala divide, para segurar o tamanho das pontuações." }],
        passos: ["Produto escalar: " + $("q \\cdot k = " + prods(q, k) + " = " + n(s)) + ".",
                 "Raiz de " + $("d_k") + ": " + $("\\sqrt{4} = 2") + ".",
                 "Divida: " + $(n(s) + "/2 = " + n(v)) + "."],
        x: ideia };
    }
    const dk = R.pick([16, 64, 100, 256]), rt = Math.sqrt(dk), s = rt * R.pick([1, 1.5, 2, 3, -1, -2]), v = s / rt;
    return { q: "O produto escalar " + $("q \\cdot k") + " deu " + $(n(s)) + " e " + $("d_k = " + dk) + ". Quanto vale a pontuação " + $("\\dfrac{q \\cdot k}{\\sqrt{d_k}}") + "?", v, d: { s, dk },
      ops: [{ v: s, why: "esqueceu de dividir por √d_k", det: "É o produto escalar sem a escala: faltou dividir por " + $("\\sqrt{" + dk + "} = " + n(rt)) + "." },
            { v: s / dk, why: "dividiu por d_k, sem a raiz", det: "Dividiu por " + $("d_k = " + dk) + ". A escala é a raiz: " + $("\\sqrt{" + dk + "} = " + n(rt)) + "." },
            { v: s * rt, why: "multiplicou em vez de dividir", det: "Multiplicou por " + $("\\sqrt{" + dk + "} = " + n(rt)) + ". A escala divide, para segurar o tamanho das pontuações." }],
      passos: ["Raiz de " + $("d_k") + ": " + $("\\sqrt{" + dk + "} = " + n(rt)) + ".",
               "Divida o produto escalar: " + $(n(s) + "/" + n(rt) + " = " + n(v)) + "."],
      x: ideia };
  } };

  G.attpesos = { t: "Pesos de atenção (softmax das pontuações)", f: (R, p) => {
    let s; do { s = [R.int(0, 3), R.int(0, 3)]; } while (s[0] === s[1]);
    const e = s.map(Math.exp), v = e[0] / (e[0] + e[1]);
    return { q: "Um token tem pontuações " + $(n(s[0])) + " e " + $(n(s[1])) + " para duas keys. Depois da softmax, quanto peso vai para a primeira?", v, d: { s },
      ops: [{ v: s[0] / (s[0] + s[1]), why: "dividiu as pontuações sem exponenciar",
              det: "É " + $("\\dfrac{" + s[0] + "}{" + s[0] + " + " + s[1] + "}") + ": as pontuações foram divididas sem exponenciar. A softmax aplica " + $("e^{s}") + " antes de normalizar." },
            { v: 0.5, why: "achou que fica meio a meio",
              det: "Meio a meio só se as duas pontuações fossem iguais. Aqui a primeira é " + (s[0] > s[1] ? "maior, então leva mais da metade." : "menor, então leva menos da metade.") },
            { v: r2(e[0]), why: "não dividiu pela soma",
              det: "É " + $("e^{" + s[0] + "} \\approx " + n(e[0])) + ": faltou dividir pela soma, " + $(n(e[0] + e[1])) + ". Os pesos de atenção somam 1." }],
      passos: ["Exponencie as pontuações: " + $("e^{" + s[0] + "} \\approx " + n(e[0])) + " e " + $("e^{" + s[1] + "} \\approx " + n(e[1])) + ".",
               "Divida a primeira pela soma: " + $("\\dfrac{" + n(e[0]) + "}{" + n(e[0]) + " + " + n(e[1]) + "} \\approx " + n(v)) + "."],
      x: "Os pesos de atenção são a softmax das pontuações: positivos e somando 1. Uma diferença de 1 na pontuação multiplica o peso por " + $("e \\approx 2{,}72") + ", então pequenas vantagens viram atenção concentrada." };
  } };

  G.attout = { t: "Saída da atenção (média ponderada dos values)", f: (R, p) => {
    const w = R.pick([[0.75, 0.25], [0.5, 0.5], [0.9, 0.1], [0.2, 0.8], [0.6, 0.4]]), v1 = R.vec(2, -4, 8), v2 = R.vec(2, -4, 8);
    const out = add(mul(w[0], v1), mul(w[1], v2)), a1 = mul(w[0], v1), a2 = mul(w[1], v2);
    return { q: "Os pesos de atenção são " + $(n(w[0]) + " \\text{ e } " + n(w[1])) + ", e os values são " + $("v_1 = " + V(v1)) + " e " + $("v_2 = " + V(v2)) + ". Qual é a saída?",
      v: out, d: { w, v1, v2 },
      ops: [{ v: mul(0.5, add(v1, v2)), why: "fez a média simples, ignorando os pesos",
              det: "É a média simples, " + $("\\tfrac{1}{2}(v_1 + v_2)") + ": os pesos ficaram de fora. A saída pondera cada value pelo seu peso de atenção." },
            { v: add(mul(w[1], v1), mul(w[0], v2)), why: "trocou os pesos",
              det: "Os pesos trocaram de value: o " + $(n(w[0])) + " é o peso de " + $("v_1") + ", e o " + $(n(w[1])) + ", o de " + $("v_2") + "." },
            { v: add(v1, v2), why: "somou sem ponderar", det: "Somou os values sem ponderar. Os pesos de atenção somam 1 e dizem quanto de cada value entra." },
            { v: a1, why: "usou só o primeiro value", det: "Ficou só com " + $(n(w[0]) + "\\cdot v_1") + ": faltou somar " + $(n(w[1]) + "\\cdot v_2") + "." },
            { v: add(a1, v2), why: "esqueceu o peso do segundo value", det: "O " + $("v_2") + " entrou inteiro, sem o peso " + $(n(w[1])) + "." }],
      passos: ["Pondere cada value pelo seu peso: " + $(n(w[0]) + "\\cdot " + V(v1) + " = " + V(a1)) + " e " + $(n(w[1]) + "\\cdot " + V(v2) + " = " + V(a2)) + ".",
               "Some, coordenada com coordenada: " + $(csum(a1, a2) + " = " + V(out)) + "."],
      x: "A saída da atenção, para cada token, é uma média ponderada dos values, com os pesos de atenção. É assim que a informação dos tokens relevantes chega à representação do token atual." };
  } };

  G.varscale = { t: "Por que dividir por √d_k", f: (R, p) => {
    const dk = R.pick([16, 64, 128, 256]), v = Math.sqrt(dk);
    return { q: "Com componentes de média 0 e variância 1, o produto escalar " + $("q \\cdot k") + " (com " + $("d_k = " + dk) + ") tem variância " + $(String(dk)) + ". Para voltar à variância 1, divide-se por…",
      v, d: { dk },
      ops: [{ v: dk, why: "dividiu pela variância, não pelo desvio padrão",
              det: "Dividir por " + dk + " divide a variância por " + $(dk + "^2") + ", e ela fica " + $("1/" + dk) + ", pequena demais. Para corrigir a variância, divide-se pelo desvio padrão, " + $("\\sqrt{" + dk + "}") + "." },
            { v: dk / 2, why: "dividiu por 2 em vez de tirar a raiz",
              det: "É " + $(dk + "/2") + ": dividir por 2 não é tirar a raiz. O desvio padrão de uma variância " + dk + " é " + $("\\sqrt{" + dk + "}") + "." },
            { v: r2(Math.log(dk)), why: "usou o log",
              det: "É " + $("\\ln " + dk) + ". Nenhum log aparece aqui: o que leva a variância de volta a 1 é dividir pelo desvio padrão, " + $("\\sqrt{" + dk + "}") + "." }],
      passos: ["Dividir uma variável por c divide a variância por " + $("c^2") + ".",
               "Para levar a variância de " + dk + " a 1, é preciso " + $("c^2 = " + dk) + ".",
               "Então " + $("c = \\sqrt{" + dk + "} = " + n(v)) + "."],
      x: "O produto escalar de vetores aleatórios tem variância igual à dimensão. Dividir por " + $("\\sqrt{d_k}") + " traz as pontuações de volta à escala 1; sem isso, a softmax satura, quase todo o peso vai para um token só e o gradiente some." };
  } };

  // ---------------- Multi-head ----------------
  G.dk = { t: "Dimensão de cada cabeça", f: (R, p) => {
    const [dm, h] = R.pick([[512, 8], [768, 12], [1024, 16], [4096, 32], [2048, 16]]), v = dm / h;
    return { q: "Com " + $("d_{model} = " + dm) + " e " + h + " cabeças de atenção, qual é a dimensão " + $("d_k") + " de cada cabeça?", v, d: { dm, h },
      ops: [{ v: dm * h, why: "multiplicou", det: "Multiplicou: " + $(dm + "\\cdot " + h) + ". As cabeças dividem o " + $("d_{model}") + " entre si: " + $(dm + "/" + h) + "." },
            { v: h, why: "deu o número de cabeças", det: "O " + h + " é o número de cabeças. A pergunta pede quantas dimensões cada uma recebe." },
            { v: dm, why: "achou que cada cabeça usa a dimensão inteira",
              det: "Cada cabeça não usa a dimensão inteira: o " + $("d_{model} = " + dm) + " é fatiado entre as " + h + " cabeças." }],
      passos: ["As cabeças dividem o " + $("d_{model}") + " em fatias iguais.",
               "Divida: " + $("d_k = " + dm + "/" + h + " = " + v) + "."],
      x: "Na multi-head attention, cada cabeça recebe uma fatia do " + $("d_{model}") + ": " + $("d_k = d_{model}/h") + ". Assim o custo total é o mesmo de uma cabeça só com a dimensão inteira, mas o modelo ganha várias atenções independentes." };
  } };

  G.mhashape = { t: "Shapes dentro da multi-head attention", f: (R, p) => {
    const [dm, h] = R.pick([[512, 8], [768, 12], [256, 4]]), nt0 = R.pick([10, 20, 128]), dk = dm / h, what = R.pick(["cabeca", "concat", "atencao"]);
    const ans = what === "cabeca" ? [nt0, dk] : what === "concat" ? [nt0, dm] : [nt0, nt0];
    const pool = [...new Set([[nt0, dk], [nt0, dm], [nt0, nt0], [h, dk], [nt0, h], [dk, dk]].map(a => a.join("x")))].filter(t => t !== ans.join("x"));
    const qual = { cabeca: "da query de <b>uma</b> cabeça", concat: "da concatenação das " + h + " cabeças", atencao: "da matriz de pesos de atenção de uma cabeça" }[what];
    const regra = { cabeca: "A query de uma cabeça tem " + $("d_k = " + dm + "/" + h + " = " + dk) + " números por token: " + sh([nt0, dk]) + ".",
                    concat: "Juntando as " + h + " cabeças lado a lado: " + $(h + "\\cdot " + dk + " = " + dm) + " colunas, " + sh([nt0, dm]) + ".",
                    atencao: "Os pesos de atenção de uma cabeça têm um valor para cada par (query, key): " + sh([nt0, nt0]) + "." }[what];
    const SIG = [[[nt0, dk], "é o shape de uma cabeça", sh([nt0, dk]) + " é o shape da query (ou da saída) de uma cabeça: " + dk + " números por token."],
                 [[nt0, dm], "é o shape da entrada e da concatenação", sh([nt0, dm]) + " é o shape da entrada e da concatenação das cabeças: " + dm + " números por token."],
                 [[nt0, nt0], "é o shape dos pesos de atenção", sh([nt0, nt0]) + " é o shape dos pesos de atenção de uma cabeça: um peso para cada par de tokens."],
                 [[h, dk], "misturou cabeças com tokens", "Nenhum tensor da conta tem shape " + sh([h, dk]) + ": as " + h + " cabeças não viram linhas; cada uma processa os " + nt0 + " tokens."],
                 [[nt0, h], "contou um número por cabeça", "Isso daria um número por cabeça para cada token, mas cada cabeça produz um vetor de " + dk + " números por token."],
                 [[dk, dk], "nenhum tensor tem esse shape", "Nenhum tensor da conta tem shape " + sh([dk, dk]) + ": a frase tem " + nt0 + " tokens, e cada um ganha um vetor por cabeça."]];
    const info = t => SIG.find(s => s[0].join("x") === t);
    return { q: "Uma frase de " + nt0 + " tokens passa por uma multi-head attention com " + $("d_{model} = " + dm) + " e " + h + " cabeças. Qual é o shape " + qual + "?",
      v: ans.join("x"), fmt: shStr, d: { n: nt0, dm, h, what },
      ops: R.shuffle(pool).slice(0, 3).map(t => ({ v: t, why: info(t)[1], det: info(t)[2] + " " + regra })),
      passos: ["Dimensão de cada cabeça: " + $("d_k = " + dm + "/" + h + " = " + dk) + ".",
               what === "cabeca" ? "Cada cabeça projeta os " + nt0 + " tokens em vetores de " + dk + " números: a query de uma cabeça tem shape " + sh([nt0, dk]) + "."
               : what === "concat" ? "Cada cabeça devolve " + sh([nt0, dk]) + ". Lado a lado, as " + h + " saídas somam " + $(h + "\\cdot " + dk + " = " + dm) + " colunas: " + sh([nt0, dm]) + "."
               : "Cada cabeça compara cada query com cada key, um peso por par de tokens: " + sh([nt0, nt0]) + "."],
      x: "Na multi-head attention, o " + $("d_{model}") + " é fatiado entre as cabeças: cada uma trabalha com " + $("d_k = d_{model}/h") + ", tem a própria matriz de atenção (tokens × tokens) e, no fim, as saídas são concatenadas de volta para " + $("d_{model}") + "." };
  } };

  G.mhaparams = { t: "Pesos de um bloco de atenção completo", f: (R, p) => {
    const dm = R.pick([512, 768, 1024]), h = R.pick([8, 12, 16]), v = 4 * dm * dm;
    return { q: "Num bloco de multi-head attention com " + $("d_{model} = " + dm) + " e " + h + " cabeças, quantos pesos têm " + $("W_Q, W_K, W_V") + " e " + $("W_O") + " juntas (sem vieses)?",
      v, fmt: x => milhar(x) + " pesos", d: { dm, h },
      ops: [{ v: 3 * dm * dm, why: "esqueceu a W_O", det: "Faltou a " + $("W_O") + ": o bloco tem quatro matrizes, " + $("W_Q, W_K, W_V") + " e " + $("W_O") + "." },
            { v: 4 * dm * (dm / h), why: "contou uma cabeça só",
              det: "Contou só a fatia de uma cabeça (" + $(dm + "/" + h + " = " + n(dm / h)) + " colunas). As matrizes completas, com todas as cabeças, são " + $(dm + " \\times " + dm) + "." },
            { v: 4 * dm * dm * h, why: "multiplicou pelo número de cabeças",
              det: "Multiplicou pelo número de cabeças, mas elas não têm matrizes inteiras próprias: dividem o " + $("d_{model}") + " entre si." }],
      passos: ["Cada uma das quatro matrizes é " + $(dm + " \\times " + dm) + ": " + $(dm + "^2 = " + milhar(dm * dm)) + " pesos.",
               "Quatro matrizes: " + $("4 \\cdot " + milhar(dm * dm) + " = " + milhar(v)) + " pesos. O número de cabeças (" + h + ") não muda o total."],
      x: "Dividir a atenção em cabeças não muda o número de pesos: cada cabeça usa uma fatia de " + $("d_{model}/h") + " colunas das mesmas matrizes. O bloco tem " + $("4\\,d^2") + " pesos, sem contar os vieses." };
  } };

  // ---------------- Posição ----------------
  const ROT = { 90: v => [-v[1], v[0]], 180: v => [-v[0], -v[1]], 270: v => [v[1], -v[0]] };
  const ROTF = { 90: "(-y,\\ x)", 180: "(-x,\\ -y)", 270: "(y,\\ -x)" };
  G.rope = { t: "Rotação do RoPE", f: (R, p) => {
    const x = [R.nz(-4, 4), R.nz(-4, 4)], ang = R.pick([90, 180, 270]), out = ROT[ang](x), volta = ROT[360 - ang] ? ROT[360 - ang](x) : x;
    const regra = "A rotação de " + ang + "° no sentido anti-horário leva " + $("(x, y)") + " em " + $(ROTF[ang]) + ".";
    return { q: "No RoPE, cada par de coordenadas gira um ângulo que depende da posição do token. Girando " + $(V(x)) + " em " + $(ang + "^\\circ") + " no sentido anti-horário, o que sai?",
      v: out, d: { x, ang },
      ops: [{ v: volta, why: "girou no sentido horário", det: "Girou " + ang + "° no sentido horário, o que equivale a " + (360 - ang) + "° no anti-horário. " + regra },
            { v: x.slice(), why: "não girou", det: "O vetor ficou igual: faltou girar. " + regra },
            { v: [x[1], x[0]], why: "só trocou as coordenadas, sem os sinais", det: "Só trocou as coordenadas de lugar, o que espelha o vetor na diagonal. " + regra },
            { v: [-x[0], x[1]], why: "espelhou em vez de girar", det: "Trocou o sinal de uma coordenada só: isso espelha o vetor num eixo, e não gira. " + regra },
            { v: [x[0], -x[1]], why: "espelhou em vez de girar", det: "Trocou o sinal de uma coordenada só: isso espelha o vetor num eixo, e não gira. " + regra }],
      passos: [regra,
               "Aplique em " + $(V(x)) + ": " + $(V(x) + " \\to " + V(out)) + ".",
               "Confira: o comprimento continua o mesmo, " + $("\\sqrt{" + P(x[0]) + "^2 + " + P(x[1]) + "^2}") + ". Só a direção mudou."],
      x: "O RoPE codifica a posição girando cada par de coordenadas da query e da key por um ângulo proporcional à posição do token. Girar não muda o comprimento, só a direção, e o produto escalar passa a depender da distância entre os tokens." };
  } };

  G.roperel = { t: "RoPE e a distância entre posições", f: (R, p) => {
    const m = R.int(3, 12), k = R.int(0, m - 1);
    const dif = "a diferença, " + $("(" + m + " - " + k + ")\\theta = " + (m - k) + "\\theta");
    return { q: "No RoPE, a query na posição " + m + " gira " + $(m + "\\theta") + " e a key na posição " + k + " gira " + $(k + "\\theta") + ". O produto escalar entre elas depende de qual ângulo?",
      v: m - k, fmt: x => $(x + "\\theta"), d: { m, k },
      ops: [{ v: m + k, why: "somou as posições", det: "Somou as posições. No produto escalar, as rotações se compensam: a key gira para o mesmo lado, e sobra só " + dif + "." },
            { v: m * k, why: "multiplicou as posições", det: "Multiplicou as posições. Os ângulos se combinam por subtração, porque a rotação da key desfaz parte da rotação da query: sobra " + dif + "." },
            { v: m, why: "usou só a posição da query", det: "Usou só a posição da query. A key também gira, e o que sobra é " + dif + "." },
            { v: m - k - 1, why: "contou só os tokens entre eles",
              det: "Contou os tokens que ficam entre as duas posições. O ângulo usa a distância entre as posições, " + dif + "." },
            { v: m - k + 1, why: "contou as duas pontas", det: "Contou as duas posições junto com as do meio. O ângulo usa a distância entre as posições, " + dif + "." }],
      passos: ["A query gira " + $(m + "\\theta") + " e a key gira " + $(k + "\\theta") + ".",
               "No produto escalar, girar as duas é o mesmo que girar só a query pela diferença dos ângulos: " + $(m + "\\theta - " + k + "\\theta") + ".",
               "Diferença: " + $("(" + m + " - " + k + ")\\theta = " + (m - k) + "\\theta") + "."],
      x: "No RoPE, o produto escalar entre query e key depende só da distância entre as posições, e não das posições absolutas. Por isso o modelo aprende relações como “o token 3 posições antes”, que valem em qualquer ponto da frase." };
  } };

  G.pefreq = { t: "Frequências do positional encoding", f: (R, p) => {
    const d = R.pick([64, 128, 256, 512, 768]);
    return { q: "No positional encoding senoidal com " + $("d = " + d) + ", cada frequência é usada num par (seno, cosseno). Quantas frequências diferentes existem?", v: d / 2, d: { d },
      ops: [{ v: d, why: "contou uma frequência por coordenada",
              det: "Uma frequência por coordenada daria " + d + ", mas cada frequência ocupa duas coordenadas: um seno e um cosseno." },
            { v: 10000, why: "confundiu com a base 10000 da fórmula",
              det: "O 10000 é a base da fórmula, que controla o quão lentas ficam as frequências mais baixas. O número de frequências vem da dimensão." },
            { v: 2 * d, why: "dobrou em vez de dividir",
              det: "Dobrou a dimensão. Cada frequência usa duas coordenadas, então o número de frequências é a metade de " + $("d") + "." }],
      passos: ["Cada frequência ocupa um par de coordenadas: um seno e um cosseno.",
               "Com " + $("d = " + d) + " coordenadas, há " + $(d + "/2 = " + d / 2) + " pares, ou seja, " + d / 2 + " frequências."],
      x: "O positional encoding senoidal escreve a posição com senos e cossenos de várias frequências, das rápidas às lentas, como os ponteiros de um relógio. Cada frequência usa um par de coordenadas." };
  } };
})();
"""
