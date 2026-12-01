# -*- coding: utf-8 -*-
"""
Treino · Matemática, Módulo 5 do site (Matemática dos Transformers & Geometria de Embeddings).

Contas com números novos a cada vez (geradores em treino_contas_transf.py), saídas de código com NumPy (o gabarito
é o que o NumPy imprime de verdade) e questões de conceito.
"""
import textwrap


def c(s):
    return textwrap.dedent(s).strip("\n")


def conta(g, **p):
    q = {"k": "conta", "g": g}
    if p:
        q["p"] = p
    return q


TREINO = {
    "Espaços vetoriais de alta dimensão e armazenamento de fatos em LLMs": [
        conta("quaseort"), conta("normsq"), conta("paramsffn"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            a, b = rng.normal(size=(2, 4096))
            cos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
            print(abs(cos) < 0.05)
         '''),
         "opcoes": ["True", "False", "1.0", "0.0"],
         "correta": 0,
         "porques": ["", "Em 4096 dimensões, o cosseno entre vetores aleatórios tem desvio de cerca de 0,016: ficar abaixo de 0,05 (uns 3 desvios) é o esperado.", "O print mostra o resultado da comparação, True ou False, e não o cosseno.", "O cosseno fica perto de 0, mas o código imprime a comparação <code>abs(cos) &lt; 0.05</code>, que é um booleano."],
         "passos": [r"Dois vetores aleatórios em $d = 4096$ dimensões têm cosseno com média 0 e desvio de cerca de $1/\sqrt{4096} = 1/64 \approx 0{,}016$.",
                    "0,05 é cerca de 3 desvios: o módulo do cosseno quase sempre fica abaixo disso.",
                    "A comparação dá <code>True</code>."],
         "x": "Em alta dimensão, vetores aleatórios saem quase perpendiculares. Essa folga de direções é o que permite a um modelo guardar muitos conceitos sem que eles se atrapalhem."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.random.default_rng(0).normal(size=10_000)
            print(round(np.linalg.norm(x) / np.sqrt(10_000), 1))
         '''),
         "opcoes": ["1.0", "0.0", "100.0", "0.5"],
         "correta": 0,
         "porques": ["", "A norma não é zero: um vetor aleatório de 10 mil coordenadas é bem comprido.", "100 é a própria norma (≈ √10.000). O código ainda divide por √10.000 = 100.", "0,5 seria se a norma fosse metade de √d; ela fica bem perto de √d."],
         "passos": ["A norma ao quadrado soma 10 mil quadrados, cada um com média 1: fica perto de 10.000.",
                    "A norma fica perto de √10.000 = 100.",
                    "Dividindo por 100 e arredondando: <code>1.0</code>."],
         "x": "A norma de um vetor aleatório se concentra perto de √d: em alta dimensão, quase todos os vetores aleatórios têm praticamente o mesmo comprimento."},
        {"k": "conceito", "pergunta": "Por que um modelo com vetores de 4096 dimensões consegue representar muito mais do que 4096 conceitos?",
         "opcoes": ["Em alta dimensão cabem muitíssimas direções quase perpendiculares, que quase não interferem umas nas outras", "Porque cada coordenada guarda vários números", "Porque o modelo comprime as palavras em zip", "Não consegue: são no máximo 4096"],
         "correta": 0,
         "porques": ["", "Cada coordenada guarda um número só; o truque está nas direções, e não nas coordenadas.", "Nada é comprimido em zip: a capacidade vem da geometria do espaço.", "Consegue, sim: direções exatamente perpendiculares são no máximo 4096, mas quase perpendiculares são muitíssimas mais."],
         "passos": ["Um conceito pode ser uma direção no espaço.",
                    "Direções exatamente perpendiculares são no máximo 4096, uma por dimensão.",
                    "Mas, aceitando direções quase perpendiculares (cosseno perto de 0), cabem exponencialmente mais, com pouca interferência entre elas."],
         "x": "Se as direções podem ser só quase perpendiculares (cosseno perto de 0), o número delas cresce exponencialmente com a dimensão."},
        {"k": "conceito", "pergunta": "O que o lema de Johnson-Lindenstrauss diz?",
         "opcoes": ["Dá para projetar muitos pontos em menos dimensões preservando, aproximadamente, as distâncias entre eles", "Todo vetor pode ser escrito com duas coordenadas", "A distância entre pontos sempre aumenta com a dimensão", "Projeções aleatórias sempre destroem as distâncias"],
         "correta": 0,
         "porques": ["", "Duas coordenadas não bastam para muitos pontos: o lema exige uma dimensão que cresce com o log do número de pontos.", "O lema não diz que as distâncias aumentam com a dimensão.", "É o contrário: projeções aleatórias preservam as distâncias, aproximadamente."],
         "passos": ["Pegue n pontos em dimensão alta.",
                    "Projete todos com uma matriz aleatória para uma dimensão k, da ordem de log(n)/ε².",
                    "As distâncias entre os pares mudam no máximo por um fator 1 ± ε."],
         "x": "É a base de várias buscas aproximadas de vetores: dá para reduzir a dimensão sem bagunçar quem está perto de quem."},
        {"k": "conceito", "pergunta": "As camadas feed-forward (MLP) de um Transformer funcionam como…",
         "opcoes": ["uma memória chave-valor: a 1ª matriz reconhece padrões e a 2ª escreve a informação associada", "uma camada de atenção extra", "um verificador de gramática", "uma tabela de embeddings de posição"],
         "correta": 0,
         "porques": ["", "A atenção é outra camada do bloco; a feed-forward atua em cada token separadamente.", "Ninguém programou um verificador de gramática; o comportamento sai do treino.", "Os embeddings de posição ficam na entrada do modelo, e não na feed-forward."],
         "passos": ["A 1ª matriz da feed-forward compara o vetor do token com muitos padrões, como se fossem chaves.",
                    "A ativação deixa passar os padrões que bateram.",
                    "A 2ª matriz soma, para cada padrão ativo, um vetor de informação associada (o valor): é uma memória chave-valor."],
         "x": "Pesquisas de interpretabilidade mostram fatos (\"Paris é a capital da França\") sendo recuperados nessas camadas."},
        {"k": "conceito", "pergunta": "Em dimensão alta, dois vetores sorteados ao acaso tendem a ser…",
         "opcoes": ["quase perpendiculares", "quase paralelos", "idênticos", "opostos"],
         "correta": 0,
         "porques": ["", "Paralelos teriam cosseno perto de 1; em alta dimensão, o cosseno de vetores aleatórios se concentra perto de 0.", "Dois sorteios independentes quase nunca dão o mesmo vetor.", "Opostos teriam cosseno perto de −1, tão improvável quanto perto de 1."],
         "passos": ["O cosseno é o produto escalar dividido pelas normas.",
                    "O produto escalar soma d termos aleatórios, com sinais que se cancelam; as normas crescem com √d.",
                    r"O cosseno fica com média 0 e desvio $1/\sqrt{d}$: perto de 0, quase perpendiculares."],
         "x": "O cosseno entre eles se concentra perto de zero, com desvio de cerca de 1/√d."},
        {"k": "conceito", "pergunta": "Com d_ff = 4·d_model, que fração dos pesos de um bloco de Transformer fica na camada feed-forward?",
         "opcoes": ["Cerca de dois terços", "Cerca de 10%", "Metade", "Quase nada"],
         "correta": 0,
         "porques": ["", "10% subestima muito: a feed-forward tem o dobro dos pesos da atenção.", "Metade seria se a feed-forward e a atenção tivessem o mesmo tamanho; a feed-forward tem 8d² contra 4d².", "A feed-forward é a maior parte do bloco, e não quase nada."],
         "passos": ["Feed-forward: duas matrizes, d × 4d e 4d × d, com 8d² pesos.",
                    "Atenção: quatro matrizes d × d (Q, K, V e O), com 4d² pesos.",
                    "Fração: 8d² / 12d² = 2/3."],
         "x": "A maior parte dos parâmetros de um Transformer mora nas camadas feed-forward, e não na atenção. É lá que fica boa parte do conhecimento guardado pelo modelo."},
    ],

    "Normalização de embeddings e geometria do espaço semântico": [
        conta("normaliza"), conta("dist2cos"), conta("rmsnorm"), conta("dist2cos"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([3.0, 4.0])
            u = v / np.linalg.norm(v)
            print(u, np.linalg.norm(u))
         '''),
         "opcoes": ["[0.6 0.8] 1.0", "[3. 4.] 5.0", "[0.6 0.8] 5.0", "[0.43 0.57] 1.0"],
         "correta": 0,
         "porques": ["", "Esse é o vetor antes de normalizar. O u divide v pela norma, 5.", "A norma de u é 1: é exatamente o que normalizar faz.", "[0,43 0,57] seria v dividido pela soma, 7 (a norma L1). O <code>np.linalg.norm</code> é a L2, que dá 5."],
         "passos": ["Norma de v: √(9 + 16) = 5.",
                    "u = v / 5 = [0,6 0,8].",
                    "Norma de u: √(0,36 + 0,64) = 1.0. O print mostra <code>[0.6 0.8] 1.0</code>."],
         "x": "Normalizar é dividir pelo comprimento: a direção fica, e o comprimento vira 1. É o passo que deixa embeddings comparáveis só pela direção."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([1.0, 1.0, 3.0, 5.0])
            print(np.round(x / np.sqrt(np.mean(x ** 2)), 2))
         '''),
         "opcoes": ["[0.33 0.33 1.   1.67]", "[0.1 0.1 0.3 0.5]", "[1. 1. 3. 5.]", "[0.17 0.17 0.5  0.83]"],
         "correta": 0,
         "porques": ["", "Dividiu por 10, a soma dos valores. O RMS é a raiz da média dos quadrados, 3.", "Esse é o x original: a divisão ficou de fora.", "Dividiu por 6, a norma L2 (√36). Falta a média: dividir a soma dos quadrados por 4 antes da raiz."],
         "passos": ["Quadrados: 1, 1, 9 e 25; média: 36 / 4 = 9.",
                    "Raiz: √9 = 3.",
                    "Dividindo e arredondando: <code>[0.33 0.33 1.   1.67]</code>."],
         "x": "A RMSNorm reescala o vetor pela raiz da média dos quadrados, sem subtrair a média. Depois dela, o RMS do vetor vale 1."},
        {"k": "conceito", "pergunta": "Com embeddings normalizados (comprimento 1), o produto escalar é igual a…",
         "opcoes": ["a similaridade de cosseno", "a distância euclidiana", "zero", "a soma das coordenadas"],
         "correta": 0,
         "porques": ["", "A distância se relaciona com o cosseno (‖u − v‖² = 2 − 2 cos θ), mas não é igual ao produto escalar.", "Só dá zero para vetores perpendiculares.", "A soma das coordenadas não aparece no produto escalar."],
         "passos": [r"$\cos\theta = \dfrac{u \cdot v}{\lVert u \rVert\,\lVert v \rVert}$.",
                    r"Com $\lVert u \rVert = \lVert v \rVert = 1$, o denominador é 1.",
                    r"Sobra $\cos\theta = u \cdot v$."],
         "x": "O cosseno é o produto escalar dividido pelas normas. Se as normas são 1, sobra só o produto escalar, que é bem rápido de calcular."},
        {"k": "conceito", "pergunta": "Por que a RMSNorm é mais barata que a LayerNorm?",
         "opcoes": ["Não calcula nem subtrai a média: só divide pela raiz da média dos quadrados", "Porque usa números inteiros", "Porque roda só na primeira camada", "Porque não tem parâmetros"],
         "correta": 0,
         "porques": ["", "Usa números reais, como a LayerNorm.", "A normalização roda em todas as camadas, nos dois casos.", "Tem parâmetros, sim: um ganho aprendido por coordenada (só não tem o deslocamento)."],
         "passos": ["A LayerNorm calcula a média, subtrai, calcula o desvio padrão e divide.",
                    "A RMSNorm pula a média: calcula só a raiz da média dos quadrados e divide.",
                    "São menos contas por vetor, em todas as camadas, e um parâmetro a menos (o deslocamento)."],
         "x": "Na prática ela funciona tão bem quanto a LayerNorm e economiza contas em todas as camadas. Por isso modelos como o Llama a usam."},
        {"k": "conceito", "pergunta": "Na esfera unitária vale ‖u − v‖² = 2 − 2 cos θ. O que isso quer dizer na prática?",
         "opcoes": ["Ordenar os vizinhos pela distância ou pelo cosseno dá o mesmo resultado", "A distância é sempre 2", "O cosseno não serve para embeddings", "Os vetores precisam ser perpendiculares"],
         "correta": 0,
         "porques": ["", "A distância varia de 0 a 2, conforme o cosseno.", "O cosseno serve muito bem; a relação mostra que ele equivale à distância.", "A relação vale para quaisquer vetores de comprimento 1, perpendiculares ou não."],
         "passos": [r"Na esfera unitária, $\lVert u - v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2 - 2\,u \cdot v = 2 - 2\cos\theta$.",
                    "Cosseno maior dá distância menor, sempre.",
                    "Então ordenar os vizinhos do mais próximo ao mais longe dá a mesma lista pelas duas medidas."],
         "x": "Quanto maior o cosseno, menor a distância. Com vetores normalizados, as duas métricas concordam."},
        {"k": "conceito", "tema": "O que é a esfera unitária", "pergunta": r"O que é a esfera unitária $\mathbb{S}^{d-1}$?",
         "opcoes": ["O conjunto dos vetores de comprimento 1 em d dimensões", "Uma bola cheia de raio d", "Os vetores com todas as coordenadas iguais a 1", "Uma esfera com d − 1 pontos"],
         "correta": 0,
         "porques": ["", "A bola cheia inclui o interior; a esfera é só a casca, e o raio é 1, e não d.", "O vetor (1, 1, …, 1) tem comprimento √d, e não 1.", "A esfera tem infinitos pontos; o d − 1 indica a dimensão da superfície."],
         "passos": [r"$\mathbb{S}^{d-1}$ é o conjunto dos $x \in \mathbb{R}^d$ com $\lVert x \rVert = 1$: os vetores de comprimento 1.",
                    "Em d = 2, é o círculo de raio 1; em d = 3, a casca da bola.",
                    "O índice d − 1 é a dimensão da superfície: o círculo é uma curva (1D) dentro do plano."],
         "x": "Em 2 dimensões é o círculo de raio 1; em 3, a casca da bola. Normalizar um embedding é projetá-lo nessa esfera."},
    ],

    "Projeções lineares e matrizes de pesos Query, Key e Value (W_q, W_k, W_v)": [
        conta("qkvshape"), conta("qproj"), conta("paramsqkv"), conta("qkvshape"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.ones((10, 512))
            W_q = np.ones((512, 64))
            print((X @ W_q).shape)
         '''),
         "opcoes": ["(10, 64)", "(512, 64)", "(10, 512)", "(64, 10)"],
         "correta": 0,
         "porques": ["", "(512, 64) é o shape de W_q. Depois de multiplicar, ficam as dimensões de fora: 10 e 64.", "(10, 512) é o shape de X, antes da projeção.", "A ordem está trocada: as linhas continuam sendo os 10 tokens."],
         "passos": ["X é (10, 512) e W_q é (512, 64).",
                    "As dimensões de dentro (512) somem.",
                    "Resultado: <code>(10, 64)</code>, uma query de 64 números por token."],
         "x": "A projeção por W_q troca a dimensão de cada token (512) pela dimensão da query (64), sem mudar o número de tokens."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0])
            W_q = np.array([[1.0, 0.0], [0.0, 1.0]])
            W_k = np.array([[0.0, 1.0], [1.0, 0.0]])
            print(x @ W_q, x @ W_k)
         '''),
         "opcoes": ["[1. 2.] [2. 1.]", "[1. 2.] [1. 2.]", "[2. 1.] [1. 2.]", "[1. 2.] [0. 0.]"],
         "correta": 0,
         "porques": ["", "W_k não é a identidade: ela troca as coordenadas, então a key sai [2. 1.].", "A ordem está trocada: W_q é a identidade (mantém [1. 2.]), e W_k troca as coordenadas.", "W_k não zera nada: multiplicar por ela troca as coordenadas."],
         "passos": ["W_q é a identidade: x @ W_q = [1. 2.].",
                    "W_k tem 1 fora da diagonal: x @ W_k = (1·0 + 2·1, 1·1 + 2·0) = [2. 1.].",
                    "O print mostra <code>[1. 2.] [2. 1.]</code>."],
         "x": "O mesmo embedding vira uma query e uma key diferentes, porque passa por matrizes diferentes. É isso que permite à atenção comparar “o que procuro” com “o que ofereço”."},
        {"k": "conceito", "pergunta": "Na metáfora da biblioteca, o que é a query de um token?",
         "opcoes": ["O que ele está procurando", "Como ele se apresenta para os outros (a etiqueta)", "O conteúdo que ele entrega", "A posição dele na frase"],
         "correta": 0,
         "porques": ["", "Como ele se apresenta é a key, a etiqueta que os outros consultam.", "O conteúdo que ele entrega é o value.", "A posição entra por outro mecanismo, a codificação de posição."],
         "passos": ["Na biblioteca, a query é o pedido do leitor, a key é a etiqueta de cada livro, e o value é o conteúdo do livro.",
                    "A atenção compara a query de um token com as keys de todos os tokens.",
                    "Os tokens cujas keys combinam com a query entregam mais do seu value."],
         "x": "Query: o que eu procuro. Key: como eu me apresento. Value: o que eu entrego se alguém prestar atenção em mim."},
        {"k": "conceito", "pergunta": "Por que usar matrizes W_Q e W_K diferentes, em vez de comparar os embeddings direto?",
         "opcoes": ["Assim \"o que procuro\" e \"o que ofereço\" podem ser coisas diferentes, e a atenção deixa de ser simétrica", "Para gastar mais memória", "Porque os embeddings não podem ser multiplicados", "Não há motivo: dá no mesmo"],
         "correta": 0,
         "porques": ["", "O motivo não é gastar memória: é dar mais liberdade à atenção.", "Embeddings podem ser multiplicados direto; o problema é a simetria que isso criaria.", "Não dá no mesmo: com os embeddings brutos, a atenção de i para j seria igual à de j para i."],
         "passos": ["Comparando os embeddings direto, a pontuação de i para j seria xᵢ · xⱼ, igual à de j para i.",
                    "Com W_Q e W_K diferentes, a pontuação vira (xᵢW_Q) · (xⱼW_K), que muda quando i e j trocam de papel.",
                    "Assim um token pode procurar outro sem que o outro procure o primeiro (um verbo procura o sujeito, por exemplo)."],
         "x": "Matrizes de projeção diferentes deixam a atenção assimétrica e aprendível: o modelo decide, no treino, o que cada token procura e o que cada token oferece."},
        {"k": "conceito", "tema": "O que mede cada elemento de QKᵀ", "pergunta": r"$QK^\top$ tem shape (n, n). O que mede o elemento (i, j)?",
         "opcoes": ["O quanto o token i se interessa pelo token j", "A distância entre as posições i e j", "A probabilidade da palavra j", "O valor do token i"],
         "correta": 0,
         "porques": ["", "As posições entram pela codificação de posição; o elemento (i, j) compara conteúdos.", "As probabilidades das palavras saem da camada final; QKᵀ tem pontuações de atenção.", "O valor de um token é o value dele, que só entra depois da softmax."],
         "passos": [r"A linha i de Q é a query do token i; a coluna j de $K^\top$ é a key do token j.",
                    r"O elemento (i, j) é o produto escalar $q_i \cdot k_j$.",
                    "Quanto maior ele é, mais a query de i combina com a key de j: mais interesse de i por j."],
         "x": "É o produto escalar da query de i com a key de j. Depois da escala e da softmax, vira o peso de atenção."},
        {"k": "conceito", "pergunta": "As matrizes W_Q, W_K e W_V são…",
         "opcoes": ["aprendidas no treino e as mesmas para todas as posições da frase", "fixas, definidas à mão", "diferentes para cada palavra do vocabulário", "sorteadas de novo a cada frase"],
         "correta": 0,
         "porques": ["", "Não são definidas à mão: começam aleatórias e são ajustadas pelo gradiente.", "Diferente por palavra é a tabela de embeddings; W_Q, W_K e W_V são as mesmas para todos os tokens.", "São fixadas depois do treino, e não sorteadas a cada frase."],
         "passos": ["As matrizes começam com valores aleatórios.",
                    "O treino ajusta esses valores pela descida do gradiente, como qualquer peso.",
                    "Na hora de usar, a mesma matriz multiplica todos os tokens, em qualquer posição."],
         "x": "São parâmetros comuns, ajustados pelo gradiente. Por isso o número de pesos não depende do tamanho da frase."},
    ],

    "Fórmula de Scaled Dot-Product Attention: softmax((Q @ K^T) / sqrt(d_k)) * V": [
        conta("attscore"), conta("attpesos"), conta("attout"), conta("varscale"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            q = np.array([1.0, 2.0, 0.0, 1.0])
            K = np.array([[1.0, 1.0, 0.0, 0.0],
                          [0.0, 0.0, 1.0, 0.0]])
            s = K @ q / np.sqrt(4)
            w = np.exp(s) / np.exp(s).sum()
            print(s, np.round(w, 2))
         '''),
         "opcoes": ["[1.5 0. ] [0.82 0.18]", "[3. 0.] [0.95 0.05]", "[1.5 0. ] [1. 0.]", "[0.75 0.  ] [0.68 0.32]"],
         "correta": 0,
         "porques": ["", "[3. 0.] são os produtos escalares sem a escala: falta dividir por √4 = 2.", "A softmax nunca dá exatamente 1 e 0: e¹·⁵ ≈ 4,48 e e⁰ = 1 dão 0,82 e 0,18.", "Dividiu por 4 (o d_k), e não por √4 = 2."],
         "passos": ["Produtos escalares: K @ q = (1·1 + 1·2, 1·0) = (3, 0).",
                    "Escala: dividindo por √4 = 2, ficam (1,5, 0).",
                    "Softmax: e¹·⁵ ≈ 4,48 e e⁰ = 1 somam 5,48; os pesos são 0,82 e 0,18."],
         "x": "A atenção de um token é isto: produtos escalares com as keys, divididos por √d_k, e uma softmax. Uma vantagem de 1,5 na pontuação já leva 82% da atenção para a primeira key."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            w = np.array([0.75, 0.25])
            V = np.array([[4.0, 0.0],
                          [0.0, 8.0]])
            print(w @ V)
         '''),
         "opcoes": ["[3. 2.]", "[2. 4.]", "[1. 6.]", "[4. 8.]"],
         "correta": 0,
         "porques": ["", "[2. 4.] é a média simples dos values, sem os pesos.", "Os pesos trocaram de value: 0,25·(4, 0) + 0,75·(0, 8) = (1, 6).", "[4. 8.] soma os values sem ponderar."],
         "passos": ["0,75·(4, 0) = (3, 0).",
                    "0,25·(0, 8) = (0, 2).",
                    "Soma: <code>[3. 2.]</code>."],
         "x": "A saída da atenção é a média dos values ponderada pelos pesos de atenção. No NumPy, o vetor de pesos vezes a matriz de values (<code>w @ V</code>) faz exatamente isso."},
        {"k": "conceito", "tema": "Por que dividir por √d_k", "pergunta": r"Por que dividir as pontuações por $\sqrt{d_k}$?",
         "opcoes": ["Sem isso, as pontuações crescem com d_k, a softmax satura e os gradientes somem", "Para economizar memória", "Para as pontuações ficarem inteiras", "Por tradição, sem efeito real"],
         "correta": 0,
         "porques": ["", "A divisão não economiza memória: é uma conta a mais.", "As pontuações continuam reais; não viram inteiras.", "Tem efeito real: sem ela, o treino fica instável em dimensões maiores."],
         "passos": [r"Com componentes de variância 1, o produto escalar $q \cdot k$ tem variância $d_k$ (desvio $\sqrt{d_k}$).",
                    "Com $d_k = 64$, as pontuações variam com desvio 8: as diferenças ficam grandes, e a softmax vira quase 0 ou 1.",
                    r"Dividindo por $\sqrt{d_k}$, a variância volta a 1, e a softmax fica suave, com gradientes úteis."],
         "x": "Com d_k = 64, o produto escalar tem desvio padrão 8. Uma softmax de números grandes vira quase 0 ou 1, e o gradiente quase zera."},
        {"k": "conceito", "pergunta": "Depois da softmax, quanto soma cada linha da matriz de atenção?",
         "opcoes": ["1", "0", "n (o número de tokens)", "d_k"],
         "correta": 0,
         "porques": ["", "Os pesos são positivos (são exponenciais), então a soma não pode dar 0.", "n seria somar 1 por token; a softmax divide pela soma, e o total dá 1.", "d_k é a dimensão das queries e das keys, sem relação com a soma dos pesos."],
         "passos": ["Cada linha é a softmax das pontuações de um token.",
                    "A softmax divide cada exponencial pela soma de todas.",
                    "Somando a linha, numerador e denominador se igualam: 1."],
         "x": "Cada linha é a distribuição de atenção de um token sobre todos os outros: probabilidades que somam 1."},
        {"k": "conceito", "pergunta": "O que é a saída da atenção para cada token?",
         "opcoes": ["Uma média ponderada dos values de todos os tokens", "O value do próprio token", "A key mais parecida", "A soma das queries"],
         "correta": 0,
         "porques": ["", "O token mistura os values de todos os tokens, inclusive o seu, na proporção da atenção.", "As keys servem para calcular os pesos; a saída é feita de values.", "As queries não entram na saída: servem só para calcular as pontuações."],
         "passos": ["A atenção calcula um peso para cada par (token, outro token).",
                    "A saída de um token é a soma dos values de todos os tokens, cada um multiplicado pelo seu peso.",
                    "Como os pesos somam 1, é uma média ponderada."],
         "x": "Cada token sai como uma mistura de informações da frase, na proporção da atenção que deu a cada posição."},
        {"k": "conceito", "pergunta": "Num modelo como o GPT, o que faz a máscara causal?",
         "opcoes": ["Impede cada token de olhar para os tokens futuros", "Esconde palavras aleatórias", "Remove a pontuação", "Junta tokens repetidos"],
         "correta": 0,
         "porques": ["", "Esconder palavras aleatórias é a técnica do BERT (a máscara de MLM), e não a máscara causal.", "A pontuação continua no texto; a máscara não remove tokens.", "Tokens repetidos continuam separados; a máscara só controla quem vê quem."],
         "passos": ["O GPT é treinado para prever a próxima palavra.",
                    "Se um token pudesse ver os futuros, ele simplesmente copiaria a resposta.",
                    "A máscara põe −∞ nas pontuações das posições futuras antes da softmax: o peso delas vira 0."],
         "x": "Antes da softmax, as posições futuras recebem −∞. Assim o modelo aprende a prever a próxima palavra sem espiar a resposta."},
    ],

    "Mecanismo Multi-Head Attention: divisão de dimensões e concatenação": [
        conta("dk"), conta("mhashape"), conta("mhaparams"), conta("mhashape"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            n, d, h = 10, 512, 8
            Q = np.zeros((n, d))
            print(Q.reshape(n, h, d // h).shape)
         '''),
         "opcoes": ["(10, 8, 64)", "(10, 64, 8)", "(8, 10, 512)", "(10, 4096)"],
         "correta": 0,
         "porques": ["", "A ordem dos eixos segue o reshape: (n, h, d // h) = (10, 8, 64).", "O reshape não cria eixos novos de 512: os 512 números de cada token viram 8 × 64.", "4096 = 512·8 multiplicaria o tamanho; o reshape mantém os mesmos 5.120 números."],
         "passos": ["d // h = 512 // 8 = 64.",
                    "<code>Q.reshape(n, h, d // h)</code> pede o shape (10, 8, 64).",
                    "Os 512 números de cada token viram 8 fatias de 64: <code>(10, 8, 64)</code>."],
         "x": "Dividir em cabeças é só reorganizar os números: cada token tem d_model números, fatiados em h pedaços de d_model/h. Um reshape faz isso sem copiar nada."},
        {"k": "saida", "codigo": c('''
            d_model, h = 768, 12
            print(d_model // h, h * (d_model // h))
         '''),
         "opcoes": ["64 768", "12 768", "64 9216", "9216 768"],
         "correta": 0,
         "porques": ["", "12 é o número de cabeças; a primeira conta é 768 // 12 = 64.", "9216 = 768·12 multiplicaria o d_model pelo número de cabeças; a segunda conta é 12·64 = 768.", "A primeira conta divide, 768 // 12 = 64, e não multiplica."],
         "passos": ["d_model // h = 768 // 12 = 64.",
                    "h · 64 = 12 · 64 = 768.",
                    "O print mostra <code>64 768</code>."],
         "x": "Cada cabeça recebe d_model/h dimensões, e as h cabeças juntas somam de volta o d_model. Por isso a concatenação das cabeças tem o mesmo tamanho da entrada."},
        {"k": "conceito", "pergunta": "Por que usar várias cabeças de atenção em vez de uma?",
         "opcoes": ["Cada cabeça pode olhar um tipo diferente de relação (sintaxe, referência, posição) ao mesmo tempo", "Para o modelo ficar mais lento", "Porque uma cabeça só não consegue calcular a softmax", "Para usar mais memória de vídeo"],
         "correta": 0,
         "porques": ["", "O objetivo não é deixar lento; o custo total é parecido com o de uma cabeça grande.", "Uma cabeça só calcula a softmax sem problema; o limite é que ela faz uma média só.", "A memória extra é pequena; o ganho está em olhar várias relações ao mesmo tempo."],
         "passos": ["Uma cabeça faz uma softmax por token: uma média só dos values.",
                    "Com uma média só, é preciso escolher entre olhar para o sujeito, para a palavra anterior ou para outra coisa.",
                    "Com várias cabeças, cada uma faz a sua média, e o modelo junta todas: várias relações em paralelo."],
         "x": "Uma única softmax faz uma média só. Várias cabeças fazem várias médias independentes, cada uma focando numa coisa."},
        {"k": "conceito", "pergunta": "Aumentar o número de cabeças, com o d_model fixo…",
         "opcoes": ["não aumenta o custo total: cada cabeça fica menor", "dobra o número de parâmetros", "obriga a aumentar o vocabulário", "deixa cada cabeça maior"],
         "correta": 0,
         "porques": ["", "O número de parâmetros não muda: as matrizes continuam d × d, só fatiadas de outro jeito.", "O vocabulário não tem relação com o número de cabeças.", "É o contrário: com mais cabeças, cada uma fica menor (d/h)."],
         "passos": ["Com h cabeças, cada uma tem dimensão d/h.",
                    "O custo das projeções soma h · d · (d/h) = d², igual ao de uma cabeça de dimensão d.",
                    "Muda a organização (mais cabeças, menores), e não o custo total."],
         "x": "Com h cabeças de dimensão d/h, as contas somam o mesmo que uma cabeça de dimensão d."},
        {"k": "conceito", "pergunta": "Para que serve a matriz W_O no fim da multi-head attention?",
         "opcoes": ["Mistura as saídas das cabeças concatenadas de volta no espaço d_model", "Calcula a softmax", "Guarda as posições", "Escolhe qual cabeça usar"],
         "correta": 0,
         "porques": ["", "A softmax é calculada antes, dentro de cada cabeça.", "As posições entram pela codificação de posição, e não pela W_O.", "Todas as cabeças são usadas; a W_O combina as saídas delas."],
         "passos": ["Cada cabeça devolve d_model/h números por token.",
                    "Concatenando as h saídas, voltam os d_model números, mas cada fatia veio de uma cabeça isolada.",
                    "A W_O (d_model × d_model) mistura essas fatias: o resultado combina o que todas as cabeças encontraram."],
         "x": "Sem a W_O, cada cabeça ficaria isolada na sua fatia. A projeção final combina o que todas encontraram."},
        {"k": "conceito", "pergunta": "Na grouped-query attention (GQA), usada em LLMs recentes, o que acontece?",
         "opcoes": ["Grupos de cabeças compartilham as mesmas keys e values, economizando memória na geração", "Cada cabeça usa um vocabulário diferente", "As queries são eliminadas", "A atenção passa a olhar só a última palavra"],
         "correta": 0,
         "porques": ["", "O vocabulário é o mesmo para o modelo todo.", "As queries continuam, uma por cabeça; o que se compartilha são as keys e os values.", "A atenção continua olhando todos os tokens anteriores."],
         "passos": ["Na geração, as keys e os values de todos os tokens anteriores ficam guardados: é o KV cache.",
                    "Com uma key e um value por cabeça, esse cache cresce rápido.",
                    "Na GQA, várias cabeças de query dividem as mesmas keys e values: o cache encolhe na mesma proporção."],
         "x": "Na geração, keys e values de todos os tokens anteriores ficam guardados (o KV cache). Compartilhá-los entre cabeças reduz muito essa memória."},
    ],

    "Positional Encodings: funções sinusoidais e rotação vetorial (RoPE)": [
        conta("rope"), conta("roperel"), conta("pefreq"), conta("rope"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            pos, d = 0, 4
            pe = [np.sin(pos / 10000 ** (i / d)) if i % 2 == 0 else np.cos(pos / 10000 ** ((i - 1) / d)) for i in range(d)]
            print(np.round(pe, 1))
         '''),
         "opcoes": ["[0. 1. 0. 1.]", "[0. 0. 0. 0.]", "[1. 0. 1. 0.]", "[1. 1. 1. 1.]"],
         "correta": 0,
         "porques": ["", "Os cossenos não zeram: cos 0 = 1. As posições ímpares, que usam o cosseno, valem 1.", "Está invertido: as posições pares usam o seno (sen 0 = 0), e as ímpares, o cosseno (cos 0 = 1).", "Os senos valem 0 em 0, e não 1: só os cossenos dão 1."],
         "passos": ["Com pos = 0, todo argumento vale 0.",
                    "Índices pares (0 e 2) usam o seno: sen 0 = 0. Índices ímpares (1 e 3) usam o cosseno: cos 0 = 1.",
                    "Resultado: <code>[0. 1. 0. 1.]</code>."],
         "x": "O positional encoding senoidal dá a cada posição um vetor de pares (seno, cosseno) em várias frequências. Na posição 0, todos os pares começam em (0, 1); as outras posições giram esses pares em velocidades diferentes."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            def rot(v, ang):
                c, s = np.cos(ang), np.sin(ang)
                return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])
            q, k, t = np.array([1.0, 2.0]), np.array([3.0, 1.0]), 0.3
            a = rot(q, 5 * t) @ rot(k, 2 * t)
            b = rot(q, 13 * t) @ rot(k, 10 * t)
            print(round(a, 6) == round(b, 6))
         '''),
         "opcoes": ["True", "False", "0.0", "3"],
         "correta": 0,
         "porques": ["", "As duas contas dão o mesmo número: o produto escalar depende só da diferença de posições, que é 3 nos dois casos.", "O print mostra uma comparação (True ou False), e não o valor do produto.", "3 é a diferença de posições, mas o print mostra a comparação."],
         "passos": ["No 1º caso, q gira 5t e k gira 2t: a diferença de ângulos é 3t.",
                    "No 2º, q gira 13t e k gira 10t: a diferença também é 3t.",
                    "Girar os dois vetores e fazer o produto escalar só depende da diferença dos ângulos, então os produtos são iguais: <code>True</code>."],
         "x": "No RoPE, o produto escalar entre query e key depende só da distância entre as posições. Pares de tokens à mesma distância são tratados igual, em qualquer ponto do texto."},
        {"k": "conceito", "pergunta": "Por que o Transformer precisa de codificação de posição?",
         "opcoes": ["Sem ela, a atenção trata a frase como um saco de palavras: não sabe a ordem", "Para economizar memória", "Para traduzir entre línguas", "Não precisa: a atenção já sabe a ordem"],
         "correta": 0,
         "porques": ["", "A codificação de posição não economiza memória; ela acrescenta informação.", "Ela serve para qualquer tarefa, e não só para tradução.", "A atenção não sabe a ordem: embaralhar os tokens só embaralha as saídas do mesmo jeito."],
         "passos": ["A atenção compara cada token com todos os outros usando só os vetores deles.",
                    "Se a frase for embaralhada, cada token recebe exatamente a mesma saída, só que em outra posição: a ordem não faz diferença.",
                    "Para “o cão mordeu o homem” ser diferente de “o homem mordeu o cão”, a posição precisa entrar nos vetores."],
         "x": "A atenção compara todos com todos e dá o mesmo resultado se você embaralhar os tokens. A posição precisa entrar de algum jeito."},
        {"k": "conceito", "pergunta": "No positional encoding senoidal original, o que se faz com a posição?",
         "opcoes": ["Soma-se o vetor de posição ao embedding do token", "Multiplica-se o embedding pela posição", "Escreve-se a posição como uma palavra extra", "Gira-se a query e a key"],
         "correta": 0,
         "porques": ["", "Multiplicar pela posição faria os vetores crescerem sem limite com o tamanho do texto.", "A posição não vira uma palavra extra: entra como um vetor somado.", "Girar a query e a key é o RoPE, uma técnica posterior."],
         "passos": ["Para cada posição, monta-se um vetor fixo, PE, de senos e cossenos.",
                    "Esse vetor é somado ao embedding do token: X + PE.",
                    "A partir daí, o vetor de cada token carrega o que ele é e onde ele está."],
         "x": "No Transformer original, a posição entra uma vez só, na entrada, somada ao embedding. Abordagens mais novas, como o RoPE, injetam a posição dentro da atenção."},
        {"k": "conceito", "pergunta": "Qual é a grande vantagem do RoPE?",
         "opcoes": ["O produto escalar entre query e key passa a depender só da distância relativa entre as posições", "Dispensa a softmax", "Deixa o modelo sem parâmetros", "Faz cada token olhar só para o vizinho"],
         "correta": 0,
         "porques": ["", "O RoPE não mexe na softmax: ela continua lá.", "O RoPE em si não tem parâmetros, mas o modelo continua tendo todos os outros.", "Cada token continua olhando todos os anteriores; o RoPE só muda a pontuação."],
         "passos": ["O RoPE gira a query na posição m por mθ e a key na posição n por nθ.",
                    "No produto escalar, as duas rotações se combinam numa só, de (m − n)θ.",
                    "A pontuação passa a depender da distância relativa, m − n, e não das posições absolutas."],
         "x": "Girar q por mθ e k por nθ deixa o produto escalar dependendo de (m − n)θ. Isso ajuda o modelo a lidar com textos mais longos que os do treino."},
        {"k": "conceito", "pergunta": "No encoding senoidal, para que servem as frequências mais lentas?",
         "opcoes": ["Para distinguir posições distantes, como o ponteiro das horas de um relógio", "Para marcar o fim da frase", "Para guardar a pontuação", "Não servem para nada"],
         "correta": 0,
         "porques": ["", "O fim da frase é marcado por um token especial, e não pelas frequências.", "A pontuação é texto e entra pelos embeddings.", "Servem, sim: sem elas, posições distantes poderiam ficar parecidas."],
         "passos": ["As frequências rápidas mudam muito de uma posição para a seguinte: distinguem vizinhos, mas se repetem logo.",
                    "As lentas mudam pouco de vizinho para vizinho, mas acumulam ao longo do texto.",
                    "Juntas, dão a cada posição um vetor único, como os ponteiros dos segundos e das horas de um relógio."],
         "x": "As frequências rápidas separam vizinhos (os segundos); as lentas mudam devagar e distinguem posições longe umas das outras (as horas)."},
    ],
}
