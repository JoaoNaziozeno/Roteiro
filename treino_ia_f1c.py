# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 1 (Fundamentos de Python), parte 3: de "Estilo de código PEP 8" a "datetime".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Estilo não muda o que o programa faz: o treino da PEP 8 é só de conceito, comparando versões do código
SEM_CODIGO = {"Estilo de código PEP 8"}

TREINO = {
    # ------------------------------------------------------------------ PEP 8
    "Estilo de código PEP 8": [
        {"k": "conceito", "pergunta": "Pela PEP 8, qual destes nomes segue o padrão para uma função?",
         "opcoes": ["<code>calcular_media</code>", "<code>CalcularMedia</code>", "<code>calcularMedia</code>", "<code>CALCULAR_MEDIA</code>"],
         "correta": 0,
         "x": "Funções e variáveis em <code>snake_case</code>: minúsculas, com <code>_</code> entre as palavras. <code>calcularMedia</code> (camelCase) é o costume do JavaScript, não do Python."},
        {"k": "conceito", "pergunta": "Você vai criar uma classe que representa um modelo de linguagem. Qual nome segue a PEP 8?",
         "opcoes": ["<code>ModeloLinguagem</code>", "<code>modelo_linguagem</code>", "<code>MODELO_LINGUAGEM</code>", "<code>modeloLinguagem</code>"],
         "correta": 0,
         "x": "Classes em <code>PascalCase</code>: cada palavra com inicial maiúscula, sem <code>_</code>. É assim que <code>DataFrame</code> e <code>BaseModel</code> são escritos."},
        {"k": "conceito", "pergunta": "Uma taxa fixa que nunca muda no programa deve ser escrita como:",
         "opcoes": ["<code>TAXA_JUROS = 0.05</code>", "<code>taxaJuros = 0.05</code>", "<code>TaxaJuros = 0.05</code>", "<code>taxa_juros = 0.05</code>"],
         "correta": 0,
         "x": "Constantes ficam em MAIÚSCULAS. O Python não impede a mudança, mas o nome avisa quem lê: \"não mexa nisso\"."},
        {"k": "conceito", "pergunta": "Qual linha está no estilo da PEP 8?",
         "opcoes": ["<code>total = preco * quantidade</code>", "<code>total=preco*quantidade</code>", "<code>total =preco *quantidade</code>", "<code>Total = Preco * Quantidade</code>"],
         "correta": 0,
         "x": "Um espaço de cada lado do <code>=</code> e dos operadores, e nomes em minúsculas. O código fica mais fácil de ler."},
        {"k": "conceito", "pergunta": "Como a PEP 8 organiza os <code>import</code>?",
         "opcoes": ["No topo do arquivo, um por linha, em grupos: biblioteca padrão, pacotes instalados e módulos do projeto", "Perto de onde cada função é usada", "Todos numa linha só, separados por vírgula", "No fim do arquivo"],
         "correta": 0,
         "x": "Com os imports no topo e agrupados, quem abre o arquivo vê de cara do que o código depende."},
        {"k": "conceito", "pergunta": "Qual tamanho máximo de linha a PEP 8 recomenda?",
         "opcoes": ["79 caracteres", "40 caracteres", "200 caracteres", "Não há recomendação"],
         "correta": 0,
         "x": "Linhas curtas cabem lado a lado na tela e nas revisões de código. Formatadores como o Black usam 88 por padrão, e muitos projetos ajustam o limite."},
        {"k": "conceito", "pergunta": "Qual é o jeito recomendado de testar se algo é <code>None</code>?",
         "codigo": "if resultado == None:\n    print(\"vazio\")",
         "opcoes": ["<code>if resultado is None:</code>", "<code>if resultado == None:</code> (como está)", "<code>if resultado = None:</code>", "<code>if None(resultado):</code>"],
         "correta": 0,
         "x": "<code>None</code> é um objeto único, então a PEP 8 pede <code>is</code> / <code>is not</code>. <code>==</code> até funciona quase sempre, mas pode ser enganado por objetos que redefinem a igualdade."},
        {"k": "conceito", "pergunta": "Como deixar este teste no estilo recomendado?",
         "codigo": "if pronto == True:\n    enviar()",
         "opcoes": ["<code>if pronto:</code>", "<code>if pronto == \"True\":</code>", "<code>if pronto is \"True\":</code>", "<code>if True == pronto == True:</code>"],
         "correta": 0,
         "x": "O <code>if</code> já testa se o valor é verdadeiro. Comparar com <code>True</code> é redundante."},
        {"k": "conceito", "pergunta": "Para que serve rodar um formatador como o Black ou o Ruff no projeto?",
         "opcoes": ["Deixar o estilo igual em todo o código, automaticamente, sem discussão manual", "Encontrar erros de lógica", "Deixar o código mais rápido", "Traduzir o código para outra linguagem"],
         "correta": 0,
         "x": "O formatador cuida de espaços, quebras e aspas. Você e a equipe gastam a atenção com o que importa: a lógica."},
        {"k": "conceito", "pergunta": "Quantas linhas em branco a PEP 8 pede entre duas funções no nível do arquivo?",
         "opcoes": ["2", "0", "1", "5"],
         "correta": 0,
         "x": "Duas linhas em branco separam funções e classes do arquivo. Dentro de uma classe, uma linha separa os métodos."},
    ],

    # ------------------------------------------------------------------ Docstrings
    "Docstrings e comentários": [
        {"k": "saida", "codigo": c('''
            def area(base, altura):
                """Área do triângulo."""
                return base * altura / 2

            print(area.__doc__)
            print(area(4, 5))
         '''),
         "opcoes": ["Área do triângulo.\n10.0", "10.0", "None\n10.0", "Área do triângulo.\n10"],
         "correta": 0,
         "x": "A docstring fica guardada em <code>__doc__</code> (é o que o <code>help</code> mostra). E <code>/</code> sempre dá float."},
        {"k": "saida", "codigo": c('''
            def dobro(x):
                resultado = x * 2
                """Devolve o dobro de x."""
                return resultado

            print(dobro.__doc__)
         '''),
         "opcoes": ["None", "Devolve o dobro de x.", "dobro", "SyntaxError"],
         "correta": 0,
         "x": "Só a primeira linha do corpo vira docstring. Um texto solto no meio da função é ignorado, então <code>__doc__</code> fica <code>None</code>."},
        {"k": "saida", "codigo": c('''
            def somar(a: int, b: int) -> int:
                return a + b

            print(somar("4", "2"))
         '''),
         "opcoes": ["42", "6", "TypeError", "None"],
         "correta": 0,
         "porques": ["", "Isso aconteceria com números. Aqui chegaram textos.", "As dicas de tipo não são conferidas quando o programa roda.", "A função devolve o resultado de a + b."],
         "x": "Dicas de tipo documentam e ajudam o editor e ferramentas como o mypy, mas o Python não as confere ao rodar: <code>\"4\" + \"2\"</code> junta os textos."},
        {"k": "saida", "codigo": c('''
            x = 5
            # x = 10
            print(x)  # mostra o valor
         '''),
         "opcoes": ["5", "10", "5 # mostra o valor", "(nada aparece)"],
         "correta": 0,
         "x": "Tudo depois de <code>#</code> é comentário: o Python ignora. A linha <code># x = 10</code> não roda."},
        {"k": "lacuna", "pergunta": "Complete para mostrar a documentação guardada na função.",
         "codigo": c('''
            def pi_aprox():
                """Devolve 3.14."""
                return 3.14

            print(pi_aprox.____)
         '''),
         "opcoes": ["__doc__", "doc", "__name__", "help"], "correta": 0, "saida": "Devolve 3.14.",
         "x": "A docstring mora em <code>__doc__</code>. Já <code>__name__</code> guarda o nome da função."},
        {"k": "lacuna", "pergunta": "Complete a dica de tipo do retorno para o programa rodar e mostrar <code>8.5</code>.",
         "codigo": c('''
            def media(notas: list[float]) ____ float:
                return sum(notas) / len(notas)

            print(media([8.0, 9.0]))
         '''),
         "opcoes": ["->", "=>", ":", "="], "correta": 0, "saida": "8.5",
         "x": "O tipo do retorno vem depois de <code>-&gt;</code>, antes dos dois pontos. Lê-se: \"recebe uma lista de floats e devolve um float\"."},
        {"k": "erro", "codigo": c('''
            total = 10 + 5
            // soma os dois valores
            print(total)
         '''),
         "linha": 2, "correcao": "# soma os dois valores", "saida": "15",
         "x": "Em Python, comentário começa com <code>#</code>. O <code>//</code> é a divisão inteira, então a linha vira um código inválido: <code>SyntaxError</code>."},
        {"k": "erro", "codigo": c('''
            def saudar(nome):
                """Cumprimenta a pessoa pelo nome.
                return "Olá, " + nome

            print(saudar("Ana"))
         '''),
         "linha": 2, "correcao": '    """Cumprimenta a pessoa pelo nome."""', "saida": "Olá, Ana",
         "x": "As três aspas da docstring nunca fecham: o resto do arquivo vira parte do texto, e o Python acusa <code>SyntaxError</code> (texto entre aspas triplas sem fim)."},
        {"k": "conceito", "pergunta": "Qual comentário é mais útil para esta linha?",
         "codigo": "taxa = 0.0",
         "opcoes": ["<code># zerada porque o cliente é isento (contrato de 2024)</code>", "<code># define a taxa como zero</code>", "<code># variável taxa</code>", "<code># taxa = 0.0</code>"],
         "correta": 0,
         "x": "O código já diz <b>o que</b> acontece. O bom comentário explica <b>por que</b>, aquilo que ninguém adivinharia lendo o código."},
        {"k": "conceito", "pergunta": "O que uma boa docstring de função informa?",
         "opcoes": ["O que a função faz, o que recebe e o que devolve", "Quem escreveu e em que dia", "Cada linha do código, explicada", "O nome da função, repetido"],
         "correta": 0,
         "x": "É o manual de uso: quem chama a função não precisa ler o corpo dela para saber usá-la."},
    ],

    # ------------------------------------------------------------------ Depuração
    "Depuração (debug) e leitura de erros": [
        {"k": "saida", "codigo": c('''
            nomes = ["Ana", "Bia", "Caio"]
            print(nomes[3])
         '''),
         "opcoes": ["IndexError", "Caio", "KeyError", "None"],
         "correta": 0,
         "x": "Três itens têm índices 0, 1 e 2. O índice 3 não existe: <code>IndexError: list index out of range</code>."},
        {"k": "saida", "codigo": c('''
            idade = 20
            print("Idade: " + idade)
         '''),
         "opcoes": ["TypeError", "Idade: 20", "ValueError", "NameError"],
         "correta": 0,
         "x": "Texto + número não se juntam: <code>TypeError</code>. Use <code>str(idade)</code>, uma vírgula no print ou uma f-string."},
        {"k": "saida", "codigo": c('''
            print(int("3.5"))
         '''),
         "opcoes": ["ValueError", "3", "3.5", "TypeError"],
         "correta": 0,
         "porques": ["", "<code>int(3.5)</code> (número) daria 3, mas aqui é um texto com ponto.", "<code>int</code> sempre devolve um inteiro.", "O tipo (texto) é aceito; o problema é o conteúdo."],
         "x": "<code>int()</code> aceita textos como <code>\"3\"</code>, mas não <code>\"3.5\"</code>: <code>ValueError</code>. Para esse caso, <code>float(\"3.5\")</code>."},
        {"k": "saida", "codigo": c('''
            lista = [3, 1, 2]
            lista.push(4)
            print(lista)
         '''),
         "opcoes": ["AttributeError", "[3, 1, 2, 4]", "NameError", "TypeError"],
         "correta": 0,
         "x": "Lista não tem <code>push</code> (isso é do JavaScript): <code>AttributeError</code>. O método do Python é <code>append</code>."},
        {"k": "saida", "codigo": c('''
            precos = [10, 20, 30]
            total = 0
            for p in precos:
                total = p
            print(total)
         '''),
         "opcoes": ["30", "60", "10", "TypeError"],
         "correta": 0,
         "x": "Erro de lógica: não aparece mensagem nenhuma, só um resultado errado. <code>total = p</code> substitui o valor a cada volta; o certo é <code>total += p</code>. Para achar esse tipo de erro, mostre os valores com print."},
        {"k": "lacuna", "pergunta": "Complete para o print mostrar o nome e o valor da variável (truque de depuração).",
         "codigo": c('''
            x = 7
            y = x * 3
            print(f"{y____}")
         '''),
         "opcoes": ["=", "", ":", "!"], "correta": 0, "saida": "y=21",
         "x": "Numa f-string, <code>{y=}</code> mostra <code>y=21</code>: nome e valor de uma vez. Ótimo para espalhar prints enquanto procura um erro."},
        {"k": "lacuna", "pergunta": "A pessoa digita 5. Complete para conferir o tipo do que foi lido (um passo comum na depuração).",
         "codigo": c('''
            valor = input("Valor: ")
            print(type(valor).____)
         '''), "entradas": ["5"],
         "opcoes": ["__name__", "name", "__doc__", "type"], "correta": 0, "saida": "Valor: 5\nstr",
         "x": "<code>type(x).__name__</code> mostra o tipo em uma palavra. Aqui revela a causa de muito erro: <code>input()</code> sempre devolve texto."},
        {"k": "erro", "codigo": c('''
            quantidade = 3
            preco = 2.5
            total = quantidade * preço
            print(total)
         '''),
         "linha": 3, "correcao": "total = quantidade * preco", "saida": "7.5",
         "x": "<code>preço</code> (com ç) e <code>preco</code> são nomes diferentes: <code>NameError: name 'preço' is not defined</code>. A mensagem diz exatamente qual nome não existe."},
        {"k": "erro", "codigo": c('''
            def saudar():
            print("oi")

            saudar()
         '''),
         "linha": 2, "correcao": '    print("oi")', "saida": "oi", "indentacao": True,
         "x": "O corpo da função precisa de recuo: <code>IndentationError: expected an indented block</code>. O erro aparece na linha logo depois do <code>def</code>."},
        {"k": "conceito", "pergunta": "Onde o erro aconteceu de fato?",
         "codigo": c('''
            Traceback (most recent call last):
              File "app.py", line 8, in <module>
                print(media(notas))
              File "app.py", line 3, in media
                return sum(v) / len(v)
            ZeroDivisionError: division by zero
         '''),
         "opcoes": ["Na linha 3 de app.py, dentro da função media", "Na linha 8 de app.py", "Na primeira linha do traceback", "Dentro da função print"],
         "correta": 0,
         "x": "Leia de baixo para cima: o tipo e a mensagem do erro, depois o ponto exato onde ele ocorreu (linha 3, em <code>media</code>). A linha 8 só mostra quem chamou a função."},
    ],

    # ------------------------------------------------------------------ pytest
    "Testes simples com pytest": [
        {"k": "saida", "codigo": c('''
            def dobro(x):
                return x * 2

            assert dobro(2) == 4
            assert dobro(0) == 0
            print("todos os testes passaram")
         '''),
         "opcoes": ["todos os testes passaram", "True\nTrue\ntodos os testes passaram", "AssertionError", "(nada aparece)"],
         "correta": 0,
         "x": "Um <code>assert</code> que dá certo não mostra nada. Ele só se manifesta quando a condição é falsa."},
        {"k": "saida", "codigo": c('''
            def maior(a, b):
                return a if a > b else b

            print("teste 1")
            assert maior(3, 5) == 5
            print("teste 2")
            assert maior(-1, -4) == -4
            print("teste 3")
         '''),
         "opcoes": ["teste 1\nteste 2\nAssertionError", "teste 1\nteste 2\nteste 3", "teste 1\nAssertionError", "AssertionError"],
         "correta": 0,
         "x": "O segundo assert falha: <code>maior(-1, -4)</code> é -1. Aqui o errado é o teste, não a função. Quando um teste falha, confira os dois lados."},
        {"k": "saida", "codigo": c('''
            import math
            print(0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
         '''),
         "opcoes": ["False True", "True True", "False False", "True False"],
         "correta": 0,
         "x": "<code>0.1 + 0.2</code> dá <code>0.30000000000000004</code>, por causa de como o computador guarda decimais. Para comparar floats em testes, use <code>math.isclose</code> (ou <code>pytest.approx</code>)."},
        {"k": "saida", "codigo": c('''
            def dividir(a, b):
                if b == 0:
                    raise ValueError("b não pode ser zero")
                return a / b

            try:
                dividir(1, 0)
                print("não levantou erro: teste falhou")
            except ValueError:
                print("levantou ValueError: teste passou")
         '''),
         "opcoes": ["levantou ValueError: teste passou", "não levantou erro: teste falhou", "ZeroDivisionError", "ValueError"],
         "correta": 0,
         "x": "Também se testa o caso de erro: a função deve recusar a entrada inválida. No pytest, isso se escreve com <code>with pytest.raises(ValueError):</code>."},
        {"k": "lacuna", "pergunta": "Complete o teste do caso de borda (texto vazio) para todos os asserts passarem.",
         "codigo": c('''
            def primeira_letra(texto):
                if texto == "":
                    return ""
                return texto[0]

            assert primeira_letra("Ana") == "A"
            assert primeira_letra("") == ____
            print("ok")
         '''),
         "opcoes": ['""', '"A"', "None", "0"], "correta": 0, "saida": "ok",
         "x": "Caso de borda é a entrada no limite: texto vazio, lista vazia, zero. É onde os bugs costumam morar, por isso vale um teste só para ele."},
        {"k": "lacuna", "pergunta": "Este programa imita o pytest: procura as funções pelo começo do nome e roda cada uma. Complete para ele achar os dois testes.",
         "codigo": c('''
            def test_soma():
                assert 1 + 1 == 2

            def test_texto():
                assert "a" * 3 == "aaa"

            testes = [f for nome, f in list(globals().items()) if nome.startswith("____")]
            for t in testes:
                t()
            print(len(testes), "testes passaram")
         '''),
         "opcoes": ["test_", "teste_", "Test", "test_soma"], "correta": 0, "saida": "2 testes passaram",
         "x": "O pytest roda sozinho toda função que começa com <code>test_</code>, em arquivos <code>test_*.py</code>. Com outro nome, o teste simplesmente não roda."},
        {"k": "erro", "pergunta": "O teste falhou e revelou um bug na função. Em qual linha ele está?",
         "codigo": c('''
            def area_quadrado(lado):
                return lado * 2

            assert area_quadrado(3) == 9
            print("passou")
         '''),
         "linha": 2, "correcao": "    return lado * lado", "saida": "passou",
         "x": "Área do quadrado é lado × lado. <code>lado * 2</code> dá 6, e o <code>AssertionError</code> avisou antes que o erro chegasse a alguém."},
        {"k": "erro", "pergunta": "A função está certa, mas o teste falha. Em qual linha está o problema?",
         "codigo": c('''
            import math

            def media(v):
                return sum(v) / len(v)

            assert media([0.1, 0.2]) == 0.15
            print("passou")
         '''),
         "linha": 6, "correcao": "assert math.isclose(media([0.1, 0.2]), 0.15)", "saida": "passou",
         "x": "A média dá <code>0.15000000000000002</code>. Comparar floats com <code>==</code> é frágil; <code>math.isclose</code> aceita a diferença minúscula."},
        {"k": "conceito", "pergunta": "Qual arquivo e qual função o pytest encontra e roda sozinho?",
         "opcoes": ["<code>test_calculos.py</code> com <code>def test_soma():</code>", "<code>calculos.py</code> com <code>def soma():</code>", "<code>testes.txt</code> com os casos escritos", "<code>main.py</code> com <code>def verificar():</code>"],
         "correta": 0,
         "x": "Por padrão o pytest procura arquivos <code>test_*.py</code> e, dentro deles, funções <code>test_*</code>. Basta rodar <code>pytest</code> na pasta."},
        {"k": "conceito", "pergunta": "Para uma função que calcula a média de uma lista, qual destes é um caso de borda?",
         "opcoes": ["A lista vazia", "A lista <code>[4, 6]</code>", "A lista <code>[1, 2, 3]</code>", "Uma lista com 10 números"],
         "correta": 0,
         "x": "Lista vazia daria divisão por zero. Decida o que a função deve fazer nesse caso (erro claro ou 0) e escreva um teste para isso."},
    ],

    # ------------------------------------------------------------------ Lambda
    "Lambda, map e filter": [
        {"k": "saida", "codigo": c('''
            dobro = lambda x: x * 2
            print(dobro(7))
         '''),
         "opcoes": ["14", "7", "x * 2", "<lambda>"],
         "correta": 0,
         "x": "<code>lambda x: x * 2</code> é uma função de uma linha: recebe x e devolve x * 2, sem precisar de <code>return</code>."},
        {"k": "saida", "codigo": c('''
            nums = [1, 2, 3, 4, 5, 6]
            pares = list(filter(lambda n: n % 2 == 0, nums))
            print(pares)
         '''),
         "opcoes": ["[2, 4, 6]", "[1, 3, 5]", "[False, True, False, True, False, True]", "[0, 0, 0]"],
         "correta": 0,
         "x": "<code>filter</code> fica só com os itens para os quais a função devolve <code>True</code>. Quem transforma cada item é o <code>map</code>."},
        {"k": "saida", "codigo": c('''
            r = map(lambda x: x + 1, [1, 2, 3])
            print(type(r).__name__)
            print(list(r))
         '''),
         "opcoes": ["map\n[2, 3, 4]", "list\n[2, 3, 4]", "map\n[1, 2, 3]", "[2, 3, 4]\n[2, 3, 4]"],
         "correta": 0,
         "x": "<code>map</code> não devolve uma lista: devolve um objeto preguiçoso, que calcula sob demanda. <code>list()</code> força o cálculo de todos os itens."},
        {"k": "saida", "codigo": c('''
            alunos = [("Ana", 8.5), ("Bia", 9.7), ("Caio", 7.0)]
            melhor = sorted(alunos, key=lambda a: a[1], reverse=True)[0]
            print(melhor[0])
         '''),
         "opcoes": ["Bia", "Ana", "Caio", "9.7"],
         "correta": 0,
         "x": "<code>key=lambda a: a[1]</code> ordena pela nota; <code>reverse=True</code> põe a maior primeiro. O <code>[0]</code> pega a melhor dupla e <code>melhor[0]</code>, o nome."},
        {"k": "saida", "codigo": c('''
            m = map(str.upper, ["a", "b"])
            print(list(m))
            print(list(m))
         '''),
         "opcoes": ["['A', 'B']\n[]", "['A', 'B']\n['A', 'B']", "['a', 'b']\n[]", "[]\n[]"],
         "correta": 0,
         "x": "O resultado de <code>map</code> só pode ser percorrido uma vez. Na segunda, já está esgotado. Se for usar de novo, guarde como lista."},
        {"k": "lacuna", "pergunta": "Complete para ordenar as palavras pelo tamanho.",
         "codigo": c('''
            palavras = ["banana", "uva", "abacaxi"]
            print(sorted(palavras, key=____))
         '''),
         "opcoes": ["len", "len()", "str", "lambda p: p"], "correta": 0, "saida": "['uva', 'banana', 'abacaxi']",
         "x": "<code>key</code> recebe a função em si, sem parênteses. O <code>sorted</code> a chama em cada item e ordena pelos resultados (3, 6 e 7 letras)."},
        {"k": "lacuna", "pergunta": "Complete a lambda para o programa mostrar <code>25</code>.",
         "codigo": c('''
            quadrado = lambda x____ x ** 2
            print(quadrado(5))
         '''),
         "opcoes": [":", "->", "=", "=>"], "correta": 0, "saida": "25",
         "x": "A sintaxe é <code>lambda parâmetros: expressão</code>. A seta <code>=&gt;</code> é do JavaScript."},
        {"k": "erro", "codigo": c('''
            triplo = lambda x: return x * 3
            print(triplo(4))
         '''),
         "linha": 1, "correcao": "triplo = lambda x: x * 3", "saida": "12",
         "x": "A lambda devolve a expressão sozinha; <code>return</code> ali é <code>SyntaxError</code>. Se precisar de várias linhas ou de <code>return</code>, use <code>def</code>."},
        {"k": "erro", "pergunta": "O programa deveria mostrar só os nomes preenchidos. Em qual linha está o erro?",
         "codigo": c('''
            nomes = ["Ana", "", "Bia", ""]
            validos = list(map(lambda n: n != "", nomes))
            print(validos)
         '''),
         "linha": 2, "correcao": 'validos = list(filter(lambda n: n != "", nomes))', "saida": "['Ana', 'Bia']",
         "x": "Com <code>map</code>, cada nome vira o resultado do teste (<code>[True, False, True, False]</code>). Para escolher itens, a função certa é <code>filter</code>."},
        {"k": "conceito", "pergunta": "As duas linhas dobram os números de <code>nums</code>. Qual a comunidade Python costuma preferir?",
         "codigo": "a = list(map(lambda x: x * 2, nums))\nb = [x * 2 for x in nums]",
         "opcoes": ["A list comprehension (b), que se lê como uma frase", "O map com lambda (a), que é sempre mais rápido", "Nenhuma: o certo é um for com append", "As duas são proibidas pela PEP 8"],
         "correta": 0,
         "x": "Para transformar e filtrar listas, a comprehension costuma ser mais clara. <code>map</code> e <code>filter</code> brilham quando a função já existe (ex.: <code>map(str.upper, v)</code>)."},
    ],

    # ------------------------------------------------------------------ Geradores
    "Geradores e iteradores": [
        {"k": "saida", "codigo": c('''
            def contagem(n):
                while n > 0:
                    yield n
                    n -= 1

            print(list(contagem(3)))
         '''),
         "opcoes": ["[3, 2, 1]", "[1, 2, 3]", "[3]", "3"],
         "correta": 0,
         "x": "Cada <code>yield</code> entrega um valor e pausa a função; na próxima volta, ela continua de onde parou. <code>list()</code> pede todos os valores."},
        {"k": "saida", "codigo": c('''
            def cores():
                yield "vermelho"
                yield "verde"

            g = cores()
            print(next(g))
            print(next(g))
            print(next(g))
         '''),
         "opcoes": ["vermelho\nverde\nStopIteration", "vermelho\nverde\nNone", "vermelho\nvermelho\nvermelho", "vermelho\nverde\nvermelho"],
         "correta": 0,
         "x": "<code>next</code> pede o próximo valor. Quando o gerador acaba, ele avisa com <code>StopIteration</code>. O <code>for</code> trata esse aviso sozinho."},
        {"k": "saida", "codigo": c('''
            g = (x * 10 for x in range(3))
            print(sum(g))
            print(sum(g))
         '''),
         "opcoes": ["30\n0", "30\n30", "0\n30", "60\n0"],
         "correta": 0,
         "x": "Um gerador se percorre uma vez só. A primeira soma consome 0, 10 e 20; a segunda encontra o gerador vazio."},
        {"k": "saida", "codigo": c('''
            def numeros():
                for i in range(3):
                    print("gerando", i)
                    yield i

            for n in numeros():
                print("usando", n)
         '''),
         "opcoes": ["gerando 0\nusando 0\ngerando 1\nusando 1\ngerando 2\nusando 2", "gerando 0\ngerando 1\ngerando 2\nusando 0\nusando 1\nusando 2", "usando 0\nusando 1\nusando 2", "gerando 0\ngerando 1\ngerando 2"],
         "correta": 0,
         "x": "Avaliação preguiçosa: cada valor é gerado só quando o <code>for</code> pede. Gera um, usa um. Por isso um gerador não precisa guardar todos os itens na memória."},
        {"k": "saida", "codigo": c('''
            it = iter([10, 20])
            print(next(it), next(it))
         '''),
         "opcoes": ["10 20", "10 10", "[10, 20]", "StopIteration"],
         "correta": 0,
         "x": "<code>iter()</code> cria um iterador sobre a lista, e cada <code>next</code> avança um item. É o que o <code>for</code> faz por baixo."},
        {"k": "lacuna", "pergunta": "Complete para a função virar um gerador dos números pares.",
         "codigo": c('''
            def pares(limite):
                for n in range(0, limite, 2):
                    ____ n

            print(list(pares(7)))
         '''),
         "opcoes": ["yield", "return", "print", "pass"], "correta": 0, "saida": "[0, 2, 4, 6]",
         "x": "<code>yield</code> entrega um valor e continua depois. <code>return</code> encerraria a função no primeiro número."},
        {"k": "lacuna", "pergunta": "Complete para criar uma expressão geradora (sem montar a lista na memória).",
         "codigo": c('''
            quadrados = ____x * x for x in range(4))
            print(sum(quadrados))
         '''),
         "opcoes": ["(", "[", "{", ""], "correta": 0, "saida": "14",
         "x": "Com parênteses, <code>(x * x for x in ...)</code> é a versão preguiçosa da list comprehension. 0 + 1 + 4 + 9 = 14."},
        {"k": "erro", "codigo": c('''
            g = (n * 2 for n in range(5))
            print(g[0])
         '''),
         "linha": 2, "correcao": "print(next(g))", "saida": "0",
         "x": "Gerador não tem índice: <code>TypeError: 'generator' object is not subscriptable</code>. Peça o próximo valor com <code>next</code>, ou transforme em lista."},
        {"k": "erro", "pergunta": "O programa deveria mostrar o maior e o menor número. Em qual linha está o erro?",
         "codigo": c('''
            numeros = (n for n in [3, 1, 2])
            print(max(numeros))
            print(min(numeros))
         '''),
         "linha": 1, "correcao": "numeros = [n for n in [3, 1, 2]]", "saida": "3\n1",
         "x": "O <code>max</code> consome o gerador inteiro, e o <code>min</code> recebe um gerador vazio: <code>ValueError</code>. Se vai percorrer mais de uma vez, use uma lista."},
        {"k": "conceito", "pergunta": "Você precisa somar os valores de um arquivo de 50 GB. Por que percorrer com um gerador (ou linha a linha) em vez de montar uma lista?",
         "opcoes": ["Ele entrega um valor por vez, sem carregar o arquivo inteiro na memória", "Porque listas não aceitam números grandes", "Porque o gerador lê o arquivo mais de uma vez", "Porque a soma de uma lista dá resultado errado"],
         "correta": 0,
         "x": "Uma lista com 50 GB de dados não cabe na memória da maioria dos computadores. O gerador processa um item, descarta e passa ao próximo."},
    ],

    # ------------------------------------------------------------------ Decoradores
    "Decoradores (noção)": [
        {"k": "saida", "codigo": c('''
            def gritar(f):
                def nova():
                    return f().upper() + "!"
                return nova

            @gritar
            def ola():
                return "oi"

            print(ola())
         '''),
         "opcoes": ["OI!", "oi", "oi!", "OI"],
         "correta": 0,
         "x": "O decorador troca <code>ola</code> pela função <code>nova</code>, que chama a original e muda o resultado."},
        {"k": "saida", "codigo": c('''
            def registrar(f):
                print("registrando", f.__name__)
                return f

            @registrar
            def somar(a, b):
                return a + b

            print(somar(2, 3))
         '''),
         "opcoes": ["registrando somar\n5", "5", "5\nregistrando somar", "registrando somar\nregistrando somar\n5"],
         "correta": 0,
         "x": "O decorador roda uma vez, quando a função é definida (o <code>@</code> é aplicado ali). Depois, cada chamada usa o que ele devolveu."},
        {"k": "saida", "codigo": c('''
            def contar(f):
                def nova(*args):
                    nova.vezes += 1
                    return f(*args)
                nova.vezes = 0
                return nova

            @contar
            def dobro(x):
                return 2 * x

            dobro(1)
            dobro(2)
            dobro(3)
            print(dobro.vezes)
         '''),
         "opcoes": ["3", "1", "0", "6"],
         "correta": 0,
         "x": "Cada chamada passa por <code>nova</code>, que soma 1 no contador antes de chamar a original. Decorador é ótimo para medir, registrar e contar."},
        {"k": "saida", "codigo": c('''
            def duplicar(f):
                def nova(x):
                    return f(f(x))
                return nova

            def mais_um(x):
                return x + 1

            mais_dois = duplicar(mais_um)
            print(mais_dois(5))
         '''),
         "opcoes": ["7", "6", "12", "10"],
         "correta": 0,
         "x": "Sem o <code>@</code>, dá para ver o que acontece: o decorador recebe uma função e devolve outra. <code>@duplicar</code> em cima de um <code>def</code> é só um atalho para isso."},
        {"k": "saida", "codigo": c('''
            def log(f):
                def nova(*args, **kwargs):
                    print("chamando", f.__name__, args, kwargs)
                    return f(*args, **kwargs)
                return nova

            @log
            def potencia(b, e=2):
                return b ** e

            print(potencia(3, e=3))
         '''),
         "opcoes": ["chamando potencia (3,) {'e': 3}\n27", "chamando potencia 3 3\n27", "27", "chamando potencia (3, 3) {}\n27"],
         "correta": 0,
         "x": "<code>*args</code> junta os argumentos de posição numa tupla, e <code>**kwargs</code> os nomeados num dicionário. Assim o decorador serve para qualquer função."},
        {"k": "lacuna", "pergunta": "Complete para aplicar o decorador e o programa mostrar <code>tchau!</code>.",
         "codigo": c('''
            def exclamar(f):
                def nova():
                    return f() + "!"
                return nova

            ____exclamar
            def tchau():
                return "tchau"

            print(tchau())
         '''),
         "opcoes": ["@", "#", "&", "*"], "correta": 0, "saida": "tchau!",
         "x": "<code>@exclamar</code> logo acima do <code>def</code> equivale a escrever <code>tchau = exclamar(tchau)</code> depois dele."},
        {"k": "lacuna", "pergunta": "Complete: o decorador deve devolver a função embrulhada.",
         "codigo": c('''
            def dobrar_resultado(f):
                def nova(x):
                    return f(x) * 2
                return ____

            @dobrar_resultado
            def quadrado(x):
                return x * x

            print(quadrado(3))
         '''),
         "opcoes": ["nova", "nova()", "f", "f(x)"], "correta": 0, "saida": "18",
         "x": "O decorador devolve a função <code>nova</code> (sem chamar). Ela passa a ocupar o lugar de <code>quadrado</code>: 3 × 3 = 9, dobrado = 18."},
        {"k": "erro", "pergunta": "O programa deveria mostrar o aviso e depois <code>4.0</code>, mas mostra <code>None</code>. Em qual linha está o erro?",
         "codigo": c('''
            def avisar(f):
                def nova(x):
                    print("calculando...")
                    f(x)
                return nova

            @avisar
            def raiz(x):
                return x ** 0.5

            print(raiz(16))
         '''),
         "linha": 4, "correcao": "        return f(x)", "saida": "calculando...\n4.0",
         "x": "A embrulhada chama a original, mas joga fora o resultado. Sem <code>return</code>, ela devolve <code>None</code>. Erro comum ao escrever decoradores."},
        {"k": "erro", "codigo": c('''
            def simples(f):
                def nova():
                    return f()
                return nova()

            @simples
            def ola():
                return "olá"

            print(ola())
         '''),
         "linha": 4, "correcao": "    return nova", "saida": "olá",
         "x": "<code>return nova()</code> chama a função na hora e devolve o texto <code>\"olá\"</code>. Aí <code>ola</code> vira um texto, e <code>ola()</code> dá <code>TypeError: 'str' object is not callable</code>."},
        {"k": "conceito", "pergunta": "Onde você vai encontrar decoradores no mundo da IA?",
         "opcoes": ["Em rotas de API (<code>@app.get</code> no FastAPI), testes (<code>@pytest.fixture</code>) e no PyTorch (<code>@torch.no_grad()</code>)", "Só em programas antigos", "Apenas em páginas HTML", "Em nenhum lugar: são só teoria"],
         "correta": 0,
         "x": "Saber ler <code>@algo</code> como \"esta função recebe um comportamento extra\" é o que importa no dia a dia."},
    ],

    # ------------------------------------------------------------------ Tipagem
    "Tipagem, dataclasses e Pydantic": [
        {"k": "saida", "codigo": c('''
            from dataclasses import dataclass

            @dataclass
            class Ponto:
                x: int
                y: int

            p = Ponto(1, 2)
            print(p)
         '''),
         "opcoes": ["Ponto(x=1, y=2)", "<Ponto object>", "(1, 2)", "{'x': 1, 'y': 2}"],
         "correta": 0,
         "x": "O <code>@dataclass</code> escreve sozinho o <code>__init__</code> e um <code>print</code> legível, a partir dos campos anotados."},
        {"k": "saida", "codigo": c('''
            from dataclasses import dataclass

            @dataclass
            class Item:
                nome: str
                preco: float

            print(Item("café", 10.0) == Item("café", 10.0))
         '''),
         "opcoes": ["True", "False", "TypeError", "None"],
         "correta": 0,
         "x": "A dataclass compara campo a campo. Numa classe comum, dois objetos diferentes com os mesmos valores dariam <code>False</code>."},
        {"k": "saida", "codigo": c('''
            from dataclasses import dataclass

            @dataclass
            class Produto:
                nome: str
                estoque: int

            p = Produto("lápis", "muitos")
            print(p.estoque)
         '''),
         "opcoes": ["muitos", "TypeError", "0", "ValueError"],
         "correta": 0,
         "x": "Dataclass não valida tipos: o <code>int</code> é só uma dica. Para conferir em tempo de execução (dados de API, de usuário, de LLM), use o Pydantic."},
        {"k": "saida", "codigo": c('''
            from dataclasses import dataclass, field

            @dataclass
            class Turma:
                nome: str
                alunos: list = field(default_factory=list)

            a = Turma("A")
            b = Turma("B")
            a.alunos.append("Ana")
            print(a.alunos, b.alunos)
         '''),
         "opcoes": ["['Ana'] []", "['Ana'] ['Ana']", "[] []", "ValueError"],
         "correta": 0,
         "x": "<code>default_factory=list</code> cria uma lista nova para cada objeto. Assim, mexer na turma A não muda a turma B."},
        {"k": "lacuna", "pergunta": "Complete para transformar a classe numa dataclass.",
         "codigo": c('''
            from dataclasses import dataclass

            ____
            class Cor:
                r: int
                g: int
                b: int

            print(Cor(255, 0, 0))
         '''),
         "opcoes": ["@dataclass", "@field", "dataclass", "@Cor"], "correta": 0, "saida": "Cor(r=255, g=0, b=0)",
         "x": "O decorador <code>@dataclass</code> fica logo acima da classe. Sem ele, a classe não ganha o <code>__init__</code> que recebe os três números."},
        {"k": "lacuna", "pergunta": "Complete para cada carrinho ter a própria lista de itens.",
         "codigo": c('''
            from dataclasses import dataclass, field

            @dataclass
            class Carrinho:
                itens: list = ____

            c1, c2 = Carrinho(), Carrinho()
            c1.itens.append("pão")
            print(len(c2.itens))
         '''),
         "opcoes": ["field(default_factory=list)", "[]", "list", "field(default=[])"], "correta": 0, "saida": "0",
         "x": "A dataclass recusa uma lista como valor padrão (<code>ValueError</code>), justamente para evitar listas compartilhadas. O jeito certo é <code>field(default_factory=list)</code>."},
        {"k": "erro", "codigo": c('''
            from dataclasses import dataclass, field

            @dataclass
            class Playlist:
                nome: str
                musicas: list = []

            p = Playlist("Estudo")
            print(p.musicas)
         '''),
         "linha": 6, "correcao": "    musicas: list = field(default_factory=list)", "saida": "[]",
         "x": "<code>ValueError: mutable default &lt;class 'list'&gt; for field musicas is not allowed</code>. A dataclass impede o erro clássico da lista compartilhada."},
        {"k": "erro", "codigo": c('''
            from dataclasses import dataclass

            @dataclass
            class Aluno:
                nome: str = "sem nome"
                nota: float

            print(Aluno("Ana", 9.0))
         '''),
         "linha": 5, "correcao": "    nome: str", "saida": "Aluno(nome='Ana', nota=9.0)",
         "x": "Como nos parâmetros de função, campos com valor padrão vêm depois dos obrigatórios: <code>TypeError: non-default argument 'nota' follows default argument</code>."},
        {"k": "conceito", "pergunta": "O que acontece ao rodar este código?",
         "codigo": c('''
            from pydantic import BaseModel

            class Usuario(BaseModel):
                nome: str
                idade: int

            Usuario(nome="Ana", idade="vinte")
         '''),
         "opcoes": ["Dá <code>ValidationError</code>: \"vinte\" não é um inteiro válido", "Cria o usuário com idade \"vinte\"", "A idade vira 20", "A idade vira 0"],
         "correta": 0,
         "x": "O Pydantic confere os dados ao criar o objeto. Um texto como <code>\"20\"</code> ele converte para 20, mas <code>\"vinte\"</code> não dá, e o erro diz qual campo falhou."},
        {"k": "conceito", "pergunta": "Um LLM devolveu um JSON que vai virar um pedido no seu sistema. O que fazer antes de usar?",
         "opcoes": ["Validar com um modelo do Pydantic e tratar o erro se vier fora do formato", "Usar direto, porque o LLM segue o formato pedido", "Converter para texto e salvar", "Pedir ao LLM para conferir a própria resposta"],
         "correta": 0,
         "x": "Todo dado de fora (API, usuário, LLM) passa por validação na entrada. Um campo faltando ou com o tipo errado é barrado ali, e não no meio do sistema."},
    ],

    # ------------------------------------------------------------------ datetime
    "datetime": [
        {"k": "saida", "codigo": c('''
            from datetime import date
            d = date(2025, 3, 15)
            print(d.strftime("%d/%m/%Y"))
         '''),
         "opcoes": ["15/03/2025", "2025-03-15", "03/15/2025", "15/3/2025"],
         "correta": 0,
         "x": "<code>strftime</code> transforma a data em texto no formato pedido: <code>%d</code> dia, <code>%m</code> mês, <code>%Y</code> ano com 4 dígitos."},
        {"k": "saida", "codigo": c('''
            from datetime import date, timedelta
            prova = date(2025, 12, 25)
            print(prova + timedelta(days=10))
         '''),
         "opcoes": ["2026-01-04", "2025-12-35", "2025-01-04", "TypeError"],
         "correta": 0,
         "x": "Somar um <code>timedelta</code> já cuida da virada de mês e de ano. O <code>print</code> de uma data usa o formato ano-mês-dia."},
        {"k": "saida", "codigo": c('''
            from datetime import datetime
            dt = datetime.strptime("31/01/2025 14:30", "%d/%m/%Y %H:%M")
            print(dt.month, dt.hour)
         '''),
         "opcoes": ["1 14", "31 14", "1 30", "14 1"],
         "correta": 0,
         "x": "<code>strptime</code> lê o texto seguindo o formato, peça por peça. Depois, cada parte vira um atributo: <code>.month</code>, <code>.hour</code>…"},
        {"k": "saida", "codigo": c('''
            from datetime import date
            inicio = date(2025, 1, 1)
            fim = date(2025, 3, 1)
            print((fim - inicio).days)
         '''),
         "opcoes": ["59", "60", "2", "61"],
         "correta": 0,
         "x": "Subtrair datas dá um <code>timedelta</code>, e <code>.days</code> mostra quantos dias há entre elas: 31 de janeiro + 28 de fevereiro (2025 não é bissexto)."},
        {"k": "saida", "codigo": c('''
            from datetime import date
            print(date(2025, 11, 28).weekday())
         '''),
         "opcoes": ["4", "5", "28", "6"],
         "correta": 0,
         "x": "<code>weekday()</code> conta a partir de segunda = 0. Então 4 é sexta-feira."},
        {"k": "lacuna", "pergunta": "Complete o formato para mostrar a data no jeito brasileiro.",
         "codigo": c('''
            from datetime import date
            d = date(2025, 7, 9)
            print(d.strftime("____"))
         '''),
         "opcoes": ["%d/%m/%Y", "%m/%d/%Y", "%d/%M/%Y", "%D/%M/%Y"], "correta": 0, "saida": "09/07/2025",
         "x": "Atenção às maiúsculas: <code>%m</code> é mês e <code>%M</code> é minuto. Trocar os dois é um erro clássico."},
        {"k": "lacuna", "pergunta": "Complete para voltar duas semanas a partir de 10/01/2025.",
         "codigo": c('''
            from datetime import date, timedelta
            hoje = date(2025, 1, 10)
            print(hoje - timedelta(____=2))
         '''),
         "opcoes": ["weeks", "days", "months", "semanas"], "correta": 0, "saida": "2024-12-27",
         "x": "<code>timedelta</code> aceita <code>weeks</code>, <code>days</code>, <code>hours</code>, <code>minutes</code>… mas não <code>months</code>, porque meses têm tamanhos diferentes."},
        {"k": "erro", "codigo": c('''
            from datetime import date
            entrega = "2025-05-20"
            hoje = date(2025, 5, 10)
            print((entrega - hoje).days)
         '''),
         "linha": 2, "correcao": "entrega = date(2025, 5, 20)", "saida": "10",
         "x": "Texto não é data, mesmo parecendo uma: <code>TypeError</code>. Crie a data com <code>date(...)</code> ou converta o texto com <code>strptime</code> / <code>date.fromisoformat</code>."},
        {"k": "erro", "codigo": c('''
            from datetime import datetime
            d = datetime.strptime("25/12/2025", "%Y-%m-%d")
            print(d.year)
         '''),
         "linha": 2, "correcao": 'd = datetime.strptime("25/12/2025", "%d/%m/%Y")', "saida": "2025",
         "x": "O formato precisa descrever o texto exatamente como ele é. Aqui o texto é dia/mês/ano com barras: <code>ValueError: time data ... does not match format</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>strftime</code> e <code>strptime</code>?",
         "opcoes": ["<code>strftime</code> transforma data em texto (f de format); <code>strptime</code> lê um texto e transforma em data (p de parse)", "São a mesma função com nomes diferentes", "<code>strftime</code> lê texto e <code>strptime</code> gera texto", "Uma é para datas e a outra só para horários"],
         "correta": 0,
         "x": "Truque para lembrar: f de formatar (data → texto), p de \"parsear\", ler (texto → data). As duas usam os mesmos códigos <code>%d</code>, <code>%m</code>, <code>%Y</code>…"},
    ],
}
