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
         "porques": ["", "O modelo não olha o X na previsão: devolve sempre a média aprendida, e não 4 e 5 vezes 10.", "O predict devolve um valor por linha de X novo (2 linhas), e não os y do treino.", "O fit roda antes e cria <code>self.valor</code>; o predict o encontra."],
         "passos": ["<code>fit</code> calcula a média dos y: (10 + 20 + 30) / 3 = 20.0 e devolve o próprio modelo.",
                    "<code>predict</code> recebe 2 linhas novas ([4] e [5]).",
                    "Para cada linha devolve o valor aprendido: <code>[20.0, 20.0]</code>."],
         "x": "<code>fit</code> aprende com os exemplos rotulados (aqui, só a média dos y); <code>predict</code> aplica o que aprendeu a dados novos. É o contrato de todo modelo do scikit-learn."},
        {"k": "saida", "codigo": c('''
            alvos = {"nota de 0 a 10": [7.5, 9.0, 3.2], "vai cancelar?": ["sim", "não", "não"]}
            for nome, y in alvos.items():
                tipo = "regressão" if all(isinstance(v, float) for v in y) else "classificação"
                print(nome, "->", tipo)
         '''),
         "opcoes": ["nota de 0 a 10 -> regressão\nvai cancelar? -> classificação", "nota de 0 a 10 -> classificação\nvai cancelar? -> regressão", "nota de 0 a 10 -> regressão\nvai cancelar? -> regressão", "nota de 0 a 10 -> classificação\nvai cancelar? -> classificação"],
         "correta": 0,
         "porques": ["", "Está invertido: a nota tem só floats e vira regressão; sim/não são textos.", "\"sim\" e \"não\" não são floats: o <code>all</code> dá False e vira classificação.", "7.5, 9.0 e 3.2 são todos float: o <code>all</code> dá True e vira regressão."],
         "passos": ["Nota: 7.5, 9.0 e 3.2 são todos float, então <code>all(...)</code> é True: regressão.",
                    "Cancelar: \"sim\" e \"não\" são textos, então <code>all(...)</code> é False: classificação.",
                    "Cada alvo sai numa linha com o seu tipo."],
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
         "porques": ["", "15 está a 3 do centro 12 e a 195 do 210: vai para o grupo 0, e não 1.", "Está invertido: o grupo 0 é o do centro 12 (o primeiro da lista).", "205 está a 5 do centro 210: vai para o grupo 1, e não 0."],
         "passos": ["Para cada gasto, compara a distância aos centros 12 (grupo 0) e 210 (grupo 1).",
                    "12, 15 e 14 estão perto de 12: grupo 0. 210, 190 e 205 estão perto de 210: grupo 1.",
                    "Na ordem da lista: <code>[0, 0, 1, 0, 1, 1]</code>."],
         "x": "Não supervisionado: ninguém disse quem é \"pequeno\" ou \"grande\". O algoritmo encontra a estrutura pela distância. É o passo central do K-Means."},
        {"k": "lacuna", "pergunta": "Complete o baseline de classificação: prever sempre a classe mais comum do treino.",
         "codigo": c('''
            from collections import Counter
            y_treino = ["não", "sim", "não", "não"]
            mais_comum = Counter(y_treino).____(1)[0][0]
            print(mais_comum)
         '''),
         "opcoes": ["most_common", "max", "count", "keys"], "correta": 0, "saida": "não",
         "porques": ["", "Counter não tem método <code>max</code>: AttributeError.", "Counter não tem método <code>count</code> (isso é de lista): AttributeError.", "<code>keys()</code> não recebe argumento: TypeError."],
         "passos": ["<code>Counter</code> conta: {\"não\": 3, \"sim\": 1}.",
                    "<code>most_common(1)</code> devolve a lista com o par mais frequente: <code>[(\"não\", 3)]</code>.",
                    "<code>[0][0]</code> pega o primeiro par e, dele, o rótulo: <code>não</code>."],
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
         "porques": ["", "Com <code>return None</code>, o <code>.predict</code> é chamado em None: AttributeError.", "Devolve a lista y, e lista não tem <code>predict</code>: AttributeError.", "Devolve o número 5.0, e float não tem <code>predict</code>: AttributeError."],
         "passos": ["<code>Media().fit(...)</code> devolve o que estiver no <code>return</code>.",
                    "O <code>.predict(...)</code> seguinte é chamado nesse retorno, então ele precisa ser o próprio modelo: <code>self</code>.",
                    "A média de 4 e 6 é 5.0, e a previsão para 1 linha sai <code>[5.0]</code>."],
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
         "passos": ["A linha 9 só cria o modelo, sem chamar <code>fit</code>.",
                    "O <code>predict</code> lê <code>self.valor</code>, que só o <code>fit</code> cria: AttributeError.",
                    "Com <code>Media().fit([[1], [2]], [10, 30])</code>, a média é 20.0 e sai <code>[20.0]</code>."],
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
         "passos": ["Com os argumentos trocados, o y passa a ser <code>[[1], [2]]</code>.",
                    "<code>sum</code> começa em 0 e tenta 0 + [1]: TypeError.",
                    "Na ordem certa, <code>fit(X, y)</code> com y = [10, 30] dá média 20.0: <code>[20.0]</code>."],
         "x": "A ordem é <code>fit(X, y)</code>: primeiro os atributos, depois o alvo. Trocados, a soma tenta somar listas com números: <code>TypeError</code>."},
        {"k": "conceito", "pergunta": "Prever em quantos dias um cliente vai voltar à loja é um problema de:",
         "opcoes": ["Regressão supervisionada", "Classificação supervisionada", "Agrupamento não supervisionado", "Não é problema de ML"],
         "correta": 0,
         "porques": ["", "Classificação prevê uma categoria; \"quantos dias\" é um número.", "Há histórico com a resposta (os dias que cada cliente levou): é supervisionado.", "É ML: há exemplos passados com a resposta para aprender."],
         "passos": ["O alvo é um número contínuo (dias): regressão.",
                    "Há exemplos antigos com a resposta conhecida: supervisionado."],
         "x": "O alvo é um número (dias) e há exemplos passados com a resposta: regressão supervisionada."},
        {"k": "conceito", "pergunta": "Você quer separar clientes em perfis, mas não tem nenhum rótulo de perfil. Que tipo de aprendizado usar?",
         "opcoes": ["Não supervisionado (clusterização)", "Regressão", "Classificação", "Nenhum: sem rótulo não há ML"],
         "correta": 0,
         "porques": ["", "Regressão precisa de um alvo numérico conhecido, e não há alvo nenhum.", "Classificação precisa de exemplos já rotulados com o perfil.", "Sem rótulo ainda há ML: os algoritmos não supervisionados acham grupos sozinhos."],
         "passos": ["Sem rótulo, não há resposta para ensinar.",
                    "O que dá para fazer é juntar clientes parecidos: clusterização, não supervisionada."],
         "x": "Sem rótulos, o algoritmo procura grupos parecidos sozinho. Depois, você olha os grupos e dá nome a eles."},
        {"k": "conceito", "pergunta": "Detectar se um e-mail é spam, com milhares de e-mails já marcados, é:",
         "opcoes": ["Classificação supervisionada", "Regressão supervisionada", "Clusterização", "Redução de dimensionalidade"],
         "correta": 0,
         "porques": ["", "O alvo é spam ou não spam, uma categoria, e não um número.", "Clusterização é para dados sem rótulo, e aqui os e-mails já estão marcados.", "Redução de dimensionalidade comprime atributos; não prevê um rótulo."],
         "passos": ["Os e-mails já têm a resposta (spam / não spam): supervisionado.",
                    "O alvo é uma categoria: classificação."],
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
         "porques": ["", "A validação existe: 25% dos 800 restantes = 200, e o teste tem 200, e não 0.", "A validação é 25% de 800 (200), e não 10% de 1000.", "O teste é 20% de 1000 = 200, e a validação 25% de 800 = 200."],
         "passos": ["Teste: <code>int(1000 * 0.2)</code> = 200.",
                    "Validação: <code>int(800 * 0.25)</code> = 200.",
                    "Treino: 1000 − 200 − 200 = 600. Sai <code>600 200 200</code>."],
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
         "porques": ["", "Os dois pedaços são <code>[:8]</code> e <code>[8:]</code>: não se cruzam, e a interseção é vazia.", "O embaralhar não muda o tamanho: são 10 itens, 8 no treino.", "<code>dados[8:]</code> pega só os 2 últimos."],
         "passos": ["O shuffle muda a ordem, mas a lista continua com 10 números.",
                    "<code>[:8]</code> e <code>[8:]</code> dividem sem repetir: 8 e 2.",
                    "A interseção <code>&amp;</code> fica vazia: <code>8 2 set()</code>."],
         "x": "Embaralhar e cortar: nenhum exemplo aparece dos dois lados. A semente fixa garante a mesma divisão sempre."},
        {"k": "saida", "pergunta": "10% dos exemplos são \"sim\", todos no começo da lista. O que acontece ao cortar sem embaralhar?",
         "codigo": c('''
            y = ["sim"] * 10 + ["não"] * 90
            treino = y[:80]
            print(treino.count("sim"), y[80:].count("sim"))
         '''),
         "opcoes": ["10 0", "8 2", "5 5", "0 10"],
         "correta": 0,
         "porques": ["", "Seria 8 e 2 se os \"sim\" estivessem espalhados; aqui estão todos no começo.", "Os 10 \"sim\" estão nas posições 0 a 9, todos antes do corte.", "Está invertido: os \"sim\" estão no começo, que é o treino."],
         "passos": ["Os \"sim\" ocupam as posições 0 a 9.",
                    "<code>y[:80]</code> pega as posições 0 a 79: os 10 \"sim\" ficam no treino.",
                    "<code>y[80:]</code> só tem \"não\": sai <code>10 0</code>."],
         "x": "O teste ficou sem nenhum \"sim\": não dá para medir o que importa. Embaralhe e estratifique (<code>stratify=y</code>) para manter a proporção nos dois lados."},
        {"k": "saida", "codigo": c('''
            treino_clientes = {"ana", "bia", "caio"}
            teste_clientes = {"caio", "duda"}
            print(treino_clientes & teste_clientes)
         '''),
         "opcoes": ["{'caio'}", "set()", "{'ana', 'bia', 'caio', 'duda'}", "{'duda'}"],
         "correta": 0,
         "porques": ["", "caio está nos dois conjuntos, então a interseção não é vazia.", "Isso é a união (<code>|</code>); <code>&amp;</code> é a interseção.", "duda está só no teste; a interseção pega só quem está nos dois."],
         "passos": ["<code>&amp;</code> entre conjuntos é a interseção: quem está nos dois.",
                    "Só caio aparece no treino e no teste.",
                    "Sai <code>{'caio'}</code>."],
         "x": "Com várias linhas por cliente, separar linha a linha deixa o mesmo cliente nos dois lados: o modelo \"reconhece\" a pessoa e a nota infla. Separe por cliente (divisão agrupada)."},
        {"k": "lacuna", "pergunta": "Complete para o teste ficar com o que sobrou depois do corte.",
         "codigo": c('''
            dados = list(range(100))
            corte = int(len(dados) * 0.8)
            treino, teste = dados[:corte], dados[____]
            print(len(treino), len(teste))
         '''),
         "opcoes": ["corte:", ":corte", "corte", "-corte:"], "correta": 0, "saida": "80 20",
         "porques": ["", "<code>[:corte]</code> repete o treino: 80 e 80.", "<code>dados[80]</code> é um número só, e <code>len</code> de número dá TypeError.", "<code>[-80:]</code> pega os 80 últimos e repete boa parte do treino."],
         "passos": ["<code>corte</code> = int(100 × 0.8) = 80.",
                    "O treino é <code>[:80]</code>, posições 0 a 79.",
                    "O teste é o resto, <code>[80:]</code>: 20 itens. Sai <code>80 20</code>."],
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
         "porques": ["", "Com 20 \"não\", o teste fica com 22 e 2 / 22 ≈ 9%.", "Com 2 \"não\", o teste fica 2 a 2: 50% de \"sim\".", "Com 10 \"não\", o teste tem 12 e 2 / 12 ≈ 17%."],
         "passos": ["O teste já tem 2 \"sim\"; para eles serem 10%, o total precisa ser 20.",
                    "Faltam 20 − 2 = 18 \"não\".",
                    "Sai <code>20 0.1</code>."],
         "x": "Estratificar é sortear dentro de cada classe na mesma proporção: 2 \"sim\" e 18 \"não\" mantêm os 10%. É o que <code>train_test_split(..., stratify=y)</code> faz."},
        {"k": "erro", "pergunta": "Treino e teste não podem ter exemplos em comum. Em qual linha está o erro?",
         "codigo": c('''
            dados = list(range(10))
            treino = dados[:8]
            teste = dados[7:]
            print(len(set(treino) & set(teste)))
         '''),
         "linha": 3, "correcao": "teste = dados[8:]", "saida": "0",
         "passos": ["O treino é <code>[:8]</code>, de 0 a 7.",
                    "<code>[7:]</code> começa no 7, que já está no treino: 1 em comum.",
                    "Com <code>[8:]</code>, o teste começa onde o treino para, e sai <code>0</code>."],
         "x": "Com <code>[7:]</code>, o exemplo 7 está nos dois lados. Qualquer sobreposição faz o teste deixar de ser uma prova honesta."},
        {"k": "erro", "pergunta": "Numa série temporal, o teste precisa vir depois de todo o treino. Em qual linha está o erro?",
         "codigo": c('''
            dias = list(range(1, 31))
            treino = dias[:24]
            teste = dias[20:]
            print(min(teste) > max(treino))
         '''),
         "linha": 3, "correcao": "teste = dias[24:]", "saida": "True",
         "passos": ["O treino vai do dia 1 ao 24.",
                    "<code>dias[20:]</code> começa no dia 21, antes do fim do treino: False.",
                    "Com <code>dias[24:]</code>, o teste começa no dia 25 e sai <code>True</code>."],
         "x": "No tempo, o teste é o futuro: começa depois do último dia de treino. Misturar dias deixa o modelo \"ver\" o período que deveria prever."},
        {"k": "conceito", "pergunta": "Você treinou 30 modelos e escolheu o melhor olhando a nota no conjunto de teste. Qual é o problema?",
         "opcoes": ["O teste virou parte da escolha, e a nota fica otimista. Escolha pela validação e use o teste uma vez, no fim", "Nenhum: é para isso que o teste serve", "30 modelos é pouco", "O teste deveria ser maior que o treino"],
         "correta": 0,
         "porques": ["", "O teste serve para avaliar uma vez, no fim; escolher por ele o torna parte do treino.", "O problema não é a quantidade de modelos, e sim onde a escolha foi feita.", "O tamanho do teste não resolve: ele continua sendo usado para escolher."],
         "passos": ["Escolher o melhor de 30 pelo teste favorece o que acertou o teste por sorte.",
                    "A nota do escolhido sai otimista e não vale mais para dados novos.",
                    "A escolha é na validação; o teste fica guardado para uma única avaliação final."],
         "x": "Cada decisão tomada olhando o teste vaza um pouco dele para o modelo. Treino ensina, validação escolhe, teste avalia uma única vez."},
        {"k": "conceito", "pergunta": "O dataset tem várias consultas de cada paciente. Como separar treino e teste?",
         "opcoes": ["Por paciente: todas as consultas de uma pessoa ficam do mesmo lado (divisão agrupada)", "Linha a linha, aleatoriamente", "Pelas primeiras e últimas linhas do arquivo", "Pela idade dos pacientes"],
         "correta": 0,
         "porques": ["", "Linha a linha, a mesma pessoa cai nos dois lados e o modelo a reconhece.", "Cortar o arquivo não garante nada: o paciente pode estar no começo e no fim.", "Separar por idade muda a distribuição e ainda pode partir o mesmo paciente."],
         "passos": ["Consultas da mesma pessoa se parecem muito.",
                    "Se ela está no treino e no teste, a nota mede reconhecimento, e não previsão para pacientes novos.",
                    "Por isso, todas as consultas de um paciente ficam do mesmo lado."],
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
         "porques": ["", "0.40 no treino passa de 0.3: o primeiro é underfitting, e não overfitting.", "(0.02, 0.30): diferença de 0.28 é overfitting; (0.10, 0.12) é ok.", "0.40 no treino já é underfitting pela primeira regra."],
         "passos": ["(0.40, 0.42): treino acima de 0.3, underfitting.",
                    "(0.02, 0.30): treino bom, mas a validação é 0.28 pior: overfitting.",
                    "(0.10, 0.12): diferença de 0.02, ok."],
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
         "porques": ["", "Com 4 coeficientes para 4 pontos, a curva passa exatamente por todos.", "Não sobra erro: um grau 3 tem liberdade para acertar os 4 pontos.", "6.8 é um dos y, e não um erro."],
         "passos": ["Grau 3 tem 4 coeficientes, e há 4 pontos.",
                    "Existe uma curva de grau 3 que passa por todos eles, e o polyfit a encontra.",
                    "O erro em cada ponto é 0 (arredondado a 6 casas): <code>0.0</code>."],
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
         "porques": ["", "No teste, d e e não estão na tabela: o modelo chuta 0 e erra os dois.", "Seria isso com erro no treino; mas o modelo decorou o treino todo.", "Está invertido: acerta tudo no treino e nada no teste."],
         "passos": ["No treino, cada x está na tabela e o modelo devolve o próprio y: 3 de 3, 1.0.",
                    "No teste, d e e não estão na tabela: devolve 0, mas a resposta é 1. 0 de 2.",
                    "Sai <code>1.0 0.0</code>."],
         "x": "O caso extremo de overfitting: perfeito no que viu, inútil no resto. Por isso a nota que importa é a da validação."},
        {"k": "saida", "pergunta": "Perda na validação a cada época. Em qual época o modelo esteve melhor?",
         "codigo": c('''
            valid = [0.9, 0.7, 0.6, 0.62, 0.7, 0.8]
            melhor = valid.index(min(valid))
            print(melhor + 1)
         '''),
         "opcoes": ["3", "6", "1", "4"],
         "correta": 0,
         "porques": ["", "A época 6 tem a maior perda (0.8), e não a menor.", "A época 1 é a pior do começo (0.9).", "Na época 4 a perda já voltou a subir (0.62)."],
         "passos": ["O menor valor da lista é 0.6.",
                    "Ele está na posição 2 (contando do 0).",
                    "+1 vira número de época: <code>3</code>."],
         "x": "Depois da 3ª época, a validação piora: o modelo começou a decorar. O early stopping para ali e guarda essa versão."},
        {"k": "lacuna", "pergunta": "Complete para escolher a profundidade da árvore com o menor erro na validação.",
         "codigo": c('''
            erros_valid = {1: 0.35, 3: 0.21, 10: 0.28, 30: 0.40}
            melhor = ____(erros_valid, key=erros_valid.get)
            print(melhor)
         '''),
         "opcoes": ["min", "max", "sorted", "len"], "correta": 0, "saida": "3",
         "porques": ["", "<code>max</code> pega o maior erro: profundidade 30.", "<code>sorted</code> devolve todas as chaves ordenadas, e não uma só.", "<code>len</code> não aceita <code>key</code>: TypeError."],
         "passos": ["Percorrer um dicionário dá as chaves: 1, 3, 10 e 30.",
                    "<code>key=erros_valid.get</code> compara pelos erros de cada chave.",
                    "O menor erro é 0.21, da profundidade <code>3</code>."],
         "x": "Profundidade 1 é simples demais (underfitting); 30 decora (overfitting). O ponto bom fica no meio, e quem mostra isso é a validação."},
        {"k": "lacuna", "pergunta": "Complete o cálculo da distância entre treino e validação (o \"gap\").",
         "codigo": c('''
            treino, valid = 0.99, 0.71
            gap = treino ____ valid
            print(round(gap, 2))
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "0.28",
         "porques": ["", "Somar dá 1.7, que não mede diferença.", "Multiplicar dá 0.70, que não mede diferença.", "Dividir dá uma razão (1.39), e não a distância."],
         "passos": ["A distância é a diferença: 0.99 − 0.71.",
                    "Dá 0.28, e <code>round</code> mostra 2 casas.",
                    "Sai <code>0.28</code>."],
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
         "passos": ["Com (0.02, 0.30), a linha 4 faz 0.02 − 0.30 = −0.28.",
                    "−0.28 não passa de 0.1, e a função cai no \"ok\".",
                    "Invertendo para <code>erro_valid - erro_treino</code>, dá 0.28 e sai <code>overfitting</code>."],
         "x": "Overfitting é a validação muito pior que o treino: <code>erro_valid − erro_treino</code> grande. Com a conta invertida, dá negativo e o problema passa despercebido."},
        {"k": "erro", "codigo": c('''
            valid = [0.9, 0.7, 0.6, 0.62, 0.7]
            melhor = valid.index(max(valid))
            print("melhor época:", melhor + 1)
         '''),
         "linha": 2, "correcao": "melhor = valid.index(min(valid))", "saida": "melhor época: 3",
         "passos": ["<code>max</code> acha 0.9, a maior perda, na época 1.",
                    "Perda é erro: o melhor é o menor valor.",
                    "Com <code>min</code>, acha 0.6, na posição 2: <code>melhor época: 3</code>."],
         "x": "Perda é erro: quanto menor, melhor. Com <code>max</code>, o código escolhe a pior época."},
        {"k": "conceito", "pergunta": "Erro de 1% no treino e de 25% na validação. Qual ação ajuda?",
         "opcoes": ["Mais dados, regularização ou um modelo mais simples", "Um modelo ainda maior", "Treinar por mais épocas", "Avaliar no treino em vez da validação"],
         "correta": 0,
         "porques": ["", "Um modelo maior decora ainda mais e aumenta a distância.", "Mais épocas também levam a decorar mais.", "A nota do treino esconde o problema: ela já é ótima."],
         "passos": ["Treino ótimo e validação ruim: o modelo decorou (overfitting).",
                    "O remédio é limitar a liberdade ou dar mais exemplos: mais dados, regularização ou um modelo mais simples."],
         "x": "É overfitting: o modelo tem liberdade demais para o tanto de dados. Mais dados, regularização, early stopping ou menos complexidade reduzem a variância."},
        {"k": "conceito", "pergunta": "Erro alto no treino e na validação, e parecidos. O que tentar?",
         "opcoes": ["Um modelo mais complexo ou atributos melhores (é underfitting)", "Mais regularização", "Menos dados", "Parar o treino mais cedo"],
         "correta": 0,
         "porques": ["", "Regularizar limita o modelo, e ele já é limitado demais.", "Menos dados não ajudam um modelo que nem aprende o que tem.", "Parar mais cedo deixa o modelo aprender ainda menos."],
         "passos": ["Ir mal até no treino mostra que o modelo não consegue aprender o padrão: underfitting.",
                    "A solução é dar mais capacidade (modelo mais complexo) ou informação (atributos melhores)."],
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
         "porques": ["", "[2, 3] é a rodada f = 1.", "[6, 7] é a rodada f = 3.", "Cada parte tem 10 // 5 = 2 índices, e não 1."],
         "passos": ["Cada parte tem 10 // 5 = 2 exemplos.",
                    "Na rodada f = 2: <code>range(4, 6)</code>.",
                    "Sai <code>[4, 5]</code>."],
         "x": "No k-fold, os dados viram k partes; em cada rodada, uma parte valida e as outras treinam."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([0.80, 0.84, 0.82, 0.78, 0.86])
            print(round(notas.mean(), 3), round(notas.std(), 3))
         '''),
         "opcoes": ["0.82 0.028", "0.86 0.0", "0.82 0.08", "4.1 0.028"],
         "correta": 0,
         "porques": ["", "0.86 é a maior nota, e não a média; as notas variam, então o desvio não é 0.", "O desvio é 0.028: a maior distância da média é só 0.04.", "4.1 é a soma; <code>mean</code> divide por 5."],
         "passos": ["Média: 4.10 / 5 = 0.82.",
                    "Distâncias à média: −0.02, 0.02, 0, −0.04 e 0.04. Quadrados somam 0.004; / 5 = 0.0008.",
                    "Raiz de 0.0008 ≈ 0.028. Sai <code>0.82 0.028</code>."],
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
         "porques": ["", "Cada exemplo valida numa rodada só, e não nas 3.", "As 3 rodadas cobrem 0–2, 3–5 e 6–8: todos validam uma vez.", "O laço soma 1 em cada posição validada, e todas são validadas."],
         "passos": ["Rodada 0: valida 0, 1 e 2. Rodada 1: 3, 4 e 5. Rodada 2: 6, 7 e 8.",
                    "Cada posição recebe +1 uma única vez.",
                    "Sai uma lista de nove 1."],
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
         "porques": ["", "Está invertido: a média com o 10 junto é a maior.", "Sem o 10, a média de 1, 2 e 3 é 2.0.", "Com o 10 junto, a média sobe para 16 / 4 = 4.0."],
         "passos": ["Com a validação junto: (1 + 2 + 3 + 10) / 4 = 4.0.",
                    "Só com o treino: (1 + 2 + 3) / 3 = 2.0.",
                    "Sai <code>4.0 2.0</code>."],
         "x": "Calcular o pré-processamento com a validação junto vaza informação dela para o treino. Dentro de um pipeline, o escalonador aprende só com a parte de treino de cada rodada."},
        {"k": "lacuna", "pergunta": "Complete para mostrar o resultado no formato média ± desvio.",
         "codigo": c('''
            import numpy as np
            notas = np.array([0.80, 0.84, 0.82, 0.78, 0.86])
            print(f"{notas.mean():.2f} ± {notas.____():.2f}")
         '''),
         "opcoes": ["std", "mean", "max", "min"], "correta": 0, "saida": "0.82 ± 0.03",
         "porques": ["", "Repete a média: <code>0.82 ± 0.82</code> não mostra a variação.", "<code>max</code> é a melhor nota, e não o desvio.", "<code>min</code> é a pior nota, e não o desvio."],
         "passos": ["A média já está antes do ±: 0.82.",
                    "Depois do ± vem o desvio padrão: <code>std</code>, ≈ 0.028.",
                    "Com 2 casas: <code>0.82 ± 0.03</code>."],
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
         "porques": ["", "<code>in</code> pega só os da validação: treino com 2.", "Um número nunca é igual a uma lista: treino vazio.", "<code>is</code> compara identidade com a lista: sempre False, treino vazio."],
         "passos": ["Na rodada f = 1, a validação é <code>dados[2:4]</code> = [2, 3].",
                    "O treino fica com quem não está na validação: <code>not in</code>.",
                    "São 8 números: <code>[2, 3] 8</code>."],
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
         "passos": ["<code>dados[:]</code> é uma cópia da lista inteira: 10 exemplos, incluindo a validação.",
                    "O treino precisa excluir os 2 da validação da rodada.",
                    "Com <code>[d for d in dados if d not in valid]</code>, sai <code>8 8 8 8 8</code>."],
         "x": "O treino incluía a própria validação: o modelo seria avaliado em exemplos que já viu, e a nota sairia inflada."},
        {"k": "erro", "pergunta": "O resultado da validação cruzada deveria ser a média das notas. Em qual linha está o erro?",
         "codigo": c('''
            notas = [0.80, 0.84, 0.82, 0.78, 0.86]
            resultado = max(notas)
            print(f"Validação cruzada: {resultado:.2f}")
         '''),
         "linha": 2, "correcao": "resultado = sum(notas) / len(notas)", "saida": "Validação cruzada: 0.82",
         "passos": ["<code>max</code> devolve a melhor rodada: 0.86.",
                    "O resultado da validação cruzada é a média de todas.",
                    "Com <code>sum(notas) / len(notas)</code> = 4.10 / 5, sai <code>0.82</code>."],
         "x": "Reportar a melhor rodada é escolher a sorte. O resultado honesto é a média (com o desvio ao lado)."},
        {"k": "conceito", "pergunta": "Qual variante da validação cruzada usar em cada caso?",
         "opcoes": ["Estratificada para classes desbalanceadas, agrupada para várias linhas por entidade e temporal para séries", "Sempre a mesma k-fold aleatória", "Temporal para tudo", "Estratificada só para regressão"],
         "correta": 0,
         "porques": ["", "Uma k-fold aleatória mistura classes, pessoas e tempo do jeito errado em vários casos.", "A temporal só faz sentido quando há ordem no tempo.", "Estratificar é por classe, para classificação desbalanceada."],
         "passos": ["Classes raras: estratificar mantém a proporção em cada parte.",
                    "Várias linhas da mesma entidade: agrupar mantém a entidade de um lado só.",
                    "Série temporal: a validação vem sempre depois do treino."],
         "x": "No scikit-learn: <code>StratifiedKFold</code>, <code>GroupKFold</code> e <code>TimeSeriesSplit</code>. A variante certa evita notas otimistas."},
        {"k": "conceito", "pergunta": "Por que reportar a média e o desvio padrão das k notas, e não uma nota só?",
         "opcoes": ["A média estima o desempenho e o desvio mostra o quanto ele varia com os dados; uma nota só pode ser sorte", "Porque o scikit-learn exige", "Para o número ficar maior", "Não faz diferença"],
         "correta": 0,
         "porques": ["", "O scikit-learn não exige; é uma questão de medir direito.", "O desvio não aumenta nada; ele mostra a incerteza.", "Faz diferença: dois modelos com a mesma média podem variar muito diferente."],
         "passos": ["Cada rodada usa dados diferentes, e a nota muda com eles.",
                    "A média dá o desempenho típico e o desvio, o tamanho da variação."],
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
         "porques": ["", "28/11/2025 é sexta (4), e não sábado; só o dia 29 é fim de semana.", "<code>dayofweek</code> dá o dia da semana (0 a 6), e não o dia do mês.", "Está invertido: sexta (4) não é fim de semana e sábado (5) é."],
         "passos": ["28/11/2025 é sexta: 4. 29/11 é sábado: 5 (segunda = 0).",
                    "Fim de semana é <code>&gt;= 5</code>: False para 4 e True para 5.",
                    "Sai <code>[4, 5] [False, True]</code>."],
         "x": "Uma data vira vários atributos: dia da semana (segunda = 0), fim de semana, mês, feriado… O modelo não entende \"2025-11-29\", mas entende \"é sábado\"."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"gasto": [300, 50], "visitas": [10, 5]})
            df["gasto_por_visita"] = df["gasto"] / df["visitas"]
            print(df["gasto_por_visita"].tolist())
         '''),
         "opcoes": ["[30.0, 10.0]", "[3000, 250]", "[310, 55]", "[0.03, 0.1]"],
         "correta": 0,
         "porques": ["", "Isso é multiplicar; a coluna divide.", "Isso é somar gasto e visitas.", "Está invertido: seria visitas / gasto."],
         "passos": ["Linha 1: 300 / 10 = 30.0.",
                    "Linha 2: 50 / 5 = 10.0.",
                    "A divisão dá float: <code>[30.0, 10.0]</code>."],
         "x": "Razões entre colunas capturam relações que o modelo teria dificuldade de achar sozinho: gasto por visita diz mais que gasto e visitas separados."},
        {"k": "saida", "codigo": c('''
            from datetime import date
            ultima_compra = {"ana": date(2025, 11, 1), "bia": date(2025, 9, 15)}
            hoje = date(2025, 11, 28)
            print({k: (hoje - v).days for k, v in ultima_compra.items()})
         '''),
         "opcoes": ["{'ana': 27, 'bia': 74}", "{'ana': 1, 'bia': 15}", "{'ana': 27, 'bia': 73}", "{'ana': -27, 'bia': -74}"],
         "correta": 0,
         "porques": ["", "Esses são os dias do mês das datas, e não a distância até hoje.", "Setembro tem 30 dias: de 15/09 a 28/11 são 74, e não 73.", "A conta é hoje − data, e hoje é depois: dá positivo."],
         "passos": ["ana: de 01/11 a 28/11 são 27 dias.",
                    "bia: 15 dias até o fim de setembro, mais 31 de outubro e 28 de novembro = 74.",
                    "Sai <code>{'ana': 27, 'bia': 74}</code>."],
         "x": "\"Dias desde a última compra\" (recência) é um dos atributos mais fortes para prever cancelamento e recompra."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            compras = pd.DataFrame({"cliente": ["a", "a", "b"], "valor": [10, 30, 5]})
            agg = compras.groupby("cliente")["valor"].agg(["count", "mean"])
            print(agg.loc["a"].tolist())
         '''),
         "opcoes": ["[2.0, 20.0]", "[40, 20]", "[2, 40]", "[1.0, 10.0]"],
         "correta": 0,
         "porques": ["", "40 é a soma; o primeiro valor é a contagem (2).", "O segundo valor é a média (20), e não a soma (40).", "Esse seria o cliente b (1 compra, de 5) com outro valor; o a tem 2 compras."],
         "passos": ["O cliente a tem 2 compras: 10 e 30.",
                    "count = 2 e mean = 20.",
                    "A linha mistura inteiro e média, e o pandas a mostra em float: <code>[2.0, 20.0]</code>."],
         "x": "Agregações transformam o histórico (várias linhas por cliente) em atributos de uma linha só: quantas compras e o valor médio."},
        {"k": "lacuna", "pergunta": "Renda varia de mil a cem mil. Complete para comprimir a escala (cada \"vezes 10\" vira +1).",
         "codigo": c('''
            import numpy as np
            renda = np.array([1000, 10000, 100000])
            print(np.____(renda))
         '''),
         "opcoes": ["log10", "log", "sqrt", "exp"], "correta": 0, "saida": "[3. 4. 5.]",
         "porques": ["", "<code>log</code> é o logaritmo natural: cada \"vezes 10\" soma 2,3, e não 1.", "A raiz comprime menos: cada \"vezes 10\" multiplica por 3,16.", "<code>exp</code> faz o contrário: explode os números (estoura para inf)."],
         "passos": ["log10 conta quantos \"vezes 10\" há no número.",
                    "1000 = 10³, 10000 = 10⁴ e 100000 = 10⁵.",
                    "Sai <code>[3. 4. 5.]</code>."],
         "x": "O log aproxima valores muito espalhados e reduz o peso dos extremos. Em dados com zero, use <code>np.log1p</code>."},
        {"k": "lacuna", "pergunta": "Complete para criar o atributo \"tamanho do comentário\".",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["ótimo", "não gostei do produto"])
            print(s.str.____().tolist())
         '''),
         "opcoes": ["len", "count", "split", "size"], "correta": 0, "saida": "[5, 21]",
         "porques": ["", "<code>str.count</code> precisa do texto a contar: TypeError sem ele.", "<code>split</code> quebra em palavras; não dá o tamanho.", "O acessor <code>.str</code> não tem <code>size</code>: AttributeError."],
         "passos": ["<code>str.len()</code> conta os caracteres de cada texto.",
                    "\"ótimo\" tem 5; \"não gostei do produto\" tem 21, contando os espaços.",
                    "Sai <code>[5, 21]</code>."],
         "x": "Atributos simples de texto (tamanho, número de palavras, se tem \"!\") já ajudam muitos modelos, antes de partir para embeddings."},
        {"k": "erro", "pergunta": "Para prever cancelamento, só podem ficar colunas conhecidas antes do fato. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cliente": ["a", "b"], "cancelou": [1, 0], "dias_ate_cancelar": [12, None]})
            X = df.drop(columns=["cancelou"])
            print(X.columns.tolist())
         '''),
         "linha": 3, "correcao": 'X = df.drop(columns=["cancelou", "dias_ate_cancelar"])', "saida": "['cliente']",
         "passos": ["A linha 3 tira só o alvo e deixa <code>dias_ate_cancelar</code>.",
                    "Essa coluna só tem valor para quem cancelou: entrega a resposta.",
                    "Tirando as duas, sobra <code>['cliente']</code>."],
         "x": "\"Dias até cancelar\" só existe para quem já cancelou: é a resposta disfarçada. Com ela, o modelo vai \"bem\" no teste e falha no mundo real."},
        {"k": "erro", "pergunta": "Visitas iguais a zero devem virar ausentes, e não infinito. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"gasto": [300, 50], "visitas": [10, 0]})
            df["por_visita"] = df["gasto"] / df["visitas"]
            print(df["por_visita"].tolist())
         '''),
         "linha": 3, "correcao": 'df["por_visita"] = df["gasto"] / df["visitas"].replace(0, float("nan"))', "saida": "[30.0, nan]",
         "passos": ["Na linha 3, 50 / 0 dá <code>inf</code> no pandas, sem erro.",
                    "Trocando o 0 por NaN antes de dividir, a conta dá NaN.",
                    "Sai <code>[30.0, nan]</code>: ausente, que o modelo sabe tratar."],
         "x": "No pandas, dividir por zero dá <code>inf</code>, sem erro, e o infinito quebra a maioria dos modelos. Trate o zero antes."},
        {"k": "conceito", "pergunta": "Para prever atrasos de entrega, qual atributo traduz melhor o conhecimento do negócio?",
         "opcoes": ["Distância entre o depósito e o endereço do cliente", "O número da linha na planilha", "O id do pedido", "A cor da embalagem"],
         "correta": 0,
         "porques": ["", "O número da linha é só a posição na planilha, sem relação com atraso.", "O id do pedido é só um identificador.", "A cor da embalagem não muda o tempo de entrega."],
         "passos": ["Atraso de entrega depende de quanto o pacote viaja.",
                    "Distância é o atributo que carrega esse conhecimento de logística."],
         "x": "As melhores ideias vêm de entender o problema: quem conhece logística sabe que distância, região e dia da semana pesam."},
        {"k": "conceito", "pergunta": "Ao prever se um empréstimo vai atrasar, qual coluna NÃO pode ser usada?",
         "opcoes": ["Número de cobranças enviadas depois do vencimento", "Renda declarada no pedido", "Valor do empréstimo", "Tempo de conta no banco"],
         "correta": 0,
         "porques": ["", "A renda é conhecida no pedido, antes do atraso.", "O valor é conhecido no pedido.", "O tempo de conta é conhecido no pedido."],
         "passos": ["Só pode entrar o que existe no momento da previsão (o pedido).",
                    "Cobranças após o vencimento só existem se já atrasou: é vazamento."],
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
         "porques": ["", "<code>w</code> é 2.5, um float: o resultado sai com .0.", "Isso seria sem o <code>b</code> (e com .0 nos dois).", "Isso seria com x = 1 e x = 5."],
         "passos": ["x = 0: 2.5 × 0 + 10 = 10.0.",
                    "x = 4: 2.5 × 4 + 10 = 20.0.",
                    "Como w é float, os dois saem como float."],
         "x": "<code>b</code> é o valor previsto quando x = 0; <code>w</code> é quanto o y sobe a cada unidade de x: 4 × 2,5 = 10 a mais."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            y = np.array([3.0, 5.0, 7.0])
            y_hat = np.array([2.0, 5.0, 9.0])
            print(np.mean((y - y_hat) ** 2))
         '''),
         "opcoes": ["1.6666666666666667", "1.0", "5.0", "0.0"],
         "correta": 0,
         "porques": ["", "1.0 é a média dos erros sem sinal (|1| + 0 + |−2|) / 3; o MSE eleva ao quadrado.", "5.0 é a soma dos quadrados; falta dividir por 3.", "Há erros: 3 → 2 e 7 → 9."],
         "passos": ["Erros: 3 − 2 = 1, 5 − 5 = 0 e 7 − 9 = −2.",
                    "Quadrados: 1, 0 e 4.",
                    "Média: 5 / 3 ≈ <code>1.6666666666666667</code>."],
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
         "porques": ["", "Está trocado: o polyfit devolve primeiro a inclinação (2) e depois o intercepto (1).", "Com b = 0, x = 1 daria 2, mas y é 3.", "Com w = 3, x = 1 daria 4, mas y é 3."],
         "passos": ["De um ponto ao próximo, x sobe 1 e y sobe 2: inclinação w = 2.",
                    "Em x = 1, y = 3 = 2 × 1 + b, então b = 1.",
                    "Sai <code>2.0 1.0</code>."],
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
         "porques": ["", "5 é o alvo ideal; com 2 passos, w ainda não chegou lá.", "4.2 é o valor depois de 1 passo; o laço dá 2.", "w muda: o gradiente não é zero."],
         "passos": ["Passo 1: grad = 2 × (2 − 10) × 2 = −32; w = 1 + 3.2 = 4.2.",
                    "Passo 2: grad = 2 × (8.4 − 10) × 2 = −6.4; w = 4.2 + 0.64 = 4.84.",
                    "Sai <code>4.84</code>."],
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
         "porques": ["", "A razão dos erros é 0.0625, e não 0.5.", "O modelo erra 0.5 em dois pontos: não é perfeito.", "0.0625 é a razão dos erros; R² é 1 menos ela."],
         "passos": ["Erro do modelo: 0.5² + 0 + 0.5² = 0.5.",
                    "Erro de prever a média (4): 2² + 0 + 2² = 8.",
                    "R² = 1 − 0.5 / 8 = <code>0.9375</code>."],
         "x": "R² compara o erro do modelo com o erro de prever sempre a média: 1 − 0,5/8. O modelo explica cerca de 94% da variação de y."},
        {"k": "lacuna", "pergunta": "Complete o passo do gradiente descendente (andar contra o gradiente).",
         "codigo": c('''
            w, x, y, lr = 0.0, 1.0, 3.0, 0.5
            grad = 2 * (w * x - y) * x
            w = w ____ lr * grad
            print(w)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "3.0",
         "porques": ["", "Somar anda a favor do gradiente: w vai para −3.0, e a perda cresce.", "Multiplicar por w = 0 dá −0.0: w não sai do lugar.", "Dividir 0 dá −0.0: w não sai do lugar."],
         "passos": ["grad = 2 × (0 × 1 − 3) × 1 = −6.",
                    "Subtrair: w = 0 − 0.5 × (−6) = 3.0.",
                    "Sai <code>3.0</code>, o valor que acerta y = 3."],
         "x": "O gradiente aponta para onde a perda cresce; subtrair faz descer. Aqui, um passo já leva w ao valor ideal (3)."},
        {"k": "lacuna", "pergunta": "Complete o MSE.",
         "codigo": c('''
            erros = [1, -2, 3]
            mse = sum(e ____ 2 for e in erros) / len(erros)
            print(round(mse, 2))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "4.67",
         "porques": ["", "<code>e * 2</code> dobra: 2 − 4 + 6 = 4, e 4 / 3 = 1.33.", "<code>e + 2</code>: 3 + 0 + 5 = 8, e 8 / 3 = 2.67.", "<code>e // 2</code>: 0 − 1 + 1 = 0."],
         "passos": ["<code>**</code> eleva ao quadrado: 1, 4 e 9.",
                    "Soma: 14; dividido por 3: 4.666…",
                    "Com 2 casas: <code>4.67</code>."],
         "x": "Média dos quadrados: (1 + 4 + 9) / 3. Sem o quadrado, o −2 cancelaria parte dos outros erros."},
        {"k": "erro", "codigo": c('''
            w, b = 3.0, 5.0

            def prever(x):
                return w * x

            print(prever(2))
         '''),
         "linha": 4, "correcao": "    return w * x + b", "saida": "11.0",
         "passos": ["Na linha 4 falta o intercepto: 3 × 2 = 6.0.",
                    "A previsão é <code>w * x + b</code>.",
                    "3 × 2 + 5 = <code>11.0</code>."],
         "x": "Sem o intercepto, a reta é obrigada a passar pela origem. A previsão é <code>w · x + b</code>."},
        {"k": "erro", "pergunta": "O MSE deveria dar 1.0, mas dá 0.0. Em qual linha está o erro?",
         "codigo": c('''
            y = [3.0, 5.0]
            y_hat = [4.0, 4.0]
            mse = sum(a - b for a, b in zip(y, y_hat)) / len(y)
            print(mse)
         '''),
         "linha": 3, "correcao": "mse = sum((a - b) ** 2 for a, b in zip(y, y_hat)) / len(y)", "saida": "1.0",
         "passos": ["Na linha 3, os erros são 3 − 4 = −1 e 5 − 4 = 1, que somam 0.",
                    "Elevando ao quadrado, os dois viram 1 e não se anulam.",
                    "(1 + 1) / 2 = <code>1.0</code>."],
         "x": "Os erros −1 e +1 se anulam: média zero, como se o modelo fosse perfeito. Por isso o MSE eleva ao quadrado."},
        {"k": "conceito", "pergunta": "Num modelo preço = w · área + b, o que w = 3.000 significa?",
         "opcoes": ["Cada m² a mais soma 3.000 ao preço previsto, com o resto igual", "Todo imóvel custa 3.000", "O preço de um imóvel sem área", "3.000 imóveis no dataset"],
         "correta": 0,
         "porques": ["", "Isso seria o b (constante), e não o w.", "O preço com área zero é o b.", "O w não conta exemplos; é a inclinação."],
         "passos": ["w multiplica a área: 1 m² a mais soma w ao preço.",
                    "Com w = 3.000, cada m² extra soma 3.000, mantendo o resto igual."],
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
         "porques": ["", "A sigmoide nunca chega a 0, 1 ou −1, e nunca sai de 0 a 1.", "4.0 e −4.0 seriam o próprio escore; a sigmoide o espreme entre 0 e 1.", "σ(0) = 1 / (1 + 1) = 0.5, e não 1."],
         "passos": ["σ(0) = 1 / (1 + e⁰) = 1 / 2 = 0.5.",
                    "σ(4) = 1 / (1 + 0.018) ≈ 0.982.",
                    "σ(−4) = 1 − σ(4) ≈ 0.018."],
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
         "porques": ["", "5 horas dá p = 0.5, e o teste é <code>&gt;= 0.5</code>: passa.", "Esses são os escores (w·x + b), e não as probabilidades.", "Está invertido: mais horas aumentam o escore e a chance."],
         "passos": ["Escores: 2 × 4 − 10 = −2, 0 e 2.",
                    "Sigmoide: 0.12, 0.5 e 0.88.",
                    "Com <code>&gt;= 0.5</code>, 5 e 6 horas passam."],
         "x": "A fronteira fica onde w·x + b = 0, ou seja, em 5 horas. Ali a chance é 50%; com o limiar 0,5, 5 horas já conta como \"passa\"."},
        {"k": "saida", "codigo": c('''
            probs = [0.2, 0.45, 0.6, 0.9]
            for limiar in [0.5, 0.3]:
                print(limiar, sum(p >= limiar for p in probs))
         '''),
         "opcoes": ["0.5 2\n0.3 3", "0.5 3\n0.3 2", "0.5 2\n0.3 2", "0.5 1\n0.3 4"],
         "correta": 0,
         "porques": ["", "Está invertido: limiar menor gera mais positivos.", "Com 0.3, o 0.45 também entra: são 3.", "Com 0.5, entram 0.6 e 0.9 (2); com 0.3, 3 (o 0.2 fica fora)."],
         "passos": ["Limiar 0.5: 0.6 e 0.9 passam = 2.",
                    "Limiar 0.3: 0.45, 0.6 e 0.9 passam = 3.",
                    "Sai uma linha por limiar."],
         "x": "Baixar o limiar aumenta os positivos: pega mais casos reais (recall) e aceita mais alarmes falsos. O modelo é o mesmo; muda só a decisão."},
        {"k": "saida", "codigo": c('''
            import math
            p, y = 0.9, 1
            perda = -(y * math.log(p) + (1 - y) * math.log(1 - p))
            print(round(perda, 3))
         '''),
         "opcoes": ["0.105", "0.9", "2.303", "0.1"],
         "correta": 0,
         "porques": ["", "0.9 é a probabilidade, e não a perda.", "2.303 seria com p = 0.1 para a classe certa.", "0.1 é 1 − p, e não −log(p)."],
         "passos": ["Com y = 1, sobra só o termo <code>-log(p)</code>.",
                    "−ln(0.9) ≈ 0.105.",
                    "Probabilidade alta na classe certa dá perda pequena."],
         "x": "A entropia cruzada (log loss) é pequena quando o modelo dá alta probabilidade à classe certa. Com p = 0,1 para a classe certa, seria 2,303."},
        {"k": "lacuna", "pergunta": "Complete a sigmoide.",
         "codigo": c('''
            import math

            def sigmoide(z):
                return 1 / (1 + math.exp(____))

            print(round(sigmoide(2), 3))
         '''),
         "opcoes": ["-z", "z", "-1 / z", "z ** 2"], "correta": 0, "saida": "0.881",
         "porques": ["", "Sem o menos, a curva espelha: σ(2) vira 0.119.", "e^(−0.5) dá 0.622, e não a sigmoide.", "e^4 é grande demais: 0.018."],
         "passos": ["σ(z) = 1 / (1 + e^(−z)).",
                    "Com z = 2: e^(−2) ≈ 0.135.",
                    "1 / 1.135 ≈ <code>0.881</code>."],
         "x": "σ(z) = 1 / (1 + e^(−z)). Com o sinal trocado, a curva fica espelhada: escores altos virariam probabilidades baixas."},
        {"k": "lacuna", "pergunta": "Num detector de fraude, a regra é alertar a partir de 30%. Complete a comparação.",
         "codigo": c('''
            p = 0.7
            decisao = "fraude" if p ____ 0.3 else "ok"
            print(decisao)
         '''),
         "opcoes": [">=", "<", "==", "<="], "correta": 0, "saida": "fraude",
         "porques": ["", "0.7 não é menor que 0.3: dá ok.", "0.7 não é igual a 0.3: dá ok.", "0.7 não é menor ou igual a 0.3: dá ok."],
         "passos": ["A regra: alertar quando a chance chega a 30% ou mais.",
                    "<code>0.7 &gt;= 0.3</code> é True.",
                    "Sai <code>fraude</code>."],
         "x": "Quando deixar passar um caso positivo custa caro, o limiar desce: mais alertas, menos fraudes escapando."},
        {"k": "erro", "codigo": c('''
            import math

            def sigmoide(z):
                return 1 / (1 + math.exp(z))

            print(sigmoide(10) > 0.99)
         '''),
         "linha": 4, "correcao": "    return 1 / (1 + math.exp(-z))", "saida": "True",
         "passos": ["Na linha 4, com z = 10, e^10 ≈ 22026: 1 / 22027 ≈ 0.00005.",
                    "Escore alto virou probabilidade quase zero: False.",
                    "Com <code>exp(-z)</code>, σ(10) ≈ 0.99995 e sai <code>True</code>."],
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
         "passos": ["Na linha 5, prob(10) = 0.5 × 10 − 3 = 2.0, que não é probabilidade.",
                    "Falta passar o escore pela sigmoide.",
                    "σ(2) ≈ <code>0.881</code>."],
         "x": "<code>w·x + b</code> é só o escore (pode ser 2, −50…). A regressão logística passa o escore pela sigmoide para virar probabilidade."},
        {"k": "conceito", "pergunta": "Num exame para uma doença grave, deixar passar um doente custa muito caro. O que fazer com o limiar?",
         "opcoes": ["Baixar o limiar: o modelo avisa mais vezes (mais recall), aceitando mais alarmes falsos", "Subir o limiar para 0,9", "Manter 0,5 sempre", "Tirar o limiar e usar a probabilidade"],
         "correta": 0,
         "porques": ["", "Subir o limiar faz o modelo avisar menos e deixar passar mais doentes.", "0,5 é só um costume; o limiar deve seguir o custo dos erros.", "Sem limiar não há decisão: ainda é preciso dizer \"avisa\" ou \"não avisa\"."],
         "passos": ["O erro caro é o falso negativo: doente sem aviso.",
                    "Com o limiar mais baixo, mais casos viram aviso e menos doentes escapam (mais recall)."],
         "x": "O limiar traduz probabilidade em decisão. Ele deve refletir o custo de cada tipo de erro, e não ficar em 0,5 por costume."},
        {"k": "conceito", "pergunta": "Por que uma reta (regressão linear) não serve para prever sim ou não?",
         "opcoes": ["A reta passa de 0 e de 1 e não vira probabilidade; a sigmoide espreme o escore entre 0 e 1", "Porque retas não aceitam números negativos", "Porque é lenta demais", "Serve, é a mesma coisa"],
         "correta": 0,
         "porques": ["", "Retas aceitam negativos; o problema é sair de 0 a 1.", "Não é lentidão: ela é rápida.", "Não é a mesma coisa: a logística passa a reta pela sigmoide."],
         "passos": ["A reta cresce sem limite e dá valores como 1.4 ou −0.3.",
                    "A sigmoide transforma qualquer escore num número entre 0 e 1."],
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
         "porques": ["", "Está invertido: o grupo puro [10, 0] é que dá 0.", "0.68 é a soma dos quadrados (0.64 + 0.04); o Gini é 1 menos ela. E puro dá 0, e não 1.", "Metade de cada dá 0.5, e não 1.0."],
         "passos": ["[5, 5]: 1 − (0.25 + 0.25) = 0.5.",
                    "[10, 0]: 1 − (1 + 0) = 0.0.",
                    "[8, 2]: 1 − (0.64 + 0.04) = 0.32."],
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
         "porques": ["", "0.278 é o Gini só do lado direito, sem o peso de 6/10.", "0.5 é o máximo de mistura; os dois lados estão bem mais puros.", "0.0 é só o lado esquerdo; o direito ainda tem mistura."],
         "passos": ["Esquerdo [4, 0]: puro, Gini 0.",
                    "Direito [1, 5]: 1 − (1/36 + 25/36) = 10/36 ≈ 0.278.",
                    "Ponderado: 4/10 × 0 + 6/10 × 0.278 ≈ <code>0.167</code>."],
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
         "porques": ["", "Com renda 8000, a primeira pergunta já aprova.", "(3000, 22): idade abaixo de 25 nega; (3000, 40) vai para analisar.", "Renda 3000 não passa de 5000: não aprova."],
         "passos": ["(8000, 20): renda acima de 5000, aprova.",
                    "(3000, 22): não aprova; idade abaixo de 25, nega.",
                    "(3000, 40): nenhuma regra, analisar."],
         "x": "Cada exemplo desce pelas perguntas até uma folha. Por isso árvores são fáceis de explicar: dá para ler as regras."},
        {"k": "saida", "pergunta": "Quantas folhas, no máximo, tem uma árvore binária de cada profundidade?",
         "codigo": c('''
            for prof in [1, 2, 3, 10]:
                print(prof, 2 ** prof)
         '''),
         "opcoes": ["1 2\n2 4\n3 8\n10 1024", "1 1\n2 2\n3 3\n10 10", "1 2\n2 3\n3 4\n10 11", "1 2\n2 4\n3 6\n10 20"],
         "correta": 0,
         "porques": ["", "Isso seria <code>2 ** 0</code>; a profundidade é o expoente.", "Isso seria somar 1; cada nível dobra as folhas.", "Isso seria multiplicar por 2; aqui é potência."],
         "passos": ["Cada nível divide cada folha em duas.",
                    "Logo, as folhas dobram: 2, 4, 8…",
                    "Com profundidade 10: 2¹⁰ = 1024."],
         "x": "Com profundidade 10, cabem 1024 folhas: o bastante para isolar quase cada exemplo e decorar o treino. Daí limitar com <code>max_depth</code>."},
        {"k": "lacuna", "pergunta": "Complete o Gini.",
         "codigo": c('''
            def gini(c):
                n = sum(c)
                return 1 - sum((x / n) ____ 2 for x in c)

            print(gini([5, 5]))
         '''),
         "opcoes": ["**", "*", "+", "//"], "correta": 0, "saida": "0.5",
         "porques": ["", "<code>* 2</code> dobra: 1 − (1 + 1) = −1.0.", "<code>+ 2</code>: 1 − (2.5 + 2.5) = −4.0.", "<code>0.5 // 2</code> = 0: 1 − 0 = 1.0."],
         "passos": ["Proporções de [5, 5]: 0.5 e 0.5.",
                    "Ao quadrado: 0.25 + 0.25 = 0.5.",
                    "1 − 0.5 = <code>0.5</code>."],
         "x": "Gini = 1 − Σ pᵢ², com pᵢ a proporção de cada classe no grupo."},
        {"k": "lacuna", "pergunta": "Complete para escolher a pergunta que deixa os grupos mais puros.",
         "codigo": c('''
            divisoes = {"renda > 5000": 0.18, "idade < 25": 0.41, "tem_filhos": 0.33}
            melhor = ____(divisoes, key=divisoes.get)
            print(melhor)
         '''),
         "opcoes": ["min", "max", "sorted", "sum"], "correta": 0, "saida": "renda > 5000",
         "porques": ["", "<code>max</code> pega a pior divisão (mais impura).", "<code>sorted</code> devolve a lista toda, e não a melhor.", "<code>sum</code> tenta somar os textos das chaves: TypeError."],
         "passos": ["Os valores são a impureza depois de cada pergunta: menor é melhor.",
                    "O menor é 0.18.",
                    "Sai <code>renda &gt; 5000</code>."],
         "x": "Em cada nó, a árvore testa as divisões possíveis e fica com a de menor impureza ponderada. Depois repete em cada lado."},
        {"k": "erro", "codigo": c('''
            def gini(c):
                n = sum(c)
                return 1 - sum(x ** 2 for x in c)

            print(gini([5, 5]))
         '''),
         "linha": 3, "correcao": "    return 1 - sum((x / n) ** 2 for x in c)", "saida": "0.5",
         "passos": ["Na linha 3, as contagens vão ao quadrado: 25 + 25 = 50, e 1 − 50 = −49.",
                    "O Gini usa proporções: x / n.",
                    "Com 0.5² + 0.5² = 0.5, sai <code>0.5</code>."],
         "x": "O Gini usa as proporções, não as contagens. Com as contagens, sai −49, um número sem sentido."},
        {"k": "erro", "pergunta": "A folha deveria devolver a classe mais votada. Em qual linha está o erro?",
         "codigo": c('''
            from collections import Counter
            folha = ["sim", "não", "sim"]
            print(Counter(folha).most_common(1)[0][1])
         '''),
         "linha": 3, "correcao": "print(Counter(folha).most_common(1)[0][0])", "saida": "sim",
         "passos": ["<code>most_common(1)</code> dá <code>[(\"sim\", 2)]</code>.",
                    "<code>[0][1]</code> é a contagem (2); a classe está em <code>[0][0]</code>.",
                    "Com <code>[0][0]</code>, sai <code>sim</code>."],
         "x": "<code>most_common(1)</code> devolve <code>[(\"sim\", 2)]</code>: o índice 0 é a classe e o 1, a contagem."},
        {"k": "conceito", "pergunta": "Uma árvore sem limites acerta 100% no treino e 70% na validação. O que ajustar?",
         "opcoes": ["<code>max_depth</code> (ou <code>min_samples_leaf</code>), para limitar o crescimento", "Aumentar a profundidade", "Padronizar os dados", "Usar mais atributos"],
         "correta": 0,
         "porques": ["", "Mais profundidade deixa a árvore decorar ainda mais.", "Escala não muda as divisões de uma árvore.", "Mais atributos dão ainda mais jeito de decorar."],
         "passos": ["100% no treino e 70% na validação: overfitting.",
                    "Limitar o crescimento (<code>max_depth</code>, <code>min_samples_leaf</code>) impede a árvore de isolar cada exemplo."],
         "x": "Sem limite, a árvore cresce até isolar cada exemplo: decora. Limitar a profundidade ou exigir um mínimo de exemplos por folha reduz o overfitting."},
        {"k": "conceito", "pergunta": "Precisa padronizar os atributos antes de treinar uma árvore de decisão?",
         "opcoes": ["Não: ela compara um atributo com um limiar de cada vez, e mudar a escala não muda as divisões", "Sim, sempre", "Só se houver texto", "Só para árvores profundas"],
         "correta": 0,
         "porques": ["", "Árvores não dependem da escala, então não é sempre.", "Texto precisa virar número, mas isso não é padronizar.", "Profundidade não muda isso: cada pergunta continua sendo um limiar."],
         "passos": ["Cada pergunta da árvore é \"atributo &gt; limiar\".",
                    "Mudar a escala só muda o limiar; a divisão continua a mesma."],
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
         "porques": ["", "\"cão\" tem 2 votos e \"gato\" tem 3.", "3 é a contagem; <code>[0][0]</code> pega o rótulo.", "Esse é o par inteiro <code>[0]</code>; o segundo <code>[0]</code> tira só o rótulo."],
         "passos": ["Contagem: gato 3, cão 2.",
                    "<code>most_common(1)</code> = <code>[(\"gato\", 3)]</code>.",
                    "<code>[0][0]</code> = <code>gato</code>."],
         "x": "Na classificação, a floresta faz uma votação: cada árvore vota numa classe e vence a mais votada."},
        {"k": "saida", "codigo": c('''
            previsoes = [210.0, 190.0, 205.0, 195.0]
            print(sum(previsoes) / len(previsoes))
         '''),
         "opcoes": ["200.0", "210.0", "800.0", "195.0"],
         "correta": 0,
         "porques": ["", "210 é só a primeira árvore.", "800 é a soma; falta dividir por 4.", "195 é só a última árvore."],
         "passos": ["Soma: 210 + 190 + 205 + 195 = 800.",
                    "Dividido por 4 árvores: 200.",
                    "A divisão dá float: <code>200.0</code>."],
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
         "porques": ["", "Sem repetição seria uma permutação; com reposição, quase sempre há repetidos.", "O laço roda uma vez por item de dados: 10 sorteios, e não 5.", "A lista tem 10 sorteios; 1 seria só um."],
         "passos": ["O laço sorteia 10 vezes (uma por item), então <code>len</code> é 10.",
                    "Com reposição, alguns números saem repetidos e outros não saem.",
                    "Menos de 10 valores distintos: <code>True</code>."],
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
         "porques": ["", "A média de 50 árvores varia muito menos que uma árvore sozinha.", "Está invertido: 1 árvore tem desvio 10.", "O desvio de uma árvore é o do sorteio, 10, e não 50."],
         "passos": ["Cada árvore é sorteada com desvio 10: <code>uma</code> ≈ 10.",
                    "A média de 50 independentes tem desvio 10 / √50 ≈ 1.4.",
                    "Sai <code>10 1.4</code>."],
         "x": "A média de 50 erros independentes varia cerca de √50 ≈ 7 vezes menos. Na prática as árvores não são tão independentes, por isso a floresta força diversidade."},
        {"k": "lacuna", "pergunta": "Complete a média das previsões das árvores.",
         "codigo": c('''
            prev = [3.0, 4.0, 5.0]
            print(____(prev) / len(prev))
         '''),
         "opcoes": ["sum", "max", "min", "len"], "correta": 0, "saida": "4.0",
         "porques": ["", "<code>max</code> dá 5.0, e 5 / 3 ≈ 1.67.", "<code>min</code> dá 3.0, e 3 / 3 = 1.0.", "<code>len</code> dá 3, e 3 / 3 = 1.0."],
         "passos": ["Soma: 3 + 4 + 5 = 12.",
                    "Dividido por 3: 4.0.",
                    "Sai <code>4.0</code>."],
         "x": "Média = soma / quantidade. É assim que a <code>RandomForestRegressor</code> junta as árvores."},
        {"k": "lacuna", "pergunta": "Na classificação, a floresta costuma sortear cerca de √(nº de atributos) a cada divisão. Complete para 64 atributos.",
         "codigo": c('''
            import math
            n_atributos = 64
            por_divisao = int(math.____(n_atributos))
            print(por_divisao)
         '''),
         "opcoes": ["sqrt", "log2", "exp", "floor"], "correta": 0, "saida": "8",
         "porques": ["", "log2 de 64 é 6, e não a raiz.", "e⁶⁴ é um número gigantesco.", "<code>floor</code> de 64 é o próprio 64."],
         "passos": ["A regra é √(nº de atributos).",
                    "√64 = 8.0.",
                    "<code>int</code> dá <code>8</code>."],
         "x": "Sorteando atributos, as árvores deixam de usar sempre o mesmo atributo forte no topo e ficam diferentes entre si. É o <code>max_features=\"sqrt\"</code>."},
        {"k": "erro", "pergunta": "A votação deveria dar \"cão\" (dois votos contra um). Em qual linha está o erro?",
         "codigo": c('''
            votos = ["cão", "gato", "cão"]
            vencedor = max(votos)
            print(vencedor)
         '''),
         "linha": 2, "correcao": "vencedor = max(set(votos), key=votos.count)", "saida": "cão",
         "passos": ["<code>max</code> de textos compara em ordem alfabética: \"gato\" vem depois de \"cão\".",
                    "A votação precisa contar os votos.",
                    "Com <code>key=votos.count</code>, cão (2) vence gato (1): <code>cão</code>."],
         "x": "<code>max</code> de textos compara em ordem alfabética (\"gato\" vem depois de \"cão\"). Para votação, conte: <code>key=votos.count</code>."},
        {"k": "erro", "codigo": c('''
            probs = [0.8, 0.6, 0.7]
            media = sum(probs) / 2
            print(round(media, 2))
         '''),
         "linha": 2, "correcao": "media = sum(probs) / len(probs)", "saida": "0.7",
         "passos": ["A soma é 0.8 + 0.6 + 0.7 = 2.1; dividir por 2 dá 1.05.",
                    "São 3 árvores: o divisor é <code>len(probs)</code>.",
                    "2.1 / 3 = <code>0.7</code>."],
         "x": "Dividir por um número fixo errado dá uma \"probabilidade\" de 1,05. Use <code>len</code> para dividir pelo número real de árvores."},
        {"k": "conceito", "pergunta": "Se todas as árvores usassem os mesmos dados e os mesmos atributos, o que aconteceria com a floresta?",
         "opcoes": ["Seriam praticamente iguais e errariam juntas: a votação não reduziria o erro", "Ficaria mais precisa", "Ficaria mais rápida e melhor", "Nada mudaria"],
         "correta": 0,
         "porques": ["", "Sem diversidade, juntar cópias não acrescenta nada.", "Seria só mais lenta, com o mesmo resultado de uma árvore.", "Mudaria: a floresta perderia a vantagem sobre uma árvore só."],
         "passos": ["Árvores iguais dão os mesmos erros.",
                    "A votação só corrige erros quando eles são diferentes entre as árvores."],
         "x": "A força da floresta vem da diversidade: bootstrap e sorteio de atributos fazem as árvores errarem de jeitos diferentes, e a votação cancela parte dos erros."},
        {"k": "conceito", "pergunta": "Aumentar <code>n_estimators</code> de 100 para 1000 árvores causa overfitting?",
         "opcoes": ["Em geral não: mais árvores estabilizam a média; o custo é tempo e memória", "Sim, sempre", "Sim, se os dados forem pequenos", "Só na regressão"],
         "correta": 0,
         "porques": ["", "Mais árvores só estabilizam a média; não fazem cada árvore decorar mais.", "Com dados pequenos, o que causa overfitting é a profundidade, e não o número de árvores.", "Vale para classificação e regressão do mesmo jeito."],
         "passos": ["Cada árvore nova entra numa média ou votação.",
                    "A média fica mais estável, e o custo é tempo e memória."],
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
         "porques": ["", "O resíduo é recalculado a cada passo: o segundo passo corrige metade de 5, e não 5.", "A taxa 0.5 corrige só metade do erro: o primeiro passo dá 5.", "A previsão muda e o resíduo diminui: os passos não repetem 5."],
         "passos": ["Passo 1: resíduo 10, previsão 0 + 5 = 5.0.",
                    "Passo 2: resíduo 5, previsão 5 + 2.5 = 7.5.",
                    "Passo 3: resíduo 2.5, previsão 7.5 + 1.25 = 8.75."],
         "x": "Cada nova árvore aprende o resíduo (o que falta) e a soma vai chegando perto do alvo. O 0,5 é a taxa de aprendizado."},
        {"k": "saida", "codigo": c('''
            y = [3, 5, 8]
            pred = [4, 4, 4]
            print([a - b for a, b in zip(y, pred)])
         '''),
         "opcoes": ["[-1, 1, 4]", "[1, -1, -4]", "[7, 9, 12]", "[0, 0, 0]"],
         "correta": 0,
         "porques": ["", "Isso é previsto − real; o resíduo é real − previsto.", "Isso é somar real e previsto.", "Os valores reais são diferentes de 4: sobra erro."],
         "passos": ["3 − 4 = −1.",
                    "5 − 4 = 1 e 8 − 4 = 4.",
                    "Sai <code>[-1, 1, 4]</code>."],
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
         "porques": ["", "Está invertido: a taxa maior chega mais rápido.", "Cada passo corrige uma fração do que falta, e não um pedaço fixo: leva mais passos.", "Com 0.1, cada passo corrige só 10% e precisa de bem mais que 4."],
         "passos": ["Com 0.5, o erro cai pela metade: 10 → 5 → 2.5 → 1.25 → 0.625. 4 passos.",
                    "Com 0.1, o erro vira 90% do anterior: 10 × 0.9ⁿ ≤ 1 só em n = 22.",
                    "Sai <code>0.5 4</code> e <code>0.1 22</code>."],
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
         "porques": ["", "3.45 não é melhor que 3.4; na rodada 4 só há 1 sem melhora.", "O laço para antes: na rodada 5 já são 2 sem melhora.", "Na rodada 3 a validação acabou de melhorar (3.4)."],
         "passos": ["Rodadas 0 a 3 melhoram: 5.0, 4.0, 3.5, 3.4.",
                    "Rodada 4 (3.45) e rodada 5 (3.5) não melhoram: 2 sem melhora.",
                    "Para na rodada 5 com o melhor 3.4."],
         "x": "Early stopping: depois de 2 rodadas sem melhorar a validação, para. Evita somar árvores que só decoram o treino."},
        {"k": "lacuna", "pergunta": "Complete o resíduo, que a próxima árvore vai aprender.",
         "codigo": c('''
            y, pred = 10.0, 6.0
            residuo = y ____ pred
            print(residuo)
         '''),
         "opcoes": ["-", "+", "*", "/"], "correta": 0, "saida": "4.0",
         "porques": ["", "Somar dá 16, e não o que falta.", "Multiplicar dá 60.", "Dividir dá uma razão."],
         "passos": ["Resíduo = real − previsto.",
                    "10 − 6 = 4.0.",
                    "Faltam 4 para acertar."],
         "x": "Resíduo = real − previsto: quanto ainda falta (ou sobra) para acertar."},
        {"k": "lacuna", "pergunta": "Complete: a correção entra multiplicada pela taxa de aprendizado.",
         "codigo": c('''
            lr = 0.1
            previsao, residuo = 5.0, 3.0
            previsao += ____ * residuo
            print(round(previsao, 2))
         '''),
         "opcoes": ["lr", "1", "residuo", "previsao"], "correta": 0, "saida": "5.3",
         "porques": ["", "Com 1, corrige o resíduo inteiro: 8.0.", "residuo × residuo = 9: 14.0.", "previsao × residuo = 15: 20.0."],
         "passos": ["A correção é <code>lr * residuo</code> = 0.1 × 3 = 0.3.",
                    "5.0 + 0.3 = 5.3.",
                    "Sai <code>5.3</code>."],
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
         "passos": ["Na linha 3, o resíduo sai com o sinal trocado: −10, e a previsão vai para −5.",
                    "A cada passo o erro cresce: −5, −12.5, −23.75.",
                    "Com <code>y - pred</code>, ela sobe para 5, 7.5 e <code>8.75</code>."],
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
         "passos": ["Nada é maior que infinito: na linha 4 o <code>if</code> nunca entra.",
                    "<code>melhor</code> fica <code>inf</code>.",
                    "Com <code>v &lt; melhor</code>, guarda 5.0, 4.0 e 3.5: sai <code>3.5</code>."],
         "x": "Começando em infinito, a comparação precisa ser \"menor que\": nada é maior que infinito, então o valor nunca seria atualizado."},
        {"k": "conceito", "pergunta": "A Random Forest treina árvores independentes e faz uma votação. E o boosting?",
         "opcoes": ["Treina em sequência: cada árvore corrige os erros da soma das anteriores", "Também treina em paralelo e vota", "Usa uma árvore só, bem profunda", "Treina as árvores ao contrário"],
         "correta": 0,
         "porques": ["", "Treinar em paralelo e votar é a floresta; o boosting é em sequência.", "Boosting soma muitas árvores, em geral rasas.", "Não existe isso: as árvores são treinadas uma depois da outra."],
         "passos": ["Na floresta, cada árvore é independente.",
                    "No boosting, cada árvore nova aprende o erro que a soma das anteriores deixou."],
         "x": "Floresta reduz variância com diversidade; boosting reduz viés somando correções. Por isso o boosting usa árvores rasas."},
        {"k": "conceito", "pergunta": "Diminuir a taxa de aprendizado do boosting de 0,3 para 0,05 pede:",
         "opcoes": ["Mais árvores (e early stopping para achar quantas)", "Menos árvores", "Árvores mais profundas", "Nada: a taxa não muda o treino"],
         "correta": 0,
         "porques": ["", "Passos menores precisam de mais árvores, e não menos.", "A profundidade é outro ajuste; a taxa pede mais árvores.", "Muda: cada árvore corrige menos do erro."],
         "passos": ["Com taxa menor, cada árvore corrige uma fração menor do erro.",
                    "Para chegar ao mesmo ponto, são precisas mais árvores, e o early stopping diz quantas."],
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
         "porques": ["", "Os pontos próximos ficam juntos: 1 e 2 vão para o mesmo centro.", "Está invertido: o grupo 0 é o do centro 1.", "10 está a 9 do centro 1 e a 2 do 12: vai para o 1."],
         "passos": ["1 e 2 estão perto do centro 1: grupo 0.",
                    "10, 11 e 12 estão perto do centro 12: grupo 1.",
                    "Sai <code>[0, 0, 1, 1, 1]</code>."],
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
         "porques": ["", "Esses são os centros antigos; o passo de atualização os move.", "3 e 33 são as somas; falta dividir pelo tamanho do grupo.", "12 é o maior do grupo 1; a média de 10, 11 e 12 é 11."],
         "passos": ["Grupo 0: 1 e 2, média 1.5.",
                    "Grupo 1: 10, 11 e 12, média 11.0.",
                    "Sai <code>[1.5, 11.0]</code>."],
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
         "porques": ["", "Está invertido: os pontos perto de (0, 0) vão para o centro 0.", "(0, 1) está perto de (0, 0), e (5, 5) é o próprio centro 1.", "(5, 5) é exatamente o centro 1."],
         "passos": ["<code>d</code> guarda a distância ao quadrado de cada ponto a cada centro.",
                    "(0, 0) e (0, 1) estão mais perto de (0, 0); (5, 5) e (6, 5), de (5, 5).",
                    "O <code>argmin</code> por linha dá <code>[0 0 1 1]</code>."],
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
         "porques": ["", "5.0 é o dobro: cada termo entra uma vez só.", "Os pontos não estão em cima dos centros.", "1.5 é um centro, e não a inércia."],
         "passos": ["Grupo 0: (1 − 1.5)² + (2 − 1.5)² = 0.25 + 0.25.",
                    "Grupo 1: (10 − 11)² + (12 − 11)² = 1 + 1.",
                    "Total: <code>2.5</code>."],
         "x": "A inércia soma as distâncias ao quadrado de cada ponto ao seu centro: quanto menor, mais compactos os grupos. É a curva do \"cotovelo\" para escolher k."},
        {"k": "lacuna", "pergunta": "Complete para achar o índice do centro mais próximo.",
         "codigo": c('''
            import numpy as np
            distancias = np.array([4.0, 0.5, 9.0])
            print(distancias.____())
         '''),
         "opcoes": ["argmin", "argmax", "min", "max"], "correta": 0, "saida": "1",
         "porques": ["", "<code>argmax</code> dá a posição do mais longe (2).", "<code>min</code> dá a menor distância (0.5), e não a posição.", "<code>max</code> dá a maior distância."],
         "passos": ["A menor distância é 0.5.",
                    "Ela está na posição 1.",
                    "<code>argmin</code> devolve <code>1</code>."],
         "x": "<code>min</code> devolve a menor distância; <code>argmin</code>, a posição dela, que é o grupo do ponto."},
        {"k": "lacuna", "pergunta": "Complete para calcular o novo centro (a média de cada coluna).",
         "codigo": c('''
            import numpy as np
            grupo = np.array([[1, 2], [3, 4]])
            print(grupo.mean(axis=____))
         '''),
         "opcoes": ["0", "1", "None", "2"], "correta": 0, "saida": "[2. 3.]",
         "porques": ["", "<code>axis=1</code> tira a média de cada linha (ponto), e não de cada coluna.", "<code>None</code> tira uma média só de todos os números: 2.5.", "A matriz tem só os eixos 0 e 1: AxisError."],
         "passos": ["Coluna 1: (1 + 3) / 2 = 2.",
                    "Coluna 2: (2 + 4) / 2 = 3.",
                    "<code>axis=0</code> desce pelas linhas: <code>[2. 3.]</code>."],
         "x": "O centro tem a média de cada atributo: <code>axis=0</code> tira a média descendo pelas linhas."},
        {"k": "erro", "codigo": c('''
            pontos = [2, 4, 6]
            centro = sum(pontos)
            print(centro)
         '''),
         "linha": 2, "correcao": "centro = sum(pontos) / len(pontos)", "saida": "4.0",
         "passos": ["Na linha 2, a soma dá 12, que não fica no meio do grupo.",
                    "O centro é a média: soma / quantidade.",
                    "12 / 3 = <code>4.0</code>."],
         "x": "O centro é a média dos pontos do grupo, e não a soma. É ela que fica \"no meio\" do grupo."},
        {"k": "erro", "pergunta": "O ponto 1 deveria ir para o centro 5 (grupo 0). Em qual linha está o erro?",
         "codigo": c('''
            pontos = [1, 10]
            centros = [5, 9]
            for p in pontos:
                print(min(range(2), key=lambda k: p - centros[k]))
         '''),
         "linha": 4, "correcao": "    print(min(range(2), key=lambda k: abs(p - centros[k])))", "saida": "0\n1",
         "passos": ["Para p = 1: 1 − 5 = −4 e 1 − 9 = −8. O menor é −8: o centro 9, mais longe.",
                    "Distância precisa de <code>abs</code>: 4 e 8.",
                    "Com <code>abs</code>, o 1 vai para o grupo 0 e o 10 para o 1: <code>0</code> e <code>1</code>."],
         "x": "Distância não pode ser negativa: sem o <code>abs</code>, o centro \"mais longe para o outro lado\" parece o mais próximo."},
        {"k": "conceito", "pergunta": "Você vai agrupar clientes por renda (em reais) e idade (em anos), sem padronizar. O que acontece?",
         "opcoes": ["A renda domina a distância e a idade quase não pesa nos grupos", "Nada: o K-Means ignora a escala", "A idade domina", "O algoritmo não roda"],
         "correta": 0,
         "porques": ["", "O K-Means usa distâncias, que dependem diretamente da escala.", "A idade varia dezenas; a renda, milhares: quem domina é a renda.", "Roda normalmente; só os grupos ficam ruins."],
         "passos": ["Duas rendas podem diferir em 3.000; duas idades, em 30.",
                    "Na distância, os 3.000 engolem os 30: os grupos são quase só por renda.",
                    "Padronizar coloca os dois na mesma escala."],
         "x": "Diferenças de milhares de reais engolem diferenças de dezenas de anos. Padronize (z-score) para cada atributo pesar parecido."},
        {"k": "conceito", "pergunta": "Como escolher o número de grupos (k)?",
         "opcoes": ["Olhar o cotovelo da inércia e a silhueta, e principalmente se os grupos fazem sentido para o uso", "Sempre k = 3", "O maior k possível", "k igual ao número de colunas"],
         "correta": 0,
         "porques": ["", "3 não tem nada de especial; depende dos dados.", "O maior k põe cada ponto sozinho: inércia zero e grupos inúteis.", "O número de colunas não tem relação com quantos grupos existem."],
         "passos": ["A inércia sempre cai com mais grupos; o cotovelo mostra onde ela para de cair muito.",
                    "A silhueta mede se os grupos estão separados, e o uso diz se fazem sentido."],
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
         "porques": ["", "Subtrair a média não zera tudo: cada linha fica a ±1 e ±2 da média.", "A média da coluna 1 é 2: 1 − 2 = −1, e não −0.5.", "Esses são os dados originais, sem subtrair nada."],
         "passos": ["Médias das colunas: (1 + 3) / 2 = 2 e (2 + 6) / 2 = 4.",
                    "Linha 1: 1 − 2 = −1 e 2 − 4 = −2. Linha 2: 1 e 2.",
                    "Sai <code>[[-1. -2.] [ 1. 2.]]</code>."],
         "x": "Antes do PCA, centralize: cada coluna passa a ter média zero. Senão, o primeiro componente aponta para a média, e não para a variação."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            var = np.array([6.0, 3.0, 1.0])
            print(var / var.sum(), np.cumsum(var / var.sum()))
         '''),
         "opcoes": ["[0.6 0.3 0.1] [0.6 0.9 1. ]", "[6. 3. 1.] [ 6.  9. 10.]", "[0.6 0.3 0.1] [0.1 0.4 1. ]", "[1. 0.5 0.16666667] [1. 1.5 1.66666667]"],
         "correta": 0,
         "porques": ["", "Faltou dividir pela soma (10).", "O acumulado soma da esquerda: 0.6, 0.9 e 1.", "Isso é dividir pelo máximo (6), e não pela soma."],
         "passos": ["Soma: 10. Frações: 0.6, 0.3 e 0.1.",
                    "Acumulado: 0.6, 0.6 + 0.3 = 0.9 e 1.0.",
                    "Sai <code>[0.6 0.3 0.1] [0.6 0.9 1. ]</code>."],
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
         "porques": ["", "Os dados andam na diagonal, então a direção tem as duas colunas, e não só a primeira.", "Não há variação fora da diagonal: o segundo valor singular é 0.", "A direção tem tamanho 1: (0.707, 0.707). E o segundo valor singular é 0."],
         "passos": ["Centralizado: (−1, −1), (0, 0) e (1, 1), todos na diagonal.",
                    "A direção da diagonal com tamanho 1 é (1, 1)/√2 ≈ (0.707, 0.707).",
                    "O tamanho ao longo dela é √(2 + 0 + 2) = 2; na outra direção, 0."],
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
         "porques": ["", "Com 2, o acumulado é 0.8, abaixo de 0.9.", "Com 3 já se passa de 0.9.", "Com 1, só 0.5."],
         "passos": ["Acumulado: 0.5, 0.8, 0.92, 0.97 e 1.0.",
                    "O primeiro ≥ 0.9 está na posição 2.",
                    "+1 vira contagem: <code>3</code>."],
         "x": "Acumulado: 0,5 → 0,8 → 0,92. O terceiro componente cruza os 90%. No scikit-learn: <code>PCA(n_components=0.9)</code>."},
        {"k": "lacuna", "pergunta": "Complete para centralizar cada coluna.",
         "codigo": c('''
            import numpy as np
            X = np.array([[2.0, 0.0], [4.0, 10.0]])
            Xc = X - X.mean(axis=____)
            print(Xc.mean(axis=0))
         '''),
         "opcoes": ["0", "1", "None", "-1"], "correta": 0, "saida": "[0. 0.]",
         "porques": ["", "<code>axis=1</code> tira a média de cada linha, e as colunas não ficam com média 0.", "<code>None</code> tira a média geral (4): as colunas ficam com −1 e 1.", "Em matriz 2D, <code>-1</code> é o mesmo que o eixo 1."],
         "passos": ["Médias das colunas: 3 e 5.",
                    "Xc = [[−1, −5], [1, 5]].",
                    "As colunas agora têm média 0: <code>[0. 0.]</code>."],
         "x": "A média de cada coluna (<code>axis=0</code>) é subtraída de cada linha pelo broadcasting. Depois disso, todas as colunas têm média zero."},
        {"k": "lacuna", "pergunta": "Complete para projetar os dados no componente <code>v</code>.",
         "codigo": c('''
            import numpy as np
            Xc = np.array([[1.0, 1.0], [-1.0, -1.0]])
            v = np.array([0.6, 0.8])
            print(Xc ____ v)
         '''),
         "opcoes": ["@", "*", "+", "-"], "correta": 0, "saida": "[ 1.4 -1.4]",
         "porques": ["", "<code>*</code> multiplica elemento a elemento e não soma: fica uma matriz.", "<code>+</code> soma v a cada linha.", "<code>-</code> subtrai v de cada linha."],
         "passos": ["Linha 1: 1 × 0.6 + 1 × 0.8 = 1.4.",
                    "Linha 2: −0.6 − 0.8 = −1.4.",
                    "<code>@</code> faz isso em cada linha: <code>[ 1.4 -1.4]</code>."],
         "x": "Projetar é fazer o produto escalar de cada linha com a direção: <code>Xc @ v</code> dá a nova coordenada de cada exemplo."},
        {"k": "erro", "pergunta": "O PCA deveria medir a variação em torno da média. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.array([[10.0, 0.0], [12.0, 0.0], [14.0, 0.0]])
            U, S, Vt = np.linalg.svd(X)
            print(np.round(X.mean(axis=0), 1), np.round(S[0], 2))
         '''),
         "linha": 3, "correcao": "U, S, Vt = np.linalg.svd(X - X.mean(axis=0))", "saida": "[12.  0.] 2.83",
         "passos": ["Na linha 3, sem centralizar, o SVD mede o tamanho dos pontos a partir da origem: ≈ 20.98.",
                    "Subtraindo a média 12, sobram −2, 0 e 2.",
                    "√(4 + 0 + 4) ≈ <code>2.83</code>: só a variação."],
         "x": "Sem centralizar, o primeiro valor singular mede a distância até a origem (por causa da média 12), e não a variação de ±2."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            var = np.array([6.0, 3.0, 1.0])
            print(var / var.max())
         '''),
         "linha": 3, "correcao": "print(var / var.sum())", "saida": "[0.6 0.3 0.1]",
         "passos": ["Na linha 3, dividir por 6 dá 1, 0.5 e 0.167, que somam mais de 1.",
                    "A fração do total divide pela soma, 10.",
                    "Sai <code>[0.6 0.3 0.1]</code>."],
         "x": "A variância explicada é uma fração do total: divida pela soma. Dividindo pelo máximo, as razões não somam 1."},
        {"k": "conceito", "pergunta": "Depois do PCA, o primeiro componente explica 85% da variância. O que isso diz?",
         "opcoes": ["Uma única direção resume a maior parte da variação dos dados", "85% das colunas foram apagadas", "O modelo acerta 85%", "Só 15% dos dados são úteis"],
         "correta": 0,
         "porques": ["", "O PCA não apaga colunas; cria combinações delas.", "Variância explicada não é acurácia: o PCA não prevê nada.", "Os 15% restantes ainda são variação; só são menores."],
         "passos": ["O primeiro componente é uma direção que combina os atributos.",
                    "85% da variação acontece ao longo dela: os atributos andam juntos."],
         "x": "Os atributos andam juntos, e uma combinação deles carrega quase toda a informação de variação."},
        {"k": "conceito", "pergunta": "Para que se usa PCA no dia a dia?",
         "opcoes": ["Reduzir dimensões para visualizar, comprimir ou acelerar modelos, mantendo o máximo de variação", "Classificar textos", "Preencher valores ausentes", "Aumentar o número de colunas"],
         "correta": 0,
         "porques": ["", "PCA não classifica nada; só reorganiza os atributos.", "PCA não preenche ausentes; pede dados completos.", "PCA reduz o número de colunas, e não aumenta."],
         "passos": ["O PCA acha as direções de maior variação.",
                    "Ficar com as primeiras reduz as colunas mantendo quase toda a informação."],
         "x": "Exemplo clássico: 64 pixels de dígitos viram 2 coordenadas para um gráfico. Lembre de padronizar quando as escalas forem diferentes."},
    ],
}
