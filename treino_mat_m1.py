# -*- coding: utf-8 -*-
"""
Treino · Matemática, Álgebra Linear para IA & Tensores (o 1º módulo original; no site, depois da
reorganização do currículo, ele aparece como Módulo 2).

Cada aula mistura:
  conta     "Faça a conta" com números novos a cada vez (geradores em treino_contas.py, conferidos com o NumPy)
  saida     "Qual é a saída?" de trechos com NumPy (o gabarito é o que o NumPy imprime de verdade)
  conceito  múltipla escolha sobre o que a conta significa e onde ela aparece na IA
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
    "Vetores e espaços vetoriais: intuição geométrica": [
        conta("vsoma"), conta("vescala"), conta("vcomb"), conta("vdesloc"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            u = np.array([1, 2, 3])
            v = np.array([4, 5, 6])
            print(u + v, 2 * u)
         '''),
         "opcoes": ["[5 7 9] [2 4 6]", "[1, 2, 3, 4, 5, 6] [1, 2, 3, 1, 2, 3]", "[5 7 9] [1 2 3 1 2 3]", "21 [2 4 6]"],
         "correta": 0,
         "porques": ["", "Esse seria o comportamento de listas comuns do Python, que emendam com + e repetem com *. Com <code>np.array</code>, as contas são feitas posição por posição.", "A soma está certa, mas <code>2 * u</code> num array multiplica cada coordenada por 2; repetir a lista é coisa de lista comum.", "O 21 seria a soma de todos os números. <code>u + v</code> soma posição por posição e devolve um vetor."],
         "passos": ["<code>u + v</code> soma posição por posição: (1 + 4, 2 + 5, 3 + 6) = <code>[5 7 9]</code>.",
                    "<code>2 * u</code> multiplica cada coordenada por 2: (2·1, 2·2, 2·3) = <code>[2 4 6]</code>.",
                    "O NumPy imprime arrays sem vírgulas: <code>[5 7 9] [2 4 6]</code>."],
         "x": "Arrays do NumPy se comportam como vetores da matemática: + soma coordenada por coordenada, e um número vezes o array multiplica cada coordenada. Listas comuns do Python não fazem isso."},
        {"k": "saida", "codigo": c('''
            u = [1, 2, 3]
            v = [4, 5, 6]
            print(u + v)
         '''),
         "opcoes": ["[5, 7, 9]", "[1, 2, 3, 4, 5, 6]", "[5 7 9]", "TypeError"],
         "correta": 1,
         "porques": ["Somar posição por posição é o que o NumPy faz com arrays. Com listas comuns, o + emenda uma lista na outra.", "", "Esse seria o print de um <code>np.array</code>. Aqui u e v são listas comuns, e o resultado sairia com vírgulas.", "Somar duas listas é permitido: o + junta as duas numa lista só."],
         "passos": ["u e v são listas comuns do Python, e não arrays do NumPy.",
                    "Para listas, <code>+</code> é concatenação: emenda a segunda no fim da primeira.",
                    "Resultado: <code>[1, 2, 3, 4, 5, 6]</code>, impresso com vírgulas, como toda lista."],
         "x": "Cuidado: com listas comuns do Python, <code>+</code> <b>emenda</b> as listas. Para somar como vetores, use <code>np.array</code>."},
        {"k": "conceito", "tema": "O que é um vetor do R³", "pergunta": r"Um vetor de $\mathbb{R}^3$ é…",
         "opcoes": ["uma lista de 3 números reais, que dá para desenhar como uma seta no espaço 3D", "um número com 3 casas decimais", "uma tabela de 3 por 3", "um conjunto de 3 setas"],
         "correta": 0,
         "porques": ["", "O 3 de R³ conta coordenadas, e não casas decimais: um vetor de R³ tem 3 números.", "Uma tabela 3 × 3 é uma matriz, com 9 números. Um vetor de R³ tem 3.", "É uma seta só, com 3 coordenadas (uma por eixo)."],
         "passos": [r"$\mathbb{R}$ é o conjunto dos números reais, e o expoente 3 diz quantos números há na lista.",
                    r"Então um vetor de $\mathbb{R}^3$ é uma lista de 3 números reais, como $(2, -1, 5)$.",
                    "Geometricamente, cada número é o deslocamento num eixo (x, y e z): o vetor é uma seta no espaço 3D."],
         "x": r"$\mathbb{R}^n$ é o espaço das listas de $n$ números reais. Em $\mathbb{R}^3$, cada vetor tem 3 coordenadas, como $(2, -1, 5)$."},
        {"k": "conceito", "pergunta": "Na IA, o embedding de uma palavra é…",
         "opcoes": ["um vetor: palavras de sentido parecido ficam com vetores próximos", "o número da palavra no dicionário", "a palavra escrita ao contrário", "uma imagem da palavra"],
         "correta": 0,
         "porques": ["", "O número da palavra no vocabulário (o ID do token) é só a entrada: o embedding é o vetor que esse ID busca numa tabela.", "Não há nada de texto invertido: o embedding é numérico.", "Não é uma imagem: é uma lista de números (um vetor) que representa o sentido."],
         "passos": ["Cada palavra (token) ganha um ID, a posição dela no vocabulário.",
                    "O ID busca uma linha numa tabela de embeddings: um vetor com centenas de coordenadas.",
                    "Durante o treino, esses vetores se ajustam, e palavras usadas em contextos parecidos acabam com vetores próximos."],
         "x": "Modelos de linguagem transformam cada palavra (token) num vetor com centenas de coordenadas. A distância entre os vetores reflete a semelhança de sentido."},
        {"k": "conceito", "pergunta": r"O que acontece com a seta quando você multiplica o vetor por $-1$?",
         "opcoes": ["Inverte o sentido e mantém o tamanho", "Fica igual", "Vira o vetor zero", "Gira 90°"],
         "correta": 0,
         "porques": ["", "Cada coordenada troca de sinal, então o vetor muda (a não ser que seja o vetor zero).", "Vira zero quem é multiplicado por 0, e não por −1.", r"Girar 90° troca as coordenadas de lugar, como $(3, 1) \to (-1, 3)$. Multiplicar por −1 só troca os sinais."],
         "passos": [r"Multiplicar por −1 troca o sinal de cada coordenada: $(3, 1) \to (-3, -1)$.",
                    r"O comprimento não muda: $\sqrt{3^2 + 1^2} = \sqrt{(-3)^2 + (-1)^2}$.",
                    "A seta fica na mesma reta, apontando para o lado oposto (como um giro de 180°)."],
         "x": "Multiplicar um vetor por um número k estica a seta |k| vezes; se k é negativo, ela também inverte o sentido. Com k = −1, só inverte."},
        {"k": "conceito", "pergunta": r"Em $v = (4, 7, 1)$, quanto vale $v_2$?",
         "opcoes": [r"$7$, a 2ª coordenada", r"$(16, 49, 1)$, o vetor ao quadrado", r"$(8, 14, 2)$, o dobro de $v$", r"$4$, a 1ª coordenada"],
         "correta": 0,
         "porques": ["", "O índice embaixo indica a posição, e não uma potência: $v_2$ não é o vetor ao quadrado.", "O 2 embaixo não multiplica: indica a 2ª coordenada.", "Essa é $v_1$. Na notação matemática, a contagem começa do 1: $v_2$ é a 2ª coordenada."],
         "passos": ["O índice embaixo, como em $v_i$, diz a posição da coordenada, contando a partir de 1.",
                    "Em $v = (4, 7, 1)$: $v_1 = 4$, $v_2 = 7$ e $v_3 = 1$.",
                    "No Python, que conta a partir do zero, a mesma coordenada é <code>v[1]</code>."],
         "x": "Em textos de matemática, $v_i$ é a i-ésima coordenada, contando do 1. No código, a mesma posição tem índice i − 1: essa diferença de um é uma fonte clássica de erros ao traduzir fórmulas."},
    ],

    "Combinações lineares, espaço gerado (span) e bases": [
        conta("combcoef"), conta("base2"), conta("vcomb"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[1, 2],
                          [2, 4]])
            print(np.linalg.matrix_rank(A))
         '''),
         "opcoes": ["1", "2", "0", "4"],
         "correta": 0,
         "porques": ["", "Ter 2 colunas não garante posto 2: a 2ª coluna é o dobro da 1ª, então só há uma direção independente.", "Posto 0 só tem a matriz toda de zeros. Aqui há uma direção de verdade.", "O posto não passa do número de colunas (2) nem do de linhas (2); 4 é o número de entradas."],
         "passos": ["Colunas: (1, 2) e (2, 4).",
                    "A 2ª é o dobro da 1ª: (2, 4) = 2·(1, 2). As duas apontam na mesma direção.",
                    "Só uma coluna é independente: posto <code>1</code>."],
         "x": "O posto conta as direções independentes das colunas: é a dimensão do espaço que a matriz alcança. Colunas repetidas ou proporcionais não aumentam o posto."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            v1 = np.array([1, 0])
            v2 = np.array([0, 1])
            print(3 * v1 + 2 * v2)
         '''),
         "opcoes": ["[3 2]", "[2 3]", "5", "[3 0]"],
         "correta": 0,
         "porques": ["", "Os coeficientes trocaram de lugar: o 3 multiplica v1 = (1, 0), que mexe só na 1ª coordenada.", "O 5 seria a soma dos coeficientes. A combinação linear devolve um vetor.", "Faltou somar o 2·v2 = (0, 2)."],
         "passos": ["3·v1 = 3·(1, 0) = (3, 0).",
                    "2·v2 = 2·(0, 1) = (0, 2).",
                    "Somando: (3, 0) + (0, 2) = <code>[3 2]</code>."],
         "x": "Com a base padrão, (1, 0) e (0, 1), os coeficientes da combinação linear são as próprias coordenadas do vetor. Em outra base, os mesmos coeficientes levariam a outro ponto."},
        {"k": "conceito", "tema": "Span de dois vetores não paralelos no R²", "pergunta": r"O espaço gerado (span) por dois vetores não paralelos do $\mathbb{R}^2$ é…",
         "opcoes": ["o plano inteiro", "uma reta", "só os dois vetores", "um ponto"],
         "correta": 0,
         "porques": ["", "Uma reta é o span de um vetor só (ou de vetores paralelos). Com duas direções diferentes, dá para sair da reta.", "O span inclui todas as combinações dos dois, e não só eles: são infinitos vetores.", "Um ponto (a origem) é o span só do vetor zero."],
         "passos": ["O span é o conjunto de todas as combinações a·u + b·v.",
                    "Com u e v não paralelos, a·u anda numa direção, e b·v anda em outra.",
                    "Ajustando a e b, dá para chegar a qualquer ponto do plano: o span é o plano inteiro."],
         "x": "Com duas direções diferentes, combinando as duas dá para chegar a qualquer ponto do plano."},
        {"k": "conceito", "pergunta": r"O span de $(1, 2)$ e $(2, 4)$ é…",
         "opcoes": ["uma reta, porque um vetor é o dobro do outro", "o plano inteiro", "dois pontos", "vazio"],
         "correta": 0,
         "porques": ["", "Para gerar o plano, são precisas duas direções diferentes. Aqui (2, 4) = 2·(1, 2): é a mesma direção.", "O span tem infinitos pontos: todos os múltiplos de (1, 2).", "O span nunca é vazio: contém pelo menos o vetor zero."],
         "passos": ["(2, 4) = 2·(1, 2): os dois vetores são paralelos.",
                    "Qualquer combinação dá $a(1, 2) + b(2, 4) = (a + 2b)(1, 2)$, um múltiplo de $(1, 2)$.",
                    "Os múltiplos de um vetor formam uma reta que passa pela origem."],
         "x": "Vetores paralelos apontam na mesma direção: qualquer combinação deles fica na mesma reta."},
        {"k": "conceito", "tema": "Quantos vetores tem uma base do R³", "pergunta": r"Quantos vetores tem uma base do $\mathbb{R}^3$?",
         "opcoes": ["3", "2", "6", "Quantos você quiser"],
         "correta": 0,
         "porques": ["", "Dois vetores geram no máximo um plano: falta uma direção para cobrir o espaço 3D.", "Seis vetores no R³ são sempre dependentes: sobram vetores, e uma base não pode ter sobra.", "Uma base tem exatamente tantos vetores quanto a dimensão: menos não geram tudo, e mais deixam de ser independentes."],
         "passos": ["Uma base precisa gerar o espaço todo e ter vetores independentes (nenhum sobrando).",
                    "No R³ há 3 direções independentes, como x, y e z.",
                    "Por isso toda base do R³ tem exatamente 3 vetores, como (1, 0, 0), (0, 1, 0) e (0, 0, 1)."],
         "x": r"A base é o conjunto mínimo que gera o espaço todo. No $\mathbb{R}^n$, ela tem exatamente $n$ vetores independentes."},
        {"k": "conceito", "tema": "Três vetores no R² podem ser LI?", "pergunta": r"Três vetores do $\mathbb{R}^2$ podem ser linearmente independentes?",
         "opcoes": ["Não: no plano cabem no máximo 2; o 3º sempre é combinação dos outros", "Sim, se forem diferentes", "Sim, se nenhum for o vetor zero", "Depende do tamanho deles"],
         "correta": 0,
         "porques": ["", "Ser diferentes não basta: (1, 0), (0, 1) e (1, 1) são diferentes, mas (1, 1) = (1, 0) + (0, 1).", "Mesmo sem o vetor zero, o terceiro sempre se escreve com os outros dois.", "O tamanho não muda nada: independência é sobre direções."],
         "passos": ["No R², dois vetores independentes já geram o plano inteiro.",
                    "Qualquer terceiro vetor está no plano, então é uma combinação dos dois primeiros.",
                    "Logo os três são dependentes: no R² cabem no máximo 2 vetores independentes."],
         "x": "Dois vetores independentes já geram o plano todo, então qualquer terceiro pode ser escrito com eles."},
        {"k": "conceito", "pergunta": "O que o posto (rank) de uma matriz diz?",
         "opcoes": ["Quantas colunas são de fato independentes, ou seja, a dimensão do que elas geram", "Quantas linhas ela tem", "O maior número da matriz", "Se ela é quadrada"],
         "correta": 0,
         "porques": ["", "O número de linhas é o tamanho, e não o posto: linhas repetidas ou proporcionais não contam.", "O posto não depende do tamanho dos números, e sim das direções independentes.", "Matrizes retangulares também têm posto; ele não diz se a matriz é quadrada."],
         "passos": ["Olhe as colunas como vetores.",
                    "Descarte as que são combinação das outras: as que sobram são as independentes.",
                    "O posto é quantas sobram, a dimensão do espaço que as colunas geram. (Contando as linhas independentes, dá o mesmo número.)"],
         "x": "Uma matriz 3×3 de posto 2 \"achata\" o espaço num plano: uma das direções é combinação das outras."},
    ],

    "Produto escalar (Dot Product) e projeções": [
        conta("dot"), conta("dot", dim=4), conta("dotang"), conta("projesc"), conta("ortok"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([2, 1])
            w = np.array([3, 4])
            print(v @ w, v * w)
         '''),
         "opcoes": ["10 [6 4]", "[6 4] 10", "10 10", "10 [5 5]"],
         "correta": 0,
         "porques": ["", "A ordem está trocada: o primeiro valor é <code>v @ w</code>, o produto escalar (10), e o segundo, <code>v * w</code>.", "<code>v * w</code> não soma: multiplica posição por posição e devolve um vetor.", "Posição por posição é multiplicação: 2·3 = 6 e 1·4 = 4, e não somas."],
         "passos": ["<code>v @ w</code>: multiplica par a par e soma, 2·3 + 1·4 = 10.",
                    "<code>v * w</code>: multiplica par a par sem somar, (2·3, 1·4) = <code>[6 4]</code>.",
                    "O print mostra os dois: <code>10 [6 4]</code>."],
         "x": "No NumPy, <code>@</code> é o produto escalar (ou de matrizes), e <code>*</code> é o produto posição por posição. Confundir os dois é um dos erros mais comuns ao traduzir fórmulas para código."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            u = np.array([1, 2, -1])
            w = np.array([2, -1, 0])
            print(np.dot(u, w))
         '''),
         "opcoes": ["0", "4", "[ 2 -2  0]", "-1"],
         "correta": 0,
         "porques": ["", "Somou os produtos sem os sinais: 2 + 2 + 0 = 4. O 2·(−1) é −2.", "Esse é o produto posição por posição, <code>u * w</code>. O <code>np.dot</code> ainda soma: 2 − 2 + 0 = 0.", "Errou um dos produtos: 1·2 + 2·(−1) + (−1)·0 = 2 − 2 + 0 = 0."],
         "passos": ["Produtos par a par: 1·2 = 2, 2·(−1) = −2 e (−1)·0 = 0.",
                    "Soma: 2 − 2 + 0 = <code>0</code>."],
         "x": "Produto escalar zero significa vetores perpendiculares: nenhum dos dois tem componente na direção do outro. É o teste algébrico de ortogonalidade."},
        {"k": "conceito", "pergunta": "O resultado de um produto escalar é…",
         "opcoes": ["um número", "um vetor do mesmo tamanho", "uma matriz", "um ângulo em graus"],
         "correta": 0,
         "porques": ["", "Um vetor do mesmo tamanho é o produto posição por posição (Hadamard). O escalar ainda soma tudo.", "Uma matriz sairia do produto externo, uma coluna vezes uma linha.", "O produto escalar ajuda a achar o ângulo (pelo cosseno), mas o resultado em si é um número, e não um ângulo."],
         "passos": ["Multiplique as coordenadas par a par: sai um vetor de produtos.",
                    "Some esses produtos: sobra um número só.",
                    r"Por isso o nome produto <b>escalar</b>: $u \cdot v = \sum_i u_i v_i$ é um escalar, ou seja, um número."],
         "x": "Multiplica par a par e <b>soma tudo</b>: sobra um número só. Por isso ele também se chama produto interno."},
        {"k": "conceito", "tema": "O papel do produto escalar no neurônio", "pergunta": r"Um neurônio calcula $w \cdot x + b$. O que o produto escalar $w \cdot x$ faz aí?",
         "opcoes": ["Soma cada entrada multiplicada pelo seu peso", "Escolhe a maior entrada", "Ordena as entradas", "Conta quantas entradas há"],
         "correta": 0,
         "porques": ["", "Escolher a maior entrada é o max (como no max pooling). O produto escalar combina todas.", "Nada é ordenado: cada entrada é multiplicada pelo seu peso.", "Contar entradas não usa os pesos."],
         "passos": [r"$w \cdot x = w_1 x_1 + w_2 x_2 + \dots + w_n x_n$.",
                    "Cada entrada é multiplicada pelo seu peso: com peso grande, a entrada importa muito; com peso negativo, ela puxa o resultado para baixo.",
                    "A soma desses termos, mais o viés, é o que vai para a função de ativação."],
         "x": r"$w \cdot x = w_1 x_1 + w_2 x_2 + \dots$: cada entrada pesa o quanto o peso dela manda. O neurônio inteiro é essa soma, mais o viés, passando pela ativação."},
        {"k": "conceito", "tema": "Produto escalar de um vetor com ele mesmo", "pergunta": r"O produto escalar de um vetor com ele mesmo, $u \cdot u$, é igual a…",
         "opcoes": [r"$\lVert u \rVert^2$, o comprimento ao quadrado", r"$1$", r"$0$", r"$2u$"],
         "correta": 0,
         "porques": ["", "Só dá 1 se u tiver comprimento 1 (um vetor unitário).", "Só dá 0 para o vetor zero: os termos são quadrados, nunca negativos.", "O produto escalar devolve um número, e não um vetor como $2u$."],
         "passos": [r"$u \cdot u = u_1 u_1 + u_2 u_2 + \dots = u_1^2 + u_2^2 + \dots$",
                    r"Essa soma de quadrados é a norma L2 ao quadrado: $\lVert u \rVert^2$.",
                    r"Exemplo: $(3, 4) \cdot (3, 4) = 9 + 16 = 25 = 5^2$."],
         "x": r"$u \cdot u = u_1^2 + u_2^2 + \dots$, que é a norma L2 ao quadrado. Por isso $\lVert u \rVert = \sqrt{u \cdot u}$."},
    ],

    "Norma de vetores (L1, L2 Euclidiana) e distâncias": [
        conta("l2"), conta("l1"), conta("dist2"), conta("manh"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([3, -4])
            print(np.linalg.norm(v), np.linalg.norm(v, 1))
         '''),
         "opcoes": ["5.0 7.0", "5 7", "7.0 5.0", "-1.0 7.0"],
         "correta": 0,
         "porques": ["", "<code>np.linalg.norm</code> devolve sempre float, mesmo com entradas inteiras: 5.0 e 7.0.", "A ordem está trocada: sem o 2º argumento é a L2 (5.0); com 1, a L1 (7.0).", "Normas nunca são negativas: a L2 eleva ao quadrado, e a L1 usa módulos."],
         "passos": ["<code>norm(v)</code>, sem o 2º argumento, é a L2: √(3² + (−4)²) = √25 = 5.0.",
                    "<code>norm(v, 1)</code> é a L1: |3| + |−4| = 7.0.",
                    "Os dois saem como float: <code>5.0 7.0</code>."],
         "x": "A norma L2 é o comprimento em linha reta (Pitágoras); a L1 soma os módulos. O <code>np.linalg.norm</code> calcula as duas, mudando só o argumento <code>ord</code>."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.array([1, 1])
            b = np.array([4, 5])
            print(np.abs(b - a).sum(), np.linalg.norm(b - a))
         '''),
         "opcoes": ["7 5.0", "5.0 7", "7 7.0", "9 5.0"],
         "correta": 0,
         "porques": ["", "A ordem está trocada: a primeira conta é a Manhattan (7), e a segunda, a euclidiana (5.0).", "A segunda é a euclidiana, em linha reta: √(9 + 16) = 5.0, e não 7.", "As diferenças são 3 e 4, que somam 7. O 9 seria 4 + 5, as coordenadas de b sem subtrair a."],
         "passos": ["Diferença: b − a = (4 − 1, 5 − 1) = (3, 4).",
                    "Manhattan: |3| + |4| = <code>7</code> (inteiro, porque o array é de inteiros).",
                    "Euclidiana: √(9 + 16) = <code>5.0</code> (float, por causa da raiz)."],
         "x": "As duas distâncias partem do mesmo vetor diferença, b − a: a Manhattan soma os módulos das coordenadas, e a euclidiana tira a raiz da soma dos quadrados."},
        {"k": "conceito", "pergunta": "Qual regularização tende a zerar pesos, deixando o modelo esparso?",
         "opcoes": ["L1 (Lasso)", "L2 (Ridge)", "Nenhuma das duas", "As duas zeram igual"],
         "correta": 0,
         "porques": ["", "A L2 encolhe os pesos, mas quase nunca os leva exatamente a zero: o empurrão dela some perto do zero.", "A L1 zera pesos, sim: é por isso que ela é usada para selecionar atributos.", "Não zeram igual: a L2 só encolhe, e a L1 corta."],
         "passos": [r"A penalidade L1 é $\lambda \sum |w_i|$: a derivada dela é $\pm\lambda$, um empurrão do mesmo tamanho até o peso chegar a zero.",
                    r"A L2 é $\lambda \sum w_i^2$: a derivada, $2\lambda w_i$, encolhe junto com o peso, e o empurrão quase some perto do zero.",
                    "Por isso a L1 zera os pesos pouco úteis (modelo esparso), e a L2 só os deixa pequenos."],
         "x": "A L1 tem bicos (o losango) e empurra pesos pouco úteis para exatamente zero. A L2 só encolhe os pesos, sem zerar."},
        {"k": "conceito", "pergunta": "Num táxi andando por quadras, a distância percorrida entre dois pontos é a…",
         "opcoes": ["Distância Manhattan (L1)", "Distância euclidiana (L2)", "Distância do máximo (L∞)", "Similaridade de cosseno"],
         "correta": 0,
         "porques": ["", "A euclidiana corta em diagonal, em linha reta, o que o táxi não pode fazer.", "A L∞ olha só o maior deslocamento num eixo; o táxi percorre os dois.", "O cosseno compara direções e não mede distância percorrida."],
         "passos": ["O táxi só anda pelas ruas, paralelas aos eixos.",
                    "Para ir de (0, 0) a (3, 4), ele anda 3 quadras num eixo e 4 no outro.",
                    "Total: 3 + 4 = 7, a soma dos deslocamentos em cada eixo. É a distância L1."],
         "x": "Pelas quadras não dá para cortar caminho em diagonal: soma-se o que se anda em cada eixo."},
        {"k": "conceito", "pergunta": r"A norma L∞ (do máximo) de $(2, -7, 5)$ é…",
         "opcoes": [r"$7$", r"$5$", r"$14$", r"$-7$"],
         "correta": 0,
         "porques": ["", "O 5 é o maior valor com sinal, mas a L∞ usa módulos: |−7| = 7 é maior.", "14 é a soma dos módulos, a norma L1.", "Normas nunca são negativas: a L∞ usa o módulo, 7."],
         "passos": ["Tire o módulo de cada coordenada: 2, 7 e 5.",
                    "A L∞ é o maior deles: 7."],
         "x": "A norma L∞ (do máximo) mede o vetor pela sua maior coordenada em módulo. Ela aparece, por exemplo, para limitar o quanto cada pixel pode mudar num ataque adversarial."},
        {"k": "conceito", "pergunta": "Um vetor unitário tem norma L2 igual a…",
         "opcoes": [r"$1$", r"$0$", "o número de coordenadas", "depende das coordenadas"],
         "correta": 0,
         "porques": ["", "Norma 0 só tem o vetor zero, que não aponta para lugar nenhum.", "O número de coordenadas é a dimensão; o comprimento de um vetor unitário é sempre 1.", "Unitário quer dizer exatamente isto: comprimento 1, quaisquer que sejam as coordenadas."],
         "passos": ["Unitário significa de comprimento 1.",
                    r"Exemplo: $(0{,}6;\ 0{,}8)$ tem norma $\sqrt{0{,}36 + 0{,}64} = 1$.",
                    r"Qualquer vetor não nulo vira unitário se for dividido pela própria norma: $v / \lVert v \rVert$."],
         "x": r"Unitário é ter comprimento 1. Para normalizar um vetor, divida-o pela própria norma: $v / \lVert v \rVert$."},
    ],

    "Ângulo entre vetores e Similaridade de Cosseno": [
        conta("cos"), conta("cosesp"), conta("angesp"), conta("dotang"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.array([3.0, 4.0])
            b = np.array([6.0, 8.0])
            cos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
            print(round(cos, 2))
         '''),
         "opcoes": ["1.0", "0.5", "50.0", "2.0"],
         "correta": 0,
         "porques": ["", "0,5 seria um ângulo de 60°. Aqui b = 2a: mesma direção, ângulo 0.", "50 é só o produto escalar a·b: falta dividir pelas normas, 5·10 = 50.", "2 é a razão entre os tamanhos. O cosseno não depende do tamanho e nunca passa de 1."],
         "passos": ["Produto escalar: a·b = 3·6 + 4·8 = 50.",
                    "Normas: ‖a‖ = 5 e ‖b‖ = 10, cujo produto é 50.",
                    "Cosseno: 50 / 50 = <code>1.0</code>."],
         "x": "A similaridade de cosseno compara só a direção: multiplicar um vetor por um número positivo não muda o cosseno. Vetores na mesma direção têm cosseno 1."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.array([1, 0])
            b = np.array([0, 5])
            print(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
         '''),
         "opcoes": ["0.0", "5.0", "1.0", "nan"],
         "correta": 0,
         "porques": ["", "5 é o produto das normas (1·5). O produto escalar, no numerador, é 0.", "Cosseno 1 é mesma direção. Aqui um vetor está no eixo x, e o outro, no eixo y.", "Daria nan (0/0) só se algum vetor fosse zero. As normas aqui são 1 e 5."],
         "passos": ["Produto escalar: 1·0 + 0·5 = 0.",
                    "Normas: 1 e 5. Divisão: 0 / 5 = <code>0.0</code>."],
         "x": "Cosseno 0 significa vetores perpendiculares (90°). Em embeddings, cosseno perto de 0 indica textos sem relação de sentido."},
        {"k": "conceito", "pergunta": "Por que a busca semântica (como no RAG) costuma usar o cosseno, e não o produto escalar puro?",
         "opcoes": ["Porque o cosseno ignora o tamanho dos vetores e compara só a direção", "Porque o cosseno é sempre positivo", "Porque o produto escalar não funciona com textos", "Porque o cosseno dá números inteiros"],
         "correta": 0,
         "porques": ["", "O cosseno pode ser negativo (vai de −1 a 1); essa não é a vantagem dele.", "O produto escalar funciona com qualquer vetor, inclusive embeddings de texto; o problema é que ele mistura tamanho com direção.", "O cosseno é um número real entre −1 e 1, quase nunca inteiro."],
         "passos": [r"O produto escalar é $u \cdot v = \lVert u \rVert \lVert v \rVert \cos\theta$: mistura o tamanho dos vetores com o ângulo.",
                    "Um vetor maior (de um texto mais longo, por exemplo) ganharia pontuação alta sem ter sentido mais parecido.",
                    r"Dividindo pelas normas, sobra só $\cos\theta$: a comparação fica só pela direção, que é o que carrega o sentido."],
         "x": "Um texto longo pode gerar um vetor maior sem ter sentido mais parecido. Dividindo pelas normas, sobra só a direção, que é o que carrega o sentido."},
        {"k": "conceito", "pergunta": "Similaridade de cosseno igual a −1 significa…",
         "opcoes": ["vetores em sentidos opostos", "vetores perpendiculares", "vetores iguais", "que houve erro na conta"],
         "correta": 0,
         "porques": ["", "Perpendiculares têm cosseno 0 (90°).", "Vetores na mesma direção e no mesmo sentido têm cosseno 1.", "−1 é um valor válido: é o menor cosseno possível, o de 180°."],
         "passos": [r"$\cos\theta = -1$ acontece com $\theta = 180°$.",
                    "Um ângulo de 180° quer dizer mesma reta e sentidos contrários, como v e −v."],
         "x": "−1 é o ângulo de 180°: mesma direção, sentidos contrários. 0 é perpendicular e 1 é mesma direção e mesmo sentido."},
        {"k": "conceito", "pergunta": "Se os vetores já têm tamanho 1 (normalizados), a similaridade de cosseno vira…",
         "opcoes": ["o próprio produto escalar", "sempre 1", "a soma das coordenadas", "a distância euclidiana"],
         "correta": 0,
         "porques": ["", "Só dá 1 se os vetores apontarem na mesma direção. Normalizar fixa o tamanho, e não o ângulo.", "A soma das coordenadas não tem relação direta com o ângulo.", r"A distância está ligada ao cosseno ($\lVert u - v \rVert^2 = 2 - 2\cos\theta$), mas não é igual a ele."],
         "passos": [r"$\cos\theta = \dfrac{u \cdot v}{\lVert u \rVert \lVert v \rVert}$.",
                    r"Com $\lVert u \rVert = \lVert v \rVert = 1$, o denominador vale 1.",
                    r"Sobra $\cos\theta = u \cdot v$: o próprio produto escalar."],
         "x": "Normalizando os embeddings uma vez, na hora de guardar, cada busca vira um simples produto escalar, que é mais barato. Por isso muitos bancos de vetores fazem isso."},
        {"k": "conceito", "pergunta": "Que valores a similaridade de cosseno pode ter?",
         "opcoes": ["De −1 a 1", "De 0 a 1", "De 0 a 180", "Qualquer número"],
         "correta": 0,
         "porques": ["", "De 0 a 1 só quando os vetores não têm coordenadas negativas. Em geral, o cosseno chega a −1.", "De 0 a 180 é a faixa do ângulo, em graus, e não do cosseno.", "O cosseno de qualquer ângulo fica entre −1 e 1."],
         "passos": ["A similaridade de cosseno é o cosseno do ângulo entre os vetores.",
                    "O ângulo vai de 0° a 180°, e o cosseno vai de 1 (0°) a −1 (180°), passando por 0 (90°)."],
         "x": "É o cosseno de um ângulo, então fica entre −1 e 1. (Com vetores só de números positivos, fica entre 0 e 1.)"},
    ],

    "Matrizes como transformações lineares no espaço": [
        conta("matvec"), conta("matvec", dim=3), conta("matcol"), conta("transf"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[2, 0],
                          [0, 3]])
            x = np.array([1, 1])
            print(A @ x)
         '''),
         "opcoes": ["[2 3]", "[2 0]", "5", "[1 1]"],
         "correta": 0,
         "porques": ["", "Esse é só o efeito na 1ª coordenada; a 2ª linha, (0, 3), também multiplica x: 0·1 + 3·1 = 3.", "O resultado de matriz vezes vetor é um vetor, e não a soma 2 + 3.", "A matriz não é a identidade: ela estica x por 2 e y por 3."],
         "passos": ["1ª coordenada: linha (2, 0) com (1, 1), 2·1 + 0·1 = 2.",
                    "2ª coordenada: linha (0, 3) com (1, 1), 0·1 + 3·1 = 3.",
                    "Resultado: <code>[2 3]</code>."],
         "x": "Uma matriz diagonal estica (ou encolhe) cada eixo separadamente: o número da diagonal é o fator de cada eixo."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            C = np.array([[1, 2],
                          [0, 1]])
            print(C @ np.array([0, 1]))
         '''),
         "opcoes": ["[2 1]", "[0 1]", "[1 0]", "[1 2]"],
         "correta": 0,
         "porques": ["", "O vetor mudou: C não é a identidade, e a 2ª coluna dela é (2, 1).", "(1, 0) é a 1ª coluna de C, para onde vai o vetor (1, 0).", "(1, 2) é a 1ª linha de C. Multiplicar por (0, 1) pega a 2ª coluna."],
         "passos": ["1ª coordenada: linha (1, 2) com (0, 1), 1·0 + 2·1 = 2.",
                    "2ª coordenada: linha (0, 1) com (0, 1), 0·0 + 1·1 = 1.",
                    "Resultado: <code>[2 1]</code>, a 2ª coluna de C."],
         "x": "Multiplicar uma matriz pelo vetor (0, 1) devolve a 2ª coluna dela: as colunas mostram para onde vão os eixos. Aqui o eixo y tomba para o lado, num cisalhamento."},
        {"k": "conceito", "pergunta": "O que as colunas de uma matriz 2×2 mostram?",
         "opcoes": [r"Para onde vão os vetores $(1, 0)$ e $(0, 1)$", "As coordenadas dos pontos de um gráfico", "A soma das linhas", "Nada: só a matriz inteira tem significado"],
         "correta": 0,
         "porques": ["", "As colunas não são pontos de um gráfico: são as imagens dos vetores da base.", "A soma das linhas não aparece nas colunas.", "Cada coluna tem um significado próprio: é a imagem de um eixo."],
         "passos": [r"Calcule $A \cdot (1, 0)$: o resultado é a 1ª coluna de A.",
                    r"Calcule $A \cdot (0, 1)$: o resultado é a 2ª coluna de A.",
                    "Como $(x, y) = x(1, 0) + y(0, 1)$, a imagem de qualquer ponto é $x$ vezes a 1ª coluna mais $y$ vezes a 2ª."],
         "x": "A 1ª coluna é onde o eixo x vai parar e a 2ª, onde vai o eixo y. Sabendo isso, você sabe onde vai qualquer ponto."},
        {"k": "conceito", "pergunta": "Numa transformação linear, o que acontece com a origem?",
         "opcoes": [r"Fica no lugar: $A \cdot 0 = 0$", "Vai para o ponto (1, 1)", "Some", "Depende da matriz"],
         "correta": 0,
         "porques": ["", "Nenhuma matriz leva o zero para (1, 1): qualquer matriz vezes o vetor zero dá zero.", "A origem não some: vai para ela mesma.", "Não depende: para qualquer matriz A, A·0 = 0."],
         "passos": [r"Cada coordenada de $A \cdot 0$ é uma linha de A vezes o vetor zero: tudo vezes zero.",
                    r"Então $A \cdot 0 = 0$ para qualquer matriz.",
                    "Para mover a origem, é preciso somar algo à parte, como o viés b em Wx + b."],
         "x": "Qualquer matriz vezes o vetor zero dá zero. Por isso, para deslocar (transladar), as redes neurais somam um viés à parte."},
        {"k": "conceito", "pergunta": "Uma camada densa de rede neural, sem a função de ativação, faz o quê com a entrada?",
         "opcoes": ["Uma transformação linear (matriz vezes vetor) mais um deslocamento, o viés", "Ordena os números", "Arredonda os valores", "Nada: só repassa a entrada"],
         "correta": 0,
         "porques": ["", "A camada não ordena nada: multiplica pelos pesos e soma o viés.", "Não há arredondamento: a saída é Wx + b, com números reais.", "Ela muda a entrada, sim: multiplica por W (que estica, gira e mistura) e soma b."],
         "passos": ["Uma camada densa guarda uma matriz de pesos W e um vetor de vieses b.",
                    "Para uma entrada x, ela calcula Wx (transformação linear) e soma b (deslocamento).",
                    "Só depois vem a ativação. Sem ela, várias camadas seguidas equivaleriam a uma só."],
         "x": r"$y = Wx + b$. A ativação, depois, é o que deixa a rede aprender curvas, e não só transformações lineares."},
        {"k": "conceito", "pergunta": "O que acontece com as retas numa transformação linear?",
         "opcoes": ["Continuam retas, e retas paralelas continuam paralelas", "Viram curvas", "Viram pontos", "Ficam todas paralelas ao eixo x"],
         "correta": 0,
         "porques": ["", "Transformações lineares nunca curvam retas; quem curva são funções não lineares, como as ativações.", "Uma reta só vira ponto se a matriz achatar justamente a direção dela; em geral, continua reta.", "Cada reta vai para onde a matriz manda; elas não ficam todas paralelas ao eixo x."],
         "passos": [r"Uma reta é $p + t\,d$: um ponto mais os múltiplos de uma direção.",
                    r"A transformação a leva em $Ap + t\,Ad$: de novo um ponto mais os múltiplos de uma direção, ou seja, uma reta.",
                    "Retas paralelas têm a mesma direção d, e depois da transformação todas têm a direção Ad: continuam paralelas."],
         "x": "Transformações lineares podem girar, esticar, espelhar e cisalhar, mas a malha quadriculada continua de linhas retas e igualmente espaçadas."},
    ],

    "Multiplicação de matrizes (Dot product vs. Hadamard elemento a elemento)": [
        conta("matmulij"), conta("matmulij", dim=3), conta("matmul2"), conta("hada"), conta("forma"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[1, 2],
                          [3, 4]])
            B = np.array([[2, 0],
                          [1, 2]])
            print(A * B)
         '''),
         "opcoes": ["[[2 0]\n [3 8]]", "[[ 4  4]\n [10  8]]", "[[2 0]\n [1 2]]", "ValueError"],
         "correta": 0,
         "porques": ["", "Esse seria <code>A @ B</code>, o produto de matrizes. O <code>*</code> multiplica posição por posição.", "Essa é a própria B. O <code>*</code> multiplica cada posição de A pela mesma posição de B.", "Matrizes do mesmo shape podem ser multiplicadas posição por posição sem erro."],
         "passos": ["<code>*</code> multiplica cada posição pela mesma posição: 1·2 = 2, 2·0 = 0, 3·1 = 3 e 4·2 = 8.",
                    "Resultado: <code>[[2 0] [3 8]]</code>."],
         "x": "No NumPy, <code>*</code> é o produto de Hadamard (posição por posição), e <code>@</code> é o produto de matrizes. Os dois aparecem em redes neurais: o <code>@</code> nas camadas, e o <code>*</code> em máscaras e portas, como as da LSTM."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.ones((2, 3))
            B = np.ones((3, 4))
            print((A @ B).shape)
         '''),
         "opcoes": ["(2, 4)", "(3, 3)", "(2, 3)", "ValueError"],
         "correta": 0,
         "porques": ["", "(3, 3) junta as dimensões de dentro, que são justamente as que somem. Ficam as de fora: 2 e 4.", "(2, 3) é o shape de A, antes da multiplicação.", "As dimensões de dentro (3 e 3) batem, então a multiplicação é válida."],
         "passos": ["A é (2, 3) e B é (3, 4).",
                    "As dimensões de dentro, 3 e 3, precisam ser iguais (e são) e somem.",
                    "Ficam as de fora: <code>(2, 4)</code>."],
         "x": "A regra dos shapes: (m, n) @ (n, p) = (m, p). Conferir os shapes antes de multiplicar evita a maioria dos erros em código de redes neurais."},
        {"k": "conceito", "pergunta": r"Em geral, $AB$ e $BA$…",
         "opcoes": ["são diferentes: a ordem importa", "são sempre iguais", "só diferem no sinal", "são iguais se as matrizes forem quadradas"],
         "correta": 0,
         "porques": ["", r"Não são: com $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ e $B = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, $AB$ e $BA$ dão matrizes diferentes.", "A diferença não é só de sinal: em geral, os números mudam completamente.", "Ser quadradas não basta: até matrizes 2×2 simples dão AB ≠ BA."],
         "passos": ["Multiplicar matrizes é compor transformações: AB aplica primeiro B e depois A.",
                    "Trocar a ordem troca qual transformação vem primeiro.",
                    "Exemplo: girar 90° e depois esticar o eixo x dá um resultado diferente de esticar o eixo x e depois girar."],
         "x": "Multiplicar matrizes é compor transformações, e a ordem muda o resultado (girar e depois esticar não é o mesmo que esticar e depois girar)."},
        {"k": "conceito", "pergunta": "O elemento da linha i, coluna j, de AB é…",
         "opcoes": ["o produto escalar da linha i de A com a coluna j de B", "A[i][j] vezes B[i][j]", "a soma da linha i de A", "o produto escalar da linha i de A com a linha j de B"],
         "correta": 0,
         "porques": ["", "Multiplicar a mesma posição das duas matrizes é o produto de Hadamard, outra operação.", "A soma da linha não usa B, e o elemento de AB depende das duas matrizes.", "Usa a coluna j de B, e não a linha: a linha de A percorre a coluna de B."],
         "passos": [r"$(AB)_{ij} = \sum_k A_{ik} B_{kj}$.",
                    "O índice k percorre, ao mesmo tempo, a linha i de A e a coluna j de B.",
                    "Ou seja: é o produto escalar da linha i de A com a coluna j de B."],
         "x": "Linha de A com coluna de B, sempre. Multiplicar posição por posição é o produto de Hadamard, outra operação."},
        {"k": "conceito", "pergunta": "Um lote X de shape (32, 784), com 32 imagens de 784 pixels, passa por pesos W de shape (784, 128). O que é cada linha de <code>X @ W</code>?",
         "opcoes": ["As 128 saídas da camada para uma das 32 imagens", "Um pixel de cada imagem", "Os 784 pesos de um neurônio", "A média das 32 imagens"],
         "correta": 0,
         "porques": ["", "Os pixels estão em X. Depois da multiplicação, cada linha guarda as 128 saídas da camada.", "Os pesos de um neurônio são uma coluna de W. O resultado não guarda pesos, e sim saídas.", "Nada vira média: cada imagem continua na sua linha."],
         "passos": ["Shapes: (32, 784) @ (784, 128) = (32, 128).",
                    "A linha i do resultado é a linha i de X (a imagem i) vezes W.",
                    "Cada uma das 128 colunas é um neurônio: a linha i tem as 128 saídas da camada para a imagem i."],
         "x": "O resultado tem shape (32, 128): uma linha por imagem, com as 128 saídas da camada. Um único <code>@</code> processa o lote inteiro de uma vez."},
    ],

    "Sistemas de equações lineares e determinantes": [
        conta("det2"), conta("det3"), conta("sist2"), conta("detarea"), conta("detsing"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[3.0, 1.0],
                          [2.0, 4.0]])
            b = np.array([9.0, 16.0])
            print(np.linalg.solve(A, b))
         '''),
         "opcoes": ["[2. 3.]", "[3. 2.]", "[ 9. 16.]", "10.0"],
         "correta": 0,
         "porques": ["", "As incógnitas estão trocadas: com x = 3 e y = 2, a 1ª equação daria 3·3 + 2 = 11, e não 9.", "Esse é o próprio b. O <code>solve</code> devolve o x que satisfaz A x = b.", "O resultado é um vetor com uma incógnita por coordenada, e não um número só."],
         "passos": ["O sistema é 3x + y = 9 e 2x + 4y = 16.",
                    "Da 1ª, y = 9 − 3x. Na 2ª: 2x + 4(9 − 3x) = 16, então −10x = −20 e x = 2; daí y = 3.",
                    "O <code>solve</code> devolve o vetor de floats <code>[2. 3.]</code>. Confira: 3·2 + 3 = 9 e 2·2 + 4·3 = 16."],
         "x": "Um sistema linear Ax = b pergunta que combinação das colunas de A dá b. O <code>np.linalg.solve</code> encontra essa combinação quando ela é única (det ≠ 0)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[2.0, 4.0],
                          [1.0, 2.0]])
            print(round(np.linalg.det(A), 2))
         '''),
         "opcoes": ["0.0", "8.0", "4.0", "LinAlgError"],
         "correta": 0,
         "porques": ["", "Somou os produtos: 2·2 + 4·1 = 8. O determinante subtrai: 2·2 − 4·1.", "4 é só o produto da diagonal principal (2·2). Falta subtrair 4·1.", "Calcular o determinante nunca dá erro, mesmo quando ele é zero; o erro aparece ao tentar inverter."],
         "passos": ["det = 2·2 − 4·1 = 4 − 4 = 0.",
                    "O NumPy calcula por fatoração e pode deixar um resíduo minúsculo; o <code>round(…, 2)</code> mostra <code>0.0</code>."],
         "x": "Determinante zero indica linhas (e colunas) dependentes: aqui a 1ª linha é o dobro da 2ª. A matriz é singular, sem inversa."},
        {"k": "conceito", "tema": "Sistema com determinante zero", "pergunta": r"Se $\det A = 0$, o sistema $Ax = b$…",
         "opcoes": ["não tem solução única: ou não tem nenhuma, ou tem infinitas", "tem sempre a solução x = 0", "tem exatamente uma solução", "só tem solução se b = 0"],
         "correta": 0,
         "porques": ["", "x = 0 só resolve quando b = 0. Para outros b, pode não haver solução.", "Solução única exige det ≠ 0.", "Pode ter solução com b ≠ 0, desde que b esteja no espaço que A alcança (e aí são infinitas)."],
         "passos": ["det A = 0 significa que A achata o espaço: as colunas não geram tudo.",
                    "Se b está fora do que as colunas geram, nenhuma combinação chega nele: nenhuma solução.",
                    "Se b está dentro, existe uma direção que A zera, e somar qualquer múltiplo dela a uma solução dá outra: infinitas soluções."],
         "x": "Determinante zero quer dizer que a transformação achata o espaço (perde uma dimensão). Aí, ou b fica fora do que A alcança (nenhuma solução), ou há infinitas."},
        {"k": "conceito", "pergunta": "O que o determinante de uma matriz 2×2 mede?",
         "opcoes": ["Quanto a transformação multiplica as áreas (e o sinal diz se ela espelha)", "A soma da diagonal", "O maior número da matriz", "Quantas linhas ela tem"],
         "correta": 0,
         "porques": ["", "A soma da diagonal é o traço, outra medida da matriz.", "O determinante combina todos os números (ad − bc); não é o maior deles.", "O número de linhas é o tamanho; o determinante mede o efeito da transformação."],
         "passos": ["O quadrado de lados (1, 0) e (0, 1) tem área 1.",
                    "A matriz leva esses lados às suas colunas, (a, c) e (b, d), que formam um paralelogramo.",
                    "A área do paralelogramo é |ad − bc| = |det|; o sinal indica se a figura foi espelhada."],
         "x": "Um quadrado de área 1 vira uma figura de área |det|. Se o det é negativo, a figura também foi espelhada."},
        {"k": "conceito", "pergunta": r"Como fica o sistema $2x + y = 5$, $x - y = 1$ na forma $Ax = b$?",
         "opcoes": [r"$A = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$, $b = (5,\ 1)$", r"$A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $b = (5,\ 1)$",
                    r"$A = \begin{bmatrix} 2 & 1 \\ 5 & 1 \end{bmatrix}$, $b = (1,\ -1)$", r"$A = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$, $b = (1,\ 5)$"],
         "correta": 0,
         "porques": ["", "Faltou o sinal do y na 2ª equação: em x − y, o coeficiente do y é −1.", "Misturou coeficientes com o lado direito: o 5 é o resultado da 1ª equação e vai para b.", "A ordem de b precisa seguir a ordem das equações: 5 da 1ª e 1 da 2ª."],
         "passos": ["1ª equação, 2x + y = 5: linha (2, 1) em A e 5 em b.",
                    "2ª equação, x − y = 1: linha (1, −1) em A (o −y tem coeficiente −1) e 1 em b.",
                    r"Juntando: $A = \begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}$ e $b = (5,\ 1)$."],
         "x": "Cada equação vira uma linha de A, com os coeficientes de x e de y (o −1 de −y conta), e o lado direito vai para b, na mesma ordem."},
    ],

    "Inversa de matriz e pseudoinversa de Moore-Penrose": [
        conta("inv2"), conta("inv2"), conta("invdiag"), conta("axb"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[2.0, 0.0],
                          [0.0, 4.0]])
            print(np.linalg.inv(A) @ A)
         '''),
         "opcoes": ["[[1. 0.]\n [0. 1.]]", "[[0.5  0.  ]\n [0.   0.25]]", "[[ 4.  0.]\n [ 0. 16.]]", "LinAlgError"],
         "correta": 0,
         "porques": ["", "Essa é só a inversa, <code>inv(A)</code>. O código ainda multiplica por A, e o resultado é a identidade.", "Isso seria A @ A, ou A ao quadrado. A inversa desfaz A em vez de repeti-la.", "A tem det = 8 ≠ 0, então tem inversa: nada de erro."],
         "passos": ["A é diagonal, então a inversa inverte cada número da diagonal: $A^{-1}$ tem $0{,}5$ e $0{,}25$ na diagonal.",
                    r"Multiplicando: $0{,}5 \cdot 2 = 1$ e $0{,}25 \cdot 4 = 1$, com zeros fora da diagonal.",
                    "Resultado: a identidade, <code>[[1. 0.] [0. 1.]]</code>."],
         "x": "A inversa desfaz a transformação: $A^{-1}A = I$, a identidade, que não muda nenhum vetor. Para uma matriz diagonal, inverter é só inverter cada número da diagonal."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[1.0, 2.0],
                          [2.0, 4.0]])
            try:
                np.linalg.inv(A)
                print("tem inversa")
            except np.linalg.LinAlgError:
                print("singular")
         '''),
         "opcoes": ["singular", "tem inversa", "[[-2.  1.]\n [ 1. -0.5]]", "(nada aparece)"],
         "correta": 0,
         "porques": ["", "Não tem: det = 1·4 − 2·2 = 0. O <code>inv</code> levanta <code>LinAlgError</code> antes do print.", "O código nunca imprime uma matriz, só um texto. E esta matriz nem tem inversa (det = 0).", "O <code>except</code> captura o erro e imprime <code>singular</code>: alguma coisa aparece."],
         "passos": ["det = 1·4 − 2·2 = 0: a 2ª linha é o dobro da 1ª.",
                    "<code>np.linalg.inv</code> não consegue inverter e levanta <code>LinAlgError</code>; o print de “tem inversa” nem chega a rodar.",
                    "O <code>except</code> captura o erro e imprime <code>singular</code>."],
         "x": "Uma matriz com determinante zero é singular: achata o espaço, e isso não pode ser desfeito. Para esses casos existe a pseudoinversa, <code>np.linalg.pinv</code>, que dá a melhor resposta aproximada."},
        {"k": "conceito", "tema": "Quanto vale A⁻¹A", "pergunta": r"$A^{-1} A$ é igual a…",
         "opcoes": [r"a identidade $I$", r"$A$", r"$0$", r"$A^2$"],
         "correta": 0,
         "porques": ["", "Se desse A, a inversa não teria desfeito nada. Ela desfaz a transformação, e sobra a identidade.", "A matriz zero achataria tudo num ponto; fazer e desfazer deixa os vetores como estavam.", "$A^2$ é aplicar A duas vezes. A inversa vai no sentido contrário."],
         "passos": ["$A^{-1}$ é, por definição, a matriz que desfaz A.",
                    "Aplicar A e depois $A^{-1}$ leva cada vetor de volta a ele mesmo.",
                    "A matriz que não muda nenhum vetor é a identidade, I."],
         "x": "Fazer e desfazer a transformação deixa tudo como estava: a matriz identidade, que não muda nenhum vetor."},
        {"k": "conceito", "pergunta": r"Para que serve a pseudoinversa $A^+$ na regressão linear?",
         "opcoes": ["Achar os pesos de mínimos quadrados quando X é retangular (mais exemplos que atributos)", "Inverter matrizes quadradas mais rápido", "Normalizar os dados", "Calcular autovalores"],
         "correta": 0,
         "porques": ["", "Para matrizes quadradas inversíveis, a pseudoinversa coincide com a inversa, e não é mais rápida: o uso dela é nas retangulares.", "Normalizar os dados é outra etapa (como subtrair a média e dividir pelo desvio); a pseudoinversa resolve o sistema.", "Autovalores saem de outras decomposições; a pseudoinversa serve para resolver sistemas sem solução exata."],
         "passos": ["Na regressão, Xw = y tem uma equação por exemplo: com mais exemplos que pesos, quase nunca há solução exata.",
                    r"Os mínimos quadrados procuram o w que minimiza $\lVert Xw - y \rVert^2$.",
                    r"Esse w é $X^+ y$, com $X^+ = (X^\top X)^{-1} X^\top$ quando as colunas de X são independentes."],
         "x": r"Com mais equações que incógnitas, não há solução exata. A pseudoinversa dá a que erra menos: $w = X^+ y$, o mesmo que $(X^\top X)^{-1} X^\top y$."},
        {"k": "conceito", "pergunta": "Qual destas matrizes NÃO tem inversa?",
         "opcoes": [r"$\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$", r"$\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$", r"$\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$"],
         "correta": 0,
         "porques": ["", "det = 1·4 − 2·3 = −2 ≠ 0: tem inversa.", "det = 2·3 − 0·0 = 6 ≠ 0: tem inversa (basta inverter cada número da diagonal).", "det = 0·0 − 1·1 = −1 ≠ 0: tem inversa. Ela troca as coordenadas, e trocar de novo desfaz."],
         "passos": ["Uma matriz 2×2 tem inversa se, e só se, det = ad − bc ≠ 0.",
                    "Calcule cada uma: 1·4 − 2·2 = 0; 1·4 − 2·3 = −2; 2·3 − 0 = 6; 0·0 − 1·1 = −1.",
                    "Só a primeira dá zero: a 2ª linha dela é o dobro da 1ª."],
         "x": "Determinante zero e falta de inversa são a mesma coisa: a matriz achata o plano numa reta, e pontos diferentes vão parar no mesmo lugar, sem volta."},
        {"k": "conceito", "pergunta": "Por que, na prática, se usa <code>np.linalg.solve(A, b)</code> em vez de <code>np.linalg.inv(A) @ b</code>?",
         "opcoes": ["É mais rápido e erra menos nos arredondamentos", "inv não existe no NumPy", "solve funciona com qualquer matriz, até as singulares", "Dão resultados totalmente diferentes"],
         "correta": 0,
         "porques": ["", "<code>np.linalg.inv</code> existe; só não é o melhor caminho para resolver um sistema.", "<code>solve</code> também falha com matrizes singulares (LinAlgError); para elas, use <code>lstsq</code> ou <code>pinv</code>.", "Na teoria dão o mesmo x; na prática, diferem só nos arredondamentos, e o <code>solve</code> é mais preciso."],
         "passos": ["<code>inv(A) @ b</code> monta a inversa inteira (muitas contas) e depois multiplica.",
                    "<code>solve(A, b)</code> fatora A uma vez e resolve o sistema direto, sem montar a inversa.",
                    "Menos contas significam menos tempo e menos erro de arredondamento acumulado."],
         "x": "<code>solve</code> resolve o sistema direto, sem montar a inversa inteira. Menos contas, menos erro de arredondamento."},
    ],

    "Autovalores e Autovetores (Eigenvalues & Eigenvectors)": [
        conta("eigtri"), conta("eigtd"), conta("eigvec"), conta("eigpot"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[3.0, 0.0],
                          [0.0, 2.0]])
            vals, vecs = np.linalg.eigh(A)
            print(vals)
         '''),
         "opcoes": ["[2. 3.]", "[3. 2.]", "[5. 6.]", "[[3. 0.]\n [0. 2.]]"],
         "correta": 0,
         "porques": ["", "Os autovalores são 3 e 2, mas a <code>eigh</code> devolve em ordem crescente: o 2 vem primeiro.", "5 e 6 seriam a soma (o traço) e o produto (o det) dos autovalores, e não os autovalores.", "Isso é a própria matriz. O print mostra só <code>vals</code>, o vetor de autovalores."],
         "passos": ["Numa matriz diagonal, cada eixo só é esticado pelo número da diagonal: os autovalores são 3 e 2.",
                    "A <code>eigh</code> (para matrizes simétricas) devolve os autovalores em ordem <b>crescente</b>.",
                    "Resultado: <code>[2. 3.]</code>."],
         "x": "Os autovalores de uma matriz diagonal são os próprios números da diagonal, e os autovetores são os eixos. Atenção à ordem: a <code>eigh</code> devolve do menor para o maior, e a <code>svd</code>, do maior para o menor."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[4, 1],
                          [2, 3]])
            v = np.array([1, 1])
            print(A @ v)
         '''),
         "opcoes": ["[5 5]", "[4 3]", "[5 1]", "[1 1]"],
         "correta": 0,
         "porques": ["", "(4, 3) é a diagonal de A. Cada coordenada do resultado usa a linha inteira: 4 + 1 e 2 + 3.", "A 2ª coordenada é a 2ª linha, (2, 3), vezes (1, 1): 2 + 3 = 5, e não 1.", "O vetor muda de tamanho: A estica (1, 1) por 5."],
         "passos": ["1ª coordenada: (4, 1)·(1, 1) = 4 + 1 = 5.",
                    "2ª coordenada: (2, 3)·(1, 1) = 2 + 3 = 5.",
                    "Resultado: <code>[5 5]</code> = 5·(1, 1). A direção se manteve: (1, 1) é autovetor, com autovalor 5."],
         "x": "Um autovetor é um vetor que a matriz só estica: Av = λv. Para testar se v é autovetor, basta calcular Av e ver se saiu um múltiplo de v."},
        {"k": "conceito", "pergunta": "O que é um autovetor de uma matriz A?",
         "opcoes": ["Uma direção que A só estica ou encolhe, sem girar", "O maior vetor que cabe na matriz", "A primeira coluna de A", "Um vetor que A transforma em zero"],
         "correta": 0,
         "porques": ["", "Não existe um “maior vetor que cabe na matriz”: autovetor é sobre direção, e não sobre tamanho.", "A 1ª coluna é para onde vai (1, 0); ela só é autovetor em casos especiais.", "Um vetor que vira zero é autovetor de autovalor 0, um caso particular. Em geral, autovetores são esticados, e não zerados."],
         "passos": [r"A definição: $Av = \lambda v$, com $v \neq 0$.",
                    r"Depois de passar por A, v continua na mesma reta: só muda de tamanho (por $\lambda$) e pode inverter o sentido, se $\lambda < 0$.",
                    r"O número $\lambda$ é o autovalor: o quanto aquela direção é esticada."],
         "x": r"$Av = \lambda v$: depois da transformação, v continua na mesma reta. O autovalor $\lambda$ diz quanto esticou."},
        {"k": "conceito", "pergunta": "No PCA, as componentes principais são…",
         "opcoes": ["os autovetores da matriz de covariância", "as colunas dos dados originais", "os autovalores da matriz de dados", "as médias de cada coluna"],
         "correta": 0,
         "porques": ["", "As colunas originais são os atributos. O PCA cria direções novas, combinações deles.", "Autovalores são números (as variâncias); as componentes são direções, os autovetores. E quem se decompõe é a covariância, e não os dados crus.", "As médias são subtraídas antes (a centralização); não são as componentes."],
         "passos": ["Centralize os dados e calcule a matriz de covariância dos atributos.",
                    "Os autovetores dela são direções perpendiculares entre si; o autovalor de cada uma é a variância dos dados naquela direção.",
                    "Ordenando pelos autovalores, do maior para o menor, saem as componentes principais."],
         "x": "Os autovetores da covariância apontam nas direções de maior variação dos dados, e o autovalor de cada um diz quanta variância ele carrega."},
        {"k": "conceito", "pergunta": "Se um autovalor de A é 0, o que se pode dizer de A?",
         "opcoes": ["A não tem inversa (det = 0)", "A é a identidade", "A é diagonal", "Nada"],
         "correta": 0,
         "porques": ["", "A identidade tem todos os autovalores iguais a 1.", "Autovalor 0 não diz nada sobre ser diagonal; matrizes cheias também podem ter.", "Diz bastante: alguma direção é achatada até zero, e isso impede a inversa."],
         "passos": [r"Autovalor 0 quer dizer que existe $v \neq 0$ com $Av = 0$: uma direção inteira é achatada.",
                    "O determinante é o produto dos autovalores, então det = 0.",
                    "Com det = 0, A não tem inversa: não dá para desfazer o achatamento."],
         "x": "O determinante é o produto dos autovalores. Se um é 0, o det é 0: alguma direção é achatada e não dá para desfazer."},
        {"k": "conceito", "pergunta": "Um autovalor negativo significa que, na direção do autovetor, A…",
         "opcoes": ["inverte o sentido (e estica pelo valor absoluto)", "gira 90°", "não faz nada", "zera o vetor"],
         "correta": 0,
         "porques": ["", "Autovetores nunca giram: continuam na mesma reta. Girar 90° tiraria o vetor da reta.", "Não fazer nada é o autovalor 1.", "Zerar é o autovalor 0."],
         "passos": [r"$Av = \lambda v$ com $\lambda < 0$: o resultado é um múltiplo negativo de v.",
                    "Múltiplo negativo: mesma reta, sentido oposto.",
                    r"O tamanho fica multiplicado por $|\lambda|$: com $\lambda = -2$, o dobro, apontando ao contrário."],
         "x": "O sinal do autovalor diz o sentido (negativo inverte), e o valor absoluto diz o quanto estica. Numa Hessiana, autovalores negativos indicam direções em que a função curva para baixo."},
    ],

    "Decomposição em Valores Singulares (SVD) e PCA": [
        conta("varexp"), conta("varsing"), conta("ncomp"), conta("svdshape"), conta("pcaproj"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.array([[3.0, 0.0],
                          [0.0, 2.0]])
            U, S, Vt = np.linalg.svd(A)
            print(S)
         '''),
         "opcoes": ["[3. 2.]", "[2. 3.]", "[9. 4.]", "[[3. 0.]\n [0. 2.]]"],
         "correta": 0,
         "porques": ["", "A <code>svd</code> devolve do maior para o menor (ao contrário da <code>eigh</code>): o 3 vem primeiro.", r"9 e 4 são os quadrados, os autovalores de $A^\top A$. Os valores singulares são as raízes deles.", "O <code>S</code> do NumPy é um vetor só com os valores singulares, e não a matriz Σ inteira."],
         "passos": ["A matriz diagonal estica o eixo x por 3 e o eixo y por 2: os valores singulares são 3 e 2.",
                    "A <code>np.linalg.svd</code> devolve S como vetor, em ordem <b>decrescente</b>.",
                    "Resultado: <code>[3. 2.]</code>."],
         "x": "Os valores singulares medem o quanto a matriz estica em cada direção, do maior para o menor. Numa matriz diagonal com números positivos, são a própria diagonal."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            S = np.array([4.0, 3.0])
            print(S[0] ** 2 / (S ** 2).sum())
         '''),
         "opcoes": ["0.64", "0.5714285714285714", "0.8", "16.0"],
         "correta": 0,
         "porques": ["", "É 4 / (4 + 3), sem elevar ao quadrado. A variância é proporcional ao quadrado do valor singular.", "0,8 = 4 / 5: dividiu o valor singular pela raiz da soma dos quadrados. A fração de variância usa os quadrados dos dois lados: 16 / 25.", "16 é só o numerador, 4². Falta dividir pela soma dos quadrados, 25."],
         "passos": ["Quadrados: 4² = 16 e 3² = 9, que somam 25.",
                    "Fração da 1ª componente: 16 / 25 = <code>0.64</code>, ou seja, 64% da variância."],
         "x": "No PCA via SVD, a variância explicada por cada componente é proporcional ao quadrado do seu valor singular. Somando as frações, dá para escolher quantas componentes guardar (por exemplo, até chegar a 95%)."},
        {"k": "conceito", "pergunta": "Antes de fazer PCA, o que se faz com os dados?",
         "opcoes": ["Centraliza: subtrai a média de cada coluna", "Ordena as linhas", "Arredonda os valores", "Nada: o PCA usa os dados crus"],
         "correta": 0,
         "porques": ["", "A ordem das linhas não muda o PCA: cada linha é um exemplo, e a variação não depende da ordem.", "Arredondar só perderia informação; o PCA trabalha com os valores reais.", "Sem centralizar, a 1ª componente aponta para a média dos dados, e não para a direção de maior variação."],
         "passos": ["Calcule a média de cada coluna (cada atributo).",
                    "Subtraia essa média de cada valor da coluna: os dados ficam centrados na origem.",
                    "Agora as direções de maior variância (as componentes) descrevem a variação em torno da média."],
         "x": "As componentes descrevem a variação em torno da média. Sem centralizar, a 1ª componente acaba apontando para a própria média."},
        {"k": "conceito", "tema": "Valores singulares da SVD", "pergunta": r"Na SVD $A = U \Sigma V^\top$, os valores singulares (em $\Sigma$) são…",
         "opcoes": ["números não negativos, do maior para o menor", "sempre inteiros", "os autovalores de A, com o mesmo sinal", "as médias das colunas"],
         "correta": 0,
         "porques": ["", "Podem ser quaisquer reais não negativos, como √2.", r"Não são os autovalores de A: são as raízes dos autovalores de $A^\top A$, e nunca são negativos.", "As médias das colunas não aparecem na SVD."],
         "passos": [r"Os valores singulares são as raízes dos autovalores de $A^\top A$.",
                    r"Como $A^\top A$ só tem autovalores não negativos, as raízes são números reais $\geq 0$.",
                    "Por convenção, eles ficam em Σ em ordem decrescente."],
         "x": r"Eles medem quanto A estica em cada direção, então nunca são negativos. São as raízes dos autovalores de $A^\top A$."},
        {"k": "conceito", "pergunta": "Por que dá para comprimir uma imagem com SVD?",
         "opcoes": ["Poucos valores singulares grandes guardam quase toda a informação; os pequenos podem ser descartados", "Porque a SVD apaga as cores", "Porque a SVD diminui a resolução pela metade", "Não dá: SVD não serve para imagens"],
         "correta": 0,
         "porques": ["", "A SVD não mexe nas cores: trabalha com a matriz de pixels (de cada canal).", "A resolução continua a mesma: o que diminui é a quantidade de números guardados.", "Uma imagem em tons de cinza é uma matriz, e a SVD serve para qualquer matriz."],
         "passos": ["Uma imagem é uma matriz de pixels.",
                    "A SVD a escreve como uma soma de camadas, cada uma pesada por um valor singular.",
                    "Em imagens reais, poucos valores singulares são grandes: guardando só as k primeiras camadas, a imagem fica parecida com muito menos números."],
         "x": "Guardando só as k primeiras componentes (U, Σ e V cortados), a imagem fica bem parecida ocupando muito menos espaço."},
    ],
}
