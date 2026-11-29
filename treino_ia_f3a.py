# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 3 (Machine Learning clássico), parte 1: de "Aprendizado supervisionado" ao "PCA".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Os algoritmos aparecem em Python puro e NumPy (o que o scikit-learn faz por dentro), sem precisar instalá-lo.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


SEM_CODIGO = set()

TREINO = {
    # ------------------------------------------------------------------ Supervisionado
    "Aprendizado supervisionado vs. não supervisionado": [
        {"k": "saida", "pergunta": "Um \"modelo\" bem simples, no formato do scikit-learn. O que aparece?",
         "codigo": c('''
            class Media:
                def fit(self, X, y):
                    self.valor = sum(y) / len(y)
                    return self

                def predict(self, X):
                    return [self.valor for _ in X]

            m = Media().fit([[1], [2], [3]], [10, 20, 30])
            print(m.predict([[4], [5]]))
         '''),
         "opcoes": ["[20.0, 20.0]", "[40, 50]", "[10, 20, 30]", "AttributeError"],
         "correta": 0,
         "x": "<code>fit</code> aprende com os exemplos rotulados (aqui, só a média dos y); <code>predict</code> aplica o que aprendeu a dados novos. É o contrato de todo modelo do scikit-learn."},
        {"k": "saida", "codigo": c('''
            alvos = {"nota de 0 a 10": [7.5, 9.0, 3.2], "vai cancelar?": ["sim", "não", "não"]}
            for nome, y in alvos.items():
                tipo = "regressão" if all(isinstance(v, float) for v in y) else "classificação"
                print(nome, "->", tipo)
         '''),
         "opcoes": ["nota de 0 a 10 -> regressão\nvai cancelar? -> classificação", "nota de 0 a 10 -> classificação\nvai cancelar? -> regressão", "nota de 0 a 10 -> regressão\nvai cancelar? -> regressão", "nota de 0 a 10 -> classificação\nvai cancelar? -> classificação"],
         "correta": 0,
         "x": "O tipo do alvo decide: número contínuo é regressão; categoria (sim/não, classes) é classificação."},
        {"k": "saida", "pergunta": "Sem nenhum rótulo, cada gasto vai para o centro mais próximo. O que aparece?",
         "codigo": c('''
            gastos = [12, 15, 210, 14, 190, 205]
            centros = [12, 210]
            grupos = [min(range(2), key=lambda k: abs(g - centros[k])) for g in gastos]
            print(grupos)
         '''),
         "opcoes": ["[0, 0, 1, 0, 1, 1]", "[0, 1, 0, 1, 0, 1]", "[1, 1, 0, 1, 0, 0]", "[0, 0, 0, 0, 1, 1]"],
         "correta": 0,
         "x": "Não supervisionado: ninguém disse quem é \"pequeno\" ou \"grande\". O algoritmo encontra a estrutura pela distância. É o passo central do K-Means."},
        {"k": "lacuna", "pergunta": "Complete o baseline de classificação: prever sempre a classe mais comum do treino.",
         "codigo": c('''
            from collections import Counter
            y_treino = ["não", "sim", "não", "não"]
            mais_comum = Counter(y_treino).____(1)[0][0]
            print(mais_comum)
         '''),
         "opcoes": ["most_common", "max", "count", "keys"], "correta": 0, "saida": "não",
         "x": "Antes de qualquer modelo, um baseline ingênuo mostra o mínimo a superar. Um classificador que só chuta \"não\" já acerta 75% aqui."},
        {"k": "lacuna", "pergunta": "Complete para o <code>fit</code> devolver o próprio modelo e permitir encadear <code>.fit(...).predict(...)</code>.",
         "codigo": c('''
            class Media:
                def fit(self, X, y):
                    self.valor = sum(y) / len(y)
                    return ____

                def predict(self, X):
                    return [self.valor for _ in X]

            print(Media().fit([[1], [2]], [4, 6]).predict([[9]]))
         '''),
         "opcoes": ["self", "None", "y", "self.valor"], "correta": 0, "saida": "[5.0]",
         "x": "No scikit-learn, <code>fit</code> devolve <code>self</code>, o modelo treinado. Por isso <code>modelo.fit(X, y).predict(X_novo)</code> funciona."},
        {"k": "erro", "codigo": c('''
            class Media:
                def fit(self, X, y):
                    self.valor = sum(y) / len(y)
                    return self

                def predict(self, X):
                    return [self.valor for _ in X]

            m = Media()
            print(m.predict([[4]]))
         '''),
         "linha": 9, "correcao": "m = Media().fit([[1], [2]], [10, 30])", "saida": "[20.0]",
         "x": "Prever antes de treinar: o atributo <code>valor</code> ainda não existe (<code>AttributeError</code>). No scikit-learn, o erro equivalente é <code>NotFittedError</code>."},
        {"k": "erro", "codigo": c('''
            class Media:
                def fit(self, X, y):
                    self.valor = sum(y) / len(y)
                    return self

                def predict(self, X):
                    return [self.valor for _ in X]

            m = Media().fit([10, 30], [[1], [2]])
            print(m.predict([[4]]))
         '''),
         "linha": 9, "correcao": "m = Media().fit([[1], [2]], [10, 30])", "saida": "[20.0]",
         "x": "A ordem é <code>fit(X, y)</code>: primeiro os atributos, depois o alvo. Trocados, a soma tenta somar listas com números: <code>TypeError</code>."},
        {"k": "conceito", "pergunta": "Prever em quantos dias um cliente vai voltar à loja é um problema de:",
         "opcoes": ["Regressão supervisionada", "Classificação supervisionada", "Agrupamento não supervisionado", "Não é problema de ML"],
         "correta": 0,
         "x": "O alvo é um número (dias) e há exemplos passados com a resposta: regressão supervisionada."},
        {"k": "conceito", "pergunta": "Você quer separar clientes em perfis, mas não tem nenhum rótulo de perfil. Que tipo de aprendizado usar?",
         "opcoes": ["Não supervisionado (clusterização)", "Regressão", "Classificação", "Nenhum: sem rótulo não há ML"],
         "correta": 0,
         "x": "Sem rótulos, o algoritmo procura grupos parecidos sozinho. Depois, você olha os grupos e dá nome a eles."},
        {"k": "conceito", "pergunta": "Detectar se um e-mail é spam, com milhares de e-mails já marcados, é:",
         "opcoes": ["Classificação supervisionada", "Regressão supervisionada", "Clusterização", "Redução de dimensionalidade"],
         "correta": 0,
         "x": "Há exemplos com a resposta (spam / não spam) e o alvo é uma categoria: classificação supervisionada."},
    ],

    # ------------------------------------------------------------------ Divisão dos dados
    "Treino, validação e teste": [
        {"k": "saida", "codigo": c('''
            n = 1000
            n_teste = int(n * 0.2)
            n_valid = int((n - n_teste) * 0.25)
            print(n - n_teste - n_valid, n_valid, n_teste)
         '''),
         "opcoes": ["600 200 200", "800 200 0", "700 100 200", "600 250 150"],
         "correta": 0,
         "x": "Primeiro separa o teste (20%); do resto, 25% vira validação. Fica 60/20/20: treino ensina, validação escolhe, teste avalia uma vez."},
        {"k": "saida", "codigo": c('''
            import random
            dados = list(range(10))
            random.Random(0).shuffle(dados)
            treino, teste = dados[:8], dados[8:]
            print(len(treino), len(teste), set(treino) & set(teste))
         '''),
         "opcoes": ["8 2 set()", "8 2 {0}", "10 2 set()", "8 8 set()"],
         "correta": 0,
         "x": "Embaralhar e cortar: nenhum exemplo aparece dos dois lados. A semente fixa garante a mesma divisão sempre."},
        {"k": "saida", "pergunta": "10% dos exemplos são \"sim\", todos no começo da lista. O que acontece ao cortar sem embaralhar?",
         "codigo": c('''
            y = ["sim"] * 10 + ["não"] * 90
            treino = y[:80]
            print(treino.count("sim"), y[80:].count("sim"))
         '''),
         "opcoes": ["10 0", "8 2", "5 5", "0 10"],
         "correta": 0,
         "x": "O teste ficou sem nenhum \"sim\": não dá para medir o que importa. Embaralhe e estratifique (<code>stratify=y</code>) para manter a proporção nos dois lados."},
        {"k": "saida", "codigo": c('''
            treino_clientes = {"ana", "bia", "caio"}
            teste_clientes = {"caio", "duda"}
            print(treino_clientes & teste_clientes)
         '''),
         "opcoes": ["{'caio'}", "set()", "{'ana', 'bia', 'caio', 'duda'}", "{'duda'}"],
         "correta": 0,
         "x": "Com várias linhas por cliente, separar linha a linha deixa o mesmo cliente nos dois lados: o modelo \"reconhece\" a pessoa e a nota infla. Separe por cliente (divisão agrupada)."},
        {"k": "lacuna", "pergunta": "Complete para o teste ficar com o que sobrou depois do corte.",
         "codigo": c('''
            dados = list(range(100))
            corte = int(len(dados) * 0.8)
            treino, teste = dados[:corte], dados[____]
            print(len(treino), len(teste))
         '''),
         "opcoes": ["corte:", ":corte", "corte", "-corte:"], "correta": 0, "saida": "80 20",
         "x": "<code>[:corte]</code> vai do início até antes do corte; <code>[corte:]</code> vai do corte até o fim. Juntos cobrem tudo, sem repetir."},
        {"k": "lacuna", "pergunta": "Complete a separação estratificada à mão: o teste deve manter os 10% de \"sim\".",
         "codigo": c('''
            y = ["sim"] * 10 + ["não"] * 90
            sim = [v for v in y if v == "sim"]
            nao = [v for v in y if v == "não"]
            teste = sim[:2] + nao[:____]
            print(len(teste), teste.count("sim") / len(teste))
         '''),
         "opcoes": ["18", "20", "2", "10"], "correta": 0, "saida": "20 0.1",
         "x": "Estratificar é sortear dentro de cada classe na mesma proporção: 2 \"sim\" e 18 \"não\" mantêm os 10%. É o que <code>train_test_split(..., stratify=y)</code> faz."},
        {"k": "erro", "pergunta": "Treino e teste não podem ter exemplos em comum. Em qual linha está o erro?",
         "codigo": c('''
            dados = list(range(10))
            treino = dados[:8]
            teste = dados[7:]
            print(len(set(treino) & set(teste)))
         '''),
         "linha": 3, "correcao": "teste = dados[8:]", "saida": "0",
         "x": "Com <code>[7:]</code>, o exemplo 7 está nos dois lados. Qualquer sobreposição faz o teste deixar de ser uma prova honesta."},
        {"k": "erro", "pergunta": "Numa série temporal, o teste precisa vir depois de todo o treino. Em qual linha está o erro?",
         "codigo": c('''
            dias = list(range(1, 31))
            treino = dias[:24]
            teste = dias[20:]
            print(min(teste) > max(treino))
         '''),
         "linha": 3, "correcao": "teste = dias[24:]", "saida": "True",
         "x": "No tempo, o teste é o futuro: começa depois do último dia de treino. Misturar dias deixa o modelo \"ver\" o período que deveria prever."},
        {"k": "conceito", "pergunta": "Você treinou 30 modelos e escolheu o melhor olhando a nota no conjunto de teste. Qual é o problema?",
         "opcoes": ["O teste virou parte da escolha, e a nota fica otimista. Escolha pela validação e use o teste uma vez, no fim", "Nenhum: é para isso que o teste serve", "30 modelos é pouco", "O teste deveria ser maior que o treino"],
         "correta": 0,
         "x": "Cada decisão tomada olhando o teste vaza um pouco dele para o modelo. Treino ensina, validação escolhe, teste avalia uma única vez."},
        {"k": "conceito", "pergunta": "O dataset tem várias consultas de cada paciente. Como separar treino e teste?",
         "opcoes": ["Por paciente: todas as consultas de uma pessoa ficam do mesmo lado (divisão agrupada)", "Linha a linha, aleatoriamente", "Pelas primeiras e últimas linhas do arquivo", "Pela idade dos pacientes"],
         "correta": 0,
         "x": "Se a mesma pessoa aparece nos dois lados, o modelo aprende a reconhecê-la e a nota não vale para pacientes novos. No scikit-learn: <code>GroupKFold</code> / <code>GroupShuffleSplit</code>."},
    ],

    # ------------------------------------------------------------------ Overfitting
    "Overfitting e underfitting": [
        {"k": "saida", "codigo": c('''
            def diagnostico(erro_treino, erro_valid):
                if erro_treino > 0.3:
                    return "underfitting"
                if erro_valid - erro_treino > 0.1:
                    return "overfitting"
                return "ok"

            print(diagnostico(0.40, 0.42), diagnostico(0.02, 0.30), diagnostico(0.10, 0.12))
         '''),
         "opcoes": ["underfitting overfitting ok", "overfitting underfitting ok", "underfitting ok overfitting", "ok overfitting underfitting"],
         "correta": 0,
         "x": "Ruim no treino: underfitting (o modelo nem aprendeu). Ótimo no treino e ruim na validação: overfitting (decorou). Parecidos e baixos: ok."},
        {"k": "saida", "pergunta": "Um polinômio de grau 3 ajustado a 4 pontos. Qual o maior erro no próprio treino?",
         "codigo": c('''
            import numpy as np
            x = np.array([0, 1, 2, 3])
            y = np.array([1.0, 2.9, 5.2, 6.8])
            coef = np.polyfit(x, y, 3)
            print(round(float(np.abs(np.polyval(coef, x) - y).max()), 6))
         '''),
         "opcoes": ["0.0", "0.5", "1.2", "6.8"],
         "correta": 0,
         "x": "Com tantos parâmetros quanto pontos, a curva passa exatamente por todos: erro zero no treino. Isso é decorar, inclusive o ruído; em dados novos, ela tende a errar muito."},
        {"k": "saida", "pergunta": "Um \"modelo\" que só decora a tabela de treino. Quais são as acurácias?",
         "codigo": c('''
            treino = {"a": 1, "b": 0, "c": 1}

            def prever(x):
                return treino.get(x, 0)

            acc_treino = sum(prever(x) == y for x, y in treino.items()) / len(treino)
            teste = {"d": 1, "e": 1}
            acc_teste = sum(prever(x) == y for x, y in teste.items()) / len(teste)
            print(acc_treino, acc_teste)
         '''),
         "opcoes": ["1.0 0.0", "1.0 1.0", "0.67 0.5", "0.0 1.0"],
         "correta": 0,
         "x": "O caso extremo de overfitting: perfeito no que viu, inútil no resto. Por isso a nota que importa é a da validação."},
        {"k": "saida", "pergunta": "Perda na validação a cada época. Em qual época o modelo esteve melhor?",
         "codigo": c('''
            valid = [0.9, 0.7, 0.6, 0.62, 0.7, 0.8]
            melhor = valid.index(min(valid))
            print(melhor + 1)
         '''),
         "opcoes": ["3", "6", "1", "4"],
         "correta": 0,
         "x": "Depois da 3ª época, a validação piora: o modelo começou a decorar. O early stopping para ali e guarda essa versão."},
        {"k": "lacuna", "pergunta": "Complete para escolher a profundidade da árvore com o menor erro na validação.",
         "codigo": c('''
            erros_valid = {1: 0.35, 3: 0.21, 10: 0.28, 30: 0.40}
            melhor = ____(erros_valid, key=erros_valid.get)
            print(melhor)
         '''),
         "opcoes": ["min", "max", "sorted", "len"], "correta": 0, "saida": "3",
         "x": "Profundidade 1 é simples demais (underfitting); 30 decora (overfitting). O ponto bom fica no meio, e quem mostra isso é a validação."},
        {"k": "lacuna", "pergunta": "Complete o cálculo da distância entre treino e validação (o \"gap\").",
         "codigo": c('''
            treino, valid = 0.99, 0.71
            gap = treino ____ valid
            print(round(gap, 2))
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "0.28",
         "x": "99% no treino e 71% na validação: 28 pontos de diferença é sinal claro de overfitting."},
        {"k": "erro", "pergunta": "Com 2% de erro no treino e 30% na validação, a função deveria dizer \"overfitting\". Em qual linha está o erro?",
         "codigo": c('''
            def diagnostico(erro_treino, erro_valid):
                if erro_treino > 0.3:
                    return "underfitting"
                if erro_treino - erro_valid > 0.1:
                    return "overfitting"
                return "ok"

            print(diagnostico(0.02, 0.30))
         '''),
         "linha": 4, "correcao": "    if erro_valid - erro_treino > 0.1:", "saida": "overfitting",
         "x": "Overfitting é a validação muito pior que o treino: <code>erro_valid − erro_treino</code> grande. Com a conta invertida, dá negativo e o problema passa despercebido."},
        {"k": "erro", "codigo": c('''
            valid = [0.9, 0.7, 0.6, 0.62, 0.7]
            melhor = valid.index(max(valid))
            print("melhor época:", melhor + 1)
         '''),
         "linha": 2, "correcao": "melhor = valid.index(min(valid))", "saida": "melhor época: 3",
         "x": "Perda é erro: quanto menor, melhor. Com <code>max</code>, o código escolhe a pior época."},
        {"k": "conceito", "pergunta": "Erro de 1% no treino e de 25% na validação. Qual ação ajuda?",
         "opcoes": ["Mais dados, regularização ou um modelo mais simples", "Um modelo ainda maior", "Treinar por mais épocas", "Avaliar no treino em vez da validação"],
         "correta": 0,
         "x": "É overfitting: o modelo tem liberdade demais para o tanto de dados. Mais dados, regularização, early stopping ou menos complexidade reduzem a variância."},
        {"k": "conceito", "pergunta": "Erro alto no treino e na validação, e parecidos. O que tentar?",
         "opcoes": ["Um modelo mais complexo ou atributos melhores (é underfitting)", "Mais regularização", "Menos dados", "Parar o treino mais cedo"],
         "correta": 0,
         "x": "O modelo não consegue nem aprender o treino: falta capacidade ou informação. Regularizar mais só pioraria."},
    ],

    # ------------------------------------------------------------------ Validação cruzada
    "Validação cruzada": [
        {"k": "saida", "pergunta": "10 exemplos em 5 partes. Quais índices validam na 3ª rodada (f = 2)?",
         "codigo": c('''
            n, k = 10, 5
            tamanho = n // k
            for f in range(k):
                valid = list(range(f * tamanho, (f + 1) * tamanho))
                if f == 2:
                    print(valid)
         '''),
         "opcoes": ["[4, 5]", "[2, 3]", "[6, 7]", "[2]"],
         "correta": 0,
         "x": "No k-fold, os dados viram k partes; em cada rodada, uma parte valida e as outras treinam."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([0.80, 0.84, 0.82, 0.78, 0.86])
            print(round(notas.mean(), 3), round(notas.std(), 3))
         '''),
         "opcoes": ["0.82 0.028", "0.86 0.0", "0.82 0.08", "4.1 0.028"],
         "correta": 0,
         "x": "Reporte a média e o desvio das k notas: \"0,82 ± 0,03\". O desvio mostra o quanto a nota depende de quais dados caíram em cada parte."},
        {"k": "saida", "pergunta": "Quantas vezes cada exemplo serve de validação num 3-fold?",
         "codigo": c('''
            n, k = 9, 3
            vezes = [0] * n
            for f in range(k):
                for i in range(f * 3, f * 3 + 3):
                    vezes[i] += 1
            print(vezes)
         '''),
         "opcoes": ["[1, 1, 1, 1, 1, 1, 1, 1, 1]", "[3, 3, 3, 3, 3, 3, 3, 3, 3]", "[1, 0, 0, 1, 0, 0, 1, 0, 0]", "[0, 0, 0, 0, 0, 0, 0, 0, 0]"],
         "correta": 0,
         "x": "Cada exemplo valida exatamente uma vez e treina nas outras k − 1. Todos os dados são aproveitados para as duas coisas."},
        {"k": "saida", "pergunta": "Duas formas de calcular a média para padronizar. O que aparece?",
         "codigo": c('''
            import numpy as np
            treino = np.array([1.0, 2.0, 3.0])
            valid = np.array([10.0])
            media_errada = np.concatenate([treino, valid]).mean()
            media_certa = treino.mean()
            print(media_errada, media_certa)
         '''),
         "opcoes": ["4.0 2.0", "2.0 4.0", "4.0 4.0", "2.0 2.0"],
         "correta": 0,
         "x": "Calcular o pré-processamento com a validação junto vaza informação dela para o treino. Dentro de um pipeline, o escalonador aprende só com a parte de treino de cada rodada."},
        {"k": "lacuna", "pergunta": "Complete para mostrar o resultado no formato média ± desvio.",
         "codigo": c('''
            import numpy as np
            notas = np.array([0.80, 0.84, 0.82, 0.78, 0.86])
            print(f"{notas.mean():.2f} ± {notas.____():.2f}")
         '''),
         "opcoes": ["std", "mean", "max", "min"], "correta": 0, "saida": "0.82 ± 0.03",
         "x": "Média sozinha esconde a incerteza. Dois modelos com 0,82 ± 0,01 e 0,82 ± 0,08 não são igualmente confiáveis."},
        {"k": "lacuna", "pergunta": "Complete para o treino ficar com tudo que não está na validação desta rodada.",
         "codigo": c('''
            dados = list(range(10))
            k, f = 5, 1
            valid = dados[f * 2:(f + 1) * 2]
            treino = [d for d in dados if d ____ valid]
            print(valid, len(treino))
         '''),
         "opcoes": ["not in", "in", "==", "is"], "correta": 0, "saida": "[2, 3] 8",
         "x": "Em cada rodada, treino e validação são complementares: juntos são o dataset todo, sem sobreposição."},
        {"k": "erro", "pergunta": "Em cada rodada, o treino deveria ter 8 exemplos. Em qual linha está o erro?",
         "codigo": c('''
            dados = list(range(10))
            for f in range(5):
                valid = dados[f * 2:(f + 1) * 2]
                treino = dados[:]
                print(len(treino), end=" ")
         '''),
         "linha": 4, "correcao": "    treino = [d for d in dados if d not in valid]", "saida": "8 8 8 8 8",
         "x": "O treino incluía a própria validação: o modelo seria avaliado em exemplos que já viu, e a nota sairia inflada."},
        {"k": "erro", "pergunta": "O resultado da validação cruzada deveria ser a média das notas. Em qual linha está o erro?",
         "codigo": c('''
            notas = [0.80, 0.84, 0.82, 0.78, 0.86]
            resultado = max(notas)
            print(f"Validação cruzada: {resultado:.2f}")
         '''),
         "linha": 2, "correcao": "resultado = sum(notas) / len(notas)", "saida": "Validação cruzada: 0.82",
         "x": "Reportar a melhor rodada é escolher a sorte. O resultado honesto é a média (com o desvio ao lado)."},
        {"k": "conceito", "pergunta": "Qual variante da validação cruzada usar em cada caso?",
         "opcoes": ["Estratificada para classes desbalanceadas, agrupada para várias linhas por entidade e temporal para séries", "Sempre a mesma k-fold aleatória", "Temporal para tudo", "Estratificada só para regressão"],
         "correta": 0,
         "x": "No scikit-learn: <code>StratifiedKFold</code>, <code>GroupKFold</code> e <code>TimeSeriesSplit</code>. A variante certa evita notas otimistas."},
        {"k": "conceito", "pergunta": "Por que reportar a média e o desvio padrão das k notas, e não uma nota só?",
         "opcoes": ["A média estima o desempenho e o desvio mostra o quanto ele varia com os dados; uma nota só pode ser sorte", "Porque o scikit-learn exige", "Para o número ficar maior", "Não faz diferença"],
         "correta": 0,
         "x": "Uma única divisão pode cair num teste fácil ou difícil. Com k rodadas, você vê o centro e a variação."},
    ],

    # ------------------------------------------------------------------ Atributos
    "Engenharia de atributos (feature engineering)": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            d = pd.to_datetime(pd.Series(["2025-11-28", "2025-11-29"]))
            print(d.dt.dayofweek.tolist(), (d.dt.dayofweek >= 5).tolist())
         '''),
         "opcoes": ["[4, 5] [False, True]", "[5, 6] [True, True]", "[28, 29] [False, False]", "[4, 5] [True, False]"],
         "correta": 0,
         "x": "Uma data vira vários atributos: dia da semana (segunda = 0), fim de semana, mês, feriado… O modelo não entende \"2025-11-29\", mas entende \"é sábado\"."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"gasto": [300, 50], "visitas": [10, 5]})
            df["gasto_por_visita"] = df["gasto"] / df["visitas"]
            print(df["gasto_por_visita"].tolist())
         '''),
         "opcoes": ["[30.0, 10.0]", "[3000, 250]", "[310, 55]", "[0.03, 0.1]"],
         "correta": 0,
         "x": "Razões entre colunas capturam relações que o modelo teria dificuldade de achar sozinho: gasto por visita diz mais que gasto e visitas separados."},
        {"k": "saida", "codigo": c('''
            from datetime import date
            ultima_compra = {"ana": date(2025, 11, 1), "bia": date(2025, 9, 15)}
            hoje = date(2025, 11, 28)
            print({k: (hoje - v).days for k, v in ultima_compra.items()})
         '''),
         "opcoes": ["{'ana': 27, 'bia': 74}", "{'ana': 1, 'bia': 15}", "{'ana': 27, 'bia': 73}", "{'ana': -27, 'bia': -74}"],
         "correta": 0,
         "x": "\"Dias desde a última compra\" (recência) é um dos atributos mais fortes para prever cancelamento e recompra."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            compras = pd.DataFrame({"cliente": ["a", "a", "b"], "valor": [10, 30, 5]})
            agg = compras.groupby("cliente")["valor"].agg(["count", "mean"])
            print(agg.loc["a"].tolist())
         '''),
         "opcoes": ["[2.0, 20.0]", "[40, 20]", "[2, 40]", "[1.0, 10.0]"],
         "correta": 0,
         "x": "Agregações transformam o histórico (várias linhas por cliente) em atributos de uma linha só: quantas compras e o valor médio."},
        {"k": "lacuna", "pergunta": "Renda varia de mil a cem mil. Complete para comprimir a escala (cada \"vezes 10\" vira +1).",
         "codigo": c('''
            import numpy as np
            renda = np.array([1000, 10000, 100000])
            print(np.____(renda))
         '''),
         "opcoes": ["log10", "log", "sqrt", "exp"], "correta": 0, "saida": "[3. 4. 5.]",
         "x": "O log aproxima valores muito espalhados e reduz o peso dos extremos. Em dados com zero, use <code>np.log1p</code>."},
        {"k": "lacuna", "pergunta": "Complete para criar o atributo \"tamanho do comentário\".",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["ótimo", "não gostei do produto"])
            print(s.str.____().tolist())
         '''),
         "opcoes": ["len", "count", "split", "size"], "correta": 0, "saida": "[5, 21]",
         "x": "Atributos simples de texto (tamanho, número de palavras, se tem \"!\") já ajudam muitos modelos, antes de partir para embeddings."},
        {"k": "erro", "pergunta": "Para prever cancelamento, só podem ficar colunas conhecidas antes do fato. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cliente": ["a", "b"], "cancelou": [1, 0], "dias_ate_cancelar": [12, None]})
            X = df.drop(columns=["cancelou"])
            print(X.columns.tolist())
         '''),
         "linha": 3, "correcao": 'X = df.drop(columns=["cancelou", "dias_ate_cancelar"])', "saida": "['cliente']",
         "x": "\"Dias até cancelar\" só existe para quem já cancelou: é a resposta disfarçada. Com ela, o modelo vai \"bem\" no teste e falha no mundo real."},
        {"k": "erro", "pergunta": "Visitas iguais a zero devem virar ausentes, e não infinito. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"gasto": [300, 50], "visitas": [10, 0]})
            df["por_visita"] = df["gasto"] / df["visitas"]
            print(df["por_visita"].tolist())
         '''),
         "linha": 3, "correcao": 'df["por_visita"] = df["gasto"] / df["visitas"].replace(0, float("nan"))', "saida": "[30.0, nan]",
         "x": "No pandas, dividir por zero dá <code>inf</code>, sem erro, e o infinito quebra a maioria dos modelos. Trate o zero antes."},
        {"k": "conceito", "pergunta": "Para prever atrasos de entrega, qual atributo traduz melhor o conhecimento do negócio?",
         "opcoes": ["Distância entre o depósito e o endereço do cliente", "O número da linha na planilha", "O id do pedido", "A cor da embalagem"],
         "correta": 0,
         "x": "As melhores ideias vêm de entender o problema: quem conhece logística sabe que distância, região e dia da semana pesam."},
        {"k": "conceito", "pergunta": "Ao prever se um empréstimo vai atrasar, qual coluna NÃO pode ser usada?",
         "opcoes": ["Número de cobranças enviadas depois do vencimento", "Renda declarada no pedido", "Valor do empréstimo", "Tempo de conta no banco"],
         "correta": 0,
         "x": "As cobranças só existem depois do atraso: é vazamento. Pergunte sempre: essa informação existiria no momento da previsão?"},
    ],

    # ------------------------------------------------------------------ Regressão linear
    "Regressão linear": [
        {"k": "saida", "codigo": c('''
            w, b = 2.5, 10
            for x in [0, 4]:
                print(w * x + b)
         '''),
         "opcoes": ["10.0\n20.0", "10\n20", "0\n10.0", "12.5\n22.5"],
         "correta": 0,
         "x": "<code>b</code> é o valor previsto quando x = 0; <code>w</code> é quanto o y sobe a cada unidade de x: 4 × 2,5 = 10 a mais."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            y = np.array([3.0, 5.0, 7.0])
            y_hat = np.array([2.0, 5.0, 9.0])
            print(np.mean((y - y_hat) ** 2))
         '''),
         "opcoes": ["1.6666666666666667", "1.0", "5.0", "0.0"],
         "correta": 0,
         "x": "MSE: média dos erros ao quadrado, (1 + 0 + 4) / 3. O quadrado pune mais os erros grandes e não deixa erros positivos e negativos se anularem."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([1, 2, 3, 4])
            y = np.array([3, 5, 7, 9])
            w, b = np.polyfit(x, y, 1)
            print(round(w, 2), round(b, 2))
         '''),
         "opcoes": ["2.0 1.0", "1.0 2.0", "2.0 0.0", "3.0 1.0"],
         "correta": 0,
         "x": "Os pontos seguem y = 2x + 1 exatamente. A fórmula fechada (mínimos quadrados) acha w e b de uma vez."},
        {"k": "saida", "pergunta": "Dois passos de gradiente descendente num exemplo com x = 2 e y = 10. Quanto vale w?",
         "codigo": c('''
            x, y = 2.0, 10.0
            w, lr = 1.0, 0.1
            for _ in range(2):
                grad = 2 * (w * x - y) * x
                w -= lr * grad
            print(round(w, 2))
         '''),
         "opcoes": ["4.84", "5.0", "4.2", "1.0"],
         "correta": 0,
         "x": "Cada passo anda contra o gradiente: w vai de 1 para 4,2 e depois para 4,84, aproximando-se de 5 (porque 5 × 2 = 10)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            y = np.array([2.0, 4.0, 6.0])
            y_hat = np.array([2.5, 4.0, 5.5])
            r2 = 1 - ((y - y_hat) ** 2).sum() / ((y - y.mean()) ** 2).sum()
            print(round(r2, 4))
         '''),
         "opcoes": ["0.9375", "0.5", "1.0", "0.0625"],
         "correta": 0,
         "x": "R² compara o erro do modelo com o erro de prever sempre a média: 1 − 0,5/8. O modelo explica cerca de 94% da variação de y."},
        {"k": "lacuna", "pergunta": "Complete o passo do gradiente descendente (andar contra o gradiente).",
         "codigo": c('''
            w, x, y, lr = 0.0, 1.0, 3.0, 0.5
            grad = 2 * (w * x - y) * x
            w = w ____ lr * grad
            print(w)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "3.0",
         "x": "O gradiente aponta para onde a perda cresce; subtrair faz descer. Aqui, um passo já leva w ao valor ideal (3)."},
        {"k": "lacuna", "pergunta": "Complete o MSE.",
         "codigo": c('''
            erros = [1, -2, 3]
            mse = sum(e ____ 2 for e in erros) / len(erros)
            print(round(mse, 2))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "4.67",
         "x": "Média dos quadrados: (1 + 4 + 9) / 3. Sem o quadrado, o −2 cancelaria parte dos outros erros."},
        {"k": "erro", "codigo": c('''
            w, b = 3.0, 5.0

            def prever(x):
                return w * x

            print(prever(2))
         '''),
         "linha": 4, "correcao": "    return w * x + b", "saida": "11.0",
         "x": "Sem o intercepto, a reta é obrigada a passar pela origem. A previsão é <code>w · x + b</code>."},
        {"k": "erro", "pergunta": "O MSE deveria dar 1.0, mas dá 0.0. Em qual linha está o erro?",
         "codigo": c('''
            y = [3.0, 5.0]
            y_hat = [4.0, 4.0]
            mse = sum(a - b for a, b in zip(y, y_hat)) / len(y)
            print(mse)
         '''),
         "linha": 3, "correcao": "mse = sum((a - b) ** 2 for a, b in zip(y, y_hat)) / len(y)", "saida": "1.0",
         "x": "Os erros −1 e +1 se anulam: média zero, como se o modelo fosse perfeito. Por isso o MSE eleva ao quadrado."},
        {"k": "conceito", "pergunta": "Num modelo preço = w · área + b, o que w = 3.000 significa?",
         "opcoes": ["Cada m² a mais soma 3.000 ao preço previsto, com o resto igual", "Todo imóvel custa 3.000", "O preço de um imóvel sem área", "3.000 imóveis no dataset"],
         "correta": 0,
         "x": "Coeficientes lineares são interpretáveis: efeito por unidade do atributo. O <code>b</code> é o preço previsto com área zero (muitas vezes sem sentido prático)."},
    ],

    # ------------------------------------------------------------------ Regressão logística
    "Regressão logística": [
        {"k": "saida", "codigo": c('''
            import math

            def sigmoide(z):
                return 1 / (1 + math.exp(-z))

            print(sigmoide(0), round(sigmoide(4), 3), round(sigmoide(-4), 3))
         '''),
         "opcoes": ["0.5 0.982 0.018", "0 1 -1", "0.5 4.0 -4.0", "1.0 0.982 0.018"],
         "correta": 0,
         "x": "A sigmoide espreme qualquer número entre 0 e 1: escore 0 vira 50%; escores grandes se aproximam de 1, e negativos, de 0."},
        {"k": "saida", "pergunta": "Modelo com w = 2 e b = −10, prevendo se o aluno passa pelas horas de estudo. O que aparece?",
         "codigo": c('''
            import math
            w, b = 2.0, -10.0
            for horas in [4, 5, 6]:
                p = 1 / (1 + math.exp(-(w * horas + b)))
                print(horas, round(p, 2), "passa" if p >= 0.5 else "não passa")
         '''),
         "opcoes": ["4 0.12 não passa\n5 0.5 passa\n6 0.88 passa", "4 0.12 não passa\n5 0.5 não passa\n6 0.88 passa", "4 -2 não passa\n5 0 passa\n6 2 passa", "4 0.88 passa\n5 0.5 passa\n6 0.12 não passa"],
         "correta": 0,
         "x": "A fronteira fica onde w·x + b = 0, ou seja, em 5 horas. Ali a chance é 50%; com o limiar 0,5, 5 horas já conta como \"passa\"."},
        {"k": "saida", "codigo": c('''
            probs = [0.2, 0.45, 0.6, 0.9]
            for limiar in [0.5, 0.3]:
                print(limiar, sum(p >= limiar for p in probs))
         '''),
         "opcoes": ["0.5 2\n0.3 3", "0.5 3\n0.3 2", "0.5 2\n0.3 2", "0.5 1\n0.3 4"],
         "correta": 0,
         "x": "Baixar o limiar aumenta os positivos: pega mais casos reais (recall) e aceita mais alarmes falsos. O modelo é o mesmo; muda só a decisão."},
        {"k": "saida", "codigo": c('''
            import math
            p, y = 0.9, 1
            perda = -(y * math.log(p) + (1 - y) * math.log(1 - p))
            print(round(perda, 3))
         '''),
         "opcoes": ["0.105", "0.9", "2.303", "0.1"],
         "correta": 0,
         "x": "A entropia cruzada (log loss) é pequena quando o modelo dá alta probabilidade à classe certa. Com p = 0,1 para a classe certa, seria 2,303."},
        {"k": "lacuna", "pergunta": "Complete a sigmoide.",
         "codigo": c('''
            import math

            def sigmoide(z):
                return 1 / (1 + math.exp(____))

            print(round(sigmoide(2), 3))
         '''),
         "opcoes": ["-z", "z", "-1 / z", "z ** 2"], "correta": 0, "saida": "0.881",
         "x": "σ(z) = 1 / (1 + e^(−z)). Com o sinal trocado, a curva fica espelhada: escores altos virariam probabilidades baixas."},
        {"k": "lacuna", "pergunta": "Num detector de fraude, a regra é alertar a partir de 30%. Complete a comparação.",
         "codigo": c('''
            p = 0.7
            decisao = "fraude" if p ____ 0.3 else "ok"
            print(decisao)
         '''),
         "opcoes": [">=", "<", "==", "<="], "correta": 0, "saida": "fraude",
         "x": "Quando deixar passar um caso positivo custa caro, o limiar desce: mais alertas, menos fraudes escapando."},
        {"k": "erro", "codigo": c('''
            import math

            def sigmoide(z):
                return 1 / (1 + math.exp(z))

            print(sigmoide(10) > 0.99)
         '''),
         "linha": 4, "correcao": "    return 1 / (1 + math.exp(-z))", "saida": "True",
         "x": "Sem o sinal de menos, a sigmoide fica invertida: um escore alto dá probabilidade perto de zero."},
        {"k": "erro", "pergunta": "A função deveria devolver uma probabilidade (entre 0 e 1). Em qual linha está o erro?",
         "codigo": c('''
            import math
            w, b = 0.5, -3

            def prob(x):
                return w * x + b

            print(round(prob(10), 3))
         '''),
         "linha": 5, "correcao": "    return 1 / (1 + math.exp(-(w * x + b)))", "saida": "0.881",
         "x": "<code>w·x + b</code> é só o escore (pode ser 2, −50…). A regressão logística passa o escore pela sigmoide para virar probabilidade."},
        {"k": "conceito", "pergunta": "Num exame para uma doença grave, deixar passar um doente custa muito caro. O que fazer com o limiar?",
         "opcoes": ["Baixar o limiar: o modelo avisa mais vezes (mais recall), aceitando mais alarmes falsos", "Subir o limiar para 0,9", "Manter 0,5 sempre", "Tirar o limiar e usar a probabilidade"],
         "correta": 0,
         "x": "O limiar traduz probabilidade em decisão. Ele deve refletir o custo de cada tipo de erro, e não ficar em 0,5 por costume."},
        {"k": "conceito", "pergunta": "Por que uma reta (regressão linear) não serve para prever sim ou não?",
         "opcoes": ["A reta passa de 0 e de 1 e não vira probabilidade; a sigmoide espreme o escore entre 0 e 1", "Porque retas não aceitam números negativos", "Porque é lenta demais", "Serve, é a mesma coisa"],
         "correta": 0,
         "x": "Uma \"probabilidade\" de 1,4 ou −0,3 não faz sentido. A curva em S da sigmoide resolve isso, e é também um neurônio artificial."},
    ],

    # ------------------------------------------------------------------ Árvores
    "Árvores de decisão": [
        {"k": "saida", "codigo": c('''
            def gini(contagens):
                n = sum(contagens)
                return 1 - sum((c / n) ** 2 for c in contagens)

            print(gini([5, 5]), gini([10, 0]), round(gini([8, 2]), 2))
         '''),
         "opcoes": ["0.5 0.0 0.32", "0.0 0.5 0.32", "0.5 1.0 0.68", "1.0 0.0 0.5"],
         "correta": 0,
         "x": "Gini mede a mistura: grupo puro dá 0; metade de cada (duas classes) dá 0,5, o máximo. A árvore procura perguntas que gerem grupos mais puros."},
        {"k": "saida", "pergunta": "Uma pergunta dividiu 10 exemplos em [4, 0] e [1, 5]. Qual o Gini ponderado depois da divisão?",
         "codigo": c('''
            def gini(c):
                n = sum(c)
                return 1 - sum((x / n) ** 2 for x in c)

            esq, dir = [4, 0], [1, 5]
            n = sum(esq) + sum(dir)
            peso = sum(esq) / n * gini(esq) + sum(dir) / n * gini(dir)
            print(round(peso, 3))
         '''),
         "opcoes": ["0.167", "0.278", "0.5", "0.0"],
         "correta": 0,
         "x": "Cada lado pesa pelo seu tamanho: o esquerdo é puro (0) e o direito, quase (0,278 × 6/10). A árvore escolhe a pergunta com o menor Gini ponderado."},
        {"k": "saida", "pergunta": "Uma árvore treinada é só uma sequência de perguntas. O que aparece?",
         "codigo": c('''
            def arvore(renda, idade):
                if renda > 5000:
                    return "aprova"
                if idade < 25:
                    return "nega"
                return "analisar"

            print(arvore(8000, 20), arvore(3000, 22), arvore(3000, 40))
         '''),
         "opcoes": ["aprova nega analisar", "nega nega analisar", "aprova analisar nega", "aprova aprova analisar"],
         "correta": 0,
         "x": "Cada exemplo desce pelas perguntas até uma folha. Por isso árvores são fáceis de explicar: dá para ler as regras."},
        {"k": "saida", "pergunta": "Quantas folhas, no máximo, tem uma árvore binária de cada profundidade?",
         "codigo": c('''
            for prof in [1, 2, 3, 10]:
                print(prof, 2 ** prof)
         '''),
         "opcoes": ["1 2\n2 4\n3 8\n10 1024", "1 1\n2 2\n3 3\n10 10", "1 2\n2 3\n3 4\n10 11", "1 2\n2 4\n3 6\n10 20"],
         "correta": 0,
         "x": "Com profundidade 10, cabem 1024 folhas: o bastante para isolar quase cada exemplo e decorar o treino. Daí limitar com <code>max_depth</code>."},
        {"k": "lacuna", "pergunta": "Complete o Gini.",
         "codigo": c('''
            def gini(c):
                n = sum(c)
                return 1 - sum((x / n) ____ 2 for x in c)

            print(gini([5, 5]))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "0.5",
         "x": "Gini = 1 − Σ pᵢ², com pᵢ a proporção de cada classe no grupo."},
        {"k": "lacuna", "pergunta": "Complete para escolher a pergunta que deixa os grupos mais puros.",
         "codigo": c('''
            divisoes = {"renda > 5000": 0.18, "idade < 25": 0.41, "tem_filhos": 0.33}
            melhor = ____(divisoes, key=divisoes.get)
            print(melhor)
         '''),
         "opcoes": ["min", "max", "sorted", "sum"], "correta": 0, "saida": "renda > 5000",
         "x": "Em cada nó, a árvore testa as divisões possíveis e fica com a de menor impureza ponderada. Depois repete em cada lado."},
        {"k": "erro", "codigo": c('''
            def gini(c):
                n = sum(c)
                return 1 - sum(x ** 2 for x in c)

            print(gini([5, 5]))
         '''),
         "linha": 3, "correcao": "    return 1 - sum((x / n) ** 2 for x in c)", "saida": "0.5",
         "x": "O Gini usa as proporções, não as contagens. Com as contagens, sai −49, um número sem sentido."},
        {"k": "erro", "pergunta": "A folha deveria devolver a classe mais votada. Em qual linha está o erro?",
         "codigo": c('''
            from collections import Counter
            folha = ["sim", "não", "sim"]
            print(Counter(folha).most_common(1)[0][1])
         '''),
         "linha": 3, "correcao": "print(Counter(folha).most_common(1)[0][0])", "saida": "sim",
         "x": "<code>most_common(1)</code> devolve <code>[(\"sim\", 2)]</code>: o índice 0 é a classe e o 1, a contagem."},
        {"k": "conceito", "pergunta": "Uma árvore sem limites acerta 100% no treino e 70% na validação. O que ajustar?",
         "opcoes": ["<code>max_depth</code> (ou <code>min_samples_leaf</code>), para limitar o crescimento", "Aumentar a profundidade", "Padronizar os dados", "Usar mais atributos"],
         "correta": 0,
         "x": "Sem limite, a árvore cresce até isolar cada exemplo: decora. Limitar a profundidade ou exigir um mínimo de exemplos por folha reduz o overfitting."},
        {"k": "conceito", "pergunta": "Precisa padronizar os atributos antes de treinar uma árvore de decisão?",
         "opcoes": ["Não: ela compara um atributo com um limiar de cada vez, e mudar a escala não muda as divisões", "Sim, sempre", "Só se houver texto", "Só para árvores profundas"],
         "correta": 0,
         "x": "\"Renda &gt; 5000\" e \"renda em milhares &gt; 5\" separam igual. Já KNN, SVM e redes neurais dependem da escala."},
    ],

    # ------------------------------------------------------------------ Random Forest
    "Random Forest": [
        {"k": "saida", "codigo": c('''
            from collections import Counter
            votos = ["gato", "cão", "gato", "gato", "cão"]
            print(Counter(votos).most_common(1)[0][0])
         '''),
         "opcoes": ["gato", "cão", "3", "('gato', 3)"],
         "correta": 0,
         "x": "Na classificação, a floresta faz uma votação: cada árvore vota numa classe e vence a mais votada."},
        {"k": "saida", "codigo": c('''
            previsoes = [210.0, 190.0, 205.0, 195.0]
            print(sum(previsoes) / len(previsoes))
         '''),
         "opcoes": ["200.0", "210.0", "800.0", "195.0"],
         "correta": 0,
         "x": "Na regressão, a floresta tira a média das árvores. Os erros individuais, para cima e para baixo, se compensam."},
        {"k": "saida", "pergunta": "Uma amostra bootstrap: sorteios com reposição, do mesmo tamanho dos dados. O que aparece?",
         "codigo": c('''
            import random
            rng = random.Random(1)
            dados = list(range(10))
            amostra = [rng.choice(dados) for _ in dados]
            print(len(amostra), len(set(amostra)) < len(dados))
         '''),
         "opcoes": ["10 True", "10 False", "5 True", "1 True"],
         "correta": 0,
         "x": "Com reposição, alguns exemplos se repetem e outros ficam de fora. Cada árvore treina numa amostra diferente: é o \"bagging\" que dá diversidade."},
        {"k": "saida", "pergunta": "Simulação: 50 árvores com erros independentes. Compare o desvio de uma árvore com o da média.",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(0)
            arvores = rng.normal(100, 10, size=(5000, 50))
            uma = arvores[:, 0].std()
            media = arvores.mean(axis=1).std()
            print(round(uma), round(media, 1))
         '''),
         "opcoes": ["10 1.4", "10 10.0", "1 10.0", "50 0.2"],
         "correta": 0,
         "x": "A média de 50 erros independentes varia cerca de √50 ≈ 7 vezes menos. Na prática as árvores não são tão independentes, por isso a floresta força diversidade."},
        {"k": "lacuna", "pergunta": "Complete a média das previsões das árvores.",
         "codigo": c('''
            prev = [3.0, 4.0, 5.0]
            print(____(prev) / len(prev))
         '''),
         "opcoes": ["sum", "max", "min", "len"], "correta": 0, "saida": "4.0",
         "x": "Média = soma / quantidade. É assim que a <code>RandomForestRegressor</code> junta as árvores."},
        {"k": "lacuna", "pergunta": "Na classificação, a floresta costuma sortear cerca de √(nº de atributos) a cada divisão. Complete para 64 atributos.",
         "codigo": c('''
            import math
            n_atributos = 64
            por_divisao = int(math.____(n_atributos))
            print(por_divisao)
         '''),
         "opcoes": ["sqrt", "log2", "exp", "floor"], "correta": 0, "saida": "8",
         "x": "Sorteando atributos, as árvores deixam de usar sempre o mesmo atributo forte no topo e ficam diferentes entre si. É o <code>max_features=\"sqrt\"</code>."},
        {"k": "erro", "pergunta": "A votação deveria dar \"cão\" (dois votos contra um). Em qual linha está o erro?",
         "codigo": c('''
            votos = ["cão", "gato", "cão"]
            vencedor = max(votos)
            print(vencedor)
         '''),
         "linha": 2, "correcao": "vencedor = max(set(votos), key=votos.count)", "saida": "cão",
         "x": "<code>max</code> de textos compara em ordem alfabética (\"gato\" vem depois de \"cão\"). Para votação, conte: <code>key=votos.count</code>."},
        {"k": "erro", "codigo": c('''
            probs = [0.8, 0.6, 0.7]
            media = sum(probs) / 2
            print(round(media, 2))
         '''),
         "linha": 2, "correcao": "media = sum(probs) / len(probs)", "saida": "0.7",
         "x": "Dividir por um número fixo errado dá uma \"probabilidade\" de 1,05. Use <code>len</code> para dividir pelo número real de árvores."},
        {"k": "conceito", "pergunta": "Se todas as árvores usassem os mesmos dados e os mesmos atributos, o que aconteceria com a floresta?",
         "opcoes": ["Seriam praticamente iguais e errariam juntas: a votação não reduziria o erro", "Ficaria mais precisa", "Ficaria mais rápida e melhor", "Nada mudaria"],
         "correta": 0,
         "x": "A força da floresta vem da diversidade: bootstrap e sorteio de atributos fazem as árvores errarem de jeitos diferentes, e a votação cancela parte dos erros."},
        {"k": "conceito", "pergunta": "Aumentar <code>n_estimators</code> de 100 para 1000 árvores causa overfitting?",
         "opcoes": ["Em geral não: mais árvores estabilizam a média; o custo é tempo e memória", "Sim, sempre", "Sim, se os dados forem pequenos", "Só na regressão"],
         "correta": 0,
         "x": "Diferente da profundidade, o número de árvores não aumenta a variância da floresta. A partir de certo ponto, só deixa de ajudar."},
    ],

    # ------------------------------------------------------------------ Boosting
    "Gradient Boosting (XGBoost, LightGBM)": [
        {"k": "saida", "pergunta": "Boosting em miniatura: cada passo corrige metade do erro que sobrou. O que aparece?",
         "codigo": c('''
            y = 10.0
            previsao = 0.0
            for passo in range(3):
                residuo = y - previsao
                previsao += 0.5 * residuo
                print(round(previsao, 2))
         '''),
         "opcoes": ["5.0\n7.5\n8.75", "5.0\n10.0\n10.0", "10.0\n10.0\n10.0", "5.0\n5.0\n5.0"],
         "correta": 0,
         "x": "Cada nova árvore aprende o resíduo (o que falta) e a soma vai chegando perto do alvo. O 0,5 é a taxa de aprendizado."},
        {"k": "saida", "codigo": c('''
            y = [3, 5, 8]
            pred = [4, 4, 4]
            print([a - b for a, b in zip(y, pred)])
         '''),
         "opcoes": ["[-1, 1, 4]", "[1, -1, -4]", "[7, 9, 12]", "[0, 0, 0]"],
         "correta": 0,
         "x": "Os resíduos (real − previsto) são o alvo da próxima árvore. Para o MSE, eles são exatamente o gradiente negativo da perda: daí \"gradient boosting\"."},
        {"k": "saida", "pergunta": "Quantos passos até o erro ficar menor ou igual a 1, com cada taxa?",
         "codigo": c('''
            for lr in [0.5, 0.1]:
                pred, passos = 0.0, 0
                while abs(10 - pred) > 1:
                    pred += lr * (10 - pred)
                    passos += 1
                print(lr, passos)
         '''),
         "opcoes": ["0.5 4\n0.1 22", "0.5 22\n0.1 4", "0.5 2\n0.1 10", "0.5 4\n0.1 4"],
         "correta": 0,
         "x": "Taxa menor pede mais árvores, mas cada passo cauteloso costuma generalizar melhor. Por isso o par \"taxa baixa + muitas árvores + early stopping\"."},
        {"k": "saida", "codigo": c('''
            valid = [5.0, 4.0, 3.5, 3.4, 3.45, 3.5, 3.6]
            paciencia, melhor, sem_melhora = 2, float("inf"), 0
            for i, v in enumerate(valid):
                if v < melhor:
                    melhor, sem_melhora = v, 0
                else:
                    sem_melhora += 1
                if sem_melhora == paciencia:
                    print("parou na rodada", i, "melhor", melhor)
                    break
         '''),
         "opcoes": ["parou na rodada 5 melhor 3.4", "parou na rodada 4 melhor 3.45", "parou na rodada 6 melhor 3.6", "parou na rodada 3 melhor 3.4"],
         "correta": 0,
         "x": "Early stopping: depois de 2 rodadas sem melhorar a validação, para. Evita somar árvores que só decoram o treino."},
        {"k": "lacuna", "pergunta": "Complete o resíduo, que a próxima árvore vai aprender.",
         "codigo": c('''
            y, pred = 10.0, 6.0
            residuo = y ____ pred
            print(residuo)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "4.0",
         "x": "Resíduo = real − previsto: quanto ainda falta (ou sobra) para acertar."},
        {"k": "lacuna", "pergunta": "Complete: a correção entra multiplicada pela taxa de aprendizado.",
         "codigo": c('''
            lr = 0.1
            previsao, residuo = 5.0, 3.0
            previsao += ____ * residuo
            print(round(previsao, 2))
         '''),
         "opcoes": ["lr", "1", "residuo", "previsao"], "correta": 0, "saida": "5.3",
         "x": "A taxa (<i>shrinkage</i>) faz cada árvore corrigir só um pouco do erro. Corrigir tudo de uma vez costuma decorar o ruído."},
        {"k": "erro", "pergunta": "A previsão deveria se aproximar de 10, mas foge para longe. Em qual linha está o erro?",
         "codigo": c('''
            y, pred = 10.0, 0.0
            for _ in range(3):
                residuo = pred - y
                pred += 0.5 * residuo
            print(round(pred, 2))
         '''),
         "linha": 3, "correcao": "    residuo = y - pred", "saida": "8.75",
         "x": "Com o sinal trocado, cada passo anda na direção errada e o erro cresce. O resíduo é real − previsto."},
        {"k": "erro", "pergunta": "O código deveria guardar a menor perda de validação. Em qual linha está o erro?",
         "codigo": c('''
            valid = [5.0, 4.0, 3.5]
            melhor = float("inf")
            for v in valid:
                if v > melhor:
                    melhor = v
            print(melhor)
         '''),
         "linha": 4, "correcao": "    if v < melhor:", "saida": "3.5",
         "x": "Começando em infinito, a comparação precisa ser \"menor que\": nada é maior que infinito, então o valor nunca seria atualizado."},
        {"k": "conceito", "pergunta": "A Random Forest treina árvores independentes e faz uma votação. E o boosting?",
         "opcoes": ["Treina em sequência: cada árvore corrige os erros da soma das anteriores", "Também treina em paralelo e vota", "Usa uma árvore só, bem profunda", "Treina as árvores ao contrário"],
         "correta": 0,
         "x": "Floresta reduz variância com diversidade; boosting reduz viés somando correções. Por isso o boosting usa árvores rasas."},
        {"k": "conceito", "pergunta": "Diminuir a taxa de aprendizado do boosting de 0,3 para 0,05 pede:",
         "opcoes": ["Mais árvores (e early stopping para achar quantas)", "Menos árvores", "Árvores mais profundas", "Nada: a taxa não muda o treino"],
         "correta": 0,
         "x": "Passos menores precisam de mais passos para chegar ao mesmo ponto. Em troca, o modelo final costuma generalizar melhor."},
    ],

    # ------------------------------------------------------------------ K-Means
    "K-Means e clusterização": [
        {"k": "saida", "pergunta": "Passo de atribuição: cada ponto vai para o centro mais próximo. O que aparece?",
         "codigo": c('''
            pontos = [1, 2, 10, 11, 12]
            centros = [1, 12]
            grupos = [0 if abs(p - centros[0]) <= abs(p - centros[1]) else 1 for p in pontos]
            print(grupos)
         '''),
         "opcoes": ["[0, 0, 1, 1, 1]", "[0, 1, 0, 1, 0]", "[1, 1, 0, 0, 0]", "[0, 0, 0, 1, 1]"],
         "correta": 0,
         "x": "O K-Means alterna dois passos: atribuir cada ponto ao centro mais próximo e mover cada centro para a média do seu grupo."},
        {"k": "saida", "pergunta": "Passo de atualização: cada centro vai para a média dos seus pontos. O que aparece?",
         "codigo": c('''
            pontos = [1, 2, 10, 11, 12]
            grupos = [0, 0, 1, 1, 1]
            novos = [sum(p for p, g in zip(pontos, grupos) if g == k) / grupos.count(k) for k in (0, 1)]
            print(novos)
         '''),
         "opcoes": ["[1.5, 11.0]", "[1, 12]", "[3, 33]", "[1.5, 12.0]"],
         "correta": 0,
         "x": "Os centros andam até o meio dos grupos. Repetindo atribuir e atualizar, eles param de se mexer: o algoritmo convergiu."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.array([[0, 0], [0, 1], [5, 5], [6, 5]])
            C = np.array([[0, 0], [5, 5]])
            d = ((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
            print(d.argmin(axis=1))
         '''),
         "opcoes": ["[0 0 1 1]", "[1 1 0 0]", "[0 1 0 1]", "[0 0 0 1]"],
         "correta": 0,
         "x": "Com broadcasting, uma matriz guarda a distância de cada ponto (linha) a cada centro (coluna); o <code>argmin</code> por linha é o grupo de cada ponto."},
        {"k": "saida", "codigo": c('''
            pontos = [1, 2, 10, 12]
            centros = {0: 1.5, 1: 11.0}
            grupos = [0, 0, 1, 1]
            inercia = sum((p - centros[g]) ** 2 for p, g in zip(pontos, grupos))
            print(inercia)
         '''),
         "opcoes": ["2.5", "5.0", "0.0", "1.5"],
         "correta": 0,
         "x": "A inércia soma as distâncias ao quadrado de cada ponto ao seu centro: quanto menor, mais compactos os grupos. É a curva do \"cotovelo\" para escolher k."},
        {"k": "lacuna", "pergunta": "Complete para achar o índice do centro mais próximo.",
         "codigo": c('''
            import numpy as np
            distancias = np.array([4.0, 0.5, 9.0])
            print(distancias.____())
         '''),
         "opcoes": ["argmin", "argmax", "min", "max"], "correta": 0, "saida": "1",
         "x": "<code>min</code> devolve a menor distância; <code>argmin</code>, a posição dela, que é o grupo do ponto."},
        {"k": "lacuna", "pergunta": "Complete para calcular o novo centro (a média de cada coluna).",
         "codigo": c('''
            import numpy as np
            grupo = np.array([[1, 2], [3, 4]])
            print(grupo.mean(axis=____))
         '''),
         "opcoes": ["0", "1", "None", "2"], "correta": 0, "saida": "[2. 3.]",
         "x": "O centro tem a média de cada atributo: <code>axis=0</code> tira a média descendo pelas linhas."},
        {"k": "erro", "codigo": c('''
            pontos = [2, 4, 6]
            centro = sum(pontos)
            print(centro)
         '''),
         "linha": 2, "correcao": "centro = sum(pontos) / len(pontos)", "saida": "4.0",
         "x": "O centro é a média dos pontos do grupo, e não a soma. É ela que fica \"no meio\" do grupo."},
        {"k": "erro", "pergunta": "O ponto 1 deveria ir para o centro 5 (grupo 0). Em qual linha está o erro?",
         "codigo": c('''
            pontos = [1, 10]
            centros = [5, 9]
            for p in pontos:
                print(min(range(2), key=lambda k: p - centros[k]))
         '''),
         "linha": 4, "correcao": "    print(min(range(2), key=lambda k: abs(p - centros[k])))", "saida": "0\n1",
         "x": "Distância não pode ser negativa: sem o <code>abs</code>, o centro \"mais longe para o outro lado\" parece o mais próximo."},
        {"k": "conceito", "pergunta": "Você vai agrupar clientes por renda (em reais) e idade (em anos), sem padronizar. O que acontece?",
         "opcoes": ["A renda domina a distância e a idade quase não pesa nos grupos", "Nada: o K-Means ignora a escala", "A idade domina", "O algoritmo não roda"],
         "correta": 0,
         "x": "Diferenças de milhares de reais engolem diferenças de dezenas de anos. Padronize (z-score) para cada atributo pesar parecido."},
        {"k": "conceito", "pergunta": "Como escolher o número de grupos (k)?",
         "opcoes": ["Olhar o cotovelo da inércia e a silhueta, e principalmente se os grupos fazem sentido para o uso", "Sempre k = 3", "O maior k possível", "k igual ao número de colunas"],
         "correta": 0,
         "x": "Mais grupos sempre reduzem a inércia, até cada ponto ser um grupo. O k bom equilibra compactação e utilidade."},
    ],

    # ------------------------------------------------------------------ PCA
    "PCA": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 2.0], [3.0, 6.0]])
            print(X - X.mean(axis=0))
         '''),
         "opcoes": ["[[-1. -2.]\n [ 1.  2.]]", "[[0. 0.]\n [0. 0.]]", "[[-0.5 -2. ]\n [ 0.5  2. ]]", "[[1. 2.]\n [3. 6.]]"],
         "correta": 0,
         "x": "Antes do PCA, centralize: cada coluna passa a ter média zero. Senão, o primeiro componente aponta para a média, e não para a variação."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            var = np.array([6.0, 3.0, 1.0])
            print(var / var.sum(), np.cumsum(var / var.sum()))
         '''),
         "opcoes": ["[0.6 0.3 0.1] [0.6 0.9 1. ]", "[6. 3. 1.] [ 6.  9. 10.]", "[0.6 0.3 0.1] [0.1 0.4 1. ]", "[1. 0.5 0.16666667] [1. 1.5 1.66666667]"],
         "correta": 0,
         "x": "A variância explicada de cada componente, e a acumulada: com 2 componentes já se mantêm 90% da variação."},
        {"k": "saida", "pergunta": "Dados em que a 2ª coluna é igual à 1ª. Qual a direção do 1º componente e os valores singulares?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 1.0], [2.0, 2.0], [3.0, 3.0]])
            Xc = X - X.mean(axis=0)
            U, S, Vt = np.linalg.svd(Xc)
            print(np.round(np.abs(Vt[0]), 3), np.round(S, 3))
         '''),
         "opcoes": ["[0.707 0.707] [2. 0.]", "[1. 0.] [2. 0.]", "[0.707 0.707] [1. 1.]", "[0.5 0.5] [2. 2.]"],
         "correta": 0,
         "x": "Toda a variação está na diagonal (1, 1)/√2. O 2º valor singular é 0: uma dimensão só resume os dados sem perder nada."},
        {"k": "saida", "pergunta": "Quantos componentes são precisos para manter pelo menos 90% da variância?",
         "codigo": c('''
            import numpy as np
            razao = np.array([0.5, 0.3, 0.12, 0.05, 0.03])
            k = int(np.argmax(np.cumsum(razao) >= 0.9)) + 1
            print(k)
         '''),
         "opcoes": ["3", "2", "5", "1"],
         "correta": 0,
         "x": "Acumulado: 0,5 → 0,8 → 0,92. O terceiro componente cruza os 90%. No scikit-learn: <code>PCA(n_components=0.9)</code>."},
        {"k": "lacuna", "pergunta": "Complete para centralizar cada coluna.",
         "codigo": c('''
            import numpy as np
            X = np.array([[2.0, 0.0], [4.0, 10.0]])
            Xc = X - X.mean(axis=____)
            print(Xc.mean(axis=0))
         '''),
         "opcoes": ["0", "1", "None", "-1"], "correta": 0, "saida": "[0. 0.]",
         "x": "A média de cada coluna (<code>axis=0</code>) é subtraída de cada linha pelo broadcasting. Depois disso, todas as colunas têm média zero."},
        {"k": "lacuna", "pergunta": "Complete para projetar os dados no componente <code>v</code>.",
         "codigo": c('''
            import numpy as np
            Xc = np.array([[1.0, 1.0], [-1.0, -1.0]])
            v = np.array([0.6, 0.8])
            print(Xc ____ v)
         '''),
         "opcoes": ["@", "*", "+", "-"], "correta": 0, "saida": "[ 1.4 -1.4]",
         "x": "Projetar é fazer o produto escalar de cada linha com a direção: <code>Xc @ v</code> dá a nova coordenada de cada exemplo."},
        {"k": "erro", "pergunta": "O PCA deveria medir a variação em torno da média. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.array([[10.0, 0.0], [12.0, 0.0], [14.0, 0.0]])
            U, S, Vt = np.linalg.svd(X)
            print(np.round(X.mean(axis=0), 1), np.round(S[0], 2))
         '''),
         "linha": 3, "correcao": "U, S, Vt = np.linalg.svd(X - X.mean(axis=0))", "saida": "[12.  0.] 2.83",
         "x": "Sem centralizar, o primeiro valor singular mede a distância até a origem (por causa da média 12), e não a variação de ±2."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            var = np.array([6.0, 3.0, 1.0])
            print(var / var.max())
         '''),
         "linha": 3, "correcao": "print(var / var.sum())", "saida": "[0.6 0.3 0.1]",
         "x": "A variância explicada é uma fração do total: divida pela soma. Dividindo pelo máximo, as razões não somam 1."},
        {"k": "conceito", "pergunta": "Depois do PCA, o primeiro componente explica 85% da variância. O que isso diz?",
         "opcoes": ["Uma única direção resume a maior parte da variação dos dados", "85% das colunas foram apagadas", "O modelo acerta 85%", "Só 15% dos dados são úteis"],
         "correta": 0,
         "x": "Os atributos andam juntos, e uma combinação deles carrega quase toda a informação de variação."},
        {"k": "conceito", "pergunta": "Para que se usa PCA no dia a dia?",
         "opcoes": ["Reduzir dimensões para visualizar, comprimir ou acelerar modelos, mantendo o máximo de variação", "Classificar textos", "Preencher valores ausentes", "Aumentar o número de colunas"],
         "correta": 0,
         "x": "Exemplo clássico: 64 pixels de dígitos viram 2 coordenadas para um gráfico. Lembre de padronizar quando as escalas forem diferentes."},
    ],
}
