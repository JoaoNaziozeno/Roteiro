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
         "porques": ["", "PascalCase (cada palavra com maiúscula) é o padrão para classes, e não para funções.", "camelCase é o costume do JavaScript; no Python, funções usam snake_case.", "MAIÚSCULAS com sublinhado são para constantes."],
         "passos": ["A PEP 8 é o guia de estilo oficial do Python.",
                    "Para funções e variáveis, ela pede snake_case: minúsculas, com <code>_</code> entre as palavras.",
                    "<code>calcular_media</code> segue o padrão."],
         "x": "Funções e variáveis em <code>snake_case</code>: minúsculas, com <code>_</code> entre as palavras. <code>calcularMedia</code> (camelCase) é o costume do JavaScript, não do Python."},
        {"k": "conceito", "pergunta": "Você vai criar uma classe que representa um modelo de linguagem. Qual nome segue a PEP 8?",
         "opcoes": ["<code>ModeloLinguagem</code>", "<code>modelo_linguagem</code>", "<code>MODELO_LINGUAGEM</code>", "<code>modeloLinguagem</code>"],
         "correta": 0,
         "porques": ["", "snake_case é para funções e variáveis; classes usam PascalCase.", "MAIÚSCULAS são para constantes.", "camelCase não é usado para classes no Python: ele começa com minúscula."],
         "passos": ["Pela PEP 8, nomes de classe usam PascalCase.",
                    "Cada palavra começa com maiúscula, e não há sublinhado.",
                    "<code>ModeloLinguagem</code> segue o padrão."],
         "x": "Classes em <code>PascalCase</code>: cada palavra com inicial maiúscula, sem <code>_</code>. É assim que <code>DataFrame</code> e <code>BaseModel</code> são escritos."},
        {"k": "conceito", "pergunta": "Uma taxa fixa que nunca muda no programa deve ser escrita como:",
         "opcoes": ["<code>TAXA_JUROS = 0.05</code>", "<code>taxaJuros = 0.05</code>", "<code>TaxaJuros = 0.05</code>", "<code>taxa_juros = 0.05</code>"],
         "correta": 0,
         "porques": ["", "camelCase não aparece no padrão da PEP 8.", "PascalCase é para classes.", "snake_case minúsculo é para variáveis que mudam; constantes vão em maiúsculas."],
         "passos": ["Constantes são valores que o programa não deve mudar.",
                    "A PEP 8 pede que sejam escritas em MAIÚSCULAS, com <code>_</code>.",
                    "<code>TAXA_JUROS = 0.05</code> avisa a quem lê que esse valor é fixo."],
         "x": "Constantes ficam em MAIÚSCULAS. O Python não impede a mudança, mas o nome avisa quem lê: \"não mexa nisso\"."},
        {"k": "conceito", "pergunta": "Qual linha está no estilo da PEP 8?",
         "opcoes": ["<code>total = preco * quantidade</code>", "<code>total=preco*quantidade</code>", "<code>total =preco *quantidade</code>", "<code>Total = Preco * Quantidade</code>"],
         "correta": 0,
         "porques": ["", "Sem espaços em volta do <code>=</code> e dos operadores, a linha fica apertada e difícil de ler.", "Os espaços precisam ser simétricos: um de cada lado.", "Variáveis vão em snake_case minúsculo; iniciais maiúsculas sugerem classes."],
         "passos": ["A PEP 8 pede um espaço de cada lado da atribuição e dos operadores.",
                    "Variáveis vão em minúsculas.",
                    "<code>total = preco * quantidade</code> segue as duas regras."],
         "x": "Um espaço de cada lado do <code>=</code> e dos operadores, e nomes em minúsculas. O código fica mais fácil de ler."},
        {"k": "conceito", "pergunta": "Como a PEP 8 organiza os <code>import</code>?",
         "opcoes": ["No topo do arquivo, um por linha, em grupos: biblioteca padrão, pacotes instalados e módulos do projeto", "Perto de onde cada função é usada", "Todos numa linha só, separados por vírgula", "No fim do arquivo"],
         "correta": 0,
         "porques": ["", "Imports espalhados escondem as dependências: a PEP 8 pede todos no topo.", "Vários módulos numa linha só dificultam a leitura: um import por linha.", "No fim do arquivo, os nomes ainda não existiriam quando o código precisasse deles."],
         "passos": ["Os imports vão no topo do arquivo, logo depois da docstring do módulo.",
                    "Um por linha.",
                    "Em grupos, nesta ordem: biblioteca padrão, pacotes instalados e módulos do próprio projeto."],
         "x": "Com os imports no topo e agrupados, quem abre o arquivo vê de cara do que o código depende."},
        {"k": "conceito", "pergunta": "Qual tamanho máximo de linha a PEP 8 recomenda?",
         "opcoes": ["79 caracteres", "40 caracteres", "200 caracteres", "Não há recomendação"],
         "correta": 0,
         "porques": ["", "40 caracteres obrigariam a quebrar quase toda linha.", "200 caracteres não cabem lado a lado na tela, nem numa revisão.", "Há recomendação, sim: 79 caracteres."],
         "passos": ["A PEP 8 recomenda no máximo 79 caracteres por linha.",
                    "Linhas curtas cabem em duas colunas lado a lado, como nas revisões de código.",
                    "Ferramentas como o Black usam 88, e cada projeto pode ajustar o limite."],
         "x": "Linhas curtas cabem lado a lado na tela e nas revisões de código. Formatadores como o Black usam 88 por padrão, e muitos projetos ajustam o limite."},
        {"k": "conceito", "pergunta": "Qual é o jeito recomendado de testar se algo é <code>None</code>?",
         "codigo": "if resultado == None:\n    print(\"vazio\")",
         "opcoes": ["<code>if resultado is None:</code>", "<code>if resultado == None:</code> (como está)", "<code>if resultado = None:</code>", "<code>if None(resultado):</code>"],
         "correta": 0,
         "porques": ["", "<code>== None</code> funciona quase sempre, mas a PEP 8 pede <code>is</code>, que compara a identidade e não pode ser enganado.", "<code>=</code> atribui e não pode ficar num if: SyntaxError.", "None não é uma função: <code>None(resultado)</code> dá TypeError."],
         "passos": ["None é um objeto único no Python: só existe um.",
                    "Para conferir se algo é esse objeto, compare a identidade: <code>is</code>.",
                    "<code>if resultado is None:</code> é a forma recomendada."],
         "x": "<code>None</code> é um objeto único, então a PEP 8 pede <code>is</code> / <code>is not</code>. <code>==</code> até funciona quase sempre, mas pode ser enganado por objetos que redefinem a igualdade."},
        {"k": "conceito", "pergunta": "Como deixar este teste no estilo recomendado?",
         "codigo": "if pronto == True:\n    enviar()",
         "opcoes": ["<code>if pronto:</code>", "<code>if pronto == \"True\":</code>", "<code>if pronto is \"True\":</code>", "<code>if True == pronto == True:</code>"],
         "correta": 0,
         "porques": ["", "<code>\"True\"</code>, entre aspas, é um texto, e não o booleano: a comparação dá False.", "Comparar com um texto, e ainda com is, está errado duas vezes.", "Repetir a comparação só complica: o if já testa o valor."],
         "passos": ["O <code>if</code> testa se a condição é verdadeira.",
                    "pronto já é True ou False.",
                    "Então <code>if pronto:</code> basta; o <code>== True</code> é redundante."],
         "x": "O <code>if</code> já testa se o valor é verdadeiro. Comparar com <code>True</code> é redundante."},
        {"k": "conceito", "pergunta": "Para que serve rodar um formatador como o Black ou o Ruff no projeto?",
         "opcoes": ["Deixar o estilo igual em todo o código, automaticamente, sem discussão manual", "Encontrar erros de lógica", "Deixar o código mais rápido", "Traduzir o código para outra linguagem"],
         "correta": 0,
         "porques": ["", "O formatador mexe só na aparência; erros de lógica pedem testes.", "A formatação não muda o desempenho: o código faz exatamente o mesmo.", "Ele não traduz nada: o código continua sendo Python."],
         "passos": ["Um formatador reescreve o código num estilo padrão: espaços, quebras de linha e aspas.",
                    "Rodando em todo o projeto, o estilo fica uniforme, sem discussão.",
                    "A atenção da equipe vai para a lógica."],
         "x": "O formatador cuida de espaços, quebras e aspas. Você e a equipe gastam a atenção com o que importa: a lógica."},
        {"k": "conceito", "pergunta": "Quantas linhas em branco a PEP 8 pede entre duas funções no nível do arquivo?",
         "opcoes": ["2", "0", "1", "5"],
         "correta": 0,
         "porques": ["", "Sem linhas em branco, as funções ficam coladas e difíceis de separar visualmente.", "Uma linha em branco separa os métodos dentro de uma classe; entre funções do arquivo, são duas.", "Cinco é exagero: o padrão é 2."],
         "passos": ["No nível do arquivo, funções e classes são separadas por 2 linhas em branco.",
                    "Dentro de uma classe, os métodos são separados por 1.",
                    "Os formatadores aplicam essa regra sozinhos."],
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
         "porques": ["", "O primeiro print mostra a docstring, guardada em <code>__doc__</code>.", "A função tem docstring, então <code>__doc__</code> não é None.", "<code>/</code> sempre devolve float: 4 · 5 / 2 = 10.0."],
         "passos": ["<code>area.__doc__</code> é a docstring: <code>Área do triângulo.</code>",
                    "<code>area(4, 5)</code> = 4 · 5 / 2 = 10.0.",
                    "Cada print sai numa linha."],
         "x": "A docstring fica disponível enquanto o programa roda, em <code>__doc__</code>. É ela que o <code>help()</code> e os editores mostram quando você passa o mouse sobre a função."},
        {"k": "saida", "codigo": c('''
            def dobro(x):
                resultado = x * 2
                """Devolve o dobro de x."""
                return resultado

            print(dobro.__doc__)
         '''),
         "opcoes": ["None", "Devolve o dobro de x.", "dobro", "SyntaxError"],
         "correta": 0,
         "porques": ["", "A string não está na primeira linha do corpo: não vira docstring.", "<code>__doc__</code> guarda a documentação, e não o nome.", "Uma string solta no meio da função é válida: só é ignorada."],
         "passos": ["Só a primeira linha do corpo da função vira docstring.",
                    "Aqui, a primeira linha é <code>resultado = x * 2</code>; a string vem depois e é só uma expressão solta.",
                    "Sem docstring, <code>__doc__</code> é <code>None</code>."],
         "x": "Só a primeira linha do corpo vira docstring. Um texto solto no meio da função é ignorado, então <code>__doc__</code> fica <code>None</code>."},
        {"k": "saida", "codigo": c('''
            def somar(a: int, b: int) -> int:
                return a + b

            print(somar("4", "2"))
         '''),
         "opcoes": ["42", "6", "TypeError", "None"],
         "correta": 0,
         "porques": ["", "Isso aconteceria com números. Aqui chegaram textos.", "As dicas de tipo não são conferidas quando o programa roda.", "A função devolve o resultado de a + b."],
         "passos": ["As dicas <code>: int</code> e <code>-&gt; int</code> só documentam: o Python não as confere ao rodar.",
                    "A função recebe os textos \"4\" e \"2\".",
                    "<code>\"4\" + \"2\"</code> junta os textos: <code>42</code>."],
         "x": "Dicas de tipo documentam e ajudam o editor e ferramentas como o mypy, mas o Python não as confere ao rodar: <code>\"4\" + \"2\"</code> junta os textos."},
        {"k": "saida", "codigo": c('''
            x = 5
            # x = 10
            print(x)  # mostra o valor
         '''),
         "opcoes": ["5", "10", "5 # mostra o valor", "(nada aparece)"],
         "correta": 0,
         "porques": ["", "A linha <code># x = 10</code> é comentário: não roda.", "O comentário depois do print não faz parte da saída: o Python o ignora.", "O print roda normalmente e mostra o valor de x."],
         "passos": ["<code>x = 5</code> roda.",
                    "A linha 2 começa com <code>#</code>: é comentário e não roda.",
                    "O print mostra 5; o <code># mostra o valor</code> é ignorado."],
         "x": "Comentários são para quem lê o código, e não para o Python. Transformar uma linha em comentário é um jeito rápido de desativá-la enquanto você testa."},
        {"k": "lacuna", "pergunta": "Complete para mostrar a documentação guardada na função.",
         "codigo": c('''
            def pi_aprox():
                """Devolve 3.14."""
                return 3.14

            print(pi_aprox.____)
         '''),
         "opcoes": ["__doc__", "doc", "__name__", "help"], "correta": 0, "saida": "Devolve 3.14.",
         "porques": ["", "O atributo tem dois sublinhados de cada lado: <code>__doc__</code>. <code>doc</code> não existe.", "<code>__name__</code> guarda o nome da função, pi_aprox.", "<code>help</code> é uma função do Python, e não um atributo da sua função."],
         "passos": ["A docstring é guardada no atributo <code>__doc__</code>.",
                    "<code>pi_aprox.__doc__</code> é <code>Devolve 3.14.</code>",
                    "O print mostra esse texto."],
         "x": "Atributos com dois sublinhados dos dois lados (os “dunder”) são do próprio Python: <code>__doc__</code>, <code>__name__</code>, <code>__init__</code>. Eles guardam informações e comportamentos especiais."},
        {"k": "lacuna", "pergunta": "Complete a dica de tipo do retorno para o programa rodar e mostrar <code>8.5</code>.",
         "codigo": c('''
            def media(notas: list[float]) ____ float:
                return sum(notas) / len(notas)

            print(media([8.0, 9.0]))
         '''),
         "opcoes": ["->", "=>", ":", "="], "correta": 0, "saida": "8.5",
         "porques": ["", "<code>=&gt;</code> é de outras linguagens (como o JavaScript); no Python, a seta do retorno é <code>-&gt;</code>.", "Um segundo dois-pontos ali não é válido: SyntaxError.", "<code>=</code> não indica tipo de retorno: SyntaxError."],
         "passos": ["O tipo do retorno vem entre os parênteses e os dois-pontos, depois de uma seta.",
                    "A seta é <code>-&gt;</code>: <code>def media(...) -&gt; float:</code>.",
                    "A função roda normalmente: (8.0 + 9.0) / 2 = 8.5."],
         "x": "O tipo do retorno vem depois de <code>-&gt;</code>, antes dos dois pontos. Lê-se: \"recebe uma lista de floats e devolve um float\"."},
        {"k": "erro", "codigo": c('''
            total = 10 + 5
            // soma os dois valores
            print(total)
         '''),
         "linha": 2, "correcao": "# soma os dois valores", "saida": "15",
         "passos": ["Na linha 2, <code>//</code> foi usado como comentário, um costume de outras linguagens.",
                    "No Python, <code>//</code> é a divisão inteira: a linha vira um código inválido, e dá <code>SyntaxError</code>.",
                    "Com <code>#</code>, a linha vira comentário, e o programa mostra 15."],
         "x": "Em Python, comentário começa com <code>#</code>. O <code>//</code> é a divisão inteira, então a linha vira um código inválido: <code>SyntaxError</code>."},
        {"k": "erro", "codigo": c('''
            def saudar(nome):
                """Cumprimenta a pessoa pelo nome.
                return "Olá, " + nome

            print(saudar("Ana"))
         '''),
         "linha": 2, "correcao": '    """Cumprimenta a pessoa pelo nome."""', "saida": "Olá, Ana",
         "passos": ["Na linha 2, a docstring abre com três aspas, mas não fecha.",
                    "O resto do arquivo vira parte do texto, até acabar: <code>SyntaxError</code>.",
                    "Fechando as aspas na mesma linha, a função roda e mostra <code>Olá, Ana</code>."],
         "x": "As três aspas da docstring nunca fecham: o resto do arquivo vira parte do texto, e o Python acusa <code>SyntaxError</code> (texto entre aspas triplas sem fim)."},
        {"k": "conceito", "pergunta": "Qual comentário é mais útil para esta linha?",
         "codigo": "taxa = 0.0",
         "opcoes": ["<code># zerada porque o cliente é isento (contrato de 2024)</code>", "<code># define a taxa como zero</code>", "<code># variável taxa</code>", "<code># taxa = 0.0</code>"],
         "correta": 0,
         "porques": ["", "Repete o que o código já diz, sem explicar o motivo.", "Só repete o nome da variável: não acrescenta nada.", "Copia a própria linha: é ruído, e não explicação."],
         "passos": ["O código já mostra o que acontece: a taxa vira 0.",
                    "O que falta é o motivo, que não dá para adivinhar lendo o código.",
                    "O bom comentário explica o porquê: o cliente é isento pelo contrato."],
         "x": "O código já diz <b>o que</b> acontece. O bom comentário explica <b>por que</b>, aquilo que ninguém adivinharia lendo o código."},
        {"k": "conceito", "pergunta": "O que uma boa docstring de função informa?",
         "opcoes": ["O que a função faz, o que recebe e o que devolve", "Quem escreveu e em que dia", "Cada linha do código, explicada", "O nome da função, repetido"],
         "correta": 0,
         "porques": ["", "Autor e data ficam no histórico do Git, e não na docstring.", "Explicar linha por linha é tarefa de comentários (quando necessário); a docstring explica o uso.", "O nome já está no def; repeti-lo não informa nada."],
         "passos": ["A docstring é o manual de uso da função.",
                    "Ela diz o que a função faz, que argumentos recebe e o que devolve.",
                    "Assim, quem chama não precisa ler o corpo da função."],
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
         "porques": ["", "Caio é o <code>nomes[2]</code>: as posições começam em 0.", "<code>KeyError</code> é de dicionário; em lista, posição inexistente é IndexError.", "O Python não devolve None para posições que não existem: quebra com erro."],
         "passos": ["A lista tem 3 itens, nas posições 0, 1 e 2.",
                    "<code>nomes[3]</code> pede a posição 3, que não existe.",
                    "O Python para com <code>IndexError: list index out of range</code>."],
         "x": "Três itens têm índices 0, 1 e 2. O índice 3 não existe: <code>IndexError: list index out of range</code>."},
        {"k": "saida", "codigo": c('''
            idade = 20
            print("Idade: " + idade)
         '''),
         "opcoes": ["TypeError", "Idade: 20", "ValueError", "NameError"],
         "correta": 0,
         "porques": ["", "O <code>+</code> não converte o número em texto sozinho: dá erro.", "<code>ValueError</code> é para valores inválidos de um tipo certo; aqui o problema é misturar tipos.", "Todas as variáveis existem: o erro é de tipo, e não de nome."],
         "passos": ["<code>\"Idade: \"</code> é texto, e <code>idade</code> é o número 20.",
                    "O <code>+</code> entre texto e número não é permitido.",
                    "O Python para com <code>TypeError</code>."],
         "x": "Texto + número não se juntam: <code>TypeError</code>. Use <code>str(idade)</code>, uma vírgula no print ou uma f-string."},
        {"k": "saida", "codigo": c('''
            print(int("3.5"))
         '''),
         "opcoes": ["ValueError", "3", "3.5", "TypeError"],
         "correta": 0,
         "porques": ["", "<code>int(3.5)</code> (número) daria 3, mas aqui é um texto com ponto.", "<code>int</code> sempre devolve um inteiro.", "O tipo (texto) é aceito; o problema é o conteúdo."],
         "passos": ["<code>int()</code> converte textos que representam números inteiros.",
                    "<code>\"3.5\"</code> tem ponto decimal: não é um inteiro escrito.",
                    "O Python para com <code>ValueError</code>."],
         "x": "<code>int()</code> aceita textos como <code>\"3\"</code>, mas não <code>\"3.5\"</code>: <code>ValueError</code>. Para esse caso, <code>float(\"3.5\")</code>."},
        {"k": "saida", "codigo": c('''
            lista = [3, 1, 2]
            lista.push(4)
            print(lista)
         '''),
         "opcoes": ["AttributeError", "[3, 1, 2, 4]", "NameError", "TypeError"],
         "correta": 0,
         "porques": ["", "A lista do Python não tem push: o acréscimo nunca acontece.", "A variável lista existe: o erro é o método que falta.", "O problema não é o tipo do argumento, e sim o método inexistente."],
         "passos": ["<code>lista</code> é uma lista do Python.",
                    "<code>lista.push(4)</code> procura um método push, que não existe (ele é do JavaScript).",
                    "O Python para com <code>AttributeError</code>."],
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
         "porques": ["", "Para dar 60, o laço precisaria somar: <code>total += p</code>.", "10 é só o primeiro preço; a atribuição troca o valor a cada volta, e sobra o último.", "Não há erro de tipo: são todos números."],
         "passos": ["A cada volta, <code>total = p</code> substitui o valor de total.",
                    "Voltas: 10, depois 20, depois 30.",
                    "Sobra o último, <code>30</code>, sem mensagem de erro nenhuma."],
         "x": "Erro de lógica: não aparece mensagem nenhuma, só um resultado errado. <code>total = p</code> substitui o valor a cada volta; o certo é <code>total += p</code>. Para achar esse tipo de erro, mostre os valores com print."},
        {"k": "lacuna", "pergunta": "Complete para o print mostrar o nome e o valor da variável (truque de depuração).",
         "codigo": c('''
            x = 7
            y = x * 3
            print(f"{y____}")
         '''),
         "opcoes": ["=", "", ":", "!"], "correta": 0, "saida": "y=21",
         "porques": ["", "<code>{y}</code> mostra só o valor, 21, sem o nome.", "<code>{y:}</code> é um formato vazio: mostra só o valor, 21.", "<code>!</code> pede uma conversão (como <code>!r</code>); sozinho, é SyntaxError."],
         "passos": ["Numa f-string, um <code>=</code> no fim da expressão mostra o nome e o valor.",
                    "<code>{y=}</code> vira <code>y=21</code>.",
                    "Funciona com qualquer expressão, como <code>{x * 3=}</code>."],
         "x": "Numa f-string, <code>{y=}</code> mostra <code>y=21</code>: nome e valor de uma vez. Ótimo para espalhar prints enquanto procura um erro."},
        {"k": "lacuna", "pergunta": "A pessoa digita 5. Complete para conferir o tipo do que foi lido (um passo comum na depuração).",
         "codigo": c('''
            valor = input("Valor: ")
            print(type(valor).____)
         '''), "entradas": ["5"],
         "opcoes": ["__name__", "name", "__doc__", "type"], "correta": 0, "saida": "Valor: 5\nstr",
         "porques": ["", "O atributo é <code>__name__</code>, com dois sublinhados de cada lado.", "<code>__doc__</code> é a documentação inteira da classe str, e não o nome do tipo.", "Tipos não têm um atributo type: AttributeError."],
         "passos": ["<code>input()</code> devolve o que foi digitado como texto: <code>\"5\"</code>.",
                    "<code>type(valor)</code> é a classe str.",
                    "<code>.__name__</code> dá o nome dela: <code>str</code>."],
         "x": "<code>type(x).__name__</code> mostra o tipo em uma palavra. Aqui revela a causa de muito erro: <code>input()</code> sempre devolve texto."},
        {"k": "erro", "codigo": c('''
            quantidade = 3
            preco = 2.5
            total = quantidade * preço
            print(total)
         '''),
         "linha": 3, "correcao": "total = quantidade * preco", "saida": "7.5",
         "passos": ["Na linha 2, a variável foi criada como <code>preco</code>, sem cedilha.",
                    "Na linha 3, <code>preço</code>, com cedilha, é outro nome, que não existe: <code>NameError</code>.",
                    "Com <code>preco</code>, sai 7.5."],
         "x": "<code>preço</code> (com ç) e <code>preco</code> são nomes diferentes: <code>NameError: name 'preço' is not defined</code>. A mensagem diz exatamente qual nome não existe."},
        {"k": "erro", "codigo": c('''
            def saudar():
            print("oi")

            saudar()
         '''),
         "linha": 2, "correcao": '    print("oi")', "saida": "oi", "indentacao": True,
         "passos": ["Depois de <code>def saudar():</code>, o corpo precisa vir recuado.",
                    "Na linha 2, o print está sem recuo: <code>IndentationError</code>.",
                    "Recuando o print, a função roda e mostra <code>oi</code>."],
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
         "porques": ["", "A linha 8 é de onde a função foi chamada; o erro aconteceu dentro dela.", "A primeira linha só anuncia o traceback; o ponto do erro é o último arquivo e linha listados.", "O print só chamou media; o erro foi na divisão, dentro de media."],
         "passos": ["Leia o traceback de baixo para cima.",
                    "A última linha diz o tipo do erro: <code>ZeroDivisionError</code>.",
                    "Logo acima está onde ele aconteceu: app.py, linha 3, dentro de media."],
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
         "porques": ["", "Um assert que passa não imprime nada, nem True.", "dobro(2) é 4, e dobro(0) é 0: os dois asserts passam.", "O print da última linha roda, porque os dois asserts passaram."],
         "passos": ["<code>assert dobro(2) == 4</code>: 4 == 4, e passa em silêncio.",
                    "<code>assert dobro(0) == 0</code>: 0 == 0, e passa em silêncio.",
                    "O programa chega ao print: <code>todos os testes passaram</code>."],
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
         "porques": ["", "<code>maior(-1, -4)</code> é −1, e não −4: o segundo assert falha antes do teste 3.", "O primeiro assert passa (maior(3, 5) é 5), então o teste 2 é impresso.", "Os prints antes do assert que falha já rodaram: teste 1 e teste 2 aparecem."],
         "passos": ["Sai <code>teste 1</code>, e <code>maior(3, 5) == 5</code> passa.",
                    "Sai <code>teste 2</code>; <code>maior(-1, -4)</code> é −1, e −1 == −4 é falso.",
                    "O assert dispara <code>AssertionError</code>, e o teste 3 não aparece."],
         "x": "O segundo assert falha: <code>maior(-1, -4)</code> é -1. Aqui o errado é o teste, não a função. Quando um teste falha, confira os dois lados."},
        {"k": "saida", "codigo": c('''
            import math
            print(0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
         '''),
         "opcoes": ["False True", "True True", "False False", "True False"],
         "correta": 0,
         "porques": ["", "<code>0.1 + 0.2</code> dá 0.30000000000000004: a igualdade exata falha.", "<code>math.isclose</code> aceita diferenças minúsculas: dá True.", "Está invertido: o == falha, e o isclose passa."],
         "passos": ["O computador guarda 0.1 e 0.2 em binário, com um erro minúsculo.",
                    "A soma dá 0.30000000000000004: <code>== 0.3</code> é False.",
                    "<code>math.isclose</code> compara com tolerância: True."],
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
         "porques": ["", "A função levanta o erro antes de chegar ao print.", "A função confere o b antes de dividir: o erro é o ValueError do raise, e não o da divisão.", "O ValueError é capturado pelo except, que mostra a mensagem."],
         "passos": ["<code>dividir(1, 0)</code>: b == 0, então a função levanta <code>ValueError</code>.",
                    "O print do try é pulado.",
                    "O <code>except ValueError</code> captura e mostra <code>levantou ValueError: teste passou</code>."],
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
         "porques": ["", "Para o texto vazio, a função devolve \"\", e não \"A\".", "A função devolve o texto vazio, e não None: \"\" == None é falso.", "A função devolve um texto: \"\" == 0 é falso."],
         "passos": ["Para texto vazio, a função devolve <code>\"\"</code> (o if da linha 2).",
                    "O teste precisa comparar com o mesmo valor: <code>== \"\"</code>.",
                    "Os dois asserts passam, e sai <code>ok</code>."],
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
         "porques": ["", "Os nomes começam com test_, em inglês; teste_ não pega nenhum.", "O Python diferencia maiúsculas: Test não casa com test_.", "test_soma pega só um dos testes: o test_texto fica de fora."],
         "passos": ["O programa procura funções cujo nome começa com um prefixo.",
                    "As duas funções de teste começam com <code>test_</code>.",
                    "Com esse prefixo, as duas são achadas e rodadas: <code>2 testes passaram</code>."],
         "x": "O pytest roda sozinho toda função que começa com <code>test_</code>, em arquivos <code>test_*.py</code>. Com outro nome, o teste simplesmente não roda."},
        {"k": "erro", "pergunta": "O teste falhou e revelou um bug na função. Em qual linha ele está?",
         "codigo": c('''
            def area_quadrado(lado):
                return lado * 2

            assert area_quadrado(3) == 9
            print("passou")
         '''),
         "linha": 2, "correcao": "    return lado * lado", "saida": "passou",
         "passos": ["O teste espera 9 para lado 3, que é a área: 3 × 3.",
                    "Na linha 2, <code>lado * 2</code> dá 6: o assert falha com <code>AssertionError</code>.",
                    "Com <code>lado * lado</code>, o teste passa."],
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
         "passos": ["A função calcula (0.1 + 0.2) / 2 = 0.15000000000000002.",
                    "Na linha 6, a comparação exata com 0.15 falha: <code>AssertionError</code>.",
                    "Com <code>math.isclose</code>, a diferença minúscula é aceita, e sai <code>passou</code>."],
         "x": "A média dá <code>0.15000000000000002</code>. Comparar floats com <code>==</code> é frágil; <code>math.isclose</code> aceita a diferença minúscula."},
        {"k": "conceito", "pergunta": "Qual arquivo e qual função o pytest encontra e roda sozinho?",
         "opcoes": ["<code>test_calculos.py</code> com <code>def test_soma():</code>", "<code>calculos.py</code> com <code>def soma():</code>", "<code>testes.txt</code> com os casos escritos", "<code>main.py</code> com <code>def verificar():</code>"],
         "correta": 0,
         "porques": ["", "Sem o prefixo test_ no arquivo e na função, o pytest não os reconhece como testes.", "O pytest roda código Python, e não arquivos de texto.", "Nem o arquivo nem a função seguem o padrão test_."],
         "passos": ["Por padrão, o pytest procura arquivos <code>test_*.py</code> (ou <code>*_test.py</code>).",
                    "Dentro deles, roda as funções que começam com <code>test_</code>.",
                    "<code>test_calculos.py</code> com <code>def test_soma():</code> segue os dois padrões."],
         "x": "Por padrão o pytest procura arquivos <code>test_*.py</code> e, dentro deles, funções <code>test_*</code>. Basta rodar <code>pytest</code> na pasta."},
        {"k": "conceito", "pergunta": "Para uma função que calcula a média de uma lista, qual destes é um caso de borda?",
         "opcoes": ["A lista vazia", "A lista <code>[4, 6]</code>", "A lista <code>[1, 2, 3]</code>", "Uma lista com 10 números"],
         "correta": 0,
         "porques": ["", "É um caso comum, no meio do caminho: não testa nenhum limite.", "Também é um caso típico, que a função trata sem dificuldade.", "O tamanho não faz dele um caso de borda: a conta é a mesma."],
         "passos": ["Caso de borda é a entrada no limite do que a função aceita.",
                    "Para uma média, o limite é a lista vazia: não há números para dividir.",
                    "A conta daria 0 / 0, então vale um teste só para esse caso."],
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
         "porques": ["", "7 é o argumento; a lambda devolve o dobro.", "O print mostra o resultado da chamada, e não o código da lambda.", "Isso seria o nome da função; com <code>dobro(7)</code>, ela é chamada e devolve 14."],
         "passos": ["<code>lambda x: x * 2</code> cria uma função que recebe x e devolve x * 2.",
                    "Ela foi guardada no nome <code>dobro</code>.",
                    "<code>dobro(7)</code> devolve 14."],
         "x": "A lambda é uma função anônima de uma expressão só: o valor da expressão é devolvido automaticamente. Ela brilha quando passada direto como argumento, como no <code>key=</code> do sorted."},
        {"k": "saida", "codigo": c('''
            nums = [1, 2, 3, 4, 5, 6]
            pares = list(filter(lambda n: n % 2 == 0, nums))
            print(pares)
         '''),
         "opcoes": ["[2, 4, 6]", "[1, 3, 5]", "[False, True, False, True, False, True]", "[0, 0, 0]"],
         "correta": 0,
         "porques": ["", "O teste é <code>n % 2 == 0</code>: ficam os pares, e não os ímpares.", "O filter não troca os itens pelo resultado do teste: só escolhe quais ficam.", "O filter devolve os itens originais, e não os restos."],
         "passos": ["Para cada n, a lambda testa <code>n % 2 == 0</code>.",
                    "O filter mantém só os itens com True: 2, 4 e 6.",
                    "<code>list()</code> monta a lista: <code>[2, 4, 6]</code>."],
         "x": "<code>filter</code> fica só com os itens para os quais a função devolve <code>True</code>. Quem transforma cada item é o <code>map</code>."},
        {"k": "saida", "codigo": c('''
            r = map(lambda x: x + 1, [1, 2, 3])
            print(type(r).__name__)
            print(list(r))
         '''),
         "opcoes": ["map\n[2, 3, 4]", "list\n[2, 3, 4]", "map\n[1, 2, 3]", "[2, 3, 4]\n[2, 3, 4]"],
         "correta": 0,
         "porques": ["", "O map devolve um objeto map, e não uma lista: só o list() é que monta a lista.", "A lambda soma 1 a cada item: 2, 3 e 4.", "O primeiro print mostra o nome do tipo, e não os valores."],
         "passos": ["<code>map(...)</code> devolve um objeto do tipo map, preguiçoso: ainda não calculou nada.",
                    "<code>type(r).__name__</code> é <code>map</code>.",
                    "<code>list(r)</code> calcula cada item: <code>[2, 3, 4]</code>."],
         "x": "<code>map</code> não devolve uma lista: devolve um objeto preguiçoso, que calcula sob demanda. <code>list()</code> força o cálculo de todos os itens."},
        {"k": "saida", "codigo": c('''
            alunos = [("Ana", 8.5), ("Bia", 9.7), ("Caio", 7.0)]
            melhor = sorted(alunos, key=lambda a: a[1], reverse=True)[0]
            print(melhor[0])
         '''),
         "opcoes": ["Bia", "Ana", "Caio", "9.7"],
         "correta": 0,
         "porques": ["", "Ana tem 8.5; a ordenação decrescente põe a maior nota, 9.7, primeiro.", "Caio tem a menor nota: com reverse=True, ele fica por último.", "<code>melhor[0]</code> é o nome; a nota seria <code>melhor[1]</code>."],
         "passos": ["<code>key=lambda a: a[1]</code> ordena pela nota, a posição 1 de cada dupla.",
                    "<code>reverse=True</code> põe a maior primeiro: Bia (9.7), Ana (8.5) e Caio (7.0).",
                    "<code>[0]</code> pega a dupla da Bia, e <code>melhor[0]</code> é o nome: <code>Bia</code>."],
         "x": "<code>key=lambda a: a[1]</code> ordena pela nota; <code>reverse=True</code> põe a maior primeiro. O <code>[0]</code> pega a melhor dupla e <code>melhor[0]</code>, o nome."},
        {"k": "saida", "codigo": c('''
            m = map(str.upper, ["a", "b"])
            print(list(m))
            print(list(m))
         '''),
         "opcoes": ["['A', 'B']\n[]", "['A', 'B']\n['A', 'B']", "['a', 'b']\n[]", "[]\n[]"],
         "correta": 0,
         "porques": ["", "O map só pode ser percorrido uma vez: na segunda, já está esgotado.", "<code>str.upper</code> põe as letras em maiúsculas.", "A primeira leitura funciona e traz os dois itens."],
         "passos": ["<code>map(str.upper, ...)</code> transforma cada texto em maiúsculas, sob demanda.",
                    "O 1º <code>list(m)</code> consome tudo: <code>['A', 'B']</code>.",
                    "O 2º encontra o map esgotado: <code>[]</code>."],
         "x": "O resultado de <code>map</code> só pode ser percorrido uma vez. Na segunda, já está esgotado. Se for usar de novo, guarde como lista."},
        {"k": "lacuna", "pergunta": "Complete para ordenar as palavras pelo tamanho.",
         "codigo": c('''
            palavras = ["banana", "uva", "abacaxi"]
            print(sorted(palavras, key=____))
         '''),
         "opcoes": ["len", "len()", "str", "lambda p: p"], "correta": 0, "saida": "['uva', 'banana', 'abacaxi']",
         "porques": ["", "<code>len()</code>, com parênteses, chama a função na hora, sem argumento: TypeError.", "<code>str</code> devolve a própria palavra: a ordem fica alfabética.", "<code>lambda p: p</code> também devolve a própria palavra: ordem alfabética."],
         "passos": ["<code>key</code> recebe uma função, que o sorted aplica a cada item.",
                    "Com <code>len</code>, os tamanhos são uva 3, banana 6 e abacaxi 7.",
                    "Ordenando por eles: <code>['uva', 'banana', 'abacaxi']</code>."],
         "x": "<code>key</code> recebe a função em si, sem parênteses. O <code>sorted</code> a chama em cada item e ordena pelos resultados (3, 6 e 7 letras)."},
        {"k": "lacuna", "pergunta": "Complete a lambda para o programa mostrar <code>25</code>.",
         "codigo": c('''
            quadrado = lambda x____ x ** 2
            print(quadrado(5))
         '''),
         "opcoes": [":", "->", "=", "=>"], "correta": 0, "saida": "25",
         "porques": ["", "<code>-&gt;</code> indica o tipo do retorno num def; na lambda, é SyntaxError.", "<code>=</code> não separa os parâmetros do corpo: SyntaxError.", "<code>=&gt;</code> é a seta das funções do JavaScript: no Python, é SyntaxError."],
         "passos": ["A forma da lambda é <code>lambda parâmetros: expressão</code>.",
                    "<code>lambda x: x ** 2</code> devolve o quadrado.",
                    "<code>quadrado(5)</code> = 25."],
         "x": "A sintaxe é <code>lambda parâmetros: expressão</code>. A seta <code>=&gt;</code> é do JavaScript."},
        {"k": "erro", "codigo": c('''
            triplo = lambda x: return x * 3
            print(triplo(4))
         '''),
         "linha": 1, "correcao": "triplo = lambda x: x * 3", "saida": "12",
         "passos": ["Na linha 1, a lambda tem um <code>return</code>.",
                    "A lambda devolve a expressão sozinha, e o return ali é <code>SyntaxError</code>.",
                    "Com <code>lambda x: x * 3</code>, sai 12."],
         "x": "A lambda devolve a expressão sozinha; <code>return</code> ali é <code>SyntaxError</code>. Se precisar de várias linhas ou de <code>return</code>, use <code>def</code>."},
        {"k": "erro", "pergunta": "O programa deveria mostrar só os nomes preenchidos. Em qual linha está o erro?",
         "codigo": c('''
            nomes = ["Ana", "", "Bia", ""]
            validos = list(map(lambda n: n != "", nomes))
            print(validos)
         '''),
         "linha": 2, "correcao": 'validos = list(filter(lambda n: n != "", nomes))', "saida": "['Ana', 'Bia']",
         "passos": ["O objetivo é escolher os nomes preenchidos, e não transformá-los.",
                    "Na linha 2, o <code>map</code> troca cada nome pelo resultado do teste: <code>[True, False, True, False]</code>.",
                    "Com <code>filter</code>, ficam só os nomes que passam: <code>['Ana', 'Bia']</code>."],
         "x": "Com <code>map</code>, cada nome vira o resultado do teste (<code>[True, False, True, False]</code>). Para escolher itens, a função certa é <code>filter</code>."},
        {"k": "conceito", "pergunta": "As duas linhas dobram os números de <code>nums</code>. Qual a comunidade Python costuma preferir?",
         "codigo": "a = list(map(lambda x: x * 2, nums))\nb = [x * 2 for x in nums]",
         "opcoes": ["A list comprehension (b), que se lê como uma frase", "O map com lambda (a), que é sempre mais rápido", "Nenhuma: o certo é um for com append", "As duas são proibidas pela PEP 8"],
         "correta": 0,
         "porques": ["", "Não é sempre mais rápido; com lambda, costuma até ser um pouco mais lento que a comprehension.", "O for com append funciona, mas é mais longo; a comprehension faz o mesmo numa linha clara.", "A PEP 8 não proíbe nenhuma das duas."],
         "passos": ["As duas linhas produzem a mesma lista.",
                    "A comprehension se lê como uma frase: “x * 2 para cada x em nums”.",
                    "Por isso a comunidade costuma preferi-la; map e filter ficam para quando a função já existe."],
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
         "porques": ["", "A contagem começa em n e desce: 3, 2, 1.", "O yield não encerra a função: ela continua e entrega os outros valores.", "<code>list()</code> pede todos os valores e monta uma lista."],
         "passos": ["<code>contagem(3)</code> cria um gerador; nada roda ainda.",
                    "<code>list()</code> pede os valores: o laço entrega 3, depois 2, depois 1, pausando a cada yield.",
                    "Com n = 0, o laço acaba: <code>[3, 2, 1]</code>."],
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
         "porques": ["", "Quando o gerador acaba, o next não devolve None: levanta StopIteration.", "Cada next avança: o gerador não repete o primeiro valor.", "O gerador não recomeça sozinho: depois do último yield, ele termina."],
         "passos": ["1º <code>next(g)</code>: roda até o primeiro yield, <code>vermelho</code>.",
                    "2º: continua até o segundo, <code>verde</code>.",
                    "3º: não há mais yield, e o gerador termina com <code>StopIteration</code>."],
         "x": "<code>next</code> pede o próximo valor. Quando o gerador acaba, ele avisa com <code>StopIteration</code>. O <code>for</code> trata esse aviso sozinho."},
        {"k": "saida", "codigo": c('''
            g = (x * 10 for x in range(3))
            print(sum(g))
            print(sum(g))
         '''),
         "opcoes": ["30\n0", "30\n30", "0\n30", "60\n0"],
         "correta": 0,
         "porques": ["", "O gerador é consumido pela primeira soma: na segunda, está vazio.", "A primeira soma pega os valores; a segunda é que fica vazia.", "Os valores são 0, 10 e 20, que somam 30."],
         "passos": ["O gerador produz 0, 10 e 20 (x * 10, para x de 0 a 2).",
                    "A 1ª soma consome tudo: 30.",
                    "A 2ª encontra o gerador esgotado: a soma de nada, 0."],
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
         "porques": ["", "O gerador não gera tudo antes: produz um valor só quando o for pede o próximo.", "Os prints de dentro do gerador também rodam, a cada valor gerado.", "Os prints do for também rodam, depois de cada valor gerado."],
         "passos": ["O for pede o 1º valor: o gerador imprime <code>gerando 0</code> e entrega 0.",
                    "O for imprime <code>usando 0</code> e pede o próximo.",
                    "O vaivém se repete para 1 e 2: gerando e usando, alternados."],
         "x": "Avaliação preguiçosa: cada valor é gerado só quando o <code>for</code> pede. Gera um, usa um. Por isso um gerador não precisa guardar todos os itens na memória."},
        {"k": "saida", "codigo": c('''
            it = iter([10, 20])
            print(next(it), next(it))
         '''),
         "opcoes": ["10 20", "10 10", "[10, 20]", "StopIteration"],
         "correta": 0,
         "porques": ["", "Cada next avança o iterador: o segundo devolve 20.", "next devolve um item por vez, e não a lista.", "Há dois itens e dois next: o iterador não chega a se esgotar."],
         "passos": ["<code>iter([10, 20])</code> cria um iterador sobre a lista.",
                    "O 1º <code>next</code> devolve 10; o 2º, 20.",
                    "O print mostra <code>10 20</code>."],
         "x": "<code>iter()</code> cria um iterador sobre a lista, e cada <code>next</code> avança um item. É o que o <code>for</code> faz por baixo."},
        {"k": "lacuna", "pergunta": "Complete para a função virar um gerador dos números pares.",
         "codigo": c('''
            def pares(limite):
                for n in range(0, limite, 2):
                    ____ n

            print(list(pares(7)))
         '''),
         "opcoes": ["yield", "return", "print", "pass"], "correta": 0, "saida": "[0, 2, 4, 6]",
         "porques": ["", "<code>return n</code> encerra a função no primeiro número e devolve 0; <code>list(0)</code> dá TypeError.", "<code>print n</code>, sem parênteses, é SyntaxError.", "<code>pass</code> não aceita nada depois: <code>pass n</code> é SyntaxError."],
         "passos": ["Uma função com <code>yield</code> vira um gerador.",
                    "A cada volta, <code>yield n</code> entrega o par atual e pausa.",
                    "<code>list()</code> junta tudo: <code>[0, 2, 4, 6]</code>."],
         "x": "<code>yield</code> entrega um valor e continua depois. <code>return</code> encerraria a função no primeiro número."},
        {"k": "lacuna", "pergunta": "Complete para criar uma expressão geradora (sem montar a lista na memória).",
         "codigo": c('''
            quadrados = ____x * x for x in range(4))
            print(sum(quadrados))
         '''),
         "opcoes": ["(", "[", "{", ""], "correta": 0, "saida": "14",
         "porques": ["", "Com <code>[</code>, seria uma list comprehension, mas a linha fecha com <code>)</code>: os delimitadores não combinam (SyntaxError).", "Com <code>{</code>, seria um conjunto, mas a linha fecha com <code>)</code>: SyntaxError.", "Sem nada, sobra um <code>)</code> sem par: SyntaxError."],
         "passos": ["A linha termina com <code>)</code>, então ela precisa abrir com <code>(</code>.",
                    "<code>(x * x for x in range(4))</code> é uma expressão geradora.",
                    "A soma consome 0 + 1 + 4 + 9 = <code>14</code>."],
         "x": "Com parênteses, <code>(x * x for x in ...)</code> é a versão preguiçosa da list comprehension. 0 + 1 + 4 + 9 = 14."},
        {"k": "erro", "codigo": c('''
            g = (n * 2 for n in range(5))
            print(g[0])
         '''),
         "linha": 2, "correcao": "print(next(g))", "saida": "0",
         "passos": ["Na linha 2, <code>g[0]</code> tenta pegar um item do gerador pela posição.",
                    "Geradores não têm índice: <code>TypeError</code>.",
                    "Com <code>next(g)</code>, vem o primeiro valor, 0."],
         "x": "Gerador não tem índice: <code>TypeError: 'generator' object is not subscriptable</code>. Peça o próximo valor com <code>next</code>, ou transforme em lista."},
        {"k": "erro", "pergunta": "O programa deveria mostrar o maior e o menor número. Em qual linha está o erro?",
         "codigo": c('''
            numeros = (n for n in [3, 1, 2])
            print(max(numeros))
            print(min(numeros))
         '''),
         "linha": 1, "correcao": "numeros = [n for n in [3, 1, 2]]", "saida": "3\n1",
         "passos": ["Na linha 1, <code>numeros</code> é um gerador, que só pode ser percorrido uma vez.",
                    "O <code>max</code> consome tudo e mostra 3; o <code>min</code> recebe um gerador vazio: <code>ValueError</code>.",
                    "Com uma lista (colchetes), dá para percorrer duas vezes: 3 e 1."],
         "x": "O <code>max</code> consome o gerador inteiro, e o <code>min</code> recebe um gerador vazio: <code>ValueError</code>. Se vai percorrer mais de uma vez, use uma lista."},
        {"k": "conceito", "pergunta": "Você precisa somar os valores de um arquivo de 50 GB. Por que percorrer com um gerador (ou linha a linha) em vez de montar uma lista?",
         "opcoes": ["Ele entrega um valor por vez, sem carregar o arquivo inteiro na memória", "Porque listas não aceitam números grandes", "Porque o gerador lê o arquivo mais de uma vez", "Porque a soma de uma lista dá resultado errado"],
         "correta": 0,
         "porques": ["", "Listas aceitam números de qualquer tamanho; o problema é a quantidade de itens.", "O gerador lê uma vez só, item por item.", "A soma da lista dá o mesmo resultado; o problema é caber na memória."],
         "passos": ["Montar uma lista com o arquivo inteiro exige 50 GB de memória.",
                    "Um gerador (ou o for direto no arquivo) entrega um valor por vez.",
                    "Cada valor é somado e descartado: a memória usada fica pequena."],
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
         "porques": ["", "O decorador troca <code>ola</code> por <code>nova</code>: o texto original não sai sem mudança.", "Faltou o <code>.upper()</code>: <code>nova</code> põe o texto em maiúsculas antes da exclamação.", "Faltou a exclamação, que <code>nova</code> soma no final."],
         "passos": ["<code>@gritar</code> faz <code>ola = gritar(ola)</code>: agora <code>ola</code> é a função <code>nova</code>.",
                    "<code>ola()</code> roda <code>nova</code>, que chama a original e recebe <code>\"oi\"</code>.",
                    "<code>\"oi\".upper() + \"!\"</code> dá <code>OI!</code>."],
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
         "porques": ["", "O print do decorador também roda, quando a função é definida.", "O decorador roda na definição, antes da chamada: o aviso sai primeiro.", "O decorador roda uma vez só; a chamada usa a função devolvida, que não imprime nada."],
         "passos": ["Na definição de <code>somar</code>, o <code>@registrar</code> roda: sai <code>registrando somar</code>.",
                    "O decorador devolve a própria <code>f</code>, sem mudança.",
                    "<code>somar(2, 3)</code> roda normalmente: <code>5</code>."],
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
         "porques": ["", "O contador soma 1 a cada chamada, e houve três.", "O contador começa em 0, mas sobe a cada chamada.", "6 seria o resultado de <code>dobro(3)</code>; o print mostra o contador."],
         "passos": ["O decorador cria <code>nova</code> com <code>nova.vezes = 0</code>, e ela passa a ser <code>dobro</code>.",
                    "Cada chamada passa por <code>nova</code>, que soma 1 antes de chamar a original.",
                    "Três chamadas: <code>dobro.vezes</code> = 3."],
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
         "porques": ["", "<code>nova</code> chama a função duas vezes, e não uma: 5 + 1 + 1.", "A função soma 1, e não dobra: aplicá-la duas vezes soma 2.", "A função soma 1 a cada vez; não multiplica o número por 2."],
         "passos": ["<code>duplicar(mais_um)</code> devolve <code>nova</code>, que faz <code>f(f(x))</code>.",
                    "<code>mais_dois(5)</code>: <code>f(5)</code> = 6.",
                    "Depois, <code>f(6)</code> = 7."],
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
         "porques": ["", "args e kwargs são impressos como tupla e dicionário, e não como números soltos.", "A linha do aviso também sai, antes do resultado.", "O <code>e=3</code> foi passado pelo nome: vai para kwargs, e não para args."],
         "passos": ["Na chamada <code>potencia(3, e=3)</code>, o 3 de posição vai para <code>args</code>: <code>(3,)</code>.",
                    "O <code>e=3</code>, nomeado, vai para <code>kwargs</code>: <code>{'e': 3}</code>.",
                    "Depois do aviso, a original calcula 3 ** 3 = <code>27</code>."],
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
         "porques": ["", "<code>#</code> transforma a linha num comentário: o decorador não é aplicado, e sai só <code>tchau</code>.", "<code>&amp;</code> não aplica decoradores: SyntaxError.", "<code>*</code> não aplica decoradores: SyntaxError."],
         "passos": ["O símbolo que aplica um decorador é <code>@</code>.",
                    "<code>@exclamar</code> faz <code>tchau = exclamar(tchau)</code>.",
                    "<code>tchau()</code> devolve <code>\"tchau\" + \"!\"</code>: <code>tchau!</code>."],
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
         "porques": ["", "<code>nova()</code> chama a função sem o x: TypeError.", "Devolver <code>f</code> deixa a função original no lugar: sai 9, sem dobrar.", "<code>x</code> não existe fora de <code>nova</code>: NameError."],
         "passos": ["O decorador precisa devolver a função embrulhada, sem chamá-la: <code>return nova</code>.",
                    "Agora <code>quadrado</code> é <code>nova</code>.",
                    "<code>quadrado(3)</code>: 3 × 3 = 9, e × 2 = <code>18</code>."],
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
         "passos": ["Na linha 4, <code>nova</code> chama <code>f(x)</code>, mas não devolve o resultado.",
                    "Sem return, a função devolve <code>None</code>, e é isso que sai.",
                    "Com <code>return f(x)</code>, sai <code>4.0</code>."],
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
         "passos": ["Na linha 4, <code>return nova()</code> chama a função na hora e devolve o texto <code>\"olá\"</code>.",
                    "Então <code>ola</code> vira um texto, e <code>ola()</code> dá <code>TypeError</code>.",
                    "Com <code>return nova</code>, sem parênteses, sai <code>olá</code>."],
         "x": "<code>return nova()</code> chama a função na hora e devolve o texto <code>\"olá\"</code>. Aí <code>ola</code> vira um texto, e <code>ola()</code> dá <code>TypeError: 'str' object is not callable</code>."},
        {"k": "conceito", "pergunta": "Onde você vai encontrar decoradores no mundo da IA?",
         "opcoes": ["Em rotas de API (<code>@app.get</code> no FastAPI), testes (<code>@pytest.fixture</code>) e no PyTorch (<code>@torch.no_grad()</code>)", "Só em programas antigos", "Apenas em páginas HTML", "Em nenhum lugar: são só teoria"],
         "correta": 0,
         "porques": ["", "Decoradores são usados em código novo, inclusive nas bibliotecas de IA.", "HTML não tem decoradores; eles são do Python.", "São usados todo dia, nas rotas de API, nos testes e no PyTorch."],
         "passos": ["No FastAPI, <code>@app.get</code> liga uma função a uma rota.",
                    "No pytest, <code>@pytest.fixture</code> marca dados de teste reutilizáveis.",
                    "No PyTorch, <code>@torch.no_grad()</code> desliga o cálculo de gradientes."],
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
         "porques": ["", "Esse seria o print de uma classe comum; a dataclass escreve um print legível.", "A dataclass mostra o nome da classe e os campos, e não só os valores.", "O objeto não é um dicionário: o print mostra o nome da classe."],
         "passos": ["<code>@dataclass</code> lê os campos anotados: x e y.",
                    "Ele cria o <code>__init__</code> (que recebe 1 e 2) e o <code>__repr__</code>.",
                    "O print mostra <code>Ponto(x=1, y=2)</code>."],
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
         "porques": ["", "Isso aconteceria numa classe comum; a dataclass compara os campos.", "Comparar dataclasses é permitido.", "A comparação devolve um bool, e não None."],
         "passos": ["São dois objetos diferentes, mas com os mesmos campos.",
                    "A dataclass cria um <code>__eq__</code> que compara campo a campo.",
                    "Nome e preço iguais: <code>True</code>."],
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
         "porques": ["", "A dataclass não confere os tipos: a anotação <code>int</code> é só uma dica.", "O valor guardado é o que foi passado, e não 0.", "Nada valida o campo, então nenhum erro é levantado."],
         "passos": ["A dataclass usa as anotações para criar o <code>__init__</code>, mas não as confere.",
                    "O texto <code>\"muitos\"</code> é guardado em <code>estoque</code> do jeito que veio.",
                    "O print mostra <code>muitos</code>."],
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
         "porques": ["", "<code>default_factory</code> cria uma lista nova para cada turma: a B não é afetada.", "O append coloca Ana na lista da turma A.", "<code>field(default_factory=list)</code> é o jeito permitido de usar uma lista como padrão."],
         "passos": ["Cada Turma ganha a própria lista vazia, criada pelo <code>default_factory</code>.",
                    "O append coloca Ana só na lista da turma A.",
                    "Sai <code>['Ana'] []</code>."],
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
         "porques": ["", "<code>field</code> não foi importado, e não é usado acima da classe: NameError.", "Sem o <code>@</code>, a linha não aplica nada; a classe não ganha o <code>__init__</code>, e <code>Cor(255, 0, 0)</code> dá TypeError.", "<code>Cor</code> ainda não existe nessa linha: NameError."],
         "passos": ["<code>@dataclass</code> fica logo acima da classe.",
                    "Ele cria o <code>__init__</code> com r, g e b.",
                    "O print mostra <code>Cor(r=255, g=0, b=0)</code>."],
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
         "porques": ["", "A dataclass recusa uma lista como valor padrão: ValueError.", "<code>list</code> sozinho vira o padrão do campo (o próprio tipo), e não uma lista: <code>len(list)</code> dá TypeError.", "<code>field(default=[])</code> ainda usa uma lista compartilhada, e a dataclass recusa: ValueError."],
         "passos": ["Uma lista como padrão seria compartilhada por todos os carrinhos.",
                    "<code>field(default_factory=list)</code> chama <code>list()</code> para cada carrinho novo.",
                    "O pão vai só para c1, e a lista de c2 continua com <code>0</code> itens."],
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
         "passos": ["Na linha 6, o campo usa uma lista <code>[]</code> como valor padrão.",
                    "A dataclass recusa padrões mutáveis: <code>ValueError</code>.",
                    "Com <code>field(default_factory=list)</code>, cada playlist ganha a sua lista, e sai <code>[]</code>."],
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
         "passos": ["Na linha 5, <code>nome</code> tem valor padrão, e <code>nota</code>, depois dele, não tem.",
                    "Campo obrigatório depois de campo com padrão é proibido: <code>TypeError</code>.",
                    "Tirando o padrão de <code>nome</code>, sai <code>Aluno(nome='Ana', nota=9.0)</code>."],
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
         "porques": ["", "O Pydantic confere os tipos e não aceita o texto como idade.", "O Pydantic não entende números escritos por extenso.", "Quando a conversão falha, o Pydantic levanta erro em vez de inventar um valor."],
         "passos": ["Ao criar o objeto, o Pydantic confere cada campo com o tipo anotado.",
                    "<code>idade</code> é int: textos como <code>\"20\"</code> são convertidos, mas <code>\"vinte\"</code> não.",
                    "O resultado é <code>ValidationError</code>, apontando o campo idade."],
         "x": "O Pydantic confere os dados ao criar o objeto. Um texto como <code>\"20\"</code> ele converte para 20, mas <code>\"vinte\"</code> não dá, e o erro diz qual campo falhou."},
        {"k": "conceito", "pergunta": "Um LLM devolveu um JSON que vai virar um pedido no seu sistema. O que fazer antes de usar?",
         "opcoes": ["Validar com um modelo do Pydantic e tratar o erro se vier fora do formato", "Usar direto, porque o LLM segue o formato pedido", "Converter para texto e salvar", "Pedir ao LLM para conferir a própria resposta"],
         "correta": 0,
         "porques": ["", "O LLM pode errar o formato: esquecer um campo ou mudar um tipo.", "Salvar como texto não confere nada.", "O LLM pode errar de novo ao se conferir: a validação precisa ser feita por código."],
         "passos": ["Defina um modelo do Pydantic com os campos esperados.",
                    "Valide o JSON com ele; se vier fora do formato, sai um ValidationError.",
                    "Trate o erro (pedir de novo, avisar) antes que o dado ruim entre no sistema."],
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
         "porques": ["", "Esse é o formato do print da data; o strftime monta o formato pedido.", "Está na ordem americana; o formato pede dia/mês/ano.", "<code>%m</code> sempre usa dois dígitos: 03."],
         "passos": ["<code>%d</code> é o dia com dois dígitos: 15.",
                    "<code>%m</code> é o mês com dois dígitos: 03; <code>%Y</code> é o ano: 2025.",
                    "Juntando com as barras: <code>15/03/2025</code>."],
         "x": "<code>strftime</code> transforma a data em texto no formato pedido: <code>%d</code> dia, <code>%m</code> mês, <code>%Y</code> ano com 4 dígitos."},
        {"k": "saida", "codigo": c('''
            from datetime import date, timedelta
            prova = date(2025, 12, 25)
            print(prova + timedelta(days=10))
         '''),
         "opcoes": ["2026-01-04", "2025-12-35", "2025-01-04", "TypeError"],
         "correta": 0,
         "porques": ["", "Datas não têm dia 35: o timedelta passa para o mês seguinte.", "A virada leva para o ano seguinte, 2026.", "Somar um timedelta a uma data é permitido."],
         "passos": ["De 25/12/2025, faltam 6 dias até 31/12.",
                    "Os 4 dias restantes entram em janeiro de 2026: dia 4.",
                    "O print mostra no formato ano-mês-dia: <code>2026-01-04</code>."],
         "x": "Somar um <code>timedelta</code> já cuida da virada de mês e de ano. O <code>print</code> de uma data usa o formato ano-mês-dia."},
        {"k": "saida", "codigo": c('''
            from datetime import datetime
            dt = datetime.strptime("31/01/2025 14:30", "%d/%m/%Y %H:%M")
            print(dt.month, dt.hour)
         '''),
         "opcoes": ["1 14", "31 14", "1 30", "14 1"],
         "correta": 0,
         "porques": ["", "31 é o dia, e o print pede o mês.", "30 são os minutos, e o print pede a hora.", "A ordem está trocada: o print pede o mês e depois a hora."],
         "passos": ["O formato lê, na ordem: dia 31, mês 01, ano 2025, hora 14 e minuto 30.",
                    "<code>dt.month</code> é 1, e <code>dt.hour</code> é 14.",
                    "Sai <code>1 14</code>."],
         "x": "<code>strptime</code> lê o texto seguindo o formato, peça por peça. Depois, cada parte vira um atributo: <code>.month</code>, <code>.hour</code>…"},
        {"k": "saida", "codigo": c('''
            from datetime import date
            inicio = date(2025, 1, 1)
            fim = date(2025, 3, 1)
            print((fim - inicio).days)
         '''),
         "opcoes": ["59", "60", "2", "61"],
         "correta": 0,
         "porques": ["", "Fevereiro de 2025 tem 28 dias, e não 30.", "Essa é a diferença em meses; <code>.days</code> conta os dias.", "2025 não é bissexto, e não se conta o dia de início."],
         "passos": ["Subtrair as datas dá um <code>timedelta</code>.",
                    "De 1º de janeiro a 1º de fevereiro: 31 dias; de lá até 1º de março: 28.",
                    "<code>.days</code> = 31 + 28 = <code>59</code>."],
         "x": "Subtrair datas dá um <code>timedelta</code>, e <code>.days</code> mostra quantos dias há entre elas: 31 de janeiro + 28 de fevereiro (2025 não é bissexto)."},
        {"k": "saida", "codigo": c('''
            from datetime import date
            print(date(2025, 11, 28).weekday())
         '''),
         "opcoes": ["4", "5", "28", "6"],
         "correta": 0,
         "porques": ["", "5 seria sábado; o weekday começa em segunda = 0.", "28 é o dia do mês, e não o dia da semana.", "6 seria domingo."],
         "passos": ["28/11/2025 caiu numa sexta-feira.",
                    "<code>weekday()</code> conta: segunda 0, terça 1, quarta 2, quinta 3, sexta 4.",
                    "Sai <code>4</code>."],
         "x": "<code>weekday()</code> conta a partir de segunda = 0. Então 4 é sexta-feira."},
        {"k": "lacuna", "pergunta": "Complete o formato para mostrar a data no jeito brasileiro.",
         "codigo": c('''
            from datetime import date
            d = date(2025, 7, 9)
            print(d.strftime("____"))
         '''),
         "opcoes": ["%d/%m/%Y", "%m/%d/%Y", "%d/%M/%Y", "%D/%M/%Y"], "correta": 0, "saida": "09/07/2025",
         "porques": ["", "Essa é a ordem americana, mês primeiro: 07/09/2025.", "<code>%M</code> é minuto, e uma data sem hora tem minuto 00.", "<code>%D</code> é a data inteira no formato americano, e <code>%M</code> são os minutos."],
         "passos": ["O jeito brasileiro é dia/mês/ano.",
                    "<code>%d</code> = 09, <code>%m</code> = 07 (m minúsculo é mês) e <code>%Y</code> = 2025.",
                    "Sai <code>09/07/2025</code>."],
         "x": "Atenção às maiúsculas: <code>%m</code> é mês e <code>%M</code> é minuto. Trocar os dois é um erro clássico."},
        {"k": "lacuna", "pergunta": "Complete para voltar duas semanas a partir de 10/01/2025.",
         "codigo": c('''
            from datetime import date, timedelta
            hoje = date(2025, 1, 10)
            print(hoje - timedelta(____=2))
         '''),
         "opcoes": ["weeks", "days", "months", "semanas"], "correta": 0, "saida": "2024-12-27",
         "porques": ["", "<code>days=2</code> volta só dois dias: 2025-01-08.", "<code>timedelta</code> não aceita meses: TypeError.", "Os nomes dos argumentos são em inglês: TypeError."],
         "passos": ["Duas semanas são <code>timedelta(weeks=2)</code>, ou 14 dias.",
                    "Voltando 14 dias de 10/01/2025, passa para dezembro.",
                    "Sai <code>2024-12-27</code>."],
         "x": "<code>timedelta</code> aceita <code>weeks</code>, <code>days</code>, <code>hours</code>, <code>minutes</code>… mas não <code>months</code>, porque meses têm tamanhos diferentes."},
        {"k": "erro", "codigo": c('''
            from datetime import date
            entrega = "2025-05-20"
            hoje = date(2025, 5, 10)
            print((entrega - hoje).days)
         '''),
         "linha": 2, "correcao": "entrega = date(2025, 5, 20)", "saida": "10",
         "passos": ["Na linha 2, <code>entrega</code> é um texto, e não uma data.",
                    "Subtrair uma data de um texto dá <code>TypeError</code>.",
                    "Com <code>date(2025, 5, 20)</code>, a diferença é de <code>10</code> dias."],
         "x": "Texto não é data, mesmo parecendo uma: <code>TypeError</code>. Crie a data com <code>date(...)</code> ou converta o texto com <code>strptime</code> / <code>date.fromisoformat</code>."},
        {"k": "erro", "codigo": c('''
            from datetime import datetime
            d = datetime.strptime("25/12/2025", "%Y-%m-%d")
            print(d.year)
         '''),
         "linha": 2, "correcao": 'd = datetime.strptime("25/12/2025", "%d/%m/%Y")', "saida": "2025",
         "passos": ["Na linha 2, o formato espera ano-mês-dia, com hífens.",
                    "O texto está como dia/mês/ano, com barras: <code>ValueError</code>.",
                    "Com <code>\"%d/%m/%Y\"</code>, o texto é lido, e sai <code>2025</code>."],
         "x": "O formato precisa descrever o texto exatamente como ele é. Aqui o texto é dia/mês/ano com barras: <code>ValueError: time data ... does not match format</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>strftime</code> e <code>strptime</code>?",
         "opcoes": ["<code>strftime</code> transforma data em texto (f de format); <code>strptime</code> lê um texto e transforma em data (p de parse)", "São a mesma função com nomes diferentes", "<code>strftime</code> lê texto e <code>strptime</code> gera texto", "Uma é para datas e a outra só para horários"],
         "correta": 0,
         "porques": ["", "Fazem coisas opostas: uma gera texto e a outra lê texto.", "Está invertido: o f formata (gera texto) e o p lê.", "As duas trabalham com datas e horários."],
         "passos": ["<code>strftime</code>: data → texto, no formato pedido.",
                    "<code>strptime</code>: texto → data, seguindo o formato.",
                    "Os dois usam os mesmos códigos: <code>%d</code>, <code>%m</code>, <code>%Y</code>…"],
         "x": "Truque para lembrar: f de formatar (data → texto), p de \"parsear\", ler (texto → data). As duas usam os mesmos códigos <code>%d</code>, <code>%m</code>, <code>%Y</code>…"},
    ],
}
