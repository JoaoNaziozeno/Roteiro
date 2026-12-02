# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 4 (Deep Learning), parte 2: de "Autoencoders" a "PyTorch Lightning".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
As contas aparecem em NumPy e Python puro; o que é próprio do PyTorch, do Keras, do TensorBoard, do ONNX e do
Lightning aparece com "versões de brinquedo" que imitam a ideia, e nas questões de conceito, com o código à mostra.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


SEM_CODIGO = set()

TREINO = {
    # ------------------------------------------------------------------ Autoencoders
    "Autoencoders": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.ones((16, 784))
            W_enc = np.ones((784, 32)) * 0.001
            W_dec = np.ones((32, 784)) * 0.001
            z = x @ W_enc
            x_rec = z @ W_dec
            print(z.shape, x_rec.shape)
         '''),
         "opcoes": ["(16, 32) (16, 784)", "(16, 784) (16, 32)", "(32, 784) (16, 784)", "(16, 32) (16, 32)"],
         "correta": 0,
         "porques": ["", "Está invertido: z é o gargalo (32) e a reconstrução volta a 784.", "z tem uma linha por exemplo: (16, 32).", "A reconstrução volta ao tamanho da entrada: 784."],
         "passos": ["z = (16, 784) @ (784, 32) = (16, 32).",
                    "x_rec = (16, 32) @ (32, 784) = (16, 784).",
                    "Sai <code>(16, 32) (16, 784)</code>."],
         "x": "O codificador comprime cada imagem de 784 valores em 32 (o gargalo, ou espaço latente); o decodificador tenta reconstruir os 784."},
        {"k": "saida", "pergunta": "Erro de reconstrução de dois exemplos. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([[1.0, 2.0], [5.0, -3.0]])
            x_rec = np.array([[1.1, 1.9], [1.0, 1.0]])
            erro = ((x - x_rec) ** 2).mean(axis=1)
            print([round(float(e), 2) for e in erro], int(erro.argmax()))
         '''),
         "opcoes": ["[0.01, 16.0] 1", "[0.01, 16.0] 0", "[16.0, 0.01] 0", "[0.1, 4.0] 1"],
         "correta": 0,
         "porques": ["", "O maior erro está na linha 1, e não na 0.", "Está invertido: a linha 0 foi bem reconstruída.", "Isso seria a média dos erros sem elevar ao quadrado."],
         "passos": ["Linha 0: (0.1² + 0.1²) / 2 = 0.01.",
                    "Linha 1: (4² + 4²) / 2 = 16.0.",
                    "O maior está no índice 1: <code>[0.01, 16.0] 1</code>."],
         "x": "Treinado só com dados normais, o autoencoder reconstrói bem o que é normal. Um exemplo estranho sai mal reconstruído, com erro alto: é o candidato a anomalia."},
        {"k": "saida", "pergunta": "O limite de alerta é o percentil 90 do erro em dados normais. O que aparece?",
         "codigo": c('''
            import numpy as np
            erros_normais = np.array([0.1, 0.2, 0.15, 0.3, 0.25, 0.12, 0.18, 0.22, 0.28, 0.2])
            limite = float(np.percentile(erros_normais, 90))
            novos = [0.05, 0.27, 0.9]
            print(round(limite, 3), [e > limite for e in novos])
         '''),
         "opcoes": ["0.282 [False, False, True]", "0.3 [False, False, True]", "0.282 [False, True, True]", "0.2 [False, True, True]"],
         "correta": 0,
         "porques": ["", "0.3 é o máximo, e não o percentil 90.", "0.27 não passa de 0.282.", "0.2 é a mediana; com ele, o 0.27 viraria alerta."],
         "passos": ["Ordenados, o percentil 90 fica entre 0.28 e 0.30: ≈ 0.282.",
                    "0.05 e 0.27 ficam abaixo; 0.9 passa.",
                    "Sai <code>0.282 [False, False, True]</code>."],
         "x": "Um jeito comum de escolher o limite: um percentil alto do erro de reconstrução em dados normais. Quem passa dele vira alerta."},
        {"k": "saida", "pergunta": "Pontos que vivem numa reta, codificados com um número só e reconstruídos. O que aparece?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 2.0], [2.0, 4.0], [-1.0, -2.0]])
            d = np.array([1.0, 2.0]) / np.sqrt(5)
            z = X @ d                 # codificar: 2 números viram 1
            X_rec = np.outer(z, d)    # decodificar
            print(z.shape, np.allclose(X, X_rec))
         '''),
         "opcoes": ["(3,) True", "(3, 2) True", "(3,) False", "(2,) True"],
         "correta": 0,
         "porques": ["", "z tem um número por ponto: (3,).", "Todos os pontos estão na reta: a reconstrução é exata.", "São 3 pontos, e não 2."],
         "passos": ["Cada ponto vira um número: z tem formato (3,).",
                    "Os pontos estão exatamente na direção d.",
                    "Reconstruir com z × d devolve os pontos: <code>(3,) True</code>."],
         "x": "Um número basta para guardar cada ponto da reta. Um autoencoder linear aprende exatamente essa projeção: a mesma do PCA."},
        {"k": "lacuna", "pergunta": "Quantas vezes o gargalo comprime a entrada? Complete.",
         "codigo": c('''
            entrada, gargalo = 784, 32
            print(entrada ____ gargalo)
         '''),
         "opcoes": ["/", "*", "-", "+"], "correta": 0, "saida": "24.5",
         "porques": ["", "Multiplicar não mede compressão.", "752 é quantos números a menos, e não quantas vezes.", "Somar não mede compressão."],
         "passos": ["Quantas vezes é divisão.",
                    "784 / 32.",
                    "Sai <code>24.5</code>."],
         "x": "O gargalo força a rede a guardar só o essencial: aqui, 24,5 vezes menos números. Se ele fosse do tamanho da entrada, a rede poderia só copiar."},
        {"k": "lacuna", "pergunta": "No autoencoder que remove ruído, complete o alvo do treino.",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            limpa = np.ones(4)
            ruidosa = limpa + rng.normal(0, 0.1, size=4)
            entrada, alvo = ruidosa, ____
            print(np.array_equal(alvo, limpa))
         '''),
         "opcoes": ["limpa", "ruidosa", "entrada", "None"], "correta": 0, "saida": "True",
         "porques": ["", "Com o alvo sujo, a rede aprende a manter o ruído.", "<code>entrada</code> ainda não existe nessa linha: NameError.", "None não é a imagem limpa."],
         "passos": ["A entrada é a versão com ruído.",
                    "O alvo é a versão limpa.",
                    "Sai <code>True</code>."],
         "x": "A entrada é a versão suja; o alvo, a limpa. Assim a rede aprende a tirar o ruído."},
        {"k": "erro", "pergunta": "A perda do autoencoder compara a reconstrução com a própria entrada. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0, 3.0])
            x_rec = np.array([1.0, 2.0, 2.0])
            rotulo = np.array([0.0, 0.0, 1.0])
            perda = np.mean((x_rec - rotulo) ** 2)
            print(round(float(perda), 3))
         '''),
         "linha": 5, "correcao": "perda = np.mean((x_rec - x) ** 2)", "saida": "0.333",
         "passos": ["Na linha 5, compara com um rótulo: (1 + 4 + 1) / 3 = 2.0.",
                    "O alvo do autoencoder é a própria entrada x.",
                    "Só o último difere em 1: 1 / 3 ≈ <code>0.333</code>."],
         "x": "O autoencoder não precisa de rótulos: o alvo é a própria entrada. Por isso ele aprende sem ninguém anotar os dados."},
        {"k": "erro", "pergunta": "A reconstrução precisa ter o mesmo formato da entrada. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x = np.ones((8, 784))
            W_enc = np.ones((784, 32))
            W_dec = np.ones((32, 32))
            x_rec = (x @ W_enc) @ W_dec
            print(x_rec.shape == x.shape)
         '''),
         "linha": 4, "correcao": "W_dec = np.ones((32, 784))", "saida": "True",
         "passos": ["Na linha 4, o decodificador sai com 32 colunas, e não 784.",
                    "Ele precisa voltar ao tamanho original: (32, 784).",
                    "Aí (8, 784) == (8, 784): <code>True</code>."],
         "x": "O decodificador espelha o codificador: sai do gargalo (32) e volta ao tamanho original (784)."},
        {"k": "conceito", "pergunta": "O que fica no gargalo de um autoencoder?",
         "opcoes": ["Uma representação comprimida (o código latente) com o essencial da entrada", "Uma cópia exata da entrada", "O rótulo da classe", "Os pesos do decodificador"],
         "correta": 0,
         "porques": ["", "O gargalo é menor que a entrada: não cabe uma cópia.", "O autoencoder não usa rótulos.", "Os pesos ficam nas camadas, e não no gargalo."],
         "passos": ["O gargalo tem poucos números.",
                    "A rede aprende a guardar ali só o essencial para reconstruir."],
         "x": "Espaços latentes como esse são a base da IA generativa de imagens: a difusão latente trabalha neles."},
        {"k": "conceito", "pergunta": "Para detectar fraudes com um autoencoder, com quais dados treinar?",
         "opcoes": ["Só com transações normais: as fraudes aparecem com erro de reconstrução alto", "Só com fraudes", "Metade de cada", "Com dados aleatórios"],
         "correta": 0,
         "porques": ["", "Treinado com fraudes, ele reconstruiria fraudes.", "Com metade de cada, as fraudes também ficam bem reconstruídas.", "Dados aleatórios não ensinam o que é normal."],
         "passos": ["O autoencoder aprende a reconstruir o que viu.",
                    "Treinado só com o normal, a fraude sai mal reconstruída."],
         "x": "Se ele aprender a reconstruir fraudes também, elas deixam de se destacar."},
    ],

    # ------------------------------------------------------------------ GANs
    "GANs": [
        {"k": "saida", "pergunta": "Perda do discriminador: nota 0,9 para uma imagem real e 0,2 para uma falsa. O que aparece?",
         "codigo": c('''
            import math
            d_real, d_falso = 0.9, 0.2
            perda_d = -math.log(d_real) - math.log(1 - d_falso)
            print(round(perda_d, 3))
         '''),
         "opcoes": ["0.329", "1.715", "0.105", "0.5"],
         "correta": 0,
         "porques": ["", "1.715 usaria log(0.2), e não log(1 − 0.2).", "0.105 é só a parte do real.", "0.5 não vem da conta."],
         "passos": ["Real: −ln(0.9) ≈ 0.105.",
                    "Falso: −ln(1 − 0.2) = −ln(0.8) ≈ 0.223.",
                    "Soma: <code>0.329</code>."],
         "x": "O discriminador quer nota alta para o real (alvo 1) e baixa para o falso (alvo 0). É a entropia cruzada binária com esses alvos."},
        {"k": "saida", "pergunta": "A perda do gerador para três notas que o discriminador deu às falsificações. O que aparece?",
         "codigo": c('''
            import math
            for d_falso in [0.1, 0.5, 0.9]:
                print(d_falso, round(-math.log(d_falso), 3))
         '''),
         "opcoes": ["0.1 2.303\n0.5 0.693\n0.9 0.105", "0.1 0.105\n0.5 0.693\n0.9 2.303", "0.1 0.1\n0.5 0.5\n0.9 0.9", "0.1 2.303\n0.5 2.303\n0.9 2.303"],
         "correta": 0,
         "porques": ["", "Está invertido: nota baixa dá perda alta.", "Faltou o −log.", "Cada nota dá uma perda diferente."],
         "passos": ["−ln(0.1) ≈ 2.303.",
                    "−ln(0.5) ≈ 0.693.",
                    "−ln(0.9) ≈ 0.105."],
         "x": "O gerador usa o alvo oposto: quer que o falso seja chamado de real. Quanto mais ele engana o discriminador (nota perto de 1), menor a sua perda."},
        {"k": "saida", "pergunta": "No equilíbrio, o discriminador já não distingue o real do falso e dá 0,5 para tudo. Qual é a perda dele?",
         "codigo": c('''
            import math
            d = 0.5
            perda_d = -math.log(d) - math.log(1 - d)
            print(round(perda_d, 3))
         '''),
         "opcoes": ["1.386", "0.0", "0.693", "0.5"],
         "correta": 0,
         "porques": ["", "Chutar não dá perda zero.", "0.693 é só um dos dois termos.", "0.5 é a nota, e não a perda."],
         "passos": ["−ln(0.5) ≈ 0.693.",
                    "Os dois termos são iguais: 0.693 + 0.693.",
                    "Sai <code>1.386</code>."],
         "x": "Com nota 0,5 em tudo, a perda é 2 × ln 2: o discriminador está chutando. É o ponto em que o gerador vence: as falsificações ficam indistinguíveis."},
        {"k": "saida", "pergunta": "Um gerador de dígitos, depois de treinado, produz estas 8 amostras. Quantos dígitos diferentes aparecem, e que fração é o mais repetido?",
         "codigo": c('''
            amostras = [7, 7, 7, 1, 7, 7, 7, 7]
            print(len(set(amostras)), max(amostras.count(a) for a in set(amostras)) / len(amostras))
         '''),
         "opcoes": ["2 0.875", "8 0.125", "2 0.125", "1 1.0"],
         "correta": 0,
         "porques": ["", "Só há 2 dígitos diferentes.", "O mais repetido é o 7: 7 de 8.", "O 1 também aparece."],
         "passos": ["Dígitos distintos: 7 e 1 = 2.",
                    "O 7 aparece 7 vezes.",
                    "7 / 8 = <code>0.875</code>."],
         "x": "O gerador achou um dígito que engana o discriminador e só produz esse: é o colapso de modo. Qualidade alta, variedade nenhuma."},
        {"k": "lacuna", "pergunta": "Complete o alvo do discriminador para as falsificações.",
         "codigo": c('''
            alvos = {"real": 1, "falso": ____}
            print(alvos)
         '''),
         "opcoes": ["0", "1", "0.5", "-1"], "correta": 0, "saida": "{'real': 1, 'falso': 0}",
         "porques": ["", "1 é o alvo do real.", "0.5 é a nota de quem não sabe.", "Os alvos são 0 e 1."],
         "passos": ["O discriminador deve dar 1 para o real.",
                    "E 0 para o falso.",
                    "Sai <code>{'real': 1, 'falso': 0}</code>."],
         "x": "No passo do discriminador, real = 1 e falso = 0. No passo do gerador, o falso passa a ter alvo 1: são alvos opostos."},
        {"k": "lacuna", "pergunta": "O gerador transforma ruído em imagem. Complete o sorteio do ruído (16 vetores de 100 números).",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            z = rng.____(size=(16, 100))
            print(z.shape)
         '''),
         "opcoes": ["normal", "integers", "choice", "shuffle"], "correta": 0, "saida": "(16, 100)",
         "porques": ["", "<code>integers</code> precisa do limite: TypeError.", "<code>choice</code> precisa de uma lista: TypeError.", "<code>shuffle</code> precisa de um array: TypeError."],
         "passos": ["<code>normal</code> sorteia números da curva normal.",
                    "16 vetores de 100.",
                    "Sai <code>(16, 100)</code>."],
         "x": "Cada vetor de ruído vira uma amostra diferente. Mudar o z muda a imagem gerada."},
        {"k": "erro", "pergunta": "No passo do gerador, as falsificações são avaliadas com o alvo de \"real\". Em qual linha está o erro?",
         "codigo": c('''
            import math
            d_falso = 0.2
            alvo = 0
            perda_g = -math.log(d_falso) if alvo == 1 else -math.log(1 - d_falso)
            print(round(perda_g, 3))
         '''),
         "linha": 3, "correcao": "alvo = 1", "saida": "1.609",
         "passos": ["Na linha 3, alvo 0: −ln(1 − 0.2) ≈ 0.223.",
                    "O gerador quer que o falso seja chamado de real: alvo 1.",
                    "−ln(0.2) ≈ <code>1.609</code>."],
         "x": "Com alvo 0, o gerador aprenderia a ser descoberto. O alvo dele é 1: enganar o discriminador."},
        {"k": "erro", "pergunta": "As imagens reais foram normalizadas entre −1 e 1, e a saída do gerador precisa cobrir essa faixa, inclusive os negativos. Em qual linha está o erro?",
         "codigo": c('''
            import math
            ruido = [0.5, -2.0, 3.0]
            pixels = [1 / (1 + math.exp(-v)) for v in ruido]
            print(min(pixels) < 0)
         '''),
         "linha": 3, "correcao": "pixels = [math.tanh(v) for v in ruido]", "saida": "True",
         "passos": ["Na linha 3, a sigmoide só vai de 0 a 1: nenhum negativo.",
                    "A tanh vai de −1 a 1.",
                    "tanh(−2) ≈ −0.96: <code>True</code>."],
         "x": "A sigmoide só vai de 0 a 1; a tanh vai de −1 a 1. Se as faixas não batem, o discriminador separa real e falso só pela escala."},
        {"k": "conceito", "pergunta": "Qual o papel do discriminador numa GAN?",
         "opcoes": ["Dizer se uma amostra é real ou gerada, dando ao gerador o sinal para melhorar", "Gerar as imagens", "Rotular os dados de treino", "Comprimir as imagens"],
         "correta": 0,
         "porques": ["", "Quem gera é o gerador.", "Os dados não precisam de rótulos de classe.", "Comprimir é o autoencoder."],
         "passos": ["O discriminador julga: real ou gerado.",
                    "Os erros dele mostram ao gerador como melhorar."],
         "x": "Os dois treinam juntos, num jogo: o discriminador aprende a desconfiar, e o gerador, a enganar."},
        {"k": "conceito", "pergunta": "Por que os modelos de difusão ocuparam boa parte do espaço das GANs?",
         "opcoes": ["O treino da difusão é mais estável e cobre melhor a variedade dos dados", "Porque as GANs não geram imagens", "Porque a difusão não precisa de dados", "Porque a difusão gera em uma única passada"],
         "correta": 0,
         "porques": ["", "As GANs geram imagens, sim.", "A difusão precisa de muitos dados.", "Quem gera em uma passada é a GAN."],
         "passos": ["O jogo entre as duas redes da GAN é instável.",
                    "A difusão treina com um MSE simples e cobre melhor a variedade."],
         "x": "As GANs geram rápido (uma passada só), mas o jogo entre as duas redes é instável e propenso ao colapso de modo."},
    ],

    # ------------------------------------------------------------------ Difusão
    "Modelos de difusão (noção)": [
        {"k": "saida", "pergunta": "O processo direto mistura a imagem com ruído. Com ᾱ indo de 1 a 0, o que aparece?",
         "codigo": c('''
            import math
            x0, ruido = 1.0, 0.5
            for alfa_barra in [1.0, 0.5, 0.0]:
                xt = math.sqrt(alfa_barra) * x0 + math.sqrt(1 - alfa_barra) * ruido
                print(alfa_barra, round(xt, 3))
         '''),
         "opcoes": ["1.0 1.0\n0.5 1.061\n0.0 0.5", "1.0 0.5\n0.5 1.061\n0.0 1.0", "1.0 1.0\n0.5 0.75\n0.0 0.5", "1.0 1.0\n0.5 1.061\n0.0 0.0"],
         "correta": 0,
         "porques": ["", "Está invertido: com ᾱ = 1 é só a imagem.", "Faltou a raiz: √0.5 ≈ 0.707.", "Com ᾱ = 0, sobra só o ruído: 0.5."],
         "passos": ["ᾱ = 1: só a imagem, 1.0.",
                    "ᾱ = 0.5: 0.707 × 1 + 0.707 × 0.5 ≈ 1.061.",
                    "ᾱ = 0: só o ruído, 0.5."],
         "x": "No começo (ᾱ = 1) é só a imagem; no fim (ᾱ = 0), só ruído. A fórmula pula direto para qualquer passo, sem simular os anteriores."},
        {"k": "saida", "pergunta": "No treino, a rede recebe a imagem com ruído e tenta adivinhar o ruído que foi somado. Qual é a perda?",
         "codigo": c('''
            import numpy as np
            ruido_verdadeiro = np.array([0.5, -1.0, 0.2])
            ruido_previsto = np.array([0.4, -0.8, 0.2])
            print(round(float(np.mean((ruido_previsto - ruido_verdadeiro) ** 2)), 4))
         '''),
         "opcoes": ["0.0167", "0.05", "0.3", "0.1291"],
         "correta": 0,
         "porques": ["", "0.05 é a soma; falta dividir por 3.", "0.3 é a soma dos erros sem o quadrado.", "0.1291 é a raiz do MSE."],
         "passos": ["Erros: −0.1, 0.2 e 0.",
                    "Quadrados: 0.01 + 0.04 + 0 = 0.05.",
                    "÷ 3 ≈ <code>0.0167</code>."],
         "x": "A perda da difusão é um MSE simples entre o ruído sorteado e o ruído previsto. Sabendo o ruído, dá para removê-lo."},
        {"k": "saida", "pergunta": "Se a rede acertar o ruído, dá para estimar a imagem original. O que aparece?",
         "codigo": c('''
            import math
            alfa_barra, x0, ruido = 0.25, 2.0, 1.0
            xt = math.sqrt(alfa_barra) * x0 + math.sqrt(1 - alfa_barra) * ruido
            x0_estimado = (xt - math.sqrt(1 - alfa_barra) * ruido) / math.sqrt(alfa_barra)
            print(round(xt, 3), round(x0_estimado, 3))
         '''),
         "opcoes": ["1.866 2.0", "1.866 1.866", "2.0 1.866", "1.5 2.0"],
         "correta": 0,
         "porques": ["", "Removendo o ruído, volta a x0 = 2.", "xt é a mistura, e não 2.", "A mistura é √0.25 × 2 + √0.75 × 1 = 1.866."],
         "passos": ["xt = 0.5 × 2 + 0.866 × 1 = 1.866.",
                    "Tirando o ruído: 1.866 − 0.866 = 1.0.",
                    "÷ 0.5 = <code>2.0</code>."],
         "x": "Prever o ruído equivale a prever a imagem limpa: basta inverter a mistura. Na geração, isso é feito aos poucos, passo a passo."},
        {"k": "saida", "pergunta": "Difusão latente: em vez dos pixels de uma imagem 512×512×3, trabalha num latente 64×64×4. Quantos números cada um tem, e quantas vezes o latente é menor?",
         "codigo": c('''
            pixels = 512 * 512 * 3
            latente = 64 * 64 * 4
            print(pixels, latente, pixels // latente)
         '''),
         "opcoes": ["786432 16384 48", "786432 16384 8", "262144 4096 64", "786432 65536 12"],
         "correta": 0,
         "porques": ["", "8 é só a razão dos lados.", "Faltaram os canais (3 e 4).", "64 × 64 × 4 = 16384."],
         "passos": ["Pixels: 512 × 512 × 3 = 786432.",
                    "Latente: 64 × 64 × 4 = 16384.",
                    "786432 // 16384 = 48."],
         "x": "Um autoencoder comprime a imagem num latente 48 vezes menor; a difusão roda ali, e o decodificador volta aos pixels no fim. É a ideia do Stable Diffusion."},
        {"k": "lacuna", "pergunta": "A geração vai do passo mais ruidoso até o mais limpo. Complete a ordem dos passos.",
         "codigo": c('''
            passos = 4
            ordem = list(range(passos))[::____]
            print(ordem)
         '''),
         "opcoes": ["-1", "1", "2", "-2"], "correta": 0, "saida": "[3, 2, 1, 0]",
         "porques": ["", "Passo 1 mantém a ordem crescente.", "Passo 2 pula de 2 em 2.", "−2 inverte pulando."],
         "passos": ["<code>[::-1]</code> inverte a lista.",
                    "Do mais ruidoso (3) ao mais limpo (0).",
                    "Sai <code>[3, 2, 1, 0]</code>."],
         "x": "A geração começa do ruído puro (o último passo) e remove um pouco de ruído por vez, até a imagem limpa."},
        {"k": "lacuna", "pergunta": "Na difusão guiada por texto, a previsão é empurrada na direção que o texto indica. Complete.",
         "codigo": c('''
            sem_texto, com_texto, w = 0.2, 0.5, 7.5
            guiado = sem_texto + w * (com_texto ____ sem_texto)
            print(round(guiado, 2))
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "2.45",
         "porques": ["", "Somar não dá a direção: 5.45.", "Multiplicar dá 0.95.", "Dividir dá 18.95."],
         "passos": ["Direção do texto: 0.5 − 0.2 = 0.3.",
                    "× 7.5 = 2.25.",
                    "0.2 + 2.25 = <code>2.45</code>."],
         "x": "A orientação compara a previsão com e sem o texto e exagera a diferença (w = 7,5 é um valor comum). Quanto maior o w, mais fiel ao texto e menos variado."},
        {"k": "erro", "pergunta": "A mistura deveria manter a variância em 1 em todos os passos. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            x0 = rng.normal(size=100_000)
            ruido = rng.normal(size=100_000)
            ab = 0.5
            xt = ab * x0 + (1 - ab) * ruido
            print(round(float(xt.var()), 1))
         '''),
         "linha": 6, "correcao": "xt = np.sqrt(ab) * x0 + np.sqrt(1 - ab) * ruido", "saida": "1.0",
         "passos": ["Na linha 6, os pesos sem raiz dão variância 0.25 + 0.25 = 0.5.",
                    "Com raízes: 0.5 + 0.5 = 1.",
                    "Sai <code>1.0</code>."],
         "x": "Os pesos são raízes: √ᾱ e √(1 − ᾱ). Assim as variâncias somam ᾱ + (1 − ᾱ) = 1, e a escala não muda ao longo dos passos."},
        {"k": "erro", "pergunta": "A rede deveria aprender a prever o ruído que foi somado. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x0 = np.array([1.0, -1.0])
            ruido = np.array([0.3, 0.1])
            xt = 0.8 * x0 + 0.6 * ruido
            alvo = xt
            print(alvo)
         '''),
         "linha": 5, "correcao": "alvo = ruido", "saida": "[0.3 0.1]",
         "passos": ["Na linha 5, o alvo é a própria entrada: a rede só copiaria.",
                    "O alvo é o ruído somado.",
                    "Sai <code>[0.3 0.1]</code>."],
         "x": "Com a própria entrada como alvo, a rede só aprende a copiar. O alvo é o ruído: é dele que a geração precisa para limpar a imagem."},
        {"k": "conceito", "pergunta": "Como uma imagem nova é gerada num modelo de difusão?",
         "opcoes": ["Partindo de ruído puro e removendo um pouco de ruído a cada passo", "Copiando uma imagem do treino", "Em uma única passada, como numa GAN", "Colando pedaços de imagens do treino"],
         "correta": 0,
         "porques": ["", "Ela não copia: parte do ruído.", "Uma passada só é a GAN.", "Não cola pedaços."],
         "passos": ["Começa com ruído puro.",
                    "A cada passo, a rede estima o ruído e tira uma parte."],
         "x": "Cada passo é uma passada pela rede, que estima o ruído e tira uma parte dele. O texto guia cada passo."},
        {"k": "conceito", "pergunta": "Por que gerar com difusão é mais lento que com uma GAN?",
         "opcoes": ["São dezenas de passos de remoção de ruído, cada um uma passada pela rede", "Porque a difusão só roda em CPU", "Porque precisa de rótulos", "Não é mais lento"],
         "correta": 0,
         "porques": ["", "A difusão roda em GPU.", "Não precisa de rótulos.", "É mais lento: são muitas passadas."],
         "passos": ["Cada passo de limpeza é uma passada pela rede.",
                    "São dezenas de passos; a GAN faz uma."],
         "x": "Amostradores mais espertos reduziram de 1000 para umas 20 a 50 passadas, mas ainda são várias. A GAN gera em uma."},
    ],

    # ------------------------------------------------------------------ Grafos
    "Redes de grafos (noção)": [
        {"k": "saida", "pergunta": "Uma linha 0–1–2–3 como grafo. Somando cada linha da matriz de adjacência, o que aparece?",
         "codigo": c('''
            import numpy as np
            arestas = [(0, 1), (1, 2), (2, 3)]
            A = np.zeros((4, 4), dtype=int)
            for i, j in arestas:
                A[i, j] = A[j, i] = 1
            print(A.sum(axis=1))
         '''),
         "opcoes": ["[1 2 2 1]", "[1 1 1 0]", "[2 2 2 2]", "[0 1 2 3]"],
         "correta": 0,
         "porques": ["", "Isso contaria a ligação de um lado só.", "As pontas têm 1 vizinho.", "Isso são os índices dos nós."],
         "passos": ["Pontas 0 e 3: 1 vizinho.",
                    "Nós 1 e 2: 2 vizinhos.",
                    "Sai <code>[1 2 2 1]</code>."],
         "x": "A[i, j] = 1 quando há ligação. A soma da linha é o grau do nó: quantos vizinhos ele tem."},
        {"k": "saida", "pergunta": "Uma camada de troca de mensagens: cada nó soma os valores dos vizinhos. O que aparece?",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
            h = np.array([1.0, 10.0, 100.0])
            print((A @ h).tolist())
         '''),
         "opcoes": ["[10.0, 101.0, 10.0]", "[1.0, 10.0, 100.0]", "[11.0, 111.0, 110.0]", "[10.0, 100.0, 10.0]"],
         "correta": 0,
         "porques": ["", "Esses são os valores, sem trocar mensagens.", "Isso incluiria o próprio valor.", "O nó 1 recebe dos dois vizinhos: 1 + 100."],
         "passos": ["Nó 0: vizinho 1 → 10.",
                    "Nó 1: vizinhos 0 e 2 → 1 + 100 = 101.",
                    "Nó 2: vizinho 1 → 10."],
         "x": "A @ h faz cada nó juntar as mensagens dos vizinhos. Uma GNN depois combina isso com o próprio valor e aplica pesos e ativação."},
        {"k": "saida", "pergunta": "A informação parte do nó 0 numa linha 0–1–2–3. Depois de cada camada, quais nós já a receberam?",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]])
            h = np.array([1.0, 0.0, 0.0, 0.0])
            for camada in range(1, 4):
                h = h + A @ h
                print(camada, (h > 0).astype(int).tolist())
         '''),
         "opcoes": ["1 [1, 1, 0, 0]\n2 [1, 1, 1, 0]\n3 [1, 1, 1, 1]", "1 [1, 1, 1, 1]\n2 [1, 1, 1, 1]\n3 [1, 1, 1, 1]", "1 [0, 1, 0, 0]\n2 [0, 0, 1, 0]\n3 [0, 0, 0, 1]", "1 [1, 0, 0, 0]\n2 [1, 1, 0, 0]\n3 [1, 1, 1, 0]"],
         "correta": 0,
         "porques": ["", "Uma camada só alcança 1 salto.", "O h soma o próprio valor: o nó 0 continua marcado.", "A primeira camada já alcança o nó 1."],
         "passos": ["Camada 1: o nó 0 passa para o 1.",
                    "Camada 2: chega ao 2.",
                    "Camada 3: chega ao 3."],
         "x": "Cada camada amplia o alcance em um salto: com k camadas, um nó enxerga a vizinhança até k ligações de distância."},
        {"k": "saida", "pergunta": "Agregando pela média dos vizinhos (dividindo pelo grau). O que aparece?",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]])
            h = np.array([3.0, 6.0, 12.0])
            grau = A.sum(axis=1)
            print((A @ h / grau).tolist())
         '''),
         "opcoes": ["[9.0, 3.0, 3.0]", "[18.0, 3.0, 3.0]", "[7.0, 7.0, 7.0]", "[3.0, 6.0, 12.0]"],
         "correta": 0,
         "porques": ["", "18 é a soma; a média divide por 2.", "Cada nó tira a média dos seus vizinhos, e não de todos.", "Esses são os valores originais."],
         "passos": ["Nó 0: vizinhos 1 e 2, (6 + 12) / 2 = 9.",
                    "Nó 1: vizinho 0 → 3.",
                    "Nó 2: vizinho 0 → 3."],
         "x": "Com a soma, nós com muitos vizinhos recebem valores enormes; a média mantém a escala. Normalizar pelo grau é a base da GCN."},
        {"k": "lacuna", "pergunta": "Numa amizade, a ligação vale para os dois lados. Complete para a matriz ficar simétrica.",
         "codigo": c('''
            import numpy as np
            A = np.zeros((3, 3), dtype=int)
            for i, j in [(0, 1), (1, 2)]:
                A[i, j] = 1
                A[j, i] = ____
            print((A == A.T).all())
         '''),
         "opcoes": ["1", "0", "2", "-1"], "correta": 0, "saida": "True",
         "porques": ["", "Com 0, o outro lado fica sem ligação.", "2 não é igual a 1.", "−1 não é igual a 1."],
         "passos": ["Simétrica é A[i, j] = A[j, i].",
                    "O outro lado também recebe 1.",
                    "Sai <code>True</code>."],
         "x": "Em grafos não direcionados, A[i, j] = A[j, i]. Em grafos direcionados (quem segue quem), a matriz pode não ser simétrica."},
        {"k": "lacuna", "pergunta": "Cada nó combina o próprio valor com a soma dos vizinhos. Complete.",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1], [1, 0]])
            h = np.array([1.0, 2.0])
            print((h ____ A @ h).tolist())
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "[3.0, 3.0]",
         "porques": ["", "Subtrair não combina: [−1, 1].", "<code>h * A @ h</code> faz (h × A) @ h: [4, 1].", "<code>h / A</code> divide por zeros: inf."],
         "passos": ["A @ h = [2, 1].",
                    "h + [2, 1] = [3, 3].",
                    "Sai <code>[3.0, 3.0]</code>."],
         "x": "Sem o próprio valor, o nó esqueceria o que ele mesmo é. Na prática, soma-se a identidade: (A + I) @ h."},
        {"k": "erro", "pergunta": "O nó 2 está a dois saltos do nó 0 e precisa receber a informação dele. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
            h = np.array([1.0, 0.0, 0.0])
            camadas = 1
            for _ in range(camadas):
                h = h + A @ h
            print(bool(h[2] > 0))
         '''),
         "linha": 4, "correcao": "camadas = 2", "saida": "True",
         "passos": ["Na linha 4, uma camada leva a informação só ao nó 1.",
                    "O nó 2 está a 2 saltos.",
                    "Com 2 camadas: <code>True</code>."],
         "x": "Uma camada só alcança os vizinhos diretos. Para dois saltos, duas camadas."},
        {"k": "erro", "pergunta": "O nó 2 não tem vizinhos, e a média deveria dar 0 para ele, e não nan. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            A = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
            h = np.array([2.0, 4.0, 6.0])
            grau = A.sum(axis=1)
            media = A @ h / grau
            print(media.tolist())
         '''),
         "linha": 4, "correcao": "grau = np.maximum(A.sum(axis=1), 1)", "saida": "[4.0, 2.0, 0.0]",
         "passos": ["Na linha 4, o nó 2 tem grau 0: 0 / 0 = nan.",
                    "Com grau mínimo 1: 0 / 1 = 0.",
                    "Sai <code>[4.0, 2.0, 0.0]</code>."],
         "x": "Um nó isolado tem grau 0, e 0 ÷ 0 vira nan, que se espalha pelas camadas seguintes. Garanta grau mínimo 1 (ou some a identidade a A)."},
        {"k": "conceito", "pergunta": "Qual destes dados é naturalmente um grafo?",
         "opcoes": ["Uma rede de amizades: pessoas e quem conhece quem", "Uma planilha de vendas por mês", "Uma série de temperaturas", "Uma lista de preços"],
         "correta": 0,
         "porques": ["", "Vendas por mês são uma tabela.", "Temperaturas são uma série.", "Preços são uma lista."],
         "passos": ["Grafo é nós ligados entre si.",
                    "Pessoas (nós) e quem conhece quem (ligações)."],
         "x": "Moléculas (átomos e ligações), redes de transporte e transações entre contas também são grafos."},
        {"k": "conceito", "pergunta": "Se você renumerar os nós de um grafo, o que deve acontecer com o resultado de uma GNN?",
         "opcoes": ["Só a ordem muda: somar ou tirar a média dos vizinhos não depende da numeração", "Tudo muda", "A rede precisa ser treinada de novo", "Dá erro"],
         "correta": 0,
         "porques": ["", "Soma e média não dependem da ordem.", "Não precisa treinar de novo.", "Renumerar não gera erro."],
         "passos": ["Cada nó junta os vizinhos com soma ou média.",
                    "Essas contas dão o mesmo em qualquer ordem."],
         "x": "É por isso que se agrega com soma, média ou máximo: operações que não ligam para a ordem dos vizinhos."},
    ],

    # ------------------------------------------------------------------ YOLO
    "Detecção de objetos (YOLO)": [
        {"k": "saida", "pergunta": "IoU (interseção sobre união) de três pares de caixas (x1, y1, x2, y2). O que aparece?",
         "codigo": c('''
            def area(c):
                return (c[2] - c[0]) * (c[3] - c[1])

            def iou(a, b):
                largura = max(0, min(a[2], b[2]) - max(a[0], b[0]))
                altura = max(0, min(a[3], b[3]) - max(a[1], b[1]))
                inter = largura * altura
                return inter / (area(a) + area(b) - inter)

            print(round(iou((0, 0, 2, 2), (1, 1, 3, 3)), 3), iou((0, 0, 2, 2), (0, 0, 2, 2)), iou((0, 0, 1, 1), (5, 5, 6, 6)))
         '''),
         "opcoes": ["0.143 1.0 0.0", "0.25 1.0 0.0", "0.143 0.5 0.0", "0.25 2.0 0.0"],
         "correta": 0,
         "porques": ["", "0.25 divide a interseção só pela área de a, e não pela união.", "Caixas iguais dão 1.0: a união é a própria caixa.", "A união desconta a interseção: 1 / 7, e caixas iguais dão 1.0."],
         "passos": ["Caixas 2×2 deslocadas: a interseção é 1×1 = 1.",
                    "União: 4 + 4 − 1 = 7; 1 / 7 ≈ 0.143.",
                    "Iguais: 1.0. Sem tocar: 0.0."],
         "x": "IoU = área em comum ÷ área total coberta. 1 é a mesma caixa; 0, caixas que nem se tocam."},
        {"k": "saida", "pergunta": "Supressão de não máximos (NMS): da caixa mais confiante para a menos, descarta quem se sobrepõe demais (IoU ≥ 0,5) a uma já mantida. O que aparece?",
         "codigo": c('''
            caixas = [("a", 0.9), ("b", 0.8), ("c", 0.7)]
            sobreposicao = {("a", "b"): 0.8, ("a", "c"): 0.1, ("b", "c"): 0.2}

            def iou(p, q):
                return sobreposicao.get((p, q), sobreposicao.get((q, p), 0))

            mantidas = []
            for nome, conf in sorted(caixas, key=lambda c: c[1], reverse=True):
                if all(iou(nome, m) < 0.5 for m in mantidas):
                    mantidas.append(nome)
            print(mantidas)
         '''),
         "opcoes": ["['a', 'c']", "['a', 'b', 'c']", "['a']", "['b', 'c']"],
         "correta": 0,
         "porques": ["", "b se sobrepõe 0.8 com a: é descartada.", "c tem pouca sobreposição: fica.", "a é a mais confiante: entra primeiro."],
         "passos": ["a (0.9) entra primeiro.",
                    "b tem IoU 0.8 com a: descartada.",
                    "c tem IoU 0.1 com a: fica. Sai <code>['a', 'c']</code>."],
         "x": "a e b são o mesmo objeto detectado duas vezes (IoU 0,8): fica só a mais confiante. c é outro objeto e sobrevive."},
        {"k": "saida", "pergunta": "Cada detecção tem uma classe e uma confiança. Filtrando com limite 0,5, o que aparece?",
         "codigo": c('''
            deteccoes = [("pessoa", 0.92), ("cão", 0.35), ("carro", 0.61), ("pessoa", 0.18)]
            print([d for d in deteccoes if d[1] >= 0.5])
         '''),
         "opcoes": ["[('pessoa', 0.92), ('carro', 0.61)]", "[('pessoa', 0.92)]", "[('cão', 0.35), ('pessoa', 0.18)]", "[('pessoa', 0.92), ('carro', 0.61), ('cão', 0.35)]"],
         "correta": 0,
         "porques": ["", "carro (0.61) também passa de 0.5.", "Esses são os que ficam abaixo de 0.5.", "cão (0.35) fica abaixo de 0.5."],
         "passos": ["≥ 0.5: pessoa 0.92 e carro 0.61.",
                    "cão 0.35 e pessoa 0.18 saem.",
                    "Sai <code>[('pessoa', 0.92), ('carro', 0.61)]</code>."],
         "x": "Antes do NMS, o detector descarta palpites fracos. Limite alto: menos alarmes falsos e mais objetos perdidos."},
        {"k": "saida", "pergunta": "O YOLO descreve a caixa pelo centro, largura e altura. Convertendo para os cantos (x1, y1, x2, y2), o que aparece?",
         "codigo": c('''
            cx, cy, w, h = 50, 40, 20, 10
            print(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
         '''),
         "opcoes": ["40.0 35.0 60.0 45.0", "50 40 70 50", "30.0 30.0 70.0 50.0", "40.0 35.0 20.0 10.0"],
         "correta": 0,
         "porques": ["", "Isso usaria o centro como canto.", "Isso usaria a largura e a altura inteiras, sem dividir por 2.", "x2 e y2 são cantos, e não a largura e a altura."],
         "passos": ["x1 = 50 − 10 = 40; y1 = 40 − 5 = 35.",
                    "x2 = 50 + 10 = 60; y2 = 40 + 5 = 45.",
                    "Sai <code>40.0 35.0 60.0 45.0</code>."],
         "x": "Os dois formatos convivem: centro e tamanho (YOLO) e cantos (muitas bibliotecas). Misturá-los é uma fonte clássica de caixas tortas."},
        {"k": "lacuna", "pergunta": "Complete a área da caixa (x1, y1, x2, y2).",
         "codigo": c('''
            x1, y1, x2, y2 = 10, 20, 50, 80
            print((x2 - x1) ____ (y2 - y1))
         '''),
         "opcoes": ["*", "+", "-", "/"], "correta": 0, "saida": "2400",
         "porques": ["", "Somar dá 100.", "Subtrair dá −20.", "Dividir dá 0.67."],
         "passos": ["Largura: 50 − 10 = 40.",
                    "Altura: 80 − 20 = 60.",
                    "40 × 60 = <code>2400</code>."],
         "x": "Largura × altura. Com as áreas das duas caixas e a da interseção, sai o IoU."},
        {"k": "lacuna", "pergunta": "O NMS começa pela caixa mais confiante. Complete a ordenação.",
         "codigo": c('''
            caixas = [("b", 0.8), ("a", 0.9), ("c", 0.7)]
            ordem = sorted(caixas, key=lambda c: c[1], reverse=____)
            print([n for n, _ in ordem])
         '''),
         "opcoes": ["True", "False", "None", "0"], "correta": 0, "saida": "['a', 'b', 'c']",
         "porques": ["", "False ordena do menor para o maior.", "None funciona como False.", "0 funciona como False."],
         "passos": ["A ordem é pela confiança, da maior para a menor.",
                    "<code>reverse=True</code>.",
                    "Sai <code>['a', 'b', 'c']</code>."],
         "x": "Começando pela mais confiante, cada objeto fica representado pela sua melhor caixa."},
        {"k": "erro", "pergunta": "Uma caixa comparada com ela mesma deveria ter IoU 1. Em qual linha está o erro?",
         "codigo": c('''
            def iou(a, b):
                largura = max(0, min(a[2], b[2]) - max(a[0], b[0]))
                altura = max(0, min(a[3], b[3]) - max(a[1], b[1]))
                inter = largura * altura
                soma = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1])
                return inter / soma

            print(iou((0, 0, 2, 2), (0, 0, 2, 2)))
         '''),
         "linha": 6, "correcao": "    return inter / (soma - inter)", "saida": "1.0",
         "passos": ["Na linha 6, a união conta a interseção duas vezes: 4 / 8 = 0.5.",
                    "União = soma − interseção = 4.",
                    "4 / 4 = <code>1.0</code>."],
         "x": "Sem subtrair a interseção, a área em comum conta duas vezes, e nem caixas idênticas chegam a 1."},
        {"k": "erro", "pergunta": "O NMS deveria descartar a caixa que repete o objeto de a (IoU 0,8) e manter a de outro objeto. Em qual linha está o erro?",
         "codigo": c('''
            caixas = [("a", 0.9), ("b", 0.8), ("c", 0.7)]
            iou_com_a = {"b": 0.8, "c": 0.1}
            mantidas = ["a"]
            for nome, _ in caixas[1:]:
                if iou_com_a[nome] > 0.5:
                    mantidas.append(nome)
            print(mantidas)
         '''),
         "linha": 5, "correcao": "    if iou_com_a[nome] < 0.5:", "saida": "['a', 'c']",
         "passos": ["Na linha 5, fica quem se sobrepõe muito: b.",
                    "Quem se sobrepõe muito é o mesmo objeto e sai.",
                    "Com <code>&lt; 0.5</code>: <code>['a', 'c']</code>."],
         "x": "Sobreposição alta com uma caixa já mantida indica o mesmo objeto: descarta. Baixa indica outro objeto: mantém."},
        {"k": "conceito", "pergunta": "Qual a diferença entre classificar e detectar?",
         "opcoes": ["Detectar diz o que há e onde: uma caixa, uma classe e uma confiança para cada objeto", "Detectar é só classificar mais rápido", "Classificar acha vários objetos na imagem", "Não há diferença"],
         "correta": 0,
         "porques": ["", "Detectar faz mais: diz onde está cada objeto.", "Classificar dá um rótulo para a imagem toda.", "Há diferença: a posição e vários objetos."],
         "passos": ["Classificar: um rótulo para a imagem.",
                    "Detectar: uma caixa, uma classe e uma confiança por objeto."],
         "x": "A classificação dá um rótulo para a imagem inteira; a detecção acha cada objeto, mesmo vários da mesma classe."},
        {"k": "conceito", "pergunta": "Que métrica resume a qualidade de um detector?",
         "opcoes": ["mAP: a média da precisão nas classes, com acerto definido por um limite de IoU", "Acurácia", "MSE das caixas", "Número de caixas por imagem"],
         "correta": 0,
         "porques": ["", "Acurácia não conta caixas nem posições.", "MSE das caixas ignora classe e confiança.", "Contar caixas não diz se elas estão certas."],
         "passos": ["Uma detecção conta como acerto se a caixa tiver IoU suficiente.",
                    "O mAP faz a média da precisão em todas as classes."],
         "x": "mAP@0.5 aceita a caixa com IoU de pelo menos 0,5; mAP@0.5:0.95 cobra caixas mais justas."},
    ],

    # ------------------------------------------------------------------ Segmentação
    "Segmentação de imagens": [
        {"k": "saida", "pergunta": "Máscaras de segmentação (1 = objeto). Interseção, IoU e Dice. O que aparece?",
         "codigo": c('''
            import numpy as np
            prev = np.array([[1, 1, 0], [0, 1, 0]])
            real = np.array([[1, 0, 0], [0, 1, 1]])
            inter = (prev & real).sum()
            iou = inter / (prev | real).sum()
            dice = 2 * inter / (prev.sum() + real.sum())
            print(inter, round(float(iou), 3), round(float(dice), 3))
         '''),
         "opcoes": ["2 0.5 0.667", "2 0.667 0.5", "3 0.5 0.667", "2 0.5 0.5"],
         "correta": 0,
         "porques": ["", "Está invertido: o IoU é 0.5 e o Dice, 0.667.", "Só 2 pixels estão marcados nas duas.", "O Dice é 2 × 2 / 6 = 0.667."],
         "passos": ["Interseção: 2 pixels. União: 4.",
                    "IoU = 2 / 4 = 0.5.",
                    "Dice = 2 × 2 / (3 + 3) ≈ 0.667."],
         "x": "Dice = 2 × interseção ÷ (soma dos dois tamanhos); IoU = interseção ÷ união. Os dois medem a sobreposição, e o Dice é sempre maior ou igual ao IoU."},
        {"k": "saida", "pergunta": "Um modelo que diz \"fundo\" para todos os pixels de uma imagem com um objeto pequeno. Acurácia de pixels e interseção. O que aparece?",
         "codigo": c('''
            import numpy as np
            real = np.zeros((10, 10), dtype=int)
            real[0, :5] = 1                       # um objeto pequeno: 5 pixels
            prev = np.zeros((10, 10), dtype=int)  # o modelo diz "fundo" em tudo
            acc = (prev == real).mean()
            inter = (prev & real).sum()
            print(float(acc), int(inter))
         '''),
         "opcoes": ["0.95 0", "0.05 0", "0.95 5", "1.0 0"],
         "correta": 0,
         "porques": ["", "0.05 é a fração do objeto, e não a acurácia.", "O modelo não marcou nenhum pixel: interseção 0.", "Os 5 pixels do objeto estão errados."],
         "passos": ["Acertos: os 95 pixels de fundo.",
                    "Acurácia: 95 / 100 = 0.95.",
                    "Interseção com o objeto: 0."],
         "x": "95% de acerto sem achar o objeto: com o fundo dominando, a acurácia de pixels engana. Dice e IoU olham para o objeto."},
        {"k": "saida", "pergunta": "Duas pessoas lado a lado. Quantos rótulos diferentes (sem contar o fundo) cada tipo de segmentação tem?",
         "codigo": c('''
            import numpy as np
            semantica = np.array([[1, 1, 0, 1, 1]])    # 1 = pessoa
            instancias = np.array([[1, 1, 0, 2, 2]])   # cada pessoa com o seu número
            print(len(set(semantica[semantica > 0].tolist())), len(set(instancias[instancias > 0].tolist())))
         '''),
         "opcoes": ["1 2", "2 2", "2 1", "4 4"],
         "correta": 0,
         "porques": ["", "A semântica usa o mesmo rótulo para as duas pessoas.", "Está invertido.", "Conta rótulos distintos, e não pixels."],
         "passos": ["Semântica: só o rótulo 1 → 1.",
                    "Instâncias: 1 e 2 → 2.",
                    "Sai <code>1 2</code>."],
         "x": "A semântica diz \"isto é pessoa\" pixel a pixel, sem separar quem é quem. A de instâncias distingue a pessoa 1 da pessoa 2."},
        {"k": "saida", "pergunta": "Numa U-Net, a imagem desce 4 vezes (cada uma corta o lado pela metade) e sobe 4 vezes. O que aparece?",
         "codigo": c('''
            lado = 256
            descida = []
            for _ in range(4):
                lado //= 2
                descida.append(lado)
            print(descida, lado * 2 ** 4)
         '''),
         "opcoes": ["[128, 64, 32, 16] 256", "[128, 64, 32, 16] 16", "[256, 128, 64, 32] 512", "[64, 16, 4, 1] 256"],
         "correta": 0,
         "porques": ["", "Subindo 4 vezes, volta a 256.", "A primeira descida já corta para 128.", "Cada descida divide por 2, e não por 4."],
         "passos": ["256 → 128 → 64 → 32 → 16.",
                    "Subindo: 16 × 2⁴ = 256.",
                    "Sai <code>[128, 64, 32, 16] 256</code>."],
         "x": "A descida resume o contexto (o que há na imagem); a subida devolve o tamanho original, para dar uma classe a cada pixel."},
        {"k": "lacuna", "pergunta": "Complete a união das duas máscaras (pixels marcados em pelo menos uma).",
         "codigo": c('''
            import numpy as np
            prev = np.array([1, 1, 0, 0])
            real = np.array([0, 1, 1, 0])
            print((prev ____ real).sum())
         '''),
         "opcoes": ["|", "&", "^", "+"], "correta": 0, "saida": "3",
         "porques": ["", "<code>&amp;</code> é a interseção: 1.", "<code>^</code> conta só os diferentes: 2.", "<code>+</code> soma os dois, contando o comum duas vezes: 4."],
         "passos": ["prev = [1, 1, 0, 0]; real = [0, 1, 1, 0].",
                    "Ou: [1, 1, 1, 0].",
                    "Soma: <code>3</code>."],
         "x": "<code>|</code> é o \"ou\" e <code>&amp;</code> é o \"e\", elemento a elemento. IoU = (prev &amp; real).sum() ÷ (prev | real).sum()."},
        {"k": "lacuna", "pergunta": "O atalho da U-Net junta o mapa da descida com o da subida, empilhando canais (formato lote, canais, altura, largura). Complete.",
         "codigo": c('''
            import numpy as np
            subida = np.zeros((1, 64, 32, 32))
            atalho = np.zeros((1, 64, 32, 32))
            juntos = np.concatenate([subida, atalho], axis=____)
            print(juntos.shape)
         '''),
         "opcoes": ["1", "0", "2", "3"], "correta": 0, "saida": "(1, 128, 32, 32)",
         "porques": ["", "O eixo 0 é o lote: 2 imagens.", "O eixo 2 é a altura.", "O eixo 3 é a largura."],
         "passos": ["No formato (lote, canais, A, L), os canais são o eixo 1.",
                    "64 + 64 = 128.",
                    "Sai <code>(1, 128, 32, 32)</code>."],
         "x": "Os atalhos trazem os detalhes finos (bordas exatas) que se perderam na descida. Empilhados nos canais, o decodificador usa os dois."},
        {"k": "erro", "pergunta": "Máscaras idênticas deveriam ter Dice 1. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            prev = np.array([1, 1, 0, 0])
            real = np.array([1, 1, 0, 0])
            dice = (prev & real).sum() / (prev.sum() + real.sum())
            print(float(dice))
         '''),
         "linha": 4, "correcao": "dice = 2 * (prev & real).sum() / (prev.sum() + real.sum())", "saida": "1.0",
         "passos": ["Na linha 4, sem o 2: 2 / 4 = 0.5.",
                    "O Dice multiplica a interseção por 2.",
                    "2 × 2 / 4 = <code>1.0</code>."],
         "x": "O 2 compensa a interseção, que aparece nos dois tamanhos do denominador. Sem ele, o máximo seria 0,5."},
        {"k": "erro", "pergunta": "A saída tem um escore por classe para cada pixel (classes, altura, largura). A máscara final deveria ser 4×4. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            logits = np.zeros((3, 4, 4))        # 3 classes, imagem 4×4
            logits[2, 1, 1] = 5.0
            mascara = logits.argmax(axis=2)
            print(mascara.shape)
         '''),
         "linha": 4, "correcao": "mascara = logits.argmax(axis=0)", "saida": "(4, 4)",
         "passos": ["Na linha 4, o eixo 2 é a largura: sai (3, 4).",
                    "As classes estão no eixo 0.",
                    "Com <code>axis=0</code>: <code>(4, 4)</code>."],
         "x": "Para cada pixel, vence a classe de maior escore: argmax no eixo das classes. Com o lote na frente (lote, classes, A, L), seria o eixo 1."},
        {"k": "conceito", "pergunta": "Qual a diferença entre segmentar e detectar objetos?",
         "opcoes": ["A segmentação dá uma classe a cada pixel, com o contorno exato; a detecção desenha uma caixa", "Nenhuma", "A segmentação só funciona em preto e branco", "A detecção é feita pixel a pixel"],
         "correta": 0,
         "porques": ["", "Há diferença: pixels contra caixas.", "Segmentação funciona em cores.", "Quem trabalha pixel a pixel é a segmentação."],
         "passos": ["Detectar: uma caixa em volta do objeto.",
                    "Segmentar: uma classe para cada pixel."],
         "x": "Segmentação semântica separa classes; a de instâncias separa também cada objeto da mesma classe."},
        {"k": "conceito", "pergunta": "Em imagens médicas, um tumor ocupa 1% da imagem. Que perda costuma ajudar no treino?",
         "opcoes": ["Dice (ou Dice + entropia cruzada), que mede a sobreposição com o objeto", "MSE dos pixels", "Acurácia de pixels", "Nenhuma"],
         "correta": 0,
         "porques": ["", "No MSE, o fundo domina.", "Acurácia não é perda e também é dominada pelo fundo.", "Sem perda não há treino."],
         "passos": ["O fundo é 99% dos pixels.",
                    "A perda Dice mede a sobreposição com o tumor, e não com o fundo."],
         "x": "Com entropia cruzada pura, o fundo domina e o modelo aprende a dizer \"fundo\". A perda Dice foca no objeto."},
    ],

    # ------------------------------------------------------------------ BatchNorm
    "Batch normalization": [
        {"k": "saida", "pergunta": "BatchNorm num lote de 4 valores de um mesmo neurônio. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([2.0, 4.0, 6.0, 8.0])
            x_hat = (x - x.mean()) / np.sqrt(x.var() + 1e-5)
            print(np.round(x_hat, 2).tolist(), round(float(x_hat.std()), 3))
         '''),
         "opcoes": ["[-1.34, -0.45, 0.45, 1.34] 1.0", "[2.0, 4.0, 6.0, 8.0] 2.236", "[-3.0, -1.0, 1.0, 3.0] 2.236", "[0.25, 0.5, 0.75, 1.0] 1.0"],
         "correta": 0,
         "porques": ["", "Esses são os valores sem normalizar.", "Isso é só centralizar, sem dividir pelo desvio.", "Isso é dividir pelo máximo."],
         "passos": ["Média 5; variância 5; desvio ≈ 2.236.",
                    "(2 − 5) / 2.236 ≈ −1.34; (4 − 5) / 2.236 ≈ −0.45.",
                    "O desvio do resultado é 1.0."],
         "x": "Subtrai a média do lote e divide pelo desvio: as ativações ficam com média 0 e desvio 1. O 1e-5 só evita a divisão por zero."},
        {"k": "saida", "pergunta": "Depois de normalizar, o BatchNorm aplica γ e β, que a rede aprende. O que aparece?",
         "codigo": c('''
            import numpy as np
            x_hat = np.array([-1.0, 0.0, 1.0])
            gama, beta = 3.0, 10.0
            print((gama * x_hat + beta).tolist())
         '''),
         "opcoes": ["[7.0, 10.0, 13.0]", "[-1.0, 0.0, 1.0]", "[-3.0, 0.0, 3.0]", "[9.0, 10.0, 11.0]"],
         "correta": 0,
         "porques": ["", "γ e β mudam os valores.", "Faltou somar β.", "Faltou multiplicar por γ."],
         "passos": ["γ × x_hat: −3, 0, 3.",
                    "+ β: 7, 10, 13.",
                    "Sai <code>[7.0, 10.0, 13.0]</code>."],
         "x": "γ e β devolvem a liberdade de escala e de posição: se precisar, a rede aprende a desfazer a normalização."},
        {"k": "saida", "pergunta": "BatchNorm calcula a média de cada atributo no lote (eixo 0); LayerNorm, a de cada exemplo nos seus atributos (eixo 1). O que aparece?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 2.0, 3.0], [10.0, 20.0, 30.0]])   # 2 exemplos, 3 atributos
            print(X.mean(axis=0).tolist(), X.mean(axis=1).tolist())
         '''),
         "opcoes": ["[5.5, 11.0, 16.5] [2.0, 20.0]", "[2.0, 20.0] [5.5, 11.0, 16.5]", "[11.0] [11.0]", "[5.5, 11.0, 16.5] [11.0, 11.0]"],
         "correta": 0,
         "porques": ["", "Está invertido: eixo 0 é por coluna.", "Cada eixo dá várias médias, e não uma só.", "O eixo 1 dá a média de cada linha: 2 e 20."],
         "passos": ["Eixo 0 (por coluna): 5.5, 11, 16.5.",
                    "Eixo 1 (por linha): 2 e 20.",
                    "Sai <code>[5.5, 11.0, 16.5] [2.0, 20.0]</code>."],
         "x": "O LayerNorm não depende do lote: funciona igual com lote 1 e com sequências de tamanhos diferentes. Por isso os Transformers o usam."},
        {"k": "saida", "pergunta": "No treino, o BatchNorm guarda uma média acumulada das médias dos lotes, para usar na avaliação. O que aparece?",
         "codigo": c('''
            media_acumulada = 0.0
            for media_lote in [8.0, 12.0, 10.0]:
                media_acumulada = 0.9 * media_acumulada + 0.1 * media_lote
            print(round(media_acumulada, 3))
         '''),
         "opcoes": ["2.728", "10.0", "30.0", "1.0"],
         "correta": 0,
         "porques": ["", "A média acumulada começa em 0 e sobe devagar.", "30 é a soma.", "1.0 não sai da conta."],
         "passos": ["0.1 × 8 = 0.8.",
                    "0.72 + 1.2 = 1.92.",
                    "1.728 + 1.0 = <code>2.728</code>."],
         "x": "A média acumulada vai se aproximando aos poucos da média real (perto de 10). Na avaliação, ela substitui a média do lote, para a previsão de um exemplo não depender dos outros."},
        {"k": "lacuna", "pergunta": "No BatchNorm, cada atributo é normalizado com a média do lote. Complete o eixo.",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 100.0], [3.0, 300.0]])
            media = X.mean(axis=____)
            print(media.tolist())
         '''),
         "opcoes": ["0", "1", "None", "-1"], "correta": 0, "saida": "[2.0, 200.0]",
         "porques": ["", "O eixo 1 é a média de cada linha.", "None é a média geral.", "−1 é o último eixo, o mesmo que 1."],
         "passos": ["Eixo 0 percorre os exemplos.",
                    "Coluna 1: (1 + 3) / 2 = 2; coluna 2: (100 + 300) / 2 = 200.",
                    "Sai <code>[2.0, 200.0]</code>."],
         "x": "O eixo 0 percorre os exemplos do lote: sai uma média por atributo (coluna)."},
        {"k": "lacuna", "pergunta": "Com valores todos iguais, a variância é 0. Complete para a divisão não dar nan.",
         "codigo": c('''
            import numpy as np
            x = np.array([5.0, 5.0, 5.0])
            x_hat = (x - x.mean()) / np.sqrt(x.var() + ____)
            print(x_hat.tolist())
         '''),
         "opcoes": ["1e-5", "0", "-1", "x.var()"], "correta": 0, "saida": "[0.0, 0.0, 0.0]",
         "porques": ["", "Com 0: 0 / 0 = nan.", "√(−1) = nan.", "0 + 0 = 0: nan."],
         "passos": ["Valores iguais: variância 0.",
                    "Com ε: √(1e-5) é pequeno, mas não zero.",
                    "0 / ε = 0."],
         "x": "Um ε pequeno (como 1e-5) evita a divisão por zero e quase não muda o resultado quando a variância é normal."},
        {"k": "erro", "pergunta": "Na avaliação, o BatchNorm deveria usar as estatísticas acumuladas no treino. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            media_acumulada, dp_acumulado = 5.0, 2.0
            x = np.array([9.0])                     # avaliação: um exemplo só
            x_hat = (x - x.mean()) / (x.std() + 1e-5)
            print(x_hat.tolist())
         '''),
         "linha": 4, "correcao": "x_hat = (x - media_acumulada) / dp_acumulado", "saida": "[2.0]",
         "passos": ["Na linha 4, com um exemplo só, a média é ele mesmo: 0.",
                    "Na avaliação, usam-se as estatísticas do treino.",
                    "(9 − 5) / 2 = <code>[2.0]</code>."],
         "x": "Com um exemplo só, a média do lote é ele mesmo, e tudo vira 0. No modo de avaliação (<code>model.eval()</code>), o BatchNorm usa as médias acumuladas."},
        {"k": "erro", "pergunta": "O BatchNorm termina com y = γ × x_hat + β. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x_hat = np.array([-1.0, 1.0])
            gama, beta = 2.0, 5.0
            y = (x_hat + beta) * gama
            print(y.tolist())
         '''),
         "linha": 4, "correcao": "y = gama * x_hat + beta", "saida": "[3.0, 7.0]",
         "passos": ["Na linha 4, β também é multiplicado: [8, 12].",
                    "O certo é γ × x_hat + β.",
                    "[−2 + 5, 2 + 5] = <code>[3.0, 7.0]</code>."],
         "x": "Primeiro escala (γ), depois desloca (β). Na ordem trocada, o deslocamento também é multiplicado."},
        {"k": "conceito", "pergunta": "Qual normalização os Transformers usam, e por quê?",
         "opcoes": ["LayerNorm: normaliza cada exemplo sozinho, sem depender do tamanho do lote", "BatchNorm, por ser mais antigo", "Nenhuma", "Dropout"],
         "correta": 0,
         "porques": ["", "Idade não é critério; o BatchNorm depende do lote.", "Os Transformers normalizam.", "Dropout não normaliza."],
         "passos": ["O LayerNorm normaliza cada exemplo pelos seus próprios valores.",
                    "Não depende do tamanho do lote."],
         "x": "Em texto, o lote mistura frases de tamanhos diferentes, e na geração o lote costuma ser 1. O LayerNorm não liga para isso."},
        {"k": "conceito", "pergunta": "Treinando com lotes de 2 exemplos, o BatchNorm fica instável. Por quê?",
         "opcoes": ["A média e o desvio de 2 exemplos são estimativas muito ruidosas", "Porque o lote precisa ter tamanho ímpar", "Porque γ e β deixam de ser treinados", "Não fica instável"],
         "correta": 0,
         "porques": ["", "Não existe essa regra.", "γ e β continuam treinando.", "Fica: as estatísticas são ruidosas."],
         "passos": ["Média e desvio de 2 valores variam muito de lote para lote.",
                    "O ruído atrapalha o treino."],
         "x": "Com lotes pequenos, prefira LayerNorm ou GroupNorm, que não dependem do lote."},
    ],

    # ------------------------------------------------------------------ Schedulers
    "Learning rate schedulers": [
        {"k": "saida", "pergunta": "Decaimento por etapas: a taxa é dividida por 10 a cada 10 épocas. O que aparece?",
         "codigo": c('''
            lr0 = 0.1
            for epoca in [0, 9, 10, 25]:
                print(epoca, round(lr0 * 0.1 ** (epoca // 10), 6))
         '''),
         "opcoes": ["0 0.1\n9 0.1\n10 0.01\n25 0.001", "0 0.1\n9 0.01\n10 0.01\n25 0.001", "0 0.1\n9 0.09\n10 0.08\n25 0.065", "0 0.1\n9 0.1\n10 0.1\n25 0.1"],
         "correta": 0,
         "porques": ["", "Na época 9, 9 // 10 = 0: ainda não caiu.", "O decaimento é em degraus, e não linear.", "A taxa cai a cada 10 épocas."],
         "passos": ["Épocas 0 e 9: 0 degraus, 0.1.",
                    "Época 10: 1 degrau, 0.01.",
                    "Época 25: 2 degraus, 0.001."],
         "x": "A taxa cai em degraus: passos largos enquanto a perda cai rápido, passos finos para assentar no fim."},
        {"k": "saida", "pergunta": "Decaimento em cosseno: a taxa desce suave, do máximo até zero. O que aparece no começo, no meio e no fim?",
         "codigo": c('''
            import math
            lr_max, total = 1e-3, 100
            for passo in [0, 50, 100]:
                lr = lr_max * 0.5 * (1 + math.cos(math.pi * passo / total))
                print(passo, round(lr, 6))
         '''),
         "opcoes": ["0 0.001\n50 0.0005\n100 0.0", "0 0.0\n50 0.0005\n100 0.001", "0 0.001\n50 0.001\n100 0.001", "0 0.001\n50 0.00075\n100 0.0005"],
         "correta": 0,
         "porques": ["", "Está invertido: começa no máximo.", "A taxa muda: o cosseno varia.", "No fim, cos(π) = −1: a taxa vai a 0."],
         "passos": ["Passo 0: cos 0 = 1 → 0.001.",
                    "Passo 50: cos(π/2) = 0 → 0.0005.",
                    "Passo 100: cos π = −1 → 0.0."],
         "x": "Começa no máximo, cai devagar, acelera no meio e pousa suave no fim. Sem degraus para ajustar."},
        {"k": "saida", "pergunta": "Aquecimento (warmup): nos primeiros 1000 passos, a taxa sobe de 0 até o máximo. O que aparece?",
         "codigo": c('''
            lr_max, aquecimento = 1e-3, 1000
            for passo in [0, 250, 1000, 2000]:
                print(passo, round(lr_max * min(1.0, passo / aquecimento), 6))
         '''),
         "opcoes": ["0 0.0\n250 0.00025\n1000 0.001\n2000 0.001", "0 0.001\n250 0.00075\n1000 0.0\n2000 0.0", "0 0.0\n250 0.00025\n1000 0.001\n2000 0.002", "0 0.001\n250 0.001\n1000 0.001\n2000 0.001"],
         "correta": 0,
         "porques": ["", "Está invertido: a taxa sobe.", "O <code>min</code> limita em 1: não passa do máximo.", "No passo 0, a taxa é 0."],
         "passos": ["Passo 0: 0.",
                    "Passo 250: 0.25 × 0.001 = 0.00025.",
                    "Passos 1000 e 2000: o máximo, 0.001."],
         "x": "No começo, os pesos são aleatórios e os gradientes, instáveis; no Adam, as médias ainda nem se formaram. Começar devagar evita estragos."},
        {"k": "saida", "pergunta": "Aquecimento seguido de cosseno, o padrão para Transformers. O que aparece?",
         "codigo": c('''
            import math

            def taxa(passo, lr_max=1e-3, aquec=100, total=1100):
                if passo < aquec:
                    return lr_max * passo / aquec
                progresso = (passo - aquec) / (total - aquec)
                return lr_max * 0.5 * (1 + math.cos(math.pi * progresso))

            print([round(taxa(p), 6) for p in [50, 100, 600, 1100]])
         '''),
         "opcoes": ["[0.0005, 0.001, 0.0005, 0.0]", "[0.001, 0.001, 0.0005, 0.0]", "[0.0005, 0.001, 0.001, 0.001]", "[0.0, 0.0005, 0.001, 0.0005]"],
         "correta": 0,
         "porques": ["", "No passo 50 ainda está na rampa: metade.", "No passo 600, a descida está no meio: metade.", "No passo 50 a rampa já está na metade."],
         "passos": ["Passo 50: 50 / 100 da rampa = 0.0005.",
                    "Passo 100: início do cosseno, 0.001.",
                    "Passo 600: meio do cosseno, 0.0005. Passo 1100: fim, 0.0."],
         "x": "Sobe na rampa, chega ao máximo e desce em cosseno até zero: é o agendamento padrão no treino de Transformers."},
        {"k": "lacuna", "pergunta": "Complete para a taxa cair só a cada 10 épocas completas.",
         "codigo": c('''
            lr0, epoca = 0.1, 25
            print(round(lr0 * 0.1 ** (epoca ____ 10), 6))
         '''),
         "opcoes": ["//", "/", "%", "*"], "correta": 0, "saida": "0.001",
         "porques": ["", "<code>/</code> dá 2.5 degraus: 0.000316.", "<code>%</code> dá 5: 1e-06.", "<code>*</code> dá 250: 0."],
         "passos": ["25 // 10 = 2 degraus.",
                    "0.1 × 0.1² = 0.001.",
                    "Sai <code>0.001</code>."],
         "x": "A divisão inteira conta quantos degraus já passaram: época 25 → 2 degraus → 0,1 × 0,01."},
        {"k": "lacuna", "pergunta": "Complete o decaimento em cosseno: no meio do treino, a taxa deve estar na metade.",
         "codigo": c('''
            import math
            lr_max, progresso = 1.0, 0.5
            print(round(lr_max * 0.5 * (1 + math.____(math.pi * progresso)), 3))
         '''),
         "opcoes": ["cos", "sin", "tan", "exp"], "correta": 0, "saida": "0.5",
         "porques": ["", "sin(π/2) = 1: dá 1.0.", "tan(π/2) é enorme.", "e^(π/2) ≈ 4.8: dá 2.9."],
         "passos": ["cos(π × 0.5) = 0.",
                    "0.5 × (1 + 0) = 0.5.",
                    "Sai <code>0.5</code>."],
         "x": "(1 + cos) ÷ 2 vai de 1 (no início) a 0 (no fim), passando por 0,5 no meio."},
        {"k": "erro", "pergunta": "No meio do aquecimento (passo 500 de 1000), a taxa deveria estar na metade do máximo. Em qual linha está o erro?",
         "codigo": c('''
            lr_max, aquecimento = 1e-3, 1000
            passo = 500
            lr = lr_max * aquecimento / passo
            print(lr)
         '''),
         "linha": 3, "correcao": "lr = lr_max * passo / aquecimento", "saida": "0.0005",
         "passos": ["Na linha 3, a razão está invertida: 1000 / 500 = 2 → 0.002.",
                    "Na rampa: passo / aquecimento = 0.5.",
                    "0.001 × 0.5 = <code>0.0005</code>."],
         "x": "Na rampa, a taxa é proporcional ao passo: passo ÷ aquecimento vai de 0 a 1."},
        {"k": "erro", "pergunta": "A cada época, a taxa deveria cair pela metade. Em qual linha está o erro?",
         "codigo": c('''
            lr = 0.1
            for epoca in range(3):
                lr = lr - 0.5
            print(round(lr, 4))
         '''),
         "linha": 3, "correcao": "    lr = lr * 0.5", "saida": "0.0125",
         "passos": ["Na linha 3, subtrair 0.5 deixa a taxa negativa: −1.4.",
                    "Cair pela metade é multiplicar por 0.5.",
                    "0.1 → 0.05 → 0.025 → <code>0.0125</code>."],
         "x": "Subtraindo um valor fixo, a taxa fica negativa, e o modelo passa a subir a perda. O decaimento multiplica por um fator entre 0 e 1."},
        {"k": "conceito", "pergunta": "Por que diminuir a taxa de aprendizado no fim do treino?",
         "opcoes": ["Passos menores deixam o modelo assentar no fundo do vale, em vez de ficar pulando em volta", "Para gastar menos energia", "Porque a perda já chegou a zero", "Para pular o aquecimento"],
         "correta": 0,
         "porques": ["", "Não é energia.", "A perda raramente chega a zero.", "O aquecimento é no começo."],
         "passos": ["Perto do mínimo, passos grandes pulam de um lado para o outro.",
                    "Passos menores assentam no fundo."],
         "x": "Com a taxa alta até o fim, a perda fica oscilando perto do mínimo sem chegar lá."},
        {"k": "conceito", "pergunta": "A perda parou de cair. Você pensa em trocar o agendamento, o modelo e o tamanho do lote. Como proceder?",
         "opcoes": ["Mudar uma coisa por vez, para saber o que fez diferença", "Mudar tudo junto, para ganhar tempo", "Treinar mais épocas sem olhar nada", "Desligar o agendamento"],
         "correta": 0,
         "porques": ["", "Mudando tudo junto, não se sabe o que funcionou.", "Treinar sem olhar não resolve.", "Desligar é só mais uma mudança no escuro."],
         "passos": ["Cada mudança pode ajudar ou atrapalhar.",
                    "Uma de cada vez mostra o efeito de cada uma."],
         "x": "Com várias mudanças ao mesmo tempo, não dá para saber qual ajudou (ou qual atrapalhou)."},
    ],

    # ------------------------------------------------------------------ Augmentation
    "Data augmentation": [
        {"k": "saida", "pergunta": "Espelhar a imagem na horizontal (inverter as colunas). O que aparece?",
         "codigo": c('''
            import numpy as np
            img = np.array([[1, 2, 3], [4, 5, 6]])
            print(img[:, ::-1].tolist())
         '''),
         "opcoes": ["[[3, 2, 1], [6, 5, 4]]", "[[4, 5, 6], [1, 2, 3]]", "[[6, 5, 4], [3, 2, 1]]", "[[1, 4], [2, 5], [3, 6]]"],
         "correta": 0,
         "porques": ["", "Isso inverte as linhas (vertical).", "Isso inverte linhas e colunas.", "Isso é a transposta."],
         "passos": ["<code>[:, ::-1]</code> inverte as colunas de cada linha.",
                    "[1, 2, 3] → [3, 2, 1]; [4, 5, 6] → [6, 5, 4].",
                    "Sai <code>[[3, 2, 1], [6, 5, 4]]</code>."],
         "x": "Um gato espelhado continua gato: o rótulo se mantém, e o modelo ganha um exemplo novo de graça."},
        {"k": "saida", "pergunta": "Recorte aleatório: um pedaço 4×4 de uma imagem 6×6, numa posição sorteada. Qual o formato do recorte?",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            img = np.arange(36).reshape(6, 6)
            i, j = rng.integers(0, 3, size=2)
            recorte = img[i:i + 4, j:j + 4]
            print(recorte.shape)
         '''),
         "opcoes": ["(4, 4)", "(6, 6)", "(2, 2)", "(3, 3)"],
         "correta": 0,
         "porques": ["", "O recorte é menor que a imagem.", "Cada fatia pega 4.", "Cada fatia pega 4, e não 3."],
         "passos": ["i e j vão de 0 a 2: o recorte sempre cabe.",
                    "4 linhas e 4 colunas.",
                    "Sai <code>(4, 4)</code>."],
         "x": "Cada época vê um enquadramento diferente da mesma foto: o modelo aprende que o objeto pode aparecer em qualquer canto."},
        {"k": "saida", "pergunta": "Variação de brilho: multiplica os pixels por 1,5 e corta no máximo (1). O que aparece?",
         "codigo": c('''
            import numpy as np
            img = np.array([0.2, 0.5, 0.9])
            fator = 1.5
            print(np.round(np.clip(img * fator, 0, 1), 2).tolist())
         '''),
         "opcoes": ["[0.3, 0.75, 1.0]", "[0.3, 0.75, 1.35]", "[0.2, 0.5, 0.9]", "[1.0, 1.0, 1.0]"],
         "correta": 0,
         "porques": ["", "O <code>clip</code> corta o 1.35 em 1.", "O fator muda os valores.", "Só o último passa de 1."],
         "passos": ["× 1.5: 0.3, 0.75 e 1.35.",
                    "O clip corta em 1.",
                    "Sai <code>[0.3, 0.75, 1.0]</code>."],
         "x": "Fotos reais variam de luz. Sem o corte, sairiam valores impossíveis, mais claros que o branco."},
        {"k": "saida", "pergunta": "Aumentação de texto: apagar uma palavra ao acaso. Quantas palavras têm a frase original e a nova?",
         "codigo": c('''
            import random
            frase = "o filme foi muito bom".split()
            rng = random.Random(3)
            sem_uma = frase[:]
            del sem_uma[rng.randrange(len(sem_uma))]
            print(len(frase), len(sem_uma))
         '''),
         "opcoes": ["5 4", "5 5", "4 5", "5 3"],
         "correta": 0,
         "porques": ["", "Uma palavra é apagada.", "Está invertido.", "Só uma palavra sai."],
         "passos": ["A frase tem 5 palavras.",
                    "O <code>del</code> tira uma.",
                    "Sai <code>5 4</code>."],
         "x": "Apagar, trocar por sinônimos ou retraduzir cria variações da frase. Cuidado: apagar um \"não\" inverte o sentido, e o rótulo deixa de valer."},
        {"k": "lacuna", "pergunta": "Complete o espelhamento horizontal (esquerda ↔ direita).",
         "codigo": c('''
            import numpy as np
            img = np.array([[1, 2], [3, 4]])
            print(np.flip(img, axis=____).tolist())
         '''),
         "opcoes": ["1", "0", "None", "(0, 1)"], "correta": 0, "saida": "[[2, 1], [4, 3]]",
         "porques": ["", "O eixo 0 inverte as linhas: de cabeça para baixo.", "None inverte tudo.", "(0, 1) inverte os dois eixos."],
         "passos": ["O eixo 1 é a largura.",
                    "[1, 2] → [2, 1]; [3, 4] → [4, 3].",
                    "Sai <code>[[2, 1], [4, 3]]</code>."],
         "x": "Num array (altura, largura), o eixo 1 é a largura. Espelhar no eixo 0 vira a imagem de cabeça para baixo, o que nem sempre preserva o rótulo."},
        {"k": "lacuna", "pergunta": "Complete: a aumentação só acontece no treino.",
         "codigo": c('''
            def preparar(img, treinando):
                if ____:
                    return img[::-1]
                return img

            print(preparar([1, 2, 3], treinando=False))
         '''),
         "opcoes": ["treinando", "not treinando", "True", "img"], "correta": 0, "saida": "[1, 2, 3]",
         "porques": ["", "<code>not treinando</code> espelha fora do treino.", "True espelha sempre.", "A lista não é vazia: espelha sempre."],
         "passos": ["A aumentação só deve agir no treino.",
                    "Com <code>treinando=False</code>, o if não entra.",
                    "Sai <code>[1, 2, 3]</code>."],
         "x": "Validação e teste usam as imagens como elas são, para a métrica refletir os dados reais."},
        {"k": "erro", "pergunta": "A validação deveria ver as imagens sem transformação. Em qual linha está o erro?",
         "codigo": c('''
            def transformar(img, treinando):
                return img[::-1] if treinando else img

            treino = [transformar(i, True) for i in [[1, 2], [3, 4]]]
            valid = [transformar(i, True) for i in [[5, 6]]]
            print(valid)
         '''),
         "linha": 5, "correcao": "valid = [transformar(i, False) for i in [[5, 6]]]", "saida": "[[5, 6]]",
         "passos": ["Na linha 5, a validação recebe <code>True</code>: é espelhada.",
                    "A validação deve ver a imagem como ela é.",
                    "Com <code>False</code>: <code>[[5, 6]]</code>."],
         "x": "Aumentar a validação mede o modelo em dados que não existem na vida real, e a métrica deixa de servir para comparar."},
        {"k": "erro", "pergunta": "Num classificador de setas (esquerda ou direita), espelhar a imagem troca a classe. Em qual linha está o erro?",
         "codigo": c('''
            def espelhar(exemplo):
                img, rotulo = exemplo
                troca = {"esquerda": "direita", "direita": "esquerda"}
                return img[::-1], rotulo

            print(espelhar(([0, 1, 2], "esquerda")))
         '''),
         "linha": 4, "correcao": "    return img[::-1], troca[rotulo]", "saida": "([2, 1, 0], 'direita')",
         "passos": ["Na linha 4, a imagem é espelhada mas o rótulo continua \"esquerda\".",
                    "Seta espelhada aponta para o outro lado.",
                    "Com <code>troca[rotulo]</code>: <code>'direita'</code>."],
         "x": "Quando a transformação muda o significado, o rótulo precisa mudar junto, ou a transformação não pode ser usada. Em dígitos, girar um 6 vira um 9."},
        {"k": "conceito", "pergunta": "A aumentação de dados ajuda principalmente contra:",
         "opcoes": ["Overfitting, quando há poucos dados", "Underfitting de modelos pequenos", "Vazamento de dados", "Rótulos errados"],
         "correta": 0,
         "porques": ["", "Modelo pequeno demais precisa de mais capacidade, e não de mais variações.", "Vazamento se resolve na divisão dos dados.", "Rótulos errados continuam errados."],
         "passos": ["Com poucos dados, o modelo decora detalhes.",
                    "Variações do mesmo exemplo tornam isso mais difícil."],
         "x": "Mais variações do mesmo exemplo dificultam decorar detalhes e ensinam o que não importa (posição, luz, enquadramento)."},
        {"k": "conceito", "pergunta": "Num classificador de raio-X de tórax, qual destas aumentações é arriscada?",
         "opcoes": ["Espelhar na horizontal: o coração fica do lado esquerdo, e a imagem espelhada quase não existe na vida real", "Uma leve variação de brilho", "Pequenas rotações", "Um pouco de ruído"],
         "correta": 0,
         "porques": ["", "Brilho varia de verdade entre aparelhos.", "Pequenas rotações acontecem no posicionamento.", "Ruído aparece em imagens reais."],
         "passos": ["O coração fica do lado esquerdo.",
                    "Um raio-X espelhado quase não existe na vida real."],
         "x": "Escolha transformações que poderiam acontecer de verdade no seu problema."},
    ],

    # ------------------------------------------------------------------ Early stopping
    "Early stopping e checkpoints": [
        {"k": "saida", "pergunta": "Early stopping com paciência 2: para depois de 2 épocas seguidas sem melhorar a validação. O que aparece?",
         "codigo": c('''
            perdas_valid = [0.9, 0.7, 0.6, 0.65, 0.62, 0.66, 0.5]
            melhor, sem_melhora, paciencia = float("inf"), 0, 2
            for epoca, p in enumerate(perdas_valid):
                if p < melhor:
                    melhor, melhor_epoca, sem_melhora = p, epoca, 0
                else:
                    sem_melhora += 1
                    if sem_melhora >= paciencia:
                        print("parou na época", epoca)
                        break
            print("melhor:", melhor_epoca, melhor)
         '''),
         "opcoes": ["parou na época 4\nmelhor: 2 0.6", "parou na época 6\nmelhor: 6 0.5", "parou na época 3\nmelhor: 2 0.6", "parou na época 4\nmelhor: 4 0.62"],
         "correta": 0,
         "porques": ["", "O treino para na época 4, antes de ver o 0.5.", "Na época 3, só há 1 época sem melhora.", "0.62 não é melhor que 0.6."],
         "passos": ["Melhora até a época 2 (0.6).",
                    "Épocas 3 (0.65) e 4 (0.62) não melhoram: 2 sem melhora.",
                    "Para na época 4; o melhor é a época 2, com 0.6."],
         "x": "O treino parou na época 4, e o melhor modelo é o da época 2. Repare: a época 6 teria sido ainda melhor. Paciência pequena demais pode parar cedo."},
        {"k": "saida", "pergunta": "Salvando o melhor checkpoint e recarregando no fim. O que aparece?",
         "codigo": c('''
            import copy
            modelo = {"w": 1.0}
            melhor_ckpt = None
            for epoca, (w, perda) in enumerate([(1.5, 0.8), (2.0, 0.5), (2.4, 0.7)]):
                modelo["w"] = w
                if melhor_ckpt is None or perda < melhor_ckpt["perda"]:
                    melhor_ckpt = {"epoca": epoca, "pesos": copy.deepcopy(modelo), "perda": perda}
            modelo = melhor_ckpt["pesos"]
            print(modelo, melhor_ckpt["epoca"])
         '''),
         "opcoes": ["{'w': 2.0} 1", "{'w': 2.4} 2", "{'w': 1.5} 0", "{'w': 2.0} 2"],
         "correta": 0,
         "porques": ["", "A última época (0.7) não é a melhor.", "A época 0 (0.8) não é a melhor.", "A melhor é a época 1."],
         "passos": ["Perdas: 0.8, 0.5, 0.7.",
                    "A melhor é 0.5, na época 1, com w = 2.0.",
                    "Recarregando: <code>{'w': 2.0} 1</code>."],
         "x": "O modelo da última época pode ser pior que o melhor. No fim, recarregue o checkpoint com a melhor validação."},
        {"k": "saida", "pergunta": "Um \"checkpoint\" guardado sem cópia. Depois de continuar treinando, o que aparece?",
         "codigo": c('''
            modelo = {"w": 1.0}
            salvo = modelo
            modelo["w"] = 5.0
            print(salvo["w"])
         '''),
         "opcoes": ["5.0", "1.0", "None", "KeyError"],
         "correta": 0,
         "porques": ["", "salvo é o mesmo objeto: vê a mudança.", "O dicionário existe e tem w.", "A chave w existe."],
         "passos": ["<code>salvo = modelo</code> não copia: os dois nomes apontam para o mesmo dicionário.",
                    "Mudar <code>modelo[\"w\"]</code> muda também <code>salvo</code>.",
                    "Sai <code>5.0</code>."],
         "x": "salvo e modelo são o mesmo objeto: o checkpoint muda junto com o treino. No PyTorch, <code>modelo.state_dict()</code> também devolve referências; use <code>copy.deepcopy</code> ou salve num arquivo com <code>torch.save</code>."},
        {"k": "saida", "pergunta": "Para retomar um treino interrompido, o checkpoint completo guarda mais que os pesos. O que aparece?",
         "codigo": c('''
            ckpt = {"epoca": 7, "modelo": {"w": 2.0}, "otimizador": {"momento": 0.3}, "agendador": {"passo": 700}}
            inicio = ckpt["epoca"] + 1
            print(inicio, sorted(ckpt))
         '''),
         "opcoes": ["8 ['agendador', 'epoca', 'modelo', 'otimizador']", "7 ['agendador', 'epoca', 'modelo', 'otimizador']", "8 ['epoca', 'modelo', 'otimizador', 'agendador']", "8 ['modelo']"],
         "correta": 0,
         "porques": ["", "Começa na época seguinte: 8.", "<code>sorted</code> ordena as chaves em ordem alfabética.", "O checkpoint tem 4 chaves."],
         "passos": ["Época salva: 7; retoma na 8.",
                    "As 4 chaves em ordem alfabética.",
                    "Sai <code>8 ['agendador', 'epoca', 'modelo', 'otimizador']</code>."],
         "x": "O otimizador (os momentos do Adam) e o agendador (a taxa atual) também têm estado. Sem eles, o treino retoma com um tranco. E começa da época seguinte à salva."},
        {"k": "lacuna", "pergunta": "Complete: a validação melhorou quando a perda ficou menor que a melhor até agora.",
         "codigo": c('''
            melhor = 0.6
            for p in [0.65, 0.55]:
                if p ____ melhor:
                    melhor = p
            print(melhor)
         '''),
         "opcoes": ["<", ">", "==", ">="], "correta": 0, "saida": "0.55",
         "porques": ["", "<code>&gt;</code> guarda o pior: 0.65.", "Nenhum valor é igual a 0.6.", "<code>&gt;=</code> também guarda 0.65."],
         "passos": ["0.65 não é menor que 0.6.",
                    "0.55 é menor: vira o melhor.",
                    "Sai <code>0.55</code>."],
         "x": "Para perda, melhor é menor. Se acompanhar a acurácia, a comparação se inverte."},
        {"k": "lacuna", "pergunta": "Complete a contagem de épocas sem melhora.",
         "codigo": c('''
            sem_melhora, paciencia = 0, 3
            for p in [0.7, 0.71, 0.72, 0.73]:
                if p > 0.7:
                    sem_melhora ____ 1
            print(sem_melhora >= paciencia)
         '''),
         "opcoes": ["+=", "-=", "=", "*="], "correta": 0, "saida": "True",
         "porques": ["", "Subtrair dá −3.", "<code>= 1</code> fica sempre em 1.", "Multiplicar 0 dá 0."],
         "passos": ["0.71, 0.72 e 0.73 passam de 0.7: 3 épocas.",
                    "A contagem chega a 3.",
                    "3 ≥ 3: <code>True</code>."],
         "x": "Quando a contagem chega à paciência, o treino para. Se a validação melhorar, a contagem volta a zero."},
        {"k": "erro", "pergunta": "Ao melhorar, a contagem de épocas sem melhora deveria voltar a zero. Em qual linha está o erro?",
         "codigo": c('''
            perdas = [0.9, 0.95, 0.8, 0.85, 0.7]
            melhor, sem_melhora = float("inf"), 0
            for p in perdas:
                if p < melhor:
                    melhor = p
                else:
                    sem_melhora += 1
            print(sem_melhora)
         '''),
         "linha": 5, "correcao": "        melhor, sem_melhora = p, 0", "saida": "0",
         "passos": ["Na linha 5, a contagem não volta a zero: as pioras 0.95 e 0.85 somam 2.",
                    "Ao melhorar, zere a contagem.",
                    "A última época melhorou: <code>0</code>."],
         "x": "Sem zerar, pioras isoladas e distantes vão se somando, e o treino para mesmo enquanto ainda melhora."},
        {"k": "erro", "pergunta": "O checkpoint foi salvo no fim da época 4. O treino deveria retomar da época 5. Em qual linha está o erro?",
         "codigo": c('''
            ckpt = {"epoca": 4}
            inicio = ckpt["epoca"]
            print(list(range(inicio, 7)))
         '''),
         "linha": 2, "correcao": 'inicio = ckpt["epoca"] + 1', "saida": "[5, 6]",
         "passos": ["Na linha 2, começa na época 4, que já terminou.",
                    "Retome na seguinte: + 1.",
                    "Sai <code>[5, 6]</code>."],
         "x": "Repetir a época 4 treina duas vezes com os mesmos lotes. Salve a época concluída e comece da seguinte."},
        {"k": "conceito", "pergunta": "O early stopping olha para:",
         "opcoes": ["A perda (ou a métrica) de validação", "A perda de treino", "O tempo de treino", "O tamanho do modelo"],
         "correta": 0,
         "porques": ["", "A perda de treino quase sempre cai.", "O tempo não diz se o modelo decorou.", "O tamanho do modelo não muda no treino."],
         "passos": ["O sinal de que o modelo começou a decorar está na validação.",
                    "É ela que o early stopping acompanha."],
         "x": "A perda de treino quase sempre continua caindo; é a validação que mostra quando o modelo começou a decorar."},
        {"k": "conceito", "pergunta": "Por que o early stopping é uma forma de regularização?",
         "opcoes": ["Impede o modelo de continuar decorando o treino depois que a validação para de melhorar", "Porque apaga pesos", "Porque reduz os dados", "Porque aumenta a taxa de aprendizado"],
         "correta": 0,
         "porques": ["", "Ele não apaga pesos.", "Ele não reduz os dados.", "Ele não mexe na taxa."],
         "passos": ["Regularizar é impedir que o modelo decore.",
                    "Parar cedo limita o quanto os pesos se ajustam ao treino."],
         "x": "Parar cedo limita o quanto os pesos se ajustam aos detalhes do treino, como uma penalidade faria."},
    ],

    # ------------------------------------------------------------------ Depuração
    "Depurar rede que não aprende": [
        {"k": "saida", "pergunta": "Perda inicial esperada com entropia cruzada: um modelo recém-criado chuta igual entre as classes. O que aparece?",
         "codigo": c('''
            import math
            for classes in [2, 10, 1000]:
                print(classes, round(math.log(classes), 3))
         '''),
         "opcoes": ["2 0.693\n10 2.303\n1000 6.908", "2 0.5\n10 0.1\n1000 0.001", "2 1.0\n10 2.303\n1000 3.0", "2 0.693\n10 2.303\n1000 2.303"],
         "correta": 0,
         "porques": ["", "Isso é 1/C, a chance; a perda é ln C.", "Isso mistura logaritmos de bases diferentes.", "Com 1000 classes, ln 1000 ≈ 6.908."],
         "passos": ["Chutando igual, cada classe tem 1/C.",
                    "Perda = −ln(1/C) = ln C.",
                    "ln 2 ≈ 0.693; ln 10 ≈ 2.303; ln 1000 ≈ 6.908."],
         "x": "Chutando 1/C para cada classe, a perda é ln C. Se a perda inicial for muito diferente disso, há algo errado na saída, na perda ou nos rótulos."},
        {"k": "saida", "pergunta": "Primeiro passo da depuração: olhar os dados. Contando os rótulos, o que aparece?",
         "codigo": c('''
            from collections import Counter
            rotulos = [0, 1, 1, 0, 1, 1, 1, 1, 1, 1]
            contagem = Counter(rotulos)
            print(contagem.most_common(), max(contagem.values()) / len(rotulos))
         '''),
         "opcoes": ["[(1, 8), (0, 2)] 0.8", "[(0, 2), (1, 8)] 0.2", "[(1, 8), (0, 2)] 0.2", "[(1, 10)] 1.0"],
         "correta": 0,
         "porques": ["", "<code>most_common</code> começa pelo mais comum; e a fração é 8 / 10.", "A fração é do mais comum: 0.8.", "Há dois 0."],
         "passos": ["Contagem: 1 aparece 8 vezes; 0, 2.",
                    "Do mais comum ao menos: [(1, 8), (0, 2)].",
                    "8 / 10 = 0.8."],
         "x": "Um modelo que sempre diz \"1\" já acerta 80%. Conhecer essa linha de base evita comemorar uma acurácia que não aprendeu nada."},
        {"k": "saida", "pergunta": "Teste de sanidade: o modelo deve conseguir decorar um lote pequeno. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0, 3.0, 4.0])
            y = np.array([3.0, 5.0, 7.0, 9.0])     # y = 2x + 1
            w, b, lr = 0.0, 0.0, 0.05
            for _ in range(2000):
                erro = w * x + b - y
                w -= lr * np.mean(2 * erro * x)
                b -= lr * np.mean(2 * erro)
            print(round(float(w), 2), round(float(b), 2), round(float(np.mean(erro ** 2)), 4))
         '''),
         "opcoes": ["2.0 1.0 0.0", "0.0 0.0 41.0", "2.0 0.0 1.0", "1.0 2.0 0.0"],
         "correta": 0,
         "porques": ["", "Com 2000 passos, w e b saem de 0.", "Faltou o b: ele também aprende.", "Está invertido: w = 2 e b = 1."],
         "passos": ["Os dados seguem y = 2x + 1.",
                    "Depois de 2000 passos, w ≈ 2 e b ≈ 1.",
                    "A perda vai a ≈ 0."],
         "x": "Com 4 exemplos, a perda precisa chegar perto de zero. Se nem isso acontece, é bug (nos dados, na perda, no gradiente), e não falta de dados ou de épocas."},
        {"k": "saida", "pergunta": "Inspecionando a norma dos gradientes de cada camada. O que aparece?",
         "codigo": c('''
            import math
            grads = {"camada1": [0.01, -0.02], "camada2": [150.0, -200.0]}
            for nome, g in grads.items():
                print(nome, round(math.sqrt(sum(v * v for v in g)), 3))
         '''),
         "opcoes": ["camada1 0.022\ncamada2 250.0", "camada1 0.03\ncamada2 350.0", "camada1 0.022\ncamada2 50.0", "camada1 0.0005\ncamada2 62500.0"],
         "correta": 0,
         "porques": ["", "Isso soma os valores absolutos, e não a raiz dos quadrados.", "50 não é a norma: √(150² + 200²) = 250.", "Faltou a raiz."],
         "passos": ["camada1: √(0.0001 + 0.0004) ≈ 0.022.",
                    "camada2: √(22500 + 40000) = 250.",
                    "Uma camada com gradiente enorme."],
         "x": "Normas enormes indicam gradientes explodindo (baixe a taxa, use gradient clipping); normas perto de zero, gradientes sumindo. Registrar as normas mostra o problema antes do nan."},
        {"k": "lacuna", "pergunta": "Gradient clipping: se a norma passar do limite, o vetor é encolhido até o limite. Complete.",
         "codigo": c('''
            import math
            g = [30.0, 40.0]
            norma = math.sqrt(sum(v * v for v in g))
            limite = 5.0
            if norma > limite:
                g = [v * limite ____ norma for v in g]
            print(g)
         '''),
         "opcoes": ["/", "*", "+", "-"], "correta": 0, "saida": "[3.0, 4.0]",
         "porques": ["", "Multiplicar pela norma aumenta.", "Somar a norma não encolhe.", "Subtrair a norma não encolhe."],
         "passos": ["Norma: √(900 + 1600) = 50.",
                    "Cada valor × 5 / 50 = × 0.1.",
                    "Sai <code>[3.0, 4.0]</code>."],
         "x": "A direção se mantém, e só o tamanho é cortado (de 50 para 5). No PyTorch, <code>clip_grad_norm_</code> (de <code>torch.nn.utils</code>) recebe os parâmetros e o limite: <code>clip_grad_norm_(params, 5.0)</code>."},
        {"k": "lacuna", "pergunta": "Complete para detectar a perda que virou nan.",
         "codigo": c('''
            import math
            perdas = [2.3, 1.9, float("nan")]
            print([math.____(p) for p in perdas])
         '''),
         "opcoes": ["isnan", "isinf", "isfinite", "floor"], "correta": 0, "saida": "[False, False, True]",
         "porques": ["", "nan não é infinito.", "<code>isfinite</code> diz o contrário: True para os normais.", "<code>floor</code> de nan dá ValueError."],
         "passos": ["<code>isnan</code> marca o nan.",
                    "Os dois primeiros são números normais.",
                    "Sai <code>[False, False, True]</code>."],
         "x": "Quando a perda vira nan, tudo o que vem depois também vira. Pare o treino na hora e procure a causa: taxa alta demais, log(0) ou divisão por zero."},
        {"k": "erro", "pergunta": "A função de perda espera logits, mas recebeu probabilidades (o softmax foi aplicado duas vezes). Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np

            def entropia_cruzada(logits, alvo):
                z = logits - logits.max()
                return float(-(z[alvo] - np.log(np.exp(z).sum())))

            logits = np.array([4.0, 0.0, 0.0])
            probs = np.exp(logits) / np.exp(logits).sum()
            print(round(entropia_cruzada(probs, 0), 3))
         '''),
         "linha": 9, "correcao": "print(round(entropia_cruzada(logits, 0), 3))", "saida": "0.036",
         "passos": ["Na linha 9, a função recebe probabilidades e aplica o softmax de novo: 0.574.",
                    "Ela espera logits.",
                    "Com os logits: <code>0.036</code>."],
         "x": "O <code>nn.CrossEntropyLoss</code> já aplica o softmax por dentro. Passar probabilidades achata os valores e o modelo aprende devagar, sem nenhum erro na tela: é um bug silencioso."},
        {"k": "erro", "pergunta": "Os dados foram embaralhados, mas cada x precisa continuar com o seu rótulo. Em qual linha está o erro?",
         "codigo": c('''
            import random
            X = [10, 20, 30, 40]
            y = [1, 2, 3, 4]
            ordem = list(range(4))
            random.Random(0).shuffle(ordem)
            X = [X[i] for i in ordem]
            y = [y[i] for i in range(4)]
            print(all(x == 10 * t for x, t in zip(X, y)))
         '''),
         "linha": 7, "correcao": "y = [y[i] for i in ordem]", "saida": "True",
         "passos": ["Na linha 7, y fica na ordem original e X foi embaralhado.",
                    "Os pares se desencontram.",
                    "Com a mesma <code>ordem</code>: <code>True</code>."],
         "x": "Embaralhar X e y em ordens diferentes destrói a ligação entre eles: a rede não aprende nada, e a perda fica parada no chute. Embaralhe os pares juntos."},
        {"k": "conceito", "pergunta": "A rede não consegue decorar nem um lote pequeno. O que isso indica?",
         "opcoes": ["Um bug no código, nos dados ou na perda; mais dados não resolvem", "Que faltam dados", "Que faltam épocas no conjunto inteiro", "Que o modelo é grande demais"],
         "correta": 0,
         "porques": ["", "Um lote pequeno não precisa de mais dados para ser decorado.", "Treinar mais o conjunto todo não corrige um bug.", "Modelo grande decora com mais facilidade."],
         "passos": ["Qualquer modelo correto decora poucos exemplos.",
                    "Se não consegue, há bug."],
         "x": "Decorar um lote separa bug de generalização: um modelo correto sempre consegue decorar poucos exemplos."},
        {"k": "conceito", "pergunta": "Qual a ordem do roteiro de depuração?",
         "opcoes": ["Do barato ao caro: dados, perda inicial, decorar um lote, gradientes e, por fim, a taxa", "Trocar a arquitetura primeiro", "Comprar uma GPU maior", "Treinar por mais tempo e torcer"],
         "correta": 0,
         "porques": ["", "Trocar a arquitetura é caro e não acha o bug.", "Uma GPU maior não corrige bug.", "Treinar mais não corrige bug."],
         "passos": ["Comece pelo que é barato de conferir: dados e perda inicial.",
                    "Depois decorar um lote, gradientes e taxa."],
         "x": "E uma mudança por vez: assim cada teste responde uma pergunta."},
    ],

    # ------------------------------------------------------------------ Mixed precision
    "Mixed precision": [
        {"k": "saida", "pergunta": "O float16 tem uma faixa pequena. O que aparece?",
         "codigo": c('''
            import numpy as np
            print(np.float16(70000), np.float32(70000), float(np.finfo(np.float16).max))
         '''),
         "opcoes": ["inf 70000.0 65504.0", "70000.0 70000.0 65504.0", "65504.0 70000.0 65504.0", "nan 70000.0 65504.0"],
         "correta": 0,
         "porques": ["", "70000 passa do máximo do float16: vira inf.", "O float16 não corta no máximo: estoura para inf.", "Estourar dá inf, e não nan."],
         "passos": ["O maior float16 é 65504.",
                    "70000 passa disso: inf.",
                    "Em float32, 70000 cabe."],
         "x": "O maior float16 é 65.504; acima disso vira infinito. Valores grandes, como algumas somas e perdas, estouram em 16 bits."},
        {"k": "saida", "pergunta": "Um gradiente bem pequeno em float16, antes e depois de multiplicado por 65.536 (o que o GradScaler faz). O que aparece?",
         "codigo": c('''
            import numpy as np
            grad = 1e-8
            print(np.float16(grad) == 0, np.float16(grad * 65536) > 0)
         '''),
         "opcoes": ["True True", "False True", "True False", "False False"],
         "correta": 0,
         "porques": ["", "1e-8 é pequeno demais para o float16: vira 0.", "Escalado, 1e-8 × 65536 cabe no float16.", "1e-8 vira 0 em float16."],
         "passos": ["1e-8 está abaixo do menor float16: vira 0.",
                    "× 65536 ≈ 0.00066, que cabe.",
                    "Sai <code>True True</code>."],
         "x": "Em float16, 1e-8 vira 0: o gradiente some (underflow). O GradScaler multiplica a perda antes do backward, para os gradientes caberem na faixa, e divide de volta antes do passo."},
        {"k": "saida", "pergunta": "Somando um valor pequeno a 1, em float16 e em float32. O que aparece?",
         "codigo": c('''
            import numpy as np
            print(np.float16(1) + np.float16(0.0001), np.float32(1) + np.float32(0.0001))
         '''),
         "opcoes": ["1.0 1.0001", "1.0001 1.0001", "1.0001 1.0", "1.0 1.0"],
         "correta": 0,
         "porques": ["", "Em float16, o 0.0001 some ao somar com 1.", "Está invertido: o float32 guarda o 0.0001.", "O float32 tem precisão para 1.0001."],
         "passos": ["O float16 tem cerca de 3 dígitos: 1 + 0.0001 vira 1.0.",
                    "O float32 tem cerca de 7: 1.0001.",
                    "Sai <code>1.0 1.0001</code>."],
         "x": "O float16 tem só uns 3 dígitos de precisão: atualizações pequenas somem. Por isso a precisão mista guarda uma cópia dos pesos em float32 para acumular os passos."},
        {"k": "saida", "pergunta": "Bits de cada formato: sinal (1) + expoente + mantissa. O que aparece?",
         "codigo": c('''
            formatos = {"float32": (8, 23), "float16": (5, 10), "bfloat16": (8, 7)}
            for nome, (expoente, mantissa) in formatos.items():
                print(nome, 1 + expoente + mantissa)
         '''),
         "opcoes": ["float32 32\nfloat16 16\nbfloat16 16", "float32 31\nfloat16 15\nbfloat16 15", "float32 32\nfloat16 16\nbfloat16 8", "float32 23\nfloat16 10\nbfloat16 7"],
         "correta": 0,
         "porques": ["", "Faltou o bit de sinal.", "bfloat16: 1 + 8 + 7 = 16.", "Isso é só a mantissa."],
         "passos": ["float32: 1 + 8 + 23 = 32.",
                    "float16: 1 + 5 + 10 = 16.",
                    "bfloat16: 1 + 8 + 7 = 16."],
         "x": "O bfloat16 tem o mesmo expoente do float32 (8 bits), logo a mesma faixa: não estoura nem some com facilidade, e dispensa o GradScaler. Paga com menos precisão (7 bits de mantissa)."},
        {"k": "lacuna", "pergunta": "Antes do passo do otimizador, o GradScaler desfaz a escala dos gradientes. Complete.",
         "codigo": c('''
            escala = 1024.0
            perda = 0.5
            grad_escalado = 2 * perda * escala      # o backward na perda escalada
            grad = grad_escalado ____ escala
            print(grad)
         '''),
         "opcoes": ["/", "*", "-", "+"], "correta": 0, "saida": "1.0",
         "porques": ["", "Multiplicar escala de novo.", "Subtrair zera.", "Somar não desfaz a escala."],
         "passos": ["grad_escalado = 2 × 0.5 × 1024 = 1024.",
                    "÷ 1024.",
                    "Sai <code>1.0</code>."],
         "x": "Multiplica a perda (os gradientes saem escalados, longe do underflow) e divide de volta antes de atualizar os pesos: o passo é o mesmo de sempre."},
        {"k": "lacuna", "pergunta": "Se aparecer um gradiente infinito, o GradScaler pula aquele passo e diminui a escala. Complete.",
         "codigo": c('''
            import math
            escala = 65536.0
            grads = [float("inf"), 0.5]
            if any(math.isinf(g) for g in grads):
                escala ____ 2
            print(escala)
         '''),
         "opcoes": ["/=", "*=", "+=", "-="], "correta": 0, "saida": "32768.0",
         "porques": ["", "Multiplicar aumenta a escala.", "Somar 2 quase não muda.", "Subtrair 2 quase não muda."],
         "passos": ["Houve um gradiente infinito.",
                    "A escala cai pela metade.",
                    "65536 / 2 = <code>32768.0</code>."],
         "x": "A escala se ajusta sozinha: cai pela metade quando estoura e volta a crescer depois de muitos passos sem problema."},
        {"k": "erro", "pergunta": "A norma de [300, 400] é 500, mas sai inf. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            x = np.array([300.0, 400.0], dtype=np.float16)
            norma = np.sqrt((x ** 2).sum())
            print(norma)
         '''),
         "linha": 2, "correcao": "x = np.array([300.0, 400.0], dtype=np.float32)", "saida": "500.0",
         "passos": ["Na linha 2, em float16, 300² = 90000 passa do máximo: inf.",
                    "Em float32 cabe.",
                    "√(90000 + 160000) = <code>500.0</code>."],
         "x": "300² já passa de 65.504, o máximo do float16. Somas, normas e a perda são o tipo de conta que o autocast mantém em float32."},
        {"k": "erro", "pergunta": "O gradiente veio escalado por 1024 e precisa voltar ao normal antes do passo. Em qual linha está o erro?",
         "codigo": c('''
            escala = 1024.0
            grad_escalado = 1024.0
            w, lr = 1.0, 0.1
            w -= lr * grad_escalado
            print(w)
         '''),
         "linha": 4, "correcao": "w -= lr * grad_escalado / escala", "saida": "0.9",
         "passos": ["Na linha 4, o passo usa o gradiente escalado: 1 − 102.4 = −101.4.",
                    "Divida pela escala antes.",
                    "1 − 0.1 × 1 = <code>0.9</code>."],
         "x": "Sem desfazer a escala, o passo fica 1024 vezes maior. Por isso se chama <code>scaler.step(opt)</code>, e não <code>opt.step()</code> direto."},
        {"k": "conceito", "pergunta": "O que o <code>autocast</code> faz neste trecho?",
         "codigo": c('''
            scaler = torch.amp.GradScaler("cuda")
            with torch.autocast("cuda", dtype=torch.float16):
                perda = criterio(modelo(x), y)
            scaler.scale(perda).backward()
            scaler.step(opt)
            scaler.update()
         '''),
         "opcoes": ["Roda em float16 as operações que aguentam (como multiplicações de matrizes) e mantém em float32 as sensíveis", "Converte o modelo inteiro para float16 de vez", "Escolhe a taxa de aprendizado", "Desliga os gradientes"],
         "correta": 0,
         "porques": ["", "Os pesos continuam em float32.", "A taxa é do otimizador.", "Os gradientes continuam ligados."],
         "passos": ["O autocast escolhe a precisão operação por operação.",
                    "Multiplicações em float16; somas e perda em float32."],
         "x": "Os pesos continuam em float32; o autocast decide, operação por operação, onde 16 bits são seguros."},
        {"k": "conceito", "pergunta": "Qual a principal vantagem da precisão mista?",
         "opcoes": ["Menos memória e mais velocidade, mantendo a qualidade do treino", "Mais precisão nos pesos", "Dispensa a GPU", "Dispensa o otimizador"],
         "correta": 0,
         "porques": ["", "16 bits têm menos precisão, e não mais.", "Ainda é treino em GPU.", "O otimizador continua."],
         "passos": ["Contas em 16 bits são mais rápidas.",
                    "As ativações ocupam metade da memória."],
         "x": "As GPUs modernas calculam bem mais rápido em 16 bits, e as ativações ocupam metade da memória, o que permite lotes maiores."},
    ],

    # ------------------------------------------------------------------ Keras
    "TensorFlow e Keras (noção)": [
        {"k": "saida", "pergunta": "<code>keras.Sequential([layers.Dense(32, activation=\"relu\"), layers.Dense(1)])</code> com 10 atributos de entrada. Quantos parâmetros o <code>modelo.summary()</code> mostra?",
         "codigo": c('''
            entrada = 10
            total = 0
            for unidades in [32, 1]:
                total += entrada * unidades + unidades
                entrada = unidades
            print(total)
         '''),
         "opcoes": ["385", "352", "320", "42"],
         "correta": 0,
         "porques": ["", "352 é só a primeira camada.", "320 é só os pesos da primeira.", "42 não é a conta."],
         "passos": ["Camada 1: 10 × 32 + 32 = 352.",
                    "Camada 2: 32 × 1 + 1 = 33.",
                    "Total: <code>385</code>."],
         "x": "A Dense é a nn.Linear do Keras: entradas × unidades + vieses. 10 × 32 + 32 + 32 × 1 + 1."},
        {"k": "saida", "pergunta": "<code>modelo.fit(X, y, validation_split=0.1)</code> com 60.000 exemplos. Quantos ficam para treino e quantos para validação?",
         "codigo": c('''
            n = 60000
            validation_split = 0.1
            n_valid = int(n * validation_split)
            print(n - n_valid, n_valid)
         '''),
         "opcoes": ["54000 6000", "6000 54000", "60000 6000", "59990 10"],
         "correta": 0,
         "porques": ["", "Está invertido: a validação é 10%.", "O treino perde os 6000 da validação.", "0.1 é fração (10%), e não 10 exemplos."],
         "passos": ["Validação: 60000 × 0.1 = 6000.",
                    "Treino: 60000 − 6000 = 54000.",
                    "Sai <code>54000 6000</code>."],
         "x": "O Keras separa os últimos 10% para validar a cada época, antes de embaralhar. Se os dados estiverem ordenados (por classe ou por data), embaralhe antes."},
        {"k": "saida", "pergunta": "O <code>fit</code> devolve um histórico com as métricas de cada época. Quantas épocas houve, e em qual a validação foi melhor (contando de 1)?",
         "codigo": c('''
            historico = {"loss": [0.45, 0.22, 0.15], "val_loss": [0.25, 0.18, 0.19], "accuracy": [0.87, 0.93, 0.95]}
            melhor = historico["val_loss"].index(min(historico["val_loss"]))
            print(len(historico["loss"]), melhor + 1)
         '''),
         "opcoes": ["3 2", "3 3", "2 1", "3 1"],
         "correta": 0,
         "porques": ["", "Na época 3, a validação piorou (0.19).", "Houve 3 épocas.", "A época 1 é a pior validação."],
         "passos": ["Cada lista tem 3 posições: 3 épocas.",
                    "A menor val_loss é 0.18, na posição 1.",
                    "Contando de 1: <code>3 2</code>."],
         "x": "<code>historico.history</code> é um dicionário de listas, uma posição por época: dá para desenhar as curvas de aprendizado ou escolher a melhor época."},
        {"k": "saida", "pergunta": "Com <code>from_logits=True</code>, a perda aplica o softmax por dentro, como o <code>nn.CrossEntropyLoss</code>. Para a classe 0, qual é a perda?",
         "codigo": c('''
            import math
            logits = [2.0, 0.0, 0.0]
            soma = sum(math.exp(z) for z in logits)
            probs = [math.exp(z) / soma for z in logits]
            print(round(-math.log(probs[0]), 3))
         '''),
         "opcoes": ["0.24", "0.693", "2.0", "0.787"],
         "correta": 0,
         "porques": ["", "0.693 é ln 2.", "2.0 é o logit.", "0.787 é a probabilidade, e não a perda."],
         "passos": ["e² ≈ 7.39; soma ≈ 9.39.",
                    "Probabilidade da classe 0: 0.787.",
                    "−ln(0.787) ≈ <code>0.24</code>."],
         "x": "<code>from_logits=True</code> avisa que a última Dense não tem softmax. Esquecer isso (ou aplicar o softmax duas vezes) é um bug silencioso."},
        {"k": "lacuna", "pergunta": "No Keras, antes do <code>fit</code>, o modelo precisa saber o otimizador e a perda. Complete (num modelo de brinquedo que imita o Keras).",
         "codigo": c('''
            class Modelo:
                def compile(self, optimizer, loss):
                    self.optimizer, self.loss = optimizer, loss

                def fit(self, epochs):
                    return [f"época {e + 1}: {self.loss}" for e in range(epochs)]

            m = Modelo()
            m.____(optimizer="adam", loss="mse")
            print(m.fit(epochs=2))
         '''),
         "opcoes": ["compile", "fit", "evaluate", "summary"], "correta": 0, "saida": "['época 1: mse', 'época 2: mse']",
         "porques": ["", "<code>fit</code> não aceita <code>optimizer</code>: TypeError.", "A classe não tem <code>evaluate</code>: AttributeError.", "A classe não tem <code>summary</code>: AttributeError."],
         "passos": ["<code>compile</code> guarda otimizador e perda.",
                    "<code>fit</code> usa a perda guardada.",
                    "Sai <code>['época 1: mse', 'época 2: mse']</code>."],
         "x": "<code>compile</code> define otimizador, perda e métricas; <code>fit</code> roda o loop de treino que, no PyTorch, você escreve à mão."},
        {"k": "lacuna", "pergunta": "<code>evaluate</code> devolve a perda e as métricas pedidas no <code>compile</code>. Complete.",
         "codigo": c('''
            resultado = [0.31, 0.91]          # modelo.evaluate(Xt, yt) com metrics=["accuracy"]
            perda, ____ = resultado
            print(f"acurácia no teste: {acuracia:.0%}")
         '''),
         "opcoes": ["acuracia", "perda", "_", "resultado"], "correta": 0, "saida": "acurácia no teste: 91%",
         "porques": ["", "Repetir <code>perda</code> não cria <code>acuracia</code>: NameError no print.", "<code>_</code> não cria <code>acuracia</code>: NameError.", "<code>resultado</code> não cria <code>acuracia</code>: NameError."],
         "passos": ["O evaluate devolve [perda, acurácia].",
                    "O segundo nome precisa ser <code>acuracia</code>, usado no print.",
                    "0.91 em porcentagem: <code>acurácia no teste: 91%</code>."],
         "x": "Com <code>metrics=[\"accuracy\"]</code>, o evaluate devolve [perda, acurácia], na ordem do compile."},
        {"k": "erro", "pergunta": "No exemplo do MNIST, os pixels (0 a 255) deveriam ir para a faixa de 0 a 1. Em qual linha está o erro?",
         "codigo": c('''
            X = [0, 128, 255]
            X = [p / 25.5 for p in X]
            print(max(X) <= 1.0)
         '''),
         "linha": 2, "correcao": "X = [p / 255.0 for p in X]", "saida": "True",
         "passos": ["Na linha 2, 255 / 25.5 = 10: passa de 1.",
                    "A faixa 0 a 255 vai para 0 a 1 dividindo por 255.",
                    "255 / 255 = 1.0: <code>True</code>."],
         "x": "Entradas em escala pequena deixam o treino estável. É o <code>X / 255.0</code> do laboratório."},
        {"k": "erro", "pergunta": "Os rótulos são números inteiros (3, 0, 7) e devem ser usados assim, sem conversão. Em qual linha está o erro?",
         "codigo": c('''
            rotulos = [3, 0, 7]
            perda = "categorical_crossentropy"
            precisa_one_hot = perda == "categorical_crossentropy"
            print("ok" if not precisa_one_hot else "converta os rótulos para one-hot")
         '''),
         "linha": 2, "correcao": 'perda = "sparse_categorical_crossentropy"', "saida": "ok",
         "passos": ["Na linha 2, <code>categorical_crossentropy</code> espera one-hot.",
                    "Para rótulos inteiros, a perda é a <code>sparse_</code>.",
                    "Aí não precisa converter: <code>ok</code>."],
         "x": "<code>sparse_categorical_crossentropy</code> recebe o número da classe; <code>categorical_crossentropy</code> espera one-hot ([0, 0, 0, 1, …]). Misturar dá erro de formato."},
        {"k": "conceito", "pergunta": "Qual o equivalente deste modelo Keras em PyTorch?",
         "codigo": c('''
            modelo = keras.Sequential([
                layers.Flatten(input_shape=(28, 28)),
                layers.Dense(128, activation="relu"),
                layers.Dense(10),
            ])
         '''),
         "opcoes": ["<code>nn.Sequential(nn.Flatten(), nn.Linear(784, 128), nn.ReLU(), nn.Linear(128, 10))</code>", "<code>nn.Linear(28, 10)</code>", "<code>nn.Conv2d(28, 128, 10)</code>", "<code>nn.Sequential(nn.Linear(128, 10))</code>"],
         "correta": 0,
         "porques": ["", "Faltam o Flatten, a camada de 128 e a ReLU.", "Não há convolução no modelo Keras.", "Falta a primeira camada (784 → 128)."],
         "passos": ["Flatten: 28 × 28 = 784.",
                    "Dense(128, relu) vira Linear(784, 128) + ReLU.",
                    "Dense(10) vira Linear(128, 10)."],
         "x": "No Keras, a ativação vem dentro da Dense e o tamanho de entrada é deduzido; no PyTorch, ReLU é uma camada à parte e cada Linear diz entrada e saída."},
        {"k": "conceito", "pergunta": "Por que o PyTorch domina a pesquisa e os LLMs?",
         "opcoes": ["O loop explícito e o código Python comum dão controle fino, e a maioria dos modelos abertos sai primeiro nele", "Porque é o único que roda em GPU", "Porque não precisa de dados", "Porque esconde o loop de treino"],
         "correta": 0,
         "porques": ["", "TensorFlow e JAX também rodam em GPU.", "Todo framework precisa de dados.", "Quem esconde o loop é o Keras."],
         "passos": ["No PyTorch, o loop é código Python comum.",
                    "Isso dá controle fino, e os modelos abertos costumam sair nele."],
         "x": "O Keras esconde o loop (ótimo para começar); as ideias são as mesmas. Escolha o framework pelo ecossistema."},
    ],

    # ------------------------------------------------------------------ TensorBoard
    "TensorBoard e logs": [
        {"k": "saida", "pergunta": "Um registrador de brinquedo, no estilo de <code>writer.add_scalar(tag, valor, passo)</code>. O que aparece?",
         "codigo": c('''
            logs = {}

            def add_scalar(tag, valor, passo):
                logs.setdefault(tag, []).append((passo, valor))

            for epoca, (tr, va) in enumerate([(0.9, 1.0), (0.6, 0.8), (0.4, 0.75)]):
                add_scalar("perda/treino", tr, epoca)
                add_scalar("perda/valid", va, epoca)
            print(sorted(logs), logs["perda/valid"][-1])
         '''),
         "opcoes": ["['perda/treino', 'perda/valid'] (2, 0.75)", "['perda/valid', 'perda/treino'] (2, 0.75)", "['perda/treino', 'perda/valid'] (0.75, 2)", "['perda'] (2, 0.75)"],
         "correta": 0,
         "porques": ["", "<code>sorted</code> põe treino antes de valid.", "O par é (passo, valor).", "Cada tag é separada: são 2."],
         "passos": ["Duas tags: perda/treino e perda/valid.",
                    "O último registro de valid é na época 2, com 0.75.",
                    "Sai <code>['perda/treino', 'perda/valid'] (2, 0.75)</code>."],
         "x": "Cada tag vira uma curva, e o passo é o eixo x. Tags com barra (perda/treino, perda/valid) aparecem agrupadas no TensorBoard."},
        {"k": "saida", "pergunta": "A suavização do TensorBoard é uma média móvel exponencial. Com fator 0,6, o que aparece?",
         "codigo": c('''
            valores = [1.0, 0.0, 1.0, 0.0]
            suave, alfa = valores[0], 0.6
            curva = []
            for v in valores:
                suave = alfa * suave + (1 - alfa) * v
                curva.append(round(suave, 3))
            print(curva)
         '''),
         "opcoes": ["[1.0, 0.6, 0.76, 0.456]", "[1.0, 0.0, 1.0, 0.0]", "[0.5, 0.5, 0.5, 0.5]", "[1.0, 0.4, 0.84, 0.336]"],
         "correta": 0,
         "porques": ["", "Esses são os valores sem suavizar.", "A curva começa no primeiro valor, 1.0.", "Com 0.0, o novo valor é 0.6 × 1 + 0.4 × 0 = 0.6."],
         "passos": ["1.0 → 0.6 × 1 + 0.4 × 1 = 1.0.",
                    "0.0 → 0.6 × 1 = 0.6.",
                    "1.0 → 0.36 + 0.4 = 0.76; 0.0 → 0.456."],
         "x": "A perda por lote é ruidosa; suavizar mostra a tendência. Cuidado: suavização alta atrasa a curva e esconde picos."},
        {"k": "saida", "pergunta": "Três execuções com taxas diferentes, cada uma na sua pasta (runs/lr_…). Qual teve a melhor perda de validação?",
         "codigo": c('''
            execucoes = {"lr_1e-2": [0.9, 0.7, 0.9], "lr_1e-3": [1.0, 0.6, 0.5], "lr_1e-4": [1.1, 0.95, 0.85]}
            melhor = min(execucoes, key=lambda nome: min(execucoes[nome]))
            print(melhor, min(execucoes[melhor]))
         '''),
         "opcoes": ["lr_1e-3 0.5", "lr_1e-2 0.7", "lr_1e-4 0.85", "lr_1e-3 0.6"],
         "correta": 0,
         "porques": ["", "O melhor de lr_1e-2 é 0.7.", "O melhor de lr_1e-4 é 0.85.", "0.6 não é o mínimo de lr_1e-3."],
         "passos": ["Mínimos: 0.7, 0.5 e 0.85.",
                    "O menor é 0.5, de lr_1e-3.",
                    "Sai <code>lr_1e-3 0.5</code>."],
         "x": "Uma pasta por experimento, com um nome que diga o que mudou: o TensorBoard desenha as curvas lado a lado."},
        {"k": "saida", "pergunta": "Resumindo o tamanho típico dos gradientes de duas camadas (o que um histograma mostraria). O que aparece?",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            grads = {"camada1": rng.normal(0, 1e-6, 1000), "camada5": rng.normal(0, 1e-1, 1000)}
            for nome, g in grads.items():
                print(nome, f"{np.abs(g).mean():.0e}")
         '''),
         "opcoes": ["camada1 8e-07\ncamada5 8e-02", "camada1 8e-02\ncamada5 8e-07", "camada1 1e-06\ncamada5 1e-01", "camada1 0e+00\ncamada5 8e-02"],
         "correta": 0,
         "porques": ["", "Está invertido: a camada1 tem os gradientes minúsculos.", "A média do valor absoluto é ≈ 0.8 × o desvio, e não o desvio.", "1e-6 é pequeno, mas não zero."],
         "passos": ["A média de |g| numa normal é ≈ 0.8 × o desvio.",
                    "camada1: 0.8 × 1e-6 = 8e-07.",
                    "camada5: 0.8 × 0.1 = 8e-02."],
         "x": "Gradientes 100 mil vezes menores na primeira camada: ela quase não aprende (o gradiente está sumindo). Histogramas por camada mostram isso de relance."},
        {"k": "lacuna", "pergunta": "O TensorBoard agrupa as tags pelo que vem antes da barra. Complete.",
         "codigo": c('''
            tags = ["perda/treino", "perda/valid", "acc/valid"]
            grupos = sorted({t.____("/")[0] for t in tags})
            print(grupos)
         '''),
         "opcoes": ["split", "strip", "find", "count"], "correta": 0, "saida": "['acc', 'perda']",
         "porques": ["", "<code>strip</code> só tira barras das pontas: pega a primeira letra.", "<code>find</code> devolve um número: TypeError.", "<code>count</code> devolve um número: TypeError."],
         "passos": ["<code>split(\"/\")</code> separa \"perda/treino\" em [\"perda\", \"treino\"].",
                    "<code>[0]</code> fica com \"perda\".",
                    "Sem repetir e ordenado: <code>['acc', 'perda']</code>."],
         "x": "perda/treino e perda/valid caem no mesmo painel, prontas para comparar."},
        {"k": "lacuna", "pergunta": "No PyTorch, a taxa atual fica em <code>opt.param_groups</code>. Complete para registrá-la (aqui, uma cópia de brinquedo dessa estrutura).",
         "codigo": c('''
            param_groups = [{"lr": 0.001, "weight_decay": 0.01}]
            print(param_groups[0]["____"])
         '''),
         "opcoes": ["lr", "weight_decay", "momentum", "0"], "correta": 0, "saida": "0.001",
         "porques": ["", "<code>weight_decay</code> é outro número.", "Não há chave momentum: KeyError.", "A chave \"0\" não existe: KeyError."],
         "passos": ["<code>param_groups[0]</code> é o dicionário do grupo.",
                    "A taxa fica em \"lr\".",
                    "Sai <code>0.001</code>."],
         "x": "Com um agendador, a taxa muda a cada passo; registrá-la explica os degraus e as quedas na curva de perda."},
        {"k": "erro", "pergunta": "O passo registrado deveria crescer sem repetir ao longo de todo o treino (2 lotes por época). Em qual linha está o erro?",
         "codigo": c('''
            logs = []
            for epoca in range(3):
                for lote in range(2):
                    passo = lote
                    logs.append(passo)
            print(logs)
         '''),
         "linha": 4, "correcao": "        passo = epoca * 2 + lote", "saida": "[0, 1, 2, 3, 4, 5]",
         "passos": ["Na linha 4, o passo reinicia a cada época: 0, 1, 0, 1…",
                    "Passo global = época × 2 + lote.",
                    "Sai <code>[0, 1, 2, 3, 4, 5]</code>."],
         "x": "Com o passo reiniciando a cada época, os pontos se sobrepõem e a curva vira um rabisco. Use um contador global: época × lotes por época + lote."},
        {"k": "erro", "pergunta": "O valor registrado por época deveria ser a média dos lotes. Em qual linha está o erro?",
         "codigo": c('''
            perdas_lote = [0.8, 0.6, 1.3, 0.5]
            perda_epoca = perdas_lote[-1]
            print(round(perda_epoca, 2))
         '''),
         "linha": 2, "correcao": "perda_epoca = sum(perdas_lote) / len(perdas_lote)", "saida": "0.8",
         "passos": ["Na linha 2, fica só o último lote: 0.5.",
                    "A perda da época é a média.",
                    "3.2 / 4 = <code>0.8</code>."],
         "x": "O último lote é só uma amostra ruidosa; a média da época mostra a tendência."},
        {"k": "conceito", "pergunta": "Por que registrar as perdas de treino e de validação juntas?",
         "opcoes": ["A distância entre as duas curvas mostra o overfitting (o treino cai e a validação sobe)", "Para gastar menos disco", "Porque o TensorBoard exige", "Não precisa"],
         "correta": 0,
         "porques": ["", "Registrar mais não gasta menos disco.", "O TensorBoard não exige.", "Precisa: sem as duas, não se vê o overfitting."],
         "passos": ["O treino quase sempre melhora.",
                    "A distância até a validação mostra quando o modelo começou a decorar."],
         "x": "Sem registro, não há diagnóstico: só a curva de treino esconde o momento em que o modelo começa a decorar."},
        {"k": "conceito", "pergunta": "Além das curvas, o que vale a pena guardar de cada execução?",
         "codigo": c('''
            writer = SummaryWriter("runs/exp_lr_1e-3")
            writer.add_scalar("perda/treino", perda_treino, epoca)
            writer.add_scalar("perda/valid", perda_valid, epoca)
            writer.add_scalar("lr", opt.param_groups[0]["lr"], epoca)
         '''),
         "opcoes": ["A configuração (hiperparâmetros, versão dos dados e do código), para saber o que gerou cada curva", "Uma cópia do sistema operacional", "Nada além da perda", "Só a última época"],
         "correta": 0,
         "porques": ["", "O sistema operacional não explica a curva.", "Só a perda não diz o que foi testado.", "Só a última época perde a história."],
         "passos": ["Uma curva sem configuração não diz o que a gerou.",
                    "Guardar hiperparâmetros e versões permite comparar depois."],
         "x": "Curva sem configuração é um mistério: semanas depois, ninguém lembra o que mudou entre as execuções."},
    ],

    # ------------------------------------------------------------------ ONNX
    "Exportar modelos com ONNX": [
        {"k": "saida", "pergunta": "Conferindo a saída do PyTorch contra a do ONNX Runtime. O que aparece?",
         "codigo": c('''
            import numpy as np
            saida_pt = np.array([0.1234567, 2.5000001])
            saida_onnx = np.array([0.1234571, 2.4999998])
            print(np.abs(saida_pt - saida_onnx).max() < 1e-5, np.allclose(saida_pt, saida_onnx, atol=1e-5), np.array_equal(saida_pt, saida_onnx))
         '''),
         "opcoes": ["True True False", "False False False", "True True True", "False True False"],
         "correta": 0,
         "porques": ["", "A maior diferença é 4e-7, menor que 1e-5.", "Os números não são idênticos.", "A diferença máxima (4e-7) é menor que 1e-5."],
         "passos": ["Diferenças: 4e-7 e 3e-7.",
                    "Menores que 1e-5: True e True.",
                    "Mas não são idênticos: False."],
         "x": "Diferenças na sexta casa decimal são normais: as duas bibliotecas fazem as contas em ordens um pouco diferentes. Compare com tolerância, nunca com igualdade exata."},
        {"k": "saida", "pergunta": "Com <code>dynamic_axes={\"x\": {0: \"lote\"}}</code>, o eixo 0 vira um nome em vez de um número fixo. Conferindo dois tamanhos de lote, o que aparece?",
         "codigo": c('''
            formato_exportado = ["lote", 3, 224, 224]
            for lote in [1, 8]:
                entrada = (lote, 3, 224, 224)
                ok = all(e == d or isinstance(e, str) for e, d in zip(formato_exportado, entrada))
                print(lote, ok)
         '''),
         "opcoes": ["1 True\n8 True", "1 True\n8 False", "1 False\n8 True", "1 False\n8 False"],
         "correta": 0,
         "porques": ["", "O eixo do lote é um nome: aceita 8.", "1 também é aceito.", "Os dois são aceitos."],
         "passos": ["O eixo 0 é \"lote\": aceita qualquer número.",
                    "Os outros eixos batem: 3, 224, 224.",
                    "1 e 8: True."],
         "x": "Sem eixos dinâmicos, o modelo exportado com lote 1 só aceita lote 1. Com eles, o tamanho do lote fica livre."},
        {"k": "saida", "pergunta": "A imagem chega como (altura, largura, canais), mas o modelo espera os canais primeiro. O que aparece?",
         "codigo": c('''
            import numpy as np
            img = np.zeros((224, 224, 3), dtype=np.float32)
            x = img.transpose(2, 0, 1)
            print(x.shape)
         '''),
         "opcoes": ["(3, 224, 224)", "(224, 224, 3)", "(224, 3, 224)", "(1, 3, 224, 224)"],
         "correta": 0,
         "porques": ["", "Isso é o formato original.", "Os canais vão para a frente, e não para o meio.", "O transpose não cria o eixo do lote."],
         "passos": ["O eixo 2 (canais, 3) vai para a frente.",
                    "Depois os eixos 0 e 1 (224, 224).",
                    "Sai <code>(3, 224, 224)</code>."],
         "x": "PIL e OpenCV entregam os canais por último; o PyTorch e a maioria dos modelos ONNX esperam os canais primeiro. transpose(2, 0, 1) leva o eixo 2 para a frente."},
        {"k": "saida", "pergunta": "Um arquivo .onnx guarda os pesos. Para um modelo de 25 milhões de parâmetros, que tamanho esperar em float32, e quantizado para int8?",
         "codigo": c('''
            params = 25_000_000
            print(params * 4 / 1e6, "MB em float32;", params * 1 / 1e6, "MB em int8")
         '''),
         "opcoes": ["100.0 MB em float32; 25.0 MB em int8", "25.0 MB em float32; 100.0 MB em int8", "100.0 MB em float32; 50.0 MB em int8", "200.0 MB em float32; 25.0 MB em int8"],
         "correta": 0,
         "porques": ["", "Está invertido: int8 é o menor.", "int8 é 1 byte: 25 MB.", "float32 é 4 bytes: 100 MB."],
         "passos": ["float32: 25 milhões × 4 = 100 MB.",
                    "int8: 25 milhões × 1 = 25 MB.",
                    "Quantizar divide por 4."],
         "x": "O arquivo tem mais ou menos parâmetros × bytes por valor. Quantizar para int8 divide por 4, muitas vezes com pouca perda de qualidade."},
        {"k": "lacuna", "pergunta": "Complete a conferência das saídas com tolerância.",
         "codigo": c('''
            import numpy as np
            a = np.array([1.0, 2.0])
            b = np.array([1.0000004, 1.9999997])
            print(np.____(a, b, atol=1e-5))
         '''),
         "opcoes": ["allclose", "array_equal", "equal", "isclose"], "correta": 0, "saida": "True",
         "porques": ["", "<code>array_equal</code> não aceita tolerância: TypeError.", "<code>equal</code> não aceita tolerância: TypeError.", "<code>isclose</code> responde valor a valor."],
         "passos": ["Diferenças: 4e-7 e 3e-7.",
                    "Todas menores que 1e-5.",
                    "<code>allclose</code> dá <code>True</code>."],
         "x": "<code>allclose</code> responde se todos os valores estão próximos; <code>isclose</code> responde valor a valor."},
        {"k": "lacuna", "pergunta": "O modelo espera um lote, mesmo com uma imagem só. Complete para criar o eixo do lote na frente.",
         "codigo": c('''
            import numpy as np
            img = np.zeros((3, 224, 224), dtype=np.float32)
            x = np.expand_dims(img, axis=____)
            print(x.shape)
         '''),
         "opcoes": ["0", "1", "3", "-1"], "correta": 0, "saida": "(1, 3, 224, 224)",
         "porques": ["", "O eixo 1 põe o lote entre os canais e a altura.", "O eixo 3 põe no fim.", "−1 também põe no fim."],
         "passos": ["O lote vem na frente: eixo 0.",
                    "(3, 224, 224) vira (1, 3, 224, 224).",
                    "Sai <code>(1, 3, 224, 224)</code>."],
         "x": "Uma imagem vai como um lote de 1: (1, 3, 224, 224). O mesmo efeito tem <code>img[None]</code>."},
        {"k": "erro", "pergunta": "As saídas são iguais dentro do arredondamento, e a conferência deveria passar. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            saida_pt = np.array([0.1 + 0.2])
            saida_onnx = np.array([0.3])
            print(bool((saida_pt == saida_onnx).all()))
         '''),
         "linha": 4, "correcao": "print(np.allclose(saida_pt, saida_onnx))", "saida": "True",
         "passos": ["Na linha 4, 0.1 + 0.2 = 0.30000000000000004: diferente de 0.3.",
                    "Compare com tolerância.",
                    "<code>allclose</code>: <code>True</code>."],
         "x": "Contas em ponto flutuante feitas em ordens diferentes diferem no último dígito (0,1 + 0,2 não é exatamente 0,3). Igualdade exata reprova modelos corretos."},
        {"k": "erro", "pergunta": "A função imita o ONNX Runtime, que exige float32. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np

            def rodar_onnx(x):
                if x.dtype != np.float32:
                    raise TypeError("Unexpected input data type: esperado float32")
                return x * 2

            entrada = np.array([[1.0, 2.0]])
            print(rodar_onnx(entrada))
         '''),
         "linha": 8, "correcao": "entrada = np.array([[1.0, 2.0]], dtype=np.float32)", "saida": "[[2. 4.]]",
         "passos": ["Na linha 8, o array nasce float64: TypeError.",
                    "Crie com <code>dtype=np.float32</code>.",
                    "Sai <code>[[2. 4.]]</code>."],
         "x": "O NumPy cria float64 por padrão, e o ONNX Runtime recusa. Converta com <code>dtype=np.float32</code> ou <code>.astype(np.float32)</code>."},
        {"k": "conceito", "pergunta": "Para que serve o ONNX?",
         "opcoes": ["É um formato portátil: o modelo treinado no PyTorch roda em outros ambientes (servidor, celular, navegador) sem o PyTorch", "Para treinar mais rápido", "Para rotular dados", "É um otimizador"],
         "correta": 0,
         "porques": ["", "O ONNX não treina.", "O ONNX não rotula.", "O ONNX é um formato, e não um otimizador."],
         "passos": ["O modelo treinado vira um arquivo .onnx.",
                    "O ONNX Runtime o roda em vários ambientes, sem o PyTorch."],
         "x": "O ONNX Runtime é leve e rápido para inferência, e existe para várias linguagens e aparelhos."},
        {"k": "conceito", "pergunta": "Para que serve o <code>exemplo</code> no <code>torch.onnx.export</code>?",
         "codigo": c('''
            modelo.eval()
            exemplo = torch.randn(1, 3, 224, 224)
            torch.onnx.export(modelo, exemplo, "modelo.onnx", input_names=["x"], output_names=["y"],
                              dynamic_axes={"x": {0: "lote"}, "y": {0: "lote"}})
         '''),
         "opcoes": ["O exportador roda o modelo com ele para registrar as operações e os formatos", "É o primeiro dado de treino", "Define os pesos do modelo", "Não serve para nada"],
         "correta": 0,
         "porques": ["", "O exemplo não treina nada.", "Os pesos vêm do modelo.", "Ele é usado para seguir as operações."],
         "passos": ["O exportador roda o modelo com o exemplo.",
                    "Assim registra as operações e os formatos."],
         "x": "Só a forma do exemplo importa, não os valores. E o <code>eval()</code> antes garante que o dropout e o BatchNorm exportados estejam no modo de previsão."},
    ],

    # ------------------------------------------------------------------ Lightning
    "PyTorch Lightning": [
        {"k": "saida", "pergunta": "Um Trainer de brinquedo, que imita o do Lightning: você escreve o passo, ele faz o loop. Quantas vezes o <code>training_step</code> é chamado?",
         "codigo": c('''
            class MiniTrainer:
                def __init__(self, max_epochs):
                    self.max_epochs = max_epochs

                def fit(self, modulo, lotes):
                    for epoca in range(self.max_epochs):
                        for i, lote in enumerate(lotes):
                            modulo.training_step(lote, i)


            class Modulo:
                def __init__(self):
                    self.chamadas = 0

                def training_step(self, batch, idx):
                    self.chamadas += 1
                    return sum(batch)


            m = Modulo()
            MiniTrainer(max_epochs=3).fit(m, [[1, 2], [3, 4]])
            print(m.chamadas)
         '''),
         "opcoes": ["6", "3", "2", "12"],
         "correta": 0,
         "porques": ["", "3 é o número de épocas.", "2 é o número de lotes.", "12 contaria cada número."],
         "passos": ["3 épocas.",
                    "2 lotes por época.",
                    "3 × 2 = <code>6</code>."],
         "x": "3 épocas × 2 lotes. No Lightning, o loop, o backward, o step e o zero_grad ficam por conta do Trainer."},
        {"k": "saida", "pergunta": "Quem faz cada parte do passo de treino no Lightning? O que aparece?",
         "codigo": c('''
            passos = []

            def training_step(batch):
                passos.append("forward + perda")
                return 0.5

            def loop_do_trainer(lotes):
                for lote in lotes:
                    perda = training_step(lote)
                    passos.extend(["zero_grad", "backward", "step"])

            loop_do_trainer([1])
            print(passos)
         '''),
         "opcoes": ["['forward + perda', 'zero_grad', 'backward', 'step']", "['forward + perda']", "['zero_grad', 'backward', 'step', 'forward + perda']", "['backward', 'step']"],
         "correta": 0,
         "porques": ["", "O Trainer acrescenta zero_grad, backward e step.", "O training_step vem antes.", "Falta o forward e o zero_grad."],
         "passos": ["Primeiro o training_step: \"forward + perda\".",
                    "Depois o Trainer: zero_grad, backward, step.",
                    "A lista tem os 4 nessa ordem."],
         "x": "Você escreve só o forward e a perda no <code>training_step</code>; o Trainer cuida de zero_grad, backward e step, e de mover tudo para a GPU."},
        {"k": "saida", "pergunta": "<code>L.Trainer(accelerator=\"gpu\", devices=4, precision=\"16-mixed\")</code>, com lotes de 32 em cada GPU. Qual o lote efetivo de cada passo?",
         "codigo": c('''
            config = {"accelerator": "gpu", "devices": 4, "precision": "16-mixed"}
            lote_por_gpu = 32
            print(config["devices"] * lote_por_gpu)
         '''),
         "opcoes": ["128", "32", "36", "8"],
         "correta": 0,
         "porques": ["", "32 é o lote de uma GPU.", "Somar não é a conta.", "8 é 32 / 4."],
         "passos": ["Cada GPU processa 32.",
                    "4 GPUs.",
                    "4 × 32 = <code>128</code>."],
         "x": "Com várias GPUs, cada uma processa o seu lote e os gradientes são combinados. Passar de 1 para 4 GPUs, ou ligar a precisão mista, é só configuração."},
        {"k": "saida", "pergunta": "<code>ModelCheckpoint(monitor=\"val_loss\", mode=\"min\", save_top_k=2)</code> guarda os 2 melhores checkpoints. De quais épocas?",
         "codigo": c('''
            val_losses = {0: 0.9, 1: 0.6, 2: 0.7, 3: 0.55, 4: 0.58}
            top2 = sorted(val_losses, key=val_losses.get)[:2]
            print(sorted(top2))
         '''),
         "opcoes": ["[3, 4]", "[1, 3]", "[0, 1]", "[3, 1]"],
         "correta": 0,
         "porques": ["", "A época 1 (0.6) é a terceira melhor.", "As épocas 0 e 1 têm as piores perdas.", "A época 4 (0.58) é melhor que a 1."],
         "passos": ["As duas menores: 0.55 (época 3) e 0.58 (época 4).",
                    "Ordenando:",
                    "Sai <code>[3, 4]</code>."],
         "x": "O callback acompanha a métrica registrada com <code>self.log(\"val_loss\", ...)</code> e mantém só os melhores arquivos."},
        {"k": "lacuna", "pergunta": "No LightningModule, o otimizador é definido num método próprio. Complete.",
         "codigo": c('''
            class Modulo:
                def ____(self):
                    return {"otimizador": "Adam", "lr": 1e-3}

            print(Modulo().configure_optimizers()["lr"])
         '''),
         "opcoes": ["configure_optimizers", "training_step", "forward", "__init__"], "correta": 0, "saida": "0.001",
         "porques": ["", "Sem <code>configure_optimizers</code>, a chamada dá AttributeError.", "Sem <code>configure_optimizers</code>, AttributeError.", "<code>__init__</code> não pode devolver um dicionário: TypeError."],
         "passos": ["O print chama <code>configure_optimizers()</code>.",
                    "Ele devolve o dicionário.",
                    "Sai <code>0.001</code>."],
         "x": "<code>configure_optimizers</code> devolve o otimizador (e, se quiser, o agendador). O Trainer o chama na hora certa."},
        {"k": "lacuna", "pergunta": "Complete para registrar a perda de validação (num módulo de brinquedo que imita o do Lightning).",
         "codigo": c('''
            class Modulo:
                def __init__(self):
                    self.registros = {}

                def log(self, nome, valor):
                    self.registros[nome] = valor

                def validation_step(self, perda):
                    self.____("val_loss", perda)

            m = Modulo()
            m.validation_step(0.42)
            print(m.registros)
         '''),
         "opcoes": ["log", "registros", "validation_step", "print"], "correta": 0, "saida": "{'val_loss': 0.42}",
         "porques": ["", "<code>registros</code> é um dicionário e não pode ser chamado: TypeError.", "<code>validation_step</code> recebe 1 argumento, e não 2: TypeError.", "O módulo não tem <code>print</code>: AttributeError."],
         "passos": ["<code>self.log</code> guarda o valor.",
                    "registros[\"val_loss\"] = 0.42.",
                    "Sai <code>{'val_loss': 0.42}</code>."],
         "x": "<code>self.log</code> manda o valor para o logger (o TensorBoard, por exemplo) e para os callbacks, como o early stopping e o checkpoint."},
        {"k": "erro", "pergunta": "O Trainer precisa receber a perda de cada passo para fazer o backward. Em qual linha está o erro?",
         "codigo": c('''
            def training_step(batch):
                perda = sum(batch) / len(batch)

            def trainer(lotes):
                perdas = [training_step(l) for l in lotes]
                return [round(p, 2) for p in perdas]

            print(trainer([[1.0, 2.0], [3.0, 5.0]]))
         '''),
         "linha": 2, "correcao": "    return sum(batch) / len(batch)", "saida": "[1.5, 4.0]",
         "passos": ["Na linha 2, a função calcula mas não devolve: o retorno é None.",
                    "<code>round(None)</code> dá TypeError.",
                    "Com <code>return</code>: <code>[1.5, 4.0]</code>."],
         "x": "Se o <code>training_step</code> não devolve a perda, o Trainer não tem o que derivar. O retorno é a perda (ou um dicionário com a chave \"loss\")."},
        {"k": "erro", "pergunta": "O módulo herda de uma base que prepara os registros, como o LightningModule. Em qual linha está o erro?",
         "codigo": c('''
            class Base:
                def __init__(self):
                    self.registros = {}


            class Classificador(Base):
                def __init__(self):
                    Base.__init__
                    self.camadas = 2


            c = Classificador()
            print(c.camadas, c.registros)
         '''),
         "linha": 8, "correcao": "        super().__init__()", "saida": "2 {}",
         "passos": ["Na linha 8, <code>Base.__init__</code> só cita o método, sem chamar.",
                    "<code>registros</code> nunca é criado: AttributeError.",
                    "Com <code>super().__init__()</code>: <code>2 {}</code>."],
         "x": "Sem chamar <code>super().__init__()</code>, a parte da classe base nunca é preparada. No Lightning, isso dá erro ao registrar camadas e métricas."},
        {"k": "conceito", "pergunta": "O que você escreve num <code>training_step</code>?",
         "codigo": c('''
            class Classificador(L.LightningModule):
                def training_step(self, batch, idx):
                    x, y = batch
                    perda = nn.functional.cross_entropy(self.rede(x), y)
                    self.log("perda_treino", perda)
                    return perda
         '''),
         "opcoes": ["Pegar o lote, calcular a saída e a perda, e devolver a perda", "O loop pelas épocas", "As chamadas de backward e step", "A cópia dos dados para a GPU"],
         "correta": 0,
         "porques": ["", "O loop é do Trainer.", "Backward e step são do Trainer.", "A cópia para a GPU é do Trainer."],
         "passos": ["Você escreve: pegar x e y, calcular a saída e a perda.",
                    "E devolve a perda; o resto é do Trainer."],
         "x": "O resto (loop, backward, step, dispositivo) é infraestrutura, e fica com o Trainer."},
        {"k": "conceito", "pergunta": "Qual a principal vantagem do Lightning?",
         "opcoes": ["Separa o código do modelo da infraestrutura (loop, GPU, logs, checkpoints), que vira configuração", "Treina modelos sem dados", "É mais rápido que o PyTorch em qualquer caso", "Substitui o PyTorch"],
         "correta": 0,
         "porques": ["", "Ele precisa de dados.", "Ele roda o mesmo PyTorch por baixo.", "Ele organiza o PyTorch, sem substituir."],
         "passos": ["O modelo fica no LightningModule.",
                    "Loop, GPU, logs e checkpoints viram configuração do Trainer."],
         "x": "Por baixo, continua sendo PyTorch: o mesmo modelo, com menos código repetido."},
    ],
}
