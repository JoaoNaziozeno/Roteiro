# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 2 (parte B): SQL, formatos, NumPy/Pandas avançado e boas práticas."""
from lesson_factory import *

AULAS = {}

AULAS["SQL: SELECT, WHERE, JOIN, GROUP BY"] = aula(
    45,
    "Os dados das empresas não moram em CSVs: moram em bancos de dados. E a língua para conversar com eles, há 50 anos, é o SQL. Em quase toda vaga de dados e IA, SQL aparece na lista de requisitos.",
    ["escrever consultas com <code>SELECT</code>, <code>WHERE</code> e <code>ORDER BY</code>;", "agrupar com <code>GROUP BY</code>;", "juntar tabelas com <code>JOIN</code>."],
    ["Pandas: filtrar, agrupar e juntar (as ideias são as mesmas)."],
    [
        chute("O que essa consulta devolve?", ["Todos os clientes.", "O nome dos clientes de Recife.", "Quantos clientes há em Recife."], 1,
              ["O <code>WHERE</code> filtra.", "Isso! <code>SELECT</code> escolhe as colunas, <code>FROM</code> a tabela e <code>WHERE</code> as linhas.", "Para contar seria <code>SELECT COUNT(*)</code>."],
              "SQL se lê quase como uma frase em inglês: selecione isto, da tabela tal, onde tal condição.",
              cod="SELECT nome FROM clientes WHERE cidade = 'Recife';", rot="Chute antes de ver"),
        texto('A ordem que a consulta segue',
              '<p>Um <code>SELECT</code> devolve linhas e não altera o banco. A documentação do SQLite descreve o '
              'cálculo em passos (como ilustração): os dados de entrada vêm do <b>FROM</b> (tabelas, subconsultas, '
              'junções); o <b>WHERE</b> avalia cada linha e mantém só as que dão verdadeiro (falso ou '
              '<code>NULL</code> saem); e as linhas de resultado são calculadas pelas expressões do '
              '<code>SELECT</code>, linha a linha ou, numa consulta de agregação, <b>por grupo de linhas</b> '
              '(<code>GROUP BY</code>). O comum é toda coluna estar numa função de agregação ou no <code>GROUP '
              'BY</code>; uma que não está em nenhum dos dois é chamada de coluna “nua”. Sem <code>ORDER BY</code>, '
              '<b>a ordem das linhas é indefinida</b>.</p>'
              + '<p>No <code>LEFT JOIN</code>, uma condição posta no <code>WHERE</code> descarta as linhas com '
              '<code>NULL</code> que a junção acrescentou; a mesma condição no <code>ON</code> as mantém. No '
              'Python, <code>sqlite3.connect(":memory:")</code> cria um banco só na memória, e a documentação '
              'avisa: <b>nunca monte consultas com operações de string</b>, porque isso abre espaço para injeção de '
              'SQL (um atacante fecha a aspa e injeta <code>OR TRUE</code>). Use <code>?</code> e passe os valores '
              'numa tupla para <code>execute()</code>, tantos quantos <code>?</code> houver.</p>'
              + '<p><i>Fontes: <a href="https://www.sqlite.org/lang_select.html" target="_blank" '
              'rel="noopener">SQLite, “SELECT”, seções 2.1, 2.3, 2.4, 2.5 e 4</a> (domínio público) e <a '
              'href="https://docs.python.org/pt-br/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries" '
              'target="_blank" rel="noopener">documentação do Python, sqlite3, “How to use placeholders to bind '
              'values in SQL queries”</a>.</i></p>',
              rot='Teoria · documentação do SQLite e do Python'),
        nota("A anatomia de uma consulta", [
            ("<code>SELECT col1, col2</code>", "selecione", "Quais colunas. <code>*</code> traz todas."),
            ("<code>FROM tabela</code>", "de", "De qual tabela."),
            ("<code>WHERE condição</code>", "onde", "Filtra linhas: <code>=</code>, <code>&gt;</code>, <code>AND</code>, <code>OR</code>, <code>LIKE 'Re%'</code>, <code>IN (...)</code>."),
            ("<code>GROUP BY col</code> + <code>COUNT</code>, <code>SUM</code>, <code>AVG</code>", "agrupe", "Uma linha por grupo. <code>HAVING</code> filtra os grupos."),
            ("<code>JOIN outra ON a.id = b.id</code>", "junte", "<code>LEFT JOIN</code> mantém todas as linhas da esquerda."),
            ("<code>ORDER BY col DESC LIMIT 10</code>", "ordene e limite", "Os 10 maiores."),
        ], rot="Agora sim, a sintaxe"),
        passos("Total por cidade, só as grandes", [
            ("<code>SELECT cidade, SUM(valor) AS total</code>", "As colunas do resultado."),
            ("<code>FROM vendas</code>", "A tabela."),
            ("<code>WHERE data &gt;= '2025-01-01'</code>", "Filtra as linhas antes de agrupar."),
            ("<code>GROUP BY cidade</code>", "Uma linha por cidade."),
            ("<code>HAVING SUM(valor) &gt; 1000 ORDER BY total DESC</code>", "Filtra os grupos e ordena."),
        ], fim="O banco executa em outra ordem: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. Por isso o <code>WHERE</code> não enxerga apelidos criados no <code>SELECT</code>."),
        cod("Sua primeira consulta", "O banco SQLite em memória já tem a tabela <code>vendas</code>. Escreva em <code>consulta</code> o SQL que devolve <b>cidade e total vendido</b>, ordenado do maior total para o menor.",
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE vendas (cidade TEXT, valor REAL);
INSERT INTO vendas VALUES ('Recife', 100), ('Natal', 40), ('Recife', 60), ('Natal', 80), ('Salvador', 30);
""")

consulta = "SELECT * FROM vendas"

resultado = con.execute(consulta).fetchall()
print(resultado)
''',
            [("Resultado correto", "assert resultado == [('Recife', 160.0), ('Natal', 120.0), ('Salvador', 30.0)], f'resultado = {resultado}'")],
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE vendas (cidade TEXT, valor REAL);
INSERT INTO vendas VALUES ('Recife', 100), ('Natal', 40), ('Recife', 60), ('Natal', 80), ('Salvador', 30);
""")

consulta = "SELECT cidade, SUM(valor) AS total FROM vendas GROUP BY cidade ORDER BY total DESC"

resultado = con.execute(consulta).fetchall()
print(resultado)
''', ["<code>SELECT cidade, SUM(valor) AS total FROM vendas GROUP BY cidade</code>", "No final: <code>ORDER BY total DESC</code>."]),
        cod("JOIN", "Escreva a consulta que devolve o <b>nome do cliente</b> e o <b>número de pedidos</b> de cada cliente que fez pelo menos um pedido, em ordem alfabética.",
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE clientes (id INTEGER, nome TEXT);
CREATE TABLE pedidos (id INTEGER, id_cliente INTEGER);
INSERT INTO clientes VALUES (1, 'Bia'), (2, 'Ana'), (3, 'Caio');
INSERT INTO pedidos VALUES (10, 1), (11, 2), (12, 1), (13, 1);
""")

consulta = ""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''',
            [("Resultado correto", "assert con.execute(consulta).fetchall() == [('Ana', 1), ('Bia', 3)], f'deu {con.execute(consulta).fetchall()}'")],
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE clientes (id INTEGER, nome TEXT);
CREATE TABLE pedidos (id INTEGER, id_cliente INTEGER);
INSERT INTO clientes VALUES (1, 'Bia'), (2, 'Ana'), (3, 'Caio');
INSERT INTO pedidos VALUES (10, 1), (11, 2), (12, 1), (13, 1);
""")

consulta = """
SELECT c.nome, COUNT(p.id) AS n
FROM clientes c
JOIN pedidos p ON p.id_cliente = c.id
GROUP BY c.nome
ORDER BY c.nome
"""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''', ["<code>FROM clientes c JOIN pedidos p ON p.id_cliente = c.id</code>", "Agrupe por nome e conte os pedidos."], rot="Mão no código · nível 2"),
        erros([
            ("Usar <code>WHERE</code> para filtrar o resultado de um <code>SUM</code>.", "Filtro sobre grupos é <code>HAVING</code>."),
            ("Esquecer a condição do <code>JOIN</code>.", "Cada linha casa com todas as outras (produto cartesiano): milhões de linhas por engano."),
            ("Montar SQL juntando texto com o que o usuário digitou.", "Abre caminho para <b>SQL injection</b>. Use parâmetros: <code>con.execute(\"... WHERE id = ?\", (id,))</code>."),
        ]),
        ponte("SQL na vida de quem faz IA",
              "<p>Antes de treinar, alguém precisa extrair os dados do banco com SQL. Depois, previsões são gravadas de volta em tabelas. E com a extensão <b>pgvector</b>, o próprio Postgres faz busca por similaridade para RAG (Fase 6). Até agentes de IA geram SQL para responder perguntas sobre dados.</p>"),
        quiz([
            ("Qual cláusula filtra grupos depois do <code>GROUP BY</code>?", ["<code>WHERE</code>", "<code>HAVING</code>", "<code>ORDER BY</code>"], 1, "<code>WHERE</code> filtra linhas antes; <code>HAVING</code>, grupos depois."),
            ("O que um <code>LEFT JOIN</code> garante?", ["Só as linhas que casam.", "Todas as linhas da tabela da esquerda.", "Ordem alfabética."], 1, "As sem par recebem nulos."),
            ("Como evitar SQL injection?", ["Usando letras maiúsculas.", "Usando consultas com parâmetros (<code>?</code>).", "Usando <code>LIMIT</code>."], 1, "Nunca concatene texto do usuário."),
        ]),
    ],
    ["<code>SELECT</code> colunas <code>FROM</code> tabela <code>WHERE</code> condição.", "<code>GROUP BY</code> com agregações; <code>HAVING</code> filtra grupos.", "<code>JOIN ... ON</code> junta tabelas; use parâmetros, nunca concatenação."],
    "Ler CSV, Excel e JSON com Pandas.",
    livro=("MLCC:", "Google Machine Learning Crash Course, módulo “Working with data”", "Que cuidados com a qualidade dos dados o curso destaca?"))

AULAS["Ler CSV, Excel e JSON"] = aula(
    30,
    "Com o módulo <code>csv</code> você leu arquivo linha por linha. Com o Pandas, uma linha de código carrega o arquivo inteiro numa tabela, já com tipos, datas e ausentes tratados, venha ele de CSV, Excel, JSON ou de uma URL.",
    ["usar <code>read_csv</code>, <code>read_excel</code> e <code>read_json</code>;", "ajustar separador, decimal, codificação e datas;", "gravar resultados com <code>to_csv</code>."],
    ["Pandas: DataFrames e Series; json e csv."],
    [
        chute("Um CSV brasileiro usa <code>;</code> como separador e vírgula como decimal. O que acontece com <code>pd.read_csv(\"vendas.csv\")</code> sem ajustes?", ["Funciona perfeitamente.", "Tudo vira uma coluna só, com o texto inteiro.", "Dá erro de codificação sempre."], 1,
              ["O padrão do Pandas é vírgula como separador.", "Isso! Sem <code>sep=\";\"</code>, o Pandas não acha separadores e põe cada linha numa coluna só.", "Codificação é outro problema possível, mas não é o principal aqui."],
              "<code>pd.read_csv(\"vendas.csv\", sep=\";\", decimal=\",\")</code> resolve."),
        texto('Os parâmetros que salvam um CSV brasileiro',
              '<p>No <code>read_csv</code>: <code>sep</code> é o separador (padrão: vírgula); <code>decimal</code> '
              'é o caractere decimal (a documentação sugere <code>","</code> para dados europeus, e o mesmo vale '
              'para os brasileiros); <code>encoding</code> é a codificação; <code>parse_dates</code> diz quais '
              'colunas viram data, e, se alguma data não puder ser convertida, <b>a coluna inteira volta como '
              'texto</b>; <code>dayfirst=True</code> lê datas no formato DD/MM.</p>'
              + '<p><code>read_json(..., lines=True)</code> lê <b>um objeto JSON por linha</b> (o formato JSONL). '
              '<code>read_excel</code> depende de uma biblioteca externa conforme o formato (para '
              '<code>.xlsx</code>, o <code>openpyxl</code>). E <code>to_csv</code> grava o índice por padrão; '
              '<code>index=False</code> evita isso.</p>'
              + '<p><i>Fontes: <a href="https://pandas.pydata.org/docs/user_guide/io.html#parsing-options" '
              'target="_blank" rel="noopener">documentação do pandas, “IO tools”, “Parsing options”</a>, <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.read_json.html" target="_blank" '
              'rel="noopener">read_json</a>, <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html" target="_blank" '
              'rel="noopener">read_excel</a> e <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html" target="_blank" '
              'rel="noopener">DataFrame.to_csv</a> (em inglês).</i></p>',
              rot='Teoria · documentação do pandas'),
        nota("Os leitores", [
            ("<code>pd.read_csv(caminho, sep=\";\", decimal=\",\", encoding=\"latin-1\")</code>", "CSV", "Também lê direto de URL."),
            ("<code>parse_dates=[\"data\"]</code>", "datas", "Converte a coluna em datas na leitura."),
            ("<code>usecols=[...]</code>, <code>nrows=1000</code>", "ler só parte", "Ótimo para arquivos grandes."),
            ("<code>pd.read_excel(caminho, sheet_name=\"Vendas\")</code>", "Excel", "Precisa do pacote <code>openpyxl</code>."),
            ("<code>pd.read_json(caminho, lines=True)</code>", "JSON / JSONL", "<code>lines=True</code> para um objeto por linha."),
            ("<code>df.to_csv(\"saida.csv\", index=False)</code>", "gravar", "<code>index=False</code> evita uma coluna extra de índice."),
        ]),
        cod("Lendo um CSV brasileiro", "O texto <code>dados</code> imita um CSV exportado de um sistema brasileiro. Leia com <code>pd.read_csv</code> (use <code>io.StringIO(dados)</code>) acertando separador, decimal e datas, e imprima o valor total.",
            '''
import io
import pandas as pd

dados = """data;produto;valor
05/01/2025;caneta;2,50
12/01/2025;caderno;18,00
03/02/2025;mochila;120,00
"""

df = pd.read_csv(io.StringIO(dados))

print(df)
''',
            [("Três colunas", "assert list(df.columns) == ['data', 'produto', 'valor'], f'colunas = {list(df.columns)}'"),
             ("Valor numérico, total 140.5", "assert df['valor'].sum() == 140.5, f'soma = {df[\"valor\"].sum()}'"),
             ("Data como data (dia primeiro)", "assert str(df['data'].dtype).startswith('datetime') and df['data'].iloc[0].month == 1 and df['data'].iloc[2].month == 2, 'use parse_dates e dayfirst=True'")],
            '''
import io
import pandas as pd

dados = """data;produto;valor
05/01/2025;caneta;2,50
12/01/2025;caderno;18,00
03/02/2025;mochila;120,00
"""

df = pd.read_csv(io.StringIO(dados), sep=";", decimal=",", parse_dates=["data"], dayfirst=True)

print(df)
''', ["<code>sep=\";\"</code> e <code>decimal=\",\"</code>.", "<code>parse_dates=[\"data\"], dayfirst=True</code> lê dia/mês/ano."]),
        cod("JSONL para tabela", "Datasets de LLM costumam vir em JSONL (um JSON por linha). Leia o texto com <code>pd.read_json(..., lines=True)</code> e calcule a média de tokens por exemplo.",
            '''
import io
import pandas as pd

jsonl = """{"pergunta": "O que é IA?", "tokens": 12}
{"pergunta": "Explique RAG.", "tokens": 30}
{"pergunta": "O que é um token?", "tokens": 18}
"""

media = None
print(media)
''',
            [("Média 20", "assert media == 20, f'media = {media}'")],
            '''
import io
import pandas as pd

jsonl = """{"pergunta": "O que é IA?", "tokens": 12}
{"pergunta": "Explique RAG.", "tokens": 30}
{"pergunta": "O que é um token?", "tokens": 18}
"""

df = pd.read_json(io.StringIO(jsonl), lines=True)
media = df["tokens"].mean()
print(media)
''', ["<code>pd.read_json(io.StringIO(jsonl), lines=True)</code>"], rot="Mão no código · nível 2"),
        erros([
            ("Acentos estranhos (<code>SÃ£o Paulo</code>).", "O arquivo não é UTF-8. Tente <code>encoding=\"latin-1\"</code>."),
            ("Datas lidas como texto ou com dia e mês trocados.", "<code>parse_dates</code> e <code>dayfirst=True</code> para o formato brasileiro."),
            ("Coluna <code>Unnamed: 0</code> aparecendo.", "O arquivo foi salvo com o índice. Grave com <code>index=False</code>."),
        ]),
        ponte("Os formatos dos datasets de IA",
              "<p>No Hugging Face, datasets aparecem em CSV, JSONL e Parquet. Conjuntos de avaliação de LLMs costumam ser JSONL com pergunta e resposta esperada. Saber carregar qualquer um deles numa tabela é o primeiro passo de qualquer experimento.</p>"),
        quiz([
            ("Qual parâmetro lê arquivos com ponto e vírgula?", ["<code>delimiter_br=True</code>", "<code>sep=\";\"</code>", "<code>decimal=\";\"</code>"], 1, "Separador de colunas."),
            ("Para JSON com um objeto por linha, use:", ["<code>lines=True</code>", "<code>orient=\"index\"</code>", "<code>header=None</code>"], 0, "É o JSONL."),
            ("Por que usar <code>index=False</code> no <code>to_csv</code>?", ["Para gravar mais rápido.", "Para não gravar o índice como coluna extra.", "Para ordenar."], 1, "Evita o <code>Unnamed: 0</code>."),
        ]),
    ],
    ["<code>read_csv</code>, <code>read_excel</code> e <code>read_json</code> transformam arquivos em DataFrames.", "Ajuste <code>sep</code>, <code>decimal</code>, <code>encoding</code> e datas para arquivos brasileiros.", "JSONL é o formato comum de datasets de LLM."],
    "Broadcasting: operações entre arrays de formatos diferentes.",
    livro=("PDA:chapter-6-data-loading-storage-and-file-formats", "Capítulo 6, “Data Loading, Storage, and File Formats”", "Que opções de read_csv o livro lista como as mais usadas?"))

AULAS["Broadcasting"] = aula(
    30,
    "Como somar um vetor de 3 números a cada uma das mil linhas de uma matriz, sem laço e sem copiar o vetor mil vezes? O NumPy “estica” o menor array para caber no maior. Essa regra se chama broadcasting, e está em toda camada de rede neural.",
    ["entender a regra de compatibilidade de formatos;", "combinar escalar, vetor e matriz;", "usar <code>np.newaxis</code> e <code>reshape</code> para alinhar dimensões."],
    ["NumPy: arrays e operações vetorizadas."],
    [
        chute("Qual o <code>shape</code> do resultado?", ["(3,)", "(2, 3)", "Dá erro"], 1,
              ["O resultado tem o tamanho do maior.", "Isso! O vetor <code>(3,)</code> é “esticado” para cada uma das 2 linhas.", "As últimas dimensões casam (3 com 3), então funciona."],
              "Compare os formatos <b>da direita para a esquerda</b>: cada par deve ser igual ou um deles ser 1.",
              cod='import numpy as np\nM = np.zeros((2, 3))\nv = np.array([1, 2, 3])\nprint((M + v).shape)'),
        texto('As três regras do broadcasting',
              '<p><b>Broadcasting</b> é o conjunto de regras que o NumPy usa para operar arrays de formatos '
              'diferentes: o array menor é “transmitido” ao longo do maior para que os formatos fiquem compatíveis. '
              'O laço acontece em C, e a documentação destaca que isso é feito <b>sem cópias desnecessárias</b> dos '
              'dados. VanderPlas avisa que imaginar o array menor “esticado” é só um modelo mental útil: a '
              'duplicação não acontece de verdade na memória.</p>'
              + '<p>As regras, como o livro as enuncia:</p><ol><li>Se os arrays têm número diferente de dimensões, o '
              'formato do que tem menos dimensões é completado com 1 <b>à esquerda</b>.</li><li>Se, em alguma '
              'dimensão, os tamanhos diferem, o array que tem tamanho 1 nessa dimensão é esticado para igualar o '
              'outro.</li><li>Se os tamanhos diferem e nenhum deles é 1, o NumPy levanta um erro.</li></ol><p>A '
              'documentação oficial diz o mesmo de outro jeito: compare os formatos da <b>direita para a '
              'esquerda</b>; duas dimensões são compatíveis quando são iguais ou quando uma delas é 1. Exemplo da '
              'própria documentação: uma imagem 256×256×3 multiplicada por um vetor de 3 elementos funciona, e o '
              'resultado é 256×256×3.</p>'
              + '<p><b>Os três casos clássicos.</b> <code>M</code> (2, 3) + <code>a</code> (3,): pela regra 1, '
              '<code>a</code> vira (1, 3); pela regra 2, é esticado para (2, 3); dá certo. Já <code>M</code> (3, 2) '
              '+ <code>a</code> (3,): <code>a</code> vira (1, 3), e a última dimensão compara 2 com 3, nenhum é 1: '
              '<code>ValueError: operands could not be broadcast together with shapes (3,2) (3,)</code>. O NumPy '
              'nunca completa à direita. Se a sua intenção era somar um valor por linha, você mesmo cria o eixo com '
              '<code>np.newaxis</code>, que transforma o vetor em coluna:</p>'
              + py('import numpy as np\na = np.array([0.0, 10.0, 20.0, 30.0])   # formato (4,)\nb = np.array([1.0, 2.0, 3.0])           # formato (3,)\nprint(a[:, np.newaxis] + b)             # (4, 1) com (3,) → resultado 4×3')
              + '<p><b>Na prática.</b> O uso mais comum é centralizar colunas: com <code>X</code> de formato (10, 3), '
              '<code>X.mean(0)</code> tem formato (3,), e <code>X - X.mean(0)</code> subtrai a média de cada coluna '
              'em todas as linhas. Mas o broadcasting também tem limite: no exemplo de quantização vetorial da '
              'documentação, combinar um array 10×3 com outro 5×1×3 cria um intermediário 5×10×3. Com dados '
              'grandes, esse intermediário pesa na memória, e a própria documentação sugere voltar a um laço '
              'externo em Python. Com muitas dimensões, o código também fica mais difícil de ler.</p>'
              + '<p><i>Fontes: <a href="https://numpy.org/doc/stable/user/basics.broadcasting.html" target="_blank" '
              'rel="noopener">NumPy, “Broadcasting” (seções “General broadcasting rules” e “A practical example: '
              'vector quantization”)</a> e <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/02.05-computation-on-arrays-broadcasting.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 2.5, '
              '“Rules of Broadcasting” e “Broadcasting in Practice”</a>.</i></p>',
              rot='Teoria · documentação do NumPy e Python Data Science Handbook'),
        nota("A regra", [
            ("Alinhe os formatos pela direita", "passo 1", "<code>(2, 3)</code> e <code>(3,)</code> → compare 3 com 3, depois 2 com nada."),
            ("Cada par deve ser igual ou 1", "passo 2", "Dimensão ausente conta como 1."),
            ("A dimensão 1 é esticada", "passo 3", "Sem copiar dados na memória."),
            ("<code>v[:, np.newaxis]</code> ou <code>v.reshape(-1, 1)</code>", "virar coluna", "Transforma <code>(3,)</code> em <code>(3, 1)</code> para operar por linha."),
        ], rot="Agora sim, a regra"),
        passos("Padronizando colunas de uma matriz", [
            ("<code>X</code> tem formato <code>(100, 4)</code>: 100 exemplos, 4 atributos.", "Uma linha por exemplo."),
            ("<code>media = X.mean(axis=0)</code> tem formato <code>(4,)</code>.", "Uma média por coluna."),
            ("<code>X - media</code>: <code>(100, 4)</code> com <code>(4,)</code>.", "A média de cada coluna é subtraída de todas as linhas."),
            ("<code>(X - media) / X.std(axis=0)</code>", "Padronização completa, sem um único laço."),
        ]),
        cod("Distâncias de uma vez", "Calcule a distância euclidiana de <b>cada ponto</b> de <code>P</code> até o ponto <code>q</code>, sem laços, usando broadcasting.",
            '''
import numpy as np

P = np.array([[0, 0], [3, 4], [6, 8]])
q = np.array([0, 0])

dist = None
print(dist)
''',
            [("Distâncias corretas", "import numpy as np\nassert np.allclose(dist, [0, 5, 10]), f'dist = {dist}'")],
            '''
import numpy as np

P = np.array([[0, 0], [3, 4], [6, 8]])
q = np.array([0, 0])

dist = np.sqrt(((P - q) ** 2).sum(axis=1))
print(dist)
''', ["<code>P - q</code> subtrai <code>q</code> de cada linha.", "Eleve ao quadrado, some por linha (<code>axis=1</code>) e tire a raiz."]),
        cod("Tabela de multiplicação", "Crie a tabuada de 1 a 5 (matriz 5×5) usando broadcasting entre um vetor linha e um vetor coluna.",
            '''
import numpy as np

v = np.arange(1, 6)
tabuada = None
print(tabuada)
''',
            [("Formato 5x5", "assert tabuada.shape == (5, 5)"), ("Valores corretos", "import numpy as np\nassert tabuada[2, 3] == 12 and tabuada[4, 4] == 25 and tabuada[0].tolist() == [1, 2, 3, 4, 5]")],
            '''
import numpy as np

v = np.arange(1, 6)
tabuada = v[:, np.newaxis] * v
print(tabuada)
''', ["<code>v[:, np.newaxis]</code> tem formato (5, 1); <code>v</code> tem (5,).", "Multiplicando, o resultado é (5, 5)."], rot="Mão no código · nível 2"),
        erros([
            ("<code>ValueError: operands could not be broadcast together</code>.", "Imprima os <code>.shape</code> e alinhe pela direita: algum par não é igual nem 1."),
            ("Broadcasting silencioso no lugar errado.", "Somar <code>(3,)</code> com <code>(3, 1)</code> dá <code>(3, 3)</code>, não erro. Confira o formato do resultado."),
            ("Usar <code>np.tile</code> para copiar antes de operar.", "Desperdiça memória. O broadcasting faz o mesmo sem copiar."),
        ]),
        ponte("O viés de uma camada",
              "<p>Uma camada linear calcula <code>X @ W + b</code>: <code>X @ W</code> tem formato <code>(lote, saídas)</code> e o viés <code>b</code>, <code>(saídas,)</code>. É o broadcasting que soma o mesmo viés a cada exemplo do lote. Em atenção, a máscara causal também é aplicada por broadcasting.</p>"),
        quiz([
            ("<code>(4, 1)</code> com <code>(3,)</code> resulta em:", ["(4, 3)", "(4, 1)", "Erro"], 0, "1 estica para 3; a dimensão ausente estica para 4."),
            ("<code>(2, 3)</code> com <code>(2,)</code> resulta em:", ["(2, 3)", "(2, 2)", "Erro"], 2, "Pela direita: 3 com 2, nem iguais nem 1."),
            ("Para que serve <code>np.newaxis</code>?", ["Criar um array vazio.", "Acrescentar uma dimensão de tamanho 1.", "Somar eixos."], 1, "Alinha formatos para o broadcasting."),
        ]),
    ],
    ["Broadcasting estica dimensões de tamanho 1 sem copiar dados.", "Compare os formatos da direita para a esquerda.", "É o que soma o viés a cada exemplo numa camada."],
    "Máscaras booleanas: filtrar arrays sem laço.",
    livro=("PDSH:02.05-computation-on-arrays-broadcasting", "Seção 2.5, “Computation on Arrays: Broadcasting”", "Quais são as três regras de broadcasting do livro?"))

AULAS["Máscaras booleanas e indexação"] = aula(
    30,
    "“Todos os preços acima de 100”, “zere os valores negativos”, “pegue as linhas 3, 7 e 9”. No NumPy, nada disso precisa de laço: você escreve a condição e ela vira um filtro.",
    ["criar máscaras com comparações;", "filtrar e alterar valores com máscaras;", "usar indexação avançada e <code>np.where</code>."],
    ["NumPy e broadcasting."],
    [
        chute("O que esse código imprime?", ["[False True True]", "[5 9]", "2"], 1,
              ["Isso é a máscara <code>v &gt; 3</code> sozinha.", "Isso! A máscara, usada como índice, devolve só os elementos onde ela é <code>True</code>.", "Para contar seria <code>(v &gt; 3).sum()</code>."],
              "Comparação → máscara de True/False → filtro.",
              cod='import numpy as np\nv = np.array([2, 5, 9])\nprint(v[v > 3])'),
        texto('Comparações, máscaras e cópias',
              '<p><b>Comparar gera um array.</b> Os operadores <code>&lt;</code>, <code>&gt;</code>, '
              '<code>&lt;=</code>, <code>&gt;=</code>, <code>==</code> e <code>!=</code> são <i>ufuncs</i>: <code>x '
              '&lt; 3</code> é, por dentro, <code>np.less(x, 3)</code>, aplicado elemento a elemento, e devolve um '
              'array booleano do mesmo formato. Como <code>True</code> vale 1 e <code>False</code> vale 0, contar é '
              'somar: <code>np.sum(x &lt; 6)</code> ou <code>np.count_nonzero(x &lt; 6)</code> dizem quantos '
              'elementos passam na condição, e a média do array booleano é a proporção (é exatamente o que a '
              'acurácia calcula). <code>np.any</code> e <code>np.all</code> respondem “algum?” e “todos?”, '
              'inclusive por eixo (<code>axis=1</code>). O livro recomenda as versões <code>np.</code>: as funções '
              'embutidas <code>sum</code>, <code>any</code> e <code>all</code> do Python se comportam de outro '
              'jeito em arrays com mais de uma dimensão.</p>'
              + '<p><b>Combinar condições.</b> Use <code>&amp;</code> (e), <code>|</code> (ou) e <code>~</code> '
              '(não), sempre com parênteses: <code>(x &gt; 0.5) &amp; (x &lt; 1)</code>. Os parênteses são '
              'obrigatórios porque <code>&amp;</code> tem precedência maior que as comparações; sem eles, a '
              'expressão é lida como <code>x &gt; (0.5 &amp; x) &lt; 1</code> e dá erro. E por que não '
              '<code>and</code>/<code>or</code>? Porque eles avaliam se o objeto <i>inteiro</i> é verdadeiro, e um '
              'array com vários elementos não tem uma resposta única: o NumPy levanta <code>ValueError: The truth '
              'value of an array with more than one element is ambiguous</code>.</p>'
              + '<p><b>A máscara como índice.</b> <code>x[mascara]</code> devolve um array 1-D só com os elementos '
              'marcados, na ordem das linhas. A máscara também serve para atribuir: <code>x[x &lt; 0] += 20</code> '
              'altera só os negativos, e <code>x[~np.isnan(x)]</code> descarta os <code>NaN</code>. Para escolher '
              'entre dois valores em cada posição, <code>np.where(condicao, x, y)</code> pega de <code>x</code> '
              'onde a condição é verdadeira e de <code>y</code> no resto (os três precisam ser compatíveis por '
              'broadcasting). Exemplo da documentação: <code>np.where(a &lt; 5, a, 10 * a)</code>.</p>'
              + '<p><b>Cópia ou visão?</b> Esta é a diferença que mais causa bugs. O fatiamento básico '
              '(<code>x[1:7:2]</code>) devolve uma <b>visão</b>: os dados são os mesmos, e alterar a fatia altera o '
              'original. Já a indexação avançada, com array de inteiros ou de booleanos, <b>sempre devolve uma '
              'cópia</b>. Uma pegadinha citada na documentação: <code>x[np.array([1, 1, 3, 1])] += 1</code> soma 1 '
              'na posição 1 uma vez só, e não três, porque o resultado temporário é gravado de volta de uma '
              'vez.</p>'
              + '<p><i>Fontes: <a '
              'href="https://jakevdp.github.io/PythonDataScienceHandbook/02.06-boolean-arrays-and-masks.html" '
              'target="_blank" rel="noopener">Jake VanderPlas, <i>Python Data Science Handbook</i>, seção 2.6, '
              '“Comparisons, Masks, and Boolean Logic”</a>, <a '
              'href="https://numpy.org/doc/stable/user/basics.indexing.html" target="_blank" rel="noopener">NumPy, '
              '“Indexing on ndarrays” (seções “Basic indexing”, “Boolean array indexing” e “Assigning values to '
              'indexed arrays”)</a> e <a href="https://numpy.org/doc/stable/reference/generated/numpy.where.html" '
              'target="_blank" rel="noopener">NumPy, <code>numpy.where</code></a>.</i></p>',
              rot='Teoria · Python Data Science Handbook e documentação do NumPy'),
        nota("Indexação poderosa", [
            ("<code>m = v &gt; 0</code>", "máscara", "Array de True/False do mesmo formato."),
            ("<code>v[m]</code>", "filtrar", "Só os elementos onde a máscara é True."),
            ("<code>v[v &lt; 0] = 0</code>", "alterar com máscara", "Zera só os negativos."),
            ("<code>(v &gt; 0) &amp; (v &lt; 10)</code>", "combinar", "<code>&amp;</code>, <code>|</code> e <code>~</code> (não), com parênteses."),
            ("<code>v[[0, 2, 5]]</code>", "indexação por lista", "Pega posições específicas."),
            ("<code>np.where(cond, a, b)</code>", "se/senão vetorizado", "Onde a condição vale, <code>a</code>; senão, <code>b</code>."),
        ]),
        passos("A ativação ReLU", [
            ("<code>z = np.array([-2, 0.5, -1, 3])</code>", "Saídas de uma camada antes da ativação."),
            ("<code>np.where(z &gt; 0, z, 0)</code>", "Mantém os positivos, zera o resto."),
            ("Resultado: <code>[0, 0.5, 0, 3]</code>", "É a ReLU, a ativação mais usada em redes neurais (Fase 4)."),
        ]),
        cod("Limpando leituras de sensor", "Leituras negativas são erros do sensor. Substitua-as pela <b>média das leituras válidas</b> (as não negativas), sem laços.",
            '''
import numpy as np

leituras = np.array([20.0, -1.0, 22.0, 24.0, -1.0, 26.0])

# corrija aqui

print(leituras)
''',
            [("Negativos viram 23.0", "assert leituras.tolist() == [20.0, 23.0, 22.0, 24.0, 23.0, 26.0], f'leituras = {leituras.tolist()}'")],
            '''
import numpy as np

leituras = np.array([20.0, -1.0, 22.0, 24.0, -1.0, 26.0])

validas = leituras >= 0
leituras[~validas] = leituras[validas].mean()

print(leituras)
''', ["<code>validas = leituras &gt;= 0</code>", "<code>leituras[~validas] = leituras[validas].mean()</code>"]),
        cod("Acurácia por máscara", "Compare as previsões com os rótulos usando uma máscara e calcule a acurácia (fração de acertos).",
            '''
import numpy as np

previsto = np.array([1, 0, 1, 1, 0, 1])
real = np.array([1, 0, 0, 1, 0, 0])

acuracia = None
print(acuracia)
''',
            [("Acurácia 4/6", "assert abs(acuracia - 4 / 6) < 1e-9, f'acuracia = {acuracia}'")],
            '''
import numpy as np

previsto = np.array([1, 0, 1, 1, 0, 1])
real = np.array([1, 0, 0, 1, 0, 0])

acuracia = (previsto == real).mean()
print(acuracia)
''', ["<code>previsto == real</code> é uma máscara; a média de True/False é a fração de True."], rot="Mão no código · nível 2"),
        erros([
            ("<code>v[v &gt; 0 and v &lt; 5]</code>", "Use <code>&amp;</code> com parênteses: <code>v[(v &gt; 0) &amp; (v &lt; 5)]</code>."),
            ("Achar que a fatia <code>v[1:3]</code> é cópia.", "Fatias são <b>visões</b>: alterar a fatia altera o original. Use <code>.copy()</code>."),
            ("Máscara de formato diferente do array.", "Ela precisa ter o mesmo formato (ou ser compatível por broadcasting)."),
        ]),
        ponte("Máscaras em IA",
              "<p>A <b>máscara de atenção</b> esconde tokens futuros ou de preenchimento. A <b>máscara de perda</b> ignora posições sem rótulo. Métricas como acurácia, precisão e recall são somas de máscaras. É a mesma ferramenta, em todo lugar.</p>"),
        quiz([
            ("O que <code>(v &gt; 0).sum()</code> calcula?", ["A soma dos positivos.", "Quantos elementos são positivos.", "O maior positivo."], 1, "Cada True vale 1."),
            ("O que <code>~m</code> faz numa máscara?", ["Inverte True e False.", "Soma 1.", "Ordena."], 0, "É o “não”."),
            ("<code>np.where(v &gt; 0, 1, -1)</code> devolve:", ["Os índices positivos.", "1 onde é positivo e -1 no resto.", "Só os positivos."], 1, "Se/senão vetorizado."),
        ]),
    ],
    ["Comparações criam máscaras; máscaras filtram e alteram.", "Combine com <code>&amp;</code>, <code>|</code> e <code>~</code>, entre parênteses.", "<code>np.where</code> é o se/senão vetorizado."],
    "Séries temporais: dados que dependem da data.",
    livro=("PDSH:02.06-boolean-arrays-and-masks", "Seção 2.6, “Comparisons, Masks, and Boolean Logic”", "Que exemplo com dados de chuva o livro usa?"))

AULAS["Séries temporais"] = aula(
    35,
    "Vendas por dia, temperatura por hora, acessos por minuto. Quando os dados têm data, a ordem importa: o ontem explica o hoje. O Pandas tem ferramentas próprias para isso, e elas são a base de qualquer previsão.",
    ["usar datas como índice;", "reamostrar com <code>resample</code>;", "calcular médias móveis e defasagens com <code>rolling</code> e <code>shift</code>."],
    ["Pandas e datetime."],
    [
        chute("Para ver a <b>tendência</b> de vendas diárias muito barulhentas, o que ajuda mais?", ["Ordenar as vendas do maior para o menor.", "Uma média móvel de 7 dias.", "Apagar os fins de semana."], 1,
              ["Ordenar destrói a ordem no tempo, que é justamente a informação.", "Isso! A média móvel suaviza o barulho do dia a dia e deixa a tendência aparecer.", "Apagar dados esconde o padrão semanal, não o barulho."],
              "Em série temporal, nunca embaralhe nem ordene por valor."),
        texto('Índice de datas, resample, shift e rolling',
              '<p>O Pandas organiza o tempo em quatro conceitos: <b>momentos</b> (<code>Timestamp</code>, e '
              '<code>DatetimeIndex</code> quando viram índice), <b>durações</b> (<code>Timedelta</code>), '
              '<b>períodos</b> (<code>Period</code>, como “março de 2025”) e <b>deslocamentos de calendário</b> '
              '(<code>DateOffset</code>). Quando as datas viram o índice, ele funciona como um índice comum para '
              'selecionar e fatiar, mas ganha otimizações próprias de séries temporais, como deslocamentos rápidos '
              'e acesso a campos como ano e mês.</p>'
              + '<p><b>Criar e selecionar.</b> <code>pd.date_range</code> gera sequências de datas (o padrão é um dia '
              'de calendário, e início e fim entram no resultado); <code>pd.to_datetime(..., '
              'errors="coerce")</code> converte texto em data e transforma o que não for reconhecido em '
              '<code>NaT</code>, o “nulo” das datas. Com um <code>DatetimeIndex</code>, você seleciona por pedaços '
              'de texto: <code>ts["2011"]</code> traz o ano inteiro, <code>ts["2011-6"]</code> traz junho. Como é '
              'uma fatia por rótulo, as duas pontas entram.</p>'
              + '<p><b>resample.</b> A documentação o define como um <i>groupby</i> por tempo seguido de uma redução '
              'em cada grupo: <code>ts.resample("5Min").sum()</code> junta os dados de cada 5 minutos. Qualquer '
              'método do GroupBy serve (<code>sum</code>, <code>mean</code>, <code>max</code>, '
              '<code>ohlc</code>...). Ir para uma frequência menor, de diário para semanal por exemplo, é '
              '<i>downsampling</i>; ir para uma maior, criando pontos que não existiam e precisam ser preenchidos, '
              'é <i>upsampling</i>.</p>'
              + '<p><b>shift.</b> <code>ts.shift(1)</code> empurra os valores uma posição para frente: cada linha '
              'passa a mostrar o valor da linha anterior, e a primeira fica <code>NaN</code>. É a coluna “ontem”. '
              'Com o argumento <code>freq</code>, o comportamento muda: o shift move as <i>datas</i> do índice e '
              'deixa os valores onde estão.</p>'
              + '<p><b>rolling.</b> Uma janela móvel calcula a estatística sobre os últimos <code>window</code> '
              'valores. Exemplo da documentação: <code>pd.Series(range(5)).rolling(window=2).sum()</code> dá NaN, '
              '1, 3, 5, 7. A primeira linha é NaN porque a janela ainda não está cheia: <code>min_periods</code> (o '
              'mínimo de valores não nulos exigido) é, por padrão, o próprio tamanho da janela fixa. Por padrão, o '
              'resultado fica na <b>borda direita</b> da janela, ou seja, a média de hoje usa hoje e os dias '
              'anteriores. <code>center=True</code> centraliza o rótulo, o que faz a janela incluir valores '
              'posteriores.</p>'
              + '<p><i>Fontes: <a href="https://pandas.pydata.org/docs/user_guide/timeseries.html" target="_blank" '
              'rel="noopener">Pandas, “Time series / date functionality” (seções “Overview”, “Generating ranges of '
              'timestamps”, “Partial string indexing”, “Shifting / lagging” e “Resampling”)</a> e <a '
              'href="https://pandas.pydata.org/docs/user_guide/window.html" target="_blank" rel="noopener">Pandas, '
              '“Windowing operations” (seções “Rolling window” e “Centering windows”)</a>.</i></p>',
              rot='Teoria · documentação do Pandas'),
        nota("Ferramentas de tempo", [
            ("<code>df.set_index(\"data\")</code>", "data como índice", "Com <code>DatetimeIndex</code>, dá para fatiar por data: <code>df[\"2025-03\"]</code>."),
            ("<code>df.resample(\"W\").sum()</code>", "reamostrar", "De diário para semanal (<code>\"W\"</code>), mensal (<code>\"ME\"</code>)..."),
            ("<code>s.rolling(7).mean()</code>", "média móvel", "Média dos últimos 7 pontos, em cada ponto."),
            ("<code>s.shift(1)</code>", "defasagem", "O valor de ontem, alinhado com hoje."),
            ("<code>s.pct_change()</code>", "variação", "Crescimento percentual em relação ao ponto anterior."),
        ]),
        passos("Atributos para prever as vendas de amanhã", [
            ("<code>df[\"ontem\"] = df[\"vendas\"].shift(1)</code>", "O valor de ontem."),
            ("<code>df[\"media_7\"] = df[\"vendas\"].shift(1).rolling(7).mean()</code>", "Média da semana anterior (o <code>shift</code> evita usar o próprio dia)."),
            ("<code>df[\"dia_semana\"] = df.index.dayofweek</code>", "O ciclo semanal."),
            ("<code>df.dropna()</code>", "As primeiras linhas não têm histórico suficiente."),
        ], fim="Separe treino e teste <b>pelo tempo</b>: treine no passado e teste no futuro, nunca ao acaso."),
        cod("Média móvel e defasagem", "Crie a coluna <code>media_3</code> (média móvel de 3 dias) e a coluna <code>ontem</code> (vendas do dia anterior).",
            '''
import pandas as pd

datas = pd.date_range("2025-01-01", periods=6, freq="D")
df = pd.DataFrame({"vendas": [10, 20, 30, 40, 50, 60]}, index=datas)

# crie as colunas aqui

print(df)
''',
            [("Média móvel correta", "import math\nv = df['media_3'].tolist()\nassert math.isnan(v[0]) and math.isnan(v[1]) and v[2:] == [20.0, 30.0, 40.0, 50.0], f'media_3 = {v}'"),
             ("Defasagem correta", "import math\nv = df['ontem'].tolist()\nassert math.isnan(v[0]) and v[1:] == [10.0, 20.0, 30.0, 40.0, 50.0], f'ontem = {v}'")],
            '''
import pandas as pd

datas = pd.date_range("2025-01-01", periods=6, freq="D")
df = pd.DataFrame({"vendas": [10, 20, 30, 40, 50, 60]}, index=datas)

df["media_3"] = df["vendas"].rolling(3).mean()
df["ontem"] = df["vendas"].shift(1)

print(df)
''', ["<code>df[\"vendas\"].rolling(3).mean()</code>", "<code>df[\"vendas\"].shift(1)</code>"]),
        cod("De diário para semanal", "Reamostre as vendas diárias para totais <b>semanais</b> (semanas terminando no domingo).",
            '''
import pandas as pd

datas = pd.date_range("2025-01-06", periods=14, freq="D")  # começa numa segunda-feira
s = pd.Series(range(1, 15), index=datas)

semanal = None
print(semanal)
''',
            [("Duas semanas", "assert semanal.tolist() == [28, 77], f'semanal = {semanal.tolist()}'")],
            '''
import pandas as pd

datas = pd.date_range("2025-01-06", periods=14, freq="D")
s = pd.Series(range(1, 15), index=datas)

semanal = s.resample("W").sum()
print(semanal)
''', ["<code>s.resample(\"W\").sum()</code>"], rot="Mão no código · nível 2"),
        erros([
            ("Separar treino e teste ao acaso.", "O modelo “vê o futuro” e parece ótimo, mas falha em produção. Corte por data."),
            ("Média móvel que inclui o próprio dia como atributo para prevê-lo.", "Vazamento. Aplique <code>shift(1)</code> antes."),
            ("Datas como texto.", "Converta com <code>pd.to_datetime</code> antes de qualquer operação de tempo."),
        ]),
        ponte("Tempo em IA",
              "<p>Previsão de demanda, detecção de anomalias em servidores e monitoramento de modelos (a acurácia está caindo com o tempo?) são problemas de séries temporais. E a ideia de “usar o passado para prever o próximo” é exatamente o que um LLM faz, token a token.</p>"),
        quiz([
            ("O que <code>s.shift(1)</code> faz?", ["Soma 1 aos valores.", "Desloca a série: cada ponto recebe o valor anterior.", "Remove a primeira linha."], 1, "É o “valor de ontem”."),
            ("Como separar treino e teste numa série temporal?", ["Ao acaso.", "Pelo tempo: passado no treino, futuro no teste.", "Pelos valores maiores."], 1, "Simula o uso real."),
            ("<code>resample(\"ME\")</code> agrupa por:", ["Minuto.", "Mês.", "Média."], 1, "<i>Month End</i>."),
        ]),
    ],
    ["Use datas como índice para fatiar e reamostrar.", "<code>rolling</code> suaviza; <code>shift</code> traz o passado para o presente.", "Treino e teste se separam pelo tempo."],
    "Pivot e melt: mudar o formato da tabela.",
    livro=("PDA:chapter-11-time-series", "Capítulo 11, “Time Series”", "Como o livro explica a diferença entre resample e rolling?"))

AULAS["Pivot tables e melt"] = aula(
    30,
    "A mesma informação pode estar “larga” (um mês por coluna) ou “longa” (uma linha por mês). Gráficos e modelos preferem um formato; relatórios, o outro. Pivot e melt são as duas direções dessa transformação.",
    ["transformar formato longo em largo com <code>pivot_table</code>;", "transformar largo em longo com <code>melt</code>;", "reconhecer o formato “tidy”."],
    ["Pandas: filtrar, agrupar e juntar."],
    [
        chute("Uma planilha tem as colunas <code>aluno, jan, fev, mar</code>. Para fazer um gráfico de linha com o Seaborn, qual formato você precisa?", ["Esse mesmo.", "Longo: <code>aluno, mes, nota</code>.", "Uma coluna por aluno."], 1,
              ["Com um mês por coluna, o Seaborn não sabe que “jan, fev, mar” são valores de uma mesma variável.", "Isso! No formato longo, cada linha é uma observação e “mês” vira uma coluna: é o formato <i>tidy</i>.", "Isso só troca um formato largo por outro."],
              "<code>melt</code> transforma largo em longo."),
        texto('Dados tidy, pivot e melt',
              '<p>Hadley Wickham, no artigo <i>Tidy Data</i>, propõe três regras para uma tabela “arrumada”: '
              '<b>cada variável é uma coluna, cada observação é uma linha e cada tipo de unidade observada é uma '
              'tabela</b>. O argumento do artigo é que dados nesse formato ficam fáceis de manipular, modelar e '
              'visualizar. Uma planilha com um mês por coluna quebra a primeira regra: “mês” é uma variável, mas '
              'aparece espalhada nos cabeçalhos. Esse é o formato <i>largo</i>; o <i>tidy</i> é o formato '
              '<i>longo</i>.</p>'
              + '<p><b>pivot: de longo para largo.</b> <code>df.pivot(index="date", columns="variable", '
              'values="value")</code> usa os valores de uma coluna como novas colunas. A documentação ressalta que '
              '<code>pivot</code> só lida com combinações <b>únicas</b> de <code>index</code> e '
              '<code>columns</code>: se houver duas linhas para o mesmo par, ele não sabe qual escolher, e o '
              'caminho é o <code>pivot_table</code>.</p>'
              + '<p><b>pivot_table: pivô com agregação.</b> Quando há repetições, <code>aggfunc</code> diz como '
              'juntá-las (<code>"sum"</code>, <code>"mean"</code>, ou uma lista como <code>["sum", "mean"]</code>). '
              'Com <code>margins=True</code>, a tabela ganha uma linha e uma coluna chamadas <code>All</code> com '
              'os totais parciais, como a linha de total de uma tabela dinâmica do Excel.</p>'
              + '<p><b>melt: de largo para longo.</b> O <code>melt</code> “despivota”: as colunas de medida descem '
              'para as linhas, e o resultado fica com duas colunas novas, chamadas <code>variable</code> e '
              '<code>value</code> por padrão. <code>id_vars</code> lista as colunas que identificam a linha e devem '
              'ficar como estão; <code>var_name</code> e <code>value_name</code> dão nomes melhores às duas colunas '
              'novas. Você vai reencontrar o melt na aula de Plotly: quando recebe dados largos, o Plotly Express '
              'faz um melt por dentro, e é por isso que os eixos aparecem com os rótulos “variable” e “value”.</p>'
              + '<p><i>Fontes: <a href="https://www.jstatsoft.org/article/view/v059i10" target="_blank" '
              'rel="noopener">Hadley Wickham, “Tidy Data”, <i>Journal of Statistical Software</i> 59(10), 2014 '
              '(resumo)</a> e <a href="https://pandas.pydata.org/docs/user_guide/reshaping.html" target="_blank" '
              'rel="noopener">Pandas, “Reshaping and pivot tables” (seções <code>pivot()</code>, '
              '<code>pivot_table()</code>, “Adding margins” e <code>melt()</code>)</a>.</i></p>',
              rot='Teoria · Tidy Data e documentação do Pandas'),
        nota("As duas direções", [
            ("<code>df.pivot_table(index=\"produto\", columns=\"mes\", values=\"valor\", aggfunc=\"sum\")</code>", "longo → largo", "Linhas, colunas, valores e como agregar."),
            ("<code>df.melt(id_vars=[\"aluno\"], var_name=\"mes\", value_name=\"nota\")</code>", "largo → longo", "As colunas que não estão em <code>id_vars</code> viram linhas."),
            ("Formato <i>tidy</i>", "arrumado", "Cada variável numa coluna, cada observação numa linha."),
            ("<code>pd.crosstab(df.a, df.b)</code>", "tabela de contagem", "Quantas vezes cada combinação aparece."),
        ]),
        cod("Tabela dinâmica", "Monte a tabela com <b>produtos nas linhas</b>, <b>meses nas colunas</b> e o <b>total vendido</b> no cruzamento.",
            '''
import pandas as pd

vendas = pd.DataFrame({
    "produto": ["caneta", "caneta", "caderno", "caderno", "caneta"],
    "mes": ["jan", "fev", "jan", "fev", "jan"],
    "valor": [10, 20, 30, 40, 5],
})

tabela = None
print(tabela)
''',
            [("Totais corretos", "assert tabela.loc['caneta', 'jan'] == 15 and tabela.loc['caderno', 'fev'] == 40 and tabela.shape == (2, 2), f'tabela =\\n{tabela}'")],
            '''
import pandas as pd

vendas = pd.DataFrame({
    "produto": ["caneta", "caneta", "caderno", "caderno", "caneta"],
    "mes": ["jan", "fev", "jan", "fev", "jan"],
    "valor": [10, 20, 30, 40, 5],
})

tabela = vendas.pivot_table(index="produto", columns="mes", values="valor", aggfunc="sum")
print(tabela)
''', ["<code>index=\"produto\", columns=\"mes\", values=\"valor\", aggfunc=\"sum\"</code>"]),
        cod("Melt", "Transforme a planilha larga de notas em formato longo, com as colunas <code>aluno</code>, <code>mes</code> e <code>nota</code>.",
            '''
import pandas as pd

notas = pd.DataFrame({"aluno": ["Ana", "Bia"], "jan": [7, 9], "fev": [8, 6]})

longo = None
print(longo)
''',
            [("Colunas certas", "assert list(longo.columns) == ['aluno', 'mes', 'nota']"), ("4 linhas", "assert len(longo) == 4"),
             ("Valores certos", "assert set(map(tuple, longo.values.tolist())) == {('Ana', 'jan', 7), ('Bia', 'jan', 9), ('Ana', 'fev', 8), ('Bia', 'fev', 6)}")],
            '''
import pandas as pd

notas = pd.DataFrame({"aluno": ["Ana", "Bia"], "jan": [7, 9], "fev": [8, 6]})

longo = notas.melt(id_vars=["aluno"], var_name="mes", value_name="nota")
print(longo)
''', ["<code>notas.melt(id_vars=[\"aluno\"], var_name=\"mes\", value_name=\"nota\")</code>"], rot="Mão no código · nível 2"),
        erros([
            ("<code>pivot</code> com combinações repetidas.", "<code>pivot</code> não sabe agregar e dá erro. Use <code>pivot_table</code> com <code>aggfunc</code>."),
            ("Guardar dados no formato largo “porque fica bonito”.", "Para analisar, prefira o longo; monte o largo só na hora de mostrar."),
        ]),
        ponte("Formatos em ML",
              "<p>Modelos clássicos querem o formato largo: uma linha por exemplo, uma coluna por atributo. Logs de experimentos costumam chegar longos (uma linha por métrica por época) e viram largos para comparar modelos lado a lado. Pivot e melt fazem a ponte.</p>"),
        quiz([
            ("Qual operação transforma colunas em linhas?", ["<code>pivot_table</code>", "<code>melt</code>", "<code>merge</code>"], 1, "Largo → longo."),
            ("No formato <i>tidy</i>:", ["Cada observação é uma linha e cada variável, uma coluna.", "Cada mês é uma coluna.", "Não há valores repetidos."], 0, "Arrumado para análise."),
            ("Quando usar <code>pivot_table</code> em vez de <code>pivot</code>?", ["Quando há combinações repetidas que precisam ser agregadas.", "Nunca.", "Para dados de texto."], 0, "Ela agrega com <code>aggfunc</code>."),
        ]),
    ],
    ["<code>pivot_table</code>: longo → largo, agregando.", "<code>melt</code>: largo → longo.", "Analise no formato <i>tidy</i>; mostre no formato que o leitor preferir."],
    "Apply e operações vetorizadas: transformar colunas.",
    livro=("PDA:chapter-8-data-wrangling-join-combine-and-reshape", "Capítulo 8, seção “Reshaping and Pivoting”", "Como o livro explica stack e unstack?"))

AULAS["Apply e funções vetorizadas"] = aula(
    30,
    "Às vezes a transformação de uma coluna é complicada demais para uma conta simples. O <code>apply</code> aplica qualquer função Python a cada valor. Mas ele cobra caro em velocidade, e saber quando <b>não</b> usá-lo é metade da lição.",
    ["usar <code>apply</code>, <code>map</code> e os métodos <code>.str</code> e <code>.dt</code>;", "trocar <code>apply</code> por operações vetorizadas;", "usar <code>np.where</code> e <code>pd.cut</code> para regras."],
    ["Pandas e máscaras booleanas."],
    [
        chute("Para calcular <code>preco * 1.1</code> numa coluna de 1 milhão de linhas, o que é mais rápido?", ["<code>df[\"preco\"].apply(lambda p: p * 1.1)</code>", "<code>df[\"preco\"] * 1.1</code>", "Tanto faz."], 1,
              ["Funciona, mas chama uma função Python um milhão de vezes.", "Isso! A operação vetorizada roda em código compilado, dezenas de vezes mais rápido.", "A diferença chega a 50 ou 100 vezes."],
              "Regra: vetorizado primeiro; <code>apply</code> só quando não há alternativa."),
        texto('Flexibilidade não é velocidade',
              '<p>O guia do Pandas separa quatro maneiras de aplicar funções, conforme o que a função espera '
              'receber: <code>pipe()</code> para a tabela inteira (útil em cadeias de métodos), '
              '<code>apply()</code> para cada coluna ou, com <code>axis=1</code>, cada linha; <code>agg()</code> e '
              '<code>transform()</code> para agregações e transformações; e <code>map()</code> para cada '
              'elemento.</p>'
              + '<p><b>O aviso da documentação.</b> Para uma função Python qualquer, o <code>apply()</code> a chama '
              'uma vez por coluna (ou por linha) num laço em Python. O guia resume que ele é uma ferramenta de '
              '<b>flexibilidade, não de velocidade</b>: quando existe um equivalente vetorizado, ele em geral é '
              'muito mais rápido. O próprio guia mostra <code>df.mean()</code> no lugar de <code>df.apply(lambda x: '
              'np.mean(x))</code>. Na página de desempenho, <code>df["a"] * 2</code> leva cerca de 233 µs, contra '
              '797 µs de um <code>apply</code> com uma função que dobra cada valor. A mesma página manda otimizar '
              'primeiro em Python, com operações vetorizadas, antes de recorrer a ferramentas como Cython ou '
              'Numba.</p>'
              + '<p><b>As alternativas vetorizadas.</b> Para texto, os métodos <code>.str</code> (como '
              '<code>.str.split("@").str[1]</code>); para datas, <code>.dt</code> (como <code>.dt.year</code>); '
              'para trocar valores por outros, <code>map</code> com um dicionário; para uma regra com duas saídas, '
              '<code>np.where</code>; para faixas numéricas, <code>pd.cut</code>.</p>'
              + '<p><b>Os detalhes do pd.cut.</b> Com uma lista de bordas em <code>bins</code>, os intervalos são, '
              'por padrão, <b>fechados à direita</b> (<code>right=True</code>): as bordas [1, 2, 3, 4] formam (1, '
              '2], (2, 3] e (3, 4]. Consequência: um valor igual à primeira borda fica fora de todas as faixas, a '
              'não ser que você use <code>include_lowest=True</code>. Valores fora das faixas viram '
              '<code>NaN</code>, e <code>labels</code> dá nome a cada faixa. É por isso que, na faixa etária, a '
              'primeira borda é −1: assim a idade 0 também entra em “jovem”.</p>'
              + '<p><i>Fontes: <a href="https://pandas.pydata.org/docs/user_guide/basics.html#function-application" '
              'target="_blank" rel="noopener">Pandas, “Essential basic functionality”, seção “Function '
              'application”</a>, <a href="https://pandas.pydata.org/docs/user_guide/enhancingperf.html" '
              'target="_blank" rel="noopener">Pandas, “Enhancing performance”</a> e <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.cut.html" target="_blank" '
              'rel="noopener">Pandas, <code>pandas.cut</code></a>.</i></p>',
              rot='Teoria · documentação do Pandas'),
        nota("Ferramentas", [
            ("<code>s.apply(f)</code>", "aplicar", "Chama <code>f</code> em cada valor. Flexível e lento."),
            ("<code>s.map({\"a\": 1, \"b\": 2})</code>", "mapear", "Troca valores usando um dicionário."),
            ("<code>s.str.lower()</code>, <code>.str.contains(\"x\")</code>", "texto vetorizado", "Métodos de texto para a coluna inteira."),
            ("<code>s.dt.year</code>, <code>.dt.dayofweek</code>", "datas vetorizadas", "Partes de datas."),
            ("<code>np.where(cond, a, b)</code>", "regra simples", "Se/senão para a coluna inteira."),
            ("<code>pd.cut(s, bins=[0, 18, 60, 120], labels=[...])</code>", "faixas", "Transforma números em categorias."),
        ]),
        cod("Faixa etária sem apply", "Crie a coluna <code>faixa</code> com <b>jovem</b> (até 17), <b>adulto</b> (18 a 59) e <b>idoso</b> (60 ou mais), usando <code>pd.cut</code>.",
            '''
import pandas as pd

df = pd.DataFrame({"idade": [5, 17, 18, 45, 59, 60, 90]})

# crie a coluna faixa

print(df)
''',
            [("Faixas corretas", "assert df['faixa'].astype(str).tolist() == ['jovem', 'jovem', 'adulto', 'adulto', 'adulto', 'idoso', 'idoso'], f'faixa = {df[\"faixa\"].astype(str).tolist()}'")],
            '''
import pandas as pd

df = pd.DataFrame({"idade": [5, 17, 18, 45, 59, 60, 90]})

df["faixa"] = pd.cut(df["idade"], bins=[-1, 17, 59, 200], labels=["jovem", "adulto", "idoso"])

print(df)
''', ["<code>pd.cut(df[\"idade\"], bins=[-1, 17, 59, 200], labels=[...])</code>", "Os intervalos incluem o limite da direita: (-1, 17], (17, 59], (59, 200]."]),
        cod("Mapear e extrair", "Crie <code>codigo</code> (mapeie <b>sim</b> para 1 e <b>não</b> para 0) e <code>dominio</code> (o que vem depois do @ no e-mail), sem <code>apply</code>.",
            '''
import pandas as pd

df = pd.DataFrame({"resposta": ["sim", "não", "sim"], "email": ["ana@gmail.com", "bia@ufpe.br", "caio@empresa.com"]})

# crie as colunas

print(df)
''',
            [("codigo correto", "assert df['codigo'].tolist() == [1, 0, 1]"), ("dominio correto", "assert df['dominio'].tolist() == ['gmail.com', 'ufpe.br', 'empresa.com'], f'dominio = {df[\"dominio\"].tolist()}'")],
            '''
import pandas as pd

df = pd.DataFrame({"resposta": ["sim", "não", "sim"], "email": ["ana@gmail.com", "bia@ufpe.br", "caio@empresa.com"]})

df["codigo"] = df["resposta"].map({"sim": 1, "não": 0})
df["dominio"] = df["email"].str.split("@").str[1]

print(df)
''', ["<code>.map({\"sim\": 1, \"não\": 0})</code>", "<code>.str.split(\"@\").str[1]</code>"], rot="Mão no código · nível 2"),
        erros([
            ("<code>apply</code> com <code>axis=1</code> em milhões de linhas.", "É praticamente um laço Python. Procure a versão vetorizada."),
            ("<code>map</code> com dicionário incompleto.", "Valores que não estão no dicionário viram ausentes (NaN)."),
            ("<code>for</code> com <code>iterrows</code> para criar colunas.", "O jeito mais lento possível. Opere na coluna inteira."),
        ]),
        ponte("Pré-processamento em escala",
              "<p>No Hugging Face, <code>dataset.map(f, batched=True)</code> aplica uma função a <b>lotes</b>, e não a cada exemplo: é a mesma lição de vetorização, para tokenizar milhões de textos. Quando o código de dados é lento, o treino inteiro espera.</p>"),
        quiz([
            ("Quando o <code>apply</code> se justifica?", ["Sempre.", "Quando não existe operação vetorizada equivalente.", "Para somar colunas."], 1, "Último recurso."),
            ("O que <code>s.map(dicionario)</code> faz com valores ausentes do dicionário?", ["Mantém o valor original.", "Vira NaN.", "Dá erro."], 1, "Confira com <code>isna</code>."),
            ("Qual transforma números em faixas?", ["<code>pd.cut</code>", "<code>pd.melt</code>", "<code>pd.merge</code>"], 0, "Com <code>bins</code> e <code>labels</code>."),
        ]),
    ],
    ["Vetorizado primeiro: contas, <code>.str</code>, <code>.dt</code>, <code>np.where</code>, <code>pd.cut</code>.", "<code>map</code> troca valores por dicionário.", "<code>apply</code> é flexível, mas lento: último recurso."],
    "Outliers e duplicados: o que destoa e o que se repete.",
    livro=("PDA:chapter-7-data-cleaning-and-preparation", "Capítulo 7, seções de transformação de dados e manipulação de strings", "Como o livro usa map e replace na limpeza?"))

AULAS["Outliers e duplicados"] = aula(
    30,
    "Uma idade de 230 anos, um salário de 1 milhão numa pesquisa de estagiários, o mesmo pedido gravado três vezes. Valores extremos e repetidos distorcem médias e confundem modelos, mas apagar sem pensar também destrói informação.",
    ["detectar outliers com a regra do IQR e com o z-score;", "decidir entre corrigir, limitar ou manter;", "encontrar e remover duplicados."],
    ["Limpeza de dados, NumPy e Pandas."],
    [
        chute("Numa base de transações, há valores enormes e raríssimos. Você está construindo um <b>detector de fraudes</b>. O que fazer com eles?", ["Apagar todos.", "Investigar: podem ser exatamente as fraudes.", "Trocar pela média."], 1,
              ["Você apagaria justamente o que procura.", "Isso! Outlier nem sempre é erro. Às vezes é o sinal mais importante.", "Trocar pela média também apaga o sinal."],
              "Pergunta-chave: o valor é <b>impossível</b> (erro) ou só <b>raro</b> (informação)?"),
        texto('Investigar antes de apagar',
              '<p>O manual de estatística do NIST define <b>outlier</b> como uma observação que está a uma '
              'distância anormal dos outros valores de uma amostra, e deixa claro que decidir o que é “anormal” '
              'cabe ao analista. Para isso, primeiro é preciso entender o que é normal nos dados. O manual lembra '
              'que outliers muitas vezes são dados ruins, mas também podem guardar informação valiosa sobre o '
              'processo ou sobre a forma como os dados foram registrados. Por isso devem ser <b>investigados com '
              'cuidado</b>, entendendo por que apareceram, antes de se pensar em removê-los.</p>'
              + '<p><b>As cercas do box plot.</b> Com os quartis Q1 e Q3 e a amplitude interquartil IQ = Q3 − Q1, o '
              'NIST define as <b>cercas internas</b> em Q1 − 1,5·IQ e Q3 + 1,5·IQ e as <b>cercas externas</b> em Q1 '
              '− 3·IQ e Q3 + 3·IQ. Um ponto além de uma cerca interna é um outlier <i>leve</i>; além de uma '
              'externa, um outlier <i>extremo</i>. No exemplo do manual, com 90 valores, Q1 = 429,75 e Q3 = 742,25, '
              'então IQ = 312,5 e a cerca interna superior fica em 742,25 + 468,75 = 1211. O valor 1441 é o único '
              'outlier leve, e não há extremos.</p>'
              + '<p><b>Dois problemas diferentes.</b> O scikit-learn distingue a <b>detecção de outliers</b>, quando '
              'os dados de treino já contêm valores estranhos e o método tenta se ajustar à região mais densa, '
              'ignorando os desviantes, da <b>detecção de novidades</b>, quando o treino é limpo e a pergunta é se '
              'um dado novo destoa. Estimadores como <code>IsolationForest</code>, <code>LocalOutlierFactor</code> '
              'e <code>EllipticEnvelope</code> (que supõe dados gaussianos) devolvem 1 para pontos normais e −1 '
              'para outliers.</p>'
              + '<p><b>Duplicados.</b> <code>df.duplicated()</code> devolve uma Series de True/False. Com '
              '<code>keep="first"</code> (o padrão), a primeira ocorrência é a original e as seguintes são '
              'marcadas; <code>keep="last"</code> faz o contrário; <code>keep=False</code> marca todas as cópias. '
              '<code>drop_duplicates()</code> remove as marcadas, e <code>subset</code> define quais colunas contam '
              'para dizer que duas linhas são “o mesmo registro”. Na comparação, o índice é ignorado. A escolha do '
              '<code>subset</code> é a decisão importante: no exercício dos pedidos, a mesma <code>id_pedido</code> '
              'com valores diferentes só é removida porque a chave é o id.</p>'
              + '<p><i>Fontes: <a href="https://www.itl.nist.gov/div898/handbook/prc/section1/prc16.htm" '
              'target="_blank" rel="noopener">NIST/SEMATECH <i>e-Handbook of Statistical Methods</i>, seção 7.1.6, '
              '“What are outliers in the data?”</a>, <a '
              'href="https://scikit-learn.org/stable/modules/outlier_detection.html" target="_blank" '
              'rel="noopener">scikit-learn, “Novelty and Outlier Detection”</a> e <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html" target="_blank" '
              'rel="noopener">Pandas, <code>DataFrame.duplicated</code> e <code>drop_duplicates</code></a>.</i></p>',
              rot='Teoria · NIST e documentação do scikit-learn e do Pandas'),
        nota("Detectar e decidir", [
            ("IQR = Q3 − Q1", "intervalo interquartil", "A faixa onde está a metade central dos dados."),
            ("Fora de [Q1 − 1,5·IQR, Q3 + 1,5·IQR]", "regra do boxplot", "É o que o boxplot desenha como pontinhos."),
            ("z = (x − média) / desvio", "z-score", "Quantos desvios padrão o valor está da média. |z| &gt; 3 é suspeito."),
            ("<code>s.clip(inf, sup)</code>", "limitar", "Mantém o dado mas corta o exagero (<i>winsorizar</i>)."),
            ("<code>df.duplicated()</code> / <code>drop_duplicates(subset=[...])</code>", "duplicados", "Marca e remove linhas repetidas, inteiras ou por algumas colunas."),
        ]),
        passos("A regra do IQR em [10, 12, 12, 13, 14, 15, 90]", [
            ("Q1 = 12 e Q3 = 14,5.", "Quartis: 25% e 75% dos dados."),
            ("IQR = 2,5; limites: 12 − 3,75 = 8,25 e 14,5 + 3,75 = 18,25.", "1,5 vezes o IQR para cada lado."),
            ("90 está acima de 18,25: outlier.", "Agora investigue: erro ou caso real?"),
        ]),
        cod("Detector por IQR", "Complete a função que devolve uma <b>máscara</b> (Series de True/False) marcando os outliers pela regra do IQR.",
            '''
import pandas as pd

def outliers_iqr(s):
    return s != s

s = pd.Series([10, 12, 12, 13, 14, 15, 90])
print(s[outliers_iqr(s)])
''',
            [("Marca só o 90", "import pandas as pd\ns = pd.Series([10, 12, 12, 13, 14, 15, 90])\nassert outliers_iqr(s).tolist() == [False] * 6 + [True]"),
             ("Pega os dois extremos", "import pandas as pd\ns = pd.Series([-50, 10, 11, 12, 13, 14, 80])\nassert outliers_iqr(s).tolist() == [True, False, False, False, False, False, True]")],
            '''
import pandas as pd

def outliers_iqr(s):
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    return (s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)

s = pd.Series([10, 12, 12, 13, 14, 15, 90])
print(s[outliers_iqr(s)])
''', ["<code>s.quantile(0.25)</code> e <code>s.quantile(0.75)</code>.", "Combine as duas condições com <code>|</code>."]),
        cod("Pedidos duplicados", "O sistema gravou alguns pedidos duas vezes. Remova as linhas com o mesmo <code>id_pedido</code>, mantendo a <b>primeira</b> ocorrência.",
            '''
import pandas as pd

pedidos = pd.DataFrame({"id_pedido": [1, 2, 2, 3, 3, 3], "valor": [10, 20, 20, 30, 31, 30]})

limpos = pedidos
print(limpos)
''',
            [("Três pedidos", "assert limpos['id_pedido'].tolist() == [1, 2, 3]"), ("Mantém a primeira ocorrência", "assert limpos['valor'].tolist() == [10, 20, 30]")],
            '''
import pandas as pd

pedidos = pd.DataFrame({"id_pedido": [1, 2, 2, 3, 3, 3], "valor": [10, 20, 20, 30, 31, 30]})

limpos = pedidos.drop_duplicates(subset=["id_pedido"], keep="first")
print(limpos)
''', ["<code>drop_duplicates(subset=[\"id_pedido\"], keep=\"first\")</code>"], rot="Mão no código · nível 2"),
        erros([
            ("Remover outliers automaticamente, sempre.", "Pode apagar o fenômeno mais importante. Investigue antes."),
            ("Usar z-score em dados muito assimétricos.", "Média e desvio são puxados pelos próprios extremos. Prefira o IQR ou a mediana."),
            ("Duplicados entre treino e teste.", "O modelo “decora” o exemplo e o teste fica otimista demais. Remova duplicados <b>antes</b> de separar."),
        ]),
        ponte("Duplicados e outliers em IA",
              "<p>Em dados de treino de LLMs, deduplicação é etapa obrigatória: textos repetidos são decorados e reproduzidos. Em detecção de anomalias (Fase 3), os outliers deixam de ser problema e viram o <b>objetivo</b>.</p>"),
        quiz([
            ("Pela regra do IQR, um valor é outlier se:", ["Está acima da média.", "Está mais de 1,5·IQR além dos quartis.", "Aparece só uma vez."], 1, "É o critério do boxplot."),
            ("Um outlier deve ser:", ["Sempre removido.", "Investigado: pode ser erro ou informação valiosa.", "Sempre mantido."], 1, "Depende da causa."),
            ("Por que remover duplicados antes de separar treino e teste?", ["Para economizar memória.", "Para o mesmo exemplo não aparecer nos dois lados.", "Para ordenar os dados."], 1, "Evita uma avaliação otimista."),
        ]),
    ],
    ["Detecte com IQR (robusto) ou z-score (dados simétricos).", "Outlier impossível é erro; outlier raro pode ser o sinal.", "Remova duplicados antes de separar treino e teste."],
    "Encoding: transformar categorias em números.",
    livro=("PDSH:03.07-merge-and-join", "Capítulo 3, seções sobre agregação e dados ausentes", "Que funções de agregação o livro usa para resumir grupos?"))

AULAS["Encoding de variáveis categóricas"] = aula(
    30,
    "Modelos só entendem números. Mas “cidade”, “plano” e “cor” são categorias. Transformar texto em número parece trivial, e é exatamente aí que muitos modelos aprendem relações que não existem.",
    ["usar one-hot encoding;", "saber quando o label/ordinal encoding faz sentido;", "lidar com categorias raras e novas."],
    ["Pandas e apply/map."],
    [
        chute("Você codifica cidades como Recife = 1, Natal = 2, Salvador = 3. Para um modelo linear, qual o problema?", ["Nenhum.", "O modelo entende que Salvador é “3 vezes” Recife e que Natal fica “entre” as duas.", "Os números são pequenos demais."], 1,
              ["Há um problema sério, mesmo sem erro de execução.", "Isso! Números carregam ordem e distância. Cidades não têm ordem. Por isso existe o one-hot.", "O tamanho dos números não é a questão."],
              "Categoria sem ordem → one-hot. Categoria com ordem (P, M, G) → ordinal."),
        texto('Vocabulário, one-hot e o que fazer com o raro',
              '<p>Modelos treinam com números de ponto flutuante, não com textos como “azul”. O primeiro passo é '
              'montar um <b>vocabulário</b>: cada categoria possível ganha um número de índice (Vermelho = 0, '
              'Laranja = 1, e assim por diante). O curso do Google mostra por que <b>não se deve usar esse índice '
              'direto</b> como atributo: o modelo o trataria como um número contínuo e concluiria, por exemplo, que '
              '“roxo” (índice 6) pesa seis vezes mais que “laranja” (índice 1), uma relação que não existe.</p>'
              + '<p><b>One-hot.</b> Cada categoria vira um vetor com N posições, uma por categoria, com 1,0 na '
              'posição dela e 0,0 nas outras. É esse vetor, e não o texto nem o índice, que entra no modelo. Como '
              'quase tudo é zero, ele pode ser guardado em <b>representação esparsa</b>, anotando só a posição do '
              '1. Existe ainda a variante <i>multi-hot</i>, em que mais de uma posição vale 1 (um carro azul e '
              'preto, por exemplo).</p>'
              + '<p><b>Categorias raras e novas.</b> O curso sugere juntar as categorias muito raras num único balde, '
              'chamado <b>fora do vocabulário</b> (OOV), que aprende um só peso. No scikit-learn, o '
              '<code>OneHotEncoder</code> com <code>handle_unknown="ignore"</code> transforma uma categoria que não '
              'apareceu no treino numa linha toda de zeros, em vez de dar erro. E <code>drop="first"</code> '
              'descarta uma coluna por atributo para evitar colinearidade, o que importa em modelos como a '
              'regressão linear.</p>'
              + '<p><b>Quando a ordem existe.</b> O <code>OrdinalEncoder</code> troca cada categoria por um inteiro '
              'de 0 a n − 1. A documentação avisa que os modelos vão interpretar esses números como categorias '
              'ordenadas, o que muitas vezes não é o desejado. Por isso ele faz sentido quando a ordem é real, como '
              'P &lt; M &lt; G &lt; GG.</p>'
              + '<p><b>Quando há categorias demais.</b> Com dezenas de milhares de valores (o curso cita cerca de 42 '
              'mil CEPs nos EUA e cerca de 500 mil palavras em inglês), o one-hot deixa de ser boa escolha: com M '
              'posições no vetor e N neurônios na primeira camada, são M×N pesos para treinar. A alternativa são os '
              '<b>embeddings</b>, representações de dimensão menor que você vai estudar nas fases de Deep Learning '
              'e LLMs.</p>'
              + '<p><i>Fontes: <a '
              'href="https://developers.google.com/machine-learning/crash-course/categorical-data/one-hot-encoding?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Dados categóricos: '
              'vocabulário e codificação one-hot”</a>, <a '
              'href="https://developers.google.com/machine-learning/crash-course/embeddings?hl=pt-br" '
              'target="_blank" rel="noopener">Google, Curso Intensivo de Machine Learning, “Embeddings”</a> e <a '
              'href="https://scikit-learn.org/stable/modules/preprocessing.html#encoding-categorical-features" '
              'target="_blank" rel="noopener">scikit-learn, “Encoding categorical features”</a>.</i></p>',
              rot='Teoria · Curso Intensivo de Machine Learning do Google'),
        nota("As formas de codificar", [
            ("<code>pd.get_dummies(df, columns=[\"cidade\"])</code>", "one-hot", "Uma coluna 0/1 por categoria. Seguro para categorias sem ordem."),
            ("<code>s.map({\"P\": 0, \"M\": 1, \"G\": 2})</code>", "ordinal", "Só quando a ordem é real."),
            ("<code>OneHotEncoder(handle_unknown=\"ignore\")</code>", "no scikit-learn", "Aprende as categorias no treino e ignora categorias novas na produção."),
            ("Categorias raras → “outros”", "agrupar", "Evita centenas de colunas quase vazias."),
            ("Target encoding", "média do alvo por categoria", "Poderoso para muitas categorias, mas vaza fácil: calcule só com o treino."),
        ]),
        cod("One-hot com Pandas", "Aplique one-hot na coluna <code>plano</code> (as colunas novas devem ter o prefixo <code>plano_</code>) e mantenha a coluna <code>idade</code>.",
            '''
import pandas as pd

df = pd.DataFrame({"idade": [30, 25, 41], "plano": ["básico", "premium", "básico"]})

codificado = df
print(codificado)
''',
            [("Colunas certas", "assert sorted(codificado.columns) == ['idade', 'plano_básico', 'plano_premium'], f'colunas = {list(codificado.columns)}'"),
             ("Valores 0/1 certos", "assert codificado['plano_premium'].astype(int).tolist() == [0, 1, 0]")],
            '''
import pandas as pd

df = pd.DataFrame({"idade": [30, 25, 41], "plano": ["básico", "premium", "básico"]})

codificado = pd.get_dummies(df, columns=["plano"])
print(codificado)
''', ["<code>pd.get_dummies(df, columns=[\"plano\"])</code>: o prefixo vem do nome da coluna."]),
        cod("Ordinal com sentido", "Os tamanhos têm ordem real. Codifique <code>tamanho</code> como P = 0, M = 1, G = 2 e GG = 3.",
            '''
import pandas as pd

df = pd.DataFrame({"tamanho": ["M", "GG", "P", "G", "M"]})

# crie a coluna tamanho_cod

print(df)
''',
            [("Códigos corretos", "assert df['tamanho_cod'].tolist() == [1, 3, 0, 2, 1]")],
            '''
import pandas as pd

df = pd.DataFrame({"tamanho": ["M", "GG", "P", "G", "M"]})

df["tamanho_cod"] = df["tamanho"].map({"P": 0, "M": 1, "G": 2, "GG": 3})

print(df)
''', ["<code>.map({\"P\": 0, \"M\": 1, \"G\": 2, \"GG\": 3})</code>"], rot="Mão no código · nível 2"),
        erros([
            ("One-hot em colunas com milhares de categorias (como CEP).", "A tabela explode. Agrupe as raras, use target encoding ou embeddings."),
            ("Codificar treino e teste separadamente com <code>get_dummies</code>.", "As colunas podem não bater. Use o <code>OneHotEncoder</code> treinado no treino."),
            ("Esquecer categorias novas em produção.", "Um cliente de uma cidade nova não pode derrubar o modelo: <code>handle_unknown=\"ignore\"</code>."),
        ]),
        ponte("De one-hot a embeddings",
              "<p>Um LLM com vocabulário de 100 mil tokens não usa one-hot de 100 mil colunas: usa <b>embeddings</b>, vetores densos aprendidos em que categorias parecidas ficam próximas. É a evolução natural da ideia desta aula (Fase 5).</p>"),
        quiz([
            ("Para a coluna “cor” (azul, verde, vermelho), use:", ["Ordinal.", "One-hot.", "Nenhum."], 1, "Cores não têm ordem."),
            ("Para “escolaridade” (fundamental, médio, superior), um ordinal é:", ["Errado sempre.", "Aceitável, porque há ordem real.", "Obrigatório."], 1, "A ordem tem significado."),
            ("Para que serve <code>handle_unknown=\"ignore\"</code>?", ["Ignorar ausentes.", "Não quebrar com categorias que não apareceram no treino.", "Remover colunas."], 1, "Robustez em produção."),
        ]),
    ],
    ["One-hot para categorias sem ordem; ordinal só com ordem real.", "Aprenda as categorias no treino e trate as novas.", "Embeddings são a versão densa e aprendida dessa ideia."],
    "Web scraping e APIs: montar seu próprio dataset.",
    livro=("MLCC:", "Google Machine Learning Crash Course, “Categorical data”", "Que problemas de vocabulário grande o curso discute?"))
