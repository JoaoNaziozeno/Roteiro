# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 3 (parte C): pré-processamento, interpretação e ética."""
from lesson_factory import *

AULAS = {}

AULAS["Normalização e padronização"] = aula(
    25,
    "Idade vai de 0 a 100; renda, de 0 a 100 mil. Para um modelo que mede distâncias ou usa gradiente, a renda grita e a idade sussurra. Colocar as colunas na mesma escala é um passo pequeno que muda muito o resultado.",
    ["padronizar (z-score) e normalizar (min-max);", "saber quais modelos precisam disso;", "ajustar o escalonador só no treino."],
    ["Pipelines e KNN."],
    [
        chute("Qual destes modelos <b>não</b> precisa de escalonamento?", ["KNN.", "Árvore de decisão.", "Regressão logística com gradiente."], 1,
              ["O KNN usa distâncias: precisa.", "Isso! Árvores só comparam valores com cortes; a escala não muda a ordem.", "O gradiente converge mal com escalas diferentes."],
              "Distância, gradiente ou regularização? Escalone. Árvores? Não precisa."),
        texto('Qual escala usar em cada coluna',
              '<p>O curso do Google aponta dois ganhos de deixar as colunas em intervalos parecidos. O treino '
              '<b>converge mais rápido</b>, porque a descida do gradiente deixa de oscilar. E o modelo aprende '
              '<b>pesos adequados</b> para cada coluna, em vez de dar atenção demais às de intervalo largo. O '
              'scikit-learn acrescenta que o kernel RBF da SVM e as penalidades L1 e L2 supõem colunas com '
              'variâncias da mesma ordem.</p>'
              + '<p><b>Min-max</b> leva o menor valor a 0 e o maior a 1. Com valores entre 100 e 900, o 300 vira (300 '
              '− 100) / (900 − 100) = 0,25. Funciona bem quando os limites são estáveis, há poucos outliers e os '
              'valores se espalham de modo parecido pelo intervalo, como na idade. O Google observa que a maioria '
              'das colunas reais não cumpre tudo isso.</p>'
              + '<p><b>Z-score</b> responde a quantos desvios-padrão o valor está da média. Com média 100 e desvio '
              '20, o 130 vira (130 − 100) / 20 = +1,5. É a escolha mais comum quando a distribuição lembra um '
              'sino.</p>'
              + '<p><b>O que um outlier faz.</b> Em 20, 30, 40, 50 e 1000, o min-max deixa os quatro primeiros entre '
              '0 e 0,03. O z-score também sofre, porque o 1000 puxa a média e o desvio: os quatro ficam entre −0,54 '
              'e −0,46. O <code>RobustScaler</code> usa a mediana e a distância entre os quartis, e devolve −1, '
              '−0,5, 0, 0,5 e 48. Os valores comuns continuam distinguíveis, e o estranho continua estranho.</p>'
              + '<p><b>Log e corte.</b> Quando poucos valores são enormes, como em vendas de livros, o logaritmo '
              'aproxima as pontas: ln(100) ≈ 4,6 e ln(1.000.000) ≈ 13,8. O segundo número é 10.000 vezes maior, mas '
              'seu log é só três vezes maior. Já o <b>corte</b> (<i>clipping</i>) limita os extremos a um valor '
              'máximo.</p>'
              + '<p><b>Aprender e aplicar são passos separados.</b> O <code>fit</code> calcula os parâmetros (mínimo '
              'e máximo, ou média e desvio) só com o treino. O <code>transform</code> usa esses mesmos números em '
              'qualquer dado novo. Por isso um valor de teste pode passar de 1 no min-max: ele é maior que tudo o '
              'que o treino mostrou. No exercício, você escreve essas duas funções.</p>'
              + py('from sklearn.preprocessing import StandardScaler\nescala = StandardScaler()\nX_train_z = escala.fit_transform(X_train)  # aprende e aplica\nX_test_z = escala.transform(X_test)        # só aplica')
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/numerical-data/normalization?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Machine Learning Crash Course, “Dados numéricos: '
              'normalização”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/preprocessing.html#standardization-or-mean-removal-and-variance-scaling" '
              'target="_blank" rel="noopener">scikit-learn, “Preprocessing data” (padronização, intervalo e '
              'outliers)</a>.</i></p>',
              rot='Teoria · Google e scikit-learn'),
        nota("As duas formas", [
            (r"$z = \frac{x - \mu}{\sigma}$", "padronização", "Média 0 e desvio 1. Padrão para a maioria dos modelos."),
            (r"$x' = \frac{x - \min}{\max - \min}$", "min-max", "Entre 0 e 1. Comum em imagens e redes neurais."),
            ("<code>RobustScaler</code>", "robusto", "Usa mediana e quartis: resiste a outliers."),
            ("<code>np.log1p(x)</code>", "logaritmo", "Para colunas muito assimétricas, como renda e preços."),
        ]),
        cod("Min-max com parâmetros do treino", "Implemente <code>minmax_fit</code> (devolve mínimo e máximo do treino) e <code>minmax_transform</code>. Valores do teste podem sair de [0, 1], e isso é esperado.",
            '''
import numpy as np

def minmax_fit(x):
    return 0.0, 1.0

def minmax_transform(x, minimo, maximo):
    return x

treino = np.array([10.0, 20.0, 30.0])
teste = np.array([40.0])
mn, mx = minmax_fit(treino)
print(minmax_transform(treino, mn, mx), minmax_transform(teste, mn, mx))
''',
            [("Treino entre 0 e 1", "import numpy as np\nmn, mx = minmax_fit(np.array([10.0, 20, 30]))\nassert np.allclose(minmax_transform(np.array([10.0, 20, 30]), mn, mx), [0, 0.5, 1])"),
             ("Teste usa parâmetros do treino", "import numpy as np\nmn, mx = minmax_fit(np.array([10.0, 20, 30]))\nassert np.allclose(minmax_transform(np.array([40.0]), mn, mx), [1.5])")],
            '''
import numpy as np

def minmax_fit(x):
    return x.min(), x.max()

def minmax_transform(x, minimo, maximo):
    return (x - minimo) / (maximo - minimo)

treino = np.array([10.0, 20.0, 30.0])
teste = np.array([40.0])
mn, mx = minmax_fit(treino)
print(minmax_transform(treino, mn, mx), minmax_transform(teste, mn, mx))
''', ["<code>x.min(), x.max()</code> no fit; a fórmula no transform."]),
        erros([("Ajustar o escalonador nos dados inteiros.", "Vazamento: ajuste só no treino (pipeline resolve)."), ("Min-max com outliers.", "Um valor extremo espreme todos os outros perto de zero. Use padronização ou RobustScaler."), ("Escalonar a variável-alvo e esquecer de desfazer.", "As previsões ficam na escala errada.")]),
        ponte("Normalização dentro das redes", "<p>Redes neurais normalizam não só a entrada: BatchNorm e LayerNorm (Fase 4) padronizam as ativações dentro da rede. Todo Transformer tem LayerNorm em cada bloco. A ideia desta aula vive no coração dos LLMs.</p>"),
        quiz([
            ("Padronização produz:", ["Valores entre 0 e 1.", "Média 0 e desvio 1.", "Só valores positivos."], 1, "z-score."),
            ("Qual escalonador resiste a outliers?", ["MinMaxScaler.", "RobustScaler.", "Nenhum."], 1, "Mediana e quartis."),
            ("Onde ajustar o escalonador?", ["No conjunto inteiro.", "Só no treino.", "Só no teste."], 1, "E aplicar no resto."),
        ]),
    ],
    ["Escalone para modelos com distância, gradiente ou regularização.", "Padronização (z) é o padrão; min-max para [0, 1].", "Ajuste só no treino."],
    "Dados desbalanceados.",
    livro=("PDSH:05.04-feature-engineering", "Seção 5.4, “Feature Engineering”, parte sobre transformações", "Que transformações de atributos o livro sugere?"))

AULAS["Dados desbalanceados (SMOTE)"] = aula(
    30,
    "Fraudes são 0,2% das transações; doenças raras, 1 em mil. Com classes tão desiguais, o modelo aprende que “nunca” é uma ótima resposta. Há três frentes para resolver: a métrica, os pesos e os dados.",
    ["reconhecer o problema do desbalanceamento;", "usar pesos de classe, reamostragem e SMOTE;", "ajustar o limiar de decisão."],
    ["Métricas e matriz de confusão."],
    [
        chute("Qual a <b>primeira</b> coisa a mudar num problema com 1% de positivos?", ["Gerar dados sintéticos com SMOTE.", "Trocar a métrica: parar de olhar acurácia.", "Comprar uma GPU."], 1,
              ["SMOTE pode ajudar, mas não antes de medir direito.", "Isso! Com a métrica certa (recall, F1, AUC-PR), você vê o problema e mede a melhora.", "Hardware não resolve."],
              "Métrica → pesos → limiar → reamostragem, nessa ordem."),
        texto('Pesos, reamostragem e limiar',
              '<p><b>Por que é difícil treinar.</b> O curso do Google dá um exemplo com 200 girassóis e 2 rosas. Em '
              'lotes de 20 exemplos, a maioria não traz nenhuma rosa, e o modelo quase não tem com o que aprender a '
              'classe rara. As ferramentas abaixo atacam esse problema em pontos diferentes: no erro, nos dados e '
              'na decisão.</p>'
              + '<p><b>Pesos: mudar o custo do erro.</b> Com <code>class_weight="balanced"</code>, o scikit-learn dá '
              'a cada classe o peso n / (número de classes × exemplos da classe). Em 1.000 exemplos com 10 '
              'positivos, cada positivo pesa 1000 / (2 × 10) = 50, e cada negativo, 1000 / (2 × 990) ≈ 0,5. Nenhum '
              'dado é criado nem descartado.</p>'
              + '<p><b>Reduzir a maioria e compensar.</b> O Google descreve uma técnica em duas etapas. Primeiro, '
              'treine com só uma parte da classe comum, por exemplo 1 a cada 25. Depois, dê peso 25 aos exemplos '
              'que ficaram. A primeira etapa faz a classe rara aparecer mais nos lotes. A segunda devolve ao modelo '
              'a proporção real, que a redução havia distorcido.</p>'
              + '<p><b>Aumentar a minoria.</b> O modo mais simples é repetir exemplos raros. O <b>SMOTE</b>, proposto '
              'por Chawla e colegas em 2002, cria exemplos novos: escolhe um exemplo raro, sorteia um dos seus '
              'vizinhos raros mais próximos e gera um ponto no segmento entre os dois. Com a = (1, 1), b = (3, 5) e '
              't = 0,25, o ponto é (1,5, 2). No exercício, você programa essa conta. Um cuidado: se um dos dois for '
              'um outlier, o ponto novo pode cair numa região que não representa a classe.</p>'
              + '<p><b>Reamostrar antes de separar engana.</b> O manual do imbalanced-learn mede isso. Balanceando '
              'todos os dados antes da validação cruzada, a acurácia balanceada foi de 0,724, mas caiu para 0,698 '
              'em dados guardados à parte. Com a reamostragem dentro do pipeline, os valores ficaram próximos: '
              '0,732 e 0,727.</p>'
              + py('from imblearn.over_sampling import SMOTE\nfrom imblearn.pipeline import make_pipeline  # o do imblearn, não o do sklearn\nfrom sklearn.linear_model import LogisticRegression\nmodelo = make_pipeline(SMOTE(random_state=0), LogisticRegression())\nmodelo.fit(X_train, y_train)  # o SMOTE só age no treino')
              + '<p><b>O limiar é outra decisão.</b> O scikit-learn separa duas perguntas: “qual a chance de chover?” '
              'e “devo levar guarda-chuva?”. O modelo responde à primeira; o limiar, à segunda. O padrão 0,5 '
              'raramente é o ideal. Se deixar passar um câncer custa muito mais que um exame extra, vale avisar com '
              'probabilidades bem menores. Escolha o limiar na validação, nunca no teste.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/imbalanced-datasets?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Machine Learning Crash Course, “Conjuntos de dados com '
              'classes desequilibradas”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/generated/sklearn.utils.class_weight.compute_class_weight.html" '
              'target="_blank" rel="noopener">scikit-learn, “compute_class_weight”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/classification_threshold.html" target="_blank" '
              'rel="noopener">“Tuning the decision threshold”</a>, <a '
              'href="https://imbalanced-learn.org/stable/over_sampling.html" target="_blank" '
              'rel="noopener">imbalanced-learn, “Over-sampling”</a>, <a '
              'href="https://imbalanced-learn.org/stable/common_pitfalls.html" target="_blank" '
              'rel="noopener">“Common pitfalls”</a> e <a href="https://arxiv.org/abs/1106.1813" target="_blank" '
              'rel="noopener">Chawla et al. (2002), resumo do artigo do SMOTE</a>.</i></p>',
              rot='Teoria · Google, scikit-learn e imbalanced-learn'),
        nota("As ferramentas", [
            ("<code>class_weight=\"balanced\"</code>", "pesos", "Erros na classe rara custam mais. Simples e eficaz."),
            ("Undersampling", "menos da maioria", "Descarta exemplos comuns; perde informação."),
            ("Oversampling / SMOTE", "mais da minoria", "Repete ou cria exemplos sintéticos entre vizinhos da classe rara."),
            ("Ajuste de limiar", "decisão", "Baixar o limiar aumenta o recall da classe rara."),
            ("Reamostrar só o treino", "regra de ouro", "Validação e teste mantêm a proporção real."),
        ]),
        cod("SMOTE na mão", "O SMOTE cria um ponto sintético entre um exemplo raro e um vizinho raro: novo = a + t·(b − a), com t entre 0 e 1. Complete a função e gere 4 pontos novos.",
            '''
import numpy as np

def smote_par(a, b, t):
    return a

rng = np.random.default_rng(0)
raros = np.array([[1.0, 1.0], [2.0, 2.0], [1.5, 2.5]])
novos = []
for _ in range(4):
    i, j = rng.choice(len(raros), 2, replace=False)
    novos.append(smote_par(raros[i], raros[j], rng.random()))
print(np.round(novos, 2))
''',
            [("Ponto no meio do caminho", "import numpy as np\nassert np.allclose(smote_par(np.array([0.0, 0]), np.array([2.0, 4]), 0.5), [1, 2])"),
             ("t=0 devolve a, t=1 devolve b", "import numpy as np\na, b = np.array([1.0, 1]), np.array([3.0, 5])\nassert np.allclose(smote_par(a, b, 0), a) and np.allclose(smote_par(a, b, 1), b)")],
            '''
import numpy as np

def smote_par(a, b, t):
    return a + t * (b - a)

rng = np.random.default_rng(0)
raros = np.array([[1.0, 1.0], [2.0, 2.0], [1.5, 2.5]])
novos = []
for _ in range(4):
    i, j = rng.choice(len(raros), 2, replace=False)
    novos.append(smote_par(raros[i], raros[j], rng.random()))
print(np.round(novos, 2))
''', ["<code>a + t * (b - a)</code>"]),
        erros([("Reamostrar antes de separar treino e teste.", "Exemplos sintéticos vazam para o teste e as métricas ficam falsas."), ("SMOTE em dados categóricos.", "Interpolar “Recife” e “Natal” não faz sentido. Use SMOTENC ou pesos."), ("Esquecer que o limiar padrão é 0,5.", "Com classes raras, o melhor limiar costuma ser bem menor.")]),
        ponte("Desbalanceamento em IA moderna", "<p>Moderação de conteúdo, detecção de alucinações e classificação de intenção raras sofrem do mesmo problema. Com LLMs, uma saída comum é gerar exemplos sintéticos da classe rara com o próprio modelo, o “SMOTE” da era generativa, com os mesmos cuidados.</p>"),
        quiz([
            ("Por que a acurácia engana com classes raras?", ["Fica sempre baixa.", "Um modelo que só prevê a classe comum já tem acurácia alta.", "Não engana."], 1, "99% sem pegar nada."),
            ("Onde aplicar a reamostragem?", ["No conjunto inteiro.", "Só no treino.", "Só no teste."], 1, "Teste com a proporção real."),
            ("O que o SMOTE faz?", ["Apaga exemplos da maioria.", "Cria exemplos sintéticos da minoria entre vizinhos.", "Muda os rótulos."], 1, "Interpolação."),
        ]),
    ],
    ["Com classes raras, troque a métrica antes de tudo.", "Pesos de classe e ajuste de limiar resolvem muito.", "Reamostragem e SMOTE só no treino."],
    "Seleção de atributos.",
    livro=("MLCC:", "Google ML Crash Course, “Classification”, parte sobre desbalanceamento", "Que técnica de downsampling com peso o curso descreve?"))

AULAS["Seleção de atributos"] = aula(
    25,
    "Mais colunas não é sempre melhor: colunas inúteis trazem ruído, overfitting e custo. Selecionar atributos é ficar com o que ajuda a prever, e de quebra ter um modelo mais rápido e mais fácil de explicar.",
    ["remover atributos constantes e redundantes;", "usar filtros, métodos embutidos e eliminação recursiva;", "evitar vazamento na seleção."],
    ["Correlação, Lasso e validação cruzada."],
    [
        chute("Duas colunas têm correlação 0,99 entre si (preço em reais e em dólares). O que fazer?", ["Manter as duas, mais informação.", "Manter uma: a outra é redundante.", "Remover as duas."], 1,
              ["É a mesma informação duas vezes.", "Isso! Redundância só aumenta custo e instabilidade dos pesos.", "Uma delas é útil."],
              "Comece pelo óbvio: constantes, duplicadas e quase idênticas."),
        texto('Do filtro rápido à busca com o modelo',
              '<p>As três famílias diferem em <b>quem julga a coluna</b>. No filtro, é uma medida estatística, sem '
              'treinar o modelo. Nos embutidos, é o próprio treino. Nos wrappers, é o resultado de treinar várias '
              'vezes. Quanto mais o modelo participa, mais caro fica.</p>'
              + '<p><b>Filtro por variância.</b> Uma coluna com o mesmo valor em todas as linhas tem variância zero e '
              'não ajuda a separar nada; o <code>VarianceThreshold</code> a remove por padrão. Cuidado com limites '
              'maiores que zero: a variância depende da unidade. A mesma distância tem variância um milhão de vezes '
              'maior em metros do que em quilômetros.</p>'
              + '<p><b>Filtro por relação com o alvo.</b> O <code>SelectKBest</code> dá uma nota a cada coluna e fica '
              'com as k melhores. O teste F mede só relação <b>linear</b>. A <b>informação mútua</b> capta qualquer '
              'tipo de dependência, mas precisa de mais exemplos. No código, y depende totalmente de x, e mesmo '
              'assim a correlação é zero:</p>'
              + py('import numpy as np\nx = np.array([-2, -1, 0, 1, 2])\ny = x ** 2\nprint(np.corrcoef(x, y)[0, 1])  # 0.0')
              + '<p>Essas notas olham <b>uma coluna por vez</b>, e disso saem dois limites. Elas não percebem colunas '
              'que só ajudam em conjunto. E dão nota alta a duas colunas quase iguais, sem notar a repetição. Por '
              'isso o exercício também compara as colunas entre si: mantém a primeira de cada par muito '
              'correlacionado e descarta a segunda.</p>'
              + '<p><b>Embutidos.</b> O <code>SelectFromModel</code> treina um modelo e descarta as colunas de peso '
              'ou importância baixa. Com o Lasso, quanto maior o alpha, menos colunas sobram.</p>'
              + '<p><b>Wrappers.</b> A <b>RFE</b> treina com todas as colunas, remove a menos importante e repete até '
              'chegar à quantidade pedida; a <b>RFECV</b> escolhe essa quantidade por validação cruzada. A '
              '<b>seleção sequencial</b> decide pela nota de validação: a versão <i>forward</i> começa do zero e '
              'acrescenta a melhor coluna por vez, e a <i>backward</i> começa com todas e vai tirando. As duas '
              'podem chegar a conjuntos diferentes. O custo pesa: para ir de 10 a 9 colunas com 5 partes, a '
              'sequencial treina 10 × 5 = 50 modelos, e a RFE, só um.</p>'
              + py('from sklearn.feature_selection import SelectKBest, f_classif\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.pipeline import make_pipeline\nmodelo = make_pipeline(SelectKBest(f_classif, k=10), LogisticRegression())\nnotas = cross_val_score(modelo, X, y, cv=5)  # seleção refeita em cada parte')
              + '<p><i>Fonte: <a href="https://scikit-learn.org/stable/modules/feature_selection.html" '
              'target="_blank" rel="noopener">scikit-learn, “Feature selection” (seções 1.13.1 a '
              '1.13.6)</a>.</i></p>',
              rot='Teoria · documentação do scikit-learn'),
        nota("Três famílias", [
            ("Filtros", "antes do modelo", "Variância baixa, correlação com o alvo, informação mútua. Rápidos."),
            ("Embutidos", "durante o treino", "Lasso zera pesos; árvores dão importância."),
            ("Wrappers (RFE)", "testando o modelo", "Remove o pior atributo e treina de novo, repetidamente. Caro."),
            ("Seleção dentro da validação", "regra", "Escolher atributos olhando o conjunto todo vaza informação."),
        ]),
        cod("Filtro simples", "Remova as colunas com variância zero e, de cada par com correlação absoluta acima de 0.95, remova a segunda. Devolva a lista de colunas mantidas.",
            '''
import pandas as pd

def selecionar(df, limite=0.95):
    return list(df.columns)

df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [2, 4, 6, 8.1], "c": [5, 5, 5, 5], "d": [4, 1, 3, 2]})
print(selecionar(df))
''',
            [("Mantém a e d", "assert selecionar(df) == ['a', 'd'], f'deu {selecionar(df)}'")],
            '''
import pandas as pd

def selecionar(df, limite=0.95):
    cols = [c for c in df.columns if df[c].var() > 0]
    mantidas = []
    for c in cols:
        if all(abs(df[c].corr(df[m])) <= limite for m in mantidas):
            mantidas.append(c)
    return mantidas

df = pd.DataFrame({"a": [1, 2, 3, 4], "b": [2, 4, 6, 8.1], "c": [5, 5, 5, 5], "d": [4, 1, 3, 2]})
print(selecionar(df))
''', ["Primeiro filtre <code>df[c].var() &gt; 0</code>.", "Depois mantenha uma coluna só se não for muito correlacionada com as já mantidas."]),
        erros([("Selecionar atributos com o dataset inteiro e depois validar.", "Vazamento: a seleção “viu” a validação. Faça dentro do pipeline."), ("Remover atributos só por correlação baixa com o alvo.", "Um atributo pode ser útil em combinação com outros."), ("Confiar em uma única execução da RFE.", "Confira a estabilidade com validação cruzada.")]),
        ponte("Seleção em LLMs: o contexto", "<p>Num RAG, escolher quais trechos entram no prompt é seleção de atributos: trechos inúteis distraem o modelo e custam tokens. Menos e melhor vale também para contexto.</p>"),
        quiz([
            ("Qual método é “embutido”?", ["Variância mínima.", "Lasso.", "Correlação com o alvo."], 1, "A seleção acontece no treino."),
            ("Por que remover colunas redundantes?", ["Para aumentar a acurácia sempre.", "Reduzem custo e instabilidade sem trazer informação nova.", "Não se deve remover."], 1, "Mesma informação duas vezes."),
            ("Onde fazer a seleção?", ["Antes de separar os dados.", "Dentro da validação, no pipeline.", "No teste."], 1, "Evita vazamento."),
        ]),
    ],
    ["Tire constantes, duplicadas e redundantes.", "Filtros, métodos embutidos e RFE.", "Selecione dentro da validação."],
    "Vazamento de dados: o erro que faz modelos parecerem geniais.",
    livro=("ISLP", "Capítulo 6, seção 6.1, “Subset Selection”", "Quais as diferenças entre forward e backward selection?"))

AULAS["Vazamento de dados (data leakage)"] = aula(
    30,
    "Um modelo com 99% de acurácia na validação e 60% em produção quase sempre tem a mesma causa: em algum lugar, a resposta vazou para os dados de treino. É o erro mais caro do machine learning, porque parece um sucesso.",
    ["reconhecer os tipos de vazamento;", "desconfiar de resultados bons demais;", "montar processos que impedem vazamento."],
    ["Treino/validação/teste, pipelines e séries temporais."],
    [
        chute("Para prever se um paciente terá pneumonia, o modelo usa a coluna “tomou antibiótico”. A acurácia é 98%. O que houve?", ["O modelo é excelente.", "Vazamento: o antibiótico é dado <b>depois</b> do diagnóstico.", "Faltou normalizar."], 1,
              ["Bom demais para ser verdade.", "Isso! No momento da previsão, essa informação ainda não existe.", "Normalizar não cria esse tipo de acerto."],
              "Pergunta-chave: no instante da previsão, eu teria esse dado?"),
        texto('Como o vazamento engana até pesquisadores',
              '<p>A definição do scikit-learn é direta: há vazamento quando o modelo é construído com informação '
              'que <b>não estaria disponível na hora de prever</b>. O resultado é uma avaliação otimista demais e '
              'um desempenho pior com dados realmente novos.</p>'
              + '<p><b>Não é só erro de iniciante.</b> Os pesquisadores Sayash Kapoor e Arvind Narayanan reuniram 41 '
              'trabalhos, de 30 áreas, que apontam esse tipo de erro. Juntos, eles afetam 648 artigos científicos '
              '(lista atualizada em maio de 2024). Os autores agrupam os casos em três '
              'famílias:</p><ol><li><b>treino e teste mal separados:</b> pré-processamento ou seleção feitos com '
              'tudo junto, ou exemplos repetidos dos dois lados;</li><li><b>atributos ilegítimos:</b> colunas que o '
              'modelo não deveria ter, como uma que é quase o próprio alvo disfarçado;</li><li><b>teste que não '
              'representa o uso real:</b> por exemplo, dados do futuro no treino ou a mesma pessoa no treino e no '
              'teste.</li></ol>'
              + '<p><b>Uma demonstração com puro acaso.</b> O manual do scikit-learn cria 200 exemplos com 10.000 '
              'colunas aleatórias e um alvo sorteado. Não há nada a aprender, então o certo é acertar perto de 50%. '
              'Escolhendo as 25 melhores colunas com todos os dados, o modelo chega a 76% no teste. Escolhendo só '
              'com o treino, volta a 50%. Entre milhares de colunas, algumas parecem ligadas ao alvo por sorte, '
              'inclusive nas linhas de teste:</p>'
              + py('import numpy as np\nrng = np.random.default_rng(0)\nX = rng.normal(size=(100, 5000))  # só ruído\ny = rng.integers(0, 2, 100)       # alvo sorteado\ncorr = [abs(np.corrcoef(X[:, j], y)[0, 1]) for j in range(5000)]\nprint(round(max(corr), 2))        # 0.4: parece um bom atributo')
              + '<p><b>A regra para o pré-processamento.</b> Separe treino e teste <b>antes</b> de qualquer '
              'transformação e nunca chame <code>fit</code> com dados de teste. Isso vale para escalonar, preencher '
              'valores ausentes, aplicar PCA e selecionar colunas. O pipeline faz isso sozinho, também dentro da '
              'validação cruzada. Quando há várias linhas do mesmo paciente ou cliente, o <code>GroupKFold</code> '
              'mantém cada grupo de um lado só.</p>'
              + '<p><b>O pipeline não vê atributos ilegítimos.</b> Eles exigem conhecer a história de cada coluna: '
              'quando ela é preenchida, e por causa de quê? Para prever se um cliente deixará de pagar um '
              'empréstimo, a renda declarada no pedido é segura. Já “enviado para cobrança” só é preenchido depois '
              'do atraso. No exercício, faça essas duas perguntas a cada coluna.</p>'
              + '<p><i>Fontes: <a href="https://scikit-learn.org/stable/common_pitfalls.html#data-leakage" '
              'target="_blank" rel="noopener">scikit-learn, “Common pitfalls”, parte “Data leakage”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data" '
              'target="_blank" rel="noopener">“Cross-validation iterators for grouped data”</a> e <a '
              'href="https://reproducible.cs.princeton.edu/" target="_blank" rel="noopener">Kapoor e Narayanan, '
              '<i>Leakage and the Reproducibility Crisis in ML-based Science</i></a>.</i></p>',
              rot='Teoria · scikit-learn e Kapoor e Narayanan (Princeton)'),
        tabela("Tipos de vazamento", ["Tipo", "Exemplo", "Defesa"], [
            ["Do alvo", "Atributo que só existe depois do evento", "Pergunte se o dado existe no momento da previsão"],
            ["Do pré-processamento", "Média ou escalonador ajustado em todos os dados", "Pipeline; fit só no treino"],
            ["Temporal", "Treinar com dados do futuro", "Divisão por tempo"],
            ["De grupo", "Mesmo cliente no treino e no teste", "Divisão agrupada"],
            ["Duplicados", "Mesmo exemplo nos dois lados", "Deduplicar antes de separar"],
        ]),
        cod("Caça ao vazamento", "Para cada coluna candidata a prever <b>cancelamento de assinatura</b>, marque True se ela vaza (só existe depois do cancelamento) e False se é segura.",
            '''
colunas = {
    "meses_de_contrato": None,
    "data_do_pedido_de_cancelamento": None,
    "chamados_no_suporte_ultimo_mes": None,
    "motivo_do_cancelamento": None,
    "valor_da_mensalidade": None,
    "reembolso_emitido": None,
}
print(colunas)
''',
            [("Classificação correta", "certo = {'meses_de_contrato': False, 'data_do_pedido_de_cancelamento': True, 'chamados_no_suporte_ultimo_mes': False, 'motivo_do_cancelamento': True, 'valor_da_mensalidade': False, 'reembolso_emitido': True}\nerr = [k for k in certo if colunas[k] is not certo[k]]\nassert not err, f'reveja: {err}'")],
            '''
colunas = {
    "meses_de_contrato": False,
    "data_do_pedido_de_cancelamento": True,
    "chamados_no_suporte_ultimo_mes": False,
    "motivo_do_cancelamento": True,
    "valor_da_mensalidade": False,
    "reembolso_emitido": True,
}
print(colunas)
''', ["Pergunte, para cada coluna: ela existiria antes de o cliente cancelar?"]),
        erros([("Comemorar um resultado bom demais.", "Investigue: qual atributo mais importa? Ele faz sentido?"), ("Engenharia de atributos com o dataset inteiro.", "Médias por grupo, contagens e alvos agregados devem vir só do treino."), ("Avaliar com dados mais antigos que o treino.", "O teste deve ser o futuro.")]),
        ponte("Vazamento em LLMs", "<p>Se as perguntas de um benchmark estão na internet, provavelmente estão nos dados de treino do LLM: a nota fica inflada. Em RAG, avaliar com perguntas criadas a partir dos mesmos documentos usados para ajustar o sistema também vaza.</p>"),
        quiz([
            ("Qual sinal típico de vazamento?", ["Resultado bom demais e queda em produção.", "Treino lento.", "Muitas colunas."], 0, "Bom demais para ser verdade."),
            ("Escalonar os dados antes de separar é:", ["Correto.", "Vazamento do pré-processamento.", "Obrigatório."], 1, "A média usou o teste."),
            ("Como evitar vazamento temporal?", ["Embaralhando.", "Separando treino e teste pelo tempo.", "Usando mais colunas."], 1, "Passado treina, futuro testa."),
        ]),
    ],
    ["Vazamento é usar informação que não existiria no momento da previsão.", "Pipeline, divisão temporal e agrupada são as defesas.", "Desconfie de resultados bons demais."],
    "Séries temporais com machine learning.",
    livro=("MLCC:", "Google ML Crash Course, “Datasets, generalization, and overfitting”", "Que cuidados com a divisão dos dados o curso recomenda?"))

AULAS["Séries temporais com ML"] = aula(
    35,
    "Prever as vendas da semana que vem com um modelo de machine learning é possível, desde que você transforme o tempo em atributos e respeite uma regra sagrada: o modelo só pode ver o passado.",
    ["transformar uma série em tabela com defasagens e janelas;", "validar avançando no tempo;", "comparar com baselines ingênuos."],
    ["Séries temporais (Fase 2), Gradient Boosting e vazamento."],
    [
        chute("Qual é o primeiro modelo a testar para prever as vendas de amanhã?", ["Uma rede neural profunda.", "“Amanhã = hoje” (ou = mesmo dia da semana passada).", "Uma regressão com 300 atributos."], 1,
              ["Sem um baseline, você não sabe se a rede ajudou.", "Isso! Baselines ingênuos são surpreendentemente difíceis de vencer, e dão a régua.", "Comece simples."],
              "Se o seu modelo não bate o “repita a semana passada”, ele não serve."),
        texto('Prever só com o que já aconteceu',
              '<p><b>Comece pelos métodos simples.</b> Hyndman e Athanasopoulos dizem que alguns deles são '
              'surpreendentemente eficazes e os usam como referência no livro todo:</p><ul><li><b>média:</b> a '
              'previsão é a média do histórico;</li><li><b>ingênuo:</b> repete o último valor;</li><li><b>ingênuo '
              'sazonal:</b> repete o último valor da mesma estação. Em vendas diárias com ciclo semanal, a previsão '
              'para sábado é o sábado passado.</li></ul><p>O exercício compara o sazonal com uma variação da média, '
              'que usa só os últimos 7 dias.</p>'
              + '<p><b>Transformar a série em tabela.</b> Uma série é uma única coluna em ordem, sem X e y prontos. '
              'As <b>defasagens</b> criam o X: em cada linha, o alvo é o valor de hoje, e os atributos são valores '
              'passados.</p>'
              + py('import pandas as pd\ns = pd.Series([10, 12, 15, 11, 18])\ntabela = pd.DataFrame({\n    "hoje": s,\n    "ontem": s.shift(1),\n    "media3": s.shift(1).rolling(3).mean(),\n})\nprint(tabela)')
              + '<p>Na última linha, hoje é 18, ontem é 11 e media3 é (12 + 15 + 11) / 3 ≈ 12,67. O '
              '<code>shift(1)</code> antes do <code>rolling</code> deixa o 18 de fora; sem ele, a resposta entraria '
              'na própria pista. As primeiras linhas têm <code>NaN</code>, porque ainda não há passado suficiente, '
              'e costumam ser removidas.</p>'
              + '<p><b>Validar avançando no tempo.</b> Valores próximos no tempo se parecem. Se você embaralha, o '
              'teste fica cercado de vizinhos que estavam no treino. Num exemplo do scikit-learn com aluguel de '
              'bicicletas, o erro percentual médio foi de 39% com divisão aleatória e de 46% na primeira divisão '
              'por tempo. O segundo é pior, porém mais honesto.</p>'
              + '<p>O <code>TimeSeriesSplit</code> faz a divisão certa. Com 6 pontos e 3 divisões, treina com 0–2 e '
              'testa no 3, treina com 0–3 e testa no 4, treina com 0–4 e testa no 5. O treino cresce, e o teste '
              'está sempre à frente. O parâmetro <code>gap</code> deixa um intervalo entre os dois. A nota final é '
              'a média dos testes.</p>'
              + py('from sklearn.model_selection import TimeSeriesSplit, cross_val_score\ncv = TimeSeriesSplit(n_splits=5)\nnotas = cross_val_score(modelo, X, y, cv=cv, scoring="neg_mean_absolute_error")\nprint(-notas.mean())  # MAE médio; compare com o do ingênuo sazonal')
              + '<p><b>Atenção ao horizonte.</b> Para prever daqui a 7 dias, o valor de “ontem” em relação ao dia '
              'previsto ainda não existe. Use só defasagens de 7 dias ou mais, e avalie com essa mesma '
              'distância.</p>'
              + '<p><i>Fontes: <a href="https://otexts.com/fpp3/toolbox.html#sec-simple-methods" target="_blank" '
              'rel="noopener">Hyndman e Athanasopoulos, <i>Forecasting: Principles and Practice</i> (3ª ed.), “Some '
              'simple forecasting methods”</a>, <a href="https://otexts.com/fpp3/toolbox.html#sec-tscv" '
              'target="_blank" rel="noopener">“Time series cross-validation”</a>, <a '
              'href="https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html" '
              'target="_blank" rel="noopener">scikit-learn, “Lagged features for time series forecasting”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/cross_validation.html#time-series-split" '
              'target="_blank" rel="noopener">“Time Series Split”</a>.</i></p>',
              rot='Teoria · Forecasting: Principles and Practice e scikit-learn'),
        nota("Do tempo à tabela", [
            ("Defasagens (<i>lags</i>)", "<code>shift(1)</code>, <code>shift(7)</code>", "O valor de ontem e de uma semana atrás."),
            ("Janelas", "<code>shift(1).rolling(7).mean()</code>", "Média dos últimos 7 dias, sem incluir hoje."),
            ("Calendário", "dia da semana, mês, feriado", "Os ciclos."),
            ("<code>TimeSeriesSplit</code>", "validação", "Treina no passado, valida no período seguinte, avança."),
        ]),
        cod("Baseline sazonal × média", "Compare dois baselines nas últimas 14 observações: “igual a 7 dias atrás” e “média dos 7 dias anteriores”. Guarde os erros absolutos médios (MAE) e descubra o melhor.",
            '''
import numpy as np

dias = np.arange(70)
vendas = 100 + 30 * (dias % 7 >= 5) + np.random.default_rng(0).normal(0, 3, 70)

mae_sazonal = None
mae_media = None
print(mae_sazonal, mae_media)
''',
            [("Calcula os dois", "assert mae_sazonal is not None and mae_media is not None"), ("Sazonal vence", "assert mae_sazonal < mae_media, f'sazonal={mae_sazonal:.2f}, media={mae_media:.2f}'"),
             ("Valores coerentes", "import numpy as np\nesp = np.mean(np.abs(vendas[56:] - vendas[49:63]))\nassert abs(mae_sazonal - esp) < 1e-9")],
            '''
import numpy as np

dias = np.arange(70)
vendas = 100 + 30 * (dias % 7 >= 5) + np.random.default_rng(0).normal(0, 3, 70)

alvo = vendas[56:]
prev_sazonal = vendas[49:63]
prev_media = np.array([vendas[t - 7:t].mean() for t in range(56, 70)])

mae_sazonal = np.mean(np.abs(alvo - prev_sazonal))
mae_media = np.mean(np.abs(alvo - prev_media))
print(mae_sazonal, mae_media)
''', ["Alvo: <code>vendas[56:]</code>; sazonal: <code>vendas[49:63]</code>.", "Média: para cada t, <code>vendas[t-7:t].mean()</code>."]),
        erros([("Embaralhar na validação.", "O modelo vê o futuro. Use <code>TimeSeriesSplit</code>."), ("Janela que inclui o próprio dia.", "Vazamento: aplique <code>shift(1)</code> antes do <code>rolling</code>."), ("Avaliar só um período.", "Valide em várias janelas: o desempenho muda com a estação.")]),
        ponte("Previsão e modelos de fundação", "<p>Já existem “LLMs de séries temporais” (modelos pré-treinados em milhões de séries, como Chronos e TimesFM) que preveem sem treino específico. Mesmo assim, a avaliação continua a mesma desta aula: baseline ingênuo e validação avançando no tempo.</p>"),
        quiz([
            ("O que é um lag de 7 dias?", ["A média da semana.", "O valor de 7 dias atrás como atributo.", "Um atraso no treino."], 1, "<code>shift(7)</code>."),
            ("Por que comparar com um baseline ingênuo?", ["É obrigatório por lei.", "Para saber se o modelo complexo realmente ajuda.", "Para treinar mais rápido."], 1, "É a régua."),
            ("Qual validação usar?", ["KFold embaralhado.", "TimeSeriesSplit.", "Nenhuma."], 1, "Respeita o tempo."),
        ]),
    ],
    ["Transforme o tempo em atributos: lags, janelas e calendário.", "Valide avançando no tempo.", "Sempre compare com um baseline ingênuo."],
    "Importância de atributos.",
    livro=("MLCC:", "Google ML Crash Course, módulo sobre dados numéricos", "Como o curso recomenda transformar atributos de tempo?"))

AULAS["Importância de atributos"] = aula(
    25,
    "“Quais fatores mais pesam na previsão?” É a pergunta que todo gestor faz. A importância por permutação responde com um experimento simples: embaralhe uma coluna e veja o quanto o modelo piora.",
    ["calcular importância por permutação;", "conhecer as limitações da importância das árvores;", "interpretar importâncias com cuidado."],
    ["Random Forest e métricas."],
    [
        chute("Ao embaralhar a coluna “renda”, a acurácia caiu de 85% para 84%. Ao embaralhar “histórico de pagamento”, caiu para 62%. Qual importa mais?", ["Renda.", "Histórico de pagamento.", "As duas igualmente."], 1,
              ["A queda foi pequena.", "Isso! Destruir a informação dessa coluna derrubou o modelo.", "As quedas foram muito diferentes."],
              "Importância = quanto o modelo depende daquela coluna."),
        texto('Embaralhar, medir e desconfiar',
              '<p>Embaralhar uma coluna quebra a ligação entre ela e o alvo, mas mantém os mesmos valores, só que '
              'em linhas trocadas. Se a nota do modelo cai, ele dependia dela. O modelo <b>não é treinado de '
              'novo</b>: a técnica examina um modelo pronto e, por isso, funciona com qualquer um.</p>'
              + '<p><b>O algoritmo:</b></p><ol><li>calcule a nota de referência com os dados intactos;</li><li>para '
              'cada coluna, embaralhe só ela e calcule a nova nota;</li><li>repita algumas vezes e tire a média, '
              'porque cada sorteio dá um resultado um pouco diferente;</li><li>importância = nota de referência − '
              'média das notas embaralhadas.</li></ol><p>No exercício, você faz uma única repetição. Lembre-se de '
              'embaralhar uma <b>cópia</b>: se alterar o X original, a próxima coluna será testada com dados já '
              'estragados.</p>'
              + py('from sklearn.inspection import permutation_importance\nr = permutation_importance(modelo, X_val, y_val, n_repeats=30, random_state=0)\nfor nome, media, desvio in zip(X_val.columns, r.importances_mean, r.importances_std):\n    print(nome, round(media, 3), "+/-", round(desvio, 3))')
              + '<p><b>Como ler o resultado.</b> Num exemplo da documentação, sobre diabetes, o modelo tem R² de '
              '0,356 na validação, e embaralhar o índice de massa corporal custa 0,176, com desvio de 0,048. O '
              'manual só lista colunas cuja média supera dois desvios; abaixo disso, a queda pode ser sorte do '
              'embaralhamento. A métrica também conta: outra nota pode mudar a ordem, sobretudo com classes '
              'desbalanceadas.</p>'
              + '<p><b>Primeiro confira se o modelo é bom.</b> Uma coluna sem importância num modelo ruim pode ser '
              'essencial num modelo bom. A técnica mede o quanto <i>aquele modelo</i> usa a coluna, não o valor '
              'dela em si. E meça na validação: uma coluna importante só no treino é sinal de overfitting.</p>'
              + '<p><b>A armadilha das colunas gêmeas.</b> Se duas colunas são quase iguais, embaralhar uma deixa a '
              'informação disponível na outra. Aqui, cada uma sozinha derruba a acurácia em cerca de 0,23, e as '
              'duas juntas, em 0,49, o que leva o modelo ao nível do acaso:</p>'
              + py('import numpy as np\nr = np.random.default_rng(0)\na = r.normal(size=2000)\nb = a + r.normal(scale=0.05, size=2000)  # quase uma cópia de a\ny = a > 0\nacuracia = lambda a, b: ((a + b > 0) == y).mean()\ni = r.permutation(2000)\nprint(acuracia(a, b) - acuracia(a[i], b))     # só a: cerca de 0.23\nprint(acuracia(a, b) - acuracia(a[i], b[i]))  # as duas: cerca de 0.49')
              + '<p>A saída sugerida pelo manual é agrupar as colunas correlacionadas e manter uma de cada grupo.</p>'
              + '<p><b>E a importância que vem com as árvores?</b> Ela é calculada no treino, então pode valorizar '
              'colunas que não ajudam com dados novos. Também favorece colunas com muitos valores distintos. A '
              'permutação na validação evita os dois problemas.</p>'
              + '<p><i>Fonte: <a href="https://scikit-learn.org/stable/modules/permutation_importance.html" '
              'target="_blank" rel="noopener">scikit-learn, “Permutation feature importance” (introdução e seções '
              '5.2.1 a 5.2.3)</a>.</i></p>',
              rot='Teoria · documentação do scikit-learn'),
        nota("Formas de medir", [
            ("Por permutação", "embaralhar e medir a queda", "Funciona com qualquer modelo; use dados de validação."),
            ("Impureza das árvores", "<code>feature_importances_</code>", "Rápida, mas favorece colunas com muitos valores distintos."),
            ("Coeficientes", "modelos lineares", "Só comparáveis com atributos padronizados."),
        ]),
        cod("Permutação do zero", "Implemente a importância por permutação: para cada coluna, embaralhe-a e meça a queda de acurácia do modelo <code>prever</code>.",
            '''
import numpy as np

rng = np.random.default_rng(0)
X = rng.normal(size=(500, 3))
y = (X[:, 0] + 0.3 * X[:, 1] > 0).astype(int)

def prever(X):
    return (X[:, 0] + 0.3 * X[:, 1] > 0).astype(int)

def importancias(X, y):
    base = (prever(X) == y).mean()
    return [0.0] * X.shape[1]

print(np.round(importancias(X, y), 3))
''',
            [("Coluna 0 é a mais importante", "imp = importancias(X, y)\nassert imp[0] > imp[1] > imp[2], f'imp = {imp}'"), ("Coluna 2 não importa", "assert abs(importancias(X, y)[2]) < 1e-9")],
            '''
import numpy as np

rng = np.random.default_rng(0)
X = rng.normal(size=(500, 3))
y = (X[:, 0] + 0.3 * X[:, 1] > 0).astype(int)

def prever(X):
    return (X[:, 0] + 0.3 * X[:, 1] > 0).astype(int)

def importancias(X, y):
    base = (prever(X) == y).mean()
    r = np.random.default_rng(1)
    imp = []
    for j in range(X.shape[1]):
        Xp = X.copy()
        Xp[:, j] = r.permutation(Xp[:, j])
        imp.append(base - (prever(Xp) == y).mean())
    return imp

print(np.round(importancias(X, y), 3))
''', ["Copie X, embaralhe a coluna j com <code>permutation</code> e meça a acurácia.", "Importância = base − nova acurácia."]),
        erros([("Ler importância como causa.", "Mostra de que o modelo depende, não o que causa o resultado."), ("Colunas correlacionadas.", "Embaralhar uma não derruba o modelo porque a gêmea compensa: as duas parecem pouco importantes."), ("Medir no treino.", "Use a validação para ver o que generaliza.")]),
        ponte("Explicar modelos", "<p>Importância global diz o que pesa em média. Para explicar <b>uma</b> previsão (por que este cliente foi recusado?), vem a próxima aula: SHAP. Para LLMs, a pergunta “por que respondeu isso?” é ainda mais difícil, e é um campo de pesquisa inteiro (interpretabilidade).</p>"),
        quiz([
            ("Como funciona a importância por permutação?", ["Remove linhas.", "Embaralha uma coluna e mede a piora do modelo.", "Conta valores únicos."], 1, "Desliga a informação."),
            ("Por que cuidado com a importância das árvores?", ["É sempre zero.", "Favorece colunas com muitos valores distintos.", "Só funciona com texto."], 1, "Viés conhecido."),
            ("Alta importância significa:", ["Que a coluna causa o alvo.", "Que o modelo depende dela.", "Que ela deve ser removida."], 1, "Dependência, não causa."),
        ]),
    ],
    ["Importância por permutação funciona com qualquer modelo.", "Meça na validação.", "Dependência não é causalidade; cuidado com colunas correlacionadas."],
    "SHAP e LIME: explicar cada previsão.",
    livro=("ISLP", "Capítulo 8, seção 8.2, parte sobre importância de variáveis", "Como o livro mede a importância em bagging?"))

AULAS["SHAP e LIME"] = aula(
    30,
    "“Seu crédito foi negado.” Por quê? Leis de proteção de dados dão às pessoas o direito de entender decisões automatizadas. SHAP e LIME explicam uma previsão específica, mostrando quanto cada atributo empurrou o resultado para cima ou para baixo.",
    ["entender explicações locais;", "ler valores SHAP como contribuições que somam a previsão;", "saber as diferenças entre SHAP e LIME."],
    ["Importância de atributos."],
    [
        chute("Os valores SHAP de uma previsão são: base 0,30; renda +0,25; dívidas −0,10; idade +0,05. Qual a previsão final?", ["0,30", "0,50", "0,70"], 1,
              ["A base é só o ponto de partida.", "Isso! SHAP é aditivo: 0,30 + 0,25 − 0,10 + 0,05 = 0,50.", "Some os sinais com cuidado."],
              "Previsão = valor médio + soma das contribuições."),
        texto('Do jogo cooperativo à explicação',
              '<p>Os valores de Shapley vêm da teoria dos jogos: como dividir o ganho de uma equipe de acordo com a '
              'contribuição de cada jogador? Molnar traduz assim: o <b>jogo</b> é prever um exemplo, os '
              '<b>jogadores</b> são os valores dos atributos, e o <b>ganho</b> é a previsão menos a média das '
              'previsões.</p>'
              + '<p><b>O exemplo do livro.</b> Um modelo avalia um apartamento em 300 mil euros, e a média é 310 mil. '
              'O que explica os −10 mil? Uma resposta possível: parque próximo +30 mil, 50 m² +10 mil, segundo '
              'andar 0 e proibição de gatos −50 mil. A soma dá exatamente −10 mil. Essa propriedade se chama '
              '<b>eficiência</b>.</p>'
              + '<p><b>Por que tirar a média das ordens.</b> A contribuição de um atributo depende de quem já entrou. '
              'Suponha uma previsão de 200 sem nenhum atributo, 260 só com a metragem, 230 só com o bairro e 320 '
              'com os dois:</p><ul><li><b>metragem:</b> soma 60 se entra primeiro (260 − 200) e 90 se entra depois '
              'do bairro (320 − 230). Média: 75;</li><li><b>bairro:</b> soma 30 se entra primeiro e 60 se entra '
              'depois. Média: 45.</li></ul><p>E 75 + 45 = 120, que é 320 − 200. O exercício pede essa mesma conta '
              'com outros números.</p>'
              + '<p><b>O custo.</b> Com p atributos há 2 elevado a p combinações: 20 atributos já passam de um '
              'milhão. Por isso, quase sempre se usa uma aproximação com combinações sorteadas. O <b>SHAP</b> é uma '
              'família de métodos que estima esses valores, e o TreeSHAP é a versão rápida para modelos de '
              'árvore.</p>'
              + '<p><b>O LIME segue outro caminho:</b></p><ol><li>escolha a previsão a explicar;</li><li>crie '
              'variações do exemplo e peça ao modelo a previsão de cada uma;</li><li>dê mais peso às variações mais '
              'próximas do original;</li><li>treine com elas um modelo simples, como uma regressão '
              'linear;</li><li>leia os pesos desse modelo simples.</li></ol><p>A explicação é curta e fácil de ler, '
              'mas depende do que se considera “próximo”. Molnar alerta que ela pode mudar ao repetir o sorteio e '
              'recomenda usar o LIME com muito cuidado.</p>'
              + '<p><b>O que um valor de Shapley não diz.</b> Ele não é a perda que ocorreria ao treinar sem aquele '
              'atributo. E um valor positivo não garante que aumentar o atributo aumente a previsão. Ele responde '
              'só a isto: quanto este valor contribuiu para a diferença entre a previsão e a média?</p>'
              + '<p><i>Fontes: <a href="https://christophm.github.io/interpretable-ml-book/shapley.html" '
              'target="_blank" rel="noopener">Christoph Molnar, <i>Interpretable Machine Learning</i>, “Shapley '
              'Values”</a>, <a href="https://christophm.github.io/interpretable-ml-book/shap.html" target="_blank" '
              'rel="noopener">“SHAP”</a> e <a href="https://christophm.github.io/interpretable-ml-book/lime.html" '
              'target="_blank" rel="noopener">“LIME”</a>.</i></p>',
              rot='Teoria · Interpretable Machine Learning, de Christoph Molnar'),
        nota("As duas ferramentas", [
            ("SHAP", "valores de Shapley", "Contribuições que somam exatamente a previsão menos a média. Consistente; rápido para árvores (TreeSHAP)."),
            ("LIME", "modelo local", "Ajusta um modelo simples perto do exemplo, perturbando os dados. Flexível, menos estável."),
            ("Gráfico waterfall", "uma previsão", "Do valor base até a previsão, atributo por atributo."),
            ("Gráfico beeswarm", "visão geral", "As contribuições de todos os exemplos."),
        ]),
        cod("Shapley exato para 2 atributos", "Para um modelo com 2 atributos, o valor de Shapley de A é a média da sua contribuição marginal nas duas ordens possíveis. Complete e confira que as contribuições somam f(A,B) − f(nada).",
            '''
# f(conjunto de atributos presentes) -> previsão
f = {(): 0.30, ("A",): 0.60, ("B",): 0.25, ("A", "B"): 0.50}

shap_A = None
shap_B = None
print(shap_A, shap_B)
''',
            [("shap_A", "assert abs(shap_A - 0.275) < 1e-9, f'shap_A = {shap_A}'"), ("shap_B", "assert abs(shap_B - (-0.075)) < 1e-9, f'shap_B = {shap_B}'"), ("Somam o total", "assert abs(shap_A + shap_B - (f[('A', 'B')] - f[()])) < 1e-9")],
            '''
f = {(): 0.30, ("A",): 0.60, ("B",): 0.25, ("A", "B"): 0.50}

# ordem A depois B e ordem B depois A
shap_A = ((f[("A",)] - f[()]) + (f[("A", "B")] - f[("B",)])) / 2
shap_B = ((f[("B",)] - f[()]) + (f[("A", "B")] - f[("A",)])) / 2
print(shap_A, shap_B)
''', ["Contribuição de A entrando primeiro: f(A) − f(). Entrando depois de B: f(A,B) − f(B).", "Média das duas."]),
        lab("SHAP de verdade", '''
import shap, xgboost
from sklearn.datasets import fetch_california_housing

X, y = fetch_california_housing(return_X_y=True, as_frame=True)
modelo = xgboost.XGBRegressor(n_estimators=200).fit(X, y)
exp = shap.TreeExplainer(modelo)(X.iloc[:500])
shap.plots.waterfall(exp[0])
shap.plots.beeswarm(exp)
''', corpo="<p>Rode no Colab (<code>pip install shap</code>):</p>", exps=["No waterfall, qual atributo mais aumentou o preço da primeira casa?"]),
        erros([("Explicação como causa.", "SHAP explica o modelo, não o mundo."), ("Atributos correlacionados.", "O crédito se divide entre eles de forma às vezes estranha."), ("Mostrar SHAP bruto a quem não é técnico.", "Traduza: “a renda aumentou sua chance em 25 pontos”.")]),
        ponte("Explicar LLMs", "<p>Para LLMs, técnicas parecidas mostram quais palavras do prompt mais influenciaram a resposta. Em sistemas com RAG, a explicação mais útil costuma ser mais simples: mostrar a fonte de onde a resposta veio.</p>"),
        quiz([
            ("SHAP é aditivo. Isso significa:", ["As contribuições somam a previsão menos a média.", "Só funciona com soma.", "É sempre positivo."], 0, "Explicação exata."),
            ("Qual a diferença entre explicação global e local?", ["Nenhuma.", "Global vale para o modelo todo; local, para uma previsão.", "Local é mais rápida."], 1, "SHAP faz as duas."),
            ("De onde vêm os valores de Shapley?", ["Da estatística bayesiana.", "Da teoria dos jogos.", "Das redes neurais."], 1, "Divisão justa de um ganho."),
        ]),
    ],
    ["Explicações locais dizem quanto cada atributo pesou numa previsão.", "SHAP é aditivo e baseado em teoria dos jogos.", "Explicação do modelo não é causalidade."],
    "Viés e ética em ML.",
    livro=("ISLP", "Capítulo 1, introdução e motivação", "Que exemplos o livro dá de uso de modelos para decisões?"))

AULAS["Viés e ética em ML"] = aula(
    30,
    "Um modelo de crédito treinado com decisões do passado aprende os preconceitos do passado. Um reconhecedor facial que viu poucos rostos negros erra mais com eles. Modelos não são neutros: refletem os dados e as escolhas de quem os constrói.",
    ["identificar fontes de viés nos dados e no processo;", "medir diferenças de desempenho entre grupos;", "conhecer práticas de mitigação e de transparência."],
    ["Métricas e importância de atributos."],
    [
        chute("Você removeu as colunas “raça” e “gênero” do modelo de crédito. O viés acabou?", ["Sim.", "Não necessariamente: outras colunas (CEP, nome, escola) podem carregar a mesma informação.", "Sim, se a acurácia for alta."], 1,
              ["Remover a coluna não remove a correlação.", "Isso! São as variáveis “procuradoras” (proxies). É preciso medir os resultados por grupo.", "Acurácia alta pode esconder erros concentrados em um grupo."],
              "Medir é obrigatório: compare métricas entre grupos."),
        texto('Como medir se um modelo é justo',
              '<p><b>Um caso real.</b> Em 2018, Joy Buolamwini e Timnit Gebru avaliaram três sistemas comerciais '
              'que classificavam gênero a partir do rosto. O erro máximo foi de 0,8% para homens de pele clara e '
              'chegou a 34,7% para mulheres de pele escura. As autoras também viram que dois conjuntos de imagens '
              'muito usados tinham cerca de 80% e 86% de pessoas de pele clara. Uma média geral esconderia essa '
              'diferença.</p>'
              + '<p><b>De onde o viés vem.</b> O curso do Google lista vários tipos. Três aparecem '
              'muito:</p><ul><li><b>histórico:</b> os dados refletem desigualdades da época em que foram '
              'criados;</li><li><b>de seleção:</b> os exemplos não representam a realidade, como uma pesquisa só '
              'com quem já é cliente;</li><li><b>de automação:</b> as pessoas confiam no sistema automático mesmo '
              'quando ele erra mais que elas.</li></ul>'
              + '<p><b>Por que apagar a coluna não resolve.</b> O livro de Barocas, Hardt e Narayanan explica que '
              'muitos atributos têm uma ligação fraca com o grupo da pessoa. Cada um revela pouco, mas juntos '
              'permitem deduzi-lo, e o modelo pode fazer isso sozinho se melhorar a previsão. Além disso, sem saber '
              'o grupo de cada pessoa, você não consegue fazer a auditoria.</p>'
              + '<p><b>Duas medidas, duas respostas.</b> O Google usa a admissão numa universidade, com 80 candidatos '
              'do grupo majoritário (35 qualificados) e 20 do minoritário (15 qualificados):</p><ul><li><b>paridade '
              'demográfica:</b> a mesma taxa de aprovação nos dois grupos. Aprovando 16 e 4, ambos ficam com 20%. '
              'Mas, se todos os aprovados são qualificados, passam 16 de 35 qualificados do primeiro grupo (46%) e '
              'só 4 de 15 do segundo (27%);</li><li><b>igualdade de oportunidade:</b> a mesma taxa de aprovação '
              '<i>entre os qualificados</i>. Aprovando 14 e 6, ambos ficam com 40%. Só que as taxas gerais passam a '
              'ser 17,5% e 30%.</li></ul><p>A segunda medida é o <b>recall por grupo</b>, o cálculo do exercício: '
              'olhe só para os positivos reais e veja que parte o modelo acertou em cada grupo.</p>'
              + py('qualificados = {"majoritário": 35, "minoritário": 15}\naprovados = {"majoritário": 16, "minoritário": 4}  # todos qualificados\nfor g in qualificados:\n    print(g, round(aprovados[g] / qualificados[g], 2))  # 0.46 e 0.27')
              + '<p><b>Não há uma medida certa para tudo.</b> Quando a proporção de positivos difere entre os grupos, '
              'alguns critérios de justiça não podem ser atendidos ao mesmo tempo, exceto em casos especiais. '
              'Escolher um é uma decisão sobre o problema e sobre quem é afetado, não só um cálculo.</p>'
              + '<p><b>O que fazer ao achar um problema.</b> O Google aponta dois caminhos: coletar mais dados dos '
              'grupos mal representados ou mudar a função de perda, para penalizar diferenças entre eles. Depois, '
              'meça de novo por grupo.</p>'
              + '<p><i>Fontes: <a href="https://proceedings.mlr.press/v81/buolamwini18a.html" target="_blank" '
              'rel="noopener">Buolamwini e Gebru (2018), <i>Gender Shades</i> (resumo)</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/fairness/types-of-bias?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Machine Learning Crash Course, “Imparcialidade: tipos de '
              'viés”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/fairness/demographic-parity?hl=pt-br" '
              'target="_blank" rel="noopener">“Paridade demográfica”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/fairness/equality-of-opportunity?hl=pt-br" '
              'target="_blank" rel="noopener">“Igualdade de oportunidade”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/fairness/mitigating-bias?hl=pt-br" '
              'target="_blank" rel="noopener">“Como mitigar o viés”</a> e <a '
              'href="https://fairmlbook.org/classification.html" target="_blank" rel="noopener">Barocas, Hardt e '
              'Narayanan, <i>Fairness and Machine Learning</i>, capítulo “Classification”</a>.</i></p>',
              rot='Teoria · Google e Fairness and Machine Learning'),
        nota("Fontes de viés", [
            ("Amostragem", "quem está nos dados", "Grupos sub-representados recebem previsões piores."),
            ("Rótulos históricos", "decisões do passado", "O modelo copia decisões humanas enviesadas."),
            ("Proxies", "variáveis substitutas", "CEP pode codificar raça e renda."),
            ("Métrica agregada", "a média esconde", "90% de acerto geral, 70% num grupo."),
            ("Paridade de oportunidades", "uma métrica de justiça", "Recall igual entre grupos."),
        ]),
        cod("Auditoria por grupo", "Calcule o <b>recall</b> do modelo separadamente para cada grupo e a diferença entre o maior e o menor.",
            '''
import pandas as pd

df = pd.DataFrame({
    "grupo":    ["A", "A", "A", "A", "B", "B", "B", "B"],
    "real":     [1, 1, 1, 0, 1, 1, 1, 0],
    "previsto": [1, 1, 1, 0, 1, 0, 0, 0],
})

recall_por_grupo = None
diferenca = None
print(recall_por_grupo, diferenca)
''',
            [("Recall por grupo", "assert {k: round(v, 3) for k, v in dict(recall_por_grupo).items()} == {'A': 1.0, 'B': 0.333}, f'{dict(recall_por_grupo)}'"), ("Diferença", "assert abs(diferenca - 2 / 3) < 1e-9")],
            '''
import pandas as pd

df = pd.DataFrame({
    "grupo":    ["A", "A", "A", "A", "B", "B", "B", "B"],
    "real":     [1, 1, 1, 0, 1, 1, 1, 0],
    "previsto": [1, 1, 1, 0, 1, 0, 0, 0],
})

positivos = df[df["real"] == 1]
recall_por_grupo = positivos.groupby("grupo")["previsto"].mean()
diferenca = recall_por_grupo.max() - recall_por_grupo.min()
print(recall_por_grupo, diferenca)
''', ["Recall = fração de positivos reais que foram previstos como positivos.", "Filtre os positivos e faça <code>groupby(\"grupo\")[\"previsto\"].mean()</code>."]),
        erros([("“O algoritmo é matemático, então é neutro.”", "A matemática é neutra; os dados e as escolhas, não."), ("Medir só o desempenho geral.", "Sempre separe por grupos relevantes."), ("Tratar ética como etapa final.", "Começa na escolha do problema e dos dados.")]),
        ponte("Viés em LLMs", "<p>LLMs aprendem estereótipos presentes na internet: associar profissões a gêneros, por exemplo. Avaliações de viés, filtros de dados e ajustes com feedback humano tentam reduzir isso, e regulações como o AI Act europeu já exigem documentação e testes para sistemas de alto risco.</p>"),
        quiz([
            ("Remover a coluna sensível elimina o viés?", ["Sim.", "Não necessariamente, por causa de proxies.", "Só em árvores."], 1, "Outras colunas carregam a informação."),
            ("Como detectar viés num modelo?", ["Olhando só a acurácia geral.", "Comparando métricas entre grupos.", "Aumentando os dados."], 1, "Auditoria por grupo."),
            ("Rótulos históricos podem trazer viés porque:", ["São antigos.", "Refletem decisões humanas do passado, que podem ser injustas.", "Têm erros de digitação."], 1, "O modelo copia o passado."),
        ]),
    ],
    ["Viés vem dos dados, dos rótulos, das proxies e das métricas.", "Audite métricas por grupo.", "Ética começa na escolha do problema."],
    "Sistemas de recomendação.",
    livro=("MLCC:", "Google ML Crash Course, “Fairness”", "Que tipos de viés o curso descreve?"))

AULAS["Sistemas de recomendação"] = aula(
    35,
    "“Quem comprou isto também comprou...”, a próxima série, a próxima música. Sistemas de recomendação estão por trás de boa parte do que você consome na internet. A ideia central é simples: usuários parecidos gostam de coisas parecidas.",
    ["entender filtragem colaborativa e baseada em conteúdo;", "calcular similaridade de cosseno;", "conhecer a ideia de fatoração de matrizes."],
    ["Produto escalar (Matemática), NumPy e KNN."],
    [
        chute("Um usuário novo entra no serviço sem nenhum histórico. Como recomendar?", ["Filtragem colaborativa pura.", "Itens populares ou perguntas iniciais de preferência.", "Não dá."], 1,
              ["Sem histórico, não há vizinhos.", "Isso! É o problema do “início frio”: comece pelo popular ou pergunte gostos.", "Dá, com estratégias simples."],
              "Início frio é o calcanhar de Aquiles da filtragem colaborativa."),
        texto('Da tabela de notas aos embeddings',
              '<p><b>O ponto de partida é uma tabela:</b> cada linha é um usuário, cada coluna é um item, e cada '
              'célula é uma reação. O retorno <b>explícito</b> é uma nota que a pessoa deu. O <b>implícito</b> é '
              'deduzido do comportamento: se ela assistiu, provavelmente tinha interesse. Quase todas as células '
              'ficam vazias, e recomendar é estimar quais delas teriam um valor alto.</p>'
              + '<p><b>Duas fontes de informação.</b> A filtragem <b>por conteúdo</b> descreve os itens e o usuário '
              'com os mesmos atributos e recomenda o que combina com o que ele já gostou. Não precisa de dados de '
              'outras pessoas. A <b>colaborativa</b> usa as reações de todos. Por isso pode sugerir algo diferente '
              'do histórico da pessoa, só porque alguém parecido gostou.</p>'
              + '<p><b>Cosseno ou produto escalar?</b> O cosseno olha só a <b>direção</b> dos vetores; o produto '
              'escalar também considera o <b>tamanho</b>. Os dois podem discordar:</p>'
              + py('import numpy as np\nusuario = np.array([1, 2])\nA = np.array([3, 3])  # vetor maior\nB = np.array([1, 2])  # mesma direção do usuário\ncos = lambda u, v: u @ v / (np.linalg.norm(u) * np.linalg.norm(v))\nprint(usuario @ A, usuario @ B)            # 9 e 5: vence A\nprint(cos(usuario, A), cos(usuario, B))    # 0.95 e 1.0: vence B')
              + '<p>Segundo o Google, itens muito populares tendem a ganhar vetores grandes. O produto escalar capta '
              'essa popularidade, mas pode deixá-los dominar as recomendações. No exercício, você usa o cosseno '
              'para achar o usuário mais parecido.</p>'
              + '<p><b>O significado do zero.</b> Na tabela do exercício, 0 quer dizer “não viu”, e não “detestou”. O '
              'cosseno não sabe disso e trata o 0 como uma nota baixíssima. Num exemplo pequeno, funciona. Em dados '
              'reais, é comum calcular só com os itens que os dois avaliaram ou descontar a média de cada '
              'usuário.</p>'
              + '<p><b>Fatoração de matrizes.</b> Em vez de comparar linhas inteiras, o modelo aprende um vetor curto '
              'para cada usuário e outro para cada item, de modo que o produto escalar dos dois se aproxime da '
              'reação. Os números do vetor funcionam como gostos descobertos nos dados, por exemplo “infantil ou '
              'adulto”. Também economiza muito: 1 milhão de usuários e 10 mil itens formam 10 bilhões de células, '
              'mas com vetores de 50 números bastam cerca de 50 milhões de valores.</p>'
              + '<p><b>O que fazer com as células vazias.</b> Treinar só com as preenchidas pode levar o modelo a '
              'prever que todos gostam de tudo. Tratar todas como zero faz o contrário: ele prevê quase nada. A '
              'saída do curso é usar as duas partes, com um peso ajustável para as vazias, escolhido por '
              'testes.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/recommendation/overview/candidate-generation?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Recommendation Systems, “Visão geral da geração de '
              'candidatos”</a>, <a '
              'href="https://developers.google.com/machine-learning/recommendation/content-based/basics?hl=pt-br" '
              'target="_blank" rel="noopener">“Filtro com base no conteúdo”</a>, <a '
              'href="https://developers.google.com/machine-learning/recommendation/collaborative/basics?hl=pt-br" '
              'target="_blank" rel="noopener">“Filtragem colaborativa”</a> e <a '
              'href="https://developers.google.com/machine-learning/recommendation/collaborative/matrix?hl=pt-br" '
              'target="_blank" rel="noopener">“Fatoração de matrizes”</a>.</i></p>',
              rot='Teoria · curso de recomendação do Google'),
        nota("As abordagens", [
            ("Baseada em conteúdo", "itens parecidos", "Recomenda pelo que o item é: gênero, autor, descrição."),
            ("Colaborativa", "usuários parecidos", "Usa só as avaliações. Descobre afinidades inesperadas."),
            (r"$\cos(u, v) = \frac{u \cdot v}{\|u\| \|v\|}$", "similaridade de cosseno", "1 = mesma direção de gosto; 0 = nada em comum."),
            ("Fatoração de matrizes", "embeddings de usuários e itens", "Avaliação ≈ produto escalar do vetor do usuário com o do item."),
        ], rot="Agora sim, as ideias"),
        cod("Recomendação por vizinhos", "Ache o usuário mais parecido com <code>alvo</code> pela similaridade de cosseno e recomende o item que ele avaliou bem (nota ≥ 4) e o alvo ainda não viu (nota 0).",
            '''
import numpy as np

# linhas = usuários, colunas = filmes; 0 = não viu
notas = np.array([
    [5, 4, 0, 1, 0],   # alvo
    [5, 5, 4, 1, 1],
    [1, 0, 5, 5, 4],
    [4, 5, 5, 2, 0],
], dtype=float)
alvo = 0

def cosseno(a, b):
    return 0.0

vizinho = None
recomendacao = None
print(vizinho, recomendacao)
''',
            [("Cosseno correto", "import numpy as np\nassert abs(cosseno(np.array([1.0, 0]), np.array([1.0, 1])) - 0.7071) < 1e-3"),
             ("Vizinho mais parecido", "assert vizinho in (1, 3), f'vizinho = {vizinho}'"), ("Recomenda o filme 2", "assert recomendacao == 2, f'recomendacao = {recomendacao}'")],
            '''
import numpy as np

notas = np.array([
    [5, 4, 0, 1, 0],
    [5, 5, 4, 1, 1],
    [1, 0, 5, 5, 4],
    [4, 5, 5, 2, 0],
], dtype=float)
alvo = 0

def cosseno(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

sims = [cosseno(notas[alvo], notas[u]) if u != alvo else -1 for u in range(len(notas))]
vizinho = int(np.argmax(sims))
candidatos = [i for i in range(notas.shape[1]) if notas[alvo, i] == 0 and notas[vizinho, i] >= 4]
recomendacao = candidatos[0] if candidatos else None
print(vizinho, recomendacao)
''', ["Cosseno: <code>a @ b / (norm(a) * norm(b))</code>.", "Ignore o próprio alvo; depois procure itens com 0 no alvo e ≥ 4 no vizinho."]),
        erros([("Recomendar só o que já é popular.", "O sistema vira um eco: os mesmos itens para todos. Misture diversidade."), ("Avaliar só com acurácia de nota.", "O que importa é se a pessoa clicou, assistiu, comprou: métricas de ranking."), ("Ignorar o início frio.", "Tenha um plano para usuários e itens novos.")]),
        ponte("Recomendação e embeddings", "<p>A fatoração de matrizes representa usuários e itens como vetores: é a ideia de embeddings, anos antes dos LLMs. Hoje, sistemas modernos combinam embeddings de texto e imagem dos itens com o histórico, e LLMs começam a conversar com o usuário para entender o que ele quer.</p>"),
        quiz([
            ("Filtragem colaborativa usa principalmente:", ["A descrição dos itens.", "As avaliações de usuários parecidos.", "O preço."], 1, "Gostos em comum."),
            ("O que é o problema do início frio?", ["Servidores lentos.", "Falta de histórico de usuários ou itens novos.", "Dados duplicados."], 1, "Sem vizinhos."),
            ("Similaridade de cosseno 1 significa:", ["Gostos opostos.", "Mesma direção de preferência.", "Nenhuma relação."], 1, "Vetores alinhados."),
        ]),
    ],
    ["Conteúdo recomenda itens parecidos; colaborativa, o que usuários parecidos gostam.", "Similaridade de cosseno compara vetores de gosto.", "Fatoração de matrizes cria embeddings de usuários e itens."],
    "Fase 4: Deep Learning, começando pelo neurônio.",
    livro=("MLCC:", "Google ML Crash Course, introdução aos embeddings", "Como o curso relaciona embeddings e recomendações?"))
