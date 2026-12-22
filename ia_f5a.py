# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 5 (parte A): teoria dos LLMs, ferramentas e primeiras aplicações."""
from lesson_factory import *

AULAS = {}

AULAS["Tokenização e embeddings"] = aula(
    35,
    "Um LLM não lê letras nem palavras: lê <b>tokens</b>, pedaços de texto que viram números. E cada número vira um vetor, o embedding, onde palavras de sentido parecido ficam perto. Entender esses dois passos explica por que modelos erram contas de letras e por que “rei − homem + mulher ≈ rainha”.",
    ["entender tokenização por subpalavras (BPE);", "contar tokens e estimar custo;", "entender embeddings como vetores de significado."],
    ["Dicionários (Fase 1), vetores e produto escalar (Matemática)."],
    [
        chute("Por que muitos LLMs erram ao contar quantas letras “r” há em “carrossel”?", ["Porque não sabem português.", "Porque não veem letras: veem tokens como “car” e “rossel”.", "Porque a pergunta é difícil demais."], 1,
              ["Sabem bastante português.", "Isso! A palavra chega em pedaços, e as letras de dentro de cada pedaço não ficam visíveis.", "Para uma pessoa é fácil; o obstáculo é a representação."],
              "O que o modelo enxerga é a sequência de tokens, não a de caracteres."),
        texto('Por que pedaços, e não palavras ou letras',
              '<p>O curso da Hugging Face compara três jeitos de cortar um texto:</p><ul><li><b>Por palavras.</b> O '
              'vocabulário fica enorme: só o inglês tem mais de 500 mil palavras. “Gato” e “gatos” viram itens sem '
              'nenhuma ligação, e uma palavra que não apareceu no treino vira “desconhecida”.</li><li><b>Por '
              'letras.</b> O vocabulário é pequeno e quase nada fica de fora. Em troca, cada letra diz pouco, e uma '
              'única palavra pode ocupar dez posições ou mais.</li><li><b>Por subpalavras.</b> É o meio-termo usado '
              'nos LLMs: palavras comuns ficam inteiras, e as raras são montadas com pedaços.</li></ul>'
              + '<p><b>Quem escolhe os pedaços são os dados.</b> O BPE nasceu como técnica de compressão de textos. O '
              'treino dele começa só com caracteres e repete um passo: achar o par de vizinhos mais frequente e '
              'juntá-lo num símbolo novo. No exemplo do curso, o corpus tem cinco palavras com estas frequências: '
              'hug (10), pug (5), pun (12), bun (4) e hugs (5). O par “u g” aparece 10 + 5 + 5 = 20 vezes e é o '
              'primeiro a ser unido. Depois vêm “u n” (16) e “h ug” (15).</p>'
              + '<p><b>Treinar é diferente de usar.</b> O treino produz uma lista de fusões <b>em ordem</b>. Para '
              'cortar um texto novo, o tokenizador aplica essa lista, na mesma ordem. As frequências do texto novo '
              'não contam:</p>'
              + py('fusoes = [("u", "g"), ("u", "n"), ("h", "ug")]  # aprendidas no treino\n\ndef cortar(palavra):\n    s = " ".join(palavra)                 # "b u g"\n    for a, b in fusoes:\n        s = s.replace(f"{a} {b}", a + b)  # atalho que basta neste exemplo\n    return s.split()\n\nprint(cortar("hugs"))  # [\'hug\', \'s\']\nprint(cortar("bug"))   # [\'b\', \'ug\']: nunca vista, mas montável')
              + '<p><b>E os acentos e emojis?</b> Na prática, o BPE costuma partir dos <b>bytes</b> do texto em '
              'UTF-8, e não das letras. Um byte só tem 256 valores possíveis, então não existe símbolo '
              'desconhecido. “Coração” tem 7 letras e 9 bytes, porque “ç” e “ã” ocupam 2 cada um. As primeiras '
              'fusões costumam juntar de novo esses bytes.</p>'
              + '<p><b>Por que outras línguas custam mais.</b> Os textos de treino são, em grande maioria, em inglês, '
              'e as fusões refletem isso. Jurafsky e Martin passaram uma receita pelo tokenizador do GPT-4o. Em '
              'inglês, 14 palavras viraram 19 tokens. Em espanhol, 16 palavras viraram <b>33</b>, porque palavras '
              'comuns, como “hondo” e “jugo”, foram partidas. O mesmo conteúdo ocupa mais contexto e custa mais. O '
              'português sofre do mesmo problema.</p>'
              + '<p><b>No primeiro exercício,</b> você escreve um passo do treino: contar os pares e juntar o '
              'vencedor. Num LLM, esse passo se repete dezenas de milhares de vezes, até chegar a vocabulários de '
              '50 mil a 200 mil tokens.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/2.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 2, “Words and Tokens”</a>, <a '
              'href="https://huggingface.co/learn/llm-course/chapter2/4" target="_blank" rel="noopener">Hugging '
              'Face, LLM Course, “Tokenizers”</a> e <a href="https://huggingface.co/learn/llm-course/chapter6/5" '
              'target="_blank" rel="noopener">“Byte-Pair Encoding tokenization”</a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford) e Hugging Face'),
        texto('O significado vem da vizinhança',
              '<p>O número de um token é só uma posição no vocabulário: o 500 não é parecido com o 501. O '
              'significado fica numa tabela com uma linha de números para cada token. O <b>embedding</b> é essa '
              'linha, e transformar o número em vetor é apenas buscá-la.</p>'
              + '<p><b>De onde vêm os números?</b> De uma ideia dos anos 1950: palavras que aparecem em contextos '
              'parecidos têm significados parecidos. Jurafsky e Martin mostram isso com “ongchoi”, uma palavra de '
              'origem cantonesa. Ela aparece refogada com alho, servida sobre arroz, com folhas e molhos salgados. '
              'Espinafre também. Sem dicionário, você já desconfia que é uma verdura. Um programa pode fazer o '
              'mesmo contando vizinhos:</p>'
              + py('vizinhos = {\n    "ongchoi":   {"alho", "arroz", "folhas", "molho"},\n    "espinafre": {"alho", "arroz", "folhas", "feira"},\n    "caminhão":  {"estrada", "motor", "feira"},\n}\nfor p in ("espinafre", "caminhão"):\n    print(p, len(vizinhos["ongchoi"] & vizinhos[p]))\n# espinafre 3\n# caminhão 0')
              + '<p><b>De contar para prever.</b> Contagens geram vetores com dezenas de milhares de posições, quase '
              'todas zero. O word2vec, de 2013, trocou a contagem por um jogo de adivinhação: esta palavra costuma '
              'aparecer perto daquela? Os pares que ocorrem no texto são os exemplos positivos, e palavras '
              'sorteadas são os negativos. Ninguém precisa rotular nada. A resposta do jogo é descartada, e os '
              '<b>pesos aprendidos</b> viram os embeddings, com 50 a 1000 números cada. Num LLM, a tabela é '
              'aprendida junto com o resto da rede, tentando prever o próximo token.</p>'
              + '<p><b>Ninguém escolhe o que cada número significa.</b> As dimensões não têm rótulos como “realeza” '
              'ou “gênero”. O que se interpreta é a posição relativa: quem está perto de quem, e em que '
              'direção.</p>'
              + '<p><b>O truque da analogia tem letra miúda.</b> Somar e subtrair vetores funciona bem com palavras '
              'frequentes e certas relações, como país e capital. Em outras, funciona pior. E o vetor mais próximo '
              'do resultado costuma ser uma das próprias palavras da pergunta. Por isso, o segundo exercício manda '
              'excluir as três usadas.</p>'
              + '<p><b>Dois limites.</b> Primeiro, nesse tipo de tabela cada palavra tem um só vetor: “banco” é o '
              'mesmo na praça e na agência. Resolver isso é o trabalho da atenção, tema da próxima aula. Segundo, o '
              'vetor aprende também os <b>preconceitos</b> do texto. Um estudo de 2016 encontrou, em embeddings '
              'treinados com notícias, estereótipos de gênero, como a associação de “recepcionista” a mulheres.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=DzpHeXVSC5I&t=1696s" target="_blank" rel="noopener">Stanford '
              'CS224N (2024), aula 1</a>, no canal Stanford Online, <b>de 28:16 a 41:08</b>: o significado das '
              'palavras e os vetores.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/5.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 5, “Embeddings”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/embeddings/obtaining-embeddings" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de ML, “Obtaining embeddings”</a> e <a '
              'href="https://arxiv.org/abs/1607.06520" target="_blank" rel="noopener">Bolukbasi et al. (2016) '
              '(resumo)</a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford) e Google'),
        ver("como o vídeo mostra o texto sendo quebrado em tokens"),
        nota("Do texto ao vetor", [
            ("Token", "pedaço de texto", "Pode ser palavra, parte de palavra ou pontuação. Em média, ~4 caracteres em inglês, um pouco menos em português."),
            ("BPE", "byte-pair encoding", "Começa com caracteres e junta, repetidamente, o par mais frequente."),
            ("ID do token", "número", "Posição no vocabulário (dezenas a centenas de milhares)."),
            ("Embedding", "vetor aprendido", "Uma linha de uma matriz grande; parecidos ficam próximos."),
            ("Similaridade de cosseno", "proximidade", "Mede o quanto dois embeddings apontam para o mesmo lado."),
        ], rot="Agora sim, os conceitos"),
        cod("Um passo de BPE", "Implemente o coração do BPE: conte os pares de símbolos vizinhos em todas as palavras e devolva o mais frequente; depois junte esse par em todas as palavras.",
            '''
from collections import Counter

def par_mais_frequente(palavras):
    return None

def juntar(palavras, par):
    return palavras

palavras = [list("baixa"), list("baixo"), list("caixa")]
par = par_mais_frequente(palavras)
print(par, juntar(palavras, par))
''',
            [("Par mais frequente", "assert par_mais_frequente([list('baixa'), list('baixo'), list('caixa')]) == ('a', 'i')"),
             ("Junta o par", "r = juntar([list('baixa'), list('caixa')], ('a', 'i'))\nassert r == [['b', 'ai', 'x', 'a'], ['c', 'ai', 'x', 'a']], f'r = {r}'"),
             ("Segunda rodada", "p = [list('baixa'), list('baixo'), list('caixa')]\np = juntar(p, par_mais_frequente(p))\nassert par_mais_frequente(p) == ('ai', 'x')")],
            '''
from collections import Counter

def par_mais_frequente(palavras):
    cont = Counter()
    for p in palavras:
        for a, b in zip(p, p[1:]):
            cont[(a, b)] += 1
    return cont.most_common(1)[0][0] if cont else None

def juntar(palavras, par):
    novas = []
    for p in palavras:
        out, i = [], 0
        while i < len(p):
            if i < len(p) - 1 and (p[i], p[i + 1]) == par:
                out.append(p[i] + p[i + 1])
                i += 2
            else:
                out.append(p[i])
                i += 1
        novas.append(out)
    return novas

palavras = [list("baixa"), list("baixo"), list("caixa")]
par = par_mais_frequente(palavras)
print(par, juntar(palavras, par))
''', ["Conte com <code>zip(p, p[1:])</code>.", "Ao juntar, percorra com índice e pule dois quando achar o par."]),
        cod("Analogia com embeddings", "Com os embeddings de brinquedo abaixo, calcule <code>rei − homem + mulher</code> e descubra, pela similaridade de cosseno, a palavra mais próxima (sem contar as três usadas).",
            '''
import math

emb = {
    "rei":    [0.9, 0.8, 0.1],
    "rainha": [0.9, 0.1, 0.8],
    "homem":  [0.1, 0.9, 0.1],
    "mulher": [0.1, 0.2, 0.9],
    "maçã":   [0.0, 0.1, 0.1],
}

def cosseno(a, b):
    return 0.0

alvo = None
resposta = None
print(resposta)
''',
            [("Cosseno", "assert abs(cosseno([1, 0], [1, 1]) - 0.7071) < 1e-3"), ("Responde rainha", "assert resposta == 'rainha', f'resposta = {resposta}'")],
            '''
import math

emb = {
    "rei":    [0.9, 0.8, 0.1],
    "rainha": [0.9, 0.1, 0.8],
    "homem":  [0.1, 0.9, 0.1],
    "mulher": [0.1, 0.2, 0.9],
    "maçã":   [0.0, 0.1, 0.1],
}

def cosseno(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

alvo = [r - h + m for r, h, m in zip(emb["rei"], emb["homem"], emb["mulher"])]
candidatas = {p: v for p, v in emb.items() if p not in ("rei", "homem", "mulher")}
resposta = max(candidatas, key=lambda p: cosseno(alvo, candidatas[p]))
print(resposta)
''', ["Some posição a posição: <code>[r - h + m for r, h, m in zip(...)]</code>.", "Use <code>max</code> com <code>key</code> sobre as candidatas."], rot="Mão no código · nível 2"),
        erros([("Achar que 1 token = 1 palavra.", "Conte com o tokenizador do modelo; textos em português costumam gastar mais tokens que em inglês."), ("Comparar embeddings de modelos diferentes.", "Cada modelo tem seu espaço; não misture."), ("Esquecer que custo e limite de contexto são em tokens.", "Estime tokens antes de enviar textos longos.")]),
        ponte("Onde isso aparece", "<p>Preço de API é por milhão de tokens; a janela de contexto é em tokens; a busca semântica de um RAG compara embeddings. Tokenização e embeddings são a porta de entrada de tudo que vem depois nesta fase.</p>"),
        quiz([
            ("O que o BPE faz repetidamente?", ["Remove palavras raras.", "Junta o par de símbolos mais frequente.", "Traduz o texto."], 1, "Constrói o vocabulário."),
            ("Embeddings de palavras parecidas:", ["Ficam próximos.", "São iguais.", "São perpendiculares sempre."], 0, "Vizinhos no espaço."),
            ("Por que textos em português custam mais tokens?", ["O português é mais longo sempre.", "Os tokenizadores foram treinados com mais inglês e quebram o português em mais pedaços.", "Não custam."], 1, "Vocabulário enviesado para o inglês."),
        ]),
    ],
    ["LLMs leem tokens (pedaços de palavras), não letras.", "BPE junta os pares mais frequentes para montar o vocabulário.", "Embeddings são vetores em que significados próximos ficam perto."],
    "Mecanismo de atenção (aula-piloto).",
    livro=("HF:chapter2/4", "LLM Course, capítulo 2, seção “Tokenizers”", "Que tipos de tokenização o curso compara?"))

AULAS["Arquitetura Transformer"] = aula(
    40,
    "Em 2017, um artigo chamado “Attention Is All You Need” propôs uma arquitetura que mudou a IA. Todo LLM atual é uma pilha de blocos iguais: atenção para trocar informação entre tokens, uma rede neural para processar cada token, normalização e conexões residuais.",
    ["montar o bloco de um Transformer;", "entender as conexões residuais;", "seguir um token do texto até a previsão da próxima palavra."],
    ["Mecanismo de atenção, redes neurais e LayerNorm."],
    [
        chute("O que sai da última camada de um LLM, para cada posição?", ["A próxima palavra escrita.", "Uma nota (logit) para cada token do vocabulário.", "O embedding da palavra atual."], 1,
              ["A palavra só aparece depois de escolher o token.", "Isso! Um softmax sobre essas notas dá a probabilidade de cada próximo token.", "Isso é a entrada."],
              "Gerar texto = repetir: prever distribuição, escolher um token, acrescentar e prever de novo."),
        # Teoria tirada do artigo original (arXiv 1706.03762) e do Dive into Deep Learning (CC BY-SA 4.0).
        # Strings r"..." por causa do LaTeX: "\t" e "\f" numa string comum viram TAB e quebra de página.
        texto("O bloco, como o artigo o define",
              r"<p>No artigo “Attention Is All You Need” (Vaswani et al., 2017, seção 3.1), o codificador é uma pilha de N = 6 camadas "
              r"iguais. Cada camada tem duas subcamadas: a autoatenção multi-cabeça e uma rede feed-forward aplicada a cada posição. "
              r"Cada subcamada tem uma conexão residual seguida de normalização: a saída é $\text{LayerNorm}(x + \text{Subcamada}(x))$. "
              r"Para essa soma funcionar, todas as subcamadas e os embeddings produzem vetores da mesma dimensão, $d_{\text{model}} = 512$. "
              r"No decodificador, o tipo de bloco dos LLMs, a autoatenção é mascarada: a previsão da posição $i$ só depende das "
              r"posições anteriores.</p>"
              r"<p><b>A rede feed-forward</b> (seção 3.3): $\text{FFN}(x) = \max(0,\, xW_1 + b_1)W_2 + b_2$. São duas transformações "
              r"lineares com uma ReLU no meio, iguais em todas as posições e diferentes de uma camada para outra. A entrada e a saída "
              r"têm 512 dimensões e a camada interna tem $d_{ff} = 2048$, quatro vezes maior. É daí que vem o $d \times 4d$ do "
              r"exercício de contar parâmetros.</p>"
              r"<p><b>A saída</b> (seção 3.4): uma transformação linear seguida de softmax transforma a saída do decodificador em "
              r"probabilidades do próximo token. A mesma matriz de pesos é usada nos embeddings e nessa transformação final: é o "
              r"“embedding compartilhado” do exercício.</p>"
              r"<p><b>A posição:</b> o <i>Dive into Deep Learning</i> (seção 10.4) mostra que a autoatenção sem máscara não percebe a "
              r"ordem. Trocar a ordem das palavras só troca a ordem das saídas. Por isso o artigo soma um vetor de posição ao embedding "
              r"de cada token (seção 3.5).</p>"
              r"<p><b>Pre-norm e pós-norm:</b> o mesmo livro (seção 11.1.2) mostra que os modelos atuais aplicam a normalização antes "
              r"de cada subcamada: $H = X + \text{Attn}(\text{Norm}(X))$ e $Y = H + \text{FFN}(\text{Norm}(H))$. É a forma usada "
              r"no bloco da arquitetura logo abaixo. O artigo de 2017 usava a normalização depois da soma.</p>"
              r'<p><i>Fontes: <a href="https://arxiv.org/abs/1706.03762" target="_blank" rel="noopener">Vaswani et al., 2017, '
              r'seções 3.1, 3.3, 3.4 e 3.5</a> e <a href="https://d2l.ai/" target="_blank" rel="noopener">Dive into Deep Learning, '
              r"seções 10.4 e 11.1</a> (CC BY-SA 4.0).</i></p>",
              rot="Teoria · artigo original e Dive into Deep Learning"),
        # O canal Stanford Online não permite reprodução embutida: o trecho abre no YouTube, por isso é texto e não bloco "video".
        texto("Stanford CS224N: conexões residuais e LayerNorm",
              "<p><b>Stanford CS224N (2023), aula 8, “Self-Attention and Transformers”</b>, com John Hewitt, no canal oficial "
              "Stanford Online. Assista <b>de 58:05 a 1:04:06</b>, a parte sobre conexões residuais e LayerNorm.</p>"
              '<p><a class="lv2-ext" href="https://www.youtube.com/watch?v=LWMzyfvuehA&amp;t=3485s" target="_blank" rel="noopener">'
              "Abrir no YouTube em 58:05 ↗</a></p>"
              "<p><b>Sua missão enquanto assiste:</b></p>"
              "<ol><li>Por que o gradiente atravessa bem a conexão residual?</li>"
              "<li>No começo do treino, por que um bloco com residual se parece com a função identidade?</li>"
              "<li>O LayerNorm calcula média e desvio sobre quais valores?</li>"
              "<li>Para que serve o ε na fórmula?</li></ol>"
              "<details><summary>Assistiu? Conferir a missão</summary><div><ol>"
              "<li>No atalho a derivada é 1, porque ele é a identidade (59:43).</li>"
              "<li>Com pesos pequenos, a camada contribui pouco e o que passa é quase só a entrada (59:59).</li>"
              "<li>Sobre as <i>d</i> dimensões de um único vetor de palavra (1:02:00).</li>"
              "<li>Evitar que a conta exploda quando quase não há variação (1:03:14).</li>"
              "</ol></div></details>",
              rot="Aula de Stanford · trecho de 6 min"),
        nota("O bloco do Transformer (decodificador)", [
            ("Embedding + posição", "entrada", "Cada token vira um vetor que também carrega a posição."),
            (r"$x = x + \text{Atenção}(\text{LN}(x))$", "atenção com residual", "Os tokens trocam informação; o resultado é somado ao original."),
            (r"$x = x + \text{MLP}(\text{LN}(x))$", "rede por token", "Duas camadas lineares com ativação no meio, aplicadas a cada posição."),
            ("× N camadas", "pilha", "De 12 a mais de 100 blocos."),
            ("Cabeça de linguagem", "saída", "Projeção para o vocabulário + softmax."),
        ], rot="Agora sim, a arquitetura"),
        cod("Contando parâmetros de um Transformer", "Um bloco com dimensão d tem: atenção com 4 matrizes d×d (Q, K, V e saída) e MLP com duas matrizes d×4d e 4d×d (ignore vieses e normalizações). Calcule os parâmetros de um modelo com d = 768, 12 blocos e vocabulário de 50.257 tokens (embedding compartilhado com a saída).",
            '''
def parametros(d, blocos, vocab):
    return 0

print(parametros(768, 12, 50257))
''',
            [("Bloco = 12·d²", "assert parametros(10, 1, 0) == 1200"), ("Modelo do tamanho do GPT-2 pequeno", "assert parametros(768, 12, 50257) == 12 * 12 * 768 ** 2 + 50257 * 768, f'{parametros(768, 12, 50257)}'")],
            '''
def parametros(d, blocos, vocab):
    atencao = 4 * d * d
    mlp = 2 * d * 4 * d
    return blocos * (atencao + mlp) + vocab * d

print(parametros(768, 12, 50257))
''', ["Atenção: 4d². MLP: 8d². Total por bloco: 12d².", "Some o embedding: vocab × d."], exp="<p>Dá cerca de 124 milhões: o GPT-2 pequeno. Um modelo de 70 bilhões é a mesma conta com d e camadas muito maiores.</p>"),
        cod("Conexão residual", "Mostre por que a conexão residual ajuda: aplique 50 vezes uma “camada” que encolhe o sinal (multiplica por 0,5), com e sem residual (x = x + camada(x) normalizado por 1,5), e compare a norma final.",
            '''
import numpy as np

def camada(x):
    return 0.5 * x

x0 = np.ones(4)
sem = x0.copy()
com = None  # comece de x0.copy() e atualize dentro do laço
for _ in range(50):
    sem = camada(sem)
    # com residual: com = (com + camada(com)) / 1.5

print(np.linalg.norm(sem), np.linalg.norm(com))
''',
            [("Sem residual o sinal some", "import numpy as np\nassert np.linalg.norm(sem) < 1e-10"), ("Com residual o sinal sobrevive", "import numpy as np\nassert abs(np.linalg.norm(com) - 2.0) < 1e-9, f'{np.linalg.norm(com)}'")],
            '''
import numpy as np

def camada(x):
    return 0.5 * x

x0 = np.ones(4)
sem = x0.copy()
com = x0.copy()
for _ in range(50):
    sem = camada(sem)
    com = (com + camada(com)) / 1.5

print(np.linalg.norm(sem), np.linalg.norm(com))
''', ["Dentro do laço: <code>com = (com + camada(com)) / 1.5</code>."], rot="Mão no código · nível 2",
            exp="<p>O atalho residual deixa o sinal (e o gradiente) passar direto, mesmo quando a camada encolhe tudo. É isso que permite empilhar dezenas de blocos.</p>"),
        erros([("Achar que o Transformer “lê” da esquerda para a direita como uma RNN.", "Ele processa todos os tokens em paralelo; a máscara causal é que impede olhar o futuro."), ("Ignorar a MLP.", "Ela guarda boa parte dos parâmetros e do “conhecimento” do modelo."), ("Achar que mais camadas sempre ajudam.", "Escala exige equilíbrio entre largura, profundidade e dados.")]),
        ponte("Construa o seu", "<p>O vídeo “Let’s build GPT” do Andrej Karpathy constrói um Transformer do zero em algumas centenas de linhas de PyTorch. Depois desta aula e da aula de atenção, você tem todas as peças para acompanhar.</p>"),
        quiz([
            ("Quais são as duas subcamadas de um bloco?", ["Convolução e pooling.", "Atenção e MLP.", "LSTM e softmax."], 1, "Com LayerNorm e residuais."),
            ("Para que serve a conexão residual?", ["Deixar sinal e gradiente atravessarem muitas camadas.", "Reduzir parâmetros.", "Tokenizar."], 0, "Atalho."),
            ("Como um LLM gera texto?", ["Escreve a frase toda de uma vez.", "Prevê um token, acrescenta e repete.", "Copia do treino."], 1, "Autorregressivo."),
        ]),
    ],
    ["Transformer = pilha de blocos (atenção + MLP) com LayerNorm e residuais.", "A saída é uma distribuição sobre o vocabulário.", "Gera texto token a token."],
    "Pré-treino, fine-tuning e RLHF.",
    livro=("D2L:chapter_transformers/transformer-block", "Seção 11.1, “The Transformer Block”", "Qual a diferença entre pre-norm e pós-norm, segundo o livro?"))

AULAS["Pré-treino, fine-tuning e RLHF (visão geral)"] = aula(
    30,
    "Um LLM nasce em três etapas. No pré-treino, lê trilhões de tokens e aprende a continuar textos. No ajuste fino com instruções, aprende a responder pedidos. No alinhamento com preferências (RLHF, DPO), aprende quais respostas as pessoas preferem. Cada etapa muda o comportamento de um jeito diferente.",
    ["diferenciar pré-treino, ajuste supervisionado e alinhamento;", "entender o que são dados de preferência;", "saber por que um modelo base não segue instruções."],
    ["Arquitetura Transformer e função de perda."],
    [
        chute("Você pergunta a um modelo <b>base</b> (só pré-treinado): “Qual a capital da França?”. O que é provável?", ["Responde “Paris”.", "Continua o texto, por exemplo com outras perguntas de uma prova.", "Recusa responder."], 1,
              ["Pode acontecer, mas não é garantido.", "Isso! Ele aprendeu a continuar textos; listas de perguntas são continuações plausíveis.", "Recusas vêm do alinhamento."],
              "Seguir instruções é aprendido depois, no ajuste fino."),
        texto('Três sinais de treino diferentes',
              '<p><b>O pré-treino ensina a continuar textos.</b> A cada posição, o modelo dá uma probabilidade a '
              'cada token possível, e a perda é menor quanto maior for a do token que veio de verdade. Ninguém '
              'rotula nada: o próprio texto é o gabarito. A escala é enorme. O maior Llama 3, de 405 bilhões de '
              'parâmetros, foi pré-treinado com 15,6 trilhões de tokens.</p>'
              + '<p><b>Por que isso não basta.</b> O objetivo do treino é acertar a próxima palavra, e não ajudar '
              'alguém. Jurafsky e Martin citam um caso dos primeiros trabalhos com o GPT: diante de uma pergunta, o '
              'modelo respondeu com outra pergunta parecida. Como continuação de texto, faz sentido. Como resposta, '
              'não.</p>'
              + '<p><b>1. Ajuste supervisionado (SFT).</b> O treino continua com a mesma perda, agora em exemplos de '
              'instrução e resposta. O detalhe é que o erro é calculado <b>só nos tokens da resposta</b>; a '
              'instrução entra como contexto. Os dados são muito menores: no máximo milhões de exemplos, em vez de '
              'trilhões de tokens. No estudo LIMA, mil exemplos bem escolhidos já bastaram para um modelo seguir '
              'instruções bem. Os autores sugerem que quase todo o conhecimento vem do pré-treino.</p>'
              + '<p><b>2. Preferências.</b> Escrever a resposta ideal é difícil; escolher a melhor entre duas é '
              'fácil. As pessoas comparam, em vez de dar notas, porque cada uma usa uma régua diferente. Um '
              '<b>modelo de recompensa</b> aprende então a dar uma nota a cada resposta, de modo que a diferença '
              'entre as notas explique as escolhas:</p>'
              + py('import math\n\ndef chance_de_preferir(nota_a, nota_b):\n    return 1 / (1 + math.exp(-(nota_a - nota_b)))\n\nprint(chance_de_preferir(1, 1))            # 0.5: empate\nprint(round(chance_de_preferir(3, 1), 2))  # 0.88: A é a favorita')
              + '<p>É a mesma sigmoide da regressão logística, aplicada à diferença das notas. É por isso que os '
              'dados vão em <b>pares</b>, com a preferida e a rejeitada. É o que você vai montar no exercício.</p>'
              + '<p><b>3. Otimizar, com uma coleira.</b> No <b>RLHF</b>, o modelo gera respostas, recebe a nota e é '
              'ajustado para ganhar notas maiores. Sem freio, ele pode acabar em textos sem sentido que enganam o '
              'avaliador. Por isso, a recompensa desconta o quanto ele se afastou do modelo inicial. O <b>DPO</b> '
              'busca o mesmo objetivo por um atalho: treina direto nos pares, aumentando a chance da preferida e '
              'reduzindo a da rejeitada, sem modelo de recompensa separado.</p>'
              + '<p><b>O efeito.</b> No trabalho do InstructGPT, avaliadores preferiram as respostas de um modelo '
              'ajustado de 1,3 bilhão de parâmetros às do GPT-3 original, de 175 bilhões. O ajuste usou menos de 2% '
              'da computação e dos dados do pré-treino. A OpenAI descreve isso como destravar capacidades que já '
              'existiam. O modelo aprende, porém, as preferências de quem avaliou, e ainda inventa fatos.</p>'
              + '<p><b>Uma etapa mais recente.</b> O livro inclui o aprendizado por reforço com recompensas '
              'verificáveis (RLVR). Em tarefas de matemática e programação, a nota não vem de pessoas: basta '
              'conferir se a resposta está certa.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=35X6zlhoCy4&t=2237s" target="_blank" rel="noopener">Stanford '
              'CS224N (2024), aula 10</a>, no canal Stanford Online, <b>de 37:17 a 57:12</b>: o RLHF, do modelo de '
              'recompensa às dificuldades práticas.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/8.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 8, “Post-training”</a>, <a href="https://openai.com/index/instruction-following/" '
              'target="_blank" rel="noopener">OpenAI, “Aligning language models to follow instructions”</a>, <a '
              'href="https://huggingface.co/blog/rlhf" target="_blank" rel="noopener">Hugging Face, “Illustrating '
              'Reinforcement Learning from Human Feedback”</a>, <a href="https://arxiv.org/abs/2305.18290" '
              'target="_blank" rel="noopener">Rafailov et al. (2023), DPO (resumo)</a>, <a '
              'href="https://arxiv.org/abs/2305.11206" target="_blank" rel="noopener">Zhou et al. (2023), LIMA '
              '(resumo)</a> e <a href="https://arxiv.org/abs/2407.21783" target="_blank" rel="noopener">Meta '
              '(2024), <i>The Llama 3 Herd of Models</i></a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford), OpenAI e Hugging Face'),
        tabela("As três etapas", ["Etapa", "Dados", "Objetivo"], [
            ["Pré-treino", "trilhões de tokens da web, livros, código", "prever o próximo token"],
            ["Ajuste supervisionado (SFT)", "milhares a milhões de pares instrução → resposta", "seguir instruções"],
            ["Alinhamento (RLHF, DPO)", "pares de respostas com a preferida marcada", "preferir respostas úteis, honestas e seguras"],
        ]),
        nota("Os termos", [
            ("Modelo base", "só pré-treino", "Continua textos."),
            ("Modelo instruct/chat", "ajustado", "Responde pedidos."),
            ("Modelo de recompensa", "RLHF", "Aprende a dar nota às respostas a partir das preferências humanas."),
            ("DPO", "otimização direta de preferências", "Usa os pares de preferência sem treinar um modelo de recompensa separado."),
        ]),
        cod("Dados de preferência", "Transforme as avaliações humanas em pares (prompt, preferida, rejeitada): para cada prompt, a resposta de maior nota é a preferida e a de menor, a rejeitada. Ignore prompts com notas empatadas.",
            '''
avaliacoes = [
    ("Explique RAG", "RAG busca documentos e usa no prompt.", 5),
    ("Explique RAG", "É uma sigla.", 1),
    ("Resuma o texto", "Resumo A", 3),
    ("Resuma o texto", "Resumo B", 3),
]

def pares(avaliacoes):
    return []

print(pares(avaliacoes))
''',
            [("Um par válido", "assert pares(avaliacoes) == [('Explique RAG', 'RAG busca documentos e usa no prompt.', 'É uma sigla.')], f'{pares(avaliacoes)}'")],
            '''
avaliacoes = [
    ("Explique RAG", "RAG busca documentos e usa no prompt.", 5),
    ("Explique RAG", "É uma sigla.", 1),
    ("Resuma o texto", "Resumo A", 3),
    ("Resuma o texto", "Resumo B", 3),
]

def pares(avaliacoes):
    por_prompt = {}
    for p, r, n in avaliacoes:
        por_prompt.setdefault(p, []).append((n, r))
    saida_pares = []
    for p, lista in por_prompt.items():
        lista.sort()
        if lista[0][0] != lista[-1][0]:
            saida_pares.append((p, lista[-1][1], lista[0][1]))
    return saida_pares

print(pares(avaliacoes))
''', ["Agrupe por prompt num dicionário de listas (nota, resposta).", "Ordene e pegue a maior e a menor, se forem diferentes."]),
        erros([("Usar um modelo base esperando um assistente.", "Escolha a versão instruct/chat."), ("Achar que ajuste fino ensina muitos fatos novos.", "Ele ajusta comportamento e formato; conhecimento novo é mais barato via RAG."), ("Dados de preferência de baixa qualidade.", "O modelo aprende exatamente o que os rotuladores preferiram, inclusive vieses.")]),
        ponte("Na prática", "<p>Você raramente vai pré-treinar um modelo: custa milhões. Mas ajustar um modelo aberto com instruções do seu domínio (SFT com LoRA) ou com preferências (DPO, com a biblioteca TRL) cabe numa GPU do Colab. As próximas aulas mostram as ferramentas.</p>"),
        quiz([
            ("O pré-treino ensina o modelo a:", ["Seguir instruções.", "Prever o próximo token.", "Recusar pedidos perigosos."], 1, "Objetivo de linguagem."),
            ("O que são dados de preferência?", ["Respostas com a melhor marcada em relação a outra.", "Textos da web.", "Pesos do modelo."], 0, "Comparações."),
            ("Para ensinar fatos da sua empresa, o mais barato costuma ser:", ["Pré-treinar.", "RAG.", "RLHF."], 1, "Busca + prompt."),
        ]),
    ],
    ["Pré-treino: prever tokens. SFT: seguir instruções. Alinhamento: preferências.", "Modelos base continuam textos; modelos instruct respondem.", "Ajuste fino muda comportamento; RAG traz conhecimento."],
    "Hugging Face: modelos, datasets e transformers.",
    livro=("HF:chapter1/4", "LLM Course, capítulo 1, “How do Transformers work?”, parte “Transfer Learning”", "Que motivos o curso dá para ajustar um modelo pronto em vez de treinar do zero?"))

AULAS["Hugging Face: modelos, datasets e transformers"] = aula(
    25,
    "Mais de um milhão de modelos, centenas de milhares de datasets, todos acessíveis com duas linhas de código. O Hugging Face é o GitHub da IA, e a biblioteca <code>transformers</code> é a forma padrão de baixar, rodar e ajustar modelos abertos.",
    ["usar <code>pipeline</code> para tarefas prontas;", "carregar tokenizador e modelo separadamente;", "carregar datasets e ler um model card."],
    ["Tokenização e Transformer."],
    [
        chute("O que você deve ler antes de usar um modelo do Hugging Face num produto?", ["Só o número de downloads.", "O model card: licença, dados de treino, limitações e uso pretendido.", "Nada."], 1,
              ["Popularidade não garante licença nem adequação.", "Isso! A licença pode proibir uso comercial, e as limitações dizem onde ele falha.", "Usar sem ler pode virar problema legal."],
              "Licença primeiro, desempenho depois."),
        texto('O que o pipeline esconde',
              '<p>Uma chamada a <code>pipeline</code> parece uma etapa só, mas são três. Saber quais são ajuda '
              'quando o resultado sai estranho ou quando você precisar trocar uma peça.</p>'
              + '<p><b>1. Tokenizador.</b> Corta o texto e troca cada pedaço pelo seu número. Isso precisa ser feito '
              'exatamente como no pré-treino, e por isso o tokenizador é baixado junto com o modelo, pelo mesmo '
              'nome. Como as frases de um lote têm tamanhos diferentes, as curtas são completadas com um token de '
              'preenchimento. A <b>máscara de atenção</b> marca com 0 essas posições, para o modelo ignorá-las.</p>'
              + '<p><b>2. Modelo.</b> O corpo da rede devolve um vetor para cada token. No exemplo do curso, duas '
              'frases de 16 tokens geram uma saída (2, 16, 768). Por cima vem a <b>cabeça</b>, uma ou poucas '
              'camadas que transformam esses vetores na resposta da tarefa. O nome da classe diz qual cabeça você '
              'está pedindo: <code>AutoModelForCausalLM</code> prevê o próximo token; '
              '<code>AutoModelForSequenceClassification</code>, a classe do texto.</p>'
              + '<p><b>3. Pós-processamento.</b> A saída são notas brutas, os <b>logits</b>, e não probabilidades. O '
              'softmax faz a conversão. Com os números do curso, para uma frase em que alguém diz que esperou a '
              'vida toda por aquilo:</p>'
              + py('import numpy as np\nlogits = np.array([-1.5607, 1.6123])  # negativo, positivo\np = np.exp(logits) / np.exp(logits).sum()\nprint(p.round(2))  # [0.04 0.96]')
              + '<p><b>O model card.</b> É o arquivo README do modelo. A ideia vem de um artigo de 2018, que propôs '
              'que todo modelo publicado diga para que serve, como foi avaliado e em que situações não deve ser '
              'usado. No Hub, o topo do arquivo traz campos padronizados, como licença, idiomas e dados de treino. '
              'São eles que alimentam os filtros da busca. O exercício faz esse filtro à mão.</p>'
              + '<p><b>Baixar pesos pode executar código.</b> O formato pickle, muito usado no PyTorch, é uma '
              'sequência de instruções, e abrir um arquivo malicioso pode rodar comandos no seu computador. O '
              'formato <b>safetensors</b> foi criado para guardar tensores sem esse risco. Prefira modelos nesse '
              'formato e de autores em quem você confia.</p>'
              + '<p><b>Datasets maiores que a memória.</b> A biblioteca datasets guarda os dados em disco, no formato '
              'Arrow, e só lê os trechos necessários. No exemplo da documentação, a Wikipédia em inglês, com 18 GB, '
              'ocupou cerca de 50 MB de RAM ao ser aberta.</p>'
              + '<p><i>Fontes: <a href="https://huggingface.co/learn/llm-course/chapter2/2" target="_blank" '
              'rel="noopener">Hugging Face, LLM Course, “Behind the pipeline”</a>, <a '
              'href="https://huggingface.co/learn/llm-course/chapter2/5" target="_blank" rel="noopener">“Handling '
              'multiple sequences”</a>, <a href="https://huggingface.co/docs/hub/model-cards" target="_blank" '
              'rel="noopener">documentação do Hub sobre model cards</a>, <a '
              'href="https://huggingface.co/docs/hub/security-pickle" target="_blank" rel="noopener">sobre '
              'pickle</a>, <a href="https://huggingface.co/docs/datasets/about_arrow" target="_blank" '
              'rel="noopener">documentação do Datasets sobre Arrow</a> e <a href="https://arxiv.org/abs/1810.03993" '
              'target="_blank" rel="noopener">Mitchell et al. (2018) (resumo)</a>.</i></p>',
              rot='Teoria · curso e documentação do Hugging Face'),
        nota("As peças", [
            ("<code>pipeline(\"sentiment-analysis\")</code>", "tarefa pronta", "Baixa um modelo padrão e roda."),
            ("<code>AutoTokenizer.from_pretrained(nome)</code>", "tokenizador", "Sempre o do mesmo modelo."),
            ("<code>AutoModelForCausalLM.from_pretrained(nome)</code>", "modelo", "Pesos baixados e guardados em cache."),
            ("<code>load_dataset(\"nome\")</code>", "datasets", "Com <code>streaming=True</code> para os grandes."),
            ("Model card", "documentação", "Licença, dados, avaliações e limites."),
        ]),
        lab("Seu primeiro modelo do Hub", '''
from transformers import pipeline

classificador = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")
print(classificador(["Adorei o atendimento!", "Produto chegou quebrado."]))

gerador = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
mensagens = [{"role": "user", "content": "Explique o que é um token em uma frase."}]
print(gerador(mensagens, max_new_tokens=60)[0]["generated_text"][-1]["content"])
''', corpo="<p>Rode no Colab (<code>pip install transformers</code>):</p>", exps=["Leia o model card do Qwen2.5-0.5B: qual a licença?", "Troque por outro modelo pequeno e compare as respostas."]),
        cod("Escolhendo um modelo", "Filtre a lista de modelos: licença que permite uso comercial (apache-2.0 ou mit), tamanho até 3 bilhões de parâmetros, e ordene pelo resultado no benchmark, do maior para o menor. Devolva os nomes.",
            '''
modelos = [
    {"nome": "a", "licenca": "apache-2.0", "bilhoes": 1.5, "nota": 61},
    {"nome": "b", "licenca": "cc-by-nc-4.0", "bilhoes": 1.0, "nota": 70},
    {"nome": "c", "licenca": "mit", "bilhoes": 3.0, "nota": 66},
    {"nome": "d", "licenca": "apache-2.0", "bilhoes": 7.0, "nota": 75},
]

def escolher(modelos):
    return []

print(escolher(modelos))
''',
            [("Filtra e ordena", "assert escolher(modelos) == ['c', 'a'], f'{escolher(modelos)}'")],
            '''
modelos = [
    {"nome": "a", "licenca": "apache-2.0", "bilhoes": 1.5, "nota": 61},
    {"nome": "b", "licenca": "cc-by-nc-4.0", "bilhoes": 1.0, "nota": 70},
    {"nome": "c", "licenca": "mit", "bilhoes": 3.0, "nota": 66},
    {"nome": "d", "licenca": "apache-2.0", "bilhoes": 7.0, "nota": 75},
]

def escolher(modelos):
    ok = [m for m in modelos if m["licenca"] in ("apache-2.0", "mit") and m["bilhoes"] <= 3]
    return [m["nome"] for m in sorted(ok, key=lambda m: m["nota"], reverse=True)]

print(escolher(modelos))
''', ["Filtre com uma comprehension e ordene com <code>sorted(..., key=..., reverse=True)</code>."]),
        erros([("Tokenizador de um modelo com pesos de outro.", "Os IDs não batem e a saída vira lixo."), ("Ignorar a licença.", "“nc” significa não comercial."), ("Baixar modelos grandes sem checar a memória.", "Um modelo de 7B em float16 ocupa ~14 GB.")]),
        ponte("O ecossistema aberto", "<p>Modelos abertos (Llama, Qwen, Mistral, Gemma) rodam no seu servidor, sem enviar dados para fora, e podem ser ajustados. O Hugging Face é onde eles são publicados, comparados e baixados.</p>"),
        quiz([
            ("O que é um model card?", ["Um cartão de crédito.", "A documentação do modelo: licença, dados e limites.", "O arquivo de pesos."], 1, "Leia antes de usar."),
            ("Por que usar o tokenizador do mesmo modelo?", ["Os IDs de tokens são específicos de cada modelo.", "É mais rápido.", "Não precisa."], 0, "Vocabulários diferentes."),
            ("O que <code>pipeline</code> faz?", ["Treina do zero.", "Junta tokenizador, modelo e pós-processamento para uma tarefa.", "Publica modelos."], 1, "Atalho."),
        ]),
    ],
    ["O Hub reúne modelos, datasets e documentação.", "<code>pipeline</code> para começar; Auto* para controle.", "Leia licença e limitações no model card."],
    "Fine-tuning com LoRA.",
    livro=("HF:chapter3/1", "LLM Course, capítulo 3, “Fine-tuning a pretrained model”", "Que passos o curso segue para ajustar um modelo com o Trainer?"))

AULAS["Fine-tuning com LoRA"] = aula(
    30,
    "Ajustar todos os 7 bilhões de parâmetros de um modelo exige várias GPUs grandes. O LoRA congela o modelo e treina só duas matrizes pequenas por camada, que somadas aos pesos originais mudam o comportamento. Resultado parecido, com menos de 1% dos parâmetros treináveis.",
    ["entender a decomposição de posto baixo;", "calcular a economia de parâmetros;", "saber quando ajustar e quando usar prompt ou RAG."],
    ["Transfer learning, matrizes e Hugging Face."],
    [
        chute("Uma matriz de pesos tem 4096 × 4096. Com LoRA de posto 8, quantos parâmetros são treinados nela?", ["16,7 milhões.", "65.536.", "8."], 1,
              ["Isso é a matriz inteira.", "Isso! Duas matrizes: 4096 × 8 e 8 × 4096 = 65.536, 0,4% do total.", "O posto é a dimensão do meio, não a contagem."],
              "LoRA: W' = W + B·A, com A e B finas."),
        texto('Aprender só a diferença',
              '<p><b>O problema é a memória.</b> Para treinar um peso, não basta guardá-lo. É preciso guardar '
              'também o gradiente e as médias que o Adam mantém para ele. No GPT-3, de 175 bilhões de parâmetros, o '
              'ajuste completo ocupava 1,2 TB. Com o LoRA, os autores reduziram isso para 350 GB, porque os pesos '
              'congelados dispensam esse acompanhamento.</p>'
              + '<p><b>A hipótese.</b> O ajuste fino soma aos pesos W uma <b>diferença</b>, do mesmo tamanho de W. Os '
              'autores supõem que essa diferença é simples: pode ser descrita com poucas direções. Em termos de '
              'álgebra linear, ela tem <b>posto baixo</b>. Uma matriz assim cabe no produto de duas matrizes '
              'finas:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nB, A = rng.normal(size=(1000, 8)), rng.normal(size=(8, 1000))\ndiferenca = B @ A\nprint(diferenca.shape, np.linalg.matrix_rank(diferenca))  # (1000, 1000) 8\nprint(diferenca.size, B.size + A.size)                    # 1000000 16000')
              + '<p>O resultado tem um milhão de números, mas foi todo gerado por 16 mil. Esse é o ganho, e também o '
              'limite: com posto 8, a diferença só pode apontar em 8 direções.</p>'
              + '<p><b>O começo do treino.</b> B começa com zeros e A com números aleatórios. A diferença inicial é '
              'zero, e o modelo parte exatamente de onde estava. O fator α/r regula a força do ajuste. No artigo, '
              'mexer em α é quase o mesmo que mexer na taxa de aprendizado, então os autores fixam um valor e não o '
              'ajustam.</p>'
              + '<p><b>Depois do treino, há dois caminhos.</b> Somar a diferença aos pesos, e o modelo roda na mesma '
              'velocidade de antes. Ou deixá-la separada e trocar de adaptador conforme a tarefa. Pela conta do '
              'artigo, cem versões do GPT-3 ocupariam 354 GB com LoRA, em vez de 35 TB.</p>'
              + '<p><b>E a qualidade?</b> Depende da quantidade de dados:</p><ul><li>Um estudo de 2024, com '
              'programação e matemática, viu o LoRA <b>aprender menos</b> que o ajuste completo nas configurações '
              'comuns. Em troca, ele <b>esqueceu menos</b> o que o modelo já sabia.</li><li>Experimentos de 2025 do '
              'laboratório Thinking Machines encontraram desempenho igual em conjuntos de instruções pequenos e '
              'médios, e pior quando os dados passam da capacidade do adaptador. Também recomendam aplicar o LoRA a '
              'todas as camadas, e não só às de atenção, como fazia o artigo original.</li></ul>'
              + '<p><b>QLoRA.</b> Os pesos congelados não vão mudar, então podem ser guardados com menos precisão, em '
              '4 bits. Só os adaptadores são treinados. Com isso, os autores ajustaram um modelo de 65 bilhões de '
              'parâmetros numa única GPU de 48 GB.</p>'
              + '<p><b>Nos exercícios,</b> você calcula a economia e depois aplica um adaptador. Repare no teste com '
              'B igual a zero: ele confere justamente o começo do treino descrito acima.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=UVX7SYGCKkA&t=2256s" target="_blank" rel="noopener">Stanford '
              'CS224N (2024), aula 12</a>, no canal Stanford Online, <b>de 37:36 a 52:14</b>: o ajuste fino '
              'eficiente e a implementação do LoRA.</p>'
              + '<p><i>Fontes: <a href="https://arxiv.org/abs/2106.09685" target="_blank" rel="noopener">Hu et al. '
              '(2021), <i>LoRA</i>, seção 4</a>, <a href="https://web.stanford.edu/~jurafsky/slp3/8.pdf" '
              'target="_blank" rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de '
              'agosto de 2026), capítulo 8, “Post-training”</a>, <a href="https://arxiv.org/abs/2405.09673" '
              'target="_blank" rel="noopener">Biderman et al. (2024) (resumo)</a>, <a '
              'href="https://thinkingmachines.ai/blog/lora/" target="_blank" rel="noopener">Thinking Machines, '
              '“LoRA Without Regret”</a> e <a href="https://arxiv.org/abs/2305.14314" target="_blank" '
              'rel="noopener">Dettmers et al. (2023), <i>QLoRA</i> (resumo)</a>.</i></p>',
              rot='Teoria · artigo original do LoRA e Jurafsky e Martin (Stanford)'),
        nota("A ideia", [
            (r"$W' = W + \frac{\alpha}{r} B A$", "atualização", "W congelada; A (r × d) e B (d × r) treinadas."),
            ("Posto r", "tamanho do adaptador", "Tipicamente 8 a 64."),
            ("QLoRA", "LoRA sobre modelo quantizado", "Modelo em 4 bits + adaptador: cabe numa GPU do Colab."),
            ("Adaptador", "arquivo pequeno", "Alguns MB; troque por tarefa."),
        ], rot="Agora sim, a fórmula"),
        cod("A economia do LoRA", "Calcule os parâmetros treináveis com LoRA (posto r) aplicado a todas as matrizes d×d de um modelo e a fração em relação a treinar tudo.",
            '''
def lora_parametros(d, r, n_matrizes):
    return 0

def fracao(d, r, n_matrizes):
    return 0.0

# 32 camadas x 4 matrizes de atenção, d = 4096, r = 16
print(lora_parametros(4096, 16, 128), round(fracao(4096, 16, 128), 5))
''',
            [("Parâmetros LoRA", "assert lora_parametros(4096, 16, 128) == 2 * 4096 * 16 * 128"), ("Fração", "assert abs(fracao(4096, 16, 128) - 2 * 16 / 4096) < 1e-12")],
            '''
def lora_parametros(d, r, n_matrizes):
    return 2 * d * r * n_matrizes

def fracao(d, r, n_matrizes):
    return lora_parametros(d, r, n_matrizes) / (d * d * n_matrizes)

print(lora_parametros(4096, 16, 128), round(fracao(4096, 16, 128), 5))
''', ["Cada matriz ganha A e B: 2 × d × r.", "Fração = LoRA / (d² × número de matrizes)."]),
        cod("Aplicando um adaptador", "Com NumPy, aplique o LoRA: W' = W + (α/r)·B·A. Confira que o formato não muda e que, com B = 0 (inicialização padrão), o modelo começa igual ao original.",
            '''
import numpy as np

def aplicar_lora(W, A, B, alpha, r):
    return W

rng = np.random.default_rng(0)
W = rng.normal(size=(6, 6))
A = rng.normal(size=(2, 6))
B = np.zeros((6, 2))
print(np.allclose(aplicar_lora(W, A, B, 16, 2), W))
''',
            [("B = 0 mantém o modelo", "import numpy as np\nassert np.allclose(aplicar_lora(W, A, np.zeros((6, 2)), 16, 2), W)"),
             ("Fórmula correta", "import numpy as np\nB2 = np.ones((6, 2))\nassert np.allclose(aplicar_lora(W, A, B2, 16, 2), W + 8 * B2 @ A)")],
            '''
import numpy as np

def aplicar_lora(W, A, B, alpha, r):
    return W + (alpha / r) * B @ A

rng = np.random.default_rng(0)
W = rng.normal(size=(6, 6))
A = rng.normal(size=(2, 6))
B = np.zeros((6, 2))
print(np.allclose(aplicar_lora(W, A, B, 16, 2), W))
''', ["<code>W + (alpha / r) * B @ A</code>"], rot="Mão no código · nível 2"),
        tabela("Prompt, RAG ou ajuste fino?", ["Quero...", "Use"], [
            ["respostas sobre documentos que mudam", "RAG"],
            ["um formato ou tom específico, sempre", "ajuste fino (LoRA)"],
            ["testar uma ideia rápido", "engenharia de prompt"],
            ["uma tarefa estreita com muitos exemplos e custo baixo", "ajuste fino de um modelo pequeno"],
        ], rot="Decidindo"),
        erros([("Ajustar para ensinar fatos.", "O modelo aprende mal e esquece; use RAG."), ("Poucos exemplos ruins.", "Qualidade dos dados vale mais que quantidade: 500 exemplos bons superam 5.000 ruins."), ("Não guardar um conjunto de avaliação.", "Sem ele, você não sabe se o ajuste ajudou ou piorou.")]),
        ponte("O ecossistema PEFT", "<p>A biblioteca <code>peft</code> do Hugging Face aplica LoRA em qualquer modelo; o TRL faz o treino supervisionado e por preferências. Com QLoRA, um modelo de 7 bilhões é ajustado numa única GPU de 16 GB.</p>"),
        quiz([
            ("No LoRA, o que fica congelado?", ["Os adaptadores.", "Os pesos originais do modelo.", "Nada."], 1, "Treina só A e B."),
            ("Por que B começa em zero?", ["Para o modelo começar idêntico ao original.", "Para treinar mais rápido.", "Por acaso."], 0, "BA = 0 no início."),
            ("O que é o QLoRA?", ["LoRA sobre um modelo quantizado em 4 bits.", "Um otimizador.", "Um tokenizador."], 0, "Economia de memória."),
        ]),
    ],
    ["LoRA treina matrizes pequenas (B·A) somadas aos pesos congelados.", "Menos de 1% dos parâmetros; adaptadores de poucos MB.", "Ajuste fino muda comportamento; RAG traz conhecimento."],
    "Engenharia de prompts.",
    livro=("HF:chapter11/4", "LLM Course, capítulo 11, “LoRA (Low-Rank Adaptation)”", "Que valores de r e de lora_alpha o curso sugere como ponto de partida?"))

AULAS["Engenharia de prompts"] = aula(
    30,
    "O mesmo modelo pode dar uma resposta vaga ou uma resposta excelente dependendo de como você pede. Engenharia de prompts é o conjunto de técnicas para pedir bem: contexto, instruções claras, exemplos, formato e espaço para o modelo raciocinar.",
    ["estruturar prompts com papel, contexto, tarefa e formato;", "usar exemplos (few-shot);", "pedir raciocínio passo a passo e verificar."],
    ["Pré-treino e ajuste fino."],
    [
        chute("Qual prompt tende a dar o melhor resultado?", ["“Resuma.”", "“Resuma o relatório abaixo em 3 tópicos para um gerente sem formação técnica, destacando riscos. Relatório: ...”", "“RESUMA AGORA!!!”"], 1,
              ["Vago: quem lê? quanto? o quê?", "Isso! Público, tamanho, foco e o material: o modelo não precisa adivinhar.", "Ênfase não substitui clareza."],
              "Escreva como se fosse para um colega competente que não conhece o contexto."),
        texto('O prompt muda o contexto, não o modelo',
              '<p><b>Por que pedir funciona.</b> O modelo só faz uma coisa: prever o próximo token, dado o que veio '
              'antes. Jurafsky e Martin mostram isso com o texto “P: Quem escreveu A Origem das Espécies? R:”. A '
              'continuação mais provável é “Charles”, e depois “Darwin”. Um bom prompt é um começo de texto cuja '
              'continuação natural é a resposta que você quer. O ajuste com instruções reforça esse '
              'comportamento.</p>'
              + '<p><b>Nada é aprendido de verdade.</b> Exemplos no prompt melhoram a resposta, mas nenhum peso muda. '
              'O livro chama isso de <b>aprendizado em contexto</b>. Quando a conversa termina, ele desaparece e '
              'precisa ser refeito na próxima.</p>'
              + '<p><b>Diga o motivo, não só a regra.</b> A documentação da Anthropic compara dois pedidos. “Nunca '
              'use reticências” é uma ordem solta. “A resposta será lida em voz alta por um programa que não sabe '
              'pronunciar reticências” explica o objetivo, e o modelo consegue generalizar. O teste sugerido é '
              'mostrar o prompt a um colega sem contexto: se ele ficar confuso, o modelo também ficará.</p>'
              + '<p><b>O que os exemplos ensinam.</b> Num estudo com 12 modelos, trocar as respostas certas dos '
              'exemplos por respostas sorteadas quase não piorou o resultado em tarefas de classificação. O que '
              'mais contava era mostrar as categorias possíveis, o tipo de texto e o <b>formato</b>. Outro estudo '
              'viu a simples ordem dos exemplos levar a acurácia de quase excelente a quase aleatória. Por isso, '
              'use poucos exemplos, variados e parecidos com o caso real. A documentação sugere de três a '
              'cinco.</p>'
              + '<p><b>Separe instruções e dados.</b> Quando o prompt mistura pedido e material, o modelo pode '
              'confundir um com o outro. Etiquetas marcam onde cada parte começa e termina:</p>'
              + py('relatorio = "Vendas subiram 8%. Duas entregas atrasaram."\nprompt = f"""<relatorio>\n{relatorio}\n</relatorio>\n\nListe os riscos citados no relatório, em até 3 tópicos,\npara um gerente que não conhece o projeto."""\nprint(prompt)')
              + '<p><b>A posição também conta.</b> Com textos longos, um estudo de 2023 mostrou que os modelos '
              'achavam melhor a informação no começo ou no fim, e pior no meio. A recomendação da Anthropic para '
              'documentos grandes é a do exemplo: material em cima, pergunta embaixo. Nos testes dela, isso '
              'melhorou a qualidade em até 30%.</p>'
              + '<p><b>Pensar antes de responder.</b> Em 2022, oito exemplos com o raciocínio escrito bastaram para '
              'um modelo de 540 bilhões de parâmetros bater o recorde da época num teste de problemas de '
              'matemática. Os modelos atuais já são treinados para raciocinar por etapas. Com eles, pedir “pense '
              'passo a passo” tende a ser menos necessário.</p>'
              + '<p><b>Prompt se testa.</b> Antes de ajustar palavras, a documentação pede três coisas: um critério '
              'de sucesso, um jeito de medi-lo e uma primeira versão. No exercício, você escreve uma função que '
              'monta o prompt. Isso já ajuda: o mesmo formato pode ser testado com dezenas de entradas.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=35X6zlhoCy4&t=753s" target="_blank" rel="noopener">Stanford '
              'CS224N (2024), aula 10</a>, no canal Stanford Online, <b>de 12:33 a 22:28</b>: few-shot, aprendizado '
              'em contexto e raciocínio por etapas.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/1.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 1, “Introduction”</a>, <a '
              'href="https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices" '
              'target="_blank" rel="noopener">Anthropic, “Prompting best practices”</a>, <a '
              'href="https://arxiv.org/abs/2202.12837" target="_blank" rel="noopener">Min et al. (2022) '
              '(resumo)</a>, <a href="https://arxiv.org/abs/2104.08786" target="_blank" rel="noopener">Lu et al. '
              '(2021) (resumo)</a>, <a href="https://arxiv.org/abs/2307.03172" target="_blank" rel="noopener">Liu '
              'et al. (2023), <i>Lost in the Middle</i> (resumo)</a> e <a href="https://arxiv.org/abs/2201.11903" '
              'target="_blank" rel="noopener">Wei et al. (2022), <i>Chain-of-Thought Prompting</i> '
              '(resumo)</a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford) e documentação da Anthropic'),
        nota("As técnicas", [
            ("Papel e contexto", "quem e por quê", "“Você é um revisor jurídico; o texto é para clientes leigos.”"),
            ("Instruções claras", "o quê", "Verbos, limites e critérios de sucesso."),
            ("Few-shot", "exemplos", "Dois a cinco pares de entrada e saída no formato desejado."),
            ("Raciocínio passo a passo", "pensar antes", "Pedir o raciocínio antes da resposta melhora problemas de várias etapas."),
            ("Formato de saída", "estrutura", "JSON, tabela, tópicos; com delimitadores claros para os dados."),
        ]),
        cod("Montador de prompts", "Escreva <code>montar_prompt(tarefa, exemplos, entrada)</code> que gera um prompt few-shot: a tarefa, depois cada exemplo como <b>Entrada:</b> / <b>Saída:</b>, e por fim a nova entrada com <b>Saída:</b> vazia.",
            '''
def montar_prompt(tarefa, exemplos, entrada):
    return ""

p = montar_prompt("Classifique o sentimento como positivo ou negativo.",
                  [("Amei o produto", "positivo"), ("Chegou quebrado", "negativo")],
                  "Entrega rápida e bem embalada")
print(p)
''',
            [("Começa pela tarefa", "assert p.splitlines()[0] == 'Classifique o sentimento como positivo ou negativo.'"),
             ("Exemplos no formato", "assert 'Entrada: Amei o produto\\nSaída: positivo' in p"),
             ("Termina pedindo a saída", "assert p.rstrip().endswith('Entrada: Entrega rápida e bem embalada\\nSaída:'), repr(p[-60:])")],
            '''
def montar_prompt(tarefa, exemplos, entrada):
    partes = [tarefa, ""]
    for e, s in exemplos:
        partes += [f"Entrada: {e}", f"Saída: {s}", ""]
    partes += [f"Entrada: {entrada}", "Saída:"]
    return "\\n".join(partes)

p = montar_prompt("Classifique o sentimento como positivo ou negativo.",
                  [("Amei o produto", "positivo"), ("Chegou quebrado", "negativo")],
                  "Entrega rápida e bem embalada")
print(p)
''', ["Monte uma lista de linhas e junte com <code>\"\\n\".join</code>."]),
        erros([("Instruções contraditórias ou escondidas no meio do texto.", "Coloque o pedido principal no começo ou no fim, separado dos dados."), ("Exemplos todos parecidos.", "O modelo copia o padrão; varie os exemplos."), ("Não testar com vários casos.", "Um prompt que funciona num exemplo pode falhar em outros: monte um pequeno conjunto de teste.")]),
        ponte("Prompts em produção", "<p>Em sistemas reais, prompts são código: versionados, testados com conjuntos de avaliação e revisados. Uma mudança de três palavras pode melhorar ou quebrar milhares de respostas. A aula de avaliação de LLMs mostra como medir isso.</p>"),
        quiz([
            ("O que é few-shot?", ["Usar poucos tokens.", "Dar exemplos de entrada e saída no prompt.", "Treinar com poucos dados."], 1, "Exemplos no contexto."),
            ("Pedir raciocínio passo a passo ajuda principalmente em:", ["Problemas de várias etapas.", "Traduções curtas.", "Contar tokens."], 0, "Lógica e matemática."),
            ("Como separar instruções de dados?", ["Misturando tudo.", "Com delimitadores claros (tags, aspas, seções).", "Em maiúsculas."], 1, "Evita confusão e injeção."),
        ]),
    ],
    ["Contexto, instrução clara, exemplos e formato.", "Peça raciocínio para problemas de várias etapas.", "Teste prompts como código."],
    "Usar APIs de LLMs.",
    livro=("PROMPT:introduction", "Prompt Engineering Guide, “Introdução” e “Técnicas de prompting”", "Que elementos de um prompt o guia lista?"))

AULAS["Usar APIs de LLMs (chamadas, streaming, tool use)"] = aula(
    35,
    "Chamar um LLM é enviar um JSON com as mensagens e receber outro com a resposta. Em volta disso estão as decisões que importam em produção: o papel de cada mensagem, o streaming para a resposta aparecer aos poucos, as ferramentas que o modelo pode chamar e o tratamento de falhas.",
    ["montar mensagens com papéis (system, user, assistant);", "entender streaming e uso de ferramentas;", "tratar erros com novas tentativas e espera crescente."],
    ["Consumir APIs (Fase 1), JSON e engenharia de prompts."],
    [
        chute("O modelo respondeu pedindo para chamar a ferramenta <code>consultar_clima(cidade=\"Recife\")</code>. Quem executa a ferramenta?", ["O próprio modelo, sozinho.", "O seu código: ele executa e devolve o resultado ao modelo numa nova mensagem.", "A empresa do modelo."], 1,
              ["O modelo só propõe a chamada.", "Isso! O modelo decide e preenche os argumentos; seu programa executa e devolve o resultado.", "A execução fica com você."],
              "Tool use = o modelo escolhe, seu código faz, o modelo usa o resultado."),
        texto('O modelo não lembra, não executa e às vezes falha',
              '<p><b>Não lembra.</b> Na forma mais comum de uso, cada chamada é independente. Para continuar uma '
              'conversa, seu programa reenvia o histórico inteiro, e você paga por ele de novo. O custo cresce mais '
              'rápido que a conversa:</p>'
              + py('pergunta, resposta = 100, 200  # tokens por turno\nhistorico = enviados = 0\nfor turno in range(10):\n    enviados += historico + pergunta\n    historico += pergunta + resposta\nprint(historico, enviados)  # 3000 14500')
              + '<p>A conversa tem 3 mil tokens, mas foram enviados 14,5 mil. Por isso, aplicações longas resumem ou '
              'cortam o histórico.</p>'
              + '<p><b>Streaming.</b> O servidor manda a resposta em uma série de eventos pequenos pela mesma '
              'conexão, no formato SSE (server-sent events). O tempo total não diminui; o que diminui é a espera '
              'pela primeira palavra. Há um cuidado: o erro pode chegar no meio, depois de o servidor já ter '
              'respondido 200, o código de sucesso.</p>'
              + '<p><b>Olhe por que parou.</b> A resposta traz um campo com o motivo do fim. Ela pode ter terminado '
              'normalmente, batido no limite de tokens (e estar cortada), pedido uma ferramenta ou sido recusada. '
              'Um programa que só lê o texto trata todos esses casos como sucesso.</p>'
              + '<p><b>Não executa.</b> A documentação da Anthropic descreve as ferramentas como um contrato. Você '
              'informa o nome, a descrição e os parâmetros de cada função. O modelo nunca vê o código: ele se guia '
              'por esse texto, e uma descrição vaga gera escolhas ruins. O ciclo é este:</p><ol><li>seu programa '
              'envia a pergunta e a lista de ferramentas;</li><li>o modelo responde com o nome de uma função e os '
              'argumentos;</li><li>seu programa executa;</li><li>seu programa reenvia tudo, com o '
              'resultado;</li><li>o modelo responde ou pede outra ferramenta, e o ciclo recomeça.</li></ol>'
              + '<p>É o laço do primeiro exercício. A OpenAI recomenda limitar o número de chamadas e o tempo total, '
              'e o <code>range(5)</code> do código cumpre esse papel. Algumas ferramentas, como busca na web, podem '
              'rodar nos servidores do próprio provedor. Os nomes dos papéis e campos mudam de uma API para outra; '
              'o ciclo é o mesmo.</p>'
              + '<p><b>Às vezes falha.</b> O código de erro diz o que fazer. Na faixa 400, o problema costuma estar '
              'no pedido ou na chave, e repetir não adianta. As exceções mais comuns são o 429, de excesso de '
              'chamadas, e os da faixa 500, do servidor. Nesses casos, tente de novo:</p><ul><li>se a resposta '
              'disser quanto esperar (<code>retry-after</code>), obedeça;</li><li>se não disser, dobre a espera a '
              'cada tentativa, como no segundo exercício;</li><li>some um pequeno tempo aleatório, para que '
              'milhares de clientes não voltem no mesmo instante;</li><li>pare depois de algumas '
              'tentativas.</li></ul>'
              + '<p><b>Cuidado com tentativas empilhadas.</b> As bibliotecas oficiais da OpenAI e da Anthropic já '
              'tentam de novo sozinhas. Se o seu código também repete, os números se multiplicam. A AWS dá um '
              'exemplo extremo: com cinco camadas de sistema, cada uma tentando três vezes, o banco de dados recebe '
              '243 vezes mais carga. E uma chamada que falhou pode ter feito efeito mesmo assim. Antes de repetir '
              'uma ação como enviar um e-mail ou cobrar um cartão, confira se ela já aconteceu.</p>'
              + '<p><i>Fontes: <a href="https://platform.openai.com/docs/guides/function-calling" target="_blank" '
              'rel="noopener">OpenAI, “Function calling”</a>, <a '
              'href="https://platform.openai.com/docs/guides/rate-limits" target="_blank" rel="noopener">“Rate '
              'limits”</a>, <a '
              'href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works" '
              'target="_blank" rel="noopener">Anthropic, “How tool use works”</a>, <a '
              'href="https://platform.claude.com/docs/en/build-with-claude/working-with-messages" target="_blank" '
              'rel="noopener">“Using the Messages API”</a>, <a '
              'href="https://platform.claude.com/docs/en/build-with-claude/streaming" target="_blank" '
              'rel="noopener">“Streaming”</a>, <a '
              'href="https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons" target="_blank" '
              'rel="noopener">“Stop reasons and fallback”</a>, <a '
              'href="https://platform.claude.com/docs/en/api/errors" target="_blank" rel="noopener">“Claude API '
              'errors”</a> e <a '
              'href="https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/" '
              'target="_blank" rel="noopener">AWS, “Timeouts, retries, and backoff with jitter”</a>.</i></p>',
              rot='Teoria · documentação da OpenAI, da Anthropic e da AWS'),
        nota("A conversa em JSON", [
            ("<code>{\"role\": \"system\", ...}</code>", "instruções gerais", "Comportamento e regras."),
            ("<code>{\"role\": \"user\", ...}</code> / <code>assistant</code>", "a conversa", "O histórico inteiro é reenviado a cada chamada: a API não lembra sozinha."),
            ("Streaming", "resposta em pedaços", "Os tokens chegam conforme são gerados."),
            ("Ferramentas", "funções com esquema", "Nome, descrição e parâmetros em JSON Schema."),
            ("429 / 5xx", "limite e instabilidade", "Tente de novo com espera crescente."),
        ]),
        cod("O laço de ferramentas", "Simule um agente: a função <code>modelo</code> (falsa) pede uma ferramenta ou dá a resposta final. Complete o laço que executa as ferramentas pedidas, acrescenta o resultado ao histórico e repete até a resposta final.",
            '''
import json

def consultar_clima(cidade):
    return {"Recife": "30 graus, sol"}.get(cidade, "desconhecido")

FERRAMENTAS = {"consultar_clima": consultar_clima}

def modelo(historico):
    """Modelo falso: se ainda não viu o resultado da ferramenta, pede; senão responde."""
    if not any(m["role"] == "tool" for m in historico):
        return {"tipo": "ferramenta", "nome": "consultar_clima", "args": {"cidade": "Recife"}}
    clima = [m for m in historico if m["role"] == "tool"][-1]["content"]
    return {"tipo": "texto", "texto": f"Em Recife faz {clima}."}

def conversar(pergunta):
    historico = [{"role": "user", "content": pergunta}]
    for _ in range(5):
        r = modelo(historico)
        # se for texto, devolva; se for ferramenta, execute e acrescente
        # {"role": "tool", "content": resultado} ao histórico
        return r
    return "limite de passos"

print(conversar("Como está o tempo em Recife?"))
''',
            [("Resposta final", "assert conversar('Como está o tempo em Recife?') == 'Em Recife faz 30 graus, sol.'")],
            '''
import json

def consultar_clima(cidade):
    return {"Recife": "30 graus, sol"}.get(cidade, "desconhecido")

FERRAMENTAS = {"consultar_clima": consultar_clima}

def modelo(historico):
    if not any(m["role"] == "tool" for m in historico):
        return {"tipo": "ferramenta", "nome": "consultar_clima", "args": {"cidade": "Recife"}}
    clima = [m for m in historico if m["role"] == "tool"][-1]["content"]
    return {"tipo": "texto", "texto": f"Em Recife faz {clima}."}

def conversar(pergunta):
    historico = [{"role": "user", "content": pergunta}]
    for _ in range(5):
        r = modelo(historico)
        if r["tipo"] == "texto":
            return r["texto"]
        resultado = FERRAMENTAS[r["nome"]](**r["args"])
        historico.append({"role": "tool", "content": resultado})
    return "limite de passos"

print(conversar("Como está o tempo em Recife?"))
''', ["Se <code>r[\"tipo\"] == \"texto\"</code>, devolva o texto.", "Senão: <code>FERRAMENTAS[r[\"nome\"]](**r[\"args\"])</code> e acrescente ao histórico."]),
        cod("Espera crescente", "Escreva <code>com_retentativas(f, tentativas)</code>: chama <code>f()</code>; se der <code>ConnectionError</code>, tenta de novo, registrando em <code>esperas</code> o tempo 1, 2, 4, 8... (não precisa dormir de verdade). Se todas falharem, propague o erro.",
            '''
esperas = []

def com_retentativas(f, tentativas=4):
    return f()

falhas = {"n": 2}
def instavel():
    if falhas["n"] > 0:
        falhas["n"] -= 1
        raise ConnectionError("fora do ar")
    return "ok"

print(com_retentativas(instavel), esperas)
''',
            [("Recupera depois de 2 falhas", "esperas.clear(); falhas['n'] = 2\nassert com_retentativas(instavel) == 'ok' and esperas == [1, 2], f'esperas = {esperas}'"),
             ("Desiste depois do limite", "esperas.clear(); falhas['n'] = 10\ntry:\n    com_retentativas(instavel, 3)\n    ok = False\nexcept ConnectionError:\n    ok = True\nassert ok")],
            '''
esperas = []

def com_retentativas(f, tentativas=4):
    for i in range(tentativas):
        try:
            return f()
        except ConnectionError:
            if i == tentativas - 1:
                raise
            esperas.append(2 ** i)

falhas = {"n": 2}
def instavel():
    if falhas["n"] > 0:
        falhas["n"] -= 1
        raise ConnectionError("fora do ar")
    return "ok"

print(com_retentativas(instavel), esperas)
''', ["Laço com <code>try</code>; no <code>except</code>, registre <code>2 ** i</code>.", "Na última tentativa, <code>raise</code> de novo."], rot="Mão no código · nível 2"),
        erros([("Esperar que a API lembre a conversa.", "Envie o histórico a cada chamada."), ("Executar ferramentas pedidas pelo modelo sem validar.", "Confira argumentos e permissões: o pedido pode ter sido manipulado (prompt injection)."), ("Chave da API no código ou no front-end.", "Sempre no servidor, em variável de ambiente.")]),
        ponte("Agentes nascem aqui", "<p>O laço que você escreveu (modelo pede ferramenta → código executa → modelo continua) é o esqueleto de todo agente de IA. Frameworks como LangGraph e o protocolo MCP só organizam e padronizam esse laço.</p>"),
        quiz([
            ("Para que serve a mensagem de sistema?", ["Definir regras e comportamento gerais.", "Guardar a resposta.", "Medir custo."], 0, "Instruções de fundo."),
            ("Quem executa uma ferramenta pedida pelo modelo?", ["O modelo.", "O seu código.", "O usuário sempre."], 1, "O modelo só propõe."),
            ("O que fazer com um erro 429?", ["Desistir.", "Tentar de novo com espera crescente.", "Mudar de modelo na hora."], 1, "Limite de taxa."),
        ]),
    ],
    ["A API recebe o histórico de mensagens com papéis.", "Ferramentas: o modelo propõe, o código executa.", "Trate falhas com novas tentativas e espera crescente."],
    "RAG: busca em documentos + LLM.",
    livro=("PROMPT:applications", "Prompt Engineering Guide, seção sobre function calling", "Como o guia descreve o fluxo de chamada de funções?"))

AULAS["RAG: busca em documentos + LLM"] = aula(
    40,
    "O LLM não conhece os documentos da sua empresa, e o que ele sabe pode estar desatualizado. O RAG resolve isso em três passos: buscar os trechos relevantes, colocá-los no prompt e pedir ao modelo para responder com base neles. É a aplicação de LLM mais comum no mercado.",
    ["montar o fluxo indexar → buscar → gerar;", "construir o prompt com os trechos e citações;", "avaliar a busca e a resposta separadamente."],
    ["Embeddings, prompts e APIs de LLM."],
    [
        chute("Um RAG deu uma resposta errada. Qual a primeira coisa a verificar?", ["O tamanho do modelo.", "Se os trechos certos foram encontrados na busca.", "A cor da interface."], 1,
              ["Modelo maior não ajuda se o trecho certo não chegou ao prompt.", "Isso! A maioria dos erros de RAG é de recuperação: o modelo nem viu a informação.", "Interface não afeta."],
              "Avalie a busca antes da geração."),
        texto('Duas máquinas, duas formas de errar',
              '<p><b>Por que não basta perguntar.</b> Jurafsky e Martin listam três problemas de confiar só no que '
              'o modelo guardou no treino:</p><ul><li><b>ele inventa.</b> Num estudo com perguntas sobre casos '
              'jurídicos, os modelos testados inventaram respostas de 69% a 88% das vezes. E o tom costuma ser '
              'seguro mesmo quando estão errados;</li><li><b>ele não viu os seus dados,</b> como contratos, e-mails '
              'e prontuários;</li><li><b>ele parou no tempo,</b> na data em que o treino terminou.</li></ul>'
              + '<p><b>A ideia.</b> Em vez de mudar o modelo, muda-se o prompt: um buscador encontra trechos '
              'relevantes, e o LLM responde com eles à vista. Um trabalho de 2023 comparou os dois caminhos para '
              'acrescentar conhecimento, e o RAG superou o ajuste fino de forma consistente, tanto com fatos novos '
              'quanto com fatos que o modelo já tinha visto. Há outro ganho: a resposta pode citar a fonte, e a '
              'pessoa consegue conferir.</p>'
              + '<p><b>Antes de montar, meça o tamanho.</b> Se todo o material tiver menos de 200 mil tokens, cerca '
              'de 500 páginas, a Anthropic sugere colocá-lo inteiro no prompt, sem busca. É mais simples e elimina '
              'um tipo de erro.</p>'
              + '<p><b>O gerador só vê o que o buscador traz.</b> São dois componentes, e cada um falha do seu jeito. '
              'Se o trecho certo não veio, nenhum prompt conserta. Se veio e a resposta está errada, o problema é '
              'da geração. Por isso, a busca é medida sozinha, comparando o que ela trouxe com o trecho que uma '
              'pessoa marcou como certo:</p>'
              + py('casos = [  # (trecho certo, trechos que a busca trouxe)\n    ("d1", ["d1", "d7"]),\n    ("d4", ["d2", "d9"]),\n    ("d3", ["d8", "d3"]),\n]\nacertos = sum(certo in trazidos for certo, trazidos in casos)\nprint(f"{acertos}/{len(casos)}")  # 2/3: no segundo caso, o LLM não tinha chance')
              + '<p><b>O trecho solto perde o sentido.</b> A Anthropic dá um exemplo: “a receita cresceu 3% em '
              'relação ao trimestre anterior”. De qual empresa? De que ano? Cortado do documento, o trecho não diz, '
              'e a busca não o encontra. Acrescentar uma frase de contexto a cada trecho, e somar a busca por '
              'palavras, reduziu as falhas de busca quase à metade: de 5,7% para 2,9% nos testes deles.</p>'
              + '<p><b>No exercício,</b> a semelhança é a contagem de palavras em comum. É simples de propósito, e '
              'tem um defeito que o livro chama de <b>descasamento de vocabulário</b>: só funciona se a pergunta '
              'usar as mesmas palavras do texto. A próxima aula trata disso.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=k1njvbBmfsw&t=2686s" target="_blank" rel="noopener">Stanford '
              'CS230 (2025), aula 8</a>, no canal Stanford Online, <b>de 44:46 a 53:51</b>: RAG, bancos vetoriais e '
              'técnicas avançadas.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/11.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 11, “Information Retrieval and Retrieval-Augmented Generation”</a>, <a '
              'href="https://www.anthropic.com/engineering/contextual-retrieval" target="_blank" '
              'rel="noopener">Anthropic, “Contextual retrieval”</a> e <a href="https://arxiv.org/abs/2312.05934" '
              'target="_blank" rel="noopener">Ovadia et al. (2023) (resumo)</a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford) e Anthropic'),
        passos("O fluxo do RAG", [
            ("<b>Indexar</b>: dividir documentos em trechos e calcular os embeddings.", "Feito uma vez (e quando os documentos mudam)."),
            ("<b>Buscar</b>: embedding da pergunta → k trechos mais parecidos.", "É um KNN no espaço de embeddings."),
            ("<b>Montar o prompt</b>: instruções + trechos numerados + pergunta.", "“Responda só com base nos trechos; cite o número.”"),
            ("<b>Gerar</b>: o LLM responde.", "Se a resposta não estiver nos trechos, ele deve dizer que não sabe."),
        ]),
        cod("Um RAG de brinquedo", "Complete a busca: ranqueie os trechos pela quantidade de palavras em comum com a pergunta (uma “similaridade” simples no lugar de embeddings) e monte o prompt com os 2 melhores, numerados.",
            '''
trechos = [
    "O prazo de devolução é de 30 dias após a entrega.",
    "O frete é grátis para compras acima de 200 reais.",
    "A garantia dos eletrônicos é de 12 meses.",
    "Devoluções são feitas pelo site, na área Meus Pedidos.",
]

def palavras(t):
    return set(t.lower().replace(".", "").replace(",", "").split())

def buscar(pergunta, k=2):
    return []

def montar_prompt(pergunta):
    achados = buscar(pergunta)
    linhas = ["Responda só com base nos trechos e cite o número. Se não souber, diga que não sabe."]
    linhas += [f"[{i + 1}] {t}" for i, t in enumerate(achados)]
    linhas.append(f"Pergunta: {pergunta}")
    return "\\n".join(linhas)

print(montar_prompt("Qual o prazo de devolução?"))
''',
            [("Busca os trechos certos", "r = buscar('Qual o prazo de devolução?')\nassert trechos[0] in r and len(r) == 2, f'{r}'"),
             ("O primeiro é o mais relevante", "assert buscar('Qual o prazo de devolução?')[0] == trechos[0]"),
             ("Prompt numerado", "assert '[1] O prazo de devolução é de 30 dias após a entrega.' in montar_prompt('Qual o prazo de devolução?')")],
            '''
trechos = [
    "O prazo de devolução é de 30 dias após a entrega.",
    "O frete é grátis para compras acima de 200 reais.",
    "A garantia dos eletrônicos é de 12 meses.",
    "Devoluções são feitas pelo site, na área Meus Pedidos.",
]

def palavras(t):
    return set(t.lower().replace(".", "").replace(",", "").split())

def buscar(pergunta, k=2):
    q = palavras(pergunta)
    return sorted(trechos, key=lambda t: len(q & palavras(t)), reverse=True)[:k]

def montar_prompt(pergunta):
    achados = buscar(pergunta)
    linhas = ["Responda só com base nos trechos e cite o número. Se não souber, diga que não sabe."]
    linhas += [f"[{i + 1}] {t}" for i, t in enumerate(achados)]
    linhas.append(f"Pergunta: {pergunta}")
    return "\\n".join(linhas)

print(montar_prompt("Qual o prazo de devolução?"))
''', ["Interseção de conjuntos: <code>palavras(pergunta) &amp; palavras(t)</code>.", "Ordene pelo tamanho da interseção e pegue os k primeiros."]),
        erros([("Avaliar só a resposta final.", "Meça a recuperação (o trecho certo veio?) e a fidelidade (a resposta usa os trechos?) separadamente."), ("Trechos grandes demais ou pequenos demais.", "Ver a aula de chunking."), ("Não instruir o modelo a admitir que não sabe.", "Sem isso, ele inventa quando a busca falha.")]),
        ponte("RAG em produção", "<p>Na prática, entram bancos vetoriais (próxima aula), busca híbrida com palavras-chave, reranking, chunking cuidadoso e avaliação contínua. Mas o fluxo é sempre este: buscar, montar, gerar.</p>"),
        quiz([
            ("Quais são as etapas do RAG?", ["Treinar, testar, publicar.", "Indexar, buscar e gerar.", "Tokenizar e quantizar."], 1, "Com o prompt no meio."),
            ("Por que RAG em vez de ajuste fino para documentos da empresa?", ["É mais barato de atualizar e permite citar fontes.", "É sempre mais preciso.", "Não precisa de LLM."], 0, "Troca os documentos, não o modelo."),
            ("Resposta errada num RAG: primeiro verifique:", ["A busca.", "A temperatura.", "O idioma."], 0, "O trecho certo chegou?"),
        ]),
    ],
    ["RAG = indexar, buscar e gerar com os trechos no prompt.", "Peça citações e permita “não sei”.", "Avalie recuperação e geração separadamente."],
    "Bancos vetoriais e busca semântica.",
    livro=("HF:chapter5/6", "LLM Course, seção “Semantic search with FAISS”", "Como o curso indexa e busca os embeddings?"))

AULAS["Bancos vetoriais e busca semântica"] = aula(
    30,
    "Buscar por palavras exatas falha quando a pergunta usa outras palavras: “como devolver um produto?” não casa com “política de trocas”. A busca semântica compara significados, via embeddings, e os bancos vetoriais fazem isso em milhões de documentos em milissegundos.",
    ["comparar busca por palavras e busca semântica;", "entender índices aproximados (HNSW, IVF);", "combinar as duas na busca híbrida."],
    ["Embeddings, KNN e RAG."],
    [
        chute("Para achar códigos de produto exatos (como “XZ-4410”), qual busca é melhor?", ["Semântica.", "Por palavras-chave (BM25).", "Nenhuma."], 1,
              ["Embeddings capturam sentido, não sequências exatas de caracteres.", "Isso! Termos exatos e raros são o forte da busca por palavras. Por isso a busca híbrida combina as duas.", "Uma delas resolve."],
              "Híbrida = semântica para o sentido + palavras-chave para o exato."),
        texto('Trocar um pouco de precisão por muita velocidade',
              '<p><b>Calcular antes, comparar depois.</b> O jeito mais preciso de saber se um texto responde a uma '
              'pergunta é dar os dois juntos a um modelo. Só que isso exigiria processar a base inteira a cada '
              'pergunta. A saída é usar um codificador que transforma cada texto, sozinho, em um vetor. Os vetores '
              'dos documentos são calculados uma vez e guardados. Na hora da pergunta, só ela é codificada, e o '
              'resto são produtos escalares.</p>'
              + '<p>A diferença é enorme. Os autores do Sentence-BERT estimaram que achar o par mais parecido entre '
              '10 mil frases, comparando-as duas a duas com o BERT, levaria cerca de 65 horas. O preço é perder '
              'detalhes, porque a pergunta e o documento nunca são lidos juntos.</p>'
              + '<p><b>Escolha o modelo pela tarefa.</b> Comparar duas frases de tamanho parecido é uma coisa. Achar '
              'um parágrafo longo a partir de uma pergunta curta é outra, e pede modelos treinados para isso. '
              'Alguns têm até um modo para codificar perguntas e outro para documentos.</p>'
              + '<p><b>Comparar com todos é exato, mas não escala.</b> Os índices aproximados examinam só uma parte '
              'da base. O <b>IVF</b> divide os vetores em grupos e visita apenas os grupos mais próximos da '
              'consulta. Se o melhor vetor estiver num grupo vizinho não visitado, ele se perde. Esta miniatura '
              'mede quantas vezes o melhor resultado é encontrado, com 2.000 vetores em 40 grupos:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nbase, consultas = rng.normal(size=(2000, 8)), rng.normal(size=(200, 8))\ncentros = base[:40]  # num IVF real, viriam do K-Means\ndist = lambda a, b: ((a[:, None] - b[None]) ** 2).sum(-1)\n\ngrupo = dist(base, centros).argmin(1)       # o grupo de cada vetor\nmelhor = dist(consultas, base).argmin(1)    # a resposta exata\nperto = dist(consultas, centros).argsort(1)  # grupos, do mais próximo ao mais distante\nfor n in (1, 5, 40):\n    achou = [grupo[m] in p[:n] for m, p in zip(melhor, perto)]\n    print(n, round(float(np.mean(achou)), 2))\n# 1 0.52\n# 5 0.93\n# 40 1.0')
              + '<p>Visitando 5 dos 40 grupos, a busca olha cerca de um quinto da base e acerta 93% das vezes. '
              'Visitando todos, volta a ser exata, e lenta. Essa proporção de acertos é o <b>recall</b>, e todo '
              'índice aproximado tem um botão que o troca por velocidade.</p>'
              + '<p><b>HNSW.</b> É um grafo em camadas. As de cima têm poucos vetores e ligações longas, boas para '
              'chegar rápido à região certa. As de baixo têm todos, para o ajuste fino. O custo da busca cresce com '
              'o logaritmo do tamanho da base. Em troca, ele usa mais memória e demora mais para ser construído do '
              'que o IVF.</p>'
              + '<p><b>Você talvez não precise de índice.</b> A documentação do Faiss diz que, para poucas buscas (de '
              'mil a dez mil no total), a comparação direta é a melhor opção. A extensão pgvector, do Postgres, '
              'também faz busca exata por padrão. E avisa: depois de criar um índice aproximado, a mesma consulta '
              'pode devolver resultados diferentes.</p>'
              + '<p><b>Significado não é tudo.</b> Quem procura “erro TS-999” quer esse código, e não textos sobre '
              'erros em geral. Para isso, a busca por palavras ainda é melhor. O segundo exercício junta as duas '
              'listas pela posição de cada documento, porque as notas de cada busca estão em escalas '
              'diferentes.</p>'
              + '<p><i>Fontes: <a href="https://web.stanford.edu/~jurafsky/slp3/11.pdf" target="_blank" '
              'rel="noopener">Jurafsky e Martin, <i>Speech and Language Processing</i> (rascunho de agosto de '
              '2026), capítulo 11, “Information Retrieval and Retrieval-Augmented Generation”</a>, <a '
              'href="https://arxiv.org/abs/1908.10084" target="_blank" rel="noopener">Reimers e Gurevych (2019), '
              '<i>Sentence-BERT</i> (resumo)</a>, <a '
              'href="https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html" '
              'target="_blank" rel="noopener">documentação do Sentence Transformers</a>, <a '
              'href="https://github.com/facebookresearch/faiss/wiki/Guidelines-to-choose-an-index" target="_blank" '
              'rel="noopener">wiki do Faiss</a>, <a href="https://arxiv.org/abs/1603.09320" target="_blank" '
              'rel="noopener">Malkov e Yashunin (2016), <i>HNSW</i> (resumo)</a>, <a '
              'href="https://github.com/pgvector/pgvector" target="_blank" rel="noopener">documentação do '
              'pgvector</a> e <a href="https://www.anthropic.com/engineering/contextual-retrieval" target="_blank" '
              'rel="noopener">Anthropic, “Contextual retrieval”</a>.</i></p>',
              rot='Teoria · Jurafsky e Martin (Stanford) e documentação do Faiss e do pgvector'),
        nota("As peças", [
            ("Busca exata (força bruta)", "comparar com todos", "Perfeita, mas lenta com milhões de vetores."),
            ("HNSW", "grafo de vizinhos", "Pula entre vizinhos até chegar perto; o padrão em bancos vetoriais."),
            ("IVF", "agrupar antes", "K-Means divide os vetores em grupos; busca só nos grupos próximos."),
            ("Metadados", "filtros", "“Só documentos de 2025, do setor jurídico.”"),
            ("Chroma, pgvector, Qdrant, FAISS", "ferramentas", "De biblioteca local a banco completo."),
        ]),
        cod("Busca vetorial com NumPy", "Implemente <code>buscar(consulta, base, k)</code>: normalize os vetores, calcule a similaridade de cosseno com toda a base de uma vez (multiplicação de matrizes) e devolva os índices dos k mais parecidos, do mais para o menos.",
            '''
import numpy as np

def buscar(consulta, base, k=2):
    return []

base = np.array([[1.0, 0.0, 0.0], [0.7, 0.7, 0.0], [0.0, 0.0, 1.0], [0.9, 0.1, 0.0]])
print(buscar(np.array([1.0, 0.05, 0.0]), base))
''',
            [("Os dois mais parecidos", "import numpy as np\nassert list(buscar(np.array([1.0, 0.05, 0.0]), base)) == [0, 3], f'{buscar(np.array([1.0, 0.05, 0.0]), base)}'"),
             ("k = 1", "import numpy as np\nassert list(buscar(np.array([0.0, 0.0, 2.0]), base, 1)) == [2]")],
            '''
import numpy as np

def buscar(consulta, base, k=2):
    b = base / np.linalg.norm(base, axis=1, keepdims=True)
    q = consulta / np.linalg.norm(consulta)
    sims = b @ q
    return np.argsort(-sims)[:k].tolist()

base = np.array([[1.0, 0.0, 0.0], [0.7, 0.7, 0.0], [0.0, 0.0, 1.0], [0.9, 0.1, 0.0]])
print(buscar(np.array([1.0, 0.05, 0.0]), base))
''', ["Normalize as linhas da base e a consulta.", "<code>sims = b @ q</code>; ordene com <code>np.argsort(-sims)</code>."]),
        cod("Busca híbrida", "Combine os rankings da busca semântica e da por palavras com a fusão por posição recíproca (RRF): cada documento ganha 1/(60 + posição) em cada lista. Devolva os documentos ordenados pela soma.",
            '''
def rrf(*rankings, k=60):
    return []

semantica = ["d3", "d1", "d2"]
palavras = ["d1", "d4", "d3"]
print(rrf(semantica, palavras))
''',
            [("Ordem combinada", "assert rrf(['d3', 'd1', 'd2'], ['d1', 'd4', 'd3']) == ['d1', 'd3', 'd4', 'd2'], f'{rrf([\"d3\", \"d1\", \"d2\"], [\"d1\", \"d4\", \"d3\"])}'")],
            '''
def rrf(*rankings, k=60):
    pontos = {}
    for ranking in rankings:
        for pos, doc in enumerate(ranking, start=1):
            pontos[doc] = pontos.get(doc, 0) + 1 / (k + pos)
    return sorted(pontos, key=pontos.get, reverse=True)

semantica = ["d3", "d1", "d2"]
palavras = ["d1", "d4", "d3"]
print(rrf(semantica, palavras))
''', ["Para cada lista e posição (começando em 1), some <code>1 / (k + pos)</code>.", "Ordene pela soma."], rot="Mão no código · nível 2"),
        erros([("Misturar embeddings de modelos diferentes no mesmo índice.", "Os espaços são incompatíveis: reindexe tudo ao trocar o modelo."), ("Esquecer de normalizar.", "Produto escalar sem normalizar favorece vetores longos."), ("Só busca semântica para códigos e nomes próprios.", "Use híbrida.")]),
        ponte("A memória dos sistemas de IA", "<p>Bancos vetoriais guardam a “memória de longo prazo” de RAGs e agentes: documentos, conversas passadas, exemplos. O pgvector, uma extensão do Postgres (Fase 6), permite fazer isso no mesmo banco que já guarda os outros dados da aplicação.</p>"),
        quiz([
            ("Busca semântica compara:", ["Palavras exatas.", "Significados, via embeddings.", "Tamanhos de documento."], 1, "Vetores."),
            ("Para que servem índices como HNSW?", ["Busca aproximada muito rápida.", "Treinar embeddings.", "Comprimir textos."], 0, "Sem comparar com todos."),
            ("O que a busca híbrida combina?", ["Duas GPUs.", "Busca semântica e por palavras-chave.", "Dois idiomas."], 1, "O melhor dos dois."),
        ]),
    ],
    ["Busca semântica compara embeddings; por palavras acha termos exatos.", "Índices aproximados (HNSW, IVF) escalam para milhões.", "Híbrida + RRF combina os dois rankings."],
    "Agentes e uso de ferramentas.",
    livro=("HF:chapter5/6", "LLM Course, seção “Semantic search with FAISS”", "Que modelo de embeddings o curso usa?"))
