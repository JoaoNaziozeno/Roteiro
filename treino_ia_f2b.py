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
         "porques": ["", "5 e 7 são de 30 e 31 de janeiro.", "O filtro fica só com fevereiro.", "Com datas no índice, um pedaço da data é aceito."],
         "passos": ["As datas vão de 30/01 a 02/02: 5, 7, 6 e 9.",
                    "<code>\"2025-02\"</code> pega todo o mês de fevereiro.",
                    "Fevereiro tem os dias 1 e 2: <code>[6, 9]</code>."],
         "x": "Com datas no índice, dá para fatiar por um pedaço da data: <code>\"2025-02\"</code> pega todo o mês de fevereiro (dias 1 e 2)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([5, 7, 6, 9], index=pd.date_range("2025-01-30", periods=4, freq="D"))
            print(s.resample("ME").sum().tolist())
         '''),
         "opcoes": ["[12, 15]", "[27]", "[5, 7, 6, 9]", "[6.0, 7.5]"],
         "correta": 0,
         "porques": ["", "27 é o total geral; o resample separa por mês.", "Os dias são agrupados por mês.", "Essas são as médias; o código soma."],
         "passos": ["Janeiro: dias 30 e 31, com 5 e 7.",
                    "Fevereiro: dias 1 e 2, com 6 e 9.",
                    "Somas: <code>[12, 15]</code>."],
         "x": "<code>resample(\"ME\")</code> agrupa por mês (ME = fim do mês): janeiro tem 5 + 7, fevereiro tem 6 + 9."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 20, 30, 40])
            print(s.rolling(2).mean().tolist())
         '''),
         "opcoes": ["[nan, 15.0, 25.0, 35.0]", "[15.0, 25.0, 35.0]", "[10.0, 15.0, 25.0, 35.0]", "[25.0, 25.0, 25.0, 25.0]"],
         "correta": 0,
         "porques": ["", "O rolling mantém o tamanho: o primeiro vira NaN.", "O primeiro não tem anterior: fica NaN, e não 10.", "A média é da janela, e não da série toda."],
         "passos": ["Janela 2: o valor atual e o anterior.",
                    "Posição 0: sem anterior, NaN.",
                    "Depois: (10 + 20) / 2 = 15, 25 e 35."],
         "x": "A média móvel de 2 olha o valor atual e o anterior. O primeiro não tem anterior: fica <code>NaN</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            vendas = pd.Series([100, 120, 90])
            print((vendas - vendas.shift(1)).tolist())
         '''),
         "opcoes": ["[nan, 20.0, -30.0]", "[20, -30]", "[-20.0, 30.0, nan]", "[0, 20, -30]"],
         "correta": 0,
         "porques": ["", "O shift mantém o tamanho: o primeiro vira NaN.", "Isso seria com shift(-1), olhando o dia seguinte.", "O primeiro não tem anterior: NaN, e não 0."],
         "passos": ["<code>shift(1)</code>: [NaN, 100, 120].",
                    "Hoje menos ontem: NaN, 120 − 100 e 90 − 120.",
                    "Sai <code>[nan, 20.0, -30.0]</code>."],
         "x": "<code>shift(1)</code> traz o valor de ontem para a linha de hoje. Hoje menos ontem é a variação do dia (o mesmo que <code>.diff()</code>)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([100, 110, 99])
            print(s.pct_change().round(2).tolist())
         '''),
         "opcoes": ["[nan, 0.1, -0.1]", "[nan, 10, -11]", "[0.1, -0.1]", "[nan, 0.1, -0.11]"],
         "correta": 0,
         "porques": ["", "pct_change dá a fração, e não a porcentagem.", "O tamanho se mantém: o primeiro vira NaN.", "(99 − 110) / 110 = −0.1, exato."],
         "passos": ["100 → 110: (110 − 100) / 100 = 0.1.",
                    "110 → 99: (99 − 110) / 110 = −0.1.",
                    "O primeiro não tem anterior: NaN."],
         "x": "<code>pct_change</code> é a variação percentual em relação ao anterior: 100 → 110 é +10%; 110 → 99 é -10%."},
        {"k": "lacuna", "pergunta": "Os dados são diários e começam numa segunda-feira. Complete para somar por semana.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series(range(14), index=pd.date_range("2025-03-03", periods=14, freq="D"))
            print(s.resample("____").sum().tolist())
         '''),
         "opcoes": ["W", "ME", "D", "h"], "correta": 0, "saida": "[21, 70]",
         "porques": ["", "<code>ME</code> agrupa por mês: os 14 dias estão em março, e a soma é uma só.", "<code>D</code> é por dia: nada é agrupado.", "<code>h</code> é por hora: a série vira centenas de horas, quase todas com 0."],
         "passos": ["De 03/03 (segunda) a 09/03 (domingo): 0 a 6, soma 21.",
                    "De 10/03 a 16/03: 7 a 13, soma 70.",
                    "<code>\"W\"</code> agrupa por semana: <code>[21, 70]</code>."],
         "x": "<code>\"W\"</code> agrupa por semana (terminando no domingo), <code>\"ME\"</code> por mês e <code>\"D\"</code> por dia. É a mesma tabela em outra escala de tempo."},
        {"k": "lacuna", "pergunta": "Complete a janela da média móvel para o resultado bater.",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([3, 5, 7, 9])
            print(s.rolling(____).mean().tolist())
         '''),
         "opcoes": ["3", "2", "4", "1"], "correta": 0, "saida": "[nan, nan, 5.0, 7.0]",
         "porques": ["", "Com janela 2, só o primeiro fica NaN.", "Com janela 4, só o último tem 4 valores.", "Janela 1 é o próprio valor."],
         "passos": ["O resultado tem dois NaN no começo: a janela é 3.",
                    "(3 + 5 + 7) / 3 = 5.0.",
                    "(5 + 7 + 9) / 3 = 7.0."],
         "x": "Com janela 3, as duas primeiras posições não têm 3 valores e ficam <code>NaN</code>. Janelas maiores suavizam mais e reagem mais devagar."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"data": ["2025-01-01", "2025-01-02"], "v": [1, 2]})
            df = df.set_index("data")
            print(df.resample("ME").sum()["v"].tolist())
         '''),
         "linha": 2, "correcao": 'df = pd.DataFrame({"data": pd.to_datetime(["2025-01-01", "2025-01-02"]), "v": [1, 2]})', "saida": "[3]",
         "passos": ["Na linha 2, as datas são textos.",
                    "Com texto no índice, o resample dá <code>TypeError</code>.",
                    "Com <code>pd.to_datetime</code>, janeiro soma 1 + 2 = <code>3</code>."],
         "x": "As datas estão como texto, e o <code>resample</code> só funciona com índice de datas de verdade: <code>TypeError</code>. Converta com <code>pd.to_datetime</code>."},
        {"k": "erro", "pergunta": "A coluna deveria trazer o valor de ontem (para prever o de hoje). Em qual linha está o erro?",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10, 12, 15])
            ontem = s.shift(-1)
            print(ontem.tolist())
         '''),
         "linha": 3, "correcao": "ontem = s.shift(1)", "saida": "[nan, 10.0, 12.0]",
         "passos": ["Na linha 3, <code>shift(-1)</code> traz o valor seguinte (de amanhã).",
                    "Sai <code>[12.0, 15.0, nan]</code>: vazamento do futuro.",
                    "Com <code>shift(1)</code>, sai <code>[nan, 10.0, 12.0]</code>."],
         "x": "<code>shift(-1)</code> traz o valor de amanhã. Numa variável para previsão, isso é vazamento: o modelo \"cola\" do futuro e vai mal no mundo real."},
        {"k": "conceito", "pergunta": "Para prever as vendas de amanhã, por que não sortear dias aleatórios para treino e teste?",
         "opcoes": ["O modelo aprenderia com dias posteriores aos do teste (o futuro). O certo é treinar no passado e testar no período seguinte", "Porque sortear é lento", "Porque o teste ficaria pequeno", "Não há problema nenhum"],
         "correta": 0,
         "porques": ["", "O problema não é a velocidade, e sim o vazamento do futuro.", "O tamanho do teste não muda.", "Há problema: o modelo vê o futuro no treino."],
         "passos": ["No sorteio, dias de depois do teste caem no treino.",
                    "O modelo aprende com o futuro, e a nota fica otimista.",
                    "O certo: treinar no passado e testar no período seguinte."],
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
         "porques": ["", "5 é só uma das vendas; a soma é 5 + 7.", "O shape é (2, 2): 2 meses e 2 lojas.", "7 é só uma das vendas; a soma é 12."],
         "passos": ["Linhas: meses (fev, jan); colunas: lojas (A, B).",
                    "fev e A: 5 + 7 = 12.",
                    "fev/B ficou NaN, então a tabela é float: 12.0."],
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
         "porques": ["", "O melt transforma as provas em linhas: são 4.", "O melt mantém aluno, e as provas viram as colunas prova e nota.", "O melt não cria colunas novas além de prova e nota."],
         "passos": ["2 alunos × 2 provas = 4 linhas.",
                    "Colunas: aluno, prova (p1 ou p2) e nota.",
                    "Sai <code>(4, 3)</code> e <code>['aluno', 'prova', 'nota']</code>."],
         "x": "<code>melt</code> faz o caminho contrário: cada coluna de prova vira linhas. 2 alunos × 2 provas = 4 linhas, uma por observação."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"aluno": ["Ana", "Bia"], "p1": [7, 8], "p2": [9, 6]})
            longo = df.melt(id_vars="aluno", var_name="prova", value_name="nota")
            print(longo[longo["aluno"] == "Bia"]["nota"].tolist())
         '''),
         "opcoes": ["[8, 6]", "[7, 9]", "[8]", "[7, 8, 9, 6]"],
         "correta": 0,
         "porques": ["", "Essas são as notas da Ana.", "A Bia também tem a p2, com 6.", "O filtro fica só com a Bia."],
         "passos": ["No longo, a Bia tem duas linhas: p1 e p2.",
                    "As notas são 8 e 6.",
                    "Sai <code>[8, 6]</code>."],
         "x": "No formato longo, filtrar uma pessoa traz todas as notas dela de uma vez, sem precisar saber quantas provas existem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"mes": ["jan", "fev"], "produto": ["x", "y"], "qtd": [3, 4]})
            t = df.pivot_table(index="mes", columns="produto", values="qtd", aggfunc="sum", fill_value=0)
            print(t.to_dict())
         '''),
         "opcoes": ["{'x': {'fev': 0, 'jan': 3}, 'y': {'fev': 4, 'jan': 0}}", "{'x': {'jan': 3}, 'y': {'fev': 4}}", "{'jan': {'x': 3, 'y': 0}, 'fev': {'x': 0, 'y': 4}}", "{'x': 3, 'y': 4}"],
         "correta": 0,
         "porques": ["", "Com fill_value, os vazios viram 0 e aparecem.", "O to_dict é por coluna (produto), e não por linha.", "Cada coluna vira um dicionário com os dois meses, e não um número só."],
         "passos": ["Linhas: fev e jan (ordem alfabética); colunas: x e y.",
                    "jan/x = 3; fev/y = 4; o resto vira 0.",
                    "to_dict por coluna: <code>{'x': {'fev': 0, 'jan': 3}, 'y': {'fev': 4, 'jan': 0}}</code>."],
         "x": "<code>fill_value=0</code> preenche as combinações sem dados com 0, em vez de <code>NaN</code>. E o índice sai em ordem alfabética: fev antes de jan."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"dia": ["seg", "seg"], "turno": ["manhã", "manhã"], "vendas": [5, 3]})
            print(df.pivot(index="dia", columns="turno", values="vendas"))
         '''),
         "opcoes": ["ValueError", "turno  manhã\ndia\nseg        8", "turno  manhã\ndia\nseg        5", "(nada aparece)"],
         "correta": 0,
         "porques": ["", "pivot não soma; isso seria a pivot_table.", "pivot não escolhe um dos repetidos: dá erro.", "O pivot dá erro antes do print."],
         "passos": ["Há duas linhas para (seg, manhã).",
                    "pivot só reorganiza e não sabe qual usar.",
                    "Resultado: <code>ValueError</code>."],
         "x": "<code>pivot</code> só reorganiza, não agrega: com duas linhas para o mesmo par (seg, manhã), ele não sabe qual usar e dá <code>ValueError</code>. Para somar, <code>pivot_table</code>."},
        {"k": "lacuna", "pergunta": "Complete para a tabela mostrar a média de cada loja.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"loja": ["A", "A", "B"], "mes": ["jan", "jan", "jan"], "v": [10, 30, 5]})
            t = df.pivot_table(index="loja", columns="mes", values="v", aggfunc="____")
            print(t["jan"].tolist())
         '''),
         "opcoes": ["mean", "sum", "max", "count"], "correta": 0, "saida": "[20.0, 5.0]",
         "porques": ["", "sum soma: 40 para A.", "max pega o maior: 30 para A.", "count conta: 2 para A."],
         "passos": ["A loja A tem 10 e 30; a B, 5.",
                    "Média de A: (10 + 30) / 2 = 20.0.",
                    "Sai <code>[20.0, 5.0]</code>."],
         "x": "<code>aggfunc</code> escolhe como juntar os valores repetidos: <code>\"mean\"</code>, <code>\"sum\"</code>, <code>\"count\"</code>, <code>\"max\"</code>…"},
        {"k": "lacuna", "pergunta": "Complete para manter a cidade fixa e transformar os anos em linhas.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cidade": ["Recife"], "2024": [10], "2025": [12]})
            longo = df.melt(____="cidade", var_name="ano", value_name="casos")
            print(longo["ano"].tolist())
         '''),
         "opcoes": ["id_vars", "value_vars", "index", "columns"], "correta": 0, "saida": "['2024', '2025']",
         "porques": ["", "value_vars escolhe as colunas que viram linhas: só a cidade vira.", "melt não tem o argumento index: TypeError.", "melt não tem o argumento columns: TypeError."],
         "passos": ["<code>id_vars=\"cidade\"</code> mantém a cidade fixa.",
                    "As colunas 2024 e 2025 viram linhas.",
                    "A coluna ano: <code>['2024', '2025']</code>."],
         "x": "<code>id_vars</code> são as colunas que identificam a linha e ficam como estão; as outras viram pares (nome da coluna, valor)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"dia": ["seg", "seg", "ter"], "turno": ["manhã", "manhã", "tarde"], "vendas": [5, 3, 4]})
            t = df.pivot(index="dia", columns="turno", values="vendas")
            print(t.loc["seg", "manhã"])
         '''),
         "linha": 3, "correcao": 't = df.pivot_table(index="dia", columns="turno", values="vendas", aggfunc="sum")', "saida": "8.0",
         "passos": ["Há duas vendas para (seg, manhã).",
                    "Na linha 3, o pivot não junta repetidos: <code>ValueError</code>.",
                    "Com <code>pivot_table</code> e soma, sai 5 + 3 = <code>8.0</code>."],
         "x": "Há duas vendas de segunda de manhã, e o <code>pivot</code> não junta repetidos: <code>ValueError</code>. A <code>pivot_table</code> soma as duas (5 + 3)."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"aluno": ["Ana"], "p1": [7], "p2": [9]})
            longo = df.melt(id_vars="aluno")
            print(longo["nota"].mean())
         '''),
         "linha": 3, "correcao": 'longo = df.melt(id_vars="aluno", value_name="nota")', "saida": "8.0",
         "passos": ["Na linha 3, o melt não recebe nomes para as colunas novas.",
                    "Elas se chamam variable e value; <code>nota</code> não existe: <code>KeyError</code>.",
                    "Com <code>value_name=\"nota\"</code>, a média é (7 + 9) / 2 = <code>8.0</code>."],
         "x": "Sem nomes, o <code>melt</code> cria as colunas <code>variable</code> e <code>value</code>. A coluna <code>nota</code> não existe: <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Qual tabela está no formato tidy (arrumado)?",
         "opcoes": ["Uma linha por observação (aluno e prova), com as colunas aluno, prova e nota", "Uma coluna para cada prova (p1, p2, p3…)", "Uma tabela separada para cada aluno", "Todas as notas numa célula só, separadas por vírgula"],
         "correta": 0,
         "porques": ["", "Uma coluna por prova é o formato largo.", "Tabelas separadas dificultam comparar.", "Várias notas numa célula não podem ser calculadas."],
         "passos": ["Tidy: cada variável numa coluna.",
                    "Cada observação (aluno e prova) numa linha.",
                    "As colunas aluno, prova e nota seguem isso."],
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
         "porques": ["", "O que não está no dicionário vira NaN, e não fica igual.", "O tamanho se mantém: MG vira NaN.", "O map não dá erro: põe NaN."],
         "passos": ["SP e RJ estão no dicionário: Sudeste.",
                    "MG não está: NaN.",
                    "Sai <code>['Sudeste', 'Sudeste', nan]</code>."],
         "x": "<code>map</code> com dicionário troca cada valor pelo do dicionário. O que não está lá vira <code>NaN</code>, sem aviso: confira com <code>.isna().sum()</code>."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["ana@email.com", "BIA@site.org"])
            print(s.str.lower().str.split("@").str[1].tolist())
         '''),
         "opcoes": ["['email.com', 'site.org']", "['ana', 'bia']", "['email.com', 'SITE.ORG']", "AttributeError"],
         "correta": 0,
         "porques": ["", "<code>.str[1]</code> pega a segunda parte, depois do @.", "O lower vem antes: SITE.ORG vira site.org.", "O <code>.str</code> dá acesso aos métodos de texto."],
         "passos": ["<code>lower()</code>: ana@email.com e bia@site.org.",
                    "<code>split(\"@\")</code> divide em duas partes.",
                    "<code>.str[1]</code>: <code>['email.com', 'site.org']</code>."],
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
         "porques": ["", "4 não passa de 6: reprovado.", "O where devolve os textos, e não a máscara.", "7 passa de 6: aprovado."],
         "passos": ["<code>nota &gt;= 6</code>: False, True e True.",
                    "True vira aprovado; False, reprovado.",
                    "Sai <code>['reprovado', 'aprovado', 'aprovado']</code>."],
         "x": "<code>np.where</code> resolve o se/senão para a coluna toda de uma vez, sem <code>apply</code> nem laço."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            idades = pd.Series([5, 17, 30, 70])
            faixas = pd.cut(idades, bins=[0, 12, 18, 60, 120], labels=["criança", "adolescente", "adulto", "idoso"])
            print(faixas.tolist())
         '''),
         "opcoes": ["['criança', 'adolescente', 'adulto', 'idoso']", "['criança', 'criança', 'adulto', 'idoso']", "[0, 1, 2, 3]", "['adolescente', 'adulto', 'idoso', 'idoso']"],
         "correta": 0,
         "porques": ["", "17 cai em (12, 18]: adolescente.", "Com labels, saem os nomes, e não os números.", "Está deslocado: 5 cai em (0, 12], criança."],
         "passos": ["5 cai em (0, 12]: criança. 17 cai em (12, 18]: adolescente.",
                    "30 cai em (18, 60]: adulto. 70 cai em (60, 120]: idoso.",
                    "Sai a lista com as quatro faixas."],
         "x": "<code>pd.cut</code> transforma números em faixas. Cada faixa inclui o limite da direita: 17 cai em (12, 18], adolescente."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [10, 20], "qtd": [3, 1]})
            print(df.apply(lambda linha: linha["preco"] * linha["qtd"], axis=1).tolist())
         '''),
         "opcoes": ["[30, 20]", "[30, 30]", "[13, 21]", "KeyError"],
         "correta": 0,
         "porques": ["", "A segunda linha é 20 × 1 = 20.", "A conta é a multiplicação, e não a soma.", "Com axis=1, as chaves preco e qtd existem."],
         "passos": ["Com <code>axis=1</code>, cada chamada recebe uma linha.",
                    "Linha 1: 10 × 3 = 30; linha 2: 20 × 1 = 20.",
                    "Sai <code>[30, 20]</code>."],
         "x": "Com <code>axis=1</code>, o <code>apply</code> passa uma linha por vez. Funciona, mas <code>df[\"preco\"] * df[\"qtd\"]</code> faz o mesmo de forma vetorizada, muito mais rápido."},
        {"k": "lacuna", "pergunta": "Complete para tirar o mês de cada data.",
         "codigo": c('''
            import pandas as pd
            datas = pd.to_datetime(pd.Series(["2025-03-14", "2025-12-25"]))
            print(datas.____.month.tolist())
         '''),
         "opcoes": ["dt", "str", "date", "time"], "correta": 0, "saida": "[3, 12]",
         "porques": ["", "<code>.str</code> é para textos: AttributeError.", "A Series não tem o atributo date: AttributeError.", "A Series não tem o atributo time: AttributeError."],
         "passos": ["<code>.dt</code> dá acesso às partes da data.",
                    "<code>.dt.month</code> pega o mês.",
                    "Sai <code>[3, 12]</code>."],
         "x": "<code>.dt</code> é para datas o que <code>.str</code> é para textos: <code>.dt.month</code>, <code>.dt.dayofweek</code>, <code>.dt.year</code>…"},
        {"k": "lacuna", "pergunta": "Complete com a operação vetorizada que acrescenta 10% de imposto.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"preco": [10.0, 20.0]})
            df["com_imposto"] = df["preco"] ____ 1.1
            print(df["com_imposto"].round(1).tolist())
         '''),
         "opcoes": ["*", "+", ".apply(", "**"], "correta": 0, "saida": "[11.0, 22.0]",
         "porques": ["", "Somar 1.1 acrescenta 1,10 ao preço, e não 10%.", "<code>.apply(</code> sem fechar o parêntese é SyntaxError.", "<code>**</code> é potência: 10 elevado a 1,1."],
         "passos": ["10% a mais é multiplicar por 1,1.",
                    "10 × 1,1 = 11.0; 20 × 1,1 = 22.0.",
                    "Sai <code>[11.0, 22.0]</code>."],
         "x": "Contas direto na coluna são vetorizadas: valem para todas as linhas de uma vez. Nada de <code>apply</code> para isso."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            nomes = pd.Series(["ana", "bia"])
            print(nomes.upper().tolist())
         '''),
         "linha": 3, "correcao": "print(nomes.str.upper().tolist())", "saida": "['ANA', 'BIA']",
         "passos": ["Na linha 3, o código chama <code>nomes.upper()</code>.",
                    "A Series não tem upper: <code>AttributeError</code>.",
                    "Com <code>nomes.str.upper()</code>, sai <code>['ANA', 'BIA']</code>."],
         "x": "A Series não tem <code>upper</code>: <code>AttributeError</code>. Os métodos de texto ficam no <code>.str</code>."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"a": [1, 2], "b": [10, 20]})
            print(df.apply(lambda x: x["a"] + x["b"]).tolist())
         '''),
         "linha": 3, "correcao": 'print(df.apply(lambda x: x["a"] + x["b"], axis=1).tolist())', "saida": "[11, 22]",
         "passos": ["Na linha 3, o apply roda sem <code>axis=1</code>: x é uma coluna.",
                    "Na coluna, os rótulos são 0 e 1, e não a: <code>KeyError</code>.",
                    "Com <code>axis=1</code>, x é uma linha: <code>[11, 22]</code>."],
         "x": "Sem <code>axis=1</code>, o <code>apply</code> passa uma coluna por vez, e não existe <code>x[\"a\"]</code> dentro de uma coluna: <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Você precisa calcular preço × quantidade numa tabela de 10 milhões de linhas. Qual é o melhor caminho?",
         "opcoes": ["A operação vetorizada: <code>df[\"preco\"] * df[\"qtd\"]</code>", "<code>df.apply(..., axis=1)</code>", "Um <code>for</code> com <code>iterrows()</code>", "Exportar para o Excel e voltar"],
         "correta": 0,
         "porques": ["", "O apply chama Python linha a linha: lento.", "O iterrows é ainda mais lento.", "O Excel nem cabe 10 milhões de linhas."],
         "passos": ["A multiplicação de colunas é vetorizada.",
                    "Ela roda em código compilado, de uma vez.",
                    "Fica centenas de vezes mais rápida que apply ou laço."],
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
         "porques": ["", "O quantile interpola entre valores: dá 12.5 e 15.5.", "Esses são o mínimo e o máximo.", "Os quartis caem entre 12 e 13 e entre 15 e 16."],
         "passos": ["Q1: a posição 0,25 × 6 = 1,5, entre 12 e 13: 12.5.",
                    "Q3: a posição 0,75 × 6 = 4,5, entre 15 e 16: 15.5.",
                    "IQR = 15.5 − 12.5 = 3.0."],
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
         "porques": ["", "16 está abaixo do limite de 20.", "O 100 passa do limite.", "O código só olha para cima; 10 não passa."],
         "passos": ["Q3 = 15.5 e IQR = 3.0.",
                    "Limite = 15.5 + 1,5 × 3 = 20.",
                    "Só o 100 passa: <code>[100]</code>."],
         "x": "Pela regra do IQR, é suspeito o que passa de Q3 + 1,5 × IQR (aqui, 20) ou fica abaixo de Q1 − 1,5 × IQR."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"email": ["a@x.com", "b@x.com", "a@x.com"], "compra": [10, 20, 10]})
            print(df.duplicated().sum(), len(df.drop_duplicates()))
         '''),
         "opcoes": ["1 2", "2 1", "0 3", "1 3"],
         "correta": 0,
         "porques": ["", "A primeira ocorrência não conta como duplicada.", "A terceira linha repete a primeira.", "O drop_duplicates remove a repetida."],
         "passos": ["A 3ª linha é igual à 1ª.",
                    "<code>duplicated()</code> marca 1 repetida.",
                    "Sem ela, sobram 2: <code>1 2</code>."],
         "x": "<code>duplicated()</code> marca as repetições (a primeira ocorrência não conta). Há 1 linha repetida; sem ela, sobram 2."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cliente": ["Ana", "Bia", "Ana"], "data": ["01/01", "02/01", "05/01"]})
            print(df.drop_duplicates(subset="cliente", keep="last")["data"].tolist())
         '''),
         "opcoes": ["['02/01', '05/01']", "['01/01', '02/01']", "['05/01']", "['01/01', '02/01', '05/01']"],
         "correta": 0,
         "porques": ["", "keep=\"last\" fica com a última da Ana, 05/01.", "Cada cliente fica com uma linha: Ana e Bia.", "Os repetidos de Ana são removidos."],
         "passos": ["A Ana aparece em 01/01 e 05/01.",
                    "<code>keep=\"last\"</code> fica com 05/01.",
                    "Na ordem original: Bia 02/01 e Ana 05/01."],
         "x": "<code>subset</code> diz quais colunas definem a repetição; <code>keep=\"last\"</code> fica com o registro mais recente de cada cliente."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series([3, 50, 7, -10])
            print(s.clip(lower=0, upper=20).tolist())
         '''),
         "opcoes": ["[3, 20, 7, 0]", "[3, 7]", "[0, 20, 0, 0]", "[3, 50, 7, -10]"],
         "correta": 0,
         "porques": ["", "O clip limita os valores, e não os remove.", "3 e 7 estão dentro da faixa e ficam iguais.", "O clip muda o 50 e o −10."],
         "passos": ["50 passa do teto 20: vira 20.",
                    "−10 está abaixo do piso 0: vira 0.",
                    "Sai <code>[3, 20, 7, 0]</code>."],
         "x": "<code>clip</code> limita os valores à faixa (\"winsorizar\"): o que passa do teto vira o teto. É o meio-termo entre remover e manter."},
        {"k": "lacuna", "pergunta": "Complete o z-score (quantos desvios padrão cada valor está da média).",
         "codigo": c('''
            import pandas as pd
            s = pd.Series([10.0, 12.0, 11.0, 13.0, 40.0])
            z = (s - s.mean()) / s.____()
            print(z.abs().round(1).max())
         '''),
         "opcoes": ["std", "mean", "max", "var"], "correta": 0, "saida": "1.8",
         "porques": ["", "Dividir pela média não dá desvios padrão.", "Dividir pelo máximo não mede desvios.", "A variância está ao quadrado: dá valores pequenos demais."],
         "passos": ["A média é 17,2.",
                    "O desvio padrão (amostral) é cerca de 12,8.",
                    "O 40: (40 − 17,2) / 12,8 ≈ 1,8."],
         "x": "z = (x − média) / desvio padrão. Repare: o 40 deu só 1,8, abaixo do corte usual de 3, porque com poucos dados o próprio outlier infla o desvio. Aí o IQR é mais confiável."},
        {"k": "lacuna", "pergunta": "Complete para considerar repetido quem tem o mesmo CPF, mesmo com o nome escrito diferente.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"cpf": ["1", "2", "1"], "nome": ["Ana", "Bia", "ANA"]})
            print(len(df.drop_duplicates(____="cpf")))
         '''),
         "opcoes": ["subset", "keep", "columns", "on"], "correta": 0, "saida": "2",
         "porques": ["", "keep espera first, last ou False: ValueError.", "drop_duplicates não tem o argumento columns: TypeError.", "drop_duplicates não tem o argumento on: TypeError."],
         "passos": ["<code>subset=\"cpf\"</code> compara só o CPF.",
                    "A 1ª e a 3ª linhas têm o CPF 1.",
                    "Sobram 2."],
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
         "passos": ["Na linha 3, o q3 usa o quantil 0,25, igual ao q1.",
                    "O IQR vira 0, e tudo acima de 12,5 parece outlier.",
                    "Com 0,75, o limite vai a 20, e sai só <code>[100]</code>."],
         "x": "Com os dois quartis iguais, o IQR vira 0 e quase tudo parece outlier. O Q3 é o quantil 0,75."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"id": [1, 1, 2]})
            df.drop_duplicates()
            print(len(df))
         '''),
         "linha": 3, "correcao": "df = df.drop_duplicates()", "saida": "2",
         "passos": ["Na linha 3, o resultado do drop_duplicates não é guardado.",
                    "A tabela original continua com 3 linhas.",
                    "Com <code>df = df.drop_duplicates()</code>, sai <code>2</code>."],
         "x": "<code>drop_duplicates</code> devolve uma tabela nova e não mexe na original. Sem guardar o resultado, os duplicados continuam lá."},
        {"k": "conceito", "pergunta": "Num dataset de transações, um valor de 1.000.000 aparece entre compras de 50 a 500 reais. O que fazer?",
         "opcoes": ["Investigar: pode ser erro de digitação (corrigir ou remover) ou uma fraude real, justamente o sinal que você procura", "Remover sempre: outlier atrapalha", "Manter sem olhar", "Trocar pela média"],
         "correta": 0,
         "porques": ["", "Pode ser justo a fraude que você procura.", "Pode ser um erro que estraga a análise.", "A média esconderia o problema."],
         "passos": ["Investigue de onde veio o valor.",
                    "Erro de digitação: corrija ou remova.",
                    "Fraude real: é o sinal que você quer encontrar."],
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
         "porques": ["", "A coluna cor é trocada pelas colunas novas.", "As colunas são uma por categoria, e não uma por linha.", "Os nomes usam a categoria, e não números."],
         "passos": ["As categorias são azul e verde.",
                    "Uma coluna para cada: <code>cor_azul</code> e <code>cor_verde</code>.",
                    "A coluna cor original sai."],
         "x": "One-hot: uma coluna para cada categoria, com 1 (ou True) onde a linha tem aquela cor. Nenhuma ordem falsa entre as cores."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            d = pd.get_dummies(pd.Series(["sim", "não", "sim"]), dtype=int)
            print(d["sim"].tolist())
         '''),
         "opcoes": ["[1, 0, 1]", "[True, False, True]", "[0, 1, 0]", "['sim', 'não', 'sim']"],
         "correta": 0,
         "porques": ["", "Com dtype=int, sai 1 e 0, e não True e False.", "Essa é a coluna não.", "As colunas guardam 1 e 0, e não os textos."],
         "passos": ["get_dummies cria as colunas não e sim.",
                    "A coluna sim marca as linhas com sim: 1, 0 e 1.",
                    "Sai <code>[1, 0, 1]</code>."],
         "x": "Por padrão, as colunas do <code>get_dummies</code> saem como True/False; <code>dtype=int</code> dá 1 e 0, o que muitos modelos preferem."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            esc = pd.Series(["médio", "fundamental", "superior"])
            ordem = {"fundamental": 0, "médio": 1, "superior": 2}
            print(esc.map(ordem).tolist())
         '''),
         "opcoes": ["[1, 0, 2]", "[0, 1, 2]", "[2, 1, 0]", "['médio', 'fundamental', 'superior']"],
         "correta": 0,
         "porques": ["", "O map segue a ordem da série, e não a do dicionário.", "Está invertido: médio é 1.", "O map troca os textos pelos números."],
         "passos": ["médio → 1.",
                    "fundamental → 0; superior → 2.",
                    "Sai <code>[1, 0, 2]</code>."],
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
         "porques": ["", "BA não estava no treino: não ganha código.", "RJ tem código 1, e BA vira NaN.", "O map não dá erro: põe NaN."],
         "passos": ["No treino: SP → 0 e RJ → 1.",
                    "RJ vira 1; BA não está no dicionário: NaN.",
                    "Com o NaN, a coluna vira float: <code>[1.0, nan]</code>."],
         "x": "Categoria nova vira <code>NaN</code>. Em produção isso sempre acontece: decida antes como tratar (uma categoria \"outros\", ou <code>handle_unknown=\"ignore\"</code> no scikit-learn)."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            d = pd.get_dummies(pd.Series(["a", "b", "c"]), drop_first=True)
            print(d.columns.tolist())
         '''),
         "opcoes": ["['b', 'c']", "['a', 'b', 'c']", "['a', 'b']", "['c']"],
         "correta": 0,
         "porques": ["", "Com drop_first, a primeira coluna sai.", "Sai a primeira categoria, a, e não a última.", "Só a primeira sai; b fica."],
         "passos": ["Sem o drop_first, seriam a, b e c.",
                    "A primeira, a, sai e vira a referência.",
                    "Sai <code>['b', 'c']</code>."],
         "x": "Com <code>drop_first=True</code>, a primeira categoria vira a referência: se b e c são 0, é a. Evita colunas redundantes em modelos lineares."},
        {"k": "lacuna", "pergunta": "Complete para codificar só a coluna plano, deixando a idade como está.",
         "codigo": c('''
            import pandas as pd
            df = pd.DataFrame({"plano": ["básico", "premium"], "idade": [30, 40]})
            print(pd.get_dummies(df, ____=["plano"]).columns.tolist())
         '''),
         "opcoes": ["columns", "drop_first", "values", "dtype"], "correta": 0, "saida": "['idade', 'plano_básico', 'plano_premium']",
         "porques": ["", "<code>drop_first</code> espera True ou False; a lista conta como True, e a coluna plano_básico some.", "get_dummies não tem o argumento values: TypeError.", "<code>dtype</code> espera um tipo, e não uma lista de colunas: TypeError."],
         "passos": ["<code>columns=[\"plano\"]</code> escolhe a coluna que vira one-hot.",
                    "A idade fica como está.",
                    "Sai <code>['idade', 'plano_básico', 'plano_premium']</code>."],
         "x": "<code>columns=[...]</code> escolhe quais colunas viram one-hot. As numéricas seguem como estão."},
        {"k": "lacuna", "pergunta": "O dado novo só tem M e G, mas o modelo foi treinado com P, M e G. Complete para manter as três colunas.",
         "codigo": c('''
            import pandas as pd
            cats = ["P", "M", "G"]
            s = pd.Categorical(["M", "G"], categories=____)
            print(pd.get_dummies(s).columns.tolist())
         '''),
         "opcoes": ["cats", "None", "['M', 'G']", "s"], "correta": 0, "saida": "['P', 'M', 'G']",
         "porques": ["", "Sem categorias fixas, só aparecem as dos dados (G e M), em ordem alfabética.", "Fixando só M e G, a coluna P some.", "s ainda está sendo criado nessa linha: NameError."],
         "passos": ["<code>cats</code> tem as categorias do treino: P, M e G.",
                    "Os dados novos usam essas categorias, mesmo sem nenhum P.",
                    "O get_dummies gera as três colunas: <code>['P', 'M', 'G']</code>."],
         "x": "Fixando as categorias do treino, os dados novos geram sempre as mesmas colunas, na mesma ordem: o modelo não se perde."},
        {"k": "erro", "codigo": c('''
            import pandas as pd
            tamanho = pd.Series(["P", "M", "G"])
            ordem = {"P": 0, "M": 1, "g": 2}
            print(tamanho.map(ordem).tolist())
         '''),
         "linha": 3, "correcao": 'ordem = {"P": 0, "M": 1, "G": 2}', "saida": "[0, 1, 2]",
         "passos": ["Na linha 3, a chave do G está em minúsculo: \"g\".",
                    "O G da série não casa e vira NaN: <code>[0.0, 1.0, nan]</code>.",
                    "Com <code>\"G\": 2</code>, sai <code>[0, 1, 2]</code>."],
         "x": "\"g\" minúsculo não casa \"G\", e o G vira <code>NaN</code>, em silêncio. Depois de um <code>map</code>, confira se apareceram ausentes."},
        {"k": "erro", "pergunta": "O modelo precisa de uma tabela só com números. Em qual linha está o erro?",
         "codigo": c('''
            import numpy as np
            import pandas as pd
            X = pd.DataFrame({"cidade": ["Recife", "Natal"], "renda": [3000, 4000]})
            print(np.array(X, dtype=float).sum())
         '''),
         "linha": 3, "correcao": 'X = pd.get_dummies(pd.DataFrame({"cidade": ["Recife", "Natal"], "renda": [3000, 4000]}), dtype=float)', "saida": "7002.0",
         "passos": ["Na linha 3, a tabela tem a coluna cidade, com textos.",
                    "\"Recife\" não vira float: <code>ValueError</code>.",
                    "Com get_dummies, a cidade vira duas colunas de 0 e 1: 3000 + 4000 + 1 + 1 = <code>7002.0</code>."],
         "x": "Texto não vira número sozinho: <code>ValueError: could not convert string to float</code>. Codifique as categorias antes (aqui, com one-hot)."},
        {"k": "conceito", "pergunta": "Por que não codificar a coluna \"cor\" como azul = 0, verde = 1, vermelho = 2?",
         "opcoes": ["O modelo entenderia uma ordem e distâncias que não existem (vermelho \"maior\" que azul); o one-hot evita isso", "Porque números ocupam mais memória", "Porque o pandas não deixa", "Não há problema: é o jeito certo"],
         "correta": 0,
         "porques": ["", "Os códigos ocupam pouco; o problema é a ordem falsa.", "O pandas deixa, e é aí que mora o perigo.", "Há problema: o modelo vê uma ordem que não existe."],
         "passos": ["Com 0, 1 e 2, o modelo vê vermelho &gt; verde &gt; azul.",
                    "Para um modelo linear, vermelho vira o dobro de verde.",
                    "O one-hot dá uma coluna para cada cor, sem ordem."],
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
         "porques": ["", "O json_normalize abre o dicionário autor em colunas.", "O id também vira coluna, e os nomes levam o caminho.", "Os nomes guardam o caminho: autor.nome e autor.pais."],
         "passos": ["id fica como está.",
                    "autor é um dicionário: cada campo vira uma coluna.",
                    "Sai <code>['id', 'autor.nome', 'autor.pais']</code>."],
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
         "porques": ["", "O p chega a 3, a página vazia.", "A página 2 também é lida.", "O extend junta os itens soltos, e não as listas."],
         "passos": ["Página 1: a e b; p vira 2.",
                    "Página 2: c; p vira 3.",
                    "Página 3 vazia: o laço para. Sai <code>['a', 'b', 'c'] 3</code>."],
         "x": "Paginar é pedir página após página até vir uma vazia (ou até a API dizer que acabou). Na vida real, com uma pausa entre os pedidos."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            r = {"pedido": 7, "itens": [{"sku": "x", "qtd": 2}, {"sku": "y", "qtd": 1}]}
            df = pd.json_normalize(r, record_path="itens", meta="pedido")
            print(df.shape, df["pedido"].tolist())
         '''),
         "opcoes": ["(2, 3) [7, 7]", "(1, 2) [7]", "(2, 2) [7, 7]", "(3, 2) [7, 7, 7]"],
         "correta": 0,
         "porques": ["", "São 2 itens, e cada um vira uma linha.", "A coluna pedido entra junto: 3 colunas.", "São 2 itens, e não 3."],
         "passos": ["<code>record_path=\"itens\"</code>: uma linha por item, com sku e qtd.",
                    "<code>meta=\"pedido\"</code> repete o 7 em cada linha.",
                    "Sai <code>(2, 3) [7, 7]</code>."],
         "x": "<code>record_path</code> abre a lista de itens (uma linha por item) e <code>meta</code> repete o número do pedido em cada linha."},
        {"k": "saida", "pergunta": "Uma API respondeu \"muitas requisições\". O programa vai esperar mais a cada nova tentativa. Quanto espera, em segundos?",
         "codigo": c('''
            esperas = [2 ** tentativa for tentativa in range(4)]
            print(esperas, sum(esperas))
         '''),
         "opcoes": ["[1, 2, 4, 8] 15", "[2, 4, 6, 8] 20", "[0, 1, 2, 3] 6", "[2, 4, 8, 16] 30"],
         "correta": 0,
         "porques": ["", "Isso seria 2 × tentativa; o código usa potência.", "Isso seria a própria tentativa.", "O range começa em 0: a primeira é 2⁰ = 1."],
         "passos": ["tentativa vai de 0 a 3.",
                    "2⁰ = 1, 2¹ = 2, 2² = 4 e 2³ = 8.",
                    "Soma: 1 + 2 + 4 + 8 = 15."],
         "x": "Espera exponencial (<i>backoff</i>): 1, 2, 4, 8 segundos… Dá tempo para o servidor se recuperar, sem martelar a API."},
        {"k": "lacuna", "pergunta": "Complete para transformar a lista de registros numa tabela.",
         "codigo": c('''
            import pandas as pd
            dados = [{"nome": "Ana", "idade": 30}, {"nome": "Bia", "idade": 25}]
            df = pd.____(dados)
            print(df.shape)
         '''),
         "opcoes": ["DataFrame", "Series", "read_json", "concat"], "correta": 0, "saida": "(2, 2)",
         "porques": ["", "A Series guarda os dicionários inteiros, um por posição: (2,).", "read_json espera um texto ou arquivo JSON: ValueError.", "concat espera DataFrames ou Series: TypeError."],
         "passos": ["Cada dicionário vira uma linha.",
                    "Cada chave vira uma coluna: nome e idade.",
                    "Sai <code>(2, 2)</code>."],
         "x": "Uma lista de dicionários (formato comum de API) vira DataFrame direto: cada dicionário é uma linha, cada chave uma coluna."},
        {"k": "lacuna", "pergunta": "Complete para montar a URL com os parâmetros da busca.",
         "codigo": c('''
            from urllib.parse import urlencode
            params = {"cidade": "Recife", "pagina": 2}
            print("https://api.exemplo.com/busca?" + urlencode(____))
         '''),
         "opcoes": ["params", "params.keys()", "str(params)", '"params"'], "correta": 0, "saida": "https://api.exemplo.com/busca?cidade=Recife&pagina=2",
         "porques": ["", "<code>params.keys()</code> só tem os nomes, sem os valores: TypeError.", "Um texto não é aceito pelo urlencode: TypeError.", "O texto \"params\" não é o dicionário: TypeError."],
         "passos": ["<code>urlencode(params)</code> transforma o dicionário em texto.",
                    "Cada par vira chave=valor, separado por <code>&amp;</code>.",
                    "A URL termina em <code>cidade=Recife&amp;pagina=2</code>."],
         "x": "<code>urlencode</code> transforma o dicionário em <code>chave=valor&amp;chave=valor</code> e cuida dos caracteres especiais. O <code>requests</code> faz isso sozinho com <code>params=</code>."},
        {"k": "erro", "codigo": c('''
            itens = [{"titulo": "A", "preco": 10}, {"titulo": "B"}]
            precos = [i["preco"] for i in itens]
            print(precos)
         '''),
         "linha": 2, "correcao": 'precos = [i.get("preco") for i in itens]', "saida": "[10, None]",
         "passos": ["Na linha 2, cada item é lido com <code>i[\"preco\"]</code>.",
                    "O item B não tem preço: <code>KeyError</code>.",
                    "Com <code>i.get(\"preco\")</code>, sai <code>[10, None]</code>."],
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
         "passos": ["Na linha 6, <code>p + 1</code> calcula, mas não guarda.",
                    "O p fica 1 para sempre, e o laço nunca acaba.",
                    "Com <code>p += 1</code>, sai <code>['a', 'b']</code>."],
         "x": "<code>p + 1</code> calcula, mas não guarda: <code>p</code> continua 1, e o laço pede a mesma página para sempre. Na vida real, isso martelaria a API."},
        {"k": "conceito", "pergunta": "A API respondeu com o código 429. O que significa e o que fazer?",
         "opcoes": ["Muitas requisições: espere (respeite o <code>Retry-After</code>, se vier) e diminua o ritmo", "A página não existe", "Sucesso: os dados chegaram", "O servidor caiu: tente sem parar"],
         "correta": 0,
         "porques": ["", "Página que não existe é 404.", "Sucesso é 200.", "Servidor com problema é 5xx; tentar sem parar piora tudo."],
         "passos": ["429 quer dizer Too Many Requests: muitos pedidos.",
                    "Respeite o Retry-After, se vier.",
                    "Espere mais a cada tentativa e diminua o ritmo."],
         "x": "429 é <i>Too Many Requests</i>: você passou do limite de uso. Pausas entre os pedidos e espera exponencial evitam esse erro."},
        {"k": "conceito", "pergunta": "Por que salvar as respostas brutas (o JSON original) antes de transformar em tabela?",
         "opcoes": ["Se a transformação tiver um erro, você refaz sem pedir tudo de novo à API", "Porque o JSON é mais bonito", "Porque o pandas exige", "Para ocupar mais espaço"],
         "correta": 0,
         "porques": ["", "A aparência não é o motivo.", "O pandas não exige isso.", "O objetivo é poder refazer, e não ocupar espaço."],
         "passos": ["Coletar é lento: há limites e pausas.",
                    "Com o bruto salvo, um erro na limpeza não obriga a coletar de novo.",
                    "A coleta fica separada da transformação."],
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
         "porques": ["", "fetchone devolve uma tupla, e não o número solto.", "fetchone devolve uma linha, e não uma lista.", "17.5 é a soma; AVG dá a média."],
         "passos": ["AVG calcula (8.5 + 9.0) / 2 = 8.75.",
                    "O resultado é uma linha com uma coluna.",
                    "fetchone devolve <code>(8.75,)</code>."],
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
         "porques": ["", "A inserção não teve commit: o rollback a desfez.", "COUNT sempre devolve um número.", "O rollback não dá erro."],
         "passos": ["A tabela foi criada e confirmada (commit).",
                    "O INSERT ficou pendente, e o rollback o desfez.",
                    "COUNT(*) = <code>0</code>."],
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
         "porques": ["", "O with desfaz tudo quando há erro, inclusive o primeiro INSERT.", "O erro é capturado, e o nome dele aparece.", "O nome do erro aparece antes da contagem."],
         "passos": ["O 2º INSERT manda 2 valores para 1 coluna: OperationalError.",
                    "O with desfaz tudo, inclusive o 1º INSERT.",
                    "Sai <code>OperationalError</code> e depois <code>0</code>."],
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
         "porques": ["", "O GROUP BY soma por loja.", "O GROUP BY dá uma linha por loja, e não o total.", "A ordem dos grupos é A e depois B."],
         "passos": ["to_sql grava a tabela vendas.",
                    "A consulta soma por loja: A = 1 + 3 = 4 e B = 2.",
                    "Sai <code>[4, 2]</code>."],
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
         "porques": ["", "O fetchall pega só o que restou.", "Os fetch devolvem tuplas.", "fetchone devolve uma tupla, e não uma lista."],
         "passos": ["fetchone pega a 1ª linha: <code>('x',)</code>.",
                    "O cursor avança.",
                    "fetchall pega o resto: <code>[('y',)]</code>."],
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
         "porques": ["", "execute espera uma tupla de valores; a lista de tuplas dá ProgrammingError.", "executescript recebe só o texto do SQL: TypeError.", "A conexão não tem o método insert: AttributeError."],
         "passos": ["executemany roda o INSERT para cada tupla.",
                    "Entram 1, 2 e 3.",
                    "SUM = <code>6</code>."],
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
         "porques": ["", "Depois de fechar, a consulta dá ProgrammingError.", "O rollback desfaz a inserção: 0.", "cursor() não confirma nada: o rollback desfaz."],
         "passos": ["<code>commit()</code> confirma o INSERT.",
                    "O rollback não tem nada pendente.",
                    "COUNT = <code>1</code>."],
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
         "passos": ["Na linha 5, a f-string monta <code>VALUES (Ana)</code>, sem aspas.",
                    "O banco procura uma coluna Ana: <code>OperationalError</code>.",
                    "Com <code>?</code> e <code>(nome,)</code>, sai <code>[('Ana',)]</code>."],
         "x": "A f-string monta <code>VALUES (Ana)</code>, sem aspas, e o banco procura uma coluna chamada Ana: <code>OperationalError</code>. Parâmetros com <code>?</code> resolvem isso e a SQL injection."},
        {"k": "erro", "codigo": c('''
            import sqlite3
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE u (nome TEXT)")
            con.execute("INSERT INTO u VALUES (?)", ("Ana"))
            print(con.execute("SELECT COUNT(*) FROM u").fetchone()[0])
         '''),
         "linha": 4, "correcao": 'con.execute("INSERT INTO u VALUES (?)", ("Ana",))', "saida": "1",
         "passos": ["Na linha 4, <code>(\"Ana\")</code> é só um texto.",
                    "O sqlite3 lê 3 valores (A, n, a) para 1 lugar: <code>ProgrammingError</code>.",
                    "Com <code>(\"Ana\",)</code>, a contagem dá <code>1</code>."],
         "x": "<code>(\"Ana\")</code> é só um texto entre parênteses, e o sqlite3 o lê como 3 valores (A, n, a): <code>ProgrammingError</code>. Tupla de um item leva vírgula: <code>(\"Ana\",)</code>."},
        {"k": "conceito", "pergunta": "Para que serve esta linha do SQLAlchemy?",
         "codigo": 'engine = create_engine("sqlite:///loja.db")',
         "opcoes": ["Cria a conexão com o banco a partir de um endereço; trocar SQLite por PostgreSQL é só mudar esse endereço", "Cria um banco na nuvem", "Converte o banco para CSV", "Apaga o banco antigo"],
         "correta": 0,
         "porques": ["", "O endereço sqlite:///loja.db é um arquivo local.", "Ele não converte nada.", "Ele não apaga nada."],
         "passos": ["create_engine cria a conexão a partir do endereço.",
                    "O pandas usa o engine: <code>pd.read_sql(consulta, engine)</code>.",
                    "Mudar de banco é só mudar o endereço."],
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
         "porques": ["", "A numeração segue o valor, e não o nome.", "Essa é a ordem do ranking; o resultado sai por nome.", "O SELECT pede o número, e não o valor."],
         "passos": ["Pelo valor: Bia (80) 1º, Caio (65) 2º, Ana (50) 3º.",
                    "O ORDER BY final ordena por nome.",
                    "Sai Ana 3, Bia 1 e Caio 2."],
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
         "porques": ["", "RANK dá a mesma posição no empate.", "RANK pula a posição seguinte: Caio é 3º.", "Ana e Bia empatam: as duas são 1."],
         "passos": ["Ana e Bia têm 80: as duas ficam em 1º.",
                    "A posição 2 é pulada.",
                    "Caio fica em 3º."],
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
         "porques": ["", "O primeiro não tem anterior: NULL (None), e não 0.", "O primeiro mês continua no resultado.", "O SELECT pede a diferença."],
         "passos": ["LAG traz a receita do mês anterior.",
                    "Mês 1: sem anterior, None. Mês 2: 130 − 100 = 30.",
                    "Mês 3: 120 − 130 = −10."],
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
         "porques": ["", "A window mantém todas as linhas.", "PARTITION BY separa por loja.", "Sem ORDER BY na window, é o total do grupo, e não acumulado."],
         "passos": ["PARTITION BY loja: o total de cada loja.",
                    "A: 10 + 30 = 40; B: 5.",
                    "Cada linha mantém seu valor, com o total ao lado."],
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
         "porques": ["", "B tem total 5: não passa de 20.", "O SELECT final pede só a loja.", "A tem 40, que passa de 20."],
         "passos": ["A CTE calcula os totais: A = 40 e B = 5.",
                    "O filtro fica com total &gt; 20.",
                    "Sai <code>[('A',)]</code>."],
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
         "porques": ["", "GROUP BY não vale dentro do OVER: OperationalError.", "ORDER BY loja ORDER BY valor repete a cláusula: OperationalError.", "WHERE não vale dentro do OVER: OperationalError."],
         "passos": ["PARTITION BY loja: cada loja tem seu ranking.",
                    "Na A: 30 é 1º e 10 é 2º.",
                    "Na B: 5 é 1º."],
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
         "porques": ["", "Ninguém passa do máximo, 90.", "Acima do mínimo (10), ficam Bia e Caio.", "COUNT dá 3: todos passam de 3."],
         "passos": ["A subconsulta calcula a média: (10 + 90 + 50) / 3 = 50.",
                    "Só Bia (90) passa de 50.",
                    "Sai <code>[('Bia',)]</code>."],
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
         "passos": ["Na linha 5, o WHERE usa uma window function.",
                    "Windows são calculadas depois do WHERE: <code>OperationalError</code>.",
                    "Calculando numa CTE e filtrando depois, sai <code>[('Bia',)]</code>."],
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
         "passos": ["Na linha 5, o LAG está sem o OVER.",
                    "Window function sem OVER: <code>OperationalError</code>.",
                    "Com <code>OVER (ORDER BY mes)</code>, sai <code>[(1, None), (2, 100), (3, 130)]</code>."],
         "x": "<code>LAG</code> é uma window function: precisa do <code>OVER (...)</code> dizendo a ordem. Sem ele, o banco acusa uso errado: <code>OperationalError</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>GROUP BY</code> e uma window function com <code>PARTITION BY</code>?",
         "opcoes": ["<code>GROUP BY</code> junta as linhas de cada grupo numa só; a window calcula por grupo, mas mantém todas as linhas", "São iguais", "A window só funciona com uma tabela", "<code>GROUP BY</code> é mais novo e substitui a window"],
         "correta": 0,
         "porques": ["", "Um junta as linhas, e o outro mantém.", "A window funciona com JOINs e várias tabelas.", "O GROUP BY é antigo, e as windows vieram depois."],
         "passos": ["GROUP BY: uma linha por grupo.",
                    "Window com PARTITION BY: o cálculo por grupo aparece em cada linha.",
                    "Use a window quando precisar do total e do detalhe juntos."],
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
         "porques": ["", "As categorias saem em ordem alfabética: RJ antes de SP.", "categories lista os distintos, e os códigos se repetem.", "Com RJ = 0 e SP = 1, os códigos são 1, 0, 1, 1."],
         "passos": ["As categorias, em ordem alfabética: RJ e SP.",
                    "RJ vira 0 e SP vira 1.",
                    "Os códigos: <code>[1, 0, 1, 1]</code>."],
         "x": "O tipo <code>category</code> guarda a lista de categorias uma vez e, em cada linha, só um código pequeno. Textos muito repetidos ocupam bem menos memória, no pandas e no Parquet."},
        {"k": "saida", "codigo": c('''
            import pandas as pd
            s = pd.Series(["SP", "RJ"] * 50000)
            print(len(s), s.nunique())
         '''),
         "opcoes": ["100000 2", "2 100000", "50000 2", "100000 100000"],
         "correta": 0,
         "porques": ["", "Está invertido: 100 mil linhas e 2 distintos.", "A lista de 2 repetida 50 mil vezes tem 100 mil.", "Só há 2 valores distintos."],
         "passos": ["A lista de 2 itens repetida 50 mil vezes: 100 mil linhas.",
                    "Os distintos são SP e RJ: 2.",
                    "Sai <code>100000 2</code>."],
         "x": "100 mil linhas com só 2 valores distintos: o caso ideal para <code>category</code> e para a compressão por coluna do Parquet, que guarda valores repetidos de um jeito compacto."},
        {"k": "conceito", "pergunta": "Um CSV de 2 GB virou um Parquet de 300 MB. O que explica a diferença?",
         "opcoes": ["O Parquet guarda os dados por coluna e comprime: valores parecidos ficam juntos e comprimem muito bem", "O Parquet apaga as linhas repetidas", "O Parquet arredonda os números", "Foi um erro: os dados se perderam"],
         "correta": 0,
         "porques": ["", "O Parquet não apaga linhas.", "O Parquet não arredonda: guarda os mesmos valores.", "Nada se perdeu: é compressão."],
         "passos": ["O Parquet guarda os valores de cada coluna juntos.",
                    "Valores parecidos lado a lado comprimem muito bem.",
                    "Números em binário ocupam menos que em texto."],
         "x": "Além de menor, o Parquet guarda os números em binário, sem converter para texto. Por isso também é mais rápido de ler."},
        {"k": "conceito", "pergunta": "O que o <code>columns</code> faz nesta leitura?",
         "codigo": 'df = pd.read_parquet("vendas.parquet", columns=["data", "valor"])',
         "opcoes": ["Lê do disco só essas duas colunas, sem carregar as outras", "Lê tudo e depois apaga as outras colunas", "Renomeia as colunas", "Cria duas colunas novas"],
         "correta": 0,
         "porques": ["", "O Parquet pula as outras colunas no disco.", "Para renomear, use <code>rename</code>.", "Ele lê colunas que já existem."],
         "passos": ["O Parquet guarda cada coluna separada.",
                    "Com columns, ele lê só data e valor.",
                    "As outras nem saem do disco."],
         "x": "Como os dados estão guardados por coluna, o Parquet pula o resto. Numa tabela com 200 colunas, ler 2 é muito mais rápido."},
        {"k": "conceito", "pergunta": "Você gravou um DataFrame em CSV e, ao ler de volta, a coluna de datas virou texto. E com o Parquet?",
         "opcoes": ["As datas voltam como datas: o Parquet guarda o tipo de cada coluna", "Também viram texto", "Viram números", "O Parquet não aceita datas"],
         "correta": 0,
         "porques": ["", "O Parquet guarda o tipo da coluna.", "As datas voltam como datas.", "O Parquet aceita datas."],
         "passos": ["No CSV, tudo é texto.",
                    "O Parquet grava o tipo de cada coluna.",
                    "Na leitura, as datas voltam como datas."],
         "x": "No CSV tudo é texto, e cada leitura adivinha os tipos de novo. O Parquet preserva datas, inteiros, categorias e floats."},
        {"k": "conceito", "pergunta": "Você vai mandar uma tabela pequena para alguém abrir no Excel. Qual formato?",
         "opcoes": ["CSV (ou Excel): qualquer programa abre", "Parquet, sempre", "Pickle", "JSON aninhado"],
         "correta": 0,
         "porques": ["", "O Excel não abre Parquet.", "Pickle é do Python e é inseguro de abrir.", "JSON aninhado não vira planilha."],
         "passos": ["A tabela é pequena e vai para uma pessoa.",
                    "O Excel abre CSV direto.",
                    "Parquet é para dados grandes e pipelines."],
         "x": "Parquet brilha em dados grandes e em pipelines. Para troca simples com pessoas e planilhas, o CSV continua imbatível."},
        {"k": "conceito", "pergunta": "O que é armazenamento por coluna?",
         "opcoes": ["Os valores de cada coluna ficam juntos no arquivo; somar uma coluna não exige ler as outras", "Cada coluna fica num arquivo separado na área de trabalho", "As linhas ficam em ordem alfabética", "Uma planilha com uma coluna só"],
         "correta": 0,
         "porques": ["", "As colunas ficam juntas no mesmo arquivo.", "A ordem das linhas não muda.", "O arquivo tem várias colunas."],
         "passos": ["No CSV, cada linha guarda todas as colunas.",
                    "No colunar, cada coluna guarda todos os seus valores juntos.",
                    "Somar uma coluna não exige ler as outras."],
         "x": "No CSV, cada linha guarda todas as colunas juntas (por linha). Análises costumam usar poucas colunas de muitas linhas, e é aí que o colunar vence."},
        {"k": "conceito", "pergunta": "Ao gravar, apareceu este erro. O que fazer?",
         "codigo": c('''
            df.to_parquet("saida.parquet")
            # ImportError: Unable to find a usable engine; tried using: 'pyarrow', 'fastparquet'.
         '''),
         "opcoes": ["Instalar o motor de Parquet: <code>pip install pyarrow</code>", "Trocar a extensão para .csv", "Atualizar o Windows", "Reinstalar o pandas"],
         "correta": 0,
         "porques": ["", "Trocar a extensão não instala o motor.", "O Windows não tem relação com o erro.", "O pandas não traz o motor junto."],
         "passos": ["O pandas usa outra biblioteca para gravar Parquet.",
                    "O erro diz que não achou pyarrow nem fastparquet.",
                    "<code>pip install pyarrow</code> resolve."],
         "x": "O pandas usa uma biblioteca por baixo para ler e gravar Parquet, e o <code>pyarrow</code> é a mais comum. Lembre de colocá-la no <code>requirements.txt</code>."},
        {"k": "conceito", "pergunta": "Por que o Parquet é tão usado em datasets de ML (Hugging Face, data lakes)?",
         "opcoes": ["Lê rápido, ocupa pouco, preserva os tipos e permite ler só parte das colunas", "Porque é o único formato que o Python lê", "Porque é mais fácil de editar à mão", "Porque não precisa de biblioteca"],
         "correta": 0,
         "porques": ["", "O Python lê vários formatos.", "Parquet é binário: não se edita à mão.", "Ele precisa de uma biblioteca, como o pyarrow."],
         "passos": ["Ocupa pouco: menos custo de armazenamento.",
                    "Lê rápido e só as colunas pedidas.",
                    "Preserva os tipos."],
         "x": "Com milhões de exemplos, cada GB economizado e cada coluna não lida fazem diferença no tempo e no custo."},
        {"k": "conceito", "pergunta": "Por que esta conversão economiza memória numa coluna com a UF de milhões de clientes?",
         "codigo": 'df["uf"] = df["uf"].astype("category")',
         "opcoes": ["Cada texto repetido vira um código pequeno que aponta para a lista de 27 UFs", "Porque apaga as UFs repetidas", "Porque transforma as UFs em letras minúsculas", "Não economiza nada"],
         "correta": 0,
         "porques": ["", "Nenhuma linha é apagada.", "O texto não muda.", "Economiza: milhões de textos viram códigos pequenos."],
         "passos": ["Em vez de guardar \"SP\" milhões de vezes, guarda uma vez.",
                    "Cada linha recebe um código pequeno.",
                    "O código aponta para a lista de 27 UFs."],
         "x": "Em vez de guardar \"SP\" milhões de vezes, guarda \"SP\" uma vez e um número em cada linha. O Parquet preserva esse tipo ao gravar."},
    ],

    # ------------------------------------------------------------------ Plotly
    "Plotly e gráficos interativos": [
        {"k": "conceito", "pergunta": "Neste gráfico, o que o <code>size=\"pop\"</code> faz?",
         "codigo": 'px.scatter(df, x="gdpPercap", y="lifeExp", size="pop", color="continent")',
         "opcoes": ["O tamanho de cada bolha mostra a população do país", "Filtra os países maiores", "Muda o tamanho da figura", "Ordena os pontos pela população"],
         "correta": 0,
         "porques": ["", "Nenhum país é filtrado: todos aparecem.", "O tamanho da figura vem de width e height.", "A ordem dos pontos não muda o desenho."],
         "passos": ["x é a renda e y, a expectativa de vida.",
                    "A cor separa os continentes.",
                    "<code>size=\"pop\"</code>: quanto maior a população, maior a bolha."],
         "x": "Com x, y, cor e tamanho, um único gráfico mostra quatro informações. É a força do gráfico de bolhas."},
        {"k": "conceito", "pergunta": "Para que serve o <code>hover_name=\"country\"</code>?",
         "codigo": 'px.scatter(df, x="gdpPercap", y="lifeExp", hover_name="country")',
         "opcoes": ["Ao passar o mouse sobre um ponto, o nome do país aparece no destaque do balão", "Escreve o nome de todos os países no gráfico", "Ordena os países", "Mostra só um país"],
         "correta": 0,
         "porques": ["", "O nome só aparece ao passar o mouse.", "A ordem não muda.", "Todos os países continuam no gráfico."],
         "passos": ["Cada ponto é um país.",
                    "Ao passar o mouse, aparece um balão.",
                    "<code>hover_name</code> põe o nome do país em destaque nele."],
         "x": "A interatividade deixa o gráfico limpo: o detalhe só aparece quando alguém pede, passando o mouse."},
        {"k": "conceito", "pergunta": "O que o <code>animation_frame=\"year\"</code> cria?",
         "opcoes": ["Uma animação com um quadro por ano e um botão de play", "Um gráfico para cada ano, lado a lado", "Uma linha do tempo estática", "Um filtro que mostra só o último ano"],
         "correta": 0,
         "porques": ["", "Lado a lado seria com facet_col.", "A animação se move: não é estática.", "Todos os anos viram quadros."],
         "passos": ["Cada ano vira um quadro.",
                    "Um botão de play e um controle deslizante passam pelos anos.",
                    "Os pontos se movem, contando a mudança."],
         "x": "Ver os pontos se moverem ano a ano conta a história da mudança, mas cuidado: animação é ótima numa tela e inútil num PDF."},
        {"k": "conceito", "pergunta": "O que esta linha produz?",
         "codigo": 'fig.write_html("grafico.html")',
         "opcoes": ["Um arquivo HTML com o gráfico interativo, que abre em qualquer navegador, sem Python", "Uma imagem PNG", "Uma página publicada na internet", "Um arquivo do Excel"],
         "correta": 0,
         "porques": ["", "Para imagem, use <code>write_image</code>.", "O arquivo fica no seu computador; publicar é outro passo.", "O Plotly não grava Excel."],
         "passos": ["<code>write_html</code> grava o gráfico num arquivo HTML.",
                    "O arquivo abre em qualquer navegador.",
                    "A interatividade continua: mouse, zoom e filtros."],
         "x": "É o jeito mais simples de compartilhar: manda o arquivo, e quem abrir pode passar o mouse, dar zoom e filtrar."},
        {"k": "conceito", "pergunta": "Para que serve o <code>log_x=True</code> num gráfico de renda por país?",
         "opcoes": ["Usa escala logarítmica no eixo x, espalhando valores que vão de centenas a centenas de milhares", "Esconde os valores pequenos", "Salva um log do gráfico", "Inverte o eixo x"],
         "correta": 0,
         "porques": ["", "Todos os valores continuam no gráfico.", "Não tem relação com registro (log) de arquivo.", "O eixo não é invertido."],
         "passos": ["A renda vai de centenas a centenas de milhares.",
                    "Na escala comum, os pobres se espremem num canto.",
                    "Na logarítmica, cada vez 10 ocupa o mesmo espaço."],
         "x": "Sem log, os países ricos esticam o eixo e todos os outros se espremem num canto. Com log, cada \"vezes 10\" ocupa o mesmo espaço."},
        {"k": "conceito", "pergunta": "Num relatório que vai ser impresso, o gráfico interativo ajuda?",
         "opcoes": ["Não: a interatividade some no papel; use um gráfico estático (ou exporte a imagem)", "Sim, sempre", "Sim, se tiver animação", "Só se for colorido"],
         "correta": 0,
         "porques": ["", "No papel, não há mouse.", "Animação não aparece no papel.", "A cor não traz a interatividade de volta."],
         "passos": ["A interatividade só funciona na tela.",
                    "No papel, sobra uma imagem parada.",
                    "Use um gráfico estático, com a mensagem no título."],
         "x": "Interativo é para explorar na tela e em dashboards. No papel ou num slide, ganha o estático bem pensado, com a mensagem no título."},
        {"k": "conceito", "pergunta": "O que este gráfico mostra?",
         "codigo": 'px.line(df, x="data", y="vendas", color="produto")',
         "opcoes": ["Uma linha de vendas ao longo do tempo para cada produto, com cores diferentes", "A soma de todos os produtos numa linha só", "Barras de vendas por produto", "Uma tabela"],
         "correta": 0,
         "porques": ["", "O color separa os produtos.", "px.line desenha linhas, e não barras.", "Ele desenha um gráfico."],
         "passos": ["x é a data e y, as vendas.",
                    "<code>color=\"produto\"</code> faz uma linha por produto.",
                    "Cada linha tem a sua cor."],
         "x": "O <code>color</code> separa os grupos. Com o dado em formato longo (data, produto, vendas), é uma linha de código."},
        {"k": "conceito", "pergunta": "Para que serve o <code>update_layout</code>?",
         "codigo": 'fig.update_layout(title="Vendas por mês", xaxis_title="Mês", yaxis_title="Reais")',
         "opcoes": ["Ajustar título, nomes dos eixos e outras configurações da aparência", "Atualizar os dados do gráfico", "Recarregar a página", "Trocar o tipo de gráfico"],
         "correta": 0,
         "porques": ["", "Os dados vêm do px; o layout só mexe na aparência.", "Ele não recarrega nada.", "O tipo vem da função do px."],
         "passos": ["<code>title</code> põe o título.",
                    "<code>xaxis_title</code> e <code>yaxis_title</code> nomeiam os eixos.",
                    "Só a aparência muda."],
         "x": "Os dados vêm no <code>px.algo(...)</code>; a aparência se ajusta depois, com <code>update_layout</code> e afins."},
        {"k": "conceito", "pergunta": "O que <code>nbins=20</code> faz neste histograma?",
         "codigo": 'px.histogram(df, x="idade", nbins=20)',
         "opcoes": ["Divide as idades em cerca de 20 faixas", "Mostra só 20 pessoas", "Limita a idade a 20 anos", "Cria 20 gráficos"],
         "correta": 0,
         "porques": ["", "Todas as pessoas entram.", "O eixo não é limitado.", "É um gráfico só."],
         "passos": ["O histograma agrupa as idades em faixas.",
                    "<code>nbins=20</code> pede cerca de 20 faixas.",
                    "Cada barra conta as pessoas da faixa."],
         "x": "É o mesmo papel do <code>bins</code> do Matplotlib: poucas faixas escondem detalhes; faixas demais viram ruído."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>plotly.express</code> e <code>plotly.graph_objects</code>?",
         "opcoes": ["O express cria o gráfico em uma linha a partir de um DataFrame; o graph_objects dá controle fino, peça por peça", "São bibliotecas sem relação", "O graph_objects só faz mapas", "O express não é interativo"],
         "correta": 0,
         "porques": ["", "Os dois são partes do Plotly.", "graph_objects faz qualquer tipo de gráfico.", "Os dois são interativos."],
         "passos": ["express: uma linha a partir de um DataFrame.",
                    "graph_objects: monta o gráfico peça por peça.",
                    "O express devolve uma figura do graph_objects."],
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
         "porques": ["", "A mesma semente gera os mesmos números.", "O <code>.all()</code> junta tudo num True só.", "Dá: a semente fixa garante o mesmo resultado."],
         "passos": ["Os dois geradores usam a semente 42.",
                    "Os dois sorteiam os mesmos 3 números.",
                    "<code>(a == b).all()</code> = <code>True</code>."],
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
         "porques": ["", "A semente reinicia a sequência inteira: a 2ª também se repete.", "Fixar a semente de novo repete a sequência.", "A 1ª chamada depois da semente repete a primeira."],
         "passos": ["Semente 7: primeira e segunda são sorteadas.",
                    "Semente 7 de novo: a sequência recomeça.",
                    "As duas chamadas se repetem: <code>True True</code>."],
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
         "porques": ["", "A mesma semente embaralha igual.", "A comparação dá um bool, e não a lista.", "A comparação dá um bool."],
         "passos": ["As duas listas começam iguais.",
                    "Os dois geradores têm semente 0: embaralham igual.",
                    "Sai <code>True</code>."],
         "x": "Embaralhar com um gerador de semente fixa dá sempre a mesma ordem. Vale para dividir treino e teste (<code>random_state</code> no scikit-learn)."},
        {"k": "saida", "codigo": c('''
            linhas = ["pandas==2.2.2", "numpy==1.26.4", "scikit-learn"]
            sem_versao = [l for l in linhas if "==" not in l]
            print(sem_versao)
         '''),
         "opcoes": ["['scikit-learn']", "['pandas==2.2.2', 'numpy==1.26.4']", "[]", "['scikit-learn', 'numpy==1.26.4']"],
         "correta": 0,
         "porques": ["", "Essas têm <code>==</code>: versão fixa.", "scikit-learn está sem versão.", "numpy tem versão fixa."],
         "passos": ["O filtro fica com as linhas sem <code>==</code>.",
                    "pandas e numpy têm versão fixa.",
                    "Sobra <code>['scikit-learn']</code>."],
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
         "porques": ["", "Sementes diferentes dão sequências diferentes.", "Com as sementes fixas, o resultado é sempre o mesmo.", "A comparação dá um bool."],
         "passos": ["Semente 1 gera uma sequência.",
                    "Semente 2 gera outra.",
                    "As listas diferem: <code>False</code>."],
         "x": "Sementes diferentes dão sequências diferentes. Por isso, ao reportar um resultado, diga qual semente usou (ou rode com várias)."},
        {"k": "lacuna", "pergunta": "Complete com a semente que reproduz esta saída.",
         "codigo": c('''
            import numpy as np
            rng = np.random.default_rng(____)
            print(rng.integers(0, 10, 3))
         '''),
         "opcoes": ["42", "-1", "0", "rng"], "correta": 0, "saida": "[0 7 6]",
         "porques": ["", "A semente não pode ser negativa: ValueError.", "A semente 0 gera outros números: [8 6 5].", "rng ainda não existe nessa linha: NameError."],
         "passos": ["A saída esperada é [0 7 6].",
                    "Essa sequência vem da semente 42.",
                    "A mesma semente reproduz os mesmos números em qualquer máquina."],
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
         "porques": ["", "shuffle espera uma lista: TypeError.", "choice espera uma sequência: TypeError.", "random() não recebe argumentos: TypeError."],
         "passos": ["<code>random.seed(10)</code> fixa o ponto de partida.",
                    "a e b são sorteados depois da mesma semente.",
                    "Saem iguais: <code>True</code>."],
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
         "passos": ["Na linha 4, o gerador é recriado com a semente 42 a cada volta.",
                    "Cada volta sorteia o mesmo número: o set tem <code>1</code> elemento.",
                    "Com <code>42 + i</code>, as sementes diferem, e saem <code>3</code> números distintos."],
         "x": "Recriar o gerador com a mesma semente em cada volta repete o mesmo número. Crie uma vez fora do laço, ou use uma semente diferente (mas fixa) por repetição."},
        {"k": "erro", "pergunta": "No notebook funcionava, mas depois de reiniciar o kernel quebrou. Em qual linha está o erro?",
         "codigo": c('''
            def normalizar(v):
                return [x / maximo for x in v]

            print(normalizar([2, 4]))
         '''),
         "linha": 2, "correcao": "    return [x / max(v) for x in v]", "saida": "[0.5, 1.0]",
         "passos": ["Na linha 2, a função usa <code>maximo</code>, que ela não recebe nem cria.",
                    "Depois de reiniciar, essa variável não existe: <code>NameError</code>.",
                    "Com <code>max(v)</code>, sai <code>[0.5, 1.0]</code>."],
         "x": "A função dependia de uma variável <code>maximo</code> criada em outra célula (estado escondido). Ao reiniciar, ela não existe: <code>NameError</code>. Funções devem receber o que usam."},
        {"k": "conceito", "pergunta": "Seu modelo deu 91% de acurácia com a semente 42. Como reportar de forma honesta?",
         "opcoes": ["Rodar com várias sementes e mostrar a média e a variação (ex.: 90,2% ± 0,8)", "Reportar só o 91%", "Testar sementes até achar a melhor e reportar essa", "Não falar da semente"],
         "correta": 0,
         "porques": ["", "Um número só pode ser sorte da semente.", "Escolher a melhor semente engana: é otimista.", "Sem a semente, ninguém reproduz."],
         "passos": ["Rode com várias sementes (5, por exemplo).",
                    "Calcule a média e a variação.",
                    "Reporte: 90,2% ± 0,8."],
         "x": "Um número só pode ser sorte da semente. Média e variação mostram o que dá para esperar de verdade."},
    ],

    # ------------------------------------------------------------------ Storytelling
    "Storytelling com dados": [
        {"k": "conceito", "pergunta": "Qual é o melhor título para um gráfico numa apresentação?",
         "opcoes": ["\"Vendas caíram 18% depois do aumento de preço\"", "\"Vendas por mês\"", "\"Gráfico 1\"", "\"Análise de dados de vendas 2025\""],
         "correta": 0,
         "porques": ["", "Diz o assunto, mas não a conclusão.", "Não diz nada.", "Diz o assunto, mas não a descoberta."],
         "passos": ["O título deve dizer a conclusão.",
                    "\"Vendas caíram 18% depois do aumento de preço\" já é a mensagem.",
                    "O gráfico vira a prova."],
         "x": "O título diz a conclusão. Quem só ler o título já sai com a mensagem; o gráfico vira a prova."},
        {"k": "conceito", "pergunta": "Qual estrutura funciona bem numa apresentação de dados?",
         "opcoes": ["Contexto, descoberta e ação", "Todos os gráficos que você fez, na ordem em que fez", "Só tabelas, para ninguém duvidar", "Conclusão no último slide, como surpresa"],
         "correta": 0,
         "porques": ["", "A ordem em que você fez não é a ordem da história.", "Tabelas cansam; gráficos bem escolhidos comunicam.", "A conclusão no fim faz a plateia se perder."],
         "passos": ["Contexto: qual era a pergunta.",
                    "Descoberta: o que os dados mostram.",
                    "Ação: o que fazer."],
         "x": "Contexto (qual era a pergunta), descoberta (o que os dados mostram) e ação (o que fazer). Sem a ação, a análise não muda nada."},
        {"k": "conceito", "pergunta": "Um gráfico tem 8 linhas, mas só uma importa para a mensagem. Como destacá-la?",
         "opcoes": ["Pintar só ela com uma cor forte e deixar as outras em cinza", "Usar 8 cores bem vivas", "Aumentar todas as linhas", "Colocar 8 legendas"],
         "correta": 0,
         "porques": ["", "8 cores vivas competem entre si.", "Se tudo aumenta, nada se destaca.", "Legendas não guiam o olhar."],
         "passos": ["Cor chama atenção.",
                    "Use a cor forte só na linha importante.",
                    "As outras, em cinza, viram contexto."],
         "x": "Cor é atenção. Gastá-la só onde importa guia o olhar sem esforço."},
        {"k": "conceito", "pergunta": "O que tirar de um gráfico para ele comunicar melhor?",
         "opcoes": ["Grades pesadas, efeitos 3D, cores sem significado e legendas desnecessárias", "O título", "Os rótulos dos eixos", "Os dados"],
         "correta": 0,
         "porques": ["", "O título traz a mensagem.", "Sem rótulos, ninguém sabe o que é cada eixo.", "Os dados são o gráfico."],
         "passos": ["Cada enfeite compete com a mensagem.",
                    "Tire grades pesadas, 3D e cores sem significado.",
                    "Fica mais limpo e claro."],
         "x": "Cada elemento que não sustenta a mensagem compete com ela. Menos enfeite, mais clareza."},
        {"k": "conceito", "pergunta": "Você vai apresentar para a diretoria. O que muda em relação à apresentação para o time técnico?",
         "opcoes": ["O impacto e a recomendação vêm primeiro; o detalhe técnico fica de apoio, para quem perguntar", "Nada: a mesma apresentação serve para todos", "Mais código nos slides", "Mais tabelas e menos gráficos"],
         "correta": 0,
         "porques": ["", "Públicos diferentes precisam de coisas diferentes.", "Código não ajuda quem decide.", "Tabelas demais escondem a mensagem."],
         "passos": ["A diretoria precisa decidir.",
                    "Impacto e recomendação vêm primeiro.",
                    "O detalhe técnico fica de apoio, para as perguntas."],
         "x": "Pense em quem ouve: o que essa pessoa precisa decidir e com que informação."},
        {"k": "conceito", "pergunta": "Você mostrou que os cancelamentos sobem no 3º mês de assinatura. Qual é o melhor fechamento?",
         "opcoes": ["Uma recomendação concreta: \"oferecer um bônus no fim do 2º mês, testando primeiro com 10% dos clientes\"", "\"Dúvidas?\"", "Mais um gráfico com os mesmos dados", "A lista de ferramentas usadas"],
         "correta": 0,
         "porques": ["", "Não fecha com uma ação.", "Repete o que já foi mostrado.", "Ferramentas não interessam a quem decide."],
         "passos": ["A descoberta: os cancelamentos sobem no 3º mês.",
                    "A ação: um bônus no fim do 2º mês.",
                    "Testar com 10% primeiro torna fácil aprovar."],
         "x": "A ação é o último ato: o que fazer, com quem e como medir. Um teste pequeno torna a recomendação fácil de aprovar."},
        {"k": "conceito", "pergunta": "Um gráfico de pizza tem 9 fatias de tamanhos parecidos. O que fazer?",
         "opcoes": ["Trocar por barras ordenadas: comparar comprimentos é muito mais fácil que comparar ângulos", "Deixar a pizza em 3D", "Colocar mais cores", "Tirar as porcentagens"],
         "correta": 0,
         "porques": ["", "O 3D distorce os ângulos.", "Mais cores não ajudam a comparar.", "Sem porcentagens, fica ainda mais difícil."],
         "passos": ["Ângulos parecidos são difíceis de comparar.",
                    "Barras ordenadas mostram comprimentos.",
                    "A diferença fica visível na hora."],
         "x": "Pizza só funciona com 2 ou 3 partes bem diferentes. Com muitas fatias parecidas, ninguém percebe a diferença."},
        {"k": "conceito", "pergunta": "O que é a \"ideia principal\" de uma apresentação?",
         "opcoes": ["Uma frase que resume a descoberta e o que fazer com ela", "O título da empresa", "A lista de todos os gráficos", "O nome do dataset"],
         "correta": 0,
         "porques": ["", "O nome da empresa não é mensagem.", "Uma lista de gráficos não é uma ideia.", "O dataset é o meio, e não a mensagem."],
         "passos": ["Resuma numa frase a descoberta.",
                    "Inclua o que fazer com ela.",
                    "Se não cabe numa frase, a apresentação não está pronta."],
         "x": "Se você não consegue dizer a mensagem em uma frase, a apresentação ainda não está pronta."},
        {"k": "conceito", "pergunta": "\"O tempo médio de resposta é 4 horas.\" O que falta para esse número dizer alguma coisa?",
         "opcoes": ["Comparação: como era antes, qual é a meta ou como está a concorrência", "Mais casas decimais", "Um gráfico de pizza", "Nada"],
         "correta": 0,
         "porques": ["", "Precisão não dá sentido ao número.", "Pizza não compara com nada.", "Sem referência, não dá para saber se 4 horas é bom ou ruim."],
         "passos": ["Um número sozinho não é bom nem ruim.",
                    "Compare com antes, com a meta ou com a concorrência.",
                    "\"Caiu de 9 para 4 horas, e a meta é 3\"."],
         "x": "Número sem referência não é bom nem ruim. \"Caiu de 9 para 4 horas, e a meta é 3\" já conta uma história."},
        {"k": "conceito", "pergunta": "Para que serve esta linha no gráfico?",
         "codigo": 'ax.annotate("Lançamento do app", xy=(mes_lancamento, valor))',
         "opcoes": ["Escrever, perto do ponto, o que explica a mudança", "Apagar o ponto", "Mudar a cor da linha", "Salvar o gráfico"],
         "correta": 0,
         "porques": ["", "Ele escreve, e não apaga.", "A cor da linha não muda.", "Para salvar, use savefig."],
         "passos": ["<code>annotate</code> escreve um texto no gráfico.",
                    "<code>xy</code> é o ponto que ele explica.",
                    "Responde o \"por que mudou aqui?\"."],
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
         "porques": ["", "O Streamlit roda o script todo, e não uma linha.", "A página se atualiza sozinha.", "O app continua aberto."],
         "passos": ["A pessoa mexe no slider.",
                    "O Streamlit roda o script de cima a baixo.",
                    "O print aparece de novo no terminal, e ano tem o valor novo."],
         "x": "É o modelo do Streamlit: cada interação reexecuta o script. Simples de escrever, mas o que for lento precisa de cache."},
        {"k": "conceito", "pergunta": "Carregar o CSV leva 20 segundos, e o app trava a cada clique. O que usar?",
         "opcoes": ["<code>@st.cache_data</code> na função que carrega os dados", "Um <code>time.sleep</code>", "Mais sliders", "Reiniciar o servidor a cada clique"],
         "correta": 0,
         "porques": ["", "sleep só deixa mais lento.", "Mais sliders não ajudam.", "Reiniciar é ainda mais lento."],
         "passos": ["Cada clique roda o script todo, inclusive a leitura.",
                    "<code>@st.cache_data</code> guarda o resultado da função.",
                    "A leitura só roda de novo se os argumentos mudarem."],
         "x": "Com o cache, a função só roda de novo se os argumentos mudarem; nas outras vezes, devolve o resultado guardado."},
        {"k": "conceito", "pergunta": "Você rodou <code>python app.py</code> e nenhum app abriu. Qual é o comando certo?",
         "opcoes": ["<code>streamlit run app.py</code>", "<code>python -m app</code>", "<code>pip run app.py</code>", "<code>st app.py</code>"],
         "correta": 0,
         "porques": ["", "<code>python -m app</code> roda o script como módulo, sem servidor.", "pip não roda apps.", "Não existe o comando st."],
         "passos": ["O Streamlit precisa de um servidor.",
                    "<code>streamlit run app.py</code> sobe o servidor.",
                    "O app abre no navegador, em localhost:8501."],
         "x": "O <code>streamlit run</code> sobe um servidor local e abre o app no navegador, em geral em <code>localhost:8501</code>."},
        {"k": "conceito", "pergunta": "O que a variável <code>ano</code> recebe?",
         "codigo": 'ano = st.slider("Ano", 1952, 2007, 2007, step=5)',
         "opcoes": ["O valor escolhido no slider (que começa em 2007)", "A lista de todos os anos", "O texto \"Ano\"", "Sempre 1952"],
         "correta": 0,
         "porques": ["", "O slider devolve um valor só.", "\"Ano\" é o rótulo.", "1952 é o mínimo; o inicial é 2007."],
         "passos": ["Argumentos: rótulo, mínimo 1952, máximo 2007 e inicial 2007.",
                    "<code>step=5</code>: de 5 em 5.",
                    "ano recebe o valor escolhido."],
         "x": "Os widgets do Streamlit devolvem o valor atual. Os argumentos são: rótulo, mínimo, máximo, valor inicial e passo."},
        {"k": "conceito", "pergunta": "O que <code>st.selectbox(\"Continente\", opcoes)</code> faz?",
         "opcoes": ["Mostra uma caixa de seleção com as opções e devolve a escolhida", "Seleciona todas as opções", "Cria um gráfico de barras", "Filtra o DataFrame sozinho"],
         "correta": 0,
         "porques": ["", "Ele devolve uma opção só.", "Ele cria uma caixa, e não um gráfico.", "O filtro é com você."],
         "passos": ["Mostra uma caixa com as opções.",
                    "Devolve a escolhida.",
                    "Você filtra: <code>df[df[\"continent\"] == escolhido]</code>."],
         "x": "Você usa o valor devolvido para filtrar os dados: <code>df[df[\"continent\"] == escolhido]</code>."},
        {"k": "conceito", "pergunta": "O que esta linha mostra na página?",
         "codigo": 'st.metric("Vendas do mês", "1.200", "+5%")',
         "opcoes": ["Um número grande (1.200) com a variação (+5%) destacada", "Um gráfico de linha", "Uma tabela de vendas", "Um botão"],
         "correta": 0,
         "porques": ["", "Gráficos de linha vêm de outras funções.", "Tabelas vêm do <code>st.dataframe</code>.", "Botões vêm do <code>st.button</code>."],
         "passos": ["O rótulo: Vendas do mês.",
                    "O valor grande: 1.200.",
                    "A variação: +5%, com seta e cor."],
         "x": "<code>st.metric</code> é o cartão de indicador dos dashboards: valor atual e variação, com seta e cor."},
        {"k": "conceito", "pergunta": "O que <code>col1, col2, col3 = st.columns(3)</code> permite?",
         "opcoes": ["Colocar elementos lado a lado, em 3 colunas", "Criar uma tabela de 3 colunas", "Dividir os dados em 3 partes", "Abrir 3 apps"],
         "correta": 0,
         "porques": ["", "Tabelas vêm do <code>st.dataframe</code>.", "Ele divide a tela, e não os dados.", "É um app só."],
         "passos": ["<code>st.columns(3)</code> divide a largura em 3.",
                    "Cada coluna recebe elementos.",
                    "Ex.: três <code>metric</code> lado a lado."],
         "x": "Depois, <code>col1.metric(...)</code>, <code>col2.metric(...)</code>… montam uma linha de indicadores."},
        {"k": "conceito", "pergunta": "Por que separar a lógica (funções que filtram e calculam) da interface do Streamlit?",
         "opcoes": ["Dá para testar a lógica com pytest, sem abrir o app, e reaproveitá-la em outro lugar", "Porque o Streamlit exige", "Para o app ficar mais bonito", "Não há vantagem"],
         "correta": 0,
         "porques": ["", "O Streamlit não exige.", "A aparência não muda.", "Há vantagem: testes e reuso."],
         "passos": ["A lógica fica em funções puras.",
                    "O pytest testa essas funções sem abrir o app.",
                    "O app só lê os widgets e mostra."],
         "x": "O app fica fino: lê os widgets, chama as funções e mostra o resultado. Os cálculos ficam testáveis."},
        {"k": "conceito", "pergunta": "Para que serve o <code>st.session_state</code>?",
         "opcoes": ["Guardar valores entre as reexecuções do script, como um contador ou os itens de um carrinho", "Salvar o app num arquivo", "Guardar a senha do usuário", "Acelerar os gráficos"],
         "correta": 0,
         "porques": ["", "Ele guarda na memória da sessão, e não num arquivo.", "Senhas não vão no session_state.", "Ele guarda valores, e não acelera."],
         "passos": ["Cada clique roda o script todo.",
                    "Variáveis comuns recomeçam do zero.",
                    "O session_state guarda valores enquanto a pessoa usa o app."],
         "x": "Como o script roda de novo a cada clique, variáveis comuns recomeçam do zero. O <code>session_state</code> sobrevive enquanto a pessoa usa o app."},
        {"k": "conceito", "pergunta": "Como publicar o app de graça para outras pessoas usarem?",
         "opcoes": ["No Streamlit Community Cloud, ligado ao repositório do GitHub (com o <code>requirements.txt</code>)", "Mandando o arquivo .py por e-mail", "Só pagando um servidor", "Não dá para publicar"],
         "correta": 0,
         "porques": ["", "Por e-mail, a pessoa precisaria instalar tudo.", "O Community Cloud é gratuito.", "Dá para publicar."],
         "passos": ["Suba o código e o requirements.txt no GitHub.",
                    "Ligue o repositório ao Streamlit Community Cloud.",
                    "Cada push atualiza o app."],
         "x": "Cada push no repositório atualiza o app. Segredos (chaves de API) vão nas configurações do serviço, nunca no código."},
    ],
}
