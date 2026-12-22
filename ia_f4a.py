# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 4 (parte A): fundamentos de redes neurais e arquiteturas."""
from lesson_factory import *

AULAS = {}

AULAS["Neurônio, camadas e pesos"] = aula(
    35,
    "Um neurônio artificial faz uma conta de ensino fundamental: multiplica cada entrada por um peso, soma tudo e passa por uma função. Empilhe milhares deles em camadas e você tem uma rede capaz de reconhecer rostos e escrever textos.",
    ["calcular a saída de um neurônio;", "montar uma camada como multiplicação de matrizes;", "contar os parâmetros de uma rede."],
    ["Regressão logística, produto escalar e matrizes (Matemática)."],
    [
        chute("Uma camada recebe 784 entradas e tem 128 neurônios. Quantos parâmetros ela tem?", ["912", "100.352", "100.480"], 2,
              ["Isso seria só somar.", "Faltaram os vieses: um por neurônio.", "Isso! 784 × 128 pesos + 128 vieses."],
              "Parâmetros de uma camada densa = entradas × saídas + saídas."),
        texto('O que uma camada acrescenta',
              '<p>Um neurônio faz uma soma ponderada das entradas, acrescenta um viés e aplica uma função. Os '
              '<b>pesos</b> dizem quanto cada entrada conta e em que sentido: positivo empurra a soma para cima, '
              'negativo, para baixo. O <b>viés</b> desloca o ponto em que o neurônio começa a responder. Pesos e '
              'vieses são os <b>parâmetros</b>, ou seja, tudo o que a rede aprende.</p>'
              + '<p><b>O limite de uma reta.</b> O exemplo clássico é o XOR, que vale 1 quando exatamente uma das '
              'duas entradas é 1. Os pontos (0, 1) e (1, 0) são de uma classe; (0, 0) e (1, 1), da outra. As duas '
              'classes ocupam as diagonais de um quadrado, e nenhuma reta separa diagonais que se cruzam. Um modelo '
              'linear sempre erra pelo menos um ponto.</p>'
              + '<p><b>Dois neurônios ocultos resolvem.</b> O livro mostra uma solução montada à mão. O primeiro '
              'neurônio calcula ReLU(x1 + x2), e o segundo, ReLU(x1 + x2 − 1). A saída é o primeiro menos duas '
              'vezes o segundo:</p>'
              + py('import numpy as np\nrelu = lambda z: np.maximum(0, z)\nX = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])\nh1 = relu(X[:, 0] + X[:, 1])\nh2 = relu(X[:, 0] + X[:, 1] - 1)\nprint(np.column_stack([h1, h2]))  # (0,1) e (1,0) viram o mesmo ponto\nprint(h1 - 2 * h2)                # [0 1 1 0]: é o XOR')
              + '<p>A camada oculta criou <b>novas características</b>. No espaço delas, os dois pontos da classe 1 '
              'caem no mesmo lugar, e uma reta passa a bastar. Essa é a função de uma camada: reescrever os dados '
              'até que a próxima conta fique simples. Aqui os pesos foram escolhidos por nós; no treino, a rede os '
              'encontra sozinha.</p>'
              + '<p><i>Fonte: <a href="https://d2l.ai/chapter_multilayer-perceptrons/mlp.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Multilayer Perceptrons”, partes “Limits of Linear '
              'Models” e “Solving XOR with Two ReLU Units”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning'),
        texto('Ler uma rede pelos formatos',
              '<p>Calcular um neurônio por vez seria lento. O livro organiza tudo em matrizes: cada <b>linha de '
              'X</b> é um exemplo, e cada <b>coluna de W</b> guarda os pesos de um neurônio. Uma única '
              'multiplicação calcula todos os neurônios para todos os exemplos do lote.</p>'
              + '<p><b>A regra dos formatos.</b> Se X é (n, d) e W é (d, h), então X @ W é (n, h): n exemplos, agora '
              'descritos por h números. O d do meio precisa coincidir. O viés tem formato (h,), um valor por '
              'neurônio, e o NumPy o repete em todas as linhas (é o broadcasting da Fase 2).</p>'
              + '<p><b>Seguindo a rede do exercício,</b> de 3 entradas para 5 neurônios e depois 2 saídas, com 4 '
              'exemplos:</p><ul><li>(4, 3) @ (3, 5) dá (4, 5);</li><li>(4, 5) @ (5, 2) dá (4, 2).</li></ul><p>A '
              'saída de uma camada é a entrada da próxima. Se der erro de formato, escreva essa sequência no papel '
              'e procure o par que não encaixa.</p>'
              + '<p><b>Contar parâmetros.</b> Cada camada tem entradas × neurônios pesos, mais um viés por neurônio. '
              'Na rede acima, (3 × 5 + 5) + (5 × 2 + 2) = 20 + 12 = <b>32</b>. O tamanho do lote não entra na '
              'conta, porque os mesmos pesos servem para todos os exemplos.</p>'
              + py('tamanhos = [3, 5, 2]\ntotal = sum(e * s + s for e, s in zip(tamanhos, tamanhos[1:]))\nprint(total)  # 32')
              + '<p><b>Largura ou profundidade?</b> Uma única camada oculta, se for larga o bastante, consegue '
              'aproximar qualquer função contínua num intervalo limitado. O teorema garante que os pesos existem, '
              'mas não diz que o treino vai encontrá-los. Com mais camadas, cada uma reaproveita o que a anterior '
              'construiu, e muitas vezes bastam menos neurônios.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=MfIjxPh6Pys&t=2048s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 10</a>, no canal Stanford Online, <b>de 34:08 a 51:14</b>: a arquitetura de uma '
              'rede neural.</p>'
              + '<p><i>Fonte: <a href="https://d2l.ai/chapter_multilayer-perceptrons/mlp.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Multilayer Perceptrons”, partes “Hidden Layers” e '
              '“Expressive Power”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning'),
        ver("como o vídeo descreve o que cada camada de neurônios “procura” na imagem"),
        nota("A conta de uma camada", [
            (r"$z = w \cdot x + b$", "soma ponderada", "Um neurônio: produto escalar mais viés."),
            (r"$a = f(z)$", "ativação", "Uma função não linear, como ReLU ou sigmoide."),
            (r"$A = f(XW + b)$", "camada inteira", "Todos os neurônios de uma vez, para um lote de exemplos."),
            ("<code>nn.Linear(784, 128)</code>", "no PyTorch", "Guarda W (128 × 784) e b (128)."),
        ], rot="Agora sim, a fórmula"),
        cod("Uma camada com NumPy", "Implemente <code>camada(X, W, b)</code> com ativação ReLU e passe um lote de 4 exemplos por uma rede de duas camadas (3 → 5 → 2).",
            '''
import numpy as np

def relu(z):
    return np.maximum(0, z)

def camada(X, W, b):
    return X

rng = np.random.default_rng(0)
X = rng.normal(size=(4, 3))
W1, b1 = rng.normal(size=(3, 5)), np.zeros(5)
W2, b2 = rng.normal(size=(5, 2)), np.zeros(2)

resultado = camada(camada(X, W1, b1), W2, b2)
print(resultado.shape)
''',
            [("Formato (4, 2)", "assert resultado.shape == (4, 2), f'shape = {resultado.shape}'"), ("Valores corretos", "import numpy as np\nassert np.allclose(resultado, relu(relu(X @ W1 + b1) @ W2 + b2))"), ("Sem negativos (ReLU)", "assert (resultado >= 0).all()")],
            '''
import numpy as np

def relu(z):
    return np.maximum(0, z)

def camada(X, W, b):
    return relu(X @ W + b)

rng = np.random.default_rng(0)
X = rng.normal(size=(4, 3))
W1, b1 = rng.normal(size=(3, 5)), np.zeros(5)
W2, b2 = rng.normal(size=(5, 2)), np.zeros(2)

resultado = camada(camada(X, W1, b1), W2, b2)
print(resultado.shape)
''', ["<code>relu(X @ W + b)</code>: multiplicação de matrizes e broadcasting do viés."]),
        lab("A mesma rede no PyTorch", '''
import torch
from torch import nn

rede = nn.Sequential(nn.Linear(784, 128), nn.ReLU(), nn.Linear(128, 10))
x = torch.randn(32, 784)            # lote de 32 imagens 28x28 achatadas
print(rede(x).shape)                 # (32, 10): uma nota por dígito
print(sum(p.numel() for p in rede.parameters()), "parâmetros")
''', corpo="<p>Rode no Colab:</p>", exps=["Confira a contagem de parâmetros na mão.", "Acrescente uma camada de 64 neurônios no meio."]),
        erros([("Esquecer a ativação entre camadas.", "Sem ela, várias camadas lineares equivalem a uma só."), ("Formatos que não batem.", "A saída de uma camada é a entrada da próxima: confira os <code>shape</code>."), ("Achar que mais camadas é sempre melhor.", "Mais capacidade = mais dados e cuidado com overfitting.")]),
        ponte("De 100 mil a 100 bilhões", "<p>A rede do exercício tem uns 100 mil parâmetros. Um LLM tem dezenas ou centenas de bilhões, mas cada camada linear dele faz exatamente <code>XW + b</code>. O que muda é a escala e a arquitetura em volta (atenção, normalização).</p>"),
        quiz([
            ("O que o viés faz num neurônio?", ["Multiplica as entradas.", "Desloca a soma, permitindo ativar mesmo com entradas zero.", "Normaliza a saída."], 1, "Como o b da reta."),
            ("Por que precisamos de funções de ativação não lineares?", ["Para acelerar.", "Sem elas, a rede inteira vira uma única transformação linear.", "Para ter menos pesos."], 1, "A não linearidade dá poder."),
            ("Parâmetros de <code>nn.Linear(10, 3)</code>:", ["13", "30", "33"], 2, "10 × 3 + 3."),
        ]),
    ],
    ["Neurônio: soma ponderada + viés, depois ativação.", "Camada: <code>f(XW + b)</code> para um lote inteiro.", "Parâmetros = entradas × saídas + saídas."],
    "Funções de ativação.",
    livro=("D2L:chapter_multilayer-perceptrons/mlp", "Seção 4.1, “Multilayer Perceptrons”, até a parte “Solving XOR with Two ReLU Units”", "Como o livro prova que nenhuma reta resolve o XOR?"))

AULAS["Funções de ativação"] = aula(
    25,
    "Sem ativação, empilhar camadas não adianta: tudo vira uma reta. A função de ativação é a pitada de não linearidade que deixa a rede desenhar curvas, e a escolha dela já decidiu se redes profundas treinavam ou não.",
    ["conhecer sigmoide, tanh, ReLU, GELU e softmax;", "entender o problema do gradiente que desaparece;", "escolher a ativação de cada camada."],
    ["Neurônio, camadas e pesos."],
    [
        chute("Qual a derivada da sigmoide quando a entrada é muito grande (por exemplo, 10)?", ["Grande.", "Quase zero.", "Exatamente 1."], 1,
              ["A curva fica plana nas pontas.", "Isso! A sigmoide satura e o gradiente some: as camadas de baixo param de aprender.", "Só a identidade tem derivada 1 sempre."],
              "Por isso a ReLU, com derivada 1 para positivos, destravou as redes profundas."),
        texto('O que a derivada da ativação decide',
              '<p><b>Por que ela existe.</b> Uma conta linear aplicada a outra continua linear. Sem ativação, (X '
              'W1) W2 é o mesmo que X (W1 W2): duas camadas equivalem a uma com outra matriz. O código '
              'confirma:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nX, W1, W2 = rng.normal(size=(4, 3)), rng.normal(size=(3, 5)), rng.normal(size=(5, 2))\nprint(np.allclose((X @ W1) @ W2, X @ (W1 @ W2)))  # True: vira uma camada só')
              + '<p>Qualquer curva quebra essa equivalência. A escolha entre as curvas depende de outra coisa: o '
              '<b>treino</b>. Para ajustar um peso, o gradiente é multiplicado pela derivada da ativação. Onde ela '
              'é quase zero, o peso quase não muda.</p>'
              + '<p><b>Sigmoide e tanh saturam.</b> A sigmoide leva qualquer número para o intervalo de 0 a 1, e sua '
              'derivada nunca passa de 0,25. Longe do zero, a curva fica plana e a derivada some. Em várias '
              'camadas, esses fatores se multiplicam: em dez, só a sigmoide já reduz o gradiente a, no máximo, 0,25 '
              'elevado a 10, cerca de um milionésimo. É o <b>gradiente que desaparece</b>. A tanh, de −1 a 1, tem '
              'derivada de até 1, mas também satura.</p>'
              + '<p><b>ReLU mantém o sinal.</b> Para z positivo, a derivada é exatamente 1, por maior que seja z. '
              'Para z negativo, é 0, e aí está o risco: se um neurônio recebe soma negativa em todos os exemplos, '
              'ele para de aprender (a ReLU “morta”). A <b>Leaky ReLU</b> evita isso com uma inclinação pequena, em '
              'torno de 0,01, no lado negativo.</p>'
              + '<p><b>GELU</b> é uma versão suave da ReLU, sem a quina no zero, e é comum nos Transformers.</p>'
              + '<p><b>Camada oculta e saída têm papéis diferentes.</b> Nas ocultas, comece pela ReLU. Na saída, a '
              'função segue o que você quer prever: sigmoide para sim ou não, softmax para uma entre várias classes '
              'e nenhuma para um número qualquer. No exercício, repare no gradiente em z = 10: é a saturação em '
              'números.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=zUazLXZZA2U&t=2003s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 11</a>, no canal Stanford Online, <b>de 33:23 a 45:32</b>: as funções de ativação '
              'e o papel delas.</p>'
              + '<p><i>Fontes: <a '
              'href="https://d2l.ai/chapter_multilayer-perceptrons/mlp.html#sec-activation-functions" '
              'target="_blank" rel="noopener"><i>Dive into Deep Learning</i>, “Activation Functions”</a>, <a '
              'href="https://d2l.ai/chapter_multilayer-perceptrons/numerical-stability-and-init.html" '
              'target="_blank" rel="noopener">“Numerical Stability and Initialization”</a> e <a '
              'href="https://developers.google.com/machine-learning/crash-course/neural-networks/activation-functions?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Machine Learning Crash Course, “Redes neurais: funções de '
              'ativação”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e Google'),
        tabela("As principais", ["Ativação", "Fórmula", "Onde usar"], [
            ["ReLU", "max(0, z)", "camadas ocultas: padrão"],
            ["GELU", "z·Φ(z) (suave)", "Transformers e LLMs"],
            ["Sigmoide", "1 / (1 + e^(−z))", "saída binária"],
            ["Tanh", "entre −1 e 1", "RNNs clássicas"],
            ["Softmax", "e^z / Σe^z", "saída multiclasse"],
        ]),
        cod("Ativações e suas derivadas", "Implemente <code>sigmoide</code>, <code>d_sigmoide</code> (σ(z)·(1 − σ(z))), <code>relu</code> e <code>d_relu</code> (1 se z &gt; 0, senão 0). Depois compare os gradientes em z = 10.",
            '''
import numpy as np

def sigmoide(z): return z
def d_sigmoide(z): return z
def relu(z): return z
def d_relu(z): return z

z = np.array([-10.0, 0.0, 10.0])
print(d_sigmoide(z), d_relu(z))
''',
            [("Sigmoide", "import numpy as np\nassert np.allclose(sigmoide(np.array([0.0])), [0.5])"), ("Derivada da sigmoide", "import numpy as np\nassert np.allclose(d_sigmoide(np.array([0.0])), [0.25]) and d_sigmoide(np.array([10.0]))[0] < 1e-4"),
             ("ReLU e derivada", "import numpy as np\nz = np.array([-2.0, 3.0])\nassert np.allclose(relu(z), [0, 3]) and np.allclose(d_relu(z), [0, 1])")],
            '''
import numpy as np

def sigmoide(z): return 1 / (1 + np.exp(-z))
def d_sigmoide(z): return sigmoide(z) * (1 - sigmoide(z))
def relu(z): return np.maximum(0, z)
def d_relu(z): return (z > 0).astype(float)

z = np.array([-10.0, 0.0, 10.0])
print(d_sigmoide(z), d_relu(z))
''', ["<code>(z &gt; 0).astype(float)</code> é a derivada da ReLU."]),
        erros([("Sigmoide nas camadas ocultas de redes profundas.", "Gradientes somem. Use ReLU ou GELU."), ("Softmax e depois <code>CrossEntropyLoss</code> no PyTorch.", "A perda já aplica o softmax internamente: aplique duas vezes e o treino piora."), ("Neurônios ReLU “mortos”.", "Se a soma for sempre negativa, o gradiente é zero para sempre. Taxas menores ou LeakyReLU ajudam.")]),
        ponte("Ativações nos LLMs", "<p>Os blocos de rede neural dentro de cada camada de um Transformer usam GELU ou SwiGLU, versões suaves da ReLU. E na última camada, um softmax sobre o vocabulário inteiro transforma notas em probabilidades para o próximo token.</p>"),
        quiz([
            ("Qual ativação é o padrão em camadas ocultas?", ["Sigmoide.", "ReLU (ou GELU).", "Softmax."], 1, "Gradientes saudáveis."),
            ("O que é o gradiente que desaparece?", ["Pesos que viram zero.", "Derivadas muito pequenas que impedem as camadas iniciais de aprender.", "Um erro de memória."], 1, "Comum com sigmoide."),
            ("Qual ativação usar na saída com 10 classes?", ["ReLU.", "Softmax.", "Tanh."], 1, "Probabilidades que somam 1."),
        ]),
    ],
    ["Ativações dão não linearidade às redes.", "ReLU/GELU nas ocultas; sigmoide ou softmax na saída.", "Saturação faz o gradiente sumir."],
    "Função de perda.",
    livro=("D2L:chapter_multilayer-perceptrons/mlp", "Seção 4.1, “Multilayer Perceptrons”, parte “Activation Functions”", "Que gráficos de derivadas o livro mostra?"))

AULAS["Função de perda"] = aula(
    25,
    "Para aprender, a rede precisa de um número que diga o quão errada ela está. A função de perda é esse número, e escolher a perda certa é dizer ao modelo o que você realmente quer que ele faça.",
    ["usar MSE para regressão e entropia cruzada para classificação;", "calcular a entropia cruzada à mão;", "entender por que a perda precisa ser derivável."],
    ["Funções de ativação e métricas."],
    [
        chute("O modelo deu 0,9 de probabilidade para a classe certa num exemplo e 0,1 em outro. Qual exemplo gera mais perda na entropia cruzada?", ["O de 0,9.", "O de 0,1.", "Os dois iguais."], 1,
              ["−log(0,9) ≈ 0,1: pequena.", "Isso! −log(0,1) ≈ 2,3: errar com confiança custa caro.", "O logaritmo pune muito mais o 0,1."],
              "Entropia cruzada = −log(probabilidade dada à resposta certa)."),
        texto('O custo de estar convicto e errado',
              '<p>Num classificador, a última camada devolve um número por classe, os <b>logits</b>. Eles podem ser '
              'negativos e não somam 1. O <b>softmax</b> os transforma em probabilidades: calcula a exponencial de '
              'cada um e divide pela soma.</p>'
              + '<p><b>A entropia cruzada olha só para a classe certa:</b> a perda é −log da probabilidade que o '
              'modelo deu a ela. No exemplo do livro, os logits 1,0, 2,2 e 0,3 viram cerca de 21%, 69% e 10%. Se a '
              'resposta for a segunda classe, a perda é −log(0,69) ≈ 0,37. Se for a terceira, −log(0,10) ≈ 2,3, '
              'seis vezes mais. Quando a probabilidade da classe certa tende a 0, a perda cresce sem limite.</p>'
              + py('import numpy as np\nfor p in [0.99, 0.69, 0.10, 0.01]:\n    print(p, round(-np.log(p), 2))  # 0.01, 0.37, 2.3, 4.61')
              + '<p><b>De onde vem o log.</b> Queremos os pesos que tornam os rótulos observados o mais prováveis '
              'possível. A probabilidade de acertar todos os exemplos é um produto. O log transforma o produto em '
              'soma, e o sinal de menos transforma “maximizar” em “minimizar”.</p>'
              + '<p><b>Por que não usar MSE aqui.</b> Com o softmax, a derivada da entropia cruzada em relação a cada '
              'logit é simplesmente <b>probabilidade prevista − valor real</b>: erro grande, correção grande. Com '
              'sigmoide e MSE, entra também a derivada da sigmoide, que some justamente quando o modelo erra com '
              'convicção. Para um exemplo positivo com logit −5, o gradiente é cerca de −0,99 com entropia cruzada '
              'e −0,013 com MSE.</p>'
              + '<p><b>O cuidado numérico.</b> A exponencial de um logit grande, como 1.000, estoura a capacidade do '
              'computador. Subtrair o maior logit de cada linha não muda as probabilidades e evita o problema, '
              'porque o maior expoente passa a ser 0. É o softmax estável que o exercício pede.</p>'
              + '<p>No PyTorch, <code>nn.CrossEntropyLoss</code> recebe os <b>logits</b>, e não as probabilidades, '
              'porque já faz essa conta por dentro. Para conferir seu código: um modelo que chuta igualmente entre '
              '10 classes tem perda −log(0,1) ≈ 2,3. Se a sua rede começa o treino muito acima disso, '
              'desconfie.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=MfIjxPh6Pys&t=1515s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 10</a>, no canal Stanford Online, <b>de 25:15 a 34:08</b>: softmax e funções de '
              'perda.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_linear-classification/softmax-regression.html" '
              'target="_blank" rel="noopener"><i>Dive into Deep Learning</i>, “Softmax Regression”</a> e <a '
              'href="https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html" target="_blank" '
              'rel="noopener">PyTorch, “CrossEntropyLoss”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e PyTorch'),
        nota("As perdas mais usadas", [
            (r"$\frac{1}{n}\sum (y - \hat y)^2$", "MSE", "Regressão. Pune muito erros grandes."),
            (r"$\frac{1}{n}\sum |y - \hat y|$", "MAE", "Regressão robusta a outliers."),
            (r"$-\log \hat p_{\text{correta}}$", "entropia cruzada", "Classificação. <code>nn.CrossEntropyLoss</code> recebe as notas brutas (logits)."),
            ("Perda × métrica", "diferença", "A perda precisa ser derivável para o gradiente; a métrica (acurácia, F1) é o que você reporta."),
        ], rot="Agora sim, as fórmulas"),
        cod("Entropia cruzada do zero", "Implemente a entropia cruzada média a partir de <b>logits</b> (notas brutas): aplique o softmax estável e tire −log da probabilidade da classe certa.",
            '''
import numpy as np

def entropia_cruzada(logits, rotulos):
    return 0.0

logits = np.array([[2.0, 1.0, 0.1], [0.5, 2.5, 0.3]])
rotulos = np.array([0, 1])
print(round(entropia_cruzada(logits, rotulos), 4))
''',
            [("Valor correto", "import numpy as np\nassert abs(entropia_cruzada(np.array([[2.0, 1.0, 0.1], [0.5, 2.5, 0.3]]), np.array([0, 1])) - 0.3185) < 1e-3"),
             ("Logits enormes não quebram", "import numpy as np\nr = entropia_cruzada(np.array([[1000.0, 0.0]]), np.array([0]))\nassert np.isfinite(r) and r < 1e-6"),
             ("Uniforme = log(classes)", "import numpy as np\nassert abs(entropia_cruzada(np.zeros((1, 4)), np.array([2])) - np.log(4)) < 1e-9")],
            '''
import numpy as np

def entropia_cruzada(logits, rotulos):
    z = logits - logits.max(axis=1, keepdims=True)
    log_probs = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
    return float(-log_probs[np.arange(len(rotulos)), rotulos].mean())

logits = np.array([[2.0, 1.0, 0.1], [0.5, 2.5, 0.3]])
rotulos = np.array([0, 1])
print(round(entropia_cruzada(logits, rotulos), 4))
''', ["Subtraia o máximo de cada linha antes de exponenciar.", "log softmax = z − log(Σ e^z); pegue a coluna do rótulo de cada linha."]),
        erros([("MSE para classificação.", "Aprende devagar e mal. Use entropia cruzada."), ("Calcular log da probabilidade sem estabilidade.", "log(0) = −∞. Trabalhe com log-softmax."), ("Otimizar a perda e reportar outra coisa sem checar.", "Perda caindo e métrica piorando indica problema.")]),
        ponte("A perda dos LLMs", "<p>O pré-treino de um LLM minimiza exatamente a entropia cruzada do próximo token, somada sobre trilhões de tokens. A “perplexidade” que aparece em artigos é só e elevado à perda média.</p>"),
        quiz([
            ("Para regressão, a perda padrão é:", ["Entropia cruzada.", "MSE.", "Acurácia."], 1, "Erro quadrático."),
            ("Por que a acurácia não serve como perda?", ["É lenta.", "Não é derivável de forma útil para o gradiente.", "É sempre alta."], 1, "Muda aos saltos."),
            ("Errar com convicção, na entropia cruzada:", ["Custa pouco.", "Custa muito.", "Não custa nada."], 1, "−log de um número pequeno é grande."),
        ]),
    ],
    ["A perda mede o erro de forma derivável.", "MSE para regressão; entropia cruzada para classificação.", "Use log-softmax estável."],
    "Backpropagation: como a rede aprende.",
    livro=("D2L:chapter_linear-classification/softmax-regression", "Seção 3.1, “Softmax Regression”, parte “The Cross-Entropy Loss”", "Como o livro chega à entropia cruzada a partir da máxima verossimilhança?"))

AULAS["Backpropagation"] = aula(
    40,
    "A rede errou. Qual dos milhões de pesos é culpado, e quanto? A retropropagação responde com a regra da cadeia: o erro é distribuído de trás para frente, camada por camada, e cada peso recebe sua parte da culpa.",
    ["aplicar a regra da cadeia num grafo de contas;", "fazer forward e backward numa rede pequena;", "conferir gradientes numericamente."],
    ["Derivadas (Matemática), função de perda e gradiente descendente."],
    [
        chute("Em <code>y = (a · b) + c</code>, com a = 2, b = 3, c = 1, qual a derivada de y em relação a a?", ["1", "3", "6"], 1,
              ["1 é a derivada em relação a c.", "Isso! Mudar a em uma unidade muda a·b em b = 3 unidades.", "6 é o valor de a·b."],
              "Cada operação sabe a própria derivada local; a cadeia multiplica tudo."),
        texto('Um grafo percorrido de trás para frente',
              '<p>Christopher Olah sugere desenhar a conta como um <b>grafo</b>: cada operação é um nó, e as setas '
              'mostram quem depende de quem. A derivada local de cada seta é fácil. A regra da cadeia junta todas: '
              '<b>multiplique ao longo de um caminho e some os caminhos</b> diferentes que chegam ao mesmo '
              'ponto.</p>'
              + '<p><b>Um exemplo completo.</b> O livro usa e = (a + b) × c, com a = 2, b = 1 e c = '
              '−3:</p><ol><li><b>ida:</b> u = a + b = 3 e e = u × c = −9. Guarde u e c;</li><li><b>volta, no '
              'produto:</b> a derivada de e em relação a u é c = −3, e em relação a c é u = 3;</li><li><b>volta, na '
              'soma:</b> u muda junto com a e com b, com derivada 1. As duas recebem −3 × 1 = '
              '−3.</li></ol><p>Leitura: aumentar a em 0,1 muda e em cerca de −0,3.</p>'
              + '<p><b>Dois padrões ajudam a memorizar.</b> A soma <b>copia</b> o gradiente para cada parcela. O '
              'produto o multiplica pelo <b>outro fator</b>. É por isso que a volta precisa dos valores calculados '
              'na ida, e que treinar gasta bem mais memória do que só prever.</p>'
              + '<p><b>Por que de trás para frente?</b> Nos dois sentidos o resultado é o mesmo, mas o custo não. '
              'Começando por uma entrada, cada passada dá a derivada em relação a um único parâmetro. Começando '
              'pela perda, uma só passada dá a derivada em relação a <b>todos</b>. Com um milhão de parâmetros, a '
              'diferença é de cerca de um milhão de vezes.</p>'
              + '<p><b>Confira com números.</b> Mude um pouco a entrada, para mais e para menos, e veja quanto a '
              'saída muda:</p>'
              + py('f = lambda a, b, c: (a + b) * c\neps = 1e-5\na, b, c = 2.0, 1.0, -3.0\nprint((f(a + eps, b, c) - f(a - eps, b, c)) / (2 * eps))  # -3\nprint((f(a, b, c + eps) - f(a, b, c - eps)) / (2 * eps))  # 3')
              + '<p><b>Nos exercícios.</b> O neurônio é uma cadeia de três contas: soma ponderada, sigmoide e erro ao '
              'quadrado. Escreva a derivada local de cada uma e multiplique da perda até o peso. Na rede do XOR, a '
              'ideia é igual, agora com matrizes: o gradiente que chega à camada oculta ainda precisa ser '
              'multiplicado, elemento a elemento, pela derivada da tanh.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=zUazLXZZA2U&t=412s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 11</a>, no canal Stanford Online, <b>de 6:52 a 22:15</b>: as derivadas de uma '
              'rede, com a regra da cadeia.</p>'
              + '<p><i>Fontes: <a href="https://colah.github.io/posts/2015-08-Backprop/" target="_blank" '
              'rel="noopener">Christopher Olah, “Calculus on Computational Graphs: Backpropagation”</a> e <a '
              'href="https://d2l.ai/chapter_multilayer-perceptrons/backprop.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Backpropagation”</a>.</i></p>',
              rot='Teoria · Christopher Olah e Dive into Deep Learning'),
        ver("como o vídeo mostra a sensibilidade da perda a cada peso"),
        nota("A regra da cadeia", [
            (r"$\frac{\partial L}{\partial w} = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z} \cdot \frac{\partial z}{\partial w}$", "cadeia", "Multiplique as derivadas locais pelo caminho."),
            ("Forward", "ida", "Calcula e guarda os valores intermediários."),
            ("Backward", "volta", "Usa esses valores para calcular os gradientes de trás para frente."),
            ("Checagem numérica", "conferência", "(L(w + ε) − L(w − ε)) / 2ε deve bater com o gradiente."),
        ], rot="Agora sim, a regra"),
        cod("Backprop num neurônio", "Um neurônio com sigmoide e perda MSE: z = w·x + b, a = σ(z), L = (a − y)². Complete o backward e confira com a derivada numérica.",
            '''
import numpy as np

def sig(z): return 1 / (1 + np.exp(-z))

def perda(w, b, x, y):
    return (sig(w * x + b) - y) ** 2

def gradientes(w, b, x, y):
    z = w * x + b
    a = sig(z)
    dL_da = 0.0
    da_dz = 0.0
    dL_dw = 0.0
    dL_db = 0.0
    return dL_dw, dL_db

w, b, x, y = 0.5, -0.2, 1.5, 1.0
print(gradientes(w, b, x, y))
''',
            [("dL/dw bate com o numérico", "e = 1e-6\nnum = (perda(w + e, b, x, y) - perda(w - e, b, x, y)) / (2 * e)\nassert abs(gradientes(w, b, x, y)[0] - num) < 1e-6, f'analítico {gradientes(w, b, x, y)[0]}, numérico {num}'"),
             ("dL/db bate com o numérico", "e = 1e-6\nnum = (perda(w, b + e, x, y) - perda(w, b - e, x, y)) / (2 * e)\nassert abs(gradientes(w, b, x, y)[1] - num) < 1e-6")],
            '''
import numpy as np

def sig(z): return 1 / (1 + np.exp(-z))

def perda(w, b, x, y):
    return (sig(w * x + b) - y) ** 2

def gradientes(w, b, x, y):
    z = w * x + b
    a = sig(z)
    dL_da = 2 * (a - y)
    da_dz = a * (1 - a)
    dL_dw = dL_da * da_dz * x
    dL_db = dL_da * da_dz
    return dL_dw, dL_db

w, b, x, y = 0.5, -0.2, 1.5, 1.0
print(gradientes(w, b, x, y))
''', ["dL/da = 2(a − y); da/dz = a(1 − a); dz/dw = x; dz/db = 1.", "Multiplique pela cadeia."]),
        cod("Uma rede aprende XOR", "Treine uma rede 2 → 4 → 1 (tanh na oculta, sigmoide na saída) com backprop para aprender o XOR. Os gradientes da saída já estão prontos; complete os da camada oculta.",
            '''
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
rng = np.random.default_rng(1)
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)

for passo in range(5000):
    h = np.tanh(X @ W1 + b1)
    p = 1 / (1 + np.exp(-(h @ W2 + b2)))
    dz2 = (p - y) / len(X)              # entropia cruzada + sigmoide
    dW2, db2 = h.T @ dz2, dz2.sum(axis=0)
    dh = dz2 @ W2.T
    dz1 = dh                             # complete: derivada da tanh é 1 - h**2
    dW1, db1 = X.T @ dz1, dz1.sum(axis=0)
    for P, G in [(W1, dW1), (b1, db1), (W2, dW2), (b2, db2)]:
        P -= 1.0 * G

print(np.round(p.ravel(), 2))
''',
            [("Aprende o XOR", "assert ((p.ravel() > 0.5).astype(int) == [0, 1, 1, 0]).all(), f'p = {p.ravel().round(2)}'")],
            '''
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)
rng = np.random.default_rng(1)
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)

for passo in range(5000):
    h = np.tanh(X @ W1 + b1)
    p = 1 / (1 + np.exp(-(h @ W2 + b2)))
    dz2 = (p - y) / len(X)
    dW2, db2 = h.T @ dz2, dz2.sum(axis=0)
    dh = dz2 @ W2.T
    dz1 = dh * (1 - h ** 2)
    dW1, db1 = X.T @ dz1, dz1.sum(axis=0)
    for P, G in [(W1, dW1), (b1, db1), (W2, dW2), (b2, db2)]:
        P -= 1.0 * G

print(np.round(p.ravel(), 2))
''', ["<code>dz1 = dh * (1 - h ** 2)</code>: a cadeia passa pela derivada da tanh."], rot="Mão no código · nível 2"),
        erros([("Esquecer de multiplicar pela derivada da ativação.", "O gradiente fica errado e a rede não aprende. Confira numericamente."), ("Achar que backprop é um algoritmo de aprendizado.", "Ele só calcula gradientes; quem aprende é o otimizador."), ("Não guardar os valores do forward.", "O backward precisa deles.")]),
        ponte("Autograd faz isso por você", "<p>No PyTorch, <code>loss.backward()</code> faz exatamente o que você escreveu, automaticamente, para qualquer rede. Mas entender a cadeia ajuda a diagnosticar gradientes que somem ou explodem, um problema real em redes profundas e LLMs.</p>"),
        quiz([
            ("O que a retropropagação calcula?", ["A saída da rede.", "Os gradientes da perda em relação a cada peso.", "A acurácia."], 1, "Pela regra da cadeia."),
            ("Para que guardar os valores do forward?", ["Para o backward usar nas derivadas locais.", "Para imprimir.", "Não é preciso."], 0, "Cada derivada depende deles."),
            ("Como conferir se o gradiente está certo?", ["Pela acurácia.", "Comparando com a diferença numérica.", "Não dá."], 1, "Gradient checking."),
        ]),
    ],
    ["Backprop aplica a regra da cadeia de trás para frente.", "Forward guarda valores; backward usa-os para os gradientes.", "Confira gradientes numericamente."],
    "Gradiente descendente e otimizadores.",
    livro=("D2L:chapter_multilayer-perceptrons/backprop", "Seção 4.3, “Backpropagation”", "Que valores calculados na ida o livro guarda para usar na volta?"))

AULAS["Gradiente descendente e otimizadores (SGD, Adam)"] = aula(
    30,
    "Você já sabe descer a montanha com o gradiente. Mas o terreno de uma rede neural tem vales estreitos, platôs e milhões de dimensões. Otimizadores como momentum e Adam são técnicas de alpinismo que descem mais rápido e com menos tropeços.",
    ["entender SGD com lotes;", "entender momentum e Adam;", "escolher otimizador e taxa de aprendizado."],
    ["Backpropagation e gradiente descendente (Matemática)."],
    [
        chute("Por que treinar com mini-lotes em vez de usar todos os dados a cada passo?", ["Porque fica mais exato.", "Porque cada passo fica muito mais barato, e o ruído até ajuda a escapar de lugares ruins.", "Porque é obrigatório."], 1,
              ["O gradiente de um lote é uma estimativa, não exato.", "Isso! Milhares de passos baratos vencem poucos passos caros.", "É uma escolha prática."],
              "SGD com mini-lotes é a base de todo treino moderno."),
        texto('O problema do vale estreito',
              '<p><b>Por que usar lotes.</b> Calcular o gradiente com todos os dados a cada passo é caro. O SGD usa '
              'um lote sorteado: a direção é uma estimativa, certa em média e com algum ruído. Lotes maiores têm '
              'menos ruído, e a placa de vídeo processa o lote inteiro em paralelo. Com taxa fixa, porém, o ruído '
              'impede o treino de parar exatamente no mínimo: ele fica oscilando em volta. Por isso se costuma '
              'diminuir a taxa no fim.</p>'
              + '<p><b>O vale estreito.</b> Na função do exercício, x² + 25y², a direção y é 25 vezes mais curva que '
              'x. A taxa precisa ser pequena para não saltar de um lado ao outro em y, e com ela o avanço em x fica '
              'lento. Uma taxa única não serve bem às duas direções.</p>'
              + '<p><b>Momentum: somar o que se repete.</b> Ele guarda uma velocidade, que é a soma dos gradientes '
              'passados, cada vez com menos peso. Há dois efeitos:</p><ul><li>se o gradiente aponta sempre para o '
              'mesmo lado, os passos se acumulam até 1/(1 − β) vezes. Com β = 0,9, são 10 vezes;</li><li>se ele '
              'troca de sinal a cada passo, as contribuições se cancelam em parte, e o zigue-zague '
              'diminui.</li></ul>'
              + '<p><b>Adam: um passo para cada parâmetro.</b> Ele mantém duas médias móveis: a dos gradientes (a '
              'direção, como no momentum) e a dos gradientes ao quadrado (o tamanho típico). O passo é a primeira '
              'dividida pela raiz da segunda. Assim, um parâmetro de gradiente enorme e outro de gradiente '
              'minúsculo andam distâncias parecidas. No primeiro passo, isso é exato:</p>'
              + py('import numpy as np\ng = np.array([100.0, 0.01])     # gradientes muito diferentes\nb1, b2, lr, eps = 0.9, 0.999, 0.001, 1e-8\nm, v = (1 - b1) * g, (1 - b2) * g**2\nm, v = m / (1 - b1), v / (1 - b2)  # correção do início\nprint(lr * m / (np.sqrt(v) + eps)) # [0.001 0.001]')
              + '<p>A <b>correção do início</b> existe porque as médias começam em zero e, nos primeiros passos, '
              'ficariam baixas demais.</p>'
              + '<p><b>AdamW.</b> Somar uma penalidade de pesos ao gradiente e entregar tudo ao Adam distorce a '
              'regularização, porque a penalidade também é dividida pela escala de cada parâmetro. O AdamW encolhe '
              'os pesos numa conta separada. Na prática, comece por ele, com taxa 0,001, e ajuste a taxa antes de '
              'trocar de otimizador.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=zUazLXZZA2U&t=3760s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 11</a>, no canal Stanford Online, <b>de 1:02:40 a 1:12:30</b>: lotes e '
              'momentum.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_optimization/minibatch-sgd.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Stochastic and Minibatch Gradient Descent”</a>, <a '
              'href="https://d2l.ai/chapter_optimization/momentum.html" target="_blank" '
              'rel="noopener">“Momentum”</a> e <a href="https://d2l.ai/chapter_optimization/adam.html" '
              'target="_blank" rel="noopener">“Adam and AdamW”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning'),
        nota("Os otimizadores", [
            (r"$w \leftarrow w - \eta g$", "SGD", "Passo na direção oposta ao gradiente do lote."),
            (r"$v \leftarrow \beta v + g;\ w \leftarrow w - \eta v$", "momentum", "Acumula a direção dos passos anteriores."),
            ("Adam", "momento + escala adaptativa", "Média dos gradientes e dos quadrados; passo ajustado por parâmetro. Padrão em deep learning."),
            ("AdamW", "Adam + weight decay correto", "Padrão para Transformers e LLMs."),
        ], rot="Agora sim, as fórmulas"),
        cod("Momentum num vale estreito", "Minimize f(x, y) = x² + 25y² (um vale estreito) começando em (5, 1). Compare 50 passos de SGD (taxa 0.01) com 50 de momentum (taxa 0.01, β = 0.9).",
            '''
import numpy as np

def grad(p):
    return np.array([2 * p[0], 50 * p[1]])

def sgd(passos=50, lr=0.01):
    p = np.array([5.0, 1.0])
    for _ in range(passos):
        p = p - lr * grad(p)
    return p

def momentum(passos=50, lr=0.01, beta=0.9):
    p = np.array([5.0, 1.0])
    v = np.zeros(2)
    for _ in range(passos):
        pass  # atualize v e p
    return p

print(np.round(sgd(), 3), np.round(momentum(), 3))
''',
            [("Momentum chega mais perto do mínimo", "import numpy as np\nassert np.linalg.norm(momentum()) < np.linalg.norm(sgd()), f'sgd {sgd()}, momentum {momentum()}'"), ("Momentum converge", "import numpy as np\nassert np.linalg.norm(momentum(300)) < 1e-3")],
            '''
import numpy as np

def grad(p):
    return np.array([2 * p[0], 50 * p[1]])

def sgd(passos=50, lr=0.01):
    p = np.array([5.0, 1.0])
    for _ in range(passos):
        p = p - lr * grad(p)
    return p

def momentum(passos=50, lr=0.01, beta=0.9):
    p = np.array([5.0, 1.0])
    v = np.zeros(2)
    for _ in range(passos):
        v = beta * v + grad(p)
        p = p - lr * v
    return p

print(np.round(sgd(), 3), np.round(momentum(), 3))
''', ["<code>v = beta * v + grad(p)</code> e <code>p = p - lr * v</code>."]),
        erros([("Taxa de aprendizado alta demais.", "A perda oscila ou vira NaN. Diminua 10 vezes."), ("Mudar de otimizador antes de ajustar a taxa.", "A taxa importa mais que o otimizador."), ("Usar Adam com weight decay comum.", "Para regularizar direito, use AdamW.")]),
        ponte("O otimizador dos LLMs", "<p>LLMs são treinados com AdamW, taxa de aprendizado com aquecimento (warmup) e decaimento em cosseno, e lotes de milhões de tokens. Tudo variações do que você viu: o passo continua sendo “ande contra o gradiente”.</p>"),
        quiz([
            ("O que o momentum acumula?", ["Os pesos.", "A direção dos gradientes anteriores.", "A perda."], 1, "Inércia."),
            ("Qual otimizador é padrão para Transformers?", ["SGD puro.", "AdamW.", "Newton."], 1, "Adam com weight decay desacoplado."),
            ("Perda virou NaN. Primeiro suspeito:", ["Poucos dados.", "Taxa de aprendizado alta demais.", "Muitas camadas."], 1, "Diminua a taxa."),
        ]),
    ],
    ["SGD com mini-lotes é a base do treino.", "Momentum acelera nas direções consistentes; Adam adapta o passo.", "A taxa de aprendizado é o hiperparâmetro mais importante."],
    "Regularização em redes: dropout e weight decay.",
    livro=("D2L:chapter_optimization/adam", "Seção 9.5, “Adam and AdamW”", "Como o livro corrige o viés das médias no início do Adam?"))

AULAS["Regularização (dropout, weight decay)"] = aula(
    25,
    "Redes grandes decoram com facilidade. Duas técnicas simples seguram esse impulso: o weight decay, que cobra uma multa por pesos grandes, e o dropout, que desliga neurônios ao acaso no treino para nenhum deles virar indispensável.",
    ["entender e aplicar dropout;", "relacionar weight decay e Ridge;", "saber o comportamento diferente no treino e na avaliação."],
    ["Regularização Lasso e Ridge; overfitting."],
    [
        chute("Com dropout de 50% no treino, o que acontece na hora de prever?", ["Metade dos neurônios continua desligada.", "Todos os neurônios ficam ligados (e as saídas são reescaladas).", "A rede para de funcionar."], 1,
              ["Isso deixaria as previsões aleatórias.", "Isso! Na avaliação o dropout é desligado. Por isso existem <code>model.train()</code> e <code>model.eval()</code>.", "Ela funciona normalmente."],
              "Esquecer o <code>model.eval()</code> é um bug clássico."),
        texto('Encolher pesos e desligar neurônios',
              '<p><b>Weight decay.</b> Soma-se à perda uma penalidade proporcional ao quadrado dos pesos. No passo '
              'do SGD, isso equivale a multiplicar cada peso por (1 − taxa × λ) antes da atualização. Com taxa 0,1 '
              'e λ = 0,01, o fator é 0,999. Parece pouco, mas um peso que não receba nenhum gradiente cai para 37% '
              'do valor em 1.000 passos. Só permanecem grandes os pesos que os dados sustentam. É a mesma ideia do '
              'Ridge, da Fase 3. O viés costuma ficar fora da penalidade.</p>'
              + '<p><b>Dropout.</b> A cada passo do treino, cada ativação é zerada com probabilidade p. Srivastava e '
              'colegas explicam o motivo: os neurônios deixam de se <b>adaptar demais uns aos outros</b>, porque '
              'nenhum pode contar com a presença de um vizinho específico. Outra forma de ver é que cada passo '
              'treina uma versão reduzida da rede, e a rede completa funciona como uma média aproximada de todas '
              'elas.</p>'
              + '<p><b>Por que dividir por (1 − p).</b> Zerar 30% das ativações diminui a soma que chega à camada '
              'seguinte. Para compensar, as que sobram crescem. Uma ativação 10, com p = 0,3, vira 0 em 30% das '
              'vezes e 10 / 0,7 ≈ 14,29 nas outras 70%. A média continua 0,7 × 14,29 = 10. Como a escala já foi '
              'acertada no treino, na avaliação basta não fazer nada. É o <b>dropout invertido</b> do '
              'exercício.</p>'
              + py('p, a = 0.3, 10.0\nmantida = a / (1 - p)\nprint(round(mantida, 2), round(p * 0 + (1 - p) * mantida, 2))  # 14.29 10.0')
              + '<p><b>Treino e avaliação são modos diferentes.</b> No PyTorch, <code>model.train()</code> liga o '
              'dropout e <code>model.eval()</code> o desliga. Se você esquecer o segundo, a mesma entrada dará '
              'respostas diferentes a cada chamada.</p>'
              + '<p><b>O que esperar.</b> O livro treina uma rede com 1.000 imagens e cerca de 36% dos rótulos '
              'errados. Sem dropout, ela decora todos os rótulos errados. Com p = 0,5, decora de 70% a 85% deles. O '
              'dropout <b>atrasa</b> a memorização, mas não a impede, e por isso funciona melhor junto com weight '
              'decay e early stopping.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=_JB0AO7QxSA&t=3315s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 7</a>, no canal Stanford University School of Engineering, <b>de 55:15 a '
              '1:03:46</b>: dropout no treino e na avaliação.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_linear-regression/weight-decay.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Weight Decay”</a>, <a '
              'href="https://d2l.ai/chapter_multilayer-perceptrons/dropout.html" target="_blank" '
              'rel="noopener">“Dropout”</a>, <a href="https://jmlr.org/papers/v15/srivastava14a.html" '
              'target="_blank" rel="noopener">Srivastava et al. (2014), <i>Dropout</i> (resumo)</a> e <a '
              'href="https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html" target="_blank" '
              'rel="noopener">PyTorch, “Dropout”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e o artigo do dropout'),
        nota("As duas técnicas", [
            ("<code>nn.Dropout(p=0.3)</code>", "dropout", "No treino, zera cada ativação com probabilidade p e multiplica o resto por 1/(1−p)."),
            ("<code>AdamW(..., weight_decay=0.01)</code>", "weight decay", "Encolhe os pesos a cada passo: a penalidade L2."),
            ("<code>model.train()</code> / <code>model.eval()</code>", "modos", "Ligam e desligam dropout (e mudam o BatchNorm)."),
        ]),
        cod("Dropout invertido", "Implemente o dropout como no PyTorch: no treino, zere com probabilidade p e divida o resto por (1 − p); na avaliação, devolva a entrada intacta. A média das ativações deve se manter.",
            '''
import numpy as np

def dropout(a, p, treino, rng):
    return a

rng = np.random.default_rng(0)
a = np.ones(100000)
d = dropout(a, 0.3, True, rng)
print((d == 0).mean(), d.mean())
''',
            [("Zera cerca de 30%", "import numpy as np\nd = dropout(np.ones(100000), 0.3, True, np.random.default_rng(0))\nassert abs((d == 0).mean() - 0.3) < 0.01"),
             ("Média preservada", "import numpy as np\nd = dropout(np.ones(100000), 0.3, True, np.random.default_rng(0))\nassert abs(d.mean() - 1) < 0.02"),
             ("Na avaliação não muda nada", "import numpy as np\na = np.arange(5.0)\nassert np.array_equal(dropout(a, 0.5, False, np.random.default_rng(0)), a)")],
            '''
import numpy as np

def dropout(a, p, treino, rng):
    if not treino:
        return a
    mascara = rng.random(a.shape) >= p
    return a * mascara / (1 - p)

rng = np.random.default_rng(0)
a = np.ones(100000)
d = dropout(a, 0.3, True, rng)
print((d == 0).mean(), d.mean())
''', ["<code>mascara = rng.random(a.shape) &gt;= p</code>", "<code>a * mascara / (1 - p)</code>"]),
        erros([("Avaliar sem <code>model.eval()</code>.", "As previsões ficam aleatórias e piores."), ("Dropout alto em redes pequenas.", "Vira underfitting. Comece com 0,1 a 0,3."), ("Achar que regularização substitui dados.", "Mais dados continua sendo o melhor regularizador.")]),
        ponte("Regularização em LLMs", "<p>LLMs grandes usam pouco ou nenhum dropout no pré-treino (os dados são tantos que não dá para decorar), mas usam weight decay. Já no ajuste fino com poucos dados, dropout e cuidado com épocas voltam a ser importantes.</p>"),
        quiz([
            ("O que o dropout faz no treino?", ["Remove camadas.", "Zera ativações ao acaso.", "Diminui a taxa de aprendizado."], 1, "Neurônios desligados aleatoriamente."),
            ("Weight decay é parente de:", ["Lasso.", "Ridge (L2).", "K-Means."], 1, "Encolhe pesos."),
            ("Por que chamar <code>model.eval()</code> antes de avaliar?", ["Para salvar o modelo.", "Para desligar o dropout e fixar o BatchNorm.", "Para usar a GPU."], 1, "Comportamento de inferência."),
        ]),
    ],
    ["Dropout desliga neurônios ao acaso no treino.", "Weight decay encolhe pesos (L2).", "Use <code>train()</code> e <code>eval()</code> nos momentos certos."],
    "CNNs para imagens.",
    livro=("D2L:chapter_multilayer-perceptrons/dropout", "Seção 4.6, “Dropout”", "Como o livro justifica o reescalonamento por 1/(1−p)?"))

AULAS["CNNs para imagens"] = aula(
    35,
    "Uma imagem de 224 × 224 pixels coloridos tem 150 mil números. Conectar todos a todos seria inviável. A convolução usa uma ideia mais esperta: um pequeno filtro desliza pela imagem procurando o mesmo padrão (uma borda, uma textura) em qualquer lugar.",
    ["entender convolução, filtros e mapas de ativação;", "calcular o tamanho da saída;", "conhecer pooling e a arquitetura típica de uma CNN."],
    ["Neurônio, camadas e pesos; matrizes."],
    [
        chute("Por que um filtro de convolução tem tão poucos pesos (por exemplo, 3 × 3 = 9)?", ["Porque a imagem é pequena.", "Porque o mesmo filtro é reaproveitado em todas as posições da imagem.", "Porque perde informação."], 1,
              ["Funciona com imagens de qualquer tamanho.", "Isso! Compartilhar pesos permite achar um padrão em qualquer lugar com poucos parâmetros.", "É uma vantagem, não uma perda."],
              "Um gato no canto ou no centro continua sendo um gato."),
        texto('Duas suposições que economizam milhões de pesos',
              '<p>Uma camada comum ligaria cada neurônio a todos os pixels. Numa imagem de 224 × 224 × 3, são '
              '150.528 pesos por neurônio, e com mil neurônios, mais de 150 milhões. A camada convolucional reduz '
              'isso com duas suposições sobre imagens.</p>'
              + '<p><b>1. O que importa está perto.</b> Para achar uma borda, basta olhar os pixels vizinhos. Cada '
              'neurônio vê só uma janela pequena, como 3 × 3.</p><p><b>2. O que serve aqui serve ali.</b> Se um '
              'detector de bordas é útil no canto da imagem, também é útil no centro. Por isso, a mesma janela de '
              'pesos é usada em todas as posições. Se o objeto se desloca, o mapa de ativação se desloca junto.</p>'
              + '<p>As notas do curso CS231n, de Stanford, mostram o efeito na primeira camada de uma rede famosa, a '
              'AlexNet. Sem compartilhar pesos, seriam cerca de 105,7 milhões de parâmetros. Compartilhando, são '
              '<b>34.944</b>.</p>'
              + '<p><b>Um filtro em uma dimensão.</b> De cada pixel, o filtro [1, −1] subtrai o vizinho da direita. '
              'Onde a cor é constante, dá 0. Onde ela muda, dá 1 ou −1, conforme o sentido da mudança:</p>'
              + py('import numpy as np\nlinha = np.array([1, 1, 0, 0, 0, 0, 1, 1])  # claro, escuro, claro\nprint(linha[:-1] * 1 + linha[1:] * -1)       # [ 0  1  0  0  0 -1  0]')
              + '<p>O exercício faz o mesmo em duas dimensões. Note que saíram 7 valores de 8 pixels: a janela não '
              'passa da borda, e é daí que vem a fórmula do tamanho da saída. O <b>padding</b> acrescenta uma '
              'moldura de zeros para compensar.</p>'
              + '<p><b>Ninguém precisa desenhar os filtros.</b> O livro mostra à rede só a imagem e o mapa de bordas '
              'desejado. Em dez passos de gradiente, ela chega a quase [1, −1] sozinha. Numa CNN de verdade, todos '
              'os filtros são aprendidos assim, a partir da perda final.</p>'
              + '<p><b>Empilhar aumenta a visão.</b> Um neurônio da segunda camada 3 × 3 depende de uma área 5 × 5 da '
              'imagem; o da terceira, de 7 × 7. Três camadas 3 × 3 enxergam o mesmo que uma 7 × 7, com cerca de '
              'metade dos pesos (27 contra 49, na mesma proporção) e mais ativações no caminho. É assim que bordas '
              'viram formas, e formas viram objetos.</p>'
              + '<p><b>Pooling</b> resume cada bloco num valor. Um deslocamento de um pixel some quando o padrão '
              'continua no mesmo bloco, mas não quando ele passa para o vizinho. A tolerância existe e é '
              'parcial.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=bNb2fEVKeEo&t=78s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 5</a>, no canal Stanford University School of Engineering, <b>de 1:18 a '
              '1:00:19</b>: convolução e pooling (trecho longo, de cerca de uma hora).</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_convolutional-neural-networks/why-conv.html" '
              'target="_blank" rel="noopener"><i>Dive into Deep Learning</i>, “From Fully Connected Layers to '
              'Convolutions”</a>, <a href="https://d2l.ai/chapter_convolutional-neural-networks/conv-layer.html" '
              'target="_blank" rel="noopener">“Convolutions for Images”</a>, <a '
              'href="https://d2l.ai/chapter_convolutional-neural-networks/pooling.html" target="_blank" '
              'rel="noopener">“Pooling”</a> e <a href="https://cs231n.github.io/convolutional-networks/" '
              'target="_blank" rel="noopener">Stanford CS231n, “Convolutional Neural Networks”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e Stanford CS231n'),
        nota("As peças", [
            ("Filtro (kernel) k × k", "padrão procurado", "Desliza pela imagem; em cada posição faz uma soma ponderada."),
            ("Mapa de ativação", "onde o padrão apareceu", "Um mapa por filtro."),
            (r"$\text{saída} = \frac{n + 2p - k}{s} + 1$", "tamanho", "n: entrada, p: preenchimento (padding), k: filtro, s: passo (stride)."),
            ("Max pooling 2 × 2", "resumir", "Fica com o maior valor de cada bloco; reduz o tamanho pela metade."),
            ("<code>nn.Conv2d(3, 16, kernel_size=3, padding=1)</code>", "no PyTorch", "3 canais de entrada, 16 filtros."),
        ]),
        cod("Convolução do zero", "Implemente a convolução 2D (sem padding, passo 1) e aplique o filtro de bordas verticais na imagem: a borda entre o escuro e o claro deve se destacar.",
            '''
import numpy as np

def conv2d(img, filtro):
    k = filtro.shape[0]
    h, w = img.shape[0] - k + 1, img.shape[1] - k + 1
    saida = np.zeros((h, w))
    # para cada posição (i, j), some img[i:i+k, j:j+k] * filtro
    return saida

img = np.array([[0, 0, 0, 9, 9, 9]] * 5, dtype=float)
borda_vertical = np.array([[-1, 0, 1]] * 3, dtype=float)
print(conv2d(img, borda_vertical))
''',
            [("Formato (3, 4)", "assert conv2d(img, borda_vertical).shape == (3, 4)"),
             ("Destaca a borda", "import numpy as np\nr = conv2d(img, borda_vertical)\nassert np.allclose(r[0], [0, 27, 27, 0]), f'linha = {r[0]}'")],
            '''
import numpy as np

def conv2d(img, filtro):
    k = filtro.shape[0]
    h, w = img.shape[0] - k + 1, img.shape[1] - k + 1
    saida = np.zeros((h, w))
    for i in range(h):
        for j in range(w):
            saida[i, j] = (img[i:i + k, j:j + k] * filtro).sum()
    return saida

img = np.array([[0, 0, 0, 9, 9, 9]] * 5, dtype=float)
borda_vertical = np.array([[-1, 0, 1]] * 3, dtype=float)
print(conv2d(img, borda_vertical))
''', ["Dois laços em i e j; multiplique o pedaço da imagem pelo filtro e some."]),
        lab("Uma CNN para o CIFAR-10", '''
import torch
from torch import nn

cnn = nn.Sequential(
    nn.Conv2d(3, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 32x32 -> 16x16
    nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 16x16 -> 8x8
    nn.Flatten(), nn.Linear(64 * 8 * 8, 10),
)
print(cnn(torch.randn(8, 3, 32, 32)).shape)
''', corpo="<p>Rode no Colab e acompanhe o tutorial oficial do PyTorch para treinar:</p>", exps=["Quantos parâmetros tem a primeira convolução? (3 × 3 × 3 × 32 + 32)"]),
        erros([("Errar o tamanho da camada linear depois do <code>Flatten</code>.", "Calcule o tamanho da saída das convoluções ou imprima o <code>shape</code>."), ("Imagens sem normalização.", "Pixels de 0 a 255 atrapalham o treino. Normalize para média 0 e desvio 1."), ("Treinar CNN do zero com poucas imagens.", "Use transfer learning (próxima aula).")]),
        ponte("Visão nos modelos multimodais", "<p>Modelos multimodais que “veem” imagens usam Vision Transformers, que cortam a imagem em pedaços (patches) e os tratam como tokens. Mas a ideia de padrões locais que se combinam em conceitos maiores vem das CNNs, e elas continuam dominando em celulares e câmeras.</p>"),
        quiz([
            ("Entrada 32 × 32, filtro 3 × 3, sem padding, passo 1. Saída:", ["32 × 32", "30 × 30", "29 × 29"], 1, "(32 − 3)/1 + 1 = 30."),
            ("Para que serve o max pooling?", ["Aumentar a imagem.", "Reduzir o tamanho mantendo as ativações mais fortes.", "Normalizar."], 1, "Resume regiões."),
            ("Por que CNNs usam poucos parâmetros?", ["Os filtros são compartilhados em todas as posições.", "Usam imagens pequenas.", "Não têm pesos."], 0, "Compartilhamento."),
        ]),
    ],
    ["Convolução: filtros pequenos deslizando pela imagem.", "Camadas iniciais acham bordas; as finais, objetos.", "Pooling reduz; a saída é calculada por (n + 2p − k)/s + 1."],
    "Transfer learning.",
    livro=("D2L:chapter_convolutional-neural-networks/conv-layer", "Seção 6.2, “Convolutions for Images”", "Como o livro aprende um filtro de borda a partir dos dados?"))

AULAS["Transfer learning"] = aula(
    25,
    "Treinar uma rede de visão do zero pede milhões de imagens e dias de GPU. Ou você pode pegar uma rede que já aprendeu a ver (bordas, texturas, formas) e ensinar só a parte final a reconhecer as suas classes, com algumas centenas de fotos.",
    ["reaproveitar modelos pré-treinados;", "congelar camadas e trocar a cabeça;", "saber quando fazer ajuste fino completo."],
    ["CNNs para imagens."],
    [
        chute("Você tem 300 fotos de 3 tipos de folhas doentes. Qual o melhor caminho?", ["Treinar uma CNN grande do zero.", "Pegar uma rede pré-treinada no ImageNet e treinar só a última camada.", "Desistir: são poucas fotos."], 1,
              ["300 fotos não ensinam a ver do zero.", "Isso! A rede já sabe extrair características; você só ensina a decisão final.", "Com transfer learning, 300 é bastante."],
              "Poucos dados → congele quase tudo. Mais dados → descongele mais."),
        texto('Do geral ao específico',
              '<p><b>Por que funciona.</b> Yosinski e colegas observaram que redes treinadas com fotos aprendem, na '
              'primeira camada, quase sempre a mesma coisa: detectores de bordas e manchas de cor. Isso serve para '
              'qualquer imagem. Quanto mais perto da saída, mais as camadas se especializam na tarefa original. No '
              'ImageNet, que tem muitas raças de cachorro, parte da rede só serve para distingui-las.</p>'
              + '<p><b>A receita do livro</b> tem quatro passos:</p><ol><li>partir de um modelo treinado num conjunto '
              'grande, como o ImageNet;</li><li>copiar tudo, menos a camada de saída, que é ligada às classes '
              'antigas;</li><li>criar uma saída nova, com pesos aleatórios e uma posição para cada classe '
              'sua;</li><li>treinar com os seus dados: a saída, do zero; o resto, congelado ou com ajustes '
              'pequenos.</li></ol>'
              + '<p><b>Quanto descongelar?</b> As notas do CS231n cruzam a quantidade de dados com a semelhança entre '
              'as tarefas:</p><ul><li><b>poucos dados, tarefa parecida:</b> congele tudo e treine só a '
              'saída;</li><li><b>muitos dados, tarefa parecida:</b> ajuste a rede inteira, com pouco risco de '
              'decorar;</li><li><b>poucos dados, tarefa diferente:</b> é o caso mais difícil. Treine um '
              'classificador sobre camadas intermediárias, que são menos especializadas;</li><li><b>muitos dados, '
              'tarefa diferente:</b> daria para treinar do zero, mas começar dos pesos prontos ainda costuma '
              'ajudar.</li></ul>'
              + '<p><b>Por que a taxa precisa ser pequena.</b> A saída nova começa aleatória e erra muito. Esses '
              'erros geram gradientes grandes, que chegam às camadas antigas e podem estragar pesos que já eram '
              'bons. No exemplo do livro, a saída usa uma taxa <b>dez vezes maior</b> que a do resto. No PyTorch, o '
              'otimizador aceita grupos com taxas diferentes:</p>'
              + py('import torch\nfrom torch import nn\n\ncorpo, cabeca = nn.Linear(8, 4), nn.Linear(4, 3)  # miniatura de uma rede\notimizador = torch.optim.AdamW([\n    {"params": corpo.parameters(), "lr": 1e-4},   # já sabe algo: passos curtos\n    {"params": cabeca.parameters(), "lr": 1e-3},  # começa do zero\n])\nprint([g["lr"] for g in otimizador.param_groups])  # [0.0001, 0.001]')
              + '<p><b>Congelar</b> é marcar <code>requires_grad = False</code>: o PyTorch nem calcula o gradiente '
              'daqueles pesos, e o treino fica mais rápido. Uma camada criada depois disso já nasce treinável. Por '
              'isso, no laboratório, a ordem é congelar tudo primeiro e trocar a saída em seguida.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=_JB0AO7QxSA&t=4175s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 7</a>, no canal Stanford University School of Engineering, <b>de 1:09:35 até o '
              'fim</b>: transfer learning, em cerca de seis minutos.</p>'
              + '<p><i>Fontes: <a href="https://cs231n.github.io/transfer-learning/" target="_blank" '
              'rel="noopener">Stanford CS231n, “Transfer Learning”</a>, <a '
              'href="https://d2l.ai/chapter_computer-vision/fine-tuning.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Fine-Tuning”</a>, <a '
              'href="https://arxiv.org/abs/1411.1792" target="_blank" rel="noopener">Yosinski et al. (2014), <i>How '
              'transferable are features in deep neural networks?</i> (resumo)</a> e <a '
              'href="https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html" target="_blank" '
              'rel="noopener">tutorial do PyTorch sobre transfer learning</a>.</i></p>',
              rot='Teoria · Stanford CS231n e Dive into Deep Learning'),
        nota("As estratégias", [
            ("Extrator de características", "congelar tudo", "Treina só a nova cabeça. Rápido; ótimo com poucos dados."),
            ("Ajuste fino (fine-tuning)", "descongelar algumas camadas", "Taxa de aprendizado pequena para não destruir o que já foi aprendido."),
            ("<code>p.requires_grad = False</code>", "congelar no PyTorch", "O otimizador não muda esses pesos."),
            ("Mesma normalização do pré-treino", "detalhe crucial", "Use as médias e desvios que o modelo original usou."),
        ]),
        lab("Trocando a cabeça de uma ResNet", '''
import torch
from torch import nn
from torchvision import models

modelo = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
for p in modelo.parameters():
    p.requires_grad = False                      # congela tudo
modelo.fc = nn.Linear(modelo.fc.in_features, 3)  # nova cabeça: 3 classes (treinável)

treinaveis = sum(p.numel() for p in modelo.parameters() if p.requires_grad)
print("parâmetros treináveis:", treinaveis)
otimizador = torch.optim.AdamW(modelo.fc.parameters(), lr=1e-3)
''', corpo="<p>Rode no Colab:</p>", exps=["Quantos parâmetros são treináveis de um total de ~11 milhões?", "Descongele o <code>layer4</code> e use lr=1e-4 nele."]),
        cod("Quantos parâmetros treinar?", "Uma rede pré-treinada tem as camadas abaixo (número de parâmetros). Calcule quantos parâmetros são treináveis ao congelar tudo e treinar só a nova cabeça de 512 → 3 (com viés).",
            '''
camadas = {"conv": 1_700_000, "layer1": 150_000, "layer2": 525_000, "layer3": 2_100_000, "layer4": 8_400_000}

cabeca = 0
total_treinavel = 0
fracao = 0.0
print(cabeca, total_treinavel, round(fracao, 5))
''',
            [("Cabeça", "assert cabeca == 1539"), ("Total treinável = cabeça", "assert total_treinavel == cabeca"), ("Fração", "assert abs(fracao - 1539 / (sum(camadas.values()) + 1539)) < 1e-12")],
            '''
camadas = {"conv": 1_700_000, "layer1": 150_000, "layer2": 525_000, "layer3": 2_100_000, "layer4": 8_400_000}

cabeca = 512 * 3 + 3
total_treinavel = cabeca
fracao = cabeca / (sum(camadas.values()) + cabeca)
print(cabeca, total_treinavel, round(fracao, 5))
''', ["Cabeça: 512 × 3 + 3."]),
        erros([("Taxa de aprendizado alta no ajuste fino.", "Destrói o que a rede sabia. Use 10 a 100 vezes menor."), ("Normalização diferente da usada no pré-treino.", "As entradas ficam “estranhas” para a rede."), ("Domínio muito diferente (raio-X × fotos comuns).", "Funciona, mas descongele mais camadas.")]),
        ponte("Transfer learning é a base dos LLMs", "<p>Todo o ecossistema de LLMs é transfer learning: um modelo pré-treinado gigantesco, ajustado (fine-tuning) ou adaptado com LoRA para tarefas específicas. A pergunta desta aula continua igual: quanto ajustar sem destruir o que já foi aprendido?</p>"),
        quiz([
            ("Por que transfer learning funciona com poucos dados?", ["Porque a rede já aprendeu características gerais.", "Porque usa menos camadas.", "Porque não treina nada."], 0, "Reaproveita conhecimento."),
            ("Congelar camadas significa:", ["Apagá-las.", "Não atualizar seus pesos no treino.", "Torná-las mais rápidas."], 1, "<code>requires_grad = False</code>."),
            ("No ajuste fino, a taxa de aprendizado deve ser:", ["Maior que no treino do zero.", "Menor.", "Igual."], 1, "Ajustes delicados."),
        ]),
    ],
    ["Reaproveite redes pré-treinadas e troque a cabeça.", "Poucos dados: congele; mais dados: descongele com taxa pequena.", "Use a normalização original."],
    "RNNs e LSTMs para sequências.",
    livro=("D2L:chapter_computer-vision/fine-tuning", "Seção 20.2, “Fine-Tuning”", "Que taxas de aprendizado o livro usa para a cabeça e para o resto?"))

AULAS["RNNs e LSTMs para sequências"] = aula(
    30,
    "Para entender uma frase, a ordem das palavras importa: “cachorro morde homem” não é notícia; “homem morde cachorro” é. Redes recorrentes leem uma palavra por vez e carregam uma memória do que veio antes. Foram o estado da arte em texto até a chegada dos Transformers.",
    ["entender o estado oculto de uma RNN;", "saber por que RNNs simples esquecem;", "entender as portas de uma LSTM."],
    ["Neurônio, ativações e backpropagation."],
    [
        chute("Qual o principal problema de uma RNN simples com textos longos?", ["Fica rápida demais.", "Esquece o começo: os gradientes somem ao voltar muitos passos.", "Não aceita palavras novas."], 1,
              ["Ao contrário: é lenta, por ler um passo por vez.", "Isso! Multiplicar derivadas a cada passo faz o sinal do início sumir. A LSTM foi criada para isso.", "Isso depende do vocabulário, não da RNN."],
              "Memória curta e treino sequencial (lento) abriram caminho para a atenção."),
        texto('Memória que se multiplica e memória que se soma',
              '<p><b>Uma memória de tamanho fixo.</b> A cada passo, a RNN combina a entrada atual com o estado '
              'anterior e produz o novo estado, sempre com os mesmos pesos. Com 128 números de 4 bytes, esse estado '
              'ocupa 512 bytes, tenha ela lido dez palavras ou um milhão. Tudo o que ela lembra precisa caber '
              'ali.</p>'
              + '<p><b>Quando a distância importa.</b> Christopher Olah compara dois casos. Em “as nuvens estão no '
              'céu”, as palavras vizinhas bastam para prever a última. Em “cresci na França (…) falo francês '
              'fluente”, a pista está muito atrás. Em teoria, a RNN simples daria conta. Na prática, ela não '
              'aprende essas ligações.</p>'
              + '<p><b>O motivo é uma multiplicação repetida.</b> Para voltar k passos, o gradiente é multiplicado k '
              'vezes por fatores parecidos. Se cada um vale 0,9, sobram cerca de 4% depois de 30 passos e 0,003% '
              'depois de 100. Se os fatores passam de 1, acontece o contrário: o gradiente <b>explode</b>. Para a '
              'explosão há um remédio simples, que é limitar o tamanho do gradiente (o recorte). Para o '
              'desaparecimento, é preciso mudar a rede.</p>'
              + '<p><b>A mudança da LSTM.</b> Ela carrega uma segunda memória, a célula, que Olah compara a uma '
              'esteira. A célula não passa inteira por uma matriz a cada passo. Ela é atualizada por uma '
              '<b>soma</b>:</p><p><b>célula nova = esquecimento × célula antiga + entrada × candidato</b></p>'
              + '<p>Cada <b>porta</b> é uma sigmoide, com valores entre 0 (fecha) e 1 (abre). A de esquecimento diz '
              'quanto manter; a de entrada, quanto anotar; e a de saída, quanto mostrar agora. Com os números do '
              'livro:</p>'
              + py('import numpy as np\ncelula, candidato = 0.8, -0.5\nesquecimento, entrada, saida = 0.95, 0.1, 0.2\ncelula = esquecimento * celula + entrada * candidato\nprint(round(celula, 2))                   # 0.71: quase tudo foi mantido\nprint(round(saida * np.tanh(celula), 2))  # 0.12: pouco é mostrado agora')
              + '<p>A porta de esquecimento controla a duração da memória. Mantendo 0,9 por passo, uma lembrança cai '
              'à metade em cerca de 7 passos; com 0,99, em 69; com 0,999, em quase 700. A rede aprende esse valor e '
              'o muda conforme o texto.</p>'
              + '<p><b>GRU.</b> Junta a célula e o estado num só vetor e usa duas portas. É mais simples e, em muitas '
              'tarefas, tem resultado parecido.</p>'
              + '<p><b>No exercício,</b> você vai medir o esquecimento da RNN simples: muda só o primeiro de 20 '
              'elementos e compara os estados finais. Antes de rodar, tente prever a ordem de grandeza da '
              'diferença.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=6niqTuYFZLQ&t=3130s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 10</a>, no canal Stanford University School of Engineering, <b>de 52:10 a '
              '1:10:27</b>: o problema do gradiente e a LSTM.</p>'
              + '<p><i>Fontes: <a href="https://colah.github.io/posts/2015-08-Understanding-LSTMs/" target="_blank" '
              'rel="noopener">Christopher Olah, “Understanding LSTM Networks”</a>, <a '
              'href="https://d2l.ai/chapter_recurrent-neural-networks/rnn.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Recurrent Neural Networks”</a>, <a '
              'href="https://d2l.ai/chapter_recurrent-neural-networks/bptt.html" target="_blank" '
              'rel="noopener">“Backpropagation Through Time”</a> e <a '
              'href="https://d2l.ai/chapter_recurrent-modern/lstm.html" target="_blank" rel="noopener">“Gated '
              'Recurrent Networks”</a>.</i></p>',
              rot='Teoria · Christopher Olah e Dive into Deep Learning'),
        nota("As fórmulas", [
            (r"$h_t = \tanh(W_x x_t + W_h h_{t-1} + b)$", "RNN", "O estado novo mistura a entrada atual e o estado anterior."),
            ("Porta de esquecimento", "LSTM", "Decide o que apagar da memória."),
            ("Porta de entrada", "LSTM", "Decide o que anotar."),
            ("Porta de saída", "LSTM", "Decide o que mostrar desta memória."),
            ("GRU", "versão simplificada", "Duas portas; parecida em desempenho."),
        ], rot="Agora sim, as fórmulas"),
        cod("Uma RNN lendo uma sequência", "Implemente o passo da RNN e processe a sequência inteira, guardando o estado final. Depois veja quanto o primeiro elemento ainda influencia esse estado.",
            '''
import numpy as np

def passo(x, h, Wx, Wh, b):
    return h

rng = np.random.default_rng(0)
Wx, Wh, b = rng.normal(0, 0.3, (1, 4)), rng.normal(0, 0.3, (4, 4)), np.zeros(4)

def ler(seq):
    h = np.zeros(4)
    for x in seq:
        h = passo(np.array([x]), h, Wx, Wh, b)
    return h

base = [0.0] * 20
mudado = [1.0] + [0.0] * 19
print(np.abs(ler(base) - ler(mudado)).max())
''',
            [("Passo correto", "import numpy as np\nh = passo(np.array([1.0]), np.zeros(4), Wx, Wh, b)\nassert np.allclose(h, np.tanh(np.array([1.0]) @ Wx + np.zeros(4) @ Wh + b))"),
             ("Influência do primeiro elemento quase some", "import numpy as np\nassert np.abs(ler([0.0] * 20) - ler([1.0] + [0.0] * 19)).max() < 1e-3")],
            '''
import numpy as np

def passo(x, h, Wx, Wh, b):
    return np.tanh(x @ Wx + h @ Wh + b)

rng = np.random.default_rng(0)
Wx, Wh, b = rng.normal(0, 0.3, (1, 4)), rng.normal(0, 0.3, (4, 4)), np.zeros(4)

def ler(seq):
    h = np.zeros(4)
    for x in seq:
        h = passo(np.array([x]), h, Wx, Wh, b)
    return h

base = [0.0] * 20
mudado = [1.0] + [0.0] * 19
print(np.abs(ler(base) - ler(mudado)).max())
''', ["<code>np.tanh(x @ Wx + h @ Wh + b)</code>"], exp="<p>Mudar o primeiro elemento quase não altera o estado final: é a memória curta da RNN simples.</p>"),
        erros([("Usar RNN simples para textos longos.", "Use LSTM/GRU ou, hoje, um Transformer."), ("Esquecer de recortar gradientes.", "RNNs também sofrem com gradientes que explodem: <code>clip_grad_norm_</code>."), ("Esperar paralelismo.", "RNNs leem um passo por vez; por isso treinam devagar em GPU.")]),
        ponte("Por que os Transformers venceram", "<p>Atenção lê todas as palavras ao mesmo tempo (paralelismo na GPU) e liga qualquer palavra a qualquer outra diretamente (sem memória que se apaga). Curiosamente, arquiteturas recentes como Mamba e RWKV trazem de volta ideias recorrentes para lidar com contextos enormes de forma mais barata.</p>"),
        quiz([
            ("O que o estado oculto guarda?", ["Os pesos.", "Um resumo do que foi lido até agora.", "A próxima palavra."], 1, "A memória da RNN."),
            ("O que a porta de esquecimento faz?", ["Apaga a rede.", "Decide o que descartar da memória.", "Acelera o treino."], 1, "Controle da memória."),
            ("Uma vantagem do Transformer sobre a RNN:", ["Ler um token por vez.", "Processar a sequência em paralelo.", "Ter menos parâmetros sempre."], 1, "Atenção é paralela."),
        ]),
    ],
    ["RNNs leem passo a passo, carregando um estado.", "RNNs simples esquecem; LSTM/GRU usam portas.", "Transformers venceram pelo paralelismo e pelas ligações diretas."],
    "Tensores e autograd no PyTorch.",
    livro=("D2L:chapter_recurrent-modern/lstm", "Seção 12.1, “Gated Recurrent Networks”, parte “Long Short-Term Memory”", "Como o livro desenha as portas da LSTM?"))
