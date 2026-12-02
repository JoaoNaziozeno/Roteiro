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
         "porques": ["", "Está invertido: a precisão usa o FP (40 / 50) e o recall usa o FN (40 / 60).", "0.7 é a acurácia (70 / 100), e não a precisão nem o recall.", "O recall divide por 60 (40 + 20), e não por 50."],
         "passos": ["Precisão: 40 / (40 + 10) = 0.8.",
                    "Recall: 40 / (40 + 20) = 0.666…",
                    "Com 3 casas: <code>0.8 0.667</code>."],
         "x": "Precisão: dos alarmes, quantos eram reais (40 de 50). Recall: dos casos reais, quantos o modelo achou (40 de 60)."},
        {"k": "saida", "codigo": c('''
            p, r = 0.8, 0.5
            print(round(2 * p * r / (p + r), 3))
         '''),
         "opcoes": ["0.615", "0.65", "0.4", "1.3"],
         "correta": 0,
         "porques": ["", "0.65 é a média simples; o F1 é a harmônica.", "0.4 é só o produto p × r, sem o 2 e a divisão.", "1.3 é a soma p + r."],
         "passos": ["Em cima: 2 × 0.8 × 0.5 = 0.8.",
                    "Embaixo: 0.8 + 0.5 = 1.3.",
                    "0.8 / 1.3 ≈ <code>0.615</code>."],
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
         "porques": ["", "O recall é 0: dos 5 positivos, o modelo não acha nenhum.", "Está invertido: o modelo acerta os 95 negativos (acurácia 0.95) e nenhum positivo.", "Os 5 positivos ficam errados: a acurácia é 0.95, e não 1.0."],
         "passos": ["Acertos: os 95 negativos. Acurácia = 95 / 100 = 0.95.",
                    "Positivos reais: 5. Achados: 0, porque o modelo nunca diz 1.",
                    "Recall = 0 / 5 = 0.0."],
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
         "porques": ["", "São 4 positivos reais, mas um deles (posição 2) foi perdido: VP é 3.", "A posição 2 é real 1 e previsto 0: é um FN. E só a posição 4 é FP.", "Os acertos de 1 são 3 (posições 0, 3 e 5)."],
         "passos": ["VP (real 1, previsto 1): posições 0, 3 e 5 = 3.",
                    "FP (real 0, previsto 1): posição 4 = 1. FN (real 1, previsto 0): posição 2 = 1.",
                    "Sai <code>3 1 1</code>."],
         "x": "Verdadeiro positivo: real 1 e previsto 1. Falso positivo: real 0 e previsto 1 (alarme falso). Falso negativo: real 1 e previsto 0 (caso perdido)."},
        {"k": "lacuna", "pergunta": "Complete o recall.",
         "codigo": c('''
            vp, fp, fn = 30, 5, 10
            recall = vp / (vp + ____)
            print(recall)
         '''),
         "opcoes": ["fn", "fp", "vp", "1"], "correta": 0, "saida": "0.75",
         "porques": ["", "Com fp, é a precisão: 30 / 35.", "30 / 60 conta os acertos duas vezes.", "Somar 1 não tem sentido: 30 / 31."],
         "passos": ["Recall = VP / (VP + FN): dos casos reais, quantos foram achados.",
                    "30 / (30 + 10) = 30 / 40.",
                    "Sai <code>0.75</code>."],
         "x": "Recall = VP / (VP + FN): dos casos que de fato existem, a fração encontrada. A precisão usaria o FP."},
        {"k": "lacuna", "pergunta": "Complete o F1 (média harmônica).",
         "codigo": c('''
            p, r = 0.9, 0.1
            f1 = 2 * p * r / (p ____ r)
            print(round(f1, 2))
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "0.18",
         "porques": ["", "Com <code>-</code>: 0.18 / 0.8 ≈ 0.23.", "Com <code>*</code>: 0.18 / 0.09 = 2.0, fora de 0 a 1.", "Com <code>/</code>: 0.18 / 9 = 0.02."],
         "passos": ["Em cima: 2 × 0.9 × 0.1 = 0.18.",
                    "Embaixo: 0.9 + 0.1 = 1.0.",
                    "0.18 / 1.0 = <code>0.18</code>."],
         "x": "Precisão 0,9 com recall 0,1 dá F1 de 0,18: a média harmônica não deixa uma métrica boa esconder a outra ruim."},
        {"k": "erro", "codigo": c('''
            vp, fp, fn = 40, 10, 20
            precisao = vp / (vp + fn)
            print(precisao)
         '''),
         "linha": 2, "correcao": "precisao = vp / (vp + fp)", "saida": "0.8",
         "passos": ["Na linha 2, 40 / (40 + 20) é o recall: 0.667.",
                    "A precisão olha os alarmes: VP + FP.",
                    "40 / (40 + 10) = <code>0.8</code>."],
         "x": "Precisão olha os alarmes (VP + FP). Com o FN, o código calcula o recall."},
        {"k": "erro", "codigo": c('''
            p, r = 0.9, 0.1
            f1 = (p + r) / 2
            print(round(f1, 2))
         '''),
         "linha": 2, "correcao": "f1 = 2 * p * r / (p + r)", "saida": "0.18",
         "passos": ["Na linha 2, a média simples dá (0.9 + 0.1) / 2 = 0.5.",
                    "O F1 é a média harmônica: 2pr / (p + r).",
                    "0.18 / 1.0 = <code>0.18</code>."],
         "x": "A média simples daria 0,5, como se o modelo fosse razoável. O F1 usa a média harmônica, que despenca quando uma das duas é baixa."},
        {"k": "conceito", "pergunta": "Num sistema antifraude, bloquear um cliente honesto irrita, mas deixar passar uma fraude dá o maior prejuízo. Qual métrica priorizar?",
         "opcoes": ["Recall (achar o máximo de fraudes), aceitando mais alarmes falsos", "Precisão, sempre", "Acurácia", "Nenhuma: usar só o F1"],
         "correta": 0,
         "porques": ["", "Precisão alta evita alarmes falsos, mas aqui o caro é deixar fraude passar.", "Com fraudes raras, a acurácia fica alta mesmo sem achar fraude nenhuma.", "O F1 pesa os dois erros igual, e aqui eles não custam igual."],
         "passos": ["O erro mais caro é o falso negativo: fraude que passa.",
                    "Recall mede quantas fraudes o modelo acha, então é o que priorizar."],
         "x": "A métrica certa sai do custo de cada erro. Quando o falso negativo é o mais caro, o recall manda (e o limiar desce)."},
        {"k": "conceito", "pergunta": "Precisão 0,95 e recall 0,10. Como fica o F1?",
         "opcoes": ["Baixo, cerca de 0,18: a média harmônica pune a métrica fraca", "Alto, cerca de 0,53", "Igual a 0,95", "Não dá para calcular"],
         "correta": 0,
         "porques": ["", "0,53 é a média simples; o F1 é a harmônica.", "O F1 só seria 0,95 se o recall também fosse.", "Dá para calcular: 2 × 0,95 × 0,10 / 1,05."],
         "passos": ["Em cima: 2 × 0,95 × 0,10 = 0,19.",
                    "Embaixo: 1,05.",
                    "0,19 / 1,05 ≈ 0,18: baixo."],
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
         "porques": ["", "A segunda linha é real 1: 1 perdido e 2 achados, e não 2 e 1.", "A primeira linha é real 0: 2 acertos e 1 alarme, e não 1 e 2.", "Há erros: um alarme falso e um caso perdido."],
         "passos": ["Pares (real, previsto): (1,1), (0,0), (1,0), (1,1), (0,1), (0,0).",
                    "Real 0: (0,0) = 2 e (0,1) = 1. Real 1: (1,0) = 1 e (1,1) = 2.",
                    "Sai <code>[[2, 1], [1, 2]]</code>."],
         "x": "Linhas são o real, colunas o previsto. A diagonal (2 e 2) são os acertos; fora dela, o alarme falso (real 0, previsto 1) e o caso perdido (real 1, previsto 0)."},
        {"k": "saida", "codigo": c('''
            vp, fn, fp, vn = 45, 5, 10, 40
            tpr = vp / (vp + fn)
            fpr = fp / (fp + vn)
            print(tpr, fpr)
         '''),
         "opcoes": ["0.9 0.2", "0.2 0.9", "0.9 0.1", "0.818 0.2"],
         "correta": 0,
         "porques": ["", "Está invertido: TPR é 0.9 e FPR é 0.2.", "O FPR divide por 50 negativos reais (10 + 40), e não por 100.", "0.818 é 45 / 55, a precisão, e não o TPR."],
         "passos": ["TPR: 45 / (45 + 5) = 0.9.",
                    "FPR: 10 / (10 + 40) = 0.2.",
                    "Sai <code>0.9 0.2</code>."],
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
         "porques": ["", "Está invertido: o limiar mais baixo é que acha os dois positivos.", "Com 0.5, o 0.6 (negativo) já é alarme: FPR 0.5. E com 0.3 o 0.1 não passa: FPR fica 0.5.", "Com 0.3, o 0.4 (positivo) passa: TPR vira 1.0."],
         "passos": ["Limiar 0.5: previsto [0, 1, 0, 1]. Acha 1 dos 2 positivos e 1 dos 2 negativos vira alarme: 0.5 e 0.5.",
                    "Limiar 0.3: previsto [0, 1, 1, 1]. Acha os 2 positivos (1.0), e os alarmes continuam 1 (0.5).",
                    "Cada limiar sai numa linha."],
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
         "porques": ["", "0.5 seria se metade dos pares estivesse na ordem certa; são 3 de 4.", "O par (0.4, 0.6) está fora de ordem: não é perfeito.", "0.25 é a fração dos pares errados."],
         "passos": ["Pares: (0.9, 0.1), (0.9, 0.6), (0.4, 0.1) e (0.4, 0.6).",
                    "Só no último o positivo tem escore menor.",
                    "3 / 4 = <code>0.75</code>."],
         "x": "Dos 4 pares (positivo, negativo), 3 estão na ordem certa. AUC 1 é ordenação perfeita; 0,5 é cara ou coroa."},
        {"k": "lacuna", "pergunta": "Complete para calcular a acurácia a partir da matriz (a diagonal são os acertos).",
         "codigo": c('''
            import numpy as np
            m = np.array([[50, 10], [5, 35]])
            print(np.____(m) / m.sum())
         '''),
         "opcoes": ["trace", "diag", "sum", "max"], "correta": 0, "saida": "0.85",
         "porques": ["", "<code>diag</code> devolve os dois acertos separados, e não a soma deles.", "<code>sum</code> soma tudo: 100 / 100 = 1.0.", "<code>max</code> é só o 50."],
         "passos": ["A diagonal são os acertos: 50 e 35.",
                    "<code>trace</code> soma a diagonal: 85.",
                    "85 / 100 = <code>0.85</code>."],
         "x": "<code>np.trace</code> soma a diagonal: 50 + 35 acertos em 100 casos."},
        {"k": "lacuna", "pergunta": "Complete a taxa de falsos positivos (FPR).",
         "codigo": c('''
            fp, vn = 10, 90
            fpr = fp / (fp + ____)
            print(fpr)
         '''),
         "opcoes": ["vn", "fp", "1", "0"], "correta": 0, "saida": "0.1",
         "porques": ["", "10 / 20 conta o FP duas vezes.", "10 / 11 não tem os negativos reais.", "10 / 10 = 1.0, como se todo negativo virasse alarme."],
         "passos": ["Negativos reais = FP + VN = 100.",
                    "10 / 100.",
                    "Sai <code>0.1</code>."],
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
         "passos": ["Na linha 4, os pares ficam (previsto, real).",
                    "Assim, (1, 0) é previsto 1 e real 0 (falso positivo), e não há nenhum: 0.",
                    "Com <code>zip(y, pred)</code>, (1, 0) é real 1 e previsto 0: <code>1</code>."],
         "x": "Com os pares invertidos, (1, 0) passa a significar previsto 1 e real 0, que é um falso positivo. Combine a ordem (real, previsto) e não troque."},
        {"k": "erro", "codigo": c('''
            vp, fn = 45, 5
            tpr = vp / fn
            print(tpr)
         '''),
         "linha": 2, "correcao": "tpr = vp / (vp + fn)", "saida": "0.9",
         "passos": ["Na linha 2, 45 / 5 = 9.0, que não é fração.",
                    "TPR divide pelos positivos reais: VP + FN = 50.",
                    "45 / 50 = <code>0.9</code>."],
         "x": "TPR é uma fração entre 0 e 1: VP sobre todos os positivos reais (VP + FN). Um \"9.0\" denuncia a conta errada."},
        {"k": "conceito", "pergunta": "Um modelo tem AUC = 0,5. O que isso significa?",
         "opcoes": ["Ele ordena positivos e negativos como no cara ou coroa", "Acerta metade dos casos com o limiar 0,5", "É um modelo perfeito", "Tem precisão de 50%"],
         "correta": 0,
         "porques": ["", "AUC não depende de limiar; mede ordenação.", "Perfeito é AUC = 1.", "AUC não é precisão."],
         "passos": ["AUC = chance de um positivo ter escore maior que um negativo.",
                    "0,5 é a mesma chance de um sorteio."],
         "x": "AUC mede a capacidade de ordenar, independente do limiar. 0,5 é acaso; 1,0 é perfeito; abaixo de 0,5, o modelo está invertido."},
        {"k": "conceito", "pergunta": "Para que serve a curva ROC?",
         "opcoes": ["Mostrar o compromisso entre achar positivos (TPR) e gerar alarmes falsos (FPR) em todos os limiares", "Mostrar a perda durante o treino", "Comparar a velocidade dos modelos", "Escolher o número de árvores"],
         "correta": 0,
         "porques": ["", "A perda durante o treino é a curva de aprendizado.", "A ROC não mede tempo.", "O número de árvores é escolhido na validação, e não pela ROC."],
         "passos": ["Cada limiar dá um par (FPR, TPR).",
                    "Ligando os pontos, vê-se quanto alarme falso custa cada positivo a mais encontrado."],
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
         "porques": ["", "O desvio não é 4: √(8/3) ≈ 1.63, e (8 − 4) / 1.63 ≈ 2.45.", "Isso seria transformar 2 e 6; a lista transformada é [4, 8].", "Os valores são padronizados, e não divididos por 2."],
         "passos": ["fit: média 4; desvio √((4 + 0 + 4) / 3) ≈ 1.633.",
                    "4: (4 − 4) / 1.633 = 0.0.",
                    "8: (8 − 4) / 1.633 ≈ 2.45."],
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
         "porques": ["", "12 seria somar 1 antes de dobrar; a ordem é dobrar e depois somar.", "6 é só a soma de 1; a dobra vem antes.", "10 é só a dobra; falta a soma."],
         "passos": ["Etapa 1, dobra: 5 × 2 = 10.",
                    "Etapa 2, soma1: 10 + 1 = 11.",
                    "Sai <code>11</code>."],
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
         "porques": ["", "A saída é a linha transformada, e não a original.", "O plano vira 3 colunas de one-hot, e não um 1 só.", "(30 − 35) / 5 = −1.0, e não 1.0."],
         "passos": ["Idade: (30 − 35) / 5 = −1.0.",
                    "Plano \"b\" contra [a, b, c]: [0, 1, 0].",
                    "Juntando: <code>[-1.0, 0, 1, 0]</code>."],
         "x": "Cada tipo de coluna recebe o seu tratamento: números são padronizados, categorias viram one-hot. O <code>ColumnTransformer</code> organiza isso e junta tudo numa matriz só."},
        {"k": "saida", "codigo": c('''
            treino = [10, None, 30]
            media = sum(v for v in treino if v is not None) / 2
            print([media if v is None else v for v in [None, 5]])
         '''),
         "opcoes": ["[20.0, 5]", "[None, 5]", "[0, 5]", "[20.0, 20.0]"],
         "correta": 0,
         "porques": ["", "O None é trocado pela média.", "O ausente vira a média (20), e não 0.", "Só o None é trocado; o 5 fica."],
         "passos": ["Média do treino: (10 + 30) / 2 = 20.0.",
                    "[None, 5]: o None vira 20.0 e o 5 fica.",
                    "Sai <code>[20.0, 5]</code>."],
         "x": "Um imputador aprende a média com o treino (20) e preenche os ausentes de qualquer dado com ela. É o <code>SimpleImputer(strategy=\"mean\")</code>."},
        {"k": "lacuna", "pergunta": "Complete para o padronizador aprender com os dados.",
         "codigo": c(_PADRONIZADOR + '''
            p = Padronizador().____([2, 4, 6])
            print(round(p.media, 1))
         '''),
         "opcoes": ["fit", "transform", "predict", "score"], "correta": 0, "saida": "4.0",
         "porques": ["", "<code>transform</code> lê <code>self.media</code>, que ainda não existe: AttributeError.", "A classe não tem <code>predict</code>: AttributeError.", "A classe não tem <code>score</code>: AttributeError."],
         "passos": ["Só o <code>fit</code> cria <code>self.media</code>.",
                    "(2 + 4 + 6) / 3 = 4.0.",
                    "Sai <code>4.0</code>."],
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
         "porques": ["", "Ao contrário, dobra o None primeiro: TypeError.", "<code>[1:]</code> pula a imputação e dobra o None: TypeError.", "<code>[::-1]</code> inverte a ordem e dobra o None: TypeError."],
         "passos": ["Na ordem: imputar transforma None em 0.",
                    "Depois, dobrar: 0 × 2 = 0.",
                    "Sai <code>0</code>."],
         "x": "A ordem importa: dobrar um ausente quebra. O pipeline garante que cada dado passe pelas etapas sempre na mesma sequência."},
        {"k": "erro", "pergunta": "O teste deveria ser transformado com a média e o desvio do treino. Em qual linha está o erro?",
         "codigo": c(_PADRONIZADOR + '''
            treino, teste = [2, 4, 6], [10, 12]
            p = Padronizador().fit(teste)
            print([round(v, 2) for v in p.transform(teste)])
         '''),
         "linha": 11, "correcao": "p = Padronizador().fit(treino)", "saida": "[3.67, 4.9]",
         "passos": ["Na linha 11, o fit aprende média e desvio do próprio teste: os números viram −1 e 1.",
                    "O certo é aprender com o treino: média 4 e desvio 1.633.",
                    "(10 − 4) / 1.633 ≈ 3.67 e (12 − 4) / 1.633 ≈ 4.9."],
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
         "passos": ["Na linha 4, o fit devolve None.",
                    "<code>None.transform</code> dá AttributeError.",
                    "Com <code>return self</code>: média 2, e 5 − 2 = <code>[3.0]</code>."],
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
         "porques": ["", "A velocidade não muda; o motivo é evitar vazamento.", "A logística não exige pipeline.", "Faz diferença: fora do pipeline, o escalonador pode ver a validação."],
         "passos": ["No pipeline, o <code>fit</code> ajusta o escalonador só nos dados de treino.",
                    "Na validação cruzada, isso acontece em cada rodada, sem ver a parte de validação."],
         "x": "O pipeline vira um modelo só: <code>fit</code> ajusta tudo no treino e <code>predict</code> aplica tudo nos dados novos, na mesma ordem."},
        {"k": "conceito", "pergunta": "O que salvar para colocar o modelo em produção?",
         "codigo": 'joblib.dump(pipeline, "modelo.joblib")',
         "opcoes": ["O pipeline inteiro (pré-processamento + modelo), para aplicar exatamente as mesmas transformações", "Só os pesos do modelo", "Só o CSV de treino", "O notebook"],
         "correta": 0,
         "porques": ["", "Sem o pré-processamento, a produção teria de refazê-lo à mão.", "O CSV não é o modelo; seria preciso treinar de novo.", "O notebook não é um modelo pronto para usar."],
         "passos": ["Os dados novos precisam das mesmas transformações do treino.",
                    "Salvando o pipeline inteiro, pré-processamento e modelo vão juntos."],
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
         "porques": ["", "7 é a soma (3 + 2 + 2); combinações multiplicam.", "Cada combinação é treinada 5 vezes: 60, e não 12.", "3 é só o primeiro hiperparâmetro."],
         "passos": ["Combinações: 3 × 2 × 2 = 12.",
                    "Com 5 partes: 12 × 5 = 60 treinos.",
                    "Sai <code>12 60</code>."],
         "x": "A grade testa todas as combinações: 3 × 2 × 2 = 12, cada uma treinada 5 vezes. O custo cresce rápido a cada hiperparâmetro."},
        {"k": "saida", "codigo": c('''
            from itertools import product
            for prof, folha in product([3, 5], [1, 10]):
                print(prof, folha)
         '''),
         "opcoes": ["3 1\n3 10\n5 1\n5 10", "3 1\n5 10", "3 5\n1 10", "3 10\n5 1"],
         "correta": 0,
         "porques": ["", "Isso é emparelhar (zip); product faz todas as combinações.", "Os pares misturam as listas errado: cada par tem uma profundidade e uma folha.", "Faltam (3, 1) e (5, 10)."],
         "passos": ["product combina cada item da 1ª com cada item da 2ª.",
                    "3 com 1 e 10; depois 5 com 1 e 10.",
                    "São 4 linhas."],
         "x": "<code>itertools.product</code> gera todas as combinações, como faz o <code>GridSearchCV</code> por dentro."},
        {"k": "saida", "pergunta": "Taxas de aprendizado para testar, em escala logarítmica. O que aparece?",
         "codigo": c('''
            lrs = [10 ** e for e in range(-4, 0)]
            print(lrs)
         '''),
         "opcoes": ["[0.0001, 0.001, 0.01, 0.1]", "[0.1, 0.2, 0.3, 0.4]", "[-4, -3, -2, -1]", "[0.0001, 0.0002, 0.0003, 0.0004]"],
         "correta": 0,
         "porques": ["", "Isso seria uma escala linear; aqui a potência muda.", "Esses são só os expoentes.", "Isso seria somar 0.0001; a potência multiplica por 10."],
         "passos": ["<code>range(-4, 0)</code> dá −4, −3, −2 e −1.",
                    "10 elevado a cada um: 0.0001, 0.001, 0.01 e 0.1.",
                    "Cada valor é 10 vezes o anterior."],
         "x": "Taxas boas variam em ordens de grandeza, então testa-se 10⁻⁴, 10⁻³, 10⁻²… Valores lineares (0,1, 0,2, 0,3) desperdiçam tentativas."},
        {"k": "saida", "codigo": c('''
            resultados = {"C=0.1": [0.80, 0.82, 0.79], "C=1": [0.85, 0.83, 0.86], "C=10": [0.84, 0.87, 0.80]}
            media = {k: sum(v) / len(v) for k, v in resultados.items()}
            print(max(media, key=media.get))
         '''),
         "opcoes": ["C=1", "C=10", "C=0.1", "0.87"],
         "correta": 0,
         "porques": ["", "C=10 tem a melhor rodada (0.87), mas a média é 0.837, abaixo de 0.847.", "C=0.1 tem a menor média (0.803).", "O max devolve a chave, e não uma nota."],
         "passos": ["Médias: C=0.1 ≈ 0.803; C=1 ≈ 0.847; C=10 ≈ 0.837.",
                    "A maior é a de C=1.",
                    "Sai <code>C=1</code>."],
         "x": "Escolha pela média da validação cruzada, não pela melhor rodada isolada: C = 10 tem o maior valor (0,87), mas a média de C = 1 é maior e mais estável."},
        {"k": "lacuna", "pergunta": "Busca aleatória: complete o número de sorteios de taxa de aprendizado.",
         "codigo": c('''
            import random
            rng = random.Random(0)
            amostras = [10 ** rng.uniform(-4, -1) for _ in range(____)]
            print(len(amostras), all(1e-4 <= a <= 0.1 for a in amostras))
         '''),
         "opcoes": ["20", "2", "10", "200"], "correta": 0, "saida": "20 True",
         "porques": ["", "Com 2, sai \"2 True\": a saída pedida mostra 20 sorteios.", "Com 10, sai \"10 True\": são 20 sorteios.", "Com 200, sai \"200 True\": são 20 sorteios."],
         "passos": ["O primeiro número da saída é o tamanho da lista: 20.",
                    "O <code>range(20)</code> faz 20 sorteios.",
                    "Todos ficam entre 10⁻⁴ e 10⁻¹: <code>20 True</code>."],
         "x": "A busca aleatória sorteia valores (aqui, numa escala logarítmica entre 10⁻⁴ e 10⁻¹). Com o mesmo orçamento, testa mais valores de cada hiperparâmetro do que a grade."},
        {"k": "lacuna", "pergunta": "Complete para gerar todas as combinações de taxa e número de árvores.",
         "codigo": c('''
            from itertools import product
            combinacoes = list(____([0.01, 0.1], [50, 100, 200]))
            print(len(combinacoes))
         '''),
         "opcoes": ["product", "zip", "enumerate", "sorted"], "correta": 0, "saida": "6",
         "porques": ["", "<code>zip</code> emparelha posição com posição: 2 pares.", "<code>enumerate</code> só aceita uma lista e um número inicial: TypeError.", "<code>sorted</code> só aceita uma lista: TypeError."],
         "passos": ["Taxas: 2 valores. Árvores: 3 valores.",
                    "O produto cartesiano junta cada taxa com cada número de árvores.",
                    "2 × 3 = <code>6</code>."],
         "x": "<code>zip</code> emparelharia só posição com posição (2 pares). A grade precisa do produto cartesiano: 2 × 3."},
        {"k": "erro", "pergunta": "A escolha do hiperparâmetro deveria usar a validação, não o teste. Em qual linha está o erro?",
         "codigo": c('''
            valid = {"C=1": 0.85, "C=10": 0.83}
            teste = {"C=1": 0.80, "C=10": 0.84}
            escolhido = max(teste, key=teste.get)
            print(escolhido)
         '''),
         "linha": 3, "correcao": "escolhido = max(valid, key=valid.get)", "saida": "C=1",
         "passos": ["Na linha 3, a escolha usa o teste: C=10 (0.84).",
                    "A escolha deve usar a validação.",
                    "Na validação, C=1 (0.85) vence: <code>C=1</code>."],
         "x": "Escolher pelo teste o transforma em validação, e a nota final deixa de ser honesta. O teste só aparece depois da escolha feita."},
        {"k": "erro", "pergunta": "A grade tem 3 × 2 combinações. Em qual linha está o erro?",
         "codigo": c('''
            grade = {"a": [1, 2, 3], "b": [10, 20]}
            total = sum(len(v) for v in grade.values())
            print(total)
         '''),
         "linha": 2, "correcao": 'total = len(grade["a"]) * len(grade["b"])', "saida": "6",
         "passos": ["Na linha 2, somar os tamanhos dá 3 + 2 = 5.",
                    "Cada valor de a combina com cada valor de b: multiplicar.",
                    "3 × 2 = <code>6</code>."],
         "x": "Combinações se multiplicam, não se somam: cada valor de a combina com cada valor de b."},
        {"k": "conceito", "pergunta": "Na regressão logística, os pesos w e b são aprendidos no <code>fit</code>. E o C (força da regularização)?",
         "opcoes": ["É hiperparâmetro: escolhido antes do treino, testando valores na validação", "Também é aprendido no fit", "É a acurácia do modelo", "É o número de exemplos"],
         "correta": 0,
         "porques": ["", "O fit aprende só os pesos; o C fica fixo durante o treino.", "C é um ajuste do modelo, e não um resultado.", "C não conta exemplos."],
         "passos": ["Os pesos w e b saem do fit.",
                    "O C é escolhido antes, testando valores e comparando na validação."],
         "x": "Parâmetros o modelo aprende com os dados; hiperparâmetros você escolhe (profundidade, taxa de aprendizado, C, número de vizinhos…)."},
        {"k": "conceito", "pergunta": "Você tem 20 tentativas e 2 hiperparâmetros: um muito importante e outro quase irrelevante. Por que a busca aleatória costuma render mais que uma grade 5 × 4?",
         "opcoes": ["Ela testa 20 valores diferentes do hiperparâmetro importante; a grade testaria só 5", "Porque é sempre mais rápida", "Porque usa menos memória", "Porque não precisa de validação"],
         "correta": 0,
         "porques": ["", "O tempo é o mesmo: as duas fazem 20 treinos.", "A memória é a mesma.", "A busca aleatória também usa validação."],
         "passos": ["Uma grade 5 × 4 só testa 5 valores do hiperparâmetro importante.",
                    "A busca aleatória sorteia um valor novo em cada uma das 20 tentativas."],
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
         "porques": ["", "(2, 1) está a √13 ≈ 3.6; (5, 5) está a √2 ≈ 1.4.", "(1, 1) é o mais longe: √18 ≈ 4.2.", "(4, 4) é o ponto novo; ele não está no treino."],
         "passos": ["Distâncias até (4, 4): (1, 1) ≈ 4.24; (5, 5) ≈ 1.41; (2, 1) ≈ 3.61.",
                    "A menor é a de (5, 5).",
                    "A classe dele é B: <code>(5, 5) B</code>."],
         "x": "Com k = 1, a previsão é a classe do vizinho mais próximo. <code>math.dist</code> calcula a distância euclidiana."},
        {"k": "saida", "codigo": c('''
            from collections import Counter
            vizinhos = [("A", 0.5), ("B", 0.7), ("B", 0.9), ("A", 3.0)]
            k3 = [classe for classe, d in sorted(vizinhos, key=lambda v: v[1])[:3]]
            print(k3, Counter(k3).most_common(1)[0][0])
         '''),
         "opcoes": ["['A', 'B', 'B'] B", "['A', 'B', 'B'] A", "['A', 'A', 'B'] A", "['B', 'B', 'A'] A"],
         "correta": 0,
         "porques": ["", "Os 3 vizinhos estão certos, mas a votação dá B (2 contra 1).", "O segundo A está a 3.0, o mais longe: fica fora dos 3.", "A ordem é por distância: A (0.5) vem primeiro."],
         "passos": ["Ordenando pela distância: A 0.5, B 0.7, B 0.9, A 3.0.",
                    "Os 3 primeiros: A, B, B.",
                    "Votação: B 2 contra A 1. Sai <code>['A', 'B', 'B'] B</code>."],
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
         "porques": ["", "Isso seria só a diferença de idade (30) e de idade (1); a renda também entra.", "Está invertido: b difere pouco na renda (100), e c difere 4000.", "As diferenças de renda são bem diferentes: 100 e 4000."],
         "passos": ["a até b: idade 30, renda 100. √(900 + 10000) ≈ 104.",
                    "a até c: idade 1, renda 4000. √(1 + 16000000) ≈ 4000.",
                    "A renda domina: <code>104 4000</code>."],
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
         "porques": ["", "Cada ponto está a distância 0 de si mesmo: sempre acerta.", "A comparação <code>==</code> entre listas dá True ou False, e não None.", "Os índices <code>[0][0]</code> e <code>[1]</code> existem em todas as tuplas."],
         "passos": ["Para cada ponto do treino, o mais próximo é ele mesmo (distância 0).",
                    "Logo, a previsão é a própria classe dele.",
                    "As duas listas são iguais: <code>True</code>."],
         "x": "Cada ponto de treino é o vizinho mais próximo de si mesmo: 100% no treino. É o extremo do overfitting; a validação mostra a verdade."},
        {"k": "lacuna", "pergunta": "Complete para calcular a distância entre dois pontos.",
         "codigo": c('''
            import math
            print(math.____((0, 0), (3, 4)))
         '''),
         "opcoes": ["dist", "hypot", "sqrt", "fabs"], "correta": 0, "saida": "5.0",
         "porques": ["", "<code>hypot</code> recebe números, e não pontos: TypeError.", "<code>sqrt</code> recebe um número só: TypeError.", "<code>fabs</code> recebe um número só: TypeError."],
         "passos": ["<code>math.dist</code> recebe dois pontos.",
                    "√(3² + 4²) = √25.",
                    "Sai <code>5.0</code>."],
         "x": "<code>math.dist</code> recebe dois pontos. É a mesma conta da busca vetorial: os vizinhos de um embedding são os textos mais parecidos."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os 2 vizinhos mais próximos.",
         "codigo": c('''
            dist = {"a": 2.0, "b": 0.5, "c": 1.0, "d": 3.0}
            vizinhos = sorted(dist, key=dist.get)[:____]
            print(vizinhos)
         '''),
         "opcoes": ["2", "1", "3", "4"], "correta": 0, "saida": "['b', 'c']",
         "porques": ["", "Com 1, fica só o b.", "Com 3, entra o a.", "Com 4, ficam todos."],
         "passos": ["Ordenado pela distância: b (0.5), c (1.0), a (2.0), d (3.0).",
                    "Os 2 primeiros são b e c.",
                    "Sai <code>['b', 'c']</code>."],
         "x": "Ordenar pela distância e cortar os k primeiros. O k é o hiperparâmetro que equilibra overfitting e underfitting."},
        {"k": "erro", "codigo": c('''
            dist = {"a": 2.0, "b": 0.5, "c": 1.0}
            vizinhos = sorted(dist, key=dist.get, reverse=True)[:2]
            print(vizinhos)
         '''),
         "linha": 2, "correcao": "vizinhos = sorted(dist, key=dist.get)[:2]", "saida": "['b', 'c']",
         "passos": ["Na linha 2, <code>reverse=True</code> ordena do mais longe para o mais perto: a, c, b.",
                    "Cortando 2, ficam os mais distantes.",
                    "Sem o reverse: b, c, a. Sai <code>['b', 'c']</code>."],
         "x": "Com <code>reverse=True</code>, a lista começa pelos mais distantes: o código pegaria os vizinhos mais longe."},
        {"k": "erro", "pergunta": "A renda deveria ser padronizada (z-score). Em qual linha está o erro?",
         "codigo": c('''
            rendas = [3000, 5000, 7000]
            media = sum(rendas) / len(rendas)
            dp = (sum((r - media) ** 2 for r in rendas) / len(rendas)) ** 0.5
            print([round((r - media) / media, 2) for r in rendas])
         '''),
         "linha": 4, "correcao": "print([round((r - media) / dp, 2) for r in rendas])", "saida": "[-1.22, 0.0, 1.22]",
         "passos": ["Na linha 4, divide pela média (5000): −0.4, 0 e 0.4.",
                    "O z-score divide pelo desvio: √(8000000 / 3) ≈ 1633.",
                    "−2000 / 1633 ≈ −1.22: sai <code>[-1.22, 0.0, 1.22]</code>."],
         "x": "O z-score divide pelo desvio padrão, não pela média. Depois disso, renda e idade ficam na mesma escala e pesam parecido na distância."},
        {"k": "conceito", "pergunta": "Por que o KNN é rápido para treinar e lento para prever?",
         "opcoes": ["No treino ele só guarda os exemplos; na previsão, mede a distância até todos eles", "Porque usa GPU no treino", "Porque o treino é feito em paralelo", "É o contrário: lento no treino"],
         "correta": 0,
         "porques": ["", "O KNN não usa GPU no treino; ele só guarda os dados.", "Não há treino a paralelizar: ele só guarda.", "É o oposto: o treino é instantâneo."],
         "passos": ["Treinar o KNN é só guardar os exemplos.",
                    "Prever exige medir a distância do ponto novo a cada exemplo guardado."],
         "x": "É um modelo \"preguiçoso\". Com milhões de exemplos, prever exige índices de busca aproximada, os mesmos dos bancos vetoriais."},
        {"k": "conceito", "pergunta": "Qual configuração tende ao overfitting: k = 1 ou k = 50?",
         "opcoes": ["k = 1: a previsão segue cada exemplo, inclusive o ruído", "k = 50", "As duas igualmente", "Nenhuma: o KNN não sofre overfitting"],
         "correta": 0,
         "porques": ["", "k = 50 faz uma média de muitos vizinhos: suaviza demais.", "Não: k pequeno segue o ruído e k grande suaviza.", "O KNN sofre overfitting quando k é pequeno."],
         "passos": ["Com k = 1, cada ponto do treino decide sozinho a região em volta dele.",
                    "Um ponto ruidoso muda a previsão: overfitting."],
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
         "porques": ["", "0.5 é a chance de \"grátis\" dado spam, e não o contrário.", "0.2 é só o numerador; falta dividir pela chance total de \"grátis\".", "0.4 é a chance antes de ver a palavra."],
         "passos": ["Numerador: 0.5 × 0.4 = 0.2.",
                    "Denominador: 0.2 + 0.05 × 0.6 = 0.23.",
                    "0.2 / 0.23 ≈ <code>0.87</code>."],
         "x": "Teorema de Bayes: priori × verossimilhança, dividido pela soma das duas classes. A palavra sobe a chance de 40% para 87%."},
        {"k": "saida", "codigo": c('''
            contagem_palavra, total_palavras, vocabulario = 0, 100, 50
            sem = contagem_palavra / total_palavras
            com = (contagem_palavra + 1) / (total_palavras + vocabulario)
            print(sem, round(com, 4))
         '''),
         "opcoes": ["0.0 0.0067", "0.0 0.0", "0.01 0.0067", "1.0 0.0067"],
         "correta": 0,
         "porques": ["", "A suavização soma 1 em cima: 1 / 150 não é zero.", "Sem suavização dá 0, mas não é 0.01: a contagem é 0.", "Sem suavização: 0 / 100 = 0.0, e não 1.0."],
         "passos": ["Sem suavização: 0 / 100 = 0.0.",
                    "Com Laplace: (0 + 1) / (100 + 50) = 1 / 150.",
                    "Sai <code>0.0 0.0067</code>."],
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
         "porques": ["", "1e-400 está abaixo do menor float: vira 0.0.", "A soma dos logs não é zero: cada log(1e-5) ≈ −11.5.", "−11.5 é o log de uma palavra só; somando as 80, dá −921."],
         "passos": ["O produto seria 1e-400, pequeno demais para um float: vira 0.0.",
                    "Cada log(1e-5) ≈ −11.513; 80 deles somam ≈ −921.0.",
                    "Sai <code>0.0 -921.0</code>."],
         "x": "1e-400 é pequeno demais para um float e vira 0 (underflow). Somando os logaritmos, o número fica representável e a comparação entre classes continua possível."},
        {"k": "saida", "codigo": c('''
            import math
            log_spam = math.log(0.4) + math.log(0.5) + math.log(0.3)
            log_ok = math.log(0.6) + math.log(0.05) + math.log(0.2)
            print("spam" if log_spam > log_ok else "ok")
         '''),
         "opcoes": ["spam", "ok", "empate", "ValueError"],
         "correta": 0,
         "porques": ["", "ok soma logs de 0.6 × 0.05 × 0.2 = 0.006, menos que 0.06.", "Os valores são diferentes; não há empate.", "Todos os números são positivos: o log funciona."],
         "passos": ["Spam: 0.4 × 0.5 × 0.3 = 0.06.",
                    "ok: 0.6 × 0.05 × 0.2 = 0.006.",
                    "Somar logs mantém a ordem: spam vence."],
         "x": "Cada classe soma o log da priori com os logs das palavras. Vence a classe com a maior soma: aqui spam (0,06 contra 0,006, em probabilidade)."},
        {"k": "lacuna", "pergunta": "Complete a suavização de Laplace.",
         "codigo": c('''
            cont, total, vocab = 0, 20, 10
            p = (cont + ____) / (total + vocab)
            print(round(p, 3))
         '''),
         "opcoes": ["1", "0", "vocab", "total"], "correta": 0, "saida": "0.033",
         "porques": ["", "Com 0, a probabilidade fica 0.", "Somar o vocabulário em cima dá 10 / 30.", "Somar o total em cima dá 20 / 30."],
         "passos": ["Laplace soma 1 em cima.",
                    "(0 + 1) / (20 + 10) = 1 / 30.",
                    "Sai <code>0.033</code>."],
         "x": "Somar 1 a cada contagem (e o tamanho do vocabulário ao total) garante que nenhuma palavra tenha probabilidade zero."},
        {"k": "lacuna", "pergunta": "Complete para combinar as probabilidades sem underflow.",
         "codigo": c('''
            import math
            probs = [0.5, 0.2, 0.1]
            print(round(____(math.log(p) for p in probs), 3))
         '''),
         "opcoes": ["sum", "max", "min", "len"], "correta": 0, "saida": "-4.605",
         "porques": ["", "<code>max</code> fica só com log 0.5.", "<code>min</code> fica só com log 0.1.", "<code>len</code> não funciona com um gerador: TypeError."],
         "passos": ["log 0.5 ≈ −0.693; log 0.2 ≈ −1.609; log 0.1 ≈ −2.303.",
                    "Somando: −4.605.",
                    "É o mesmo que log(0.5 × 0.2 × 0.1) = log 0.01."],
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
         "passos": ["Na linha 5, \"grátis\" tem contagem 0: o produto vira 0 e dá False.",
                    "Com Laplace: (cont + 1) / (total + vocab).",
                    "promoção: 4 / 12; grátis: 1 / 12. Produto acima de 0: <code>True</code>."],
         "x": "Uma única palavra com contagem zero anula todas as outras evidências. A suavização de Laplace resolve isso."},
        {"k": "erro", "pergunta": "Teste com 90% de sensibilidade, 5% de falso positivo, numa doença com 1% de prevalência. Em qual linha está o erro?",
         "codigo": c('''
            p_doenca, sens, falso_pos = 0.01, 0.9, 0.05
            p_pos = sens * p_doenca
            print(round(sens * p_doenca / p_pos, 3))
         '''),
         "linha": 2, "correcao": "p_pos = sens * p_doenca + falso_pos * (1 - p_doenca)", "saida": "0.154",
         "passos": ["Na linha 2, a chance de dar positivo conta só os doentes: o resultado vira 1.0.",
                    "Positivos também vêm dos sadios: 0.05 × 0.99 = 0.0495.",
                    "0.009 / (0.009 + 0.0495) ≈ <code>0.154</code>."],
         "x": "O denominador precisa somar os positivos verdadeiros e os falsos. Com a conta certa, um positivo indica só 15% de chance de doença."},
        {"k": "conceito", "pergunta": "\"Banco\" e \"juros\" costumam aparecer juntas. Como o Naive Bayes trata as duas palavras?",
         "opcoes": ["Como independentes, dada a classe: multiplica as chances de cada uma, como se não tivessem relação", "Como uma palavra só", "Ignora as duas", "Soma as duas e divide por 2"],
         "correta": 0,
         "porques": ["", "Cada palavra conta separada; não viram uma só.", "As duas palavras entram na conta.", "As chances se multiplicam (ou os logs se somam); não é média."],
         "passos": ["O Naive Bayes supõe que as palavras são independentes, dada a classe.",
                    "Ele multiplica a chance de cada palavra, mesmo que andem juntas."],
         "x": "É a suposição \"ingênua\". Mesmo errada, a classificação costuma funcionar bem, porque o que importa é qual classe tem o maior escore."},
        {"k": "conceito", "pergunta": "Por que o Naive Bayes é um bom primeiro modelo (baseline) para textos?",
         "opcoes": ["Treina e prevê muito rápido, funciona com poucos dados e mostra quais palavras pesam", "Porque sempre vence os outros modelos", "Porque entende o contexto das frases", "Porque não precisa de rótulos"],
         "correta": 0,
         "porques": ["", "Não vence sempre; serve de referência.", "Ele trata as palavras como independentes: não entende contexto.", "Ele precisa de rótulos: é supervisionado."],
         "passos": ["Treinar é contar palavras por classe: muito rápido.",
                    "Se um modelo complexo não o supera, algo está errado."],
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
         "porques": ["", "2.5 é ‖w‖ / 2; a margem é 2 / ‖w‖.", "5.0 é ‖w‖.", "0.2 é 1 / ‖w‖; falta o 2."],
         "passos": ["‖w‖ = √(9 + 16) = 5.",
                    "Margem: 2 / 5.",
                    "Sai <code>0.4</code>."],
         "x": "‖w‖ = 5, então a margem é 0,4. A SVM procura a fronteira de maior margem, o que equivale a pesos pequenos."},
        {"k": "saida", "codigo": c('''
            w, b = (1.0, -1.0), 0.5
            for x in [(2, 1), (0, 3)]:
                escore = w[0] * x[0] + w[1] * x[1] + b
                print(x, escore, "+1" if escore >= 0 else "-1")
         '''),
         "opcoes": ["(2, 1) 1.5 +1\n(0, 3) -2.5 -1", "(2, 1) 1.5 -1\n(0, 3) -2.5 +1", "(2, 1) 0.5 +1\n(0, 3) -3.5 -1", "(2, 1) 1.5 +1\n(0, 3) 2.5 +1"],
         "correta": 0,
         "porques": ["", "Os rótulos estão invertidos: escore positivo é +1.", "Isso seria subtrair o b.", "(0, 3): 0 − 3 + 0.5 = −2.5, negativo."],
         "passos": ["(2, 1): 2 − 1 + 0.5 = 1.5, positivo: +1.",
                    "(0, 3): 0 − 3 + 0.5 = −2.5, negativo: −1.",
                    "Cada ponto sai numa linha."],
         "x": "A classe vem do lado da fronteira, dado pelo sinal do escore w·x + b. O tamanho do escore diz o quão longe da fronteira o ponto está."},
        {"k": "saida", "codigo": c('''
            def hinge(y, escore):
                return max(0, 1 - y * escore)

            print(hinge(1, 2.0), hinge(1, 0.5), hinge(-1, 0.5))
         '''),
         "opcoes": ["0 0.5 1.5", "0 0 0", "1 0.5 0.5", "-1.0 0.5 1.5"],
         "correta": 0,
         "porques": ["", "Os dois últimos têm perda: um está dentro da margem e o outro do lado errado.", "hinge(1, 2.0) = max(0, −1) = 0; e hinge(−1, 0.5) = 1.5.", "O max corta o −1 em 0."],
         "passos": ["(1, 2.0): 1 − 2 = −1, vira 0.",
                    "(1, 0.5): 1 − 0.5 = 0.5.",
                    "(−1, 0.5): 1 + 0.5 = 1.5."],
         "x": "A perda hinge é zero quando o ponto está do lado certo e fora da margem (escore × y ≥ 1). Dentro da margem ou do lado errado, ela cresce."},
        {"k": "saida", "codigo": c('''
            import math

            def rbf(a, b, gama=0.5):
                return math.exp(-gama * math.dist(a, b) ** 2)

            print(rbf((0, 0), (0, 0)), round(rbf((0, 0), (2, 0)), 3))
         '''),
         "opcoes": ["1.0 0.135", "0.0 2.0", "1.0 2.0", "0.5 0.135"],
         "correta": 0,
         "porques": ["", "Isso são as distâncias; o RBF é a semelhança.", "2.0 é a distância; o RBF de (2, 0) é e^(−2).", "Pontos iguais dão e⁰ = 1, e não 0.5."],
         "passos": ["Pontos iguais: e^(−0.5 × 0) = 1.0.",
                    "Distância 2: e^(−0.5 × 4) = e^(−2) ≈ 0.135.",
                    "Sai <code>1.0 0.135</code>."],
         "x": "O kernel RBF mede semelhança: 1 para pontos iguais, caindo com a distância. Com ele, a SVM desenha fronteiras curvas sem criar as colunas novas de fato (o truque do kernel)."},
        {"k": "lacuna", "pergunta": "Complete o escore w·x + b.",
         "codigo": c('''
            w, b = (2.0, 0.0), -3.0
            x = (1.0, 5.0)
            escore = w[0] * x[0] + w[1] * x[1] ____ b
            print(escore)
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "-1.0",
         "porques": ["", "Com <code>-</code>: 2 − (−3) = 5.0.", "Com <code>*</code>, o b multiplica só o último termo (que é 0): 2.0.", "Com <code>/</code>, o b divide só o último termo: 2.0."],
         "passos": ["2 × 1 + 0 × 5 = 2.",
                    "Somando b: 2 + (−3) = −1.",
                    "Sai <code>-1.0</code>."],
         "x": "O viés b desloca a fronteira. Aqui o escore negativo põe o ponto do lado da classe −1."},
        {"k": "lacuna", "pergunta": "Complete a perda hinge.",
         "codigo": c('''
            def hinge(y, escore):
                return ____(0, 1 - y * escore)

            print(hinge(1, 0.3))
         '''),
         "opcoes": ["max", "min", "sum", "abs"], "correta": 0, "saida": "0.7",
         "porques": ["", "<code>min</code> dá 0, como se não houvesse perda.", "<code>sum</code> recebe uma lista, e 0 não é: TypeError.", "<code>abs</code> recebe um número só: TypeError."],
         "passos": ["1 − 1 × 0.3 = 0.7.",
                    "<code>max(0, 0.7)</code> = 0.7.",
                    "Sai <code>0.7</code>."],
         "x": "Um ponto do lado certo, mas dentro da margem (0,3 &lt; 1), ainda gera perda: a SVM quer distância de folga."},
        {"k": "erro", "pergunta": "Um ponto bem classificado e longe da margem deveria ter perda 0. Em qual linha está o erro?",
         "codigo": c('''
            def hinge(y, escore):
                return 1 - y * escore

            print(hinge(1, 3.0))
         '''),
         "linha": 2, "correcao": "    return max(0, 1 - y * escore)", "saida": "0",
         "passos": ["Na linha 2, 1 − 3 = −2.0: perda negativa.",
                    "<code>max(0, ...)</code> corta em 0.",
                    "Sai <code>0</code>."],
         "x": "Sem o <code>max(0, ...)</code>, pontos muito bem classificados dariam perda negativa e \"compensariam\" os erros dos outros."},
        {"k": "erro", "pergunta": "Na SVM, as classes são −1 e +1. Em qual linha está o erro?",
         "codigo": c('''
            def hinge(y, escore):
                return max(0, 1 - y * escore)

            y = 0
            print(hinge(y, -2.0))
         '''),
         "linha": 4, "correcao": "y = -1", "saida": "0",
         "passos": ["Na linha 4, com y = 0: 1 − 0 × (−2) = 1.0.",
                    "Na SVM, a classe negativa é −1.",
                    "Com y = −1: 1 − 2 = −1, vira <code>0</code>."],
         "x": "Com y = 0, o produto y × escore some e a perda vira sempre 1. A conta da hinge supõe rótulos −1 e +1."},
        {"k": "conceito", "pergunta": "Se você apagar pontos bem longe da fronteira, a SVM treinada muda?",
         "opcoes": ["Não: a fronteira depende só dos pontos mais próximos dela, os vetores de suporte", "Sim, sempre", "Sim, ela fica mais larga", "Só se forem da classe positiva"],
         "correta": 0,
         "porques": ["", "Quem define a fronteira são os vetores de suporte.", "A margem é decidida pelos pontos mais próximos.", "Vale para as duas classes."],
         "passos": ["A fronteira é escolhida pelos pontos que encostam na margem.",
                    "Pontos longe dela não mudam nada."],
         "x": "Os vetores de suporte \"seguram\" a margem. Os outros pontos poderiam sumir sem mudar a fronteira."},
        {"k": "conceito", "pergunta": "O que acontece com um C muito pequeno numa SVM?",
         "opcoes": ["Margem larga que tolera mais erros no treino (mais regularização, risco de underfitting)", "Margem estreita que não tolera erro nenhum", "O treino fica impossível", "A SVM vira uma árvore"],
         "correta": 0,
         "porques": ["", "Isso é C muito alto.", "O treino roda normalmente.", "Continua sendo uma SVM."],
         "passos": ["C pesa os erros no treino.",
                    "C pequeno: erros custam pouco, e a margem fica larga."],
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
         "porques": ["", "(0, 1) e (1, 0) estão a √2 ≈ 1.41 um do outro: também têm 3 vizinhos.", "Está invertido: o (5, 5) é o isolado.", "O (5, 5) só tem a si mesmo no raio."],
         "passos": ["Os 3 primeiros estão a no máximo 1.41 entre si: cada um tem 3 vizinhos.",
                    "O (5, 5) só tem a si mesmo: 1 vizinho.",
                    "Sai <code>[True, True, True, False]</code>."],
         "x": "Ponto núcleo tem pelo menos min_samples vizinhos dentro do raio eps. O (5, 5) está isolado: vira ruído, rótulo −1."},
        {"k": "saida", "codigo": c('''
            rotulos = [0, 0, 1, -1, 1, -1]
            print(rotulos.count(-1), len(set(rotulos) - {-1}))
         '''),
         "opcoes": ["2 2", "2 3", "0 3", "4 2"],
         "correta": 0,
         "porques": ["", "Ao tirar o −1, sobram 2 grupos, e não 3.", "Há dois −1 na lista.", "4 são os pontos em grupos; os de ruído são 2."],
         "passos": ["Ruído (−1): 2 pontos.",
                    "Rótulos distintos: {0, 1, −1}; sem o −1: 2 grupos.",
                    "Sai <code>2 2</code>."],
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
         "porques": ["", "Está invertido: simples é o menor par.", "Os pares extremos são 1→4 (3) e 0→9 (9).", "A completa usa o par mais distante."],
         "passos": ["Par mais próximo: (1, 0) e (4, 0), distância 3.",
                    "Par mais distante: (0, 0) e (9, 0), distância 9.",
                    "Sai <code>3.0 9.0</code>."],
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
         "porques": ["", "3 fusões ficam abaixo de 5, e não 2.", "A fusão 7.5 fica acima do corte.", "As fusões abaixo do corte reduzem os grupos."],
         "passos": ["Abaixo de 5: 0.5, 1.2 e 2.0 = 3 fusões.",
                    "Cada fusão junta 2 grupos em 1.",
                    "5 − 3 = <code>2</code>."],
         "x": "Cada fusão abaixo do corte junta dois grupos: 5 pontos − 3 fusões = 2 grupos. O salto grande (de 2,0 para 7,5) indica um bom lugar para cortar."},
        {"k": "lacuna", "pergunta": "Complete para contar os pontos dentro do raio eps (incluindo a borda).",
         "codigo": c('''
            import math
            pontos = [(0, 0), (0, 2), (3, 0)]
            eps = 2
            print(sum(math.dist((0, 0), q) ____ eps for q in pontos))
         '''),
         "opcoes": ["<=", "<", ">", "=="], "correta": 0, "saida": "2",
         "porques": ["", "<code>&lt;</code> deixa de fora a borda (o 2).", "<code>&gt;</code> conta só o de fora.", "<code>==</code> conta só o da borda."],
         "passos": ["Distâncias: 0, 2 e 3.",
                    "Dentro do raio, incluindo a borda: 0 e 2.",
                    "Sai <code>2</code>."],
         "x": "A vizinhança do DBSCAN é tudo que está a no máximo eps de distância. O próprio ponto conta."},
        {"k": "lacuna", "pergunta": "Complete a distância de ligação simples entre os grupos.",
         "codigo": c('''
            import math
            a = [(0, 0)]
            b = [(3, 4), (6, 8)]
            print(____(math.dist(p, q) for p in a for q in b))
         '''),
         "opcoes": ["min", "max", "sum", "len"], "correta": 0, "saida": "5.0",
         "porques": ["", "<code>max</code> é a ligação completa.", "<code>sum</code> soma as duas distâncias.", "<code>len</code> não aceita gerador: TypeError."],
         "passos": ["Distâncias: (3, 4) = 5 e (6, 8) = 10.",
                    "A ligação simples usa o menor.",
                    "Sai <code>5.0</code>."],
         "x": "Ligação simples: o par mais próximo. Ela encadeia grupos alongados; a completa prefere grupos compactos."},
        {"k": "erro", "pergunta": "O DBSCAN achou 2 grupos e algum ruído. Em qual linha está o erro?",
         "codigo": c('''
            rotulos = [0, 0, 1, -1, -1]
            print(len(set(rotulos)), "grupos")
         '''),
         "linha": 2, "correcao": 'print(len(set(rotulos) - {-1}), "grupos")', "saida": "2 grupos",
         "passos": ["Na linha 2, <code>set(rotulos)</code> = {0, 1, −1}: 3.",
                    "O −1 é ruído, e não um grupo.",
                    "Tirando o −1: <code>2 grupos</code>."],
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
         "passos": ["Na linha 4, cada ponto tem 3 vizinhos, e 3 &gt; 3 é False.",
                    "A regra é \"pelo menos\": <code>&gt;=</code>.",
                    "Todos viram núcleo: <code>3</code>."],
         "x": "A regra é \"pelo menos\" min_samples vizinhos: maior ou igual. Com o maior estrito, ninguém vira núcleo e tudo vira ruído."},
        {"k": "conceito", "pergunta": "Dados em formato de duas meias-luas encaixadas. Por que o DBSCAN separa melhor que o K-Means?",
         "opcoes": ["Ele agrupa por densidade e segue formas curvas; o K-Means supõe grupos redondos em volta de um centro", "Porque é mais rápido", "Porque precisa de k", "Porque usa rótulos"],
         "correta": 0,
         "porques": ["", "Velocidade não muda a forma dos grupos.", "Pedir k não ajuda; o DBSCAN nem pede.", "Nenhum dos dois usa rótulos."],
         "passos": ["O K-Means corta o espaço em regiões em volta de centros.",
                    "O DBSCAN segue a densidade, ponto a ponto, e acompanha a curva."],
         "x": "Além disso, o DBSCAN não pede o número de grupos e marca o ruído. Em troca, você escolhe eps e min_samples."},
        {"k": "conceito", "pergunta": "No dendrograma, há um grande salto de altura entre a fusão que deixa 3 grupos e a que deixa 2. O que isso sugere?",
         "opcoes": ["Cortar antes do salto: há 3 grupos bem separados", "Usar 1 grupo", "Usar tantos grupos quantos pontos", "Que o algoritmo falhou"],
         "correta": 0,
         "porques": ["", "Um grupo só junta grupos claramente separados.", "Cada ponto sozinho não é agrupar.", "O salto é informação útil, e não falha."],
         "passos": ["O salto mostra que a fusão seguinte junta grupos distantes.",
                    "Cortar logo antes dele mantém os 3 grupos bem separados."],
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
         "porques": ["", "Sem o abs seria −1; o L1 usa abs.", "5.0 seria a raiz do L2; aqui não há raiz.", "Está invertido: L1 é 7 e L2 é 25."],
         "passos": ["L1: |3| + |−4| + 0 = 7.0.",
                    "L2: 9 + 16 + 0 = 25.0.",
                    "Sai <code>7.0 25.0</code>."],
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
         "porques": ["", "O alpha soma 14 no denominador: o peso cai.", "Está invertido: sem alpha é 2.0.", "O Ridge encolhe, mas não zera."],
         "passos": ["Σxy = 2 + 8 + 18 = 28; Σx² = 14.",
                    "alpha 0: 28 / 14 = 2.0.",
                    "alpha 14: 28 / 28 = 1.0."],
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
         "porques": ["", "0.3 e −0.2 estão dentro de ±0.5: viram 0.", "Os grandes encolhem 0.5: 2 → 1.5 e −1 → −0.5.", "0.3 e −0.2 viram 0."],
         "passos": ["2.0: maior que 0.5, encolhe para 1.5.",
                    "0.3 e −0.2: dentro de ±0.5, viram 0.0.",
                    "−1.0: encolhe para −0.5."],
         "x": "Pesos pequenos viram exatamente zero: o Lasso faz seleção de atributos. Os grandes só encolhem."},
        {"k": "saida", "codigo": c('''
            mse, w, alpha = 1.2, [2.0, -1.0], 0.1
            print(round(mse + alpha * sum(v ** 2 for v in w), 2))
         '''),
         "opcoes": ["1.7", "1.2", "0.7", "1.3"],
         "correta": 0,
         "porques": ["", "Faltou a penalidade.", "A penalidade soma, e não subtrai.", "A penalidade é 0.1 × 5 = 0.5, e não 0.1."],
         "passos": ["Penalidade: 0.1 × (4 + 1) = 0.5.",
                    "1.2 + 0.5 = 1.7.",
                    "Sai <code>1.7</code>."],
         "x": "O custo regularizado soma o erro e a penalidade: 1,2 + 0,1 × (4 + 1). O treino equilibra os dois."},
        {"k": "lacuna", "pergunta": "Complete a penalidade L1.",
         "codigo": c('''
            w = [0.5, -2.0]
            print(sum(____(v) for v in w))
         '''),
         "opcoes": ["abs", "float", "round", "int"], "correta": 0, "saida": "2.5",
         "porques": ["", "<code>float</code> mantém o sinal: 0.5 − 2 = −1.5.", "<code>round(0.5)</code> = 0, e −2 fica: −2.", "<code>int(0.5)</code> = 0: −2."],
         "passos": ["|0.5| = 0.5 e |−2| = 2.",
                    "Soma: 2.5.",
                    "Sai <code>2.5</code>."],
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
         "porques": ["", "Sem alpha, w = 5 / 5 = 1.0: não encolhe.", "Com 1: 5 / 6 ≈ 0.83.", "Com 10: 5 / 15 ≈ 0.33, encolhe demais."],
         "passos": ["Σxy = 1 + 4 = 5 e Σx² = 1 + 4 = 5.",
                    "Para w = 0.5, o denominador precisa ser 10.",
                    "5 + alpha = 10: alpha = 5."],
         "x": "Σxy = 5 e Σx² = 5: com alpha = 5, w = 5/10. Quanto maior o alpha, menor o peso."},
        {"k": "erro", "codigo": c('''
            mse, w, alpha = 1.0, [3.0], 0.1
            custo = mse - alpha * sum(v ** 2 for v in w)
            print(round(custo, 2))
         '''),
         "linha": 2, "correcao": "custo = mse + alpha * sum(v ** 2 for v in w)", "saida": "1.9",
         "passos": ["Na linha 2, a penalidade é subtraída: 1.0 − 0.1 × 9 = 0.1.",
                    "A penalidade se soma ao erro.",
                    "1.0 + 0.9 = <code>1.9</code>."],
         "x": "Com o sinal de menos, a \"penalidade\" vira prêmio: o treino seria incentivado a aumentar os pesos, o contrário do que se quer."},
        {"k": "erro", "pergunta": "O código deveria calcular a penalidade L2 (Ridge). Em qual linha está o erro?",
         "codigo": c('''
            w = [3.0, -4.0]
            l2 = sum(abs(v) for v in w)
            print(l2)
         '''),
         "linha": 2, "correcao": "l2 = sum(v ** 2 for v in w)", "saida": "25.0",
         "passos": ["Na linha 2, a soma de absolutos é L1: 3 + 4 = 7.0.",
                    "L2 eleva ao quadrado.",
                    "9 + 16 = <code>25.0</code>."],
         "x": "Soma de absolutos é a L1 (Lasso). A L2 (Ridge) eleva ao quadrado."},
        {"k": "conceito", "pergunta": "Você tem 500 atributos e suspeita que só uns 20 importam. Qual regularização ajuda a selecionar?",
         "opcoes": ["Lasso (L1), que zera os pesos dos atributos inúteis", "Ridge (L2), que zera pesos", "Nenhuma", "Aumentar a taxa de aprendizado"],
         "correta": 0,
         "porques": ["", "Ridge encolhe todos os pesos, mas não zera nenhum.", "Sem regularização, os 480 inúteis continuam com peso.", "A taxa de aprendizado não seleciona atributos."],
         "passos": ["Selecionar é deixar peso zero nos atributos inúteis.",
                    "O L1 (Lasso) faz exatamente isso."],
         "x": "Ridge encolhe todos sem zerar; Lasso zera e, de quebra, seleciona. Elastic Net mistura os dois."},
        {"k": "conceito", "pergunta": "Por que padronizar os atributos antes de regularizar?",
         "opcoes": ["A penalidade compara os tamanhos dos pesos; com escalas diferentes, ela puniria os atributos de forma desigual", "Porque o modelo fica mais rápido", "Porque sem isso o Lasso não roda", "Não precisa"],
         "correta": 0,
         "porques": ["", "A velocidade não é o motivo.", "O Lasso roda sem padronizar, só que pune errado.", "Precisa: a penalidade depende da unidade de cada atributo."],
         "passos": ["Um atributo medido em escala grande ganha peso pequeno, e vice-versa.",
                    "Padronizando, a penalidade trata todos os atributos por igual."],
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
         "porques": ["", "24.5 é a média, e não a mediana.", "Os desvios ordenados são 0.5, 0.5, 0.5, 1.5, 1.5 e 84.5: a mediana é 1.0.", "A mediana de 6 valores é a média dos dois do meio: 10.5."],
         "passos": ["Ordenado: 9, 10, 10, 11, 12, 95. Mediana: (10 + 11) / 2 = 10.5.",
                    "Desvios: 0.5, 0.5, 0.5, 1.5, 1.5 e 84.5. Mediana: 1.0.",
                    "(95 − 10.5) / 1.0 = 84.5."],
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
         "porques": ["", "84.5 é o z robusto; aqui é média e desvio.", "O z do 95 fica abaixo de 3, por causa do próprio 95.", "95 está longe da média 24.5."],
         "passos": ["Média: 147 / 6 = 24.5.",
                    "Desvio: ≈ 31.5, inflado pelo próprio 95.",
                    "(95 − 24.5) / 31.5 ≈ <code>2.24</code>."],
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
         "porques": ["", "O <code>sorted</code> final põe os índices em ordem crescente.", "0 e 4 são os escores mais baixos.", "O índice 5 (0.7) é o terceiro maior."],
         "passos": ["Os maiores escores: 0.95 (índice 3) e 0.9 (índice 1).",
                    "Ordenando os índices: <code>[1, 3]</code>."],
         "x": "O limiar de alerta deve caber na capacidade de investigação: os 2 escores mais altos. Alertas demais são ignorados."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([10, 11, 9, 10, 12, 95])
            limite = np.percentile(x, 95)
            print(x[x > limite])
         '''),
         "opcoes": ["[95]", "[12 95]", "[]", "[10 11 9 10 12]"],
         "correta": 0,
         "porques": ["", "O percentil 95 fica bem acima de 12.", "O 95 passa do limite.", "Os normais ficam abaixo do limite."],
         "passos": ["O percentil 95 de 6 valores fica entre 12 e 95: ≈ 74.",
                    "Só o 95 passa disso.",
                    "Sai <code>[95]</code>."],
         "x": "Um corte por percentil marca o topo da distribuição. É simples, mas sempre aponta uma fração fixa, haja anomalia ou não."},
        {"k": "lacuna", "pergunta": "Complete com a medida de centro que resiste a valores extremos.",
         "codigo": c('''
            import statistics as st
            x = [3, 100, 4, 5]
            print(st.____(x))
         '''),
         "opcoes": ["median", "mean", "mode", "pstdev"], "correta": 0, "saida": "4.5",
         "porques": ["", "A média é puxada pelo 100: 28.", "<code>mode</code> com todos diferentes devolve o primeiro: 3.", "<code>pstdev</code> mede espalhamento, e não centro."],
         "passos": ["Ordenado: 3, 4, 5, 100.",
                    "Mediana: (4 + 5) / 2.",
                    "Sai <code>4.5</code>."],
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
         "porques": ["", "<code>round</code> mantém os sinais: a mediana sai 0.0.", "<code>float</code> mantém os sinais: a mediana sai 0.0.", "<code>int</code> mantém os sinais: a mediana sai 0.0."],
         "passos": ["Mediana de [10, 11, 12, 40]: 11.5.",
                    "Desvios absolutos: 1.5, 0.5, 0.5 e 28.5.",
                    "Mediana deles: (0.5 + 1.5) / 2 = <code>1.0</code>."],
         "x": "O MAD é a versão robusta do desvio padrão. O z robusto fica (x − mediana) / MAD."},
        {"k": "erro", "pergunta": "O 95 deveria ser apontado como anomalia. Em qual linha está o erro?",
         "codigo": c('''
            import statistics as st
            x = [10, 11, 9, 10, 12, 95]
            centro, escala = st.mean(x), st.pstdev(x)
            print([v for v in x if abs(v - centro) / escala > 3])
         '''),
         "linha": 3, "correcao": "centro, escala = st.median(x), st.median([abs(v - st.median(x)) for v in x])", "saida": "[95]",
         "passos": ["Na linha 3, média 24.5 e desvio 31.5: o 95 fica a 2.24 desvios, abaixo de 3.",
                    "Com mediana (10.5) e MAD (1.0), ele fica a 84.5.",
                    "Sai <code>[95]</code>."],
         "x": "Média e desvio são contaminados pela própria anomalia, que fica escondida. Com mediana e MAD, ela aparece."},
        {"k": "erro", "pergunta": "Os alertas deveriam ser os 2 maiores escores. Em qual linha está o erro?",
         "codigo": c('''
            escores = [0.2, 0.9, 0.4, 0.95]
            alertas = sorted(escores)[:2]
            print(alertas)
         '''),
         "linha": 2, "correcao": "alertas = sorted(escores, reverse=True)[:2]", "saida": "[0.95, 0.9]",
         "passos": ["Na linha 2, <code>sorted</code> ordena do menor para o maior: 0.2 e 0.4 primeiro.",
                    "Os alertas são os maiores: <code>reverse=True</code>.",
                    "Sai <code>[0.95, 0.9]</code>."],
         "x": "<code>sorted</code> ordena do menor para o maior: sem <code>reverse=True</code>, os alertas seriam os casos mais normais."},
        {"k": "conceito", "pergunta": "Você tem milhões de transações e só 12 fraudes confirmadas. Qual abordagem faz sentido para começar?",
         "opcoes": ["Aprender o comportamento normal e apontar o que foge dele (não supervisionado)", "Treinar um classificador só com as 12 fraudes", "Descartar o problema", "Usar acurácia como métrica"],
         "correta": 0,
         "porques": ["", "12 exemplos são poucos para aprender o que é fraude.", "O problema é tratável: aprende-se o normal.", "Com fraudes raríssimas, a acurácia é quase 100% sem achar nada."],
         "passos": ["Há milhões de exemplos normais.",
                    "Aprender o normal e apontar o que foge dele não depende das 12 fraudes."],
         "x": "Com tão poucos exemplos rotulados, aprender \"o que é fraude\" é difícil. Aprender \"o que é normal\" é mais viável."},
        {"k": "conceito", "pergunta": "No Isolation Forest, por que um ponto anômalo recebe escore alto?",
         "opcoes": ["Ele é isolado com poucos cortes aleatórios, porque está longe dos outros", "Porque tem o maior valor da coluna", "Porque está no centro dos dados", "Porque foi rotulado como anomalia"],
         "correta": 0,
         "porques": ["", "Não depende de ter o maior valor; depende de estar isolado.", "Pontos no centro precisam de muitos cortes.", "O Isolation Forest não usa rótulos."],
         "passos": ["Cortes aleatórios separam os pontos.",
                    "Um ponto longe dos outros fica sozinho depois de poucos cortes."],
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
         "porques": ["", "Isso é min-max, de 0 a 1.", "Isso é só centralizar, sem dividir pelo desvio.", "Dividir por 10 seria o desvio amostral; o numpy usa o populacional (≈ 8.16)."],
         "passos": ["Média 20; desvio √(200 / 3) ≈ 8.165.",
                    "(10 − 20) / 8.165 ≈ −1.225.",
                    "Sai <code>[-1.225 0. 1.225]</code>."],
         "x": "Padronização (z-score): média 0 e desvio 1. Cada valor vira \"quantos desvios está da média\"."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            x = np.array([5.0, 10.0, 25.0])
            print((x - x.min()) / (x.max() - x.min()))
         '''),
         "opcoes": ["[0.   0.25 1.  ]", "[0.2 0.4 1. ]", "[-1.  0.  1.]", "[0.   0.5  1.  ]"],
         "correta": 0,
         "porques": ["", "Isso é dividir pelo máximo, sem subtrair o mínimo.", "Isso seria centrar; min-max vai de 0 a 1.", "10 não está no meio: (10 − 5) / 20 = 0.25."],
         "passos": ["Mínimo 5, máximo 25: amplitude 20.",
                    "(5 − 5) / 20 = 0; (10 − 5) / 20 = 0.25; (25 − 5) / 20 = 1.",
                    "Sai <code>[0. 0.25 1.]</code>."],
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
         "porques": ["", "Isso é min-max, esmagado pelo 100.", "O escalonamento robusto não corta os extremos.", "O 100 vira (100 − 3) / 2 = 48.5, e não 1."],
         "passos": ["Q1 = 2, mediana = 3 e Q3 = 4: IQR = 2.",
                    "(x − 3) / 2: −1, −0.5, 0, 0.5.",
                    "O 100 vira 48.5."],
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
         "porques": ["", "40 não é a média do treino (20).", "40 está a mais de 1 desvio.", "20 é a diferença; falta dividir pelo desvio."],
         "passos": ["Média do treino: 20; desvio: ≈ 8.165.",
                    "40 − 20 = 20.",
                    "20 / 8.165 ≈ <code>2.449</code>."],
         "x": "Dados novos usam os números aprendidos no treino. Um valor fora da faixa do treino simplesmente vira um z maior."},
        {"k": "lacuna", "pergunta": "Complete o min-max.",
         "codigo": c('''
            x = [2.0, 4.0, 6.0]
            lo, hi = min(x), max(x)
            print([(v - lo) / (hi ____ lo) for v in x])
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "[0.0, 0.5, 1.0]",
         "porques": ["", "Com <code>+</code>, divide por 8: vai só até 0.5.", "Com <code>*</code>, divide por 12.", "Com <code>/</code>, divide por 3: passa de 1."],
         "passos": ["Amplitude: 6 − 2 = 4.",
                    "(2 − 2) / 4 = 0; (4 − 2) / 4 = 0.5; (6 − 2) / 4 = 1.",
                    "Sai <code>[0.0, 0.5, 1.0]</code>."],
         "x": "(v − mínimo) / (máximo − mínimo): a amplitude no denominador põe tudo entre 0 e 1."},
        {"k": "lacuna", "pergunta": "Complete a padronização.",
         "codigo": c('''
            import numpy as np
            x = np.array([1.0, 3.0])
            print((x - x.mean()) / x.____())
         '''),
         "opcoes": ["std", "mean", "max", "sum"], "correta": 0, "saida": "[-1.  1.]",
         "porques": ["", "Dividir pela média (2) dá ±0.5.", "Dividir pelo máximo (3) dá ±0.33.", "Dividir pela soma (4) dá ±0.25."],
         "passos": ["Média 2: centrado, [−1, 1].",
                    "Desvio: 1.",
                    "[−1, 1] / 1 = <code>[-1. 1.]</code>."],
         "x": "Divide pelo desvio padrão. Assim, atributos em escalas diferentes (anos, reais, metros) passam a ser comparáveis."},
        {"k": "erro", "pergunta": "O escalonamento deveria usar a média do treino. Em qual linha está o erro?",
         "codigo": c('''
            treino, teste = [10.0, 20.0, 30.0], [40.0]
            base = teste
            media = sum(base) / len(base)
            print(teste[0] - media)
         '''),
         "linha": 2, "correcao": "base = treino", "saida": "20.0",
         "passos": ["Na linha 2, a média vem do teste (40): 40 − 40 = 0.0.",
                    "A média deve vir do treino: 20.",
                    "40 − 20 = <code>20.0</code>."],
         "x": "Ajustar o escalonador no teste vaza informação e muda a escala entre treino e teste. Ajuste no treino; aplique nos dois."},
        {"k": "erro", "codigo": c('''
            x = [2.0, 4.0, 6.0]
            print([(v - min(x)) / (max(x) - max(x)) for v in x])
         '''),
         "linha": 2, "correcao": "print([(v - min(x)) / (max(x) - min(x)) for v in x])", "saida": "[0.0, 0.5, 1.0]",
         "passos": ["Na linha 2, <code>max − max</code> = 0: ZeroDivisionError.",
                    "O denominador é a amplitude: 6 − 2 = 4.",
                    "Sai <code>[0.0, 0.5, 1.0]</code>."],
         "x": "<code>max − max</code> é zero: <code>ZeroDivisionError</code>. O denominador é a amplitude, máximo − mínimo."},
        {"k": "conceito", "pergunta": "Qual destes modelos NÃO precisa de escalonamento?",
         "opcoes": ["Árvore de decisão (e florestas)", "KNN", "SVM", "Rede neural"],
         "correta": 0,
         "porques": ["", "O KNN usa distâncias: depende da escala.", "A SVM usa distâncias e margens: depende.", "Redes neurais treinam por gradiente: escalas diferentes atrapalham."],
         "passos": ["Árvores comparam um atributo de cada vez com um limiar.",
                    "A escala só muda o limiar, e não a divisão."],
         "x": "Modelos de distância (KNN, K-Means), de gradiente (redes neurais) ou com regularização (Ridge, Lasso, SVM) dependem da escala; árvores não."},
        {"k": "conceito", "pergunta": "Você padronizou o dataset inteiro e só depois separou o teste. O que aconteceu?",
         "opcoes": ["Vazamento: a média e o desvio já incluíam o teste", "Nada: padronizar não muda os dados", "O modelo ficou mais rápido", "O teste ficou maior"],
         "correta": 0,
         "porques": ["", "Padronizar muda os números com média e desvio que incluíram o teste.", "A velocidade não é o ponto.", "O tamanho do teste não muda."],
         "passos": ["A média e o desvio foram calculados com o teste junto.",
                    "O treino ganhou informação do teste: vazamento."],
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
         "porques": ["", "Está invertido: a classe rara (100) ganha o peso maior.", "Essas são as proporções; o peso é o inverso.", "Pesos iguais não compensam nada."],
         "passos": ["Negativos: 1000 / 1800 ≈ 0.556.",
                    "Positivos: 1000 / 200 = 5.0.",
                    "A rara pesa 9 vezes mais."],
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
         "porques": ["", "(2, 4) é o meio do caminho (t = 0.5).", "Isso iria para antes de a.", "Isso passaria de b."],
         "passos": ["Coordenada 1: 1 + 0.25 × (3 − 1) = 1.5.",
                    "Coordenada 2: 2 + 0.25 × (6 − 2) = 3.0.",
                    "Sai <code>(1.5, 3.0)</code>."],
         "x": "O ponto sintético fica no segmento entre um exemplo e um vizinho da mesma classe: 25% do caminho de a até b."},
        {"k": "saida", "codigo": c('''
            pos = ["p1", "p2"]
            neg = ["n"] * 6
            pos_aumentado = pos * 3
            print(len(pos_aumentado), len(neg))
         '''),
         "opcoes": ["6 6", "2 6", "3 6", "6 2"],
         "correta": 0,
         "porques": ["", "<code>pos * 3</code> repete a lista: 6 itens, e não 2.", "Repete a lista 3 vezes: 2 × 3 = 6.", "Está invertido: neg tem 6."],
         "passos": ["<code>pos * 3</code> = p1, p2 repetidos 3 vezes: 6.",
                    "neg tem 6.",
                    "Sai <code>6 6</code>."],
         "x": "Reamostragem simples: repetir a classe rara até equilibrar. Funciona, mas exemplos repetidos podem levar o modelo a decorá-los."},
        {"k": "saida", "codigo": c('''
            probs = [0.05, 0.15, 0.35, 0.6]
            print(sum(p >= 0.5 for p in probs), sum(p >= 0.2 for p in probs))
         '''),
         "opcoes": ["1 2", "2 1", "1 4", "0 2"],
         "correta": 0,
         "porques": ["", "Está invertido: com 0.2, entram mais.", "0.05 e 0.15 ficam abaixo de 0.2.", "0.6 passa de 0.5."],
         "passos": ["≥ 0.5: só o 0.6 = 1.",
                    "≥ 0.2: 0.35 e 0.6 = 2.",
                    "Sai <code>1 2</code>."],
         "x": "Com classes raras, o modelo dá probabilidades baixas, e o limiar 0,5 acha poucos casos. Ajustar o limiar resolve muito sem tocar nos dados."},
        {"k": "lacuna", "pergunta": "Complete para sortear o fator de interpolação do SMOTE (entre 0 e 1).",
         "codigo": c('''
            import random
            rng = random.Random(0)
            t = rng.____()
            print(0 <= t < 1)
         '''),
         "opcoes": ["random", "randint", "choice", "shuffle"], "correta": 0, "saida": "True",
         "porques": ["", "<code>randint</code> precisa de dois limites: TypeError.", "<code>choice</code> precisa de uma lista: TypeError.", "<code>shuffle</code> precisa de uma lista: TypeError."],
         "passos": ["<code>random()</code> devolve um float em [0, 1).",
                    "Logo, <code>0 &lt;= t &lt; 1</code>.",
                    "Sai <code>True</code>."],
         "x": "<code>random()</code> devolve um float em [0, 1). Cada exemplo sintético usa um t sorteado."},
        {"k": "lacuna", "pergunta": "Complete para repetir a classe rara 3 vezes.",
         "codigo": c('''
            pos = ["p1", "p2"]
            neg = ["n"] * 6
            pos_aumentado = pos ____ 3
            print(len(pos_aumentado) == len(neg))
         '''),
         "opcoes": ["*", "+", "**", "-"], "correta": 0, "saida": "True",
         "porques": ["", "Lista + número: TypeError.", "Lista ** número: TypeError.", "Lista − número: TypeError."],
         "passos": ["<code>pos * 3</code> repete a lista: 6 itens.",
                    "neg tem 6.",
                    "6 == 6: <code>True</code>."],
         "x": "Lista × número repete a lista. Na reamostragem real, sorteia-se com reposição (<code>RandomOverSampler</code>)."},
        {"k": "erro", "pergunta": "A classe positiva (rara) deveria ganhar peso 9. Em qual linha está o erro?",
         "codigo": c('''
            n_neg, n_pos = 900, 100
            peso_pos = n_pos / n_neg
            print(round(peso_pos, 2))
         '''),
         "linha": 2, "correcao": "peso_pos = n_neg / n_pos", "saida": "9.0",
         "passos": ["Na linha 2, 100 / 900 ≈ 0.11: a rara ficou com peso pequeno.",
                    "O peso é o inverso da raridade.",
                    "900 / 100 = <code>9.0</code>."],
         "x": "O peso compensa a raridade: a classe com menos exemplos recebe o peso maior. Invertido, o desequilíbrio piora."},
        {"k": "erro", "pergunta": "O exemplo sintético deveria ficar no meio do caminho entre a e b. Em qual linha está o erro?",
         "codigo": c('''
            a, b, t = 1.0, 3.0, 0.5
            novo = a + t * (a - b)
            print(novo)
         '''),
         "linha": 2, "correcao": "novo = a + t * (b - a)", "saida": "2.0",
         "passos": ["Na linha 2, a − b = −2: 1 + 0.5 × (−2) = 0.0, fora do segmento.",
                    "A direção é de a para b: b − a.",
                    "1 + 0.5 × 2 = <code>2.0</code>."],
         "x": "A direção é de a para b: <code>a + t × (b − a)</code>. Com a subtração invertida, o ponto vai para fora do segmento."},
        {"k": "conceito", "pergunta": "Por que o SMOTE (e qualquer reamostragem) só pode ser aplicado no treino?",
         "opcoes": ["No teste, exemplos sintéticos dariam uma nota falsa; o teste precisa refletir a proporção real", "Porque o SMOTE é lento", "Porque o teste já é balanceado", "Pode aplicar nos dois"],
         "correta": 0,
         "porques": ["", "Não é velocidade.", "O teste tem a proporção real, desbalanceada.", "No teste, os exemplos inventados distorcem a nota."],
         "passos": ["O teste mede o modelo em dados reais.",
                    "Exemplos sintéticos no teste dariam uma nota que não vale para o mundo real."],
         "x": "Faça a divisão primeiro e reamostre só o treino (de preferência dentro do pipeline, em cada rodada da validação)."},
        {"k": "conceito", "pergunta": "Com 1% de casos positivos, qual é o primeiro passo?",
         "opcoes": ["Trocar a métrica (precisão, recall, F1, PR-AUC) antes de mexer nos dados", "Aplicar SMOTE imediatamente", "Remover os negativos", "Usar a acurácia"],
         "correta": 0,
         "porques": ["", "SMOTE pode ajudar, mas primeiro é preciso medir direito.", "Remover os negativos joga informação fora.", "A acurácia passa de 99% sem achar nenhum positivo."],
         "passos": ["Com 1% de positivos, a acurácia engana.",
                    "Métricas como recall, F1 e PR-AUC mostram se os positivos são achados."],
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
         "porques": ["", "a varia: 1, 2, 3.", "c varia: 0 e 1.", "b tem um valor só."],
         "passos": ["<code>nunique</code> conta os valores distintos.",
                    "a: 3; b: 1; c: 2.",
                    "Sai <code>['b']</code>."],
         "x": "Coluna constante não ajuda a distinguir nada: é a primeira a sair."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cm": [150, 160, 170], "m": [1.5, 1.6, 1.7], "peso": [50, 70, 60]})
            print(round(df["cm"].corr(df["m"]), 2), round(df["cm"].corr(df["peso"]), 2))
         '''),
         "opcoes": ["1.0 0.5", "0.5 1.0", "1.0 1.0", "0.0 0.5"],
         "correta": 0,
         "porques": ["", "Está invertido: cm e m são a mesma medida.", "O peso não acompanha a altura de forma perfeita.", "cm e m são proporcionais: correlação 1."],
         "passos": ["m = cm / 100: correlação 1.0.",
                    "Peso: 50, 70, 60 contra 150, 160, 170. Desvios: (−10, −10), (0, 10), (10, 0).",
                    "100 / 200 = 0.5. Sai <code>1.0 0.5</code>."],
         "x": "Altura em cm e em m são a mesma informação (correlação 1): uma é redundante. Já o peso traz informação nova."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": [1, 2], "x_copia": [1, 2], "y": [3, 1]})
            print(df.T.duplicated().tolist())
         '''),
         "opcoes": ["[False, True, False]", "[False, False, False]", "[True, True, False]", "[False, False, True]"],
         "correta": 0,
         "porques": ["", "x_copia repete x.", "A primeira ocorrência não é marcada.", "y é diferente das outras."],
         "passos": ["Transposta: x = [1, 2], x_copia = [1, 2], y = [3, 1].",
                    "x_copia repete x.",
                    "Sai <code>[False, True, False]</code>."],
         "x": "Transpondo, cada coluna vira uma linha, e o <code>duplicated</code> acha as colunas idênticas."},
        {"k": "saida", "pergunta": "Pesos de um modelo com Lasso. Quais atributos ficam?",
         "codigo": c('''
            coef = {"idade": 0.8, "cep": 0.0, "renda": -1.2, "cor_tela": 0.0}
            print([k for k, v in coef.items() if v != 0])
         '''),
         "opcoes": ["['idade', 'renda']", "['cep', 'cor_tela']", "['renda']", "['idade', 'cep', 'renda', 'cor_tela']"],
         "correta": 0,
         "porques": ["", "Esses são os zerados.", "idade (0.8) também é diferente de zero.", "cep e cor_tela são zero."],
         "passos": ["Pesos diferentes de zero: idade (0.8) e renda (−1.2).",
                    "cep e cor_tela foram zerados.",
                    "Sai <code>['idade', 'renda']</code>."],
         "x": "Método embutido: o próprio treino (com L1) zera os pesos inúteis. O sinal negativo da renda não importa; o que importa é não ser zero."},
        {"k": "lacuna", "pergunta": "Complete para manter só as colunas com mais de um valor distinto.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 1, 1], "b": [1, 2, 3]})
            print(df.loc[:, df.____() > 1].columns.tolist())
         '''),
         "opcoes": ["nunique", "count", "sum", "min"], "correta": 0, "saida": "['b']",
         "porques": ["", "<code>count</code> conta valores não nulos: 3 nas duas.", "<code>sum</code> soma: 3 e 6.", "<code>min</code> é 1 nas duas."],
         "passos": ["Valores distintos: a = 1, b = 3.",
                    "Só b passa de 1.",
                    "Sai <code>['b']</code>."],
         "x": "<code>nunique</code> conta os valores distintos de cada coluna; a máscara mantém as que variam."},
        {"k": "lacuna", "pergunta": "Complete para achar os atributos muito correlacionados com x1, positiva ou negativamente.",
         "codigo": c('''
            corr = {"x2": 0.98, "x3": -0.97, "x4": 0.1}
            redundantes = [k for k, v in corr.items() if ____(v) > 0.95]
            print(redundantes)
         '''),
         "opcoes": ["abs", "float", "round", "int"], "correta": 0, "saida": "['x2', 'x3']",
         "porques": ["", "<code>float</code> mantém o sinal: −0.97 fica de fora.", "<code>round(-0.97)</code> = −1: fica de fora.", "<code>int</code> zera todos."],
         "passos": ["|0.98| = 0.98 e |−0.97| = 0.97: passam.",
                    "|0.1| não passa.",
                    "Sai <code>['x2', 'x3']</code>."],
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
         "passos": ["Na linha 4, b junta treino e teste: [5, 5, 9], que não é constante.",
                    "A decisão deve olhar só o treino: b = [5, 5].",
                    "Sai <code>['b']</code>."],
         "x": "Qualquer decisão tomada olhando o teste é vazamento, até a seleção de atributos. Selecione dentro do treino (ou de cada rodada da validação)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 2], "b": [7, 7]})
            df = df.drop("b")
            print(df.columns.tolist())
         '''),
         "linha": 3, "correcao": 'df = df.drop(columns="b")', "saida": "['a']",
         "passos": ["Na linha 3, sem <code>columns=</code>, o drop procura a linha \"b\": KeyError.",
                    "Para coluna: <code>drop(columns=\"b\")</code>.",
                    "Sai <code>['a']</code>."],
         "x": "Por padrão, <code>drop</code> remove linhas pelo índice, e não existe a linha \"b\": <code>KeyError</code>. Para colunas, use <code>columns=</code>."},
        {"k": "conceito", "pergunta": "Lasso, que zera pesos durante o treino, é um método de seleção:",
         "opcoes": ["Embutido: a seleção acontece dentro do treino", "De filtro: olha cada coluna sozinha antes do treino", "De empacotamento (wrapper), como o RFE", "Não é seleção"],
         "correta": 0,
         "porques": ["", "Filtro olha os dados antes do treino.", "RFE treina várias vezes; o Lasso treina uma.", "É seleção: zera atributos."],
         "passos": ["O Lasso zera pesos enquanto o modelo treina.",
                    "Seleção dentro do treino é o método embutido."],
         "x": "Filtros (correlação, variância) são rápidos e ignoram o modelo. RFE treina várias vezes, tirando o pior. Embutidos selecionam enquanto treinam."},
        {"k": "conceito", "pergunta": "Por que remover colunas redundantes, mesmo que o modelo aceite todas?",
         "opcoes": ["Modelo mais simples, treino mais rápido e importâncias mais fáceis de interpretar", "Porque colunas redundantes dão erro", "Para o dataset parecer menor", "Não há motivo"],
         "correta": 0,
         "porques": ["", "Colunas redundantes não dão erro.", "Não é questão de aparência.", "Há motivos: rapidez e interpretação."],
         "passos": ["Colunas redundantes não trazem informação nova.",
                    "Elas dividem a importância entre si e deixam o modelo mais lento."],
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
         "porques": ["", "pagou_multa é idêntica a y: correlação 1.0, e não 0.", "A correlação de y com ele mesmo é 1.0; e idade dá 0.91.", "pagou_multa é igual a y (1.0), e a idade não acompanha y perfeitamente."],
         "passos": ["y com y: 1.0. pagou_multa é a mesma lista que y: 1.0.",
                    "Idade: os dois mais velhos (41 e 52) são os que atrasaram: ≈ 0.91.",
                    "A multa com correlação 1 é a resposta disfarçada."],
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
         "porques": ["", "02/07 é depois do corte e fica fora.", "O máximo do treino é 15/06; julho fica fora.", "15/06 também é antes do corte."],
         "passos": ["Até 30/06: 01/05 e 15/06.",
                    "02/07 fica de fora.",
                    "Sai <code>2 2025-06-15</code>."],
         "x": "A divisão temporal garante que o treino só tenha o passado em relação ao corte. Nada de julho pode ensinar o modelo que vai prever julho."},
        {"k": "saida", "codigo": c('''
            treino = ["a", "b", "c", "d"]
            teste = ["e", "b"]
            print(len(set(treino) & set(teste)) / len(teste))
         '''),
         "opcoes": ["0.5", "0.0", "1.0", "0.25"],
         "correta": 0,
         "porques": ["", "b está nos dois lados.", "e só está no teste.", "Divide pelo tamanho do teste (2), e não do treino."],
         "passos": ["Em comum: só b.",
                    "1 / 2 itens do teste.",
                    "Sai <code>0.5</code>."],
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
         "porques": ["", "O paciente 3 tem um exame em cada lado.", "O paciente 1 está só no treino.", "1 e 2 estão só no treino."],
         "passos": ["Treino: linhas 0 a 3, pacientes 1, 1, 2 e 3.",
                    "Teste: linha 4, paciente 3.",
                    "Em comum: <code>{3}</code>."],
         "x": "O paciente 3 tem exames dos dois lados. O modelo aprende particularidades dele e a nota não vale para pacientes novos. Separe por paciente."},
        {"k": "lacuna", "pergunta": "Para prever o atraso, tire também a coluna que só existe depois dele.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": [30], "pagou_multa": [1], "atrasou": [1]})
            X = df.drop(columns=["atrasou", ____])
            print(X.columns.tolist())
         '''),
         "opcoes": ['"pagou_multa"', '"idade"', '"atrasou"', "[]"], "correta": 0, "saida": "['idade']",
         "porques": ["", "Tirar a idade deixa a multa, que é o vazamento.", "Repetir \"atrasou\" deixa a multa.", "Uma lista dentro da lista não é nome de coluna: TypeError."],
         "passos": ["\"atrasou\" é o alvo e sai.",
                    "\"pagou_multa\" só existe depois do atraso: também sai.",
                    "Sobra <code>['idade']</code>."],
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
         "porques": ["", "<code>&lt;=</code> pega o passado: maio.", "<code>&lt;</code> também pega maio.", "Nenhuma data é exatamente o corte."],
         "passos": ["O teste é o que vem depois do corte.",
                    "Só 02/07 é maior que 30/06.",
                    "Sai a data de julho."],
         "x": "Treino até o corte, teste depois dele. Assim a avaliação simula o uso real: prever o futuro com o passado."},
        {"k": "erro", "pergunta": "A média do pré-processamento deveria vir só do treino. Em qual linha está o erro?",
         "codigo": c('''
            dados = [1.0, 2.0, 3.0, 100.0]
            treino, teste = dados[:3], dados[3:]
            media = sum(dados) / len(dados)
            print(media)
         '''),
         "linha": 3, "correcao": "media = sum(treino) / len(treino)", "saida": "2.0",
         "passos": ["Na linha 3, a média usa os 4 valores: 106 / 4 = 26.5.",
                    "O 100 do teste entrou na conta.",
                    "Só o treino: 6 / 3 = <code>2.0</code>."],
         "x": "Calcular estatísticas com todos os dados leva informação do teste (o 100) para o treino. Ajuste sempre só no treino."},
        {"k": "erro", "pergunta": "A média móvel deveria usar só o passado (para prever o próximo valor). Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            media = s.rolling(3, center=True).mean()
            print(media.tolist())
         '''),
         "linha": 3, "correcao": "media = s.rolling(3).mean()", "saida": "[nan, nan, 20.0, 30.0]",
         "passos": ["Na linha 3, a janela centrada usa o anterior, o atual e o seguinte.",
                    "O valor seguinte é o futuro: vazamento.",
                    "Sem <code>center</code>: <code>[nan, nan, 20.0, 30.0]</code>."],
         "x": "Com <code>center=True</code>, a janela inclui o valor seguinte: vazamento do futuro. A janela padrão olha só para trás."},
        {"k": "conceito", "pergunta": "Seu primeiro modelo de cancelamento deu AUC de 0,99. Qual deve ser a primeira reação?",
         "opcoes": ["Desconfiar e procurar vazamento antes de comemorar", "Colocar em produção", "Publicar o resultado", "Treinar mais"],
         "correta": 0,
         "porques": ["", "Em produção, um vazamento faz o modelo falhar.", "Publicar sem conferir espalha um resultado errado.", "Treinar mais não resolve um vazamento."],
         "passos": ["Prever cancelamento quase sem erro é raro.",
                    "Um resultado assim costuma vir de uma coluna que já sabe a resposta."],
         "x": "Resultado bom demais costuma ser vazamento: uma coluna que conhece a resposta, duplicados entre treino e teste ou mistura temporal."},
        {"k": "conceito", "pergunta": "Qual é a melhor defesa contra vazamento no pré-processamento?",
         "opcoes": ["Colocar tudo num Pipeline ajustado só no treino de cada divisão", "Preprocessar o dataset inteiro antes de dividir", "Usar mais dados", "Usar um modelo mais simples"],
         "correta": 0,
         "porques": ["", "Pré-processar antes de dividir é justamente o vazamento.", "Mais dados não mudam onde o ajuste é feito.", "Um modelo simples também sofre o vazamento."],
         "passos": ["O vazamento vem de ajustar o pré-processamento com dados que não são de treino.",
                    "No pipeline, o ajuste acontece só no treino de cada divisão."],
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
         "porques": ["", "As colunas são y, ontem e anteontem, e não três dias seguidos.", "Sobram duas linhas completas (as de 9 e 11).", "As linhas com NaN são removidas; não viram 0."],
         "passos": ["lag1 = [NaN, 5, 7, 9]; lag2 = [NaN, NaN, 5, 7].",
                    "Só as linhas 2 e 3 não têm NaN.",
                    "Sai <code>[[9.0, 7.0, 5.0], [11.0, 9.0, 7.0]]</code>."],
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
         "porques": ["", "30 é a soma; a média divide por 3.", "O ingênuo erra: o valor muda de um dia para o outro.", "Esses são os valores, e não os erros."],
         "passos": ["Previsões: 100, 110, 105 contra reais 110, 105, 120.",
                    "Erros: 10, 5 e 15.",
                    "Média: 30 / 3 = 10.0."],
         "x": "Esse é o número a vencer. Um modelo com erro médio acima de 10 é pior que copiar o valor de ontem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            print(s.shift(1).rolling(2).mean().tolist())
         '''),
         "opcoes": ["[nan, nan, 15.0, 25.0]", "[nan, 15.0, 25.0, 35.0]", "[15.0, 25.0, 35.0, nan]", "[10.0, 15.0, 25.0, 35.0]"],
         "correta": 0,
         "porques": ["", "Sem o shift seria isso; o shift adia um dia.", "Isso usaria o futuro.", "Com janela 2, as duas primeiras posições ficam NaN."],
         "passos": ["shift(1): [NaN, 10, 20, 30].",
                    "Janela 2: NaN, NaN, (10 + 20) / 2, (20 + 30) / 2.",
                    "Sai <code>[nan, nan, 15.0, 25.0]</code>."],
         "x": "Primeiro o <code>shift(1)</code>, depois a janela: a média móvel de cada linha usa só os dias anteriores. Sem o shift, ela incluiria o próprio valor a prever."},
        {"k": "saida", "pergunta": "Validação que avança no tempo. O que aparece?",
         "codigo": c('''
            for fim_treino in [4, 6, 8]:
                print(list(range(fim_treino))[-1], list(range(fim_treino, fim_treino + 2)))
         '''),
         "opcoes": ["3 [4, 5]\n5 [6, 7]\n7 [8, 9]", "4 [4, 5]\n6 [6, 7]\n8 [8, 9]", "3 [0, 1]\n5 [2, 3]\n7 [4, 5]", "0 [4, 5]\n0 [6, 7]\n0 [8, 9]"],
         "correta": 0,
         "porques": ["", "<code>range(4)</code> termina em 3, e não 4.", "A validação vem logo depois do treino.", "<code>[-1]</code> pega o último, e não o primeiro."],
         "passos": ["fim 4: treino 0–3, validação [4, 5].",
                    "fim 6: treino 0–5, validação [6, 7].",
                    "fim 8: treino 0–7, validação [8, 9]."],
         "x": "Em cada rodada, o treino vai até um ponto e a validação é o trecho logo depois. É o <code>TimeSeriesSplit</code>."},
        {"k": "lacuna", "pergunta": "Complete para criar a defasagem de 7 dias (o valor da semana passada).",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(range(10))
            print(s.shift(____).iloc[9])
         '''),
         "opcoes": ["7", "-7", "1", "3"], "correta": 0, "saida": "2.0",
         "porques": ["", "<code>shift(-7)</code> traz o futuro: no dia 9 não há dia 16.", "Lag 1 traz ontem (8).", "Lag 3 traz o dia 6."],
         "passos": ["Lag 7 no dia 9 traz o dia 2.",
                    "O valor do dia 2 é 2.",
                    "Sai <code>2.0</code>."],
         "x": "No dia 9, o lag de 7 dias traz o valor do dia 2. Com dados diários, o lag 7 captura a sazonalidade semanal."},
        {"k": "lacuna", "pergunta": "Complete para tirar o dia do mês de cada data.",
         "codigo": c('''
            import pandas as pd
            datas = pd.date_range("2025-12-01", periods=3, freq="D")
            print(datas.____.tolist())
         '''),
         "opcoes": ["day", "month", "dayofweek", "year"], "correta": 0, "saida": "[1, 2, 3]",
         "porques": ["", "<code>month</code> dá 12 para as três.", "01/12/2025 é segunda: 0, 1 e 2 são os dias da semana.", "<code>year</code> dá 2025."],
         "passos": ["As datas são 01, 02 e 03/12/2025.",
                    "<code>day</code> é o dia do mês.",
                    "Sai <code>[1, 2, 3]</code>."],
         "x": "Atributos de calendário (dia, mês, dia da semana, feriado) ajudam a captar padrões que se repetem."},
        {"k": "erro", "pergunta": "A defasagem deveria trazer o valor de ontem. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 9])
            lag1 = s.shift(-1)
            print(lag1.tolist())
         '''),
         "linha": 3, "correcao": "lag1 = s.shift(1)", "saida": "[nan, 5.0, 7.0]",
         "passos": ["Na linha 3, <code>shift(-1)</code> traz o dia seguinte: [7, 9, NaN].",
                    "Ontem é <code>shift(1)</code>.",
                    "Sai <code>[nan, 5.0, 7.0]</code>."],
         "x": "<code>shift(-1)</code> traz o valor de amanhã: o modelo \"colaria\" a resposta. Em produção, amanhã ainda não existe."},
        {"k": "erro", "pergunta": "O teste deveria vir inteiro depois do treino. Em qual linha está o erro?",
         "codigo": c('''
            dias = list(range(10))
            treino, teste = dias[:8], dias[7:]
            print(max(treino) < min(teste))
         '''),
         "linha": 2, "correcao": "treino, teste = dias[:8], dias[8:]", "saida": "True",
         "passos": ["Na linha 2, o teste começa no 7, que também está no treino: 7 &lt; 7 é False.",
                    "O teste começa no 8.",
                    "7 &lt; 8: <code>True</code>."],
         "x": "O dia 7 está nos dois lados. Em séries, treino e teste se separam por um corte no tempo, sem sobreposição."},
        {"k": "conceito", "pergunta": "Seu modelo de vendas tem erro médio 12; prever \"igual a ontem\" tem erro 10. O que concluir?",
         "opcoes": ["O modelo ainda não vale a pena: perde para a regra mais simples", "O modelo é ótimo", "O baseline está errado", "Erros não se comparam"],
         "correta": 0,
         "porques": ["", "Perder para a regra mais simples não é ótimo.", "\"Igual a ontem\" é uma regra válida de comparação.", "Os dois erros estão na mesma unidade: dá para comparar."],
         "passos": ["O baseline erra 10; o modelo erra 12.",
                    "O modelo é pior que copiar ontem."],
         "x": "Sempre compare com baselines ingênuos (ontem, mesma semana do ano passado, média móvel). Muitas séries são difíceis de bater."},
        {"k": "conceito", "pergunta": "Como validar um modelo de previsão de demanda?",
         "opcoes": ["Avançando no tempo: treina até um ponto, valida no período seguinte e repete", "Com k-fold embaralhado", "Testando no próprio treino", "Com uma divisão aleatória 80/20"],
         "correta": 0,
         "porques": ["", "Embaralhar deixa o modelo ver o futuro.", "Testar no treino não mede nada.", "Uma divisão aleatória também mistura passado e futuro."],
         "passos": ["Em produção, o modelo prevê o futuro com o passado.",
                    "A validação repete isso: treino antes, validação depois."],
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
         "porques": ["", "Está invertido: o modelo usa a coluna 0.", "A coluna 1 é ignorada: bagunçá-la não muda nada.", "Bagunçar a coluna 0 muda as previsões."],
         "passos": ["Erro base: 0 (o modelo acerta tudo).",
                    "Coluna 0 invertida: previsões 8, 6, 4, 2 contra 2, 4, 6, 8. Erros 6 + 2 + 2 + 6 = 16.",
                    "Coluna 1 invertida: o modelo nem olha. Erro 0."],
         "x": "Bagunçar o atributo que o modelo usa estraga as previsões (o erro sobe 16); bagunçar o que ele ignora não muda nada. Funciona com qualquer modelo."},
        {"k": "saida", "codigo": c('''
            ganhos = {"renda": 30.0, "idade": 15.0, "cep": 5.0}
            total = sum(ganhos.values())
            print({k: v / total for k, v in ganhos.items()})
         '''),
         "opcoes": ["{'renda': 0.6, 'idade': 0.3, 'cep': 0.1}", "{'renda': 30.0, 'idade': 15.0, 'cep': 5.0}", "{'renda': 1.0, 'idade': 0.5, 'cep': 0.17}", "{'renda': 0.33, 'idade': 0.33, 'cep': 0.33}"],
         "correta": 0,
         "porques": ["", "Faltou dividir pelo total.", "Isso é dividir pelo máximo.", "Os ganhos são diferentes."],
         "passos": ["Total: 50.",
                    "30 / 50 = 0.6; 15 / 50 = 0.3; 5 / 50 = 0.1.",
                    "Somam 1."],
         "x": "A importância das árvores soma quanto cada atributo reduziu a impureza, normalizado para somar 1. Ela favorece atributos com muitos valores distintos, por isso a permutação é uma boa conferência."},
        {"k": "saida", "codigo": c('''
            imp = {"renda": 0.42, "idade": 0.31, "cep": 0.02, "dia": 0.25}
            print(sorted(imp, key=imp.get, reverse=True)[:2])
         '''),
         "opcoes": ["['renda', 'idade']", "['cep', 'dia']", "['renda', 'dia']", "['idade', 'renda']"],
         "correta": 0,
         "porques": ["", "Esses são os menos importantes.", "dia (0.25) é menor que idade (0.31).", "A ordem é decrescente: renda vem primeiro."],
         "passos": ["Do maior para o menor: renda, idade, dia, cep.",
                    "Os 2 primeiros.",
                    "Sai <code>['renda', 'idade']</code>."],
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
         "porques": ["", "Com colunas iguais, o lstsq divide o peso igualmente.", "A divisão é igual, e não toda na 2ª.", "2 + 2 daria o dobro de y."],
         "passos": ["y = 2x: qualquer w₁ + w₂ = 2 acerta.",
                    "O lstsq escolhe os menores pesos: igual entre as duas.",
                    "Sai <code>[1. 1.]</code>."],
         "x": "Colunas correlacionadas dividem o crédito: cada uma parece valer metade, embora a informação seja importante. Ao ler importâncias, olhe os grupos de atributos parecidos juntos."},
        {"k": "lacuna", "pergunta": "Complete para bagunçar a coluna (sem perder nenhum valor).",
         "codigo": c('''
            import random
            col = [1, 2, 3, 4, 5]
            random.Random(42).____(col)
            print(sorted(col) == [1, 2, 3, 4, 5], len(col))
         '''),
         "opcoes": ["shuffle", "sample", "randint", "seed"], "correta": 0, "saida": "True 5",
         "porques": ["", "<code>sample</code> precisa do tamanho k: TypeError.", "<code>randint</code> precisa de dois números: TypeError.", "<code>seed</code> não aceita lista: TypeError."],
         "passos": ["<code>shuffle</code> embaralha a lista no lugar.",
                    "Os valores continuam os mesmos.",
                    "Sai <code>True 5</code>."],
         "x": "Embaralhar mantém a distribuição da coluna e só quebra a ligação dela com o alvo. É isso que a permutação mede."},
        {"k": "lacuna", "pergunta": "Complete a importância: quanto o erro piorou ao bagunçar a coluna.",
         "codigo": c('''
            erro_base, erro_embaralhado = 3.0, 9.5
            importancia = erro_embaralhado ____ erro_base
            print(importancia)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "6.5",
         "porques": ["", "Somar dá 12.5.", "Multiplicar dá 28.5.", "Dividir dá a razão, e não a piora."],
         "passos": ["Piora = erro bagunçado − erro original.",
                    "9.5 − 3.0.",
                    "Sai <code>6.5</code>."],
         "x": "Importância por permutação = erro com a coluna bagunçada − erro original. Perto de zero: o modelo não depende dela."},
        {"k": "erro", "pergunta": "As importâncias deveriam somar 1. Em qual linha está o erro?",
         "codigo": c('''
            ganhos = {"a": 30.0, "b": 10.0}
            total = max(ganhos.values())
            print({k: v / total for k, v in ganhos.items()})
         '''),
         "linha": 2, "correcao": "total = sum(ganhos.values())", "saida": "{'a': 0.75, 'b': 0.25}",
         "passos": ["Na linha 2, divide pelo máximo (30): 1.0 e 0.33, que somam 1.33.",
                    "Normalizar é dividir pela soma: 40.",
                    "30 / 40 = 0.75 e 10 / 40 = 0.25."],
         "x": "Normalizar é dividir pela soma, para cada atributo virar uma fração do total."},
        {"k": "erro", "pergunta": "O programa deveria mostrar os 2 atributos mais importantes. Em qual linha está o erro?",
         "codigo": c('''
            imp = {"renda": 0.42, "cep": 0.02, "idade": 0.31}
            print(sorted(imp, key=imp.get)[:2])
         '''),
         "linha": 2, "correcao": "print(sorted(imp, key=imp.get, reverse=True)[:2])", "saida": "['renda', 'idade']",
         "passos": ["Na linha 2, a ordem é crescente: cep e idade primeiro.",
                    "Os mais importantes vêm com <code>reverse=True</code>.",
                    "Sai <code>['renda', 'idade']</code>."],
         "x": "Sem <code>reverse=True</code>, a lista começa pelos menos importantes."},
        {"k": "conceito", "pergunta": "\"Número de chamados ao suporte\" tem alta importância para prever cancelamento. Isso prova que os chamados causam o cancelamento?",
         "opcoes": ["Não: o modelo depende dele para prever, mas dependência não é causa", "Sim, sempre", "Sim, se a importância for maior que 0,5", "Só se for importância por permutação"],
         "correta": 0,
         "porques": ["", "Importância mede dependência do modelo, e não causa.", "Nenhum número de importância prova causa.", "Permutação também mede só dependência."],
         "passos": ["O modelo usa o atributo para prever.",
                    "Os dois podem vir de uma causa comum, como a insatisfação."],
         "x": "Talvez o cliente insatisfeito ligue mais e também cancele (uma causa comum). Para causa, é preciso experimento ou análise causal."},
        {"k": "conceito", "pergunta": "Por que medir a importância por permutação na validação, e não no treino?",
         "opcoes": ["No treino, o modelo pode ter decorado atributos inúteis; na validação aparece o que ajuda a generalizar", "Porque no treino não funciona", "Porque a validação é maior", "Não faz diferença"],
         "correta": 0,
         "porques": ["", "Funciona no treino, mas pode enganar.", "O tamanho não é o motivo.", "Faz diferença: o treino mostra o que foi decorado."],
         "passos": ["No treino, até atributos de ruído decorados parecem importantes.",
                    "Na validação, só conta o que ajuda em dados novos."],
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
         "porques": ["", "0.4 é só a soma das contribuições, sem a base.", "0.3 é só a base.", "0.5 deixou de fora os atrasos."],
         "passos": ["Contribuições: 0.25 − 0.05 + 0.20 = 0.40.",
                    "Base + contribuições: 0.30 + 0.40.",
                    "Sai <code>0.7</code>."],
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
         "porques": ["", "Isso é só o valor sozinho; falta a média com a outra ordem.", "a e b contribuem diferente.", "Está invertido: b contribui mais."],
         "passos": ["a: sozinho 10; depois de b, 40 − 20 = 20. Média 15.",
                    "b: sozinho 20; depois de a, 40 − 10 = 30. Média 25.",
                    "15 + 25 = 40, o total."],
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
         "porques": ["", "9 é o valor de x² em 3, e não a inclinação.", "3 é o x.", "1 seria uma reta y = x."],
         "passos": ["Valores: 8.41, 9 e 9.61.",
                    "A reta ajustada sobe 0.6 a cada 0.1.",
                    "Inclinação: <code>6.0</code>."],
         "x": "Longe, o modelo é uma curva; de perto, parece uma reta. A inclinação local (6) diz o efeito de mexer um pouco no atributo, ali."},
        {"k": "saida", "codigo": c('''
            contrib = {"renda": 0.25, "idade": -0.05, "atrasos": -0.30}
            print(max(contrib, key=lambda k: abs(contrib[k])))
         '''),
         "opcoes": ["atrasos", "renda", "idade", "-0.3"],
         "correta": 0,
         "porques": ["", "|−0.30| é maior que 0.25.", "|−0.05| é o menor.", "O max devolve a chave, e não o valor."],
         "passos": ["Tamanhos: renda 0.25, idade 0.05, atrasos 0.30.",
                    "O maior é atrasos.",
                    "Sai <code>atrasos</code>."],
         "x": "O atributo que mais pesou é o de maior contribuição em valor absoluto, mesmo que tenha empurrado a previsão para baixo."},
        {"k": "lacuna", "pergunta": "Complete: a previsão é a base somada às contribuições.",
         "codigo": c('''
            base, contrib = 100.0, [20.0, -5.0, 10.0]
            print(base ____ sum(contrib))
         '''),
         "opcoes": ["+", "-", "*", "/"], "correta": 0, "saida": "125.0",
         "porques": ["", "Subtrair dá 75.", "Multiplicar dá 2500.", "Dividir dá 4."],
         "passos": ["Soma das contribuições: 25.",
                    "Base + 25.",
                    "Sai <code>125.0</code>."],
         "x": "Aditividade: base + Σ contribuições. Por isso o gráfico \"waterfall\" do SHAP mostra degraus que levam da base até a previsão."},
        {"k": "lacuna", "pergunta": "Complete para achar o atributo de maior peso, para cima ou para baixo.",
         "codigo": c('''
            contrib = {"a": -0.4, "b": 0.1}
            print(max(contrib, key=lambda k: ____(contrib[k])))
         '''),
         "opcoes": ["abs", "float", "str", "len"], "correta": 0, "saida": "a",
         "porques": ["", "<code>float</code> mantém o sinal: 0.1 &gt; −0.4.", "<code>str</code> compara texto: \"0.1\" vem depois de \"-0.4\".", "<code>len</code> não funciona com número: TypeError."],
         "passos": ["|−0.4| = 0.4 e |0.1| = 0.1.",
                    "O maior é a.",
                    "Sai <code>a</code>."],
         "x": "Contribuição negativa grande também é importante: ela puxou a previsão para baixo com força."},
        {"k": "erro", "pergunta": "As contribuições SHAP deveriam reconstruir a previsão (0,7). Em qual linha está o erro?",
         "codigo": c('''
            base = 0.30
            contrib = [0.25, -0.05, 0.20]
            previsao = sum(contrib)
            print(round(previsao, 2))
         '''),
         "linha": 3, "correcao": "previsao = base + sum(contrib)", "saida": "0.7",
         "passos": ["Na linha 3, sem a base: 0.40.",
                    "A previsão é base + contribuições.",
                    "0.30 + 0.40 = <code>0.7</code>."],
         "x": "As contribuições explicam a diferença em relação à base, não o valor inteiro. Sem a base, o total não bate."},
        {"k": "erro", "pergunta": "O valor de Shapley é a média das contribuições nas duas ordens. Em qual linha está o erro?",
         "codigo": c('''
            ganhos = [10, 30]
            phi_a = sum(ganhos) / 1
            print(phi_a)
         '''),
         "linha": 2, "correcao": "phi_a = sum(ganhos) / len(ganhos)", "saida": "20.0",
         "passos": ["Na linha 2, dividir por 1 dá 40.0.",
                    "A média das 2 ordens divide por 2.",
                    "40 / 2 = <code>20.0</code>."],
         "x": "A média divide pelo número de ordens consideradas. Dividindo por 1, a contribuição é contada em dobro."},
        {"k": "conceito", "pergunta": "Para explicar a um cliente por que o crédito dele foi negado, qual explicação usar?",
         "opcoes": ["Local: o SHAP daquela previsão, mostrando o que pesou no caso dele", "Global: a importância média dos atributos", "Nenhuma: modelos não se explicam", "A acurácia do modelo"],
         "correta": 0,
         "porques": ["", "A importância média não fala do caso dele.", "Modelos podem ser explicados, caso a caso.", "A acurácia não explica uma decisão."],
         "passos": ["A pergunta é sobre um caso só.",
                    "O SHAP daquela previsão mostra o que pesou para ele."],
         "x": "Explicação global diz como o modelo funciona em geral; a local diz por que este caso deu este resultado."},
        {"k": "conceito", "pergunta": "O SHAP mostra que \"bairro\" empurrou a previsão de preço para cima. Isso quer dizer que mudar de bairro mudaria o resultado no mundo real?",
         "opcoes": ["Não necessariamente: o SHAP explica o modelo, não as causas", "Sim, sempre", "Só se o valor for positivo", "Só em modelos lineares"],
         "correta": 0,
         "porques": ["", "O SHAP descreve o modelo, e não o mundo.", "O sinal não muda isso.", "Mesmo num modelo linear, peso não é causa."],
         "passos": ["O SHAP mostra como o modelo usa o bairro.",
                    "O bairro pode estar no lugar de outras coisas, como o tamanho dos imóveis."],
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
         "porques": ["", "Os grupos são diferentes: A acerta 2 de 3, B só 1.", "Está invertido: A é o que acerta mais.", "A erra um caso, e B acerta um."],
         "passos": ["A: previsões 1, 1, 0 → 2 / 3 ≈ 0.67.",
                    "B: previsões 0, 0, 1 → 1 / 3 ≈ 0.33.",
                    "Cada grupo sai numa linha."],
         "x": "O modelo acha 2 de 3 casos do grupo A e só 1 de 3 do grupo B. Auditar métricas por grupo revela o que a média geral esconde."},
        {"k": "saida", "codigo": c('''
            aprovados = {"A": 60, "B": 30}
            total = {"A": 100, "B": 100}
            taxa = {g: aprovados[g] / total[g] for g in total}
            print(taxa, round(taxa["B"] / taxa["A"], 2))
         '''),
         "opcoes": ["{'A': 0.6, 'B': 0.3} 0.5", "{'A': 60, 'B': 30} 2.0", "{'A': 0.6, 'B': 0.3} 2.0", "{'A': 0.3, 'B': 0.6} 0.5"],
         "correta": 0,
         "porques": ["", "As taxas dividem pelo total (0.6 e 0.3); e a razão é B / A.", "A razão é B / A = 0.5, e não A / B.", "Está invertido: A é aprovado mais."],
         "passos": ["Taxas: 60 / 100 = 0.6 e 30 / 100 = 0.3.",
                    "Razão B / A: 0.3 / 0.6.",
                    "Sai <code>0.5</code>."],
         "x": "A razão entre as taxas de aprovação (0,5) mostra que o grupo B é aprovado com metade da frequência. Uma regra usada como alerta é a dos 80%."},
        {"k": "saida", "pergunta": "A coluna do grupo foi removida, mas a região do CEP continua. Qual é a correlação entre as duas?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cep_regiao": [1, 1, 2, 2], "grupo": [1, 1, 0, 0]})
            print(df["cep_regiao"].corr(df["grupo"]))
         '''),
         "opcoes": ["-1.0", "0.0", "1.0", "0.5"],
         "correta": 0,
         "porques": ["", "As duas colunas andam juntas, ao contrário.", "Quando o CEP sobe, o grupo desce: é negativa.", "É total: −1."],
         "passos": ["Região 1 sempre tem grupo 1; região 2, grupo 0.",
                    "Quando uma sobe, a outra desce de forma perfeita.",
                    "Sai <code>-1.0</code>."],
         "x": "Correlação total (em módulo): o CEP funciona como substituto (proxy) do grupo. Remover a coluna sensível não remove o viés."},
        {"k": "saida", "codigo": c('''
            acertos = {"A": (90, 100), "B": (5, 10)}
            total_ok = sum(a for a, n in acertos.values())
            total = sum(n for a, n in acertos.values())
            print(round(total_ok / total, 2), {g: a / n for g, (a, n) in acertos.items()})
         '''),
         "opcoes": ["0.86 {'A': 0.9, 'B': 0.5}", "0.7 {'A': 0.9, 'B': 0.5}", "0.86 {'A': 0.5, 'B': 0.9}", "0.95 {'A': 0.9, 'B': 0.5}"],
         "correta": 0,
         "porques": ["", "0.7 é a média das taxas; o geral é 95 / 110.", "Está invertido: A tem 0.9.", "0.95 divide por 100; são 110 casos."],
         "passos": ["Geral: 95 acertos / 110 = 0.86.",
                    "A: 90 / 100 = 0.9.",
                    "B: 5 / 10 = 0.5."],
         "x": "86% no geral parece bom, mas o grupo menor tem só 50%. Grupos pequenos somem na média."},
        {"k": "lacuna", "pergunta": "Complete para calcular a taxa de acerto de cada grupo.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"grupo": ["A", "A", "B", "B"], "acertou": [1, 1, 1, 0]})
            print(df.____("grupo")["acertou"].mean().to_dict())
         '''),
         "opcoes": ["groupby", "sort_values", "pivot", "melt"], "correta": 0, "saida": "{'A': 1.0, 'B': 0.5}",
         "porques": ["", "<code>sort_values</code> só ordena: a média sai um número, sem <code>to_dict</code>.", "<code>pivot</code> não aceita esse argumento assim: TypeError.", "<code>melt</code> mexe no formato: KeyError."],
         "passos": ["<code>groupby</code> separa por grupo.",
                    "A: média de [1, 1] = 1.0; B: [1, 0] = 0.5.",
                    "Sai <code>{'A': 1.0, 'B': 0.5}</code>."],
         "x": "Métrica por grupo é o primeiro passo de qualquer auditoria de viés."},
        {"k": "lacuna", "pergunta": "Complete a razão entre as taxas de seleção dos grupos.",
         "codigo": c('''
            taxa_a, taxa_b = 0.5, 0.4
            print(round(taxa_b ____ taxa_a, 2))
         '''),
         "opcoes": ["/", "-", "*", "+"], "correta": 0, "saida": "0.8",
         "porques": ["", "A diferença é −0.1, e não a razão.", "O produto não compara.", "A soma não compara."],
         "passos": ["Razão: 0.4 / 0.5.",
                    "Dá 0.8.",
                    "Sai <code>0.8</code>."],
         "x": "Razão de 0,8: o grupo B é selecionado 80% das vezes em comparação ao A. Abaixo disso, é sinal de alerta."},
        {"k": "erro", "pergunta": "O pior grupo deveria ser o de menor taxa de acerto. Em qual linha está o erro?",
         "codigo": c('''
            acertos = {"A": (80, 100), "B": (9, 10)}
            pior = min(acertos, key=lambda g: acertos[g][0])
            print(pior)
         '''),
         "linha": 2, "correcao": "pior = min(acertos, key=lambda g: acertos[g][0] / acertos[g][1])", "saida": "A",
         "passos": ["Na linha 2, compara acertos absolutos: B (9) &lt; A (80).",
                    "O certo é a taxa: A 0.8 e B 0.9.",
                    "O pior é <code>A</code>."],
         "x": "Comparar acertos absolutos favorece o grupo maior. Compare taxas (acertos / total)."},
        {"k": "erro", "pergunta": "O modelo não deve usar o atributo sensível nem os seus substitutos. Em qual linha está o erro?",
         "codigo": c('''
            colunas = ["renda", "cep", "genero"]
            sensiveis_e_proxies = ["genero", "cep"]
            usar = [c for c in colunas if c != "genero"]
            print(usar)
         '''),
         "linha": 3, "correcao": "usar = [c for c in colunas if c not in sensiveis_e_proxies]", "saida": "['renda']",
         "passos": ["Na linha 3, só o gênero sai: o CEP fica.",
                    "O CEP é proxy e também deve sair.",
                    "Sai <code>['renda']</code>."],
         "x": "Tirar só a coluna sensível deixa o proxy (o CEP) fazendo o mesmo papel. Mesmo assim, audite as métricas por grupo depois."},
        {"k": "conceito", "pergunta": "Um modelo de contratação aprendeu com as decisões passadas de recrutadores. Qual é o risco?",
         "opcoes": ["Repetir os preconceitos das decisões antigas, que viraram os \"rótulos certos\"", "Nenhum: dados históricos são neutros", "O modelo ficar lento", "Contratar gente demais"],
         "correta": 0,
         "porques": ["", "Dados históricos trazem as decisões, com os vieses delas.", "Velocidade não é o risco.", "O risco é quem é escolhido, e não quantos."],
         "passos": ["Os rótulos são o que os recrutadores decidiram.",
                    "O modelo aprende a repetir essas decisões, inclusive as injustas."],
         "x": "O modelo aprende o que os dados mostram, inclusive injustiças. Rótulos vindos de decisões humanas carregam os vieses dessas decisões."},
        {"k": "conceito", "pergunta": "Onde começa a ética num projeto de ML?",
         "opcoes": ["Na escolha do problema e dos dados, antes de qualquer modelo", "Só depois do deploy", "Na escolha do algoritmo", "Na escolha da linguagem de programação"],
         "correta": 0,
         "porques": ["", "Depois do deploy, o dano já pode ter acontecido.", "O algoritmo vem depois das decisões principais.", "A linguagem não muda o impacto."],
         "passos": ["Decidir o que automatizar e com quais dados vem antes do modelo.",
                    "É aí que se pergunta quem pode ser prejudicado."],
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
         "porques": ["", "32 é o produto escalar, sem dividir pelas normas.", "Os gostos são muito parecidos.", "Os vetores não têm exatamente a mesma direção."],
         "passos": ["a · b = 20 + 0 + 12 = 32.",
                    "|a| = √34 ≈ 5.83; |b| = √32 ≈ 5.66.",
                    "32 / 32.98 ≈ <code>0.97</code>."],
         "x": "Cosseno compara a direção dos vetores de gosto: 1 é gosto idêntico, 0 é nada em comum. É a mesma conta da busca semântica."},
        {"k": "saida", "codigo": c('''
            notas = {"ana": {"Matrix": 5, "Titanic": 1}, "bia": {"Matrix": 5, "Titanic": 2, "Duna": 5}}
            vistos = set(notas["ana"])
            print([f for f in notas["bia"] if f not in vistos and notas["bia"][f] >= 4])
         '''),
         "opcoes": ["['Duna']", "['Matrix', 'Duna']", "['Titanic']", "[]"],
         "correta": 0,
         "porques": ["", "Ana já viu Matrix.", "Ana já viu Titanic, e Bia deu 2.", "Duna passa no filtro."],
         "passos": ["Ana viu Matrix e Titanic.",
                    "Da Bia, sobra Duna, com nota 5.",
                    "Sai <code>['Duna']</code>."],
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
         "porques": ["", "6 seria somar tudo.", "4 é só a primeira parte.", "2.5 não é o produto escalar."],
         "passos": ["1 × 4 = 4.",
                    "0.5 × 2 = 1.",
                    "4 + 1 = <code>5.0</code>."],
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
         "porques": ["", "Para o novo, recomenda os populares, e não nada.", "Para Ana, tira Matrix.", "O novo recebe os 2 populares; Ana recebe Duna."],
         "passos": ["novo: sem notas, recebe os populares.",
                    "ana: dos populares, tira Matrix.",
                    "Sai <code>['Duna', 'Matrix'] ['Duna']</code>."],
         "x": "Início frio: sem histórico, não há com quem comparar o usuário novo. Itens populares (ou perguntar preferências) resolvem até ele ter dados."},
        {"k": "lacuna", "pergunta": "Complete para calcular o tamanho (norma) do vetor.",
         "codigo": c('''
            import numpy as np
            a = np.array([3.0, 4.0])
            print(np.linalg.____(a))
         '''),
         "opcoes": ["norm", "det", "inv", "eig"], "correta": 0, "saida": "5.0",
         "porques": ["", "<code>det</code> pede matriz quadrada: LinAlgError.", "<code>inv</code> pede matriz quadrada: LinAlgError.", "<code>eig</code> pede matriz quadrada: LinAlgError."],
         "passos": ["Norma: √(3² + 4²).",
                    "√25 = 5.",
                    "Sai <code>5.0</code>."],
         "x": "A norma entra no denominador do cosseno: dividir pelos tamanhos deixa só a comparação de direção."},
        {"k": "lacuna", "pergunta": "Complete o produto escalar entre usuário e filme.",
         "codigo": c('''
            import numpy as np
            u, f = np.array([2.0, 1.0]), np.array([1.0, 3.0])
            print(u ____ f)
         '''),
         "opcoes": ["@", "*", "+", "-"], "correta": 0, "saida": "5.0",
         "porques": ["", "<code>*</code> multiplica posição a posição e não soma.", "<code>+</code> soma os vetores.", "<code>-</code> subtrai os vetores."],
         "passos": ["2 × 1 = 2.",
                    "1 × 3 = 3.",
                    "2 + 3 = <code>5.0</code>."],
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
         "passos": ["Na linha 4, o produto escalar é 10 + 10 = 20.0.",
                    "O cosseno divide pelas normas: √2 × √200 = 20.",
                    "20 / 20 = <code>1.0</code>."],
         "x": "O produto escalar puro cresce com o tamanho dos vetores (quem dá muitas notas parece \"mais parecido\"). O cosseno normaliza e compara só a direção."},
        {"k": "erro", "pergunta": "A recomendação deveria trazer só filmes ainda não vistos. Em qual linha está o erro?",
         "codigo": c('''
            vistos = {"Matrix", "Duna"}
            candidatos = ["Matrix", "Her", "Duna", "Up"]
            print([f for f in candidatos if f in vistos])
         '''),
         "linha": 3, "correcao": "print([f for f in candidatos if f not in vistos])", "saida": "['Her', 'Up']",
         "passos": ["Na linha 3, <code>in</code> pega os já vistos.",
                    "Não vistos: <code>not in</code>.",
                    "Sai <code>['Her', 'Up']</code>."],
         "x": "Recomendar o que a pessoa já viu é o erro mais visível de um sistema de recomendação."},
        {"k": "conceito", "pergunta": "Um sistema recomenda filmes parecidos com os que você viu, pelo gênero e pelo elenco. É filtragem:",
         "opcoes": ["Baseada em conteúdo", "Colaborativa", "Aleatória", "Por popularidade"],
         "correta": 0,
         "porques": ["", "Colaborativa usa o comportamento de outras pessoas.", "Aleatória não usa nada.", "Popularidade não olha o seu histórico."],
         "passos": ["Gênero e elenco são características dos filmes.",
                    "Comparar filmes pelas características é filtragem por conteúdo."],
         "x": "Conteúdo compara itens pelas características. Colaborativa usa o comportamento de usuários parecidos, sem precisar saber o que é cada item."},
        {"k": "conceito", "pergunta": "Um usuário acabou de se cadastrar e não avaliou nada. O que recomendar?",
         "opcoes": ["Itens populares, ou perguntar as preferências dele (o problema do início frio)", "Nada até ele avaliar 100 itens", "Os itens menos vistos", "Itens aleatórios para sempre"],
         "correta": 0,
         "porques": ["", "Esperar 100 avaliações faz o usuário desistir.", "Itens pouco vistos são um palpite pior.", "Sempre aleatório não melhora com o tempo."],
         "passos": ["Sem histórico, não há com quem compará-lo.",
                    "Populares ou perguntar preferências resolvem até haver dados."],
         "x": "Sistemas reais misturam estratégias: popularidade e conteúdo no começo; colaborativa quando há histórico."},
    ],
}
