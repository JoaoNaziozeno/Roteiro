# -*- coding: utf-8 -*-
"""
Treino · Matemática, Módulo 1 do site (Fundamentos: funções, logaritmos, notação matemática e distâncias).

Cada aula mistura contas com números novos a cada vez (geradores em treino_contas_calc.py), saídas de código
(o gabarito é o que o Python/NumPy imprime de verdade) e questões de conceito.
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
    "Equações, inequações e gráficos de funções aplicadas": [
        conta("linz"), conta("linlado"), conta("distplano"), conta("inequa"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            w = np.array([2.0, 1.5])
            b = -5.0
            X = np.array([[4, 2], [1, 1]])
            print(X @ w + b)
         '''),
         "opcoes": ["[ 6.  -1.5]", "[11.   3.5]", "[6.  1.5]", "[ 6.5 -1. ]"],
         "correta": 0,
         "porques": ["", "É <code>X @ w</code> sem o viés: 2·4 + 1,5·2 = 11 e 2·1 + 1,5·1 = 3,5. O b = −5 ainda precisa ser somado em cada ponto.", "O primeiro está certo, mas no segundo ponto 2·1 + 1,5·1 − 5 dá −1,5: o resultado é negativo.", "Cada peso multiplica a coordenada da mesma posição: 2·4 + 1,5·2 − 5 = 6 (e não 6,5), e 2·1 + 1,5·1 − 5 = −1,5."],
         "passos": [r"<code>X @ w</code> faz o produto escalar de cada linha de X (um ponto) com w: $2\cdot 4 + 1{,}5\cdot 2 = 11$ e $2\cdot 1 + 1{,}5\cdot 1 = 3{,}5$.",
                    "Somar o número b = −5 soma em todas as posições (broadcasting): $11 - 5 = 6$ e $3{,}5 - 5 = -1{,}5$.",
                    "O NumPy imprime os floats alinhados: <code>[ 6.  -1.5]</code>."],
         "x": "Com os pontos nas linhas de uma matriz, <code>X @ w + b</code> calcula a nota de todos de uma vez. É assim que um classificador linear pontua um lote inteiro."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            z = np.array([2.5, -0.3, 0.0, 4.0])
            print((z > 0).astype(int))
         '''),
         "opcoes": ["[1 0 0 1]", "[1 0 1 1]", "[ True False False  True]", "[ 1 -1  0  1]"],
         "correta": 0,
         "porques": ["", "Contou o 0.0 como positivo. Zero não é maior que zero: ali <code>z &gt; 0</code> dá False.", "Essa seria a saída sem o <code>astype(int)</code>, que troca True por 1 e False por 0.", "Isso seria o sinal (<code>np.sign</code>), que dá −1 para os negativos. A comparação só gera True e False, que viram 1 e 0."],
         "passos": ["A comparação <code>z &gt; 0</code> testa cada posição: 2,5 → True, −0,3 → False, 0,0 → False (zero não é maior que zero) e 4,0 → True.",
                    "<code>.astype(int)</code> troca True por 1 e False por 0: <code>[1 0 0 1]</code>."],
         "x": "Um classificador linear decide pelo sinal da nota: classe 1 quando z &gt; 0. No NumPy, uma comparação gera um array de True e False, que vira 0 e 1 com <code>astype(int)</code>."},
        {"k": "conceito", "tema": "O que o vetor de pesos diz sobre a fronteira", "pergunta": r"Num classificador linear, o que o vetor de pesos $w$ diz sobre a fronteira $w \cdot x + b = 0$?",
         "opcoes": ["É perpendicular à fronteira e aponta para o lado positivo", "É paralelo à fronteira", "É um ponto em cima da fronteira", "Só muda a altura do gráfico"],
         "correta": 0,
         "porques": ["", "Se w fosse paralelo, andar ao longo da fronteira mudaria z. Mas em cima da fronteira z vale sempre zero: w é perpendicular a ela.", "w não é um ponto do espaço dos dados: é uma direção, a normal da fronteira.", "Quem desloca a fronteira é o viés b. O w define a direção dela."],
         "passos": [r"A fronteira é onde $z = w \cdot x + b$ vale zero.",
                    r"Se $x_1$ e $x_2$ estão os dois na fronteira, $w \cdot x_1 + b = w \cdot x_2 + b = 0$, então $w \cdot (x_1 - x_2) = 0$: w é perpendicular a qualquer direção da fronteira.",
                    "Andar no sentido de w aumenta z: w aponta para o lado em que $z > 0$, a classe positiva."],
         "x": "Andar na direção de w aumenta z o mais rápido possível. Por isso w é a normal da fronteira e aponta para onde z fica positivo."},
        {"k": "conceito", "pergunta": "O que acontece com a fronteira se só o viés b mudar?",
         "opcoes": ["Ela se desloca em paralelo, sem girar", "Ela gira em torno da origem", "Ela vira uma curva", "Nada: o viés não afeta a fronteira"],
         "correta": 0,
         "porques": ["", "Girar exigiria mudar a direção da normal, que é w. Com w fixo, a inclinação não muda.", "A equação continua linear, w · x + b = 0: muda só o termo constante, e a fronteira continua uma reta.", "O viés afeta, sim: os pontos que zeram w · x + b mudam quando b muda."],
         "passos": [r"A fronteira é $w \cdot x + b = 0$. A direção dela (perpendicular a w) depende só de w.",
                    "Mudar b muda quais pontos zeram a equação, mas não a direção: a reta anda para um lado ou para o outro.",
                    r"Em 2D, com $w_2 \neq 0$, a reta é $x_2 = -(w_1 x_1 + b)/w_2$: mudar b mexe só no ponto em que ela corta o eixo, e a inclinação fica igual."],
         "x": "A inclinação vem de w. O viés só empurra a reta para um lado ou para o outro."},
        {"k": "conceito", "pergunta": "Ao multiplicar ou dividir os dois lados de uma inequação por um número negativo…",
         "opcoes": ["o sentido da desigualdade inverte", "nada muda", "a inequação vira uma equação", "só o lado esquerdo muda de sinal"],
         "correta": 0,
         "porques": ["", "Muda, sim: 2 &lt; 3, mas, multiplicando por −1, −2 &gt; −3. Sem inverter, a desigualdade fica falsa.", "Continua sendo uma inequação: só o sentido do sinal troca.", "A operação vale para os dois lados ao mesmo tempo; mexer em um lado só mudaria a inequação."],
         "passos": ["Teste com números: 2 &lt; 3 é verdade.",
                    "Multiplique os dois lados por −1: ficam −2 e −3. Agora −2 é <b>maior</b> que −3.",
                    "Para continuar verdadeira, a desigualdade precisa inverter: −2 &gt; −3."],
         "x": "Exemplo: 2 &lt; 3, mas −2 &gt; −3. Esquecer de inverter é o erro mais comum com inequações."},
        {"k": "conceito", "pergunta": "Por que um classificador como a regressão logística é chamado de linear?",
         "opcoes": ["Porque a fronteira de decisão é uma reta (um hiperplano, em mais dimensões)", "Porque a saída é sempre uma reta", "Porque só aceita uma variável de entrada", "Porque só acerta dados em linha reta"],
         "correta": 0,
         "porques": ["", "A saída pode ser curva: na regressão logística ela é a sigmoide, em forma de S. O que é linear é a fronteira.", "Aceita quantas variáveis quiser: com d variáveis, a fronteira é um hiperplano em d dimensões.", "Ele separa dados que um hiperplano consegue separar; os dados em si não precisam estar em linha reta."],
         "passos": [r"A regressão logística calcula $z = w \cdot x + b$ e aplica a sigmoide: $p = \sigma(z)$.",
                    "A decisão é pela metade: classe 1 quando $p > 0{,}5$, o que acontece exatamente quando $z > 0$.",
                    r"A fronteira é $w \cdot x + b = 0$: uma equação linear, ou seja, uma reta (um hiperplano, em mais dimensões)."],
         "x": r"A probabilidade pode ser uma curva (sigmoide), mas a decisão depende só do sinal de $w \cdot x + b$, e isso divide o espaço por um hiperplano."},
    ],

    "Exponenciais e logaritmos na modelagem de IA": [
        conta("logprop"), conta("logeq"), conta("lse"), conta("expdecay"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            print(np.exp(0), np.log(1), np.log(np.e))
         '''),
         "opcoes": ["1.0 0.0 1.0", "0.0 1.0 0.0", "1.0 1.0 1.0", "2.718281828459045 0.0 1.0"],
         "correta": 0,
         "porques": ["", "Trocou os papéis: e elevado a 0 dá 1 (e não 0), e o log de 1 é 0.", r"$\ln 1$ é 0, e não 1: e elevado a 0 já dá 1.", "<code>np.exp(0)</code> é $e^0 = 1$, e não o próprio e."],
         "passos": ["$e^0 = 1$: qualquer número (diferente de zero) elevado a 0 dá 1.",
                    r"$\ln 1 = 0$: é preciso elevar e a 0 para chegar em 1.",
                    r"$\ln e = 1$: e elevado a 1 dá e. O NumPy imprime os três como float: <code>1.0 0.0 1.0</code>."],
         "x": r"A exponencial e o logaritmo natural são inversos: $\ln(e^x) = x$. No NumPy, <code>np.log</code> é o logaritmo natural (base e); para outras bases há <code>np.log2</code> e <code>np.log10</code>."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            z = np.array([1000.0, 1000.0])
            print(np.exp(z).sum())
         '''),
         "opcoes": ["inf", "2000.0", "OverflowError", "1000.6931471805599"],
         "correta": 0,
         "porques": ["", "Somou os expoentes. O código calcula $e^{1000} + e^{1000}$, um número gigantesco, e não $1000 + 1000$.", "O NumPy não levanta exceção quando estoura: devolve <code>inf</code> com um aviso (RuntimeWarning).", r"Esse é o valor de $\ln(e^{1000} + e^{1000})$, o LogSumExp. O código não tira o log: tenta guardar $e^{1000}$ direto."],
         "passos": ["<code>np.exp(z)</code> tenta calcular $e^{1000}$, um número com mais de 400 dígitos.",
                    r"O maior float64 fica perto de $1{,}8 \times 10^{308}$: $e^{1000}$ passa disso, e o NumPy devolve <code>inf</code> (com um aviso).",
                    "Somar <code>inf</code> com <code>inf</code> dá <code>inf</code>."],
         "x": "Exponenciais estouram rápido: $e^{710}$ já passa do maior float. Por isso a softmax e o LogSumExp tiram o maior valor antes de exponenciar."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            print(round(np.logaddexp(1000, 1000), 2))
         '''),
         "opcoes": ["1000.69", "2000.0", "inf", "1000.0"],
         "correta": 0,
         "porques": ["", r"Somou os números. O <code>logaddexp(a, b)</code> calcula $\ln(e^a + e^b)$, e não $a + b$.", "O <code>logaddexp</code> existe justamente para não estourar: ele nunca calcula $e^{1000}$ sozinho.", r"Faltou o $\ln 2$: são duas parcelas iguais, e $\ln(2 e^{1000}) = 1000 + \ln 2$."],
         "passos": [r"<code>logaddexp(a, b)</code> é $\ln(e^a + e^b)$.",
                    r"Com $a = b = 1000$: $\ln(e^{1000} + e^{1000}) = \ln(2 \cdot e^{1000}) = 1000 + \ln 2$.",
                    r"Como $\ln 2 \approx 0{,}693$, arredondando para 2 casas: <code>1000.69</code>."],
         "x": r"O <code>logaddexp</code> usa o truque do LogSumExp: tira o maior valor m antes de exponenciar, $\ln(e^a + e^b) = m + \ln(e^{a-m} + e^{b-m})$. Assim a conta não estoura."},
        {"k": "conceito", "pergunta": "Por que se soma log-probabilidades em vez de multiplicar as probabilidades?",
         "opcoes": ["Multiplicar muitas probabilidades pequenas dá um número tão pequeno que o computador arredonda para zero; o log vira soma", "Porque somar é mais preciso que multiplicar em qualquer caso", "Porque o log deixa as probabilidades maiores que 1", "Porque probabilidades não podem ser multiplicadas"],
         "correta": 0,
         "porques": ["", "O motivo não é precisão em geral: é o underflow, um produto de muitos números pequenos que fica pequeno demais para o float.", "O log de uma probabilidade é negativo (ou zero), e não maior que 1.", "Podem, sim: a probabilidade de eventos independentes é o produto delas. O problema é só numérico."],
         "passos": ["Multiplicar mil probabilidades de 0,01 dá $0{,}01^{1000} = 10^{-2000}$.",
                    "O menor float positivo fica perto de $10^{-308}$ (ou $10^{-324}$, com os subnormais): $10^{-2000}$ vira 0.",
                    r"Com log, o produto vira soma: $1000 \cdot \ln 0{,}01 \approx -4605$, um número comum."],
         "x": "O log transforma produto em soma, e números minúsculos em números negativos comuns. Por isso a verossimilhança é tratada em log, e a perda de treino é uma soma de −log das probabilidades."},
        {"k": "conceito", "pergunta": r"Por que a função $e^z$ aparece na saída das redes (softmax)?",
         "opcoes": [r"Porque $e^z$ é sempre positivo, qualquer que seja z", r"Porque $e^z$ é sempre menor que 1", r"Porque $e^z$ é uma reta", "Porque deixa o cálculo mais lento e estável"],
         "correta": 0,
         "porques": ["", r"Não é: $e^2 \approx 7{,}4$. Quem leva os valores para entre 0 e 1 é a divisão pela soma, depois.", "$e^z$ é uma curva que cresce cada vez mais rápido, e não uma reta.", "A exponencial não é usada para deixar a conta mais lenta; a estabilidade numérica vem de truques extras, como subtrair o maior logit."],
         "passos": ["Os logits que saem da rede podem ser negativos, e uma probabilidade não pode.",
                    "A exponencial resolve isso: $e^z > 0$ para qualquer z, e ela preserva a ordem (logit maior, valor maior).",
                    "Dividindo cada valor pela soma de todos, o resultado fica entre 0 e 1 e soma 1: é a softmax."],
         "x": "A softmax precisa de uma função sempre positiva e crescente. A $e^z$ é a escolha natural, e ainda combina com o log da entropia cruzada: o log desfaz a exponencial."},
        {"k": "conceito", "tema": "Logaritmo de um produto", "pergunta": r"$\ln(a \cdot b)$ é igual a…",
         "opcoes": [r"$\ln a + \ln b$", r"$\ln a \cdot \ln b$", r"$\ln(a + b)$", r"$a \ln b$"],
         "correta": 0,
         "porques": ["", r"O produto dos logs não tem regra simples. Teste: $\ln(e \cdot e) = 2$, mas $\ln e \cdot \ln e = 1$.", r"O log de uma soma não se simplifica. Teste: $\ln(1 \cdot 1) = 0$, mas $\ln(1 + 1) = \ln 2$.", r"$a \ln b$ é $\ln(b^a)$, o log de uma potência, e não de um produto."],
         "passos": [r"Escreva $a = e^{\ln a}$ e $b = e^{\ln b}$.",
                    r"Multiplicando, os expoentes somam: $a \cdot b = e^{\ln a + \ln b}$.",
                    r"Tire o log dos dois lados: $\ln(a \cdot b) = \ln a + \ln b$."],
         "x": r"Log transforma produto em soma. Também: $\ln(a/b) = \ln a - \ln b$ e $\ln(a^k) = k \ln a$."},
    ],

    "Somatório, produtório e notação matemática em papers": [
        conta("soma"), conta("prod"), conta("argmax"), conta("indic"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([3, 1, 4, 1, 5])
            print(x.sum(), x.prod(), np.argmax(x))
         '''),
         "opcoes": ["14 60 4", "14 60 5", "14 12 4", "13 60 4"],
         "correta": 0,
         "porques": ["", "O 5 é a posição contada a partir de 1. O NumPy conta do zero: o maior está no índice 4.", "O produto é 3·1·4·1·5 = 60. O 12 seria só 3·4, sem o 5.", "A soma é 3 + 1 + 4 + 1 + 5 = 14: o 13 deixou um dos 1 de fora."],
         "passos": ["Soma: 3 + 1 + 4 + 1 + 5 = 14.",
                    "Produto: 3 · 1 · 4 · 1 · 5 = 60.",
                    "O maior valor (5) está na última posição. Contando do zero (0, 1, 2, 3, 4), é o índice 4."],
         "x": r"Em papers, $\sum$ e $\prod$ viram <code>sum</code> e <code>prod</code>, e $\arg\max$ vira <code>argmax</code>. Atenção: o NumPy conta posições a partir do zero, e a notação matemática costuma contar a partir de 1."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            y = np.array([0, 1, 1, 0])
            p = np.array([0, 1, 0, 0])
            print((y == p).mean())
         '''),
         "opcoes": ["0.75", "3", "0.25", "[ True  True False  True]"],
         "correta": 0,
         "porques": ["", "O 3 é o número de acertos (a soma). O <code>.mean()</code> ainda divide pelo total, 4.", "0,25 é a fração de erros: 1 erro em 4. A comparação marca os acertos.", "Esse é o resultado de <code>y == p</code> antes do <code>.mean()</code>, que transforma os True e False numa média."],
         "passos": ["<code>y == p</code> compara posição a posição: <code>[True True False True]</code>, com acertos nas posições 0, 1 e 3.",
                    "No <code>.mean()</code>, True vale 1 e False vale 0: (1 + 1 + 0 + 1) / 4.",
                    "Resultado: 3/4 = <code>0.75</code>."],
         "x": r"A acurácia é $\frac{1}{N}\sum \mathbb{I}[y_i = \hat y_i]$: a comparação faz o papel da função indicadora, e a média faz o $\frac{1}{N}\sum$. Uma linha de NumPy traduz a fórmula."},
        {"k": "conceito", "tema": "Somatório no NumPy", "pergunta": r"$\sum_{i=1}^{n} x_i$ no NumPy é…",
         "opcoes": ["<code>x.sum()</code>", "<code>x.prod()</code>", "<code>len(x)</code>", "<code>x.max()</code>"],
         "correta": 0,
         "porques": ["", r"<code>prod</code> multiplica os termos: é o produtório, $\prod$.", "<code>len</code> conta quantos elementos há, sem somar os valores.", "<code>max</code> devolve só o maior elemento."],
         "passos": [r"$\sum_{i=1}^{n} x_i$ significa $x_1 + x_2 + \dots + x_n$: somar todos os elementos.",
                    "No NumPy, somar todos os elementos de um array é <code>x.sum()</code> (ou <code>np.sum(x)</code>)."],
         "x": r"O somatório vira <code>sum</code>; o produtório ($\prod$), <code>prod</code>. Laços em papers quase sempre viram uma operação vetorizada."},
        {"k": "conceito", "tema": "Quantos termos tem um somatório", "pergunta": r"Quantos termos tem $\sum_{i=3}^{7} x_i$?",
         "opcoes": ["5", "4", "7", "10"],
         "correta": 0,
         "porques": ["", "7 − 3 = 4 esquece que o início e o fim entram, os dois.", "O 7 é o índice final, e não a quantidade de termos: a contagem começa no 3.", "10 seria a soma 3 + 7, que não conta termos."],
         "passos": ["Liste os valores de i: 3, 4, 5, 6 e 7.",
                    "São 5 valores, porque os dois extremos entram: 7 − 3 + 1 = 5."],
         "x": "Um somatório de i = a até i = b tem b − a + 1 termos, porque os dois extremos entram. É o mesmo cuidado de contar as estacas de uma cerca."},
        {"k": "conceito", "tema": "Função indicadora quando o modelo erra", "pergunta": r"Quanto vale $\mathbb{I}[\hat y_i = y_i]$ quando o modelo erra o exemplo i?",
         "opcoes": ["0", "1", "−1", "O tamanho do erro"],
         "correta": 0,
         "porques": ["", "Vale 1 quando a condição é verdadeira, ou seja, quando o modelo acerta.", "A indicadora nunca vale −1: só 0 ou 1.", "A indicadora não mede tamanho: só diz se a condição vale (1) ou não (0)."],
         "passos": [r"A condição é $\hat y_i = y_i$: a previsão igual ao rótulo.",
                    "Se o modelo errou, a condição é falsa.",
                    "Condição falsa: a indicadora vale 0."],
         "x": "A função indicadora só vale 1 ou 0: 1 quando a condição é verdadeira (acertou) e 0 quando é falsa (errou)."},
        {"k": "conceito", "tema": "O que o argmin devolve", "pergunta": r"O que $\arg\min_w L(w)$ devolve?",
         "opcoes": ["O valor de w que deixa L o menor possível", "O menor valor de L", "A derivada de L", "O número de pesos"],
         "correta": 0,
         "porques": ["", r"Esse é o $\min$: o menor valor da função. O $\arg\min$ devolve onde ele acontece.", r"A derivada ajuda a encontrar o mínimo, mas o $\arg\min$ é o ponto, e não a derivada.", r"O $\arg\min$ devolve um valor de w, e não uma contagem."],
         "passos": [r"$\min_w L(w)$ responde: qual é o menor valor de L?",
                    r"$\arg\min_w L(w)$ responde: em qual w esse menor valor acontece?",
                    r"Exemplo: $L(w) = (w - 3)^2 + 1$ tem $\min = 1$ e $\arg\min = 3$."],
         "x": r"$\min$ devolve o menor valor da função; $\arg\min$ devolve <b>onde</b> ele acontece. Treinar um modelo é procurar o $\arg\min$ da perda."},
    ],

    "Geometria analítica e distância Euclidiana vs Manhattan": [
        conta("dist2"), conta("manh"), conta("knn"), conta("l1"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.array([1, 2])
            b = np.array([4, 6])
            print(np.abs(a - b).sum(), np.linalg.norm(a - b), np.abs(a - b).max())
         '''),
         "opcoes": ["7 5.0 4", "5.0 7 4", "7 5.0 3", "-7 5.0 4"],
         "correta": 0,
         "porques": ["", "Os dois primeiros estão trocados: o primeiro valor impresso é a Manhattan (7), e o segundo, a euclidiana (5.0).", "O máximo das diferenças é 4, e não 3: as diferenças são 3 e 4.", "O <code>np.abs</code> tira o sinal antes da soma: a Manhattan nunca é negativa."],
         "passos": ["Diferenças: a − b = (1 − 4, 2 − 6) = (−3, −4); em módulo, (3, 4).",
                    "Manhattan: 3 + 4 = <code>7</code>. Euclidiana: √(9 + 16) = √25 = <code>5.0</code> (float, por causa da raiz).",
                    "Maior diferença (a distância L∞): <code>4</code>."],
         "x": "As três distâncias medem o mesmo deslocamento de jeitos diferentes: L1 soma os passos em cada eixo, L2 vai em linha reta e L∞ olha só o maior eixo. Para o mesmo par de pontos, L∞ ≤ L2 ≤ L1."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            q = np.array([0, 0])
            pts = np.array([[3, 4], [1, 2], [5, 1]])
            d = np.linalg.norm(pts - q, axis=1)
            print(np.argmin(d))
         '''),
         "opcoes": ["1", "0", "2", "2.23606797749979"],
         "correta": 0,
         "porques": ["", "O ponto de índice 0, (3, 4), está a distância 5, mais longe que o (1, 2).", "O ponto de índice 2, (5, 1), está a √26 ≈ 5,10: é o mais longe dos três.", "Esse é o valor da menor distância (√5). O <code>argmin</code> devolve a posição dela."],
         "passos": ["Como q é a origem, <code>pts - q</code> são os próprios pontos. A norma de cada linha (<code>axis=1</code>): √(9 + 16) = 5, √(1 + 4) ≈ 2,24 e √(25 + 1) ≈ 5,10.",
                    "A menor é 2,24, do ponto (1, 2).",
                    "<code>np.argmin</code> devolve a posição dela, contando do zero: <code>1</code>."],
         "x": "Achar o vizinho mais próximo é calcular a distância até todos os pontos e pegar o argmin. É o coração do k-NN e da busca vetorial."},
        {"k": "conceito", "pergunta": "Qual distância sofre menos com um valor muito discrepante (outlier) numa coordenada?",
         "opcoes": ["Manhattan (L1), que soma as diferenças sem elevar ao quadrado", "Euclidiana (L2)", "As duas sofrem igual", "Nenhuma: distâncias ignoram outliers"],
         "correta": 0,
         "porques": ["", "A euclidiana eleva cada diferença ao quadrado, então uma diferença grande domina a soma.", "Não sofrem igual: o quadrado faz a L2 amplificar as diferenças grandes.", "As duas são afetadas por um valor discrepante; a questão é o quanto."],
         "passos": ["Suponha diferenças 1, 1 e 10, em que o 10 é o outlier.",
                    "Manhattan: 1 + 1 + 10 = 12. O outlier pesa 10 de 12.",
                    r"Euclidiana: $\sqrt{1 + 1 + 100} \approx 10{,}1$. Dentro da raiz, o outlier pesa 100 de 102 e domina a conta."],
         "x": "Elevar ao quadrado amplifica as diferenças grandes. Por isso a L2 (e o MSE) é sensível a outliers, e a L1 (e o MAE) é mais robusta."},
        {"k": "conceito", "pergunta": "Em dimensões muito altas, as distâncias euclidianas entre pontos aleatórios tendem a…",
         "opcoes": ["ficar todas parecidas, o que atrapalha o k-NN", "ficar todas iguais a zero", "crescer sem limite e virar infinito", "ficar negativas"],
         "correta": 0,
         "porques": ["", "Não chegam a zero: pontos aleatórios continuam distantes. O que acontece é que as distâncias ficam parecidas entre si.", "Elas crescem com a dimensão, mas continuam finitas; o problema é a diferença relativa entre elas encolher.", "Distância nunca é negativa."],
         "passos": ["Cada coordenada contribui um pouco para a distância. Com milhares de coordenadas, a soma de muitas contribuições aleatórias se concentra em volta da média.",
                    "Resultado: o vizinho mais próximo e o mais distante ficam quase à mesma distância.",
                    "Se tudo está mais ou menos igualmente longe, “o mais próximo” perde o significado, e o k-NN piora."],
         "x": "É a maldição da dimensionalidade: o vizinho mais perto e o mais longe ficam quase à mesma distância. Por isso o cosseno é tão usado em embeddings."},
        {"k": "conceito", "pergunta": "No k-NN com k = 3, como se classifica um ponto novo?",
         "opcoes": ["Pela classe mais comum entre os 3 vizinhos mais próximos", "Pela classe do ponto mais distante", "Pela média das 3 primeiras linhas da tabela", "Sorteando uma das 3 classes"],
         "correta": 0,
         "porques": ["", "O k-NN usa os pontos mais próximos, e não o mais distante.", "A ordem das linhas na tabela não importa: o que conta é a distância até o ponto novo.", "Não há sorteio: os vizinhos votam."],
         "passos": ["Calcule a distância do ponto novo até todos os pontos de treino.",
                    "Pegue os 3 mais próximos.",
                    "A classe mais comum entre eles é a previsão. Por exemplo, com 2 vizinhos “gato” e 1 “cachorro”, a previsão é “gato”."],
         "x": "O k-NN não treina nada: guarda os dados e, na hora de prever, vota entre os k vizinhos mais próximos."},
        {"k": "conceito", "pergunta": "Do ponto (0, 0) ao ponto (1, 1), quanto dão as distâncias euclidiana e Manhattan?",
         "opcoes": [r"$\sqrt{2} \approx 1{,}41$ e $2$", r"$2$ e $\sqrt{2}$", r"$1$ e $1$", r"$2$ e $2$"],
         "correta": 0,
         "porques": ["", "Estão trocadas: a euclidiana é a menor, a linha reta (√2), e a Manhattan soma os eixos (2).", "Cada eixo anda 1, mas as duas distâncias juntam os dois eixos: nenhuma delas dá 1.", r"A Manhattan é 2, mas a euclidiana vai em linha reta: $\sqrt{1^2 + 1^2} = \sqrt 2$."],
         "passos": ["Diferenças: 1 no eixo x e 1 no eixo y.",
                    r"Euclidiana: $\sqrt{1^2 + 1^2} = \sqrt{2} \approx 1{,}41$, a diagonal do quadrado.",
                    "Manhattan: 1 + 1 = 2, andando pelos eixos, como um táxi pelos quarteirões."],
         "x": "Pela diagonal, a reta direta mede √2. Andando pelos eixos (como num táxi), é 1 + 1 = 2."},
    ],
}
