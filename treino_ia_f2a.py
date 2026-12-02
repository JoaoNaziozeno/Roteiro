# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 2 (Dados), parte 1: de "NumPy: arrays" a "Máscaras booleanas e indexação".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Precisa de NumPy e pandas instalados. O SQL roda num banco SQLite em memória (":memory:"), e os arquivos são io.StringIO.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Gráficos e notebooks: o treino é de conceito (o Matplotlib e o Seaborn nem precisam estar instalados para estudar)
SEM_CODIGO = {"Matplotlib", "Seaborn", "Jupyter Notebook e Google Colab"}

# Banco pequeno usado nas questões de SQL (mesmo recuo do código das questões, para o c() tirar junto)
_VENDAS = '''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE vendas (loja TEXT, valor INT)")
            con.executemany("INSERT INTO vendas VALUES (?, ?)", [("A", 10), ("B", 5), ("A", 30), ("C", 20)])
'''

TREINO = {
    # ------------------------------------------------------------------ NumPy
    "NumPy: arrays e operações vetorizadas": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.array([[1, 2, 3], [4, 5, 6]])
            print(a.shape, a.ndim, a.size)
         '''),
         "opcoes": ["(2, 3) 2 6", "(3, 2) 2 6", "(2, 3) 6 2", "6 2 (2, 3)"],
         "correta": 0,
         "porques": ["", "Está invertido: são 2 linhas de 3 colunas, (2, 3).", "ndim é o número de dimensões (2), e size o total de elementos (6).", "A ordem do print é shape, ndim e size."],
         "passos": ["São 2 linhas com 3 números cada: <code>shape</code> = (2, 3).",
                    "Linhas e colunas são 2 dimensões: <code>ndim</code> = 2.",
                    "2 × 3 = 6 elementos: <code>size</code> = 6."],
         "x": "<code>shape</code> é (linhas, colunas); <code>ndim</code>, o número de dimensões; <code>size</code>, o total de elementos."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            precos = np.array([10.0, 20.0, 30.0])
            print(precos * 1.1)
         '''),
         "opcoes": ["[11. 22. 33.]", "[10.0, 20.0, 30.0, 10.0, 20.0, 30.0]", "[11.0, 22.0, 33.0]", "TypeError"],
         "correta": 0,
         "porques": ["", "Com array, o * multiplica cada valor; repetir é o que acontece com listas.", "O NumPy mostra o array sem vírgulas e com o ponto final: 11.", "Multiplicar um array por um número é permitido."],
         "passos": ["A conta vale para cada elemento: 10 × 1,1, 20 × 1,1 e 30 × 1,1.",
                    "Os resultados são 11, 22 e 33, em float.",
                    "O NumPy mostra <code>[11. 22. 33.]</code>."],
         "x": "Operação vetorizada: a conta vale para todos os elementos de uma vez, sem laço. O NumPy mostra os floats sem vírgulas, como <code>11.</code>"},
        {"k": "saida", "codigo": c('''
            import numpy as np
            print(np.array([1, 2, 3]).dtype, np.array([1, 2.5]).dtype)
         '''),
         "opcoes": ["int64 float64", "int64 int64", "float64 float64", "list list"],
         "correta": 0,
         "porques": ["", "Com o 2.5, o array todo vira float.", "O primeiro array só tem inteiros: fica int.", "O dtype é o tipo dos elementos, e não list."],
         "passos": ["<code>[1, 2, 3]</code> só tem inteiros: <code>int64</code>.",
                    "<code>[1, 2.5]</code> tem um float, e o array inteiro vira float.",
                    "Sai <code>int64 float64</code>."],
         "x": "Todo array tem um tipo só (<code>dtype</code>). Com um único float no meio, todos viram float."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            m = np.array([[1, 2], [3, 4], [5, 6]])
            print(m.sum(axis=0), m.sum(axis=1))
         '''),
         "opcoes": ["[ 9 12] [ 3  7 11]", "[ 3  7 11] [ 9 12]", "21 21", "[21] [21]"],
         "correta": 0,
         "porques": ["", "Está invertido: axis=0 dá um total por coluna.", "Com axis, a soma é por coluna ou por linha, e não do array todo.", "Com axis, sai um total para cada coluna ou linha."],
         "passos": ["<code>axis=0</code> soma descendo as linhas: 1 + 3 + 5 = 9 e 2 + 4 + 6 = 12.",
                    "<code>axis=1</code> soma ao longo da linha: 3, 7 e 11.",
                    "Sai <code>[ 9 12] [ 3  7 11]</code>."],
         "x": "<code>axis=0</code> soma descendo pelas linhas (um total por coluna); <code>axis=1</code> soma ao longo da linha (um total por linha)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([7.5, 9.8, 6.0, 9.1])
            print(notas.argmax(), notas.max())
         '''),
         "opcoes": ["1 9.8", "9.8 1", "3 9.8", "1 9.1"],
         "correta": 0,
         "porques": ["", "Está invertido: o argmax é a posição, e vem primeiro.", "Na posição 3 está o 9.1; o 9.8 está na posição 1.", "O maior valor é 9.8, e não 9.1."],
         "passos": ["O maior valor é 9.8: <code>max()</code> = 9.8.",
                    "Ele está na posição 1 (começando do 0): <code>argmax()</code> = 1.",
                    "Sai <code>1 9.8</code>."],
         "x": "<code>max</code> é o maior valor; <code>argmax</code>, a posição dele. Na IA, o <code>argmax</code> das probabilidades é a classe prevista."},
        {"k": "lacuna", "pergunta": "Complete para criar uma matriz 2×3 cheia de zeros.",
         "codigo": c('''
            import numpy as np
            z = np.____((2, 3))
            print(z.shape, z.sum())
         '''),
         "opcoes": ["zeros", "ones", "array", "arange"], "correta": 0, "saida": "(2, 3) 0.0",
         "porques": ["", "<code>ones</code> enche de uns: a soma dá 6.0.", "<code>array</code> transforma a tupla (2, 3) num vetor de dois números.", "<code>arange</code> não aceita uma tupla como formato: TypeError."],
         "passos": ["<code>np.zeros((2, 3))</code> cria 2 linhas e 3 colunas de zeros.",
                    "O shape é (2, 3), e a soma dos zeros é 0.0.",
                    "Sai <code>(2, 3) 0.0</code>."],
         "x": "<code>np.zeros(formato)</code> e <code>np.ones(formato)</code> criam arrays prontos. Os pesos e acumuladores de um modelo costumam começar assim."},
        {"k": "lacuna", "pergunta": "Complete para calcular a média do array.",
         "codigo": c('''
            import numpy as np
            v = np.array([2, 4, 6, 8])
            print(v.____())
         '''),
         "opcoes": ["mean", "sum", "max", "median"], "correta": 0, "saida": "5.0",
         "porques": ["", "<code>sum</code> soma: 20.", "<code>max</code> dá o maior: 8.", "O array não tem o método median: AttributeError."],
         "passos": ["A soma é 2 + 4 + 6 + 8 = 20.",
                    "São 4 elementos.",
                    "<code>mean()</code> = 20 / 4 = <code>5.0</code>."],
         "x": "<code>mean</code> é método do array. Já a mediana é função do módulo: <code>np.median(v)</code>."},
        {"k": "erro", "pergunta": "O programa deveria dobrar cada valor e mostrar <code>[2 4 6]</code>. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            valores = [1, 2, 3]
            print(valores * 2)
         '''),
         "linha": 2, "correcao": "valores = np.array([1, 2, 3])", "saida": "[2 4 6]",
         "passos": ["Na linha 2, <code>valores</code> é uma lista do Python.",
                    "Lista vezes 2 repete a lista: <code>[1, 2, 3, 1, 2, 3]</code>.",
                    "Com <code>np.array</code>, cada valor é multiplicado: <code>[2 4 6]</code>."],
         "x": "Com lista, <code>* 2</code> repete a lista: <code>[1, 2, 3, 1, 2, 3]</code>. Com array do NumPy, multiplica cada elemento."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            a = np.array([1, 2, 3])
            b = np.array([10, 20])
            print(a + b)
         '''),
         "linha": 3, "correcao": "b = np.array([10, 20, 30])", "saida": "[11 22 33]",
         "passos": ["Na linha 3, <code>b</code> tem 2 elementos, e <code>a</code> tem 3.",
                    "Arrays de tamanhos diferentes não se somam elemento a elemento: <code>ValueError</code>.",
                    "Com 3 elementos em b, sai <code>[11 22 33]</code>."],
         "x": "Arrays de tamanhos 3 e 2 não se combinam elemento a elemento: <code>ValueError: operands could not be broadcast together</code>."},
        {"k": "conceito", "pergunta": "O que significa dizer que uma operação do NumPy é \"vetorizada\"?",
         "opcoes": ["Ela vale para o array inteiro de uma vez, com o laço feito em código compilado, muito mais rápido que um for em Python", "Ela só funciona com vetores de 2 dimensões", "Ela desenha um vetor na tela", "Ela transforma o array numa lista"],
         "correta": 0,
         "porques": ["", "Funciona com arrays de qualquer número de dimensões.", "Não tem relação com desenhar: é sobre como a conta é feita.", "O resultado continua sendo um array."],
         "passos": ["Num for em Python, cada volta tem um custo extra.",
                    "A operação vetorizada faz o laço em código compilado, dentro do NumPy.",
                    "Resultado: a mesma conta, muitas vezes mais rápida."],
         "x": "Por isso <code>precos * 1.1</code> num milhão de valores leva milissegundos, enquanto um <code>for</code> em Python levaria bem mais."},
    ],

    # ------------------------------------------------------------------ Pandas básico
    "Pandas: DataFrames e Series": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nome": ["Ana", "Bia", "Caio"], "idade": [30, 25, 41]})
            print(df.shape)
            print(df.columns.tolist())
         '''),
         "opcoes": ["(3, 2)\n['nome', 'idade']", "(2, 3)\n['nome', 'idade']", "(3, 2)\n['Ana', 'Bia', 'Caio']", "6\n['nome', 'idade']"],
         "correta": 0,
         "porques": ["", "Está invertido: são 3 linhas e 2 colunas.", "<code>columns</code> são os nomes das colunas, e não os valores.", "<code>shape</code> é uma tupla (linhas, colunas), e não o total."],
         "passos": ["Há 3 pessoas (linhas) e 2 chaves (colunas): shape (3, 2).",
                    "As colunas são as chaves do dicionário.",
                    "Sai <code>(3, 2)</code> e <code>['nome', 'idade']</code>."],
         "x": "<code>shape</code> é (linhas, colunas). Cada chave do dicionário vira uma coluna, e cada lista, os valores dela."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30], index=[2, 0, 1])
            print(s.loc[0], s.iloc[0])
         '''),
         "opcoes": ["20 10", "10 10", "10 20", "20 20"],
         "correta": 0,
         "porques": ["", "<code>loc[0]</code> procura o rótulo 0, que está na 2ª posição (20).", "Está invertido: loc[0] é 20, e iloc[0] é 10.", "<code>iloc[0]</code> é a primeira posição, que vale 10."],
         "passos": ["Os rótulos são 2, 0 e 1, para os valores 10, 20 e 30.",
                    "<code>loc[0]</code> busca o rótulo 0: 20.",
                    "<code>iloc[0]</code> busca a posição 0: 10."],
         "x": "<code>loc</code> procura pelo rótulo do índice (o 0 está na segunda posição, valendo 20); <code>iloc</code> vai pela posição (a primeira, que vale 10)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"produto": ["café", "pão"], "preco": [12, 3]})
            print(df["preco"])
         '''),
         "opcoes": ["0    12\n1     3\nName: preco, dtype: int64", "[12, 3]", "preco\n12\n3", "0    café\n1     pão\nName: produto, dtype: str"],
         "correta": 0,
         "porques": ["", "O print de uma Series mostra o índice, o nome e o tipo, e não uma lista.", "O nome da coluna vai no rodapé, e o índice aparece à esquerda.", "Essa é a coluna produto; o código pede a coluna preco."],
         "passos": ["<code>df[\"preco\"]</code> é uma Series.",
                    "O print mostra o índice (0 e 1) ao lado dos valores 12 e 3.",
                    "No rodapé, o nome e o tipo: <code>Name: preco, dtype: int64</code>."],
         "x": "Uma coluna é uma <code>Series</code>: valores com o índice à esquerda, mais o nome e o tipo no rodapé."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nome": ["Ana", "Bia"], "nota": [8.5, 9.0]}, index=["a1", "a2"])
            print(df.loc["a2", "nota"])
         '''),
         "opcoes": ["9.0", "8.5", "Bia", "KeyError"],
         "correta": 0,
         "porques": ["", "8.5 é a nota da linha a1.", "Bia está na coluna nome; o código pede a coluna nota.", "Os rótulos a2 e nota existem."],
         "passos": ["<code>loc[linha, coluna]</code> usa os rótulos.",
                    "A linha a2 é a da Bia.",
                    "A nota dela é <code>9.0</code>."],
         "x": "<code>df.loc[linha, coluna]</code>, os dois pelos rótulos: linha <code>\"a2\"</code>, coluna <code>\"nota\"</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": range(100)})
            print(len(df.head()), len(df.tail(3)))
         '''),
         "opcoes": ["5 3", "10 3", "100 3", "5 5"],
         "correta": 0,
         "porques": ["", "O padrão do head é 5 linhas.", "O head mostra só o começo da tabela.", "O tail(3) mostra 3 linhas, e não 5."],
         "passos": ["<code>head()</code>, sem número, pega 5 linhas.",
                    "<code>tail(3)</code> pega as 3 últimas.",
                    "Sai <code>5 3</code>."],
         "x": "<code>head()</code> mostra as 5 primeiras linhas por padrão; <code>tail(3)</code>, as 3 últimas. É a primeira olhada em qualquer tabela."},
        {"k": "lacuna", "pergunta": "Complete para selecionar só as colunas a e b.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1], "b": [2], "c": [3]})
            print(df____.columns.tolist())
         '''),
         "opcoes": ['[["a", "b"]]', '["a", "b"]', '["a"]["b"]', '("a", "b")'], "correta": 0, "saida": "['a', 'b']",
         "porques": ["", "Com um par de colchetes, o pandas procura uma coluna chamada (\"a\", \"b\"): KeyError.", "<code>df[\"a\"]</code> é uma Series, que não tem o rótulo b: KeyError.", "Uma tupla também não seleciona várias colunas: dá erro."],
         "passos": ["Para escolher várias colunas, passe uma lista com os nomes.",
                    "<code>df[[\"a\", \"b\"]]</code>: os colchetes de fora selecionam; os de dentro formam a lista.",
                    "Sai <code>['a', 'b']</code>."],
         "x": "Para várias colunas, passe uma lista: daí os colchetes duplos. Os de fora selecionam; os de dentro formam a lista."},
        {"k": "lacuna", "pergunta": "O índice é de textos. Complete para pegar o valor pela posição (linha 1, coluna 0).",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"v": [5, 6, 7]}, index=["x", "y", "z"])
            print(df.____[1, 0])
         '''),
         "opcoes": ["iloc", "loc", "at", "ix"], "correta": 0, "saida": "6",
         "porques": ["", "<code>loc</code> procura os rótulos 1 e 0, que não existem: KeyError.", "<code>at</code> também usa rótulos: KeyError.", "<code>ix</code> foi removido do pandas: AttributeError."],
         "passos": ["Os rótulos são x, y e z, então só a posição funciona aqui.",
                    "<code>iloc[1, 0]</code>: linha de posição 1, coluna de posição 0.",
                    "Sai <code>6</code>."],
         "x": "<code>iloc</code> usa posições (0, 1, 2…), qualquer que seja o índice. <code>loc</code> procuraria um rótulo 1, que não existe."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"salario": [3000, 4500]})
            print(df["Salario"].mean())
         '''),
         "linha": 3, "correcao": 'print(df["salario"].mean())', "saida": "3750.0",
         "passos": ["Na linha 3, a coluna pedida é <code>\"Salario\"</code>, com S maiúsculo.",
                    "A coluna se chama <code>\"salario\"</code>: <code>KeyError</code>.",
                    "Com o nome certo, a média é (3000 + 4500) / 2 = <code>3750.0</code>."],
         "x": "Nomes de coluna diferenciam maiúsculas: <code>KeyError: 'Salario'</code>. Na dúvida, confira com <code>df.columns</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"temp": [28, 31]}, index=["seg", "ter"])
            print(df.loc[0, "temp"])
         '''),
         "linha": 3, "correcao": "print(df.iloc[0, 0])", "saida": "28",
         "passos": ["Na linha 3, <code>loc[0, \"temp\"]</code> procura o rótulo 0.",
                    "Os rótulos são seg e ter: <code>KeyError</code>.",
                    "Com <code>iloc[0, 0]</code>, a posição funciona, e sai <code>28</code>."],
         "x": "Com índice de textos, <code>loc[0]</code> procura um rótulo 0 que não existe: <code>KeyError</code>. Por posição, use <code>iloc</code> (ou o rótulo: <code>loc[\"seg\", \"temp\"]</code>)."},
        {"k": "conceito", "pergunta": "Qual é a primeira coisa a fazer depois de carregar um DataFrame?",
         "opcoes": ["Olhar <code>head()</code>, <code>info()</code> e <code>describe()</code>: formato, tipos, ausentes e faixas de valores", "Treinar um modelo direto", "Apagar as colunas com texto", "Ordenar todas as colunas"],
         "correta": 0,
         "porques": ["", "Sem conhecer os dados, o modelo aprende com erros e ausentes escondidos.", "Colunas de texto podem ser úteis; olhe antes de apagar.", "Ordenar não ajuda a entender o formato nem os ausentes."],
         "passos": ["<code>head()</code> mostra as primeiras linhas.",
                    "<code>info()</code> mostra os tipos e os não nulos de cada coluna.",
                    "<code>describe()</code> resume os números: média, mínimo, máximo…"],
         "x": "<code>info()</code> mostra os tipos e quantos valores não nulos há em cada coluna; <code>describe()</code> resume os números. Muito problema aparece aí."},
    ],

    # ------------------------------------------------------------------ Filtrar, agrupar, juntar
    "Pandas: filtrar, agrupar e juntar (merge)": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["Recife", "Natal", "Recife"], "valor": [100, 250, 80]})
            print(len(df[df["valor"] > 90]))
         '''),
         "opcoes": ["2", "1", "3", "250"],
         "correta": 0,
         "porques": ["", "Há duas linhas acima de 90: 100 e 250.", "O 80 fica de fora.", "250 é um valor; o len conta as linhas."],
         "passos": ["A máscara confere cada valor: 100 (True), 250 (True) e 80 (False).",
                    "O filtro fica com as linhas True.",
                    "São 2 linhas: <code>2</code>."],
         "x": "<code>df[\"valor\"] &gt; 90</code> cria uma máscara (True/False por linha), e <code>df[máscara]</code> fica só com as linhas True: 100 e 250."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["Recife", "Natal", "Recife"], "valor": [100, 250, 80]})
            f = df[(df["cidade"] == "Recife") & (df["valor"] > 90)]
            print(f["valor"].tolist())
         '''),
         "opcoes": ["[100]", "[100, 80]", "[100, 250]", "[]"],
         "correta": 0,
         "porques": ["", "O 80 não passa de 90.", "Natal não é Recife.", "A primeira linha passa nas duas condições."],
         "passos": ["Recife e valor &gt; 90: só a 1ª linha (Recife, 100).",
                    "A 3ª é Recife, mas 80 não passa de 90.",
                    "Sai <code>[100]</code>."],
         "x": "<code>&amp;</code> exige as duas condições ao mesmo tempo. Cada condição vai entre parênteses."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "B", "A"], "valor": [10, 5, 20]})
            print(df.groupby("loja")["valor"].sum())
         '''),
         "opcoes": ["loja\nA    30\nB     5\nName: valor, dtype: int64", "A    10\nB     5\nA    20", "35", "loja\nA    15.0\nB     5.0\nName: valor, dtype: float64"],
         "correta": 0,
         "porques": ["", "O groupby junta as linhas da mesma loja.", "A soma é por loja, e não do total.", "Isso seria a média; a conta pedida é a soma."],
         "passos": ["A loja A tem 10 e 20; a B tem 5.",
                    "A soma de cada grupo: A = 30 e B = 5.",
                    "O resultado é uma Series com as lojas no índice: <code>A 30</code> e <code>B 5</code>."],
         "x": "O <code>groupby</code> separa as linhas por loja, aplica a soma em cada grupo e junta o resultado numa Series com as lojas no índice."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"turma": ["x", "x", "y"], "nota": [6, 8, 9]})
            print(df.groupby("turma")["nota"].mean().to_dict())
         '''),
         "opcoes": ["{'x': 7.0, 'y': 9.0}", "{'x': 14, 'y': 9}", "{'x': 7.67, 'y': 7.67}", "{'x': 6, 'y': 9}"],
         "correta": 0,
         "porques": ["", "14 seria a soma da turma x; o pedido é a média.", "Essa é a média de todos; o groupby calcula por turma.", "6 é só a primeira nota da turma x."],
         "passos": ["A turma x tem 6 e 8; a y tem 9.",
                    "Média de x: (6 + 8) / 2 = 7.0; de y: 9.0.",
                    "Sai <code>{'x': 7.0, 'y': 9.0}</code>."],
         "x": "A média é calculada em cada grupo: turma x tem (6 + 8) / 2 = 7; turma y tem só o 9."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            vendas = pd.DataFrame({"id": [1, 2, 3], "valor": [50, 30, 20]})
            clientes = pd.DataFrame({"id": [1, 2], "nome": ["Ana", "Bia"]})
            r = vendas.merge(clientes, on="id", how="left")
            print(r["nome"].tolist())
         '''),
         "opcoes": ["['Ana', 'Bia', nan]", "['Ana', 'Bia']", "['Ana', 'Bia', 'Ana']", "KeyError"],
         "correta": 0,
         "porques": ["", "O left mantém as 3 vendas, inclusive a sem cliente.", "A venda 3 não tem cliente: fica NaN, e não Ana.", "A coluna id existe nas duas tabelas."],
         "passos": ["<code>how=\"left\"</code> mantém todas as linhas de vendas.",
                    "As vendas 1 e 2 acham Ana e Bia.",
                    "A venda 3 não tem cliente: <code>nan</code>."],
         "x": "<code>how=\"left\"</code> mantém todas as linhas da tabela da esquerda (vendas). A venda 3 não tem cliente correspondente e fica com <code>NaN</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            vendas = pd.DataFrame({"id": [1, 2, 3], "valor": [50, 30, 20]})
            clientes = pd.DataFrame({"id": [1, 2], "nome": ["Ana", "Bia"]})
            r = vendas.merge(clientes, on="id")
            print(len(r))
         '''),
         "opcoes": ["2", "3", "5", "6"],
         "correta": 0,
         "porques": ["", "O merge padrão é inner: a venda 3 não tem par e sai.", "As tabelas não são empilhadas; as linhas casam pela chave.", "Não há chaves repetidas, então nada se multiplica."],
         "passos": ["Sem <code>how</code>, o merge é <code>inner</code>.",
                    "Ficam só os ids que existem nas duas: 1 e 2.",
                    "Sai <code>2</code>."],
         "x": "Sem <code>how</code>, o merge é <code>\"inner\"</code>: fica só com as chaves que existem nas duas tabelas. A venda 3 some."},
        {"k": "lacuna", "pergunta": "Complete para ficar com quem é maior de idade e está ativo.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": [17, 25, 40], "ativo": [True, True, False]})
            print(df[(df["idade"] >= 18) ____ df["ativo"]]["idade"].tolist())
         '''),
         "opcoes": ["&", "and", "|", "+"], "correta": 0, "saida": "[25]",
         "porques": ["", "<code>and</code> não funciona com colunas inteiras: ValueError.", "<code>|</code> é o ou: passa quem tem pelo menos uma condição.", "<code>+</code> soma as máscaras, e qualquer soma diferente de 0 conta como True."],
         "passos": ["Maior de idade: 25 e 40. Ativo: 17 e 25.",
                    "<code>&amp;</code> exige as duas condições ao mesmo tempo.",
                    "Só o 25 passa: <code>[25]</code>."],
         "x": "No pandas, o \"e\" entre condições é <code>&amp;</code> (e o \"ou\", <code>|</code>). O <code>and</code> do Python não funciona com colunas inteiras."},
        {"k": "lacuna", "pergunta": "Complete para contar quantas vendas cada loja teve.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "A", "B"], "valor": [10, 30, 5]})
            print(df.groupby("loja")["valor"].____().to_dict())
         '''),
         "opcoes": ["count", "sum", "mean", "max"], "correta": 0, "saida": "{'A': 2, 'B': 1}",
         "porques": ["", "<code>sum</code> soma os valores, e não conta as vendas.", "<code>mean</code> calcula a média dos valores.", "<code>max</code> dá o maior valor de cada loja."],
         "passos": ["A loja A tem 2 linhas; a B, 1.",
                    "<code>count()</code> conta as linhas de cada grupo.",
                    "Sai <code>{'A': 2, 'B': 1}</code>."],
         "x": "<code>count</code> conta as linhas (não nulas) de cada grupo; <code>sum</code> somaria os valores. Dá para pedir vários de uma vez com <code>.agg([\"count\", \"sum\"])</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [5, 15, 25], "estoque": [0, 3, 8]})
            baratos = df[(df["preco"] < 20) and (df["estoque"] > 0)]
            print(baratos["preco"].tolist())
         '''),
         "linha": 3, "correcao": 'baratos = df[(df["preco"] < 20) & (df["estoque"] > 0)]', "saida": "[15]",
         "passos": ["Na linha 3, as duas condições são juntadas com <code>and</code>.",
                    "O <code>and</code> tenta transformar a coluna inteira num True ou False: <code>ValueError</code>.",
                    "Com <code>&amp;</code>, fica só o preço 15 (abaixo de 20 e com estoque): <code>[15]</code>."],
         "x": "<code>and</code> tenta transformar a coluna inteira em um só True ou False: <code>ValueError: The truth value of a Series is ambiguous</code>. Use <code>&amp;</code>."},
        {"k": "conceito", "pergunta": "Depois de um merge, a tabela de vendas passou de 1.000 para 1.300 linhas. O que provavelmente aconteceu?",
         "opcoes": ["A chave se repete na outra tabela (ex.: cliente com dois cadastros), e algumas vendas casaram com mais de uma linha", "O merge sempre aumenta a tabela em 30%", "O pandas criou linhas vazias para completar", "Nada de errado: é o normal"],
         "correta": 0,
         "porques": ["", "O merge não aumenta a tabela por conta própria; só chaves repetidas fazem isso.", "Um merge left preenche colunas com NaN, mas não cria linhas novas.", "Se cada venda tem um cliente, o total de linhas não muda."],
         "passos": ["Cada venda casa com todas as linhas da outra tabela com a mesma chave.",
                    "Cliente com dois cadastros faz a venda aparecer duas vezes.",
                    "Confira o len antes e depois, e procure chaves duplicadas."],
         "x": "Confira <code>len</code> antes e depois de todo merge. Chave duplicada multiplica linhas e infla somas e médias sem nenhum aviso."},
    ],

    # ------------------------------------------------------------------ Limpeza
    "Limpeza de dados e valores ausentes": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            import pandas as pd
            df = pd.DataFrame({"idade": [25, np.nan, 40], "cidade": ["Recife", None, None]})
            print(df.isna().sum().to_dict())
         '''),
         "opcoes": ["{'idade': 1, 'cidade': 2}", "{'idade': 2, 'cidade': 1}", "3", "{'idade': 0, 'cidade': 0}"],
         "correta": 0,
         "porques": ["", "Está invertido: idade tem 1 ausente e cidade tem 2.", "O <code>.sum()</code> conta por coluna, e não o total.", "Há ausentes: o NaN e os dois None."],
         "passos": ["<code>isna()</code> marca True onde falta valor.",
                    "Idade tem um NaN; cidade tem dois None.",
                    "Sai <code>{'idade': 1, 'cidade': 2}</code>."],
         "x": "<code>isna()</code> marca True onde falta valor e <code>.sum()</code> conta os True de cada coluna. É o raio-x dos ausentes."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([1000.0, None, 1200.0, 50000.0])
            print(s.fillna(s.median()).tolist())
         '''),
         "opcoes": ["[1000.0, 1200.0, 1200.0, 50000.0]", "[1000.0, 17400.0, 1200.0, 50000.0]", "[1000.0, 0.0, 1200.0, 50000.0]", "[1000.0, 1200.0, 50000.0]"],
         "correta": 0,
         "porques": ["", "17400 é a média; o código usa a mediana.", "O fillna usa a mediana, e não 0.", "O fillna preenche o ausente, e não o remove."],
         "passos": ["Os valores presentes são 1000, 1200 e 50000.",
                    "A mediana, o do meio, é 1200.",
                    "O None vira 1200.0."],
         "x": "A mediana (1200) ignora o salário extremo de 50000; a média (17400) seria puxada por ele. Para preencher valores típicos, a mediana é mais segura."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            import pandas as pd
            df = pd.DataFrame({"a": [1, np.nan, 3], "b": [np.nan, np.nan, 6]})
            print(len(df.dropna()), len(df.dropna(how="all")))
         '''),
         "opcoes": ["1 2", "2 1", "3 3", "0 2"],
         "correta": 0,
         "porques": ["", "Está invertido: o padrão remove mais linhas que o how=\"all\".", "As duas formas removem linhas com ausentes.", "A última linha não tem ausentes e fica no dropna padrão."],
         "passos": ["Linhas: (1, NaN), (NaN, NaN) e (3, 6).",
                    "<code>dropna()</code> remove qualquer linha com ausente: sobra 1.",
                    "<code>how=\"all\"</code> remove só a linha toda vazia: sobram 2."],
         "x": "Por padrão, <code>dropna</code> remove a linha com qualquer ausente (sobra 1). Com <code>how=\"all\"</code>, só remove a linha toda vazia (sobram 2)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["10", "vinte", "30"])
            print(pd.to_numeric(s, errors="coerce").tolist())
         '''),
         "opcoes": ["[10.0, nan, 30.0]", "[10, 20, 30]", "ValueError", "[10.0, 0.0, 30.0]"],
         "correta": 0,
         "porques": ["", "\"vinte\" não é convertido para 20: o pandas não lê números por extenso.", "Com errors=\"coerce\", o erro vira NaN, sem quebrar.", "O que não converte vira NaN, e não 0."],
         "passos": ["\"10\" e \"30\" viram 10.0 e 30.0.",
                    "\"vinte\" não é número: o coerce põe NaN.",
                    "Sai <code>[10.0, nan, 30.0]</code>."],
         "x": "<code>errors=\"coerce\"</code> transforma o que não é número em <code>NaN</code>, em vez de quebrar. Depois você decide o que fazer com esses ausentes."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([" Recife", "recife", "RECIFE ", "Natal"])
            print(s.str.strip().str.lower().value_counts().to_dict())
         '''),
         "opcoes": ["{'recife': 3, 'natal': 1}", "{' Recife': 1, 'recife': 1, 'RECIFE ': 1, 'Natal': 1}", "{'Recife': 3, 'Natal': 1}", "{'recife': 1, 'natal': 1}"],
         "correta": 0,
         "porques": ["", "O strip e o lower juntam as três grafias numa só.", "O lower põe em minúsculas: recife, e não Recife.", "As três grafias viram uma só, contada 3 vezes."],
         "passos": ["<code>strip()</code> tira os espaços das pontas.",
                    "<code>lower()</code> põe em minúsculas: recife, recife, recife e natal.",
                    "<code>value_counts()</code>: <code>{'recife': 3, 'natal': 1}</code>."],
         "x": "Sem padronizar, a mesma cidade aparece como três categorias. <code>.str.strip()</code> tira os espaços e <code>.str.lower()</code> uniformiza as letras."},
        {"k": "lacuna", "pergunta": "Complete para trocar os ausentes por 0.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([3.0, None, 5.0])
            print(s.____(0).tolist())
         '''),
         "opcoes": ["fillna", "dropna", "isna", "replace"], "correta": 0, "saida": "[3.0, 0.0, 5.0]",
         "porques": ["", "<code>dropna</code> remove os ausentes, e o 0 dá erro.", "<code>isna</code> não recebe valor: dá erro.", "<code>replace</code> precisa saber o que trocar: só com o 0, dá erro."],
         "passos": ["<code>fillna(0)</code> troca cada ausente por 0.",
                    "O None vira 0.0.",
                    "Sai <code>[3.0, 0.0, 5.0]</code>."],
         "x": "<code>fillna(valor)</code> preenche os ausentes; <code>dropna</code> os remove. Preencher com 0 só faz sentido quando ausente significa zero de verdade."},
        {"k": "lacuna", "pergunta": "Complete para converter a coluna de textos em inteiros.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["1", "2", "3"])
            print(s.____(int).sum())
         '''),
         "opcoes": ["astype", "cast", "convert", "type"], "correta": 0, "saida": "6",
         "porques": ["", "A Series não tem o método cast: AttributeError.", "A Series não tem o método convert: AttributeError.", "A Series não tem o método type: AttributeError."],
         "passos": ["<code>astype(int)</code> converte a coluna toda.",
                    "\"1\", \"2\" e \"3\" viram 1, 2 e 3.",
                    "A soma é <code>6</code>."],
         "x": "<code>astype(tipo)</code> converte a coluna inteira. Se houver valores inválidos, prefira <code>pd.to_numeric(..., errors=\"coerce\")</code>."},
        {"k": "erro", "pergunta": "O programa deveria mostrar <code>[7.0, 0.0, 9.0]</code>. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nota": [7.0, None, 9.0]})
            df["nota"].fillna(0)
            print(df["nota"].tolist())
         '''),
         "linha": 3, "correcao": 'df["nota"] = df["nota"].fillna(0)', "saida": "[7.0, 0.0, 9.0]",
         "passos": ["Na linha 3, <code>fillna(0)</code> devolve uma coluna nova, que não é guardada.",
                    "A coluna original continua com o NaN: <code>[7.0, nan, 9.0]</code>.",
                    "Com <code>df[\"nota\"] = df[\"nota\"].fillna(0)</code>, sai <code>[7.0, 0.0, 9.0]</code>."],
         "x": "Quase tudo no pandas devolve um resultado novo, sem mexer no original. Sem guardar de volta na coluna, o preenchimento se perde."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            precos = pd.Series(["12.5", "sem preço", "8"])
            print(pd.to_numeric(precos).mean())
         '''),
         "linha": 3, "correcao": 'print(pd.to_numeric(precos, errors="coerce").mean())', "saida": "10.25",
         "passos": ["Na linha 3, <code>to_numeric</code> não sabe converter \"sem preço\": <code>ValueError</code>.",
                    "Com <code>errors=\"coerce\"</code>, ele vira NaN.",
                    "A média ignora o NaN: (12,5 + 8) / 2 = <code>10.25</code>."],
         "x": "\"sem preço\" não vira número: <code>ValueError</code>. Com <code>errors=\"coerce\"</code>, vira <code>NaN</code>, e a média ignora os ausentes: (12,5 + 8) / 2."},
        {"k": "conceito", "pergunta": "A coluna <code>renda</code> tem 40% de valores ausentes. O que fazer antes de remover ou preencher?",
         "opcoes": ["Entender por que faltam (o ausente pode ter significado) e decidir para essa coluna; às vezes vale criar uma coluna que marca que estava ausente", "Apagar a coluna sempre", "Preencher com 0 sempre", "Remover todas as linhas com ausente, sem olhar"],
         "correta": 0,
         "porques": ["", "A coluna pode ser útil; apagar sempre joga informação fora.", "Renda 0 é diferente de renda não informada.", "Remover 40% das linhas descarta muitos dados e pode enviesar o resto."],
         "passos": ["Investigue por que faltam: quem não informa pode ser um grupo diferente.",
                    "Decida para essa coluna: preencher, remover ou manter.",
                    "Uma coluna extra que marca o ausente preserva esse sinal."],
         "x": "Quem não informa a renda pode ser um grupo diferente dos outros. Remover ou preencher sem pensar pode apagar justamente esse sinal."},
    ],

    # ------------------------------------------------------------------ Matplotlib
    "Matplotlib": [
        {"k": "conceito", "pergunta": "Para mostrar como a perda do modelo cai ao longo das épocas, qual gráfico usar?",
         "opcoes": ["Linha", "Pizza", "Barras", "Histograma"],
         "correta": 0,
         "porques": ["", "Pizza mostra partes de um todo, e não uma evolução.", "Barras comparam categorias; para uma sequência de épocas, a linha mostra melhor a tendência.", "O histograma mostra a distribuição de valores, e não a ordem no tempo."],
         "passos": ["As épocas são uma sequência, como o tempo.",
                    "A linha liga os pontos na ordem e mostra a tendência.",
                    "Dá para ver onde a perda para de cair."],
         "x": "Evolução no tempo (ou nas épocas) pede linha: ela mostra a tendência e o ponto em que a curva para de cair."},
        {"k": "conceito", "pergunta": "Para comparar o total de vendas de 5 lojas, qual gráfico usar?",
         "opcoes": ["Barras", "Linha", "Dispersão", "Histograma"],
         "correta": 0,
         "porques": ["", "Linha sugere uma sequência entre as lojas, que não existe.", "Dispersão relaciona duas variáveis numéricas.", "O histograma mostra a distribuição de uma variável, e não totais por categoria."],
         "passos": ["As lojas são categorias, e cada uma tem um total.",
                    "Uma barra por loja: o comprimento é o total.",
                    "Ordenadas do maior para o menor, a comparação fica imediata."],
         "x": "Comparar categorias pede barras. Ordenar as barras do maior para o menor deixa a leitura ainda mais rápida."},
        {"k": "conceito", "pergunta": "Para ver como as idades dos clientes se distribuem (quantos em cada faixa), qual gráfico usar?",
         "opcoes": ["Histograma", "Linha", "Pizza", "Dispersão"],
         "correta": 0,
         "porques": ["", "Linha mostra evolução, e não quantos caem em cada faixa.", "Pizza com muitas faixas fica ilegível e esconde a forma.", "Dispersão precisa de duas variáveis."],
         "passos": ["O histograma divide as idades em faixas.",
                    "Cada barra conta quantos clientes caem na faixa.",
                    "A forma das barras mostra o centro, a dispersão e a assimetria."],
         "x": "O histograma agrupa os valores em faixas e mostra quantos caem em cada uma: dá para ver o centro, a dispersão e a assimetria."},
        {"k": "conceito", "pergunta": "Para ver se mais horas de estudo andam junto com notas maiores, qual gráfico usar?",
         "opcoes": ["Dispersão (scatter)", "Pizza", "Barras empilhadas", "Histograma"],
         "correta": 0,
         "porques": ["", "Pizza mostra partes de um todo.", "Barras empilhadas comparam composições de categorias.", "O histograma mostra uma variável só."],
         "passos": ["Cada aluno vira um ponto: horas no eixo x e nota no y.",
                    "Se os pontos sobem da esquerda para a direita, as duas andam juntas.",
                    "Pontos longe da nuvem são os casos fora da curva."],
         "x": "Cada aluno vira um ponto (horas, nota). A nuvem mostra se há relação, de que tipo e se há pontos fora da curva."},
        {"k": "conceito", "pergunta": "Qual linha coloca o título no gráfico?",
         "codigo": c('''
            fig, ax = plt.subplots()
            ax.plot(epocas, perda)
         '''),
         "opcoes": ["<code>ax.set_title(\"Perda por época\")</code>", "<code>ax.title = \"Perda por época\"</code>", "<code>fig.plot(\"Perda por época\")</code>", "<code>print(\"Perda por época\")</code>"],
         "correta": 0,
         "porques": ["", "Atribuir a <code>ax.title</code> troca o objeto do título por um texto, sem desenhar nada.", "A figura não tem o método plot.", "O print mostra o texto no terminal, e não no gráfico."],
         "passos": ["Com eixos (<code>ax</code>), os ajustes usam métodos <code>set_</code>.",
                    "<code>ax.set_title(\"...\")</code> põe o título.",
                    "Do mesmo jeito: <code>set_xlabel</code> e <code>set_ylabel</code>."],
         "x": "Com eixos (<code>ax</code>), os métodos começam com <code>set_</code>: <code>set_title</code>, <code>set_xlabel</code>, <code>set_ylabel</code>."},
        {"k": "conceito", "pergunta": "As duas curvas têm <code>label</code>, mas a legenda não aparece. O que falta?",
         "codigo": c('''
            ax.plot(epocas, perda_treino, label="treino")
            ax.plot(epocas, perda_valid, label="validação")
         '''),
         "opcoes": ["<code>ax.legend()</code>", "<code>ax.label()</code>", "<code>plt.colors()</code>", "Nada: a legenda aparece sozinha"],
         "correta": 0,
         "porques": ["", "Os eixos não têm o método label.", "plt não tem colors(), e cor não é legenda.", "O label só dá o nome; a caixa da legenda precisa ser pedida."],
         "passos": ["O <code>label</code> dá um nome a cada curva.",
                    "<code>ax.legend()</code> desenha a caixa com esses nomes.",
                    "Sem ela, os nomes ficam guardados, mas não aparecem."],
         "x": "O <code>label</code> dá o nome de cada curva; é o <code>ax.legend()</code> que desenha a caixa da legenda."},
        {"k": "conceito", "pergunta": "Quantos gráficos esta linha cria, e como acessar cada um?",
         "codigo": "fig, axs = plt.subplots(1, 2, figsize=(10, 4))",
         "opcoes": ["Dois, lado a lado: <code>axs[0]</code> e <code>axs[1]</code>", "Um gráfico com 2 linhas", "Doze gráficos", "Dois, um embaixo do outro: <code>axs[1]</code> e <code>axs[2]</code>"],
         "correta": 0,
         "porques": ["", "São dois gráficos separados, e não um.", "(10, 4) é o tamanho da figura em polegadas, e não a quantidade.", "Com 1 linha e 2 colunas, ficam lado a lado, e os índices começam no 0."],
         "passos": ["<code>subplots(1, 2)</code>: 1 linha e 2 colunas de gráficos.",
                    "<code>axs</code> é a lista com os dois.",
                    "<code>axs[0]</code> é o da esquerda; <code>axs[1]</code>, o da direita."],
         "x": "<code>subplots(linhas, colunas)</code>: 1 linha e 2 colunas. Ótimo para comparar treino e validação lado a lado."},
        {"k": "conceito", "pergunta": "Num gráfico de barras, o eixo vertical começa em 95, e não em 0. Qual é o problema?",
         "opcoes": ["A diferença entre as barras parece muito maior do que é", "Nenhum: fica mais bonito", "As barras somem", "O gráfico fica mais preciso"],
         "correta": 0,
         "porques": ["", "A beleza não compensa a leitura errada.", "As barras aparecem, só cortadas na base.", "Nada fica mais preciso: as proporções ficam distorcidas."],
         "passos": ["Em barras, o comprimento é o que se compara.",
                    "Com o eixo em 95, 96 vira 1 de altura e 98 vira 3.",
                    "Uma diferença de 2% parece o triplo."],
         "x": "Em barras, o comprimento é a mensagem. 96 contra 98 parece o triplo se o eixo começa em 95. Em gráficos de linha, cortar o eixo é aceitável."},
        {"k": "conceito", "pergunta": "O que esta linha faz?",
         "codigo": 'fig.savefig("curva.png", dpi=150, bbox_inches="tight")',
         "opcoes": ["Salva a figura num arquivo PNG, com boa resolução e sem cortar os rótulos", "Mostra a figura na tela", "Apaga a figura", "Envia a figura por e-mail"],
         "correta": 0,
         "porques": ["", "Para mostrar na tela, use <code>plt.show()</code>.", "savefig não apaga nada.", "O Matplotlib não envia e-mails."],
         "passos": ["<code>savefig(\"curva.png\")</code> grava a figura num arquivo.",
                    "<code>dpi=150</code> define a resolução.",
                    "<code>bbox_inches=\"tight\"</code> evita cortar títulos e rótulos."],
         "x": "<code>dpi</code> controla a resolução e <code>bbox_inches=\"tight\"</code> evita cortar títulos e rótulos nas bordas."},
        {"k": "conceito", "pergunta": "O que o <code>bins</code> controla?",
         "codigo": "ax.hist(idades, bins=10)",
         "opcoes": ["Quantas faixas (barras) o histograma terá", "A cor das barras", "O valor máximo do eixo", "Quantas pessoas entram no gráfico"],
         "correta": 0,
         "porques": ["", "A cor se escolhe com <code>color</code>.", "O eixo se ajusta com <code>set_xlim</code> ou <code>set_ylim</code>.", "Todas as idades entram no gráfico; bins só define as faixas."],
         "passos": ["O histograma divide os valores em faixas.",
                    "<code>bins=10</code> pede 10 faixas.",
                    "Poucas escondem detalhes; muitas deixam o gráfico serrilhado."],
         "x": "Poucas faixas escondem detalhes; faixas demais deixam o gráfico serrilhado. Teste alguns valores."},
    ],

    # ------------------------------------------------------------------ Seaborn
    "Seaborn": [
        {"k": "saida", "pergunta": "Antes do mapa de calor, os números. O que aparece?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"horas": [1, 2, 3, 4], "nota": [5, 6, 7, 8]})
            print(round(df["horas"].corr(df["nota"]), 2))
         '''),
         "opcoes": ["1.0", "0.0", "-1.0", "0.5"],
         "correta": 0,
         "porques": ["", "0 seria ausência de relação linear; aqui é uma reta perfeita.", "-1 seria uma reta descendente; aqui as duas sobem juntas.", "0.5 seria uma relação moderada; os pontos caem numa reta exata."],
         "passos": ["Cada hora a mais vem com 1 ponto a mais de nota.",
                    "Os pontos caem numa reta crescente.",
                    "A correlação é a máxima: <code>1.0</code>."],
         "x": "Os pontos caem numa reta crescente: correlação 1, a máxima. É esse número que cada célula do <code>heatmap</code> mostra."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"tempo_tela": [1, 2, 3, 4], "sono": [8, 7, 6, 5]})
            print(round(df.corr().loc["tempo_tela", "sono"], 2))
         '''),
         "opcoes": ["-1.0", "1.0", "0.0", "-0.5"],
         "correta": 0,
         "porques": ["", "Uma sobe enquanto a outra desce: o sinal é negativo.", "Há uma relação perfeita, e não ausência dela.", "Os pontos caem numa reta exata: a força é máxima, 1."],
         "passos": ["Tempo de tela sobe 1, e o sono cai 1, sempre.",
                    "É uma reta descendente perfeita.",
                    "Correlação <code>-1.0</code>."],
         "x": "Um sobe enquanto o outro desce, em linha reta: correlação -1. O sinal diz a direção; o tamanho, a força da relação linear."},
        {"k": "conceito", "pergunta": "O que o <code>hue=\"especie\"</code> faz?",
         "codigo": 'sns.scatterplot(data=df, x="altura", y="peso", hue="especie")',
         "opcoes": ["Pinta os pontos com uma cor por espécie, separando os grupos", "Filtra só uma espécie", "Ordena os pontos por espécie", "Muda o tamanho dos pontos"],
         "correta": 0,
         "porques": ["", "Nenhum ponto é tirado: todas as espécies aparecem.", "A ordem dos pontos não muda o desenho.", "O tamanho se controla com <code>size</code>."],
         "passos": ["<code>hue</code> liga uma coluna às cores.",
                    "Cada espécie ganha uma cor.",
                    "Dá para ver se os grupos ocupam regiões diferentes."],
         "x": "<code>hue</code> acrescenta uma dimensão com cores. Muitas vezes é nele que aparece o padrão escondido."},
        {"k": "conceito", "pergunta": "Num boxplot, o que a linha dentro da caixa mostra?",
         "opcoes": ["A mediana", "A média", "O valor máximo", "A moda"],
         "correta": 0,
         "porques": ["", "O boxplot mostra a mediana, que resiste a valores extremos.", "O máximo fica na ponta do bigode (ou num ponto solto).", "O boxplot não mostra a moda."],
         "passos": ["A caixa vai do 1º ao 3º quartil: os 50% do meio.",
                    "A linha de dentro é a mediana.",
                    "Pontos soltos fora dos bigodes são possíveis outliers."],
         "x": "A caixa vai do 1º ao 3º quartil (os 50% do meio), a linha é a mediana e os pontos soltos são possíveis outliers."},
        {"k": "conceito", "pergunta": "No mapa de calor, \"sorvetes vendidos\" e \"afogamentos\" têm correlação 0,8. Isso prova que sorvete causa afogamento?",
         "opcoes": ["Não: correlação não é causa. O calor faz os dois subirem", "Sim: 0,8 é forte o bastante", "Sim, se o gráfico for do Seaborn", "Só se fosse 1,0"],
         "correta": 0,
         "porques": ["", "Correlação forte não prova causa.", "A biblioteca do gráfico não muda o que o número quer dizer.", "Nem uma correlação perfeita prova causa."],
         "passos": ["No verão, vende-se mais sorvete.",
                    "No verão, mais gente nada, e há mais afogamentos.",
                    "O calor explica os dois: a correlação não prova causa."],
         "x": "Uma terceira variável (o verão) explica as duas. Causa se investiga com experimento ou com muito cuidado, não com uma correlação."},
        {"k": "conceito", "pergunta": "O que este gráfico mostra?",
         "codigo": 'sns.histplot(df, x="idade", hue="comprou")',
         "opcoes": ["A distribuição das idades, separada entre quem comprou e quem não comprou", "Só as idades de quem comprou", "Uma linha de vendas no tempo", "A correlação entre idade e compra"],
         "correta": 0,
         "porques": ["", "O hue separa por cor; quem não comprou também aparece.", "O histograma mostra distribuição, e não evolução no tempo.", "O gráfico mostra as distribuições, e não um número de correlação."],
         "passos": ["O histograma mostra quantos clientes há em cada faixa de idade.",
                    "<code>hue=\"comprou\"</code> separa por cor: comprou ou não.",
                    "Dá para ver se as idades de um grupo diferem das do outro."],
         "x": "Comparar a distribuição de uma variável entre as classes do alvo é um dos passos mais úteis da exploração."},
        {"k": "conceito", "pergunta": "Para que serve o <code>annot=True</code>?",
         "codigo": "sns.heatmap(df.corr(numeric_only=True), annot=True, vmin=-1, vmax=1)",
         "opcoes": ["Escreve o valor de cada célula no mapa de calor", "Anota a fonte dos dados", "Destaca a diagonal", "Remove as cores"],
         "correta": 0,
         "porques": ["", "A fonte dos dados não é mostrada pelo heatmap.", "Nada destaca a diagonal.", "As cores continuam."],
         "passos": ["Cada célula do heatmap é uma correlação.",
                    "<code>annot=True</code> escreve o número dentro da célula.",
                    "<code>vmin</code> e <code>vmax</code> fixam a escala de -1 a 1."],
         "x": "Com os números escritos, ninguém precisa adivinhar a cor. E <code>vmin=-1, vmax=1</code> fixa a escala, para o 0 ficar no meio."},
        {"k": "conceito", "pergunta": "O que <code>sns.pairplot(df)</code> desenha?",
         "opcoes": ["Dispersões de todos os pares de colunas numéricas, com a distribuição de cada uma na diagonal", "Um único gráfico de barras", "A tabela df formatada", "Um gráfico de pizza por coluna"],
         "correta": 0,
         "porques": ["", "Ele desenha uma grade de gráficos.", "Ele desenha gráficos, e não uma tabela.", "O pairplot não usa pizza."],
         "passos": ["Para cada par de colunas numéricas, uma dispersão.",
                    "Na diagonal, a distribuição de cada coluna.",
                    "Assim se veem várias relações de uma vez."],
         "x": "É um atalho para olhar várias relações de uma vez. Com muitas colunas fica pesado: escolha as mais importantes."},
        {"k": "conceito", "pergunta": "O que <code>sns.countplot(df, x=\"plano\")</code> mostra?",
         "opcoes": ["Quantas linhas há em cada plano (barras de frequência)", "A soma dos valores de cada plano", "A média de cada plano", "A correlação dos planos"],
         "correta": 0,
         "porques": ["", "O countplot conta linhas; para somar, use barplot com estimator=sum.", "A média viria de um barplot.", "Correlação é entre números, e não entre categorias."],
         "passos": ["O countplot conta as linhas de cada categoria.",
                    "Uma barra por plano, com a altura igual à contagem.",
                    "É o value_counts() em forma de gráfico."],
         "x": "É o <code>value_counts()</code> em forma de gráfico. Ótimo para ver categorias raras e classes desbalanceadas."},
        {"k": "conceito", "pergunta": "A correlação entre duas variáveis deu perto de 0. Isso garante que não há relação entre elas?",
         "opcoes": ["Não: a correlação mede só relação em linha reta. Uma relação em U, por exemplo, pode dar perto de 0", "Sim, sempre", "Sim, se houver muitos dados", "Só se as variáveis forem de texto"],
         "correta": 0,
         "porques": ["", "A correlação só mede a relação em linha reta.", "Mais dados não fazem ela pegar relações curvas.", "A correlação nem se calcula com texto."],
         "passos": ["A correlação mede se os pontos seguem uma reta.",
                    "Numa relação em U, a metade que desce anula a que sobe.",
                    "O número fica perto de 0, mas a relação existe: olhe a dispersão."],
         "x": "Por isso se olha o gráfico de dispersão além do número: ele mostra relações curvas que a correlação não pega."},
    ],

    # ------------------------------------------------------------------ EDA
    "Análise exploratória de dados (EDA)": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            y = pd.Series(["não"] * 9 + ["sim"])
            print(y.value_counts(normalize=True).to_dict())
         '''),
         "opcoes": ["{'não': 0.9, 'sim': 0.1}", "{'não': 9, 'sim': 1}", "{'sim': 0.5, 'não': 0.5}", "{'não': 90, 'sim': 10}"],
         "correta": 0,
         "porques": ["", "Com normalize=True, saem proporções, e não contagens.", "As classes não estão equilibradas: 9 contra 1.", "As proporções vão de 0 a 1, e não são porcentagens."],
         "passos": ["São 9 \"não\" e 1 \"sim\": 10 no total.",
                    "<code>normalize=True</code> divide cada contagem pelo total.",
                    "Sai <code>{'não': 0.9, 'sim': 0.1}</code>."],
         "x": "<code>normalize=True</code> mostra a proporção de cada classe. 90% contra 10% é desequilíbrio: isso muda a métrica que você vai usar."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"plano": ["básico", "básico", "premium", "premium"], "cancelou": [1, 1, 0, 1]})
            print(df.groupby("plano")["cancelou"].mean().to_dict())
         '''),
         "opcoes": ["{'básico': 1.0, 'premium': 0.5}", "{'básico': 2, 'premium': 1}", "{'básico': 0.5, 'premium': 1.0}", "{'básico': 0.75, 'premium': 0.75}"],
         "correta": 0,
         "porques": ["", "A média dá a taxa, e não a contagem.", "Está invertido: o básico cancelou todo.", "Essa seria a taxa geral; o groupby calcula por plano."],
         "passos": ["Básico: 1 e 1, média 1.0.",
                    "Premium: 0 e 1, média 0.5.",
                    "Com alvo 0 e 1, a média é a taxa de cancelamento."],
         "x": "Com o alvo em 0 e 1, a média por grupo é a taxa: todo o plano básico cancelou, metade do premium. Sinal de que o plano ajuda a prever o cancelamento."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, None])
            d = s.describe()
            print(d["count"], d["mean"])
         '''),
         "opcoes": ["3.0 20.0", "4.0 15.0", "4.0 20.0", "3.0 15.0"],
         "correta": 0,
         "porques": ["", "O describe não conta o ausente, e a média é só dos 3.", "count ignora o ausente: são 3.", "A média é só dos 3 valores presentes: 60 / 3 = 20."],
         "passos": ["O describe ignora o None.",
                    "count: 3 valores presentes.",
                    "mean: (10 + 20 + 30) / 3 = 20.0."],
         "x": "O <code>describe</code> ignora os ausentes: conta 3 valores e calcula a média só deles. Comparar <code>count</code> com o número de linhas revela quantos faltam."},
        {"k": "saida", "pergunta": "Um \"modelo\" que sempre responde \"não\". Qual a acurácia dele?",
         "codigo": c('''
            y = ["não"] * 95 + ["sim"] * 5
            previsto = ["não"] * 100
            acertos = sum(a == b for a, b in zip(y, previsto))
            print(acertos / len(y))
         '''),
         "opcoes": ["0.95", "0.05", "0.5", "1.0"],
         "correta": 0,
         "porques": ["", "0.05 seria a taxa de erro.", "O modelo acerta todos os não, que são a maioria.", "Ele erra os 5 \"sim\"."],
         "passos": ["O modelo sempre diz \"não\".",
                    "Acerta os 95 \"não\" e erra os 5 \"sim\".",
                    "95 / 100 = <code>0.95</code>."],
         "x": "95% de acerto sem aprender nada. Com classes desequilibradas, a acurácia engana; olhe precisão, recall ou F1 da classe rara."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["A", "B", "A", "C"], "id": [1, 2, 3, 4]})
            print(df.nunique().to_dict())
         '''),
         "opcoes": ["{'cidade': 3, 'id': 4}", "{'cidade': 4, 'id': 4}", "{'cidade': 2, 'id': 4}", "7"],
         "correta": 0,
         "porques": ["", "A cidade A se repete: são 3 distintas.", "São 3 cidades distintas: A, B e C.", "O resultado é por coluna, e não um total."],
         "passos": ["Cidade: A, B, A, C, com 3 valores distintos.",
                    "Id: 1, 2, 3, 4, com 4 distintos.",
                    "Sai <code>{'cidade': 3, 'id': 4}</code>."],
         "x": "<code>nunique</code> conta os valores distintos de cada coluna. Uma coluna com um valor diferente por linha (como o id) não ajuda a prever nada."},
        {"k": "lacuna", "pergunta": "Complete para ver as proporções em vez das contagens.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["a", "a", "b", "a"])
            print(s.value_counts(____=True).to_dict())
         '''),
         "opcoes": ["normalize", "percent", "sort", "dropna"], "correta": 0, "saida": "{'a': 0.75, 'b': 0.25}",
         "porques": ["", "value_counts não tem o argumento percent: TypeError.", "<code>sort</code> só ordena; continua contando.", "<code>dropna</code> trata os ausentes; continua contando."],
         "passos": ["São 3 \"a\" e 1 \"b\": 4 no total.",
                    "<code>normalize=True</code> divide pelo total.",
                    "Sai <code>{'a': 0.75, 'b': 0.25}</code>."],
         "x": "<code>value_counts(normalize=True)</code> divide cada contagem pelo total. É o jeito rápido de ver o equilíbrio das classes."},
        {"k": "lacuna", "pergunta": "A tabela tem uma coluna de texto. Complete para calcular a correlação só entre as colunas numéricas.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": [1, 2, 3], "y": [2, 4, 6], "nome": ["a", "b", "c"]})
            print(df.corr(____=True).loc["x", "y"])
         '''),
         "opcoes": ["numeric_only", "skipna", "dropna", "method"], "correta": 0, "saida": "1.0",
         "porques": ["", "corr não tem o argumento skipna: TypeError.", "corr não tem o argumento dropna: TypeError.", "<code>method</code> espera um nome, como \"pearson\", e não True: ValueError."],
         "passos": ["A coluna nome é texto e não tem correlação.",
                    "<code>numeric_only=True</code> usa só x e y.",
                    "y é sempre 2x: correlação <code>1.0</code>."],
         "x": "Sem <code>numeric_only=True</code>, o pandas tenta correlacionar a coluna de texto e dá erro."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": ["25", "31", "40"]})
            print(df["idade"].mean())
         '''),
         "linha": 2, "correcao": 'df = pd.DataFrame({"idade": [25, 31, 40]})', "saida": "32.0",
         "passos": ["Na linha 2, as idades estão entre aspas: são textos.",
                    "Texto não tem média: <code>TypeError</code>.",
                    "Com números, a média é (25 + 31 + 40) / 3 = <code>32.0</code>."],
         "x": "Números guardados como texto não têm média: <code>TypeError</code>. Na EDA, conferir os tipos (<code>df.dtypes</code>) é dos primeiros passos."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"genero": ["f", "m", "f"], "comprou": [1, 0, 1]})
            print(df.groupby("sexo")["comprou"].mean().to_dict())
         '''),
         "linha": 3, "correcao": 'print(df.groupby("genero")["comprou"].mean().to_dict())', "saida": "{'f': 1.0, 'm': 0.0}",
         "passos": ["Na linha 3, o groupby usa a coluna <code>sexo</code>.",
                    "A tabela tem <code>genero</code>, e não sexo: <code>KeyError</code>.",
                    "Com <code>groupby(\"genero\")</code>, sai <code>{'f': 1.0, 'm': 0.0}</code>."],
         "x": "A coluna <code>sexo</code> não existe: <code>KeyError</code>. O groupby precisa de uma coluna que esteja na tabela."},
        {"k": "conceito", "pergunta": "Na EDA, você olhou o dataset inteiro, inclusive o conjunto de teste, e usou um padrão que viu lá para montar o modelo. Qual é o risco?",
         "opcoes": ["Vazamento: o teste deixa de ser uma prova honesta, e a nota do modelo fica otimista demais", "Nenhum: mais dados, melhor", "O modelo fica mais lento", "O teste fica maior"],
         "correta": 0,
         "porques": ["", "Usar o teste para decidir o modelo é vazamento.", "A velocidade do modelo não muda.", "O tamanho do teste não muda."],
         "passos": ["O teste deve simular dados que o modelo nunca viu.",
                    "Usar um padrão dele na montagem é espiar a prova.",
                    "A nota no teste fica otimista e não vale para dados novos."],
         "x": "Separe o teste antes de explorar e só olhe para ele no fim. Ele simula dados que o modelo nunca viu."},
    ],

    # ------------------------------------------------------------------ Jupyter
    "Jupyter Notebook e Google Colab": [
        {"k": "saida", "pergunta": "Num notebook, a célula 2 foi executada duas vezes antes da 3. O código abaixo reproduz essa ordem. O que a célula 3 mostra?",
         "codigo": c('''
            # Célula 1
            x = 10
            # Célula 2 (rodada duas vezes seguidas)
            x = x + 5
            x = x + 5
            # Célula 3
            print(x)
         '''),
         "opcoes": ["20", "15", "10", "25"],
         "correta": 0,
         "porques": ["", "15 seria a célula 2 rodada uma vez só.", "A célula 2 mudou o x duas vezes.", "Foram duas somas de 5, e não três."],
         "passos": ["Célula 1: x = 10.",
                    "Célula 2, duas vezes: 15 e depois 20.",
                    "Célula 3 mostra <code>20</code>."],
         "x": "O kernel guarda o estado: cada execução da célula 2 soma mais 5. O resultado depende da ordem e de quantas vezes cada célula rodou, não da posição dela na página."},
        {"k": "saida", "pergunta": "Kernel recém-reiniciado: você roda as células de cima para baixo. O que acontece?",
         "codigo": c('''
            # Célula 1
            print(total)
            # Célula 2
            total = 42
         '''),
         "opcoes": ["NameError", "42", "0", "None"],
         "correta": 0,
         "porques": ["", "A célula 2, que cria o total, ainda não rodou.", "Nada cria total com 0.", "A variável não existe; não é None."],
         "passos": ["Reiniciar o kernel apaga todas as variáveis.",
                    "A célula 1 tenta mostrar <code>total</code> antes de a célula 2 criá-lo.",
                    "Resultado: <code>NameError</code>."],
         "x": "Antes de reiniciar, talvez funcionasse, porque <code>total</code> ainda estava na memória. Reiniciar e rodar tudo em ordem revela esse tipo de dependência escondida."},
        {"k": "conceito", "pergunta": "Você apagou a célula que criava o <code>df</code>, mas as outras células continuam funcionando. Por quê?",
         "opcoes": ["O kernel ainda guarda o <code>df</code> na memória; ao reiniciar, o notebook vai quebrar", "O Jupyter recriou a célula sozinho", "O <code>df</code> foi salvo num arquivo", "Células apagadas continuam rodando"],
         "correta": 0,
         "porques": ["", "O Jupyter não recria células apagadas.", "Nada salvou o df em arquivo.", "Uma célula apagada não roda mais."],
         "passos": ["A célula criou o df na memória do kernel.",
                    "Apagar a célula não apaga o df da memória.",
                    "Ao reiniciar o kernel, o df some, e as outras células quebram."],
         "x": "Apagar uma célula não apaga o que ela já criou. Esse estado escondido é a maior fonte de notebooks que não funcionam com outras pessoas."},
        {"k": "conceito", "pergunta": "Antes de compartilhar um notebook, qual teste fazer?",
         "opcoes": ["Reiniciar o kernel e executar tudo, de cima a baixo", "Salvar duas vezes", "Apagar as saídas", "Rodar só a última célula"],
         "correta": 0,
         "porques": ["", "Salvar de novo não testa nada.", "Apagar as saídas não testa se o código roda.", "A última célula pode depender de outras que não rodam mais."],
         "passos": ["Reinicie o kernel: a memória fica zerada.",
                    "Rode todas as células de cima para baixo.",
                    "Se funcionar sem erro, outra pessoa consegue reproduzir."],
         "x": "Se rodar do zero, em ordem, sem erro, qualquer pessoa consegue reproduzir. No menu: <i>Restart &amp; Run All</i>."},
        {"k": "conceito", "pergunta": "Numa célula, o que o <code>!</code> faz?",
         "codigo": "!pip install scikit-learn",
         "opcoes": ["Roda o comando no terminal da máquina do notebook", "Marca a célula como importante", "Comenta a linha", "Executa a célula duas vezes"],
         "correta": 0,
         "porques": ["", "O <code>!</code> não marca nada; ele roda um comando.", "Comentário é com <code>#</code>.", "O <code>!</code> roda a linha no terminal, uma vez."],
         "passos": ["A linha que começa com <code>!</code> vai para o terminal.",
                    "Aqui, ela instala o scikit-learn.",
                    "No Jupyter local, <code>%pip</code> garante o mesmo Python do kernel."],
         "x": "Com <code>!</code>, a linha vai para o terminal (instalar pacotes, listar arquivos). No Jupyter local, <code>%pip install</code> garante que o pacote vá para o mesmo Python do kernel."},
        {"k": "conceito", "pergunta": "O que <code>%timeit</code> faz?",
         "codigo": "%timeit sum(range(1000))",
         "opcoes": ["Mede quanto tempo o código leva, repetindo várias vezes", "Agenda a célula para rodar depois", "Limita o tempo da célula", "Mostra a hora atual"],
         "correta": 0,
         "porques": ["", "O timeit roda o código agora.", "Ele não impõe limite: mede.", "Ele mede a duração, e não mostra a hora."],
         "passos": ["<code>%timeit</code> roda o código muitas vezes.",
                    "Ele calcula o tempo médio de cada execução.",
                    "Serve para comparar versões, como laço contra vetorizado."],
         "x": "Os comandos com <code>%</code> são \"mágicos\" do Jupyter. <code>%timeit</code> é ótimo para comparar, por exemplo, um laço contra a versão vetorizada."},
        {"k": "conceito", "pergunta": "Como ligar a GPU no Google Colab?",
         "opcoes": ["No menu Ambiente de execução → Alterar o tipo de ambiente de execução → escolher uma GPU", "Instalando a GPU com pip", "Comprando uma placa de vídeo", "Ela já fica sempre ligada"],
         "correta": 0,
         "porques": ["", "GPU é hardware: não se instala com pip.", "O Colab já oferece GPUs na nuvem.", "Por padrão, o Colab usa só a CPU."],
         "passos": ["Menu Ambiente de execução → Alterar o tipo de ambiente.",
                    "Escolha uma GPU.",
                    "No código, confira com <code>torch.cuda.is_available()</code>."],
         "x": "Depois, confira no código (com PyTorch, <code>torch.cuda.is_available()</code>). Sem trocar o ambiente, tudo roda na CPU."},
        {"k": "conceito", "pergunta": "No Colab, quando somem os arquivos que você enviou para a sessão?",
         "opcoes": ["Quando a sessão termina (por tempo ou ao desconectar); guarde no Google Drive o que quiser manter", "Nunca", "Quando você fecha a aba do navegador por 1 minuto", "Só quando você apaga à mão"],
         "correta": 0,
         "porques": ["", "A máquina do Colab é temporária: os arquivos somem.", "Fechar a aba por pouco tempo não encerra a sessão na hora.", "Eles somem sozinhos quando a sessão termina."],
         "passos": ["Cada sessão do Colab roda numa máquina temporária.",
                    "Quando a sessão termina, a máquina e os arquivos somem.",
                    "Guarde no Google Drive o que quiser manter."],
         "x": "A máquina do Colab é temporária. Monte o Drive ou baixe os resultados importantes antes de sair."},
        {"k": "conceito", "pergunta": "Por que <code>df.head()</code> aparece formatado como tabela, mesmo sem <code>print</code>?",
         "opcoes": ["O notebook mostra sozinho o valor da última linha de cada célula", "O pandas sempre imprime tudo", "Porque <code>head</code> tem um print escondido", "Só funciona no Colab"],
         "correta": 0,
         "porques": ["", "O pandas não imprime nada sozinho.", "O head só devolve as linhas.", "O Jupyter faz o mesmo."],
         "passos": ["O notebook mostra o valor da última linha de cada célula.",
                    "<code>df.head()</code> devolve um DataFrame.",
                    "O notebook o mostra formatado como tabela."],
         "x": "Por isso, quando a última linha é uma atribuição (<code>x = ...</code>), nada aparece. E num script .py, sem print, nada é mostrado."},
        {"k": "conceito", "pergunta": "Para que servem as células de texto (Markdown) num notebook?",
         "opcoes": ["Explicar o raciocínio entre os códigos: títulos, hipóteses, conclusões", "Guardar senhas", "Acelerar o código", "Substituir os comentários de código"],
         "correta": 0,
         "porques": ["", "Senhas nunca vão num notebook.", "Texto não muda a velocidade do código.", "Os comentários continuam úteis dentro do código."],
         "passos": ["As células de texto aceitam títulos, listas e fórmulas.",
                    "Elas explicam a pergunta, o que foi feito e o que se descobriu.",
                    "O notebook passa a se ler como um relatório."],
         "x": "Um bom notebook se lê como um relatório: pergunta, o que foi feito, o que se descobriu. Código sozinho não conta a história."},
    ],

    # ------------------------------------------------------------------ SQL
    "SQL: SELECT, WHERE, JOIN, GROUP BY": [
        {"k": "saida", "pergunta": "O banco tem as vendas (A, 10), (B, 5), (A, 30) e (C, 20). O que aparece?",
         "codigo": c(_VENDAS + '''
            print(con.execute("SELECT valor FROM vendas WHERE loja = 'A'").fetchall())
         '''),
         "opcoes": ["[(10,), (30,)]", "[10, 30]", "[('A', 10), ('A', 30)]", "[(40,)]"],
         "correta": 0,
         "porques": ["", "O fetchall devolve tuplas, mesmo com uma coluna só.", "O SELECT pede só a coluna valor, sem a loja.", "Não há SUM: cada linha vem separada."],
         "passos": ["<code>WHERE loja = 'A'</code> fica com as linhas da loja A: 10 e 30.",
                    "O SELECT pede só a coluna valor.",
                    "O fetchall devolve uma tupla por linha: <code>[(10,), (30,)]</code>."],
         "x": "<code>WHERE</code> filtra as linhas antes de tudo. O <code>fetchall()</code> devolve uma lista de tuplas, uma por linha (aqui, com uma coluna só)."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            sql = "SELECT loja, SUM(valor) FROM vendas GROUP BY loja ORDER BY loja"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A', 40), ('B', 5), ('C', 20)]", "[('A', 10), ('B', 5), ('A', 30), ('C', 20)]", "[(65,)]", "[('A', 20.0), ('B', 5.0), ('C', 20.0)]"],
         "correta": 0,
         "porques": ["", "O GROUP BY junta as linhas da mesma loja.", "O GROUP BY dá uma linha por loja, e não o total geral.", "SUM soma; a média viria do AVG."],
         "passos": ["O GROUP BY separa as linhas por loja: A (10 e 30), B (5) e C (20).",
                    "O SUM soma cada grupo: A = 40, B = 5 e C = 20.",
                    "Ordenado por loja: <code>[('A', 40), ('B', 5), ('C', 20)]</code>."],
         "x": "<code>GROUP BY</code> junta as linhas de cada loja e a agregação (<code>SUM</code>) resume cada grupo. É o <code>groupby</code> do pandas, em SQL."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            sql = "SELECT loja FROM vendas GROUP BY loja HAVING SUM(valor) > 15 ORDER BY loja"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A',), ('C',)]", "[('A',), ('A',), ('C',)]", "[('A',)]", "[('B',)]"],
         "correta": 0,
         "porques": ["", "O GROUP BY dá uma linha por loja: A aparece uma vez.", "A soma de C é 20, que passa de 15.", "B tem soma 5: é a única que fica de fora."],
         "passos": ["Somas por loja: A = 40, B = 5 e C = 20.",
                    "O HAVING fica com as somas acima de 15: A e C.",
                    "Sai <code>[('A',), ('C',)]</code>."],
         "x": "<code>HAVING</code> filtra os grupos depois de agregar: só ficam as lojas cuja soma passa de 15 (A com 40, C com 20)."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE clientes (id INT, nome TEXT)")
            con.execute("CREATE TABLE pedidos (cliente_id INT, total INT)")
            con.executemany("INSERT INTO clientes VALUES (?, ?)", [(1, "Ana"), (2, "Bia")])
            con.execute("INSERT INTO pedidos VALUES (1, 50)")
            sql = "SELECT c.nome, p.total FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id ORDER BY c.id"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('Ana', 50), ('Bia', None)]", "[('Ana', 50)]", "[('Ana', 50), ('Bia', 0)]", "[('Bia', None)]"],
         "correta": 0,
         "porques": ["", "O LEFT JOIN mantém a Bia, mesmo sem pedido.", "Sem pedido, o total vem NULL (None), e não 0.", "A Ana tem pedido e também aparece."],
         "passos": ["O LEFT JOIN mantém todos os clientes: Ana e Bia.",
                    "A Ana casa com o pedido de 50.",
                    "A Bia não tem pedido: total <code>None</code>."],
         "x": "<code>LEFT JOIN</code> mantém todos os clientes, mesmo sem pedido. Onde não há par, as colunas da outra tabela vêm vazias (<code>None</code>, o NULL do SQL)."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            print(con.execute("SELECT loja, valor FROM vendas ORDER BY valor DESC LIMIT 2").fetchall())
         '''),
         "opcoes": ["[('A', 30), ('C', 20)]", "[('A', 10), ('B', 5)]", "[('B', 5), ('A', 10)]", "[('A', 30), ('A', 10)]"],
         "correta": 0,
         "porques": ["", "Esses são os dois primeiros inseridos, e não os maiores.", "Essa seria a ordem crescente (ASC).", "O 10 não está entre os dois maiores: o C tem 20."],
         "passos": ["<code>ORDER BY valor DESC</code>: 30, 20, 10 e 5.",
                    "<code>LIMIT 2</code> fica com os dois primeiros.",
                    "Sai <code>[('A', 30), ('C', 20)]</code>."],
         "x": "<code>ORDER BY valor DESC</code> ordena do maior para o menor, e <code>LIMIT 2</code> fica com os dois primeiros: o \"top 2\"."},
        {"k": "lacuna", "pergunta": "Complete para listar as lojas das vendas acima de 15.",
         "codigo": c(_VENDAS + '''
            print(con.execute("SELECT loja FROM vendas ____ valor > 15 ORDER BY loja").fetchall())
         '''),
         "opcoes": ["WHERE", "HAVING", "IF", "FILTER"], "correta": 0, "saida": "[('A',), ('C',)]",
         "porques": ["", "HAVING sem GROUP BY dá erro no SQLite: OperationalError.", "IF não é uma cláusula do SELECT: OperationalError.", "FILTER não é uma cláusula do SELECT: OperationalError."],
         "passos": ["<code>WHERE valor &gt; 15</code> filtra linha a linha.",
                    "Passam as vendas (A, 30) e (C, 20).",
                    "Ordenado: <code>[('A',), ('C',)]</code>."],
         "x": "<code>WHERE</code> filtra linhas; <code>HAVING</code> filtra grupos depois de um <code>GROUP BY</code>. Aqui não há grupos: é linha a linha."},
        {"k": "lacuna", "pergunta": "Complete para passar a loja como parâmetro (o jeito seguro).",
         "codigo": c(_VENDAS + '''
            loja = "B"
            print(con.execute("SELECT valor FROM vendas WHERE loja = ____", (loja,)).fetchall())
         '''),
         "opcoes": ["?", "loja", "'loja'", "{loja}"], "correta": 0, "saida": "[(5,)]",
         "porques": ["", "Sem o ?, o SQL procura a coluna loja, e o valor passado sobra: ProgrammingError.", "<code>'loja'</code> é o texto literal loja, e o valor passado sobra: ProgrammingError.", "Chaves não são do SQL: OperationalError."],
         "passos": ["O <code>?</code> marca o lugar do valor.",
                    "O valor vai separado, na tupla <code>(loja,)</code>.",
                    "A loja B tem a venda de 5: <code>[(5,)]</code>."],
         "x": "O <code>?</code> marca o lugar do valor, que vai separado, na tupla. O banco nunca confunde esse valor com comando SQL: é o que impede a SQL injection."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE vendas (loja TEXT, valor INT)")
            con.executemany("INSERT INTO vendas VALUES (?, ?)", [("A", 10), ("A", 30)])
            print(con.execute("SELECT loja, SUM(valor) FROM vendas GROUP loja").fetchall())
         '''),
         "linha": 5, "correcao": 'print(con.execute("SELECT loja, SUM(valor) FROM vendas GROUP BY loja").fetchall())', "saida": "[('A', 40)]",
         "passos": ["Na linha 5, o SQL tem <code>GROUP loja</code>, sem o BY.",
                    "Isso é erro de sintaxe: <code>OperationalError</code>.",
                    "Com <code>GROUP BY loja</code>, sai <code>[('A', 40)]</code>."],
         "x": "A cláusula é <code>GROUP BY</code>, com o BY. Sem ele, o banco acusa erro de sintaxe: <code>OperationalError</code>."},
        {"k": "erro", "pergunta": "A busca quebra com nomes que têm apóstrofo. Em qual linha está o erro?",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE clientes (nome TEXT)")
            con.execute("INSERT INTO clientes VALUES (?)", ("D'Ávila",))
            nome = "D'Ávila"
            print(con.execute("SELECT COUNT(*) FROM clientes WHERE nome = '" + nome + "'").fetchall())
         '''),
         "linha": 6, "correcao": 'print(con.execute("SELECT COUNT(*) FROM clientes WHERE nome = ?", (nome,)).fetchall())', "saida": "[(1,)]",
         "passos": ["Na linha 6, o SQL é montado juntando o nome no texto.",
                    "O apóstrofo de D'Ávila fecha as aspas no meio: <code>OperationalError</code>.",
                    "Com <code>?</code> e o nome numa tupla, sai <code>[(1,)]</code>."],
         "x": "Montar o SQL juntando textos deixa o apóstrofo do nome fechar as aspas no meio: <code>OperationalError</code>. Pior: alguém mal-intencionado poderia injetar comandos. Use parâmetros."},
        {"k": "conceito", "pergunta": "Em que ordem o banco \"pensa\" uma consulta com WHERE, GROUP BY e HAVING?",
         "opcoes": ["FROM → WHERE (filtra linhas) → GROUP BY → HAVING (filtra grupos) → SELECT → ORDER BY", "SELECT → FROM → WHERE → ORDER BY → GROUP BY", "Na ordem em que está escrito", "HAVING → WHERE → GROUP BY → FROM"],
         "correta": 0,
         "porques": ["", "O SELECT é avaliado depois do agrupamento, e o GROUP BY vem antes do ORDER BY.", "A ordem escrita (SELECT primeiro) não é a ordem de execução.", "O FROM vem primeiro: é preciso ter as linhas antes de filtrar."],
         "passos": ["FROM escolhe a tabela, e WHERE filtra as linhas.",
                    "GROUP BY forma os grupos, e HAVING filtra os grupos.",
                    "SELECT escolhe as colunas, e ORDER BY ordena no fim."],
         "x": "Por isso o <code>WHERE</code> não enxerga somas (elas ainda não existem) e o filtro de agregação vai no <code>HAVING</code>."},
    ],

    # ------------------------------------------------------------------ Ler arquivos
    "Ler CSV, Excel e JSON": [
        {"k": "saida", "pergunta": "Um CSV brasileiro: separado por ponto e vírgula, com vírgula decimal. O que aparece?",
         "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("produto;preco\\ncafé;12,50\\npão;0,80\\n")
            df = pd.read_csv(csv, sep=";", decimal=",")
            print(df["preco"].sum())
         '''),
         "opcoes": ["13.3", "12,500,80", "1330", "TypeError"],
         "correta": 0,
         "porques": ["", "Com decimal=\",\", os preços são números, e a soma não junta textos.", "12,50 vira 12.5, e não 1250.", "Os preços são números: a soma funciona."],
         "passos": ["<code>sep=\";\"</code> separa produto e preço.",
                    "<code>decimal=\",\"</code> lê 12,50 como 12.5 e 0,80 como 0.8.",
                    "12.5 + 0.8 = <code>13.3</code>."],
         "x": "<code>sep=\";\"</code> separa as colunas e <code>decimal=\",\"</code> lê 12,50 como 12.5. Sem os dois, os preços viram texto."},
        {"k": "saida", "pergunta": "O mesmo tipo de arquivo, mas lido sem ajustar o separador. O que aparece?",
         "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("produto;preco\\ncafé;12,50\\n")
            df = pd.read_csv(csv)
            print(df.shape, df.columns.tolist())
         '''),
         "opcoes": ["(1, 1) ['produto;preco']", "(1, 2) ['produto', 'preco']", "(2, 2) ['produto', 'preco']", "ValueError"],
         "correta": 0,
         "porques": ["", "Sem <code>sep=\";\"</code>, o ; não separa colunas.", "Só há uma linha de dados, e o ; não separa colunas.", "O pandas lê sem erro; só separa errado."],
         "passos": ["O separador padrão é a vírgula.",
                    "O cabeçalho <code>produto;preco</code> vira uma coluna só.",
                    "A vírgula do 12,50 parte a linha em dois: \"café;12\" vira o índice, e o \"50\" fica na única coluna: (1, 1)."],
         "x": "Com o separador padrão (vírgula), o cabeçalho inteiro vira uma coluna só, e a vírgula do preço vira um separador. Sinal de alerta: uma coluna com <code>;</code> no nome."},
        {"k": "saida", "pergunta": "Um dataset de perguntas e respostas para LLM, no formato JSONL (um objeto por linha). O que aparece?",
         "codigo": c('''
            import io
            import pandas as pd
            dados = io.StringIO('{"pergunta": "oi?", "resposta": "olá"}\\n{"pergunta": "2+2?", "resposta": "4"}\\n')
            df = pd.read_json(dados, lines=True)
            print(df.shape)
         '''),
         "opcoes": ["(2, 2)", "(1, 4)", "(4, 1)", "(2, 1)"],
         "correta": 0,
         "porques": ["", "Cada linha do JSONL é um registro, e não uma coluna.", "As chaves viram colunas: 2, e não 1.", "Cada objeto tem duas chaves: pergunta e resposta."],
         "passos": ["<code>lines=True</code> lê cada linha como um registro.",
                    "São 2 linhas, cada uma com pergunta e resposta.",
                    "shape <code>(2, 2)</code>."],
         "x": "<code>lines=True</code> lê cada linha como um registro. JSONL é o formato mais comum de datasets para treinar e avaliar LLMs."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nome": ["Ana"], "nota": [9]})
            print(df.to_csv(index=False))
         '''),
         "opcoes": ["nome,nota\nAna,9", ",nome,nota\n0,Ana,9", "nome;nota\nAna;9", "Ana,9"],
         "correta": 0,
         "porques": ["", "Com <code>index=False</code>, o índice não vai para o arquivo.", "O separador padrão do to_csv é a vírgula.", "O cabeçalho também é gravado."],
         "passos": ["O to_csv grava o cabeçalho: <code>nome,nota</code>.",
                    "Depois a linha: <code>Ana,9</code>.",
                    "<code>index=False</code> deixa o índice de fora."],
         "x": "Com <code>index=False</code>, o índice (0, 1, 2…) não vira uma coluna extra sem nome no arquivo."},
        {"k": "saida", "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("data,valor\\n2025-01-31,10\\n2025-02-01,20\\n")
            df = pd.read_csv(csv, parse_dates=["data"])
            print(df["data"].dt.month.tolist())
         '''),
         "opcoes": ["[1, 2]", "[31, 1]", "['01', '02']", "AttributeError"],
         "correta": 0,
         "porques": ["", "31 e 1 são os dias; o código pede o mês.", "<code>.dt.month</code> devolve números, e não textos.", "Com parse_dates, a coluna é de datas, e o .dt funciona."],
         "passos": ["<code>parse_dates</code> converte a coluna em datas.",
                    "<code>.dt.month</code> pega o mês de cada uma.",
                    "Janeiro e fevereiro: <code>[1, 2]</code>."],
         "x": "<code>parse_dates</code> converte a coluna em datas de verdade, e aí o <code>.dt</code> dá acesso ao mês, ao dia, ao dia da semana…"},
        {"k": "lacuna", "pergunta": "Complete para ler o arquivo separado por ponto e vírgula.",
         "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("a;b\\n1;2\\n")
            df = pd.read_csv(csv, ____=";")
            print(df.columns.tolist())
         '''),
         "opcoes": ["sep", "decimal", "delimitador", "split"], "correta": 0, "saida": "['a', 'b']",
         "porques": ["", "<code>decimal</code> é o separador das casas decimais: as colunas não são separadas.", "read_csv não tem o argumento delimitador (em inglês, é delimiter): TypeError.", "read_csv não tem o argumento split: TypeError."],
         "passos": ["<code>sep=\";\"</code> diz que as colunas são separadas por ponto e vírgula.",
                    "O cabeçalho <code>a;b</code> vira duas colunas.",
                    "Sai <code>['a', 'b']</code>."],
         "x": "<code>sep</code> é o separador de colunas. Arquivos brasileiros costumam usar <code>;</code>, porque a vírgula já é o separador decimal."},
        {"k": "lacuna", "pergunta": "Complete para ler só as colunas nome e idade.",
         "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("id,nome,idade,cidade\\n1,Ana,30,Recife\\n")
            df = pd.read_csv(csv, ____=["nome", "idade"])
            print(df.shape)
         '''),
         "opcoes": ["usecols", "columns", "names", "dtype"], "correta": 0, "saida": "(1, 2)",
         "porques": ["", "read_csv não tem o argumento columns: TypeError.", "<code>names</code> renomeia as colunas, e o cabeçalho vira uma linha de dados.", "<code>dtype</code> define tipos, e não escolhe colunas."],
         "passos": ["<code>usecols</code> lê só as colunas pedidas.",
                    "Ficam nome e idade.",
                    "Uma linha de dados: <code>(1, 2)</code>."],
         "x": "<code>usecols</code> lê só as colunas pedidas: economiza memória em arquivos grandes. <code>names</code> serve para dar nomes às colunas, não para escolhê-las."},
        {"k": "erro", "pergunta": "A soma dos valores deveria dar <code>4.0</code>. Em qual linha está o erro?",
         "codigo": c('''
            import io
            import pandas as pd
            csv = io.StringIO("item;valor\\nA;1,5\\nB;2,5\\n")
            df = pd.read_csv(csv, sep=";")
            print(df["valor"].sum())
         '''),
         "linha": 4, "correcao": 'df = pd.read_csv(csv, sep=";", decimal=",")', "saida": "4.0",
         "passos": ["Na linha 4, falta <code>decimal=\",\"</code>.",
                    "Os valores ficam como textos \"1,5\" e \"2,5\", e a soma os junta: <code>1,52,5</code>.",
                    "Com <code>decimal=\",\"</code>, a soma é 1.5 + 2.5 = <code>4.0</code>."],
         "x": "Sem <code>decimal=\",\"</code>, \"1,5\" é lido como texto, e a \"soma\" vira outra coisa. Depois de ler, confira os tipos com <code>df.dtypes</code>."},
        {"k": "erro", "codigo": c('''
            import io
            import pandas as pd
            dados = io.StringIO('{"texto": "a"}\\n{"texto": "b"}\\n')
            df = pd.read_json(dados)
            print(len(df))
         '''),
         "linha": 4, "correcao": "df = pd.read_json(dados, lines=True)", "saida": "2",
         "passos": ["Na linha 4, o read_json espera um único JSON.",
                    "Depois do primeiro objeto, sobram dados: <code>ValueError</code>.",
                    "Com <code>lines=True</code>, cada linha é um registro: <code>2</code>."],
         "x": "Sem <code>lines=True</code>, o pandas espera um único JSON e reclama do resto: <code>ValueError</code> (dados sobrando depois do primeiro objeto)."},
        {"k": "conceito", "pergunta": "Para ler uma planilha .xlsx com o pandas, o que você usa?",
         "opcoes": ["<code>pd.read_excel</code>, com o pacote <code>openpyxl</code> instalado; <code>sheet_name</code> escolhe a aba", "<code>pd.read_csv</code>, que lê qualquer planilha", "<code>open()</code> e <code>split</code>", "Não dá para ler Excel com Python"],
         "correta": 0,
         "porques": ["", "read_csv lê texto separado por vírgulas; o .xlsx é um arquivo compactado.", "O .xlsx não é texto puro: o split não entende o formato.", "O pandas lê Excel com o read_excel."],
         "passos": ["<code>pd.read_excel(\"arquivo.xlsx\")</code> lê a planilha.",
                    "Por baixo, ele usa o pacote openpyxl.",
                    "<code>sheet_name</code> escolhe a aba."],
         "x": "O pandas usa o <code>openpyxl</code> por baixo para arquivos .xlsx. <code>sheet_name=None</code> lê todas as abas de uma vez, num dicionário."},
    ],

    # ------------------------------------------------------------------ Broadcasting
    "Broadcasting": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            A = np.ones((3, 1))
            b = np.array([10, 20, 30, 40])
            print((A + b).shape)
         '''),
         "opcoes": ["(3, 4)", "(3, 1)", "(4,)", "ValueError"],
         "correta": 0,
         "porques": ["", "O 1 de A estica para 4: o resultado cresce.", "b ganha a dimensão 3: o resultado tem 2 dimensões.", "1 com 4 é compatível: o 1 estica."],
         "passos": ["Formatos: A (3, 1) e b (4,).",
                    "Da direita: 1 com 4, e o 1 estica para 4.",
                    "Depois, 3 com nada: b ganha o 3. Resultado <code>(3, 4)</code>."],
         "x": "Compare da direita para a esquerda: 1 com 4 (o 1 estica para 4) e 3 com \"nada\" (o b ganha a dimensão 3). Resultado: (3, 4)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            M = np.array([[1, 2], [3, 4]])
            print(M + np.array([10, 100]))
         '''),
         "opcoes": ["[[ 11 102]\n [ 13 104]]", "[[ 11  12]\n [103 104]]", "[[11 2]\n [3 104]]", "ValueError"],
         "correta": 0,
         "porques": ["", "O vetor se alinha com as colunas, e não com as linhas.", "Todos os elementos recebem uma soma.", "(2, 2) com (2,) é compatível: não há erro."],
         "passos": ["O vetor (2,) se alinha com as colunas.",
                    "Coluna 1 + 10; coluna 2 + 100.",
                    "Linha 1: 11 e 102; linha 2: 13 e 104."],
         "x": "Um vetor de formato (2,) se alinha com as colunas: cada linha da matriz recebe 10 na primeira coluna e 100 na segunda."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            M = np.array([[1, 2], [3, 4]])
            v = np.array([10, 100])
            print(M + v[:, np.newaxis])
         '''),
         "opcoes": ["[[ 11  12]\n [103 104]]", "[[ 11 102]\n [ 13 104]]", "[[ 11 102]\n [103 104]]", "ValueError"],
         "correta": 0,
         "porques": ["", "Agora o vetor é coluna: soma por linha, e não por coluna.", "Cada linha recebe o mesmo valor nas duas colunas.", "(2, 2) com (2, 1) é compatível."],
         "passos": ["<code>v[:, np.newaxis]</code> vira a coluna (2, 1): [[10], [100]].",
                    "A linha 1 recebe 10; a linha 2, 100.",
                    "Sai [[11 12] [103 104]]."],
         "x": "<code>v[:, np.newaxis]</code> vira uma coluna (2, 1): agora cada linha recebe o seu valor, 10 na primeira e 100 na segunda."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            print((np.zeros((2, 3)) + np.array([1, 2])).shape)
         '''),
         "opcoes": ["ValueError", "(2, 3)", "(2, 2)", "(2,)"],
         "correta": 0,
         "porques": ["", "3 e 2 não combinam: dá erro.", "Os formatos não combinam, então não sai nenhum resultado.", "Os formatos não combinam, então não sai nenhum resultado."],
         "passos": ["Formatos: (2, 3) e (2,).",
                    "Da direita: 3 com 2, diferentes, e nenhum é 1.",
                    "Não dá para esticar: <code>ValueError</code>."],
         "x": "A última dimensão de cada um é 3 e 2: diferentes, e nenhuma é 1. Não dá para esticar: <code>ValueError</code>."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 10.0], [3.0, 30.0]])
            print(X - X.mean(axis=0))
         '''),
         "opcoes": ["[[ -1. -10.]\n [  1.  10.]]", "[[-4.5  4.5]\n [-15.5 15.5]]", "[[0. 0.]\n [0. 0.]]", "ValueError"],
         "correta": 0,
         "porques": ["", "Isso subtrairia a média das linhas; o axis=0 dá a média das colunas.", "Só zera se as linhas forem iguais.", "(2, 2) com (2,) é compatível."],
         "passos": ["Média das colunas: (1 + 3) / 2 = 2 e (10 + 30) / 2 = 20.",
                    "Cada linha subtrai (2, 20).",
                    "Linha 1: -1 e -10; linha 2: 1 e 10."],
         "x": "<code>X.mean(axis=0)</code> é a média de cada coluna, (2, 20). O broadcasting subtrai essa média de cada linha: é a centralização dos dados antes de treinar."},
        {"k": "lacuna", "pergunta": "Complete para transformar o vetor numa coluna (3, 1) e o resultado ficar (3, 2).",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 2, 3])
            col = v.reshape(____)
            print((col * np.array([10, 20])).shape)
         '''),
         "opcoes": ["-1, 1", "1, -1", "3", "(3,)"], "correta": 0, "saida": "(3, 2)",
         "porques": ["", "<code>(1, -1)</code> vira uma linha (1, 3), que não combina com (2,): ValueError.", "<code>reshape(3)</code> mantém (3,), que não combina com (2,): ValueError.", "<code>(3,)</code> mantém o vetor, que não combina com (2,): ValueError."],
         "passos": ["<code>reshape(-1, 1)</code>: 1 coluna, e o NumPy calcula as linhas (3).",
                    "col (3, 1) com (2,): o 1 estica para 2.",
                    "Resultado <code>(3, 2)</code>."],
         "x": "<code>reshape(-1, 1)</code> quer dizer \"quantas linhas precisar, 1 coluna\". O -1 deixa o NumPy calcular essa dimensão."},
        {"k": "lacuna", "pergunta": "Complete para fazer a tabela de somas entre todos os pares (3 × 2).",
         "codigo": c('''
            import numpy as np
            a = np.array([1, 2, 3])
            b = np.array([10, 20])
            print((a[:, ____] + b).shape)
         '''),
         "opcoes": ["np.newaxis", "0", "1", ":"], "correta": 0, "saida": "(3, 2)",
         "porques": ["", "a é um vetor de 1 dimensão: <code>a[:, 0]</code> pede uma 2ª dimensão que não existe (IndexError).", "a não tem 2ª dimensão: IndexError.", "Dois <code>:</code> pedem duas dimensões, e a tem uma: IndexError."],
         "passos": ["<code>a[:, np.newaxis]</code> vira (3, 1).",
                    "Com b (2,), o broadcasting dá (3, 2).",
                    "Cada célula é a[i] + b[j]."],
         "x": "<code>np.newaxis</code> acrescenta uma dimensão de tamanho 1: <code>a</code> vira (3, 1), e o broadcasting com (2,) dá (3, 2)."},
        {"k": "erro", "pergunta": "Uma camada com 3 neurônios recebe 4 exemplos. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.ones((4, 3))
            b = np.array([0.5, 0.5, 0.5, 0.5])
            print((X + b).shape)
         '''),
         "linha": 3, "correcao": "b = np.array([0.5, 0.5, 0.5])", "saida": "(4, 3)",
         "passos": ["X tem formato (4, 3): 4 exemplos e 3 neurônios.",
                    "Na linha 3, o viés tem 4 valores; da direita, 3 com 4 não combina: <code>ValueError</code>.",
                    "Com 3 valores, um por neurônio, sai <code>(4, 3)</code>."],
         "x": "O viés tem um valor por neurônio (coluna), não por exemplo. Com 3 valores, o broadcasting soma o mesmo viés a cada um dos 4 exemplos."},
        {"k": "erro", "pergunta": "Cada linha deveria ser dividida pela própria soma. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 3.0], [2.0, 2.0], [0.0, 4.0]])
            soma = X.sum(axis=1)
            print((X / soma).round(2))
         '''),
         "linha": 3, "correcao": "soma = X.sum(axis=1, keepdims=True)", "saida": "[[0.25 0.75]\n [0.5  0.5 ]\n [0.   1.  ]]",
         "passos": ["Na linha 3, a soma por linha tem formato (3,).",
                    "X é (3, 2): da direita, 2 com 3 não combina: <code>ValueError</code>.",
                    "Com <code>keepdims=True</code>, a soma fica (3, 1), e cada linha é dividida pela sua soma."],
         "x": "A soma por linha tem formato (3,), que não combina com (3, 2): <code>ValueError</code>. Com <code>keepdims=True</code>, ela fica (3, 1), uma coluna, e divide linha a linha."},
        {"k": "conceito", "pergunta": "Por que o broadcasting é tão usado numa camada de rede neural?",
         "opcoes": ["Soma o mesmo vetor de viés a cada exemplo do lote, sem copiar o viés para cada linha", "Porque deixa a rede mais precisa", "Porque troca as linhas pelas colunas", "Porque só funciona com GPU"],
         "correta": 0,
         "porques": ["", "A precisão não muda: é a mesma conta.", "Isso é a transposta, e não o broadcasting.", "Funciona na CPU também."],
         "passos": ["Em <code>X @ W + b</code>, cada linha é um exemplo do lote.",
                    "O viés b tem um valor por neurônio.",
                    "O broadcasting soma o mesmo b a cada linha, sem copiá-lo."],
         "x": "Em <code>X @ W + b</code>, X tem formato (lote, entradas) e b, (neurônios,). O broadcasting estica o b para todas as linhas, sem gastar memória."},
    ],

    # ------------------------------------------------------------------ Máscaras
    "Máscaras booleanas e indexação": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([3, -1, 7, 0, -5])
            print(v[v > 0])
         '''),
         "opcoes": ["[3 7]", "[3 7 0]", "[ True False  True False False]", "[-1 -5]"],
         "correta": 0,
         "porques": ["", "0 não é maior que 0.", "Esse é a máscara; <code>v[máscara]</code> devolve os valores.", "Esses são os negativos."],
         "passos": ["<code>v &gt; 0</code>: True para 3 e 7.",
                    "<code>v[máscara]</code> fica com os True.",
                    "Sai <code>[3 7]</code>."],
         "x": "<code>v &gt; 0</code> cria uma máscara de True e False; <code>v[máscara]</code> fica só com os True. O zero não é maior que zero."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([4.5, 7.0, 8.5, 5.9, 6.0])
            print((notas >= 6).sum(), (notas >= 6).mean())
         '''),
         "opcoes": ["3 0.6", "21.5 4.3", "3 3", "2 0.4"],
         "correta": 0,
         "porques": ["", "Isso seria a soma e a média das notas, e não da máscara.", "A média da máscara é uma proporção, e não uma contagem.", "O 6.0 também passa: são 3."],
         "passos": ["<code>notas &gt;= 6</code>: True para 7.0, 8.5 e 6.0.",
                    "A soma conta os True: 3.",
                    "A média é 3 / 5 = 0.6."],
         "x": "True vale 1 e False vale 0. A soma da máscara conta os aprovados; a média dá a proporção (3 de 5)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([5, -2, 8, -7])
            v[v < 0] = 0
            print(v)
         '''),
         "opcoes": ["[5 0 8 0]", "[5 8]", "[0 -2 0 -7]", "[5 -2 8 -7]"],
         "correta": 0,
         "porques": ["", "A máscara altera os valores, e não remove.", "Os negativos é que viram 0, e não os positivos.", "A atribuição muda o array."],
         "passos": ["<code>v &lt; 0</code>: True para -2 e -7.",
                    "Esses viram 0.",
                    "Sai <code>[5 0 8 0]</code>."],
         "x": "A máscara também serve para alterar: todos os negativos viram 0 de uma vez. É exatamente o que a ReLU faz."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            t = np.array([18, 25, 31])
            print(np.where(t > 24, "calor", "ok"))
         '''),
         "opcoes": ["['ok' 'calor' 'calor']", "[1 2]", "['calor' 'ok' 'ok']", "[False True True]"],
         "correta": 0,
         "porques": ["", "Com 3 argumentos, o where escolhe valores, e não devolve posições.", "Está invertido: 18 não passa de 24.", "O where devolve os textos escolhidos, e não a máscara."],
         "passos": ["<code>t &gt; 24</code>: False, True e True.",
                    "Onde é True: calor; onde é False: ok.",
                    "Sai <code>['ok' 'calor' 'calor']</code>."],
         "x": "<code>np.where(condição, se_sim, se_não)</code> é o se/senão vetorizado: um resultado para cada elemento."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([10, 20, 30, 40])
            print(v[[0, 3]])
         '''),
         "opcoes": ["[10 40]", "[10 20 30 40]", "[20 30]", "IndexError"],
         "correta": 0,
         "porques": ["", "A lista escolhe só as posições 0 e 3.", "Essas são as posições 1 e 2.", "As posições 0 e 3 existem."],
         "passos": ["<code>[0, 3]</code> é uma lista de posições.",
                    "Posição 0: 10; posição 3: 40.",
                    "Sai <code>[10 40]</code>."],
         "x": "Indexação avançada: uma lista de posições traz exatamente esses elementos, na ordem pedida."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os valores entre 3 e 10.",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 5, 9, 12])
            print(v[(v > 3) ____ (v < 10)])
         '''),
         "opcoes": ["&", "and", "|", "^"], "correta": 0, "saida": "[5 9]",
         "porques": ["", "<code>and</code> não funciona com arrays inteiros: ValueError.", "<code>|</code> é o ou: todos passam em pelo menos uma.", "<code>^</code> é o ou exclusivo: ficam os que passam em só uma."],
         "passos": ["<code>v &gt; 3</code>: 5, 9 e 12. <code>v &lt; 10</code>: 1, 5 e 9.",
                    "<code>&amp;</code> exige as duas.",
                    "Sai <code>[5 9]</code>."],
         "x": "No NumPy, as condições se combinam com <code>&amp;</code> (e), <code>|</code> (ou) e <code>~</code> (não), cada uma entre parênteses."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os números que NÃO são pares.",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 2, 3, 4])
            m = v % 2 == 0
            print(v[____m])
         '''),
         "opcoes": ["~", "-", "!", "not "], "correta": 0, "saida": "[1 3]",
         "porques": ["", "O menos não inverte máscaras: TypeError.", "<code>!</code> não existe no Python: SyntaxError.", "<code>not</code> não funciona com arrays inteiros: ValueError."],
         "passos": ["m é True para os pares: 2 e 4.",
                    "<code>~m</code> inverte: True para 1 e 3.",
                    "Sai <code>[1 3]</code>."],
         "x": "<code>~</code> inverte a máscara: o que era True vira False. O <code>not</code> do Python não funciona em arrays inteiros."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            v = np.array([2, 4, 6, 8])
            print(v[v > 3 & v < 7])
         '''),
         "linha": 3, "correcao": "print(v[(v > 3) & (v < 7)])", "saida": "[4 6]",
         "passos": ["Na linha 3, o <code>&amp;</code> é calculado antes das comparações: <code>3 &amp; v</code>.",
                    "A expressão vira uma comparação encadeada de arrays: <code>ValueError</code>.",
                    "Com <code>(v &gt; 3) &amp; (v &lt; 7)</code>, sai <code>[4 6]</code>."],
         "x": "O <code>&amp;</code> é calculado antes das comparações, então sem parênteses a conta vira outra coisa e dá <code>ValueError</code>. Cada condição entre parênteses."},
        {"k": "erro", "pergunta": "O programa deveria mostrar os valores ausentes (<code>[nan]</code>), mas mostra uma lista vazia. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            v = np.array([1.0, np.nan, 3.0])
            print(v[v == np.nan])
         '''),
         "linha": 3, "correcao": "print(v[np.isnan(v)])", "saida": "[nan]",
         "passos": ["Na linha 3, a máscara compara com <code>np.nan</code>.",
                    "NaN não é igual a nada: a máscara é toda False, e sai <code>[]</code>.",
                    "Com <code>np.isnan(v)</code>, sai <code>[nan]</code>."],
         "x": "NaN não é igual a nada, nem a ele mesmo: <code>np.nan == np.nan</code> é False. Para achar os ausentes, use <code>np.isnan</code>."},
        {"k": "conceito", "pergunta": "Num array com 1 milhão de valores, por que filtrar com máscara é melhor que um <code>for</code> com <code>if</code>?",
         "opcoes": ["A comparação e o filtro rodam vetorizados, em código compilado, sem laço em Python", "Porque o for não funciona com arrays", "Porque a máscara usa menos parênteses", "Não há diferença de velocidade"],
         "correta": 0,
         "porques": ["", "O for funciona com arrays, só que é lento.", "O número de parênteses não muda a velocidade.", "Há diferença: o laço em Python é muito mais lento."],
         "passos": ["Um for em Python tem custo extra a cada volta.",
                    "A máscara faz a comparação e o filtro em código compilado.",
                    "Com 1 milhão de valores, a diferença é grande."],
         "x": "<code>v[v &gt; 0]</code> é uma linha, fácil de ler e dezenas de vezes mais rápida que o laço equivalente."},
    ],
}
