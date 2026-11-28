# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 2 (Dados), parte 2: de "Séries temporais" a "Dashboards com Streamlit".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Precisa de NumPy e pandas instalados. O SQL roda num banco SQLite em memória (":memory:"); nada vai para a rede.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Formato de arquivo, gráficos interativos, apresentação e app: o treino é de conceito, com o código à mostra
SEM_CODIGO = {"Formato Parquet", "Plotly e gráficos interativos", "Storytelling com dados", "Dashboards com Streamlit"}

TREINO = {
    # ------------------------------------------------------------------ Séries temporais
    "Séries temporais": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 6, 9], index=pd.date_range("2025-01-30", periods=4, freq="D"))
            print(s.loc["2025-02"].tolist())
         '''),
         "opcoes": ["[6, 9]", "[5, 7]", "[5, 7, 6, 9]", "KeyError"],
         "correta": 0,
         "x": "Com datas no índice, dá para fatiar por um pedaço da data: <code>\"2025-02\"</code> pega todo o mês de fevereiro (dias 1 e 2)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 6, 9], index=pd.date_range("2025-01-30", periods=4, freq="D"))
            print(s.resample("ME").sum().tolist())
         '''),
         "opcoes": ["[12, 15]", "[27]", "[5, 7, 6, 9]", "[6.0, 7.5]"],
         "correta": 0,
         "x": "<code>resample(\"ME\")</code> agrupa por mês (ME = fim do mês): janeiro tem 5 + 7, fevereiro tem 6 + 9."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            print(s.rolling(2).mean().tolist())
         '''),
         "opcoes": ["[nan, 15.0, 25.0, 35.0]", "[15.0, 25.0, 35.0]", "[10.0, 15.0, 25.0, 35.0]", "[25.0, 25.0, 25.0, 25.0]"],
         "correta": 0,
         "x": "A média móvel de 2 olha o valor atual e o anterior. O primeiro não tem anterior: fica <code>NaN</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            vendas = pd.Series([100, 120, 90])
            print((vendas - vendas.shift(1)).tolist())
         '''),
         "opcoes": ["[nan, 20.0, -30.0]", "[20, -30]", "[-20.0, 30.0, nan]", "[0, 20, -30]"],
         "correta": 0,
         "x": "<code>shift(1)</code> traz o valor de ontem para a linha de hoje. Hoje menos ontem é a variação do dia (o mesmo que <code>.diff()</code>)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([100, 110, 99])
            print(s.pct_change().round(2).tolist())
         '''),
         "opcoes": ["[nan, 0.1, -0.1]", "[nan, 10, -11]", "[0.1, -0.1]", "[nan, 0.1, -0.11]"],
         "correta": 0,
         "x": "<code>pct_change</code> é a variação percentual em relação ao anterior: 100 → 110 é +10%; 110 → 99 é -10%."},
        {"k": "lacuna", "pergunta": "Os dados são diários e começam numa segunda-feira. Complete para somar por semana.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(range(14), index=pd.date_range("2025-03-03", periods=14, freq="D"))
            print(s.resample("____").sum().tolist())
         '''),
         "opcoes": ["W", "ME", "D", "h"], "correta": 0, "saida": "[21, 70]",
         "x": "<code>\"W\"</code> agrupa por semana (terminando no domingo), <code>\"ME\"</code> por mês e <code>\"D\"</code> por dia. É a mesma tabela em outra escala de tempo."},
        {"k": "lacuna", "pergunta": "Complete a janela da média móvel para o resultado bater.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([3, 5, 7, 9])
            print(s.rolling(____).mean().tolist())
         '''),
         "opcoes": ["3", "2", "4", "1"], "correta": 0, "saida": "[nan, nan, 5.0, 7.0]",
         "x": "Com janela 3, as duas primeiras posições não têm 3 valores e ficam <code>NaN</code>. Janelas maiores suavizam mais e reagem mais devagar."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"data": ["2025-01-01", "2025-01-02"], "v": [1, 2]})
            df = df.set_index("data")
            print(df.resample("ME").sum()["v"].tolist())
         '''),
         "linha": 2, "correcao": 'df = pd.DataFrame({"data": pd.to_datetime(["2025-01-01", "2025-01-02"]), "v": [1, 2]})', "saida": "[3]",
         "x": "As datas estão como texto, e o <code>resample</code> só funciona com índice de datas de verdade: <code>TypeError</code>. Converta com <code>pd.to_datetime</code>."},
        {"k": "erro", "pergunta": "A coluna deveria trazer o valor de ontem (para prever o de hoje). Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 12, 15])
            ontem = s.shift(-1)
            print(ontem.tolist())
         '''),
         "linha": 3, "correcao": "ontem = s.shift(1)", "saida": "[nan, 10.0, 12.0]",
         "x": "<code>shift(-1)</code> traz o valor de amanhã. Numa variável para previsão, isso é vazamento: o modelo \"cola\" do futuro e vai mal no mundo real."},
        {"k": "conceito", "pergunta": "Para prever as vendas de amanhã, por que não sortear dias aleatórios para treino e teste?",
         "opcoes": ["O modelo aprenderia com dias posteriores aos do teste (o futuro). O certo é treinar no passado e testar no período seguinte", "Porque sortear é lento", "Porque o teste ficaria pequeno", "Não há problema nenhum"],
         "correta": 0,
         "x": "Na vida real você só tem o passado para prever o futuro. A divisão por tempo simula isso; a aleatória dá uma nota otimista demais."},
    ],

    # ------------------------------------------------------------------ Pivot e melt
    "Pivot tables e melt": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"mes": ["jan", "jan", "fev", "fev"], "loja": ["A", "B", "A", "A"], "valor": [10, 20, 5, 7]})
            t = df.pivot_table(index="mes", columns="loja", values="valor", aggfunc="sum")
            print(t.loc["fev", "A"], t.shape)
         '''),
         "opcoes": ["12.0 (2, 2)", "5 (2, 2)", "12 (4, 3)", "7.0 (2, 2)"],
         "correta": 0,
         "x": "<code>pivot_table</code> vira o longo em largo: meses nas linhas, lojas nas colunas, valores somados (5 + 7 em fevereiro, na loja A). Sai como float porque fev/B ficou vazio (<code>NaN</code>)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"aluno": ["Ana", "Bia"], "p1": [7, 8], "p2": [9, 6]})
            longo = df.melt(id_vars="aluno", var_name="prova", value_name="nota")
            print(longo.shape)
            print(longo.columns.tolist())
         '''),
         "opcoes": ["(4, 3)\n['aluno', 'prova', 'nota']", "(2, 3)\n['aluno', 'p1', 'p2']", "(4, 2)\n['prova', 'nota']", "(2, 4)\n['aluno', 'prova', 'nota', 'p2']"],
         "correta": 0,
         "x": "<code>melt</code> faz o caminho contrário: cada coluna de prova vira linhas. 2 alunos × 2 provas = 4 linhas, uma por observação."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"aluno": ["Ana", "Bia"], "p1": [7, 8], "p2": [9, 6]})
            longo = df.melt(id_vars="aluno", var_name="prova", value_name="nota")
            print(longo[longo["aluno"] == "Bia"]["nota"].tolist())
         '''),
         "opcoes": ["[8, 6]", "[7, 9]", "[8]", "[7, 8, 9, 6]"],
         "correta": 0,
         "x": "No formato longo, filtrar uma pessoa traz todas as notas dela de uma vez, sem precisar saber quantas provas existem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"mes": ["jan", "fev"], "produto": ["x", "y"], "qtd": [3, 4]})
            t = df.pivot_table(index="mes", columns="produto", values="qtd", aggfunc="sum", fill_value=0)
            print(t.to_dict())
         '''),
         "opcoes": ["{'x': {'fev': 0, 'jan': 3}, 'y': {'fev': 4, 'jan': 0}}", "{'x': {'jan': 3}, 'y': {'fev': 4}}", "{'jan': {'x': 3, 'y': 0}, 'fev': {'x': 0, 'y': 4}}", "{'x': 3, 'y': 4}"],
         "correta": 0,
         "x": "<code>fill_value=0</code> preenche as combinações sem dados com 0, em vez de <code>NaN</code>. E o índice sai em ordem alfabética: fev antes de jan."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"dia": ["seg", "seg"], "turno": ["manhã", "manhã"], "vendas": [5, 3]})
            print(df.pivot(index="dia", columns="turno", values="vendas"))
         '''),
         "opcoes": ["ValueError", "turno  manhã\ndia\nseg        8", "turno  manhã\ndia\nseg        5", "(nada aparece)"],
         "correta": 0,
         "x": "<code>pivot</code> só reorganiza, não agrega: com duas linhas para o mesmo par (seg, manhã), ele não sabe qual usar e dá <code>ValueError</code>. Para somar, <code>pivot_table</code>."},
        {"k": "lacuna", "pergunta": "Complete para a tabela mostrar a média de cada loja.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "A", "B"], "mes": ["jan", "jan", "jan"], "v": [10, 30, 5]})
            t = df.pivot_table(index="loja", columns="mes", values="v", aggfunc="____")
            print(t["jan"].tolist())
         '''),
         "opcoes": ["mean", "sum", "max", "count"], "correta": 0, "saida": "[20.0, 5.0]",
         "x": "<code>aggfunc</code> escolhe como juntar os valores repetidos: <code>\"mean\"</code>, <code>\"sum\"</code>, <code>\"count\"</code>, <code>\"max\"</code>…"},
        {"k": "lacuna", "pergunta": "Complete para manter a cidade fixa e transformar os anos em linhas.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["Recife"], "2024": [10], "2025": [12]})
            longo = df.melt(____="cidade", var_name="ano", value_name="casos")
            print(longo["ano"].tolist())
         '''),
         "opcoes": ["id_vars", "value_vars", "index", "columns"], "correta": 0, "saida": "['2024', '2025']",
         "x": "<code>id_vars</code> são as colunas que identificam a linha e ficam como estão; as outras viram pares (nome da coluna, valor)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"dia": ["seg", "seg", "ter"], "turno": ["manhã", "manhã", "tarde"], "vendas": [5, 3, 4]})
            t = df.pivot(index="dia", columns="turno", values="vendas")
            print(t.loc["seg", "manhã"])
         '''),
         "linha": 3, "correcao": 't = df.pivot_table(index="dia", columns="turno", values="vendas", aggfunc="sum")', "saida": "8.0",
         "x": "Há duas vendas de segunda de manhã, e o <code>pivot</code> não junta repetidos: <code>ValueError</code>. A <code>pivot_table</code> soma as duas (5 + 3)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"aluno": ["Ana"], "p1": [7], "p2": [9]})
            longo = df.melt(id_vars="aluno")
            print(longo["nota"].mean())
         '''),
         "linha": 3, "correcao": 'longo = df.melt(id_vars="aluno", value_name="nota")', "saida": "8.0",
         "x": "Sem nomes, o <code>melt</code> cria as colunas <code>variable</code> e <code>value</code>. A coluna <code>nota</code> não existe: <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Qual tabela está no formato tidy (arrumado)?",
         "opcoes": ["Uma linha por observação (aluno e prova), com as colunas aluno, prova e nota", "Uma coluna para cada prova (p1, p2, p3…)", "Uma tabela separada para cada aluno", "Todas as notas numa célula só, separadas por vírgula"],
         "correta": 0,
         "x": "Tidy: cada variável numa coluna, cada observação numa linha. É o formato que <code>groupby</code>, gráficos e modelos esperam. O largo é bom para mostrar a pessoas."},
    ],

    # ------------------------------------------------------------------ Apply
    "Apply e funções vetorizadas": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["SP", "RJ", "MG"])
            print(s.map({"SP": "Sudeste", "RJ": "Sudeste"}).tolist())
         '''),
         "opcoes": ["['Sudeste', 'Sudeste', nan]", "['Sudeste', 'Sudeste', 'MG']", "['Sudeste', 'Sudeste']", "KeyError"],
         "correta": 0,
         "x": "<code>map</code> com dicionário troca cada valor pelo do dicionário. O que não está lá vira <code>NaN</code>, sem aviso: confira com <code>.isna().sum()</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["ana@email.com", "BIA@site.org"])
            print(s.str.lower().str.split("@").str[1].tolist())
         '''),
         "opcoes": ["['email.com', 'site.org']", "['ana', 'bia']", "['email.com', 'SITE.ORG']", "AttributeError"],
         "correta": 0,
         "x": "O <code>.str</code> aplica métodos de texto à coluna inteira, de forma vetorizada. Dá para encadear: minúsculas, dividir no @ e pegar a segunda parte."},
        {"k": "saida", "codigo": c('''
            import numpy as np
            import pandas as pd
            df = pd.DataFrame({"nota": [4, 7, 9]})
            df["situacao"] = np.where(df["nota"] >= 6, "aprovado", "reprovado")
            print(df["situacao"].tolist())
         '''),
         "opcoes": ["['reprovado', 'aprovado', 'aprovado']", "['aprovado', 'aprovado', 'aprovado']", "[False, True, True]", "['reprovado', 'reprovado', 'aprovado']"],
         "correta": 0,
         "x": "<code>np.where</code> resolve o se/senão para a coluna toda de uma vez, sem <code>apply</code> nem laço."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            idades = pd.Series([5, 17, 30, 70])
            faixas = pd.cut(idades, bins=[0, 12, 18, 60, 120], labels=["criança", "adolescente", "adulto", "idoso"])
            print(faixas.tolist())
         '''),
         "opcoes": ["['criança', 'adolescente', 'adulto', 'idoso']", "['criança', 'criança', 'adulto', 'idoso']", "[0, 1, 2, 3]", "['adolescente', 'adulto', 'idoso', 'idoso']"],
         "correta": 0,
         "x": "<code>pd.cut</code> transforma números em faixas. Cada faixa inclui o limite da direita: 17 cai em (12, 18], adolescente."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [10, 20], "qtd": [3, 1]})
            print(df.apply(lambda linha: linha["preco"] * linha["qtd"], axis=1).tolist())
         '''),
         "opcoes": ["[30, 20]", "[30, 30]", "[13, 21]", "KeyError"],
         "correta": 0,
         "x": "Com <code>axis=1</code>, o <code>apply</code> passa uma linha por vez. Funciona, mas <code>df[\"preco\"] * df[\"qtd\"]</code> faz o mesmo de forma vetorizada, muito mais rápido."},
        {"k": "lacuna", "pergunta": "Complete para tirar o mês de cada data.",
         "codigo": c('''
            import pandas as pd
            datas = pd.to_datetime(pd.Series(["2025-03-14", "2025-12-25"]))
            print(datas.____.month.tolist())
         '''),
         "opcoes": ["dt", "str", "date", "time"], "correta": 0, "saida": "[3, 12]",
         "x": "<code>.dt</code> é para datas o que <code>.str</code> é para textos: <code>.dt.month</code>, <code>.dt.dayofweek</code>, <code>.dt.year</code>…"},
        {"k": "lacuna", "pergunta": "Complete com a operação vetorizada que acrescenta 10% de imposto.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [10.0, 20.0]})
            df["com_imposto"] = df["preco"] ____ 1.1
            print(df["com_imposto"].round(1).tolist())
         '''),
         "opcoes": ["*", "+", ".apply(", "**"], "correta": 0, "saida": "[11.0, 22.0]",
         "x": "Contas direto na coluna são vetorizadas: valem para todas as linhas de uma vez. Nada de <code>apply</code> para isso."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            nomes = pd.Series(["ana", "bia"])
            print(nomes.upper().tolist())
         '''),
         "linha": 3, "correcao": "print(nomes.str.upper().tolist())", "saida": "['ANA', 'BIA']",
         "x": "A Series não tem <code>upper</code>: <code>AttributeError</code>. Os métodos de texto ficam no <code>.str</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 2], "b": [10, 20]})
            print(df.apply(lambda x: x["a"] + x["b"]).tolist())
         '''),
         "linha": 3, "correcao": 'print(df.apply(lambda x: x["a"] + x["b"], axis=1).tolist())', "saida": "[11, 22]",
         "x": "Sem <code>axis=1</code>, o <code>apply</code> passa uma coluna por vez, e não existe <code>x[\"a\"]</code> dentro de uma coluna: <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Você precisa calcular preço × quantidade numa tabela de 10 milhões de linhas. Qual é o melhor caminho?",
         "opcoes": ["A operação vetorizada: <code>df[\"preco\"] * df[\"qtd\"]</code>", "<code>df.apply(..., axis=1)</code>", "Um <code>for</code> com <code>iterrows()</code>", "Exportar para o Excel e voltar"],
         "correta": 0,
         "x": "Vetorizado primeiro. <code>apply</code> e laços chamam Python linha a linha e podem ser centenas de vezes mais lentos. Use-os só quando não houver jeito vetorizado."},
    ],

    # ------------------------------------------------------------------ Outliers
    "Outliers e duplicados": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 12, 13, 14, 15, 16, 100])
            q1, q3 = s.quantile(0.25), s.quantile(0.75)
            iqr = q3 - q1
            print(q1, q3, iqr)
         '''),
         "opcoes": ["12.5 15.5 3.0", "12 16 4", "10.0 100.0 90.0", "13.0 15.0 2.0"],
         "correta": 0,
         "x": "Q1 e Q3 limitam os 50% do meio, e o IQR é a distância entre eles. O 100 quase não mexe nos quartis: por isso a regra do IQR é robusta."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 12, 13, 14, 15, 16, 100])
            q1, q3 = s.quantile(0.25), s.quantile(0.75)
            iqr = q3 - q1
            limite = q3 + 1.5 * iqr
            print(s[s > limite].tolist())
         '''),
         "opcoes": ["[100]", "[16, 100]", "[]", "[10, 100]"],
         "correta": 0,
         "x": "Pela regra do IQR, é suspeito o que passa de Q3 + 1,5 × IQR (aqui, 20) ou fica abaixo de Q1 − 1,5 × IQR."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"email": ["a@x.com", "b@x.com", "a@x.com"], "compra": [10, 20, 10]})
            print(df.duplicated().sum(), len(df.drop_duplicates()))
         '''),
         "opcoes": ["1 2", "2 1", "0 3", "1 3"],
         "correta": 0,
         "x": "<code>duplicated()</code> marca as repetições (a primeira ocorrência não conta). Há 1 linha repetida; sem ela, sobram 2."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cliente": ["Ana", "Bia", "Ana"], "data": ["01/01", "02/01", "05/01"]})
            print(df.drop_duplicates(subset="cliente", keep="last")["data"].tolist())
         '''),
         "opcoes": ["['02/01', '05/01']", "['01/01', '02/01']", "['05/01']", "['01/01', '02/01', '05/01']"],
         "correta": 0,
         "x": "<code>subset</code> diz quais colunas definem a repetição; <code>keep=\"last\"</code> fica com o registro mais recente de cada cliente."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([3, 50, 7, -10])
            print(s.clip(lower=0, upper=20).tolist())
         '''),
         "opcoes": ["[3, 20, 7, 0]", "[3, 7]", "[0, 20, 0, 0]", "[3, 50, 7, -10]"],
         "correta": 0,
         "x": "<code>clip</code> limita os valores à faixa (\"winsorizar\"): o que passa do teto vira o teto. É o meio-termo entre remover e manter."},
        {"k": "lacuna", "pergunta": "Complete o z-score (quantos desvios padrão cada valor está da média).",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10.0, 12.0, 11.0, 13.0, 40.0])
            z = (s - s.mean()) / s.____()
            print(z.abs().round(1).max())
         '''),
         "opcoes": ["std", "mean", "max", "var"], "correta": 0, "saida": "1.8",
         "x": "z = (x − média) / desvio padrão. Repare: o 40 deu só 1,8, abaixo do corte usual de 3, porque com poucos dados o próprio outlier infla o desvio. Aí o IQR é mais confiável."},
        {"k": "lacuna", "pergunta": "Complete para considerar repetido quem tem o mesmo CPF, mesmo com o nome escrito diferente.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cpf": ["1", "2", "1"], "nome": ["Ana", "Bia", "ANA"]})
            print(len(df.drop_duplicates(____="cpf")))
         '''),
         "opcoes": ["subset", "keep", "columns", "on"], "correta": 0, "saida": "2",
         "x": "Sem <code>subset</code>, \"Ana\" e \"ANA\" deixam as linhas diferentes. Com <code>subset=\"cpf\"</code>, só a chave conta."},
        {"k": "erro", "pergunta": "O programa deveria apontar só o 100 como outlier. Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 12, 13, 14, 15, 16, 100])
            q1, q3 = s.quantile(0.25), s.quantile(0.25)
            iqr = q3 - q1
            print(s[s > q3 + 1.5 * iqr].tolist())
         '''),
         "linha": 3, "correcao": "q1, q3 = s.quantile(0.25), s.quantile(0.75)", "saida": "[100]",
         "x": "Com os dois quartis iguais, o IQR vira 0 e quase tudo parece outlier. O Q3 é o quantil 0,75."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"id": [1, 1, 2]})
            df.drop_duplicates()
            print(len(df))
         '''),
         "linha": 3, "correcao": "df = df.drop_duplicates()", "saida": "2",
         "x": "<code>drop_duplicates</code> devolve uma tabela nova e não mexe na original. Sem guardar o resultado, os duplicados continuam lá."},
        {"k": "conceito", "pergunta": "Num dataset de transações, um valor de 1.000.000 aparece entre compras de 50 a 500 reais. O que fazer?",
         "opcoes": ["Investigar: pode ser erro de digitação (corrigir ou remover) ou uma fraude real, justamente o sinal que você procura", "Remover sempre: outlier atrapalha", "Manter sem olhar", "Trocar pela média"],
         "correta": 0,
         "x": "Outlier impossível (idade 250) é erro. Outlier raro, mas possível, pode ser o caso mais importante da base. Primeiro entenda, depois decida."},
    ],

    # ------------------------------------------------------------------ Encoding
    "Encoding de variáveis categóricas": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cor": ["azul", "verde", "azul"]})
            print(pd.get_dummies(df, columns=["cor"]).columns.tolist())
         '''),
         "opcoes": ["['cor_azul', 'cor_verde']", "['cor']", "['azul', 'verde', 'azul']", "['cor_0', 'cor_1']"],
         "correta": 0,
         "x": "One-hot: uma coluna para cada categoria, com 1 (ou True) onde a linha tem aquela cor. Nenhuma ordem falsa entre as cores."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            d = pd.get_dummies(pd.Series(["sim", "não", "sim"]), dtype=int)
            print(d["sim"].tolist())
         '''),
         "opcoes": ["[1, 0, 1]", "[True, False, True]", "[0, 1, 0]", "['sim', 'não', 'sim']"],
         "correta": 0,
         "x": "Por padrão, as colunas do <code>get_dummies</code> saem como True/False; <code>dtype=int</code> dá 1 e 0, o que muitos modelos preferem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            esc = pd.Series(["médio", "fundamental", "superior"])
            ordem = {"fundamental": 0, "médio": 1, "superior": 2}
            print(esc.map(ordem).tolist())
         '''),
         "opcoes": ["[1, 0, 2]", "[0, 1, 2]", "[2, 1, 0]", "['médio', 'fundamental', 'superior']"],
         "correta": 0,
         "x": "Encoding ordinal só faz sentido quando a ordem é real, como na escolaridade. Você mesmo define a ordem num dicionário."},
        {"k": "saida", "pergunta": "Os códigos foram aprendidos no treino. Chega um dado novo, com um estado que o treino não tinha. O que aparece?",
         "codigo": c('''
            import pandas as pd
            treino = pd.Series(["SP", "RJ"])
            codigos = {uf: i for i, uf in enumerate(treino.unique())}
            novo = pd.Series(["RJ", "BA"])
            print(novo.map(codigos).tolist())
         '''),
         "opcoes": ["[1.0, nan]", "[1, 2]", "[0, 1]", "KeyError"],
         "correta": 0,
         "x": "Categoria nova vira <code>NaN</code>. Em produção isso sempre acontece: decida antes como tratar (uma categoria \"outros\", ou <code>handle_unknown=\"ignore\"</code> no scikit-learn)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            d = pd.get_dummies(pd.Series(["a", "b", "c"]), drop_first=True)
            print(d.columns.tolist())
         '''),
         "opcoes": ["['b', 'c']", "['a', 'b', 'c']", "['a', 'b']", "['c']"],
         "correta": 0,
         "x": "Com <code>drop_first=True</code>, a primeira categoria vira a referência: se b e c são 0, é a. Evita colunas redundantes em modelos lineares."},
        {"k": "lacuna", "pergunta": "Complete para codificar só a coluna plano, deixando a idade como está.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"plano": ["básico", "premium"], "idade": [30, 40]})
            print(pd.get_dummies(df, ____=["plano"]).columns.tolist())
         '''),
         "opcoes": ["columns", "drop_first", "values", "dtype"], "correta": 0, "saida": "['idade', 'plano_básico', 'plano_premium']",
         "x": "<code>columns=[...]</code> escolhe quais colunas viram one-hot. As numéricas seguem como estão."},
        {"k": "lacuna", "pergunta": "O dado novo só tem M e G, mas o modelo foi treinado com P, M e G. Complete para manter as três colunas.",
         "codigo": c('''
            import pandas as pd
            cats = ["P", "M", "G"]
            s = pd.Categorical(["M", "G"], categories=____)
            print(pd.get_dummies(s).columns.tolist())
         '''),
         "opcoes": ["cats", "None", "['M', 'G']", "s"], "correta": 0, "saida": "['P', 'M', 'G']",
         "x": "Fixando as categorias do treino, os dados novos geram sempre as mesmas colunas, na mesma ordem: o modelo não se perde."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            tamanho = pd.Series(["P", "M", "G"])
            ordem = {"P": 0, "M": 1, "g": 2}
            print(tamanho.map(ordem).tolist())
         '''),
         "linha": 3, "correcao": 'ordem = {"P": 0, "M": 1, "G": 2}', "saida": "[0, 1, 2]",
         "x": "\"g\" minúsculo não casa \"G\", e o G vira <code>NaN</code>, em silêncio. Depois de um <code>map</code>, confira se apareceram ausentes."},
        {"k": "erro", "pergunta": "O modelo precisa de uma tabela só com números. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            import pandas as pd
            X = pd.DataFrame({"cidade": ["Recife", "Natal"], "renda": [3000, 4000]})
            print(np.array(X, dtype=float).sum())
         '''),
         "linha": 3, "correcao": 'X = pd.get_dummies(pd.DataFrame({"cidade": ["Recife", "Natal"], "renda": [3000, 4000]}), dtype=float)', "saida": "7002.0",
         "x": "Texto não vira número sozinho: <code>ValueError: could not convert string to float</code>. Codifique as categorias antes (aqui, com one-hot)."},
        {"k": "conceito", "pergunta": "Por que não codificar a coluna \"cor\" como azul = 0, verde = 1, vermelho = 2?",
         "opcoes": ["O modelo entenderia uma ordem e distâncias que não existem (vermelho \"maior\" que azul); o one-hot evita isso", "Porque números ocupam mais memória", "Porque o pandas não deixa", "Não há problema: é o jeito certo"],
         "correta": 0,
         "x": "Com códigos 0, 1 e 2, um modelo linear trata vermelho como \"o dobro\" de verde. Ordinal só para ordem real (P &lt; M &lt; G)."},
    ],

    # ------------------------------------------------------------------ Coleta (opcional)
    "Web scraping e APIs": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            resposta = [{"id": 1, "autor": {"nome": "Ana", "pais": "BR"}},
                        {"id": 2, "autor": {"nome": "Bob", "pais": "US"}}]
            df = pd.json_normalize(resposta)
            print(df.columns.tolist())
         '''),
         "opcoes": ["['id', 'autor.nome', 'autor.pais']", "['id', 'autor']", "['nome', 'pais']", "['id', 'nome', 'pais']"],
         "correta": 0,
         "x": "<code>json_normalize</code> \"achata\" o JSON aninhado: cada campo de dentro vira uma coluna, com o caminho no nome."},
        {"k": "saida", "pergunta": "Simulação de uma API paginada (cada página é uma lista de itens). O que aparece?",
         "codigo": c('''
            paginas = {1: ["a", "b"], 2: ["c"], 3: []}
            todos, p = [], 1
            while True:
                itens = paginas[p]
                if not itens:
                    break
                todos.extend(itens)
                p += 1
            print(todos, p)
         '''),
         "opcoes": ["['a', 'b', 'c'] 3", "['a', 'b', 'c'] 2", "['a', 'b'] 1", "[['a', 'b'], ['c']] 3"],
         "correta": 0,
         "x": "Paginar é pedir página após página até vir uma vazia (ou até a API dizer que acabou). Na vida real, com uma pausa entre os pedidos."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            r = {"pedido": 7, "itens": [{"sku": "x", "qtd": 2}, {"sku": "y", "qtd": 1}]}
            df = pd.json_normalize(r, record_path="itens", meta="pedido")
            print(df.shape, df["pedido"].tolist())
         '''),
         "opcoes": ["(2, 3) [7, 7]", "(1, 2) [7]", "(2, 2) [7, 7]", "(3, 2) [7, 7, 7]"],
         "correta": 0,
         "x": "<code>record_path</code> abre a lista de itens (uma linha por item) e <code>meta</code> repete o número do pedido em cada linha."},
        {"k": "saida", "pergunta": "Uma API respondeu \"muitas requisições\". O programa vai esperar mais a cada nova tentativa. Quanto espera, em segundos?",
         "codigo": c('''
            esperas = [2 ** tentativa for tentativa in range(4)]
            print(esperas, sum(esperas))
         '''),
         "opcoes": ["[1, 2, 4, 8] 15", "[2, 4, 6, 8] 20", "[0, 1, 2, 3] 6", "[2, 4, 8, 16] 30"],
         "correta": 0,
         "x": "Espera exponencial (<i>backoff</i>): 1, 2, 4, 8 segundos… Dá tempo para o servidor se recuperar, sem martelar a API."},
        {"k": "lacuna", "pergunta": "Complete para transformar a lista de registros numa tabela.",
         "codigo": c('''
            import pandas as pd
            dados = [{"nome": "Ana", "idade": 30}, {"nome": "Bia", "idade": 25}]
            df = pd.____(dados)
            print(df.shape)
         '''),
         "opcoes": ["DataFrame", "Series", "read_json", "concat"], "correta": 0, "saida": "(2, 2)",
         "x": "Uma lista de dicionários (formato comum de API) vira DataFrame direto: cada dicionário é uma linha, cada chave uma coluna."},
        {"k": "lacuna", "pergunta": "Complete para montar a URL com os parâmetros da busca.",
         "codigo": c('''
            from urllib.parse import urlencode
            params = {"cidade": "Recife", "pagina": 2}
            print("https://api.exemplo.com/busca?" + urlencode(____))
         '''),
         "opcoes": ["params", "params.keys()", "str(params)", '"params"'], "correta": 0, "saida": "https://api.exemplo.com/busca?cidade=Recife&pagina=2",
         "x": "<code>urlencode</code> transforma o dicionário em <code>chave=valor&amp;chave=valor</code> e cuida dos caracteres especiais. O <code>requests</code> faz isso sozinho com <code>params=</code>."},
        {"k": "erro", "codigo": c('''
            itens = [{"titulo": "A", "preco": 10}, {"titulo": "B"}]
            precos = [i["preco"] for i in itens]
            print(precos)
         '''),
         "linha": 2, "correcao": 'precos = [i.get("preco") for i in itens]', "saida": "[10, None]",
         "x": "Em respostas de API, campos opcionais faltam às vezes: <code>KeyError</code>. Com <code>.get</code>, o campo ausente vira <code>None</code>, que depois vira <code>NaN</code> no pandas."},
        {"k": "erro", "pergunta": "A coleta deveria parar na página vazia, mas nunca termina. Em qual linha está o erro?",
         "codigo": c('''
            paginas = {1: ["a"], 2: ["b"], 3: []}
            todos = []
            p = 1
            while paginas.get(p):
                todos.extend(paginas[p])
                p + 1
            print(todos)
         '''),
         "linha": 6, "correcao": "    p += 1", "saida": "['a', 'b']",
         "x": "<code>p + 1</code> calcula, mas não guarda: <code>p</code> continua 1, e o laço pede a mesma página para sempre. Na vida real, isso martelaria a API."},
        {"k": "conceito", "pergunta": "A API respondeu com o código 429. O que significa e o que fazer?",
         "opcoes": ["Muitas requisições: espere (respeite o <code>Retry-After</code>, se vier) e diminua o ritmo", "A página não existe", "Sucesso: os dados chegaram", "O servidor caiu: tente sem parar"],
         "correta": 0,
         "x": "429 é <i>Too Many Requests</i>: você passou do limite de uso. Pausas entre os pedidos e espera exponencial evitam esse erro."},
        {"k": "conceito", "pergunta": "Por que salvar as respostas brutas (o JSON original) antes de transformar em tabela?",
         "opcoes": ["Se a transformação tiver um erro, você refaz sem pedir tudo de novo à API", "Porque o JSON é mais bonito", "Porque o pandas exige", "Para ocupar mais espaço"],
         "correta": 0,
         "x": "Coletar é lento e caro (limites, pausas). Guardar o bruto separa a coleta da limpeza: você pode errar e refazer a limpeza à vontade."},
    ],

    # ------------------------------------------------------------------ SQLite
    "SQLite e SQLAlchemy": [
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE notas (aluno TEXT, nota REAL)")
            con.executemany("INSERT INTO notas VALUES (?, ?)", [("Ana", 8.5), ("Bia", 9.0)])
            con.commit()
            print(con.execute("SELECT AVG(nota) FROM notas").fetchone())
         '''),
         "opcoes": ["(8.75,)", "8.75", "[(8.75,)]", "(17.5,)"],
         "correta": 0,
         "x": "<code>fetchone()</code> devolve só a primeira linha, como tupla, mesmo com uma coluna só: <code>(8.75,)</code>."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE t (x INT)")
            con.commit()
            con.execute("INSERT INTO t VALUES (1)")
            con.rollback()
            print(con.execute("SELECT COUNT(*) FROM t").fetchone()[0])
         '''),
         "opcoes": ["0", "1", "None", "sqlite3.Error"],
         "correta": 0,
         "x": "Sem <code>commit</code>, a inserção fica pendente, e o <code>rollback</code> a desfaz. É a transação: ou tudo é confirmado, ou nada fica."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE t (x INT)")
            try:
                with con:
                    con.execute("INSERT INTO t VALUES (1)")
                    con.execute("INSERT INTO t VALUES ('a', 'b')")
            except sqlite3.Error as e:
                print(type(e).__name__)
            print(con.execute("SELECT COUNT(*) FROM t").fetchone()[0])
         '''),
         "opcoes": ["OperationalError\n0", "OperationalError\n1", "1", "0"],
         "correta": 0,
         "x": "O <code>with con:</code> confirma se tudo der certo e desfaz tudo se algo falhar. O primeiro INSERT funcionou, mas foi desfeito junto com o segundo."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            import pandas as pd
            con = sqlite3.connect(":memory:")
            pd.DataFrame({"loja": ["A", "B", "A"], "v": [1, 2, 3]}).to_sql("vendas", con, index=False)
            df = pd.read_sql("SELECT loja, SUM(v) AS total FROM vendas GROUP BY loja", con)
            print(df["total"].tolist())
         '''),
         "opcoes": ["[4, 2]", "[1, 2, 3]", "[6]", "[2, 4]"],
         "correta": 0,
         "x": "<code>to_sql</code> grava o DataFrame como tabela e <code>read_sql</code> traz o resultado de uma consulta como DataFrame: pandas e banco conversando."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE p (n TEXT)")
            con.executemany("INSERT INTO p VALUES (?)", [("x",), ("y",)])
            cur = con.execute("SELECT n FROM p ORDER BY n")
            print(cur.fetchone(), cur.fetchall())
         '''),
         "opcoes": ["('x',) [('y',)]", "('x',) [('x',), ('y',)]", "x y", "[('x',)] [('y',)]"],
         "correta": 0,
         "x": "O cursor anda pelo resultado: <code>fetchone</code> pega a próxima linha e <code>fetchall</code>, todas as que ainda restam."},
        {"k": "lacuna", "pergunta": "Complete para inserir várias linhas de uma vez.",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE t (x INT)")
            con.____("INSERT INTO t VALUES (?)", [(1,), (2,), (3,)])
            print(con.execute("SELECT SUM(x) FROM t").fetchone()[0])
         '''),
         "opcoes": ["executemany", "execute", "executescript", "insert"], "correta": 0, "saida": "6",
         "x": "<code>executemany</code> roda o mesmo comando para cada tupla da lista: rápido e seguro, com parâmetros."},
        {"k": "lacuna", "pergunta": "Complete para a inserção sobreviver ao rollback.",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE t (x INT)")
            con.execute("INSERT INTO t VALUES (5)")
            con.____()
            con.rollback()
            print(con.execute("SELECT COUNT(*) FROM t").fetchone()[0])
         '''),
         "opcoes": ["commit", "close", "rollback", "cursor"], "correta": 0, "saida": "1",
         "x": "<code>commit</code> confirma de vez. Depois dele, o <code>rollback</code> não tem mais nada para desfazer."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE u (nome TEXT)")
            nome = "Ana"
            con.execute(f"INSERT INTO u VALUES ({nome})")
            print(con.execute("SELECT nome FROM u").fetchall())
         '''),
         "linha": 5, "correcao": 'con.execute("INSERT INTO u VALUES (?)", (nome,))', "saida": "[('Ana',)]",
         "x": "A f-string monta <code>VALUES (Ana)</code>, sem aspas, e o banco procura uma coluna chamada Ana: <code>OperationalError</code>. Parâmetros com <code>?</code> resolvem isso e a SQL injection."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE u (nome TEXT)")
            con.execute("INSERT INTO u VALUES (?)", ("Ana"))
            print(con.execute("SELECT COUNT(*) FROM u").fetchone()[0])
         '''),
         "linha": 4, "correcao": 'con.execute("INSERT INTO u VALUES (?)", ("Ana",))', "saida": "1",
         "x": "<code>(\"Ana\")</code> é só um texto entre parênteses, e o sqlite3 o lê como 3 valores (A, n, a): <code>ProgrammingError</code>. Tupla de um item leva vírgula: <code>(\"Ana\",)</code>."},
        {"k": "conceito", "pergunta": "Para que serve esta linha do SQLAlchemy?",
         "codigo": 'engine = create_engine("sqlite:///loja.db")',
         "opcoes": ["Cria a conexão com o banco a partir de um endereço; trocar SQLite por PostgreSQL é só mudar esse endereço", "Cria um banco na nuvem", "Converte o banco para CSV", "Apaga o banco antigo"],
         "correta": 0,
         "x": "Com o <code>engine</code>, o pandas lê e grava (<code>pd.read_sql(consulta, engine)</code>), e o mesmo código serve para outros bancos."},
    ],

    # ------------------------------------------------------------------ SQL avançado
    "SQL avançado: subconsultas e window functions": [
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (vendedor TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("Ana", 50), ("Bia", 80), ("Caio", 65)])
            sql = "SELECT vendedor, ROW_NUMBER() OVER (ORDER BY valor DESC) FROM v ORDER BY vendedor"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('Ana', 3), ('Bia', 1), ('Caio', 2)]", "[('Ana', 1), ('Bia', 2), ('Caio', 3)]", "[('Bia', 1), ('Caio', 2), ('Ana', 3)]", "[('Ana', 50), ('Bia', 80), ('Caio', 65)]"],
         "correta": 0,
         "x": "<code>ROW_NUMBER() OVER (ORDER BY valor DESC)</code> numera pela ordem de valor (Bia em 1º), mas o resultado sai na ordem do <code>ORDER BY</code> final, por nome."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (vendedor TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("Ana", 80), ("Bia", 80), ("Caio", 65)])
            sql = "SELECT vendedor, RANK() OVER (ORDER BY valor DESC) FROM v ORDER BY vendedor"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('Ana', 1), ('Bia', 1), ('Caio', 3)]", "[('Ana', 1), ('Bia', 2), ('Caio', 3)]", "[('Ana', 1), ('Bia', 1), ('Caio', 2)]", "[('Ana', 2), ('Bia', 1), ('Caio', 3)]"],
         "correta": 0,
         "x": "No empate, <code>RANK</code> dá a mesma posição e pula a seguinte (1, 1, 3). <code>ROW_NUMBER</code> desempataria e <code>DENSE_RANK</code> não pularia (1, 1, 2)."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE m (mes INT, receita INT)")
            con.executemany("INSERT INTO m VALUES (?, ?)", [(1, 100), (2, 130), (3, 120)])
            sql = "SELECT mes, receita - LAG(receita) OVER (ORDER BY mes) FROM m"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[(1, None), (2, 30), (3, -10)]", "[(1, 0), (2, 30), (3, -10)]", "[(2, 30), (3, -10)]", "[(1, 100), (2, 130), (3, 120)]"],
         "correta": 0,
         "x": "<code>LAG</code> traz o valor da linha anterior (o mês passado). O primeiro mês não tem anterior: NULL, que no Python vira <code>None</code>."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (loja TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("A", 10), ("A", 30), ("B", 5)])
            sql = "SELECT loja, valor, SUM(valor) OVER (PARTITION BY loja) FROM v ORDER BY loja, valor"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A', 10, 40), ('A', 30, 40), ('B', 5, 5)]", "[('A', 40), ('B', 5)]", "[('A', 10, 45), ('A', 30, 45), ('B', 5, 45)]", "[('A', 10, 10), ('A', 30, 40), ('B', 5, 5)]"],
         "correta": 0,
         "x": "A window calcula o total de cada loja sem juntar as linhas: cada venda continua lá, com o total da loja ao lado. Ótimo para calcular a participação de cada venda."},
        {"k": "saida", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (loja TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("A", 10), ("A", 30), ("B", 5)])
            sql = """
            WITH totais AS (SELECT loja, SUM(valor) AS total FROM v GROUP BY loja)
            SELECT loja FROM totais WHERE total > 20
            """
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["[('A',)]", "[('A',), ('B',)]", "[('A', 40)]", "[]"],
         "correta": 0,
         "x": "A CTE (<code>WITH</code>) dá nome a um passo intermediário: primeiro os totais por loja, depois o filtro sobre eles. A consulta fica legível, em etapas."},
        {"k": "lacuna", "pergunta": "Complete para o ranking recomeçar em cada loja.",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (loja TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("A", 10), ("A", 30), ("B", 5)])
            sql = "SELECT loja, valor, RANK() OVER (____ loja ORDER BY valor DESC) FROM v ORDER BY loja, valor DESC"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["PARTITION BY", "GROUP BY", "ORDER BY", "WHERE"], "correta": 0, "saida": "[('A', 30, 1), ('A', 10, 2), ('B', 5, 1)]",
         "x": "<code>PARTITION BY</code> define os grupos da window: cada loja tem o seu próprio 1º lugar. É o \"top N por grupo\"."},
        {"k": "lacuna", "pergunta": "Complete a subconsulta para listar quem gastou acima da média.",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (cliente TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("Ana", 10), ("Bia", 90), ("Caio", 50)])
            sql = "SELECT cliente FROM v WHERE valor > (SELECT ____(valor) FROM v)"
            print(con.execute(sql).fetchall())
         '''),
         "opcoes": ["AVG", "MAX", "MIN", "COUNT"], "correta": 0, "saida": "[('Bia',)]",
         "x": "A subconsulta entre parênteses calcula um número (a média, 50), e a consulta de fora compara cada linha com ele."},
        {"k": "erro", "pergunta": "A consulta deveria trazer o 1º colocado. Em qual linha está o erro?",
         "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE v (vendedor TEXT, valor INT)")
            con.executemany("INSERT INTO v VALUES (?, ?)", [("Ana", 50), ("Bia", 80)])
            sql = "SELECT vendedor FROM v WHERE ROW_NUMBER() OVER (ORDER BY valor DESC) = 1"
            print(con.execute(sql).fetchall())
         '''),
         "linha": 5, "correcao": 'sql = "WITH r AS (SELECT vendedor, ROW_NUMBER() OVER (ORDER BY valor DESC) AS pos FROM v) SELECT vendedor FROM r WHERE pos = 1"', "saida": "[('Bia',)]",
         "x": "Window functions são calculadas depois do <code>WHERE</code>, então não dá para filtrar por elas ali: <code>OperationalError</code>. Calcule numa CTE e filtre depois."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE m (mes INT, receita INT)")
            con.executemany("INSERT INTO m VALUES (?, ?)", [(1, 100), (2, 130), (3, 120)])
            sql = "SELECT mes, LAG(receita) FROM m"
            print(con.execute(sql).fetchall())
         '''),
         "linha": 5, "correcao": 'sql = "SELECT mes, LAG(receita) OVER (ORDER BY mes) FROM m"', "saida": "[(1, None), (2, 100), (3, 130)]",
         "x": "<code>LAG</code> é uma window function: precisa do <code>OVER (...)</code> dizendo a ordem. Sem ele, o banco acusa uso errado: <code>OperationalError</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>GROUP BY</code> e uma window function com <code>PARTITION BY</code>?",
         "opcoes": ["<code>GROUP BY</code> junta as linhas de cada grupo numa só; a window calcula por grupo, mas mantém todas as linhas", "São iguais", "A window só funciona com uma tabela", "<code>GROUP BY</code> é mais novo e substitui a window"],
         "correta": 0,
         "x": "Precisa do total por loja e também de cada venda, lado a lado? Window. Só do total por loja? <code>GROUP BY</code>."},
    ],

    # ------------------------------------------------------------------ Parquet
    "Formato Parquet": [
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["SP", "RJ", "SP", "SP"]).astype("category")
            print(s.cat.categories.tolist(), s.cat.codes.tolist())
         '''),
         "opcoes": ["['RJ', 'SP'] [1, 0, 1, 1]", "['SP', 'RJ'] [0, 1, 0, 0]", "['SP', 'RJ', 'SP', 'SP'] [0, 1, 2, 3]", "['RJ', 'SP'] [0, 1, 0, 0]"],
         "correta": 0,
         "x": "O tipo <code>category</code> guarda a lista de categorias uma vez e, em cada linha, só um código pequeno. Textos muito repetidos ocupam bem menos memória, no pandas e no Parquet."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["SP", "RJ"] * 50000)
            print(len(s), s.nunique())
         '''),
         "opcoes": ["100000 2", "2 100000", "50000 2", "100000 100000"],
         "correta": 0,
         "x": "100 mil linhas com só 2 valores distintos: o caso ideal para <code>category</code> e para a compressão por coluna do Parquet, que guarda valores repetidos de um jeito compacto."},
        {"k": "conceito", "pergunta": "Um CSV de 2 GB virou um Parquet de 300 MB. O que explica a diferença?",
         "opcoes": ["O Parquet guarda os dados por coluna e comprime: valores parecidos ficam juntos e comprimem muito bem", "O Parquet apaga as linhas repetidas", "O Parquet arredonda os números", "Foi um erro: os dados se perderam"],
         "correta": 0,
         "x": "Além de menor, o Parquet guarda os números em binário, sem converter para texto. Por isso também é mais rápido de ler."},
        {"k": "conceito", "pergunta": "O que o <code>columns</code> faz nesta leitura?",
         "codigo": 'df = pd.read_parquet("vendas.parquet", columns=["data", "valor"])',
         "opcoes": ["Lê do disco só essas duas colunas, sem carregar as outras", "Lê tudo e depois apaga as outras colunas", "Renomeia as colunas", "Cria duas colunas novas"],
         "correta": 0,
         "x": "Como os dados estão guardados por coluna, o Parquet pula o resto. Numa tabela com 200 colunas, ler 2 é muito mais rápido."},
        {"k": "conceito", "pergunta": "Você gravou um DataFrame em CSV e, ao ler de volta, a coluna de datas virou texto. E com o Parquet?",
         "opcoes": ["As datas voltam como datas: o Parquet guarda o tipo de cada coluna", "Também viram texto", "Viram números", "O Parquet não aceita datas"],
         "correta": 0,
         "x": "No CSV tudo é texto, e cada leitura adivinha os tipos de novo. O Parquet preserva datas, inteiros, categorias e floats."},
        {"k": "conceito", "pergunta": "Você vai mandar uma tabela pequena para alguém abrir no Excel. Qual formato?",
         "opcoes": ["CSV (ou Excel): qualquer programa abre", "Parquet, sempre", "Pickle", "JSON aninhado"],
         "correta": 0,
         "x": "Parquet brilha em dados grandes e em pipelines. Para troca simples com pessoas e planilhas, o CSV continua imbatível."},
        {"k": "conceito", "pergunta": "O que é armazenamento por coluna?",
         "opcoes": ["Os valores de cada coluna ficam juntos no arquivo; somar uma coluna não exige ler as outras", "Cada coluna fica num arquivo separado na área de trabalho", "As linhas ficam em ordem alfabética", "Uma planilha com uma coluna só"],
         "correta": 0,
         "x": "No CSV, cada linha guarda todas as colunas juntas (por linha). Análises costumam usar poucas colunas de muitas linhas, e é aí que o colunar vence."},
        {"k": "conceito", "pergunta": "Ao gravar, apareceu este erro. O que fazer?",
         "codigo": c('''
            df.to_parquet("saida.parquet")
            # ImportError: Unable to find a usable engine; tried using: 'pyarrow', 'fastparquet'.
         '''),
         "opcoes": ["Instalar o motor de Parquet: <code>pip install pyarrow</code>", "Trocar a extensão para .csv", "Atualizar o Windows", "Reinstalar o pandas"],
         "correta": 0,
         "x": "O pandas usa uma biblioteca por baixo para ler e gravar Parquet, e o <code>pyarrow</code> é a mais comum. Lembre de colocá-la no <code>requirements.txt</code>."},
        {"k": "conceito", "pergunta": "Por que o Parquet é tão usado em datasets de ML (Hugging Face, data lakes)?",
         "opcoes": ["Lê rápido, ocupa pouco, preserva os tipos e permite ler só parte das colunas", "Porque é o único formato que o Python lê", "Porque é mais fácil de editar à mão", "Porque não precisa de biblioteca"],
         "correta": 0,
         "x": "Com milhões de exemplos, cada GB economizado e cada coluna não lida fazem diferença no tempo e no custo."},
        {"k": "conceito", "pergunta": "Por que esta conversão economiza memória numa coluna com a UF de milhões de clientes?",
         "codigo": 'df["uf"] = df["uf"].astype("category")',
         "opcoes": ["Cada texto repetido vira um código pequeno que aponta para a lista de 27 UFs", "Porque apaga as UFs repetidas", "Porque transforma as UFs em letras minúsculas", "Não economiza nada"],
         "correta": 0,
         "x": "Em vez de guardar \"SP\" milhões de vezes, guarda \"SP\" uma vez e um número em cada linha. O Parquet preserva esse tipo ao gravar."},
    ],

    # ------------------------------------------------------------------ Plotly
    "Plotly e gráficos interativos": [
        {"k": "conceito", "pergunta": "Neste gráfico, o que o <code>size=\"pop\"</code> faz?",
         "codigo": 'px.scatter(df, x="gdpPercap", y="lifeExp", size="pop", color="continent")',
         "opcoes": ["O tamanho de cada bolha mostra a população do país", "Filtra os países maiores", "Muda o tamanho da figura", "Ordena os pontos pela população"],
         "correta": 0,
         "x": "Com x, y, cor e tamanho, um único gráfico mostra quatro informações. É a força do gráfico de bolhas."},
        {"k": "conceito", "pergunta": "Para que serve o <code>hover_name=\"country\"</code>?",
         "codigo": 'px.scatter(df, x="gdpPercap", y="lifeExp", hover_name="country")',
         "opcoes": ["Ao passar o mouse sobre um ponto, o nome do país aparece no destaque do balão", "Escreve o nome de todos os países no gráfico", "Ordena os países", "Mostra só um país"],
         "correta": 0,
         "x": "A interatividade deixa o gráfico limpo: o detalhe só aparece quando alguém pede, passando o mouse."},
        {"k": "conceito", "pergunta": "O que o <code>animation_frame=\"year\"</code> cria?",
         "opcoes": ["Uma animação com um quadro por ano e um botão de play", "Um gráfico para cada ano, lado a lado", "Uma linha do tempo estática", "Um filtro que mostra só o último ano"],
         "correta": 0,
         "x": "Ver os pontos se moverem ano a ano conta a história da mudança, mas cuidado: animação é ótima numa tela e inútil num PDF."},
        {"k": "conceito", "pergunta": "O que esta linha produz?",
         "codigo": 'fig.write_html("grafico.html")',
         "opcoes": ["Um arquivo HTML com o gráfico interativo, que abre em qualquer navegador, sem Python", "Uma imagem PNG", "Uma página publicada na internet", "Um arquivo do Excel"],
         "correta": 0,
         "x": "É o jeito mais simples de compartilhar: manda o arquivo, e quem abrir pode passar o mouse, dar zoom e filtrar."},
        {"k": "conceito", "pergunta": "Para que serve o <code>log_x=True</code> num gráfico de renda por país?",
         "opcoes": ["Usa escala logarítmica no eixo x, espalhando valores que vão de centenas a centenas de milhares", "Esconde os valores pequenos", "Salva um log do gráfico", "Inverte o eixo x"],
         "correta": 0,
         "x": "Sem log, os países ricos esticam o eixo e todos os outros se espremem num canto. Com log, cada \"vezes 10\" ocupa o mesmo espaço."},
        {"k": "conceito", "pergunta": "Num relatório que vai ser impresso, o gráfico interativo ajuda?",
         "opcoes": ["Não: a interatividade some no papel; use um gráfico estático (ou exporte a imagem)", "Sim, sempre", "Sim, se tiver animação", "Só se for colorido"],
         "correta": 0,
         "x": "Interativo é para explorar na tela e em dashboards. No papel ou num slide, ganha o estático bem pensado, com a mensagem no título."},
        {"k": "conceito", "pergunta": "O que este gráfico mostra?",
         "codigo": 'px.line(df, x="data", y="vendas", color="produto")',
         "opcoes": ["Uma linha de vendas ao longo do tempo para cada produto, com cores diferentes", "A soma de todos os produtos numa linha só", "Barras de vendas por produto", "Uma tabela"],
         "correta": 0,
         "x": "O <code>color</code> separa os grupos. Com o dado em formato longo (data, produto, vendas), é uma linha de código."},
        {"k": "conceito", "pergunta": "Para que serve o <code>update_layout</code>?",
         "codigo": 'fig.update_layout(title="Vendas por mês", xaxis_title="Mês", yaxis_title="Reais")',
         "opcoes": ["Ajustar título, nomes dos eixos e outras configurações da aparência", "Atualizar os dados do gráfico", "Recarregar a página", "Trocar o tipo de gráfico"],
         "correta": 0,
         "x": "Os dados vêm no <code>px.algo(...)</code>; a aparência se ajusta depois, com <code>update_layout</code> e afins."},
        {"k": "conceito", "pergunta": "O que <code>nbins=20</code> faz neste histograma?",
         "codigo": 'px.histogram(df, x="idade", nbins=20)',
         "opcoes": ["Divide as idades em cerca de 20 faixas", "Mostra só 20 pessoas", "Limita a idade a 20 anos", "Cria 20 gráficos"],
         "correta": 0,
         "x": "É o mesmo papel do <code>bins</code> do Matplotlib: poucas faixas escondem detalhes; faixas demais viram ruído."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>plotly.express</code> e <code>plotly.graph_objects</code>?",
         "opcoes": ["O express cria o gráfico em uma linha a partir de um DataFrame; o graph_objects dá controle fino, peça por peça", "São bibliotecas sem relação", "O graph_objects só faz mapas", "O express não é interativo"],
         "correta": 0,
         "x": "Comece pelo express; ele já devolve uma figura de graph_objects, que você pode ajustar quando precisar."},
    ],

    # ------------------------------------------------------------------ Reprodutibilidade
    "Notebooks reprodutíveis": [
        {"k": "saida", "codigo": c('''
            import numpy as np
            a = np.random.default_rng(42).integers(0, 100, 3)
            b = np.random.default_rng(42).integers(0, 100, 3)
            print((a == b).all())
         '''),
         "opcoes": ["True", "False", "[ True  True  True]", "Não dá para saber"],
         "correta": 0,
         "x": "Mesma semente, mesma sequência de números \"aleatórios\". É o que permite outra pessoa chegar exatamente ao seu resultado."},
        {"k": "saida", "codigo": c('''
            import random
            random.seed(7)
            primeira = random.random()
            segunda = random.random()
            random.seed(7)
            print(random.random() == primeira, random.random() == segunda)
         '''),
         "opcoes": ["True True", "True False", "False False", "False True"],
         "correta": 0,
         "x": "Fixar a semente de novo reinicia a sequência do começo: a 1ª e a 2ª chamadas se repetem, na mesma ordem."},
        {"k": "saida", "codigo": c('''
            import random
            dados = list(range(5))
            random.Random(0).shuffle(dados)
            copia = list(range(5))
            random.Random(0).shuffle(copia)
            print(dados == copia)
         '''),
         "opcoes": ["True", "False", "[0, 1, 2, 3, 4]", "None"],
         "correta": 0,
         "x": "Embaralhar com um gerador de semente fixa dá sempre a mesma ordem. Vale para dividir treino e teste (<code>random_state</code> no scikit-learn)."},
        {"k": "saida", "codigo": c('''
            linhas = ["pandas==2.2.2", "numpy==1.26.4", "scikit-learn"]
            sem_versao = [l for l in linhas if "==" not in l]
            print(sem_versao)
         '''),
         "opcoes": ["['scikit-learn']", "['pandas==2.2.2', 'numpy==1.26.4']", "[]", "['scikit-learn', 'numpy==1.26.4']"],
         "correta": 0,
         "x": "Dependência sem versão fixa instala \"a mais nova\" de cada vez, e o mesmo código pode dar outro resultado (ou quebrar) daqui a um ano."},
        {"k": "saida", "codigo": c('''
            import random
            random.seed(1)
            x = [random.randint(1, 6) for _ in range(5)]
            random.seed(2)
            y = [random.randint(1, 6) for _ in range(5)]
            print(x == y)
         '''),
         "opcoes": ["False", "True", "Não dá para saber", "None"],
         "correta": 0,
         "x": "Sementes diferentes dão sequências diferentes. Por isso, ao reportar um resultado, diga qual semente usou (ou rode com várias)."},
        {"k": "lacuna", "pergunta": "Complete com a semente que reproduz esta saída.",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(____)
            print(rng.integers(0, 10, 3))
         '''),
         "opcoes": ["42", "-1", "0", "rng"], "correta": 0, "saida": "[0 7 6]",
         "x": "A mesma semente reproduz exatamente os mesmos números em qualquer máquina. Qual número usar não importa; importa fixá-lo e registrá-lo."},
        {"k": "lacuna", "pergunta": "Complete para os dois sorteios saírem iguais.",
         "codigo": c('''
            import random
            random.____(10)
            a = random.randint(1, 1000)
            random.seed(10)
            b = random.randint(1, 1000)
            print(a == b)
         '''),
         "opcoes": ["seed", "shuffle", "choice", "random"], "correta": 0, "saida": "True",
         "x": "<code>random.seed</code> fixa o ponto de partida do gerador. No NumPy, o jeito moderno é <code>np.random.default_rng(semente)</code>."},
        {"k": "erro", "pergunta": "As três amostras deveriam ser diferentes, mas saem todas iguais. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            amostras = []
            for i in range(3):
                rng = np.random.default_rng(42)
                amostras.append(int(rng.integers(0, 100)))
            print(len(set(amostras)))
         '''),
         "linha": 4, "correcao": "    rng = np.random.default_rng(42 + i)", "saida": "3",
         "x": "Recriar o gerador com a mesma semente em cada volta repete o mesmo número. Crie uma vez fora do laço, ou use uma semente diferente (mas fixa) por repetição."},
        {"k": "erro", "pergunta": "No notebook funcionava, mas depois de reiniciar o kernel quebrou. Em qual linha está o erro?",
         "codigo": c('''
            def normalizar(v):
                return [x / maximo for x in v]

            print(normalizar([2, 4]))
         '''),
         "linha": 2, "correcao": "    return [x / max(v) for x in v]", "saida": "[0.5, 1.0]",
         "x": "A função dependia de uma variável <code>maximo</code> criada em outra célula (estado escondido). Ao reiniciar, ela não existe: <code>NameError</code>. Funções devem receber o que usam."},
        {"k": "conceito", "pergunta": "Seu modelo deu 91% de acurácia com a semente 42. Como reportar de forma honesta?",
         "opcoes": ["Rodar com várias sementes e mostrar a média e a variação (ex.: 90,2% ± 0,8)", "Reportar só o 91%", "Testar sementes até achar a melhor e reportar essa", "Não falar da semente"],
         "correta": 0,
         "x": "Um número só pode ser sorte da semente. Média e variação mostram o que dá para esperar de verdade."},
    ],

    # ------------------------------------------------------------------ Storytelling
    "Storytelling com dados": [
        {"k": "conceito", "pergunta": "Qual é o melhor título para um gráfico numa apresentação?",
         "opcoes": ["\"Vendas caíram 18% depois do aumento de preço\"", "\"Vendas por mês\"", "\"Gráfico 1\"", "\"Análise de dados de vendas 2025\""],
         "correta": 0,
         "x": "O título diz a conclusão. Quem só ler o título já sai com a mensagem; o gráfico vira a prova."},
        {"k": "conceito", "pergunta": "Qual estrutura funciona bem numa apresentação de dados?",
         "opcoes": ["Contexto, descoberta e ação", "Todos os gráficos que você fez, na ordem em que fez", "Só tabelas, para ninguém duvidar", "Conclusão no último slide, como surpresa"],
         "correta": 0,
         "x": "Contexto (qual era a pergunta), descoberta (o que os dados mostram) e ação (o que fazer). Sem a ação, a análise não muda nada."},
        {"k": "conceito", "pergunta": "Um gráfico tem 8 linhas, mas só uma importa para a mensagem. Como destacá-la?",
         "opcoes": ["Pintar só ela com uma cor forte e deixar as outras em cinza", "Usar 8 cores bem vivas", "Aumentar todas as linhas", "Colocar 8 legendas"],
         "correta": 0,
         "x": "Cor é atenção. Gastá-la só onde importa guia o olhar sem esforço."},
        {"k": "conceito", "pergunta": "O que tirar de um gráfico para ele comunicar melhor?",
         "opcoes": ["Grades pesadas, efeitos 3D, cores sem significado e legendas desnecessárias", "O título", "Os rótulos dos eixos", "Os dados"],
         "correta": 0,
         "x": "Cada elemento que não sustenta a mensagem compete com ela. Menos enfeite, mais clareza."},
        {"k": "conceito", "pergunta": "Você vai apresentar para a diretoria. O que muda em relação à apresentação para o time técnico?",
         "opcoes": ["O impacto e a recomendação vêm primeiro; o detalhe técnico fica de apoio, para quem perguntar", "Nada: a mesma apresentação serve para todos", "Mais código nos slides", "Mais tabelas e menos gráficos"],
         "correta": 0,
         "x": "Pense em quem ouve: o que essa pessoa precisa decidir e com que informação."},
        {"k": "conceito", "pergunta": "Você mostrou que os cancelamentos sobem no 3º mês de assinatura. Qual é o melhor fechamento?",
         "opcoes": ["Uma recomendação concreta: \"oferecer um bônus no fim do 2º mês, testando primeiro com 10% dos clientes\"", "\"Dúvidas?\"", "Mais um gráfico com os mesmos dados", "A lista de ferramentas usadas"],
         "correta": 0,
         "x": "A ação é o último ato: o que fazer, com quem e como medir. Um teste pequeno torna a recomendação fácil de aprovar."},
        {"k": "conceito", "pergunta": "Um gráfico de pizza tem 9 fatias de tamanhos parecidos. O que fazer?",
         "opcoes": ["Trocar por barras ordenadas: comparar comprimentos é muito mais fácil que comparar ângulos", "Deixar a pizza em 3D", "Colocar mais cores", "Tirar as porcentagens"],
         "correta": 0,
         "x": "Pizza só funciona com 2 ou 3 partes bem diferentes. Com muitas fatias parecidas, ninguém percebe a diferença."},
        {"k": "conceito", "pergunta": "O que é a \"ideia principal\" de uma apresentação?",
         "opcoes": ["Uma frase que resume a descoberta e o que fazer com ela", "O título da empresa", "A lista de todos os gráficos", "O nome do dataset"],
         "correta": 0,
         "x": "Se você não consegue dizer a mensagem em uma frase, a apresentação ainda não está pronta."},
        {"k": "conceito", "pergunta": "\"O tempo médio de resposta é 4 horas.\" O que falta para esse número dizer alguma coisa?",
         "opcoes": ["Comparação: como era antes, qual é a meta ou como está a concorrência", "Mais casas decimais", "Um gráfico de pizza", "Nada"],
         "correta": 0,
         "x": "Número sem referência não é bom nem ruim. \"Caiu de 9 para 4 horas, e a meta é 3\" já conta uma história."},
        {"k": "conceito", "pergunta": "Para que serve esta linha no gráfico?",
         "codigo": 'ax.annotate("Lançamento do app", xy=(mes_lancamento, valor))',
         "opcoes": ["Escrever, perto do ponto, o que explica a mudança", "Apagar o ponto", "Mudar a cor da linha", "Salvar o gráfico"],
         "correta": 0,
         "x": "Uma anotação no lugar certo responde \"por que subiu aqui?\" antes de alguém perguntar."},
    ],

    # ------------------------------------------------------------------ Streamlit (opcional)
    "Dashboards com Streamlit": [
        {"k": "conceito", "pergunta": "Cada vez que a pessoa mexe no slider, o que acontece?",
         "codigo": c('''
            import streamlit as st
            print("rodando o script")
            ano = st.slider("Ano", 2000, 2025, 2025)
            st.write("Você escolheu", ano)
         '''),
         "opcoes": ["O script inteiro roda de novo, de cima a baixo, com o novo valor", "Só a linha do slider roda", "Nada: é preciso recarregar a página", "O app fecha e abre de novo"],
         "correta": 0,
         "x": "É o modelo do Streamlit: cada interação reexecuta o script. Simples de escrever, mas o que for lento precisa de cache."},
        {"k": "conceito", "pergunta": "Carregar o CSV leva 20 segundos, e o app trava a cada clique. O que usar?",
         "opcoes": ["<code>@st.cache_data</code> na função que carrega os dados", "Um <code>time.sleep</code>", "Mais sliders", "Reiniciar o servidor a cada clique"],
         "correta": 0,
         "x": "Com o cache, a função só roda de novo se os argumentos mudarem; nas outras vezes, devolve o resultado guardado."},
        {"k": "conceito", "pergunta": "Você rodou <code>python app.py</code> e nenhum app abriu. Qual é o comando certo?",
         "opcoes": ["<code>streamlit run app.py</code>", "<code>python -m app</code>", "<code>pip run app.py</code>", "<code>st app.py</code>"],
         "correta": 0,
         "x": "O <code>streamlit run</code> sobe um servidor local e abre o app no navegador, em geral em <code>localhost:8501</code>."},
        {"k": "conceito", "pergunta": "O que a variável <code>ano</code> recebe?",
         "codigo": 'ano = st.slider("Ano", 1952, 2007, 2007, step=5)',
         "opcoes": ["O valor escolhido no slider (que começa em 2007)", "A lista de todos os anos", "O texto \"Ano\"", "Sempre 1952"],
         "correta": 0,
         "x": "Os widgets do Streamlit devolvem o valor atual. Os argumentos são: rótulo, mínimo, máximo, valor inicial e passo."},
        {"k": "conceito", "pergunta": "O que <code>st.selectbox(\"Continente\", opcoes)</code> faz?",
         "opcoes": ["Mostra uma caixa de seleção com as opções e devolve a escolhida", "Seleciona todas as opções", "Cria um gráfico de barras", "Filtra o DataFrame sozinho"],
         "correta": 0,
         "x": "Você usa o valor devolvido para filtrar os dados: <code>df[df[\"continent\"] == escolhido]</code>."},
        {"k": "conceito", "pergunta": "O que esta linha mostra na página?",
         "codigo": 'st.metric("Vendas do mês", "1.200", "+5%")',
         "opcoes": ["Um número grande (1.200) com a variação (+5%) destacada", "Um gráfico de linha", "Uma tabela de vendas", "Um botão"],
         "correta": 0,
         "x": "<code>st.metric</code> é o cartão de indicador dos dashboards: valor atual e variação, com seta e cor."},
        {"k": "conceito", "pergunta": "O que <code>col1, col2, col3 = st.columns(3)</code> permite?",
         "opcoes": ["Colocar elementos lado a lado, em 3 colunas", "Criar uma tabela de 3 colunas", "Dividir os dados em 3 partes", "Abrir 3 apps"],
         "correta": 0,
         "x": "Depois, <code>col1.metric(...)</code>, <code>col2.metric(...)</code>… montam uma linha de indicadores."},
        {"k": "conceito", "pergunta": "Por que separar a lógica (funções que filtram e calculam) da interface do Streamlit?",
         "opcoes": ["Dá para testar a lógica com pytest, sem abrir o app, e reaproveitá-la em outro lugar", "Porque o Streamlit exige", "Para o app ficar mais bonito", "Não há vantagem"],
         "correta": 0,
         "x": "O app fica fino: lê os widgets, chama as funções e mostra o resultado. Os cálculos ficam testáveis."},
        {"k": "conceito", "pergunta": "Para que serve o <code>st.session_state</code>?",
         "opcoes": ["Guardar valores entre as reexecuções do script, como um contador ou os itens de um carrinho", "Salvar o app num arquivo", "Guardar a senha do usuário", "Acelerar os gráficos"],
         "correta": 0,
         "x": "Como o script roda de novo a cada clique, variáveis comuns recomeçam do zero. O <code>session_state</code> sobrevive enquanto a pessoa usa o app."},
        {"k": "conceito", "pergunta": "Como publicar o app de graça para outras pessoas usarem?",
         "opcoes": ["No Streamlit Community Cloud, ligado ao repositório do GitHub (com o <code>requirements.txt</code>)", "Mandando o arquivo .py por e-mail", "Só pagando um servidor", "Não dá para publicar"],
         "correta": 0,
         "x": "Cada push no repositório atualiza o app. Segredos (chaves de API) vão nas configurações do serviço, nunca no código."},
    ],
}
