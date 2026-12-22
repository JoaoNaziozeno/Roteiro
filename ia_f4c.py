# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 4 (parte C): treino na prática e ferramentas."""
from lesson_factory import *

AULAS = {}

AULAS["Batch normalization"] = aula(
    25,
    "Conforme a rede treina, a escala dos valores que passam entre as camadas muda o tempo todo, e cada camada precisa correr atrás. A normalização em lote padroniza essas ativações a cada passo: o treino fica mais rápido, mais estável e tolera taxas de aprendizado maiores.",
    ["padronizar ativações por lote;", "entender os parâmetros γ e β;", "diferenciar BatchNorm e LayerNorm."],
    ["Normalização e padronização; loop de treino."],
    [
        chute("Na avaliação, o BatchNorm usa a média de qual conjunto?", ["Do lote atual.", "Uma média acumulada durante o treino.", "Do conjunto de teste inteiro."], 1,
              ["Com um exemplo só, a média do lote não faz sentido.", "Isso! No treino ele guarda médias móveis, usadas no <code>eval()</code>.", "Isso vazaria informação do teste."],
              "Mais um motivo para nunca esquecer o <code>model.eval()</code>."),
        texto('O que se padroniza, onde e quando',
              '<p><b>O que some.</b> O livro dá um exemplo: num lote com os valores 2, 4, 6 e 8, a média é 5, e a '
              'versão padronizada é −1,34, −0,45, 0,45 e 1,34. Os lotes 20, 40, 60, 80 e 102, 104, 106, 108 dão '
              '<b>os mesmos quatro números</b>. A escala e o deslocamento desaparecem, e fica só a posição de cada '
              'valor em relação aos outros.</p>'
              + '<p><b>Por que ajuda.</b> Se um valor quase não varia dentro do lote, dividir pelo desvio pequeno o '
              'amplia, e o gradiente cresce junto. Sinais que estavam sumindo voltam a ter tamanho útil.</p>'
              + '<p>A explicação completa ainda é debatida. O artigo original falava em estabilizar as entradas de '
              'cada camada. Um estudo de 2018 concluiu que isso tem pouco a ver com o ganho. Para os autores, o '
              'efeito principal é deixar a superfície da perda mais suave, com gradientes mais previsíveis.</p>'
              + '<p><b>Para que γ e β.</b> Média 0 e desvio 1 nem sempre são o melhor para a camada seguinte. Eles '
              'começam em 1 e 0, sem mudar nada, e o treino os ajusta. A rede pode até desfazer a normalização, se '
              'isso for bom.</p>'
              + '<p><b>Onde colocar.</b> Na versão original, entre a conta da camada e a ativação: linear ou '
              'convolução, depois BatchNorm, depois ReLU. Numa convolução, a estatística é <b>por canal</b>. Com '
              '128 imagens e mapas de 28 × 28, cada média usa 100.352 valores e fica bem estável. Numa camada densa '
              'seriam só 128.</p>'
              + '<p><b>Treino e avaliação.</b> Na previsão, o resultado de uma foto não pode depender das outras do '
              'lote. Por isso a camada guarda uma média móvel durante o treino. Aqui, a média verdadeira é 10, e a '
              'atualização usa 10% do lote novo, o padrão do PyTorch:</p>'
              + py('media = 0.0\nfor lote in range(1, 51):\n    media = 0.9 * media + 0.1 * 10\n    if lote in (1, 10, 50):\n        print(lote, round(media, 2))\n# 1 1.0 | 10 6.51 | 50 9.95')
              + '<p>Depois de poucos lotes, a média guardada ainda está errada. É um motivo para a validação sair '
              'ruim no começo, mesmo com a perda de treino caindo.</p>'
              + '<p><b>E a LayerNorm?</b> É a mesma conta em outra direção: em vez de uma característica ao longo dos '
              'exemplos, um exemplo ao longo das características. Ela não depende do lote e funciona igual no '
              'treino e na avaliação. No exercício, que é de BatchNorm, a direção é <code>axis=0</code>.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=wEoyxE0GP2M&t=2856s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 6</a>, no canal Stanford University School of Engineering, <b>de 47:36 a '
              '56:11</b>: batch normalization em detalhe e o comportamento no teste.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_convolutional-modern/batch-norm.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Normalization Layers”</a>, <a '
              'href="https://arxiv.org/abs/1805.11604" target="_blank" rel="noopener">Santurkar et al. (2018), '
              '<i>How Does Batch Normalization Help Optimization?</i> (resumo)</a> e <a '
              'href="https://pytorch.org/docs/stable/generated/torch.nn.BatchNorm2d.html" target="_blank" '
              'rel="noopener">Documentação do PyTorch, “BatchNorm2d”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning'),
        nota("As fórmulas", [
            (r"$\hat x = \frac{x - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}$", "padronizar", "Média e variância do lote, por canal."),
            (r"$y = \gamma \hat x + \beta$", "reescalar", "γ e β são aprendidos."),
            ("LayerNorm", "por exemplo", "Normaliza ao longo das características de cada exemplo. Padrão nos Transformers."),
        ], rot="Agora sim, as fórmulas"),
        cod("BatchNorm de treino", "Implemente o forward do BatchNorm para um lote (linhas = exemplos, colunas = características), com γ e β.",
            '''
import numpy as np

def batchnorm(X, gamma, beta, eps=1e-5):
    return X

X = np.array([[1.0, 100.0], [3.0, 200.0], [5.0, 300.0]])
Y = batchnorm(X, np.ones(2), np.zeros(2))
print(Y.mean(axis=0).round(6), Y.std(axis=0).round(3))
''',
            [("Média 0 por coluna", "import numpy as np\nY = batchnorm(X, np.ones(2), np.zeros(2))\nassert np.allclose(Y.mean(axis=0), 0)"), ("Desvio 1", "import numpy as np\nY = batchnorm(X, np.ones(2), np.zeros(2))\nassert np.allclose(Y.std(axis=0), 1, atol=1e-3)"),
             ("γ e β aplicados", "import numpy as np\nY = batchnorm(X, np.array([2.0, 2.0]), np.array([5.0, 5.0]))\nassert np.allclose(Y.mean(axis=0), 5) and np.allclose(Y.std(axis=0), 2, atol=1e-3)")],
            '''
import numpy as np

def batchnorm(X, gamma, beta, eps=1e-5):
    mu = X.mean(axis=0)
    var = X.var(axis=0)
    return gamma * (X - mu) / np.sqrt(var + eps) + beta

X = np.array([[1.0, 100.0], [3.0, 200.0], [5.0, 300.0]])
Y = batchnorm(X, np.ones(2), np.zeros(2))
print(Y.mean(axis=0).round(6), Y.std(axis=0).round(3))
''', ["Média e variância por coluna (<code>axis=0</code>).", "<code>gamma * (X - mu) / np.sqrt(var + eps) + beta</code>"]),
        erros([("Lotes muito pequenos com BatchNorm.", "Médias ruidosas. Use GroupNorm ou LayerNorm."), ("Esquecer o <code>eval()</code>.", "Previsões dependem do lote e mudam à toa."), ("BatchNorm em sequências de tamanho variável.", "LayerNorm é a escolha natural.")]),
        ponte("Normalização nos LLMs", "<p>Todo bloco de um Transformer tem LayerNorm (ou RMSNorm, uma versão mais simples). Sem isso, treinar redes com centenas de camadas seria instável. A ideia é a mesma desta aula, aplicada por exemplo em vez de por lote.</p>"),
        quiz([
            ("O BatchNorm normaliza com estatísticas:", ["Do lote, no treino.", "Do teste.", "Fixas desde o início."], 0, "E guarda médias móveis."),
            ("Para que servem γ e β?", ["Deixar a rede reajustar escala e deslocamento.", "Acelerar a GPU.", "Regularizar."], 0, "São aprendidos."),
            ("Qual normalização os Transformers usam?", ["BatchNorm.", "LayerNorm/RMSNorm.", "Nenhuma."], 1, "Por exemplo."),
        ]),
    ],
    ["BatchNorm padroniza ativações por lote e reajusta com γ e β.", "Na avaliação, usa médias acumuladas.", "Transformers usam LayerNorm."],
    "Learning rate schedulers.",
    livro=("D2L:chapter_convolutional-modern/batch-norm", "Seção 7.3, “Normalization Layers”, parte “Batch Normalization”", "Como o livro explica o comportamento diferente no treino e na previsão?"))

AULAS["Learning rate schedulers"] = aula(
    20,
    "Começar com passos largos para chegar rápido perto do vale e depois passos curtos para descer até o fundo. Agendar a taxa de aprendizado ao longo do treino é um dos ajustes que mais rendem com menos esforço.",
    ["entender decaimento por etapas, cosseno e aquecimento;", "implementar um agendamento;", "saber qual é o padrão para Transformers."],
    ["Otimizadores."],
    [
        chute("Por que treinos de Transformers começam com a taxa de aprendizado subindo de zero (warmup)?", ["Por tradição.", "Porque no início os gradientes são instáveis e passos grandes podem desestabilizar tudo.", "Para economizar GPU."], 1,
              ["Há uma razão prática.", "Isso! O aquecimento evita estragos nos primeiros passos, quando as estatísticas do Adam ainda são ruins.", "Não economiza."],
              "Padrão moderno: aquecimento linear e depois decaimento em cosseno."),
        texto('Um orçamento de passos para gastar',
              '<p>Com lotes sorteados, o gradiente tem ruído. Se a taxa fica constante, o modelo chega perto do '
              'mínimo e passa a <b>balançar em volta dele</b>. Quanto maior a taxa, maior o balanço. Por isso ela '
              'precisa cair no fim.</p>'
              + '<p>Mas cair cedo demais também é ruim. O livro sugere olhar a <b>soma das taxas</b>, que funciona '
              'como um orçamento: é o quanto o modelo ainda consegue andar. Compare três agendamentos com 1.000 '
              'passos e o mesmo pico:</p>'
              + py('pico, T = 1e-3, 1000\nconstante = [pico for t in range(T)]\ndegraus = [pico * 0.1 ** (t // 300) for t in range(T)]\nexponencial = [pico * 0.98 ** t for t in range(T)]\nfor taxas in (constante, degraus, exponencial):\n    print(round(sum(taxas), 2))  # 1.0, 0.33 e 0.05')
              + '<p>A exponencial gasta só 5% do orçamento da constante. No fim ela já não se move, e o erro que '
              'restou fica congelado. O cosseno fica com cerca de metade. Use isso para conferir o exercício: '
              '<code>sum(taxa(t) for t in range(1000))</code> deve dar perto de 0,5.</p>'
              + '<p><b>Por que aquecer.</b> No primeiro passo, o Adam move cada peso em cerca do valor da taxa, com '
              'base num único lote. No experimento do livro, os pesos iniciais têm tamanho típico de 0,045, e a '
              'taxa é 0,03. O primeiro passo muda cada um em 67% e estraga a inicialização. Subir a taxa em 20 '
              'passos limita essa mudança a uns 10% e salva o treino. O livro indica um aquecimento de 1% a 5% do '
              'total de passos.</p>'
              + '<p><b>O limite do cosseno.</b> É preciso saber o total de passos antes de começar. Uma alternativa é '
              'aquecer, manter a taxa constante e só cair no final. Assim dá para prolongar o treino sem refazer o '
              'plano.</p>'
              + '<p><b>Cuidado ao comparar.</b> No teste do livro, o cosseno estava na frente em 75% do treino e '
              'terminou atrás da alternativa. Só compare agendamentos depois que a taxa caiu.</p>'
              + '<p><b>No PyTorch,</b> chame <code>optimizer.step()</code> e depois <code>scheduler.step()</code>. Na '
              'ordem inversa, o primeiro valor do agendamento é pulado. E a unidade importa: um agendamento pensado '
              'em lotes, chamado uma vez por época, quase não sai do lugar.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=_JB0AO7QxSA&t=2697s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 7</a>, no canal Stanford University School of Engineering, <b>de 44:57 a '
              '47:15</b>: agendamento da taxa de aprendizado.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_optimization/lr-scheduler.html" target="_blank" '
              'rel="noopener"><i>Dive into Deep Learning</i>, “Schedules”</a> e <a '
              'href="https://pytorch.org/docs/stable/optim.html" target="_blank" rel="noopener">Documentação do '
              'PyTorch, “How to adjust learning rate”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e PyTorch'),
        nota("Agendamentos comuns", [
            ("StepLR", "degraus", "Divide a taxa por 10 a cada N épocas."),
            ("Cosseno", "curva suave", "Desce de forma suave até perto de zero."),
            ("Warmup", "aquecimento", "Sobe linearmente nas primeiras centenas ou milhares de passos."),
            ("OneCycle", "sobe e desce", "Popular para treinos rápidos."),
        ]),
        cod("Aquecimento + cosseno", "Implemente a taxa no passo t: aquecimento linear até <code>pico</code> nos primeiros <code>aquec</code> passos, depois cosseno até 0 no passo <code>total</code>.",
            '''
import math

def taxa(t, pico=1e-3, aquec=100, total=1000):
    return pico

print(taxa(0), taxa(50), taxa(100), taxa(550), taxa(1000))
''',
            [("Começa em 0", "assert taxa(0) == 0"), ("Metade do aquecimento", "assert abs(taxa(50) - 5e-4) < 1e-12"), ("Pico no fim do aquecimento", "assert abs(taxa(100) - 1e-3) < 1e-12"),
             ("Metade do cosseno", "assert abs(taxa(550) - 5e-4) < 1e-9"), ("Termina em 0", "assert abs(taxa(1000)) < 1e-12")],
            '''
import math

def taxa(t, pico=1e-3, aquec=100, total=1000):
    if t < aquec:
        return pico * t / aquec
    progresso = (t - aquec) / (total - aquec)
    return pico * 0.5 * (1 + math.cos(math.pi * progresso))

print(taxa(0), taxa(50), taxa(100), taxa(550), taxa(1000))
''', ["Aquecimento: <code>pico * t / aquec</code>.", "Cosseno: <code>pico * 0.5 * (1 + cos(pi * progresso))</code>."]),
        erros([("Chamar <code>scheduler.step()</code> no lugar errado.", "Por época ou por lote, conforme o agendamento. Confira a documentação."), ("Decaimento rápido demais.", "O treino estaciona antes de chegar perto do mínimo."), ("Mudar agendamento e taxa ao mesmo tempo.", "Ajuste um de cada vez.")]),
        ponte("O agendamento dos LLMs", "<p>Praticamente todos os LLMs abertos publicam a mesma receita: alguns milhares de passos de aquecimento e decaimento em cosseno (ou constante com decaimento final). É um detalhe pequeno que decide se treinos de milhões de dólares convergem.</p>"),
        quiz([
            ("Para que serve o warmup?", ["Evitar instabilidade nos primeiros passos.", "Aquecer a GPU.", "Aumentar o lote."], 0, "Começo cuidadoso."),
            ("O decaimento em cosseno:", ["Aumenta a taxa sempre.", "Diminui a taxa de forma suave.", "Mantém constante."], 1, "Curva suave."),
            ("Por que diminuir a taxa no fim?", ["Para dar passos finos perto do mínimo.", "Para treinar mais rápido.", "Não se deve."], 0, "Estacionar devagar."),
        ]),
    ],
    ["Agendar a taxa: passos largos no início, finos no fim.", "Aquecimento + cosseno é o padrão moderno.", "Ajuste uma coisa por vez."],
    "Data augmentation.",
    livro=("D2L:chapter_optimization/lr-scheduler", "Seção 9.7, “Schedules”", "Que efeito do aquecimento o livro demonstra?"))

AULAS["Data augmentation"] = aula(
    20,
    "Uma foto de gato espelhada continua sendo um gato. Girada um pouco, mais clara, cortada: ainda um gato. Gerar essas variações durante o treino multiplica o dataset de graça e ensina o modelo a ignorar o que não importa.",
    ["aplicar transformações que preservam o rótulo;", "saber quando uma transformação muda o rótulo;", "aumentar dados de texto e áudio."],
    ["CNNs e overfitting."],
    [
        chute("Num reconhecedor de dígitos, espelhar horizontalmente é uma boa aumentação?", ["Sim, sempre.", "Não: um 2 espelhado não é um 2 (e um 6 girado vira 9).", "Só para o número 8."], 1,
              ["Depende do problema.", "Isso! Toda aumentação precisa preservar o rótulo.", "Mesmo o 8 só funciona por coincidência."],
              "Pergunta-chave: depois da transformação, o rótulo continua certo?"),
        texto('Ensinar o que não importa',
              '<p>Cada transformação é uma informação que <b>você</b> dá ao modelo. Espelhar diz “o lado não '
              'importa”. Recortar em posições variadas diz “o lugar do objeto não importa”. Mudar o brilho diz “a '
              'luz não importa”. Se a frase for falsa no seu problema, a transformação atrapalha.</p>'
              + '<p><b>O sorteio acontece na hora.</b> Nada novo é gravado em disco. A cada época, a mesma foto passa '
              'por um sorteio e sai diferente. O número de fotos continua igual, e as versões são parecidas entre '
              'si, então aumentar não vale tanto quanto coletar fotos novas.</p>'
              + py('import torch\nfrom torchvision.transforms import v2\n\nfinal = [v2.ToDtype(torch.float32, scale=True),   # 0 a 255 vira 0 a 1\n         v2.Normalize(mean=[0.5] * 3, std=[0.5] * 3)]\ntreino = v2.Compose([v2.RandomCrop(32, padding=4),\n                     v2.RandomHorizontalFlip(p=0.5), *final])\nteste = v2.Compose(final)                         # sem sorteio\nimg = torch.randint(0, 256, (3, 32, 32), dtype=torch.uint8)\nprint(treino(img).shape, teste(img).shape)        # as duas [3, 32, 32]')
              + '<p>Repare nas duas listas. A conversão e a normalização entram nas duas, porque são preparo. O que '
              'tem sorteio fica só no treino, para que a avaliação dê sempre o mesmo resultado.</p>'
              + '<p><b>O nome não garante a conta.</b> O livro mostra que “brilho” no torchvision <b>multiplica</b> a '
              'imagem por um fator, e no TensorFlow <b>soma</b> um valor. O exercício usa a soma. Ao somar, recorte '
              'entre 0 e 1. Sem isso, surgem valores que nenhuma foto real tem.</p>'
              + '<p><b>O rótulo acompanha.</b> Em classificação, a foto espelhada mantém a classe. Em detecção, a '
              'caixa também precisa ser espelhada, e em segmentação, a máscara. As transformações v2 do torchvision '
              'aceitam caixas e máscaras junto com a imagem. Esquecer isso não dá erro: a rede apenas aprende '
              'pior.</p>'
              + '<p><b>Quando o rótulo muda de propósito.</b> No <b>mixup</b>, duas imagens são misturadas, e os '
              'rótulos também: 70% de gato com 30% de cachorro recebe o rótulo 0,7 e 0,3. Os autores relatam melhor '
              'generalização em vários conjuntos de dados.</p>'
              + '<p><b>Antes de treinar,</b> mostre na tela algumas imagens já transformadas. Se você não reconhece o '
              'objeto, a transformação está forte demais.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=_JB0AO7QxSA&t=3826s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 7</a>, no canal Stanford University School of Engineering, <b>de 1:03:46 a '
              '1:06:53</b>: data augmentation como regularização.</p>'
              + '<p><i>Fontes: <a href="https://d2l.ai/chapter_computer-vision/image-augmentation.html" '
              'target="_blank" rel="noopener"><i>Dive into Deep Learning</i>, “Image Augmentation”</a>, <a '
              'href="https://pytorch.org/vision/stable/transforms.html" target="_blank" rel="noopener">Documentação '
              'do Torchvision, “Transforming images, videos, boxes and more”</a> e <a '
              'href="https://arxiv.org/abs/1710.09412" target="_blank" rel="noopener">Zhang et al. (2017), '
              '<i>mixup</i> (resumo)</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning e Torchvision'),
        nota("Aumentações comuns", [
            ("Imagens", "geometria e cor", "Espelhar, girar, recortar, brilho, contraste, ruído."),
            ("Texto", "reformulações", "Sinônimos, tradução de ida e volta, paráfrases geradas por LLM."),
            ("Áudio", "variação", "Ruído de fundo, velocidade, tom."),
            ("Só no treino", "regra", "Validação e teste usam os dados originais."),
        ]),
        cod("Aumentações numa imagem", "Implemente <code>espelhar</code> (horizontal), <code>girar90</code> e <code>brilho</code> (soma um valor e recorta entre 0 e 1), sem alterar a imagem original.",
            '''
import numpy as np

def espelhar(img): return img
def girar90(img): return img
def brilho(img, delta): return img

img = np.array([[0.1, 0.9], [0.5, 0.2]])
print(espelhar(img), girar90(img), brilho(img, 0.3), sep="\\n")
''',
            [("Espelhar", "import numpy as np\nassert np.array_equal(espelhar(img), [[0.9, 0.1], [0.2, 0.5]])"), ("Girar 90", "import numpy as np\nassert np.array_equal(girar90(img), np.rot90(img))"),
             ("Brilho recortado", "import numpy as np\nassert np.allclose(brilho(img, 0.3), [[0.4, 1.0], [0.8, 0.5]])"), ("Original intacta", "import numpy as np\nassert np.allclose(img, [[0.1, 0.9], [0.5, 0.2]])")],
            '''
import numpy as np

def espelhar(img): return img[:, ::-1]
def girar90(img): return np.rot90(img)
def brilho(img, delta): return np.clip(img + delta, 0, 1)

img = np.array([[0.1, 0.9], [0.5, 0.2]])
print(espelhar(img), girar90(img), brilho(img, 0.3), sep="\\n")
''', ["Espelhar: <code>img[:, ::-1]</code>.", "Brilho: <code>np.clip(img + delta, 0, 1)</code>."]),
        erros([("Aumentar a validação.", "Você mede o modelo em dados que não existem."), ("Transformações que mudam o rótulo.", "Girar 6 vira 9; espelhar texto muda o sentido."), ("Exagerar.", "Distorções fortes demais criam exemplos irreais e atrapalham.")]),
        ponte("Dados sintéticos com LLMs", "<p>Para texto, a aumentação moderna é pedir a um LLM paráfrases e variações de exemplos. Os mesmos cuidados valem: o rótulo precisa continuar certo e os dados sintéticos não podem dominar os reais.</p>"),
        quiz([
            ("Uma boa aumentação:", ["Muda o rótulo.", "Preserva o rótulo.", "Remove exemplos."], 1, "Gato continua gato."),
            ("Onde aplicar aumentação?", ["Só no treino.", "No teste.", "Em tudo."], 0, "Avaliação com dados originais."),
            ("Aumentação ajuda principalmente contra:", ["Underfitting.", "Overfitting.", "Vazamento."], 1, "Mais variedade."),
        ]),
    ],
    ["Aumentação cria variações que preservam o rótulo.", "Só no treino.", "Escolha transformações que fazem sentido no problema."],
    "Early stopping e checkpoints.",
    livro=("D2L:chapter_computer-vision/image-augmentation", "Seção 20.1, “Image Augmentation”", "Que aumentações o livro aplica no CIFAR-10?"))

AULAS["Early stopping e checkpoints"] = aula(
    20,
    "A perda de validação caiu por 20 épocas e começou a subir. Continuar treinando só piora. Parar no ponto certo e guardar o melhor modelo encontrado é simples e evita horas de GPU desperdiçadas e um modelo pior no fim.",
    ["parar quando a validação deixa de melhorar (paciência);", "salvar e recarregar o melhor checkpoint;", "retomar um treino interrompido."],
    ["Loop de treino e overfitting."],
    [
        chute("Paciência = 3. A perda de validação nas épocas foi 0,50; 0,42; 0,40; 0,41; 0,43; 0,44. Em que época o treino para e qual modelo fica?", ["Para na 6, fica o da 6.", "Para na 6, fica o da 3 (0,40).", "Para na 4."], 1,
              ["O último não é o melhor.", "Isso! Três épocas sem melhorar depois da 3: para e recarrega o melhor.", "Na 4 só uma época não melhorou."],
              "Pare depois de “paciência” épocas sem melhora e use o melhor checkpoint."),
        texto('Parar antes de a rede decorar os erros',
              '<p><b>Por que funciona.</b> A rede aprende primeiro os padrões que se repetem e só depois decora as '
              'exceções. O livro mostra isso trocando de propósito 20% dos rótulos. Na época 20, a rede acerta mais '
              'de 80% dos exemplos corretos e decorou menos de 20% dos errados. A validação atinge o pico nessa '
              'fase e depois cai, quando a rede começa a decorar o ruído.</p>'
              + '<p>Por isso, parar cedo é uma forma de <b>regularização</b>, além de economizar tempo.</p>'
              + '<p><b>As decisões escondidas.</b> O <code>EarlyStopping</code> do Keras ajuda a ver o que você '
              'precisa definir:</p><ul><li><code>patience</code>: quantas épocas '
              'esperar;</li><li><code>min_delta</code>: a melhora mínima que conta. Sem ela, cair de 0,40000 para '
              '0,39999 zera a contagem;</li><li><code>start_from_epoch</code>: quando começar a vigiar, para '
              'ignorar o início instável;</li><li><code>restore_best_weights</code>: voltar aos melhores pesos. O '
              'padrão é <b>False</b>, e quem não percebe fica com os da última época.</li></ul><p>No exercício, '
              'você implementa a primeira e devolve a melhor época, que é o que a última precisa.</p>'
              + '<p><b>A armadilha da cópia.</b> Guardar o melhor modelo numa variável não basta. O tutorial do '
              'PyTorch avisa que <code>state_dict()</code> devolve uma referência, que continua mudando com o '
              'treino. O efeito é este:</p>'
              + py('from copy import deepcopy\n\npesos = {"w": [1.0]}\nreferencia, copia = pesos, deepcopy(pesos)\npesos["w"][0] = 9.9     # o treino continua\nprint(referencia, copia)  # {\'w\': [9.9]} {\'w\': [1.0]}')
              + '<p>Use <code>deepcopy</code> ou salve em arquivo na hora.</p>'
              + '<p><b>Dois tipos de checkpoint.</b> Para usar o modelo, bastam os pesos. Para <b>retomar</b> o '
              'treino, salve também o estado do otimizador, a época e o agendador. O Adam guarda médias de cada '
              'peso, e sem elas ele recomeça do zero. Segundo o tutorial, esse arquivo costuma ter de 2 a 3 vezes o '
              'tamanho do modelo.</p>'
              + '<p>Ao carregar, chame <code>model.eval()</code> para prever ou <code>model.train()</code> para '
              'continuar. O carregamento não escolhe isso por você.</p>'
              + '<p><b>O número que você divulga.</b> A melhor época foi escolhida por ter a menor perda de '
              'validação, então essa perda é otimista. A nota final vem do conjunto de teste, usado uma vez.</p>'
              + '<p><i>Fontes: <a '
              'href="https://d2l.ai/chapter_multilayer-perceptrons/generalization-deep.html#sec-early-stopping" '
              'target="_blank" rel="noopener"><i>Dive into Deep Learning</i>, “Generalization in Deep Learning”, '
              'parte “Early Stopping”</a>, <a href="https://keras.io/api/callbacks/early_stopping/" target="_blank" '
              'rel="noopener">Documentação do Keras, “EarlyStopping”</a> e <a '
              'href="https://pytorch.org/tutorials/beginner/saving_loading_models.html" target="_blank" '
              'rel="noopener">Tutorial do PyTorch, “Saving and Loading Models”</a>.</i></p>',
              rot='Teoria · Dive into Deep Learning, Keras e PyTorch'),
        nota("Peças", [
            ("Paciência", "tolerância", "Quantas épocas sem melhora antes de parar."),
            ("<code>torch.save(modelo.state_dict(), \"melhor.pt\")</code>", "salvar", "Guarde os pesos quando a validação melhorar."),
            ("<code>modelo.load_state_dict(torch.load(\"melhor.pt\"))</code>", "recarregar", "No fim, volte ao melhor."),
            ("Checkpoint completo", "retomar", "Pesos, otimizador, época e agendador: para continuar de onde parou."),
        ]),
        cod("Early stopping", "Complete a função que percorre as perdas de validação e devolve <code>(época_de_parada, melhor_época)</code>, contando as épocas a partir de 1.",
            '''
def early_stopping(perdas, paciencia=3):
    return len(perdas), 1

print(early_stopping([0.50, 0.42, 0.40, 0.41, 0.43, 0.44, 0.39]))
''',
            [("Exemplo", "assert early_stopping([0.50, 0.42, 0.40, 0.41, 0.43, 0.44, 0.39]) == (6, 3)"), ("Sem parada", "assert early_stopping([0.5, 0.4, 0.3]) == (3, 3)"), ("Paciência 1", "assert early_stopping([0.5, 0.6, 0.4], paciencia=1) == (2, 1)")],
            '''
def early_stopping(perdas, paciencia=3):
    melhor, melhor_ep, sem_melhora = float("inf"), 0, 0
    for ep, p in enumerate(perdas, start=1):
        if p < melhor:
            melhor, melhor_ep, sem_melhora = p, ep, 0
        else:
            sem_melhora += 1
            if sem_melhora >= paciencia:
                return ep, melhor_ep
    return len(perdas), melhor_ep
''', ["Guarde a melhor perda, a época dela e um contador de épocas sem melhora."]),
        erros([("Usar o modelo da última época.", "Recarregue o melhor checkpoint."), ("Paciência curta demais.", "Perdas oscilam; você para cedo."), ("Salvar só os pesos e querer retomar o treino.", "Salve também o otimizador e o agendador.")]),
        ponte("Checkpoints em escala", "<p>Treinos de LLMs duram semanas e máquinas falham: checkpoints a cada poucas horas são obrigatórios. E os “pesos” que você baixa do Hugging Face são exatamente um checkpoint, geralmente no formato seguro <code>.safetensors</code>.</p>"),
        quiz([
            ("Early stopping olha para:", ["A perda de treino.", "A perda de validação.", "O tempo."], 1, "Generalização."),
            ("O que é paciência?", ["Épocas sem melhora toleradas.", "Tamanho do lote.", "Taxa de aprendizado."], 0, "Antes de parar."),
            ("Para retomar um treino, salve:", ["Só os pesos.", "Pesos, otimizador, época e agendador.", "Só a perda."], 1, "Estado completo."),
        ]),
    ],
    ["Pare depois de algumas épocas sem melhora na validação.", "Salve e recarregue o melhor checkpoint.", "Checkpoint completo permite retomar."],
    "Depurar uma rede que não aprende.",
    livro=("D2L:chapter_builders-guide/read-write", "Seção 5.6, “Saving, Loading, and Pretrained Weights”, parte “Training Checkpoints”", "O que o livro salva, além dos pesos, para poder retomar o treino?"))

AULAS["Depurar rede que não aprende"] = aula(
    30,
    "O código roda, não dá erro, e a perda não cai. É a situação mais comum e mais frustrante do deep learning. A saída é um roteiro de testes simples, do mais barato ao mais caro, que acha a maioria dos problemas em minutos.",
    ["seguir um roteiro de depuração;", "fazer o modelo decorar um lote pequeno;", "inspecionar dados, perda e gradientes."],
    ["Loop de treino, backpropagation e normalização."],
    [
        chute("Primeiro teste quando uma rede não aprende:", ["Trocar a arquitetura.", "Tentar decorar um único lote pequeno: a perda deve ir quase a zero.", "Treinar por mais dias."], 1,
              ["Caro e sem diagnóstico.", "Isso! Se nem um lote ela decora, o problema é bug (dados, perda, gradiente), não capacidade.", "Mais tempo não conserta bug."],
              "Overfitting de um lote é o “olá mundo” da depuração."),
        texto('Erros que não avisam',
              '<p>Num programa comum, um erro costuma parar tudo. Karpathy resume a diferença: uma rede mal montada '
              'quase sempre <b>treina</b>, só que um pouco pior. Se você espelha a imagem e esquece de ajustar o '
              'rótulo, nada quebra. Por isso o método dele é prever o que vai acontecer, testar e só então '
              'acrescentar a próxima peça.</p>'
              + '<p><b>Comece sem enfeites.</b> Fixe a semente dos sorteios, para poder repetir o resultado. Desligue '
              'a data augmentation e a regularização. Use um modelo pequeno. Cada item desligado é uma suspeita a '
              'menos.</p>'
              + '<p><b>A perda inicial, com um cuidado.</b> O log(C) do exercício vale quando o modelo dá a mesma '
              'chance a todas as classes. Com 10 classes, −log(0,1) = 2,30. Se só 10% dos exemplos são positivos e '
              'você já ajustou o viés final para isso, o esperado é 0,33, e não 0,69.</p>'
              + '<p><b>O que o lote decorado prova.</b> Com 2 a 20 exemplos, a perda precisa chegar perto de zero. Se '
              'não chega, há um erro. Se chega, você <b>ainda não</b> está livre: a CS231n lembra que uma rede '
              'decora até entradas embaralhadas por um bug.</p>'
              + '<p>Daí outro teste de Karpathy: treine com <b>todas as entradas zeradas</b>. O resultado tem de ser '
              'pior do que com os dados reais. Se for igual, o modelo não está usando a entrada.</p>'
              + '<p><b>Olhe os dados no lugar certo.</b> Mostre na tela exatamente o que entra na rede, na linha '
              'anterior a <code>modelo(x)</code>. Antes disso, ainda falta algum preparo, e o erro pode estar '
              'nele.</p>'
              + '<p><b>A taxa está boa?</b> A CS231n sugere comparar o tamanho do passo com o tamanho dos pesos. O '
              'valor de referência é perto de 0,001:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nW = rng.normal(0, 0.05, (100, 100))   # pesos\ndW = rng.normal(0, 0.05, (100, 100))  # gradientes\nfor taxa in (0.1, 0.001, 0.00001):\n    razao = np.linalg.norm(taxa * dW) / np.linalg.norm(W)\n    print(taxa, f"{razao:.0e}")       # 1e-01 alta, 1e-03 boa, 1e-05 baixa')
              + '<p><b>O que a curva sugere.</b></p><ul><li>Oscila muito: diminua a taxa e procure exemplos '
              'ruins.</li><li>Salta de repente: procure NaN e valores extremos nos dados.</li><li>Treino cai e '
              'validação sobe: provavelmente é overfitting.</li></ul>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=wEoyxE0GP2M&t=3371s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 6</a>, no canal Stanford University School of Engineering, <b>de 56:11 a '
              '1:04:04</b>: acompanhar o treino, com os testes de sanidade.</p>'
              + '<p><i>Fontes: <a href="https://karpathy.github.io/2019/04/25/recipe/" target="_blank" '
              'rel="noopener">Andrej Karpathy, “A Recipe for Training Neural Networks”</a>, <a '
              'href="https://cs231n.github.io/neural-networks-3/" target="_blank" rel="noopener">Notas da CS231n, '
              '“Learning and Evaluation”</a> e <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/interpreting-loss-curves?hl=pt-br" '
              'target="_blank" rel="noopener">Google, “Como interpretar curvas de perda”</a>.</i></p>',
              rot='Teoria · Andrej Karpathy e Stanford CS231n'),
        passos("O roteiro", [
            ("<b>Olhe os dados</b>: imprima exemplos e rótulos depois do pré-processamento.", "Rótulos trocados e imagens pretas são mais comuns do que parece."),
            ("<b>Perda inicial</b>: com C classes, deve estar perto de log(C).", "Muito diferente indica bug na saída ou na perda."),
            ("<b>Decore um lote</b>: 1 lote, muitas iterações, perda → 0.", "Falhou? Bug. Funcionou? Problema de generalização."),
            ("<b>Gradientes</b>: são zero, NaN ou enormes?", "Zero: ReLU morta ou tensor desconectado. Enormes: taxa alta, falta de normalização."),
            ("<b>Taxa de aprendizado</b>: teste 10× maior e 10× menor.", "Muitas vezes é só isso."),
        ]),
        cod("Sanidade da perda inicial", "Escreva <code>perda_inicial_ok(perda, n_classes)</code>: devolve True se a perda estiver a no máximo 20% de log(n_classes), o valor esperado de um modelo que ainda chuta igualmente.",
            '''
import math

def perda_inicial_ok(perda, n_classes):
    return True

print(perda_inicial_ok(2.31, 10), perda_inicial_ok(8.5, 10))
''',
            [("CIFAR-10 com 2,31 está ok", "assert perda_inicial_ok(2.31, 10) is True"), ("8,5 é suspeito", "assert perda_inicial_ok(8.5, 10) is False"), ("Binário", "assert perda_inicial_ok(0.69, 2) is True and perda_inicial_ok(0.1, 2) is False")],
            '''
import math

def perda_inicial_ok(perda, n_classes):
    esperado = math.log(n_classes)
    return abs(perda - esperado) <= 0.2 * esperado

print(perda_inicial_ok(2.31, 10), perda_inicial_ok(8.5, 10))
''', ["Esperado = <code>math.log(n_classes)</code>; compare a diferença com 20% dele."]),
        erros([("Mudar várias coisas ao mesmo tempo.", "Você não sabe o que resolveu. Uma por vez."), ("Confiar que os dados estão certos.", "Sempre olhe exemplos depois do DataLoader."), ("Softmax antes da <code>CrossEntropyLoss</code>.", "Aplicado duas vezes, o aprendizado trava.")]),
        ponte("A receita do Karpathy", "<p>O roteiro desta aula segue “A Recipe for Training Neural Networks”, de Andrej Karpathy: comece simples, verifique cada peça, só então aumente a complexidade. Em LLMs, os mesmos sintomas (perda que não cai, picos de perda) têm as mesmas primeiras suspeitas: dados, taxa e estabilidade numérica.</p>"),
        quiz([
            ("Se a rede não consegue decorar um lote pequeno:", ["Precisa de mais dados.", "Há um bug no código, nos dados ou na perda.", "Precisa de mais camadas."], 1, "Capacidade não é o problema."),
            ("Perda inicial esperada com 10 classes:", ["0", "≈ 2,3 (log 10)", "10"], 1, "Chute uniforme."),
            ("Gradientes NaN apontam primeiro para:", ["Taxa de aprendizado alta ou instabilidade numérica.", "Poucos dados.", "Dropout."], 0, "Explosão."),
        ]),
    ],
    ["Depure do barato ao caro: dados, perda inicial, um lote, gradientes, taxa.", "Decorar um lote separa bug de generalização.", "Uma mudança por vez."],
    "Mixed precision.",
    livro=("UDL", "Capítulo 7, “Gradients and initialization”", "Por que a inicialização errada faz os gradientes sumirem ou explodirem?"))

AULAS["Mixed precision"] = aula(
    20,
    "Números em 16 bits ocupam metade da memória dos de 32 bits e as GPUs modernas os multiplicam muito mais rápido. Treinar com precisão mista usa 16 bits onde dá e 32 bits onde precisa: quase o dobro de velocidade, praticamente sem perda de qualidade.",
    ["entender float32, float16 e bfloat16;", "saber o que pode dar errado com 16 bits;", "usar autocast e GradScaler."],
    ["Treinar em GPU."],
    [
        chute("Por que o bfloat16 virou o favorito para treinar LLMs?", ["É mais preciso que o float32.", "Tem a mesma faixa de valores do float32, então não estoura nem zera fácil.", "Ocupa menos que 8 bits."], 1,
              ["É menos preciso, mas cobre a mesma faixa.", "Isso! O float16 estoura com números grandes; o bfloat16 abre mão de casas decimais para manter a faixa.", "Ocupa 16 bits."],
              "Faixa (expoente) importa mais que precisão (mantissa) no treino."),
        texto('Por que mista, e não tudo em 16 bits',
              '<p>Um número em ponto flutuante divide os bits em duas partes. O <b>expoente</b> define a faixa, do '
              'menor ao maior valor. A <b>mantissa</b> define a precisão, ou seja, quantos algarismos cabem. O '
              'float16 vai até 65.504, e o menor valor positivo é cerca de 0,00000006. O exercício explora esses '
              'dois limites.</p>'
              + '<p>Há um terceiro problema, que o exercício não mostra: <b>somar algo pequeno a algo grande</b>. É o '
              'que acontece a cada atualização de peso:</p>'
              + py('import numpy as np\npeso, passo = 1.0, 0.0004\nprint(np.float32(peso) + np.float32(passo))  # 1.0004\nprint(np.float16(peso) + np.float16(passo))  # 1.0: o passo sumiu')
              + '<p>O passo existe em float16, mas a soma é arredondada de volta para 1. A rede treinaria sem sair do '
              'lugar. Por isso os <b>pesos ficam em float32</b>, e só as contas pesadas usam 16 bits. É o “mista” '
              'do nome. Com o bfloat16, essa soma falha ainda mais, porque ele tem menos precisão.</p>'
              + '<p><b>Quem decide é o autocast.</b> Multiplicação de matrizes, camadas lineares e convoluções vão '
              'para 16 bits: são a maior parte do tempo e aguentam bem. Softmax, somas, logaritmos e as funções de '
              'perda ficam em 32. Você não converte nada à mão. O <code>backward</code> fica fora do bloco, como no '
              'laboratório.</p>'
              + '<p><b>Como o GradScaler funciona.</b> Multiplicar a perda por S multiplica todos os gradientes por '
              'S, pela regra da cadeia. Eles ficam grandes o bastante para não virar zero e são divididos por S '
              'antes do passo. S se ajusta sozinho: começa em 65.536, cai pela metade se algum gradiente estourar e '
              'dobra após 2.000 passos sem estouro.</p>'
              + '<p>Quando há estouro, <b>aquele passo é pulado</b>. Alguns pulos no início são normais. Pulos '
              'constantes são sinal de problema.</p>'
              + '<p><b>Se você corta gradientes,</b> chame <code>scaler.unscale_(opt)</code> antes. Sem isso, o '
              'limite seria aplicado aos valores multiplicados por S.</p>'
              + '<p><b>Quanto se ganha.</b> O artigo original relata quase metade da memória. A velocidade depende da '
              'placa: numa A100, o pico das multiplicações em float16 é 16 vezes o do float32. No treino inteiro, '
              'que tem outras etapas, a NVIDIA fala em até 3 vezes nos modelos mais favoráveis. Meça antes e '
              'depois, e compare também a qualidade final.</p>'
              + '<p><i>Fontes: <a '
              'href="https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html" '
              'target="_blank" rel="noopener">NVIDIA, “Train With Mixed Precision”</a>, <a '
              'href="https://pytorch.org/docs/stable/amp.html" target="_blank" rel="noopener">Documentação do '
              'PyTorch, “Automatic Mixed Precision package”</a>, <a '
              'href="https://pytorch.org/blog/what-every-user-should-know-about-mixed-precision-training-in-pytorch/" '
              'target="_blank" rel="noopener">Blog do PyTorch, “What Every User Should Know About Mixed Precision '
              'Training”</a> e <a href="https://arxiv.org/abs/1710.03740" target="_blank" '
              'rel="noopener">Micikevicius et al. (2017), <i>Mixed Precision Training</i> (resumo)</a>.</i></p>',
              rot='Teoria · NVIDIA e PyTorch'),
        tabela("Os formatos", ["Formato", "Bytes", "Faixa", "Uso"], [
            ["float32", "4", "ampla", "padrão; acumulação de somas"],
            ["float16", "2", "pequena (estoura acima de ~65 mil)", "precisa de GradScaler"],
            ["bfloat16", "2", "ampla, menos precisa", "padrão no treino de LLMs"],
            ["int8 / 4 bits", "1 ou 0,5", "inteiros", "quantização para inferência"],
        ]),
        cod("Os limites do float16", "Com NumPy, mostre os dois problemas do float16: um número grande que estoura para infinito e um gradiente pequeno que vira zero. Depois, mostre que multiplicar o gradiente por 1024 antes (o que o GradScaler faz) salva o valor.",
            '''
import numpy as np

grande = None      # converta 70000.0 para float16
pequeno = None     # converta 1e-8 para float16
escalado = None    # converta 1e-8 * 1024 para float16

print(grande, pequeno, escalado)
''',
            [("Grande estoura", "import numpy as np\nassert np.isinf(grande)"), ("Pequeno vira zero", "assert pequeno == 0"), ("Escalado sobrevive", "assert escalado > 0")],
            '''
import numpy as np

grande = np.float16(70000.0)
pequeno = np.float16(1e-8)
escalado = np.float16(1e-8 * 1024)

print(grande, pequeno, escalado)
''', ["<code>np.float16(valor)</code> converte para 16 bits."], exp="<p>O GradScaler multiplica a perda antes do <code>backward</code> e divide os gradientes de volta antes do passo, exatamente para fugir do zero.</p>"),
        lab("Precisão mista no PyTorch", '''
import torch

scaler = torch.amp.GradScaler("cuda")
for x, y in loader:
    x, y = x.cuda(), y.cuda()
    with torch.autocast("cuda", dtype=torch.float16):
        perda = criterio(modelo(x), y)
    opt.zero_grad()
    scaler.scale(perda).backward()
    scaler.step(opt)
    scaler.update()
''', corpo="<p>As linhas que mudam no loop de treino:</p>", exps=["Com bfloat16, o GradScaler não é necessário: troque o dtype e remova-o."]),
        erros([("Fazer tudo em float16.", "Somas longas e a perda perdem precisão. O autocast mantém o que precisa em 32 bits."), ("Usar float16 sem GradScaler.", "Gradientes pequenos viram zero."), ("Esperar ganho em GPUs antigas.", "O ganho depende de núcleos de tensor.")]),
        ponte("Precisão e o custo dos LLMs", "<p>LLMs são treinados em bfloat16, e na inferência são comprimidos para 8 ou 4 bits (quantização, Fase 5). Cada metade de bits é metade da memória: é isso que permite rodar um modelo de 7 bilhões de parâmetros num notebook.</p>"),
        quiz([
            ("Qual a vantagem do float16?", ["Mais precisão.", "Metade da memória e contas mais rápidas.", "Nenhuma."], 1, "Menos bits."),
            ("Para que serve o GradScaler?", ["Evitar que gradientes pequenos virem zero em float16.", "Acelerar a leitura de dados.", "Normalizar."], 0, "Escala e desescala."),
            ("Por que o bfloat16 dispensa o GradScaler?", ["Tem a mesma faixa do float32.", "Tem mais precisão.", "Usa 32 bits."], 0, "Não estoura nem zera fácil."),
        ]),
    ],
    ["Precisão mista: 16 bits onde dá, 32 onde precisa.", "float16 precisa de GradScaler; bfloat16 mantém a faixa.", "Menos bits = menos memória e mais velocidade."],
    "TensorFlow e Keras.",
    livro=("D2L:chapter_computational-performance/memory-precision", "Seção 13.4, “Memory and Precision”, parte “Mixed Precision”", "Segundo o livro, o ganho principal é de velocidade ou de memória?"))

AULAS["TensorFlow e Keras (noção)"] = aula(
    20,
    "O PyTorch domina a pesquisa e os LLMs, mas o TensorFlow, com sua interface Keras, ainda roda em muita produção, em celulares (TFLite) e em navegadores. Saber ler um código Keras abre portas e mostra que as ideias são as mesmas.",
    ["ler e escrever um modelo Keras;", "usar <code>compile</code>, <code>fit</code> e <code>evaluate</code>;", "comparar com o PyTorch."],
    ["Loop de treino no PyTorch."],
    [
        chute("No Keras, onde fica o loop de treino que você escreve no PyTorch?", ["Você escreve igual.", "Dentro do <code>model.fit()</code>.", "Não existe treino no Keras."], 1,
              ["O Keras esconde o loop.", "Isso! <code>fit</code> faz forward, perda, backward e passo, época a época.", "Existe, só está embutido."],
              "Keras: mais conveniente. PyTorch: mais controle."),
        texto('O que o fit faz por você, e o que ele decide sozinho',
              '<p><b>Uma interface, três motores.</b> O Keras 3 é a parte que você escreve. Quem faz as contas é o '
              'TensorFlow, o JAX ou o PyTorch, e a escolha acontece <b>antes</b> do <code>import keras</code>. '
              'Depois não dá para trocar. O lema do projeto é revelar a complexidade aos poucos: o caso comum é '
              'curto, e o caso raro continua possível.</p>'
              + '<p><b>Três formas de montar um modelo:</b></p><ul><li><b>Sequential:</b> uma pilha de camadas, cada '
              'uma com uma entrada e uma saída. É a do laboratório.</li><li><b>Funcional:</b> você liga as camadas '
              'como quem desenha um grafo. Serve para atalhos, várias entradas ou várias '
              'saídas.</li><li><b>Subclasse:</b> você escreve uma classe, como no PyTorch. É a mais livre, e o '
              'Keras confere menos coisas por você.</li></ul>'
              + '<p>Este modelo tem um atalho, como o da ResNet, então não cabe no Sequential. Aqui o motor é o '
              'próprio PyTorch:</p>'
              + py('import os\nos.environ["KERAS_BACKEND"] = "torch"  # antes de importar o keras\nimport keras\nfrom keras import layers\n\nentrada = keras.Input(shape=(64,))\nh = layers.Dense(64, activation="relu")(entrada)\nsaida = layers.Dense(10)(layers.add([entrada, h]))  # o atalho\nmodelo = keras.Model(entrada, saida)\nprint(modelo.count_params())                        # 4810')
              + '<p>Confira a conta: 64 × 64 + 64 na primeira camada e 64 × 10 + 10 na segunda. É o cálculo que você '
              'fará no exercício, com outros tamanhos. Repare que <code>Dense(64)</code> informa só a saída. O '
              'tamanho da entrada vem da camada anterior.</p>'
              + '<p><b>O que fica escondido no fit.</b> Ele separa os lotes, embaralha, calcula a perda, faz o '
              'backward, dá o passo e avalia no fim de cada época. Se um dia você precisar de algo diferente, dá '
              'para trocar só o passo de treino e manter o resto.</p>'
              + '<p><b>Uma decisão que engana.</b> <code>validation_split=0.1</code> separa os <b>últimos</b> 10% dos '
              'dados, antes de embaralhar. Se o arquivo está em ordem de classe, a validação pode ter uma classe '
              'só. Embaralhe antes ou passe <code>validation_data</code>.</p>'
              + '<p><b>Por que há grafos no TensorFlow.</b> Na primeira chamada, uma função marcada com '
              '<code>tf.function</code> roda em Python e grava as operações num grafo. Nas seguintes, só o grafo é '
              'executado. Fica mais rápido e fácil de exportar, mas um <code>print</code> comum dentro dela só '
              'aparece na gravação.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=6SlgtELqOWc&t=3738s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 8</a>, no canal Stanford University School of Engineering, <b>de 1:02:18 a '
              '1:12:35</b>: grafos estáticos e dinâmicos (a aula é de 2017: a ideia vale, mas o TensorFlow mudou '
              'muito desde então).</p>'
              + '<p><i>Fontes: <a href="https://keras.io/getting_started/about/" target="_blank" '
              'rel="noopener">Documentação do Keras, “About Keras 3”</a>, <a '
              'href="https://keras.io/guides/functional_api/" target="_blank" rel="noopener">“The Functional '
              'API”</a>, <a href="https://keras.io/guides/training_with_built_in_methods/" target="_blank" '
              'rel="noopener">“Training &amp; evaluation with the built-in methods”</a> e <a '
              'href="https://www.tensorflow.org/guide/function?hl=pt-br" target="_blank" rel="noopener">Guia do '
              'TensorFlow, “Melhor desempenho com tf.function”</a>.</i></p>',
              rot='Teoria · documentação do Keras e do TensorFlow'),
        tabela("Lado a lado", ["Conceito", "Keras", "PyTorch"], [
            ["Modelo em sequência", "<code>keras.Sequential([...])</code>", "<code>nn.Sequential(...)</code>"],
            ["Camada densa", "<code>layers.Dense(128, activation=\"relu\")</code>", "<code>nn.Linear</code> + <code>nn.ReLU</code>"],
            ["Configurar treino", "<code>model.compile(optimizer, loss, metrics)</code>", "criar otimizador e critério"],
            ["Treinar", "<code>model.fit(X, y, epochs=10)</code>", "escrever o loop"],
            ["Salvar", "<code>model.save(\"m.keras\")</code>", "<code>torch.save(state_dict)</code>"],
        ], rot="Comparando"),
        lab("MNIST com Keras", '''
import keras
from keras import layers

(X, y), (Xt, yt) = keras.datasets.mnist.load_data()
X, Xt = X / 255.0, Xt / 255.0
modelo = keras.Sequential([layers.Flatten(input_shape=(28, 28)), layers.Dense(128, activation="relu"), layers.Dense(10)])
modelo.compile(optimizer="adam", loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True), metrics=["accuracy"])
modelo.fit(X, y, epochs=3, validation_split=0.1)
modelo.evaluate(Xt, yt)
''', corpo="<p>Rode no Colab: a mesma rede da primeira aula da fase.</p>", exps=["Acrescente <code>keras.callbacks.EarlyStopping(patience=2)</code> no <code>fit</code>."]),
        cod("Contando parâmetros do modelo Keras", "Calcule quantos parâmetros tem o modelo acima: Flatten (sem parâmetros) → Dense(128) → Dense(10), com entrada 28 × 28.",
            '''
total = 0
print(total)
''',
            [("101.770 parâmetros", "assert total == 101770, f'total = {total}'")],
            '''
entrada = 28 * 28
total = (entrada * 128 + 128) + (128 * 10 + 10)
print(total)
''', ["Cada Dense: entradas × saídas + saídas."]),
        erros([("Misturar Keras 2 e Keras 3 em tutoriais.", "APIs mudaram; confira a versão."), ("<code>from_logits</code> errado.", "Se a última camada não tem softmax, use <code>from_logits=True</code>."), ("Escolher framework por moda.", "Escolha pelo ecossistema do problema: LLMs → PyTorch; celular → TFLite também serve.")]),
        ponte("Keras 3 e o ecossistema", "<p>O Keras 3 roda sobre TensorFlow, PyTorch ou JAX: o mesmo código em três motores. E modelos treinados em qualquer um podem ser exportados para formatos comuns (ONNX, próxima aula da sequência) e servidos em produção.</p>"),
        quiz([
            ("O que <code>model.compile</code> define?", ["Otimizador, perda e métricas.", "As camadas.", "Os dados."], 0, "Configuração do treino."),
            ("Equivalente Keras de <code>nn.Linear</code> + ReLU:", ["<code>layers.Dense(n, activation=\"relu\")</code>", "<code>layers.Flatten</code>", "<code>layers.Conv2D</code>"], 0, "Camada densa."),
            ("Vantagem do PyTorch para pesquisa e LLMs:", ["Controle total do loop e ecossistema dominante.", "Não precisa de GPU.", "É mais antigo."], 0, "Flexibilidade."),
        ]),
    ],
    ["Keras: <code>compile</code> + <code>fit</code> escondem o loop.", "As ideias são as mesmas do PyTorch.", "Escolha o framework pelo ecossistema."],
    "TensorBoard e logs.",
    livro=("D2L:chapter_introduction/index", "“Introduction”, parte “The Road to Deep Learning”", "Que frameworks de deep learning o livro cita na história recente?"))

AULAS["TensorBoard e logs"] = aula(
    20,
    "Treinar olhando números passarem no terminal é dirigir de olhos fechados. Registrar perdas, métricas, taxa de aprendizado e exemplos num painel mostra na hora quando algo vai mal, e permite comparar dezenas de experimentos lado a lado.",
    ["registrar escalares, histogramas e imagens;", "comparar execuções;", "saber o que vale a pena registrar."],
    ["Loop de treino."],
    [
        chute("O que é mais útil registrar a cada época?", ["Só a acurácia final.", "Perda de treino e de validação, métricas e taxa de aprendizado.", "O tempo de cada lote apenas."], 1,
              ["Só o fim não mostra o caminho.", "Isso! Com essas curvas você vê overfitting, instabilidade e o efeito do agendador.", "Tempo ajuda, mas não basta."],
              "Curvas de treino e validação no mesmo gráfico contam a história."),
        texto('Registrar para poder comparar',
              '<p>O TensorBoard tem duas partes separadas. O seu código <b>grava</b> arquivos numa pasta, e um '
              'programa à parte <b>lê</b> essa pasta e desenha os gráficos. Por isso dá para acompanhar um treino '
              'que ainda está rodando, ou abrir hoje o de semana passada.</p>'
              + '<p><b>Os nomes organizam o painel.</b> Uma barra cria grupos: <code>perda/treino</code> e '
              '<code>perda/valid</code> aparecem juntos, e <code>acuracia/valid</code> fica em outro grupo. Já a '
              '<b>pasta</b> identifica a execução. Use uma por experimento, com o que mudou no nome, como '
              '<code>runs/lr_1e-3</code>. Se duas execuções gravam na mesma pasta, as curvas se misturam.</p>'
              + '<p><b>O que registrar em cada passo.</b> A perda de um lote isolado oscila muito. O tutorial do '
              'PyTorch acumula vários lotes e grava a média. Aqui, a perda cai de verdade, mas os cinco primeiros '
              'valores não deixam ver isso:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nperdas = [1 / (1 + 0.01 * t) + rng.normal(0, 0.2) for t in range(500)]\nprint([round(float(p), 2) for p in perdas[:5]])\n# [1.03, 0.96, 1.11, 0.99, 0.85]\nprint([round(float(np.mean(perdas[i:i + 100])), 2) for i in range(0, 500, 100)])\n# [0.71, 0.4, 0.26, 0.22, 0.18]')
              + '<p><b>Avalie por número de passos, não por tempo.</b> O guia de ajuste do Google recomenda '
              'intervalos regulares de passos. Se a máquina ficar lenta ou o treino for interrompido, as curvas '
              'continuam comparáveis. O guia dá outra dica: se a métrica de validação sobe e desce em ciclos '
              'regulares, desconfie de um bug, como dados mal embaralhados ou teste misturado ao treino.</p>'
              + '<p><b>Histogramas.</b> Um número só esconde o que acontece dentro da rede. O histograma mostra a '
              'distribuição dos pesos ou dos gradientes a cada época. Se todos se juntam em zero, aquela camada '
              'parou de aprender.</p>'
              + '<p><b>A curva não basta.</b> O guia sugere uma tabela com o nome do estudo, a configuração, o melhor '
              'resultado de validação, uma observação curta e o comando para repetir. Para os autores, experimento '
              'sem registro é como se não existisse.</p>'
              + '<p><b>Dois cuidados.</b> Os dados vão para o disco aos poucos. Chame <code>writer.close()</code> no '
              'fim, para não perder os últimos. E, ao retomar um treino interrompido, use a mesma pasta e continue '
              'a contagem de passos.</p>'
              + '<p>No exercício, você escreve a parte essencial disso: guardar valores por nome e achar a melhor '
              'época.</p>'
              + '<p><i>Fontes: <a href="https://pytorch.org/docs/stable/tensorboard.html" target="_blank" '
              'rel="noopener">Documentação do PyTorch, “torch.utils.tensorboard”</a>, <a '
              'href="https://docs.pytorch.org/tutorials/intermediate/tensorboard_tutorial.html" target="_blank" '
              'rel="noopener">Tutorial do PyTorch, “Visualizing Models, Data, and Training with TensorBoard”</a>, '
              '<a '
              'href="https://developers.google.com/machine-learning/guides/deep-learning-tuning-playbook/additional-guidance?hl=pt-br" '
              'target="_blank" rel="noopener">Google, <i>Deep Learning Tuning Playbook</i>, “Orientações '
              'adicionais”</a> e <a href="https://www.tensorflow.org/tensorboard/get_started?hl=pt-br" '
              'target="_blank" rel="noopener">“Comece a usar o TensorBoard”</a>.</i></p>',
              rot='Teoria · PyTorch e Google'),
        nota("O que registrar", [
            ("<code>writer.add_scalar(\"perda/treino\", v, passo)</code>", "escalares", "Perdas, métricas, taxa de aprendizado."),
            ("<code>add_histogram</code>", "distribuições", "Pesos e gradientes: veja se estão morrendo ou explodindo."),
            ("<code>add_image</code>", "exemplos", "Previsões erradas, imagens geradas."),
            ("Hiperparâmetros", "contexto", "Qual configuração gerou cada curva."),
            ("Weights &amp; Biases, MLflow", "alternativas", "Painéis na nuvem e comparação de experimentos (Fase 6)."),
        ]),
        lab("TensorBoard no Colab", '''
from torch.utils.tensorboard import SummaryWriter

writer = SummaryWriter("runs/exp_lr_1e-3")
for epoca in range(epocas):
    perda_treino, perda_valid = treinar_uma_epoca(), avaliar()
    writer.add_scalar("perda/treino", perda_treino, epoca)
    writer.add_scalar("perda/valid", perda_valid, epoca)
    writer.add_scalar("lr", opt.param_groups[0]["lr"], epoca)
writer.close()

# numa célula: %load_ext tensorboard  e  %tensorboard --logdir runs
''', corpo="<p>No seu loop:</p>", exps=["Rode duas vezes com taxas diferentes (pastas diferentes em <code>runs/</code>) e compare as curvas."]),
        cod("Um registrador simples", "Escreva a classe <code>Registro</code> que guarda valores por nome (<code>add(nome, valor)</code>) e devolve a época do melhor valor de uma métrica (<code>melhor(nome, menor=True)</code>).",
            '''
class Registro:
    def __init__(self):
        self.dados = {}
    def add(self, nome, valor):
        pass
    def melhor(self, nome, menor=True):
        return 0

r = Registro()
for v in [0.9, 0.6, 0.5, 0.55]:
    r.add("perda_valid", v)
print(r.melhor("perda_valid"))
''',
            [("Melhor é a época 2 (contando de 0)", "r2 = Registro()\nfor v in [0.9, 0.6, 0.5, 0.55]: r2.add('pv', v)\nassert r2.melhor('pv') == 2"),
             ("Maior é melhor", "r3 = Registro()\nfor v in [0.7, 0.9, 0.8]: r3.add('acc', v)\nassert r3.melhor('acc', menor=False) == 1")],
            '''
class Registro:
    def __init__(self):
        self.dados = {}
    def add(self, nome, valor):
        self.dados.setdefault(nome, []).append(valor)
    def melhor(self, nome, menor=True):
        v = self.dados[nome]
        alvo = min(v) if menor else max(v)
        return v.index(alvo)

r = Registro()
for v in [0.9, 0.6, 0.5, 0.55]:
    r.add("perda_valid", v)
print(r.melhor("perda_valid"))
''', ["<code>self.dados.setdefault(nome, []).append(valor)</code>"]),
        erros([("Experimentos sem nome descritivo.", "“run_3” não diz nada. Use o hiperparâmetro no nome."), ("Registrar demais a cada passo.", "Arquivos enormes e painel lento. Registre por época ou a cada N passos."), ("Não registrar a configuração.", "Daqui a uma semana você não lembra o que gerou cada curva.")]),
        ponte("Observabilidade de LLMs", "<p>Em aplicações com LLM, o equivalente são os traces: cada chamada, prompt, resposta, custo e latência registrados (LangSmith, Langfuse, Fase 6). O princípio é o mesmo: sem registro, você não sabe por que algo deu errado.</p>"),
        quiz([
            ("Por que registrar treino e validação juntos?", ["Para ver a diferença entre eles (overfitting).", "Por estética.", "Para treinar mais rápido."], 0, "A distância conta a história."),
            ("Histogramas de gradientes ajudam a ver:", ["Gradientes sumindo ou explodindo.", "A acurácia.", "O tamanho do dataset."], 0, "Saúde do treino."),
            ("Como comparar dois experimentos no TensorBoard?", ["Em pastas de log diferentes.", "Apagando o anterior.", "Não dá."], 0, "Cada execução numa pasta."),
        ]),
    ],
    ["Registre perdas, métricas, taxa e configuração.", "Compare execuções lado a lado.", "Sem registro, não há diagnóstico."],
    "Exportar modelos com ONNX.",
    livro=("D2L:chapter_multilayer-perceptrons/numerical-stability-and-init", "Seção 4.4, “Numerical Stability and Initialization”, parte “Vanishing and Exploding Gradients”", "Que comportamento dos gradientes o livro mede camada por camada?"))

AULAS["Exportar modelos com ONNX"] = aula(
    20,
    "O modelo foi treinado em PyTorch, mas o servidor de produção roda C#, o app é em JavaScript e o dispositivo é um celular. O ONNX é um formato comum, um “PDF dos modelos”, que permite rodar o mesmo modelo em vários lugares, muitas vezes mais rápido.",
    ["exportar um modelo PyTorch para ONNX;", "rodar inferência com ONNX Runtime;", "conferir se as saídas batem."],
    ["Loop de treino e checkpoints."],
    [
        chute("Depois de exportar para ONNX, qual verificação é obrigatória?", ["Nenhuma.", "Comparar as saídas do ONNX com as do PyTorch para as mesmas entradas.", "Ver o tamanho do arquivo."], 1,
              ["Exportações podem mudar comportamentos.", "Isso! Diferenças pequenas (1e-5) são normais; grandes indicam problema.", "Tamanho não garante nada."],
              "Exportou? Compare."),
        texto('Um modelo é uma lista de operações',
              '<p>A documentação compara o ONNX a uma linguagem de programação só para funções matemáticas. Um '
              'arquivo ONNX guarda um <b>grafo</b>: quais operações fazer, em que ordem, e os pesos. Não há Python '
              'dentro dele. Quem executa é um programa chamado <b>runtime</b>, que pode ser escrito em C, Java, '
              'JavaScript ou C#.</p>'
              + '<p>Este runtime em miniatura mostra a ideia:</p>'
              + py('import numpy as np\npesos = {"W": np.array([[2.0], [1.0]]), "b": np.array([0.5])}\ngrafo = [("MatMul", ["x", "W"], "r"), ("Add", ["r", "b"], "s"), ("Relu", ["s"], "y")]\nops = {"MatMul": np.matmul, "Add": np.add, "Relu": lambda v: np.maximum(v, 0)}\n\nvalores = {"x": np.array([[1.0, 3.0]]), **pesos}\nfor op, entradas, saida in grafo:\n    valores[saida] = ops[op](*[valores[e] for e in entradas])\nprint(valores["y"])  # [[5.5]]')
              + '<p>A primeira linha guarda os pesos, e a segunda, o grafo. Juntas, são o “arquivo”. O resto é o '
              'runtime, que serve para qualquer grafo. Trocar NumPy por código feito para a placa de vídeo não muda '
              'o arquivo.</p>'
              + '<p><b>O que se perde ao exportar.</b> O PyTorch acompanha o modelo com uma entrada de exemplo e '
              'anota só as contas com tensores:</p><ul><li><b>o tamanho do exemplo fica fixo,</b> a menos que você '
              'diga quais dimensões variam;</li><li><b>valores comuns do Python viram constantes;</b></li><li><b>um '
              '<code>if</code> que depende dos dados</b> precisa ser reescrito;</li><li><b>o preparo dos dados fica '
              'de fora.</b> Quem usar o modelo precisa repetir a mesma normalização.</li></ul>'
              + '<p><b>Os nomes mudaram.</b> O exportador atual do PyTorch usa <code>dynamic_shapes</code> para as '
              'dimensões variáveis. <code>dynamic_axes</code>, que aparece nesta aula e em muitos tutoriais, é do '
              'exportador antigo e está marcado como obsoleto. O atual também pede o pacote <code>onnxscript</code> '
              'e pode gravar os pesos num segundo arquivo. Nesse caso, copie os dois.</p>'
              + '<p><b>O que é o opset.</b> É a versão do conjunto de operações. O modelo registra a dele, e o '
              'runtime precisa ser novo o bastante para entendê-la. Se o servidor recusa o arquivo, essa é uma das '
              'primeiras suspeitas.</p>'
              + '<p><b>Mais rápido?</b> Muitas vezes, porque o runtime conhece o grafo inteiro e simplifica contas '
              'antes de rodar. Mas depende do modelo e da máquina: meça. E confira as saídas com entradas '
              '<b>reais</b>, além das aleatórias. O tutorial do PyTorch trata a saída do modelo original como a '
              'referência. É essa comparação que você implementa no exercício.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=6SlgtELqOWc&t=3738s" target="_blank" rel="noopener">Stanford '
              'CS231n (2017), aula 8</a>, no canal Stanford University School of Engineering, <b>de 1:02:18 a '
              '1:12:35</b>: grafos estáticos e dinâmicos, a ideia por trás da exportação.</p>'
              + '<p><i>Fontes: <a href="https://onnx.ai/onnx/intro/concepts.html" target="_blank" '
              'rel="noopener">Documentação do ONNX, “ONNX Concepts”</a>, <a '
              'href="https://pytorch.org/docs/stable/onnx.html" target="_blank" rel="noopener">Documentação do '
              'PyTorch, “torch.onnx”</a>, <a '
              'href="https://docs.pytorch.org/tutorials/beginner/onnx/export_simple_model_to_onnx_tutorial.html" '
              'target="_blank" rel="noopener">Tutorial do PyTorch, “Export a PyTorch model to ONNX”</a> e <a '
              'href="https://onnxruntime.ai/docs/" target="_blank" rel="noopener">Documentação do ONNX '
              'Runtime</a>.</i></p>',
              rot='Teoria · documentação do ONNX e do PyTorch'),
        nota("O caminho", [
            ("<code>torch.onnx.export(modelo, exemplo, \"m.onnx\")</code>", "exportar", "Grava o grafo e os pesos."),
            ("<code>dynamic_axes</code>", "tamanho variável", "Permite lotes de tamanhos diferentes."),
            ("<code>onnxruntime.InferenceSession(\"m.onnx\")</code>", "rodar", "Inferência rápida em CPU, GPU e celulares."),
            ("<code>np.allclose(saida_pt, saida_onnx, atol=1e-4)</code>", "conferir", "As saídas precisam bater."),
        ]),
        lab("Exportar e conferir", '''
import numpy as np, torch, onnxruntime as ort

modelo.eval()
exemplo = torch.randn(1, 3, 224, 224)
torch.onnx.export(modelo, exemplo, "modelo.onnx", input_names=["x"], output_names=["y"],
                  dynamic_axes={"x": {0: "lote"}, "y": {0: "lote"}})

sessao = ort.InferenceSession("modelo.onnx")
saida_onnx = sessao.run(None, {"x": exemplo.numpy()})[0]
saida_pt = modelo(exemplo).detach().numpy()
print("iguais:", np.allclose(saida_pt, saida_onnx, atol=1e-4))
''', corpo="<p>Rode no Colab (<code>pip install onnx onnxruntime</code>) com qualquer modelo treinado:</p>", exps=["Meça o tempo de 100 inferências no PyTorch e no ONNX Runtime na CPU."]),
        cod("Conferindo a exportação", "Escreva <code>conferir(a, b, tol)</code> que devolve a maior diferença absoluta entre as saídas e se ela está dentro da tolerância.",
            '''
import numpy as np

def conferir(a, b, tol=1e-4):
    return 0.0, True

pt = np.array([[0.1234567, 2.5], [1.0, -3.2]])
onnx = np.array([[0.1234571, 2.5], [1.0, -3.2000001]])
print(conferir(pt, onnx))
''',
            [("Dentro da tolerância", "import numpy as np\nd, ok = conferir(pt, onnx)\nassert ok and d < 1e-6"), ("Fora da tolerância", "import numpy as np\nd, ok = conferir(np.array([1.0]), np.array([1.1]))\nassert not ok and abs(d - 0.1) < 1e-9")],
            '''
import numpy as np

def conferir(a, b, tol=1e-4):
    d = float(np.abs(a - b).max())
    return d, d <= tol

pt = np.array([[0.1234567, 2.5], [1.0, -3.2]])
onnx = np.array([[0.1234571, 2.5], [1.0, -3.2000001]])
print(conferir(pt, onnx))
''', ["<code>np.abs(a - b).max()</code>"]),
        erros([("Exportar em modo de treino.", "Dropout e BatchNorm saem errados. Chame <code>eval()</code> antes."), ("Esquecer eixos dinâmicos.", "O modelo só aceita o tamanho de lote do exemplo."), ("Operações não suportadas.", "Algumas camadas exóticas não exportam; atualize o <code>opset</code> ou simplifique.")]),
        ponte("Modelos em todo lugar", "<p>Detectores rodando em câmeras, classificadores em navegadores, modelos de embeddings em servidores sem GPU: ONNX e formatos parecidos (GGUF para LLMs locais, TensorRT para GPUs NVIDIA) levam o modelo do notebook para onde ele é usado.</p>"),
        quiz([
            ("Para que serve o ONNX?", ["Treinar modelos.", "Rodar o mesmo modelo em plataformas diferentes.", "Gerar dados."], 1, "Formato comum."),
            ("Antes de exportar, chame:", ["<code>model.train()</code>", "<code>model.eval()</code>", "<code>backward()</code>"], 1, "Comportamento de inferência."),
            ("Diferenças de 1e-6 entre saídas são:", ["Um bug grave.", "Normais (arredondamento).", "Impossíveis."], 1, "Use tolerância."),
        ]),
    ],
    ["ONNX é o formato portátil dos modelos.", "Exporte em <code>eval()</code>, com eixos dinâmicos.", "Sempre compare as saídas."],
    "PyTorch Lightning.",
    livro=("D2L:chapter_builders-guide/read-write", "Seção 5.6, “Saving, Loading, and Pretrained Weights”, parte “Pickle and safetensors”", "Que risco o livro aponta ao carregar um arquivo pickle de terceiros?"))

AULAS["PyTorch Lightning"] = aula(
    20,
    "Depois de escrever o loop de treino dez vezes, você percebe que 80% dele é sempre igual: dispositivos, logs, checkpoints, precisão mista. O Lightning organiza isso: você escreve só o que é específico do seu modelo, e ele cuida do resto.",
    ["organizar um modelo num <code>LightningModule</code>;", "treinar com o <code>Trainer</code>;", "ganhar GPU, logs e checkpoints com uma linha."],
    ["Loop de treino, early stopping e mixed precision."],
    [
        chute("No Lightning, onde fica o <code>zero_grad()</code>, <code>backward()</code> e <code>step()</code>?", ["Você escreve em todo passo.", "O Trainer faz; você só devolve a perda em <code>training_step</code>.", "Não existem."], 1,
              ["É exatamente o que ele elimina.", "Isso! Você descreve o que é um passo de treino; o Trainer cuida da mecânica.", "Existem, escondidos."],
              "Menos código repetido, menos bugs."),
        texto('O mesmo código, em outro lugar',
              '<p>A documentação insiste num ponto: ao passar para o Lightning, o código <b>não é escondido, é '
              'organizado</b>. Um <code>LightningModule</code> continua sendo um <code>nn.Module</code>. As contas '
              'do seu modelo ficam iguais. O que sai da sua mão é o que se repete.</p>'
              + '<p><b>Para onde vai cada linha do loop que você já escreveu:</b></p><ul><li>calcular a perda de um '
              'lote: <code>training_step</code>;</li><li>criar o otimizador e o agendador: '
              '<code>configure_optimizers</code>;</li><li><code>zero_grad</code>, <code>backward</code>, '
              '<code>step</code>, <code>eval()</code>, <code>no_grad()</code> e <code>.to(device)</code>: o '
              '<code>Trainer</code> faz, e você apaga essas linhas.</li></ul><p>O exercício é uma versão mínima do '
              'segundo lado: o <code>treinar</code> recebe um <code>passo</code> sem saber o que há dentro '
              'dele.</p>'
              + '<p><b>O roteiro de depuração vira opção.</b> Os testes da aula sobre redes que não aprendem já vêm '
              'prontos:</p>'
              + py('import lightning as L\n\nL.Trainer(fast_dev_run=True)  # 1 lote de treino e 1 de validação: o código roda?\nL.Trainer(overfit_batches=1)  # sempre o mesmo lote: a perda chega perto de zero?\nL.Trainer(max_epochs=10)      # só então, o treino de verdade')
              + '<p>Antes de treinar, o Trainer também roda 2 lotes de validação. Assim, um erro no '
              '<code>validation_step</code> aparece em segundos, e não depois da primeira época. Se você imprimir '
              'algo ali, é por isso que aparece “cedo demais”.</p>'
              + '<p><b>Três padrões que surpreendem:</b></p><ul><li><b>O checkpoint automático é o da última '
              'época,</b> não o da melhor. Para guardar o melhor, acrescente o callback '
              '<code>ModelCheckpoint(monitor="acc_valid", mode="max")</code>. O <code>EarlyStopping</code> sozinho '
              'só decide quando parar.</li><li><b>O registro acontece a cada 50 passos.</b> Se a época tem menos '
              'lotes que isso, o gráfico de treino sai quase vazio. Mude com '
              '<code>log_every_n_steps</code>.</li><li><b><code>self.log</code> muda conforme o lugar.</b> No '
              'treino, registra o passo. Na validação, junta os lotes e registra a média da época.</li></ul>'
              + '<p><b>Modelo e dados separados.</b> A documentação sugere uma pergunta: alguém conseguiria usar seu '
              'arquivo no Trainer sem conhecer o que há dentro? Para isso, dê valores padrão claros no '
              '<code>__init__</code> e deixe os dados num <code>LightningDataModule</code>.</p>'
              + '<p><b>Quando não ajuda.</b> Uma GAN tem dois otimizadores que se alternam, e o loop comum não serve. '
              'O Lightning tem um modo de otimização manual para isso, em que você volta a escrever os passos. É '
              'mais um motivo para entender o loop antes.</p>'
              + '<p><i>Fontes: <a href="https://lightning.ai/docs/pytorch/stable/starter/introduction.html" '
              'target="_blank" rel="noopener">Documentação do Lightning, “Lightning in 15 minutes”</a>, <a '
              'href="https://lightning.ai/docs/pytorch/stable/common/lightning_module.html" target="_blank" '
              'rel="noopener">“LightningModule”</a>, <a '
              'href="https://lightning.ai/docs/pytorch/stable/common/trainer.html" target="_blank" '
              'rel="noopener">“Trainer”</a>, <a '
              'href="https://lightning.ai/docs/pytorch/stable/extensions/logging.html" target="_blank" '
              'rel="noopener">“Logging”</a> e <a '
              'href="https://lightning.ai/docs/pytorch/stable/starter/style_guide.html" target="_blank" '
              'rel="noopener">“Style guide”</a>.</i></p>',
              rot='Teoria · documentação do Lightning'),
        nota("As peças", [
            ("<code>training_step(self, batch, idx)</code>", "um passo", "Calcula e devolve a perda."),
            ("<code>validation_step</code>", "validação", "Registra métricas com <code>self.log</code>."),
            ("<code>configure_optimizers</code>", "otimizador", "Devolve o otimizador (e o agendador)."),
            ("<code>Trainer(max_epochs=10, accelerator=\"gpu\", precision=\"bf16-mixed\")</code>", "treinar", "GPU, precisão mista, checkpoints e early stopping por configuração."),
        ]),
        lab("Um LightningModule", '''
import lightning as L
import torch
from torch import nn

class Classificador(L.LightningModule):
    def __init__(self):
        super().__init__()
        self.rede = nn.Sequential(nn.Flatten(), nn.Linear(784, 128), nn.ReLU(), nn.Linear(128, 10))
    def training_step(self, batch, idx):
        x, y = batch
        perda = nn.functional.cross_entropy(self.rede(x), y)
        self.log("perda_treino", perda)
        return perda
    def validation_step(self, batch, idx):
        x, y = batch
        self.log("acc_valid", (self.rede(x).argmax(1) == y).float().mean())
    def configure_optimizers(self):
        return torch.optim.AdamW(self.parameters(), lr=1e-3)

trainer = L.Trainer(max_epochs=5, accelerator="auto",
                    callbacks=[L.pytorch.callbacks.EarlyStopping("acc_valid", mode="max", patience=2)])
trainer.fit(Classificador(), treino_loader, valid_loader)
''', corpo="<p>Rode no Colab (<code>pip install lightning</code>) com os DataLoaders do MNIST:</p>", exps=["Acrescente <code>precision=\"16-mixed\"</code> no Trainer e compare o tempo."]),
        cod("Separando o que muda do que se repete", "Para fixar a ideia, implemente um “Trainer” mínimo: <code>treinar(passo, lotes, epocas)</code> chama <code>passo(lote)</code> para cada lote e devolve a perda média de cada época.",
            '''
def treinar(passo, lotes, epocas):
    historico = []
    return historico

# um "modelo" que fica melhor a cada chamada
estado = {"n": 0}
def passo(lote):
    estado["n"] += 1
    return sum(lote) / estado["n"]

print(treinar(passo, [[1, 1], [2, 2]], 3))
''',
            [("Uma média por época", "estado['n'] = 0\nh = treinar(passo, [[1, 1], [2, 2]], 3)\nassert len(h) == 3"), ("Valores corretos", "estado['n'] = 0\nh = treinar(passo, [[2], [2]], 2)\nassert h == [1.5, 0.5833333333333333] or [round(x, 6) for x in h] == [1.5, 0.583333], f'h = {h}'")],
            '''
def treinar(passo, lotes, epocas):
    historico = []
    for _ in range(epocas):
        perdas = [passo(lote) for lote in lotes]
        historico.append(sum(perdas) / len(perdas))
    return historico

estado = {"n": 0}
def passo(lote):
    estado["n"] += 1
    return sum(lote) / estado["n"]

print(treinar(passo, [[1, 1], [2, 2]], 3))
''', ["Para cada época, chame <code>passo</code> em todos os lotes e guarde a média."]),
        erros([("Usar Lightning sem entender o loop.", "Quando algo der errado, você não saberá o que ele está fazendo por baixo."), ("Lógica de dados misturada no modelo.", "Use <code>LightningDataModule</code> para os dados."), ("Esquecer <code>self.log</code>.", "Sem log, o early stopping não acha a métrica.")]),
        ponte("Frameworks de treino de LLMs", "<p>Para LLMs, há frameworks ainda mais especializados (Hugging Face Trainer e TRL, Accelerate, DeepSpeed, torchtune) que fazem a mesma separação: você define dados e modelo; eles cuidam de várias GPUs, precisão mista e checkpoints. Você vai usar o TRL para ajuste fino na Fase 5.</p>"),
        quiz([
            ("O que você escreve num <code>training_step</code>?", ["O loop inteiro.", "O cálculo da perda de um lote.", "O carregamento de dados."], 1, "O Trainer faz o resto."),
            ("Como ativar precisão mista no Lightning?", ["Reescrevendo o loop.", "Com o parâmetro <code>precision</code> do Trainer.", "Não é possível."], 1, "Configuração."),
            ("Qual a principal vantagem do Lightning?", ["Modelos mais precisos.", "Menos código repetido e menos bugs de infraestrutura.", "Não precisar de PyTorch."], 1, "Organização."),
        ]),
    ],
    ["Lightning separa o que é do modelo do que é infraestrutura.", "Você define passos e otimizador; o Trainer cuida do loop.", "GPU, logs, checkpoints e precisão mista por configuração."],
    "Fase 5: LLMs, começando por tokenização e embeddings.",
    livro=("D2L:chapter_linear-classification/softmax-regression-concise", "Seção 3.3, “Softmax Regression Implementation”, parte “The Classifier Class”", "Que métodos do treino o livro reaproveita entre modelos com essa classe?"))
