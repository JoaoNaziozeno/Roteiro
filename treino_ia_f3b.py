# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 3 (Machine Learning clássico), parte 2: de "Métricas" a "Sistemas de recomendação".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Os algoritmos aparecem em Python puro, NumPy e pandas (o que o scikit-learn faz por dentro); o uso da biblioteca
aparece nas questões de conceito, com o código à mostra.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


SEM_CODIGO = set()

_PADRONIZADOR = '''
            class Padronizador:
                def fit(self, X):
                    self.media = sum(X) / len(X)
                    self.dp = (sum((x - self.media) ** 2 for x in X) / len(X)) ** 0.5
                    return self

                def transform(self, X):
                    return [(x - self.media) / self.dp for x in X]
'''

TREINO = {
    # ------------------------------------------------------------------ Métricas
    "Métricas: acurácia, precisão, recall, F1": [
        {"k": "saida", "codigo": c('''
            vp, fp, fn, vn = 40, 10, 20, 30
            precisao = vp / (vp + fp)
            recall = vp / (vp + fn)
            print(precisao, round(recall, 3))
         '''),
         "opcoes": ["0.8 0.667", "0.667 0.8", "0.7 0.7", "0.8 0.8"],
         "correta": 0,
         "x": "Precisão: dos alarmes, quantos eram reais (40 de 50). Recall: dos casos reais, quantos o modelo achou (40 de 60)."},
        {"k": "saida", "codigo": c('''
            p, r = 0.8, 0.5
            print(round(2 * p * r / (p + r), 3))
         '''),
         "opcoes": ["0.615", "0.65", "0.4", "1.3"],
         "correta": 0,
         "x": "O F1 é a média harmônica de precisão e recall: fica mais perto da menor das duas (0,615, abaixo da média simples 0,65)."},
        {"k": "saida", "pergunta": "95% dos casos são negativos, e o modelo sempre diz \"negativo\". Quais são a acurácia e o recall?",
         "codigo": c('''
            y = [0] * 95 + [1] * 5
            pred = [0] * 100
            acc = sum(a == b for a, b in zip(y, pred)) / len(y)
            vp = sum(a == 1 and b == 1 for a, b in zip(y, pred))
            print(acc, vp / sum(y))
         '''),
         "opcoes": ["0.95 0.0", "0.95 0.95", "0.05 1.0", "1.0 0.0"],
         "correta": 0,
         "x": "95% de acurácia e 0% de recall: o modelo não acha nenhum caso positivo. Com classes desbalanceadas, olhe precisão, recall e F1."},
        {"k": "saida", "codigo": c('''
            y    = [1, 0, 1, 1, 0, 1]
            pred = [1, 0, 0, 1, 1, 1]
            vp = sum(a == 1 and b == 1 for a, b in zip(y, pred))
            fp = sum(a == 0 and b == 1 for a, b in zip(y, pred))
            fn = sum(a == 1 and b == 0 for a, b in zip(y, pred))
            print(vp, fp, fn)
         '''),
         "opcoes": ["3 1 1", "4 1 1", "3 2 0", "1 3 1"],
         "correta": 0,
         "x": "Verdadeiro positivo: real 1 e previsto 1. Falso positivo: real 0 e previsto 1 (alarme falso). Falso negativo: real 1 e previsto 0 (caso perdido)."},
        {"k": "lacuna", "pergunta": "Complete o recall.",
         "codigo": c('''
            vp, fp, fn = 30, 5, 10
            recall = vp / (vp + ____)
            print(recall)
         '''),
         "opcoes": ["fn", "fp", "vp", "1"], "correta": 0, "saida": "0.75",
         "x": "Recall = VP / (VP + FN): dos casos que de fato existem, a fração encontrada. A precisão usaria o FP."},
        {"k": "lacuna", "pergunta": "Complete o F1 (média harmônica).",
         "codigo": c('''
            p, r = 0.9, 0.1
            f1 = 2 * p * r / (p ____ r)
            print(round(f1, 2))
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "0.18",
         "x": "Precisão 0,9 com recall 0,1 dá F1 de 0,18: a média harmônica não deixa uma métrica boa esconder a outra ruim."},
        {"k": "erro", "codigo": c('''
            vp, fp, fn = 40, 10, 20
            precisao = vp / (vp + fn)
            print(precisao)
         '''),
         "linha": 2, "correcao": "precisao = vp / (vp + fp)", "saida": "0.8",
         "x": "Precisão olha os alarmes (VP + FP). Com o FN, o código calcula o recall."},
        {"k": "erro", "codigo": c('''
            p, r = 0.9, 0.1
            f1 = (p + r) / 2
            print(round(f1, 2))
         '''),
         "linha": 2, "correcao": "f1 = 2 * p * r / (p + r)", "saida": "0.18",
         "x": "A média simples daria 0,5, como se o modelo fosse razoável. O F1 usa a média harmônica, que despenca quando uma das duas é baixa."},
        {"k": "conceito", "pergunta": "Num sistema antifraude, bloquear um cliente honesto irrita, mas deixar passar uma fraude dá o maior prejuízo. Qual métrica priorizar?",
         "opcoes": ["Recall (achar o máximo de fraudes), aceitando mais alarmes falsos", "Precisão, sempre", "Acurácia", "Nenhuma: usar só o F1"],
         "correta": 0,
         "x": "A métrica certa sai do custo de cada erro. Quando o falso negativo é o mais caro, o recall manda (e o limiar desce)."},
        {"k": "conceito", "pergunta": "Precisão 0,95 e recall 0,10. Como fica o F1?",
         "opcoes": ["Baixo, cerca de 0,18: a média harmônica pune a métrica fraca", "Alto, cerca de 0,53", "Igual a 0,95", "Não dá para calcular"],
         "correta": 0,
         "x": "O modelo quase nunca erra quando avisa, mas quase nunca avisa. O F1 mostra que isso não é um bom equilíbrio."},
    ],

    # ------------------------------------------------------------------ Confusão e ROC
    "Matriz de confusão e curva ROC": [
        {"k": "saida", "codigo": c('''
            from collections import Counter
            y    = [1, 0, 1, 1, 0, 0]
            pred = [1, 0, 0, 1, 1, 0]
            m = Counter(zip(y, pred))
            print([[m[(0, 0)], m[(0, 1)]], [m[(1, 0)], m[(1, 1)]]])
         '''),
         "opcoes": ["[[2, 1], [1, 2]]", "[[2, 1], [2, 1]]", "[[1, 2], [2, 1]]", "[[3, 0], [0, 3]]"],
         "correta": 0,
         "x": "Linhas são o real, colunas o previsto. A diagonal (2 e 2) são os acertos; fora dela, o alarme falso (real 0, previsto 1) e o caso perdido (real 1, previsto 0)."},
        {"k": "saida", "codigo": c('''
            vp, fn, fp, vn = 45, 5, 10, 40
            tpr = vp / (vp + fn)
            fpr = fp / (fp + vn)
            print(tpr, fpr)
         '''),
         "opcoes": ["0.9 0.2", "0.2 0.9", "0.9 0.1", "0.818 0.2"],
         "correta": 0,
         "x": "TPR (o recall) é a fração de positivos achados; FPR é a fração de negativos que viraram alarme. A curva ROC desenha os dois em cada limiar."},
        {"k": "saida", "pergunta": "Cada limiar dá um ponto da curva ROC. O que aparece?",
         "codigo": c('''
            y = [0, 0, 1, 1]
            p = [0.1, 0.6, 0.4, 0.9]
            for limiar in [0.5, 0.3]:
                pred = [int(v >= limiar) for v in p]
                tpr = sum(a and b for a, b in zip(y, pred)) / sum(y)
                fpr = sum((not a) and b for a, b in zip(y, pred)) / (len(y) - sum(y))
                print(limiar, tpr, fpr)
         '''),
         "opcoes": ["0.5 0.5 0.5\n0.3 1.0 0.5", "0.5 1.0 0.5\n0.3 0.5 0.5", "0.5 0.5 0.0\n0.3 1.0 1.0", "0.5 0.5 0.5\n0.3 0.5 0.5"],
         "correta": 0,
         "x": "Baixar o limiar de 0,5 para 0,3 achou o positivo que faltava (TPR de 0,5 para 1,0) sem novos alarmes falsos."},
        {"k": "saida", "pergunta": "A AUC é a chance de um positivo receber escore maior que um negativo. O que aparece?",
         "codigo": c('''
            pos = [0.9, 0.4]
            neg = [0.1, 0.6]
            pares = [(p, n) for p in pos for n in neg]
            auc = sum(p > n for p, n in pares) / len(pares)
            print(auc)
         '''),
         "opcoes": ["0.75", "0.5", "1.0", "0.25"],
         "correta": 0,
         "x": "Dos 4 pares (positivo, negativo), 3 estão na ordem certa. AUC 1 é ordenação perfeita; 0,5 é cara ou coroa."},
        {"k": "lacuna", "pergunta": "Complete para calcular a acurácia a partir da matriz (a diagonal são os acertos).",
         "codigo": c('''
            import numpy as np
            m = np.array([[50, 10], [5, 35]])
            print(np.____(m) / m.sum())
         '''),
         "opcoes": ["trace", "diag", "sum", "max"], "correta": 0, "saida": "0.85",
         "x": "<code>np.trace</code> soma a diagonal: 50 + 35 acertos em 100 casos."},
        {"k": "lacuna", "pergunta": "Complete a taxa de falsos positivos (FPR).",
         "codigo": c('''
            fp, vn = 10, 90
            fpr = fp / (fp + ____)
            print(fpr)
         '''),
         "opcoes": ["vn", "fp", "1", "0"], "correta": 0, "saida": "0.1",
         "x": "FPR = FP / (FP + VN): dos negativos reais, quantos viraram alarme. É o eixo x da curva ROC."},
        {"k": "erro", "pergunta": "O programa deveria contar 1 falso negativo (real 1, previsto 0). Em qual linha está o erro?",
         "codigo": c('''
            from collections import Counter
            y    = [1, 1, 0]
            pred = [1, 0, 0]
            m = Counter(zip(pred, y))
            print("falsos negativos:", m[(1, 0)])
         '''),
         "linha": 4, "correcao": "m = Counter(zip(y, pred))", "saida": "falsos negativos: 1",
         "x": "Com os pares invertidos, (1, 0) passa a significar previsto 1 e real 0, que é um falso positivo. Combine a ordem (real, previsto) e não troque."},
        {"k": "erro", "codigo": c('''
            vp, fn = 45, 5
            tpr = vp / fn
            print(tpr)
         '''),
         "linha": 2, "correcao": "tpr = vp / (vp + fn)", "saida": "0.9",
         "x": "TPR é uma fração entre 0 e 1: VP sobre todos os positivos reais (VP + FN). Um \"9.0\" denuncia a conta errada."},
        {"k": "conceito", "pergunta": "Um modelo tem AUC = 0,5. O que isso significa?",
         "opcoes": ["Ele ordena positivos e negativos como no cara ou coroa", "Acerta metade dos casos com o limiar 0,5", "É um modelo perfeito", "Tem precisão de 50%"],
         "correta": 0,
         "x": "AUC mede a capacidade de ordenar, independente do limiar. 0,5 é acaso; 1,0 é perfeito; abaixo de 0,5, o modelo está invertido."},
        {"k": "conceito", "pergunta": "Para que serve a curva ROC?",
         "opcoes": ["Mostrar o compromisso entre achar positivos (TPR) e gerar alarmes falsos (FPR) em todos os limiares", "Mostrar a perda durante o treino", "Comparar a velocidade dos modelos", "Escolher o número de árvores"],
         "correta": 0,
         "x": "Cada ponto é um limiar. Com classes muito raras, a curva de precisão × recall costuma ser mais informativa."},
    ],

    # ------------------------------------------------------------------ Pipelines
    "Scikit-learn e pipelines": [
        {"k": "saida", "pergunta": "Um padronizador no formato do scikit-learn (fit aprende, transform aplica). O que aparece?",
         "codigo": c(_PADRONIZADOR + '''
            p = Padronizador().fit([2, 4, 6])
            print([round(v, 2) for v in p.transform([4, 8])])
         '''),
         "opcoes": ["[0.0, 2.45]", "[0.0, 1.0]", "[-1.22, 1.22]", "[2.0, 4.0]"],
         "correta": 0,
         "x": "<code>fit</code> aprende média e desvio com os dados de treino; <code>transform</code> aplica esses mesmos números a qualquer dado, inclusive ao 8, que o fit nunca viu."},
        {"k": "saida", "codigo": c('''
            class Pipeline:
                def __init__(self, etapas):
                    self.etapas = etapas

                def aplicar(self, x):
                    for nome, f in self.etapas:
                        x = f(x)
                    return x

            pipe = Pipeline([("dobra", lambda x: x * 2), ("soma1", lambda x: x + 1)])
            print(pipe.aplicar(5))
         '''),
         "opcoes": ["11", "12", "6", "10"],
         "correta": 0,
         "x": "Um pipeline encadeia as etapas na ordem: primeiro dobra (10), depois soma 1. O do scikit-learn faz o mesmo com transformadores e, no fim, o modelo."},
        {"k": "saida", "pergunta": "Uma linha com colunas mistas, tratada como um ColumnTransformer faria. O que aparece?",
         "codigo": c('''
            linha = {"idade": 30, "plano": "b"}
            padroniza_idade = lambda v: (v - 35) / 5
            categorias = ["a", "b", "c"]
            saida = [padroniza_idade(linha["idade"])] + [int(linha["plano"] == c) for c in categorias]
            print(saida)
         '''),
         "opcoes": ["[-1.0, 0, 1, 0]", "[30, 'b']", "[-1.0, 1]", "[1.0, 0, 1, 0]"],
         "correta": 0,
         "x": "Cada tipo de coluna recebe o seu tratamento: números são padronizados, categorias viram one-hot. O <code>ColumnTransformer</code> organiza isso e junta tudo numa matriz só."},
        {"k": "saida", "codigo": c('''
            treino = [10, None, 30]
            media = sum(v for v in treino if v is not None) / 2
            print([media if v is None else v for v in [None, 5]])
         '''),
         "opcoes": ["[20.0, 5]", "[None, 5]", "[0, 5]", "[20.0, 20.0]"],
         "correta": 0,
         "x": "Um imputador aprende a média com o treino (20) e preenche os ausentes de qualquer dado com ela. É o <code>SimpleImputer(strategy=\"mean\")</code>."},
        {"k": "lacuna", "pergunta": "Complete para o padronizador aprender com os dados.",
         "codigo": c(_PADRONIZADOR + '''
            p = Padronizador().____([2, 4, 6])
            print(round(p.media, 1))
         '''),
         "opcoes": ["fit", "transform", "predict", "score"], "correta": 0, "saida": "4.0",
         "x": "Só o <code>fit</code> aprende (e guarda) os parâmetros. <code>transform</code> antes do <code>fit</code> falha, porque ainda não existe média."},
        {"k": "lacuna", "pergunta": "Complete para as etapas rodarem na ordem certa (imputar antes de dobrar).",
         "codigo": c('''
            etapas = [("imputar", lambda x: 0 if x is None else x), ("dobrar", lambda x: x * 2)]
            x = None
            for nome, f in ____:
                x = f(x)
            print(x)
         '''),
         "opcoes": ["etapas", "reversed(etapas)", "etapas[1:]", "etapas[::-1]"], "correta": 0, "saida": "0",
         "x": "A ordem importa: dobrar um ausente quebra. O pipeline garante que cada dado passe pelas etapas sempre na mesma sequência."},
        {"k": "erro", "pergunta": "O teste deveria ser transformado com a média e o desvio do treino. Em qual linha está o erro?",
         "codigo": c(_PADRONIZADOR + '''
            treino, teste = [2, 4, 6], [10, 12]
            p = Padronizador().fit(teste)
            print([round(v, 2) for v in p.transform(teste)])
         '''),
         "linha": 11, "correcao": "p = Padronizador().fit(treino)", "saida": "[3.67, 4.9]",
         "x": "Ajustar no teste é vazamento: o pré-processamento passa a conhecer os dados que deveriam ser novidade. Ajuste no treino, aplique no teste."},
        {"k": "erro", "codigo": c('''
            class Padronizador:
                def fit(self, X):
                    self.media = sum(X) / len(X)
                    return None

                def transform(self, X):
                    return [x - self.media for x in X]

            print(Padronizador().fit([1, 3]).transform([5]))
         '''),
         "linha": 4, "correcao": "        return self", "saida": "[3.0]",
         "x": "Sem <code>return self</code>, o <code>fit</code> devolve <code>None</code>, e encadear <code>.transform</code> dá <code>AttributeError</code>."},
        {"k": "conceito", "pergunta": "Por que colocar o escalonador dentro do Pipeline?",
         "codigo": c('''
            from sklearn.pipeline import make_pipeline
            from sklearn.preprocessing import StandardScaler
            from sklearn.linear_model import LogisticRegression

            modelo = make_pipeline(StandardScaler(), LogisticRegression())
            modelo.fit(X_treino, y_treino)
         '''),
         "opcoes": ["Assim ele aprende média e desvio só com o treino de cada divisão (inclusive na validação cruzada), sem vazamento", "Para o modelo ficar mais rápido", "Porque a regressão logística exige", "Não faz diferença"],
         "correta": 0,
         "x": "O pipeline vira um modelo só: <code>fit</code> ajusta tudo no treino e <code>predict</code> aplica tudo nos dados novos, na mesma ordem."},
        {"k": "conceito", "pergunta": "O que salvar para colocar o modelo em produção?",
         "codigo": 'joblib.dump(pipeline, "modelo.joblib")',
         "opcoes": ["O pipeline inteiro (pré-processamento + modelo), para aplicar exatamente as mesmas transformações", "Só os pesos do modelo", "Só o CSV de treino", "O notebook"],
         "correta": 0,
         "x": "Se a produção refizer o pré-processamento à mão, qualquer diferença (outra média, outra ordem de colunas) estraga as previsões em silêncio."},
    ],

    # ------------------------------------------------------------------ Hiperparâmetros
    "Ajuste de hiperparâmetros": [
        {"k": "saida", "pergunta": "Quantas combinações tem esta grade, e quantos treinos com validação cruzada de 5 partes?",
         "codigo": c('''
            grade = {"max_depth": [3, 5, 10], "min_samples_leaf": [1, 5], "n_estimators": [100, 300]}
            total = 1
            for valores in grade.values():
                total *= len(valores)
            print(total, total * 5)
         '''),
         "opcoes": ["12 60", "7 35", "12 12", "3 15"],
         "correta": 0,
         "x": "A grade testa todas as combinações: 3 × 2 × 2 = 12, cada uma treinada 5 vezes. O custo cresce rápido a cada hiperparâmetro."},
        {"k": "saida", "codigo": c('''
            from itertools import product
            for prof, folha in product([3, 5], [1, 10]):
                print(prof, folha)
         '''),
         "opcoes": ["3 1\n3 10\n5 1\n5 10", "3 1\n5 10", "3 5\n1 10", "3 10\n5 1"],
         "correta": 0,
         "x": "<code>itertools.product</code> gera todas as combinações, como faz o <code>GridSearchCV</code> por dentro."},
        {"k": "saida", "pergunta": "Taxas de aprendizado para testar, em escala logarítmica. O que aparece?",
         "codigo": c('''
            lrs = [10 ** e for e in range(-4, 0)]
            print(lrs)
         '''),
         "opcoes": ["[0.0001, 0.001, 0.01, 0.1]", "[0.1, 0.2, 0.3, 0.4]", "[-4, -3, -2, -1]", "[0.0001, 0.0002, 0.0003, 0.0004]"],
         "correta": 0,
         "x": "Taxas boas variam em ordens de grandeza, então testa-se 10⁻⁴, 10⁻³, 10⁻²… Valores lineares (0,1, 0,2, 0,3) desperdiçam tentativas."},
        {"k": "saida", "codigo": c('''
            resultados = {"C=0.1": [0.80, 0.82, 0.79], "C=1": [0.85, 0.83, 0.86], "C=10": [0.84, 0.87, 0.80]}
            media = {k: sum(v) / len(v) for k, v in resultados.items()}
            print(max(media, key=media.get))
         '''),
         "opcoes": ["C=1", "C=10", "C=0.1", "0.87"],
         "correta": 0,
         "x": "Escolha pela média da validação cruzada, não pela melhor rodada isolada: C = 10 tem o maior valor (0,87), mas a média de C = 1 é maior e mais estável."},
        {"k": "lacuna", "pergunta": "Busca aleatória: complete o número de sorteios de taxa de aprendizado.",
         "codigo": c('''
            import random
            rng = random.Random(0)
            amostras = [10 ** rng.uniform(-4, -1) for _ in range(____)]
            print(len(amostras), all(1e-4 <= a <= 0.1 for a in amostras))
         '''),
         "opcoes": ["20", "2", "10", "200"], "correta": 0, "saida": "20 True",
         "x": "A busca aleatória sorteia valores (aqui, numa escala logarítmica entre 10⁻⁴ e 10⁻¹). Com o mesmo orçamento, testa mais valores de cada hiperparâmetro do que a grade."},
        {"k": "lacuna", "pergunta": "Complete para gerar todas as combinações de taxa e número de árvores.",
         "codigo": c('''
            from itertools import product
            combinacoes = list(____([0.01, 0.1], [50, 100, 200]))
            print(len(combinacoes))
         '''),
         "opcoes": ["product", "zip", "enumerate", "sorted"], "correta": 0, "saida": "6",
         "x": "<code>zip</code> emparelharia só posição com posição (2 pares). A grade precisa do produto cartesiano: 2 × 3."},
        {"k": "erro", "pergunta": "A escolha do hiperparâmetro deveria usar a validação, não o teste. Em qual linha está o erro?",
         "codigo": c('''
            valid = {"C=1": 0.85, "C=10": 0.83}
            teste = {"C=1": 0.80, "C=10": 0.84}
            escolhido = max(teste, key=teste.get)
            print(escolhido)
         '''),
         "linha": 3, "correcao": "escolhido = max(valid, key=valid.get)", "saida": "C=1",
         "x": "Escolher pelo teste o transforma em validação, e a nota final deixa de ser honesta. O teste só aparece depois da escolha feita."},
        {"k": "erro", "pergunta": "A grade tem 3 × 2 combinações. Em qual linha está o erro?",
         "codigo": c('''
            grade = {"a": [1, 2, 3], "b": [10, 20]}
            total = sum(len(v) for v in grade.values())
            print(total)
         '''),
         "linha": 2, "correcao": 'total = len(grade["a"]) * len(grade["b"])', "saida": "6",
         "x": "Combinações se multiplicam, não se somam: cada valor de a combina com cada valor de b."},
        {"k": "conceito", "pergunta": "Na regressão logística, os pesos w e b são aprendidos no <code>fit</code>. E o C (força da regularização)?",
         "opcoes": ["É hiperparâmetro: escolhido antes do treino, testando valores na validação", "Também é aprendido no fit", "É a acurácia do modelo", "É o número de exemplos"],
         "correta": 0,
         "x": "Parâmetros o modelo aprende com os dados; hiperparâmetros você escolhe (profundidade, taxa de aprendizado, C, número de vizinhos…)."},
        {"k": "conceito", "pergunta": "Você tem 20 tentativas e 2 hiperparâmetros: um muito importante e outro quase irrelevante. Por que a busca aleatória costuma render mais que uma grade 5 × 4?",
         "opcoes": ["Ela testa 20 valores diferentes do hiperparâmetro importante; a grade testaria só 5", "Porque é sempre mais rápida", "Porque usa menos memória", "Porque não precisa de validação"],
         "correta": 0,
         "x": "Na grade, muitas tentativas só mudam o hiperparâmetro que não importa. Na aleatória, cada tentativa explora um valor novo de cada um."},
    ],

    # ------------------------------------------------------------------ KNN
    "KNN": [
        {"k": "saida", "codigo": c('''
            import math
            treino = {(1, 1): "A", (5, 5): "B", (2, 1): "A"}
            novo = (4, 4)
            mais_perto = min(treino, key=lambda p: math.dist(p, novo))
            print(mais_perto, treino[mais_perto])
         '''),
         "opcoes": ["(5, 5) B", "(2, 1) A", "(1, 1) A", "(4, 4) B"],
         "correta": 0,
         "x": "Com k = 1, a previsão é a classe do vizinho mais próximo. <code>math.dist</code> calcula a distância euclidiana."},
        {"k": "saida", "codigo": c('''
            from collections import Counter
            vizinhos = [("A", 0.5), ("B", 0.7), ("B", 0.9), ("A", 3.0)]
            k3 = [classe for classe, d in sorted(vizinhos, key=lambda v: v[1])[:3]]
            print(k3, Counter(k3).most_common(1)[0][0])
         '''),
         "opcoes": ["['A', 'B', 'B'] B", "['A', 'B', 'B'] A", "['A', 'A', 'B'] A", "['B', 'B', 'A'] A"],
         "correta": 0,
         "x": "Com k = 3: ordena pela distância, fica com os 3 mais próximos e faz uma votação. O vizinho mais próximo é A, mas a maioria é B."},
        {"k": "saida", "pergunta": "Pessoas descritas por (idade, renda), sem padronizar. Quais são as distâncias de a até b e até c?",
         "codigo": c('''
            import math
            a = (30, 5000)
            b = (60, 5100)
            c = (31, 9000)
            print(round(math.dist(a, b)), round(math.dist(a, c)))
         '''),
         "opcoes": ["104 4000", "30 1", "4000 104", "100 100"],
         "correta": 0,
         "x": "A renda domina: 30 anos de diferença pesam menos que R 4000. Sem padronizar, o KNN quase ignora a idade."},
        {"k": "saida", "pergunta": "Com k = 1, quanto o KNN acerta nos próprios dados de treino?",
         "codigo": c('''
            treino = [((0,), "A"), ((1,), "B"), ((2,), "A")]

            def knn1(x):
                return min(treino, key=lambda t: abs(t[0][0] - x[0]))[1]

            print([knn1(p) for p, _ in treino] == [c for _, c in treino])
         '''),
         "opcoes": ["True", "False", "None", "IndexError"],
         "correta": 0,
         "x": "Cada ponto de treino é o vizinho mais próximo de si mesmo: 100% no treino. É o extremo do overfitting; a validação mostra a verdade."},
        {"k": "lacuna", "pergunta": "Complete para calcular a distância entre dois pontos.",
         "codigo": c('''
            import math
            print(math.____((0, 0), (3, 4)))
         '''),
         "opcoes": ["dist", "hypot", "sqrt", "fabs"], "correta": 0, "saida": "5.0",
         "x": "<code>math.dist</code> recebe dois pontos. É a mesma conta da busca vetorial: os vizinhos de um embedding são os textos mais parecidos."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os 2 vizinhos mais próximos.",
         "codigo": c('''
            dist = {"a": 2.0, "b": 0.5, "c": 1.0, "d": 3.0}
            vizinhos = sorted(dist, key=dist.get)[:____]
            print(vizinhos)
         '''),
         "opcoes": ["2", "1", "3", "4"], "correta": 0, "saida": "['b', 'c']",
         "x": "Ordenar pela distância e cortar os k primeiros. O k é o hiperparâmetro que equilibra overfitting e underfitting."},
        {"k": "erro", "codigo": c('''
            dist = {"a": 2.0, "b": 0.5, "c": 1.0}
            vizinhos = sorted(dist, key=dist.get, reverse=True)[:2]
            print(vizinhos)
         '''),
         "linha": 2, "correcao": "vizinhos = sorted(dist, key=dist.get)[:2]", "saida": "['b', 'c']",
         "x": "Com <code>reverse=True</code>, a lista começa pelos mais distantes: o código pegaria os vizinhos mais longe."},
        {"k": "erro", "pergunta": "A renda deveria ser padronizada (z-score). Em qual linha está o erro?",
         "codigo": c('''
            rendas = [3000, 5000, 7000]
            media = sum(rendas) / len(rendas)
            dp = (sum((r - media) ** 2 for r in rendas) / len(rendas)) ** 0.5
            print([round((r - media) / media, 2) for r in rendas])
         '''),
         "linha": 4, "correcao": "print([round((r - media) / dp, 2) for r in rendas])", "saida": "[-1.22, 0.0, 1.22]",
         "x": "O z-score divide pelo desvio padrão, não pela média. Depois disso, renda e idade ficam na mesma escala e pesam parecido na distância."},
        {"k": "conceito", "pergunta": "Por que o KNN é rápido para treinar e lento para prever?",
         "opcoes": ["No treino ele só guarda os exemplos; na previsão, mede a distância até todos eles", "Porque usa GPU no treino", "Porque o treino é feito em paralelo", "É o contrário: lento no treino"],
         "correta": 0,
         "x": "É um modelo \"preguiçoso\". Com milhões de exemplos, prever exige índices de busca aproximada, os mesmos dos bancos vetoriais."},
        {"k": "conceito", "pergunta": "Qual configuração tende ao overfitting: k = 1 ou k = 50?",
         "opcoes": ["k = 1: a previsão segue cada exemplo, inclusive o ruído", "k = 50", "As duas igualmente", "Nenhuma: o KNN não sofre overfitting"],
         "correta": 0,
         "x": "k pequeno = fronteira cheia de detalhes (variância alta). k grande = fronteira suave, que pode ficar simples demais (viés alto)."},
    ],

    # ------------------------------------------------------------------ Naive Bayes
    "Naive Bayes": [
        {"k": "saida", "pergunta": "40% dos e-mails são spam; \"grátis\" aparece em 50% dos spams e em 5% dos normais. Qual a chance de spam dado \"grátis\"?",
         "codigo": c('''
            p_spam = 0.4
            p_palavra_dado_spam = 0.5
            p_palavra_dado_ok = 0.05
            num = p_palavra_dado_spam * p_spam
            den = num + p_palavra_dado_ok * (1 - p_spam)
            print(round(num / den, 3))
         '''),
         "opcoes": ["0.87", "0.5", "0.2", "0.4"],
         "correta": 0,
         "x": "Teorema de Bayes: priori × verossimilhança, dividido pela soma das duas classes. A palavra sobe a chance de 40% para 87%."},
        {"k": "saida", "codigo": c('''
            contagem_palavra, total_palavras, vocabulario = 0, 100, 50
            sem = contagem_palavra / total_palavras
            com = (contagem_palavra + 1) / (total_palavras + vocabulario)
            print(sem, round(com, 4))
         '''),
         "opcoes": ["0.0 0.0067", "0.0 0.0", "0.01 0.0067", "1.0 0.0067"],
         "correta": 0,
         "x": "Sem suavização, uma palavra nunca vista na classe zera o produto inteiro. A suavização de Laplace soma 1 a cada contagem."},
        {"k": "saida", "pergunta": "80 palavras, cada uma com probabilidade 1e-5. O que aparece?",
         "codigo": c('''
            import math
            probs = [1e-5] * 80
            produto = math.prod(probs)
            soma_logs = sum(math.log(p) for p in probs)
            print(produto, round(soma_logs, 1))
         '''),
         "opcoes": ["0.0 -921.0", "1e-400 -921.0", "0.0 0.0", "8e-05 -11.5"],
         "correta": 0,
         "x": "1e-400 é pequeno demais para um float e vira 0 (underflow). Somando os logaritmos, o número fica representável e a comparação entre classes continua possível."},
        {"k": "saida", "codigo": c('''
            import math
            log_spam = math.log(0.4) + math.log(0.5) + math.log(0.3)
            log_ok = math.log(0.6) + math.log(0.05) + math.log(0.2)
            print("spam" if log_spam > log_ok else "ok")
         '''),
         "opcoes": ["spam", "ok", "empate", "ValueError"],
         "correta": 0,
         "x": "Cada classe soma o log da priori com os logs das palavras. Vence a classe com a maior soma: aqui spam (0,06 contra 0,006, em probabilidade)."},
        {"k": "lacuna", "pergunta": "Complete a suavização de Laplace.",
         "codigo": c('''
            cont, total, vocab = 0, 20, 10
            p = (cont + ____) / (total + vocab)
            print(round(p, 3))
         '''),
         "opcoes": ["1", "0", "vocab", "total"], "correta": 0, "saida": "0.033",
         "x": "Somar 1 a cada contagem (e o tamanho do vocabulário ao total) garante que nenhuma palavra tenha probabilidade zero."},
        {"k": "lacuna", "pergunta": "Complete para combinar as probabilidades sem underflow.",
         "codigo": c('''
            import math
            probs = [0.5, 0.2, 0.1]
            print(round(____(math.log(p) for p in probs), 3))
         '''),
         "opcoes": ["sum", "max", "min", "len"], "correta": 0, "saida": "-4.605",
         "x": "log(a × b × c) = log a + log b + log c. Multiplicar muitas probabilidades vira somar logaritmos."},
        {"k": "erro", "pergunta": "\"grátis\" nunca apareceu nos exemplos da classe, e o resultado zerou. Em qual linha está o erro?",
         "codigo": c('''
            cont = {"promoção": 3, "grátis": 0}
            total, vocab = 10, 2
            p = 1.0
            for palavra in ["promoção", "grátis"]:
                p *= cont[palavra] / total
            print(p > 0)
         '''),
         "linha": 5, "correcao": "    p *= (cont[palavra] + 1) / (total + vocab)", "saida": "True",
         "x": "Uma única palavra com contagem zero anula todas as outras evidências. A suavização de Laplace resolve isso."},
        {"k": "erro", "pergunta": "Teste com 90% de sensibilidade, 5% de falso positivo, numa doença com 1% de prevalência. Em qual linha está o erro?",
         "codigo": c('''
            p_doenca, sens, falso_pos = 0.01, 0.9, 0.05
            p_pos = sens * p_doenca
            print(round(sens * p_doenca / p_pos, 3))
         '''),
         "linha": 2, "correcao": "p_pos = sens * p_doenca + falso_pos * (1 - p_doenca)", "saida": "0.154",
         "x": "O denominador precisa somar os positivos verdadeiros e os falsos. Com a conta certa, um positivo indica só 15% de chance de doença."},
        {"k": "conceito", "pergunta": "\"Banco\" e \"juros\" costumam aparecer juntas. Como o Naive Bayes trata as duas palavras?",
         "opcoes": ["Como independentes, dada a classe: multiplica as chances de cada uma, como se não tivessem relação", "Como uma palavra só", "Ignora as duas", "Soma as duas e divide por 2"],
         "correta": 0,
         "x": "É a suposição \"ingênua\". Mesmo errada, a classificação costuma funcionar bem, porque o que importa é qual classe tem o maior escore."},
        {"k": "conceito", "pergunta": "Por que o Naive Bayes é um bom primeiro modelo (baseline) para textos?",
         "opcoes": ["Treina e prevê muito rápido, funciona com poucos dados e mostra quais palavras pesam", "Porque sempre vence os outros modelos", "Porque entende o contexto das frases", "Porque não precisa de rótulos"],
         "correta": 0,
         "x": "Se um modelo complexo não supera o Naive Bayes, algo está errado (ou o problema é simples)."},
    ],

    # ------------------------------------------------------------------ SVM
    "SVM": [
        {"k": "saida", "pergunta": "Numa SVM linear, a largura da margem é 2 / ‖w‖. Quanto vale com w = (3, 4)?",
         "codigo": c('''
            import math
            w = (3.0, 4.0)
            print(2 / math.hypot(*w))
         '''),
         "opcoes": ["0.4", "2.5", "5.0", "0.2"],
         "correta": 0,
         "x": "‖w‖ = 5, então a margem é 0,4. A SVM procura a fronteira de maior margem, o que equivale a pesos pequenos."},
        {"k": "saida", "codigo": c('''
            w, b = (1.0, -1.0), 0.5
            for x in [(2, 1), (0, 3)]:
                escore = w[0] * x[0] + w[1] * x[1] + b
                print(x, escore, "+1" if escore >= 0 else "-1")
         '''),
         "opcoes": ["(2, 1) 1.5 +1\n(0, 3) -2.5 -1", "(2, 1) 1.5 -1\n(0, 3) -2.5 +1", "(2, 1) 0.5 +1\n(0, 3) -3.5 -1", "(2, 1) 1.5 +1\n(0, 3) 2.5 +1"],
         "correta": 0,
         "x": "A classe vem do lado da fronteira, dado pelo sinal do escore w·x + b. O tamanho do escore diz o quão longe da fronteira o ponto está."},
        {"k": "saida", "codigo": c('''
            def hinge(y, escore):
                return max(0, 1 - y * escore)

            print(hinge(1, 2.0), hinge(1, 0.5), hinge(-1, 0.5))
         '''),
         "opcoes": ["0 0.5 1.5", "0 0 0", "1 0.5 0.5", "-1.0 0.5 1.5"],
         "correta": 0,
         "x": "A perda hinge é zero quando o ponto está do lado certo e fora da margem (escore × y ≥ 1). Dentro da margem ou do lado errado, ela cresce."},
        {"k": "saida", "codigo": c('''
            import math

            def rbf(a, b, gama=0.5):
                return math.exp(-gama * math.dist(a, b) ** 2)

            print(rbf((0, 0), (0, 0)), round(rbf((0, 0), (2, 0)), 3))
         '''),
         "opcoes": ["1.0 0.135", "0.0 2.0", "1.0 2.0", "0.5 0.135"],
         "correta": 0,
         "x": "O kernel RBF mede semelhança: 1 para pontos iguais, caindo com a distância. Com ele, a SVM desenha fronteiras curvas sem criar as colunas novas de fato (o truque do kernel)."},
        {"k": "lacuna", "pergunta": "Complete o escore w·x + b.",
         "codigo": c('''
            w, b = (2.0, 0.0), -3.0
            x = (1.0, 5.0)
            escore = w[0] * x[0] + w[1] * x[1] ____ b
            print(escore)
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "-1.0",
         "x": "O viés b desloca a fronteira. Aqui o escore negativo põe o ponto do lado da classe −1."},
        {"k": "lacuna", "pergunta": "Complete a perda hinge.",
         "codigo": c('''
            def hinge(y, escore):
                return ____(0, 1 - y * escore)

            print(hinge(1, 0.3))
         '''),
         "opcoes": ["max", "min", "sum", "abs"], "correta": 0, "saida": "0.7",
         "x": "Um ponto do lado certo, mas dentro da margem (0,3 &lt; 1), ainda gera perda: a SVM quer distância de folga."},
        {"k": "erro", "pergunta": "Um ponto bem classificado e longe da margem deveria ter perda 0. Em qual linha está o erro?",
         "codigo": c('''
            def hinge(y, escore):
                return 1 - y * escore

            print(hinge(1, 3.0))
         '''),
         "linha": 2, "correcao": "    return max(0, 1 - y * escore)", "saida": "0",
         "x": "Sem o <code>max(0, ...)</code>, pontos muito bem classificados dariam perda negativa e \"compensariam\" os erros dos outros."},
        {"k": "erro", "pergunta": "Na SVM, as classes são −1 e +1. Em qual linha está o erro?",
         "codigo": c('''
            def hinge(y, escore):
                return max(0, 1 - y * escore)

            y = 0
            print(hinge(y, -2.0))
         '''),
         "linha": 4, "correcao": "y = -1", "saida": "0",
         "x": "Com y = 0, o produto y × escore some e a perda vira sempre 1. A conta da hinge supõe rótulos −1 e +1."},
        {"k": "conceito", "pergunta": "Se você apagar pontos bem longe da fronteira, a SVM treinada muda?",
         "opcoes": ["Não: a fronteira depende só dos pontos mais próximos dela, os vetores de suporte", "Sim, sempre", "Sim, ela fica mais larga", "Só se forem da classe positiva"],
         "correta": 0,
         "x": "Os vetores de suporte \"seguram\" a margem. Os outros pontos poderiam sumir sem mudar a fronteira."},
        {"k": "conceito", "pergunta": "O que acontece com um C muito pequeno numa SVM?",
         "opcoes": ["Margem larga que tolera mais erros no treino (mais regularização, risco de underfitting)", "Margem estreita que não tolera erro nenhum", "O treino fica impossível", "A SVM vira uma árvore"],
         "correta": 0,
         "x": "C alto = pouca tolerância a erros no treino (risco de overfitting). C baixo = mais folga. Escolha C por validação cruzada."},
    ],

    # ------------------------------------------------------------------ DBSCAN
    "DBSCAN e clusterização hierárquica": [
        {"k": "saida", "pergunta": "Com eps = 1,5 e min_samples = 3 (contando o próprio ponto), quais pontos são núcleo?",
         "codigo": c('''
            import math
            pontos = [(0, 0), (0, 1), (1, 0), (5, 5)]
            eps, min_amostras = 1.5, 3

            def vizinhos(p):
                return [q for q in pontos if math.dist(p, q) <= eps]

            print([len(vizinhos(p)) >= min_amostras for p in pontos])
         '''),
         "opcoes": ["[True, True, True, False]", "[True, False, False, False]", "[False, False, False, True]", "[True, True, True, True]"],
         "correta": 0,
         "x": "Ponto núcleo tem pelo menos min_samples vizinhos dentro do raio eps. O (5, 5) está isolado: vira ruído, rótulo −1."},
        {"k": "saida", "codigo": c('''
            rotulos = [0, 0, 1, -1, 1, -1]
            print(rotulos.count(-1), len(set(rotulos) - {-1}))
         '''),
         "opcoes": ["2 2", "2 3", "0 3", "4 2"],
         "correta": 0,
         "x": "No DBSCAN, −1 não é um grupo: é ruído, ponto que não pertence a região densa nenhuma. Aqui há 2 grupos e 2 pontos de ruído."},
        {"k": "saida", "pergunta": "Distância entre dois grupos pela ligação simples e pela completa. O que aparece?",
         "codigo": c('''
            import math
            grupo_a = [(0, 0), (1, 0)]
            grupo_b = [(4, 0), (9, 0)]
            simples = min(math.dist(a, b) for a in grupo_a for b in grupo_b)
            completa = max(math.dist(a, b) for a in grupo_a for b in grupo_b)
            print(simples, completa)
         '''),
         "opcoes": ["3.0 9.0", "9.0 3.0", "4.0 8.0", "3.0 3.0"],
         "correta": 0,
         "x": "Na clusterização hierárquica, a ligação define a distância entre grupos: simples usa o par mais próximo; completa, o mais distante."},
        {"k": "saida", "pergunta": "Alturas das fusões de um dendrograma com 5 pontos. Cortando na altura 5, quantos grupos ficam?",
         "codigo": c('''
            alturas = [0.5, 1.2, 2.0, 7.5]
            corte = 5
            grupos = 5 - sum(h < corte for h in alturas)
            print(grupos)
         '''),
         "opcoes": ["2", "3", "1", "5"],
         "correta": 0,
         "x": "Cada fusão abaixo do corte junta dois grupos: 5 pontos − 3 fusões = 2 grupos. O salto grande (de 2,0 para 7,5) indica um bom lugar para cortar."},
        {"k": "lacuna", "pergunta": "Complete para contar os pontos dentro do raio eps (incluindo a borda).",
         "codigo": c('''
            import math
            pontos = [(0, 0), (0, 2), (3, 0)]
            eps = 2
            print(sum(math.dist((0, 0), q) ____ eps for q in pontos))
         '''),
         "opcoes": ["<=", "<", ">", "=="], "correta": 0, "saida": "2",
         "x": "A vizinhança do DBSCAN é tudo que está a no máximo eps de distância. O próprio ponto conta."},
        {"k": "lacuna", "pergunta": "Complete a distância de ligação simples entre os grupos.",
         "codigo": c('''
            import math
            a = [(0, 0)]
            b = [(3, 4), (6, 8)]
            print(____(math.dist(p, q) for p in a for q in b))
         '''),
         "opcoes": ["min", "max", "sum", "len"], "correta": 0, "saida": "5.0",
         "x": "Ligação simples: o par mais próximo. Ela encadeia grupos alongados; a completa prefere grupos compactos."},
        {"k": "erro", "pergunta": "O DBSCAN achou 2 grupos e algum ruído. Em qual linha está o erro?",
         "codigo": c('''
            rotulos = [0, 0, 1, -1, -1]
            print(len(set(rotulos)), "grupos")
         '''),
         "linha": 2, "correcao": 'print(len(set(rotulos) - {-1}), "grupos")', "saida": "2 grupos",
         "x": "O rótulo −1 é ruído, não um grupo. Contar os rótulos distintos sem tirá-lo dá um grupo a mais."},
        {"k": "erro", "pergunta": "Cada ponto tem 3 vizinhos (contando ele mesmo) e min_samples = 3: todos deveriam ser núcleo. Em qual linha está o erro?",
         "codigo": c('''
            import math
            pontos = [(0, 0), (0, 1), (1, 0)]
            eps, min_amostras = 1.5, 3
            nucleo = [p for p in pontos if sum(math.dist(p, q) <= eps for q in pontos) > min_amostras]
            print(len(nucleo))
         '''),
         "linha": 4, "correcao": "nucleo = [p for p in pontos if sum(math.dist(p, q) <= eps for q in pontos) >= min_amostras]", "saida": "3",
         "x": "A regra é \"pelo menos\" min_samples vizinhos: maior ou igual. Com o maior estrito, ninguém vira núcleo e tudo vira ruído."},
        {"k": "conceito", "pergunta": "Dados em formato de duas meias-luas encaixadas. Por que o DBSCAN separa melhor que o K-Means?",
         "opcoes": ["Ele agrupa por densidade e segue formas curvas; o K-Means supõe grupos redondos em volta de um centro", "Porque é mais rápido", "Porque precisa de k", "Porque usa rótulos"],
         "correta": 0,
         "x": "Além disso, o DBSCAN não pede o número de grupos e marca o ruído. Em troca, você escolhe eps e min_samples."},
        {"k": "conceito", "pergunta": "No dendrograma, há um grande salto de altura entre a fusão que deixa 3 grupos e a que deixa 2. O que isso sugere?",
         "opcoes": ["Cortar antes do salto: há 3 grupos bem separados", "Usar 1 grupo", "Usar tantos grupos quantos pontos", "Que o algoritmo falhou"],
         "correta": 0,
         "x": "Um salto grande quer dizer que a próxima fusão junta grupos distantes entre si. O corte vai logo abaixo dele."},
    ],

    # ------------------------------------------------------------------ Regularização
    "Regularização Lasso e Ridge": [
        {"k": "saida", "codigo": c('''
            w = [3.0, -4.0, 0.0]
            l1 = sum(abs(v) for v in w)
            l2 = sum(v ** 2 for v in w)
            print(l1, l2)
         '''),
         "opcoes": ["7.0 25.0", "-1.0 25.0", "7.0 5.0", "25.0 7.0"],
         "correta": 0,
         "x": "Lasso (L1) penaliza a soma dos valores absolutos; Ridge (L2), a soma dos quadrados. As duas punem pesos grandes."},
        {"k": "saida", "pergunta": "Ridge em uma dimensão: w = Σxy / (Σx² + alpha). O que acontece com o peso?",
         "codigo": c('''
            x = [1.0, 2.0, 3.0]
            y = [2.0, 4.0, 6.0]
            for alpha in [0.0, 14.0]:
                w = sum(a * b for a, b in zip(x, y)) / (sum(a * a for a in x) + alpha)
                print(alpha, w)
         '''),
         "opcoes": ["0.0 2.0\n14.0 1.0", "0.0 2.0\n14.0 2.0", "0.0 1.0\n14.0 2.0", "0.0 2.0\n14.0 0.0"],
         "correta": 0,
         "x": "O alpha encolhe o peso (de 2 para 1), mas sem zerar. Com alpha alto demais, o modelo fica simples demais (underfitting)."},
        {"k": "saida", "pergunta": "O Lasso usa um \"corte suave\" que zera pesos pequenos. O que aparece com λ = 0,5?",
         "codigo": c('''
            def soft(w, lam):
                if abs(w) <= lam:
                    return 0.0
                return w - lam if w > 0 else w + lam

            print([soft(w, 0.5) for w in [2.0, 0.3, -1.0, -0.2]])
         '''),
         "opcoes": ["[1.5, 0.0, -0.5, 0.0]", "[1.5, -0.2, -0.5, 0.3]", "[2.0, 0.0, -1.0, 0.0]", "[1.5, 0.3, -0.5, -0.2]"],
         "correta": 0,
         "x": "Pesos pequenos viram exatamente zero: o Lasso faz seleção de atributos. Os grandes só encolhem."},
        {"k": "saida", "codigo": c('''
            mse, w, alpha = 1.2, [2.0, -1.0], 0.1
            print(round(mse + alpha * sum(v ** 2 for v in w), 2))
         '''),
         "opcoes": ["1.7", "1.2", "0.7", "1.3"],
         "correta": 0,
         "x": "O custo regularizado soma o erro e a penalidade: 1,2 + 0,1 × (4 + 1). O treino equilibra os dois."},
        {"k": "lacuna", "pergunta": "Complete a penalidade L1.",
         "codigo": c('''
            w = [0.5, -2.0]
            print(sum(____(v) for v in w))
         '''),
         "opcoes": ["abs", "float", "round", "int"], "correta": 0, "saida": "2.5",
         "x": "L1 soma os tamanhos, sem sinal: |0,5| + |−2|. Sem o abs, pesos positivos e negativos se cancelariam."},
        {"k": "lacuna", "pergunta": "Complete o alpha que encolhe o peso de 1,0 para 0,5.",
         "codigo": c('''
            x = [1.0, 2.0]
            y = [1.0, 2.0]
            alpha = ____
            w = sum(a * b for a, b in zip(x, y)) / (sum(a * a for a in x) + alpha)
            print(w)
         '''),
         "opcoes": ["5", "0", "1", "10"], "correta": 0, "saida": "0.5",
         "x": "Σxy = 5 e Σx² = 5: com alpha = 5, w = 5/10. Quanto maior o alpha, menor o peso."},
        {"k": "erro", "codigo": c('''
            mse, w, alpha = 1.0, [3.0], 0.1
            custo = mse - alpha * sum(v ** 2 for v in w)
            print(round(custo, 2))
         '''),
         "linha": 2, "correcao": "custo = mse + alpha * sum(v ** 2 for v in w)", "saida": "1.9",
         "x": "Com o sinal de menos, a \"penalidade\" vira prêmio: o treino seria incentivado a aumentar os pesos, o contrário do que se quer."},
        {"k": "erro", "pergunta": "O código deveria calcular a penalidade L2 (Ridge). Em qual linha está o erro?",
         "codigo": c('''
            w = [3.0, -4.0]
            l2 = sum(abs(v) for v in w)
            print(l2)
         '''),
         "linha": 2, "correcao": "l2 = sum(v ** 2 for v in w)", "saida": "25.0",
         "x": "Soma de absolutos é a L1 (Lasso). A L2 (Ridge) eleva ao quadrado."},
        {"k": "conceito", "pergunta": "Você tem 500 atributos e suspeita que só uns 20 importam. Qual regularização ajuda a selecionar?",
         "opcoes": ["Lasso (L1), que zera os pesos dos atributos inúteis", "Ridge (L2), que zera pesos", "Nenhuma", "Aumentar a taxa de aprendizado"],
         "correta": 0,
         "x": "Ridge encolhe todos sem zerar; Lasso zera e, de quebra, seleciona. Elastic Net mistura os dois."},
        {"k": "conceito", "pergunta": "Por que padronizar os atributos antes de regularizar?",
         "opcoes": ["A penalidade compara os tamanhos dos pesos; com escalas diferentes, ela puniria os atributos de forma desigual", "Porque o modelo fica mais rápido", "Porque sem isso o Lasso não roda", "Não precisa"],
         "correta": 0,
         "x": "Um atributo em reais tem peso pequeno; o mesmo atributo em milhões, peso grande. Sem padronizar, a penalidade depende da unidade de medida."},
    ],

    # ------------------------------------------------------------------ Anomalias
    "Detecção de anomalias": [
        {"k": "saida", "codigo": c('''
            import statistics as st
            x = [10, 11, 9, 10, 12, 95]
            med = st.median(x)
            mad = st.median([abs(v - med) for v in x])
            print(med, mad, round((95 - med) / mad, 1))
         '''),
         "opcoes": ["10.5 1.0 84.5", "24.5 31.5 2.2", "10.5 1.5 56.3", "10 1 85"],
         "correta": 0,
         "x": "Mediana e MAD (mediana dos desvios absolutos) mal se mexem com o 95. O z-score robusto o aponta como anomalia sem dúvida."},
        {"k": "saida", "pergunta": "O mesmo dado com o z-score comum (média e desvio). O que aparece?",
         "codigo": c('''
            import statistics as st
            x = [10, 11, 9, 10, 12, 95]
            z = (95 - st.mean(x)) / st.pstdev(x)
            print(round(z, 2))
         '''),
         "opcoes": ["2.24", "84.5", "3.5", "0.0"],
         "correta": 0,
         "x": "O próprio 95 puxa a média e infla o desvio: o z dele fica abaixo de 3 e ele escapa (efeito de mascaramento). Por isso, mediana e MAD."},
        {"k": "saida", "pergunta": "A equipe consegue investigar 2 alertas por dia. Quais casos entram?",
         "codigo": c('''
            escores = [0.2, 0.9, 0.4, 0.95, 0.1, 0.7]
            capacidade = 2
            alertas = sorted(range(len(escores)), key=lambda i: escores[i], reverse=True)[:capacidade]
            print(sorted(alertas))
         '''),
         "opcoes": ["[1, 3]", "[3, 1]", "[0, 4]", "[3, 5]"],
         "correta": 0,
         "x": "O limiar de alerta deve caber na capacidade de investigação: os 2 escores mais altos. Alertas demais são ignorados."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([10, 11, 9, 10, 12, 95])
            limite = np.percentile(x, 95)
            print(x[x > limite])
         '''),
         "opcoes": ["[95]", "[12 95]", "[]", "[10 11 9 10 12]"],
         "correta": 0,
         "x": "Um corte por percentil marca o topo da distribuição. É simples, mas sempre aponta uma fração fixa, haja anomalia ou não."},
        {"k": "lacuna", "pergunta": "Complete com a medida de centro que resiste a valores extremos.",
         "codigo": c('''
            import statistics as st
            x = [3, 100, 4, 5]
            print(st.____(x))
         '''),
         "opcoes": ["median", "mean", "mode", "pstdev"], "correta": 0, "saida": "4.5",
         "x": "A mediana fica no meio da lista ordenada (4 e 5); a média seria 28, puxada pelo 100."},
        {"k": "lacuna", "pergunta": "Complete o MAD (mediana dos desvios absolutos).",
         "codigo": c('''
            import statistics as st
            x = [10, 12, 11, 40]
            med = st.median(x)
            mad = st.median([____(v - med) for v in x])
            print(mad)
         '''),
         "opcoes": ["abs", "round", "float", "int"], "correta": 0, "saida": "1.0",
         "x": "O MAD é a versão robusta do desvio padrão. O z robusto fica (x − mediana) / MAD."},
        {"k": "erro", "pergunta": "O 95 deveria ser apontado como anomalia. Em qual linha está o erro?",
         "codigo": c('''
            import statistics as st
            x = [10, 11, 9, 10, 12, 95]
            centro, escala = st.mean(x), st.pstdev(x)
            print([v for v in x if abs(v - centro) / escala > 3])
         '''),
         "linha": 3, "correcao": "centro, escala = st.median(x), st.median([abs(v - st.median(x)) for v in x])", "saida": "[95]",
         "x": "Média e desvio são contaminados pela própria anomalia, que fica escondida. Com mediana e MAD, ela aparece."},
        {"k": "erro", "pergunta": "Os alertas deveriam ser os 2 maiores escores. Em qual linha está o erro?",
         "codigo": c('''
            escores = [0.2, 0.9, 0.4, 0.95]
            alertas = sorted(escores)[:2]
            print(alertas)
         '''),
         "linha": 2, "correcao": "alertas = sorted(escores, reverse=True)[:2]", "saida": "[0.95, 0.9]",
         "x": "<code>sorted</code> ordena do menor para o maior: sem <code>reverse=True</code>, os alertas seriam os casos mais normais."},
        {"k": "conceito", "pergunta": "Você tem milhões de transações e só 12 fraudes confirmadas. Qual abordagem faz sentido para começar?",
         "opcoes": ["Aprender o comportamento normal e apontar o que foge dele (não supervisionado)", "Treinar um classificador só com as 12 fraudes", "Descartar o problema", "Usar acurácia como métrica"],
         "correta": 0,
         "x": "Com tão poucos exemplos rotulados, aprender \"o que é fraude\" é difícil. Aprender \"o que é normal\" é mais viável."},
        {"k": "conceito", "pergunta": "No Isolation Forest, por que um ponto anômalo recebe escore alto?",
         "opcoes": ["Ele é isolado com poucos cortes aleatórios, porque está longe dos outros", "Porque tem o maior valor da coluna", "Porque está no centro dos dados", "Porque foi rotulado como anomalia"],
         "correta": 0,
         "x": "Pontos normais vivem em regiões cheias e precisam de muitos cortes para ficar sozinhos. Os estranhos se isolam rápido."},
    ],

    # ------------------------------------------------------------------ Escalonamento
    "Normalização e padronização": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([10.0, 20.0, 30.0])
            z = (x - x.mean()) / x.std()
            print(np.round(z, 3))
         '''),
         "opcoes": ["[-1.225  0.     1.225]", "[0.  0.5 1. ]", "[-10.   0.  10.]", "[-1.  0.  1.]"],
         "correta": 0,
         "x": "Padronização (z-score): média 0 e desvio 1. Cada valor vira \"quantos desvios está da média\"."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([5.0, 10.0, 25.0])
            print((x - x.min()) / (x.max() - x.min()))
         '''),
         "opcoes": ["[0.   0.25 1.  ]", "[0.2 0.4 1. ]", "[-1.  0.  1.]", "[0.   0.5  1.  ]"],
         "correta": 0,
         "x": "Min-max leva tudo para [0, 1]: o menor vira 0 e o maior, 1. Bom quando você precisa de uma faixa fixa (ex.: pixels)."},
        {"k": "saida", "pergunta": "Escalonamento robusto, com mediana e IQR. O que aparece?",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 2.0, 3.0, 4.0, 100.0])
            q1, med, q3 = np.percentile(x, [25, 50, 75])
            print((x - med) / (q3 - q1))
         '''),
         "opcoes": ["[-1.  -0.5  0.   0.5 48.5]", "[0.   0.01 0.02 0.03 1.  ]", "[-0.5 -0.5  0.   0.5  0.5]", "[-1.  -0.5  0.   0.5  1. ]"],
         "correta": 0,
         "x": "Mediana e IQR não se deixam levar pelo 100: os valores normais ficam numa faixa útil e o extremo continua visível. É o <code>RobustScaler</code>."},
        {"k": "saida", "pergunta": "Um dado novo (40) transformado com a média e o desvio do treino. O que aparece?",
         "codigo": c('''
            treino = [10.0, 20.0, 30.0]
            media = sum(treino) / 3
            dp = (sum((v - media) ** 2 for v in treino) / 3) ** 0.5
            print(round((40.0 - media) / dp, 3))
         '''),
         "opcoes": ["2.449", "0.0", "1.0", "20.0"],
         "correta": 0,
         "x": "Dados novos usam os números aprendidos no treino. Um valor fora da faixa do treino simplesmente vira um z maior."},
        {"k": "lacuna", "pergunta": "Complete o min-max.",
         "codigo": c('''
            x = [2.0, 4.0, 6.0]
            lo, hi = min(x), max(x)
            print([(v - lo) / (hi ____ lo) for v in x])
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "[0.0, 0.5, 1.0]",
         "x": "(v − mínimo) / (máximo − mínimo): a amplitude no denominador põe tudo entre 0 e 1."},
        {"k": "lacuna", "pergunta": "Complete a padronização.",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 3.0])
            print((x - x.mean()) / x.____())
         '''),
         "opcoes": ["std", "mean", "max", "sum"], "correta": 0, "saida": "[-1.  1.]",
         "x": "Divide pelo desvio padrão. Assim, atributos em escalas diferentes (anos, reais, metros) passam a ser comparáveis."},
        {"k": "erro", "pergunta": "O escalonamento deveria usar a média do treino. Em qual linha está o erro?",
         "codigo": c('''
            treino, teste = [10.0, 20.0, 30.0], [40.0]
            base = teste
            media = sum(base) / len(base)
            print(teste[0] - media)
         '''),
         "linha": 2, "correcao": "base = treino", "saida": "20.0",
         "x": "Ajustar o escalonador no teste vaza informação e muda a escala entre treino e teste. Ajuste no treino; aplique nos dois."},
        {"k": "erro", "codigo": c('''
            x = [2.0, 4.0, 6.0]
            print([(v - min(x)) / (max(x) - max(x)) for v in x])
         '''),
         "linha": 2, "correcao": "print([(v - min(x)) / (max(x) - min(x)) for v in x])", "saida": "[0.0, 0.5, 1.0]",
         "x": "<code>max − max</code> é zero: <code>ZeroDivisionError</code>. O denominador é a amplitude, máximo − mínimo."},
        {"k": "conceito", "pergunta": "Qual destes modelos NÃO precisa de escalonamento?",
         "opcoes": ["Árvore de decisão (e florestas)", "KNN", "SVM", "Rede neural"],
         "correta": 0,
         "x": "Modelos de distância (KNN, K-Means), de gradiente (redes neurais) ou com regularização (Ridge, Lasso, SVM) dependem da escala; árvores não."},
        {"k": "conceito", "pergunta": "Você padronizou o dataset inteiro e só depois separou o teste. O que aconteceu?",
         "opcoes": ["Vazamento: a média e o desvio já incluíam o teste", "Nada: padronizar não muda os dados", "O modelo ficou mais rápido", "O teste ficou maior"],
         "correta": 0,
         "x": "O efeito costuma ser pequeno, mas é um mau hábito que, em outros passos (seleção, alvo), vira um grande problema. Pipeline resolve."},
    ],

    # ------------------------------------------------------------------ Desbalanceamento
    "Dados desbalanceados (SMOTE)": [
        {"k": "saida", "pergunta": "Pesos de classe \"balanceados\": n / (2 × n_da_classe). O que aparece?",
         "codigo": c('''
            n_neg, n_pos = 900, 100
            n = n_neg + n_pos
            print(n / (2 * n_neg), n / (2 * n_pos))
         '''),
         "opcoes": ["0.5555555555555556 5.0", "5.0 0.5555555555555556", "0.9 0.1", "1.0 1.0"],
         "correta": 0,
         "x": "Cada erro na classe rara pesa 9 vezes mais que um erro na comum. É o <code>class_weight=\"balanced\"</code>, sem mexer nos dados."},
        {"k": "saida", "pergunta": "O SMOTE cria um exemplo novo entre dois exemplos da classe rara. O que aparece com t = 0,25?",
         "codigo": c('''
            a = (1.0, 2.0)
            b = (3.0, 6.0)
            t = 0.25
            novo = tuple(x + t * (y - x) for x, y in zip(a, b))
            print(novo)
         '''),
         "opcoes": ["(1.5, 3.0)", "(2.0, 4.0)", "(0.5, 1.0)", "(4.0, 8.0)"],
         "correta": 0,
         "x": "O ponto sintético fica no segmento entre um exemplo e um vizinho da mesma classe: 25% do caminho de a até b."},
        {"k": "saida", "codigo": c('''
            pos = ["p1", "p2"]
            neg = ["n"] * 6
            pos_aumentado = pos * 3
            print(len(pos_aumentado), len(neg))
         '''),
         "opcoes": ["6 6", "2 6", "3 6", "6 2"],
         "correta": 0,
         "x": "Reamostragem simples: repetir a classe rara até equilibrar. Funciona, mas exemplos repetidos podem levar o modelo a decorá-los."},
        {"k": "saida", "codigo": c('''
            probs = [0.05, 0.15, 0.35, 0.6]
            print(sum(p >= 0.5 for p in probs), sum(p >= 0.2 for p in probs))
         '''),
         "opcoes": ["1 2", "2 1", "1 4", "0 2"],
         "correta": 0,
         "x": "Com classes raras, o modelo dá probabilidades baixas, e o limiar 0,5 acha poucos casos. Ajustar o limiar resolve muito sem tocar nos dados."},
        {"k": "lacuna", "pergunta": "Complete para sortear o fator de interpolação do SMOTE (entre 0 e 1).",
         "codigo": c('''
            import random
            rng = random.Random(0)
            t = rng.____()
            print(0 <= t < 1)
         '''),
         "opcoes": ["random", "randint", "choice", "shuffle"], "correta": 0, "saida": "True",
         "x": "<code>random()</code> devolve um float em [0, 1). Cada exemplo sintético usa um t sorteado."},
        {"k": "lacuna", "pergunta": "Complete para repetir a classe rara 3 vezes.",
         "codigo": c('''
            pos = ["p1", "p2"]
            neg = ["n"] * 6
            pos_aumentado = pos ____ 3
            print(len(pos_aumentado) == len(neg))
         '''),
         "opcoes": ["*", "+", "**", "-"], "correta": 0, "saida": "True",
         "x": "Lista × número repete a lista. Na reamostragem real, sorteia-se com reposição (<code>RandomOverSampler</code>)."},
        {"k": "erro", "pergunta": "A classe positiva (rara) deveria ganhar peso 9. Em qual linha está o erro?",
         "codigo": c('''
            n_neg, n_pos = 900, 100
            peso_pos = n_pos / n_neg
            print(round(peso_pos, 2))
         '''),
         "linha": 2, "correcao": "peso_pos = n_neg / n_pos", "saida": "9.0",
         "x": "O peso compensa a raridade: a classe com menos exemplos recebe o peso maior. Invertido, o desequilíbrio piora."},
        {"k": "erro", "pergunta": "O exemplo sintético deveria ficar no meio do caminho entre a e b. Em qual linha está o erro?",
         "codigo": c('''
            a, b, t = 1.0, 3.0, 0.5
            novo = a + t * (a - b)
            print(novo)
         '''),
         "linha": 2, "correcao": "novo = a + t * (b - a)", "saida": "2.0",
         "x": "A direção é de a para b: <code>a + t × (b − a)</code>. Com a subtração invertida, o ponto vai para fora do segmento."},
        {"k": "conceito", "pergunta": "Por que o SMOTE (e qualquer reamostragem) só pode ser aplicado no treino?",
         "opcoes": ["No teste, exemplos sintéticos dariam uma nota falsa; o teste precisa refletir a proporção real", "Porque o SMOTE é lento", "Porque o teste já é balanceado", "Pode aplicar nos dois"],
         "correta": 0,
         "x": "Faça a divisão primeiro e reamostre só o treino (de preferência dentro do pipeline, em cada rodada da validação)."},
        {"k": "conceito", "pergunta": "Com 1% de casos positivos, qual é o primeiro passo?",
         "opcoes": ["Trocar a métrica (precisão, recall, F1, PR-AUC) antes de mexer nos dados", "Aplicar SMOTE imediatamente", "Remover os negativos", "Usar a acurácia"],
         "correta": 0,
         "x": "Com a métrica certa, você vê o problema de verdade. Muitas vezes, pesos de classe e ajuste de limiar bastam."},
    ],

    # ------------------------------------------------------------------ Seleção
    "Seleção de atributos": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 2, 3], "b": [7, 7, 7], "c": [0, 1, 0]})
            print([col for col in df.columns if df[col].nunique() == 1])
         '''),
         "opcoes": ["['b']", "['a']", "['c']", "[]"],
         "correta": 0,
         "x": "Coluna constante não ajuda a distinguir nada: é a primeira a sair."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cm": [150, 160, 170], "m": [1.5, 1.6, 1.7], "peso": [50, 70, 60]})
            print(round(df["cm"].corr(df["m"]), 2), round(df["cm"].corr(df["peso"]), 2))
         '''),
         "opcoes": ["1.0 0.5", "0.5 1.0", "1.0 1.0", "0.0 0.5"],
         "correta": 0,
         "x": "Altura em cm e em m são a mesma informação (correlação 1): uma é redundante. Já o peso traz informação nova."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": [1, 2], "x_copia": [1, 2], "y": [3, 1]})
            print(df.T.duplicated().tolist())
         '''),
         "opcoes": ["[False, True, False]", "[False, False, False]", "[True, True, False]", "[False, False, True]"],
         "correta": 0,
         "x": "Transpondo, cada coluna vira uma linha, e o <code>duplicated</code> acha as colunas idênticas."},
        {"k": "saida", "pergunta": "Pesos de um modelo com Lasso. Quais atributos ficam?",
         "codigo": c('''
            coef = {"idade": 0.8, "cep": 0.0, "renda": -1.2, "cor_tela": 0.0}
            print([k for k, v in coef.items() if v != 0])
         '''),
         "opcoes": ["['idade', 'renda']", "['cep', 'cor_tela']", "['renda']", "['idade', 'cep', 'renda', 'cor_tela']"],
         "correta": 0,
         "x": "Método embutido: o próprio treino (com L1) zera os pesos inúteis. O sinal negativo da renda não importa; o que importa é não ser zero."},
        {"k": "lacuna", "pergunta": "Complete para manter só as colunas com mais de um valor distinto.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 1, 1], "b": [1, 2, 3]})
            print(df.loc[:, df.____() > 1].columns.tolist())
         '''),
         "opcoes": ["nunique", "count", "sum", "min"], "correta": 0, "saida": "['b']",
         "x": "<code>nunique</code> conta os valores distintos de cada coluna; a máscara mantém as que variam."},
        {"k": "lacuna", "pergunta": "Complete para achar os atributos muito correlacionados com x1, positiva ou negativamente.",
         "codigo": c('''
            corr = {"x2": 0.98, "x3": -0.97, "x4": 0.1}
            redundantes = [k for k, v in corr.items() if ____(v) > 0.95]
            print(redundantes)
         '''),
         "opcoes": ["abs", "float", "round", "int"], "correta": 0, "saida": "['x2', 'x3']",
         "x": "Correlação −0,97 é tão forte quanto +0,97: um atributo é quase o outro, com sinal trocado."},
        {"k": "erro", "pergunta": "A seleção deveria olhar só o treino. Em qual linha está o erro?",
         "codigo": c('''
            treino = {"a": [1, 2], "b": [5, 5]}
            teste = {"a": [3], "b": [9]}
            todos = {k: treino[k] + teste[k] for k in treino}
            constantes = [k for k, v in todos.items() if len(set(v)) == 1]
            print(constantes)
         '''),
         "linha": 4, "correcao": "constantes = [k for k, v in treino.items() if len(set(v)) == 1]", "saida": "['b']",
         "x": "Qualquer decisão tomada olhando o teste é vazamento, até a seleção de atributos. Selecione dentro do treino (ou de cada rodada da validação)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 2], "b": [7, 7]})
            df = df.drop("b")
            print(df.columns.tolist())
         '''),
         "linha": 3, "correcao": 'df = df.drop(columns="b")', "saida": "['a']",
         "x": "Por padrão, <code>drop</code> remove linhas pelo índice, e não existe a linha \"b\": <code>KeyError</code>. Para colunas, use <code>columns=</code>."},
        {"k": "conceito", "pergunta": "Lasso, que zera pesos durante o treino, é um método de seleção:",
         "opcoes": ["Embutido: a seleção acontece dentro do treino", "De filtro: olha cada coluna sozinha antes do treino", "De empacotamento (wrapper), como o RFE", "Não é seleção"],
         "correta": 0,
         "x": "Filtros (correlação, variância) são rápidos e ignoram o modelo. RFE treina várias vezes, tirando o pior. Embutidos selecionam enquanto treinam."},
        {"k": "conceito", "pergunta": "Por que remover colunas redundantes, mesmo que o modelo aceite todas?",
         "opcoes": ["Modelo mais simples, treino mais rápido e importâncias mais fáceis de interpretar", "Porque colunas redundantes dão erro", "Para o dataset parecer menor", "Não há motivo"],
         "correta": 0,
         "x": "Duas colunas quase iguais dividem a importância entre si e confundem a interpretação, sem trazer informação nova."},
    ],

    # ------------------------------------------------------------------ Vazamento
    "Vazamento de dados (data leakage)": [
        {"k": "saida", "pergunta": "Correlação de cada coluna com o alvo (atrasou o pagamento). O que aparece?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"y": [0, 1, 0, 1], "pagou_multa": [0, 1, 0, 1], "idade": [30, 41, 25, 52]})
            print(df.corr().loc["y"].round(2).to_dict())
         '''),
         "opcoes": ["{'y': 1.0, 'pagou_multa': 1.0, 'idade': 0.91}", "{'y': 1.0, 'pagou_multa': 0.0, 'idade': 0.91}", "{'y': 0.0, 'pagou_multa': 1.0, 'idade': 0.5}", "{'y': 1.0, 'pagou_multa': 0.5, 'idade': 1.0}"],
         "correta": 0,
         "x": "Correlação perfeita com o alvo é um alerta: a multa só existe depois do atraso. É a resposta disfarçada de atributo."},
        {"k": "saida", "codigo": c('''
            from datetime import date
            corte = date(2025, 6, 30)
            registros = [date(2025, 5, 1), date(2025, 7, 2), date(2025, 6, 15)]
            treino = [d for d in registros if d <= corte]
            print(len(treino), max(treino))
         '''),
         "opcoes": ["2 2025-06-15", "3 2025-07-02", "2 2025-07-02", "1 2025-05-01"],
         "correta": 0,
         "x": "A divisão temporal garante que o treino só tenha o passado em relação ao corte. Nada de julho pode ensinar o modelo que vai prever julho."},
        {"k": "saida", "codigo": c('''
            treino = ["a", "b", "c", "d"]
            teste = ["e", "b"]
            print(len(set(treino) & set(teste)) / len(teste))
         '''),
         "opcoes": ["0.5", "0.0", "1.0", "0.25"],
         "correta": 0,
         "x": "Metade do teste também está no treino: o modelo é avaliado em exemplos que já viu. Remova duplicados antes de separar."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"paciente": [1, 1, 2, 3, 3], "exame": range(5)})
            treino = df.iloc[:4]
            teste = df.iloc[4:]
            print(set(treino["paciente"]) & set(teste["paciente"]))
         '''),
         "opcoes": ["{3}", "set()", "{1, 3}", "{1, 2, 3}"],
         "correta": 0,
         "x": "O paciente 3 tem exames dos dois lados. O modelo aprende particularidades dele e a nota não vale para pacientes novos. Separe por paciente."},
        {"k": "lacuna", "pergunta": "Para prever o atraso, tire também a coluna que só existe depois dele.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": [30], "pagou_multa": [1], "atrasou": [1]})
            X = df.drop(columns=["atrasou", ____])
            print(X.columns.tolist())
         '''),
         "opcoes": ['"pagou_multa"', '"idade"', '"atrasou"', "[]"], "correta": 0, "saida": "['idade']",
         "x": "Pergunta de ouro: essa informação existiria no momento em que a previsão vai ser feita? Se não, ela sai."},
        {"k": "lacuna", "pergunta": "Complete para o teste ter só datas depois do corte.",
         "codigo": c('''
            from datetime import date
            corte = date(2025, 6, 30)
            datas = [date(2025, 5, 1), date(2025, 7, 2)]
            teste = [d for d in datas if d ____ corte]
            print(teste)
         '''),
         "opcoes": [">", "<=", "<", "=="], "correta": 0, "saida": "[datetime.date(2025, 7, 2)]",
         "x": "Treino até o corte, teste depois dele. Assim a avaliação simula o uso real: prever o futuro com o passado."},
        {"k": "erro", "pergunta": "A média do pré-processamento deveria vir só do treino. Em qual linha está o erro?",
         "codigo": c('''
            dados = [1.0, 2.0, 3.0, 100.0]
            treino, teste = dados[:3], dados[3:]
            media = sum(dados) / len(dados)
            print(media)
         '''),
         "linha": 3, "correcao": "media = sum(treino) / len(treino)", "saida": "2.0",
         "x": "Calcular estatísticas com todos os dados leva informação do teste (o 100) para o treino. Ajuste sempre só no treino."},
        {"k": "erro", "pergunta": "A média móvel deveria usar só o passado (para prever o próximo valor). Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            media = s.rolling(3, center=True).mean()
            print(media.tolist())
         '''),
         "linha": 3, "correcao": "media = s.rolling(3).mean()", "saida": "[nan, nan, 20.0, 30.0]",
         "x": "Com <code>center=True</code>, a janela inclui o valor seguinte: vazamento do futuro. A janela padrão olha só para trás."},
        {"k": "conceito", "pergunta": "Seu primeiro modelo de cancelamento deu AUC de 0,99. Qual deve ser a primeira reação?",
         "opcoes": ["Desconfiar e procurar vazamento antes de comemorar", "Colocar em produção", "Publicar o resultado", "Treinar mais"],
         "correta": 0,
         "x": "Resultado bom demais costuma ser vazamento: uma coluna que conhece a resposta, duplicados entre treino e teste ou mistura temporal."},
        {"k": "conceito", "pergunta": "Qual é a melhor defesa contra vazamento no pré-processamento?",
         "opcoes": ["Colocar tudo num Pipeline ajustado só no treino de cada divisão", "Preprocessar o dataset inteiro antes de dividir", "Usar mais dados", "Usar um modelo mais simples"],
         "correta": 0,
         "x": "Com o pipeline, imputação, escalonamento, seleção e encoding aprendem só com o treino, até dentro da validação cruzada."},
    ],

    # ------------------------------------------------------------------ Séries com ML
    "Séries temporais com ML": [
        {"k": "saida", "pergunta": "A série vira uma tabela com defasagens (lags). O que aparece?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 9, 11])
            df = pd.DataFrame({"y": s, "lag1": s.shift(1), "lag2": s.shift(2)})
            print(df.dropna().values.tolist())
         '''),
         "opcoes": ["[[9.0, 7.0, 5.0], [11.0, 9.0, 7.0]]", "[[5, 7, 9], [7, 9, 11]]", "[[9.0, 11.0, 7.0]]", "[[7.0, 5.0, 0.0], [9.0, 7.0, 5.0], [11.0, 9.0, 7.0]]"],
         "correta": 0,
         "x": "Cada linha diz \"o valor de hoje, ontem e anteontem\". Com isso, qualquer modelo tabular (árvores, boosting) prevê séries."},
        {"k": "saida", "pergunta": "O baseline ingênuo prevê que amanhã será igual a hoje. Qual é o erro médio dele?",
         "codigo": c('''
            real = [100, 110, 105, 120]
            ingenuo = real[:-1]
            erros = [abs(a - b) for a, b in zip(real[1:], ingenuo)]
            print(erros, sum(erros) / len(erros))
         '''),
         "opcoes": ["[10, 5, 15] 10.0", "[10, 5, 15] 30", "[0, 0, 0] 0.0", "[110, 105, 120] 111.67"],
         "correta": 0,
         "x": "Esse é o número a vencer. Um modelo com erro médio acima de 10 é pior que copiar o valor de ontem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            print(s.shift(1).rolling(2).mean().tolist())
         '''),
         "opcoes": ["[nan, nan, 15.0, 25.0]", "[nan, 15.0, 25.0, 35.0]", "[15.0, 25.0, 35.0, nan]", "[10.0, 15.0, 25.0, 35.0]"],
         "correta": 0,
         "x": "Primeiro o <code>shift(1)</code>, depois a janela: a média móvel de cada linha usa só os dias anteriores. Sem o shift, ela incluiria o próprio valor a prever."},
        {"k": "saida", "pergunta": "Validação que avança no tempo. O que aparece?",
         "codigo": c('''
            for fim_treino in [4, 6, 8]:
                print(list(range(fim_treino))[-1], list(range(fim_treino, fim_treino + 2)))
         '''),
         "opcoes": ["3 [4, 5]\n5 [6, 7]\n7 [8, 9]", "4 [4, 5]\n6 [6, 7]\n8 [8, 9]", "3 [0, 1]\n5 [2, 3]\n7 [4, 5]", "0 [4, 5]\n0 [6, 7]\n0 [8, 9]"],
         "correta": 0,
         "x": "Em cada rodada, o treino vai até um ponto e a validação é o trecho logo depois. É o <code>TimeSeriesSplit</code>."},
        {"k": "lacuna", "pergunta": "Complete para criar a defasagem de 7 dias (o valor da semana passada).",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(range(10))
            print(s.shift(____).iloc[9])
         '''),
         "opcoes": ["7", "-7", "1", "3"], "correta": 0, "saida": "2.0",
         "x": "No dia 9, o lag de 7 dias traz o valor do dia 2. Com dados diários, o lag 7 captura a sazonalidade semanal."},
        {"k": "lacuna", "pergunta": "Complete para tirar o dia do mês de cada data.",
         "codigo": c('''
            import pandas as pd
            datas = pd.date_range("2025-12-01", periods=3, freq="D")
            print(datas.____.tolist())
         '''),
         "opcoes": ["day", "month", "dayofweek", "year"], "correta": 0, "saida": "[1, 2, 3]",
         "x": "Atributos de calendário (dia, mês, dia da semana, feriado) ajudam a captar padrões que se repetem."},
        {"k": "erro", "pergunta": "A defasagem deveria trazer o valor de ontem. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 9])
            lag1 = s.shift(-1)
            print(lag1.tolist())
         '''),
         "linha": 3, "correcao": "lag1 = s.shift(1)", "saida": "[nan, 5.0, 7.0]",
         "x": "<code>shift(-1)</code> traz o valor de amanhã: o modelo \"colaria\" a resposta. Em produção, amanhã ainda não existe."},
        {"k": "erro", "pergunta": "O teste deveria vir inteiro depois do treino. Em qual linha está o erro?",
         "codigo": c('''
            dias = list(range(10))
            treino, teste = dias[:8], dias[7:]
            print(max(treino) < min(teste))
         '''),
         "linha": 2, "correcao": "treino, teste = dias[:8], dias[8:]", "saida": "True",
         "x": "O dia 7 está nos dois lados. Em séries, treino e teste se separam por um corte no tempo, sem sobreposição."},
        {"k": "conceito", "pergunta": "Seu modelo de vendas tem erro médio 12; prever \"igual a ontem\" tem erro 10. O que concluir?",
         "opcoes": ["O modelo ainda não vale a pena: perde para a regra mais simples", "O modelo é ótimo", "O baseline está errado", "Erros não se comparam"],
         "correta": 0,
         "x": "Sempre compare com baselines ingênuos (ontem, mesma semana do ano passado, média móvel). Muitas séries são difíceis de bater."},
        {"k": "conceito", "pergunta": "Como validar um modelo de previsão de demanda?",
         "opcoes": ["Avançando no tempo: treina até um ponto, valida no período seguinte e repete", "Com k-fold embaralhado", "Testando no próprio treino", "Com uma divisão aleatória 80/20"],
         "correta": 0,
         "x": "A validação precisa respeitar a ordem do tempo, como acontece em produção."},
    ],

    # ------------------------------------------------------------------ Importância
    "Importância de atributos": [
        {"k": "saida", "pergunta": "Importância por permutação: bagunce uma coluna e veja quanto o erro piora. O que aparece?",
         "codigo": c('''
            X = [[1, 5], [2, 3], [3, 8], [4, 1]]
            y = [2, 4, 6, 8]

            def modelo(x):
                return 2 * x[0]          # só usa o 1º atributo

            def erro(X):
                return sum(abs(modelo(x) - t) for x, t in zip(X, y))

            base = erro(X)
            for j in range(2):
                col = [x[j] for x in X][::-1]          # bagunça a coluna j (aqui, invertendo)
                Xp = [x[:j] + [v] + x[j + 1:] for x, v in zip(X, col)]
                print(j, erro(Xp) - base)
         '''),
         "opcoes": ["0 16\n1 0", "0 0\n1 16", "0 16\n1 16", "0 0\n1 0"],
         "correta": 0,
         "x": "Bagunçar o atributo que o modelo usa estraga as previsões (o erro sobe 16); bagunçar o que ele ignora não muda nada. Funciona com qualquer modelo."},
        {"k": "saida", "codigo": c('''
            ganhos = {"renda": 30.0, "idade": 15.0, "cep": 5.0}
            total = sum(ganhos.values())
            print({k: v / total for k, v in ganhos.items()})
         '''),
         "opcoes": ["{'renda': 0.6, 'idade': 0.3, 'cep': 0.1}", "{'renda': 30.0, 'idade': 15.0, 'cep': 5.0}", "{'renda': 1.0, 'idade': 0.5, 'cep': 0.17}", "{'renda': 0.33, 'idade': 0.33, 'cep': 0.33}"],
         "correta": 0,
         "x": "A importância das árvores soma quanto cada atributo reduziu a impureza, normalizado para somar 1. Ela favorece atributos com muitos valores distintos, por isso a permutação é uma boa conferência."},
        {"k": "saida", "codigo": c('''
            imp = {"renda": 0.42, "idade": 0.31, "cep": 0.02, "dia": 0.25}
            print(sorted(imp, key=imp.get, reverse=True)[:2])
         '''),
         "opcoes": ["['renda', 'idade']", "['cep', 'dia']", "['renda', 'dia']", "['idade', 'renda']"],
         "correta": 0,
         "x": "O ranking das importâncias mostra em que o modelo se apoia. Use para depurar e explicar, não para concluir causas."},
        {"k": "saida", "pergunta": "A mesma informação em duas colunas idênticas. Como a regressão divide o peso entre elas?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 1.0], [2.0, 2.0], [3.0, 3.0]])
            y = np.array([2.0, 4.0, 6.0])
            w = np.linalg.lstsq(X, y, rcond=None)[0]
            print(np.round(w, 2))
         '''),
         "opcoes": ["[1. 1.]", "[2. 0.]", "[0. 2.]", "[2. 2.]"],
         "correta": 0,
         "x": "Colunas correlacionadas dividem o crédito: cada uma parece valer metade, embora a informação seja importante. Ao ler importâncias, olhe os grupos de atributos parecidos juntos."},
        {"k": "lacuna", "pergunta": "Complete para bagunçar a coluna (sem perder nenhum valor).",
         "codigo": c('''
            import random
            col = [1, 2, 3, 4, 5]
            random.Random(42).____(col)
            print(sorted(col) == [1, 2, 3, 4, 5], len(col))
         '''),
         "opcoes": ["shuffle", "sample", "randint", "seed"], "correta": 0, "saida": "True 5",
         "x": "Embaralhar mantém a distribuição da coluna e só quebra a ligação dela com o alvo. É isso que a permutação mede."},
        {"k": "lacuna", "pergunta": "Complete a importância: quanto o erro piorou ao bagunçar a coluna.",
         "codigo": c('''
            erro_base, erro_embaralhado = 3.0, 9.5
            importancia = erro_embaralhado ____ erro_base
            print(importancia)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "6.5",
         "x": "Importância por permutação = erro com a coluna bagunçada − erro original. Perto de zero: o modelo não depende dela."},
        {"k": "erro", "pergunta": "As importâncias deveriam somar 1. Em qual linha está o erro?",
         "codigo": c('''
            ganhos = {"a": 30.0, "b": 10.0}
            total = max(ganhos.values())
            print({k: v / total for k, v in ganhos.items()})
         '''),
         "linha": 2, "correcao": "total = sum(ganhos.values())", "saida": "{'a': 0.75, 'b': 0.25}",
         "x": "Normalizar é dividir pela soma, para cada atributo virar uma fração do total."},
        {"k": "erro", "pergunta": "O programa deveria mostrar os 2 atributos mais importantes. Em qual linha está o erro?",
         "codigo": c('''
            imp = {"renda": 0.42, "cep": 0.02, "idade": 0.31}
            print(sorted(imp, key=imp.get)[:2])
         '''),
         "linha": 2, "correcao": "print(sorted(imp, key=imp.get, reverse=True)[:2])", "saida": "['renda', 'idade']",
         "x": "Sem <code>reverse=True</code>, a lista começa pelos menos importantes."},
        {"k": "conceito", "pergunta": "\"Número de chamados ao suporte\" tem alta importância para prever cancelamento. Isso prova que os chamados causam o cancelamento?",
         "opcoes": ["Não: o modelo depende dele para prever, mas dependência não é causa", "Sim, sempre", "Sim, se a importância for maior que 0,5", "Só se for importância por permutação"],
         "correta": 0,
         "x": "Talvez o cliente insatisfeito ligue mais e também cancele (uma causa comum). Para causa, é preciso experimento ou análise causal."},
        {"k": "conceito", "pergunta": "Por que medir a importância por permutação na validação, e não no treino?",
         "opcoes": ["No treino, o modelo pode ter decorado atributos inúteis; na validação aparece o que ajuda a generalizar", "Porque no treino não funciona", "Porque a validação é maior", "Não faz diferença"],
         "correta": 0,
         "x": "Um atributo de ruído decorado parece importante no treino e não ajuda nada em dados novos."},
    ],

    # ------------------------------------------------------------------ SHAP
    "SHAP e LIME": [
        {"k": "saida", "pergunta": "Explicação SHAP de uma previsão: valor base mais as contribuições. Qual é a previsão?",
         "codigo": c('''
            base = 0.30
            contribuicoes = {"renda": 0.25, "idade": -0.05, "atrasos": 0.20}
            print(round(base + sum(contribuicoes.values()), 2))
         '''),
         "opcoes": ["0.7", "0.4", "0.3", "0.5"],
         "correta": 0,
         "x": "SHAP é aditivo: base (a previsão média) + soma das contribuições = a previsão daquele caso. Cada número diz quanto o atributo empurrou."},
        {"k": "saida", "pergunta": "Valores de Shapley de um \"jogo\" com dois jogadores, a e b. O que aparece?",
         "codigo": c('''
            v = {(): 0, ("a",): 10, ("b",): 20, ("a", "b"): 40}
            phi_a = ((v[("a",)] - v[()]) + (v[("a", "b")] - v[("b",)])) / 2
            phi_b = ((v[("b",)] - v[()]) + (v[("a", "b")] - v[("a",)])) / 2
            print(phi_a, phi_b, phi_a + phi_b)
         '''),
         "opcoes": ["15.0 25.0 40.0", "10.0 20.0 30.0", "20.0 20.0 40.0", "25.0 15.0 40.0"],
         "correta": 0,
         "x": "Cada jogador recebe a média da sua contribuição em todas as ordens de chegada. Somados, dão o total (40). O SHAP aplica isso aos atributos."},
        {"k": "saida", "pergunta": "A ideia do LIME: em volta de um ponto, aproximar o modelo por uma reta. Qual a inclinação perto de x = 3?",
         "codigo": c('''
            import numpy as np

            def modelo(x):
                return x ** 2

            viz = np.array([2.9, 3.0, 3.1])
            w, b = np.polyfit(viz, modelo(viz), 1)
            print(round(w, 2))
         '''),
         "opcoes": ["6.0", "9.0", "3.0", "1.0"],
         "correta": 0,
         "x": "Longe, o modelo é uma curva; de perto, parece uma reta. A inclinação local (6) diz o efeito de mexer um pouco no atributo, ali."},
        {"k": "saida", "codigo": c('''
            contrib = {"renda": 0.25, "idade": -0.05, "atrasos": -0.30}
            print(max(contrib, key=lambda k: abs(contrib[k])))
         '''),
         "opcoes": ["atrasos", "renda", "idade", "-0.3"],
         "correta": 0,
         "x": "O atributo que mais pesou é o de maior contribuição em valor absoluto, mesmo que tenha empurrado a previsão para baixo."},
        {"k": "lacuna", "pergunta": "Complete: a previsão é a base somada às contribuições.",
         "codigo": c('''
            base, contrib = 100.0, [20.0, -5.0, 10.0]
            print(base ____ sum(contrib))
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "125.0",
         "x": "Aditividade: base + Σ contribuições. Por isso o gráfico \"waterfall\" do SHAP mostra degraus que levam da base até a previsão."},
        {"k": "lacuna", "pergunta": "Complete para achar o atributo de maior peso, para cima ou para baixo.",
         "codigo": c('''
            contrib = {"a": -0.4, "b": 0.1}
            print(max(contrib, key=lambda k: ____(contrib[k])))
         '''),
         "opcoes": ["abs", "float", "str", "len"], "correta": 0, "saida": "a",
         "x": "Contribuição negativa grande também é importante: ela puxou a previsão para baixo com força."},
        {"k": "erro", "pergunta": "As contribuições SHAP deveriam reconstruir a previsão (0,7). Em qual linha está o erro?",
         "codigo": c('''
            base = 0.30
            contrib = [0.25, -0.05, 0.20]
            previsao = sum(contrib)
            print(round(previsao, 2))
         '''),
         "linha": 3, "correcao": "previsao = base + sum(contrib)", "saida": "0.7",
         "x": "As contribuições explicam a diferença em relação à base, não o valor inteiro. Sem a base, o total não bate."},
        {"k": "erro", "pergunta": "O valor de Shapley é a média das contribuições nas duas ordens. Em qual linha está o erro?",
         "codigo": c('''
            ganhos = [10, 30]
            phi_a = sum(ganhos) / 1
            print(phi_a)
         '''),
         "linha": 2, "correcao": "phi_a = sum(ganhos) / len(ganhos)", "saida": "20.0",
         "x": "A média divide pelo número de ordens consideradas. Dividindo por 1, a contribuição é contada em dobro."},
        {"k": "conceito", "pergunta": "Para explicar a um cliente por que o crédito dele foi negado, qual explicação usar?",
         "opcoes": ["Local: o SHAP daquela previsão, mostrando o que pesou no caso dele", "Global: a importância média dos atributos", "Nenhuma: modelos não se explicam", "A acurácia do modelo"],
         "correta": 0,
         "x": "Explicação global diz como o modelo funciona em geral; a local diz por que este caso deu este resultado."},
        {"k": "conceito", "pergunta": "O SHAP mostra que \"bairro\" empurrou a previsão de preço para cima. Isso quer dizer que mudar de bairro mudaria o resultado no mundo real?",
         "opcoes": ["Não necessariamente: o SHAP explica o modelo, não as causas", "Sim, sempre", "Só se o valor for positivo", "Só em modelos lineares"],
         "correta": 0,
         "x": "O modelo pode usar o bairro como substituto de outras coisas (tamanho, renda da região). Explicação do modelo ≠ causalidade."},
    ],

    # ------------------------------------------------------------------ Viés
    "Viés e ética em ML": [
        {"k": "saida", "pergunta": "Recall do modelo em cada grupo (todos os casos são positivos reais). O que aparece?",
         "codigo": c('''
            dados = [("A", 1, 1), ("A", 1, 1), ("A", 1, 0), ("B", 1, 0), ("B", 1, 0), ("B", 1, 1)]
            for g in ["A", "B"]:
                casos = [(y, p) for gg, y, p in dados if gg == g]
                print(g, round(sum(p for y, p in casos) / len(casos), 2))
         '''),
         "opcoes": ["A 0.67\nB 0.33", "A 0.5\nB 0.5", "A 0.33\nB 0.67", "A 1.0\nB 0.0"],
         "correta": 0,
         "x": "O modelo acha 2 de 3 casos do grupo A e só 1 de 3 do grupo B. Auditar métricas por grupo revela o que a média geral esconde."},
        {"k": "saida", "codigo": c('''
            aprovados = {"A": 60, "B": 30}
            total = {"A": 100, "B": 100}
            taxa = {g: aprovados[g] / total[g] for g in total}
            print(taxa, round(taxa["B"] / taxa["A"], 2))
         '''),
         "opcoes": ["{'A': 0.6, 'B': 0.3} 0.5", "{'A': 60, 'B': 30} 2.0", "{'A': 0.6, 'B': 0.3} 2.0", "{'A': 0.3, 'B': 0.6} 0.5"],
         "correta": 0,
         "x": "A razão entre as taxas de aprovação (0,5) mostra que o grupo B é aprovado com metade da frequência. Uma regra usada como alerta é a dos 80%."},
        {"k": "saida", "pergunta": "A coluna do grupo foi removida, mas a região do CEP continua. Qual é a correlação entre as duas?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cep_regiao": [1, 1, 2, 2], "grupo": [1, 1, 0, 0]})
            print(df["cep_regiao"].corr(df["grupo"]))
         '''),
         "opcoes": ["-1.0", "0.0", "1.0", "0.5"],
         "correta": 0,
         "x": "Correlação total (em módulo): o CEP funciona como substituto (proxy) do grupo. Remover a coluna sensível não remove o viés."},
        {"k": "saida", "codigo": c('''
            acertos = {"A": (90, 100), "B": (5, 10)}
            total_ok = sum(a for a, n in acertos.values())
            total = sum(n for a, n in acertos.values())
            print(round(total_ok / total, 2), {g: a / n for g, (a, n) in acertos.items()})
         '''),
         "opcoes": ["0.86 {'A': 0.9, 'B': 0.5}", "0.7 {'A': 0.9, 'B': 0.5}", "0.86 {'A': 0.5, 'B': 0.9}", "0.95 {'A': 0.9, 'B': 0.5}"],
         "correta": 0,
         "x": "86% no geral parece bom, mas o grupo menor tem só 50%. Grupos pequenos somem na média."},
        {"k": "lacuna", "pergunta": "Complete para calcular a taxa de acerto de cada grupo.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"grupo": ["A", "A", "B", "B"], "acertou": [1, 1, 1, 0]})
            print(df.____("grupo")["acertou"].mean().to_dict())
         '''),
         "opcoes": ["groupby", "sort_values", "pivot", "melt"], "correta": 0, "saida": "{'A': 1.0, 'B': 0.5}",
         "x": "Métrica por grupo é o primeiro passo de qualquer auditoria de viés."},
        {"k": "lacuna", "pergunta": "Complete a razão entre as taxas de seleção dos grupos.",
         "codigo": c('''
            taxa_a, taxa_b = 0.5, 0.4
            print(round(taxa_b ____ taxa_a, 2))
         '''),
         "opcoes": ["/", "-", "*", "+"], "correta": 0, "saida": "0.8",
         "x": "Razão de 0,8: o grupo B é selecionado 80% das vezes em comparação ao A. Abaixo disso, é sinal de alerta."},
        {"k": "erro", "pergunta": "O pior grupo deveria ser o de menor taxa de acerto. Em qual linha está o erro?",
         "codigo": c('''
            acertos = {"A": (80, 100), "B": (9, 10)}
            pior = min(acertos, key=lambda g: acertos[g][0])
            print(pior)
         '''),
         "linha": 2, "correcao": "pior = min(acertos, key=lambda g: acertos[g][0] / acertos[g][1])", "saida": "A",
         "x": "Comparar acertos absolutos favorece o grupo maior. Compare taxas (acertos / total)."},
        {"k": "erro", "pergunta": "O modelo não deve usar o atributo sensível nem os seus substitutos. Em qual linha está o erro?",
         "codigo": c('''
            colunas = ["renda", "cep", "genero"]
            sensiveis_e_proxies = ["genero", "cep"]
            usar = [c for c in colunas if c != "genero"]
            print(usar)
         '''),
         "linha": 3, "correcao": "usar = [c for c in colunas if c not in sensiveis_e_proxies]", "saida": "['renda']",
         "x": "Tirar só a coluna sensível deixa o proxy (o CEP) fazendo o mesmo papel. Mesmo assim, audite as métricas por grupo depois."},
        {"k": "conceito", "pergunta": "Um modelo de contratação aprendeu com as decisões passadas de recrutadores. Qual é o risco?",
         "opcoes": ["Repetir os preconceitos das decisões antigas, que viraram os \"rótulos certos\"", "Nenhum: dados históricos são neutros", "O modelo ficar lento", "Contratar gente demais"],
         "correta": 0,
         "x": "O modelo aprende o que os dados mostram, inclusive injustiças. Rótulos vindos de decisões humanas carregam os vieses dessas decisões."},
        {"k": "conceito", "pergunta": "Onde começa a ética num projeto de ML?",
         "opcoes": ["Na escolha do problema e dos dados, antes de qualquer modelo", "Só depois do deploy", "Na escolha do algoritmo", "Na escolha da linguagem de programação"],
         "correta": 0,
         "x": "Perguntas como \"deveríamos automatizar isso?\", \"quem pode ser prejudicado?\" e \"os dados representam todos?\" vêm antes do código."},
    ],

    # ------------------------------------------------------------------ Recomendação
    "Sistemas de recomendação": [
        {"k": "saida", "pergunta": "Notas de dois usuários para 3 filmes. Qual é a similaridade de cosseno entre eles?",
         "codigo": c('''
            import numpy as np
            a = np.array([5, 0, 3])
            b = np.array([4, 0, 4])
            print(round(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)), 3))
         '''),
         "opcoes": ["0.97", "32", "0.5", "1.0"],
         "correta": 0,
         "x": "Cosseno compara a direção dos vetores de gosto: 1 é gosto idêntico, 0 é nada em comum. É a mesma conta da busca semântica."},
        {"k": "saida", "codigo": c('''
            notas = {"ana": {"Matrix": 5, "Titanic": 1}, "bia": {"Matrix": 5, "Titanic": 2, "Duna": 5}}
            vistos = set(notas["ana"])
            print([f for f in notas["bia"] if f not in vistos and notas["bia"][f] >= 4])
         '''),
         "opcoes": ["['Duna']", "['Matrix', 'Duna']", "['Titanic']", "[]"],
         "correta": 0,
         "x": "Filtragem colaborativa: Bia tem gosto parecido com o de Ana, então o que Bia amou e Ana não viu vira recomendação."},
        {"k": "saida", "pergunta": "Fatoração de matrizes: usuário e filme viram vetores. Qual é a nota prevista?",
         "codigo": c('''
            import numpy as np
            usuario = np.array([1.0, 0.5])
            filme = np.array([4.0, 2.0])
            print(usuario @ filme)
         '''),
         "opcoes": ["5.0", "6.0", "4.0", "2.5"],
         "correta": 0,
         "x": "A nota prevista é o produto escalar dos dois embeddings. O treino ajusta os vetores para os produtos baterem com as notas conhecidas."},
        {"k": "saida", "codigo": c('''
            notas = {"ana": {"Matrix": 5}, "novo": {}}
            populares = ["Duna", "Matrix"]

            def recomendar(u):
                return populares if not notas[u] else [f for f in populares if f not in notas[u]]

            print(recomendar("novo"), recomendar("ana"))
         '''),
         "opcoes": ["['Duna', 'Matrix'] ['Duna']", "[] ['Duna']", "['Duna', 'Matrix'] ['Duna', 'Matrix']", "['Matrix'] []"],
         "correta": 0,
         "x": "Início frio: sem histórico, não há com quem comparar o usuário novo. Itens populares (ou perguntar preferências) resolvem até ele ter dados."},
        {"k": "lacuna", "pergunta": "Complete para calcular o tamanho (norma) do vetor.",
         "codigo": c('''
            import numpy as np
            a = np.array([3.0, 4.0])
            print(np.linalg.____(a))
         '''),
         "opcoes": ["norm", "det", "inv", "eig"], "correta": 0, "saida": "5.0",
         "x": "A norma entra no denominador do cosseno: dividir pelos tamanhos deixa só a comparação de direção."},
        {"k": "lacuna", "pergunta": "Complete o produto escalar entre usuário e filme.",
         "codigo": c('''
            import numpy as np
            u, f = np.array([2.0, 1.0]), np.array([1.0, 3.0])
            print(u ____ f)
         '''),
         "opcoes": ["@", "*", "+", "-"], "correta": 0, "saida": "5.0",
         "x": "<code>@</code> faz o produto escalar (2 × 1 + 1 × 3). <code>*</code> só multiplicaria elemento a elemento."},
        {"k": "erro", "pergunta": "Os dois usuários têm exatamente o mesmo gosto, em escalas diferentes: a similaridade deveria dar 1. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            a = np.array([1.0, 1.0])
            b = np.array([10.0, 10.0])
            sim = a @ b
            print(round(sim, 2))
         '''),
         "linha": 4, "correcao": "sim = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))", "saida": "1.0",
         "x": "O produto escalar puro cresce com o tamanho dos vetores (quem dá muitas notas parece \"mais parecido\"). O cosseno normaliza e compara só a direção."},
        {"k": "erro", "pergunta": "A recomendação deveria trazer só filmes ainda não vistos. Em qual linha está o erro?",
         "codigo": c('''
            vistos = {"Matrix", "Duna"}
            candidatos = ["Matrix", "Her", "Duna", "Up"]
            print([f for f in candidatos if f in vistos])
         '''),
         "linha": 3, "correcao": "print([f for f in candidatos if f not in vistos])", "saida": "['Her', 'Up']",
         "x": "Recomendar o que a pessoa já viu é o erro mais visível de um sistema de recomendação."},
        {"k": "conceito", "pergunta": "Um sistema recomenda filmes parecidos com os que você viu, pelo gênero e pelo elenco. É filtragem:",
         "opcoes": ["Baseada em conteúdo", "Colaborativa", "Aleatória", "Por popularidade"],
         "correta": 0,
         "x": "Conteúdo compara itens pelas características. Colaborativa usa o comportamento de usuários parecidos, sem precisar saber o que é cada item."},
        {"k": "conceito", "pergunta": "Um usuário acabou de se cadastrar e não avaliou nada. O que recomendar?",
         "opcoes": ["Itens populares, ou perguntar as preferências dele (o problema do início frio)", "Nada até ele avaliar 100 itens", "Os itens menos vistos", "Itens aleatórios para sempre"],
         "correta": 0,
         "x": "Sistemas reais misturam estratégias: popularidade e conteúdo no começo; colaborativa quando há histórico."},
    ],
}
