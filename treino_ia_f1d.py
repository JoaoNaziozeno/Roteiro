# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 1 (Fundamentos de Python), parte 4: de "os e pathlib" ao "Projeto de linha de comando completo".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Nada aqui grava arquivo nem acessa a rede: caminhos são só montados (pathlib) e arquivos são io.StringIO.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# BeautifulSoup não vem com o Python: o treino dessa aula é de conceito, com o HTML e o código à mostra
SEM_CODIGO = {"Web scraping com BeautifulSoup"}

TREINO = {
    # ------------------------------------------------------------------ pathlib
    "os e pathlib": [
        {"k": "saida", "codigo": c('''
            from pathlib import Path
            p = Path("dados") / "vendas" / "jan.csv"
            print(p.as_posix())
         '''),
         "opcoes": ["dados/vendas/jan.csv", "dadosvendasjan.csv", "TypeError", "dados / vendas / jan.csv"],
         "correta": 0,
         "porques": ["", "A barra do Path junta os pedaços com o separador, e não grudados.", "O Path aceita a barra <code>/</code> para juntar caminhos.", "Os espaços em volta da barra são do código, e não do caminho."],
         "passos": ["<code>Path(\"dados\") / \"vendas\" / \"jan.csv\"</code> junta três pedaços.",
                    "<code>as_posix()</code> mostra o caminho com <code>/</code>.",
                    "Sai <code>dados/vendas/jan.csv</code>."],
         "x": "Com <code>Path</code>, a barra <code>/</code> junta pedaços de caminho. <code>as_posix()</code> mostra com <code>/</code> em qualquer sistema; no Windows, o <code>print(p)</code> usaria <code>\\</code>."},
        {"k": "saida", "codigo": c('''
            from pathlib import Path
            p = Path("modelos/bert_final.pt")
            print(p.name, p.stem, p.suffix)
         '''),
         "opcoes": ["bert_final.pt bert_final .pt", "modelos bert_final pt", "bert_final.pt .pt bert_final", "bert_final bert_final.pt .pt"],
         "correta": 0,
         "porques": ["", "<code>name</code> é o nome do arquivo, e não da pasta; e o suffix vem com o ponto.", "A ordem está trocada: stem é o nome sem extensão, e suffix é a extensão.", "A ordem está trocada: name é o nome completo, e stem é o nome sem a extensão."],
         "passos": ["<code>name</code>: o nome completo do arquivo, <code>bert_final.pt</code>.",
                    "<code>stem</code>: o nome sem a extensão, <code>bert_final</code>.",
                    "<code>suffix</code>: a extensão, com o ponto, <code>.pt</code>."],
         "x": "<code>name</code> é o nome completo do arquivo, <code>stem</code> é o nome sem a extensão e <code>suffix</code>, a extensão (com o ponto)."},
        {"k": "saida", "codigo": c('''
            from pathlib import PurePosixPath
            p = PurePosixPath("projeto/dados/brutos/clientes.csv")
            print(p.parent)
            print(p.parent.parent.name)
         '''),
         "opcoes": ["projeto/dados/brutos\ndados", "projeto/dados/brutos\nbrutos", "brutos\nprojeto", "clientes.csv\nbrutos"],
         "correta": 0,
         "porques": ["", "<code>parent.parent</code> sobe dois níveis: de brutos para dados.", "<code>parent</code> é o caminho inteiro da pasta, e não só o nome dela.", "<code>parent</code> já sobe um nível: tira o nome do arquivo."],
         "passos": ["<code>p.parent</code> tira o arquivo: <code>projeto/dados/brutos</code>.",
                    "<code>p.parent.parent</code> sobe mais um: <code>projeto/dados</code>.",
                    "O <code>.name</code> dele é <code>dados</code>."],
         "x": "<code>parent</code> sobe um nível (a pasta do arquivo); <code>parent.parent</code> sobe dois. <code>PurePosixPath</code> só monta caminhos com <code>/</code>, sem tocar no disco."},
        {"k": "saida", "codigo": c('''
            from pathlib import Path
            p = Path("relatorio.csv")
            print(p.with_suffix(".parquet").name)
         '''),
         "opcoes": ["relatorio.parquet", "relatorio.csv.parquet", ".parquet", "relatorio"],
         "correta": 0,
         "porques": ["", "<code>with_suffix</code> troca a extensão, e não acrescenta outra.", "O <code>.name</code> mostra o nome inteiro, e não só a extensão.", "O nome continua com a extensão nova; sem ela seria o stem."],
         "passos": ["<code>with_suffix(\".parquet\")</code> troca a extensão <code>.csv</code>.",
                    "O caminho novo é <code>relatorio.parquet</code>.",
                    "<code>.name</code> mostra <code>relatorio.parquet</code>."],
         "x": "<code>with_suffix</code> troca a extensão, ótimo para gerar o nome da saída a partir do arquivo de entrada."},
        {"k": "saida", "codigo": c('''
            import os
            chave = os.environ.get("MINHA_CHAVE_DE_TESTE_XYZ", "não configurada")
            print(chave)
         '''),
         "opcoes": ["não configurada", "None", "KeyError", "MINHA_CHAVE_DE_TESTE_XYZ"],
         "correta": 0,
         "porques": ["", "Sem a variável, o <code>get</code> devolve o padrão passado, e não None.", "O <code>get</code> não levanta erro: devolve o padrão.", "Esse é o nome da variável, e não o valor dela."],
         "passos": ["<code>os.environ.get(nome, padrão)</code> procura a variável de ambiente.",
                    "Essa variável não existe no computador.",
                    "Então vem o padrão: <code>não configurada</code>."],
         "x": "<code>os.environ.get</code> lê uma variável de ambiente e devolve o padrão se ela não existir. É assim que se lê uma chave de API sem escrevê-la no código."},
        {"k": "lacuna", "pergunta": "Complete para montar o caminho do arquivo dentro da pasta.",
         "codigo": c('''
            from pathlib import Path
            pasta = Path("dados")
            arquivo = pasta ____ "notas.txt"
            print(arquivo.as_posix())
         '''),
         "opcoes": ["/", "+", "\\", "&"], "correta": 0, "saida": "dados/notas.txt",
         "porques": ["", "Path não se soma com texto: TypeError.", "A barra invertida sozinha, no meio do código, é SyntaxError.", "<code>&amp;</code> não junta caminhos: TypeError."],
         "passos": ["O Path usa o operador <code>/</code> para juntar pedaços.",
                    "<code>pasta / \"notas.txt\"</code> é o caminho <code>dados/notas.txt</code>.",
                    "<code>as_posix()</code> mostra <code>dados/notas.txt</code>."],
         "x": "O operador <code>/</code> é o jeito do <code>Path</code> de juntar caminhos, e ele usa o separador certo de cada sistema. <code>+</code> dá <code>TypeError</code>."},
        {"k": "lacuna", "pergunta": "Complete para ficar só com os arquivos CSV.",
         "codigo": c('''
            from pathlib import Path
            arquivos = [Path("a.csv"), Path("b.json"), Path("c.csv")]
            csvs = [p.name for p in arquivos if p.____ == ".csv"]
            print(csvs)
         '''),
         "opcoes": ["suffix", "stem", "name", "parent"], "correta": 0, "saida": "['a.csv', 'c.csv']",
         "porques": ["", "<code>stem</code> é o nome sem a extensão (a, b, c): nunca é .csv.", "<code>name</code> é o nome completo, como a.csv: nunca é só .csv.", "<code>parent</code> é a pasta, e não a extensão."],
         "passos": ["<code>suffix</code> é a extensão: .csv, .json e .csv.",
                    "O if mantém só os que têm <code>.csv</code>: a e c.",
                    "Sai <code>['a.csv', 'c.csv']</code>."],
         "x": "<code>suffix</code> é a extensão. Numa pasta de verdade, <code>Path(\"dados\").glob(\"*.csv\")</code> faz essa busca de uma vez."},
        {"k": "erro", "codigo": c('''
            from pathlib import Path
            base = Path("saida")
            destino = base + "/modelo.pt"
            print(destino.as_posix())
         '''),
         "linha": 3, "correcao": 'destino = base / "modelo.pt"', "saida": "saida/modelo.pt",
         "passos": ["Na linha 3, o código soma um Path com um texto.",
                    "Path não aceita <code>+</code>: <code>TypeError</code>.",
                    "Com <code>base / \"modelo.pt\"</code>, sai <code>saida/modelo.pt</code>."],
         "x": "<code>Path</code> não se soma com texto: <code>TypeError</code>. Use o operador <code>/</code>, que monta o caminho do jeito certo."},
        {"k": "erro", "codigo": c('''
            import os
            token = os.environ["TOKEN_INEXISTENTE_DO_TREINO"]
            print(token or "sem token")
         '''),
         "linha": 2, "correcao": 'token = os.environ.get("TOKEN_INEXISTENTE_DO_TREINO", "")', "saida": "sem token",
         "passos": ["Na linha 2, a variável é lida com colchetes.",
                    "Ela não existe, e os colchetes dão <code>KeyError</code>.",
                    "Com <code>.get(..., \"\")</code>, vem o texto vazio, e o <code>or</code> mostra <code>sem token</code>."],
         "x": "Com colchetes, uma variável de ambiente ausente dá <code>KeyError</code>. <code>.get</code> com um padrão deixa o programa decidir o que fazer."},
        {"k": "conceito", "pergunta": "Por que usar <code>Path</code> em vez de montar caminhos juntando textos com barras?",
         "opcoes": ["O <code>Path</code> monta o caminho certo em qualquer sistema (o Windows usa <code>\\</code>; Linux e macOS, <code>/</code>) e já traz nome, extensão e pasta prontos", "Porque textos não podem ter barras", "Porque o <code>Path</code> cria o arquivo automaticamente", "Não há diferença"],
         "correta": 0,
         "porques": ["", "Textos podem ter barras; o problema é que o separador muda de sistema para sistema.", "O Path só monta o caminho; quem cria o arquivo é o open ou o write_text.", "Há diferença: o Path acerta o separador e traz nome, extensão e pasta prontos."],
         "passos": [r"O Windows separa pastas com <code>\</code>; Linux e macOS, com <code>/</code>.",
                    "Juntando textos, você precisa escolher um, e o código quebra no outro.",
                    "O Path escolhe sozinho e ainda dá <code>.name</code>, <code>.suffix</code>, <code>.parent</code>…"],
         "x": "Código com <code>\"dados\\\\\" + nome</code> quebra quando roda no Linux de um servidor. Com <code>Path(\"dados\") / nome</code>, funciona nos dois."},
    ],

    # ------------------------------------------------------------------ json e csv
    "json e csv": [
        {"k": "saida", "codigo": c('''
            import json
            d = json.loads('{"nome": "Ana", "notas": [8, 9]}')
            print(type(d).__name__, type(d["notas"]).__name__)
         '''),
         "opcoes": ["dict list", "str list", "json list", "dict tuple"],
         "correta": 0,
         "porques": ["", "O <code>loads</code> já converte o texto: o resultado não é mais str.", "Não existe o tipo json no Python: o objeto vira dict.", "Lista JSON vira list, e não tuple."],
         "passos": ["<code>json.loads</code> lê o texto JSON.",
                    "O objeto <code>{...}</code> vira <code>dict</code>.",
                    "A lista <code>[8, 9]</code> vira <code>list</code>: sai <code>dict list</code>."],
         "x": "<code>json.loads</code> converte: objeto JSON vira <code>dict</code> e lista JSON vira <code>list</code>."},
        {"k": "saida", "codigo": c('''
            import json
            print(json.dumps({"ativo": True, "nota": None}))
         '''),
         "opcoes": ['{"ativo": true, "nota": null}', "{'ativo': True, 'nota': None}", '{"ativo": True, "nota": None}', '{"ativo": "true", "nota": ""}'],
         "correta": 0,
         "porques": ["", "Esse é o print do dicionário Python; o dumps gera JSON, com aspas duplas.", "No JSON, os nomes são true e null, em minúsculas.", "true e null são valores do JSON, sem aspas: não viram textos."],
         "passos": ["<code>json.dumps</code> transforma o dicionário em texto JSON.",
                    "<code>True</code> vira <code>true</code>, e <code>None</code> vira <code>null</code>.",
                    "As aspas ficam duplas: <code>{\"ativo\": true, \"nota\": null}</code>."],
         "x": "No JSON, <code>True</code> vira <code>true</code>, <code>None</code> vira <code>null</code> e as aspas são sempre duplas. É esse texto que outros sistemas entendem."},
        {"k": "saida", "codigo": c('''
            import json
            print(json.dumps({"cidade": "São Paulo"}))
            print(json.dumps({"cidade": "São Paulo"}, ensure_ascii=False))
         '''),
         "opcoes": ['{"cidade": "S\\u00e3o Paulo"}\n{"cidade": "São Paulo"}', '{"cidade": "São Paulo"}\n{"cidade": "São Paulo"}', '{"cidade": "S\\u00e3o Paulo"}\n{"cidade": "S\\u00e3o Paulo"}', '{"cidade": "Sao Paulo"}\n{"cidade": "São Paulo"}'],
         "correta": 0,
         "porques": ["", "Por padrão, o dumps troca o ã por um código: a primeira linha não sai legível.", "<code>ensure_ascii=False</code> mantém o ã: a segunda linha sai legível.", "O dumps não tira o acento: troca o ã por um código."],
         "passos": ["1º print: por padrão, o ã vira o código <code>ã</code>.",
                    "2º print: com <code>ensure_ascii=False</code>, o ã é mantido.",
                    "Sai <code>São Paulo</code> e depois <code>São Paulo</code>."],
         "x": "Por padrão, o <code>dumps</code> troca acentos por códigos (<code>\\u00e3</code> é o ã). Com <code>ensure_ascii=False</code>, o texto fica legível."},
        {"k": "saida", "pergunta": "<code>io.StringIO</code> faz o papel de um arquivo CSV aberto. O que aparece?",
         "codigo": c('''
            import csv, io
            texto = io.StringIO("produto,qtd\\ncaneta,3\\nlápis,5\\n")
            total = 0
            for linha in csv.DictReader(texto):
                total += int(linha["qtd"])
            print(total)
         '''),
         "opcoes": ["8", "35", "TypeError", "2"],
         "correta": 0,
         "porques": ["", "Sem o int(), os textos seriam juntados; com ele, 3 + 5 = 8.", "O int() converte cada quantidade: a soma funciona.", "2 é o número de linhas de dados; o programa soma as quantidades."],
         "passos": ["O DictReader usa a 1ª linha como cabeçalho: produto e qtd.",
                    "Cada linha vira um dicionário: qtd \"3\" e qtd \"5\".",
                    "<code>int()</code> converte, e o total é 3 + 5 = <code>8</code>."],
         "x": "<code>DictReader</code> usa a primeira linha como cabeçalho e entrega cada linha como dicionário: <code>linha[\"qtd\"]</code>. O <code>int()</code> converte o texto para somar."},
        {"k": "saida", "codigo": c('''
            import csv, io
            texto = io.StringIO("nome,idade\\nAna,30\\n")
            for linha in csv.DictReader(texto):
                print(linha["idade"] + "1")
         '''),
         "opcoes": ["301", "31", "TypeError", "30"],
         "correta": 0,
         "porques": ["", "O CSV entrega textos: <code>\"30\" + \"1\"</code> junta, e não soma.", "Somar dois textos é permitido: eles são juntados.", "O <code>+ \"1\"</code> acrescenta o 1 no final."],
         "passos": ["No CSV, tudo é texto: <code>linha[\"idade\"]</code> é <code>\"30\"</code>.",
                    "<code>\"30\" + \"1\"</code> junta os textos.",
                    "Sai <code>301</code>."],
         "x": "No CSV tudo é texto: <code>\"30\" + \"1\"</code> junta os dois. Converta os números com <code>int()</code> ou <code>float()</code> antes de fazer contas."},
        {"k": "lacuna", "pergunta": "Complete para gravar o JSON identado, uma chave por linha.",
         "codigo": c('''
            import json
            dados = {"a": 1}
            print(json.dumps(dados, ____=2))
         '''),
         "opcoes": ["indent", "espaco", "sort_keys", "width"], "correta": 0, "saida": '{\n  "a": 1\n}',
         "porques": ["", "<code>dumps</code> não tem o argumento espaco: TypeError.", "<code>sort_keys</code> ordena as chaves, mas não quebra as linhas: sai <code>{\"a\": 1}</code>.", "<code>dumps</code> não tem o argumento width: TypeError."],
         "passos": ["<code>indent=2</code> põe cada chave numa linha, recuada 2 espaços.",
                    "O <code>{</code> fica sozinho na 1ª linha, e o <code>\"a\": 1</code> na 2ª.",
                    "O <code>}</code> fecha na 3ª linha."],
         "x": "<code>indent=2</code> quebra as linhas e recua 2 espaços por nível. Fica bem mais fácil de ler e de comparar no Git."},
        {"k": "lacuna", "pergunta": "Complete para gravar o cabeçalho do CSV.",
         "codigo": c('''
            import csv, io
            saida = io.StringIO()
            escritor = csv.writer(saida)
            escritor.____(["nome", "nota"])
            escritor.writerow(["Ana", 9])
            print(saida.getvalue().strip())
         '''),
         "opcoes": ["writerow", "write", "writerows", "append"], "correta": 0, "saida": "nome,nota\nAna,9",
         "porques": ["", "O escritor de CSV não tem <code>write</code>: AttributeError.", "<code>writerows</code> espera várias linhas: cada texto vira uma linha, letra por letra (<code>n,o,m,e</code>).", "O escritor não é uma lista: não tem append (AttributeError)."],
         "passos": ["<code>writerow</code> grava uma linha a partir de uma lista.",
                    "<code>[\"nome\", \"nota\"]</code> vira <code>nome,nota</code>.",
                    "Depois vem <code>Ana,9</code>."],
         "x": "<code>writerow</code> grava uma linha a partir de uma lista e coloca as vírgulas (e as aspas, quando precisa). <code>writerows</code> grava várias de uma vez."},
        {"k": "erro", "codigo": c('''
            import json
            texto = '{"x": 10}'
            dados = json.load(texto)
            print(dados["x"])
         '''),
         "linha": 3, "correcao": "dados = json.loads(texto)", "saida": "10",
         "passos": ["Na linha 3, <code>json.load</code> recebe um texto.",
                    "<code>load</code> espera um arquivo aberto e chama <code>.read()</code>: <code>AttributeError</code>.",
                    "Com <code>json.loads</code>, o texto é lido, e sai <code>10</code>."],
         "x": "<code>load</code> (sem s) lê de um arquivo aberto; para texto, é <code>loads</code>. Com o texto, <code>load</code> procura um <code>.read()</code> que não existe: <code>AttributeError</code>."},
        {"k": "erro", "codigo": c('''
            import json
            dados = json.loads("{'nome': 'Ana'}")
            print(dados["nome"])
         '''),
         "linha": 2, "correcao": "dados = json.loads('{\"nome\": \"Ana\"}')", "saida": "Ana",
         "passos": ["Na linha 2, o texto usa aspas simples.",
                    "O JSON só aceita aspas duplas: <code>JSONDecodeError</code>.",
                    "Com aspas duplas por dentro, sai <code>Ana</code>."],
         "x": "JSON só aceita aspas duplas: com aspas simples, <code>JSONDecodeError</code>. Isso parece um dicionário do Python, mas não é JSON válido."},
        {"k": "conceito", "pergunta": "Você vai guardar a resposta de uma API: uma lista de pedidos, cada um com uma lista de itens dentro. Qual formato?",
         "opcoes": ["JSON, que guarda estruturas aninhadas", "CSV, que é sempre melhor", "TXT, com um item por linha", "Tanto faz"],
         "correta": 0,
         "porques": ["", "CSV é plano: não guarda bem uma lista de itens dentro de cada pedido.", "Um item por linha perde a estrutura: qual item é de qual pedido?", "O formato importa: só o JSON guarda o aninhamento direto."],
         "passos": ["Cada pedido tem uma lista de itens dentro: são dados aninhados.",
                    "CSV só tem linhas e colunas, sem listas dentro.",
                    "JSON guarda objetos e listas dentro de listas: é o formato natural."],
         "x": "CSV é ótimo para tabelas planas (linhas e colunas). Para dados aninhados, como listas dentro de objetos, o JSON é o formato natural."},
    ],

    # ------------------------------------------------------------------ regex
    "Expressões regulares (re)": [
        {"k": "saida", "codigo": c('''
            import re
            print(re.findall(r"\\d+", "Pedido 42 com 3 itens e 15 reais"))
         '''),
         "opcoes": ["['42', '3', '15']", "[42, 3, 15]", "['4', '2', '3', '1', '5']", "42"],
         "correta": 0,
         "porques": ["", "O findall devolve textos, e não números.", "O <code>+</code> junta os dígitos seguidos: 42 sai inteiro.", "O findall devolve todas as ocorrências, numa lista."],
         "passos": [r"<code>\d+</code> casa um ou mais dígitos seguidos.",
                    "No texto, eles aparecem em 42, 3 e 15.",
                    "O findall devolve <code>['42', '3', '15']</code>, como textos."],
         "x": "<code>\\d+</code> casa um ou mais dígitos seguidos. <code>findall</code> devolve todas as ocorrências, sempre como texto."},
        {"k": "saida", "codigo": c('''
            import re
            m = re.search(r"(\\d{2})/(\\d{2})/(\\d{4})", "Prova em 25/11/2025, sala 3")
            print(m.group(2), m.group(3))
         '''),
         "opcoes": ["11 2025", "25 11", "25/11/2025", "2025 3"],
         "correta": 0,
         "porques": ["", "25 é o grupo 1; o print pede os grupos 2 e 3.", "Essa é a data inteira, o grupo 0.", "O 3 da sala não faz parte do padrão."],
         "passos": ["Cada par de parênteses captura um pedaço: dia, mês e ano.",
                    "group(1) = 25, group(2) = 11 e group(3) = 2025.",
                    "Sai <code>11 2025</code>."],
         "x": "Cada par de parênteses captura uma parte: grupo 1 é o dia, grupo 2 o mês, grupo 3 o ano. <code>group(0)</code> seria a data inteira."},
        {"k": "saida", "codigo": c('''
            import re
            print(re.sub(r"\\s+", " ", "muito    espaço   aqui"))
         '''),
         "opcoes": ["muito espaço aqui", "muito    espaço   aqui", "muitoespaçoaqui", "muito_espaço_aqui"],
         "correta": 0,
         "porques": ["", "O <code>re.sub</code> troca cada grupo de espaços: o texto muda.", "Cada grupo vira um espaço, e não some.", "A troca é por um espaço, e não por um sublinhado."],
         "passos": [r"<code>\s+</code> casa cada grupo de um ou mais espaços.",
                    "<code>re.sub</code> troca cada grupo por um espaço só.",
                    "Sai <code>muito espaço aqui</code>."],
         "x": "<code>\\s+</code> casa um ou mais espaços (e tabs e quebras de linha). <code>re.sub</code> troca cada ocorrência por um espaço só: limpeza clássica de texto."},
        {"k": "saida", "codigo": c('''
            import re
            m = re.search(r"\\d", "sem números")
            print(m)
         '''),
         "opcoes": ["None", "[]", "''", "AttributeError"],
         "correta": 0,
         "porques": ["", "O search devolve um Match ou None, e nunca uma lista.", "Sem achar nada, o search devolve None, e não um texto vazio.", "Só daria AttributeError chamando <code>m.group()</code>; o print do None funciona."],
         "passos": [r"<code>\d</code> procura um dígito.",
                    "O texto não tem nenhum dígito.",
                    "O search devolve <code>None</code>, e o print mostra <code>None</code>."],
         "x": "Quando não acha nada, <code>search</code> devolve <code>None</code>. Por isso, confira <code>if m:</code> antes de usar <code>m.group()</code>."},
        {"k": "saida", "codigo": c('''
            import re
            print(re.findall(r"a.c", "abc a.c axc"))
            print(re.findall(r"a\\.c", "abc a.c axc"))
         '''),
         "opcoes": ["['abc', 'a.c', 'axc']\n['a.c']", "['a.c']\n['a.c']", "['abc', 'a.c', 'axc']\n['abc', 'a.c', 'axc']", "['a.c']\n['abc', 'a.c', 'axc']"],
         "correta": 0,
         "porques": ["", "O ponto sem barra casa qualquer caractere: os três casam no 1º findall.", r"O <code>\.</code> casa só um ponto de verdade: no 2º, só a.c casa.", "Está invertido: o ponto solto casa tudo, e o escapado só o ponto."],
         "passos": ["Em <code>a.c</code>, o ponto casa qualquer caractere: abc, a.c e axc.",
                    r"Em <code>a\.c</code>, o ponto escapado só casa um ponto.",
                    "Sai a lista com os três e depois <code>['a.c']</code>."],
         "x": "Na regex, o ponto casa qualquer caractere. Para procurar um ponto de verdade (num e-mail, num valor), escape: <code>\\.</code>."},
        {"k": "lacuna", "pergunta": "Complete para listar todos os e-mails do texto.",
         "codigo": c('''
            import re
            texto = "Contato: ana@email.com e bia@site.org"
            print(re.____(r"\\w+@\\w+\\.\\w+", texto))
         '''),
         "opcoes": ["findall", "search", "match", "sub"], "correta": 0, "saida": "['ana@email.com', 'bia@site.org']",
         "porques": ["", "<code>search</code> acha só o primeiro e devolve um objeto Match, e não a lista.", "<code>match</code> só olha o começo do texto, que é Contato: None.", "<code>sub</code> precisa do texto de troca: TypeError."],
         "passos": ["<code>findall</code> devolve todas as ocorrências do padrão.",
                    "O padrão casa ana@email.com e bia@site.org.",
                    "Sai <code>['ana@email.com', 'bia@site.org']</code>."],
         "x": "<code>findall</code> lista todas; <code>search</code> acha só a primeira; <code>match</code> só olha o começo do texto."},
        {"k": "lacuna", "pergunta": "Complete para achar só os números com exatamente 3 dígitos.",
         "codigo": c('''
            import re
            print(re.findall(r"\\b\\d____\\b", "1 22 333 4444"))
         '''),
         "opcoes": ["{3}", "+", "{2}", "*"], "correta": 0, "saida": "['333']",
         "porques": ["", "<code>+</code> aceita qualquer quantidade de dígitos: pega os quatro números.", "<code>{2}</code> pega os números de exatamente 2 dígitos: 22.", "<code>*</code> aceita zero dígitos: casa até textos vazios entre as palavras."],
         "passos": [r"<code>{3}</code> repete o <code>\d</code> exatamente 3 vezes.",
                    r"Os <code>\b</code> exigem que o número comece e acabe ali.",
                    "Só o 333 tem exatamente 3 dígitos: <code>['333']</code>."],
         "x": "<code>{3}</code> repete exatamente 3 vezes. O <code>\\b</code> marca a fronteira da palavra, para não pegar um pedaço do 4444."},
        {"k": "erro", "pergunta": "O programa deveria achar a palavra \"casa\", mas mostra uma lista vazia. Em qual linha está o erro?",
         "codigo": c('''
            import re
            print(re.findall("\\bcasa\\b", "a casa azul"))
         '''),
         "linha": 2, "correcao": 'print(re.findall(r"\\bcasa\\b", "a casa azul"))', "saida": "['casa']",
         "passos": ["Na linha 2, o padrão não tem o <code>r</code> na frente.",
                    r"O Python troca <code>\b</code> pelo caractere backspace, e a regex não acha nada: <code>[]</code>.",
                    r"Com <code>r&quot;\bcasa\b&quot;</code>, sai <code>['casa']</code>."],
         "x": "Sem o <code>r</code>, o Python transforma <code>\\b</code> num caractere especial (backspace) antes de a regex ver. Escreva padrões sempre como <code>r\"...\"</code>."},
        {"k": "erro", "codigo": c('''
            import re
            m = re.search(r"(\\d+) reais", "Total: 150 Reais")
            print(m.group(1))
         '''),
         "linha": 2, "correcao": 'm = re.search(r"(\\d+) reais", "Total: 150 Reais", re.IGNORECASE)', "saida": "150",
         "passos": ["Na linha 2, o padrão procura \"reais\", minúsculo, e o texto tem \"Reais\".",
                    "O search devolve None, e <code>m.group(1)</code> dá <code>AttributeError</code>.",
                    "Com <code>re.IGNORECASE</code>, casa, e sai <code>150</code>."],
         "x": "Regex diferencia maiúsculas: \"reais\" não casa \"Reais\", o <code>search</code> devolve <code>None</code> e o <code>.group</code> dá <code>AttributeError</code>. <code>re.IGNORECASE</code> resolve."},
        {"k": "conceito", "pergunta": "O que o padrão <code>\\w+</code> casa?",
         "opcoes": ["Uma ou mais letras, dígitos ou <code>_</code> seguidos (uma \"palavra\")", "Um espaço em branco", "Exatamente uma letra", "Qualquer texto, inclusive vazio"],
         "correta": 0,
         "porques": ["", r"Espaço é <code>\s</code>; <code>\w</code> é letra, dígito ou _.", "O <code>+</code> pede uma ou mais, e não exatamente uma.", r"<code>\w+</code> exige pelo menos um caractere de palavra."],
         "passos": [r"<code>\w</code> casa uma letra, um dígito ou o <code>_</code>.",
                    "<code>+</code> quer dizer uma ou mais vezes seguidas.",
                    "Juntos, casam uma palavra inteira."],
         "x": "<code>\\w</code> é um caractere de palavra e <code>+</code> quer dizer \"um ou mais\". Os parentes: <code>\\d</code> dígito, <code>\\s</code> espaço."},
    ],

    # ------------------------------------------------------------------ BeautifulSoup
    "Web scraping com BeautifulSoup": [
        {"k": "conceito", "pergunta": "Com este HTML numa <code>sopa</code>, o que <code>sopa.find(\"li\").get_text()</code> devolve?",
         "codigo": c('''
            <ul>
              <li class="item">Café</li>
              <li class="item destaque">Pão</li>
            </ul>
         '''),
         "opcoes": ["<code>\"Café\"</code>, o texto do primeiro <code>li</code>", "<code>\"Pão\"</code>", "Uma lista com os dois textos", "<code>None</code>"],
         "correta": 0,
         "porques": ["", "Pão está no segundo li; o find devolve o primeiro.", "O find devolve um elemento só; a lista viria do find_all.", "Há um li no HTML: o find acha o primeiro."],
         "passos": ["<code>find(\"li\")</code> devolve o primeiro li que encontra.",
                    "O primeiro é o do Café.",
                    "<code>get_text()</code> devolve <code>\"Café\"</code>."],
         "x": "<code>find</code> devolve só o primeiro elemento que casa. Para todos, use <code>find_all</code> (ou <code>select</code>)."},
        {"k": "conceito", "pergunta": "No mesmo HTML, o que <code>sopa.find_all(\"li\")</code> devolve?",
         "codigo": c('''
            <ul>
              <li class="item">Café</li>
              <li class="item destaque">Pão</li>
            </ul>
         '''),
         "opcoes": ["Uma lista com os dois elementos <code>li</code>", "O texto \"Café Pão\"", "Só o primeiro <code>li</code>", "O <code>ul</code> inteiro"],
         "correta": 0,
         "porques": ["", "O find_all devolve os elementos, e não o texto juntado.", "Só o primeiro é o que o find devolve; o find_all devolve todos.", "Ele procura os li: o ul não entra no resultado."],
         "passos": ["<code>find_all(\"li\")</code> procura todos os li.",
                    "Há dois: Café e Pão.",
                    "O resultado é uma lista com os dois elementos."],
         "x": "Com a lista em mãos, você percorre com <code>for</code> e tira o texto de cada um: <code>[li.get_text() for li in sopa.find_all(\"li\")]</code>."},
        {"k": "conceito", "pergunta": "E <code>sopa.select(\"li.destaque\")</code>?",
         "codigo": c('''
            <ul>
              <li class="item">Café</li>
              <li class="item destaque">Pão</li>
            </ul>
         '''),
         "opcoes": ["Uma lista só com o <code>li</code> que tem a classe <code>destaque</code> (o Pão)", "Os dois <code>li</code>", "Um erro, porque o <code>li</code> tem duas classes", "Uma lista vazia"],
         "correta": 0,
         "porques": ["", "<code>.destaque</code> exige a classe destaque, que só o Pão tem.", "Um elemento pode ter várias classes: o seletor funciona.", "O li do Pão tem a classe destaque: a lista não fica vazia."],
         "passos": ["<code>li.destaque</code> quer dizer: li com a classe destaque.",
                    "O li do Pão tem as classes item e destaque.",
                    "O select devolve uma lista só com ele."],
         "x": "<code>select</code> usa seletores CSS: <code>li.destaque</code> quer dizer \"li com a classe destaque\". Um elemento pode ter várias classes."},
        {"k": "conceito", "pergunta": "O que <code>link[\"href\"]</code> devolve?",
         "codigo": c('''
            # HTML: <a href="/precos" class="menu">Preços</a>
            link = sopa.find("a")
            print(link["href"])
         '''),
         "opcoes": ["O endereço do link: <code>/precos</code>", "O texto do link: Preços", "A classe: menu", "O HTML inteiro do link"],
         "correta": 0,
         "porques": ["", "O texto visível sai com <code>get_text()</code>.", "A classe sairia com <code>link[\"class\"]</code>.", "O HTML inteiro é o próprio <code>link</code>."],
         "passos": ["<code>sopa.find(\"a\")</code> pega o link.",
                    "Os atributos de uma tag se leem como num dicionário.",
                    "<code>link[\"href\"]</code> é <code>/precos</code>."],
         "x": "Atributos de uma tag se leem como num dicionário: <code>tag[\"href\"]</code>. Já o texto visível sai com <code>tag.get_text()</code>."},
        {"k": "conceito", "pergunta": "O site que você quer raspar oferece uma API oficial com os mesmos dados. O que fazer?",
         "opcoes": ["Usar a API: é mais estável, mais rápida e combinada com o dono do site", "Raspar mesmo assim, porque é mais divertido", "Raspar e usar a API ao mesmo tempo", "Copiar os dados à mão"],
         "correta": 0,
         "porques": ["", "Raspar quebra quando o HTML muda, e sobrecarrega o site à toa.", "Usar os dois dobra o trabalho e a carga sobre o site.", "Copiar à mão é lento e cheio de erros."],
         "passos": ["A API foi feita para máquinas: é estável e documentada.",
                    "A raspagem depende do HTML, que pode mudar a qualquer dia.",
                    "Com a API disponível, ela é a escolha certa."],
         "x": "Raspagem é o último recurso: quebra quando o site muda o HTML. API primeiro, sempre que existir."},
        {"k": "conceito", "pergunta": "Para que serve o <code>time.sleep(1)</code> dentro do laço?",
         "codigo": c('''
            for pagina in range(1, 51):
                r = requests.get(f"https://site.com/lista?p={pagina}", timeout=10)
                salvar(r.text)
                time.sleep(1)
         '''),
         "opcoes": ["Para não sobrecarregar o site com dezenas de pedidos por segundo", "Para o programa ficar mais rápido", "Para o site carregar as imagens", "Para o Python não travar"],
         "correta": 0,
         "porques": ["", "O sleep deixa o programa mais lento, de propósito.", "O requests não carrega imagens; ele só baixa o HTML.", "O Python não trava com pedidos seguidos; o problema é a carga no site."],
         "passos": ["Sem pausa, o laço faria 50 pedidos em poucos segundos.",
                    "Isso pesa no site e pode fazer você ser bloqueado.",
                    "Com 1 segundo de pausa, os pedidos vêm num ritmo educado."],
         "x": "Raspe devagar: muitos pedidos em sequência parecem um ataque e podem derrubar o site (ou fazer você ser bloqueado)."},
        {"k": "conceito", "pergunta": "O que é o arquivo <code>robots.txt</code> de um site?",
         "opcoes": ["Onde o site diz quais páginas os robôs (raspadores) podem ou não visitar", "Um vírus para robôs", "A lista de usuários do site", "O código-fonte do site"],
         "correta": 0,
         "porques": ["", "É um texto comum, e não um programa.", "Ele não tem dados de usuários.", "Ele não tem o código do site; só regras para robôs."],
         "passos": ["Fica na raiz do site: <code>site.com/robots.txt</code>.",
                    "Diz quais páginas os robôs podem ou não visitar.",
                    "Respeitá-lo faz parte de raspar com responsabilidade."],
         "x": "Fica na raiz (<code>site.com/robots.txt</code>). Respeitá-lo, junto com os termos de uso e a privacidade das pessoas, faz parte de raspar com responsabilidade."},
        {"k": "conceito", "pergunta": "Este código funcionava ontem e hoje deu o erro abaixo. O que provavelmente aconteceu?",
         "codigo": c('''
            preco = sopa.select_one("span.preco").get_text()
            # AttributeError: 'NoneType' object has no attribute 'get_text'
         '''),
         "opcoes": ["O seletor não achou nenhum elemento: o site mudou o HTML (ou a classe)", "O Python foi atualizado", "A internet caiu", "O preço ficou grande demais"],
         "correta": 0,
         "porques": ["", "Atualizar o Python não muda o que o seletor acha.", "Sem internet, o erro viria no requests, e não no select_one.", "O tamanho do preço não muda o seletor."],
         "passos": ["O erro diz que <code>select_one</code> devolveu None.",
                    "Isso acontece quando nenhum elemento casa com <code>span.preco</code>.",
                    "O mais provável é que o site tenha mudado o HTML ou a classe."],
         "x": "<code>select_one</code> devolve <code>None</code> quando não acha nada. Confira antes de usar (<code>if el:</code>) e espere que o HTML mude de vez em quando."},
        {"k": "conceito", "pergunta": "O que o <code>strip=True</code> faz em <code>tag.get_text(strip=True)</code>?",
         "opcoes": ["Tira os espaços e as quebras de linha das pontas do texto", "Apaga as tags de dentro", "Deixa o texto em minúsculas", "Remove os acentos"],
         "correta": 0,
         "porques": ["", "<code>get_text()</code> já tira as tags; o strip mexe só nos espaços.", "Para minúsculas, use <code>.lower()</code>.", "Os acentos continuam no texto."],
         "passos": ["O texto do HTML vem com espaços e quebras de linha em volta.",
                    "<code>strip=True</code> tira esses espaços das pontas.",
                    "Sobra só o conteúdo."],
         "x": "O HTML costuma vir cheio de espaços e quebras de linha em volta do texto. <code>strip=True</code> devolve só o conteúdo."},
        {"k": "conceito", "pergunta": "No seletor <code>div.card &gt; h2</code>, o que o <code>&gt;</code> indica?",
         "opcoes": ["Um <code>h2</code> que é filho direto de <code>div.card</code>", "Um <code>h2</code> maior que o card", "Qualquer <code>h2</code> depois do card na página", "Um <code>div</code> dentro de um <code>h2</code>"],
         "correta": 0,
         "porques": ["", "<code>&gt;</code> não compara tamanhos: indica filho direto.", "Ele exige que o h2 esteja dentro do card, como filho direto.", "Está invertido: o h2 está dentro do div."],
         "passos": ["<code>div.card</code> é o div com a classe card.",
                    "<code>&gt; h2</code> pega os h2 que são filhos diretos dele.",
                    "Sem o <code>&gt;</code>, valeriam h2 em qualquer nível dentro do card."],
         "x": "Sem o <code>&gt;</code> (<code>div.card h2</code>), vale qualquer <code>h2</code> dentro do card, em qualquer nível. Com ele, só os filhos diretos."},
    ],

    # ------------------------------------------------------------------ Exercícios
    "30 exercícios (Beecrowd, HackerRank, Exercism)": [
        {"k": "saida", "pergunta": "Exercício estilo Beecrowd: a pessoa digita 10 e depois 9. O que aparece na tela (o que foi digitado também aparece)?",
         "codigo": c('''
            a = int(input())
            b = int(input())
            print("X =", a + b)
         '''), "entradas": ["10", "9"],
         "opcoes": ["10\n9\nX = 19", "X = 19", "10\n9\nX = 109", "X =19"],
         "correta": 0,
         "porques": ["", "O que a pessoa digita também aparece na tela, antes do resultado.", "O int() converte as entradas: a soma é 19, e não os textos juntados.", "O print com vírgula põe um espaço entre <code>X =</code> e o número."],
         "passos": ["A pessoa digita 10 e 9, que aparecem na tela.",
                    "<code>int()</code> converte os textos: a + b = 19.",
                    "O print separa os itens com espaço: <code>X = 19</code>."],
         "x": "Cada <code>input()</code> lê uma linha. Nos juízes online, a saída precisa ser exatamente a pedida: <code>print(\"X =\", soma)</code> põe um espaço de cada lado do <code>=</code>."},
        {"k": "saida", "codigo": c('''
            n = 4071
            soma = 0
            while n > 0:
                soma += n % 10
                n //= 10
            print(soma)
         '''),
         "opcoes": ["12", "4071", "4", "0"],
         "correta": 0,
         "porques": ["", "O laço desmonta o número: o que sai é a soma dos dígitos.", "4 é só o primeiro dígito; o laço soma todos.", "O laço soma os dígitos antes de o n chegar a 0."],
         "passos": ["<code>n % 10</code> pega o último dígito, e <code>n //= 10</code> o remove.",
                    "Os dígitos saem nesta ordem: 1, 7, 0 e 4.",
                    "Soma: 1 + 7 + 0 + 4 = <code>12</code>."],
         "x": "<code>n % 10</code> pega o último dígito e <code>n //= 10</code> o remove. Repetindo: 1 + 7 + 0 + 4 = 12. Truque clássico de exercício."},
        {"k": "saida", "codigo": c('''
            def palindromo(t):
                t = t.lower().replace(" ", "")
                return t == t[::-1]

            print(palindromo("Ame a ema"), palindromo("Python"))
         '''),
         "opcoes": ["True False", "False False", "True True", "False True"],
         "correta": 0,
         "porques": ["", "Sem espaços e em minúsculas, \"ameaema\" é igual ao contrário.", "Python ao contrário é nohtyP: não é palíndromo.", "Está invertido: a frase é palíndromo, e Python não."],
         "passos": ["\"Ame a ema\" vira \"ameaema\", que lida ao contrário é igual: True.",
                    "\"python\" ao contrário é \"nohtyp\": False.",
                    "Sai <code>True False</code>."],
         "x": "Primeiro normalize (minúsculas, sem espaços); depois compare com o texto invertido (<code>[::-1]</code>)."},
        {"k": "saida", "codigo": c('''
            for i in [9, 10, 15]:
                if i % 3 == 0 and i % 5 == 0:
                    print("FizzBuzz")
                elif i % 3 == 0:
                    print("Fizz")
                elif i % 5 == 0:
                    print("Buzz")
         '''),
         "opcoes": ["Fizz\nBuzz\nFizzBuzz", "Fizz\nBuzz\nFizz", "FizzBuzz\nFizzBuzz\nFizzBuzz", "Fizz\nFizz\nBuzz"],
         "correta": 0,
         "porques": ["", "O 15 é divisível por 3 e por 5: cai no primeiro if, FizzBuzz.", "Só o 15 é divisível pelos dois: 9 e 10 não dão FizzBuzz.", "O 10 é divisível por 5 (Buzz), e o 15 pelos dois (FizzBuzz)."],
         "passos": ["9: divisível só por 3, <code>Fizz</code>.",
                    "10: divisível só por 5, <code>Buzz</code>.",
                    "15: divisível por 3 e por 5; o primeiro if pega: <code>FizzBuzz</code>."],
         "x": "A ordem dos testes importa: o caso mais específico (divisível por 3 e por 5) vem primeiro. Se viesse por último, o 15 cairia no \"Fizz\"."},
        {"k": "saida", "codigo": c('''
            texto = "a b a c b a"
            contagem = {}
            for p in texto.split():
                contagem[p] = contagem.get(p, 0) + 1
            print(contagem)
         '''),
         "opcoes": ["{'a': 3, 'b': 2, 'c': 1}", "{'a': 1, 'b': 1, 'c': 1}", "['a', 'b', 'c']", "{'a': 3, 'b': 2}"],
         "correta": 0,
         "porques": ["", "O get devolve a contagem atual: as repetições são somadas.", "O resultado é um dicionário, e não uma lista.", "O c aparece uma vez e também é contado."],
         "passos": ["<code>split()</code> separa: a, b, a, c, b, a.",
                    "Cada palavra soma 1 na sua contagem (o get começa do 0).",
                    "a aparece 3 vezes, b 2 e c 1: <code>{'a': 3, 'b': 2, 'c': 1}</code>."],
         "x": "Contar com dicionário: <code>get(p, 0)</code> devolve 0 na primeira vez e a contagem atual nas outras. Aparece em muitos exercícios."},
        {"k": "lacuna", "pergunta": "Complete para inverter o texto.",
         "codigo": c('''
            palavra = "radar1"
            print(palavra[____])
         '''),
         "opcoes": ["::-1", "-1", "1:", ":-1"], "correta": 0, "saida": "1radar",
         "porques": ["", "<code>[-1]</code> é só o último caractere: 1.", "<code>[1:]</code> tira o primeiro caractere: adar1.", "<code>[:-1]</code> tira o último caractere: radar."],
         "passos": ["<code>[::-1]</code> percorre o texto do fim para o começo.",
                    "Os caracteres de radar1, de trás para frente: 1, r, a, d, a, r.",
                    "Sai <code>1radar</code>."],
         "x": "<code>[::-1]</code> percorre do fim para o começo. <code>[-1]</code> é só o último caractere, e <code>[:-1]</code> é tudo menos ele."},
        {"k": "lacuna", "pergunta": "A pessoa digita 21. Complete para ler um número inteiro (o que foi digitado também aparece).",
         "codigo": c('''
            n = ____(input())
            print(n * 2)
         '''), "entradas": ["21"],
         "opcoes": ["int", "str", "float", "len"], "correta": 0, "saida": "21\n42",
         "porques": ["", "Com <code>str</code>, o n continua texto: <code>\"21\" * 2</code> repete o texto (2121).", "Com <code>float</code>, sai 42.0, com casa decimal.", "<code>len</code> conta os caracteres de \"21\": 2 × 2 = 4."],
         "passos": ["<code>input()</code> devolve o texto <code>\"21\"</code>.",
                    "<code>int()</code> converte para o número 21.",
                    "21 × 2 = <code>42</code>."],
         "x": "<code>input()</code> devolve texto, e <code>\"21\" * 2</code> daria <code>2121</code>. Com <code>int()</code>, vira número. <code>float</code> daria <code>42.0</code>, que o juiz rejeitaria."},
        {"k": "erro", "pergunta": "O programa deveria mostrar 5! = 120. Em qual linha está o erro?",
         "codigo": c('''
            n = 5
            fatorial = 1
            for i in range(1, n):
                fatorial *= i
            print(fatorial)
         '''),
         "linha": 3, "correcao": "for i in range(1, n + 1):", "saida": "120",
         "passos": ["Na linha 3, <code>range(1, n)</code> vai de 1 a 4: o 5 fica de fora.",
                    "O resultado é 1 × 2 × 3 × 4 = <code>24</code>.",
                    "Com <code>range(1, n + 1)</code>, entra o 5: <code>120</code>."],
         "x": "<code>range(1, n)</code> para no 4: o resultado é 24. O \"erro de um\" (<i>off-by-one</i>) é o bug mais comum em exercícios com laços."},
        {"k": "erro", "pergunta": "A média de 7, 8 e 10 deveria sair com as casas decimais. Em qual linha está o erro?",
         "codigo": c('''
            notas = [7, 8, 10]
            media = sum(notas) // len(notas)
            print(media)
         '''),
         "linha": 2, "correcao": "media = sum(notas) / len(notas)", "saida": "8.333333333333334",
         "passos": ["A soma é 25, e há 3 notas.",
                    "Na linha 2, <code>//</code> corta as casas decimais: 25 // 3 = <code>8</code>.",
                    "Com <code>/</code>, sai <code>8.333333333333334</code>."],
         "x": "<code>//</code> é a divisão inteira: corta as casas e dá 8. A divisão comum é <code>/</code>."},
        {"k": "conceito", "pergunta": "Seu código passou nos exemplos do enunciado, mas o juiz online respondeu \"resposta errada\". O que fazer?",
         "opcoes": ["Testar casos de borda: zero, negativos, números grandes, entrada vazia ou repetida", "Enviar o mesmo código de novo", "Desistir do exercício", "Mudar de linguagem"],
         "correta": 0,
         "porques": ["", "O juiz testa os mesmos casos: o mesmo código falha de novo.", "O erro costuma estar num caso de borda, que dá para achar.", "O erro é da lógica, e continuaria em outra linguagem."],
         "passos": ["Os exemplos do enunciado costumam ser os casos fáceis.",
                    "O juiz testa também os limites: zero, negativos, entrada vazia…",
                    "Teste esses casos à mão para achar o que falha."],
         "x": "Os exemplos do enunciado são os casos fáceis. O juiz testa também os limites, e é neles que mora o bug."},
    ],

    # ------------------------------------------------------------------ Busca e ordenação
    "Algoritmos de busca e ordenação": [
        {"k": "saida", "codigo": c('''
            def busca_linear(v, alvo):
                passos = 0
                for i, x in enumerate(v):
                    passos += 1
                    if x == alvo:
                        return i, passos
                return -1, passos

            print(busca_linear([4, 8, 15, 16, 23, 42], 23))
         '''),
         "opcoes": ["(4, 5)", "(5, 4)", "(4, 4)", "(-1, 6)"],
         "correta": 0,
         "porques": ["", "A ordem é (posição, passos): a posição do 23 é 4.", "A posição começa no 0, e os passos no 1: são 5 passos.", "O 23 está na lista: a busca acha antes do fim."],
         "passos": ["A busca olha 4, 8, 15, 16 e 23, contando cada um.",
                    "O 23 está na posição 4 e foi o 5º item olhado.",
                    "Sai <code>(4, 5)</code>."],
         "x": "A busca linear olha item por item: achou o 23 na posição 4, depois de 5 comparações."},
        {"k": "saida", "codigo": c('''
            def busca_binaria(v, alvo):
                ini, fim, passos = 0, len(v) - 1, 0
                while ini <= fim:
                    passos += 1
                    meio = (ini + fim) // 2
                    if v[meio] == alvo:
                        return meio, passos
                    if v[meio] < alvo:
                        ini = meio + 1
                    else:
                        fim = meio - 1
                return -1, passos

            print(busca_binaria([4, 8, 15, 16, 23, 42], 23))
         '''),
         "opcoes": ["(4, 2)", "(4, 5)", "(4, 1)", "(2, 4)"],
         "correta": 0,
         "porques": ["", "5 passos seriam os da busca linear; a binária corta pela metade.", "No primeiro passo, o meio é o 15, e não o 23.", "A posição do 23 é 4, e não 2."],
         "passos": ["Passo 1: meio = (0 + 5) // 2 = 2, v[2] = 15, menor que 23: ini = 3.",
                    "Passo 2: meio = (3 + 5) // 2 = 4, v[4] = 23: achou.",
                    "Sai <code>(4, 2)</code>."],
         "x": "Primeiro olha o meio (15): o alvo é maior, então descarta a metade da esquerda. No passo 2, o meio já é o 23. Cada passo corta o problema pela metade."},
        {"k": "saida", "codigo": c('''
            v = [3, 1, 2]
            a = sorted(v)
            b = v.sort()
            print(a, b, v)
         '''),
         "opcoes": ["[1, 2, 3] None [1, 2, 3]", "[1, 2, 3] [1, 2, 3] [3, 1, 2]", "[1, 2, 3] [1, 2, 3] [1, 2, 3]", "None None [1, 2, 3]"],
         "correta": 0,
         "porques": ["", "<code>v.sort()</code> devolve None, e ordena a própria v.", "<code>v.sort()</code> devolve None, e não a lista.", "<code>sorted(v)</code> devolve uma lista nova, e não None."],
         "passos": ["<code>sorted(v)</code> devolve uma lista nova ordenada: a = [1, 2, 3].",
                    "<code>v.sort()</code> ordena a própria v e devolve None: b = None.",
                    "Sai <code>[1, 2, 3] None [1, 2, 3]</code>."],
         "x": "<code>sorted(v)</code> devolve uma lista nova; <code>v.sort()</code> ordena a própria lista e devolve <code>None</code>."},
        {"k": "saida", "codigo": c('''
            v = [5, 1, 4, 2]
            for i in range(len(v) - 1):
                if v[i] > v[i + 1]:
                    v[i], v[i + 1] = v[i + 1], v[i]
            print(v)
         '''),
         "opcoes": ["[1, 4, 2, 5]", "[1, 2, 4, 5]", "[5, 1, 4, 2]", "[1, 5, 2, 4]"],
         "correta": 0,
         "porques": ["", "Uma passada só leva o maior para o fim; o resto ainda não fica ordenado.", "Houve trocas: a lista muda.", "O 5 vai sendo trocado até o fim, e não fica no meio."],
         "passos": ["i = 0: 5 &gt; 1, troca: [1, 5, 4, 2].",
                    "i = 1: 5 &gt; 4, troca: [1, 4, 5, 2]; i = 2: 5 &gt; 2, troca: [1, 4, 2, 5].",
                    "Sai <code>[1, 4, 2, 5]</code>."],
         "x": "Uma passada do bubble sort troca vizinhos fora de ordem e leva o maior para o fim. Para ordenar tudo, ele repete as passadas até não haver trocas."},
        {"k": "saida", "codigo": c('''
            import bisect
            v = [10, 30, 20, 40]
            i = bisect.bisect_left(v, 20)
            print(i, v[i] == 20)
         '''),
         "opcoes": ["1 False", "2 True", "1 True", "0 False"],
         "correta": 0,
         "porques": ["", "O 20 está na posição 2, mas a busca binária, com a lista fora de ordem, não chega lá.", "A busca dá 1, mas v[1] é 30, e não 20.", "O 10 é menor que 20, então a busca passa da posição 0."],
         "passos": ["A busca binária supõe a lista ordenada, e esta não está.",
                    "Ela compara com 20 (meio), depois 30 e 10, e conclui a posição 1.",
                    "v[1] é 30: sai <code>1 False</code>, sem nenhum aviso de erro."],
         "x": "<code>bisect</code> faz busca binária, e ela supõe a lista ordenada. Aqui a lista está fora de ordem, e o resultado sai errado, sem nenhum aviso."},
        {"k": "lacuna", "pergunta": "Complete o cálculo do índice do meio na busca binária.",
         "codigo": c('''
            v = [2, 5, 8, 12, 16, 23, 38]
            ini, fim = 0, len(v) - 1
            meio = (ini + fim) ____ 2
            print(v[meio])
         '''),
         "opcoes": ["//", "/", "%", "*"], "correta": 0, "saida": "12",
         "porques": ["", "Com <code>/</code>, o meio é 3.0, e listas não aceitam índice float: TypeError.", "<code>%</code> dá o resto: 6 % 2 = 0, e v[0] é 2.", "<code>*</code> dá 12, que passa do fim da lista: IndexError."],
         "passos": ["ini = 0 e fim = 6: a soma é 6.",
                    "<code>6 // 2</code> = 3, um índice inteiro.",
                    "v[3] = <code>12</code>."],
         "x": "Índice precisa ser inteiro: <code>//</code> é a divisão inteira. Com <code>/</code>, viria <code>3.0</code>, e lista não aceita índice float."},
        {"k": "lacuna", "pergunta": "Complete para ordenar do maior para o menor.",
         "codigo": c('''
            pontos = [70, 95, 88]
            print(sorted(pontos, ____=True))
         '''),
         "opcoes": ["reverse", "desc", "key", "invert"], "correta": 0, "saida": "[95, 88, 70]",
         "porques": ["", "O sorted não tem o argumento desc: TypeError.", "<code>key</code> espera uma função, e não True: TypeError.", "O sorted não tem o argumento invert: TypeError."],
         "passos": ["<code>sorted</code> ordena do menor para o maior.",
                    "<code>reverse=True</code> inverte a ordem.",
                    "Sai <code>[95, 88, 70]</code>."],
         "x": "<code>reverse=True</code> inverte a ordem. Para ordenar por um critério, junte com <code>key</code>: <code>sorted(v, key=len, reverse=True)</code>."},
        {"k": "erro", "pergunta": "Buscando o 7, o programa nunca termina. Em qual linha está o erro?",
         "codigo": c('''
            def busca(v, alvo):
                ini, fim = 0, len(v) - 1
                while ini <= fim:
                    meio = (ini + fim) // 2
                    if v[meio] == alvo:
                        return meio
                    if v[meio] < alvo:
                        ini = meio
                    else:
                        fim = meio - 1
                return -1

            print(busca([1, 3, 5, 7], 7))
         '''),
         "linha": 8, "correcao": "            ini = meio + 1", "saida": "3",
         "passos": ["ini = 0 e fim = 3: o meio é 1 (3); depois ini = 1, meio 2 (5); depois ini = 2.",
                    "Na linha 8, <code>ini = meio</code> repete o meio: com ini = 2 e fim = 3, o meio fica 2 para sempre.",
                    "Com <code>ini = meio + 1</code>, a janela encolhe e acha o 7 na posição <code>3</code>."],
         "x": "Com <code>ini = meio</code>, a janela para de encolher e o laço gira para sempre. O meio já foi descartado, então o próximo começo é <code>meio + 1</code>."},
        {"k": "erro", "codigo": c('''
            nomes = ["Caio", "Ana", "Bia"]
            ordenados = nomes.sort()
            print(ordenados[0])
         '''),
         "linha": 2, "correcao": "ordenados = sorted(nomes)", "saida": "Ana",
         "passos": ["Na linha 2, <code>nomes.sort()</code> ordena a lista e devolve None.",
                    "Então <code>ordenados</code> é None, e <code>None[0]</code> dá <code>TypeError</code>.",
                    "Com <code>sorted(nomes)</code>, sai <code>Ana</code>."],
         "x": "<code>.sort()</code> devolve <code>None</code>, e <code>None[0]</code> dá <code>TypeError</code>. Para guardar uma lista ordenada numa variável, use <code>sorted</code>."},
        {"k": "conceito", "pergunta": "Numa lista ordenada de 1.000 itens, quantos passos a busca binária leva, no máximo?",
         "opcoes": ["Uns 10", "Uns 100", "Uns 500", "1.000"],
         "correta": 0,
         "porques": ["", "100 seria muito: cada passo corta a lista pela metade.", "500 é só a lista depois do primeiro passo.", "1.000 é o pior caso da busca linear, e não da binária."],
         "passos": ["Cada passo da busca binária corta a lista pela metade.",
                    "1000 → 500 → 250 → 125 → … → 1: uns 10 cortes.",
                    "Isso porque 2¹⁰ = 1024, pouco mais que 1.000."],
         "x": "Cada passo corta pela metade: 1000 → 500 → 250 → … → 1, cerca de 10 passos (2¹⁰ = 1024). A busca linear poderia levar 1.000."},
    ],

    # ------------------------------------------------------------------ Big O
    "Noções de complexidade (Big O)": [
        {"k": "saida", "codigo": c('''
            n = 4
            contador = 0
            for i in range(n):
                for j in range(n):
                    contador += 1
            print(contador)
         '''),
         "opcoes": ["16", "8", "4", "2"],
         "correta": 0,
         "porques": ["", "8 seria n + n; os laços estão um dentro do outro: multiplicam.", "O laço de dentro roda inteiro a cada volta do de fora.", "Os dois laços rodam 4 vezes cada um."],
         "passos": ["O laço de fora roda 4 vezes.",
                    "A cada volta, o de dentro roda 4 vezes.",
                    "4 × 4 = <code>16</code>."],
         "x": "Laços aninhados multiplicam: n × n = 16. Isso é O(n²): dobrar o n quadruplica o trabalho."},
        {"k": "saida", "codigo": c('''
            n = 4
            contador = 0
            for i in range(n):
                contador += 1
            for j in range(n):
                contador += 1
            print(contador)
         '''),
         "opcoes": ["8", "16", "4", "2"],
         "correta": 0,
         "porques": ["", "16 seria n × n; os laços estão um depois do outro: somam.", "Os dois laços somam, cada um com 4.", "Cada laço roda 4 vezes."],
         "passos": ["O 1º laço soma 4.",
                    "O 2º laço, depois dele, soma mais 4.",
                    "4 + 4 = <code>8</code>."],
         "x": "Laços em sequência somam: n + n = 2n. Continua O(n): o Big O ignora constantes como esse 2."},
        {"k": "saida", "codigo": c('''
            n = 64
            passos = 0
            while n > 1:
                n //= 2
                passos += 1
            print(passos)
         '''),
         "opcoes": ["6", "32", "64", "8"],
         "correta": 0,
         "porques": ["", "32 é o n depois da primeira divisão; o programa conta os passos.", "64 é o n inicial, e não o número de passos.", "8 seria a raiz de 64; dividir por 2 até 1 leva 6 passos."],
         "passos": ["64 → 32 → 16 → 8 → 4 → 2 → 1.",
                    "São 6 divisões até chegar a 1.",
                    "Sai <code>6</code>: log₂ 64 = 6."],
         "x": "Dividir pela metade até chegar a 1 leva log₂(64) = 6 passos. Isso é O(log n), o ritmo da busca binária."},
        {"k": "saida", "codigo": c('''
            n = 5
            contador = 0
            for i in range(n):
                for j in range(i):
                    contador += 1
            print(contador)
         '''),
         "opcoes": ["10", "25", "5", "15"],
         "correta": 0,
         "porques": ["", "25 seria 5 × 5; o laço de dentro roda i vezes, e não 5.", "O laço de dentro roda mais de uma vez em algumas voltas.", "15 seria 1 + 2 + 3 + 4 + 5; o i vai de 0 a 4."],
         "passos": ["Para i = 0, 1, 2, 3 e 4, o laço de dentro roda i vezes.",
                    "Total: 0 + 1 + 2 + 3 + 4.",
                    "Sai <code>10</code>."],
         "x": "0 + 1 + 2 + 3 + 4 = 10, que é n(n − 1)/2. Mesmo sendo menos que n², ainda cresce como n²: continua O(n²)."},
        {"k": "saida", "codigo": c('''
            vistos = set()
            repetidos = []
            for x in [3, 1, 3, 2, 1]:
                if x in vistos:
                    repetidos.append(x)
                vistos.add(x)
            print(repetidos)
         '''),
         "opcoes": ["[3, 1]", "[3, 1, 3, 2, 1]", "[1, 2, 3]", "[]"],
         "correta": 0,
         "porques": ["", "Só entram os que já tinham sido vistos.", "O conjunto guarda os vistos; o print mostra os repetidos.", "O 3 e o 1 aparecem de novo e entram em repetidos."],
         "passos": ["3, 1: novos, vão para o conjunto.",
                    "3: já visto, entra em repetidos; 2: novo.",
                    "1: já visto, entra: <code>[3, 1]</code>."],
         "x": "Com um conjunto, cada <code>x in vistos</code> é O(1), e o laço todo fica O(n). Procurar numa lista a cada volta deixaria tudo O(n²)."},
        {"k": "lacuna", "pergunta": "Complete para guardar as palavras proibidas numa estrutura com busca rápida, O(1).",
         "codigo": c('''
            proibidos = ____(["spam", "golpe", "phishing"])
            print("golpe" in proibidos, type(proibidos).__name__)
         '''),
         "opcoes": ["set", "list", "tuple", "dict"], "correta": 0, "saida": "True set",
         "porques": ["", "A lista funciona, mas o <code>in</code> confere um por um: é O(n).", "A tupla também confere um por um: é O(n).", "<code>dict</code> espera pares (chave, valor); com textos soltos, dá ValueError."],
         "passos": ["<code>set</code> guarda os itens por hash.",
                    "O <code>in</code> vai direto ao lugar, sem percorrer: O(1).",
                    "Sai <code>True set</code>."],
         "x": "No conjunto (e nas chaves de dicionário), o <code>in</code> não percorre os itens: vai direto ao lugar. Numa lista, ele confere um por um."},
        {"k": "lacuna", "pergunta": "Complete para o laço dar poucos passos, dividindo o problema a cada volta.",
         "codigo": c('''
            n = 1000
            passos = 0
            while n > 1:
                n ____ 10
                passos += 1
            print(passos)
         '''),
         "opcoes": ["//=", "-=", "+=", "*="], "correta": 0, "saida": "3",
         "porques": ["", "Subtraindo 10, o n cai devagar: são 100 passos.", "Somando, o n só cresce, e o laço nunca acaba.", "Multiplicando, o n só cresce, e o laço nunca acaba."],
         "passos": ["<code>n //= 10</code> divide o n por 10 a cada volta.",
                    "1000 → 100 → 10 → 1.",
                    "Sai <code>3</code>: crescimento logarítmico."],
         "x": "Dividindo por 10 a cada volta: 1000 → 100 → 10 → 1, três passos, crescimento logarítmico. Subtraindo 10, seriam 100 passos (linear)."},
        {"k": "erro", "codigo": c('''
            def tem_repetido(v):
                vistos = set()
                for x in v:
                    if x in vistos:
                        return True
                    vistos.append(x)
                return False

            print(tem_repetido([4, 2, 4]))
         '''),
         "linha": 6, "correcao": "        vistos.add(x)", "saida": "True",
         "passos": ["Na linha 6, o código chama <code>vistos.append(x)</code>.",
                    "Conjunto não tem append: <code>AttributeError</code>.",
                    "Com <code>vistos.add(x)</code>, o 4 repetido é achado, e sai <code>True</code>."],
         "x": "Conjunto não tem <code>append</code> (<code>AttributeError</code>): o método é <code>add</code>. A escolha do conjunto é que deixa a função O(n)."},
        {"k": "erro", "codigo": c('''
            precos = {"maçã": 3, "pera": 5}
            print(precos.find("pera"))
         '''),
         "linha": 2, "correcao": 'print(precos["pera"])', "saida": "5",
         "passos": ["Na linha 2, o código chama <code>precos.find(\"pera\")</code>.",
                    "Dicionário não tem find: <code>AttributeError</code>.",
                    "Com <code>precos[\"pera\"]</code>, sai <code>5</code>."],
         "x": "Dicionário não tem <code>find</code> (<code>AttributeError</code>). A busca pela chave, com colchetes ou <code>.get</code>, é O(1)."},
        {"k": "conceito", "pergunta": "Um algoritmo O(n²) leva 1 segundo com 1.000 itens. Com 10.000 itens, ele leva uns:",
         "opcoes": ["100 segundos", "10 segundos", "2 segundos", "1.000 segundos"],
         "correta": 0,
         "porques": ["", "10 segundos seria um algoritmo O(n).", "2 segundos seria um crescimento bem mais lento.", "1.000 segundos seria um O(n³)."],
         "passos": ["O n ficou 10 vezes maior.",
                    "Em O(n²), o tempo cresce com o quadrado: 10² = 100.",
                    "1 segundo × 100 = <code>100 segundos</code>."],
         "x": "O n ficou 10 vezes maior; em O(n²), o tempo fica 10² = 100 vezes maior. Num O(n), seriam só 10 segundos."},
    ],

    # ------------------------------------------------------------------ Projeto CLI
    "Projeto de linha de comando completo": [
        {"k": "saida", "pergunta": "A pessoa digita a, Estudar, a, Treinar e s. O que aparece na tela (o que foi digitado também aparece)?",
         "codigo": c('''
            tarefas = []
            while True:
                op = input("Opção: ")
                if op == "a":
                    tarefas.append(input("Título: "))
                elif op == "s":
                    break
            print(len(tarefas), "tarefas")
         '''), "entradas": ["a", "Estudar", "a", "Treinar", "s"],
         "opcoes": ["Opção: a\nTítulo: Estudar\nOpção: a\nTítulo: Treinar\nOpção: s\n2 tarefas", "2 tarefas", "Opção: a\nTítulo: Estudar\nOpção: a\nTítulo: Treinar\nOpção: s\n3 tarefas", "Opção: a\nTítulo: Estudar\n1 tarefas"],
         "correta": 0,
         "porques": ["", "O que a pessoa digita aparece, junto com os textos dos inputs.", "Foram duas tarefas: o s sai do laço, sem adicionar.", "O laço só para no s: as duas tarefas são lidas."],
         "passos": ["Cada input mostra o texto (Opção:, Título:) e o que foi digitado.",
                    "Dois \"a\" adicionam Estudar e Treinar.",
                    "O \"s\" sai do laço, e o print mostra <code>2 tarefas</code>."],
         "x": "O menu é um <code>while True</code> que lê uma opção por volta e só sai no <code>break</code>. É a \"casca\" do programa; a lógica fica nas funções."},
        {"k": "saida", "codigo": c('''
            def main():
                print("rodando como programa")

            if __name__ == "__main__":
                main()
         '''),
         "opcoes": ["rodando como programa", "(nada aparece)", "__main__", "NameError"],
         "correta": 0,
         "porques": ["", "Rodando o arquivo direto, o if é verdadeiro e o main() roda.", "O <code>__name__</code> é comparado, e não impresso.", "<code>__name__</code> sempre existe: nenhum NameError."],
         "passos": ["Rodando o arquivo direto, <code>__name__</code> vale <code>\"__main__\"</code>.",
                    "O if é verdadeiro, e o main() roda.",
                    "Sai <code>rodando como programa</code>."],
         "x": "Rodando o arquivo direto, <code>__name__</code> vale <code>\"__main__\"</code> e o <code>main()</code> roda. Se outro arquivo fizer <code>import</code> dele, as funções ficam disponíveis sem o programa disparar."},
        {"k": "saida", "codigo": c('''
            import json
            tarefas = [{"titulo": "Estudar", "feita": False}]
            texto = json.dumps(tarefas)
            de_volta = json.loads(texto)
            de_volta[0]["feita"] = True
            print(tarefas[0]["feita"], de_volta[0]["feita"])
         '''),
         "opcoes": ["False True", "True True", "False False", "True False"],
         "correta": 0,
         "porques": ["", "O <code>loads</code> cria objetos novos: mudar de_volta não muda tarefas.", "de_volta foi mudado para True.", "Está invertido: só de_volta foi mudado."],
         "passos": ["<code>dumps</code> transforma tarefas em texto.",
                    "<code>loads</code> cria uma lista nova a partir do texto.",
                    "Só a cópia nova muda: sai <code>False True</code>."],
         "x": "<code>dumps</code> transforma os dados em texto e <code>loads</code> recria objetos novos. É assim que o estado vai para o arquivo e volta na próxima execução."},
        {"k": "saida", "codigo": c('''
            def concluir(tarefas, indice):
                tarefas[indice]["feita"] = True

            lista = [{"t": "a", "feita": False}, {"t": "b", "feita": False}]
            concluir(lista, 1)
            print([x["feita"] for x in lista])
         '''),
         "opcoes": ["[False, True]", "[True, False]", "[True, True]", "[False, False]"],
         "correta": 0,
         "porques": ["", "O índice 1 é a segunda tarefa, e não a primeira.", "Só a tarefa do índice 1 é concluída.", "A função muda a lista passada: a segunda tarefa vira True."],
         "passos": ["<code>concluir(lista, 1)</code> muda a tarefa do índice 1, a segunda.",
                    "A lista é a mesma dentro e fora da função.",
                    "Sai <code>[False, True]</code>."],
         "x": "A lógica fica numa função pequena, sem <code>input</code> nem <code>print</code>: fácil de entender e de testar com <code>assert</code>."},
        {"k": "saida", "codigo": c('''
            def ler_indice(texto, total):
                try:
                    i = int(texto) - 1
                except ValueError:
                    return None
                return i if 0 <= i < total else None

            print(ler_indice("2", 3), ler_indice("x", 3), ler_indice("9", 3))
         '''),
         "opcoes": ["1 None None", "2 None None", "1 None 8", "ValueError"],
         "correta": 0,
         "porques": ["", "A função tira 1: \"2\" vira o índice 1.", "9 − 1 = 8 fica fora da lista (total 3): vira None.", "O ValueError do \"x\" é capturado: vira None."],
         "passos": ["\"2\": int dá 2, menos 1 = 1, dentro da lista: <code>1</code>.",
                    "\"x\": o int dá ValueError, capturado: <code>None</code>.",
                    "\"9\": 8 está fora da lista de 3: <code>None</code>."],
         "x": "Quem usa digita número a partir de 1; a lista começa no 0, daí o <code>- 1</code>. Texto inválido ou número fora da lista viram <code>None</code>, e o menu mostra um aviso em vez de quebrar."},
        {"k": "lacuna", "pergunta": "No terminal, a pessoa rodou <code>python tarefas.py adicionar \"Comprar pão\"</code>. Complete para pegar o comando (o <code>sys.argv</code> real seria igual a esta lista).",
         "codigo": c('''
            argv = ["tarefas.py", "adicionar", "Comprar pão"]
            comando = argv[____]
            print(comando)
         '''),
         "opcoes": ["1", "0", "2", "-1"], "correta": 0, "saida": "adicionar",
         "porques": ["", "A posição 0 é o nome do script.", "A posição 2 é o texto da tarefa.", "-1 é o último argumento, o texto da tarefa."],
         "passos": ["argv[0] é o nome do script: tarefas.py.",
                    "argv[1] é o primeiro argumento: o comando.",
                    "Sai <code>adicionar</code>."],
         "x": "Em <code>sys.argv</code>, a posição 0 é o nome do script; os argumentos começam na 1."},
        {"k": "lacuna", "pergunta": "Complete para gravar os acentos como estão, sem códigos.",
         "codigo": c('''
            import json
            tarefas = [{"titulo": "Revisão", "feita": True}]
            print(json.dumps(tarefas, ensure_ascii=____))
         '''),
         "opcoes": ["False", "True", "true", '"sim"'], "correta": 0, "saida": '[{"titulo": "Revisão", "feita": true}]',
         "porques": ["", "Com <code>True</code>, o ã vira o código <code>ã</code>.", "<code>true</code>, em minúsculas, não existe no Python: NameError.", "Um texto não vazio conta como verdadeiro: o ã vira <code>ã</code>."],
         "passos": ["<code>ensure_ascii=False</code> mantém os acentos.",
                    "O <code>True</code> do Python vira <code>true</code> no JSON.",
                    "Sai <code>[{\"titulo\": \"Revisão\", \"feita\": true}]</code>."],
         "x": "<code>ensure_ascii=False</code> mantém o \"ã\" legível no arquivo. Repare: dentro do JSON, o <code>True</code> do Python vira <code>true</code>."},
        {"k": "erro", "pergunta": "O menu deveria parar na opção \"s\", mas o programa quebra. Em qual linha está o erro?",
         "codigo": c('''
            opcoes = ["l", "l", "s"]
            i = 0
            while True:
                op = opcoes[i]
                i += 1
                if op == "s":
                    continue
                print("listando")
            print("fim")
         '''),
         "linha": 7, "correcao": "        break", "saida": "listando\nlistando\nfim",
         "passos": ["As duas primeiras opções mostram <code>listando</code>.",
                    "Na linha 7, o <code>continue</code> volta ao começo do laço, e <code>opcoes[3]</code> dá <code>IndexError</code>.",
                    "Com <code>break</code>, o laço acaba, e sai <code>fim</code>."],
         "x": "<code>continue</code> volta ao começo do laço, em vez de sair. Como não há mais opções, <code>opcoes[3]</code> dá <code>IndexError</code>. Para sair do laço, <code>break</code>."},
        {"k": "erro", "codigo": c('''
            tarefa = {"titulo": "Estudar", "feita": False}
            status = "✓" if tarefa["Feita"] else " "
            print(f"[{status}] {tarefa['titulo']}")
         '''),
         "linha": 2, "correcao": 'status = "✓" if tarefa["feita"] else " "', "saida": "[ ] Estudar",
         "passos": ["Na linha 2, o código procura a chave <code>\"Feita\"</code>, com F maiúsculo.",
                    "A chave é <code>\"feita\"</code>: <code>KeyError</code>.",
                    "Com a chave certa, sai <code>[ ] Estudar</code>."],
         "x": "Chaves de dicionário diferenciam maiúsculas: <code>\"Feita\"</code> não existe, e dá <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Qual destas funções é mais fácil de testar com <code>assert</code>?",
         "codigo": c('''
            def adicionar(tarefas, titulo):
                tarefas.append({"titulo": titulo, "feita": False})

            def menu():
                titulo = input("Título: ")
                print("Adicionada:", titulo)
         '''),
         "opcoes": ["<code>adicionar</code>, que só mexe nos dados", "<code>menu</code>, que pede e mostra com input e print", "As duas são igualmente fáceis", "Nenhuma pode ser testada"],
         "correta": 0,
         "porques": ["", "input espera alguém digitar, e print só mostra: difícil de testar com assert.", "Não são: menu depende do teclado e da tela, e adicionar só mexe nos dados.", "adicionar pode ser testada: chame e confira a lista."],
         "passos": ["<code>adicionar</code> recebe a lista e mexe nela, sem input nem print.",
                    "Um teste chama <code>adicionar(t, \"x\")</code> e confere com <code>assert t[0][\"titulo\"] == \"x\"</code>.",
                    "<code>menu</code> depende do teclado e da tela: difícil de testar."],
         "x": "Separar a lógica (dados) da interface (input e print) deixa a lógica testável e permite trocar a casca depois, por exemplo por uma página web."},
    ],
}
