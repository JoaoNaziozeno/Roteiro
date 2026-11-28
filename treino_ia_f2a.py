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
         "x": "<code>shape</code> é (linhas, colunas); <code>ndim</code>, o número de dimensões; <code>size</code>, o total de elementos."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            precos = np.array([10.0, 20.0, 30.0])
            print(precos * 1.1)
         '''),
         "opcoes": ["[11. 22. 33.]", "[10.0, 20.0, 30.0, 10.0, 20.0, 30.0]", "[11.0, 22.0, 33.0]", "TypeError"],
         "correta": 0,
         "x": "Operação vetorizada: a conta vale para todos os elementos de uma vez, sem laço. O NumPy mostra os floats sem vírgulas, como <code>11.</code>"},
        {"k": "saida", "codigo": c('''
            import numpy as np
            print(np.array([1, 2, 3]).dtype, np.array([1, 2.5]).dtype)
         '''),
         "opcoes": ["int64 float64", "int64 int64", "float64 float64", "list list"],
         "correta": 0,
         "x": "Todo array tem um tipo só (<code>dtype</code>). Com um único float no meio, todos viram float."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            m = np.array([[1, 2], [3, 4], [5, 6]])
            print(m.sum(axis=0), m.sum(axis=1))
         '''),
         "opcoes": ["[ 9 12] [ 3  7 11]", "[ 3  7 11] [ 9 12]", "21 21", "[21] [21]"],
         "correta": 0,
         "x": "<code>axis=0</code> soma descendo pelas linhas (um total por coluna); <code>axis=1</code> soma ao longo da linha (um total por linha)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([7.5, 9.8, 6.0, 9.1])
            print(notas.argmax(), notas.max())
         '''),
         "opcoes": ["1 9.8", "9.8 1", "3 9.8", "1 9.1"],
         "correta": 0,
         "x": "<code>max</code> é o maior valor; <code>argmax</code>, a posição dele. Na IA, o <code>argmax</code> das probabilidades é a classe prevista."},
        {"k": "lacuna", "pergunta": "Complete para criar uma matriz 2×3 cheia de zeros.",
         "codigo": c('''
            import numpy as np
            z = np.____((2, 3))
            print(z.shape, z.sum())
         '''),
         "opcoes": ["zeros", "ones", "array", "arange"], "correta": 0, "saida": "(2, 3) 0.0",
         "x": "<code>np.zeros(formato)</code> e <code>np.ones(formato)</code> criam arrays prontos. Os pesos e acumuladores de um modelo costumam começar assim."},
        {"k": "lacuna", "pergunta": "Complete para calcular a média do array.",
         "codigo": c('''
            import numpy as np
            v = np.array([2, 4, 6, 8])
            print(v.____())
         '''),
         "opcoes": ["mean", "sum", "max", "median"], "correta": 0, "saida": "5.0",
         "x": "<code>mean</code> é método do array. Já a mediana é função do módulo: <code>np.median(v)</code>."},
        {"k": "erro", "pergunta": "O programa deveria dobrar cada valor e mostrar <code>[2 4 6]</code>. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            valores = [1, 2, 3]
            print(valores * 2)
         '''),
         "linha": 2, "correcao": "valores = np.array([1, 2, 3])", "saida": "[2 4 6]",
         "x": "Com lista, <code>* 2</code> repete a lista: <code>[1, 2, 3, 1, 2, 3]</code>. Com array do NumPy, multiplica cada elemento."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            a = np.array([1, 2, 3])
            b = np.array([10, 20])
            print(a + b)
         '''),
         "linha": 3, "correcao": "b = np.array([10, 20, 30])", "saida": "[11 22 33]",
         "x": "Arrays de tamanhos 3 e 2 não se combinam elemento a elemento: <code>ValueError: operands could not be broadcast together</code>."},
        {"k": "conceito", "pergunta": "O que significa dizer que uma operação do NumPy é \"vetorizada\"?",
         "opcoes": ["Ela vale para o array inteiro de uma vez, com o laço feito em código compilado, muito mais rápido que um for em Python", "Ela só funciona com vetores de 2 dimensões", "Ela desenha um vetor na tela", "Ela transforma o array numa lista"],
         "correta": 0,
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
         "x": "<code>shape</code> é (linhas, colunas). Cada chave do dicionário vira uma coluna, e cada lista, os valores dela."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30], index=[2, 0, 1])
            print(s.loc[0], s.iloc[0])
         '''),
         "opcoes": ["20 10", "10 10", "10 20", "20 20"],
         "correta": 0,
         "x": "<code>loc</code> procura pelo rótulo do índice (o 0 está na segunda posição, valendo 20); <code>iloc</code> vai pela posição (a primeira, que vale 10)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"produto": ["café", "pão"], "preco": [12, 3]})
            print(df["preco"])
         '''),
         "opcoes": ["0    12\n1     3\nName: preco, dtype: int64", "[12, 3]", "preco\n12\n3", "0    café\n1     pão\nName: produto, dtype: str"],
         "correta": 0,
         "x": "Uma coluna é uma <code>Series</code>: valores com o índice à esquerda, mais o nome e o tipo no rodapé."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nome": ["Ana", "Bia"], "nota": [8.5, 9.0]}, index=["a1", "a2"])
            print(df.loc["a2", "nota"])
         '''),
         "opcoes": ["9.0", "8.5", "Bia", "KeyError"],
         "correta": 0,
         "x": "<code>df.loc[linha, coluna]</code>, os dois pelos rótulos: linha <code>\"a2\"</code>, coluna <code>\"nota\"</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": range(100)})
            print(len(df.head()), len(df.tail(3)))
         '''),
         "opcoes": ["5 3", "10 3", "100 3", "5 5"],
         "correta": 0,
         "x": "<code>head()</code> mostra as 5 primeiras linhas por padrão; <code>tail(3)</code>, as 3 últimas. É a primeira olhada em qualquer tabela."},
        {"k": "lacuna", "pergunta": "Complete para selecionar só as colunas a e b.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1], "b": [2], "c": [3]})
            print(df____.columns.tolist())
         '''),
         "opcoes": ['[["a", "b"]]', '["a", "b"]', '["a"]["b"]', '("a", "b")'], "correta": 0, "saida": "['a', 'b']",
         "x": "Para várias colunas, passe uma lista: daí os colchetes duplos. Os de fora selecionam; os de dentro formam a lista."},
        {"k": "lacuna", "pergunta": "O índice é de textos. Complete para pegar o valor pela posição (linha 1, coluna 0).",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"v": [5, 6, 7]}, index=["x", "y", "z"])
            print(df.____[1, 0])
         '''),
         "opcoes": ["iloc", "loc", "at", "ix"], "correta": 0, "saida": "6",
         "x": "<code>iloc</code> usa posições (0, 1, 2…), qualquer que seja o índice. <code>loc</code> procuraria um rótulo 1, que não existe."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"salario": [3000, 4500]})
            print(df["Salario"].mean())
         '''),
         "linha": 3, "correcao": 'print(df["salario"].mean())', "saida": "3750.0",
         "x": "Nomes de coluna diferenciam maiúsculas: <code>KeyError: 'Salario'</code>. Na dúvida, confira com <code>df.columns</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"temp": [28, 31]}, index=["seg", "ter"])
            print(df.loc[0, "temp"])
         '''),
         "linha": 3, "correcao": "print(df.iloc[0, 0])", "saida": "28",
         "x": "Com índice de textos, <code>loc[0]</code> procura um rótulo 0 que não existe: <code>KeyError</code>. Por posição, use <code>iloc</code> (ou o rótulo: <code>loc[\"seg\", \"temp\"]</code>)."},
        {"k": "conceito", "pergunta": "Qual é a primeira coisa a fazer depois de carregar um DataFrame?",
         "opcoes": ["Olhar <code>head()</code>, <code>info()</code> e <code>describe()</code>: formato, tipos, ausentes e faixas de valores", "Treinar um modelo direto", "Apagar as colunas com texto", "Ordenar todas as colunas"],
         "correta": 0,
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
         "x": "<code>df[\"valor\"] &gt; 90</code> cria uma máscara (True/False por linha), e <code>df[máscara]</code> fica só com as linhas True: 100 e 250."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["Recife", "Natal", "Recife"], "valor": [100, 250, 80]})
            f = df[(df["cidade"] == "Recife") & (df["valor"] > 90)]
            print(f["valor"].tolist())
         '''),
         "opcoes": ["[100]", "[100, 80]", "[100, 250]", "[]"],
         "correta": 0,
         "x": "<code>&amp;</code> exige as duas condições ao mesmo tempo. Cada condição vai entre parênteses."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "B", "A"], "valor": [10, 5, 20]})
            print(df.groupby("loja")["valor"].sum())
         '''),
         "opcoes": ["loja\nA    30\nB     5\nName: valor, dtype: int64", "A    10\nB     5\nA    20", "35", "loja\nA    15.0\nB     5.0\nName: valor, dtype: float64"],
         "correta": 0,
         "x": "O <code>groupby</code> separa as linhas por loja, aplica a soma em cada grupo e junta o resultado numa Series com as lojas no índice."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"turma": ["x", "x", "y"], "nota": [6, 8, 9]})
            print(df.groupby("turma")["nota"].mean().to_dict())
         '''),
         "opcoes": ["{'x': 7.0, 'y': 9.0}", "{'x': 14, 'y': 9}", "{'x': 7.67, 'y': 7.67}", "{'x': 6, 'y': 9}"],
         "correta": 0,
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
         "x": "Sem <code>how</code>, o merge é <code>\"inner\"</code>: fica só com as chaves que existem nas duas tabelas. A venda 3 some."},
        {"k": "lacuna", "pergunta": "Complete para ficar com quem é maior de idade e está ativo.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": [17, 25, 40], "ativo": [True, True, False]})
            print(df[(df["idade"] >= 18) ____ df["ativo"]]["idade"].tolist())
         '''),
         "opcoes": ["&", "and", "|", "+"], "correta": 0, "saida": "[25]",
         "x": "No pandas, o \"e\" entre condições é <code>&amp;</code> (e o \"ou\", <code>|</code>). O <code>and</code> do Python não funciona com colunas inteiras."},
        {"k": "lacuna", "pergunta": "Complete para contar quantas vendas cada loja teve.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "A", "B"], "valor": [10, 30, 5]})
            print(df.groupby("loja")["valor"].____().to_dict())
         '''),
         "opcoes": ["count", "sum", "mean", "max"], "correta": 0, "saida": "{'A': 2, 'B': 1}",
         "x": "<code>count</code> conta as linhas (não nulas) de cada grupo; <code>sum</code> somaria os valores. Dá para pedir vários de uma vez com <code>.agg([\"count\", \"sum\"])</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [5, 15, 25], "estoque": [0, 3, 8]})
            baratos = df[(df["preco"] < 20) and (df["estoque"] > 0)]
            print(baratos["preco"].tolist())
         '''),
         "linha": 3, "correcao": 'baratos = df[(df["preco"] < 20) & (df["estoque"] > 0)]', "saida": "[15]",
         "x": "<code>and</code> tenta transformar a coluna inteira em um só True ou False: <code>ValueError: The truth value of a Series is ambiguous</code>. Use <code>&amp;</code>."},
        {"k": "conceito", "pergunta": "Depois de um merge, a tabela de vendas passou de 1.000 para 1.300 linhas. O que provavelmente aconteceu?",
         "opcoes": ["A chave se repete na outra tabela (ex.: cliente com dois cadastros), e algumas vendas casaram com mais de uma linha", "O merge sempre aumenta a tabela em 30%", "O pandas criou linhas vazias para completar", "Nada de errado: é o normal"],
         "correta": 0,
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
         "x": "<code>isna()</code> marca True onde falta valor e <code>.sum()</code> conta os True de cada coluna. É o raio-x dos ausentes."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([1000.0, None, 1200.0, 50000.0])
            print(s.fillna(s.median()).tolist())
         '''),
         "opcoes": ["[1000.0, 1200.0, 1200.0, 50000.0]", "[1000.0, 17400.0, 1200.0, 50000.0]", "[1000.0, 0.0, 1200.0, 50000.0]", "[1000.0, 1200.0, 50000.0]"],
         "correta": 0,
         "x": "A mediana (1200) ignora o salário extremo de 50000; a média (17400) seria puxada por ele. Para preencher valores típicos, a mediana é mais segura."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            import pandas as pd
            df = pd.DataFrame({"a": [1, np.nan, 3], "b": [np.nan, np.nan, 6]})
            print(len(df.dropna()), len(df.dropna(how="all")))
         '''),
         "opcoes": ["1 2", "2 1", "3 3", "0 2"],
         "correta": 0,
         "x": "Por padrão, <code>dropna</code> remove a linha com qualquer ausente (sobra 1). Com <code>how=\"all\"</code>, só remove a linha toda vazia (sobram 2)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["10", "vinte", "30"])
            print(pd.to_numeric(s, errors="coerce").tolist())
         '''),
         "opcoes": ["[10.0, nan, 30.0]", "[10, 20, 30]", "ValueError", "[10.0, 0.0, 30.0]"],
         "correta": 0,
         "x": "<code>errors=\"coerce\"</code> transforma o que não é número em <code>NaN</code>, em vez de quebrar. Depois você decide o que fazer com esses ausentes."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([" Recife", "recife", "RECIFE ", "Natal"])
            print(s.str.strip().str.lower().value_counts().to_dict())
         '''),
         "opcoes": ["{'recife': 3, 'natal': 1}", "{' Recife': 1, 'recife': 1, 'RECIFE ': 1, 'Natal': 1}", "{'Recife': 3, 'Natal': 1}", "{'recife': 1, 'natal': 1}"],
         "correta": 0,
         "x": "Sem padronizar, a mesma cidade aparece como três categorias. <code>.str.strip()</code> tira os espaços e <code>.str.lower()</code> uniformiza as letras."},
        {"k": "lacuna", "pergunta": "Complete para trocar os ausentes por 0.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([3.0, None, 5.0])
            print(s.____(0).tolist())
         '''),
         "opcoes": ["fillna", "dropna", "isna", "replace"], "correta": 0, "saida": "[3.0, 0.0, 5.0]",
         "x": "<code>fillna(valor)</code> preenche os ausentes; <code>dropna</code> os remove. Preencher com 0 só faz sentido quando ausente significa zero de verdade."},
        {"k": "lacuna", "pergunta": "Complete para converter a coluna de textos em inteiros.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["1", "2", "3"])
            print(s.____(int).sum())
         '''),
         "opcoes": ["astype", "cast", "convert", "type"], "correta": 0, "saida": "6",
         "x": "<code>astype(tipo)</code> converte a coluna inteira. Se houver valores inválidos, prefira <code>pd.to_numeric(..., errors=\"coerce\")</code>."},
        {"k": "erro", "pergunta": "O programa deveria mostrar <code>[7.0, 0.0, 9.0]</code>. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nota": [7.0, None, 9.0]})
            df["nota"].fillna(0)
            print(df["nota"].tolist())
         '''),
         "linha": 3, "correcao": 'df["nota"] = df["nota"].fillna(0)', "saida": "[7.0, 0.0, 9.0]",
         "x": "Quase tudo no pandas devolve um resultado novo, sem mexer no original. Sem guardar de volta na coluna, o preenchimento se perde."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            precos = pd.Series(["12.5", "sem preço", "8"])
            print(pd.to_numeric(precos).mean())
         '''),
         "linha": 3, "correcao": 'print(pd.to_numeric(precos, errors="coerce").mean())', "saida": "10.25",
         "x": "\"sem preço\" não vira número: <code>ValueError</code>. Com <code>errors=\"coerce\"</code>, vira <code>NaN</code>, e a média ignora os ausentes: (12,5 + 8) / 2."},
        {"k": "conceito", "pergunta": "A coluna <code>renda</code> tem 40% de valores ausentes. O que fazer antes de remover ou preencher?",
         "opcoes": ["Entender por que faltam (o ausente pode ter significado) e decidir para essa coluna; às vezes vale criar uma coluna que marca que estava ausente", "Apagar a coluna sempre", "Preencher com 0 sempre", "Remover todas as linhas com ausente, sem olhar"],
         "correta": 0,
         "x": "Quem não informa a renda pode ser um grupo diferente dos outros. Remover ou preencher sem pensar pode apagar justamente esse sinal."},
    ],

    # ------------------------------------------------------------------ Matplotlib
    "Matplotlib": [
        {"k": "conceito", "pergunta": "Para mostrar como a perda do modelo cai ao longo das épocas, qual gráfico usar?",
         "opcoes": ["Linha", "Pizza", "Barras", "Histograma"],
         "correta": 0,
         "x": "Evolução no tempo (ou nas épocas) pede linha: ela mostra a tendência e o ponto em que a curva para de cair."},
        {"k": "conceito", "pergunta": "Para comparar o total de vendas de 5 lojas, qual gráfico usar?",
         "opcoes": ["Barras", "Linha", "Dispersão", "Histograma"],
         "correta": 0,
         "x": "Comparar categorias pede barras. Ordenar as barras do maior para o menor deixa a leitura ainda mais rápida."},
        {"k": "conceito", "pergunta": "Para ver como as idades dos clientes se distribuem (quantos em cada faixa), qual gráfico usar?",
         "opcoes": ["Histograma", "Linha", "Pizza", "Dispersão"],
         "correta": 0,
         "x": "O histograma agrupa os valores em faixas e mostra quantos caem em cada uma: dá para ver o centro, a dispersão e a assimetria."},
        {"k": "conceito", "pergunta": "Para ver se mais horas de estudo andam junto com notas maiores, qual gráfico usar?",
         "opcoes": ["Dispersão (scatter)", "Pizza", "Barras empilhadas", "Histograma"],
         "correta": 0,
         "x": "Cada aluno vira um ponto (horas, nota). A nuvem mostra se há relação, de que tipo e se há pontos fora da curva."},
        {"k": "conceito", "pergunta": "Qual linha coloca o título no gráfico?",
         "codigo": c('''
            fig, ax = plt.subplots()
            ax.plot(epocas, perda)
         '''),
         "opcoes": ["<code>ax.set_title(\"Perda por época\")</code>", "<code>ax.title = \"Perda por época\"</code>", "<code>fig.plot(\"Perda por época\")</code>", "<code>print(\"Perda por época\")</code>"],
         "correta": 0,
         "x": "Com eixos (<code>ax</code>), os métodos começam com <code>set_</code>: <code>set_title</code>, <code>set_xlabel</code>, <code>set_ylabel</code>."},
        {"k": "conceito", "pergunta": "As duas curvas têm <code>label</code>, mas a legenda não aparece. O que falta?",
         "codigo": c('''
            ax.plot(epocas, perda_treino, label="treino")
            ax.plot(epocas, perda_valid, label="validação")
         '''),
         "opcoes": ["<code>ax.legend()</code>", "<code>ax.label()</code>", "<code>plt.colors()</code>", "Nada: a legenda aparece sozinha"],
         "correta": 0,
         "x": "O <code>label</code> dá o nome de cada curva; é o <code>ax.legend()</code> que desenha a caixa da legenda."},
        {"k": "conceito", "pergunta": "Quantos gráficos esta linha cria, e como acessar cada um?",
         "codigo": "fig, axs = plt.subplots(1, 2, figsize=(10, 4))",
         "opcoes": ["Dois, lado a lado: <code>axs[0]</code> e <code>axs[1]</code>", "Um gráfico com 2 linhas", "Doze gráficos", "Dois, um embaixo do outro: <code>axs[1]</code> e <code>axs[2]</code>"],
         "correta": 0,
         "x": "<code>subplots(linhas, colunas)</code>: 1 linha e 2 colunas. Ótimo para comparar treino e validação lado a lado."},
        {"k": "conceito", "pergunta": "Num gráfico de barras, o eixo vertical começa em 95, e não em 0. Qual é o problema?",
         "opcoes": ["A diferença entre as barras parece muito maior do que é", "Nenhum: fica mais bonito", "As barras somem", "O gráfico fica mais preciso"],
         "correta": 0,
         "x": "Em barras, o comprimento é a mensagem. 96 contra 98 parece o triplo se o eixo começa em 95. Em gráficos de linha, cortar o eixo é aceitável."},
        {"k": "conceito", "pergunta": "O que esta linha faz?",
         "codigo": 'fig.savefig("curva.png", dpi=150, bbox_inches="tight")',
         "opcoes": ["Salva a figura num arquivo PNG, com boa resolução e sem cortar os rótulos", "Mostra a figura na tela", "Apaga a figura", "Envia a figura por e-mail"],
         "correta": 0,
         "x": "<code>dpi</code> controla a resolução e <code>bbox_inches=\"tight\"</code> evita cortar títulos e rótulos nas bordas."},
        {"k": "conceito", "pergunta": "O que o <code>bins</code> controla?",
         "codigo": "ax.hist(idades, bins=10)",
         "opcoes": ["Quantas faixas (barras) o histograma terá", "A cor das barras", "O valor máximo do eixo", "Quantas pessoas entram no gráfico"],
         "correta": 0,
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
         "x": "Os pontos caem numa reta crescente: correlação 1, a máxima. É esse número que cada célula do <code>heatmap</code> mostra."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"tempo_tela": [1, 2, 3, 4], "sono": [8, 7, 6, 5]})
            print(round(df.corr().loc["tempo_tela", "sono"], 2))
         '''),
         "opcoes": ["-1.0", "1.0", "0.0", "-0.5"],
         "correta": 0,
         "x": "Um sobe enquanto o outro desce, em linha reta: correlação -1. O sinal diz a direção; o tamanho, a força da relação linear."},
        {"k": "conceito", "pergunta": "O que o <code>hue=\"especie\"</code> faz?",
         "codigo": 'sns.scatterplot(data=df, x="altura", y="peso", hue="especie")',
         "opcoes": ["Pinta os pontos com uma cor por espécie, separando os grupos", "Filtra só uma espécie", "Ordena os pontos por espécie", "Muda o tamanho dos pontos"],
         "correta": 0,
         "x": "<code>hue</code> acrescenta uma dimensão com cores. Muitas vezes é nele que aparece o padrão escondido."},
        {"k": "conceito", "pergunta": "Num boxplot, o que a linha dentro da caixa mostra?",
         "opcoes": ["A mediana", "A média", "O valor máximo", "A moda"],
         "correta": 0,
         "x": "A caixa vai do 1º ao 3º quartil (os 50% do meio), a linha é a mediana e os pontos soltos são possíveis outliers."},
        {"k": "conceito", "pergunta": "No mapa de calor, \"sorvetes vendidos\" e \"afogamentos\" têm correlação 0,8. Isso prova que sorvete causa afogamento?",
         "opcoes": ["Não: correlação não é causa. O calor faz os dois subirem", "Sim: 0,8 é forte o bastante", "Sim, se o gráfico for do Seaborn", "Só se fosse 1,0"],
         "correta": 0,
         "x": "Uma terceira variável (o verão) explica as duas. Causa se investiga com experimento ou com muito cuidado, não com uma correlação."},
        {"k": "conceito", "pergunta": "O que este gráfico mostra?",
         "codigo": 'sns.histplot(df, x="idade", hue="comprou")',
         "opcoes": ["A distribuição das idades, separada entre quem comprou e quem não comprou", "Só as idades de quem comprou", "Uma linha de vendas no tempo", "A correlação entre idade e compra"],
         "correta": 0,
         "x": "Comparar a distribuição de uma variável entre as classes do alvo é um dos passos mais úteis da exploração."},
        {"k": "conceito", "pergunta": "Para que serve o <code>annot=True</code>?",
         "codigo": "sns.heatmap(df.corr(numeric_only=True), annot=True, vmin=-1, vmax=1)",
         "opcoes": ["Escreve o valor de cada célula no mapa de calor", "Anota a fonte dos dados", "Destaca a diagonal", "Remove as cores"],
         "correta": 0,
         "x": "Com os números escritos, ninguém precisa adivinhar a cor. E <code>vmin=-1, vmax=1</code> fixa a escala, para o 0 ficar no meio."},
        {"k": "conceito", "pergunta": "O que <code>sns.pairplot(df)</code> desenha?",
         "opcoes": ["Dispersões de todos os pares de colunas numéricas, com a distribuição de cada uma na diagonal", "Um único gráfico de barras", "A tabela df formatada", "Um gráfico de pizza por coluna"],
         "correta": 0,
         "x": "É um atalho para olhar várias relações de uma vez. Com muitas colunas fica pesado: escolha as mais importantes."},
        {"k": "conceito", "pergunta": "O que <code>sns.countplot(df, x=\"plano\")</code> mostra?",
         "opcoes": ["Quantas linhas há em cada plano (barras de frequência)", "A soma dos valores de cada plano", "A média de cada plano", "A correlação dos planos"],
         "correta": 0,
         "x": "É o <code>value_counts()</code> em forma de gráfico. Ótimo para ver categorias raras e classes desbalanceadas."},
        {"k": "conceito", "pergunta": "A correlação entre duas variáveis deu perto de 0. Isso garante que não há relação entre elas?",
         "opcoes": ["Não: a correlação mede só relação em linha reta. Uma relação em U, por exemplo, pode dar perto de 0", "Sim, sempre", "Sim, se houver muitos dados", "Só se as variáveis forem de texto"],
         "correta": 0,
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
         "x": "<code>normalize=True</code> mostra a proporção de cada classe. 90% contra 10% é desequilíbrio: isso muda a métrica que você vai usar."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"plano": ["básico", "básico", "premium", "premium"], "cancelou": [1, 1, 0, 1]})
            print(df.groupby("plano")["cancelou"].mean().to_dict())
         '''),
         "opcoes": ["{'básico': 1.0, 'premium': 0.5}", "{'básico': 2, 'premium': 1}", "{'básico': 0.5, 'premium': 1.0}", "{'básico': 0.75, 'premium': 0.75}"],
         "correta": 0,
         "x": "Com o alvo em 0 e 1, a média por grupo é a taxa: todo o plano básico cancelou, metade do premium. Sinal de que o plano ajuda a prever o cancelamento."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, None])
            d = s.describe()
            print(d["count"], d["mean"])
         '''),
         "opcoes": ["3.0 20.0", "4.0 15.0", "4.0 20.0", "3.0 15.0"],
         "correta": 0,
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
         "x": "95% de acerto sem aprender nada. Com classes desequilibradas, a acurácia engana; olhe precisão, recall ou F1 da classe rara."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["A", "B", "A", "C"], "id": [1, 2, 3, 4]})
            print(df.nunique().to_dict())
         '''),
         "opcoes": ["{'cidade': 3, 'id': 4}", "{'cidade': 4, 'id': 4}", "{'cidade': 2, 'id': 4}", "7"],
         "correta": 0,
         "x": "<code>nunique</code> conta os valores distintos de cada coluna. Uma coluna com um valor diferente por linha (como o id) não ajuda a prever nada."},
        {"k": "lacuna", "pergunta": "Complete para ver as proporções em vez das contagens.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(["a", "a", "b", "a"])
            print(s.value_counts(____=True).to_dict())
         '''),
         "opcoes": ["normalize", "percent", "sort", "dropna"], "correta": 0, "saida": "{'a': 0.75, 'b': 0.25}",
         "x": "<code>value_counts(normalize=True)</code> divide cada contagem pelo total. É o jeito rápido de ver o equilíbrio das classes."},
        {"k": "lacuna", "pergunta": "A tabela tem uma coluna de texto. Complete para calcular a correlação só entre as colunas numéricas.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"x": [1, 2, 3], "y": [2, 4, 6], "nome": ["a", "b", "c"]})
            print(df.corr(____=True).loc["x", "y"])
         '''),
         "opcoes": ["numeric_only", "skipna", "dropna", "method"], "correta": 0, "saida": "1.0",
         "x": "Sem <code>numeric_only=True</code>, o pandas tenta correlacionar a coluna de texto e dá erro."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"idade": ["25", "31", "40"]})
            print(df["idade"].mean())
         '''),
         "linha": 2, "correcao": 'df = pd.DataFrame({"idade": [25, 31, 40]})', "saida": "32.0",
         "x": "Números guardados como texto não têm média: <code>TypeError</code>. Na EDA, conferir os tipos (<code>df.dtypes</code>) é dos primeiros passos."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"genero": ["f", "m", "f"], "comprou": [1, 0, 1]})
            print(df.groupby("sexo")["comprou"].mean().to_dict())
         '''),
         "linha": 3, "correcao": 'print(df.groupby("genero")["comprou"].mean().to_dict())', "saida": "{'f': 1.0, 'm': 0.0}",
         "x": "A coluna <code>sexo</code> não existe: <code>KeyError</code>. O groupby precisa de uma coluna que esteja na tabela."},
        {"k": "conceito", "pergunta": "Na EDA, você olhou o dataset inteiro, inclusive o conjunto de teste, e usou um padrão que viu lá para montar o modelo. Qual é o risco?",
         "opcoes": ["Vazamento: o teste deixa de ser uma prova honesta, e a nota do modelo fica otimista demais", "Nenhum: mais dados, melhor", "O modelo fica mais lento", "O teste fica maior"],
         "correta": 0,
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
         "x": "Antes de reiniciar, talvez funcionasse, porque <code>total</code> ainda estava na memória. Reiniciar e rodar tudo em ordem revela esse tipo de dependência escondida."},
        {"k": "conceito", "pergunta": "Você apagou a célula que criava o <code>df</code>, mas as outras células continuam funcionando. Por quê?",
         "opcoes": ["O kernel ainda guarda o <code>df</code> na memória; ao reiniciar, o notebook vai quebrar", "O Jupyter recriou a célula sozinho", "O <code>df</code> foi salvo num arquivo", "Células apagadas continuam rodando"],
         "correta": 0,
         "x": "Apagar uma célula não apaga o que ela já criou. Esse estado escondido é a maior fonte de notebooks que não funcionam com outras pessoas."},
        {"k": "conceito", "pergunta": "Antes de compartilhar um notebook, qual teste fazer?",
         "opcoes": ["Reiniciar o kernel e executar tudo, de cima a baixo", "Salvar duas vezes", "Apagar as saídas", "Rodar só a última célula"],
         "correta": 0,
         "x": "Se rodar do zero, em ordem, sem erro, qualquer pessoa consegue reproduzir. No menu: <i>Restart &amp; Run All</i>."},
        {"k": "conceito", "pergunta": "Numa célula, o que o <code>!</code> faz?",
         "codigo": "!pip install scikit-learn",
         "opcoes": ["Roda o comando no terminal da máquina do notebook", "Marca a célula como importante", "Comenta a linha", "Executa a célula duas vezes"],
         "correta": 0,
         "x": "Com <code>!</code>, a linha vai para o terminal (instalar pacotes, listar arquivos). No Jupyter local, <code>%pip install</code> garante que o pacote vá para o mesmo Python do kernel."},
        {"k": "conceito", "pergunta": "O que <code>%timeit</code> faz?",
         "codigo": "%timeit sum(range(1000))",
         "opcoes": ["Mede quanto tempo o código leva, repetindo várias vezes", "Agenda a célula para rodar depois", "Limita o tempo da célula", "Mostra a hora atual"],
         "correta": 0,
         "x": "Os comandos com <code>%</code> são \"mágicos\" do Jupyter. <code>%timeit</code> é ótimo para comparar, por exemplo, um laço contra a versão vetorizada."},
        {"k": "conceito", "pergunta": "Como ligar a GPU no Google Colab?",
         "opcoes": ["No menu Ambiente de execução → Alterar o tipo de ambiente de execução → escolher uma GPU", "Instalando a GPU com pip", "Comprando uma placa de vídeo", "Ela já fica sempre ligada"],
         "correta": 0,
         "x": "Depois, confira no código (com PyTorch, <code>torch.cuda.is_available()</code>). Sem trocar o ambiente, tudo roda na CPU."},
        {"k": "conceito", "pergunta": "No Colab, quando somem os arquivos que você enviou para a sessão?",
         "opcoes": ["Quando a sessão termina (por tempo ou ao desconectar); guarde no Google Drive o que quiser manter", "Nunca", "Quando você fecha a aba do navegador por 1 minuto", "Só quando você apaga à mão"],
         "correta": 0,
         "x": "A máquina do Colab é temporária. Monte o Drive ou baixe os resultados importantes antes de sair."},
        {"k": "conceito", "pergunta": "Por que <code>df.head()</code> aparece formatado como tabela, mesmo sem <code>print</code>?",
         "opcoes": ["O notebook mostra sozinho o valor da última linha de cada célula", "O pandas sempre imprime tudo", "Porque <code>head</code> tem um print escondido", "Só funciona no Colab"],
         "correta": 0,
         "x": "Por isso, quando a última linha é uma atribuição (<code>x = ...</code>), nada aparece. E num script .py, sem print, nada é mostrado."},
        {"k": "conceito", "pergunta": "Para que servem as células de texto (Markdown) num notebook?",
         "opcoes": ["Explicar o raciocínio entre os códigos: títulos, hipóteses, conclusões", "Guardar senhas", "Acelerar o código", "Substituir os comentários de código"],
         "correta": 0,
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
         "x": "<code>WHERE</code> filtra as linhas antes de tudo. O <code>fetchall()</code> devolve uma lista de tuplas, uma por linha (aqui, com uma coluna só)."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            sql = "SELECT loja, SUM(valor) FROM vendas GROUP BY loja ORDER BY loja"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A', 40), ('B', 5), ('C', 20)]", "[('A', 10), ('B', 5), ('A', 30), ('C', 20)]", "[(65,)]", "[('A', 20.0), ('B', 5.0), ('C', 20.0)]"],
         "correta": 0,
         "x": "<code>GROUP BY</code> junta as linhas de cada loja e a agregação (<code>SUM</code>) resume cada grupo. É o <code>groupby</code> do pandas, em SQL."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            sql = "SELECT loja FROM vendas GROUP BY loja HAVING SUM(valor) > 15 ORDER BY loja"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A',), ('C',)]", "[('A',), ('A',), ('C',)]", "[('A',)]", "[('B',)]"],
         "correta": 0,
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
         "x": "<code>LEFT JOIN</code> mantém todos os clientes, mesmo sem pedido. Onde não há par, as colunas da outra tabela vêm vazias (<code>None</code>, o NULL do SQL)."},
        {"k": "saida", "codigo": c(_VENDAS + '''
            print(con.execute("SELECT loja, valor FROM vendas ORDER BY valor DESC LIMIT 2").fetchall())
         '''),
         "opcoes": ["[('A', 30), ('C', 20)]", "[('A', 10), ('B', 5)]", "[('B', 5), ('A', 10)]", "[('A', 30), ('A', 10)]"],
         "correta": 0,
         "x": "<code>ORDER BY valor DESC</code> ordena do maior para o menor, e <code>LIMIT 2</code> fica com os dois primeiros: o \"top 2\"."},
        {"k": "lacuna", "pergunta": "Complete para listar as lojas das vendas acima de 15.",
         "codigo": c(_VENDAS + '''
            print(con.execute("SELECT loja FROM vendas ____ valor > 15 ORDER BY loja").fetchall())
         '''),
         "opcoes": ["WHERE", "HAVING", "IF", "FILTER"], "correta": 0, "saida": "[('A',), ('C',)]",
         "x": "<code>WHERE</code> filtra linhas; <code>HAVING</code> filtra grupos depois de um <code>GROUP BY</code>. Aqui não há grupos: é linha a linha."},
        {"k": "lacuna", "pergunta": "Complete para passar a loja como parâmetro (o jeito seguro).",
         "codigo": c(_VENDAS + '''
            loja = "B"
            print(con.execute("SELECT valor FROM vendas WHERE loja = ____", (loja,)).fetchall())
         '''),
         "opcoes": ["?", "loja", "'loja'", "{loja}"], "correta": 0, "saida": "[(5,)]",
         "x": "O <code>?</code> marca o lugar do valor, que vai separado, na tupla. O banco nunca confunde esse valor com comando SQL: é o que impede a SQL injection."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE vendas (loja TEXT, valor INT)")
            con.executemany("INSERT INTO vendas VALUES (?, ?)", [("A", 10), ("A", 30)])
            print(con.execute("SELECT loja, SUM(valor) FROM vendas GROUP loja").fetchall())
         '''),
         "linha": 5, "correcao": 'print(con.execute("SELECT loja, SUM(valor) FROM vendas GROUP BY loja").fetchall())', "saida": "[('A', 40)]",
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
         "x": "Montar o SQL juntando textos deixa o apóstrofo do nome fechar as aspas no meio: <code>OperationalError</code>. Pior: alguém mal-intencionado poderia injetar comandos. Use parâmetros."},
        {"k": "conceito", "pergunta": "Em que ordem o banco \"pensa\" uma consulta com WHERE, GROUP BY e HAVING?",
         "opcoes": ["FROM → WHERE (filtra linhas) → GROUP BY → HAVING (filtra grupos) → SELECT → ORDER BY", "SELECT → FROM → WHERE → ORDER BY → GROUP BY", "Na ordem em que está escrito", "HAVING → WHERE → GROUP BY → FROM"],
         "correta": 0,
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
         "x": "<code>lines=True</code> lê cada linha como um registro. JSONL é o formato mais comum de datasets para treinar e avaliar LLMs."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"nome": ["Ana"], "nota": [9]})
            print(df.to_csv(index=False))
         '''),
         "opcoes": ["nome,nota\nAna,9", ",nome,nota\n0,Ana,9", "nome;nota\nAna;9", "Ana,9"],
         "correta": 0,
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
         "x": "Sem <code>decimal=\",\"</code>, \"1,5\" é lido como texto, e a \"soma\" vira outra coisa. Depois de ler, confira os tipos com <code>df.dtypes</code>."},
        {"k": "erro", "codigo": c('''
            import io
            import pandas as pd
            dados = io.StringIO('{"texto": "a"}\\n{"texto": "b"}\\n')
            df = pd.read_json(dados)
            print(len(df))
         '''),
         "linha": 4, "correcao": "df = pd.read_json(dados, lines=True)", "saida": "2",
         "x": "Sem <code>lines=True</code>, o pandas espera um único JSON e reclama do resto: <code>ValueError</code> (dados sobrando depois do primeiro objeto)."},
        {"k": "conceito", "pergunta": "Para ler uma planilha .xlsx com o pandas, o que você usa?",
         "opcoes": ["<code>pd.read_excel</code>, com o pacote <code>openpyxl</code> instalado; <code>sheet_name</code> escolhe a aba", "<code>pd.read_csv</code>, que lê qualquer planilha", "<code>open()</code> e <code>split</code>", "Não dá para ler Excel com Python"],
         "correta": 0,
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
         "x": "Compare da direita para a esquerda: 1 com 4 (o 1 estica para 4) e 3 com \"nada\" (o b ganha a dimensão 3). Resultado: (3, 4)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            M = np.array([[1, 2], [3, 4]])
            print(M + np.array([10, 100]))
         '''),
         "opcoes": ["[[ 11 102]\n [ 13 104]]", "[[ 11  12]\n [103 104]]", "[[11 2]\n [3 104]]", "ValueError"],
         "correta": 0,
         "x": "Um vetor de formato (2,) se alinha com as colunas: cada linha da matriz recebe 10 na primeira coluna e 100 na segunda."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            M = np.array([[1, 2], [3, 4]])
            v = np.array([10, 100])
            print(M + v[:, np.newaxis])
         '''),
         "opcoes": ["[[ 11  12]\n [103 104]]", "[[ 11 102]\n [ 13 104]]", "[[ 11 102]\n [103 104]]", "ValueError"],
         "correta": 0,
         "x": "<code>v[:, np.newaxis]</code> vira uma coluna (2, 1): agora cada linha recebe o seu valor, 10 na primeira e 100 na segunda."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            print((np.zeros((2, 3)) + np.array([1, 2])).shape)
         '''),
         "opcoes": ["ValueError", "(2, 3)", "(2, 2)", "(2,)"],
         "correta": 0,
         "x": "A última dimensão de cada um é 3 e 2: diferentes, e nenhuma é 1. Não dá para esticar: <code>ValueError</code>."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 10.0], [3.0, 30.0]])
            print(X - X.mean(axis=0))
         '''),
         "opcoes": ["[[ -1. -10.]\n [  1.  10.]]", "[[-4.5  4.5]\n [-15.5 15.5]]", "[[0. 0.]\n [0. 0.]]", "ValueError"],
         "correta": 0,
         "x": "<code>X.mean(axis=0)</code> é a média de cada coluna, (2, 20). O broadcasting subtrai essa média de cada linha: é a centralização dos dados antes de treinar."},
        {"k": "lacuna", "pergunta": "Complete para transformar o vetor numa coluna (3, 1) e o resultado ficar (3, 2).",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 2, 3])
            col = v.reshape(____)
            print((col * np.array([10, 20])).shape)
         '''),
         "opcoes": ["-1, 1", "1, -1", "3", "(3,)"], "correta": 0, "saida": "(3, 2)",
         "x": "<code>reshape(-1, 1)</code> quer dizer \"quantas linhas precisar, 1 coluna\". O -1 deixa o NumPy calcular essa dimensão."},
        {"k": "lacuna", "pergunta": "Complete para fazer a tabela de somas entre todos os pares (3 × 2).",
         "codigo": c('''
            import numpy as np
            a = np.array([1, 2, 3])
            b = np.array([10, 20])
            print((a[:, ____] + b).shape)
         '''),
         "opcoes": ["np.newaxis", "0", "1", ":"], "correta": 0, "saida": "(3, 2)",
         "x": "<code>np.newaxis</code> acrescenta uma dimensão de tamanho 1: <code>a</code> vira (3, 1), e o broadcasting com (2,) dá (3, 2)."},
        {"k": "erro", "pergunta": "Uma camada com 3 neurônios recebe 4 exemplos. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.ones((4, 3))
            b = np.array([0.5, 0.5, 0.5, 0.5])
            print((X + b).shape)
         '''),
         "linha": 3, "correcao": "b = np.array([0.5, 0.5, 0.5])", "saida": "(4, 3)",
         "x": "O viés tem um valor por neurônio (coluna), não por exemplo. Com 3 valores, o broadcasting soma o mesmo viés a cada um dos 4 exemplos."},
        {"k": "erro", "pergunta": "Cada linha deveria ser dividida pela própria soma. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            X = np.array([[1.0, 3.0], [2.0, 2.0], [0.0, 4.0]])
            soma = X.sum(axis=1)
            print((X / soma).round(2))
         '''),
         "linha": 3, "correcao": "soma = X.sum(axis=1, keepdims=True)", "saida": "[[0.25 0.75]\n [0.5  0.5 ]\n [0.   1.  ]]",
         "x": "A soma por linha tem formato (3,), que não combina com (3, 2): <code>ValueError</code>. Com <code>keepdims=True</code>, ela fica (3, 1), uma coluna, e divide linha a linha."},
        {"k": "conceito", "pergunta": "Por que o broadcasting é tão usado numa camada de rede neural?",
         "opcoes": ["Soma o mesmo vetor de viés a cada exemplo do lote, sem copiar o viés para cada linha", "Porque deixa a rede mais precisa", "Porque troca as linhas pelas colunas", "Porque só funciona com GPU"],
         "correta": 0,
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
         "x": "<code>v &gt; 0</code> cria uma máscara de True e False; <code>v[máscara]</code> fica só com os True. O zero não é maior que zero."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            notas = np.array([4.5, 7.0, 8.5, 5.9, 6.0])
            print((notas >= 6).sum(), (notas >= 6).mean())
         '''),
         "opcoes": ["3 0.6", "21.5 4.3", "3 3", "2 0.4"],
         "correta": 0,
         "x": "True vale 1 e False vale 0. A soma da máscara conta os aprovados; a média dá a proporção (3 de 5)."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([5, -2, 8, -7])
            v[v < 0] = 0
            print(v)
         '''),
         "opcoes": ["[5 0 8 0]", "[5 8]", "[0 -2 0 -7]", "[5 -2 8 -7]"],
         "correta": 0,
         "x": "A máscara também serve para alterar: todos os negativos viram 0 de uma vez. É exatamente o que a ReLU faz."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            t = np.array([18, 25, 31])
            print(np.where(t > 24, "calor", "ok"))
         '''),
         "opcoes": ["['ok' 'calor' 'calor']", "[1 2]", "['calor' 'ok' 'ok']", "[False True True]"],
         "correta": 0,
         "x": "<code>np.where(condição, se_sim, se_não)</code> é o se/senão vetorizado: um resultado para cada elemento."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            v = np.array([10, 20, 30, 40])
            print(v[[0, 3]])
         '''),
         "opcoes": ["[10 40]", "[10 20 30 40]", "[20 30]", "IndexError"],
         "correta": 0,
         "x": "Indexação avançada: uma lista de posições traz exatamente esses elementos, na ordem pedida."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os valores entre 3 e 10.",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 5, 9, 12])
            print(v[(v > 3) ____ (v < 10)])
         '''),
         "opcoes": ["&", "and", "|", "^"], "correta": 0, "saida": "[5 9]",
         "x": "No NumPy, as condições se combinam com <code>&amp;</code> (e), <code>|</code> (ou) e <code>~</code> (não), cada uma entre parênteses."},
        {"k": "lacuna", "pergunta": "Complete para ficar com os números que NÃO são pares.",
         "codigo": c('''
            import numpy as np
            v = np.array([1, 2, 3, 4])
            m = v % 2 == 0
            print(v[____m])
         '''),
         "opcoes": ["~", "-", "!", "not "], "correta": 0, "saida": "[1 3]",
         "x": "<code>~</code> inverte a máscara: o que era True vira False. O <code>not</code> do Python não funciona em arrays inteiros."},
        {"k": "erro", "codigo": c('''
            import numpy as np
            v = np.array([2, 4, 6, 8])
            print(v[v > 3 & v < 7])
         '''),
         "linha": 3, "correcao": "print(v[(v > 3) & (v < 7)])", "saida": "[4 6]",
         "x": "O <code>&amp;</code> é calculado antes das comparações, então sem parênteses a conta vira outra coisa e dá <code>ValueError</code>. Cada condição entre parênteses."},
        {"k": "erro", "pergunta": "O programa deveria mostrar os valores ausentes (<code>[nan]</code>), mas mostra uma lista vazia. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            v = np.array([1.0, np.nan, 3.0])
            print(v[v == np.nan])
         '''),
         "linha": 3, "correcao": "print(v[np.isnan(v)])", "saida": "[nan]",
         "x": "NaN não é igual a nada, nem a ele mesmo: <code>np.nan == np.nan</code> é False. Para achar os ausentes, use <code>np.isnan</code>."},
        {"k": "conceito", "pergunta": "Num array com 1 milhão de valores, por que filtrar com máscara é melhor que um <code>for</code> com <code>if</code>?",
         "opcoes": ["A comparação e o filtro rodam vetorizados, em código compilado, sem laço em Python", "Porque o for não funciona com arrays", "Porque a máscara usa menos parênteses", "Não há diferença de velocidade"],
         "correta": 0,
         "x": "<code>v[v &gt; 0]</code> é uma linha, fácil de ler e dezenas de vezes mais rápida que o laço equivalente."},
    ],
}
