# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 3 (parte A): conceitos e algoritmos centrais de ML clássico."""
from lesson_factory import *

AULAS = {}

AULAS["Aprendizado supervisionado vs. não supervisionado"] = aula(
    30,
    "Na programação tradicional, você escreve as regras. Em machine learning, você mostra <b>exemplos</b> e o computador descobre as regras sozinho. A primeira pergunta de qualquer projeto é: os exemplos vêm com a resposta certa ou não?",
    ["diferenciar aprendizado supervisionado e não supervisionado;", "separar classificação de regressão;", "reconhecer o tipo de problema a partir da pergunta de negócio."],
    ["Fase 2 (Python para dados)."],
    [
        chute("Um banco tem milhares de transações marcadas como “fraude” ou “legítima” e quer marcar as novas automaticamente. Que tipo de problema é?", ["Não supervisionado (agrupamento).", "Supervisionado (classificação).", "Supervisionado (regressão)."], 1,
              ["Agrupamento é quando não há rótulo nenhum.", "Isso! Há exemplos com a resposta (o rótulo) e a resposta é uma categoria: classificação.", "Regressão prevê um número contínuo, como um valor em reais."],
              "Tem rótulo? Supervisionado. O rótulo é categoria? Classificação. É número? Regressão."),
        texto('Exemplos, atributos, rótulos e perda',
              '<p>O curso do Google define machine learning como o processo de treinar um software, chamado de '
              '<b>modelo</b>, para fazer previsões úteis ou gerar conteúdo a partir de dados. Para prever chuva, a '
              'abordagem tradicional calcularia equações da física da atmosfera; a de ML mostra ao modelo uma '
              'enorme quantidade de dados meteorológicos até ele aprender a relação entre os padrões do clima e a '
              'quantidade de chuva.</p>'
              + '<p><b>O vocabulário dos dados.</b> Um conjunto de dados é formado por <b>exemplos</b>, e cada '
              'exemplo equivale a uma linha de planilha. Os <b>atributos</b> (<i>features</i>) são os valores '
              'usados para prever: temperatura, umidade, pressão. O <b>rótulo</b> (<i>label</i>) é a resposta que '
              'se quer prever: a quantidade de chuva. Um exemplo rotulado traz os dois; um não rotulado traz só os '
              'atributos.</p>'
              + '<p><b>Como o modelo supervisionado aprende.</b> Ele recebe um exemplo rotulado, faz uma previsão, '
              'compara com o valor real e ajusta a solução. A diferença entre o previsto e o real é a <b>perda</b> '
              '(<i>loss</i>). O processo se repete para cada exemplo, às vezes várias vezes, até chegar à solução '
              'que, em média, faz as melhores previsões. Chama-se “supervisionado” porque um humano fornece os '
              'resultados corretos.</p>'
              + '<p><b>Tamanho e diversidade.</b> Um bom conjunto de dados é grande <i>e</i> diverso, e uma coisa não '
              'garante a outra. Cem anos de dados só do mês de julho são muitos dados, mas preveem mal a chuva de '
              'janeiro. Mais atributos também não garantem um modelo melhor, porque alguns podem não ter relação '
              'com o rótulo.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/intro-to-ml/what-is-ml?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Introdução ao Machine Learning, “O que é Machine '
              'Learning?”</a> e <a '
              'href="https://developers.google.com/machine-learning/intro-to-ml/supervised?hl=pt-br" '
              'target="_blank" rel="noopener">“Aprendizado supervisionado”</a>.</i></p>',
              rot='Teoria · Google Machine Learning'),
        texto('O mapa dos tipos de problema',
              '<p>VanderPlas propõe pensar em ML como <b>construir modelos matemáticos que ajudam a entender os '
              'dados</b>. O “aprendizado” entra quando esses modelos têm parâmetros ajustáveis, que se adaptam ao '
              'que foi observado. Numa classificação feita com uma reta, por exemplo, o modelo é a afirmação “uma '
              'reta separa as classes”, e os parâmetros são os números que dizem onde a reta fica e como se '
              'inclina. Treinar é encontrar esses números.</p>'
              + '<p><b>Supervisionado</b> modela a relação entre atributos e '
              'rótulos:</p><ul><li><b>Classificação:</b> o rótulo é uma categoria. É <i>binária</i> com duas opções '
              '(chove ou não chove) e <i>multiclasse</i> com mais de duas (chuva, granizo, '
              'neve).</li><li><b>Regressão:</b> o rótulo é uma quantidade contínua, como preço ou tempo de '
              'viagem.</li></ul>'
              + '<p><b>Não supervisionado</b> modela os atributos sem consultar rótulo '
              'nenhum:</p><ul><li><b>Agrupamento</b> (<i>clustering</i>): identifica grupos distintos nos '
              'dados.</li><li><b>Redução de dimensionalidade:</b> procura uma representação mais compacta dos '
              'mesmos dados.</li></ul><p>O agrupamento difere da classificação porque as categorias não foram '
              'definidas por você. O modelo pode separar os dados do clima em grupos por temperatura, mas não sabe '
              'o que cada grupo significa. Quem percebe que eles correspondem às estações do ano, e lhes dá nome, é '
              'a pessoa.</p>'
              + '<p><b>Fora dessa divisão</b> há ainda o aprendizado <i>semissupervisionado</i>, útil quando só parte '
              'dos dados tem rótulo, e o aprendizado <i>por reforço</i>, em que o modelo recebe recompensas ou '
              'penalidades pelas ações que toma num ambiente.</p><p><b>Antes do exercício,</b> faça duas perguntas '
              'para cada problema: existe uma resposta certa nos dados? Se existe, ela é uma categoria ou um '
              'número?</p>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.01-what-is-machine-learning.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.1, '
              '“What Is Machine Learning?”</a> e <a '
              'href="https://developers.google.com/machine-learning/intro-to-ml/what-is-ml?hl=pt-br" '
              'target="_blank" rel="noopener">Google, “O que é Machine Learning?”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e Google'),
        ver("os exemplos de cada tipo de aprendizado que aparecem no vídeo"),
        tabela("Os tipos de problema", ["Tipo", "Tem rótulo?", "Saída", "Exemplo"], [
            ["Classificação", "sim", "uma categoria", "spam ou não; qual doença"],
            ["Regressão", "sim", "um número", "preço de um imóvel; demanda de amanhã"],
            ["Agrupamento (clustering)", "não", "grupos", "segmentos de clientes"],
            ["Redução de dimensão", "não", "menos colunas", "visualizar dados de 100 colunas em 2D"],
            ["Detecção de anomalias", "geralmente não", "o que destoa", "transações estranhas"],
        ]),
        nota("O vocabulário", [
            ("<code>X</code>", "atributos (features)", "As colunas que o modelo usa para decidir. Uma linha por exemplo."),
            ("<code>y</code>", "rótulo (target)", "A resposta certa, só no supervisionado."),
            ("<code>modelo.fit(X, y)</code>", "treinar", "O modelo ajusta seus parâmetros aos exemplos."),
            ("<code>modelo.predict(X_novo)</code>", "prever", "Aplica o que aprendeu a exemplos novos."),
        ], rot="Agora sim, o vocabulário"),
        cod("Classifique os problemas", "Complete o dicionário com <b>\"classificacao\"</b>, <b>\"regressao\"</b> ou <b>\"agrupamento\"</b> para cada problema.",
            '''
problemas = {
    "prever o preço de um carro usado": "",
    "dizer se um e-mail é spam": "",
    "dividir clientes em grupos parecidos, sem rótulo": "",
    "prever quantos minutos uma entrega vai levar": "",
    "identificar o dígito escrito numa imagem": "",
}
print(problemas)
''',
            [("Todas corretas", "certo = ['regressao', 'classificacao', 'agrupamento', 'regressao', 'classificacao']\nerrados = [k for k, c in zip(problemas, certo) if problemas[k] != c]\nassert not errados, f'reveja: {errados}'")],
            '''
problemas = {
    "prever o preço de um carro usado": "regressao",
    "dizer se um e-mail é spam": "classificacao",
    "dividir clientes em grupos parecidos, sem rótulo": "agrupamento",
    "prever quantos minutos uma entrega vai levar": "regressao",
    "identificar o dígito escrito numa imagem": "classificacao",
}
print(problemas)
''', ["Pergunte: a resposta é um número ou uma categoria? Há gabarito?"]),
        erros([
            ("“Prever 0 ou 1 é regressão porque são números.”", "São rótulos de categorias. É classificação."),
            ("Achar que não supervisionado é “mais avançado”.", "É outro tipo de pergunta. Na prática, a maior parte dos projetos é supervisionada."),
            ("Começar pelo algoritmo.", "Comece pela pergunta e pelos dados: eles definem o tipo de problema."),
        ]),
        ponte("Onde os LLMs se encaixam",
              "<p>Um LLM é pré-treinado de forma <b>auto-supervisionada</b>: o rótulo é a própria próxima palavra do texto, então não é preciso ninguém anotar. Depois, ajustes finos usam exemplos rotulados (supervisionado) e preferências humanas (RLHF). As categorias desta aula continuam valendo, só que em escala gigante.</p>"),
        quiz([
            ("Prever a nota (0 a 10) que um cliente dará é:", ["Classificação.", "Regressão.", "Agrupamento."], 1, "Saída numérica."),
            ("O que diferencia o supervisionado?", ["Usar GPU.", "Ter exemplos com a resposta certa (rótulo).", "Ter muitos dados."], 1, "O gabarito."),
            ("Agrupar notícias por assunto sem categorias prévias é:", ["Supervisionado.", "Não supervisionado.", "Regressão."], 1, "Não há rótulos."),
        ]),
    ],
    ["Supervisionado aprende com exemplos rotulados; não supervisionado acha estrutura sem rótulos.", "Classificação prevê categorias; regressão prevê números.", "<code>fit</code> treina; <code>predict</code> aplica."],
    "Treino, validação e teste: medir sem se enganar.",
    livro=("MLCC:", "Google Machine Learning Crash Course, “Introduction to Machine Learning”", "Que exemplos de problemas supervisionados o curso apresenta?"))

AULAS["Treino, validação e teste"] = aula(
    30,
    "Um aluno que decorou as respostas da lista de exercícios tira 10 na lista e 3 na prova. Modelos fazem a mesma coisa. Por isso, todo projeto de ML guarda dados que o modelo <b>nunca viu</b> para descobrir o quanto ele realmente aprendeu.",
    ["separar dados em treino, validação e teste;", "entender o papel de cada parte;", "evitar usar o teste para tomar decisões."],
    ["Aprendizado supervisionado."],
    [
        chute("Você testou 50 configurações e escolheu a melhor pelo resultado no conjunto de <b>teste</b>. O desempenho no teste é uma boa estimativa para o mundo real?", ["Sim, é para isso que serve o teste.", "Não: o teste virou parte da escolha e ficou otimista.", "Sim, se o teste for grande."], 1,
              ["O teste só vale se for usado <b>uma vez</b>, no fim.", "Isso! Ao escolher pelo teste, você ajustou o modelo a ele. Para escolher, use a validação.", "Tamanho não resolve o vício da escolha."],
              "Treino ensina; validação escolhe; teste avalia uma vez só."),
        texto('Por que três conjuntos, e não dois',
              '<p>A documentação do scikit-learn chama de <b>erro metodológico</b> aprender os parâmetros e testar '
              'nos mesmos dados: um modelo que só repetisse os rótulos já vistos teria nota perfeita e não '
              'acertaria nada de novo. O <i>Python Data Science Handbook</i> mostra isso na prática: um '
              'classificador de vizinho mais próximo, que apenas guarda os dados, acerta 100% no próprio treino e '
              'cerca de 90% em dados separados.</p>'
              + '<p><b>O problema de ter só treino e teste.</b> Imagine treinar, olhar a nota no teste, mudar uma '
              'configuração e repetir várias vezes. Aos poucos, o modelo se ajusta às peculiaridades do teste, como '
              'um professor que “ensina para a prova”. O scikit-learn descreve o mesmo efeito como um vazamento: o '
              'conhecimento sobre o teste entra no modelo pelas suas decisões, e a nota deixa de medir a '
              'generalização.</p>'
              + '<p><b>O papel de cada parte:</b></p><ul><li><b>Treino:</b> o modelo aprende os parâmetros '
              'aqui.</li><li><b>Validação:</b> você compara versões e escolhe configurações (os '
              '<b>hiperparâmetros</b>).</li><li><b>Teste:</b> confirma o resultado no fim, depois das '
              'escolhas.</li></ul><p>Mesmo assim, validação e teste se “desgastam” com o uso repetido: quanto mais '
              'decisões você toma com os mesmos dados, menor a confiança no resultado. A recomendação é renová-los '
              'com dados novos quando possível.</p>'
              + '<p><b>O que faz um bom conjunto de teste.</b> Ele precisa ser grande o bastante para dar um '
              'resultado estatisticamente significativo e representar os dados como um todo. E não pode ter '
              '<b>duplicatas</b> do treino. No exemplo do curso, um detector de spam chega a 99% no treino e também '
              'no teste. O motivo era que o mesmo e-mail aparecia nos dois conjuntos.</p>'
              + '<p><b>Embaralhar ou não?</b> Embaralhar antes de dividir ajuda as partes a ficarem parecidas entre '
              'si. A exceção são dados em que a ordem importa, como notícias ordenadas por data: embaralhar faria o '
              'modelo ser testado em exemplos quase iguais, próximos no tempo, aos do treino, e a nota sairia '
              'inflada.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Como dividir o conjunto '
              'de dados original”</a>, <a href="https://scikit-learn.org/stable/modules/cross_validation.html" '
              'target="_blank" rel="noopener">scikit-learn, “Cross-validation: evaluating estimator performance” '
              '(introdução e “A note on shuffling”)</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.03-hyperparameters-and-model-validation.html" '
              'target="_blank" rel="noopener"><i>Python Data Science Handbook</i>, seção 5.3</a>.</i></p>',
              rot='Teoria · Curso Intensivo do Google e scikit-learn'),
        nota("As três partes", [
            ("Treino (~70%)", "aprender", "O modelo ajusta os parâmetros aqui."),
            ("Validação (~15%)", "escolher", "Compara modelos e hiperparâmetros."),
            ("Teste (~15%)", "avaliar", "Usado uma vez, no fim, para a estimativa final."),
            ("<code>train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)</code>", "no scikit-learn", "<code>stratify</code> mantém a proporção das classes em cada parte."),
        ], rot="Os conceitos"),
        cod("Separando na mão", "Embaralhe os índices com a semente dada e separe 60% treino, 20% validação e 20% teste, <b>sem sobreposição</b>.",
            '''
import numpy as np

def separar(n, semente=42):
    rng = np.random.default_rng(semente)
    idx = np.arange(n)
    # embaralhe idx e fatie
    return idx, idx, idx

tr, va, te = separar(100)
print(len(tr), len(va), len(te))
''',
            [("Tamanhos 60/20/20", "tr, va, te = separar(100)\nassert (len(tr), len(va), len(te)) == (60, 20, 20), f'{len(tr)}, {len(va)}, {len(te)}'"),
             ("Sem sobreposição e cobrindo tudo", "tr, va, te = separar(100)\nassert len(set(tr) | set(va) | set(te)) == 100"),
             ("Embaralhado", "tr, va, te = separar(100)\nassert list(tr[:5]) != [0, 1, 2, 3, 4]"),
             ("Reproduzível", "assert list(separar(50)[0]) == list(separar(50)[0])")],
            '''
import numpy as np

def separar(n, semente=42):
    rng = np.random.default_rng(semente)
    idx = rng.permutation(n)
    a, b = int(n * 0.6), int(n * 0.8)
    return idx[:a], idx[a:b], idx[b:]

tr, va, te = separar(100)
print(len(tr), len(va), len(te))
''', ["<code>rng.permutation(n)</code> embaralha os índices.", "Fatie em 60% e 80% do tamanho."]),
        erros([
            ("Separar sem embaralhar dados ordenados.", "Se o arquivo está ordenado por data ou classe, o teste fica com um tipo só."),
            ("Embaralhar séries temporais.", "Aí o certo é o contrário: separe pelo tempo."),
            ("O mesmo cliente no treino e no teste.", "Separe por cliente (agrupado), senão o modelo reconhece a pessoa em vez de aprender o padrão."),
        ]),
        ponte("Avaliar LLMs também é assim",
              "<p>Benchmarks de LLMs sofrem do mesmo problema: se as questões vazaram para os dados de treino, o modelo “decorou a prova”. Por isso equipes sérias mantêm conjuntos de avaliação privados, que nunca foram publicados.</p>"),
        quiz([
            ("Para que serve o conjunto de validação?", ["Treinar o modelo.", "Escolher entre modelos e configurações.", "Dar a nota final."], 1, "O teste fica guardado."),
            ("Por que usar <code>stratify=y</code>?", ["Deixar mais rápido.", "Manter a proporção das classes em cada parte.", "Remover duplicados."], 1, "Importante com classes desbalanceadas."),
            ("Quantas vezes usar o conjunto de teste?", ["A cada experimento.", "Uma vez, no fim.", "Nunca."], 1, "Senão ele vira validação."),
        ]),
    ],
    ["Treino ensina, validação escolhe, teste avalia uma única vez.", "Embaralhe (exceto séries temporais) e estratifique.", "Separe por grupo quando houver registros da mesma entidade."],
    "Overfitting e underfitting: decorar ou não aprender.",
    livro=("MLCC:", "Google Machine Learning Crash Course, “Datasets, generalization, and overfitting”", "Como o curso define generalização?"))

AULAS["Overfitting e underfitting"] = aula(
    35,
    "Um modelo simples demais não aprende nem os exemplos de treino. Um complexo demais decora até o ruído e falha com dados novos. Todo o ofício do machine learning é achar o meio-termo, e saber diagnosticar de que lado você está.",
    ["reconhecer underfitting e overfitting pelas métricas;", "entender viés e variância;", "conhecer os remédios para cada caso."],
    ["Treino, validação e teste."],
    [
        chute("Acurácia no treino: 99%. Na validação: 71%. Qual o diagnóstico?", ["Underfitting.", "Overfitting.", "Modelo perfeito."], 1,
              ["Underfitting teria resultado ruim também no treino.", "Isso! A distância grande entre treino e validação mostra que o modelo decorou em vez de generalizar.", "71% na validação, longe do treino, não é perfeito."],
              "Treino ruim → underfitting. Treino ótimo e validação ruim → overfitting."),
        texto('O que é, como detectar e o que causa',
              '<p><b>Overfitting</b> é criar um modelo que se ajusta tanto ao treino, a ponto de memorizá-lo, que '
              'erra em dados novos. <b>Underfitting</b> é o oposto: o modelo não vai bem nem no treino. O curso '
              'compara o primeiro a um produto que funciona no laboratório e falha no mundo real; o segundo não '
              'funciona direito nem no laboratório. O objetivo é a <b>generalização</b>: boas previsões em dados '
              'novos.</p>'
              + '<p><b>Como detectar: a curva de generalização.</b> É um gráfico com duas curvas de perda, a do '
              'treino e a da validação, ao longo das iterações. No modelo bem ajustado, as duas têm formato '
              'parecido. No overfitting, elas começam juntas e depois divergem: a perda do treino cai ou '
              'estabiliza, enquanto a da validação <b>sobe</b>.</p>'
              + '<p><b>O que causa.</b> Em geral, um destes dois problemas, ou ambos: o treino não representa bem os '
              'dados reais, ou o modelo é complexo demais.</p><p>Para um modelo generalizar, o curso lista três '
              'condições: os exemplos são independentes entre si e vêm da mesma distribuição; essa distribuição não '
              'muda muito com o tempo; e treino, validação e teste são parecidos. Prever a popularidade de séries '
              'com dez anos de histórico esbarra na segunda, porque o gosto do público muda.</p>'
              + '<p><b>O que fazer contra o overfitting:</b></p><ul><li>simplificar o modelo, por exemplo reduzindo o '
              'número de atributos;</li><li>aumentar a <b>regularização</b>, que penaliza a complexidade: em vez de '
              'minimizar só a perda, o treino minimiza <i>perda + complexidade</i>;</li><li>conferir se treino e '
              'teste são estatisticamente equivalentes.</li></ul><p>As duas metas competem: quando a complexidade '
              'aumenta, a perda no treino tende a cair, e vice-versa. O trabalho é achar o meio-termo. Você verá as '
              'regularizações L1 e L2 na aula de Lasso e Ridge.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/overfitting?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Overfitting”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/model-complexity?hl=pt-br" '
              'target="_blank" rel="noopener">“Complexidade do modelo”</a> e <a '
              'href="https://developers.google.com/machine-learning/crash-course/overfitting/interpreting-loss-curves?hl=pt-br" '
              'target="_blank" rel="noopener">“Como interpretar curvas de perda”</a>.</i></p>',
              rot='Teoria · Curso Intensivo do Google'),
        texto('Viés, variância e a curva de validação',
              '<p>O erro de um modelo em dados novos pode ser decomposto em três partes, segundo o guia do '
              'scikit-learn:</p><ul><li><b>Viés:</b> o erro médio do modelo considerando diferentes conjuntos de '
              'treino. É alto quando o modelo é simples demais para o problema.</li><li><b>Variância:</b> o quanto '
              'o modelo muda quando o conjunto de treino muda. É alta quando ele acompanha até o '
              'ruído.</li><li><b>Ruído:</b> uma propriedade dos dados, que não depende do modelo.</li></ul>'
              + '<p><b>O exemplo dos polinômios.</b> O guia ajusta três polinômios a pontos com ruído tirados de uma '
              'curva de cosseno. O de grau 1 é uma reta e não consegue acompanhar a curva: viés alto. O de grau 4 '
              'se aproxima quase perfeitamente dela. O de grau 15 passa pelos pontos de treino, mas se afasta da '
              'curva verdadeira: variância alta. O segundo exercício desta aula repete essa experiência com outros '
              'graus e outra curva.</p>'
              + '<p><b>Como reconhecer pelas notas</b> (aqui, nota maior é melhor):</p><ul><li>treino baixo e '
              'validação baixa, próximos um do outro: viés alto, underfitting;</li><li>treino alto e validação bem '
              'pior: variância alta, overfitting.</li></ul><p>A <b>curva de validação</b> mostra as duas notas '
              'conforme a complexidade aumenta. A do treino costuma ficar acima e continuar subindo; a da validação '
              'sobe, atinge um máximo e cai. Esse máximo indica a complexidade adequada.</p>'
              + '<p><b>E mais dados, ajuda?</b> Mais dados de treino reduzem a <i>variância</i>. Se o problema é '
              'viés, a saída é um modelo mais flexível. VanderPlas chama a atenção para isso: a resposta para “meu '
              'modelo está ruim, e agora?” costuma ser contraintuitiva, porque um modelo mais complicado pode '
              'piorar o resultado, e juntar mais exemplos pode não melhorar nada.</p>'
              + '<p><i>Fontes: <a href="https://scikit-learn.org/stable/modules/learning_curve.html" target="_blank" '
              'rel="noopener">scikit-learn, “Validation curves: plotting scores to evaluate models”</a>, <a '
              'href="https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html" '
              'target="_blank" rel="noopener">“Underfitting vs. Overfitting”</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.03-hyperparameters-and-model-validation.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.3, “The '
              'Bias-variance trade-off”</a>.</i></p>',
              rot='Teoria · scikit-learn e Python Data Science Handbook'),
        ver("o que o vídeo chama de viés (bias) e de variância"),
        tabela("Diagnóstico e remédio", ["Sintoma", "Diagnóstico", "Remédios"], [
            ["Erro alto no treino e na validação", "underfitting (viés alto)", "modelo mais complexo, mais atributos, treinar mais"],
            ["Erro baixo no treino, alto na validação", "overfitting (variância alta)", "mais dados, regularização, modelo mais simples, early stopping"],
            ["Erro baixo nos dois", "bom ajuste", "confirme no teste e pare"],
        ]),
        cod("Diagnóstico automático", "Complete a função: devolva <b>\"underfitting\"</b> se o erro de treino for maior que 0.2, <b>\"overfitting\"</b> se a validação for mais de 0.1 pior que o treino, e <b>\"ok\"</b> no resto.",
            '''
def diagnostico(erro_treino, erro_valid):
    return "ok"

print(diagnostico(0.02, 0.30), diagnostico(0.35, 0.38), diagnostico(0.08, 0.11))
''',
            [("Overfitting", "assert diagnostico(0.02, 0.30) == 'overfitting'"), ("Underfitting", "assert diagnostico(0.35, 0.38) == 'underfitting'"), ("Ok", "assert diagnostico(0.08, 0.11) == 'ok'")],
            '''
def diagnostico(erro_treino, erro_valid):
    if erro_treino > 0.2:
        return "underfitting"
    if erro_valid - erro_treino > 0.1:
        return "overfitting"
    return "ok"

print(diagnostico(0.02, 0.30), diagnostico(0.35, 0.38), diagnostico(0.08, 0.11))
''', ["Teste primeiro o underfitting (treino ruim)."]),
        cod("Complexidade na prática", "Ajuste polinômios de grau 1, 3 e 9 aos dados de treino (use <code>np.polyfit</code>) e guarde em <code>erros_valid</code> o erro quadrático médio de cada um na validação. Depois descubra qual grau generaliza melhor.",
            '''
import numpy as np

rng = np.random.default_rng(0)
x = np.linspace(0, 1, 30)
y = np.sin(2 * np.pi * x) + rng.normal(0, 0.15, 30)
xt, yt = x[::2], y[::2]      # treino
xv, yv = x[1::2], y[1::2]    # validação

erros_valid = {}
for grau in [1, 3, 9]:
    pass

melhor = None
print(erros_valid, melhor)
''',
            [("Calcula os três erros", "assert set(erros_valid) == {1, 3, 9}"), ("Grau 3 generaliza melhor", "assert melhor == 3, f'melhor = {melhor}, erros = {erros_valid}'"),
             ("Grau 1 sofre underfitting", "assert erros_valid[1] > erros_valid[3] * 3")],
            '''
import numpy as np

rng = np.random.default_rng(0)
x = np.linspace(0, 1, 30)
y = np.sin(2 * np.pi * x) + rng.normal(0, 0.15, 30)
xt, yt = x[::2], y[::2]
xv, yv = x[1::2], y[1::2]

erros_valid = {}
for grau in [1, 3, 9]:
    coef = np.polyfit(xt, yt, grau)
    erros_valid[grau] = float(np.mean((np.polyval(coef, xv) - yv) ** 2))

melhor = min(erros_valid, key=erros_valid.get)
print(erros_valid, melhor)
''', ["<code>coef = np.polyfit(xt, yt, grau)</code> e <code>np.polyval(coef, xv)</code> prevê.", "<code>min(erros_valid, key=erros_valid.get)</code> acha o grau de menor erro."], rot="Mão no código · nível 2"),
        erros([
            ("Olhar só a métrica de treino.", "Ela sempre melhora com mais complexidade. A validação é que conta."),
            ("Tentar resolver overfitting com um modelo maior.", "Piora. Mais dados ou regularização."),
            ("Achar que mais épocas é sempre melhor.", "A partir de certo ponto a validação piora: é o overfitting chegando."),
        ]),
        ponte("Overfitting em deep learning e LLMs",
              "<p>Redes enormes conseguem decorar datasets inteiros. As defesas são as mesmas desta aula, com outros nomes: dropout, weight decay, data augmentation, early stopping (Fase 4). Em ajuste fino de LLMs, treinar épocas demais num dataset pequeno faz o modelo repetir frases do treino.</p>"),
        quiz([
            ("Erro alto no treino e na validação indica:", ["Overfitting.", "Underfitting.", "Vazamento de dados."], 1, "O modelo não aprendeu nem o treino."),
            ("Qual remédio combate overfitting?", ["Modelo mais complexo.", "Mais dados ou regularização.", "Remover o conjunto de validação."], 1, "Reduz a variância."),
            ("Overfitting está ligado a:", ["Viés alto.", "Variância alta.", "Poucos atributos."], 1, "O modelo muda muito com os dados de treino."),
        ]),
    ],
    ["Underfitting: ruim no treino. Overfitting: ótimo no treino e ruim na validação.", "Complexidade demais decora o ruído.", "Remédios: mais dados, regularização, modelos mais simples, early stopping."],
    "Validação cruzada: uma estimativa mais estável.",
    livro=("ISLP", "Capítulo 2, seção 2.2, “Assessing Model Accuracy” (trade-off viés-variância)", "Como o livro ilustra o trade-off com curvas de erro?"))

AULAS["Validação cruzada"] = aula(
    30,
    "Com poucos dados, a nota de um único conjunto de validação depende muito da sorte de quais exemplos caíram lá. A validação cruzada faz várias provas diferentes e tira a média: uma medida mais justa do modelo.",
    ["entender o k-fold;", "usar a média e o desvio das notas;", "escolher a variante certa (estratificada, agrupada, temporal)."],
    ["Treino, validação e teste; overfitting."],
    [
        chute("No 5-fold, quantas vezes o modelo é treinado?", ["1", "5", "25"], 1,
              ["Uma vez seria uma separação simples.", "Isso! Cada uma das 5 partes serve de validação uma vez, enquanto as outras 4 treinam.", "Seriam 25 com 5 repetições de 5-fold."],
              "Cada exemplo é usado para validar exatamente uma vez."),
        texto('k-fold e suas variantes',
              '<p>Separar um conjunto de validação tem dois custos, segundo o scikit-learn: sobram menos exemplos '
              'para treinar, e o resultado pode depender de um sorteio específico de quem caiu em cada parte. A '
              '<b>validação cruzada</b> resolve os dois. Com ela, o conjunto de validação separado deixa de ser '
              'necessário, mas o de <b>teste continua guardado</b> para a avaliação final.</p>'
              + '<p><b>O k-fold.</b> O treino é dividido em k partes (<i>folds</i>). Para cada uma, o modelo é '
              'treinado nas outras k − 1 e avaliado na que ficou de fora. A nota final é a <b>média</b> das k '
              'notas. Custa mais processamento, porque são k treinos, mas aproveita melhor os dados, o que pesa '
              'quando há poucos. No caso extremo, o <i>leave-one-out</i>, cada parte tem um único exemplo: 150 '
              'exemplos significam 150 treinos.</p>'
              + '<p>Olhe também o <b>desvio padrão</b>. No exemplo da documentação, as cinco notas foram 0,96, 1,00, '
              '0,96, 0,96 e 1,00: média de 0,98 com desvio de 0,02. Um desvio grande avisa que a nota depende muito '
              'de quais dados caíram em cada parte.</p>'
              + py('from sklearn.model_selection import cross_val_score\nscores = cross_val_score(clf, X, y, cv=5)\nprint(scores.mean(), scores.std())')
              + '<p><b>Escolha a variante pelo tipo de dado:</b></p><ul><li><code>StratifiedKFold</code>: mantém em '
              'cada parte quase a mesma proporção de classes do conjunto completo. Importa quando uma classe é '
              'rara. Com <code>cv=5</code> e um classificador, o <code>cross_val_score</code> já a usa por '
              'padrão.</li><li><code>GroupKFold</code>: impede que o mesmo grupo apareça no treino e na validação. '
              'Serve, por exemplo, quando há várias medições da mesma pessoa e você quer saber se o modelo funciona '
              'com pessoas novas.</li><li><code>TimeSeriesSplit</code>: treina no passado e valida no período '
              'seguinte, e o treino cresce a cada rodada. É a escolha para séries temporais.</li></ul>'
              + '<p><b>Dois cuidados.</b> O <code>KFold</code> não embaralha por padrão: se os dados estão ordenados '
              'por classe, embaralhar antes pode ser essencial. E qualquer pré-processamento, como a padronização, '
              'deve ser aprendido só com a parte de treino de cada rodada. Um <code>Pipeline</code> faz isso '
              'automaticamente.</p>'
              + '<p><i>Fontes: <a href="https://scikit-learn.org/stable/modules/cross_validation.html" '
              'target="_blank" rel="noopener">scikit-learn, “Cross-validation: evaluating estimator performance” '
              '(seções “Computing cross-validated metrics”, “Stratified K-fold”, “Group K-fold”, “Time Series '
              'Split” e “A note on shuffling”)</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.03-hyperparameters-and-model-validation.html" '
              'target="_blank" rel="noopener"><i>Python Data Science Handbook</i>, seção 5.3, “Model validation via '
              'cross-validation”</a>.</i></p>',
              rot='Teoria · documentação do scikit-learn'),
        passos("Como funciona o 5-fold", [
            ("Divida os dados em 5 partes iguais.", "Depois de embaralhar."),
            ("Rodada 1: treine nas partes 2 a 5 e valide na parte 1.", "Guarde a nota."),
            ("Repita trocando a parte de validação.", "5 rodadas, 5 notas."),
            ("Reporte média e desvio padrão.", "“0,84 ± 0,02” diz mais que “0,85”."),
        ]),
        nota("No scikit-learn", [
            ("<code>cross_val_score(modelo, X, y, cv=5)</code>", "k-fold pronto", "Devolve as 5 notas."),
            ("<code>StratifiedKFold</code>", "estratificado", "Mantém a proporção de classes em cada parte (padrão para classificação)."),
            ("<code>GroupKFold</code>", "por grupo", "O mesmo paciente/cliente nunca fica dos dois lados."),
            ("<code>TimeSeriesSplit</code>", "temporal", "Treina no passado, valida no futuro, sempre avançando."),
        ]),
        cod("Gerando as dobras", "Complete a função que devolve uma lista de pares <code>(treino, validacao)</code> com os índices do k-fold (sem embaralhar, para simplificar).",
            '''
import numpy as np

def kfold(n, k):
    partes = np.array_split(np.arange(n), k)
    dobras = []
    # para cada i, validação = partes[i]; treino = as outras juntas
    return dobras

for tr, va in kfold(10, 5):
    print(tr, va)
''',
            [("5 dobras", "assert len(kfold(10, 5)) == 5"),
             ("Cada índice valida uma vez", "import numpy as np\nv = np.concatenate([va for _, va in kfold(10, 5)])\nassert sorted(v.tolist()) == list(range(10))"),
             ("Treino e validação sem sobreposição", "assert all(set(tr.tolist()).isdisjoint(va.tolist()) and len(tr) + len(va) == 12 for tr, va in kfold(12, 3))")],
            '''
import numpy as np

def kfold(n, k):
    partes = np.array_split(np.arange(n), k)
    dobras = []
    for i in range(k):
        va = partes[i]
        tr = np.concatenate([p for j, p in enumerate(partes) if j != i])
        dobras.append((tr, va))
    return dobras

for tr, va in kfold(10, 5):
    print(tr, va)
''', ["Treino: <code>np.concatenate([p for j, p in enumerate(partes) if j != i])</code>."]),
        lab("Validação cruzada com scikit-learn", '''
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
notas = cross_val_score(modelo, X, y, cv=5)
print(notas.round(3), "média:", notas.mean().round(3), "±", notas.std().round(3))
''', corpo="<p>Rode no Colab:</p>", exps=["Troque <code>cv=5</code> por <code>cv=10</code>. A média muda muito? E o desvio?"]),
        erros([
            ("Normalizar os dados antes da validação cruzada.", "A média de todos os dados vaza para as dobras. Ponha o pré-processamento num pipeline."),
            ("Usar k-fold comum em séries temporais.", "O modelo treina com o futuro. Use <code>TimeSeriesSplit</code>."),
            ("Usar a validação cruzada e esquecer o teste final.", "A validação cruzada escolhe; o teste guardado confirma."),
        ]),
        ponte("Quando não dá para fazer k-fold",
              "<p>Em deep learning e LLMs, treinar 5 vezes um modelo grande custa caro demais; por isso se usa uma única divisão treino/validação com bastante dado. A validação cruzada brilha onde o ML clássico vive: datasets pequenos e médios, modelos rápidos.</p>"),
        quiz([
            ("O que a validação cruzada estima melhor que uma única divisão?", ["O tempo de treino.", "O desempenho esperado, com menos dependência da sorte da divisão.", "O número de atributos."], 1, "Média de várias provas."),
            ("Para classificação com classes desbalanceadas, use:", ["KFold comum.", "StratifiedKFold.", "TimeSeriesSplit."], 1, "Mantém as proporções."),
            ("Por que o pré-processamento deve ficar dentro do pipeline?", ["Por estética.", "Para não vazar informação das dobras de validação.", "Para treinar mais rápido."], 1, "Cada dobra calcula seus próprios parâmetros."),
        ]),
    ],
    ["k-fold: cada parte valida uma vez; reporte média e desvio.", "Estratificado para classes, agrupado para entidades, temporal para séries.", "Pré-processamento dentro do pipeline."],
    "Engenharia de atributos: dar ao modelo as pistas certas.",
    livro=("ISLP", "Capítulo 5, seção 5.1, “Cross-Validation”", "Que vantagem o livro aponta do k-fold sobre o leave-one-out?"))

AULAS["Engenharia de atributos (feature engineering)"] = aula(
    35,
    "Um modelo só enxerga as colunas que você entrega. “Data da compra” sozinha diz pouco; “dias desde a última compra” e “é fim de semana?” dizem muito. Criar boas colunas costuma render mais do que trocar de algoritmo.",
    ["criar atributos a partir de datas, textos e combinações;", "usar conhecimento do problema para ter ideias;", "evitar atributos que vazam a resposta."],
    ["Pandas, encoding e séries temporais."],
    [
        chute("Para prever o preço de um imóvel, qual atributo novo provavelmente ajuda mais?", ["O número da linha na planilha.", "Preço por metro quadrado do bairro.", "A cor da fachada."], 1,
              ["O número da linha não tem relação com o preço.", "Isso! Ele resume a informação de localização, a mais importante em imóveis.", "Pode até influenciar, mas muito menos."],
              "Bons atributos vêm de entender o problema, não de testar aleatoriamente."),
        texto('Transformar informação em colunas úteis',
              '<p>VanderPlas define <b>engenharia de atributos</b> como pegar a informação que você tem sobre o '
              'problema e transformá-la em números para montar a matriz de atributos, com uma linha por exemplo e '
              'uma coluna por atributo. No mundo real, os dados raramente chegam prontos nesse formato.</p>'
              + '<p><b>As transformações mais comuns:</b></p><ul><li><b>Categorias:</b> one-hot, uma coluna 0/1 para '
              'cada valor, como você viu na Fase 2.</li><li><b>Textos:</b> contar palavras '
              '(<code>CountVectorizer</code>). Como a contagem dá peso demais às palavras muito frequentes, o '
              '<b>TF-IDF</b> pondera cada palavra pela frequência com que ela aparece nos '
              'documentos.</li><li><b>Valores ausentes:</b> preencher com a média, a mediana ou o valor mais '
              'frequente, o que se chama <i>imputação</i>.</li><li><b>Atributos derivados:</b> calcular colunas '
              'novas a partir das existentes.</li></ul>'
              + '<p><b>Por que derivar funciona.</b> No exemplo do livro, uma regressão linear não acompanha dados em '
              'curva. Acrescentando as colunas x² e x³, a <i>mesma</i> regressão passa a acompanhar. O modelo não '
              'mudou: a entrada mudou. Melhorar o resultado transformando a entrada é uma ideia que volta em '
              'métodos mais avançados, como o SVM.</p>'
              + '<p><b>Agrupar em faixas</b> (<i>binning</i>). O curso do Google usa o número de compradores e a '
              'temperatura do dia. A relação não é uma reta: há mais gente quando a temperatura está agradável. '
              'Dividir a temperatura em três faixas deixa o modelo aprender um peso para cada uma. Faixas demais '
              'atrapalham, porque cada uma precisa de exemplos suficientes.</p>'
              + '<p><b>O que faz um bom atributo numérico:</b></p><ul><li><b>Nome e unidade claros:</b> '
              '<code>house_age_years: 27</code>, e não <code>house_age: 851472000</code>.</li><li><b>Valores '
              'conferidos:</b> uma idade de 224 anos é erro de dados.</li><li><b>Sem “valores mágicos”:</b> não use '
              '−1 para dizer “não medido”, porque o modelo o leria como uma medida. Crie uma segunda coluna que '
              'diga se o valor existe.</li></ul>'
              + '<p><b>O limite: vazamento.</b> O scikit-learn define <i>data leakage</i> como usar, na construção do '
              'modelo, uma informação que não estaria disponível na hora da previsão. A nota sai otimista e o '
              'modelo falha em produção. Para cada coluna criada, pergunte: eu teria esse valor no momento de '
              'prever?</p>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.04-feature-engineering.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.4, '
              '“Feature Engineering”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/numerical-data/binning?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Agrupamento por '
              'classes”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/numerical-data/qualities-of-good-numerical-features?hl=pt-br" '
              'target="_blank" rel="noopener">“Qualidades de bons atributos numéricos”</a> e <a '
              'href="https://scikit-learn.org/stable/common_pitfalls.html#data-leakage" target="_blank" '
              'rel="noopener">scikit-learn, “Data leakage”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e Curso Intensivo do Google'),
        nota("Receitas que funcionam", [
            ("Datas → dia da semana, mês, feriado, “dias desde”", "tempo", "Ciclos e recência."),
            ("Razões e diferenças", "combinações", "Preço/m², gasto/renda, idade − idade média do grupo."),
            ("Agregações por grupo", "contexto", "Média de compras do cliente, nº de pedidos nos últimos 30 dias."),
            ("Texto → tamanho, contagem de palavras, presença de termos", "texto", "Simples e muitas vezes forte."),
            ("Faixas (<code>pd.cut</code>) e logaritmo (<code>np.log1p</code>)", "transformações", "Para valores muito assimétricos, como renda."),
        ], rot="As receitas"),
        cod("Atributos de comportamento", "Para cada cliente, crie <code>n_compras</code>, <code>ticket_medio</code> e <code>dias_desde_ultima</code> (em relação a 2025-03-31), a partir da tabela de compras.",
            '''
import pandas as pd

compras = pd.DataFrame({
    "cliente": ["a", "a", "b", "a", "b"],
    "data": pd.to_datetime(["2025-01-10", "2025-03-01", "2025-02-15", "2025-03-21", "2025-03-30"]),
    "valor": [100, 50, 80, 150, 40],
})
hoje = pd.Timestamp("2025-03-31")

atributos = None
print(atributos)
''',
            [("Uma linha por cliente", "assert sorted(atributos.index.tolist()) == ['a', 'b']"),
             ("Valores corretos", "a = atributos.loc['a']; b = atributos.loc['b']\nassert (a['n_compras'], a['ticket_medio'], a['dias_desde_ultima']) == (3, 100.0, 10) and (b['n_compras'], b['ticket_medio'], b['dias_desde_ultima']) == (2, 60.0, 1), f'\\n{atributos}'")],
            '''
import pandas as pd

compras = pd.DataFrame({
    "cliente": ["a", "a", "b", "a", "b"],
    "data": pd.to_datetime(["2025-01-10", "2025-03-01", "2025-02-15", "2025-03-21", "2025-03-30"]),
    "valor": [100, 50, 80, 150, 40],
})
hoje = pd.Timestamp("2025-03-31")

g = compras.groupby("cliente")
atributos = pd.DataFrame({
    "n_compras": g["valor"].count(),
    "ticket_medio": g["valor"].mean(),
    "dias_desde_ultima": (hoje - g["data"].max()).dt.days,
})
print(atributos)
''', ["Agrupe por cliente: <code>g = compras.groupby(\"cliente\")</code>.", "<code>(hoje - g[\"data\"].max()).dt.days</code> dá a recência."]),
        erros([
            ("Atributos que só existem depois do fato (“foi reembolsado” para prever fraude).", "É vazamento: no momento da previsão, essa informação não existe."),
            ("Criar centenas de colunas sem critério.", "Aumenta o overfitting e o custo. Comece pelas que fazem sentido no problema."),
            ("Calcular agregados usando o conjunto inteiro.", "Médias por grupo devem ser calculadas só com o treino."),
        ]),
        ponte("E no deep learning?",
              "<p>Redes neurais aprendem atributos sozinhas a partir de dados brutos (pixels, texto): essa é a grande virada da Fase 4. Mas com dados tabulares, que dominam as empresas, a engenharia de atributos com árvores de decisão continua vencendo na maioria dos casos.</p>"),
        quiz([
            ("De onde vêm as melhores ideias de atributos?", ["De testar combinações ao acaso.", "Do conhecimento sobre o problema.", "Do algoritmo escolhido."], 1, "Entender o negócio rende mais."),
            ("“Dias desde a última compra” é um atributo de:", ["Recência.", "Encoding.", "Normalização."], 0, "Mede quanto tempo passou."),
            ("Qual atributo vaza a resposta ao prever cancelamento?", ["Tempo de contrato.", "Data em que o cancelamento foi processado.", "Plano contratado."], 1, "Só existe depois do evento."),
        ]),
    ],
    ["Atributos bons traduzem o conhecimento do problema em colunas.", "Datas, razões, agregações e transformações são as receitas clássicas.", "Nunca use informação que não existiria no momento da previsão."],
    "Regressão linear: o primeiro modelo.",
    livro=("PDSH:05.04-feature-engineering", "Seção 5.4, “Feature Engineering”", "Que técnicas o livro mostra para texto e imagens?"))

AULAS["Regressão linear"] = aula(
    40,
    "Traçar a melhor reta por uma nuvem de pontos parece simples, mas é o algoritmo mais usado da estatística, a base da regressão logística e, multiplicado milhões de vezes, de uma rede neural. Tudo começa aqui.",
    ["entender a reta y = w·x + b e o que significam w e b;", "medir o erro com o MSE;", "treinar com a fórmula fechada e com gradiente descendente."],
    ["Overfitting; gradiente descendente (Matemática)."],
    [
        chute("Um modelo de preços diz: preço = 3.000 × área + 50.000. O que significa o 3.000?", ["O preço mínimo de um imóvel.", "Cada metro quadrado a mais aumenta o preço em 3.000.", "O número de imóveis analisados."], 1,
              ["O preço “de partida” é o 50.000 (o intercepto).", "Isso! O coeficiente diz quanto a saída muda quando o atributo aumenta uma unidade.", "Não tem relação com a quantidade de dados."],
              "O coeficiente é interpretável: essa é uma das grandes forças da regressão linear."),
        texto('O modelo, os parâmetros e a perda',
              '<p>O curso do Google define a regressão linear como a técnica que encontra a relação entre os '
              'atributos e um rótulo numérico. O exemplo é prever quantas milhas um carro faz por galão a partir do '
              'peso. Nos dados, quanto mais pesado o carro, menor o rendimento, e uma reta resume bem essa '
              'tendência.</p>'
              + "<p><b>A equação.</b> Em ML, a reta da escola é escrita como y' = b + w₁x₁:</p><ul><li><b>y'</b> é a "
              'previsão e <b>x₁</b> é o atributo de entrada;</li><li><b>w₁</b> é o <b>peso</b>, a inclinação da '
              'reta;</li><li><b>b</b> é o <b>viés</b> (<i>bias</i>), o valor onde a reta cruza o eixo '
              'y.</li></ul><p>O peso e o viés são os <b>parâmetros</b>: são eles que o treino calcula. No exemplo, '
              "o resultado é y' = 34 − 4,6·x₁, com x₁ em milhares de libras. Um carro de 4 mil libras teria "
              'previsão de 34 − 4,6 × 4 = 15,6 milhas por galão. O sinal negativo diz que o rendimento cai quando o '
              'peso sobe.</p>'
              + "<p><b>Mais de um atributo.</b> Cada um ganha o próprio peso: y' = b + w₁x₁ + w₂x₂ + … No caso do "
              'carro, entrariam cilindrada, aceleração e potência. Com dois atributos, o modelo deixa de ser uma '
              'reta e vira um plano.</p>'
              + '<p><b>Como medir o erro.</b> A <b>perda</b> mede a distância entre a previsão e o valor real, sem '
              'importar a direção. Por isso o sinal é removido, de um destes jeitos:</p><ul><li><b>MAE:</b> a média '
              'dos valores absolutos das diferenças.</li><li><b>MSE:</b> a média das diferenças ao '
              'quadrado.</li><li><b>RMSE:</b> a raiz do MSE, que volta à escala do rótulo e fica mais fácil de '
              'interpretar.</li></ul>'
              + '<p><b>O efeito do quadrado.</b> Ele aumenta os erros grandes e diminui os menores que 1. Por isso um '
              'modelo treinado com MSE se aproxima mais dos <b>outliers</b>, e um treinado com MAE fica mais perto '
              'da maioria dos pontos. A escolha depende de quanto um valor extremo deve pesar.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/linear-regression?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Regressão linear”</a>, '
              '<a '
              'href="https://developers.google.com/machine-learning/crash-course/linear-regression/loss?hl=pt-br" '
              'target="_blank" rel="noopener">“Regressão linear: perda”</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.06-linear-regression.html" '
              'target="_blank" rel="noopener"><i>Python Data Science Handbook</i>, seção 5.6</a>.</i></p>',
              rot='Teoria · Curso Intensivo do Google'),
        texto('Dois caminhos até a melhor reta',
              '<p><b>Caminho 1: mínimos quadrados.</b> O <code>LinearRegression</code> do scikit-learn procura os '
              'coeficientes que minimizam a soma dos quadrados das diferenças entre o observado e o previsto. Essa '
              'conta tem solução direta, sem tentativa e erro. É a fórmula do primeiro exercício.</p>'
              + py('from sklearn.linear_model import LinearRegression\nreg = LinearRegression().fit([[0, 0], [1, 1], [2, 2]], [0, 1, 2])\nprint(reg.coef_, reg.intercept_)   # os pesos e o viés')
              + '<p><b>Caminho 2: gradiente descendente.</b> É um processo iterativo, que também serve para modelos '
              'sem fórmula pronta. O modelo começa com peso e viés próximos de zero e repete:</p><ol><li>calcula a '
              'perda com os valores atuais;</li><li>descobre em que direção mover o peso e o viés para reduzir a '
              'perda;</li><li>move os dois um pouco nessa direção.</li></ol>'
              + '<p><b>Uma volta com números.</b> Nos sete carros do curso, com peso 0 e viés 0, o MSE é 303,71. A '
              'inclinação da perda é −119,7 para o peso e −34,3 para o viés. Com passo de 0,01, o novo peso é 0 − '
              '0,01 × (−119,7) ≈ 1,20 e o novo viés é ≈ 0,34. A perda cai para 170,84 e, na sexta linha da tabela '
              'do curso, já está em 42,17. O sinal de menos na atualização é o que faz o passo ir contra a '
              'inclinação, ou seja, descer.</p>'
              + '<p><b>A taxa de aprendizado</b> é o tamanho desse passo. Baixa demais, o modelo demora a convergir. '
              'Alta demais, ele nunca converge: a perda oscila ou até aumenta. Ela é um <b>hiperparâmetro</b>, '
              'porque quem escolhe é você; peso e viés são parâmetros, porque quem calcula é o treino. No segundo '
              'exercício, experimente mudar a taxa e veja o que acontece.</p>'
              + '<p><b>Um cuidado.</b> Quando dois atributos são muito correlacionados, a solução de mínimos '
              'quadrados fica sensível a pequenas mudanças nos dados, e os coeficientes variam muito. É a '
              '<b>multicolinearidade</b>. Um remédio é penalizar coeficientes grandes, como faz a regressão '
              'Ridge.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=4b4MUYve_U8&t=1086s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 2, com Andrew Ng</a>, no canal Stanford Online, <b>de 18:06 a 42:34</b>: o '
              'gradiente descendente aplicado à regressão linear.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent?hl=pt-br" '
              'target="_blank" rel="noopener">Google, “Regressão linear: gradiente descendente”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters?hl=pt-br" '
              'target="_blank" rel="noopener">“Regressão linear: hiperparâmetros”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares" '
              'target="_blank" rel="noopener">scikit-learn, “Ordinary Least Squares”</a>.</i></p>',
              rot='Teoria · Curso Intensivo do Google e scikit-learn'),
        ver("como o vídeo mede a distância entre os pontos e a reta (os resíduos)"),
        nota("A reta e o erro", [
            (r"$\hat y = w\,x + b$", "y chapéu", "A previsão. Com vários atributos: $\\hat y = w_1x_1 + \\dots + w_nx_n + b$."),
            (r"$y - \hat y$", "resíduo", "O erro de cada exemplo."),
            (r"$\text{MSE} = \frac{1}{n}\sum (y - \hat y)^2$", "erro quadrático médio", "Quadrado: erros grandes pesam muito mais."),
            (r"$R^2$", "R quadrado", "Fração da variação de y explicada pelo modelo (1 é perfeito)."),
        ], rot="Agora sim, a fórmula"),
        passos("Os mínimos quadrados com uma variável", [
            (r"$w = \frac{\sum (x - \bar x)(y - \bar y)}{\sum (x - \bar x)^2}$", "Quanto x e y variam juntos, dividido por quanto x varia."),
            (r"$b = \bar y - w\,\bar x$", "A reta passa pelo ponto médio."),
            ("Com x = [1, 2, 3] e y = [2, 4, 6]: w = 2 e b = 0.", "A reta perfeita y = 2x."),
        ]),
        cod("Mínimos quadrados do zero", "Implemente <code>ajustar(x, y)</code> devolvendo <code>(w, b)</code> pela fórmula dos mínimos quadrados, e <code>mse</code>.",
            '''
import numpy as np

def ajustar(x, y):
    return 0.0, 0.0

def mse(y, y_prev):
    return 0.0

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])
w, b = ajustar(x, y)
print(round(w, 3), round(b, 3), round(mse(y, w * x + b), 4))
''',
            [("Reta perfeita", "import numpy as np\nw, b = ajustar(np.array([1.0, 2, 3]), np.array([2.0, 4, 6]))\nassert abs(w - 2) < 1e-9 and abs(b) < 1e-9, f'w={w}, b={b}'"),
             ("Igual ao np.polyfit", "import numpy as np\nx = np.array([1, 2, 3, 4, 5.0]); y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])\nw, b = ajustar(x, y)\nassert np.allclose([w, b], np.polyfit(x, y, 1)), f'w={w}, b={b}'"),
             ("MSE correto", "import numpy as np\nassert abs(mse(np.array([1.0, 2]), np.array([1.0, 4])) - 2) < 1e-9")],
            '''
import numpy as np

def ajustar(x, y):
    xm, ym = x.mean(), y.mean()
    w = ((x - xm) * (y - ym)).sum() / ((x - xm) ** 2).sum()
    b = ym - w * xm
    return w, b

def mse(y, y_prev):
    return float(np.mean((y - y_prev) ** 2))

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])
w, b = ajustar(x, y)
print(round(w, 3), round(b, 3), round(mse(y, w * x + b), 4))
''', ["Calcule as médias, depois a fórmula de w, depois b.", "MSE: <code>np.mean((y - y_prev) ** 2)</code>."]),
        cod("O mesmo resultado com gradiente descendente", "Treine w e b com gradiente descendente (500 passos, taxa 0.02). As derivadas do MSE são: ∂/∂w = −2·média((y − ŷ)·x) e ∂/∂b = −2·média(y − ŷ).",
            '''
import numpy as np

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])
w, b = 0.0, 0.0

for passo in range(500):
    pass  # calcule a previsão, os gradientes e atualize w e b

print(round(w, 2), round(b, 2))
''',
            [("Chega perto dos mínimos quadrados", "import numpy as np\nwr, br = np.polyfit(x, y, 1)\nassert abs(w - wr) < 0.05 and abs(b - br) < 0.15, f'w={w:.3f}, b={b:.3f}; esperado ≈ {wr:.3f}, {br:.3f}'")],
            '''
import numpy as np

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([3.1, 4.9, 7.2, 8.8, 11.0])
w, b = 0.0, 0.0

for passo in range(500):
    y_prev = w * x + b
    gw = -2 * np.mean((y - y_prev) * x)
    gb = -2 * np.mean(y - y_prev)
    w -= 0.02 * gw
    b -= 0.02 * gb

print(round(w, 2), round(b, 2))
''', ["A cada passo: previsão, gradientes, e <code>w -= 0.02 * gw</code>."], rot="Mão no código · nível 2 · ponte para IA"),
        erros([
            ("Usar regressão linear para relações curvas sem transformar nada.", "Crie atributos como x² ou log(x), ou use outro modelo."),
            ("Ler o coeficiente como causa.", "Ele mede associação, mantendo os outros atributos fixos. Causa exige outro tipo de estudo."),
            ("Atributos em escalas muito diferentes com gradiente descendente.", "O treino fica lento e instável. Padronize antes."),
        ]),
        ponte("Uma camada linear é isto",
              "<p><code>nn.Linear</code> no PyTorch calcula exatamente $Wx + b$, com muitas entradas e saídas. Uma rede neural é uma pilha dessas camadas com funções não lineares entre elas. Treinar a rede é o mesmo gradiente descendente do exercício, só que com bilhões de pesos.</p>"),
        quiz([
            ("O que o intercepto b representa?", ["A inclinação.", "A previsão quando todos os atributos valem zero.", "O erro médio."], 1, "O ponto onde a reta corta o eixo y."),
            ("Por que o MSE eleva os erros ao quadrado?", ["Para ficarem positivos e erros grandes pesarem mais.", "Para ficar mais rápido.", "Por convenção sem motivo."], 0, "Sem sinal e punindo grandes desvios."),
            ("R² = 0,9 significa:", ["90% de acurácia.", "O modelo explica 90% da variação de y.", "90% dos pontos estão na reta."], 1, "Variação explicada."),
        ]),
    ],
    ["Regressão linear: $\\hat y = wx + b$, ajustada minimizando o MSE.", "Coeficientes são interpretáveis como efeito por unidade.", "Gradiente descendente chega ao mesmo resultado e escala para redes neurais."],
    "Regressão logística: de números para probabilidades (aula-piloto).",
    livro=("ISLP", "Capítulo 3, “Linear Regression”, seções 3.1 e 3.2", "Como o livro interpreta os coeficientes na regressão múltipla?"))

AULAS["Árvores de decisão"] = aula(
    35,
    "“Renda acima de 5 mil? Tem dívidas? Mais de 30 anos?” Uma árvore de decisão aprende sozinha qual pergunta fazer primeiro e onde cortar cada número. É o modelo mais fácil de explicar a um gerente, e o tijolo dos campeões de dados tabulares.",
    ["entender como a árvore escolhe a melhor pergunta;", "calcular a impureza de Gini;", "controlar a profundidade para evitar overfitting."],
    ["Condicionais (Fase 1) e overfitting."],
    [
        chute("Uma árvore sem limite de profundidade, treinada até cada folha ter um exemplo só, tem 100% de acerto no treino. O que esperar na validação?", ["100% também.", "Bem pior: ela decorou o treino.", "Exatamente 50%."], 1,
              ["Seria ótimo, mas quase nunca acontece.", "Isso! Árvores profundas são campeãs de overfitting.", "Não há por que ser exatamente 50%."],
              "Limite a profundidade (<code>max_depth</code>) ou o mínimo de exemplos por folha."),
        texto('Como a árvore escolhe cada pergunta',
              '<p>VanderPlas descreve a árvore de decisão como uma série de perguntas feitas para chegar à '
              'classificação. Numa árvore bem construída, cada pergunta corta as opções mais ou menos pela metade, '
              'e por isso poucas perguntas bastam mesmo com muitas classes. O difícil é saber <b>qual pergunta '
              'fazer</b> em cada etapa.</p>'
              + '<p><b>O formato da pergunta.</b> Em ML, cada nó escolhe <i>um</i> atributo e <i>um</i> valor de '
              'corte: idade ≤ 30? Os exemplos se dividem em dois grupos, e o processo se repete em cada um deles. '
              'No fim, cada região recebe a classe da maioria dos seus pontos.</p>'
              + '<p><b>Impureza: quão misturado está o grupo.</b> O scikit-learn oferece duas medidas principais, '
              '<b>Gini</b> (a usada nesta aula) e <b>entropia</b>. As duas partem da proporção de cada classe no '
              'grupo e valem zero quando só há uma classe.</p>'
              + '<p><b>Como comparar cortes.</b> Um corte gera dois grupos, geralmente de tamanhos diferentes. A nota '
              'do corte é a média das duas impurezas, <b>ponderada pelo tamanho</b> de cada grupo. Sem o peso, um '
              'grupo puro com um único exemplo pareceria tão bom quanto um grupo puro com cem. A árvore testa todos '
              'os atributos e todos os cortes possíveis (os pontos médios entre valores vizinhos) e fica com o de '
              'menor impureza.</p>'
              + '<p><b>É uma busca gulosa.</b> Encontrar a melhor árvore possível é um problema computacionalmente '
              'intratável, então o algoritmo escolhe o melhor corte <i>daquele momento</i>, sem olhar adiante. '
              'Funciona bem na prática, mas não garante a melhor árvore no conjunto.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=wr9gUr-eWdA&t=54s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 9, com Raphael Townshend</a>, no canal Stanford Online, <b>de 0:54 a 21:37</b>: '
              'como dividir os dados e escolher o critério.</p>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html" target="_blank" '
              'rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.8, “Decision Trees and '
              'Random Forests”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/tree.html#mathematical-formulation" target="_blank" '
              'rel="noopener">scikit-learn, “Decision Trees: Mathematical formulation”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e scikit-learn'),
        texto('Pontos fortes, limites e controle do tamanho',
              '<p><b>Por que usar:</b></p><ul><li>é fácil de entender e pode ser desenhada;</li><li>exige pouco '
              'preparo: não precisa normalizar os dados;</li><li>é um modelo de “caixa branca”: cada previsão se '
              'explica pela sequência de condições que o exemplo seguiu.</li></ul>'
              + '<p><b>Os limites:</b></p><ul><li><b>Overfitting.</b> A árvore pode crescer até criar regras que só '
              'valem para o treino. No exemplo de VanderPlas, com profundidade 5 já aparece uma região alta e '
              'estreita que reflete o ruído, não os dados.</li><li><b>Instabilidade.</b> Uma pequena variação nos '
              'dados pode gerar uma árvore completamente diferente.</li><li><b>Previsão em degraus.</b> Cada região '
              'tem um valor constante, então a árvore não extrapola bem para fora do intervalo que '
              'viu.</li><li><b>Classes desequilibradas.</b> Se uma classe domina, a árvore tende a favorecê-la. A '
              'recomendação é balancear antes.</li></ul>'
              + '<p><b>Como controlar o tamanho.</b> A documentação sugere pontos de '
              'partida:</p><ul><li><code>max_depth=3</code> para começar: veja como a árvore se ajusta e depois '
              'aumente. Cada nível a mais dobra o número de exemplos necessários para preencher a '
              'árvore.</li><li><code>min_samples_leaf=5</code> como valor inicial: impede folhas decididas por '
              'pouquíssimos exemplos. Um número pequeno demais leva ao overfitting; um grande demais impede a '
              'árvore de aprender.</li></ul>'
              + py('from sklearn.datasets import load_iris\nfrom sklearn.tree import DecisionTreeClassifier, export_text\nX, y = load_iris(return_X_y=True)\narvore = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)\nprint(export_text(arvore))   # as perguntas aprendidas, em texto')
              + '<p>A outra saída é a <b>poda</b>: deixar a árvore crescer e depois remover ramos, trocando um pouco '
              'de acerto no treino por uma árvore menor. E a instabilidade tem um remédio próprio, que é combinar '
              'muitas árvores: o assunto da próxima aula.</p>'
              + '<p><i>Fontes: <a href="https://scikit-learn.org/stable/modules/tree.html" target="_blank" '
              'rel="noopener">scikit-learn, “Decision Trees” (introdução, “Tips on practical use” e “Minimal '
              'Cost-Complexity Pruning”)</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html" target="_blank" '
              'rel="noopener"><i>Python Data Science Handbook</i>, seção 5.8, “Decision trees and '
              'over-fitting”</a>.</i></p>',
              rot='Teoria · documentação do scikit-learn'),
        ver("como o vídeo decide qual pergunta vai no topo da árvore"),
        nota("Como a árvore escolhe", [
            (r"$\text{Gini} = 1 - \sum_k p_k^2$", "impureza de Gini", "0 = grupo puro (uma classe só); 0,5 = meio a meio (duas classes)."),
            ("Ganho da divisão", "quanto a impureza caiu", "Impureza antes menos a média ponderada das impurezas depois."),
            ("<code>max_depth</code>, <code>min_samples_leaf</code>", "freios", "Controlam o tamanho da árvore e o overfitting."),
            ("<code>DecisionTreeClassifier</code>", "no scikit-learn", "<code>export_text</code> mostra as regras aprendidas."),
        ], rot="Agora sim, a matemática"),
        passos("Gini de um grupo com 6 sim e 4 não", [
            ("Proporções: p(sim) = 0,6 e p(não) = 0,4.", "Contagem dividida pelo total."),
            ("Quadrados: 0,36 + 0,16 = 0,52.", "Soma dos quadrados."),
            ("Gini = 1 − 0,52 = 0,48.", "Bem misturado."),
            ("Um grupo com 10 sim e 0 não: Gini = 1 − 1 = 0.", "Puro: perfeito para uma folha."),
        ]),
        cod("Gini e a melhor divisão", "Implemente <code>gini(rotulos)</code> e <code>ganho(rotulos, esquerda, direita)</code> (impureza antes menos a média ponderada depois). Depois descubra qual dos dois cortes de idade separa melhor.",
            '''
def gini(rotulos):
    return 0.0

def ganho(rotulos, esquerda, direita):
    return 0.0

idades = [22, 25, 31, 35, 42, 48, 55, 60]
compra = [0, 0, 0, 1, 1, 1, 1, 0]

def dividir(corte):
    esq = [c for i, c in zip(idades, compra) if i <= corte]
    dir_ = [c for i, c in zip(idades, compra) if i > corte]
    return esq, dir_

print(ganho(compra, *dividir(31)), ganho(compra, *dividir(48)))
''',
            [("Gini de grupo puro é 0", "assert gini([1, 1, 1]) == 0"), ("Gini 6x4 é 0.48", "assert abs(gini([1] * 6 + [0] * 4) - 0.48) < 1e-9"),
             ("Ganho do corte em 31", "assert abs(ganho(compra, *dividir(31)) - 0.3) < 1e-4, f'deu {ganho(compra, *dividir(31))}'"),
             ("Corte em 31 é melhor que em 48", "assert ganho(compra, *dividir(31)) > ganho(compra, *dividir(48))")],
            '''
def gini(rotulos):
    n = len(rotulos)
    if n == 0:
        return 0.0
    return 1 - sum((rotulos.count(c) / n) ** 2 for c in set(rotulos))

def ganho(rotulos, esquerda, direita):
    n = len(rotulos)
    depois = len(esquerda) / n * gini(esquerda) + len(direita) / n * gini(direita)
    return gini(rotulos) - depois

idades = [22, 25, 31, 35, 42, 48, 55, 60]
compra = [0, 0, 0, 1, 1, 1, 1, 0]

def dividir(corte):
    esq = [c for i, c in zip(idades, compra) if i <= corte]
    dir_ = [c for i, c in zip(idades, compra) if i > corte]
    return esq, dir_

print(ganho(compra, *dividir(31)), ganho(compra, *dividir(48)))
''', ["Gini: <code>1 - sum((rotulos.count(c) / n) ** 2 for c in set(rotulos))</code>.", "Ganho: <code>gini(rotulos) - (len(esq)/n * gini(esq) + len(dir)/n * gini(dir))</code>."]),
        lab("Vendo as regras aprendidas", '''
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_text

X, y = load_iris(return_X_y=True, as_frame=True)
arvore = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)
print(export_text(arvore, feature_names=list(X.columns)))
''', corpo="<p>Rode no Colab: a árvore vira regras de <code>if</code> legíveis.</p>", exps=["Aumente <code>max_depth</code> para 5. As regras ficam mais confiáveis ou só mais complicadas?"]),
        erros([
            ("Árvore sem limite de profundidade.", "Overfitting garantido."),
            ("Achar que árvores precisam de dados normalizados.", "Não precisam: elas só comparam com cortes."),
            ("Confiar numa árvore só.", "Pequenas mudanças nos dados mudam muito a árvore. Florestas (próxima aula) resolvem isso."),
        ]),
        ponte("Das árvores aos campeões",
              "<p>Sozinhas, árvores são instáveis. Em conjunto, viram Random Forest e Gradient Boosting (XGBoost, LightGBM), que até hoje vencem redes neurais na maioria dos problemas com tabelas. Toda a próxima sequência de aulas é sobre combinar árvores.</p>"),
        quiz([
            ("Qual o Gini de um grupo com metade de cada classe?", ["0", "0,5", "1"], 1, "1 − (0,25 + 0,25)."),
            ("Como a árvore escolhe a pergunta do topo?", ["Ao acaso.", "Pela que mais reduz a impureza.", "Pela primeira coluna."], 1, "Maior ganho."),
            ("Qual parâmetro combate o overfitting numa árvore?", ["<code>max_depth</code>", "<code>random_state</code>", "<code>n_jobs</code>"], 0, "Limita a profundidade."),
        ]),
    ],
    ["A árvore escolhe, a cada nó, a pergunta que mais reduz a impureza.", "Gini mede a mistura de classes num grupo.", "Sem limites, a árvore decora: use <code>max_depth</code>."],
    "Random Forest: a sabedoria da multidão de árvores.",
    livro=("ISLP", "Capítulo 8, “Tree-Based Methods”, seção 8.1", "Como o livro poda uma árvore grande?"))

AULAS["Random Forest"] = aula(
    30,
    "Uma árvore sozinha erra de um jeito muito particular. Cem árvores diferentes, cada uma vendo um pedaço dos dados, erram de jeitos diferentes, e na votação os erros se cancelam. É a sabedoria da multidão, em forma de algoritmo.",
    ["entender bagging e a escolha aleatória de atributos;", "saber por que a votação reduz a variância;", "usar a floresta e seus hiperparâmetros principais."],
    ["Árvores de decisão."],
    [
        chute("Cada árvore de uma floresta acerta 70% das vezes, e os erros são independentes. Como fica a votação de 101 árvores?", ["70%.", "Bem acima de 70%.", "Abaixo de 70%."], 1,
              ["A votação faz diferença quando os erros não andam juntos.", "Isso! Com erros independentes, a maioria acerta quase sempre. O desafio é fazer as árvores serem diferentes entre si.", "Votar entre modelos melhores que o acaso não piora."],
              "O segredo da floresta é a <b>diversidade</b> das árvores."),
        texto('Por que muitas árvores erram menos que uma',
              '<p>A floresta aleatória é um método de <b>ensemble</b>: junta os resultados de vários modelos '
              'simples. VanderPlas destaca o que há de surpreendente nisso: o voto da maioria pode acertar mais do '
              'que <i>qualquer</i> um dos modelos que votaram.</p>'
              + '<p><b>De onde vem o ganho.</b> O livro treina duas árvores, cada uma com metade dos dados. Elas '
              'concordam onde a classe é clara e discordam nas regiões incertas entre os grupos. Como cada uma '
              'sofre overfitting de um jeito, combinar as respostas reduz esse efeito. Essa ideia se chama '
              '<b>bagging</b>.</p>'
              + '<p><b>As duas fontes de acaso.</b> Árvores iguais errariam igual, então é preciso torná-las '
              'diferentes:</p><ul><li><b>nos exemplos:</b> cada árvore treina com uma amostra sorteada <i>com '
              'reposição</i> (o <i>bootstrap</i>);</li><li><b>nos atributos:</b> cada divisão pode considerar só um '
              'subconjunto sorteado deles.</li></ul><p>Com isso, os erros ficam menos ligados entre si, e parte '
              'deles se cancela na média. O resultado é menos <b>variância</b>, às vezes com um pequeno aumento do '
              'viés.</p>'
              + '<p><b>Os parâmetros que mais importam:</b></p><ul><li><code>n_estimators</code>: o número de '
              'árvores. Mais é melhor, porém mais lento, e a partir de certo ponto o ganho deixa de ser '
              'significativo.</li><li><code>max_features</code>: quantos atributos cada divisão considera. Menos '
              'atributos reduzem mais a variância e aumentam mais o viés. Para classificação, <code>"sqrt"</code> é '
              'um bom padrão.</li></ul>'
              + '<p><b>Uma avaliação de brinde.</b> Os exemplos que ficaram fora do sorteio de uma árvore servem para '
              'testá-la. Com <code>oob_score=True</code>, o scikit-learn usa essa sobra (<i>out-of-bag</i>) para '
              'estimar o erro em dados novos.</p>'
              + '<p><b>Antes do exercício.</b> Ele simula árvores totalmente <b>independentes</b>, o caso ideal. '
              'Árvores reais treinam com dados parecidos e erram juntas em parte dos casos, então o ganho costuma '
              'ser menor. Outra diferença: o <code>RandomForestClassifier</code> não conta votos, ele tira a média '
              'das probabilidades de cada árvore.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=wr9gUr-eWdA&t=3173s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 9, com Raphael Townshend</a>, no canal Stanford Online, <b>de 52:53 a '
              '1:11:08</b>: métodos de ensemble, bagging e florestas aleatórias.</p>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.08-random-forests.html" target="_blank" '
              'rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.8, “Ensembles of '
              'Estimators: Random Forests”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles" '
              'target="_blank" rel="noopener">scikit-learn, “Random forests and other randomized tree '
              'ensembles”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e scikit-learn'),
        nota("Como a floresta cria diversidade", [
            ("Bootstrap", "amostra com reposição", "Cada árvore treina numa amostra sorteada dos dados (algumas linhas repetem, outras ficam de fora)."),
            ("<code>max_features</code>", "atributos sorteados", "Em cada divisão, só um subconjunto aleatório de colunas pode ser usado."),
            ("Votação / média", "agregação", "Classificação: voto da maioria. Regressão: média."),
            ("<code>n_estimators</code>", "número de árvores", "Mais árvores não causam overfitting; só custam tempo."),
            ("OOB score", "fora da sacola", "As linhas que ficaram fora de cada amostra servem de validação grátis."),
        ]),
        cod("A força da votação", "Simule 101 “árvores” independentes que acertam com probabilidade 0.7 em 2.000 exemplos. Calcule a acurácia de uma árvore média e a acurácia da votação da maioria.",
            '''
import numpy as np

rng = np.random.default_rng(0)
acertos = rng.random((101, 2000)) < 0.7   # linha = árvore, coluna = exemplo

acc_uma = None
acc_votacao = None
print(acc_uma, acc_votacao)
''',
            [("Uma árvore ≈ 0.7", "assert abs(acc_uma - 0.7) < 0.02, f'acc_uma = {acc_uma}'"), ("Votação passa de 0.99", "assert acc_votacao > 0.99, f'acc_votacao = {acc_votacao}'")],
            '''
import numpy as np

rng = np.random.default_rng(0)
acertos = rng.random((101, 2000)) < 0.7

acc_uma = acertos.mean()
acc_votacao = (acertos.sum(axis=0) > 50).mean()
print(acc_uma, acc_votacao)
''', ["Uma árvore média: <code>acertos.mean()</code>.", "Votação: em cada exemplo (coluna), mais de 50 das 101 acertaram? <code>(acertos.sum(axis=0) &gt; 50).mean()</code>."],
            exp="<p>Na prática as árvores <b>não</b> são independentes (veem dados parecidos), por isso o ganho real é menor. Sortear linhas e colunas existe justamente para descorrelacioná-las.</p>"),
        lab("Árvore × floresta", '''
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score

X, y = load_breast_cancer(return_X_y=True)
for nome, m in [("árvore", DecisionTreeClassifier(random_state=0)),
                ("floresta", RandomForestClassifier(n_estimators=300, random_state=0, n_jobs=-1))]:
    print(nome, cross_val_score(m, X, y, cv=5).mean().round(3))
''', corpo="<p>Rode no Colab:</p>", exps=["Compare as médias. Quanto a floresta ganhou?", "Use <code>oob_score=True</code> e compare o <code>oob_score_</code> com a validação cruzada."]),
        erros([
            ("Achar que mais árvores causam overfitting.", "Não causam; a curva estabiliza. Overfitting vem de árvores individuais profundas demais com poucos dados."),
            ("Esperar que a floresta extrapole.", "Ela só prevê dentro da faixa de valores vista no treino."),
            ("Modelo enorme em produção.", "Centenas de árvores profundas ocupam memória e são lentas. Ajuste o tamanho."),
        ]),
        ponte("Ensembles em IA",
              "<p>A ideia de combinar modelos aparece em toda parte: média de várias execuções de uma rede, “votação” entre várias respostas de um LLM (self-consistency) e as misturas de especialistas (MoE) dentro dos próprios LLMs modernos.</p>"),
        quiz([
            ("O que é bagging?", ["Treinar árvores em amostras sorteadas com reposição e combinar.", "Podar árvores.", "Normalizar os dados."], 0, "Bootstrap + agregação."),
            ("Por que sortear atributos em cada divisão?", ["Para acelerar a leitura.", "Para as árvores ficarem mais diferentes entre si.", "Para remover colunas inúteis."], 1, "Diversidade reduz a correlação dos erros."),
            ("Como a floresta combina as árvores na classificação?", ["Pega a melhor árvore.", "Voto da maioria.", "Multiplica as previsões."], 1, "Na regressão, a média."),
        ]),
    ],
    ["Random Forest = muitas árvores diversas + votação.", "Diversidade vem do bootstrap e do sorteio de atributos.", "Reduz a variância de uma árvore sozinha."],
    "Gradient Boosting: árvores que corrigem os erros das anteriores.",
    livro=("ISLP", "Capítulo 8, seção 8.2.1 e 8.2.2 (bagging e random forests)", "Como o livro explica a estimativa out-of-bag?"))

AULAS["Gradient Boosting (XGBoost, LightGBM)"] = aula(
    35,
    "A floresta treina árvores em paralelo e tira a média. O boosting treina em <b>sequência</b>: cada árvore nova olha os erros da anterior e tenta corrigi-los. Essa ideia simples domina as competições de dados tabulares há uma década.",
    ["entender o boosting como soma de correções;", "relacionar resíduos e gradiente;", "ajustar taxa de aprendizado, número de árvores e early stopping."],
    ["Árvores de decisão, Random Forest e gradiente descendente."],
    [
        chute("O primeiro modelo previu 100 para uma casa que vale 130. O que a segunda árvore do boosting tenta prever?", ["130.", "O resíduo: 30.", "100 de novo."], 1,
              ["Ela não recomeça do zero.", "Isso! Cada nova árvore aprende o que falta: o erro do conjunto até agora.", "Repetir não corrige nada."],
              "Previsão final = previsão inicial + correção 1 + correção 2 + ..."),
        texto('Um modelo forte feito de modelos fracos',
              '<p>O curso do Google descreve o gradient boosting com dois personagens: um modelo <b>fraco</b>, em '
              'geral uma árvore pequena, e um modelo <b>forte</b>, formado pela soma de vários fracos. A cada '
              'etapa, um novo modelo fraco é treinado para prever o <b>erro</b> do modelo forte atual, e o '
              'resultado entra na soma para reduzir esse erro.</p>'
              + '<p><b>Por que uma árvore por vez.</b> A documentação do XGBoost explica que seria intratável '
              'aprender todas as árvores ao mesmo tempo. A saída é a estratégia aditiva: manter fixo o que já foi '
              'aprendido e acrescentar uma árvore nova. A previsão final é a soma das previsões de todas.</p>'
              + '<p><b>Floresta ou boosting?</b> O tutorial do XGBoost observa que os dois são o <i>mesmo tipo de '
              'modelo</i>, um conjunto de árvores. O que muda é o treino:</p><ul><li><b>floresta:</b> árvores '
              'profundas e independentes, que sozinhas sofrem overfitting; combiná-las reduz a '
              'variância;</li><li><b>boosting:</b> árvores rasas e em sequência, que sozinhas sofrem underfitting; '
              'cada uma corrige as anteriores.</li></ul>'
              + '<p><b>A taxa de aprendizado</b> multiplica a contribuição de cada árvore. Taxas menores exigem mais '
              'árvores, mas costumam dar um erro de teste melhor. O guia do scikit-learn cita a recomendação de '
              'usar uma taxa pequena, de até 0,1, com muitas árvores e parada antecipada. O exercício usa 0,5 só '
              'para convergir em poucos passos.</p>'
              + '<p><b>Parada antecipada</b> (<i>early stopping</i>). Ao contrário da floresta, árvores demais podem '
              'causar overfitting aqui. Com um conjunto de validação, o treino para quando a nota deixa de melhorar '
              'por um número definido de rodadas. É o que o laboratório desta aula faz.</p>'
              + '<p><b>O que dá velocidade.</b> O LightGBM agrupa os valores contínuos em faixas (histogramas), o que '
              'reduz os cortes a testar. Ele também cresce a árvore pela folha que mais reduz a perda, em vez de '
              'nível por nível. Com poucos dados, isso pode levar a overfitting, e o <code>max_depth</code> serve '
              'para limitar. No scikit-learn, o <code>HistGradientBoostingClassifier</code> foi inspirado nele.</p>'
              + '<p><b>Para ver em aula (opcional, em inglês):</b> <a '
              'href="https://www.youtube.com/watch?v=wr9gUr-eWdA&t=4268s" target="_blank" rel="noopener">Stanford '
              'CS229 (2018), aula 9, com Raphael Townshend</a>, no canal Stanford Online, <b>de 1:11:08 até o '
              'fim</b>: introdução ao boosting.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/decision-forests/intro-to-gbdt?hl=pt-br" '
              'target="_blank" rel="noopener">Google, “Árvores de decisão com aumento de gradiente”</a>, <a '
              'href="https://xgboost.readthedocs.io/en/stable/tutorials/model.html" target="_blank" '
              'rel="noopener">XGBoost, “Introduction to Boosted Trees”</a>, <a '
              'href="https://xgboost.readthedocs.io/en/stable/python/python_intro.html#early-stopping" '
              'target="_blank" rel="noopener">“Early Stopping”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/ensemble.html#shrinkage-via-learning-rate" '
              'target="_blank" rel="noopener">scikit-learn, “Shrinkage via learning rate”</a> e <a '
              'href="https://lightgbm.readthedocs.io/en/stable/Features.html" target="_blank" '
              'rel="noopener">LightGBM, “Features”</a>.</i></p>',
              rot='Teoria · Google, XGBoost e scikit-learn'),
        ver("como o vídeo calcula os resíduos e os soma à previsão anterior"),
        nota("As peças do boosting", [
            ("$F_0$ = média de y", "ponto de partida", "A previsão mais simples possível."),
            ("$r = y - F_{m-1}$", "resíduos", "O que falta acertar. Para o MSE, é o gradiente negativo: daí o nome."),
            (r"$F_m = F_{m-1} + \eta \cdot h_m$", "soma com taxa", "Cada árvore $h_m$ entra com um peso pequeno $\\eta$ (learning rate)."),
            ("<code>n_estimators</code>, <code>learning_rate</code>, <code>max_depth</code>", "hiperparâmetros", "Taxa menor pede mais árvores; árvores rasas (3 a 8 níveis)."),
            ("<code>early_stopping_rounds</code>", "parar a tempo", "Para quando a validação para de melhorar."),
        ], rot="Agora sim, a fórmula"),
        cod("Boosting com “tocos”", "Implemente um boosting simples para regressão: comece pela média e, a cada passo, ajuste um <b>toco</b> (árvore de uma pergunta, já pronta em <code>toco</code>) aos resíduos e some com taxa 0.5. Após 30 passos, o MSE de treino deve cair muito.",
            '''
import numpy as np

def toco(x, r):
    """Melhor árvore de uma pergunta para prever r: devolve uma função."""
    melhor = None
    for c in np.unique(x)[:-1]:
        e, d = r[x <= c].mean(), r[x > c].mean()
        erro = ((r - np.where(x <= c, e, d)) ** 2).sum()
        if melhor is None or erro < melhor[0]:
            melhor = (erro, c, e, d)
    _, c, e, d = melhor
    return lambda z: np.where(z <= c, e, d)

x = np.arange(20, dtype=float)
y = np.sin(x / 3) * 10

previsao = np.full_like(y, y.mean())
mse_inicial = ((y - previsao) ** 2).mean()

for passo in range(30):
    pass  # resíduos -> toco -> atualize a previsão

mse_final = ((y - previsao) ** 2).mean()
print(round(mse_inicial, 2), round(mse_final, 2))
''',
            [("MSE caiu para menos de 10% do inicial", "assert mse_final < mse_inicial * 0.1, f'inicial={mse_inicial:.2f}, final={mse_final:.2f}'")],
            '''
import numpy as np

def toco(x, r):
    melhor = None
    for c in np.unique(x)[:-1]:
        e, d = r[x <= c].mean(), r[x > c].mean()
        erro = ((r - np.where(x <= c, e, d)) ** 2).sum()
        if melhor is None or erro < melhor[0]:
            melhor = (erro, c, e, d)
    _, c, e, d = melhor
    return lambda z: np.where(z <= c, e, d)

x = np.arange(20, dtype=float)
y = np.sin(x / 3) * 10

previsao = np.full_like(y, y.mean())
mse_inicial = ((y - previsao) ** 2).mean()

for passo in range(30):
    residuos = y - previsao
    h = toco(x, residuos)
    previsao = previsao + 0.5 * h(x)

mse_final = ((y - previsao) ** 2).mean()
print(round(mse_inicial, 2), round(mse_final, 2))
''', ["Resíduos: <code>y - previsao</code>.", "<code>h = toco(x, residuos)</code> e <code>previsao = previsao + 0.5 * h(x)</code>."]),
        lab("XGBoost com early stopping", '''
import xgboost as xgb
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split

X, y = fetch_california_housing(return_X_y=True)
Xtr, Xva, ytr, yva = train_test_split(X, y, test_size=0.2, random_state=0)
modelo = xgb.XGBRegressor(n_estimators=2000, learning_rate=0.05, max_depth=6, early_stopping_rounds=50)
modelo.fit(Xtr, ytr, eval_set=[(Xva, yva)], verbose=200)
print("melhor número de árvores:", modelo.best_iteration)
''', corpo="<p>Rode no Colab:</p>", exps=["Troque a taxa para 0.2. O número ideal de árvores sobe ou desce?", "Compare com o LightGBM (<code>lightgbm.LGBMRegressor</code>): qual treina mais rápido?"]),
        erros([
            ("Taxa de aprendizado alta com muitas árvores.", "Overfitting rápido. Taxa baixa + early stopping."),
            ("Árvores profundas no boosting.", "Cada árvore deve ser fraca: 3 a 8 níveis."),
            ("Esquecer o conjunto de validação no early stopping.", "Sem ele, o boosting continua até decorar o treino."),
        ]),
        ponte("Boosting e redes neurais",
              "<p>Somar correções guiadas pelo gradiente é a mesma intuição do treino de redes neurais, só que aplicada a árvores em vez de pesos. Para dados tabulares, XGBoost e LightGBM são o primeiro modelo a testar, antes de qualquer rede neural.</p>"),
        quiz([
            ("O que cada nova árvore aprende no boosting?", ["Os dados originais.", "Os erros (resíduos) do conjunto até agora.", "Uma amostra aleatória."], 1, "Correções sucessivas."),
            ("Qual a diferença central para a Random Forest?", ["Boosting treina em sequência; a floresta, em paralelo.", "Boosting não usa árvores.", "Nenhuma."], 0, "Sequencial × independente."),
            ("Para que serve o early stopping?", ["Acelerar a leitura dos dados.", "Parar quando a validação deixa de melhorar.", "Reduzir o número de atributos."], 1, "Evita overfitting."),
        ]),
    ],
    ["Boosting soma árvores fracas, cada uma corrigindo o erro anterior.", "Os resíduos são o gradiente da perda: daí “gradient boosting”.", "Taxa baixa, árvores rasas e early stopping."],
    "K-Means: encontrar grupos sem rótulos.",
    livro=("ISLP", "Capítulo 8, seção 8.2.3, “Boosting”", "Quais são os três hiperparâmetros do boosting segundo o livro?"))

AULAS["K-Means e clusterização"] = aula(
    30,
    "Milhares de clientes e nenhuma etiqueta. O K-Means descobre sozinho grupos de pessoas parecidas, repetindo dois passos simples até estabilizar. É o algoritmo de agrupamento mais usado do mundo.",
    ["executar o K-Means passo a passo;", "escolher o número de grupos (k);", "interpretar os centroides."],
    ["NumPy e broadcasting; aprendizado não supervisionado."],
    [
        chute("Quantos grupos o K-Means encontra?", ["Ele descobre sozinho.", "Exatamente o k que você escolher.", "Sempre 3."], 1,
              ["Essa é a grande limitação: o k é dado por você.", "Isso! E escolher k bem é metade do trabalho.", "3 é só um exemplo comum."],
              "Use o método do cotovelo, a silhueta ou o conhecimento do negócio."),
        texto('O que o K-Means procura e quando ele falha',
              '<p>O K-Means procura um número <b>predefinido</b> de grupos em dados sem rótulo. VanderPlas resume a '
              'ideia em duas suposições: o centro de um grupo é a <b>média aritmética</b> dos seus pontos, e cada '
              'ponto está mais perto do próprio centro que dos outros.</p>'
              + '<p><b>O algoritmo.</b> Testar todas as divisões possíveis seria caro demais, porque o número delas '
              'cresce exponencialmente com a quantidade de pontos. Em vez disso, ele chuta os centros e repete duas '
              'etapas até estabilizar: atribuir cada ponto ao centro mais próximo e mover cada centro para a média '
              'dos pontos que recebeu. O nome geral desse vaivém é <b>expectation–maximization</b>.</p>'
              + '<p><b>O que está sendo minimizado.</b> É a <b>inércia</b>: a soma das distâncias ao quadrado entre '
              'cada ponto e o seu centro. Zero seria o ideal, mas o número não tem uma escala padrão: só dá para '
              'dizer que menor é melhor.</p>'
              + '<p><b>O ponto de partida importa.</b> O algoritmo sempre converge, mas pode parar numa solução ruim. '
              'Há duas defesas: rodar várias vezes e ficar com a menor inércia (<code>n_init</code>), ou espalhar '
              'bem os centros iniciais, como faz o <b>k-means++</b>, o padrão do scikit-learn.</p>'
              + '<p><b>Escolher k é com você.</b> Se pedir seis grupos onde há quatro, ele entrega seis sem reclamar. '
              'Uma ajuda é o <b>coeficiente de silhueta</b>, de −1 a 1, que compara a distância de cada ponto ao '
              'próprio grupo e ao grupo vizinho. Quanto maior, mais bem definidos os grupos; perto de 0, eles se '
              'sobrepõem.</p>'
              + py('from sklearn.cluster import KMeans\nfrom sklearn.metrics import silhouette_score\nfor k in range(2, 7):\n    grupos = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)\n    print(k, silhouette_score(X, grupos))')
              + '<p><b>Quando ele falha.</b> As fronteiras entre os grupos são sempre retas, e a inércia supõe grupos '
              'compactos e arredondados. Grupos alongados ou em formato de lua são cortados no lugar errado. Para '
              'esses casos, o livro mostra o <code>SpectralClustering</code>; para muitos dados, o '
              '<code>MiniBatchKMeans</code>, mais rápido.</p>'
              + '<p><i>Fontes: <a href="https://jakevdp.github.io/PythonDataScienceHandbook/05.11-k-means.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.11, “In '
              'Depth: k-Means Clustering”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/clustering.html#k-means" target="_blank" '
              'rel="noopener">scikit-learn, “K-means”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/clustering.html#silhouette-coefficient" '
              'target="_blank" rel="noopener">“Silhouette Coefficient”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e scikit-learn'),
        passos("Os dois passos que se repetem", [
            ("Escolha k centroides iniciais (ao acaso, ou com k-means++).", "Os “lugares” das lojas."),
            ("<b>Atribuir</b>: cada ponto vai para o centroide mais próximo.", "Distância euclidiana."),
            ("<b>Atualizar</b>: cada centroide vira a média dos seus pontos.", "A loja vai para o centro dos clientes."),
            ("Repita até as atribuições não mudarem.", "Converge em poucas iterações."),
        ]),
        cod("K-Means do zero", "Complete os dois passos dentro do laço: atribuir cada ponto ao centroide mais próximo (use broadcasting) e mover cada centroide para a média dos seus pontos.",
            '''
import numpy as np

rng = np.random.default_rng(1)
X = np.vstack([rng.normal([0, 0], 0.5, (30, 2)), rng.normal([5, 5], 0.5, (30, 2)), rng.normal([0, 5], 0.5, (30, 2))])
centros = X[[0, 30, 60]].copy()

for it in range(10):
    rotulos = np.zeros(len(X), dtype=int)   # passo 1: centroide mais próximo de cada ponto
    # passo 2: atualize centros[j] com a média dos pontos do grupo j

print(np.round(centros, 1))
''',
            [("Três grupos de 30", "assert sorted(np.bincount(rotulos).tolist()) == [30, 30, 30], f'tamanhos = {np.bincount(rotulos)}'"),
             ("Centros perto dos verdadeiros", "import numpy as np\nachados = sorted(map(tuple, np.round(centros)))\nassert achados == [(0.0, 0.0), (0.0, 5.0), (5.0, 5.0)], f'centros = {achados}'")],
            '''
import numpy as np

rng = np.random.default_rng(1)
X = np.vstack([rng.normal([0, 0], 0.5, (30, 2)), rng.normal([5, 5], 0.5, (30, 2)), rng.normal([0, 5], 0.5, (30, 2))])
centros = X[[0, 30, 60]].copy()

for it in range(10):
    dist = ((X[:, None, :] - centros[None, :, :]) ** 2).sum(axis=2)
    rotulos = dist.argmin(axis=1)
    for j in range(len(centros)):
        centros[j] = X[rotulos == j].mean(axis=0)

print(np.round(centros, 1))
''', ["Distâncias de todos para todos: <code>((X[:, None, :] - centros[None, :, :]) ** 2).sum(axis=2)</code> tem formato (90, 3).", "<code>argmin(axis=1)</code> dá o centroide mais próximo; a média por grupo usa uma máscara."]),
        nota("Escolhendo k", [
            ("Inércia", "soma das distâncias ao centroide", "Sempre cai quando k aumenta."),
            ("Método do cotovelo", "onde a queda desacelera", "O “cotovelo” do gráfico de inércia por k."),
            ("Silhueta", "coesão × separação", "De −1 a 1; quanto maior, mais bem definidos os grupos."),
            ("Negócio", "o que é útil", "5 segmentos de clientes que o marketing consegue usar valem mais que o k “ótimo”."),
        ], rot="Escolhendo k"),
        erros([
            ("Rodar sem padronizar.", "Uma coluna em reais domina uma em anos. Padronize antes."),
            ("Esperar grupos de formato estranho (anéis, meias-luas).", "K-Means acha grupos “redondos”. Para outros formatos, DBSCAN."),
            ("Confiar numa única inicialização.", "Resultados variam. Use várias (<code>n_init</code>) e k-means++."),
        ]),
        ponte("Agrupamento em IA moderna",
              "<p>Agrupar <b>embeddings</b> de textos revela os assuntos de milhares de mensagens de clientes sem ninguém ler tudo. Bancos vetoriais usam K-Means para organizar índices de busca (IVF). E a quantização de vetores começa com uma clusterização.</p>"),
        quiz([
            ("Qual é o passo de atualização do K-Means?", ["Cada ponto troca de grupo ao acaso.", "Cada centroide vira a média dos pontos do seu grupo.", "Remove os pontos distantes."], 1, "A loja vai para o centro dos clientes."),
            ("Por que padronizar antes?", ["Para convergir em 1 passo.", "Para colunas com escalas grandes não dominarem a distância.", "Não é necessário."], 1, "A distância depende da escala."),
            ("O K-Means tem dificuldade com:", ["Grupos redondos.", "Grupos de formatos alongados ou em anel.", "Dados numéricos."], 1, "Use DBSCAN."),
        ]),
    ],
    ["K-Means alterna atribuir pontos e mover centroides.", "Você escolhe k: cotovelo, silhueta e utilidade.", "Padronize e use várias inicializações."],
    "PCA: resumir muitas colunas em poucas.",
    livro=("ISLP", "Capítulo 12, seção 12.4.1, “K-Means Clustering”", "Por que o livro recomenda rodar o algoritmo várias vezes?"))

AULAS["PCA"] = aula(
    35,
    "Um dataset com 300 colunas não cabe num gráfico. O PCA encontra as poucas direções em que os dados mais variam e resume tudo nelas, muitas vezes guardando 90% da informação em 10 colunas. É a forma mais clássica de ver o invisível.",
    ["entender componentes principais como direções de maior variância;", "calcular PCA com NumPy;", "escolher quantos componentes manter."],
    ["Vetores e produto escalar (Matemática); NumPy."],
    [
        chute("Pontos alinhados quase numa reta diagonal, num gráfico 2D. Quantas dimensões bastam para descrevê-los bem?", ["2", "1", "0"], 1,
              ["A segunda direção quase não tem variação.", "Isso! A posição ao longo da reta diz quase tudo. O PCA acha essa reta.", "Os pontos não estão todos no mesmo lugar."],
              "PCA = encontrar as direções em que os dados se espalham mais."),
        texto('Trocar muitas colunas por poucas direções',
              '<p>O PCA é um método <b>não supervisionado</b> de redução de dimensionalidade. VanderPlas o compara '
              'com a regressão linear: lá, o objetivo é prever y a partir de x; aqui, é descrever a <i>relação</i> '
              'entre x e y. Para isso, ele encontra os <b>eixos principais</b> dos dados e passa a usá-los no lugar '
              'das colunas originais.</p>'
              + '<p><b>O que ele aprende.</b> Duas coisas:</p><ul><li><b>componentes:</b> as direções dos eixos, '
              'perpendiculares entre si;</li><li><b>variância explicada:</b> o quanto os dados se espalham em cada '
              'direção, ou seja, a importância de cada eixo.</li></ul>'
              + '<p><b>Como ele reduz.</b> Descarta os componentes de menor variância e projeta os dados nos que '
              'sobraram. A fração de variância cortada mede, aproximadamente, quanta informação se perdeu.</p>'
              + '<p><b>O exemplo dos dígitos.</b> Cada imagem tem 8 × 8 pixels, ou 64 colunas. Usar só oito pixels '
              'descarta quase 90% da imagem, e o dígito fica irreconhecível. Já a média somada a oito componentes '
              'do PCA recupera os traços principais, porque cada componente combina <i>todos</i> os pixels.</p>'
              + '<p><b>Quantos componentes manter?</b> Olhe a variância explicada <b>acumulada</b>. Nos dígitos, os '
              '10 primeiros guardam cerca de 75%, e são precisos uns 20 para chegar a 90%. Dois componentes perdem '
              'bastante informação, mas permitem desenhar os dados num gráfico.</p>'
              + py('from sklearn.datasets import load_digits\nfrom sklearn.decomposition import PCA\nX = load_digits().data\npca = PCA().fit(X)\nprint(pca.explained_variance_ratio_[:10].sum())   # quanto os 10 primeiros guardam')
              + '<p><b>Antes de aplicar:</b></p><ul><li><b>Centralizar é parte do método.</b> Subtrai-se a média de '
              'cada coluna antes do SVD. O scikit-learn faz isso sozinho; no exercício, é você quem '
              'faz.</li><li><b>A escala não é ajustada.</b> O <code>PCA</code> centraliza, mas não padroniza. Uma '
              'coluna em milhares domina a variância, então padronize antes quando as unidades forem '
              'diferentes.</li><li><b>Outliers atrapalham.</b> O livro avisa que o PCA é muito afetado por valores '
              'extremos.</li></ul>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/05.09-principal-component-analysis.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 5.9, “In '
              'Depth: Principal Component Analysis”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/decomposition.html#pca" target="_blank" '
              'rel="noopener">scikit-learn, “Principal component analysis (PCA)”</a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e scikit-learn'),
        nota("Os conceitos", [
            ("Centralizar", "subtrair a média", "O PCA trabalha com variações em torno do centro."),
            ("Componente principal 1", "direção de maior variância", "O componente 2 é a de maior variância perpendicular ao 1, e assim por diante."),
            ("Variância explicada", "quanto cada componente guarda", "Some até chegar a 90% ou 95%."),
            ("SVD: <code>np.linalg.svd(Xc)</code>", "o cálculo", "As linhas de <code>Vt</code> são os componentes."),
        ], rot="Agora sim, os conceitos"),
        cod("PCA com NumPy", "Complete: centralize os dados, faça o SVD, guarde em <code>comp1</code> a primeira direção principal e em <code>var_exp</code> a fração de variância de cada componente.",
            '''
import numpy as np

rng = np.random.default_rng(0)
t = rng.normal(0, 3, 200)
X = np.column_stack([t, 0.5 * t + rng.normal(0, 0.3, 200)])

comp1 = None
var_exp = None
print(comp1, var_exp)
''',
            [("Primeiro componente explica mais de 95%", "assert var_exp[0] > 0.95, f'var_exp = {var_exp}'"), ("Frações somam 1", "assert abs(sum(var_exp) - 1) < 1e-9"),
             ("Direção ≈ (0.89, 0.45)", "import numpy as np\nd = np.abs(comp1) / np.linalg.norm(comp1)\nassert np.allclose(d, [0.894, 0.447], atol=0.02), f'comp1 = {comp1}'")],
            '''
import numpy as np

rng = np.random.default_rng(0)
t = rng.normal(0, 3, 200)
X = np.column_stack([t, 0.5 * t + rng.normal(0, 0.3, 200)])

Xc = X - X.mean(axis=0)
U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
comp1 = Vt[0]
var_exp = S ** 2 / (S ** 2).sum()
print(comp1, var_exp)
''', ["<code>Xc = X - X.mean(axis=0)</code>", "<code>U, S, Vt = np.linalg.svd(Xc, full_matrices=False)</code>; variância explicada = <code>S**2 / (S**2).sum()</code>."]),
        lab("Dígitos em 2D", '''
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
import plotly.express as px

X, y = load_digits(return_X_y=True)          # 64 colunas (8x8 pixels)
Z = PCA(n_components=2).fit_transform(X)
px.scatter(x=Z[:, 0], y=Z[:, 1], color=y.astype(str)).show()
''', corpo="<p>Rode no Colab: 64 dimensões viram um mapa 2D.</p>", exps=["Quais dígitos ficam misturados? Faz sentido visualmente (1 e 7, 3 e 8)?", "Quantos componentes são precisos para 90% da variância? Use <code>PCA(0.9)</code>."]),
        erros([
            ("PCA sem padronizar colunas de escalas diferentes.", "A coluna de maior escala vira o “componente principal” por acaso."),
            ("Achar que os componentes têm significado óbvio.", "São combinações de todas as colunas; interpretar exige cuidado."),
            ("Ajustar o PCA no conjunto inteiro antes de separar.", "Ajuste só no treino e aplique no teste."),
        ]),
        ponte("Visualizando embeddings",
              "<p>Embeddings de LLMs têm centenas ou milhares de dimensões. PCA (e seus primos t-SNE e UMAP) os projetam em 2D para você ver frases parecidas agrupadas. E a ideia de “poucas direções guardam quase tudo” reaparece no LoRA, que ajusta LLMs com matrizes de posto baixo.</p>"),
        quiz([
            ("O que é o primeiro componente principal?", ["A primeira coluna do dataset.", "A direção de maior variância dos dados.", "A média dos dados."], 1, "Onde eles mais se espalham."),
            ("Por que centralizar antes do PCA?", ["Para variância ser medida em torno da média.", "Para acelerar.", "Não é necessário."], 0, "O PCA olha variações."),
            ("Como escolher quantos componentes manter?", ["Sempre 2.", "Pela variância explicada acumulada (ex.: 90%).", "Pelo número de linhas."], 1, "Ou 2 para visualizar."),
        ]),
    ],
    ["PCA acha as direções de maior variância e projeta os dados nelas.", "Centralize (e padronize) antes; calcule via SVD.", "Escolha os componentes pela variância explicada."],
    "Métricas de classificação: além da acurácia.",
    livro=("ISLP", "Capítulo 12, seção 12.2, “Principal Components Analysis”", "Como o livro interpreta os loadings no exemplo de crimes?"))
