# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 4 (Deep Learning), parte 1: de "Neurônio, camadas e pesos" a "Treinar em GPU (Colab)".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
As contas da rede aparecem em NumPy e Python puro (o que o PyTorch faz por dentro); o que é próprio do PyTorch
aparece nas questões de conceito, com o código à mostra.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


SEM_CODIGO = set()

TREINO = {
    # ------------------------------------------------------------------ Neurônio
    "Neurônio, camadas e pesos": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0])
            w = np.array([0.5, -1.0])
            b = 2.0
            z = x @ w + b
            print(z, max(0.0, z))
         '''),
         "opcoes": ["0.5 0.5", "-1.5 0.0", "2.5 2.5", "0.5 0.0"],
         "correta": 0,
         "porques": ["", "−1.5 seria sem o viés: 0.5 − 2.", "2.5 ignoraria o peso −1.0.", "A ReLU mantém os positivos: 0.5 continua 0.5."],
         "passos": ["x @ w = 1 × 0.5 + 2 × (−1) = −1.5.",
                    "Somando o viés: −1.5 + 2 = 0.5.",
                    "ReLU de 0.5 é 0.5: sai <code>0.5 0.5</code>."],
         "x": "Um neurônio faz a soma ponderada mais o viés (0,5 − 2 + 2) e passa o resultado pela ativação; aqui a ReLU, que mantém o positivo."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.ones((32, 784))
            W = np.ones((784, 128))
            b = np.zeros(128)
            print((X @ W + b).shape)
         '''),
         "opcoes": ["(32, 128)", "(784, 128)", "(32, 784)", "(128,)"],
         "correta": 0,
         "porques": ["", "Esse é o formato de W; a saída tem uma linha por exemplo.", "Esse é o formato da entrada.", "Ficam as 32 linhas do lote."],
         "passos": ["(32, 784) @ (784, 128): os 784 de dentro se encontram e somem.",
                    "Ficam 32 linhas e 128 colunas.",
                    "O viés (128,) soma em cada linha: <code>(32, 128)</code>."],
         "x": "Uma camada processa o lote inteiro de uma vez: (32 exemplos × 784 entradas) @ (784 × 128) = 32 exemplos × 128 neurônios."},
        {"k": "saida", "pergunta": "Quantos parâmetros tem a rede 784 → 128 → 10?",
         "codigo": c('''
            camadas = [(784, 128), (128, 10)]
            print(sum(e * s + s for e, s in camadas))
         '''),
         "opcoes": ["101770", "101632", "922", "1003520"],
         "correta": 0,
         "porques": ["", "101632 deixa de fora os 138 vieses.", "922 é só o número de neurônios das três camadas.", "1003520 multiplica as três camadas, o que não faz sentido."],
         "passos": ["Camada 1: 784 × 128 + 128 = 100480.",
                    "Camada 2: 128 × 10 + 10 = 1290.",
                    "Total: <code>101770</code>."],
         "x": "Cada camada densa tem entradas × saídas pesos mais um viés por saída. 784 × 128 + 128 + 128 × 10 + 10."},
        {"k": "saida", "pergunta": "Duas camadas lineares, sem ativação entre elas. O que aparece?",
         "codigo": c('''
            import numpy as np
            W1 = np.array([[2.0, 0.0], [0.0, 3.0]])
            W2 = np.array([[1.0], [1.0]])
            x = np.array([1.0, 1.0])
            print(x @ W1 @ W2, x @ (W1 @ W2))
         '''),
         "opcoes": ["[5.] [5.]", "[5.] [6.]", "[2. 3.] [5.]", "[6.] [5.]"],
         "correta": 0,
         "porques": ["", "A ordem das multiplicações não muda o resultado: dá 5 nos dois.", "[2, 3] é o resultado intermediário, antes de W2.", "x @ W1 @ W2 também dá 5."],
         "passos": ["x @ W1 = [2, 3]; @ W2 = 2 + 3 = 5.",
                    "W1 @ W2 = [[2], [3]]; x @ isso = 5.",
                    "As duas contas dão <code>[5.]</code>: duas camadas lineares são uma só."],
         "x": "Sem ativação, duas camadas lineares equivalem a uma só (W1 @ W2). É a não linearidade que permite à rede aprender formas complexas."},
        {"k": "lacuna", "pergunta": "Complete a multiplicação da camada.",
         "codigo": c('''
            import numpy as np
            X = np.ones((4, 3))
            W = np.ones((3, 2))
            print((X ____ W).shape)
         '''),
         "opcoes": ["@", "*", "+", "-"], "correta": 0, "saida": "(4, 2)",
         "porques": ["", "<code>*</code> é elemento a elemento: (4, 3) e (3, 2) não combinam, ValueError.", "<code>+</code> pede formatos compatíveis: ValueError.", "<code>-</code> pede formatos compatíveis: ValueError."],
         "passos": ["<code>@</code> multiplica matrizes.",
                    "(4, 3) @ (3, 2): o 3 de dentro some.",
                    "Sai <code>(4, 2)</code>."],
         "x": "<code>@</code> é a multiplicação de matrizes: cada saída combina todas as entradas. <code>*</code> só multiplicaria elemento a elemento (e aqui os formatos nem combinam)."},
        {"k": "lacuna", "pergunta": "Complete o tamanho do viés (um por neurônio).",
         "codigo": c('''
            import numpy as np
            X = np.ones((5, 3))
            W = np.ones((3, 4))
            b = np.zeros(____)
            print((X @ W + b).shape)
         '''),
         "opcoes": ["4", "3", "5", "(5, 3)"], "correta": 0, "saida": "(5, 4)",
         "porques": ["", "A saída tem 4 colunas: um viés de 3 não encaixa, ValueError.", "5 é o tamanho do lote, e não dos neurônios: ValueError.", "(5, 3) não combina com (5, 4): ValueError."],
         "passos": ["X @ W tem formato (5, 4).",
                    "O viés precisa de 4 valores, um por neurônio.",
                    "Sai <code>(5, 4)</code>."],
         "x": "O viés tem um valor por neurônio de saída (4), e o broadcasting soma o mesmo vetor a cada exemplo do lote."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            X = np.ones((32, 784))
            W = np.ones((128, 784))
            print((X @ W).shape)
         '''),
         "linha": 3, "correcao": "W = np.ones((784, 128))", "saida": "(32, 128)",
         "passos": ["Na linha 3, (32, 784) @ (128, 784): 784 não bate com 128, ValueError.",
                    "W precisa começar com 784.",
                    "Com (784, 128), sai <code>(32, 128)</code>."],
         "x": "Na multiplicação, as dimensões de dentro precisam bater: (32, 784) @ (784, 128). Com W virado, dá <code>ValueError</code>. (O <code>nn.Linear</code> guarda W transposto e cuida disso sozinho.)"},
        {"k": "erro", "pergunta": "<code>nn.Linear(10, 3)</code> tem 33 parâmetros. Em qual linha está o erro?",
         "codigo": c('''
            entradas, saidas = 10, 3
            params = entradas * saidas
            print(params)
         '''),
         "linha": 2, "correcao": "params = entradas * saidas + saidas", "saida": "33",
         "passos": ["Na linha 2, só os pesos: 10 × 3 = 30.",
                    "Falta um viés por saída: + 3.",
                    "Sai <code>33</code>."],
         "x": "Faltou o viés: um parâmetro extra por neurônio de saída."},
        {"k": "conceito", "pergunta": "Num neurônio com ReLU, para que serve o b em z = w·x + b?",
         "opcoes": ["Desloca o ponto em que o neurônio \"liga\", sem depender das entradas", "Multiplica as entradas", "Escolhe a função de ativação", "Conta os exemplos do lote"],
         "correta": 0,
         "porques": ["", "Quem multiplica as entradas é o w.", "A ativação é escolhida por quem monta a rede.", "O b não conta nada; é um número aprendido."],
         "passos": ["A ReLU liga quando w·x + b passa de 0.",
                    "Mudar b muda esse ponto, sem mexer nas entradas."],
         "x": "Sem viés, a fronteira de cada neurônio passaria sempre pela origem. O b dá liberdade para deslocá-la."},
        {"k": "conceito", "pergunta": "Quantos parâmetros tem <code>nn.Linear(100, 50)</code>?",
         "opcoes": ["5.050", "5.000", "150", "100"],
         "correta": 0,
         "porques": ["", "5.000 deixa de fora os 50 vieses.", "150 é a soma de entradas e saídas.", "100 é só o número de entradas."],
         "passos": ["Pesos: 100 × 50 = 5.000.",
                    "Vieses: 50.",
                    "Total: 5.050."],
         "x": "100 × 50 pesos + 50 vieses. Contar parâmetros ajuda a estimar memória e a ver onde está o tamanho do modelo."},
    ],

    # ------------------------------------------------------------------ Ativações
    "Funções de ativação": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            z = np.array([-2.0, 0.0, 3.0])
            print(np.maximum(0, z), np.round(np.tanh(z), 2))
         '''),
         "opcoes": ["[0. 0. 3.] [-0.96  0.    1.  ]", "[-2.  0.  3.] [-0.96  0.    1.  ]", "[0. 0. 3.] [0.12 0.5  0.95]", "[0. 1. 1.] [-1.  0.  1.]"],
         "correta": 0,
         "porques": ["", "A ReLU zera o −2.", "Esses são valores da sigmoide, e não da tanh.", "A ReLU mantém o 3, e não vira 1."],
         "passos": ["ReLU: −2 vira 0; 0 e 3 ficam.",
                    "tanh: −2 → −0.96; 0 → 0; 3 → 0.995 ≈ 1.",
                    "Sai <code>[0. 0. 3.] [-0.96 0. 1.]</code>."],
         "x": "ReLU zera os negativos e deixa os positivos passarem. Tanh espreme tudo entre −1 e 1, centrada no zero."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            z = np.array([2.0, 1.0, 0.1])
            p = np.exp(z) / np.exp(z).sum()
            print(np.round(p, 2), round(p.sum(), 6))
         '''),
         "opcoes": ["[0.66 0.24 0.1 ] 1.0", "[2.  1.  0.1] 3.1", "[0.65 0.32 0.03] 1.0", "[0.33 0.33 0.33] 1.0"],
         "correta": 0,
         "porques": ["", "Esses são os escores, sem o softmax.", "A exponencial aumenta mais as diferenças: 0.66, 0.24 e 0.1.", "Escores diferentes não dão probabilidades iguais."],
         "passos": ["e² ≈ 7.39; e¹ ≈ 2.72; e⁰·¹ ≈ 1.11. Soma ≈ 11.2.",
                    "Dividindo: 0.66, 0.24 e 0.10.",
                    "A soma é 1.0."],
         "x": "Softmax transforma escores (logits) em probabilidades que somam 1. É a ativação da saída para várias classes."},
        {"k": "saida", "pergunta": "Derivada da sigmoide em z = 0 e em z = 10. O que aparece?",
         "codigo": c('''
            import math

            def dsig(z):
                s = 1 / (1 + math.exp(-z))
                return s * (1 - s)

            print(dsig(0), round(dsig(10), 6))
         '''),
         "opcoes": ["0.25 4.5e-05", "0.5 1.0", "0.25 0.25", "1.0 0.0"],
         "correta": 0,
         "porques": ["", "0.5 é a sigmoide em 0, e não a derivada.", "Em 10 a sigmoide é quase plana: a derivada quase zera.", "Em 0 a derivada é 0.5 × 0.5 = 0.25."],
         "passos": ["Em 0: s = 0.5, derivada 0.5 × 0.5 = 0.25.",
                    "Em 10: s ≈ 0.99995, derivada ≈ 0.99995 × 0.0000454.",
                    "Sai <code>0.25 4.5e-05</code>."],
         "x": "Longe do zero, a sigmoide fica plana e a derivada quase some: o gradiente que desaparece. Em redes profundas, isso trava o aprendizado das primeiras camadas."},
        {"k": "saida", "pergunta": "Derivada da ReLU em cada ponto. O que aparece?",
         "codigo": c('''
            z = [-1.0, 0.5, 3.0]
            print([1.0 if v > 0 else 0.0 for v in z])
         '''),
         "opcoes": ["[0.0, 1.0, 1.0]", "[0.0, 0.5, 3.0]", "[1.0, 1.0, 1.0]", "[-1.0, 1.0, 1.0]"],
         "correta": 0,
         "porques": ["", "Isso é a ReLU, e não a derivada.", "Para −1, a derivada é 0.", "A derivada é 0 para negativos, e não −1."],
         "passos": ["−1.0: não é positivo, 0.0.",
                    "0.5 e 3.0: positivos, 1.0.",
                    "Sai <code>[0.0, 1.0, 1.0]</code>."],
         "x": "Para positivos, a derivada da ReLU é 1: o gradiente passa inteiro, sem encolher. É por isso que ela virou padrão nas camadas ocultas."},
        {"k": "lacuna", "pergunta": "Complete a ReLU vetorizada.",
         "codigo": c('''
            import numpy as np
            z = np.array([-1.5, 2.0])
            print(np.____(0, z))
         '''),
         "opcoes": ["maximum", "minimum", "max", "abs"], "correta": 0, "saida": "[0. 2.]",
         "porques": ["", "<code>minimum</code> fica com os negativos.", "<code>np.max</code> entende o z como eixo: TypeError.", "<code>np.abs</code> não compara com 0."],
         "passos": ["<code>np.maximum</code> compara cada valor com 0.",
                    "−1.5 vira 0; 2.0 fica.",
                    "Sai <code>[0. 2.]</code>."],
         "x": "<code>np.maximum(0, z)</code> compara elemento a elemento. <code>np.max</code> devolveria um único valor (o maior do array)."},
        {"k": "lacuna", "pergunta": "Complete o softmax.",
         "codigo": c('''
            import numpy as np
            z = np.array([1.0, 1.0])
            p = np.exp(z) / np.exp(z).____()
            print(p)
         '''),
         "opcoes": ["sum", "max", "mean", "min"], "correta": 0, "saida": "[0.5 0.5]",
         "porques": ["", "Dividir pelo máximo dá 1 e 1, que somam 2.", "Dividir pela média dá 1 e 1.", "Dividir pelo mínimo dá 1 e 1."],
         "passos": ["e¹ e e¹: iguais.",
                    "Dividindo pela soma (2e): 0.5 cada.",
                    "Sai <code>[0.5 0.5]</code>."],
         "x": "Dividir pela soma garante que as probabilidades somem 1. Escores iguais dão probabilidades iguais."},
        {"k": "erro", "pergunta": "Com escores enormes, o softmax deveria dar [0.5 0.5], mas dá nan. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            z = np.array([1000.0, 1000.0])
            p = np.exp(z) / np.exp(z).sum()
            print(p)
         '''),
         "linha": 3, "correcao": "p = np.exp(z - z.max()) / np.exp(z - z.max()).sum()", "saida": "[0.5 0.5]",
         "passos": ["Na linha 3, e¹⁰⁰⁰ vira infinito, e inf / inf é nan.",
                    "Subtraindo o máximo, os escores viram [0, 0].",
                    "e⁰ / 2 = <code>[0.5 0.5]</code>."],
         "x": "e¹⁰⁰⁰ estoura para infinito, e infinito / infinito dá nan. Subtrair o máximo antes não muda o resultado e evita o estouro."},
        {"k": "erro", "pergunta": "Na saída de uma classificação entre classes excludentes, as probabilidades deveriam somar 1. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            z = np.array([2.0, 2.0])
            p = 1 / (1 + np.exp(-z))
            print(round(p.sum(), 2))
         '''),
         "linha": 3, "correcao": "p = np.exp(z) / np.exp(z).sum()", "saida": "1.0",
         "passos": ["Na linha 3, a sigmoide dá 0.88 para cada classe: soma 1.76.",
                    "Para classes excludentes, o softmax divide pela soma.",
                    "Sai <code>1.0</code>."],
         "x": "A sigmoide trata cada classe sozinha (sim/não para cada uma); as probabilidades não somam 1. Para uma classe entre várias, use softmax."},
        {"k": "conceito", "pergunta": "Por que a ReLU substituiu a sigmoide nas camadas ocultas?",
         "opcoes": ["O gradiente da ReLU não satura para valores positivos, e ela é barata de calcular", "Porque a ReLU dá probabilidades", "Porque a sigmoide não funciona em GPU", "Porque a ReLU tem mais parâmetros"],
         "correta": 0,
         "porques": ["", "Quem dá probabilidade é a sigmoide ou o softmax.", "A sigmoide roda em GPU.", "A ReLU não tem parâmetros."],
         "passos": ["A sigmoide achata nos extremos e o gradiente some.",
                    "A ReLU deixa o gradiente passar inteiro nos positivos."],
         "x": "Com sigmoides empilhadas, o gradiente encolhe a cada camada. A ReLU (e a GELU, nos Transformers) mantém o sinal vivo."},
        {"k": "conceito", "pergunta": "A rede prevê um preço (regressão). Qual ativação usar na última camada?",
         "opcoes": ["Nenhuma (saída linear)", "Softmax", "Sigmoide", "ReLU sempre"],
         "correta": 0,
         "porques": ["", "Softmax é para escolher uma classe.", "Sigmoide limita entre 0 e 1.", "ReLU impede valores negativos, o que nem sempre serve."],
         "passos": ["Um preço pode ser qualquer número.",
                    "A saída linear não limita nada."],
         "x": "Um preço pode ser qualquer número; ativações limitariam a saída. Sigmoide é para sim/não; softmax, para escolher uma classe entre várias."},
    ],

    # ------------------------------------------------------------------ Perda
    "Função de perda": [
        {"k": "saida", "codigo": c('''
            import math
            probs = [0.7, 0.2, 0.1]
            classe_certa = 0
            print(round(-math.log(probs[classe_certa]), 3))
         '''),
         "opcoes": ["0.357", "0.7", "1.204", "2.303"],
         "correta": 0,
         "porques": ["", "0.7 é a probabilidade, e não a perda.", "1.204 seria −log(0.3).", "2.303 seria −log(0.1)."],
         "passos": ["A classe certa (0) recebeu 0.7.",
                    "−ln(0.7) ≈ 0.357.",
                    "Sai <code>0.357</code>."],
         "x": "A entropia cruzada só olha a probabilidade dada à classe certa: −log(0,7). Quanto mais perto de 1, menor a perda."},
        {"k": "saida", "codigo": c('''
            import math
            print(round(-math.log(0.99), 3), round(-math.log(0.01), 3))
         '''),
         "opcoes": ["0.01 4.605", "0.99 0.01", "4.605 0.01", "0.01 0.01"],
         "correta": 0,
         "porques": ["", "Isso são as probabilidades, e não as perdas.", "Está invertido: 0.99 dá perda pequena.", "Errar com 1% custa muito: 4.605."],
         "passos": ["−ln(0.99) ≈ 0.01.",
                    "−ln(0.01) ≈ 4.605.",
                    "Sai <code>0.01 4.605</code>."],
         "x": "Acertar com convicção custa quase nada; errar com convicção (1% na classe certa) custa muito. A entropia cruzada pune a confiança errada."},
        {"k": "saida", "codigo": c('''
            erros = [1, 1, 10]
            print(sum(e ** 2 for e in erros) / 3, sum(abs(e) for e in erros) / 3)
         '''),
         "opcoes": ["34.0 4.0", "4.0 34.0", "12.0 4.0", "34.0 12.0"],
         "correta": 0,
         "porques": ["", "Está invertido: o MSE (quadrado) é o maior.", "12 é a soma dos absolutos.", "12 não é o MAE; o MAE divide por 3: 4."],
         "passos": ["MSE: (1 + 1 + 100) / 3 = 34.0.",
                    "MAE: (1 + 1 + 10) / 3 = 4.0.",
                    "Sai <code>34.0 4.0</code>."],
         "x": "O MSE eleva ao quadrado, e o erro de 10 domina (100 de 102). O MAE trata todos igual. Com outliers, MAE ou Huber são mais calmos."},
        {"k": "saida", "pergunta": "Log-softmax calculado do jeito estável. O que aparece?",
         "codigo": c('''
            import numpy as np
            z = np.array([1000.0, 0.0])
            log_soft = z - z.max() - np.log(np.exp(z - z.max()).sum())
            print(np.round(log_soft, 2))
         '''),
         "opcoes": ["[    0. -1000.]", "[nan nan]", "[-inf    0.]", "[0.5 0.5]"],
         "correta": 0,
         "porques": ["", "A conta estável não estoura: não dá nan.", "Está invertido: o maior escore tem log 0.", "Isso seria com escores iguais."],
         "passos": ["z − max = [0, −1000].",
                    "log(e⁰ + e⁻¹⁰⁰⁰) ≈ log 1 = 0.",
                    "Sai <code>[0. -1000.]</code>."],
         "x": "Subtrair o máximo evita o estouro de e¹⁰⁰⁰. O <code>nn.CrossEntropyLoss</code> do PyTorch faz isso por dentro: por isso ele recebe logits, e não probabilidades."},
        {"k": "lacuna", "pergunta": "Complete a entropia cruzada da classe certa.",
         "codigo": c('''
            import math
            p_certa = 0.5
            print(round(____math.log(p_certa), 3))
         '''),
         "opcoes": ["-", "", "1 / ", "2 * "], "correta": 0, "saida": "0.693",
         "porques": ["", "Sem o menos, a perda fica negativa.", "1 / log(0.5) não é a entropia cruzada.", "2 × log(0.5) é o dobro, com sinal errado."],
         "passos": ["ln(0.5) ≈ −0.693.",
                    "Com o menos: 0.693.",
                    "Sai <code>0.693</code>."],
         "x": "−log(p): o log de uma probabilidade é negativo; o sinal de menos deixa a perda positiva."},
        {"k": "lacuna", "pergunta": "Complete o MSE.",
         "codigo": c('''
            import numpy as np
            y, y_hat = np.array([1.0, 2.0]), np.array([1.5, 1.0])
            print(np.mean((y - y_hat) ____ 2))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "0.625",
         "porques": ["", "<code>* 2</code> dobra os erros: média 0.5.", "<code>+ 2</code>: média 2.25.", "<code>// 2</code>: média −0.5."],
         "passos": ["Erros: −0.5 e 1.0.",
                    "Quadrados: 0.25 e 1.0.",
                    "Média: <code>0.625</code>."],
         "x": "(0,25 + 1) / 2. Para regressão, o MSE é a perda padrão."},
        {"k": "erro", "pergunta": "A perda deveria usar a probabilidade da classe certa (índice 0). Em qual linha está o erro?",
         "codigo": c('''
            import math
            probs = [0.7, 0.2, 0.1]
            classe_certa = 0
            perda = -math.log(probs[1])
            print(round(perda, 3))
         '''),
         "linha": 4, "correcao": "perda = -math.log(probs[classe_certa])", "saida": "0.357",
         "passos": ["Na linha 4, usa a classe 1: −ln(0.2) ≈ 1.609.",
                    "A classe certa é a 0.",
                    "−ln(0.7) ≈ <code>0.357</code>."],
         "x": "A entropia cruzada olha só a classe correta. Pegar outra posição mede uma coisa sem sentido."},
        {"k": "erro", "pergunta": "Uma probabilidade exatamente 0 quebra a conta. Em qual linha está o erro?",
         "codigo": c('''
            import math
            p = 0.0
            perda = -math.log(p)
            print(perda > 0)
         '''),
         "linha": 3, "correcao": "perda = -math.log(max(p, 1e-12))", "saida": "True",
         "passos": ["Na linha 3, log(0) não existe: ValueError.",
                    "Limitando p a 1e-12, a conta funciona.",
                    "−ln(1e-12) ≈ 27.6 &gt; 0: <code>True</code>."],
         "x": "log(0) não existe: <code>ValueError</code> (no NumPy e no PyTorch, vira −inf e depois nan). Por isso se limita a probabilidade ou se trabalha com logits."},
        {"k": "conceito", "pergunta": "Por que treinar com entropia cruzada e reportar a acurácia?",
         "opcoes": ["A entropia cruzada é derivável e dá um sinal suave para o gradiente; a acurácia muda aos saltos e não tem gradiente útil", "Porque a acurácia é mais lenta", "Porque a entropia cruzada é mais fácil de explicar", "Não há motivo"],
         "correta": 0,
         "porques": ["", "Não é velocidade.", "A acurácia é que é fácil de explicar.", "Há motivo: a acurácia não dá direção para o gradiente."],
         "passos": ["O treino precisa saber para onde mexer os pesos.",
                    "A entropia cruzada muda suavemente; a acurácia muda aos saltos."],
         "x": "Mexer um pouquinho nos pesos quase nunca muda a acurácia, então não há direção a seguir. A perda precisa ser derivável."},
        {"k": "conceito", "pergunta": "Numa regressão com alguns valores extremos que você não quer que dominem o treino, qual perda usar?",
         "opcoes": ["MAE ou Huber", "MSE", "Entropia cruzada", "Acurácia"],
         "correta": 0,
         "porques": ["", "O MSE eleva ao quadrado e deixa os extremos dominarem.", "Entropia cruzada é para classificação.", "Acurácia não é perda de regressão."],
         "passos": ["Os extremos geram erros grandes.",
                    "MAE e Huber não os elevam ao quadrado."],
         "x": "Huber se comporta como MSE para erros pequenos e como MAE para os grandes: o melhor dos dois mundos."},
    ],

    # ------------------------------------------------------------------ Backprop
    "Backpropagation": [
        {"k": "saida", "codigo": c('''
            x, w, b = 2.0, 3.0, 1.0
            z = w * x + b
            y = z ** 2
            dy_dz = 2 * z
            dz_dw = x
            print(z, y, dy_dz * dz_dw)
         '''),
         "opcoes": ["7.0 49.0 28.0", "7.0 49.0 14.0", "6.0 36.0 24.0", "7.0 49.0 2.0"],
         "correta": 0,
         "porques": ["", "14 é só dy/dz; falta multiplicar por x.", "Isso seria sem o viés: z = 6.", "2 é só dz/dw."],
         "passos": ["z = 3 × 2 + 1 = 7; y = 49.",
                    "dy/dz = 14; dz/dw = 2.",
                    "dy/dw = 14 × 2 = 28."],
         "x": "Regra da cadeia: dy/dw = dy/dz × dz/dw = 2z × x. O forward calcula z e y; o backward multiplica as derivadas locais de trás para frente."},
        {"k": "saida", "pergunta": "Conferência numérica do gradiente (derivada central). O que aparece?",
         "codigo": c('''
            def f(w):
                return (w * 2.0 - 10.0) ** 2

            w, h = 3.0, 1e-5
            numerico = (f(w + h) - f(w - h)) / (2 * h)
            analitico = 2 * (w * 2.0 - 10.0) * 2.0
            print(round(numerico, 4), analitico)
         '''),
         "opcoes": ["-16.0 -16.0", "16.0 -16.0", "-8.0 -16.0", "0.0 -16.0"],
         "correta": 0,
         "porques": ["", "A função desce em w = 3: o sinal é negativo.", "Faltou o fator 2 da regra da cadeia.", "w = 3 não é o mínimo (o mínimo é w = 5)."],
         "passos": ["f(w) = (2w − 10)²; f'(w) = 2(2w − 10) × 2.",
                    "Em w = 3: 2 × (−4) × 2 = −16.",
                    "O numérico também dá −16.0."],
         "x": "Se o gradiente analítico bate com o numérico, o backward está certo. É o teste clássico para quem implementa camadas à mão."},
        {"k": "saida", "pergunta": "Forward e backward numa rede com dois pesos e uma ReLU. O que aparece?",
         "codigo": c('''
            x, y = 1.0, 0.0
            w1, w2 = 0.5, 2.0
            h = max(0.0, w1 * x)
            saida = w2 * h
            perda = (saida - y) ** 2
            d_saida = 2 * (saida - y)
            d_w2 = d_saida * h
            d_h = d_saida * w2
            d_w1 = d_h * (1.0 if w1 * x > 0 else 0.0) * x
            print(perda, d_w2, d_w1)
         '''),
         "opcoes": ["1.0 1.0 4.0", "1.0 4.0 1.0", "0.5 1.0 4.0", "1.0 2.0 2.0"],
         "correta": 0,
         "porques": ["", "Está invertido: d_w2 = 1 e d_w1 = 4.", "A perda é (1 − 0)² = 1.", "d_w2 = 2 × 0.5 = 1 e d_w1 = 4 × 1 = 4."],
         "passos": ["Forward: h = 0.5; saída = 1.0; perda = 1.0.",
                    "d_saida = 2; d_w2 = 2 × 0.5 = 1.0.",
                    "d_h = 2 × 2 = 4; a ReLU deixa passar: d_w1 = 4.0."],
         "x": "O gradiente chega a w1 passando por w2 e pela ReLU. Os valores do forward (h, saída) são reaproveitados no backward: por isso ficam guardados."},
        {"k": "saida", "pergunta": "Em y = x · x + x, o x aparece em dois caminhos. Quanto vale dy/dx em x = 3?",
         "codigo": c('''
            x = 3.0
            dy_dx = x + x + 1
            print(dy_dx)
         '''),
         "opcoes": ["7.0", "6.0", "3.0", "12.0"],
         "correta": 0,
         "porques": ["", "6 é só a parte de x · x; falta o +1.", "3 é o próprio x.", "12 não é a soma dos caminhos."],
         "passos": ["x · x: cada x contribui com o outro: x + x = 6.",
                    "O +x contribui com 1.",
                    "Total: <code>7.0</code>."],
         "x": "Quando uma variável é usada em vários caminhos, os gradientes de cada caminho se somam (2x + 1). O autograd faz exatamente isso."},
        {"k": "lacuna", "pergunta": "Complete a regra da cadeia.",
         "codigo": c('''
            dperda_dsaida, dsaida_dw = -4.0, 3.0
            print(dperda_dsaida ____ dsaida_dw)
         '''),
         "opcoes": ["*", "+", "-", "/"], "correta": 0, "saida": "-12.0",
         "porques": ["", "Somar não é a regra da cadeia.", "Subtrair não é a regra da cadeia.", "Dividir não é a regra da cadeia."],
         "passos": ["A regra da cadeia multiplica.",
                    "−4 × 3.",
                    "Sai <code>-12.0</code>."],
         "x": "As derivadas locais se multiplicam ao longo do caminho. É só isso, repetido camada por camada."},
        {"k": "lacuna", "pergunta": "Complete a derivada numérica central.",
         "codigo": c('''
            def f(w):
                return w ** 2

            w, h = 5.0, 1e-4
            print(round((f(w + h) - f(w - h)) / (____ * h), 3))
         '''),
         "opcoes": ["2", "1", "4", "0.5"], "correta": 0, "saida": "10.0",
         "porques": ["", "Com 1, o resultado dobra: 20.", "Com 4, fica a metade: 5.", "Com 0.5, fica 4 vezes maior: 40."],
         "passos": ["De w − h a w + h a distância é 2h.",
                    "f(5.0001) − f(4.9999) ≈ 0.002.",
                    "0.002 / 0.0002 = <code>10.0</code>."],
         "x": "A distância entre w − h e w + h é 2h. A derivada de w² em 5 é 10."},
        {"k": "erro", "pergunta": "dy/dw para y = (w · x)² deveria dar 24. Em qual linha está o erro?",
         "codigo": c('''
            x, w = 2.0, 3.0
            z = w * x
            y = z ** 2
            dy_dw = 2 * z
            print(dy_dw)
         '''),
         "linha": 4, "correcao": "dy_dw = 2 * z * x", "saida": "24.0",
         "passos": ["Na linha 4, só dy/dz = 2 × 6 = 12.",
                    "Falta dz/dw = x = 2.",
                    "12 × 2 = <code>24.0</code>."],
         "x": "Faltou a derivada local dz/dw = x. Esquecer um fator da cadeia é o erro mais comum em backward feito à mão."},
        {"k": "erro", "pergunta": "Com z negativo, a ReLU deveria bloquear o gradiente. Em qual linha está o erro?",
         "codigo": c('''
            z = -2.0
            d_relu = 1.0
            print(d_relu * 5.0)
         '''),
         "linha": 2, "correcao": "d_relu = 1.0 if z > 0 else 0.0", "saida": "0.0",
         "passos": ["Na linha 2, a derivada fica sempre 1.",
                    "Com z = −2, a ReLU está desligada: derivada 0.",
                    "0 × 5 = <code>0.0</code>."],
         "x": "A derivada da ReLU é 0 para negativos: o neurônio desligado não recebe gradiente. Neurônios que ficam sempre assim são os \"ReLUs mortos\"."},
        {"k": "conceito", "pergunta": "Por que treinar uma rede ocupa mais memória do que só usá-la para prever?",
         "opcoes": ["No treino, as ativações do forward ficam guardadas para o backward calcular os gradientes", "Porque o modelo dobra de tamanho no treino", "Porque o treino usa números com mais casas", "Não ocupa mais"],
         "correta": 0,
         "porques": ["", "O modelo não muda de tamanho.", "A precisão não é o motivo principal.", "Ocupa: as ativações ficam guardadas."],
         "passos": ["O backward precisa dos valores do forward.",
                    "Por isso, no treino, eles ficam todos na memória."],
         "x": "Na inferência, cada ativação é descartada assim que a próxima camada a usa. No treino, todas esperam pelo backward."},
        {"k": "conceito", "pergunta": "Por que a retropropagação é eficiente?",
         "opcoes": ["Reaproveita os cálculos de trás para frente: o gradiente de cada camada usa o da camada seguinte", "Porque calcula cada gradiente do zero", "Porque usa só a última camada", "Porque dispensa a regra da cadeia"],
         "correta": 0,
         "porques": ["", "Calcular do zero é o que ela evita.", "Ela calcula para todas as camadas.", "Ela é a regra da cadeia aplicada de trás para frente."],
         "passos": ["O gradiente de uma camada depende do da camada seguinte.",
                    "Indo de trás para frente, cada conta é feita uma vez só."],
         "x": "Calcular cada gradiente separado custaria uma passada por parâmetro. O backward calcula todos em uma passada só."},
    ],

    # ------------------------------------------------------------------ Otimizadores
    "Gradiente descendente e otimizadores (SGD, Adam)": [
        {"k": "saida", "pergunta": "Três passos de gradiente descendente em f(w) = w², começando em 4. O que aparece?",
         "codigo": c('''
            w, lr = 4.0, 0.1
            for _ in range(3):
                w -= lr * 2 * w
            print(round(w, 4))
         '''),
         "opcoes": ["2.048", "3.7", "0.0", "4.0"],
         "correta": 0,
         "porques": ["", "Cada passo multiplica por 0.8; não subtrai 0.1.", "Em 3 passos não chega a 0.", "w muda a cada passo."],
         "passos": ["Cada passo: w − 0.1 × 2w = 0.8w.",
                    "4 → 3.2 → 2.56 → 2.048.",
                    "Sai <code>2.048</code>."],
         "x": "Cada passo anda contra o gradiente (2w): 4 → 3,2 → 2,56 → 2,048, rumo ao mínimo em 0."},
        {"k": "saida", "pergunta": "O mesmo problema com uma taxa de aprendizado grande demais. O que aparece?",
         "codigo": c('''
            w, lr = 1.0, 1.1
            for _ in range(3):
                w -= lr * 2 * w
            print(round(w, 3))
         '''),
         "opcoes": ["-1.728", "0.0", "1.0", "0.008"],
         "correta": 0,
         "porques": ["", "Com passo grande, w pula o mínimo e não chega a 0.", "w muda: o gradiente não é zero.", "Com passo grande, o tamanho aumenta, e não diminui."],
         "passos": ["Cada passo: w − 2.2w = −1.2w.",
                    "1 → −1.2 → 1.44 → −1.728.",
                    "Cresce em tamanho: diverge."],
         "x": "Com passo grande demais, w pula o mínimo e cai mais longe do outro lado a cada vez: diverge. Taxa alta demais é o primeiro suspeito de uma perda que explode."},
        {"k": "saida", "codigo": c('''
            v, beta = 0.0, 0.9
            for grad in [1.0, 1.0, 1.0]:
                v = beta * v + grad
            print(round(v, 2))
         '''),
         "opcoes": ["2.71", "3.0", "1.0", "0.9"],
         "correta": 0,
         "porques": ["", "O beta encolhe a velocidade anterior: não chega a 3.", "A velocidade acumula: passa de 1.", "0.9 é o beta."],
         "passos": ["Passo 1: 0 + 1 = 1.",
                    "Passo 2: 0.9 + 1 = 1.9.",
                    "Passo 3: 1.71 + 1 = <code>2.71</code>."],
         "x": "O momentum acumula a média dos gradientes: em direções consistentes, a velocidade cresce (1 → 1,9 → 2,71) e o treino acelera."},
        {"k": "saida", "pergunta": "Quantos passos de treino cabem numa época com 1000 exemplos e lotes de 64?",
         "codigo": c('''
            import math
            n, lote = 1000, 64
            print(math.ceil(n / lote))
         '''),
         "opcoes": ["16", "15", "64", "1000"],
         "correta": 0,
         "porques": ["", "15 deixa de fora os 40 que sobram.", "64 é o tamanho do lote.", "1000 é o número de exemplos."],
         "passos": ["1000 / 64 = 15.6.",
                    "<code>ceil</code> arredonda para cima.",
                    "Sai <code>16</code>."],
         "x": "15 lotes cheios e um último de 40 exemplos. Cada lote é um passo do otimizador."},
        {"k": "lacuna", "pergunta": "Complete o passo do gradiente descendente.",
         "codigo": c('''
            w, lr, grad = 2.0, 0.5, 4.0
            w = w ____ lr * grad
            print(w)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "0.0",
         "porques": ["", "Somar sobe a perda: 4.0.", "Com <code>*</code>, vira w × lr × grad: 4.0.", "Com <code>/</code>: 2 / 0.5 × 4 = 16."],
         "passos": ["lr × grad = 2.",
                    "2 − 2 = 0.",
                    "Sai <code>0.0</code>."],
         "x": "O gradiente aponta para onde a perda cresce; o passo vai no sentido contrário."},
        {"k": "lacuna", "pergunta": "O Adam guarda uma média dos gradientes ao quadrado. Complete o termo.",
         "codigo": c('''
            g, beta2 = 3.0, 0.999
            s = (1 - beta2) * g ____ 2
            print(round(s, 4))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "0.009",
         "porques": ["", "<code>g * 2</code> dobra o gradiente: 0.001 × 6 = 0.006.", "<code>+ 2</code> soma 2: 2.003.", "<code>// 2</code> dá 0 (0.003 // 2)."],
         "passos": ["g² = 9.",
                    "(1 − 0.999) × 9 = 0.001 × 9.",
                    "Sai <code>0.009</code>."],
         "x": "Com a média dos quadrados, o Adam divide o passo de cada parâmetro pela raiz dela: parâmetros com gradientes grandes andam com mais cuidado."},
        {"k": "erro", "pergunta": "O w deveria descer até perto do mínimo, mas foge. Em qual linha está o erro?",
         "codigo": c('''
            w, lr = 4.0, 0.1
            for _ in range(3):
                w += lr * 2 * w
            print(round(w, 3))
         '''),
         "linha": 3, "correcao": "    w -= lr * 2 * w", "saida": "2.048",
         "passos": ["Na linha 3, cada passo multiplica w por 1.2: 4 → 4.8 → 5.76 → 6.912.",
                    "Para descer, subtrai: cada passo multiplica por 0.8.",
                    "4 → 3.2 → 2.56 → <code>2.048</code>."],
         "x": "Somar o gradiente é subir a encosta (gradiente ascendente). Para minimizar a perda, subtraia."},
        {"k": "erro", "pergunta": "O momentum com β = 0,9 deveria dar 2.71. Em qual linha está o erro?",
         "codigo": c('''
            v = 0.0
            for grad in [1.0, 1.0, 1.0]:
                v = v + grad
            print(round(v, 2))
         '''),
         "linha": 3, "correcao": "    v = 0.9 * v + grad", "saida": "2.71",
         "passos": ["Na linha 3, sem o β, a velocidade só soma: 1, 2, 3.",
                    "Com β = 0.9: 1, 1.9, 2.71.",
                    "Sai <code>2.71</code>."],
         "x": "Sem o fator β, a velocidade nunca esquece os gradientes antigos e cresce sem limite."},
        {"k": "conceito", "pergunta": "O que o Adam adapta em relação ao SGD simples?",
         "opcoes": ["O tamanho do passo de cada parâmetro, usando médias dos gradientes e dos quadrados", "O número de camadas", "A função de perda", "O tamanho do lote"],
         "correta": 0,
         "porques": ["", "O número de camadas é da arquitetura.", "A perda é escolhida à parte.", "O tamanho do lote é do treino, e não do otimizador."],
         "passos": ["O Adam guarda médias dos gradientes e dos quadrados deles.",
                    "Com isso, cada parâmetro ganha um passo do seu tamanho."],
         "x": "Adam (e AdamW, o padrão nos Transformers) combina momentum com passos adaptativos. Ainda assim, a taxa de aprendizado é o hiperparâmetro mais importante."},
        {"k": "conceito", "pergunta": "Por que usar mini-lotes, em vez de todos os dados, a cada passo?",
         "opcoes": ["Passos mais baratos e frequentes; o ruído do lote ainda ajuda a escapar de pontos ruins", "Porque todos os dados não cabem no disco", "Para treinar menos épocas", "Porque o gradiente com todos os dados é errado"],
         "correta": 0,
         "porques": ["", "O problema não é o disco; é o custo de cada passo.", "As épocas não diminuem por isso.", "O gradiente com todos os dados é exato, só que caro."],
         "passos": ["Um lote pequeno estima o gradiente bem e barato.",
                    "Assim há muitos passos por época, e o ruído ajuda a explorar."],
         "x": "Um lote de 64 já dá uma boa estimativa do gradiente por uma fração do custo. E cabe na memória da GPU."},
    ],

    # ------------------------------------------------------------------ Regularização DL
    "Regularização (dropout, weight decay)": [
        {"k": "saida", "pergunta": "Dropout \"invertido\" com p = 0,5 em 10.000 ativações iguais a 1. O que aparece?",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            a = np.ones(10000)
            p = 0.5
            mascara = rng.random(a.shape) > p
            saida = a * mascara / (1 - p)
            print(round(saida.mean(), 1), sorted(np.unique(saida).tolist()))
         '''),
         "opcoes": ["1.0 [0.0, 2.0]", "0.5 [0.0, 1.0]", "1.0 [1.0]", "2.0 [0.0, 2.0]"],
         "correta": 0,
         "porques": ["", "Os que ficam são divididos por 0.5: viram 2, e a média fica 1.", "Metade das ativações vira 0.", "Metade vira 0: a média é 1, e não 2."],
         "passos": ["Cerca de metade vira 0.",
                    "A outra metade é dividida por 0.5: vira 2.",
                    "Média ≈ 1.0; valores <code>[0.0, 2.0]</code>."],
         "x": "Metade vira 0 e a outra metade é dobrada: a média continua 1. Assim, na avaliação (sem dropout), os valores não mudam de escala."},
        {"k": "saida", "codigo": c('''
            def dropout(x, p, treinando):
                if not treinando:
                    return x
                return [0.0 if i % 2 else v / (1 - p) for i, v in enumerate(x)]

            x = [1.0, 1.0, 1.0, 1.0]
            print(dropout(x, 0.5, True), dropout(x, 0.5, False))
         '''),
         "opcoes": ["[2.0, 0.0, 2.0, 0.0] [1.0, 1.0, 1.0, 1.0]", "[1.0, 1.0, 1.0, 1.0] [2.0, 0.0, 2.0, 0.0]", "[0.5, 0.0, 0.5, 0.0] [1.0, 1.0, 1.0, 1.0]", "[2.0, 0.0, 2.0, 0.0] [2.0, 0.0, 2.0, 0.0]"],
         "correta": 0,
         "porques": ["", "Está invertido: o dropout age no treino.", "Os que ficam são divididos por 0.5: viram 2.", "Fora do treino, o dropout devolve x sem mexer."],
         "passos": ["Treinando: posições ímpares viram 0; pares viram 1 / 0.5 = 2.",
                    "Sem treinar: devolve x.",
                    "Sai <code>[2.0, 0.0, 2.0, 0.0] [1.0, 1.0, 1.0, 1.0]</code>."],
         "x": "O dropout só age no treino. Na avaliação, a rede inteira trabalha: é o que o <code>model.eval()</code> garante. (Aqui a máscara é fixa só para o exemplo ser previsível.)"},
        {"k": "saida", "pergunta": "Um passo de weight decay, sem gradiente da perda. O que aparece?",
         "codigo": c('''
            w, lr, wd, grad = 2.0, 0.1, 0.01, 0.0
            w = w - lr * (grad + wd * w)
            print(round(w, 4))
         '''),
         "opcoes": ["1.998", "2.0", "2.002", "1.8"],
         "correta": 0,
         "porques": ["", "O decay muda o peso mesmo sem gradiente.", "O sinal é de menos: encolhe.", "O decay é wd × w = 0.02, e não w."],
         "passos": ["grad + wd × w = 0 + 0.02.",
                    "lr × 0.02 = 0.002.",
                    "2 − 0.002 = <code>1.998</code>."],
         "x": "Mesmo sem sinal da perda, o peso encolhe um pouco a cada passo. É a versão em gradiente da penalidade L2 (Ridge)."},
        {"k": "saida", "codigo": c('''
            w = [0.5, -1.5, 2.0]
            print(round(0.01 * sum(v * v for v in w), 4))
         '''),
         "opcoes": ["0.065", "0.01", "6.5", "0.04"],
         "correta": 0,
         "porques": ["", "0.01 é só o coeficiente.", "6.5 é a soma sem o 0.01.", "0.04 contaria só o 2.0."],
         "passos": ["Quadrados: 0.25 + 2.25 + 4 = 6.5.",
                    "× 0.01.",
                    "Sai <code>0.065</code>."],
         "x": "Penalidade L2: 0,01 × (0,25 + 2,25 + 4). Somada à perda, ela empurra os pesos para valores menores."},
        {"k": "lacuna", "pergunta": "Complete a escala do dropout invertido.",
         "codigo": c('''
            p = 0.2
            ativacao = 1.0
            print(ativacao / (1 ____ p))
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "1.25",
         "porques": ["", "1 + 0.2 = 1.2: diminui em vez de aumentar.", "1 × 0.2 = 0.2: multiplica por 5.", "1 / 0.2 = 5: divide por 5."],
         "passos": ["Sobram 80%: 1 − 0.2 = 0.8.",
                    "1 / 0.8.",
                    "Sai <code>1.25</code>."],
         "x": "Com 20% desligados, quem sobra é multiplicado por 1/0,8 = 1,25, para a média não mudar."},
        {"k": "lacuna", "pergunta": "Complete para o dropout não agir fora do treino.",
         "codigo": c('''
            def dropout(x, p, treinando):
                if not ____:
                    return x
                return [0.0 for _ in x]

            print(dropout([3.0], 0.5, False))
         '''),
         "opcoes": ["treinando", "p", "x", "True"], "correta": 0, "saida": "[3.0]",
         "porques": ["", "p = 0.5 é verdadeiro: o dropout age.", "x não é vazio: o dropout age.", "<code>not True</code> é False: o dropout age."],
         "passos": ["Fora do treino, <code>treinando</code> é False.",
                    "<code>not False</code> é True: devolve x.",
                    "Sai <code>[3.0]</code>."],
         "x": "No PyTorch, essa chave é o modo do modelo: <code>model.train()</code> liga e <code>model.eval()</code> desliga o dropout."},
        {"k": "erro", "pergunta": "Na hora de prever, o dropout deveria estar desligado. Em qual linha está o erro?",
         "codigo": c('''
            def prever(x, treinando=True):
                return [0.0 if i % 2 else v * 2 for i, v in enumerate(x)] if treinando else x

            print(prever([1.0, 1.0]))
         '''),
         "linha": 4, "correcao": "print(prever([1.0, 1.0], treinando=False))", "saida": "[1.0, 1.0]",
         "passos": ["Na linha 4, o padrão é <code>treinando=True</code>: o dropout age e dá [2.0, 0.0].",
                    "Para prever, passe <code>treinando=False</code>.",
                    "Sai <code>[1.0, 1.0]</code>."],
         "x": "Avaliar com dropout ligado dá resultados aleatórios e piores. É o efeito de esquecer o <code>model.eval()</code>."},
        {"k": "erro", "pergunta": "O weight decay deveria encolher o peso. Em qual linha está o erro?",
         "codigo": c('''
            w, lr, wd = 2.0, 0.1, 0.01
            w = w + lr * wd * w
            print(round(w, 4))
         '''),
         "linha": 2, "correcao": "w = w - lr * wd * w", "saida": "1.998",
         "passos": ["Na linha 2, somar faz o peso crescer: 2.002.",
                    "O decay subtrai.",
                    "2 − 0.1 × 0.01 × 2 = <code>1.998</code>."],
         "x": "Com o sinal de mais, o \"decay\" faz o peso crescer a cada passo, o oposto da regularização."},
        {"k": "conceito", "pergunta": "Por que o dropout reduz o overfitting?",
         "opcoes": ["Desligando neurônios ao acaso, a rede não pode depender de um caminho específico e aprende representações redundantes", "Porque apaga exemplos do treino", "Porque reduz a taxa de aprendizado", "Porque aumenta o tamanho da rede"],
         "correta": 0,
         "porques": ["", "O dropout desliga neurônios, e não exemplos.", "A taxa de aprendizado não muda.", "A rede tem o mesmo tamanho."],
         "passos": ["A cada passo, neurônios diferentes ficam desligados.",
                    "A rede não pode depender de um caminho só e aprende de forma mais robusta."],
         "x": "É como treinar muitas redes menores ao mesmo tempo e, na avaliação, usar a média delas."},
        {"k": "conceito", "pergunta": "No AdamW, o que o weight decay faz?",
         "opcoes": ["Encolhe os pesos a cada passo, como uma regularização L2, separado do passo adaptativo do Adam", "Aumenta a taxa de aprendizado", "Desliga neurônios", "Normaliza as entradas"],
         "correta": 0,
         "porques": ["", "A taxa de aprendizado não muda.", "Quem desliga neurônios é o dropout.", "Normalizar entradas é outra etapa."],
         "passos": ["O weight decay tira um pouco de cada peso a cada passo.",
                    "No AdamW, isso é feito à parte do passo adaptativo."],
         "x": "O \"W\" do AdamW separa o encolhimento dos pesos do ajuste adaptativo, o que funciona melhor que somar L2 à perda."},
    ],

    # ------------------------------------------------------------------ CNN
    "CNNs para imagens": [
        {"k": "saida", "pergunta": "Tamanho da saída de uma convolução: (n + 2p − k) / s + 1. O que aparece?",
         "codigo": c('''
            def saida(n, k, p=0, s=1):
                return (n + 2 * p - k) // s + 1

            print(saida(32, 3), saida(32, 3, p=1), saida(32, 3, p=1, s=2))
         '''),
         "opcoes": ["30 32 16", "32 32 16", "30 30 15", "29 31 16"],
         "correta": 0,
         "porques": ["", "Sem padding, a saída perde 2: 30.", "Com padding 1, mantém 32, e não 30.", "A conta é n − k + 1: 30, e não 29."],
         "passos": ["Sem padding: 32 − 3 + 1 = 30.",
                    "Padding 1: 32 + 2 − 3 + 1 = 32.",
                    "Passo 2: (34 − 3) // 2 + 1 = 16."],
         "x": "Sem padding, um filtro 3×3 \"come\" uma borda de cada lado (32 → 30). Padding 1 mantém o tamanho; passo 2 corta pela metade."},
        {"k": "saida", "pergunta": "Uma convolução 1D com o filtro [1, 0, −1], que detecta variação. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([1, 2, 3, 4])
            filtro = np.array([1, 0, -1])
            print([int(x[i:i + 3] @ filtro) for i in range(len(x) - 2)])
         '''),
         "opcoes": ["[-2, -2]", "[2, 2]", "[1, 2, 3, 4]", "[-2, -2, -2, -2]"],
         "correta": 0,
         "porques": ["", "1 × 1 − 1 × 3 = −2: o sinal é negativo.", "Esses são os dados, sem filtro.", "O filtro de 3 cabe em 2 posições, e não em 4."],
         "passos": ["Janela [1, 2, 3]: 1 − 3 = −2.",
                    "Janela [2, 3, 4]: 2 − 4 = −2.",
                    "Sai <code>[-2, -2]</code>."],
         "x": "O mesmo filtro desliza e faz um produto escalar em cada posição. Em imagens, filtros assim acham bordas; as camadas seguintes combinam bordas em formas."},
        {"k": "saida", "pergunta": "Max pooling 2×2 numa imagem 4×4. O que aparece?",
         "codigo": c('''
            import numpy as np
            img = np.array([[1, 3, 2, 0], [4, 2, 1, 1], [0, 1, 5, 2], [2, 2, 3, 4]])
            print(img.reshape(2, 2, 2, 2).max(axis=(1, 3)))
         '''),
         "opcoes": ["[[4 2]\n [2 5]]", "[[3 2]\n [2 5]]", "[[4 1]\n [2 4]]", "[[1 0]\n [0 2]]"],
         "correta": 0,
         "porques": ["", "O primeiro bloco tem 4, e não 3.", "O bloco superior direito tem 2, e o último tem 5.", "Isso seria o mínimo de cada bloco."],
         "passos": ["Bloco [[1, 3], [4, 2]]: 4. Bloco [[2, 0], [1, 1]]: 2.",
                    "Bloco [[0, 1], [2, 2]]: 2. Bloco [[5, 2], [3, 4]]: 5.",
                    "Sai <code>[[4 2] [2 5]]</code>."],
         "x": "Cada bloco 2×2 vira o seu maior valor: a imagem cai pela metade em cada lado, guardando o sinal mais forte de cada região."},
        {"k": "saida", "pergunta": "Quantos parâmetros tem <code>nn.Conv2d(3, 32, 3)</code>?",
         "codigo": c('''
            entrada, saida_c, k = 3, 32, 3
            print(entrada * saida_c * k * k + saida_c)
         '''),
         "opcoes": ["896", "864", "288", "3072"],
         "correta": 0,
         "porques": ["", "864 deixa de fora os 32 vieses.", "288 conta só um canal.", "3072 não é a conta da convolução."],
         "passos": ["Cada filtro: 3 × 3 × 3 = 27 pesos.",
                    "32 filtros: 864 pesos + 32 vieses.",
                    "Sai <code>896</code>."],
         "x": "32 filtros, cada um 3×3 em 3 canais (27 pesos), mais um viés por filtro. Poucos parâmetros, porque o filtro é reaproveitado em toda a imagem."},
        {"k": "lacuna", "pergunta": "Complete o tamanho da saída (sem padding, passo 1).",
         "codigo": c('''
            n, k = 28, 5
            print(n - k ____ 1)
         '''),
         "opcoes": ["+", "-", "*", "//"], "correta": 0, "saida": "24",
         "porques": ["", "Subtrair 1: 22.", "<code>k * 1</code> é 5: 28 − 5 = 23.", "<code>k // 1</code> é 5: 23."],
         "passos": ["Posições do filtro: n − k + 1.",
                    "28 − 5 + 1.",
                    "Sai <code>24</code>."],
         "x": "28 − 5 + 1 = 24: o filtro de 5 cabe em 24 posições ao longo de 28 pixels."},
        {"k": "lacuna", "pergunta": "Depois das convoluções, 64 canais de 8×8. Complete o tamanho de entrada da camada linear.",
         "codigo": c('''
            canais, altura, largura = 64, 8, 8
            print(canais ____ altura * largura)
         '''),
         "opcoes": ["*", "+", "-", "//"], "correta": 0, "saida": "4096",
         "porques": ["", "64 + 64 = 128.", "64 − 64 = 0.", "64 // 8 × 8 = 64."],
         "passos": ["Cada canal tem 8 × 8 = 64 valores.",
                    "64 canais × 64.",
                    "Sai <code>4096</code>."],
         "x": "O <code>nn.Flatten()</code> achata canais × altura × largura num vetor só: <code>nn.Linear(64 * 8 * 8, 10)</code>."},
        {"k": "erro", "pergunta": "Com padding 1, a saída de 32 com filtro 3 deveria continuar 32. Em qual linha está o erro?",
         "codigo": c('''
            def saida(n, k, p=0, s=1):
                return (n + p - k) // s + 1

            print(saida(32, 3, p=1))
         '''),
         "linha": 2, "correcao": "    return (n + 2 * p - k) // s + 1", "saida": "32",
         "passos": ["Na linha 2, o padding entra uma vez só: 32 + 1 − 3 + 1 = 31.",
                    "O padding vai dos dois lados: 2p.",
                    "32 + 2 − 3 + 1 = <code>32</code>."],
         "x": "O padding entra dos dois lados da imagem: 2p. Errar essa conta é o motivo clássico do erro de formato na primeira <code>nn.Linear</code> depois das convoluções."},
        {"k": "erro", "pergunta": "64 canais de 8×8 achatados dão 4096 valores. Em qual linha está o erro?",
         "codigo": c('''
            canais, lado = 64, 8
            entrada_linear = canais * lado
            print(entrada_linear)
         '''),
         "linha": 2, "correcao": "entrada_linear = canais * lado * lado", "saida": "4096",
         "passos": ["Na linha 2, só um lado: 64 × 8 = 512.",
                    "A imagem tem altura e largura.",
                    "64 × 8 × 8 = <code>4096</code>."],
         "x": "A imagem tem altura e largura: o lado entra duas vezes. Com 512, a camada linear reclamaria do formato."},
        {"k": "conceito", "pergunta": "Ligar uma imagem 224×224×3 a 64 neurônios densos exige 9,6 milhões de pesos; uma convolução 3×3 com 64 filtros, 1.792. Por quê?",
         "opcoes": ["O mesmo filtro pequeno é reaproveitado em todas as posições da imagem", "A convolução ignora a maior parte da imagem", "A convolução usa números menores", "Porque a convolução não tem viés"],
         "correta": 0,
         "porques": ["", "Ela passa por toda a imagem.", "Os números não ficam menores.", "O viés não explica a diferença."],
         "passos": ["Na camada densa, cada pixel tem um peso para cada neurônio.",
                    "Na convolução, o mesmo filtro 3×3 passa por toda a imagem."],
         "x": "Compartilhar pesos é a grande ideia da CNN: um detector de borda serve em qualquer lugar da foto."},
        {"k": "conceito", "pergunta": "Depois de um <code>nn.MaxPool2d(2)</code>, uma imagem 32×32 fica com:",
         "opcoes": ["16×16, mantendo o valor mais forte de cada bloco 2×2", "64×64", "32×32", "2×2"],
         "correta": 0,
         "porques": ["", "Pooling reduz, não aumenta.", "Com 2, o tamanho cai pela metade.", "Cai só pela metade."],
         "passos": ["Cada bloco 2×2 vira um valor.",
                    "32 / 2 = 16 em cada lado."],
         "x": "O pooling reduz o tamanho (menos conta nas camadas seguintes) e dá um pouco de tolerância a pequenos deslocamentos."},
    ],

    # ------------------------------------------------------------------ Transfer learning
    "Transfer learning": [
        {"k": "saida", "pergunta": "Uma ResNet18 congelada com uma cabeça nova de 3 classes. Quantos parâmetros são treinados, e que percentual do total?",
         "codigo": c('''
            congelados = 11_176_512
            cabeca_nova = 512 * 3 + 3
            print(cabeca_nova, round(cabeca_nova / (congelados + cabeca_nova) * 100, 3))
         '''),
         "opcoes": ["1539 0.014", "1536 0.014", "11178051 100.0", "1539 1.5"],
         "correta": 0,
         "porques": ["", "1536 deixa de fora os 3 vieses.", "Isso contaria a base congelada.", "1539 de 11 milhões é bem menos de 1%."],
         "passos": ["Cabeça: 512 × 3 + 3 = 1539.",
                    "Total: 11.178.051.",
                    "1539 / 11.178.051 × 100 ≈ <code>0.014</code>."],
         "x": "Só a cabeça nova aprende: 0,014% dos parâmetros. Por isso transfer learning treina rápido e funciona com poucos dados."},
        {"k": "saida", "codigo": c('''
            camadas = {"conv1": True, "conv2": True, "fc": True}
            for nome in camadas:
                camadas[nome] = nome == "fc"
            print(camadas)
         '''),
         "opcoes": ["{'conv1': False, 'conv2': False, 'fc': True}", "{'conv1': True, 'conv2': True, 'fc': False}", "{'conv1': True, 'conv2': True, 'fc': True}", "{'conv1': False, 'conv2': False, 'fc': False}"],
         "correta": 0,
         "porques": ["", "Está invertido: só a fc fica treinável.", "As camadas conv viram False.", "A fc vira True."],
         "passos": ["Para cada nome, guarda <code>nome == \"fc\"</code>.",
                    "conv1 e conv2: False; fc: True.",
                    "Sai <code>{'conv1': False, 'conv2': False, 'fc': True}</code>."],
         "x": "Congelar é desligar o <code>requires_grad</code> da base, deixando treinável só a cabeça (fc): as camadas que já sabem ver bordas e formas não mudam."},
        {"k": "saida", "pergunta": "Normalização com a média e o desvio do ImageNet, os mesmos do pré-treino. O que aparece?",
         "codigo": c('''
            media, dp = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]
            pixel = [0.485, 0.680, 0.181]
            print([round((p - m) / d, 2) for p, m, d in zip(pixel, media, dp)])
         '''),
         "opcoes": ["[0.0, 1.0, -1.0]", "[0.485, 0.68, 0.181]", "[1.0, 1.0, 1.0]", "[0.0, 0.22, -0.23]"],
         "correta": 0,
         "porques": ["", "Esses são os pixels, sem normalizar.", "O primeiro é igual à média: dá 0.", "Faltou dividir pelo desvio."],
         "passos": ["(0.485 − 0.485) / 0.229 = 0.",
                    "(0.680 − 0.456) / 0.224 = 1.0.",
                    "(0.181 − 0.406) / 0.225 = −1.0."],
         "x": "A rede foi treinada vendo imagens normalizadas assim. Usar outra normalização muda o que ela \"enxerga\"."},
        {"k": "saida", "pergunta": "No ajuste fino, a base costuma usar uma taxa 10 vezes menor que a da cabeça. O que aparece?",
         "codigo": c('''
            lr_cabeca = 1e-3
            lr_base = lr_cabeca / 10
            print(lr_base)
         '''),
         "opcoes": ["0.0001", "0.01", "0.001", "1e-3"],
         "correta": 0,
         "porques": ["", "Isso seria multiplicar por 10.", "Isso é a taxa da cabeça.", "O Python mostra 0.001 como 0.001, e o resultado é 0.0001."],
         "passos": ["1e-3 = 0.001.",
                    "0.001 / 10 = 0.0001.",
                    "Sai <code>0.0001</code>."],
         "x": "Taxa pequena na base ajusta de leve o que ela já sabe, sem destruir os pesos pré-treinados."},
        {"k": "lacuna", "pergunta": "Complete para congelar a base.",
         "codigo": c('''
            treinavel = {"base": True, "cabeca": True}
            treinavel["base"] = ____
            print([k for k, v in treinavel.items() if v])
         '''),
         "opcoes": ["False", "True", "1", "'False'"], "correta": 0, "saida": "['cabeca']",
         "porques": ["", "True mantém a base treinável.", "1 também é verdadeiro.", "O texto 'False' não é vazio: é verdadeiro."],
         "passos": ["Congelar é marcar a base como não treinável.",
                    "Só a cabeça fica True.",
                    "Sai <code>['cabeca']</code>."],
         "x": "No PyTorch: <code>for p in modelo.parameters(): p.requires_grad = False</code>, e depois troca-se a cabeça, que nasce treinável."},
        {"k": "lacuna", "pergunta": "Complete o número de parâmetros da cabeça nova (512 entradas, 3 classes).",
         "codigo": c('''
            in_features, classes = 512, 3
            pesos = in_features ____ classes + classes
            print(pesos)
         '''),
         "opcoes": ["*", "+", "-", "//"], "correta": 0, "saida": "1539",
         "porques": ["", "512 + 3 + 3 = 518.", "512 − 3 + 3 = 512.", "512 // 3 + 3 = 173."],
         "passos": ["Pesos: 512 × 3 = 1536.",
                    "Vieses: 3.",
                    "Sai <code>1539</code>."],
         "x": "<code>nn.Linear(modelo.fc.in_features, 3)</code>: 512 × 3 pesos e 3 vieses."},
        {"k": "erro", "pergunta": "A cabeça nova deveria ter uma saída para cada classe do seu problema. Em qual linha está o erro?",
         "codigo": c('''
            classes = ["gato", "cão", "pássaro"]
            saidas_cabeca = 1000
            print(saidas_cabeca == len(classes))
         '''),
         "linha": 2, "correcao": "saidas_cabeca = len(classes)", "saida": "True",
         "passos": ["Na linha 2, 1000 são as classes do ImageNet.",
                    "O problema tem 3 classes.",
                    "Com <code>len(classes)</code>: 3 == 3, <code>True</code>."],
         "x": "As 1000 saídas são as classes do ImageNet. Para o seu problema, troque a cabeça por uma com 3 saídas."},
        {"k": "erro", "pergunta": "A normalização deveria ser a mesma do pré-treino. Em qual linha está o erro?",
         "codigo": c('''
            media_imagenet = [0.485, 0.456, 0.406]
            media_usada = [0.5, 0.5, 0.5]
            print(media_usada == media_imagenet)
         '''),
         "linha": 2, "correcao": "media_usada = [0.485, 0.456, 0.406]", "saida": "True",
         "passos": ["Na linha 2, a média usada é 0.5 em tudo.",
                    "O pré-treino usou a média do ImageNet.",
                    "Usando a mesma: <code>True</code>."],
         "x": "Os pesos pré-treinados esperam imagens normalizadas do mesmo jeito. Os pacotes de modelos trazem essas transformações prontas."},
        {"k": "conceito", "pergunta": "Você tem 300 fotos de 3 tipos de peças. Qual é a estratégia?",
         "opcoes": ["Partir de uma rede pré-treinada, congelar a base e treinar só uma cabeça nova", "Treinar uma CNN do zero", "Usar só regressão linear nos pixels", "Juntar mais fotos antes de qualquer coisa"],
         "correta": 0,
         "porques": ["", "300 fotos são poucas para treinar uma CNN do zero.", "Uma reta nos pixels não reconhece formas.", "Dá para começar já, com a rede pré-treinada."],
         "passos": ["A base pré-treinada já sabe ver bordas e formas.",
                    "Basta ensinar a decisão final, com uma cabeça nova."],
         "x": "A base pré-treinada já aprendeu bordas, texturas e formas com milhões de imagens; com 300 fotos, você só ensina a última decisão."},
        {"k": "conceito", "pergunta": "Ao descongelar toda a rede para o ajuste fino, por que usar uma taxa de aprendizado bem menor?",
         "opcoes": ["Para ajustar de leve o que ela já sabe, sem destruir os pesos pré-treinados", "Porque a GPU exige", "Para treinar mais rápido", "Não precisa mudar a taxa"],
         "correta": 0,
         "porques": ["", "A GPU não exige taxa nenhuma.", "Taxa menor deixa o treino mais lento.", "Precisa: uma taxa alta apaga o pré-treino."],
         "passos": ["Os pesos da base já são bons.",
                    "Uma taxa pequena só os ajusta de leve."],
         "x": "Taxa alta num modelo pré-treinado apaga em poucos passos o que levou dias para aprender."},
    ],

    # ------------------------------------------------------------------ RNN
    "RNNs e LSTMs para sequências": [
        {"k": "saida", "pergunta": "Uma RNN de um neurônio lê a sequência 1, 0, 0. O que aparece?",
         "codigo": c('''
            import math
            h, w_x, w_h = 0.0, 1.0, 0.5
            for x in [1.0, 0.0, 0.0]:
                h = math.tanh(w_x * x + w_h * h)
                print(round(h, 3))
         '''),
         "opcoes": ["0.762\n0.363\n0.18", "0.762\n0.0\n0.0", "1.0\n0.5\n0.25", "0.762\n0.762\n0.762"],
         "correta": 0,
         "porques": ["", "O estado anterior entra na conta: não volta a 0.", "Faltou a tanh: tanh(1) = 0.762.", "Sem entrada nova, o estado diminui."],
         "passos": ["Passo 1: tanh(1 + 0) ≈ 0.762.",
                    "Passo 2: tanh(0.5 × 0.762) ≈ 0.363.",
                    "Passo 3: tanh(0.5 × 0.363) ≈ 0.18."],
         "x": "O estado h carrega a memória do que já foi lido. Mas, sem novas entradas, ele vai encolhendo: a RNN simples esquece."},
        {"k": "saida", "pergunta": "Um gradiente multiplicado por 0,5 a cada passo para trás. O que sobra depois de 1, 5, 10 e 20 passos?",
         "codigo": c('''
            fator = 0.5
            print([round(fator ** t, 4) for t in [1, 5, 10, 20]])
         '''),
         "opcoes": ["[0.5, 0.0312, 0.001, 0.0]", "[0.5, 2.5, 5.0, 10.0]", "[0.5, 0.5, 0.5, 0.5]", "[0.5, 0.1, 0.05, 0.025]"],
         "correta": 0,
         "porques": ["", "Multiplicar por 0.5 diminui, e não aumenta.", "O fator é aplicado várias vezes: diminui.", "É potência, e não divisão: cai bem mais rápido."],
         "passos": ["0.5¹ = 0.5; 0.5⁵ ≈ 0.0312.",
                    "0.5¹⁰ ≈ 0.001; 0.5²⁰ ≈ 0.000001 ≈ 0.0.",
                    "O gradiente some."],
         "x": "Depois de 20 passos, o gradiente praticamente some: o começo da sequência não ensina nada. É o problema que a LSTM resolve com portas."},
        {"k": "saida", "pergunta": "A célula de memória de uma LSTM: porta de esquecimento f e porta de entrada i. O que aparece?",
         "codigo": c('''
            c_antigo, f, i, candidato = 5.0, 0.9, 0.1, 2.0
            c_novo = f * c_antigo + i * candidato
            print(c_novo)
         '''),
         "opcoes": ["4.7", "5.0", "2.0", "7.0"],
         "correta": 0,
         "porques": ["", "A porta f = 0.9 tira um pouco da memória.", "2.0 é só o candidato.", "Sem as portas seria 7."],
         "passos": ["Guarda: 0.9 × 5 = 4.5.",
                    "Acrescenta: 0.1 × 2 = 0.2.",
                    "4.5 + 0.2 = <code>4.7</code>."],
         "x": "Com f perto de 1, a LSTM conserva quase toda a memória (4,5) e acrescenta só um pouco do novo (0,2). A soma (e não a multiplicação repetida) deixa o gradiente fluir."},
        {"k": "saida", "pergunta": "Saída de uma RNN para um lote: (lote, passos, dimensão). Qual o formato do último passo de cada sequência?",
         "codigo": c('''
            import numpy as np
            lote, passos, dim = 8, 20, 16
            x = np.zeros((lote, passos, dim))
            print(x[:, -1, :].shape)
         '''),
         "opcoes": ["(8, 16)", "(20, 16)", "(8, 20)", "(16,)"],
         "correta": 0,
         "porques": ["", "O <code>-1</code> escolhe um passo e tira esse eixo; o lote fica.", "A dimensão (16) fica; o eixo dos passos sai.", "O lote de 8 continua."],
         "passos": ["x tem formato (8, 20, 16).",
                    "<code>x[:, -1, :]</code> pega o último passo e tira esse eixo.",
                    "Sai <code>(8, 16)</code>."],
         "x": "Para classificar uma frase inteira, é comum usar o estado do último passo, que resume a sequência (com <code>batch_first=True</code>)."},
        {"k": "lacuna", "pergunta": "Complete a ativação da RNN clássica.",
         "codigo": c('''
            import math
            h = math.____(0.0)
            print(h)
         '''),
         "opcoes": ["tanh", "exp", "cos", "cosh"], "correta": 0, "saida": "0.0",
         "porques": ["", "e⁰ = 1.", "cos 0 = 1.", "cosh 0 = 1."],
         "passos": ["A RNN clássica usa tanh.",
                    "tanh 0 = 0.",
                    "Sai <code>0.0</code>."],
         "x": "A RNN clássica usa tanh: mantém o estado entre −1 e 1, centrado no zero."},
        {"k": "lacuna", "pergunta": "Com a porta de esquecimento em 0, a memória deve ser apagada. Complete.",
         "codigo": c('''
            c, f = 10.0, 0.0
            c = ____ * c
            print(c)
         '''),
         "opcoes": ["f", "1 - f", "c", "1"], "correta": 0, "saida": "0.0",
         "porques": ["", "<code>1 - f * c</code> = 1 − 0 = 1.0.", "c × c = 100.", "1 × c mantém 10."],
         "passos": ["A porta multiplica a memória.",
                    "f = 0: 0 × 10.",
                    "Sai <code>0.0</code>."],
         "x": "A porta de esquecimento multiplica a memória: 0 apaga tudo, 1 guarda tudo. A rede aprende quando lembrar e quando esquecer."},
        {"k": "erro", "pergunta": "O estado deveria passar de um passo para o outro. Em qual linha está o erro?",
         "codigo": c('''
            import math
            h = 0.0
            for x in [1.0, 0.0]:
                h = math.tanh(1.0 * x + 0.5 * 0.0)
            print(round(h, 3))
         '''),
         "linha": 4, "correcao": "    h = math.tanh(1.0 * x + 0.5 * h)", "saida": "0.363",
         "passos": ["Na linha 4, o h anterior não entra: o segundo passo dá tanh(0) = 0.",
                    "Com <code>0.5 * h</code>, o estado passa adiante.",
                    "tanh(0.5 × 0.762) ≈ <code>0.363</code>."],
         "x": "Sem usar o h anterior, cada passo esquece tudo: vira uma rede comum aplicada a cada item, sem memória."},
        {"k": "erro", "pergunta": "Para classificar a frase, use o estado do último passo. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            saidas = np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]])
            print(saidas[0])
         '''),
         "linha": 3, "correcao": "print(saidas[-1])", "saida": "[0.5 0.6]",
         "passos": ["Na linha 3, <code>saidas[0]</code> é o primeiro passo.",
                    "O último resume a frase: <code>saidas[-1]</code>.",
                    "Sai <code>[0.5 0.6]</code>."],
         "x": "O primeiro passo só \"viu\" a primeira palavra. O último resume a frase inteira."},
        {"k": "conceito", "pergunta": "Numa RNN, o que passa de um passo para o seguinte?",
         "opcoes": ["O estado oculto: um resumo do que foi lido até ali", "A frase inteira", "Os pesos, que mudam a cada passo", "Nada"],
         "correta": 0,
         "porques": ["", "A frase é lida item a item, e não passada inteira.", "Os pesos são os mesmos em todos os passos.", "Passa o estado: é a memória."],
         "passos": ["A cada passo, a RNN combina a entrada nova com o estado anterior.",
                    "O estado é o que segue adiante."],
         "x": "Os pesos são os mesmos em todos os passos; o que muda é o estado, que carrega a memória."},
        {"k": "conceito", "pergunta": "Por que os Transformers substituíram as RNNs na maioria das tarefas de texto?",
         "opcoes": ["Processam todas as posições em paralelo e ligam qualquer palavra a qualquer outra diretamente, pela atenção", "Porque têm menos parâmetros", "Porque não precisam de dados", "Porque leem uma palavra por vez"],
         "correta": 0,
         "porques": ["", "Transformers costumam ter mais parâmetros.", "Eles precisam de muitos dados.", "Quem lê uma palavra por vez é a RNN."],
         "passos": ["A RNN processa em sequência e esquece o começo.",
                    "A atenção liga todas as posições de uma vez, em paralelo."],
         "x": "A RNN precisa de n passos em sequência e esquece o início. A atenção conecta tudo em um passo, e as GPUs adoram paralelismo."},
    ],

    # ------------------------------------------------------------------ Tensores e autograd
    "Tensores e autograd": [
        {"k": "saida", "pergunta": "Tensores se manipulam como arrays do NumPy. O que aparece?",
         "codigo": c('''
            import numpy as np
            t = np.arange(12).reshape(3, 4)
            print(t.shape, t[:, 1], t.reshape(-1).shape)
         '''),
         "opcoes": ["(3, 4) [1 5 9] (12,)", "(4, 3) [4 5 6 7] (12,)", "(3, 4) [1 5 9] (3, 4)", "(3, 4) [4 5 6 7] (1, 12)"],
         "correta": 0,
         "porques": ["", "O shape é (3, 4); e <code>t[:, 1]</code> é a coluna 1, e não a linha 1.", "<code>reshape(-1)</code> achata tudo: (12,).", "<code>t[:, 1]</code> é a coluna; e <code>reshape(-1)</code> dá (12,), e não (1, 12)."],
         "passos": ["3 linhas de 4: (3, 4).",
                    "<code>t[:, 1]</code>: a coluna 1 de cada linha, 1, 5 e 9.",
                    "<code>reshape(-1)</code> achata: (12,)."],
         "x": "<code>shape</code>, fatias e <code>reshape</code> funcionam igual no PyTorch (<code>torch.arange(12).reshape(3, 4)</code>). O −1 deixa a biblioteca calcular a dimensão."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            t = np.array([1, 2, 3], dtype=np.float32)
            print(t.dtype, (t / 2).dtype)
         '''),
         "opcoes": ["float32 float32", "float32 float64", "int64 float32", "float64 float64"],
         "correta": 0,
         "porques": ["", "Dividir por um número Python mantém float32.", "O array nasce float32.", "O array nasce float32, e não float64."],
         "passos": ["O array é criado como float32.",
                    "Dividir por 2 mantém o tipo.",
                    "Sai <code>float32 float32</code>."],
         "x": "Redes neurais usam float32 (ou menos) por padrão. No PyTorch, <code>torch.tensor([1., 2.])</code> já nasce float32."},
        {"k": "saida", "pergunta": "A conta que o autograd faria para perda = (w · x − y)². O que aparece?",
         "codigo": c('''
            w, x, y = 2.0, 3.0, 10.0
            perda = (w * x - y) ** 2
            grad_w = 2 * (w * x - y) * x
            print(perda, grad_w)
         '''),
         "opcoes": ["16.0 -24.0", "16.0 24.0", "-4.0 -24.0", "16.0 -8.0"],
         "correta": 0,
         "porques": ["", "w × x − y = −4: o gradiente é negativo.", "A perda é ao quadrado: 16, e não −4.", "Faltou multiplicar por x = 3."],
         "passos": ["w × x − y = 6 − 10 = −4; perda = 16.",
                    "Gradiente: 2 × (−4) × 3 = −24.",
                    "Sai <code>16.0 -24.0</code>."],
         "x": "Com <code>w = torch.tensor(2.0, requires_grad=True)</code>, depois de <code>perda.backward()</code> o PyTorch guarda exatamente esse −24 em <code>w.grad</code>."},
        {"k": "saida", "pergunta": "Conferindo o −24 por diferença numérica. O que aparece?",
         "codigo": c('''
            def perda(w):
                return (w * 3.0 - 10.0) ** 2

            h = 1e-6
            print(round((perda(2.0 + h) - perda(2.0 - h)) / (2 * h), 3))
         '''),
         "opcoes": ["-24.0", "24.0", "16.0", "0.0"],
         "correta": 0,
         "porques": ["", "A perda cai quando w sobe: o sinal é negativo.", "16 é a perda, e não a derivada.", "w = 2 não é o mínimo (o mínimo é w = 10/3)."],
         "passos": ["A derivada exata é −24.",
                    "A diferença numérica aproxima a mesma coisa.",
                    "Sai <code>-24.0</code>."],
         "x": "O autograd calcula a derivada exata; a diferença numérica só confere. As duas concordam."},
        {"k": "lacuna", "pergunta": "Complete o reshape (8 × 4 = 2 × 16).",
         "codigo": c('''
            import numpy as np
            t = np.zeros((4, 8))
            print(t.reshape(2, ____).shape)
         '''),
         "opcoes": ["-1", "4", "8", "32"], "correta": 0, "saida": "(2, 16)",
         "porques": ["", "2 × 4 = 8, e não 32: ValueError.", "2 × 8 = 16, e não 32: ValueError.", "2 × 32 = 64: ValueError."],
         "passos": ["O total é 4 × 8 = 32.",
                    "Com 2 linhas, faltam 16 colunas; o −1 calcula isso.",
                    "Sai <code>(2, 16)</code>."],
         "x": "O total de elementos não muda (32). Com −1, a dimensão que falta é calculada sozinha."},
        {"k": "lacuna", "pergunta": "Complete para transformar um número dentro de um array num float comum do Python (como o <code>.item()</code> do PyTorch).",
         "codigo": c('''
            import numpy as np
            perda = np.array(0.25)
            print(type(perda.____()).__name__)
         '''),
         "opcoes": ["item", "flatten", "copy", "mean"], "correta": 0, "saida": "float",
         "porques": ["", "<code>flatten</code> devolve um array.", "<code>copy</code> devolve um array.", "<code>mean</code> devolve um número do NumPy (float64), e não do Python."],
         "passos": ["<code>item()</code> tira o número do array.",
                    "Vira um float do Python.",
                    "Sai <code>float</code>."],
         "x": "<code>perda.item()</code> é o jeito de registrar a perda num log ou num print sem carregar o grafo do autograd junto."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            a = np.ones((2, 3))
            b = np.ones((2, 3))
            print((a @ b).shape)
         '''),
         "linha": 3, "correcao": "b = np.ones((3, 2))", "saida": "(2, 2)",
         "passos": ["Na linha 3, (2, 3) @ (2, 3): o 3 de a não bate com o 2 de b, ValueError.",
                    "b precisa ter 3 linhas: (3, 2).",
                    "(2, 3) @ (3, 2) = <code>(2, 2)</code>."],
         "x": "Em <code>a @ b</code>, as colunas de a precisam bater com as linhas de b. No PyTorch o erro é parecido: <code>mat1 and mat2 shapes cannot be multiplied</code>."},
        {"k": "erro", "pergunta": "A divisão deveria dar [0.5 1. ]. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            t = np.array([1, 2])
            print(t // 2)
         '''),
         "linha": 3, "correcao": "print(t / 2)", "saida": "[0.5 1. ]",
         "passos": ["Na linha 3, <code>//</code> divide e arredonda para baixo: [0, 1].",
                    "<code>/</code> é a divisão comum.",
                    "Sai <code>[0.5 1. ]</code>."],
         "x": "<code>//</code> é a divisão inteira. Atenção também ao tipo: tensores de inteiros não têm gradiente; para treinar, use floats."},
        {"k": "conceito", "pergunta": "O que este código mostra?",
         "codigo": c('''
            w = torch.tensor(2.0, requires_grad=True)
            for _ in range(2):
                perda = (w * 3 - 10) ** 2
                perda.backward()
            print(w.grad)
         '''),
         "opcoes": ["<code>tensor(-48.)</code>: os gradientes se acumulam", "<code>tensor(-24.)</code>", "<code>tensor(0.)</code>", "Um erro por chamar backward duas vezes"],
         "correta": 0,
         "porques": ["", "−24 é o gradiente de uma chamada só; foram duas, somadas.", "O gradiente não é zerado sozinho.", "Cada iteração monta um grafo novo: não dá erro."],
         "passos": ["Cada backward calcula −24.",
                    "O <code>.grad</code> soma: −24 + (−24).",
                    "Sai <code>tensor(-48.)</code>."],
         "x": "O <code>backward</code> soma no <code>.grad</code> em vez de substituir. Por isso o loop de treino chama <code>opt.zero_grad()</code> a cada passo."},
        {"k": "conceito", "pergunta": "Por que avaliar o modelo dentro de <code>with torch.no_grad():</code>?",
         "codigo": c('''
            with torch.no_grad():
                previsoes = modelo(x_valid)
         '''),
         "opcoes": ["Não monta o grafo nem guarda valores para o backward: economiza memória e tempo", "Para o modelo acertar mais", "Para zerar os gradientes", "Para usar a GPU"],
         "correta": 0,
         "porques": ["", "O no_grad não muda as previsões.", "Quem zera gradientes é o zero_grad.", "O dispositivo é escolhido com <code>.to(device)</code>."],
         "passos": ["Na avaliação, não há backward.",
                    "Sem grafo, sobra memória e o cálculo fica mais rápido."],
         "x": "Na avaliação ninguém vai chamar backward, então guardar o grafo é desperdício. Junto, use <code>modelo.eval()</code> para desligar o dropout."},
    ],

    # ------------------------------------------------------------------ Datasets
    "Datasets e DataLoaders": [
        {"k": "saida", "pergunta": "Um Dataset no formato do PyTorch: sabe o tamanho e sabe pegar um exemplo. O que aparece?",
         "codigo": c('''
            class MeuDataset:
                def __init__(self, xs, ys):
                    self.xs, self.ys = xs, ys

                def __len__(self):
                    return len(self.xs)

                def __getitem__(self, i):
                    return self.xs[i] * 2, self.ys[i]

            ds = MeuDataset([1, 2, 3], ["a", "b", "c"])
            print(len(ds), ds[1])
         '''),
         "opcoes": ["3 (4, 'b')", "3 (2, 'b')", "2 (4, 'b')", "3 [4, 'b']"],
         "correta": 0,
         "porques": ["", "O <code>__getitem__</code> dobra o x: 2 × 2 = 4.", "São 3 exemplos.", "O método devolve uma tupla, e não uma lista."],
         "passos": ["<code>len(ds)</code> = 3.",
                    "<code>ds[1]</code>: 2 × 2 = 4 e \"b\".",
                    "Sai <code>3 (4, 'b')</code>."],
         "x": "<code>__len__</code> diz quantos exemplos há; <code>__getitem__</code> devolve o exemplo i (já transformado). O DataLoader usa os dois para montar os lotes."},
        {"k": "saida", "codigo": c('''
            def lotes(dados, tamanho):
                for i in range(0, len(dados), tamanho):
                    yield dados[i:i + tamanho]

            print([len(l) for l in lotes(list(range(10)), 4)])
         '''),
         "opcoes": ["[4, 4, 2]", "[4, 4, 4]", "[4, 4]", "[2, 4, 4]"],
         "correta": 0,
         "porques": ["", "Só há 10 itens: o último lote tem 2.", "O último lote, com 2, também sai.", "O lote menor é o último, e não o primeiro."],
         "passos": ["i = 0: itens 0–3 (4).",
                    "i = 4: itens 4–7 (4).",
                    "i = 8: itens 8–9 (2)."],
         "x": "É o que o DataLoader faz: corta os exemplos em lotes. O último fica menor, a não ser que você use <code>drop_last=True</code>."},
        {"k": "saida", "pergunta": "Com 10 exemplos e lotes de 4, quantos lotes há com e sem descartar o lote incompleto?",
         "codigo": c('''
            n, lote = 10, 4
            print(n // lote, -(-n // lote))
         '''),
         "opcoes": ["2 3", "3 2", "2 2", "3 3"],
         "correta": 0,
         "porques": ["", "Está invertido: <code>//</code> arredonda para baixo.", "O segundo arredonda para cima: 3.", "O primeiro arredonda para baixo: 2."],
         "passos": ["10 // 4 = 2.",
                    "−10 // 4 = −3; trocando o sinal: 3.",
                    "Sai <code>2 3</code>."],
         "x": "Com <code>drop_last=True</code>, 2 lotes; sem, 3 (o último com 2 exemplos). <code>-(-n // k)</code> é a divisão arredondando para cima."},
        {"k": "saida", "pergunta": "O mesmo gerador embaralha os dados no começo de cada época. O que aparece?",
         "codigo": c('''
            import random
            dados = list(range(5))
            rng = random.Random(1)
            e1 = dados[:]
            rng.shuffle(e1)
            e2 = dados[:]
            rng.shuffle(e2)
            print(e1 != e2, sorted(e1) == dados)
         '''),
         "opcoes": ["True True", "False True", "True False", "False False"],
         "correta": 0,
         "porques": ["", "O gerador continua: a segunda ordem é outra.", "Embaralhar não muda os itens.", "As duas coisas são verdadeiras."],
         "passos": ["O mesmo gerador sorteia ordens diferentes nas duas vezes.",
                    "Os itens continuam os mesmos.",
                    "Sai <code>True True</code>."],
         "x": "Cada época vê os mesmos exemplos em outra ordem (<code>shuffle=True</code>). Assim os lotes variam e o modelo não aprende a ordem."},
        {"k": "lacuna", "pergunta": "Complete o método que devolve um exemplo pelo índice.",
         "codigo": c('''
            class Ds:
                def __init__(self):
                    self.d = [10, 20, 30]

                def __len__(self):
                    return len(self.d)

                def ____(self, i):
                    return self.d[i]

            print(Ds()[2])
         '''),
         "opcoes": ["__getitem__", "__len__", "get", "__iter__"], "correta": 0, "saida": "30",
         "porques": ["", "Isso substitui o <code>__len__</code>, e <code>ds[2]</code> não funciona: TypeError.", "<code>get</code> não é chamado por <code>ds[2]</code>: TypeError.", "<code>__iter__</code> não atende <code>ds[2]</code>: TypeError."],
         "passos": ["<code>ds[2]</code> chama <code>__getitem__(2)</code>.",
                    "Devolve <code>self.d[2]</code>.",
                    "Sai <code>30</code>."],
         "x": "<code>__getitem__</code> é o que faz <code>ds[2]</code> funcionar. Num dataset de imagens, é ali que se lê o arquivo e se aplica a transformação."},
        {"k": "lacuna", "pergunta": "Complete o passo do range para montar lotes de 3.",
         "codigo": c('''
            dados = list(range(7))
            print([dados[i:i + 3] for i in range(0, len(dados), ____)])
         '''),
         "opcoes": ["3", "1", "2", "7"], "correta": 0, "saida": "[[0, 1, 2], [3, 4, 5], [6]]",
         "porques": ["", "Com passo 1, os lotes se sobrepõem.", "Com passo 2, os lotes repetem itens.", "Com passo 7, sai um lote só."],
         "passos": ["O passo é o tamanho do lote: 3.",
                    "Começos: 0, 3 e 6.",
                    "Sai <code>[[0, 1, 2], [3, 4, 5], [6]]</code>."],
         "x": "O passo do range é o tamanho do lote. Passo menor que o lote repetiria exemplos em lotes diferentes."},
        {"k": "erro", "codigo": c('''
            class Ds:
                def __init__(self, xs):
                    self.xs = xs

                def __len__(self):
                    return len(self.xs) - 1

                def __getitem__(self, i):
                    return self.xs[i]

            print(len(Ds([1, 2, 3])))
         '''),
         "linha": 6, "correcao": "        return len(self.xs)", "saida": "3",
         "passos": ["Na linha 6, o tamanho fica 2.",
                    "O tamanho real é 3.",
                    "Sem o −1: <code>3</code>."],
         "x": "Com o tamanho errado, o DataLoader nunca pede o último exemplo. Ele simplesmente some do treino, sem aviso."},
        {"k": "erro", "pergunta": "Todos os 10 exemplos deveriam entrar em algum lote. Em qual linha está o erro?",
         "codigo": c('''
            dados = list(range(10))
            lotes = [dados[i:i + 4] for i in range(0, len(dados) - 4, 4)]
            print(sum(len(l) for l in lotes))
         '''),
         "linha": 2, "correcao": "lotes = [dados[i:i + 4] for i in range(0, len(dados), 4)]", "saida": "10",
         "passos": ["Na linha 2, o range para em 6: começos 0 e 4, 8 itens.",
                    "Sem o −4, o começo 8 entra e o último lote tem 2.",
                    "Sai <code>10</code>."],
         "x": "Parar o range cedo descarta o fim dos dados. O fatiamento já cuida do último lote menor."},
        {"k": "conceito", "pergunta": "A GPU fica ociosa esperando os dados (ler e transformar imagens é lento). Qual ajuste do DataLoader ajuda?",
         "opcoes": ["Aumentar <code>num_workers</code> para preparar lotes em paralelo (e usar <code>pin_memory=True</code>)", "Diminuir o tamanho do modelo", "Usar <code>shuffle=False</code>", "Aumentar a taxa de aprendizado"],
         "correta": 0,
         "porques": ["", "O modelo não é o gargalo.", "Embaralhar não é o que atrasa.", "A taxa não acelera a leitura."],
         "passos": ["O gargalo é preparar os lotes.",
                    "Vários workers preparam lotes em paralelo."],
         "x": "Com vários processos lendo e transformando em paralelo, o próximo lote fica pronto enquanto a GPU calcula o atual."},
        {"k": "conceito", "pergunta": "O DataLoader de validação precisa de <code>shuffle=True</code>?",
         "opcoes": ["Não: a ordem não muda a métrica; embaralhe o treino, a cada época", "Sim, sempre", "Sim, senão o modelo decora", "Só com imagens"],
         "correta": 0,
         "porques": ["", "A métrica é a mesma em qualquer ordem.", "A validação não treina: não há o que decorar.", "Vale para qualquer dado."],
         "passos": ["A validação só mede.",
                    "A ordem não muda o resultado."],
         "x": "Embaralhar o treino evita lotes viciados. Na validação, a ordem fixa até ajuda a comparar resultados."},
    ],

    # ------------------------------------------------------------------ Loop de treino
    "Loop de treino e avaliação": [
        {"k": "saida", "pergunta": "Um loop de treino completo, em NumPy, para aprender y = 2x. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0, 3.0])
            y = 2 * x
            w, lr = 0.0, 0.05
            for epoca in range(3):
                pred = w * x
                perda = np.mean((pred - y) ** 2)
                grad = np.mean(2 * (pred - y) * x)
                w -= lr * grad
                print(epoca, round(perda, 3), round(w, 3))
         '''),
         "opcoes": ["0 18.667 0.933\n1 5.31 1.431\n2 1.51 1.697", "0 18.667 0.933\n1 18.667 0.933\n2 18.667 0.933", "0 0.0 2.0\n1 0.0 2.0\n2 0.0 2.0", "0 18.667 -0.933\n1 5.31 -1.431\n2 1.51 -1.697"],
         "correta": 0,
         "porques": ["", "w muda a cada época; a perda também.", "Começa em w = 0: a perda é alta.", "O gradiente é negativo: w sobe, e não desce."],
         "passos": ["Época 0: perda (4 + 16 + 36) / 3 = 18.667; grad = −18.667; w = 0.933.",
                    "Época 1: perda 5.31; w = 1.431.",
                    "Época 2: perda 1.51; w = 1.697."],
         "x": "Prever, calcular a perda, o gradiente e dar o passo, época após época: a perda cai e w se aproxima de 2. No PyTorch o roteiro é o mesmo, com backward e step."},
        {"k": "saida", "codigo": c('''
            perdas_lote = [0.9, 0.7, 0.8, 0.6]
            print(round(sum(perdas_lote) / len(perdas_lote), 2))
         '''),
         "opcoes": ["0.75", "0.6", "3.0", "0.9"],
         "correta": 0,
         "porques": ["", "0.6 é só o último lote.", "3.0 é a soma.", "0.9 é só o primeiro lote."],
         "passos": ["Soma: 3.0.",
                    "÷ 4 = 0.75.",
                    "Sai <code>0.75</code>."],
         "x": "Registre a perda média da época, e não a do último lote, que oscila demais para mostrar a tendência."},
        {"k": "saida", "codigo": c('''
            historico = {"treino": [0.9, 0.6, 0.4, 0.3], "valid": [0.95, 0.7, 0.65, 0.72]}
            melhor = min(range(4), key=lambda e: historico["valid"][e])
            print(melhor, historico["treino"][melhor])
         '''),
         "opcoes": ["2 0.4", "3 0.3", "0 0.9", "2 0.65"],
         "correta": 0,
         "porques": ["", "Na época 3 a validação piorou (0.72).", "A época 0 é a pior.", "0.65 é a validação; o print mostra o treino."],
         "passos": ["A menor validação é 0.65, na época 2.",
                    "O treino nessa época é 0.4.",
                    "Sai <code>2 0.4</code>."],
         "x": "O treino continua melhorando, mas a validação piora depois da época 2: a curva de aprendizado mostra o início do overfitting."},
        {"k": "saida", "pergunta": "Os gradientes de três passos, quando ninguém zera entre eles. O que aparece?",
         "codigo": c('''
            grad = 0.0
            for passo in range(3):
                grad += -24.0
                print(grad, end=" ")
         '''),
         "opcoes": ["-24.0 -48.0 -72.0", "-24.0 -24.0 -24.0", "0.0 0.0 0.0", "-72.0"],
         "correta": 0,
         "porques": ["", "O gradiente soma: não fica −24.", "Somar −24 não dá 0.", "Os três valores são impressos, um por passo."],
         "passos": ["Passo 1: −24.",
                    "Passo 2: −48.",
                    "Passo 3: −72."],
         "x": "É o que acontece no PyTorch sem <code>opt.zero_grad()</code>: o <code>backward</code> soma no <code>.grad</code>, e cada passo usa gradientes velhos misturados."},
        {"k": "lacuna", "pergunta": "Complete o gradiente médio do lote.",
         "codigo": c('''
            import numpy as np
            x, y, w = np.array([1.0, 2.0]), np.array([2.0, 4.0]), 1.0
            grad = np.____(2 * (w * x - y) * x)
            print(grad)
         '''),
         "opcoes": ["mean", "sum", "max", "min"], "correta": 0, "saida": "-5.0",
         "porques": ["", "A soma dobra: −10.", "<code>max</code> é só −2.", "<code>min</code> é só −8."],
         "passos": ["Termos: 2 × (−1) × 1 = −2 e 2 × (−2) × 2 = −8.",
                    "Média: −10 / 2.",
                    "Sai <code>-5.0</code>."],
         "x": "A perda é uma média, e o gradiente também. Com a soma, o passo cresceria com o tamanho do lote."},
        {"k": "lacuna", "pergunta": "Complete o passo do otimizador.",
         "codigo": c('''
            w, lr, grad = 1.0, 0.1, -5.0
            w ____ lr * grad
            print(w)
         '''),
         "opcoes": ["-=", "+=", "*=", "="], "correta": 0, "saida": "1.5",
         "porques": ["", "Somar anda a favor do gradiente: 0.5.", "Multiplicar: 1 × (−0.5).", "Substituir: −0.5."],
         "passos": ["lr × grad = −0.5.",
                    "1 − (−0.5).",
                    "Sai <code>1.5</code>."],
         "x": "É o que <code>opt.step()</code> faz com cada parâmetro (no SGD simples)."},
        {"k": "erro", "pergunta": "Cada passo deveria usar só o gradiente do lote atual. Em qual linha está o erro?",
         "codigo": c('''
            grad_acumulado = 0.0
            for g in [2.0, 2.0, 2.0]:
                grad_acumulado += g
                print(grad_acumulado, end=" ")
         '''),
         "linha": 3, "correcao": "    grad_acumulado = g", "saida": "2.0 2.0 2.0",
         "passos": ["Na linha 3, a soma acumula: 2, 4, 6.",
                    "Cada passo deve usar só o lote atual.",
                    "Com <code>= g</code>: <code>2.0 2.0 2.0</code>."],
         "x": "É o efeito de esquecer o <code>opt.zero_grad()</code>: os gradientes crescem a cada lote e o treino desanda."},
        {"k": "erro", "pergunta": "O w deveria convergir para 2, mas explode. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0, 3.0] * 10)
            y = 2 * x
            w, lr = 0.0, 0.05
            for _ in range(20):
                grad = np.sum(2 * (w * x - y) * x)
                w -= lr * grad
            print(round(w, 2))
         '''),
         "linha": 6, "correcao": "    grad = np.mean(2 * (w * x - y) * x)", "saida": "2.0",
         "passos": ["Na linha 6, a soma de 30 exemplos deixa o gradiente 30 vezes maior.",
                    "Com essa taxa, w pula para longe e explode.",
                    "Com a média, converge: <code>2.0</code>."],
         "x": "Com a soma, o gradiente fica 30 vezes maior (30 exemplos) e a mesma taxa vira grande demais. Use a média, como o PyTorch faz nas perdas."},
        {"k": "conceito", "pergunta": "Por que chamar <code>opt.zero_grad()</code> a cada lote?",
         "codigo": c('''
            for x, y in treino:
                perda = criterio(modelo(x), y)
                opt.zero_grad()
                perda.backward()
                opt.step()
         '''),
         "opcoes": ["O PyTorch soma os gradientes por padrão; sem zerar, cada passo usaria gradientes de lotes antigos", "Para zerar os pesos", "Para liberar a GPU", "Para embaralhar os dados"],
         "correta": 0,
         "porques": ["", "O zero_grad zera os gradientes, e não os pesos.", "Ele não libera a GPU.", "Ele não mexe nos dados."],
         "passos": ["O backward soma no <code>.grad</code>.",
                    "Sem zerar, o gradiente do lote antigo continua lá."],
         "x": "A ordem clássica: prever, perda, zero_grad, backward, step. O zero_grad pode vir antes do backward em qualquer ponto do passo."},
        {"k": "conceito", "pergunta": "Na avaliação, por que usar <code>modelo.eval()</code> e <code>torch.no_grad()</code> juntos?",
         "opcoes": ["<code>eval()</code> desliga o dropout e fixa o BatchNorm; <code>no_grad()</code> economiza memória sem montar o grafo", "Os dois fazem a mesma coisa", "Para treinar mais rápido", "Para salvar o modelo"],
         "correta": 0,
         "porques": ["", "Fazem coisas diferentes.", "Isso é para avaliação, e não treino.", "Salvar é outra coisa."],
         "passos": ["<code>eval()</code> muda o comportamento das camadas (dropout, BatchNorm).",
                    "<code>no_grad()</code> desliga o autograd."],
         "x": "São coisas diferentes: um muda o comportamento das camadas; o outro, o autograd. E lembre de voltar para <code>modelo.train()</code> antes de treinar de novo."},
    ],

    # ------------------------------------------------------------------ GPU
    "Treinar em GPU (Colab)": [
        {"k": "saida", "pergunta": "Quanta memória ocupam só os pesos de um modelo de 7 bilhões de parâmetros em 16 bits?",
         "codigo": c('''
            params = 7_000_000_000
            bytes_fp16 = 2
            print(params * bytes_fp16 / 1e9, "GB")
         '''),
         "opcoes": ["14.0 GB", "7.0 GB", "28.0 GB", "112.0 GB"],
         "correta": 0,
         "porques": ["", "7 GB seria 1 byte por valor.", "28 GB seria float32.", "112 seria contar bits como bytes."],
         "passos": ["7 bilhões × 2 bytes = 14 bilhões de bytes.",
                    "÷ 1e9.",
                    "Sai <code>14.0 GB</code>."],
         "x": "Memória ≈ parâmetros × bytes por valor. Em float32 (4 bytes) seriam 28 GB; para treinar, ainda entram gradientes, estados do otimizador e ativações."},
        {"k": "saida", "pergunta": "Treinar com Adam em float32 guarda pesos, gradientes e dois momentos. Quanto ocupa um modelo de 100 milhões de parâmetros?",
         "codigo": c('''
            params = 100_000_000
            bytes_por_valor = 4
            copias = 4
            print(params * bytes_por_valor * copias / 1e9, "GB")
         '''),
         "opcoes": ["1.6 GB", "0.4 GB", "0.8 GB", "4.0 GB"],
         "correta": 0,
         "porques": ["", "0.4 GB são só os pesos.", "0.8 GB são pesos e gradientes.", "4.0 GB seria 10 cópias."],
         "passos": ["Pesos: 100 milhões × 4 bytes = 0.4 GB.",
                    "4 cópias: 1.6 GB.",
                    "Sai <code>1.6 GB</code>."],
         "x": "Treinar custa umas 4 vezes os pesos, antes mesmo das ativações. É por isso que um modelo que roda numa GPU nem sempre treina nela."},
        {"k": "saida", "pergunta": "Cada exemplo ocupa 300 MB de ativações. Quanto ocupa um lote de 64, e um de 32 (em GB)?",
         "codigo": c('''
            memoria_por_exemplo_mb = 300
            lote = 64
            print(lote * memoria_por_exemplo_mb / 1024, (lote // 2) * memoria_por_exemplo_mb / 1024)
         '''),
         "opcoes": ["18.75 9.375", "19200 9600", "18.75 18.75", "0.3 0.15"],
         "correta": 0,
         "porques": ["", "Esses são MB; a conta divide por 1024.", "Metade do lote ocupa metade.", "0.3 é um exemplo só."],
         "passos": ["64 × 300 = 19200 MB; ÷ 1024 = 18.75 GB.",
                    "32 × 300 = 9600 MB; ÷ 1024 = 9.375 GB.",
                    "Metade do lote, metade da memória."],
         "x": "As ativações crescem com o lote. Diante de \"CUDA out of memory\", a primeira tentativa é reduzir o lote."},
        {"k": "saida", "pergunta": "Lotes de 16 com acumulação de gradientes por 4 passos equivalem a que lote?",
         "codigo": c('''
            lote, passos_acumulados = 16, 4
            print(lote * passos_acumulados)
         '''),
         "opcoes": ["64", "20", "16", "4"],
         "correta": 0,
         "porques": ["", "20 é somar.", "16 é um lote só.", "4 são os passos."],
         "passos": ["4 lotes de 16 antes de cada step.",
                    "16 × 4.",
                    "Sai <code>64</code>."],
         "x": "Some os gradientes de 4 lotes antes de cada <code>opt.step()</code>: o efeito é o de um lote de 64, cabendo na memória de um lote de 16."},
        {"k": "lacuna", "pergunta": "Complete para usar a CPU quando não houver GPU.",
         "codigo": c('''
            cuda_disponivel = False
            dispositivo = "cuda" if cuda_disponivel else ____
            print(dispositivo)
         '''),
         "opcoes": ['"cpu"', '"cuda"', "None", '"gpu"'], "correta": 0, "saida": "cpu",
         "porques": ["", "Sem GPU, usar \"cuda\" dá erro.", "None não é um dispositivo.", "\"gpu\" não é um nome válido no PyTorch."],
         "passos": ["Sem GPU, o dispositivo é a CPU.",
                    "A condição é False: vai para o else.",
                    "Sai <code>cpu</code>."],
         "x": "No PyTorch: <code>device = \"cuda\" if torch.cuda.is_available() else \"cpu\"</code>. O mesmo código roda nos dois lugares."},
        {"k": "lacuna", "pergunta": "Complete os bytes por valor em float32.",
         "codigo": c('''
            params = 1_000_000
            print(params * ____ / 1e6, "MB")
         '''),
         "opcoes": ["4", "2", "8", "1"], "correta": 0, "saida": "4.0 MB",
         "porques": ["", "2 bytes é float16.", "8 bytes é float64.", "1 byte é int8."],
         "passos": ["float32 = 32 bits = 4 bytes.",
                    "1 milhão × 4 = 4 milhões.",
                    "Sai <code>4.0 MB</code>."],
         "x": "float32 = 32 bits = 4 bytes. float16 e bfloat16 usam 2; int8, 1."},
        {"k": "erro", "pergunta": "Modelo e dados precisam estar no mesmo dispositivo. Em qual linha está o erro?",
         "codigo": c('''
            modelo_em, dados_em = "cuda", "cpu"
            if modelo_em != dados_em:
                raise RuntimeError("tensores em dispositivos diferentes")
            print("ok")
         '''),
         "linha": 1, "correcao": 'modelo_em, dados_em = "cuda", "cuda"', "saida": "ok",
         "passos": ["Na linha 1, modelo na GPU e dados na CPU: RuntimeError.",
                    "Os dois precisam estar no mesmo dispositivo.",
                    "Com os dois em \"cuda\": <code>ok</code>."],
         "x": "É o erro clássico do PyTorch: <i>Expected all tensors to be on the same device</i>. Mova os dois com <code>.to(device)</code>."},
        {"k": "erro", "pergunta": "7 bilhões de parâmetros em 16 bits ocupam 14 GB. Em qual linha está o erro?",
         "codigo": c('''
            params = 7_000_000_000
            bits_fp16 = 16
            print(params * bits_fp16 / 1e9, "GB")
         '''),
         "linha": 3, "correcao": 'print(params * bits_fp16 / 8 / 1e9, "GB")', "saida": "14.0 GB",
         "passos": ["Na linha 3, multiplica por bits: 112.",
                    "Bytes são bits ÷ 8.",
                    "7e9 × 16 / 8 / 1e9 = <code>14.0 GB</code>."],
         "x": "16 bits são 2 bytes: divida por 8 para passar de bits a bytes. Confundir os dois multiplica a estimativa por 8."},
        {"k": "conceito", "pergunta": "Por que é preciso mover também os dados, e não só o modelo?",
         "codigo": c('''
            device = "cuda" if torch.cuda.is_available() else "cpu"
            modelo = modelo.to(device)
            x, y = x.to(device), y.to(device)
         '''),
         "opcoes": ["Modelo e dados precisam estar no mesmo dispositivo para a conta acontecer", "Para os dados ficarem salvos", "Para o modelo aprender mais", "Não precisa mover os dados"],
         "correta": 0,
         "porques": ["", "Mover não salva nada.", "Mover não muda o aprendizado.", "Precisa: a GPU só calcula com o que está nela."],
         "passos": ["A conta acontece na memória da GPU.",
                    "Por isso os lotes também precisam ir para lá."],
         "x": "A GPU só calcula com o que está na memória dela. Cada lote vindo do DataLoader precisa ser levado até lá."},
        {"k": "conceito", "pergunta": "Ao reduzir o lote para caber na GPU, como manter o efeito de um lote grande?",
         "opcoes": ["Acumular os gradientes de vários lotes antes de cada <code>step</code>", "Aumentar a taxa de aprendizado sem limite", "Usar só a CPU", "Treinar menos épocas"],
         "correta": 0,
         "porques": ["", "Uma taxa sem limite faz o treino divergir.", "A CPU é muito mais lenta.", "Menos épocas não muda o lote."],
         "passos": ["Some os gradientes de vários lotes pequenos.",
                    "Só então dê o passo: o efeito é de um lote grande."],
         "x": "Precisão mista (float16/bfloat16) e gradient checkpointing também economizam memória."},
    ],
}
