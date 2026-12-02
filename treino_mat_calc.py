# -*- coding: utf-8 -*-
"""
Treino · Matemática, Módulo 3 do site (Cálculo Diferencial, Gradientes & Otimização).

Contas com números novos a cada vez (geradores em treino_contas_calc.py), saídas de código (o gabarito é o que o
Python imprime de verdade) e questões de conceito.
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
    "Limites e taxa de variação instantânea (ideia geral)": [
        conta("secante"), conta("derivlim"), conta("limfrac"), conta("diffnum"),
        {"k": "saida", "codigo": c('''
            f = lambda x: x ** 2
            for h in [1, 0.1, 0.01]:
                print(round((f(3 + h) - f(3)) / h, 2))
         '''),
         "opcoes": ["7.0\n6.1\n6.01", "6.0\n6.0\n6.0", "7.0\n6.1\n6.0", "7\n6\n6"],
         "correta": 0,
         "porques": ["", "6 é a derivada exata, o limite. Com h ainda positivo, a secante dá 6 + h: 7, 6,1 e 6,01.", "O último está arredondado demais: com h = 0,01, a inclinação é 6,01, e o <code>round(…, 2)</code> mantém as duas casas.", "As divisões por h dão floats, impressos com casa decimal (7.0, e não 7). E o segundo valor é 6,1, e não 6."],
         "passos": [r"Inclinação da secante: $\dfrac{(3 + h)^2 - 9}{h} = \dfrac{6h + h^2}{h} = 6 + h$.",
                    "Com h = 1, 0,1 e 0,01: 7, 6,1 e 6,01.",
                    "Cada valor sai num print, na sua linha: <code>7.0</code>, <code>6.1</code> e <code>6.01</code>."],
         "x": "A derivada é o limite da inclinação da secante quando h vai a zero. Aqui a secante dá 6 + h, que se aproxima de 6, a derivada de x² em x = 3."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            h = 1e-5
            print(round((np.sin(0 + h) - np.sin(0 - h)) / (2 * h), 4))
         '''),
         "opcoes": ["1.0", "0.0", "-1.0", "1e-05"],
         "correta": 0,
         "porques": ["", "0 é o valor de sen 0, e não a inclinação. A inclinação de sen x em 0 é cos 0 = 1.", "Em x = 0 o seno está subindo, então a inclinação é positiva: +1.", "1e-05 é o h. A conta divide a diferença por 2h, e o resultado é a inclinação."],
         "passos": [r"Para h pequeno, $\sin(h) - \sin(-h) = 2\sin h \approx 2h$.",
                    r"Dividindo por $2h$, sobra $\approx 1$.",
                    "Com 4 casas, <code>1.0</code>: a derivada de sen x em 0, que é cos 0 = 1."],
         "x": "A diferença central estima a derivada só avaliando a função dos dois lados do ponto. É assim que se confere (no gradient check) uma derivada feita à mão."},
        {"k": "conceito", "pergunta": "O que o limite da inclinação da secante, quando h → 0, representa?",
         "opcoes": ["A inclinação da reta tangente: a derivada naquele ponto", "O valor da função no ponto", "A área embaixo da curva", "A média da função"],
         "correta": 0,
         "porques": ["", "O valor da função é a altura do ponto, e não a inclinação.", "A área embaixo da curva é a integral, a operação inversa.", "A média da função num intervalo é outra conta (a integral dividida pelo comprimento)."],
         "passos": ["A secante liga os pontos (x, f(x)) e (x + h, f(x + h)); a inclinação dela é [f(x + h) − f(x)] / h.",
                    "Com h encolhendo, o segundo ponto escorrega até o primeiro.",
                    "No limite, a secante vira a tangente, e a inclinação dela é a derivada f'(x)."],
         "x": "Com h cada vez menor, a secante encosta na curva num ponto só: vira a tangente, e sua inclinação é a derivada."},
        {"k": "conceito", "pergunta": "Ao conferir gradientes, por que se prefere a diferença central (f(x+h) − f(x−h)) / 2h?",
         "opcoes": ["Ela erra bem menos que a diferença para a frente, com o mesmo h", "Porque é a única que funciona com números negativos", "Porque dispensa calcular f", "Porque dá sempre um número inteiro"],
         "correta": 0,
         "porques": ["", "As duas fórmulas funcionam com números negativos.", "As duas calculam f; a central até avalia f duas vezes (em x + h e em x − h).", "Nenhuma das duas garante números inteiros."],
         "passos": [r"Pela série de Taylor, $f(x \pm h) = f(x) \pm h f'(x) + \tfrac{h^2}{2} f''(x) \pm \dots$",
                    r"Na diferença para a frente, sobra o termo $\tfrac{h}{2} f''(x)$: o erro é da ordem de h.",
                    "Na central, os termos com $h^2$ se cancelam: o erro cai para a ordem de $h^2$."],
         "x": "Os erros dos dois lados se cancelam: o erro cai com h² em vez de h. Com h = 0,001, isso é mil vezes mais preciso."},
        {"k": "conceito", "pergunta": "Se a derivada da perda em relação a um peso é positiva, o que fazer com o peso para a perda cair?",
         "opcoes": ["Diminuir o peso", "Aumentar o peso", "Deixar como está", "Trocar o sinal do peso"],
         "correta": 0,
         "porques": ["", "Aumentar o peso aumentaria a perda: a derivada positiva diz que os dois sobem juntos.", "Com derivada diferente de zero, mexer no peso muda a perda: dá para melhorar.", "Trocar o sinal é um salto arbitrário; o gradiente pede um passo pequeno no sentido contrário."],
         "passos": ["Derivada positiva: se o peso aumenta um pouco, a perda aumenta.",
                    "Então, para a perda cair, o peso precisa ir no sentido oposto: diminuir.",
                    r"É o que faz a descida do gradiente: $w \leftarrow w - \eta \cdot \dfrac{\partial L}{\partial w}$, um passo contra a derivada."],
         "x": "O sinal da derivada diz para que lado a perda sobe, e o treino vai sempre para o lado contrário. É toda a lógica da descida do gradiente."},
        {"k": "conceito", "pergunta": "No computador, o que acontece com (f(x+h) − f(x)) / h se você usar h = 1e-20?",
         "opcoes": ["f(x+h) − f(x) vira 0 por arredondamento, e o resultado sai errado", "Dá a derivada exata", "O Python recusa números tão pequenos", "O resultado fica infinito"],
         "correta": 0,
         "porques": ["", "Na matemática, h menor é melhor; no computador, o arredondamento destrói a conta antes.", "1e-20 é um float válido, e o Python aceita sem reclamar.", "Não fica infinito: o numerador vira 0, e 0 dividido por 1e-20 dá 0."],
         "passos": ["O float64 guarda cerca de 16 dígitos significativos.",
                    "Somar 1e-20 a um número como 3,0 não muda nada: x + h vira o próprio x.",
                    "Então f(x + h) − f(x) = 0, e a “derivada” sai 0, completamente errada."],
         "x": "O float tem cerca de 16 dígitos: somar 1e-20 a um número normal não muda nada. Por isso se usa h em torno de 1e-5, nem grande nem pequeno demais."},
    ],

    "Derivadas fundamentais e regras básicas (potência, produto, soma)": [
        conta("dpoly"), conta("dpot"), conta("dprod"), conta("dmse"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            coef = [2, 0, 3, 1]        # 2x³ + 3x + 1
            d = np.polyder(coef)
            print(d, np.polyval(d, 2))
         '''),
         "opcoes": ["[6 0 3] 27", "[6 3] 27", "[2 0 3] 22", "[6 0 3] 54"],
         "correta": 0,
         "porques": ["", "O <code>polyder</code> mantém o zero do termo em x que falta: 6x² + 0x + 3 vira [6 0 3].", "[2 0 3] são os primeiros coeficientes do polinômio original, sem derivar. A derivada multiplica cada coeficiente pelo expoente: 2x³ vira 6x².", "54 = 6·2³ + 3·2 avaliou com os expoentes antigos. Na derivada eles também caem: 6·2² + 3 = 27."],
         "passos": ["coef = [2, 0, 3, 1] é 2x³ + 0x² + 3x + 1.",
                    "Derivando termo a termo: 6x² + 0x + 3, ou seja, <code>[6 0 3]</code>.",
                    "Em x = 2: 6·4 + 0·2 + 3 = <code>27</code>."],
         "x": "No NumPy, um polinômio pode ser guardado como a lista dos coeficientes, do maior grau para o menor. <code>polyder</code> deriva (pela regra da potência), e <code>polyval</code> avalia num ponto."},
        {"k": "saida", "codigo": c('''
            def f(x):
                return x ** 3
            h = 0.001
            print(round((f(2 + h) - f(2)) / h))
         '''),
         "opcoes": ["12", "8", "6", "3"],
         "correta": 0,
         "porques": ["", "8 é o valor de f(2) = 2³, e não a inclinação.", "6 seria 3·2, sem elevar o x ao quadrado. A derivada é 3x², que vale 12.", "3 é só o expoente que desce; ainda falta o x²."],
         "passos": [r"$\dfrac{f(2{,}001) - f(2)}{0{,}001} = \dfrac{8{,}012006\ldots - 8}{0{,}001} \approx 12{,}006$.",
                    "O <code>round</code> sem casas arredonda para o inteiro: <code>12</code>.",
                    "Confere com a regra da potência: (x³)' = 3x², e 3·2² = 12."],
         "x": "Uma diferença com h pequeno aproxima a derivada. Comparar com a regra da potência é um bom jeito de checar uma derivada feita à mão."},
        {"k": "conceito", "pergunta": "Qual é a derivada de uma constante, como f(x) = 7?",
         "opcoes": ["0", "7", "1", "7x"],
         "correta": 0,
         "porques": ["", "7 é o valor da função, e não a inclinação. O gráfico é uma reta horizontal.", "Inclinação 1 seria a de f(x) = x, que sobe 1 para cada 1 em x.", "7x é uma antiderivada (integral) de 7, e não a derivada."],
         "passos": ["f(x) = 7 vale 7 para qualquer x: o gráfico é uma reta horizontal.",
                    "A inclinação de uma reta horizontal é zero.",
                    "Então f'(x) = 0."],
         "x": "Uma constante não muda quando x muda: a inclinação é zero."},
        {"k": "conceito", "tema": "Regra do produto", "pergunta": r"A regra do produto diz que $(u \cdot v)'$ é…",
         "opcoes": [r"$u' v + u v'$", r"$u' v'$", r"$u' v - u v'$", r"$u v'$"],
         "correta": 0,
         "porques": ["", r"Teste com $u = v = x$: $(x \cdot x)' = 2x$, mas $u'v' = 1$.", "O sinal de menos aparece na regra do quociente, e não na do produto.", "Faltou o termo $u'v$: os dois fatores mudam, e cada um contribui."],
         "passos": [r"Quando x muda um pouco, u muda $\Delta u$ e v muda $\Delta v$.",
                    r"$(u + \Delta u)(v + \Delta v) - uv = \Delta u\, v + u\, \Delta v + \Delta u\, \Delta v$.",
                    r"Dividindo por $\Delta x$ e fazendo $\Delta x \to 0$, o último termo some: $(uv)' = u'v + uv'$."],
         "x": "Pense num retângulo de lados u e v que cresce: a área ganha duas faixas, u'·v e u·v'."},
        {"k": "conceito", "tema": "Gradiente do erro quadrático", "pergunta": r"No erro quadrático $L = (\hat y - y)^2$, por que o gradiente é proporcional ao erro $(\hat y - y)$?",
         "opcoes": [r"Porque a derivada de $(\hat y - y)^2$ é $2(\hat y - y)$: errar mais dá um empurrão maior", "Porque o MSE ignora o sinal do erro", "Porque a derivada de um quadrado é sempre 2", "Porque o gradiente não depende do erro"],
         "correta": 0,
         "porques": ["", r"O MSE ignora o sinal na perda (por causa do quadrado), mas o gradiente mantém o sinal: $2(\hat y - y)$ diz para que lado corrigir.", "A derivada de u² é 2u, e não 2: depende de u.", "Depende, sim: é proporcional a ele."],
         "passos": [r"Chame o erro de $e = \hat y - y$. A perda é $L = e^2$.",
                    r"A derivada em relação a $\hat y$ é $2e = 2(\hat y - y)$.",
                    "Erro grande, gradiente grande; erro perto de zero, gradiente perto de zero."],
         "x": "Previsões muito erradas geram gradientes grandes e são corrigidas mais rápido. Previsões quase certas mexem pouco nos pesos."},
        {"k": "conceito", "pergunta": "A derivada da soma f + g é…",
         "opcoes": ["f' + g'", "f' · g'", "(f + g)²", "f' − g'"],
         "correta": 0,
         "porques": ["", "Multiplicar derivadas não vale nem para o produto (lá é u'v + uv'), muito menos para a soma.", "Elevar ao quadrado não tem nada a ver com derivar.", "A subtração apareceria só se a função fosse f − g."],
         "passos": ["Quando x muda, f muda a sua parte, e g muda a sua.",
                    "A variação total da soma é a soma das variações.",
                    "Então (f + g)' = f' + g'."],
         "x": "Derivar é linear: cada parcela se deriva separado. É por isso que a perda de um lote é a soma (ou média) das perdas de cada exemplo."},
    ],

    "Regra da Cadeia (Chain Rule) - o motor do Backpropagation": [
        conta("cadeia"), conta("cadeialn"), conta("cadeia3"), conta("passo1"),
        {"k": "saida", "codigo": c('''
            x, w, b, y = 2.0, 0.5, 1.0, 3.0
            z = w * x + b
            L = (z - y) ** 2
            dL_dz = 2 * (z - y)
            dL_dw = dL_dz * x
            print(z, L, dL_dw)
         '''),
         "opcoes": ["2.0 1.0 -4.0", "2.0 1.0 -2.0", "2.0 -1.0 -4.0", "2.0 1.0 4.0"],
         "correta": 0,
         "porques": ["", "−2 é dL/dz. O código ainda multiplica por x = 2, a derivada de z em relação a w: −4.", "L é um quadrado, (2 − 3)² = 1, e nunca fica negativo.", "O sinal importa: z = 2 está abaixo do alvo 3, então z − y = −1, e o gradiente sai negativo."],
         "passos": ["Ida: z = 0,5·2 + 1 = 2,0 e L = (2 − 3)² = 1,0.",
                    "Volta: dL/dz = 2·(2 − 3) = −2.",
                    "Regra da cadeia: dL/dw = dL/dz · dz/dw = −2 · x = −2 · 2 = −4,0."],
         "x": "O backpropagation é isto: uma ida que calcula os valores (z e L) e uma volta que multiplica as derivadas locais. O gradiente negativo diz que aumentar w diminui a perda."},
        {"k": "saida", "codigo": c('''
            u = 3 * 1 + 1          # u = 3x + 1, em x = 1
            dy_du = 2 * u          # y = u²
            du_dx = 3
            print(dy_du * du_dx)
         '''),
         "opcoes": ["24", "8", "6", "16"],
         "correta": 0,
         "porques": ["", "8 é só dy/du. Falta multiplicar pela derivada de dentro, du/dx = 3.", "6 seria 2·3, usando x = 1 no lugar de u = 4.", "16 é u², o valor de y, e não a derivada."],
         "passos": ["u = 3·1 + 1 = 4.",
                    "dy/du = 2u = 8, e du/dx = 3.",
                    "Regra da cadeia: dy/dx = 8 · 3 = <code>24</code>."],
         "x": "Na regra da cadeia, as taxas se multiplicam: se y muda 8 vezes mais rápido que u, e u muda 3 vezes mais rápido que x, então y muda 24 vezes mais rápido que x."},
        {"k": "conceito", "pergunta": "No backpropagation, o que cada nó do grafo precisa saber calcular?",
         "opcoes": ["Só a própria derivada local; a regra da cadeia multiplica tudo no caminho de volta", "A derivada da rede inteira", "A perda final", "Nada: o otimizador calcula tudo de uma vez"],
         "correta": 0,
         "porques": ["", "Nenhum nó precisa conhecer a rede inteira: cada um olha só para as suas entradas e a sua saída.", "A perda é calculada no fim da ida; os nós recebem o gradiente que vem dela, sem recalculá-la.", "O otimizador só usa o gradiente pronto; quem o calcula é o backpropagation, nó por nó."],
         "passos": ["Na ida, cada nó calcula a sua saída e guarda o que vai precisar.",
                    "Na volta, cada nó recebe o gradiente da perda em relação à sua saída.",
                    "Ele multiplica esse gradiente pela sua derivada local e repassa o resultado para as entradas: a regra da cadeia faz o resto."],
         "x": "Cada operação (soma, multiplicação, ativação) conhece só a sua derivada. Encadeando as derivadas locais, sai o gradiente de qualquer peso."},
        {"k": "conceito", "pergunta": "Qual é o erro mais comum ao aplicar a regra da cadeia?",
         "opcoes": ["Esquecer de multiplicar pela derivada de dentro", "Derivar a constante", "Usar parênteses demais", "Somar as derivadas"],
         "correta": 0,
         "porques": ["", "Derivar uma constante dá zero; não é aí que a regra da cadeia costuma falhar.", "Parênteses a mais não mudam a conta.", "Somar as derivadas é um erro possível, mas o mais comum é simplesmente esquecer a de dentro."],
         "passos": ["Exemplo: $y = (3x + 1)^2$.",
                    "Derivada de fora, no valor de dentro: $2(3x + 1)$.",
                    "Vezes a derivada de dentro, 3: $y' = 6(3x + 1)$. Sem o 3, a resposta fica três vezes menor."],
         "x": "Em (3x + 1)², a derivada é 2(3x + 1) · 3. Sem o 3 (a derivada de dentro), a conta sai errada."},
        {"k": "conceito", "tema": "Regra da cadeia para f(g(x))", "pergunta": r"Para $y = f(g(x))$, quanto vale $\dfrac{dy}{dx}$?",
         "opcoes": [r"$f'(g(x)) \cdot g'(x)$", r"$f'(x) \cdot g'(x)$", r"$f'(g'(x))$", r"$f(g'(x))$"],
         "correta": 0,
         "porques": ["", "A derivada de fora precisa ser avaliada em $g(x)$, e não em x.", "Não se compõe derivada com derivada: a de fora é avaliada em $g(x)$ e multiplicada por $g'(x)$.", "Isso nem é uma derivada: é f aplicada a $g'(x)$."],
         "passos": ["Chame $u = g(x)$. Então $y = f(u)$.",
                    r"$\dfrac{dy}{du} = f'(u) = f'(g(x))$ e $\dfrac{du}{dx} = g'(x)$.",
                    r"Multiplique: $\dfrac{dy}{dx} = f'(g(x)) \cdot g'(x)$."],
         "x": "A derivada de fora é avaliada no valor de dentro, g(x), e multiplicada pela derivada de dentro."},
        {"k": "conceito", "pergunta": "Por que o backpropagation calcula de trás para a frente?",
         "opcoes": ["Porque as derivadas das camadas finais são reaproveitadas para calcular as das camadas anteriores", "Porque a perda fica na primeira camada", "Porque é mais fácil de programar ao contrário", "Não há motivo: a ordem não importa"],
         "correta": 0,
         "porques": ["", "A perda fica no fim da rede, depois da última camada.", "O motivo não é facilidade: é eficiência, reaproveitar contas.", "A ordem importa muito: na ordem certa, cada derivada é calculada uma vez só."],
         "passos": ["Todo gradiente começa na perda, que fica no fim da rede.",
                    "O gradiente de uma camada depende do gradiente da camada seguinte (regra da cadeia).",
                    "Indo de trás para a frente, cada camada recebe esse gradiente pronto e o reaproveita, sem repetir contas."],
         "x": "Começando pela perda, cada camada recebe o gradiente pronto da camada seguinte e só multiplica pela sua derivada local. Assim nenhuma conta se repete."},
    ],

    "Derivadas de funções de ativação (Sigmoide, Tanh, ReLU, GeLU)": [
        conta("sigd"), conta("relud"), conta("tanhd"), conta("vanish"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            z = np.array([-2.0, 0.0, 3.0])
            print(np.maximum(0, z))
         '''),
         "opcoes": ["[0. 0. 3.]", "[-2.  0.  3.]", "[0 0 3]", "[2. 0. 3.]"],
         "correta": 0,
         "porques": ["", "O −2 não sobrevive: a ReLU troca os negativos por 0.", "z é um array de floats, então a saída também é float: 0. e 3., com ponto.", "A ReLU não tira o módulo: os negativos viram 0, e não positivos."],
         "passos": ["<code>np.maximum(0, z)</code> compara cada elemento com 0 e fica com o maior.",
                    "−2,0 → 0,0; 0,0 → 0,0; 3,0 → 3,0.",
                    "Como z é float, o resultado é <code>[0. 0. 3.]</code>."],
         "x": "A ReLU é max(0, z): deixa passar os positivos e zera os negativos. No NumPy, é uma linha só, <code>np.maximum(0, z)</code>."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            s = 1 / (1 + np.exp(-0.0))
            print(s, s * (1 - s))
         '''),
         "opcoes": ["0.5 0.25", "0.0 0.0", "1.0 0.0", "0.5 0.5"],
         "correta": 0,
         "porques": ["", "A sigmoide nunca dá 0: em z = 0, ela vale exatamente a metade.", r"1 é o limite para z muito grande. Em z = 0, $\sigma = 0{,}5$.", r"A segunda conta é $\sigma(1 - \sigma) = 0{,}5 \cdot 0{,}5 = 0{,}25$, e não 0,5."],
         "passos": [r"$\sigma(0) = \dfrac{1}{1 + e^{0}} = \dfrac{1}{2} = 0{,}5$.",
                    r"Derivada: $\sigma(1 - \sigma) = 0{,}5 \cdot 0{,}5 = 0{,}25$.",
                    "O print mostra <code>0.5 0.25</code>."],
         "x": "A derivada da sigmoide atinge o máximo, 0,25, em z = 0. Em qualquer outro ponto ela é menor: é a raiz do problema do gradiente que some."},
        {"k": "conceito", "pergunta": "Por que as redes profundas trocaram a sigmoide pela ReLU nas camadas escondidas?",
         "opcoes": ["A derivada da ReLU é 1 nos positivos, então o gradiente não encolhe camada após camada", "Porque a ReLU é uma curva mais suave", "Porque a ReLU dá probabilidades", "Porque a sigmoide não tem derivada"],
         "correta": 0,
         "porques": ["", "A ReLU tem uma quina no zero: é menos suave que a sigmoide, e não mais.", "Quem dá valores entre 0 e 1 (como probabilidades) é a sigmoide; a ReLU vai de 0 ao infinito.", "A sigmoide tem derivada em todo ponto, σ(1 − σ). O problema é que ela é pequena."],
         "passos": ["No backpropagation, o gradiente é multiplicado pela derivada da ativação em cada camada.",
                    "A derivada da sigmoide é no máximo 0,25: com 10 camadas, o gradiente encolhe pelo menos 0,25¹⁰ ≈ 10⁻⁶ vezes.",
                    "A derivada da ReLU é 1 nos neurônios ativos: o gradiente passa sem encolher."],
         "x": "Com a sigmoide, cada camada multiplica o gradiente por no máximo 0,25. Com a ReLU, os neurônios ativos passam o gradiente inteiro."},
        {"k": "conceito", "pergunta": "O que é a ReLU \"morta\" (dying ReLU)?",
         "opcoes": ["Um neurônio que só recebe z negativo: a derivada é 0 e ele para de aprender", "Uma ReLU que sempre devolve 1", "Uma ReLU com taxa de aprendizado zero", "Um erro de digitação no código"],
         "correta": 0,
         "porques": ["", "A ReLU nunca devolve sempre 1: ela devolve z, quando positivo, ou 0.", "A taxa de aprendizado é do otimizador, e não da ReLU. O neurônio morto tem gradiente zero.", "É um fenômeno do treino, e não um erro no código."],
         "passos": ["Suponha que os pesos de um neurônio levam z a ficar negativo para todas as entradas.",
                    "Então a saída é sempre 0, e a derivada da ReLU também é 0.",
                    "Com gradiente zero, os pesos do neurônio nunca mudam: ele não volta a ativar."],
         "x": "Se os pesos levam z para sempre abaixo de 0, a saída e o gradiente ficam em 0. Variantes como Leaky ReLU e GeLU deixam passar um pouco nos negativos."},
        {"k": "conceito", "pergunta": "Qual ativação é usada nos Transformers modernos, como os GPTs?",
         "opcoes": ["GeLU (ou variantes como SwiGLU)", "Degrau (0 ou 1)", "Só a sigmoide", "Nenhuma: Transformers não têm ativação"],
         "correta": 0,
         "porques": ["", "O degrau tem derivada zero em quase todo lugar: não dá para treinar com gradiente.", "A sigmoide aparece em portas (como no SwiGLU), mas a ativação das camadas feed-forward é a GeLU ou uma variante.", "Têm, sim: a camada feed-forward de cada bloco usa uma ativação não linear."],
         "passos": ["Cada bloco do Transformer tem uma camada feed-forward: sobe a dimensão, aplica a ativação e desce.",
                    "O GPT-2 e o BERT usam a GeLU; modelos mais novos, como o Llama, usam a SwiGLU.",
                    "As duas são suaves (sem quina) e deixam passar um pouco dos negativos."],
         "x": "A GeLU parece uma ReLU suave: quase zero nos negativos, quase a identidade nos positivos, e com derivada sem quinas."},
        {"k": "conceito", "pergunta": "A saída da tanh fica entre…",
         "opcoes": ["−1 e 1", "0 e 1", "0 e infinito", "−infinito e infinito"],
         "correta": 0,
         "porques": ["", "Entre 0 e 1 fica a sigmoide. A tanh é centrada no zero e vai até −1.", "De 0 ao infinito é a faixa da ReLU.", "A tanh satura: por mais extremo que seja z, a saída não passa de ±1."],
         "passos": [r"$\tanh z = \dfrac{e^z - e^{-z}}{e^z + e^{-z}}$.",
                    "Para z muito positivo, a fração tende a 1; para z muito negativo, a −1.",
                    "Em z = 0, vale 0: a saída fica sempre entre −1 e 1."],
         "x": "A tanh é uma sigmoide esticada e centralizada no zero: tanh(z) = 2σ(2z) − 1."},
    ],

    "Derivadas parciais e o vetor Gradiente (nabla f)": [
        conta("parcial"), conta("parcial"), conta("grad"), conta("graddir"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            def L(w):
                return 2 * w[0] ** 2 + 3 * w[1] ** 2
            w = np.array([1.0, -1.0])
            h = 1e-5
            g = [(L(w + h * e) - L(w - h * e)) / (2 * h) for e in np.eye(2)]
            print(np.round(g, 3))
         '''),
         "opcoes": ["[ 4. -6.]", "[ 2. -3.]", "[4. 6.]", "[ 4. -6.  0.]"],
         "correta": 0,
         "porques": ["", "Faltou o 2 que desce do quadrado: a derivada de 2w₀² é 4w₀, e a de 3w₁² é 6w₁.", "O sinal da 2ª componente vem de w₁ = −1: 6·(−1) = −6.", "O gradiente tem uma componente por peso: são 2 pesos, então 2 componentes."],
         "passos": ["<code>np.eye(2)</code> dá as direções (1, 0) e (0, 1): mexe um peso de cada vez.",
                    "Na 1ª direção, a diferença central estima ∂L/∂w₀ = 4w₀ = 4.",
                    "Na 2ª, estima ∂L/∂w₁ = 6w₁ = −6. Arredondando para 3 casas: <code>[ 4. -6.]</code>."],
         "x": "O gradiente numérico mexe um parâmetro de cada vez e mede quanto a perda muda. É lento (duas avaliações por parâmetro), mas ótimo para conferir o gradiente do backpropagation."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            g = np.array([3.0, 4.0])
            print(-g / np.linalg.norm(g))
         '''),
         "opcoes": ["[-0.6 -0.8]", "[0.6 0.8]", "[-3. -4.]", "[-0.8 -0.6]"],
         "correta": 0,
         "porques": ["", "Faltou o sinal de menos: −g aponta para a descida, ao contrário do gradiente.", "Faltou dividir pela norma, 5: o resultado tem tamanho 1.", "As coordenadas trocaram de lugar: −3/5 = −0,6 vem primeiro."],
         "passos": ["A norma de g = (3, 4) é √(9 + 16) = 5.",
                    "−g / 5 = (−3/5, −4/5) = <code>[-0.6 -0.8]</code>."],
         "x": "−∇L / ‖∇L‖ é a direção de descida mais rápida, com tamanho 1. Separar a direção do tamanho deixa a taxa de aprendizado decidir sozinha o tamanho do passo."},
        {"k": "conceito", "tema": "O que é uma derivada parcial", "pergunta": r"O que é uma derivada parcial $\dfrac{\partial f}{\partial x}$?",
         "opcoes": ["A inclinação de f quando só x muda e as outras variáveis ficam congeladas", "A derivada de f em relação a todas as variáveis juntas", "Metade da derivada", "O valor de f no ponto x"],
         "correta": 0,
         "porques": ["", "Todas juntas formam o gradiente (um vetor de parciais). A parcial olha uma variável só.", "O nome “parcial” não é sobre metade: é sobre mexer em parte das variáveis.", "O valor de f é a altura, e não a inclinação."],
         "passos": ["Congele todas as variáveis, menos x: f vira uma função só de x.",
                    "Derive essa função normalmente.",
                    r"O resultado é $\dfrac{\partial f}{\partial x}$: quanto f muda quando só x se mexe."],
         "x": "Congela tudo e mexe numa variável só. Cada peso de uma rede tem a sua derivada parcial."},
        {"k": "conceito", "tema": "Para onde aponta o gradiente", "pergunta": r"Para onde aponta o gradiente $\nabla f$?",
         "opcoes": ["Para a direção de maior subida de f", "Para a direção de maior descida de f", "Sempre para a origem", "Para onde f é zero"],
         "correta": 0,
         "porques": ["", "A maior descida é o sentido oposto, −∇f: é para lá que a descida do gradiente anda.", "A direção do gradiente depende de f e do ponto, e não da origem.", "O gradiente aponta para onde f cresce mais rápido, e não para onde ela zera."],
         "passos": [r"Andando um pouquinho numa direção unitária u, f muda cerca de $\nabla f \cdot u$.",
                    r"Esse produto escalar é máximo quando u aponta na mesma direção de $\nabla f$.",
                    r"Então $\nabla f$ aponta para a maior subida, e $-\nabla f$, para a maior descida."],
         "x": "Por isso a descida do gradiente anda no sentido contrário, −∇f."},
        {"k": "conceito", "pergunta": "Como o gradiente se relaciona com as curvas de nível de f?",
         "opcoes": ["É perpendicular a elas", "É paralelo a elas", "Fica sempre dentro da menor curva", "Não tem relação"],
         "correta": 0,
         "porques": ["", "Paralelo seria andar pela curva de nível, onde f não muda: o oposto da maior subida.", "O gradiente é uma direção em cada ponto, e não uma região.", "Tem relação direta: ele cruza as curvas de nível em ângulo reto."],
         "passos": ["Ao longo de uma curva de nível, f é constante: a derivada nessa direção é zero.",
                    r"A derivada numa direção u é $\nabla f \cdot u$. Ser zero significa que $\nabla f$ é perpendicular a u.",
                    "Então o gradiente é perpendicular à curva de nível em cada ponto."],
         "x": "Andando pela curva de nível, f não muda. A direção de maior mudança é a que cruza as curvas em ângulo reto."},
        {"k": "conceito", "pergunta": "Num modelo com 1 milhão de pesos, quantas componentes tem o gradiente da perda?",
         "opcoes": ["1 milhão: uma derivada parcial para cada peso", "Uma só", "Duas: x e y", "Depende do número de exemplos"],
         "correta": 0,
         "porques": ["", "Uma só seria a perda (um número). O gradiente tem uma componente para cada peso.", "x e y são só o exemplo com duas variáveis; aqui há 1 milhão.", "O número de exemplos muda o valor do gradiente (ele é uma média sobre os exemplos), e não o tamanho."],
         "passos": ["A perda é uma função de todos os pesos: L(w₁, …, w₁₀₀₀₀₀₀).",
                    "O gradiente junta uma derivada parcial para cada variável.",
                    "Então ele tem 1 milhão de componentes, o mesmo formato dos parâmetros."],
         "x": "O gradiente tem o mesmo formato dos parâmetros. O backpropagation calcula todas essas derivadas num único caminho de volta."},
    ],

    "Matriz Jacobiana e Matriz Hessiana (curvatura da loss)": [
        conta("hess"), conta("sela"), conta("jacob"), conta("sela"),
        {"k": "saida", "codigo": c('''
            import numpy as np
            H = np.array([[2.0, 0.0], [0.0, -4.0]])
            print(np.linalg.eigvalsh(H))
         '''),
         "opcoes": ["[-4.  2.]", "[ 2. -4.]", "[2. 4.]", "[-2.  4.]"],
         "correta": 0,
         "porques": ["", "São os mesmos números, mas a <code>eigvalsh</code> devolve em ordem crescente: o −4 vem primeiro.", "O sinal importa: o −4 da diagonal é um autovalor negativo.", "Os autovalores de uma matriz diagonal são os números da diagonal, 2 e −4, sem trocar sinais."],
         "passos": ["H é diagonal: os autovalores são os números da diagonal, 2 e −4.",
                    "A <code>eigvalsh</code> (para matrizes simétricas) devolve em ordem crescente: <code>[-4.  2.]</code>.",
                    "Um positivo e um negativo: a função curva para cima numa direção e para baixo na outra, num ponto de sela."],
         "x": "Os sinais dos autovalores da Hessiana classificam um ponto crítico: todos positivos, mínimo; todos negativos, máximo; sinais misturados, sela."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            H = np.array([[2.0, 1.0], [1.0, 2.0]])
            vals = np.linalg.eigvalsh(H)
            print(vals, "mínimo" if (vals > 0).all() else "sela")
         '''),
         "opcoes": ["[1. 3.] mínimo", "[1. 3.] sela", "[2. 2.] mínimo", "[-1.  3.] sela"],
         "correta": 0,
         "porques": ["", "Os dois autovalores são positivos, então <code>(vals &gt; 0).all()</code> é True e sai “mínimo”.", "2 e 2 são os números da diagonal, mas a matriz não é diagonal: o 1 fora dela muda os autovalores.", "Os autovalores são 1 e 3; nenhum é negativo."],
         "passos": [r"Autovalores de $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$: na direção (1, 1), a matriz estica por 3; na direção (1, −1), por 1.",
                    "A <code>eigvalsh</code> devolve em ordem crescente: <code>[1. 3.]</code>.",
                    "Os dois são positivos, então o código imprime <code>mínimo</code>."],
         "x": "Uma Hessiana com todos os autovalores positivos (definida positiva) indica um mínimo: a função curva para cima em todas as direções, como uma tigela."},
        {"k": "conceito", "tema": "Formato da Jacobiana", "pergunta": r"A Jacobiana de uma função $F: \mathbb{R}^n \to \mathbb{R}^m$ tem formato…",
         "opcoes": ["m × n: uma linha por saída e uma coluna por entrada", "n × n", "m × m", "1 × n"],
         "correta": 0,
         "porques": ["", "n × n só quando há tantas saídas quanto entradas (m = n).", "m × m ignora as entradas: cada linha tem uma derivada para cada uma das n entradas.", "1 × n é o caso de uma saída só (m = 1): o gradiente deitado."],
         "passos": ["A função tem m saídas, e cada uma tem n derivadas parciais (uma por entrada).",
                    "Na Jacobiana, cada saída vira uma linha, com as suas n derivadas.",
                    "São m linhas e n colunas: m × n."],
         "x": "Cada linha é o gradiente de uma das m saídas, com n derivadas parciais."},
        {"k": "conceito", "pergunta": "Por que métodos que usam a Hessiana não são usados em redes grandes?",
         "opcoes": ["A Hessiana tem n² entradas: com milhões de pesos, nem cabe na memória", "Porque a Hessiana não existe em redes neurais", "Porque são sempre mais lentos para convergir", "Porque só funcionam com uma variável"],
         "correta": 0,
         "porques": ["", "Existe, sim: a perda tem derivadas segundas. O problema é o tamanho.", "Em número de passos, métodos de segunda ordem costumam convergir mais rápido; o custo de cada passo é que é proibitivo.", "Funcionam com várias variáveis; o método de Newton usa a Hessiana inteira."],
         "passos": ["A Hessiana tem uma entrada para cada par de pesos: n × n = n².",
                    "Com n = 10⁹ pesos, seriam 10¹⁸ números: nem cabe na memória, muito menos dá para inverter.",
                    "Por isso os otimizadores usam só informação barata da curvatura, como o Adam, que guarda uma escala por peso."],
         "x": "Com 1 bilhão de pesos, a Hessiana teria 10¹⁸ números. Otimizadores como o Adam usam só uma aproximação barata da curvatura, por coordenada."},
        {"k": "conceito", "pergunta": "Em alta dimensão, a maioria dos pontos críticos da perda (gradiente zero) são…",
         "opcoes": ["Pontos de sela", "Mínimos globais", "Máximos locais", "Mínimos locais ruins"],
         "correta": 0,
         "porques": ["", "Mínimos globais são raros: exigem curvatura positiva em todas as direções e o menor valor possível.", "Um máximo exige curvatura negativa em todas as direções, tão improvável quanto um mínimo.", "Um mínimo local exige todas as direções curvando para cima; com milhões de direções, isso é raro."],
         "passos": ["Num ponto crítico, cada direção principal da Hessiana curva para cima ou para baixo.",
                    "Um mínimo exige todas para cima; um máximo, todas para baixo.",
                    "Com milhões de direções, o mais provável é uma mistura: um ponto de sela."],
         "x": "Para ser mínimo, a curvatura precisa ser positiva em todas as direções. Com milhões delas, quase sempre alguma desce."},
        {"k": "conceito", "pergunta": "O que a Hessiana mede?",
         "opcoes": ["A curvatura da função: como a inclinação muda", "A inclinação da função", "O valor mínimo da função", "O número de variáveis"],
         "correta": 0,
         "porques": ["", "A inclinação é o gradiente (as derivadas primeiras). A Hessiana tem as derivadas segundas.", "A Hessiana ajuda a classificar um ponto como mínimo, mas não dá o valor da função.", "O número de variáveis é só o tamanho da Hessiana (n × n)."],
         "passos": ["As derivadas primeiras (o gradiente) dizem a inclinação.",
                    "As derivadas segundas dizem como essa inclinação muda quando você anda: a curvatura.",
                    "A Hessiana junta todas as derivadas segundas numa matriz."],
         "x": "O gradiente diz para onde a função sobe; a Hessiana diz se essa subida acelera (curva para cima) ou freia (curva para baixo)."},
    ],

    "Algoritmo de Descida do Gradiente (Vanilla Gradient Descent)": [
        conta("gdpasso"), conta("gd2"), conta("gdlr"), conta("minibatch"),
        {"k": "saida", "codigo": c('''
            w, eta = 0.0, 0.2
            for passo in range(3):
                grad = 2 * (w - 3)
                w = w - eta * grad
            print(round(w, 3))
         '''),
         "opcoes": ["2.352", "3.0", "1.2", "-2.352"],
         "correta": 0,
         "porques": ["", "3 é o mínimo, mas 3 passos não chegam lá: cada um anda 40% do que falta.", "1,2 é o valor depois do 1º passo; o laço dá 3 passos.", "O sinal está trocado: a descida leva w de 0 em direção a 3, que é positivo."],
         "passos": ["Gradiente: 2(w − 3). Cada passo faz w ← w − 0,2·2(w − 3) = w + 0,4(3 − w).",
                    "Passo 1: 0 + 0,4·3 = 1,2. Passo 2: 1,2 + 0,4·1,8 = 1,92. Passo 3: 1,92 + 0,4·1,08 = 2,352.",
                    "O print mostra <code>2.352</code>."],
         "x": "Numa parábola, cada passo da descida anda uma fração fixa da distância até o mínimo (aqui, 40%). Por isso a aproximação é rápida no começo e cada vez mais lenta perto do fim."},
        {"k": "saida", "codigo": c('''
            w, eta = 1.0, 1.1
            for _ in range(4):
                w = w - eta * 2 * w      # L = w², gradiente 2w
            print(round(w, 4))
         '''),
         "opcoes": ["2.0736", "0.0", "-1.2", "1.0"],
         "correta": 0,
         "porques": ["", "Com essa taxa, w não converge para 0: cada passo multiplica w por −1,2, e o módulo cresce.", "−1,2 é o valor depois de 1 passo; o laço dá 4.", "w muda a cada passo: com η = 1,1, ele é multiplicado por −1,2."],
         "passos": ["Cada passo: w ← w − 1,1·2w = (1 − 2,2)w = −1,2w.",
                    "Quatro passos: 1 → −1,2 → 1,44 → −1,728 → 2,0736.",
                    "O print mostra <code>2.0736</code>: o módulo cresce, e o treino diverge."],
         "x": r"Na parábola $L = w^2$, a descida só converge se o fator $1 - 2\eta$ ficar entre −1 e 1, ou seja, com $0 \lt \eta \lt 1$. Acima disso, cada passo piora: é a divergência."},
        {"k": "conceito", "pergunta": "Por que o mini-batch é o padrão, em vez de usar todos os dados a cada passo?",
         "opcoes": ["Passos rápidos e paralelos na GPU, com um gradiente que já é uma boa estimativa", "Porque usar todos os dados dá um gradiente errado", "Porque o mini-batch sempre acha o mínimo global", "Porque dispensa a taxa de aprendizado"],
         "correta": 0,
         "porques": ["", "Usar todos os dados dá o gradiente exato; o problema é o custo de cada passo.", "Nenhum método garante o mínimo global numa rede neural.", "A taxa de aprendizado continua necessária com mini-batch."],
         "passos": ["O gradiente do dataset inteiro é a média dos gradientes de cada exemplo.",
                    "Uma amostra de 64 ou 256 exemplos estima essa média bem, por uma fração do custo.",
                    "Com passos baratos (e paralelos na GPU), dá para dar muito mais passos no mesmo tempo, e o ruído ainda ajuda a escapar de pontos de sela."],
         "x": "O gradiente de 64 ou 256 exemplos já aponta para perto da direção certa e custa muito menos que o do dataset inteiro."},
        {"k": "conceito", "pergunta": "Qual é o sintoma de uma taxa de aprendizado grande demais?",
         "opcoes": ["A perda oscila ou explode em vez de cair", "A perda cai devagar demais", "A perda fica exatamente zero", "O modelo para de usar memória"],
         "correta": 0,
         "porques": ["", "Cair devagar demais é o sintoma da taxa pequena.", "Perda exatamente zero não é sintoma de taxa grande (e é rara em qualquer caso).", "A taxa de aprendizado não muda o uso de memória."],
         "passos": ["Com a taxa grande, cada passo passa do fundo do vale e cai do outro lado.",
                    "Se o passo é grande demais, ele cai mais alto do que estava: a perda sobe.",
                    "Repetindo, a perda oscila ou explode, até virar NaN."],
         "x": "Os passos passam do mínimo e caem do outro lado, cada vez mais longe. É o primeiro ajuste a fazer quando a perda vira NaN."},
        {"k": "conceito", "pergunta": "Perto do mínimo, os passos ficam menores mesmo com a taxa η fixa. Por quê?",
         "opcoes": ["Porque o gradiente fica pequeno perto do mínimo", "Porque η diminui sozinho", "Porque o modelo fica cansado", "Porque a perda vira negativa"],
         "correta": 0,
         "porques": ["", "Na descida do gradiente básica, η é fixo; só muda com um agendamento explícito.", "Modelos não se cansam: o passo depende só de η e do gradiente.", "A perda não precisa ficar negativa; o que diminui é a inclinação dela."],
         "passos": [r"O passo é $\eta \nabla L$: a taxa vezes o gradiente.",
                    "Perto do mínimo, a superfície da perda fica quase plana: o gradiente é pequeno.",
                    "Com η fixo e gradiente pequeno, o passo encolhe sozinho."],
         "x": "O passo é η vezes o gradiente. No fundo do vale a inclinação é quase zero, então o passo também é."},
        {"k": "conceito", "pergunta": "Qual é a regra de atualização da descida do gradiente?",
         "opcoes": [r"$w \leftarrow w - \eta \nabla L$", r"$w \leftarrow w + \eta \nabla L$", r"$w \leftarrow \eta \nabla L$", r"$w \leftarrow w - \nabla L / \eta$"],
         "correta": 0,
         "porques": ["", "Com o sinal de mais, o passo vai a favor do gradiente, morro acima, e a perda aumenta.", "Falta o w atual: o passo é um ajuste no peso, e não o peso novo inteiro.", r"A taxa multiplica o gradiente. Dividir por $\eta$ faria uma taxa pequena dar passos enormes."],
         "passos": [r"O gradiente $\nabla L$ aponta para onde a perda sobe mais rápido.",
                    r"Para descer, ande no sentido oposto: $-\nabla L$.",
                    r"O tamanho do passo é a taxa $\eta$: $w \leftarrow w - \eta \nabla L$."],
         "x": "Anda contra o gradiente (o sinal de menos), num passo do tamanho da taxa de aprendizado."},
    ],

    "Otimizadores modernos: Momentum, RMSprop e Adam": [
        conta("momentum"), conta("rmsprop"), conta("adambias"), conta("momentum"),
        {"k": "saida", "codigo": c('''
            v, beta = 0.0, 0.9
            for g in [1.0, 1.0, 1.0]:
                v = beta * v + (1 - beta) * g
            print(round(v, 3))
         '''),
         "opcoes": ["0.271", "1.0", "0.3", "2.71"],
         "correta": 0,
         "porques": ["", "A média começa em 0 e sobe devagar; em 3 passos ainda não chegou ao gradiente, 1.", "0,3 seria somar 0,1 a cada passo, sem multiplicar o valor anterior por 0,9.", "2,71 é dez vezes o resultado: faltou o (1 − β) = 0,1 multiplicando cada gradiente."],
         "passos": ["Passo 1: 0,9·0 + 0,1·1 = 0,1.",
                    "Passo 2: 0,9·0,1 + 0,1 = 0,19.",
                    "Passo 3: 0,9·0,19 + 0,1 = 0,271."],
         "x": "Uma média móvel que começa em zero demora a alcançar o valor real: depois de t passos, ela vale só 1 − 0,9ᵗ do gradiente. É esse atraso que a correção de viés do Adam conserta."},
        {"k": "saida", "codigo": c('''
            m, b1, t = 0.0, 0.9, 1
            g = 5.0
            m = b1 * m + (1 - b1) * g
            print(round(m, 2), round(m / (1 - b1 ** t), 2))
         '''),
         "opcoes": ["0.5 5.0", "0.5 0.5", "4.5 45.0", "5.0 50.0"],
         "correta": 0,
         "porques": ["", "A segunda conta divide m por 1 − 0,9¹ = 0,1: 0,5 / 0,1 = 5.", "Trocou β e 1 − β: o gradiente novo entra com peso 0,1, e não 0,9.", "Faltou o (1 − β₁) = 0,1 no gradiente: m = 0,1·5 = 0,5, e não 5."],
         "passos": ["m = 0,9·0 + 0,1·5 = 0,5.",
                    "Correção: 1 − 0,9¹ = 0,1, e 0,5 / 0,1 = 5,0.",
                    "O print mostra <code>0.5 5.0</code>."],
         "x": "No primeiro passo, a média m é só 10% do gradiente, porque começou em zero. Dividindo por 1 − β₁ᵗ, a correção de viés recupera a escala certa, e o efeito some com o tempo, quando βᵗ vai a zero."},
        {"k": "conceito", "pergunta": "O Momentum ajuda principalmente…",
         "opcoes": ["a atravessar ravinas sem zigue-zague e a acelerar em vales longos", "a calcular o gradiente exato", "a escolher o tamanho do lote", "a evitar a regra da cadeia"],
         "correta": 0,
         "porques": ["", "O momentum não muda o cálculo do gradiente: só combina os gradientes ao longo do tempo.", "O tamanho do lote é escolhido à parte; o momentum não mexe nele.", "O gradiente continua vindo do backpropagation, com a regra da cadeia."],
         "passos": ["O momentum guarda uma média dos gradientes recentes, como uma velocidade.",
                    "Nas direções em que o gradiente troca de sinal (o zigue-zague de uma ravina), os valores se cancelam na média.",
                    "Na direção em que ele aponta sempre igual, a média cresce, e o passo acelera."],
         "x": "Como uma bola rolando: as oscilações de um lado para o outro se cancelam na média, e a direção que se repete ganha velocidade."},
        {"k": "conceito", "pergunta": "O que o RMSprop faz com cada coordenada do gradiente?",
         "opcoes": ["Divide o passo pela raiz da média dos gradientes ao quadrado daquela coordenada", "Soma 1 a cada coordenada", "Zera as coordenadas pequenas", "Ordena as coordenadas"],
         "correta": 0,
         "porques": ["", "O RMSprop não soma constantes: reescala cada coordenada pelo histórico dela.", "Ele faz quase o contrário: coordenadas com gradiente pequeno ganham passos relativamente maiores.", "A ordem das coordenadas não muda nada no RMSprop."],
         "passos": [r"Para cada peso, mantenha uma média dos gradientes ao quadrado: $s \leftarrow \beta s + (1 - \beta) g^2$.",
                    r"Divida o passo daquele peso por $\sqrt{s}$ (mais um $\epsilon$ pequeno).",
                    "Pesos com gradientes grandes andam devagar, e pesos com gradientes pequenos ganham passos maiores."],
         "x": "Coordenadas com gradientes grandes andam com cuidado; as com gradientes pequenos ganham passos maiores. Cada peso tem a sua escala."},
        {"k": "conceito", "pergunta": "O Adam combina…",
         "opcoes": ["Momentum (1º momento) e RMSprop (2º momento), com correção de viés", "Descida do gradiente e k-NN", "Duas taxas de aprendizado fixas", "Momentum e dropout"],
         "correta": 0,
         "porques": ["", "O k-NN é um algoritmo de classificação, sem nenhuma relação com otimização.", "O Adam tem uma taxa de aprendizado; o que ele ajusta por peso é a escala do passo.", "Dropout é regularização, aplicada no modelo, e não no otimizador."],
         "passos": ["1º momento: $m$, a média móvel dos gradientes (o momentum), que dá a direção.",
                    "2º momento: $v$, a média móvel dos gradientes ao quadrado (o RMSprop), que dá a escala.",
                    r"Com a correção de viés, o passo é $\eta\,\hat m / (\sqrt{\hat v} + \epsilon)$."],
         "x": "O Adam junta duas ideias: seguir a direção média dos gradientes (momentum) e dar a cada peso um passo na sua escala (RMSprop). Por funcionar bem sem muito ajuste, é o otimizador padrão para treinar redes."},
        {"k": "conceito", "pergunta": "Por que o Adam precisa da correção de viés nos primeiros passos?",
         "opcoes": ["As médias começam em zero e ficam pequenas demais no início", "Porque o gradiente é sempre negativo no começo", "Porque a taxa de aprendizado começa em zero", "Não precisa: é só um detalhe estético"],
         "correta": 0,
         "porques": ["", "O sinal do gradiente não importa para a correção: o problema é a escala das médias.", "A taxa de aprendizado é separada (pode até ter warmup); a correção é das médias m e v.", "Sem a correção, os primeiros passos sairiam com a escala errada."],
         "passos": [r"$m_0 = 0$, e $m_1 = 0{,}9 \cdot 0 + 0{,}1 \cdot g_1 = 0{,}1\, g_1$: só 10% do gradiente.",
                    r"Dividindo por $1 - \beta_1^t$ (no 1º passo, $1 - 0{,}9 = 0{,}1$), volta a $g_1$.",
                    r"Com t grande, $\beta_1^t \to 0$, e a correção deixa de fazer diferença."],
         "x": "Médias móveis que começam em zero ficam puxadas para zero no início. A correção de viés compensa isso nos primeiros passos e, com o tempo, deixa de ter efeito."},
    ],

    "Taxa de aprendizado (Learning Rate), convergência e pontos de sela": [
        conta("warmup"), conta("cosdecay"), conta("gdlr"), conta("sela"),
        {"k": "saida", "codigo": c('''
            import math
            eta_max, T = 0.01, 100
            for t in [0, 50, 100]:
                print(round(0.5 * eta_max * (1 + math.cos(math.pi * t / T)), 4))
         '''),
         "opcoes": ["0.01\n0.005\n0.0", "0.0\n0.005\n0.01", "0.01\n0.0\n0.01", "0.01\n0.0075\n0.0"],
         "correta": 0,
         "porques": ["", "Está invertido: em t = 0, o cosseno vale 1, e a taxa começa no máximo.", "Em t = 50, o cosseno de π/2 é 0, e a taxa fica na metade, e não em 0. Em t = 100, ela chega a 0.", "No meio do treino, a taxa é exatamente a metade, 0,005: o cosseno de π/2 é 0."],
         "passos": ["t = 0: cos 0 = 1, então 0,5·0,01·(1 + 1) = 0,01.",
                    "t = 50: cos(π/2) = 0, então 0,5·0,01·1 = 0,005.",
                    "t = 100: cos π = −1, então 0,5·0,01·0 = 0,0."],
         "x": "O cosine decay desce a taxa do máximo a zero seguindo meio período de cosseno: devagar no começo, mais rápido no meio e de novo devagar no fim."},
        {"k": "saida", "codigo": c('''
            eta_max, Tw = 0.003, 1000
            for t in [100, 500, 1000]:
                print(round(eta_max * t / Tw, 5))
         '''),
         "opcoes": ["0.0003\n0.0015\n0.003", "0.003\n0.003\n0.003", "0.03\n0.15\n0.3", "0.0003\n0.0015\n0.0015"],
         "correta": 0,
         "porques": ["", "Isso seria a taxa sem warmup. Aqui ela cresce com t: t / Tw vale 0,1, 0,5 e 1.", "Os valores estão 100 vezes maiores: o máximo é 0,003, e não 0,3.", "Em t = 1000 = Tw, o warmup termina e a taxa chega ao máximo, 0,003."],
         "passos": ["A taxa é 0,003 vezes a fração t / Tw.",
                    "t = 100: 0,1 → 0,0003. t = 500: 0,5 → 0,0015. t = 1000: 1 → 0,003.",
                    "Cada valor sai numa linha."],
         "x": "No warmup linear, a taxa cresce em linha reta de zero até o máximo durante os primeiros passos. Depois, costuma vir um decaimento, como o do cosseno."},
        {"k": "conceito", "pergunta": "Para que serve o warmup no começo do treino de LLMs?",
         "opcoes": ["Evitar passos enormes enquanto os pesos e as médias do Adam ainda estão instáveis", "Aquecer a GPU antes do treino", "Aumentar a perda de propósito", "Escolher o tamanho do lote"],
         "correta": 0,
         "porques": ["", "Apesar do nome, não tem nada a ver com temperatura: é a taxa de aprendizado que esquenta aos poucos.", "O objetivo é o oposto: evitar que a perda dispare no começo.", "O tamanho do lote é escolhido à parte; o warmup mexe só na taxa."],
         "passos": ["No início, os pesos são aleatórios, e os gradientes, grandes e instáveis.",
                    "As médias do Adam ainda têm poucas amostras e podem estar distorcidas.",
                    "Começar com taxa baixa e subir aos poucos evita que os primeiros passos estraguem o treino."],
         "x": "No início, as estimativas do Adam são ruidosas e os pesos estão aleatórios. Começar com taxa baixa evita que o treino desande logo nos primeiros passos."},
        {"k": "conceito", "pergunta": "Em alta dimensão, por que mínimos locais ruins são raros?",
         "opcoes": ["Para ser mínimo, a curvatura precisa ser positiva em todas as direções; com tantas, quase sempre alguma desce (ponto de sela)", "Porque a perda é sempre uma parábola", "Porque o Adam pula todos eles", "Porque redes grandes não têm mínimos"],
         "correta": 0,
         "porques": ["", "A perda de uma rede neural não é uma parábola: tem vales, platôs e selas.", "O Adam não pula mínimos de propósito; o argumento vale para qualquer otimizador.", "Redes grandes têm mínimos, sim; o que é raro são os mínimos locais ruins."],
         "passos": ["Num ponto crítico, a curvatura em cada direção é positiva (sobe) ou negativa (desce).",
                    "Para ser um mínimo, todas as direções precisam curvar para cima.",
                    "Com milhões de direções, é muito provável que alguma desça: o ponto vira uma sela, e não um mínimo."],
         "x": "É o argumento de Dauphin et al. (2014): o perigo real são os pontos de sela, onde o gradiente quase zera, e o ruído do mini-batch ajuda a escapar deles."},
        {"k": "conceito", "pergunta": "O que uma taxa de aprendizado pequena demais causa?",
         "opcoes": ["Treino muito lento, que pode parar antes de chegar perto do mínimo", "Divergência imediata", "Perda negativa", "Overfitting garantido"],
         "correta": 0,
         "porques": ["", "Divergência é o problema da taxa grande demais.", "A taxa não mexe no sinal da perda; MSE e entropia cruzada nunca ficam negativos.", "Overfitting depende do modelo e dos dados, e não de a taxa ser pequena."],
         "passos": [r"O passo é $\eta \nabla L$: com $\eta$ minúsculo, cada passo anda quase nada.",
                    "A perda cai, mas muito devagar.",
                    "Com um número fixo de épocas, o treino termina longe do mínimo."],
         "x": "Cada passo anda quase nada. Com um número fixo de épocas, o modelo termina mal treinado."},
        {"k": "conceito", "pergunta": "O que o cosine decay faz com a taxa de aprendizado?",
         "opcoes": ["Faz a taxa cair suavemente do máximo até perto de zero, mais devagar no começo e no fim", "Faz a taxa subir sem parar", "Deixa a taxa constante", "Faz a taxa oscilar entre dois valores para sempre"],
         "correta": 0,
         "porques": ["", "Subir é o que o warmup faz, no começo; o cosine decay desce.", "A taxa muda a cada passo, seguindo o cosseno.", "Usa só meio período do cosseno: desce uma vez, do máximo a zero, sem oscilar."],
         "passos": [r"A fórmula é $\eta_t = \tfrac{1}{2}\eta_{\max}(1 + \cos(\pi t / T))$.",
                    "Em $t = 0$, o cosseno vale 1, e a taxa é o máximo; em $t = T$, vale −1, e a taxa é 0.",
                    "O cosseno é achatado nas pontas: a queda é lenta no começo e no fim, e rápida no meio."],
         "x": "Passos grandes enquanto há muito a aprender, e passos finos no fim para assentar no fundo do vale."},
    ],
}
