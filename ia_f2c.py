# -*- coding: utf-8 -*-
"""Aulas Visuais de IA · Fase 2 (parte C): dados na prática e boas práticas."""
from lesson_factory import *

AULAS = {}

AULAS["Web scraping e APIs"] = aula(
    35,
    "O dataset perfeito para a sua ideia quase nunca existe pronto. Juntar uma API aqui, uma página raspada ali e transformar tudo numa tabela limpa é como nascem os projetos de dados mais originais de um portfólio.",
    ["planejar a coleta: API primeiro, scraping depois;", "paginar resultados e respeitar limites;", "transformar respostas em DataFrame."],
    ["Consumir APIs, web scraping (Fase 1) e Pandas."],
    [
        chute("Uma API devolve 100 resultados por página e você precisa de 2.000. O que fazer?", ["Pedir 2.000 de uma vez e torcer.", "Percorrer as páginas num laço, com uma pequena pausa entre os pedidos.", "Raspar a página do site em vez da API."], 1,
              ["A API vai ignorar ou recusar o pedido acima do limite.", "Isso! Paginação em laço, respeitando o limite de pedidos por minuto, é o padrão.", "Se há API, ela é sempre a melhor opção: mais estável e permitida."],
              "API &gt; scraping. E sempre devagar."),
        texto('Pedir dados com educação',
              '<p><b>O pedido.</b> <code>requests.get</code> devolve um objeto de resposta; <code>params=</code> '
              'recebe um dicionário e monta a parte <code>?chave=valor</code> da URL; <code>r.json()</code> '
              'decodifica o corpo. A documentação do Requests avisa que um <code>r.json()</code> bem-sucedido '
              '<b>não garante</b> que o pedido deu certo: confira com <code>r.raise_for_status()</code>, que '
              'levanta <code>HTTPError</code> para respostas 4xx e 5xx. Al Sweigart, em <i>Automate the Boring '
              'Stuff</i>, recomenda chamar <code>raise_for_status()</code> sempre depois de '
              '<code>requests.get()</code>. E defina <code>timeout</code>: sem ele, o Requests espera para sempre, '
              'e a documentação diz que quase todo código de produção deveria usá-lo em quase todo pedido.</p>'
              + py('import requests\nr = requests.get(url, params={"per_page": 100, "page": 2}, timeout=10)\nr.raise_for_status()   # para aqui se veio 4xx ou 5xx\ndados = r.json()')
              + '<p><b>Paginação.</b> APIs devolvem listas grandes em pedaços. No exemplo da documentação do GitHub, '
              'um pedido de issues devolve 30 resultados, embora o repositório tenha mais de 1600 abertos. O '
              'cabeçalho <code>link</code> da resposta traz as URLs <code>next</code>, <code>prev</code>, '
              '<code>first</code> e <code>last</code>. <code>per_page</code> vai até 100 na maioria dos endpoints, '
              'e um valor maior é reduzido em silêncio, sem erro. A recomendação é seguir o <code>next</code> até '
              'ele sumir, em vez de montar as URLs à mão.</p>'
              + '<p><b>Limites de taxa.</b> Sem autenticação, a API do GitHub aceita 60 pedidos por hora por IP; com '
              'token, 5.000. Os cabeçalhos <code>x-ratelimit-limit</code>, <code>x-ratelimit-remaining</code> e '
              '<code>x-ratelimit-reset</code> (quando a janela recomeça, em segundos de época UTC) dizem onde você '
              'está. Se estourar, a resposta é 403 ou 429: espere o tempo de <code>retry-after</code>, se vier, ou '
              'até o <code>x-ratelimit-reset</code>. Continuar insistindo durante o bloqueio pode fazer a '
              'integração ser banida. As boas práticas do GitHub incluem fazer os pedidos em série, e não '
              'simultâneos, e esperar pelo menos 1 segundo entre pedidos que alteram dados.</p>'
              + '<p><b>Quando não há API.</b> Raspar a página: <code>bs4.BeautifulSoup(res.text, '
              '"html.parser")</code> interpreta o HTML, e <code>select()</code> recebe um seletor CSS '
              "(<code>'div'</code>, <code>'#autor'</code>, <code>'.aviso'</code>, <code>'div &gt; span'</code>) e "
              'devolve a lista de elementos. O livro tem um aviso em destaque: não use expressões regulares para '
              'analisar HTML. Por fim, <code>pd.json_normalize</code> achata JSON aninhado numa tabela: chaves '
              'internas viram colunas unidas por ponto, como <code>info.linguagem</code>.</p>'
              + '<p><i>Fontes: <a href="https://requests.readthedocs.io/en/latest/user/quickstart/" target="_blank" '
              'rel="noopener">Requests, “Quickstart”</a>, <a '
              'href="https://automatetheboringstuff.com/2e/chapter12/" target="_blank" rel="noopener">Al Sweigart, '
              '<i>Automate the Boring Stuff with Python</i>, 2ª ed., capítulo 12, “Web Scraping”</a>, <a '
              'href="https://docs.github.com/pt/rest/using-the-rest-api/using-pagination-in-the-rest-api" '
              'target="_blank" rel="noopener">GitHub Docs, “Como usar paginação na API REST”</a>, <a '
              'href="https://docs.github.com/pt/rest/using-the-rest-api/rate-limits-for-the-rest-api" '
              'target="_blank" rel="noopener">“Limites de taxa para a API REST”</a>, <a '
              'href="https://docs.github.com/pt/rest/using-the-rest-api/best-practices-for-using-the-rest-api" '
              'target="_blank" rel="noopener">“Práticas recomendadas”</a> e <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.json_normalize.html" target="_blank" '
              'rel="noopener">Pandas, <code>json_normalize</code></a>.</i></p>',
              rot='Teoria · documentação do GitHub e do Requests'),
        nota("O roteiro de coleta", [
            ("Procure a API oficial", "primeiro", "Documentada, estável e dentro das regras."),
            ("<code>params={\"page\": n, \"per_page\": 100}</code>", "paginação", "Peça pedaço por pedaço até acabar."),
            ("<code>time.sleep(1)</code>", "pausa", "Respeita o limite de pedidos e evita bloqueio."),
            ("<code>pd.json_normalize(lista)</code>", "achatar JSON", "Transforma JSON aninhado em colunas."),
            ("Salve o bruto antes de limpar", "cache", "Se a limpeza tiver bug, você não precisa coletar de novo."),
        ], rot="Agora sim, o método"),
        cod("Paginação simulada", "A função <code>buscar_pagina(n)</code> imita uma API: devolve uma lista de itens e uma lista vazia quando as páginas acabam. Colete <b>todos</b> os itens num laço.",
            '''
def buscar_pagina(n):
    dados = list(range(1, 24))
    return dados[(n - 1) * 10:n * 10]

itens = []
# percorra as páginas até receber uma lista vazia

print(len(itens), itens[-1] if itens else None)
''',
            [("Coleta os 23 itens", "assert itens == list(range(1, 24)), f'coletou {len(itens)} itens'")],
            '''
def buscar_pagina(n):
    dados = list(range(1, 24))
    return dados[(n - 1) * 10:n * 10]

itens = []
pagina = 1
while True:
    lote = buscar_pagina(pagina)
    if not lote:
        break
    itens.extend(lote)
    pagina += 1

print(len(itens), itens[-1] if itens else None)
''', ["Um <code>while True</code> com <code>break</code> quando o lote vier vazio.", "<code>itens.extend(lote)</code> acrescenta todos de uma vez."]),
        cod("JSON aninhado para tabela", "Transforme a resposta em DataFrame com <code>pd.json_normalize</code> e calcule a média de estrelas por linguagem.",
            '''
import pandas as pd

resposta = [
    {"nome": "a", "info": {"linguagem": "Python", "estrelas": 120}},
    {"nome": "b", "info": {"linguagem": "Python", "estrelas": 80}},
    {"nome": "c", "info": {"linguagem": "Rust", "estrelas": 50}},
]

media = None
print(media)
''',
            [("Médias corretas", "assert media.to_dict() == {'Python': 100.0, 'Rust': 50.0}, f'media = {media.to_dict()}'")],
            '''
import pandas as pd

resposta = [
    {"nome": "a", "info": {"linguagem": "Python", "estrelas": 120}},
    {"nome": "b", "info": {"linguagem": "Python", "estrelas": 80}},
    {"nome": "c", "info": {"linguagem": "Rust", "estrelas": 50}},
]

df = pd.json_normalize(resposta)
media = df.groupby("info.linguagem")["info.estrelas"].mean()
print(media)
''', ["<code>pd.json_normalize</code> cria colunas como <code>info.linguagem</code>."], rot="Mão no código · nível 2"),
        erros([
            ("Coletar dados pessoais sem base legal.", "A LGPD vale para dados raspados. Colete só o necessário e anonimize."),
            ("Coletar tudo de novo a cada teste.", "Salve a resposta bruta em disco e trabalhe a partir dela."),
            ("Ignorar o código 429.", "É “muitos pedidos”. Espere (o cabeçalho <code>Retry-After</code> diz quanto) e tente de novo."),
        ]),
        ponte("Datasets próprios para IA",
              "<p>Um classificador de avaliações de produtos brasileiros, um RAG com as leis do seu estado, um painel de vagas de IA: todos começam com uma coleta bem feita. É o tipo de projeto que mostra iniciativa num portfólio.</p>"),
        quiz([
            ("Antes de raspar um site, o que procurar?", ["Uma API oficial.", "O código-fonte do servidor.", "O e-mail do dono."], 0, "Mais estável e permitido."),
            ("Para que serve a pausa entre pedidos?", ["Deixar o código mais bonito.", "Respeitar limites e não sobrecarregar o servidor.", "Economizar memória."], 1, "Evita bloqueios."),
            ("O que <code>pd.json_normalize</code> faz?", ["Valida o JSON.", "Achata JSON aninhado em colunas.", "Ordena chaves."], 1, "Chaves internas viram colunas com ponto."),
        ]),
    ],
    ["API primeiro; scraping só quando não houver alternativa.", "Pagine com pausas e salve o bruto.", "<code>json_normalize</code> transforma a resposta em tabela."],
    "SQLite e SQLAlchemy: bancos de dados direto do Python.",
    livro=("ATBS:12", "Capítulo 12, “Web Scraping”", "Como o livro baixa páginas e lida com erros de download?"))

AULAS["SQLite e SQLAlchemy"] = aula(
    35,
    "Um banco de dados inteiro num único arquivo, sem instalar servidor: é o SQLite, que já vem com o Python. E o SQLAlchemy é a camada que deixa o mesmo código conversar com SQLite hoje e Postgres amanhã.",
    ["criar e consultar um banco SQLite com <code>sqlite3</code>;", "usar parâmetros e transações;", "ligar Pandas e banco com <code>to_sql</code> e <code>read_sql</code>."],
    ["SQL e Pandas."],
    [
        chute("Você inseriu linhas com <code>con.execute(\"INSERT ...\")</code> e fechou o programa. Ao abrir de novo, as linhas sumiram. Por quê?", ["O SQLite apaga tudo ao fechar.", "Faltou <code>con.commit()</code>.", "O arquivo era muito grande."], 1,
              ["O SQLite guarda tudo em disco, desde que a transação seja confirmada.", "Isso! Mudanças ficam pendentes numa transação até o <code>commit</code>.", "O tamanho não tem relação."],
              "Escreveu? Confirme com <code>commit</code> (ou use <code>with con:</code>, que confirma sozinho)."),
        texto('Transações, parâmetros e o Engine',
              '<p><b>Transação com with.</b> Usar a conexão do <code>sqlite3</code> num <code>with con:</code> faz '
              'o seguinte, segundo a documentação: se o bloco termina sem exceção, ela faz <b>commit</b>; se ocorre '
              'uma exceção (ou se o próprio commit falha), faz <b>rollback</b>, e a exceção continua subindo. Dois '
              'detalhes que surpreendem: o <code>with</code> não abre uma transação ao entrar e <b>não fecha a '
              'conexão</b> ao sair. Para fechar, use <code>con.close()</code> ou '
              '<code>contextlib.closing()</code>.</p>'
              + '<p><b>Parâmetros, nunca formatação de texto.</b> A documentação mostra por que não montar SQL com '
              "f-string ou <code>%</code>: se o valor vem do usuário, um texto como <code>' OR TRUE; --</code> muda "
              'o sentido da consulta (injeção de SQL). O certo é deixar marcadores e passar os valores à parte: '
              '<code>?</code> com uma sequência, ou <code>:nome</code> com um dicionário. <code>executemany</code> '
              'repete o comando para cada item de uma lista.</p>'
              + py('import sqlite3\ncon = sqlite3.connect(":memory:")\nwith con:   # commit no fim, rollback se der erro\n    con.execute("CREATE TABLE lang (name TEXT)")\n    con.execute("INSERT INTO lang(name) VALUES(?)", ("Python",))\ncon.close()  # o with não fecha a conexão')
              + '<p><b>Pandas e banco.</b> <code>df.to_sql(nome, con)</code> grava a tabela. <code>if_exists</code> '
              'decide o que fazer se ela já existe: <code>"fail"</code> (padrão, dá erro), <code>"replace"</code> '
              'ou <code>"append"</code>. Com <code>index=True</code> (padrão), o índice do DataFrame vira uma '
              'coluna, e é por isso que o exercício usa <code>index=False</code>. <code>pd.read_sql(sql, con, '
              'params=...)</code> lê o resultado de uma consulta, e a documentação recomenda <code>params</code> em '
              'vez de interpolar texto: o Pandas não higieniza o SQL que recebe.</p>'
              + '<p><b>SQLAlchemy.</b> É um kit de ferramentas SQL com duas partes: o <b>Core</b>, uma linguagem de '
              'expressões SQL que pode ser usada sozinha, e o <b>ORM</b>, construído sobre o Core, que mapeia '
              'classes Python para tabelas. Toda aplicação começa por um <b>Engine</b>, a fonte central de conexões '
              '(uma fábrica com um <i>pool</i> de conexões), criado uma vez e configurado por uma URL. Em '
              '<code>create_engine("sqlite+pysqlite:///:memory:")</code>, a URL diz o banco (<code>sqlite</code>, '
              'que define o <i>dialeto</i>), o driver (<code>pysqlite</code>, o <code>sqlite3</code> da biblioteca '
              'padrão) e o local (<code>:memory:</code>). O Engine só conecta de verdade na primeira operação. '
              'Trocar de banco é, em boa parte, trocar essa URL.</p>'
              + '<p><i>Fontes: <a href="https://docs.python.org/pt-br/3/library/sqlite3.html" target="_blank" '
              'rel="noopener">Python, módulo <code>sqlite3</code> (seções “How to use placeholders to bind values '
              'in SQL queries”, “How to use the connection context manager” e “Controle de transações”)</a>, <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html" target="_blank" '
              'rel="noopener">Pandas, <code>DataFrame.to_sql</code></a>, <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.read_sql.html" target="_blank" '
              'rel="noopener"><code>pandas.read_sql</code></a>, <a '
              'href="https://docs.sqlalchemy.org/en/20/intro.html" target="_blank" rel="noopener">SQLAlchemy 2.0, '
              '“Overview”</a> e <a href="https://docs.sqlalchemy.org/en/20/tutorial/engine.html" target="_blank" '
              'rel="noopener">“Establishing Connectivity - the Engine”</a>.</i></p>',
              rot='Teoria · documentação do Python, do Pandas e do SQLAlchemy'),
        nota("Python ↔ banco", [
            ("<code>con = sqlite3.connect(\"dados.db\")</code>", "conectar", "Cria o arquivo se não existir. <code>\":memory:\"</code> fica só na memória."),
            ("<code>con.execute(sql, (valor,))</code>", "executar com parâmetros", "Os <code>?</code> no SQL são preenchidos com segurança."),
            ("<code>with con:</code>", "transação", "Confirma ao final; desfaz se houver erro."),
            ("<code>df.to_sql(\"tabela\", con, index=False)</code>", "DataFrame → tabela", "Grava o DataFrame inteiro."),
            ("<code>pd.read_sql(\"SELECT ...\", con)</code>", "consulta → DataFrame", "O resultado já chega como tabela."),
            ("<code>create_engine(\"sqlite:///dados.db\")</code>", "SQLAlchemy", "Troque a URL por <code>postgresql://...</code> e o resto continua igual."),
        ]),
        cod("Cadastro com parâmetros", "Crie a tabela <code>alunos</code> (nome, nota), insira os alunos da lista <b>usando parâmetros</b> (<code>?</code>) dentro de uma transação e consulte a média das notas.",
            '''
import sqlite3

con = sqlite3.connect(":memory:")
alunos = [("Ana", 8.0), ("Bia", 6.5), ("Caio", 9.5)]

media = None
print(media)
''',
            [("Média 8.0", "assert media == 8.0, f'media = {media}'"), ("Três linhas gravadas", "assert con.execute('SELECT COUNT(*) FROM alunos').fetchone()[0] == 3")],
            '''
import sqlite3

con = sqlite3.connect(":memory:")
alunos = [("Ana", 8.0), ("Bia", 6.5), ("Caio", 9.5)]

with con:
    con.execute("CREATE TABLE alunos (nome TEXT, nota REAL)")
    con.executemany("INSERT INTO alunos VALUES (?, ?)", alunos)

media = con.execute("SELECT AVG(nota) FROM alunos").fetchone()[0]
print(media)
''', ["<code>con.executemany(\"INSERT INTO alunos VALUES (?, ?)\", alunos)</code>", "<code>fetchone()[0]</code> pega o único valor do resultado."]),
        cod("Pandas e banco", "Grave o DataFrame no banco com <code>to_sql</code> e leia de volta, com <code>pd.read_sql</code>, só as linhas com valor acima de 50.",
            '''
import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")
df = pd.DataFrame({"produto": ["a", "b", "c"], "valor": [30, 80, 120]})

caros = None
print(caros)
''',
            [("Dois produtos caros", "assert caros['produto'].tolist() == ['b', 'c'], f'caros = {caros}'")],
            '''
import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")
df = pd.DataFrame({"produto": ["a", "b", "c"], "valor": [30, 80, 120]})

df.to_sql("vendas", con, index=False)
caros = pd.read_sql("SELECT * FROM vendas WHERE valor > 50", con)
print(caros)
''', ["<code>df.to_sql(\"vendas\", con, index=False)</code>", "<code>pd.read_sql(\"SELECT ...\", con)</code>"], rot="Mão no código · nível 2"),
        erros([
            ("Esquecer o <code>commit</code>.", "Use <code>with con:</code>: confirma sozinho."),
            ("Formatar SQL com f-string usando dado do usuário.", "SQL injection. Sempre parâmetros <code>?</code>."),
            ("Usar SQLite para muitos usuários escrevendo ao mesmo tempo.", "Ele brilha em leitura e aplicações locais. Para muitos escritores, use Postgres."),
        ]),
        ponte("Bancos em aplicações de IA",
              "<p>Histórico de conversas de um chatbot, cache de respostas de LLM (para não pagar duas vezes pela mesma pergunta), registro de previsões para monitoramento: tudo isso vai para um banco. O SQLite é perfeito para protótipos; o mesmo código com SQLAlchemy migra para produção.</p>"),
        quiz([
            ("O que o <code>commit</code> faz?", ["Fecha o banco.", "Confirma as alterações pendentes.", "Cria uma tabela."], 1, "Sem ele, as escritas se perdem."),
            ("Como passar valores com segurança?", ["Com f-strings.", "Com parâmetros <code>?</code>.", "Com <code>+</code>."], 1, "Previne SQL injection."),
            ("Qual a vantagem do SQLAlchemy?", ["É mais rápido que SQL.", "O mesmo código funciona com bancos diferentes.", "Não precisa de SQL nunca."], 1, "Troca-se só a URL de conexão."),
        ]),
    ],
    ["SQLite: banco completo num arquivo, já incluso no Python.", "Escreva com parâmetros e confirme com <code>commit</code> (ou <code>with con:</code>).", "<code>to_sql</code> e <code>read_sql</code> ligam Pandas e banco."],
    "SQL avançado: subconsultas e window functions.",
    livro=("PYDOC:../library/sqlite3", "Documentação oficial do Python, módulo sqlite3", "Que exemplo de uso de parâmetros a documentação do sqlite3 mostra?"))

AULAS["SQL avançado: subconsultas e window functions"] = aula(
    40,
    "“O ranking de vendedores dentro de cada loja.” “O crescimento de cada mês em relação ao anterior.” “Clientes que gastaram acima da média.” Perguntas assim derrubam o SQL básico, e são exatamente as perguntas de uma entrevista para vaga de dados.",
    ["usar subconsultas e CTEs (<code>WITH</code>);", "calcular rankings com <code>ROW_NUMBER</code> e <code>RANK</code>;", "comparar com a linha anterior usando <code>LAG</code>."],
    ["SQL: SELECT, WHERE, JOIN, GROUP BY."],
    [
        chute("Qual a diferença entre <code>GROUP BY</code> e uma window function com <code>OVER (PARTITION BY ...)</code>?", ["Nenhuma.", "<code>GROUP BY</code> reduz a uma linha por grupo; a window function mantém todas as linhas e acrescenta o cálculo do grupo.", "Window functions só funcionam com datas."], 1,
              ["A diferença é grande: uma resume, a outra anota.", "Isso! Com a window function, cada venda continua lá, com o total da loja ao lado.", "Funcionam com qualquer coluna."],
              "Window = “olhar para o grupo sem perder a linha”."),
        texto('CTEs e funções de janela',
              '<p><b>CTE (WITH).</b> A documentação do SQLite descreve as <i>common table expressions</i> como '
              'views temporárias que existem só durante uma instrução. Elas servem para tirar subconsultas do meio '
              'da consulta principal e dar nome a cada etapa. Há dois tipos: as comuns e as recursivas (<code>WITH '
              'RECURSIVE</code>), que geram sequências ou percorrem hierarquias, como o organograma chefe → '
              'subordinado do exemplo oficial.</p>'
              + '<p><b>Função de janela.</b> Recebe como entrada uma “janela” de linhas do resultado e é reconhecida '
              'pela cláusula <code>OVER</code>. A diferença para a agregação com <code>GROUP BY</code> é o ponto '
              'central: uma agregada usada como janela <b>não muda o número de linhas</b>. Cada linha continua lá e '
              'ganha a informação do grupo. <code>PARTITION BY</code> divide as linhas em partições (sem ele, o '
              'resultado inteiro é uma só); o <code>ORDER BY</code> dentro do <code>OVER</code> define a ordem '
              'dentro da janela, enquanto o <code>ORDER BY</code> de fora define a ordem final. As funções de '
              'janela só podem aparecer na lista do <code>SELECT</code> e no <code>ORDER BY</code>. Por isso, para '
              'filtrar “só o primeiro de cada loja”, você calcula o número numa CTE e filtra na consulta de '
              'fora.</p>'
              + py('consulta = """\nWITH ranking AS (\n    SELECT loja, vendedor,\n           ROW_NUMBER() OVER (PARTITION BY loja ORDER BY valor DESC) AS pos\n    FROM vendas\n)\nSELECT loja, vendedor FROM ranking WHERE pos = 1\n"""')
              + '<p><b>As funções de ranking e de vizinhança.</b> <code>row_number()</code> numera as linhas da '
              'partição a partir de 1, sem empates. <code>rank()</code> dá o mesmo número a linhas empatadas e '
              'deixa lacunas depois (1, 1, 3). <code>dense_rank()</code> numera os grupos de empate sem lacunas (1, '
              '1, 2). <code>lag(expr, deslocamento, padrao)</code> devolve o valor da linha anterior na partição, '
              'ou <code>NULL</code> se ela não existe (ou o <code>padrao</code>, se informado); <code>lead</code> '
              'faz o mesmo com a linha seguinte.</p>'
              + '<p><b>Agregadas como janela.</b> <code>SUM(valor) OVER (PARTITION BY loja)</code> repete o total da '
              'loja em cada linha. Quando há <code>ORDER BY</code> no <code>OVER</code>, o quadro padrão vai do '
              'começo da partição até a linha atual (<code>RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT '
              'ROW</code>), e a mesma soma vira um <b>acumulado</b>. O SQLite suporta funções de janela desde a '
              'versão 3.25.0, de 2018, tomando o PostgreSQL como referência.</p>'
              + '<p><i>Fontes: <a href="https://www.sqlite.org/windowfunctions.html" target="_blank" '
              'rel="noopener">SQLite, “Window Functions” (seções 1, 2, 2.1 e 3)</a> e <a '
              'href="https://www.sqlite.org/lang_with.html" target="_blank" rel="noopener">SQLite, “The WITH '
              'Clause”</a>.</i></p>',
              rot='Teoria · documentação do SQLite'),
        nota("Ferramentas avançadas", [
            ("<code>WITH t AS (SELECT ...) SELECT ... FROM t</code>", "CTE", "Dá nome a uma consulta intermediária. Legível como passos."),
            ("<code>WHERE valor &gt; (SELECT AVG(valor) FROM v)</code>", "subconsulta", "Uma consulta dentro da outra."),
            ("<code>SUM(valor) OVER (PARTITION BY loja)</code>", "window", "Total da loja em cada linha."),
            ("<code>ROW_NUMBER() OVER (PARTITION BY loja ORDER BY valor DESC)</code>", "ranking", "1, 2, 3... dentro de cada loja. <code>RANK</code> repete em empates."),
            ("<code>LAG(valor) OVER (ORDER BY mes)</code>", "linha anterior", "O valor do mês passado, ao lado do atual."),
        ], rot="Agora sim, a sintaxe"),
        cod("O melhor vendedor de cada loja", "Escreva a consulta que devolve <b>loja e vendedor</b> com a maior venda de cada loja, usando <code>ROW_NUMBER</code> numa CTE. Ordene por loja.",
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE vendas (loja TEXT, vendedor TEXT, valor REAL);
INSERT INTO vendas VALUES
 ('A', 'Ana', 500), ('A', 'Bia', 700), ('A', 'Caio', 300),
 ('B', 'Davi', 900), ('B', 'Eva', 400);
""")

consulta = ""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''',
            [("Resultado correto", "assert con.execute(consulta).fetchall() == [('A', 'Bia'), ('B', 'Davi')], f'deu {con.execute(consulta).fetchall()}'")],
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE vendas (loja TEXT, vendedor TEXT, valor REAL);
INSERT INTO vendas VALUES
 ('A', 'Ana', 500), ('A', 'Bia', 700), ('A', 'Caio', 300),
 ('B', 'Davi', 900), ('B', 'Eva', 400);
""")

consulta = """
WITH ranking AS (
  SELECT loja, vendedor,
         ROW_NUMBER() OVER (PARTITION BY loja ORDER BY valor DESC) AS pos
  FROM vendas
)
SELECT loja, vendedor FROM ranking WHERE pos = 1 ORDER BY loja
"""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''', ["Na CTE: <code>ROW_NUMBER() OVER (PARTITION BY loja ORDER BY valor DESC) AS pos</code>.", "Fora dela: <code>WHERE pos = 1</code>."]),
        cod("Crescimento mês a mês", "Escreva a consulta que devolve, para cada mês, o valor e a <b>diferença em relação ao mês anterior</b> (use <code>LAG</code>). O primeiro mês fica com diferença nula.",
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE mensal (mes TEXT, valor REAL);
INSERT INTO mensal VALUES ('2025-01', 100), ('2025-02', 130), ('2025-03', 120);
""")

consulta = ""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''',
            [("Resultado correto", "assert con.execute(consulta).fetchall() == [('2025-01', 100.0, None), ('2025-02', 130.0, 30.0), ('2025-03', 120.0, -10.0)], f'deu {con.execute(consulta).fetchall()}'")],
            '''
import sqlite3

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE mensal (mes TEXT, valor REAL);
INSERT INTO mensal VALUES ('2025-01', 100), ('2025-02', 130), ('2025-03', 120);
""")

consulta = """
SELECT mes, valor, valor - LAG(valor) OVER (ORDER BY mes) AS dif
FROM mensal
ORDER BY mes
"""

print(con.execute(consulta).fetchall() if consulta else "escreva a consulta")
''', ["<code>valor - LAG(valor) OVER (ORDER BY mes)</code>"], rot="Mão no código · nível 2"),
        erros([
            ("Usar a coluna de uma window function no <code>WHERE</code> da mesma consulta.", "O <code>WHERE</code> roda antes. Calcule numa CTE e filtre fora dela."),
            ("Subconsultas aninhadas em três níveis.", "Reescreva com CTEs: cada passo com um nome."),
            ("Esquecer o <code>ORDER BY</code> dentro do <code>OVER</code> em <code>LAG</code> e rankings.", "Sem ordem, “anterior” e “primeiro” não fazem sentido."),
        ]),
        ponte("Atributos de comportamento",
              "<p>“Quantas compras o cliente fez nos últimos 30 dias?”, “quanto mudou desde o mês passado?”: esses atributos, os melhores para prever cancelamento e fraude, são calculados com window functions direto no banco, antes de o dado chegar ao modelo.</p>"),
        quiz([
            ("O que <code>PARTITION BY</code> define?", ["A ordem do resultado.", "Os grupos dentro dos quais a window function calcula.", "O nome da tabela."], 1, "Como um GROUP BY que não reduz linhas."),
            ("Para comparar com o mês anterior, use:", ["<code>LAG</code>", "<code>COUNT</code>", "<code>HAVING</code>"], 0, "Traz a linha anterior."),
            ("Para que serve uma CTE?", ["Acelerar o banco.", "Dar nome a uma etapa intermediária da consulta.", "Criar tabelas permanentes."], 1, "<code>WITH nome AS (...)</code>."),
        ]),
    ],
    ["CTEs (<code>WITH</code>) organizam a consulta em passos.", "Window functions calculam sobre grupos sem perder as linhas.", "<code>ROW_NUMBER</code>, <code>RANK</code> e <code>LAG</code> resolvem rankings e comparações."],
    "Parquet: o formato colunar dos dados grandes.",
    livro=("MLCC:", "Google Machine Learning Crash Course, módulo sobre dados numéricos", "Como o curso sugere transformar dados brutos em atributos?"))

AULAS["Formato Parquet"] = aula(
    25,
    "Um CSV de 2 GB pode virar um Parquet de 300 MB que carrega dez vezes mais rápido, com os tipos das colunas preservados. Não é compressão mágica: é guardar os dados <b>por coluna</b> em vez de por linha.",
    ["entender armazenamento por linha e por coluna;", "gravar e ler Parquet com Pandas;", "ler só as colunas necessárias."],
    ["Ler CSV, Excel e JSON."],
    [
        chute("Você só precisa de 2 das 80 colunas de um arquivo enorme. Em qual formato a leitura é muito mais rápida?", ["CSV.", "Parquet.", "Os dois iguais."], 1,
              ["No CSV, cada linha tem todas as colunas misturadas: é preciso ler tudo.", "Isso! O Parquet guarda cada coluna separada: dá para ler só as 2 que importam.", "A diferença pode passar de 10 vezes."],
              "Formato colunar combina com análise, que quase sempre usa poucas colunas."),
        texto('Como o Parquet organiza os dados',
              '<p>A documentação do Apache Parquet o apresenta como um formato de arquivo <b>aberto e orientado a '
              'colunas</b>, pensado para guardar e ler dados com eficiência, com esquemas de compressão e '
              'codificação para grandes volumes.</p>'
              + '<p><b>A hierarquia do arquivo.</b> Um arquivo Parquet tem um ou mais <b>row groups</b>, que são '
              'fatias horizontais das linhas. Dentro de cada row group há um <b>column chunk</b> por coluna, com os '
              'dados daquela coluna guardados de forma contígua no arquivo. Cada column chunk se divide em '
              '<b>páginas</b>, a menor unidade de compressão e codificação. Como os valores de uma coluna ficam '
              'juntos, a leitura de algumas colunas pode pular os chunks das demais.</p>'
              + '<p><b>No Pandas.</b> <code>df.to_parquet(caminho)</code> grava, e '
              '<code>pd.read_parquet(caminho)</code> lê. O parâmetro <code>columns=["a", "b"]</code> faz com que só '
              'essas colunas sejam lidas do arquivo, e <code>filters</code> filtra linhas na leitura. A leitura '
              'exige o pacote <code>pyarrow</code>. Desde o Pandas 3.1, as opções de motor '
              '<code>"fastparquet"</code> e <code>"auto"</code> estão obsoletas: use <code>"pyarrow"</code> ou não '
              'passe o argumento.</p>'
              + '<p><b>O tipo category.</b> Na memória, o Pandas guarda uma coluna <code>category</code> como uma '
              'lista de categorias mais um array de códigos inteiros. Por isso, a memória fica proporcional ao '
              'número e ao tamanho das categorias mais o comprimento dos dados, enquanto uma coluna de texto comum '
              'gasta o tamanho de cada texto vezes o comprimento. No exemplo da documentação, 2.000 valores com só '
              '2 categorias ocupam 104.132 bytes como texto e 2.155 bytes como <code>category</code>. O aviso que '
              'acompanha o exemplo: quando o número de categorias se aproxima do número de linhas, o '
              '<code>category</code> gasta quase o mesmo ou até mais.</p>'
              + '<p><i>Fontes: <a href="https://parquet.apache.org/docs/overview/" target="_blank" '
              'rel="noopener">Apache Parquet, “Overview”</a>, <a href="https://parquet.apache.org/docs/concepts/" '
              'target="_blank" rel="noopener">Apache Parquet, “Concepts”</a>, <a '
              'href="https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html" target="_blank" '
              'rel="noopener">Pandas, <code>read_parquet</code></a> e <a '
              'href="https://pandas.pydata.org/docs/user_guide/categorical.html" target="_blank" '
              'rel="noopener">Pandas, “Categorical data”, seção “Memory usage”</a>.</i></p>',
              rot='Teoria · documentação do Apache Parquet e do Pandas'),
        tabela("CSV × Parquet", ["", "CSV", "Parquet"], [
            ["Organização", "por linha, texto", "por coluna, binário"],
            ["Tipos das colunas", "perdidos (tudo vira texto)", "preservados (datas, inteiros, categorias)"],
            ["Tamanho", "grande", "pequeno (compressão por coluna)"],
            ["Ler só algumas colunas", "lê tudo", "lê só o necessário"],
            ["Abrir no Excel / editor", "sim", "não diretamente"],
        ], rot="Comparando"),
        nota("No Pandas", [
            ("<code>df.to_parquet(\"dados.parquet\")</code>", "gravar", "Requer <code>pyarrow</code> (ou <code>fastparquet</code>)."),
            ("<code>pd.read_parquet(\"dados.parquet\", columns=[\"a\", \"b\"])</code>", "ler colunas", "Só o que você precisa."),
            ("<code>df[\"cidade\"].astype(\"category\")</code>", "tipo categoria", "Textos repetidos ocupam muito menos memória e disco."),
        ]),
        cod("Economizando memória", "Converta a coluna <code>cidade</code> (com valores muito repetidos) para o tipo <code>category</code> e confira que o uso de memória caiu para menos da metade.",
            '''
import pandas as pd

df = pd.DataFrame({"cidade": ["Recife", "Natal", "Salvador"] * 20000})
antes = df.memory_usage(deep=True).sum()

# converta aqui

depois = df.memory_usage(deep=True).sum()
print(antes, depois)
''',
            [("Tipo categoria", "assert str(df['cidade'].dtype) == 'category'"), ("Memória caiu mais da metade", "assert depois < antes / 2, f'antes={antes}, depois={depois}'")],
            '''
import pandas as pd

df = pd.DataFrame({"cidade": ["Recife", "Natal", "Salvador"] * 20000})
antes = df.memory_usage(deep=True).sum()

df["cidade"] = df["cidade"].astype("category")

depois = df.memory_usage(deep=True).sum()
print(antes, depois)
''', ["<code>df[\"cidade\"] = df[\"cidade\"].astype(\"category\")</code>"]),
        lab("CSV × Parquet na sua máquina", '''
import numpy as np, pandas as pd, time, os

df = pd.DataFrame({"a": np.random.rand(2_000_000), "b": np.random.randint(0, 100, 2_000_000),
                   "c": np.random.choice(["x", "y", "z"], 2_000_000)})
df.to_csv("teste.csv", index=False)
df.to_parquet("teste.parquet")
print("CSV:", os.path.getsize("teste.csv") // 1_000_000, "MB · Parquet:", os.path.getsize("teste.parquet") // 1_000_000, "MB")

t = time.time(); pd.read_csv("teste.csv", usecols=["a"]); print("CSV:", round(time.time() - t, 2), "s")
t = time.time(); pd.read_parquet("teste.parquet", columns=["a"]); print("Parquet:", round(time.time() - t, 2), "s")
''', corpo="<p>Rode no Colab (ou com <code>pip install pyarrow</code>):</p>", exps=["Compare tamanhos e tempos. Quanto o Parquet ganhou?"]),
        erros([
            ("Usar Parquet para arquivos que pessoas vão abrir no Excel.", "Para troca com humanos, CSV ou Excel. Para pipelines, Parquet."),
            ("Achar que Parquet resolve dados que não cabem na memória.", "Ajuda muito, mas para isso existem Polars, DuckDB e leitura em partes."),
        ]),
        ponte("Datasets grandes de IA",
              "<p>O Hugging Face converte datasets para Parquet automaticamente, e a biblioteca <code>datasets</code> lê esses arquivos sem carregar tudo na memória. Bilhões de tokens de treino de LLMs circulam nesse formato.</p>"),
        quiz([
            ("Por que o Parquet é menor que o CSV?", ["Apaga linhas repetidas.", "Guarda por coluna, em binário, com compressão.", "Usa menos casas decimais."], 1, "Valores parecidos juntos comprimem bem."),
            ("Qual vantagem o Parquet tem sobre o CSV quanto aos tipos?", ["Nenhuma.", "Preserva os tipos de cada coluna.", "Converte tudo para texto."], 1, "Datas continuam datas."),
            ("Quando o CSV ainda é a melhor escolha?", ["Para compartilhar com pessoas e planilhas.", "Para datasets de bilhões de linhas.", "Nunca."], 0, "Legível por qualquer programa."),
        ]),
    ],
    ["Parquet guarda por coluna: menor, mais rápido e com tipos preservados.", "Leia só as colunas necessárias.", "Tipo <code>category</code> economiza memória em textos repetidos."],
    "Plotly: gráficos interativos.",
    livro=("PDA:chapter-6-data-loading-storage-and-file-formats", "Capítulo 6, seção sobre formatos binários", "Que formatos binários o livro compara?"))

AULAS["Plotly e gráficos interativos"] = aula(
    25,
    "Num gráfico estático, o leitor vê o que você escolheu mostrar. Num gráfico interativo, ele passa o mouse, dá zoom, liga e desliga séries e descobre sozinho. O Plotly faz isso com uma linha, e o resultado vai direto para dashboards.",
    ["criar gráficos interativos com <code>plotly.express</code>;", "usar cor, tamanho e animação como dimensões extras;", "exportar para HTML."],
    ["Matplotlib, Seaborn e Pandas."],
    [
        chute("Qual a principal vantagem de um gráfico interativo num relatório?", ["Fica mais colorido.", "O leitor explora detalhes (valores exatos, zoom, filtros) sem você precisar fazer dez gráficos.", "Ocupa menos espaço no disco."], 1,
              ["Cor não é a questão.", "Isso! Passar o mouse mostra o valor exato; clicar na legenda isola uma série.", "Geralmente ocupa mais."],
              "Estático para documento impresso e artigo; interativo para exploração e dashboard."),
        texto('Plotly Express: dimensões, formatos e exportação',
              '<p>O <code>plotly.express</code> é, nas palavras da referência, a API de alto nível do Plotly para '
              'gerar figuras rapidamente: uma chamada como <code>px.scatter(df, x=..., y=...)</code> monta o '
              'gráfico inteiro e devolve um objeto <code>plotly.graph_objects.Figure</code>, que ainda pode ser '
              'ajustado.</p>'
              + '<p><b>Colunas viram dimensões.</b> Além de <code>x</code> e <code>y</code>, cada argumento liga uma '
              'coluna a um canal visual: <code>color</code> (cor das marcas), <code>size</code> (tamanho), '
              '<code>hover_name</code> (aparece em negrito no balão do mouse), <code>facet_col</code> (divide em '
              'subgráficos lado a lado), <code>animation_frame</code> (um quadro da animação por valor, como um '
              'ano) e <code>animation_group</code> (diz quais linhas são o mesmo objeto de um quadro para o outro, '
              'como o mesmo país). <code>log_x=True</code> põe o eixo x em escala logarítmica, útil para renda e '
              'população.</p>'
              + '<p><b>Formato longo e largo.</b> A documentação distingue dados <b>longos</b> (uma linha por '
              'observação, uma coluna por variável, também chamados de <i>tidy</i>) de dados <b>largos</b> (uma '
              'linha por valor de uma variável e uma coluna por valor de outra). Todas as funções do Plotly Express '
              'aceitam o formato longo. O largo só passou a ser aceito na versão 4.8, e apenas nas funções '
              'cartesianas 2D (<code>scatter</code>, <code>line</code>, <code>area</code>, <code>bar</code>, '
              '<code>histogram</code>, <code>box</code>...), passando uma lista de colunas em <code>y</code>. Por '
              'dentro, o Plotly Express converte o largo em longo com um <code>melt</code>, e por isso os rótulos '
              'padrão aparecem como “variable” e “value”.</p>'
              + '<p><b>Exportar.</b> <code>fig.write_html("grafico.html")</code> gera um arquivo HTML autocontido, '
              'que abre em qualquer navegador e mantém a interatividade. Por padrão ele é grande (5 MB ou mais), '
              'porque embute uma cópia do Plotly.js; o argumento <code>include_plotlyjs</code> controla isso. Para '
              'inserir o gráfico numa página sua, <code>fig.to_html(full_html=False)</code> devolve só o trecho da '
              'figura.</p>'
              + '<p><i>Fontes: <a href="https://plotly.com/python-api-reference/plotly.express.html" target="_blank" '
              'rel="noopener">Plotly, referência de <code>plotly.express</code></a>, <a '
              'href="https://plotly.com/python-api-reference/generated/plotly.express.scatter.html" target="_blank" '
              'rel="noopener"><code>plotly.express.scatter</code></a>, <a '
              'href="https://plotly.com/python/wide-form/" target="_blank" rel="noopener">“Plotly Express Wide-Form '
              'Support in Python”</a> e <a href="https://plotly.com/python/interactive-html-export/" '
              'target="_blank" rel="noopener">“Interactive HTML Export in Python”</a>.</i></p>',
              rot='Teoria · documentação do Plotly'),
        nota("Plotly Express", [
            ("<code>px.scatter(df, x=\"a\", y=\"b\", color=\"c\", size=\"d\")</code>", "dispersão", "Cor e tamanho viram dimensões extras."),
            ("<code>px.line(df, x=\"data\", y=\"valor\", color=\"loja\")</code>", "linha", "Uma linha por loja."),
            ("<code>hover_data=[\"nome\"]</code>", "detalhes no mouse", "Informações extras ao passar o mouse."),
            ("<code>animation_frame=\"ano\"</code>", "animação", "Um quadro por ano, com botão de play."),
            ("<code>fig.write_html(\"grafico.html\")</code>", "exportar", "Abre em qualquer navegador, sem Python."),
        ]),
        lab("Riqueza e expectativa de vida", '''
import plotly.express as px

df = px.data.gapminder()
fig = px.scatter(df, x="gdpPercap", y="lifeExp", size="pop", color="continent",
                 hover_name="country", log_x=True, animation_frame="year", size_max=55)
fig.show()
''', corpo="<p>Rode no Colab: é um dos gráficos mais famosos da visualização de dados.</p>",
            exps=["Dê play. O que acontece com a Ásia entre 1952 e 2007?", "Passe o mouse sobre o Brasil em anos diferentes."]),
        cod("Preparando os dados do gráfico", "Gráficos interativos com linha por grupo precisam do formato longo. Prepare <code>df_longo</code> com as colunas <code>mes</code>, <code>loja</code> e <code>vendas</code> a partir da tabela larga.",
            '''
import pandas as pd

largo = pd.DataFrame({"mes": ["jan", "fev"], "loja_A": [10, 15], "loja_B": [7, 12]})

df_longo = None
print(df_longo)
''',
            [("Colunas certas", "assert list(df_longo.columns) == ['mes', 'loja', 'vendas']"), ("4 linhas", "assert len(df_longo) == 4 and df_longo['vendas'].sum() == 44")],
            '''
import pandas as pd

largo = pd.DataFrame({"mes": ["jan", "fev"], "loja_A": [10, 15], "loja_B": [7, 12]})

df_longo = largo.melt(id_vars="mes", var_name="loja", value_name="vendas")
print(df_longo)
''', ["<code>largo.melt(id_vars=\"mes\", var_name=\"loja\", value_name=\"vendas\")</code>"], exp="<p>Com isso: <code>px.line(df_longo, x=\"mes\", y=\"vendas\", color=\"loja\")</code>.</p>"),
        erros([
            ("Interatividade como enfeite.", "Se o leitor não precisa explorar, um gráfico estático claro comunica melhor."),
            ("Arquivo HTML enorme com milhões de pontos.", "Agregue ou amostre antes de plotar."),
        ]),
        ponte("Explorando embeddings",
              "<p>Um uso clássico em IA: reduzir embeddings de textos para 2 dimensões (PCA, Fase 3) e plotar com Plotly, com o texto de cada ponto no <code>hover</code>. Você vê, literalmente, frases parecidas formando grupos.</p>"),
        quiz([
            ("O que <code>color=\"continente\"</code> faz num <code>px.scatter</code>?", ["Muda o fundo.", "Pinta os pontos conforme a coluna continente.", "Ordena os pontos."], 1, "Uma dimensão extra."),
            ("Como compartilhar um gráfico Plotly com quem não tem Python?", ["Mandar o notebook.", "Exportar com <code>write_html</code>.", "Copiar o código."], 1, "Abre no navegador."),
            ("Quando preferir o gráfico estático?", ["Em artigos e documentos impressos.", "Em dashboards.", "Nunca."], 0, "Papel não tem mouse."),
        ]),
    ],
    ["<code>plotly.express</code> cria gráficos interativos em uma linha.", "Cor, tamanho e animação adicionam dimensões.", "Exporte para HTML ou use em dashboards."],
    "Notebooks reprodutíveis: experimentos que outras pessoas conseguem refazer.",
    livro=("PDSH:04.00-introduction-to-matplotlib", "Capítulo 4, para comparar com a abordagem estática", "Que limitações do Matplotlib o livro aponta?"))

AULAS["Notebooks reprodutíveis"] = aula(
    25,
    "“Funcionava ontem.” “No meu computador dá 0,92.” Um resultado que só você consegue reproduzir não é um resultado. Reprodutibilidade é o que separa um experimento científico de um palpite com gráficos.",
    ["fixar sementes aleatórias;", "registrar versões e dependências;", "organizar o notebook para rodar de cima a baixo."],
    ["Jupyter e Colab, ambientes virtuais."],
    [
        chute("Você treinou o mesmo modelo duas vezes, sem mudar nada, e obteve 0,91 e 0,87. A causa mais provável?", ["Bug no Python.", "Aleatoriedade sem semente fixa (separação dos dados, inicialização).", "O computador esquentou."], 1,
              ["O Python é determinístico quando você controla a aleatoriedade.", "Isso! Separação treino/teste, embaralhamento e pesos iniciais são sorteados. Sem semente, cada execução é diferente.", "Temperatura não muda resultados."],
              "Fixe a semente em <b>todas</b> as fontes de aleatoriedade."),
        texto('Dez regras para resultados reprodutíveis',
              '<p>Em “Ten Simple Rules for Reproducible Computational Research” (2013), Sandve, Nekrutenko, Taylor '
              'e Hovig reúnem dez regras práticas:</p><ol><li><b>Para cada resultado, registre como ele foi '
              'produzido</b>: passos, programas, versões e parâmetros, de preferência num fluxo '
              'executável.</li><li><b>Evite passos manuais</b> de manipulação dos dados, como editar à mão ou '
              'copiar e colar. Se forem inevitáveis, anote o que mudou.</li><li><b>Arquive as versões exatas</b> '
              'dos programas externos usados, ou ao menos registre nome e versão.</li><li><b>Ponha todos os scripts '
              'sob controle de versão</b>, como o Git.</li><li><b>Guarde os resultados intermediários</b>, de '
              'preferência em formatos padronizados.</li><li><b>Em análises com aleatoriedade, anote as '
              'sementes.</b></li><li><b>Guarde os dados brutos por trás de cada gráfico</b>, para redesenhá-lo sem '
              'rodar tudo de novo.</li><li><b>Gere saídas em camadas</b>, do resumo ao detalhe.</li><li><b>Ligue '
              'cada afirmação do texto</b> ao resultado que a sustenta.</li><li><b>Dê acesso público</b> a scripts, '
              'execuções e resultados.</li></ol>'
              + '<p><b>Sementes no NumPy.</b> A documentação explica que geradores aleatórios são sequências '
              'determinísticas: com a mesma semente, produzem os mesmos números. Sem semente, '
              '<code>default_rng()</code> pega entropia do sistema operacional, e o resultado muda a cada execução. '
              'A recomendação atual é usar o <code>Generator</code> criado por '
              '<code>np.random.default_rng(semente)</code>. A API antiga (<code>np.random.seed</code> e '
              '<code>RandomState</code>) continua mantida, e sementes antigas continuam reproduzindo os mesmos '
              'resultados.</p>'
              + py('import numpy as np\nrng = np.random.default_rng(42)   # mesma semente → mesmos números\nprint(rng.integers(low=0, high=10, size=5))')
              + '<p>Repare que o exercício faz o mesmo com o módulo <code>random</code>: um '
              '<code>random.Random(semente)</code> próprio, em vez de mexer no gerador global, deixa a função '
              'reproduzível sem afetar o resto do programa.</p>'
              + '<p><i>Fontes: <a '
              'href="https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003285" '
              'target="_blank" rel="noopener">Sandve, Nekrutenko, Taylor e Hovig, “Ten Simple Rules for '
              'Reproducible Computational Research”, <i>PLOS Computational Biology</i> 9(10), 2013</a> e <a '
              'href="https://numpy.org/doc/stable/reference/random/index.html" target="_blank" '
              'rel="noopener">NumPy, “Random sampling” (seção “Quick start”)</a>.</i></p>',
              rot='Teoria · PLOS Computational Biology e documentação do NumPy'),
        passos("O checklist da reprodutibilidade", [
            ("Fixe sementes: <code>random.seed(42)</code>, <code>np.random.seed(42)</code>, <code>random_state=42</code>.", "Todo sorteio passa a ser repetível."),
            ("Registre as versões: <code>requirements.txt</code> com versões fixas.", "Outra versão de uma biblioteca pode mudar o resultado."),
            ("Dados com origem clara: URL, data da coleta, ou uma cópia versionada.", "Ninguém deve depender do “arquivo que estava no meu desktop”."),
            ("Notebook linear: reinicie e execute tudo.", "Sem estados escondidos."),
            ("Funções reutilizadas vão para arquivos <code>.py</code>.", "O notebook conta a história; o código pesado mora em módulos."),
        ]),
        cod("Sementes fixas", "A função <code>experimento</code> embaralha os dados e devolve os 3 primeiros. Faça-a ser reproduzível: com a mesma semente, o resultado deve ser sempre o mesmo.",
            '''
import random

def experimento(dados, semente=42):
    dados = dados[:]
    random.shuffle(dados)
    return dados[:3]

print(experimento(list(range(10))), experimento(list(range(10))))
''',
            [("Mesma semente, mesmo resultado", "assert experimento(list(range(10))) == experimento(list(range(10)))"),
             ("Semente diferente, resultado diferente", "assert experimento(list(range(50)), 1) != experimento(list(range(50)), 2)")],
            '''
import random

def experimento(dados, semente=42):
    rng = random.Random(semente)
    dados = dados[:]
    rng.shuffle(dados)
    return dados[:3]

print(experimento(list(range(10))), experimento(list(range(10))))
''', ["Crie um gerador próprio: <code>rng = random.Random(semente)</code> e use <code>rng.shuffle</code>."], exp="<p>Um gerador próprio (<code>random.Random</code> ou <code>np.random.default_rng</code>) é melhor que a semente global: nada fora da função interfere.</p>"),
        erros([
            ("Fixar a semente só no começo e depois chamar bibliotecas que têm a própria aleatoriedade.", "Passe <code>random_state</code> a cada função do scikit-learn e fixe a semente do PyTorch."),
            ("<code>pip install pandas</code> sem versão.", "Daqui a um ano é outra versão. Fixe: <code>pandas==2.2.3</code>."),
            ("Resultado reportado de uma execução sortuda.", "Rode com várias sementes e reporte média e desvio."),
        ]),
        ponte("Reprodutibilidade em IA",
              "<p>Em deep learning, mesmo com sementes fixas, algumas operações na GPU não são determinísticas. Por isso artigos sérios reportam a média de várias execuções. E ferramentas como MLflow (Fase 6) registram automaticamente parâmetros, versões e resultados de cada experimento.</p>"),
        quiz([
            ("Por que fixar sementes?", ["Para o código rodar mais rápido.", "Para os sorteios serem repetíveis.", "Para usar menos memória."], 1, "Mesmo experimento, mesmo resultado."),
            ("O que deve ir no <code>requirements.txt</code>?", ["Só os nomes das bibliotecas.", "Nomes com versões fixas.", "O código do notebook."], 1, "Versões mudam comportamentos."),
            ("Como reportar um resultado de forma honesta?", ["A melhor execução.", "Média e variação de várias execuções.", "A primeira execução."], 1, "Evita resultados de sorte."),
        ]),
    ],
    ["Fixe sementes em todas as fontes de aleatoriedade.", "Versões fixas e dados com origem clara.", "Notebook linear, que roda de cima a baixo."],
    "Storytelling com dados: transformar análise em decisão.",
    livro=("PDSH:01.00-ipython-beyond-normal-python", "Capítulo 1, seções sobre histórico e comandos mágicos", "Que ferramentas o IPython oferece para registrar o que foi executado?"))

AULAS["Storytelling com dados"] = aula(
    25,
    "Uma análise brilhante que ninguém entende não muda nada. A última etapa do trabalho com dados é a mais subestimada: contar o que você descobriu de forma que alguém <b>tome uma decisão</b> por causa disso.",
    ["estruturar uma apresentação em contexto, descoberta e ação;", "escrever títulos que dizem a conclusão;", "tirar do gráfico tudo que não ajuda."],
    ["Visualização (Matplotlib, Seaborn, Plotly) e EDA."],
    [
        chute("Qual título de gráfico é melhor para uma reunião?", ["“Vendas por mês (2025)”", "“As vendas caíram 18% desde que o frete subiu em março”", "“Gráfico 3”"], 1,
              ["Descreve o gráfico, mas obriga o leitor a descobrir a conclusão sozinho.", "Isso! O título já diz a mensagem. O gráfico vira a prova.", "Não diz nada."],
              "Título descritivo diz <b>o que é</b>; título de conclusão diz <b>o que importa</b>."),
        texto('Mensagem, título e limpeza',
              '<p>O guia de gráficos do Government Analysis Function, a rede de analistas do governo britânico, '
              'começa pela <b>mensagem</b>. Antes de escolher o gráfico, imagine que você descreve o que ele mostra '
              'por telefone: o que diria? Se você não consegue escrever a mensagem do gráfico em poucas frases, '
              'repense a escolha. Pergunte-se se dá para simplificar, se dá para dividir de outro jeito, e se você '
              'não está tentando passar mensagens demais num gráfico só.</p>'
              + '<p><b>Dois títulos.</b> Todo gráfico precisa de título, e a boa prática são dois. O primeiro é um '
              '<b>título-manchete</b>, que diz a mensagem principal (o exemplo do guia é “Aumento no número de '
              'pessoas morando sozinhas”). O segundo é um <b>subtítulo formal</b>, que diz qual é o dado, onde e '
              'quando (“Número de pessoas em domicílios de uma pessoa, Inglaterra, 1991 a 2021”). É a mesma ideia '
              'do exercício: o título afirma a conclusão, e o leitor não precisa descobri-la.</p>'
              + '<p><b>Tirar o que não ajuda.</b> O guia lista o que evitar: fundos sombreados, bordas '
              'desnecessárias, caixas em volta da legenda, padrões e texturas, sombras, formas 3D, marcadores '
              'desnecessários em gráficos de linha e linhas de grade grossas ou escuras. Para as linhas de grade, o '
              'conselho é usar no máximo umas dez, em cinza-claro.</p>'
              + '<p><b>Escolher o gráfico certo.</b> Barras servem para comparar categorias e rankings, e, para nomes '
              'longos, barras horizontais. Em barras, <b>não quebre o eixo</b> (não comece fora do zero): isso '
              'distorce a proporção entre elas. Se o zero esconde a história, troque de gráfico; o guia sugere o '
              'gráfico de pontos de Cleveland. Com mais de uma série temporal, use linhas, não barras. Pizza, no '
              'máximo com cinco categorias; barras empilhadas, idealmente com até quatro. E todo gráfico precisa de '
              'um texto alternativo ou de uma tabela com os dados, para quem não consegue vê-lo.</p>'
              + '<p><i>Fonte: <a '
              'href="https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/" '
              'target="_blank" rel="noopener">Government Analysis Function (Reino Unido), “Data visualisation: '
              'charts”, 2022 (seções “Choosing the right chart”, “What to supply with charts”, “Formatting charts” '
              'e “Bar charts”)</a>.</i></p>',
              rot='Teoria · guia de visualização do Government Analysis Function'),
        passos("A estrutura em três atos", [
            ("<b>Contexto</b>: qual era a pergunta e por que ela importa.", "Uma ou duas frases. Sem jargão."),
            ("<b>Descoberta</b>: a resposta, com um ou dois gráficos.", "Só o que sustenta a mensagem. O resto vai para o anexo."),
            ("<b>Ação</b>: o que você recomenda e qual o impacto esperado.", "“Sugiro X; esperamos Y.”"),
        ], fim="Teste: se alguém ler só os títulos dos slides, entende a história inteira?"),
        tabela("Limpando um gráfico", ["Tire", "Mantenha"], [
            ["Grades pesadas e bordas", "Os dados e a comparação principal"],
            ["Cores para tudo", "Uma cor de destaque para o que importa; cinza no resto"],
            ["Legenda distante", "Rótulos diretamente nas linhas"],
            ["3D, sombras e pizza", "Barras e linhas simples"],
        ], rot="Menos é mais"),
        cod("Título de conclusão", "Escreva a função que gera um título de conclusão a partir de dois valores: <b>As vendas caíram 18% em março</b> ou <b>As vendas subiram 5% em março</b> (porcentagem arredondada, sem casas decimais).",
            '''
def titulo(antes, depois, mes):
    return ""

print(titulo(1000, 820, "março"))
''',
            [("Queda", "assert titulo(1000, 820, 'março') == 'As vendas caíram 18% em março', f'deu {titulo(1000, 820, \"março\")!r}'"), ("Alta", "assert titulo(200, 210, 'abril') == 'As vendas subiram 5% em abril'")],
            '''
def titulo(antes, depois, mes):
    variacao = (depois - antes) / antes * 100
    verbo = "subiram" if variacao >= 0 else "caíram"
    return f"As vendas {verbo} {abs(round(variacao))}% em {mes}"

print(titulo(1000, 820, "março"))
''', ["Variação percentual: <code>(depois - antes) / antes * 100</code>.", "Escolha o verbo pelo sinal e use <code>abs</code>."]),
        erros([
            ("Mostrar o processo em vez do resultado.", "A audiência quer a conclusão. O passo a passo vai para o apêndice."),
            ("Vinte gráficos numa apresentação de dez minutos.", "Três gráficos bem escolhidos convencem mais."),
            ("Esconder a incerteza.", "Diga o tamanho da amostra e as limitações. Credibilidade vale mais que certeza falsa."),
        ]),
        ponte("Contar a história de um modelo",
              "<p>“Nosso modelo tem F1 de 0,87” não convence ninguém de negócio. “O modelo identifica 9 em cada 10 fraudes, e cada fraude evitada economiza 400 reais” convence. Traduzir métricas em impacto é uma das habilidades mais valorizadas em quem trabalha com IA.</p>"),
        quiz([
            ("O que deve dizer o título de um gráfico numa apresentação?", ["O nome das variáveis.", "A conclusão principal.", "A fonte dos dados."], 1, "O gráfico é a prova da frase."),
            ("Qual é o último ato de uma boa apresentação de dados?", ["Os detalhes técnicos.", "A recomendação de ação.", "O agradecimento."], 1, "Dados existem para decisões."),
            ("Como destacar a informação principal num gráfico?", ["Usar muitas cores.", "Uma cor de destaque e o resto em cinza.", "Fazer em 3D."], 1, "Contraste guia o olhar."),
        ]),
    ],
    ["Contexto, descoberta e ação.", "Títulos que dizem a conclusão.", "Tire do gráfico o que não sustenta a mensagem."],
    "Dashboards com Streamlit: análises que as pessoas usam.",
    livro=("MLCC:", "Google Machine Learning Crash Course, introdução", "Como o curso apresenta resultados de modelos de forma visual?"))

AULAS["Dashboards com Streamlit"] = aula(
    35,
    "Seu notebook tem a análise perfeita, mas o gerente não vai abrir um notebook. Com Streamlit, o mesmo código Python vira um site interativo, com filtros e gráficos, em poucas dezenas de linhas e sem HTML.",
    ["montar uma página com <code>st.title</code>, <code>st.write</code> e gráficos;", "criar filtros com <code>st.selectbox</code> e <code>st.slider</code>;", "usar cache e publicar o app."],
    ["Pandas, Plotly e funções."],
    [
        chute("Num app Streamlit, o usuário mexe num slider. O que acontece?", ["Só o gráfico ligado ao slider é atualizado.", "O script inteiro roda de novo, de cima a baixo, com o novo valor.", "Nada, até apertar um botão."], 1,
              ["Essa é a intuição natural, mas não é o modelo do Streamlit.", "Isso! A cada interação o script roda de novo. Por isso o cache (<code>@st.cache_data</code>) é essencial para não recarregar os dados toda vez.", "Widgets disparam a reexecução imediatamente."],
              "Modelo mental: o script é a página; cada interação redesenha tudo."),
        texto('O script que roda de novo a cada clique',
              '<p><b>O fluxo de dados.</b> Um app Streamlit é um script Python comum, iniciado com <code>streamlit '
              'run seu_app.py</code>. A regra que explica todo o resto: sempre que o código-fonte muda ou o usuário '
              'mexe num widget, o Streamlit <b>roda o script inteiro de novo, de cima a baixo</b>. Por isso a '
              "documentação diz para tratar widgets como variáveis: em <code>x = st.slider('x')</code>, a cada "
              'execução <code>x</code> recebe o valor atual do controle. Widgets com <code>key</code> também ficam '
              'guardados em <code>st.session_state</code>. Para organizar a tela, <code>st.sidebar</code> põe '
              'elementos na barra lateral, e <code>st.columns</code> e <code>st.expander</code> dividem o '
              'espaço.</p>'
              + '<p><b>Por que o cache existe.</b> Sem cache, cada reexecução traz dois problemas: funções demoradas '
              'rodam de novo, e objetos são recriados toda vez. O Streamlit tem dois decoradores. '
              '<code>@st.cache_data</code> é para funções que <b>devolvem dados</b> (DataFrames, arrays, textos, '
              'números): o valor é serializado, e cada sessão recebe uma cópia. <code>@st.cache_resource</code> é '
              'para <b>recursos globais</b>, como modelos de ML e conexões de banco: o objeto não é copiado, é '
              'compartilhado por todos, e por isso precisa ser seguro para uso simultâneo. Um aviso da '
              'documentação: <code>st.cache_data</code> usa pickle, que pode executar código se os dados forem '
              'maliciosos, então só carregue dados em que você confia.</p>'
              + py('import pandas as pd\nimport streamlit as st\n\n@st.cache_data(ttl=3600)   # guarda o resultado por 1 hora\ndef carregar():\n    return pd.read_csv("dados.csv")')
              + '<p><b>Publicar.</b> O Streamlit Community Cloud é gratuito e se conecta a um repositório do GitHub. '
              'Ele copia o repositório e roda <code>streamlit run</code> a partir da raiz. O arquivo de entrada '
              'pode ficar em qualquer pasta, e as dependências vão num <code>requirements.txt</code> na raiz ou ao '
              'lado desse arquivo. A documentação pede três cuidados: não liste módulos embutidos como '
              '<code>math</code> ou <code>json</code> (o próprio Streamlit já vem instalado); use um único arquivo '
              'de dependências; e escreva os caminhos com barra normal, porque a invertida não funciona lá.</p>'
              + '<p><i>Fontes: <a href="https://docs.streamlit.io/get-started/fundamentals/main-concepts" '
              'target="_blank" rel="noopener">Streamlit, “Basic concepts of Streamlit”</a>, <a '
              'href="https://docs.streamlit.io/develop/concepts/architecture/caching" target="_blank" '
              'rel="noopener">“Caching overview”</a>, <a '
              'href="https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/file-organization" '
              'target="_blank" rel="noopener">“File organization for your Community Cloud app”</a> e <a '
              'href="https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies" '
              'target="_blank" rel="noopener">“App dependencies for your Community Cloud app”</a>.</i></p>',
              rot='Teoria · documentação do Streamlit'),
        nota("Peças do Streamlit", [
            ("<code>st.title</code>, <code>st.write</code>, <code>st.metric</code>", "conteúdo", "Título, texto/tabelas e cartões de indicador."),
            ("<code>st.selectbox</code>, <code>st.slider</code>, <code>st.multiselect</code>", "filtros", "Cada um devolve o valor escolhido."),
            ("<code>st.plotly_chart(fig)</code>, <code>st.dataframe(df)</code>", "gráficos e tabelas", "Interativos por padrão."),
            ("<code>@st.cache_data</code>", "cache", "Guarda o resultado da função; não recarrega os dados a cada clique."),
            ("<code>streamlit run app.py</code>", "rodar", "Abre no navegador. Para publicar: Streamlit Community Cloud."),
        ]),
        lab("Seu primeiro dashboard", '''
import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def carregar():
    return px.data.gapminder()

df = carregar()
st.title("Expectativa de vida no mundo")

continente = st.selectbox("Continente", sorted(df["continent"].unique()))
ano = st.slider("Ano", int(df.year.min()), int(df.year.max()), 2007, step=5)

filtro = df[(df.continent == continente) & (df.year == ano)]
st.metric("Expectativa média", f"{filtro.lifeExp.mean():.1f} anos")
st.plotly_chart(px.bar(filtro.sort_values("lifeExp"), x="lifeExp", y="country", orientation="h"))
''', corpo="<p>Salve como <code>app.py</code> e rode <code>streamlit run app.py</code> (depois de <code>pip install streamlit plotly</code>):</p>",
            exps=["Troque o <code>selectbox</code> por um <code>multiselect</code> de países.", "Publique no Streamlit Community Cloud a partir de um repositório no GitHub."]),
        cod("A lógica por trás do filtro", "Separe a lógica da interface: escreva <code>filtrar(df, continente, ano)</code> e <code>indicador(df)</code> (média de <code>vida</code> com 1 casa). O app só chamaria essas funções.",
            '''
import pandas as pd

df = pd.DataFrame({
    "pais": ["Brasil", "Chile", "Japão", "Índia"],
    "continente": ["América", "América", "Ásia", "Ásia"],
    "ano": [2007, 2007, 2007, 2002],
    "vida": [72.4, 78.6, 82.6, 62.9],
})

def filtrar(df, continente, ano):
    return df

def indicador(df):
    return 0

print(indicador(filtrar(df, "América", 2007)))
''',
            [("Filtra continente e ano", "assert filtrar(df, 'Ásia', 2007)['pais'].tolist() == ['Japão']"), ("Indicador com 1 casa", "assert indicador(filtrar(df, 'América', 2007)) == 75.5, f'deu {indicador(filtrar(df, \"América\", 2007))}'")],
            '''
import pandas as pd

df = pd.DataFrame({
    "pais": ["Brasil", "Chile", "Japão", "Índia"],
    "continente": ["América", "América", "Ásia", "Ásia"],
    "ano": [2007, 2007, 2007, 2002],
    "vida": [72.4, 78.6, 82.6, 62.9],
})

def filtrar(df, continente, ano):
    return df[(df["continente"] == continente) & (df["ano"] == ano)]

def indicador(df):
    return round(df["vida"].mean(), 1)

print(indicador(filtrar(df, "América", 2007)))
''', ["Combine as condições com <code>&amp;</code>.", "<code>round(df[\"vida\"].mean(), 1)</code>"], exp="<p>Funções puras assim podem ser testadas sem abrir o navegador.</p>"),
        erros([
            ("Carregar o dataset sem cache.", "Cada clique relê o arquivo. Use <code>@st.cache_data</code>."),
            ("Toda a lógica misturada com <code>st.</code>.", "Separe funções de dados (testáveis) da interface."),
            ("Publicar com a chave de API no código.", "Use <code>st.secrets</code>."),
        ]),
        ponte("Demos de IA",
              "<p>Streamlit (e o Gradio, Fase 6) é a forma mais rápida de transformar um modelo em algo que outras pessoas experimentam: um campo de texto, um botão “Classificar” e o resultado. Para portfólio, um link de demo vale mais do que mil linhas de README.</p>"),
        quiz([
            ("O que acontece num app Streamlit quando o usuário mexe num filtro?", ["Nada.", "O script roda de novo inteiro.", "Só aquela linha roda."], 1, "Por isso o cache é importante."),
            ("Para que serve <code>@st.cache_data</code>?", ["Salvar o app.", "Evitar recalcular funções caras a cada interação.", "Esconder dados."], 1, "Guarda resultados."),
            ("Qual comando roda o app?", ["<code>python app.py</code>", "<code>streamlit run app.py</code>", "<code>pip run app.py</code>"], 1, "Abre no navegador."),
        ]),
    ],
    ["Streamlit transforma um script Python num app web interativo.", "Cada interação reexecuta o script: use cache.", "Separe a lógica (testável) da interface."],
    "Fase 3: Machine Learning clássico, começando por supervisionado e não supervisionado.",
    livro=("MLCC:", "Google Machine Learning Crash Course, visão geral", "Que problemas o curso usa como exemplos práticos?"))
