# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 1 (Fundamentos de Python), parte 2: de "Funções" a "Desenvolver com assistentes de IA".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
Os exemplos de arquivo usam io.StringIO (faz de conta que é um arquivo aberto) para a conferência não gravar nada.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


# Aulas de ferramenta (terminal, Git, GitHub): só questões de conceito, com o comando à mostra quando ajuda
SEM_CODIGO = {"Ambientes virtuais e pip", "Git: commit, branch, merge", "GitHub: repositórios e README"}

TREINO = {
    # ------------------------------------------------------------------ Funções
    "Funções, parâmetros e retorno": [
        {"k": "saida", "codigo": c('''
            def soma(a, b):
                resultado = a + b

            print(soma(2, 3))
         '''),
         "opcoes": ["None", "5", "(nada aparece)", "TypeError"],
         "correta": 0,
         "porques": ["", "A conta é feita, mas o resultado fica preso dentro da função: falta o return.", "O print roda e mostra o que a função devolveu.", "A chamada está certa: dois argumentos para dois parâmetros."],
         "passos": ["<code>soma(2, 3)</code> roda: calcula 5 e guarda em <code>resultado</code>, uma variável local.",
                    "A função termina sem <code>return</code>, então devolve <code>None</code>.",
                    "O print mostra o que a função devolveu: <code>None</code>."],
         "x": "Sem <code>return</code>, a função devolve <code>None</code>. A variável <code>resultado</code> some quando a função termina."},
        {"k": "saida", "codigo": c('''
            def saudacao(nome, sinal="!"):
                return "Oi, " + nome + sinal

            print(saudacao("Ana"))
            print(saudacao("Bia", "?"))
         '''),
         "opcoes": ["Oi, Ana!\nOi, Bia?", "Oi, Ana!\nOi, Bia!", "Oi, Ana\nOi, Bia?", "TypeError"],
         "correta": 0,
         "porques": ["", "Na 2ª chamada, o <code>\"?\"</code> passado substitui o padrão: sai Oi, Bia?", "Na 1ª chamada, sem o segundo argumento, sinal usa o padrão <code>\"!\"</code>.", "O segundo parâmetro tem valor padrão: chamar com um argumento só é permitido."],
         "passos": ["<code>saudacao(\"Ana\")</code>: sem o 2º argumento, sinal vale o padrão <code>\"!\"</code>, e sai Oi, Ana!",
                    "<code>saudacao(\"Bia\", \"?\")</code>: o <code>\"?\"</code> substitui o padrão, e sai Oi, Bia?",
                    "Cada print sai numa linha."],
         "x": "Parâmetros com valor padrão tornam o argumento opcional: a função funciona com ou sem ele. É assim que as bibliotecas oferecem dezenas de opções sem obrigar você a passar todas."},
        {"k": "saida", "codigo": c('''
            def checar(n):
                if n > 0:
                    return "positivo"
                print("não é positivo")
                return "outro"

            print(checar(5))
            print(checar(-1))
         '''),
         "opcoes": ["positivo\nnão é positivo\noutro", "positivo\noutro", "não é positivo\npositivo\nnão é positivo\noutro", "positivo\nnão é positivo"],
         "correta": 0,
         "porques": ["", "Com −1, a função passa pelo print de dentro antes do return: a linha <code>não é positivo</code> também aparece.", "Com 5, o return sai na hora: o print de dentro não roda nessa chamada.", "Com −1, depois do print, a função devolve \"outro\", e o print de fora o mostra."],
         "passos": ["<code>checar(5)</code>: 5 &gt; 0, então devolve \"positivo\" na hora; o print de fora mostra <code>positivo</code>.",
                    "<code>checar(-1)</code>: o if é falso; a função imprime <code>não é positivo</code> e devolve \"outro\".",
                    "O print de fora mostra <code>outro</code>."],
         "x": "O <code>return</code> encerra a função no ponto em que aparece: nada depois dele roda naquela chamada. Por isso um return dentro de um if funciona como uma saída antecipada."},
        {"k": "saida", "codigo": c('''
            def mostrar(x):
                print(x * 10)

            def calcular(x):
                return x * 10

            a = mostrar(2)
            b = calcular(2)
            print(a, b)
         '''),
         "opcoes": ["20\nNone 20", "20 20", "20\n20 20", "None 20"],
         "correta": 0,
         "porques": ["", "a não recebe 20: <code>mostrar</code> só imprime, e uma função sem return devolve None.", "a fica None, porque <code>mostrar</code> não devolve nada.", "Falta o 20 que <code>mostrar</code> imprime durante a chamada, antes do print final."],
         "passos": ["<code>a = mostrar(2)</code>: imprime 20 e devolve None, que vai para a.",
                    "<code>b = calcular(2)</code>: devolve 20, sem imprimir nada.",
                    "<code>print(a, b)</code> mostra <code>None 20</code>."],
         "x": "<code>mostrar</code> imprime 20, mas não devolve nada: <code>a</code> fica <code>None</code>. <code>calcular</code> devolve 20, que pode ser guardado e reusado. Por isso <code>return</code> é mais útil que <code>print</code>."},
        {"k": "saida", "codigo": c('''
            def ola():
                print("oi")
         '''),
         "opcoes": ["(nada aparece)", "oi", "ola", "None"],
         "correta": 0,
         "porques": ["", "A função nunca é chamada: falta <code>ola()</code>.", "Nada imprime o nome da função.", "Nada é impresso: não há chamada nem print fora da função."],
         "passos": ["<code>def</code> cria a função <code>ola</code>, mas não a executa.",
                    "O corpo, com o print, só roda quando alguém chama <code>ola()</code>.",
                    "Ninguém chama: o programa termina sem mostrar nada."],
         "x": "Definir uma função é como escrever uma receita: nada acontece até alguém usá-la. A chamada, com parênteses, é que executa o corpo."},
        {"k": "lacuna", "pergunta": "Complete para a função entregar a área do triângulo e o programa mostrar <code>12.0</code>.",
         "codigo": c('''
            def area(base, altura):
                ____ base * altura / 2

            print(area(6, 4))
         '''),
         "opcoes": ["return", "print", "pass", "def"], "correta": 0, "saida": "12.0",
         "porques": ["", "<code>print base * altura / 2</code>, sem parênteses, não é Python válido: SyntaxError.", "<code>pass</code> não leva nada depois: com a conta junto, é SyntaxError.", "<code>def</code> serve para criar funções, e não para devolver valores: SyntaxError."],
         "passos": ["A função precisa entregar a área para quem chamou.",
                    "<code>return base * altura / 2</code> devolve 6 · 4 / 2 = 12.0.",
                    "O print de fora mostra <code>12.0</code>."],
         "x": "<code>return</code> é a saída de uma função: o valor depois dele vira o resultado da chamada, que pode ser impresso, guardado ou usado em outra conta."},
        {"k": "lacuna", "pergunta": "Complete para o expoente ser 2 quando ninguém informar. Assim o programa mostra <code>9</code> e depois <code>8</code>.",
         "codigo": c('''
            def potencia(base, expoente____):
                return base ** expoente

            print(potencia(3))
            print(potencia(2, 3))
         '''),
         "opcoes": ["=2", "=3", "", ": 2"], "correta": 0, "saida": "9\n8",
         "porques": ["", "Com padrão 3, <code>potencia(3)</code> calcula 3 ** 3 = 27, e não 9.", "Sem valor padrão, <code>potencia(3)</code> fica faltando um argumento: TypeError.", "<code>: 2</code> é uma anotação de tipo, e não um valor padrão: o argumento continua obrigatório, e dá TypeError."],
         "passos": ["O valor padrão de um parâmetro vem depois de um <code>=</code>: <code>expoente=2</code>.",
                    "<code>potencia(3)</code>: sem o 2º argumento, usa 2: 3 ** 2 = 9.",
                    "<code>potencia(2, 3)</code>: o 3 substitui o padrão: 2 ** 3 = 8."],
         "x": "Valores padrão deixam o caso mais comum simples (<code>potencia(3)</code>) sem tirar a flexibilidade (<code>potencia(2, 3)</code>). Bibliotecas de IA usam isso o tempo todo, como em <code>lr=0.001</code>."},
        {"k": "erro", "codigo": c('''
            def media(a, b):
                return (a + b) / 2

            resultado = media(8)
            print(resultado)
         '''),
         "linha": 4, "correcao": "resultado = media(8, 6)", "saida": "7.0",
         "passos": ["A função <code>media</code> tem dois parâmetros, a e b.",
                    "Na linha 4, ela é chamada com um argumento só: <code>TypeError</code>, porque faltou o b.",
                    "Passando os dois, <code>media(8, 6)</code>, sai <code>7.0</code>."],
         "x": "A função pede dois argumentos e recebeu um: <code>TypeError: media() missing 1 required positional argument: 'b'</code>. A mensagem diz até qual faltou."},
        {"k": "erro", "pergunta": "O programa deveria mostrar <code>9</code>, mas mostra outra coisa. Em qual linha está o erro?",
         "codigo": c('''
            def triplo(x):
                return x * 3

            print(triplo)
         '''),
         "linha": 4, "correcao": "print(triplo(3))", "saida": "9",
         "passos": ["Na linha 4, <code>triplo</code> aparece sem parênteses: é a própria função, e não uma chamada.",
                    "O print mostra algo como <code>&lt;function triplo at 0x...&gt;</code>, o endereço da função.",
                    "Com <code>triplo(3)</code>, a função roda e devolve 9."],
         "x": "Em Python, funções também são valores: o nome sozinho se refere à função, e só os parênteses a executam. Isso permite passar funções como argumento, como no <code>key=</code> do sorted."},
        {"k": "conceito", "pergunta": "Em <code>def f(x):</code> e depois <code>f(5)</code>, qual é o parâmetro e qual é o argumento?",
         "opcoes": ["<code>x</code> é o parâmetro (o nome na definição) e <code>5</code> é o argumento (o valor na chamada)", "<code>5</code> é o parâmetro e <code>x</code> é o argumento", "Os dois são parâmetros", "<code>f</code> é o parâmetro e <code>x</code> é o argumento"],
         "correta": 0,
         "porques": ["", "Está invertido: o parâmetro é o nome na definição (x), e o argumento é o valor na chamada (5).", "Só x é parâmetro; o 5 é o valor que ele recebe, o argumento.", "f é o nome da função, e não um parâmetro."],
         "passos": ["Na definição, <code>def f(x):</code>, x é o parâmetro: o nome da vaga.",
                    "Na chamada, <code>f(5)</code>, o 5 é o argumento: o valor que ocupa a vaga.",
                    "Dentro da função, x vale 5 naquela chamada."],
         "x": "O parâmetro é a \"vaga\" que a função declara. O argumento é o valor que ocupa essa vaga em cada chamada."},
    ],

    "Funções: escopo, opcionais e docstrings": [
        {"k": "saida", "codigo": c('''
            total = 10

            def zerar():
                total = 0
                print("dentro:", total)

            zerar()
            print("fora:", total)
         '''),
         "opcoes": ["dentro: 0\nfora: 10", "dentro: 0\nfora: 0", "dentro: 10\nfora: 10", "UnboundLocalError"],
         "correta": 0,
         "porques": ["", "O <code>total = 0</code> de dentro cria uma variável local; o total de fora não muda.", "Dentro da função, total foi atribuído a 0, e é esse local que o print de dentro mostra.", "Não há erro: a variável local é criada antes de ser lida."],
         "passos": ["<code>zerar()</code> roda: <code>total = 0</code> cria uma variável local, que só existe dentro da função.",
                    "O print de dentro mostra o local: <code>dentro: 0</code>.",
                    "Fora, o total global continua 10: <code>fora: 10</code>."],
         "x": "Toda atribuição dentro de uma função cria (ou muda) uma variável local, que some quando a função termina. Variáveis de fora com o mesmo nome não são afetadas."},
        {"k": "saida", "codigo": c('''
            contador = 0

            def somar():
                contador = contador + 1

            somar()
            print(contador)
         '''),
         "opcoes": ["UnboundLocalError", "1", "0", "(nada aparece)"],
         "correta": 0,
         "porques": ["", "Para mudar a variável de fora, seria preciso <code>global</code> (ou, melhor, parâmetro e return).", "O programa nem chega ao print: quebra dentro da função.", "O erro aparece antes do print."],
         "passos": ["Dentro de <code>somar</code> há uma atribuição a <code>contador</code>: para o Python, ele é local na função inteira.",
                    "<code>contador + 1</code> tenta ler esse local antes de ele ter valor.",
                    "O Python quebra com <code>UnboundLocalError</code>, antes do print de fora."],
         "x": "Como há uma atribuição a <code>contador</code> dentro da função, o Python a trata como local. Ler o valor antes de dar um valor a ela quebra. A saída limpa: <code>def somar(c): return c + 1</code>."},
        {"k": "saida", "codigo": c('''
            pontos = 5

            def ganhar():
                global pontos
                pontos += 10

            ganhar()
            ganhar()
            print(pontos)
         '''),
         "opcoes": ["25", "15", "5", "10"],
         "correta": 0,
         "porques": ["", "A função é chamada duas vezes, e cada chamada soma 10: 5 + 10 + 10.", "Com <code>global</code>, a função muda a variável de fora: ela não continua 5.", "O valor inicial, 5, não se perde: as somas acontecem a partir dele."],
         "passos": ["<code>global pontos</code> faz a função usar a variável de fora.",
                    "1ª chamada: 5 + 10 = 15. 2ª chamada: 15 + 10 = 25.",
                    "O print mostra <code>25</code>."],
         "x": "Com <code>global</code>, a função mexe na variável de fora. Duas chamadas: 5 + 10 + 10 = 25. Funciona, mas o código fica difícil de seguir; prefira parâmetro e <code>return</code>."},
        {"k": "saida", "codigo": c('''
            def area(r):
                """Calcula a área de um círculo de raio r."""
                return 3.14 * r ** 2

            print(area.__doc__)
         '''),
         "opcoes": ["Calcula a área de um círculo de raio r.", "None", "3.14", "area"],
         "correta": 0,
         "porques": ["", "A função tem uma docstring (a primeira string do corpo), então <code>__doc__</code> não é None.", "<code>__doc__</code> é o texto da documentação, e não um valor calculado.", "<code>__doc__</code> guarda a documentação, e não o nome da função (que fica em <code>__name__</code>)."],
         "passos": ["A primeira string do corpo de uma função vira a docstring.",
                    "O Python guarda esse texto no atributo <code>__doc__</code>.",
                    "O print mostra <code>Calcula a área de um círculo de raio r.</code>"],
         "x": "A docstring fica guardada em <code>__doc__</code>, e é ela que o <code>help(area)</code> mostra."},
        {"k": "saida", "codigo": c('''
            def adicionar(item, lista=[]):
                lista.append(item)
                return lista

            print(adicionar("a"))
            print(adicionar("b"))
         '''),
         "opcoes": ["['a']\n['a', 'b']", "['a']\n['b']", "['a', 'b']\n['a', 'b']", "TypeError"],
         "correta": 0,
         "porques": ["", "A lista padrão não é recriada a cada chamada: a 2ª chamada usa a mesma lista, que já tinha o a.", "O 1º print acontece antes da 2ª chamada: naquele momento, a lista só tinha o a.", "Usar uma lista como valor padrão é permitido; o problema é que ela é compartilhada."],
         "passos": ["O <code>[]</code> padrão é criado uma vez só, quando o <code>def</code> roda.",
                    "1ª chamada: a lista padrão vira ['a'] e é impressa.",
                    "2ª chamada: a mesma lista recebe o b e vira ['a', 'b']."],
         "x": "Armadilha clássica: o valor padrão <code>[]</code> é criado uma vez só, quando o <code>def</code> roda, e é reaproveitado em toda chamada. Use <code>lista=None</code> e crie a lista dentro da função."},
        {"k": "lacuna", "pergunta": "Complete para cada chamada ganhar uma lista nova e o programa mostrar <code>['a'] ['b']</code>.",
         "codigo": c('''
            def adicionar(item, lista=None):
                if lista ____ None:
                    lista = []
                lista.append(item)
                return lista

            print(adicionar("a"), adicionar("b"))
         '''),
         "opcoes": ["is", "is not", "=", "in"], "correta": 0, "saida": "['a'] ['b']",
         "porques": ["", "Com <code>is not</code>, a lista nova só seria criada quando alguém passasse uma; sem argumento, <code>None.append</code> dá AttributeError.", "<code>=</code> atribui e não pode ficar numa condição: SyntaxError.", "<code>in</code> procura um item dentro de uma coleção, e None não é coleção: TypeError."],
         "passos": ["O padrão agora é <code>None</code>, que não é uma lista compartilhada.",
                    "<code>if lista is None:</code> detecta que ninguém passou uma lista e cria uma nova.",
                    "Cada chamada ganha a sua: sai <code>['a'] ['b']</code>."],
         "x": "Para testar None, use <code>is None</code>: confere se é exatamente o objeto None. O padrão <code>param=None</code> + <code>if param is None</code> é o jeito seguro de ter listas e dicionários como valor padrão."},
        {"k": "lacuna", "pergunta": "Complete para informar só a idade, deixando a cidade no padrão. O programa deve mostrar <code>Ana Recife 30</code>.",
         "codigo": c('''
            def apresentar(nome, cidade="Recife", idade=0):
                print(nome, cidade, idade)

            apresentar("Ana", ____)
         '''),
         "opcoes": ["idade=30", "30", "cidade=30", "idade==30"], "correta": 0, "saida": "Ana Recife 30",
         "porques": ["", "Sem nome, o 30 ocupa a próxima posição, que é a de cidade.", "<code>cidade=30</code> coloca o 30 na cidade, e a idade fica no padrão, 0.", "<code>idade==30</code> é uma comparação, e não um argumento: o nome idade nem existe fora da função (NameError)."],
         "passos": ["Os argumentos sem nome são encaixados pela posição: o 2º iria para cidade.",
                    "Com o nome, <code>idade=30</code>, o valor vai direto para idade.",
                    "cidade fica no padrão: sai <code>Ana Recife 30</code>."],
         "x": "Argumentos com nome (<code>idade=30</code>) deixam a chamada mais clara e permitem pular opcionais do meio. Em bibliotecas, é comum passar quase tudo pelo nome."},
        {"k": "erro", "codigo": c('''
            def preco_final(desconto=0, valor):
                return valor - desconto

            print(preco_final(valor=100, desconto=10))
         '''),
         "linha": 1, "correcao": "def preco_final(valor, desconto=0):", "saida": "90",
         "passos": ["Na linha 1, o parâmetro com padrão (<code>desconto=0</code>) vem antes do obrigatório (<code>valor</code>).",
                    "O Python não aceita essa ordem: <code>SyntaxError</code>, e nada roda.",
                    "Com <code>def preco_final(valor, desconto=0):</code>, a chamada funciona e sai <code>90</code>."],
         "x": "Parâmetros com valor padrão vêm depois dos obrigatórios. Do contrário o Python nem roda: <code>SyntaxError</code>."},
        {"k": "erro", "codigo": c('''
            def calcular():
                resultado = 6 * 7
                return resultado

            calcular()
            print(resultado)
         '''),
         "linha": 5, "correcao": "resultado = calcular()", "saida": "42",
         "passos": ["<code>resultado</code> é criado dentro de <code>calcular</code>: é uma variável local.",
                    "Na linha 5, a função roda, mas o valor devolvido não é guardado.",
                    "Na linha 6, <code>resultado</code> não existe fora da função: <code>NameError</code>. Com <code>resultado = calcular()</code>, sai 42."],
         "x": "O que uma função produz sai pelo <code>return</code>, e quem chama precisa guardar: <code>x = f()</code>. As variáveis locais desaparecem quando a função termina."},
        {"k": "conceito", "pergunta": "Onde a docstring precisa estar para virar a documentação da função?",
         "opcoes": ["Na primeira linha do corpo, logo abaixo do <code>def</code>", "Num comentário <code>#</code> antes do <code>def</code>", "Depois do <code>return</code>", "Em qualquer lugar do arquivo"],
         "correta": 0,
         "porques": ["", "Comentários com <code>#</code> são ignorados pelo Python e não viram documentação.", "Depois do return, a string nem é executada, nem vira docstring.", "Só a primeira string do corpo da função vira docstring."],
         "passos": ["A docstring é a primeira coisa no corpo da função, logo abaixo do <code>def</code>.",
                    "O Python a guarda em <code>__doc__</code>.",
                    "É ela que <code>help(funcao)</code> e os editores mostram."],
         "x": "Só a primeira string do corpo vira <code>__doc__</code>. Um comentário com <code>#</code> é ignorado pelo Python e não aparece no <code>help()</code>."},
    ],

    # ------------------------------------------------------------------ Módulos
    "Módulos e pacotes": [
        {"k": "saida", "codigo": c('''
            import math
            print(math.floor(3.7), math.ceil(3.2))
         '''),
         "opcoes": ["3 4", "4 3", "3.7 3.2", "4 4"],
         "correta": 0,
         "porques": ["", "Trocou os dois: floor arredonda para baixo (3), e ceil, para cima (4).", "As funções arredondam: devolvem inteiros.", "<code>floor(3.7)</code> arredonda para baixo: 3, e não 4."],
         "passos": ["<code>math.floor(3.7)</code>: o inteiro logo abaixo, 3.",
                    "<code>math.ceil(3.2)</code>: o inteiro logo acima, 4.",
                    "Sai <code>3 4</code>."],
         "x": "floor (piso) e ceil (teto) arredondam sempre para o mesmo lado, qualquer que seja a casa decimal. Já o <code>round</code> vai para o inteiro mais próximo."},
        {"k": "saida", "codigo": c('''
            from math import sqrt, pi
            print(sqrt(25))
            print(round(pi, 2))
         '''),
         "opcoes": ["5.0\n3.14", "5\n3.14", "5.0\n3.141592653589793", "NameError"],
         "correta": 0,
         "porques": ["", "<code>sqrt</code> devolve sempre float: 5.0.", "O round com 2 deixa só 2 casas: 3.14.", "Os dois nomes foram importados com <code>from math import</code>: existem."],
         "passos": ["<code>from math import sqrt, pi</code> traz os dois nomes para o programa.",
                    "<code>sqrt(25)</code> devolve 5.0.",
                    "<code>round(pi, 2)</code> devolve 3.14."],
         "x": "Dá para importar vários nomes de uma vez, separados por vírgula. Evite <code>from math import *</code>: ele traz tudo e pode esconder nomes do seu código."},
        {"k": "saida", "codigo": c('''
            import random
            random.seed(42)
            a = random.randint(1, 100)
            random.seed(42)
            b = random.randint(1, 100)
            print(a == b)
         '''),
         "opcoes": ["True", "False", "42", "Não dá para saber"],
         "correta": 0,
         "porques": ["", "Com a mesma semente, a sequência de sorteios se repete: a e b saem iguais.", "O print mostra uma comparação (True ou False), e não a semente.", "Com a semente fixada, o resultado é previsível: os dois sorteios são iguais."],
         "passos": ["<code>random.seed(42)</code> fixa o ponto de partida do gerador de números aleatórios.",
                    "O 1º sorteio dá um número; ao fixar 42 de novo, o 2º sorteio repete o mesmo caminho.",
                    "a == b é <code>True</code>."],
         "x": "A semente fixa a sequência de sorteios: com a mesma semente, os mesmos números. É assim que experimentos de IA ficam reproduzíveis."},
        {"k": "saida", "codigo": c('''
            import statistics as st
            print(st.mean([2, 4, 9]))
         '''),
         "opcoes": ["5", "15", "4", "NameError"],
         "correta": 0,
         "porques": ["", "15 é a soma; a média divide por 3.", "4 é a mediana (o do meio); a média é 15 / 3.", "<code>st</code> é o apelido do statistics: o nome existe."],
         "passos": ["<code>import statistics as st</code> dá o apelido st ao módulo.",
                    "<code>st.mean([2, 4, 9])</code> calcula a média: (2 + 4 + 9) / 3.",
                    "15 / 3 = <code>5</code>."],
         "x": "O módulo <code>statistics</code> já traz média, mediana, moda e desvio padrão. Para análises maiores, pandas e NumPy fazem o mesmo bem mais rápido."},
        {"k": "lacuna", "pergunta": "Complete para importar só a função <code>factorial</code> e o programa mostrar <code>120</code>.",
         "codigo": c('''
            ____ math import factorial
            print(factorial(5))
         '''),
         "opcoes": ["from", "import", "use", "with"], "correta": 0, "saida": "120",
         "porques": ["", "<code>import math import factorial</code> não é uma frase válida: SyntaxError.", "<code>use</code> não existe no Python: SyntaxError.", "<code>with</code> abre um bloco de contexto (como com arquivos), e não importa nada: SyntaxError."],
         "passos": ["Para importar um nome específico: <code>from módulo import nome</code>.",
                    "<code>from math import factorial</code> deixa factorial disponível.",
                    "<code>factorial(5)</code> = 5 · 4 · 3 · 2 · 1 = <code>120</code>."],
         "x": "Importar só o que se usa deixa claro, logo no topo do arquivo, de onde vem cada função."},
        {"k": "lacuna", "pergunta": "O módulo foi importado com apelido. Complete para o programa mostrar <code>31</code>.",
         "codigo": c('''
            import datetime as dt
            d = ____.date(2025, 1, 31)
            print(d.day)
         '''),
         "opcoes": ["dt", "datetime", "date", "d"], "correta": 0, "saida": "31",
         "porques": ["", "Com o apelido, o nome original <code>datetime</code> não fica disponível: NameError.", "<code>date</code> está dentro do módulo; sozinho, o nome não existe: NameError.", "d ainda não existe nessa linha: é ela que cria o d."],
         "passos": ["<code>import datetime as dt</code> deixa o módulo disponível só pelo apelido dt.",
                    "<code>dt.date(2025, 1, 31)</code> cria a data 31/01/2025.",
                    "<code>d.day</code> é o dia: <code>31</code>."],
         "x": "Com <code>import datetime as dt</code>, o módulo passa a se chamar <code>dt</code> no seu código. O nome original não fica disponível."},
        {"k": "erro", "codigo": c('''
            import math
            raiz = sqrt(49)
            print(raiz)
         '''),
         "linha": 2, "correcao": "raiz = math.sqrt(49)", "saida": "7.0",
         "passos": ["A linha 1 importa o módulo inteiro: as funções ficam dentro de <code>math</code>.",
                    "Na linha 2, <code>sqrt</code> sozinho não existe: <code>NameError</code>.",
                    "Com <code>math.sqrt(49)</code>, sai <code>7.0</code>."],
         "x": "O jeito de importar define o jeito de usar: <code>import math</code> pede o prefixo, e <code>from math import sqrt</code> o dispensa. Os dois estão certos, desde que combinem."},
        {"k": "erro", "codigo": c('''
            import random
            random.seed(1)
            nomes = ["Ana", "Bia", "Caio"]
            print(random.choise(nomes) in nomes)
         '''),
         "linha": 4, "correcao": "print(random.choice(nomes) in nomes)", "saida": "True",
         "passos": ["Na linha 4, <code>random.choise</code> tem um erro de digitação.",
                    "O módulo random existe, mas não tem esse nome: <code>AttributeError</code> (e o Python sugere choice).",
                    "Com <code>random.choice</code>, o sorteio funciona, e o print mostra True."],
         "x": "Erro de digitação no nome da função: <code>AttributeError: module 'random' has no attribute 'choise'</code>. O Python ainda sugere: <i>Did you mean: 'choice'?</i>"},
        {"k": "conceito", "pergunta": "Você criou um arquivo chamado <code>random.py</code> no seu projeto e, de repente, <code>random.randint</code> parou de funcionar. Por quê?",
         "opcoes": ["O <code>import random</code> passou a carregar o seu arquivo, e não a biblioteca padrão", "A biblioteca random foi apagada", "Falta instalar o random com pip", "Arquivos .py não podem ter nomes em inglês"],
         "correta": 0,
         "porques": ["", "Nada foi apagado: a biblioteca continua lá, só foi escondida pelo seu arquivo.", "O random vem com o Python; não se instala com pip.", "Nomes em inglês são permitidos; o problema é repetir o nome de uma biblioteca."],
         "passos": ["Ao fazer <code>import random</code>, o Python procura primeiro na pasta do programa.",
                    "Ele acha o seu random.py e importa esse arquivo, e não a biblioteca.",
                    "Como o seu arquivo não tem randint, a chamada falha. Renomeie o arquivo."],
         "x": "O Python procura primeiro na pasta do seu programa. Um arquivo com o nome de uma biblioteca \"esconde\" a de verdade. Renomeie (ex.: <code>sorteio.py</code>)."},
        {"k": "conceito", "pergunta": "Qual a diferença entre módulo e pacote?",
         "opcoes": ["Módulo é um arquivo .py; pacote é uma pasta que reúne vários módulos", "Módulo é pago e pacote é gratuito", "São a mesma coisa", "Pacote é um módulo que não pode ser importado"],
         "correta": 0,
         "porques": ["", "Preço não tem nada a ver: módulo e pacote são formas de organizar código.", "Não são: um pacote reúne vários módulos numa pasta.", "Pacotes são importados normalmente, como em <code>import pandas</code>."],
         "passos": ["Um módulo é um arquivo .py, como o <code>math</code>.",
                    "Um pacote é uma pasta que reúne vários módulos (às vezes com subpastas).",
                    "Os dois são importados do mesmo jeito; num pacote, dá para importar partes, como em <code>from sklearn import tree</code>."],
         "x": "<code>math</code> é um módulo (um arquivo). <code>pandas</code> é um pacote: uma pasta cheia de módulos, que você importa como um todo."},
    ],

    # ------------------------------------------------------------------ Erros
    "Tratamento de erros (try/except)": [
        {"k": "saida", "codigo": c('''
            try:
                n = int("dez")
                print("convertido")
            except ValueError:
                print("não é número")
            print("fim")
         '''),
         "opcoes": ["não é número\nfim", "convertido\nfim", "convertido\nnão é número\nfim", "ValueError"],
         "correta": 0,
         "porques": ["", "<code>int(\"dez\")</code> falha antes do print: o “convertido” nunca aparece.", "Quando o erro acontece, o resto do try é pulado: o print de “convertido” não roda.", "O erro é capturado pelo <code>except ValueError</code>: o programa não quebra."],
         "passos": ["<code>int(\"dez\")</code> dá ValueError: o resto do try é pulado.",
                    "O <code>except ValueError</code> captura e mostra <code>não é número</code>.",
                    "O programa segue normalmente e mostra <code>fim</code>."],
         "x": "O <code>try</code> marca um trecho que pode falhar; se falhar, o Python pula para o <code>except</code> do tipo de erro certo, e o programa continua em vez de quebrar."},
        {"k": "saida", "codigo": c('''
            try:
                x = 10 / 2
            except ZeroDivisionError:
                print("divisão por zero")
            else:
                print("deu", x)
            finally:
                print("fim")
         '''),
         "opcoes": ["deu 5.0\nfim", "deu 5.0", "divisão por zero\nfim", "deu 5\nfim"],
         "correta": 0,
         "porques": ["", "O <code>finally</code> roda sempre: o fim também aparece.", "10 / 2 não divide por zero: o except não roda.", "<code>/</code> sempre devolve float: 5.0, e não 5."],
         "passos": ["<code>10 / 2</code> funciona: x = 5.0, e o except é pulado.",
                    "Sem erro, roda o <code>else</code>: <code>deu 5.0</code>.",
                    "O <code>finally</code> roda sempre: <code>fim</code>."],
         "x": "Os quatro blocos têm papéis fixos: <code>try</code> tenta, <code>except</code> trata o erro, <code>else</code> roda só se deu certo, e <code>finally</code> roda sempre (é onde se fecham arquivos e conexões)."},
        {"k": "saida", "codigo": c('''
            try:
                v = [1, 2, 3]
                print(v[5])
            except KeyError:
                print("não achei")
            print("fim")
         '''),
         "opcoes": ["IndexError", "não achei\nfim", "fim", "não achei"],
         "correta": 0,
         "porques": ["", "O except só captura KeyError, e o erro aqui é outro.", "O programa quebra antes de chegar ao último print.", "Esse except não serve para este erro."],
         "passos": ["<code>v[5]</code> pede uma posição que não existe: <code>IndexError</code>.",
                    "O except só captura <code>KeyError</code>, que é outro tipo de erro.",
                    "Ninguém captura o IndexError: o programa quebra ali, sem mostrar nada."],
         "x": "Índice fora da lista é <code>IndexError</code> (<code>KeyError</code> é de dicionário). Como ninguém captura, o programa quebra ali mesmo."},
        {"k": "saida", "codigo": c('''
            def sacar(saldo, valor):
                if valor > saldo:
                    raise ValueError("saldo insuficiente")
                return saldo - valor

            try:
                print(sacar(100, 30))
                print(sacar(100, 300))
            except ValueError as e:
                print("erro:", e)
         '''),
         "opcoes": ["70\nerro: saldo insuficiente", "70\n-200", "erro: saldo insuficiente", "70\nValueError"],
         "correta": 0,
         "porques": ["", "A função não deixa o saldo ficar negativo: com 300 &gt; 100, ela dispara o erro antes da conta.", "O primeiro saque funciona e mostra 70 antes do erro.", "O ValueError é capturado pelo except, que mostra a mensagem em vez de quebrar."],
         "passos": ["<code>sacar(100, 30)</code>: 30 cabe no saldo; a função devolve 70, que é impresso.",
                    "<code>sacar(100, 300)</code>: 300 &gt; 100, então <code>raise ValueError(...)</code> dispara o erro.",
                    "O <code>except ValueError as e</code> captura e mostra <code>erro: saldo insuficiente</code>."],
         "x": "<code>raise</code> permite que a sua função avise que algo deu errado, com um tipo e uma mensagem. Quem chama decide como tratar, com try/except."},
        {"k": "lacuna", "pergunta": "Complete para capturar só o erro certo e mostrar a mensagem amigável.",
         "codigo": c('''
            try:
                print(10 / 0)
            except ____:
                print("não dá para dividir por zero")
         '''),
         "opcoes": ["ZeroDivisionError", "ValueError", "IndexError", "TypeError"], "correta": 0, "saida": "não dá para dividir por zero",
         "porques": ["", "<code>ValueError</code> é para valores inválidos (como <code>int(\"abc\")</code>): não captura a divisão por zero, e o programa quebra.", "<code>IndexError</code> é para posições fora da lista: não captura a divisão por zero.", "<code>TypeError</code> é para tipos incompatíveis: não captura a divisão por zero."],
         "passos": ["<code>10 / 0</code> dispara um <code>ZeroDivisionError</code>.",
                    "Um except só captura o tipo de erro indicado.",
                    "Com <code>except ZeroDivisionError:</code>, sai a mensagem amigável."],
         "x": "Capture exatamente o erro que você espera. Um except do tipo errado deixa o erro passar, e um except genérico demais (como <code>except:</code>) esconde problemas que você nem sabia que existiam."},
        {"k": "lacuna", "pergunta": "Complete para guardar o erro numa variável e mostrar o tipo dele.",
         "codigo": c('''
            try:
                int("abc")
            except ValueError ____ erro:
                print(type(erro).__name__)
         '''),
         "opcoes": ["as", "in", "=", "is"], "correta": 0, "saida": "ValueError",
         "porques": ["", "<code>except ValueError in erro</code> vira um teste com um nome que não existe: NameError.", "<code>=</code> não é aceito ali: SyntaxError.", "<code>except ValueError is erro</code> vira uma comparação com um nome que não existe: NameError."],
         "passos": ["A forma para guardar o erro é <code>except Tipo as nome:</code>.",
                    "<code>erro</code> passa a guardar o objeto ValueError.",
                    "<code>type(erro).__name__</code> dá o nome do tipo: <code>ValueError</code>."],
         "x": "Com <code>as</code>, o erro vira uma variável: dá para mostrar a mensagem (<code>str(erro)</code>), registrar num log ou decidir o que fazer pelo tipo."},
        {"k": "erro", "codigo": c('''
            precos = {"pão": 1.5, "leite": 4.0}
            try:
                print(precos["café"])
            except IndexError:
                print("produto não encontrado")
         '''),
         "linha": 4, "correcao": "except KeyError:", "saida": "produto não encontrado",
         "passos": ["Na linha 3, <code>precos[\"café\"]</code> pede uma chave que não existe: <code>KeyError</code>.",
                    "O except da linha 4 só captura <code>IndexError</code>: o KeyError passa direto, e o programa quebra.",
                    "Com <code>except KeyError:</code>, aparece <code>produto não encontrado</code>."],
         "x": "Cada estrutura tem o seu erro: posição fora da lista é <code>IndexError</code>, e chave ausente no dicionário é <code>KeyError</code>. O except precisa nomear o tipo certo."},
        {"k": "erro", "codigo": c('''
            try:
                idade = int("vinte")
                print(idade)
            finally ValueError:
                print("idade inválida")
         '''),
         "linha": 4, "correcao": "except ValueError:", "saida": "idade inválida",
         "passos": ["Na linha 4, <code>finally ValueError:</code> não é uma forma válida: o finally não leva tipo de erro.",
                    "Por isso o programa nem roda: <code>SyntaxError</code>.",
                    "Com <code>except ValueError:</code>, o erro do int é capturado, e aparece <code>idade inválida</code>."],
         "x": "<code>except</code> escolhe quais erros tratar; <code>finally</code> é um bloco que roda sempre, sem filtro. Os dois podem aparecer juntos, cada um no seu papel."},
        {"k": "conceito", "pergunta": "Quando o bloco <code>else</code> de um <code>try</code> roda?",
         "opcoes": ["Só quando o <code>try</code> termina sem erro", "Só quando dá erro", "Sempre, como o <code>finally</code>", "Nunca: <code>else</code> só existe no <code>if</code>"],
         "correta": 0,
         "porques": ["", "Quando dá erro, quem roda é o <code>except</code>; o else é para o caso sem erro.", "Quem roda sempre é o <code>finally</code>; o else só roda sem erro.", "O else também existe no try (e até nos laços)."],
         "passos": ["Se o try der erro, roda o except correspondente.",
                    "Se o try terminar sem erro, roda o <code>else</code>.",
                    "Em qualquer caso, o <code>finally</code> roda no fim."],
         "x": "Ordem: <code>try</code> tenta; se der erro, <code>except</code>; se não der, <code>else</code>; e <code>finally</code> roda em qualquer caso."},
        {"k": "conceito", "pergunta": "Um programa lê a idade com <code>int(input(...))</code>. Onde colocar o <code>try</code>?",
         "opcoes": ["Só em volta da conversão, a linha que pode falhar", "Em volta do programa inteiro", "Em nenhum lugar: o Python trata sozinho", "Depois do print do resultado"],
         "correta": 0,
         "porques": ["", "Um try gigante captura erros que você não esperava e esconde bugs de outras linhas.", "Sem try, um texto como “vinte” derruba o programa com ValueError.", "Depois do print, o erro já aconteceu: o try precisa envolver a linha que pode falhar."],
         "passos": ["A linha que pode falhar é a conversão: <code>int(input(...))</code> dá ValueError com textos como “vinte”.",
                    "O try deve envolver só ela, com <code>except ValueError</code>.",
                    "Assim o tratamento é específico, e os outros erros do programa continuam aparecendo."],
         "x": "<code>try</code> pequeno: você sabe exatamente qual erro esperar (<code>ValueError</code>) e não esconde outros problemas do programa."},
    ],

    # ------------------------------------------------------------------ Arquivos
    "Arquivos (ler e escrever)": [
        {"k": "saida", "pergunta": "<code>io.StringIO</code> se comporta como um arquivo aberto (aqui, para não criar arquivo de verdade). O que aparece na tela?",
         "codigo": c('''
            import io
            arquivo = io.StringIO("maçã\\nbanana\\n")
            for linha in arquivo:
                print(linha)
         '''),
         "opcoes": ["maçã\n\nbanana", "maçã\nbanana", "maçã banana", "['maçã', 'banana']"],
         "correta": 0,
         "porques": ["", r"Cada linha lida ainda tem o <code>\n</code> do fim, e o print pula mais uma linha: fica uma linha em branco entre as duas.", "O print pula linha a cada chamada: as frutas não ficam na mesma linha.", "O laço entrega uma linha por vez, e o print mostra o texto, e não uma lista."],
         "passos": [r"Cada linha lida do arquivo termina com <code>\n</code>: a primeira é <code>maçã\n</code>.",
                    "O print acrescenta outra quebra de linha: depois de maçã, sai uma linha em branco.",
                    "Depois vem <code>banana</code>."],
         "x": "Cada linha lida termina com <code>\\n</code>, e o <code>print</code> pula mais uma linha: aparece uma linha em branco entre as frutas. Use <code>linha.strip()</code>."},
        {"k": "saida", "codigo": c('''
            import io
            arquivo = io.StringIO("10\\n20\\n30\\n")
            total = 0
            for linha in arquivo:
                total += int(linha)
            print(total)
         '''),
         "opcoes": ["60", "102030", "ValueError", "0"],
         "correta": 0,
         "porques": ["", "<code>int(linha)</code> converte cada linha em número antes de somar.", "<code>int()</code> aceita espaços e <code>\\n</code> nas pontas: <code>int(\"10\\n\")</code> é 10.", "As três linhas são somadas no laço."],
         "passos": ["O for entrega uma linha por vez: <code>\"10\\n\"</code>, <code>\"20\\n\"</code> e <code>\"30\\n\"</code>.",
                    r"<code>int()</code> ignora o <code>\n</code> das pontas e converte cada linha em número.",
                    "A soma acumula 10 + 20 + 30 = <code>60</code>."],
         "x": "Percorrer o arquivo com <code>for</code> entrega uma linha por vez. <code>int()</code> ignora o <code>\\n</code> do fim, então a soma dá 60."},
        {"k": "saida", "codigo": c('''
            import io
            arquivo = io.StringIO("a\\nb\\n")
            print(arquivo.readlines())
         '''),
         "opcoes": ["['a\\n', 'b\\n']", "['a', 'b']", "a\nb", "ab"],
         "correta": 0,
         "porques": ["", r"<code>readlines()</code> não tira o <code>\n</code> do fim de cada linha.", "O print mostra a lista que <code>readlines()</code> devolveu, e não as linhas soltas.", "<code>readlines()</code> devolve uma lista de linhas, e não um texto emendado."],
         "passos": ["<code>readlines()</code> lê o arquivo inteiro e devolve uma lista, com uma linha por item.",
                    r"Cada item mantém o <code>\n</code> do fim.",
                    r"O print da lista mostra <code>['a\n', 'b\n']</code>."],
         "x": r"Há três jeitos de ler: <code>read()</code> (um texto só), <code>readlines()</code> (uma lista de linhas, com o <code>\n</code>) e o <code>for</code> direto no arquivo (uma linha por vez, sem carregar tudo na memória)."},
        {"k": "saida", "codigo": c('''
            import io
            arquivo = io.StringIO("linha 1\\nlinha 2")
            print(len(arquivo.read()))
            print(len(arquivo.read()))
         '''),
         "opcoes": ["15\n0", "15\n15", "14\n0", "2\n2"],
         "correta": 0,
         "porques": ["", "A 1ª leitura leva o cursor até o fim: a 2ª não acha mais nada.", r"São 15 caracteres: 7 de <code>linha 1</code>, o <code>\n</code> e 7 de <code>linha 2</code>.", "<code>read()</code> devolve o texto inteiro, e o len conta caracteres, e não linhas."],
         "passos": [r"O texto tem 15 caracteres: <code>linha 1</code> (7), o <code>\n</code> (1) e <code>linha 2</code> (7).",
                    "O 1º <code>read()</code> lê tudo e deixa o cursor no fim: 15.",
                    "O 2º <code>read()</code> começa do fim e não acha nada: texto vazio, 0."],
         "x": "<code>read()</code> leva o \"cursor\" até o fim. Na segunda leitura não sobra nada: vem um texto vazio. Com arquivo de verdade é igual; para reler, abra de novo."},
        {"k": "lacuna", "pergunta": "Complete para tirar o <code>\\n</code> do fim de cada linha.",
         "codigo": c('''
            import io
            arquivo = io.StringIO("Ana\\nBia\\n")
            nomes = [linha.____() for linha in arquivo]
            print(nomes)
         '''),
         "opcoes": ["strip", "split", "upper", "read"], "correta": 0, "saida": "['Ana', 'Bia']",
         "porques": ["", "<code>split()</code> quebra cada linha numa lista: o resultado vira uma lista de listas.", r"<code>upper()</code> só muda as letras: o <code>\n</code> continua lá.", "Linhas são strings, e string não tem o método <code>read</code> (ele é do arquivo): AttributeError."],
         "passos": [r"Cada linha chega com o <code>\n</code> no fim: <code>Ana\n</code>.",
                    "<code>strip()</code> remove espaços e quebras de linha das pontas.",
                    "Sai <code>['Ana', 'Bia']</code>."],
         "x": "<code>strip()</code> remove espaços e quebras de linha das pontas. É o primeiro passo ao ler quase qualquer arquivo de texto."},
        {"k": "lacuna", "pergunta": "Complete para gravar cada nome numa linha separada (o programa conta as quebras de linha e mostra <code>2</code>).",
         "codigo": c('''
            import io
            saida = io.StringIO()
            for nome in ["Ana", "Bia"]:
                saida.write(nome + ____)
            print(saida.getvalue().count("\\n"))
         '''),
         "opcoes": ['"\\n"', '" "', '""', '"\\t"'], "correta": 0, "saida": "2",
         "porques": ["", "Com espaço, os nomes ficam na mesma linha, separados por espaço: nenhuma quebra.", "Sem nada, os nomes ficam colados: nenhuma quebra.", r"<code>\t</code> é tabulação, e não quebra de linha."],
         "passos": ["<code>write</code> grava exatamente o texto que recebe: não pula linha sozinho.",
                    "Para cada nome ir para uma linha, junte o <code>\\n</code>: <code>nome + \"\\n\"</code>.",
                    r"São 2 nomes, então 2 quebras: o count de <code>\n</code> dá <code>2</code>."],
         "x": "Diferente do <code>print</code>, <code>write</code> não pula linha sozinho: você inclui o <code>\\n</code>. Ao ler, você tira; ao gravar, você põe."},
        {"k": "erro", "codigo": c('''
            import io
            f = io.StringIO()
            nota = 9.5
            f.write(nota)
            print(f.getvalue())
         '''),
         "linha": 4, "correcao": "f.write(str(nota))", "saida": "9.5",
         "passos": ["Na linha 4, <code>f.write(nota)</code> recebe um float.",
                    "<code>write</code> só aceita texto: <code>TypeError</code>.",
                    "Convertendo com <code>str(nota)</code>, grava 9.5, e o getvalue mostra <code>9.5</code>."],
         "x": "<code>write</code> só aceita texto: <code>TypeError: string argument expected, got 'float'</code>. Converta antes com <code>str()</code> ou use uma f-string."},
        {"k": "erro", "codigo": c('''
            import io
            dados = io.StringIO("ana,30\\nbia,25\\n")
            for linha in dados:
                nome, idade = linha.strip().split(";")
                print(nome, int(idade) + 1)
         '''),
         "linha": 4, "correcao": '    nome, idade = linha.strip().split(",")', "saida": "ana 31\nbia 26",
         "passos": ["O arquivo separa os campos com vírgula: <code>ana,30</code>.",
                    "Na linha 4, <code>split(\";\")</code> não acha nenhum ponto e vírgula e devolve a linha inteira num pedaço só.",
                    "Desempacotar um pedaço em duas variáveis dá <code>ValueError</code>. Com <code>split(\",\")</code>, sai ana 31 e bia 26."],
         "x": "O separador do arquivo é a vírgula. Com <code>split(\";\")</code> a linha inteira vira um pedaço só, e desempacotar em duas variáveis dá <code>ValueError</code>."},
        {"k": "conceito", "pergunta": "Qual modo do <code>open</code> apaga o conteúdo do arquivo antes de gravar?",
         "opcoes": ["<code>\"w\"</code>", "<code>\"a\"</code>", "<code>\"r\"</code>", "Nenhum: o Python sempre acrescenta"],
         "correta": 0,
         "porques": ["", "<code>\"a\"</code> acrescenta no fim, sem apagar nada.", "<code>\"r\"</code> só lê.", "Com <code>\"w\"</code>, o conteúdo anterior some."],
         "passos": ["<code>open(arquivo, \"w\")</code> abre para escrita do zero: apaga o conteúdo anterior.",
                    "<code>\"a\"</code> abre para acrescentar no fim, e <code>\"r\"</code>, só para ler.",
                    "Por isso, para adicionar registros a um log, use <code>\"a\"</code>."],
         "x": "<code>\"w\"</code> (write) recomeça o arquivo do zero; <code>\"a\"</code> (append) acrescenta no fim; <code>\"r\"</code> (read) só lê. Errar o modo é um jeito clássico de perder dados."},
        {"k": "conceito", "pergunta": "Um arquivo com acentos aparece com caracteres estranhos (<code>Ã§</code> no lugar de <code>ç</code>). O que provavelmente faltou no <code>open</code>?",
         "opcoes": ["<code>encoding=\"utf-8\"</code>", "O modo <code>\"w\"</code>", "Um <code>strip()</code>", "Fechar o arquivo"],
         "correta": 0,
         "porques": ["", "O modo decide se lê ou grava, e não como os acentos são decodificados.", "<code>strip()</code> tira espaços das pontas; não corrige acentos.", "Esquecer de fechar pode perder dados gravados, mas não troca os acentos."],
         "passos": ["Texto em arquivo é guardado como bytes, numa codificação (como a UTF-8).",
                    "Se a leitura usar outra codificação, os bytes dos acentos viram caracteres errados, como Ã§.",
                    "Informando <code>encoding=\"utf-8\"</code> no open, a leitura bate com a gravação."],
         "x": "Sem o encoding, o Python usa o padrão do sistema, que no Windows nem sempre é UTF-8. Informe sempre: <code>open(arq, encoding=\"utf-8\")</code>."},
    ],

    # ------------------------------------------------------------------ Classes
    "Orientação a objetos (classes, métodos, herança)": [
        {"k": "saida", "codigo": c('''
            class Conta:
                def __init__(self, titular, saldo=0):
                    self.titular = titular
                    self.saldo = saldo

                def depositar(self, valor):
                    self.saldo += valor

            c = Conta("Ana")
            c.depositar(50)
            c.depositar(30)
            print(c.titular, c.saldo)
         '''),
         "opcoes": ["Ana 80", "Ana 30", "Ana 0", "TypeError"],
         "correta": 0,
         "porques": ["", "Os depósitos se acumulam: o primeiro (50) não é substituído pelo segundo.", "Os depósitos mudam <code>self.saldo</code>: ele não fica no valor inicial.", "<code>Conta(\"Ana\")</code> é válido: saldo tem valor padrão."],
         "passos": ["<code>Conta(\"Ana\")</code> roda o <code>__init__</code>: titular = Ana e saldo = 0.",
                    "Cada <code>depositar</code> soma em <code>self.saldo</code>: 0 + 50 = 50, depois 50 + 30 = 80.",
                    "O print mostra <code>Ana 80</code>."],
         "x": "Um objeto guarda estado: seus atributos (como <code>self.saldo</code>) duram enquanto ele existe, e os métodos os alteram. O <code>__init__</code> define o estado inicial."},
        {"k": "saida", "codigo": c('''
            class Contador:
                def __init__(self):
                    self.n = 0

                def clicar(self):
                    self.n += 1

            a = Contador()
            b = Contador()
            a.clicar()
            a.clicar()
            b.clicar()
            print(a.n, b.n)
         '''),
         "opcoes": ["2 1", "3 3", "1 2", "2 2"],
         "correta": 0,
         "porques": ["", "Cada objeto tem o seu próprio n: os cliques não são somados entre eles.", "Os valores estão trocados: a recebeu dois cliques, e b, um.", "b recebeu só um clique: o n dele é 1."],
         "passos": ["<code>a</code> e <code>b</code> são dois objetos, cada um com o seu <code>self.n</code>, começando em 0.",
                    "a.clicar() duas vezes: a.n = 2.",
                    "b.clicar() uma vez: b.n = 1."],
         "x": "Cada objeto tem seus próprios atributos: <code>a</code> e <code>b</code> saem do mesmo molde, mas contam separado."},
        {"k": "saida", "codigo": c('''
            class Animal:
                def falar(self):
                    return "..."

            class Cachorro(Animal):
                def falar(self):
                    return "Au!"

            class Peixe(Animal):
                pass

            print(Cachorro().falar(), Peixe().falar())
         '''),
         "opcoes": ["Au! ...", "Au! Au!", "... ...", "AttributeError"],
         "correta": 0,
         "porques": ["", "Peixe não herda de Cachorro: herda de Animal, cujo falar devolve ...", "Cachorro tem o seu próprio falar, que substitui o de Animal.", "Peixe herda o falar de Animal: o método existe."],
         "passos": ["<code>Cachorro().falar()</code>: Cachorro tem o seu próprio falar, que devolve Au!",
                    "<code>Peixe().falar()</code>: Peixe não define falar, então usa o herdado de Animal, que devolve ...",
                    "Sai <code>Au! ...</code>."],
         "x": "<code>Cachorro</code> reescreve o método. <code>Peixe</code> não tem um <code>falar</code> próprio e herda o de <code>Animal</code>."},
        {"k": "saida", "codigo": c('''
            class Pessoa:
                def __init__(self, nome):
                    self.nome = nome

            class Aluno(Pessoa):
                def __init__(self, nome, curso):
                    super().__init__(nome)
                    self.curso = curso

            a = Aluno("Bia", "IA")
            print(a.nome, "-", a.curso)
         '''),
         "opcoes": ["Bia - IA", "IA - Bia", "AttributeError", "Bia - None"],
         "correta": 0,
         "porques": ["", "A ordem dos argumentos é nome e depois curso: a.nome é Bia, e a.curso é IA.", "<code>super().__init__(nome)</code> guarda o nome: o atributo existe.", "O curso foi guardado em <code>self.curso</code>: não é None."],
         "passos": ["<code>Aluno(\"Bia\", \"IA\")</code> roda o __init__ do Aluno.",
                    "<code>super().__init__(nome)</code> roda o __init__ de Pessoa, que guarda self.nome = Bia.",
                    "Depois, self.curso = IA: sai <code>Bia - IA</code>."],
         "x": "<code>super().__init__(nome)</code> chama o <code>__init__</code> da classe mãe, que guarda o nome. Depois, o <code>Aluno</code> acrescenta o curso."},
        {"k": "saida", "codigo": c('''
            class Produto:
                def __init__(self, nome, preco):
                    self.nome = nome
                    self.preco = preco

                def __str__(self):
                    return f"{self.nome} custa {self.preco:.2f}"

            print(Produto("Café", 10))
         '''),
         "opcoes": ["Café custa 10.00", "Café custa 10", "Produto", "Café 10"],
         "correta": 0,
         "porques": ["", "<code>:.2f</code> mostra o preço com 2 casas: 10.00.", "Com <code>__str__</code> definido, o print mostra o texto dele, e não o nome da classe.", "O texto vem do <code>__str__</code>, que inclui a palavra custa."],
         "passos": ["O print chama o <code>__str__</code> do objeto para saber o que mostrar.",
                    "O <code>__str__</code> monta <code>f\"{self.nome} custa {self.preco:.2f}\"</code>.",
                    "Com preço 10 e 2 casas: <code>Café custa 10.00</code>."],
         "x": "Definir <code>__str__</code> ensina o Python a mostrar o seu objeto de um jeito legível. Sem ele, o print mostraria algo como <code>&lt;__main__.Produto object at 0x...&gt;</code>."},
        {"k": "lacuna", "pergunta": "Complete para o método funcionar e o programa mostrar <code>True</code>.",
         "codigo": c('''
            class Lampada:
                def __init__(self):
                    self.acesa = False

                def ligar(____):
                    self.acesa = True

            l = Lampada()
            l.ligar()
            print(l.acesa)
         '''),
         "opcoes": ["self", "", "acesa", "this"], "correta": 0, "saida": "True",
         "porques": ["", "Sem parâmetro, o método não aceita o objeto que o Python passa sozinho: TypeError.", "O primeiro parâmetro passaria a se chamar acesa, e o <code>self</code> usado no corpo não existiria: NameError.", "<code>this</code> é de outras linguagens; com ele como nome, o <code>self</code> do corpo não existe: NameError."],
         "passos": ["Ao chamar <code>l.ligar()</code>, o Python passa o próprio objeto l como primeiro argumento.",
                    "O método precisa de um parâmetro para recebê-lo: por convenção, <code>self</code>.",
                    "<code>self.acesa = True</code> muda o atributo de l, e o print mostra <code>True</code>."],
         "x": "Todo método recebe o próprio objeto como primeiro parâmetro, por convenção chamado <code>self</code>. <code>l.ligar()</code> vira, por baixo, <code>Lampada.ligar(l)</code>."},
        {"k": "lacuna", "pergunta": "Complete para a moto herdar o método da classe mãe e o programa mostrar <code>veículo com 2 rodas</code>.",
         "codigo": c('''
            class Veiculo:
                def descrever(self):
                    return "veículo com " + str(self.rodas) + " rodas"

            class Moto____:
                rodas = 2

            print(Moto().descrever())
         '''),
         "opcoes": ["(Veiculo)", "", "[Veiculo]", "(self)"], "correta": 0, "saida": "veículo com 2 rodas",
         "porques": ["", "Sem a classe mãe entre parênteses, Moto não herda nada, e <code>descrever</code> não existe nela: AttributeError.", "Colchetes, aqui, criam um parâmetro de tipo (um recurso de tipagem), e não herança: Moto continua sem o método descrever (AttributeError).", "<code>self</code> não existe fora dos métodos: NameError."],
         "passos": ["A herança se declara com a classe mãe entre parênteses: <code>class Moto(Veiculo):</code>.",
                    "Assim Moto ganha o método descrever, que usa <code>self.rodas</code>.",
                    "Moto define rodas = 2: sai <code>veículo com 2 rodas</code>."],
         "x": "<code>class Moto(Veiculo):</code> faz a moto herdar tudo de <code>Veiculo</code>. Sem isso, <code>descrever</code> não existe na moto (<code>AttributeError</code>)."},
        {"k": "erro", "codigo": c('''
            class Termometro:
                def __init__(self, graus):
                    graus = graus

                def mostrar(self):
                    print(self.graus, "°C")

            t = Termometro(25)
            t.mostrar()
         '''),
         "linha": 3, "correcao": "        self.graus = graus", "saida": "25 °C",
         "passos": ["Na linha 3, <code>graus = graus</code> só atribui o parâmetro a ele mesmo: nada é guardado no objeto.",
                    "Em <code>mostrar</code>, <code>self.graus</code> não existe: <code>AttributeError</code>.",
                    "Com <code>self.graus = graus</code>, o valor fica no objeto, e sai <code>25 °C</code>."],
         "x": "Sem o <code>self.</code>, o valor vai para uma variável local que some no fim do <code>__init__</code>. Depois, <code>self.graus</code> não existe: <code>AttributeError</code>."},
        {"k": "erro", "codigo": c('''
            class Retangulo:
                def __init__(self, largura, altura):
                    self.largura = largura
                    self.altura = altura

                def area(self):
                    return self.largura * self.altura

            r = Retangulo(3)
            print(r.area())
         '''),
         "linha": 9, "correcao": "r = Retangulo(3, 4)", "saida": "12",
         "passos": ["O <code>__init__</code> tem dois parâmetros além do self: largura e altura.",
                    "Na linha 9, a criação passa só um: <code>TypeError</code>, porque faltou a altura.",
                    "Com <code>Retangulo(3, 4)</code>, a área sai 12."],
         "x": "O <code>__init__</code> pede largura e altura (o <code>self</code> vem sozinho). Com um só argumento: <code>TypeError</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre classe e objeto?",
         "opcoes": ["A classe é o molde; cada objeto é um exemplar criado a partir dela, com os próprios valores", "São a mesma coisa", "O objeto é o molde e a classe é o exemplar", "Classe guarda dados; objeto guarda só funções"],
         "correta": 0,
         "porques": ["", "Não são: de uma classe saem quantos objetos você quiser.", "Está invertido: a classe é o molde, e o objeto, o exemplar.", "Os dois combinam dados e funções: a classe define os métodos, e cada objeto guarda os próprios dados."],
         "passos": ["A classe descreve atributos e métodos, como a planta de uma casa.",
                    "Cada objeto é criado a partir dela, com <code>Classe(...)</code>, como cada casa construída.",
                    "Objetos da mesma classe têm os mesmos métodos, mas valores próprios."],
         "x": "<code>Conta</code> é a classe; <code>Conta(\"Ana\")</code> e <code>Conta(\"Bia\")</code> são dois objetos, cada um com o próprio saldo."},
    ],

    # ------------------------------------------------------------------ Ambientes
    "Ambientes virtuais e pip": [
        {"k": "conceito", "pergunta": "Qual comando cria um ambiente virtual na pasta <code>.venv</code>?",
         "opcoes": ["<code>python -m venv .venv</code>", "<code>pip install venv</code>", "<code>python .venv</code>", "<code>git init .venv</code>"],
         "correta": 0,
         "porques": ["", "O venv já vem com o Python: não se instala com pip.", "<code>python .venv</code> tentaria rodar a pasta como programa.", "<code>git init</code> cria um repositório do Git, e não um ambiente Python."],
         "passos": ["O módulo <code>venv</code> já vem com o Python.",
                    "<code>python -m venv .venv</code> roda esse módulo e cria a pasta .venv.",
                    "Lá dentro ficam um Python e um pip só do projeto."],
         "x": "O <code>venv</code> já vem com o Python: <code>python -m venv .venv</code> cria uma pasta com um Python só do projeto."},
        {"k": "conceito", "pergunta": "No Windows (PowerShell), como ativar o ambiente criado em <code>.venv</code>?",
         "opcoes": ["<code>.venv\\Scripts\\Activate.ps1</code>", "<code>pip activate .venv</code>", "<code>python -m activate</code>", "<code>cd .venv</code>"],
         "correta": 0,
         "porques": ["", "O pip não ativa ambientes: ele só instala pacotes.", "Não existe um módulo activate: a ativação é um script dentro da pasta do ambiente.", "Entrar na pasta não ativa nada: o terminal continua usando o Python global."],
         "passos": ["Cada ambiente traz um script de ativação.",
                    r"No Windows (PowerShell), ele fica em <code>.venv\Scripts\Activate.ps1</code>.",
                    "Rodando o script, o terminal passa a usar o Python e o pip do ambiente."],
         "x": "No Linux e no macOS é <code>source .venv/bin/activate</code>. Entrar na pasta com <code>cd</code> não ativa nada."},
        {"k": "conceito", "pergunta": "Como saber se o ambiente virtual está ativo no terminal?",
         "opcoes": ["O nome dele, como <code>(.venv)</code>, aparece no começo da linha do terminal", "O terminal fica com outra cor", "Aparece uma janela avisando", "Não dá para saber"],
         "correta": 0,
         "porques": ["", "A cor do terminal não muda com a ativação.", "Nenhuma janela aparece: a ativação é silenciosa.", "Dá para saber: o prompt mostra o nome do ambiente."],
         "passos": ["Ao ativar, o script muda o prompt do terminal.",
                    "O nome do ambiente aparece entre parênteses no começo da linha, como <code>(.venv)</code>.",
                    "Para conferir de outro jeito, <code>python -c \"import sys; print(sys.prefix)\"</code> mostra a pasta do Python em uso."],
         "x": "Com o ambiente ativo, <code>python</code> e <code>pip</code> passam a ser os do projeto, e o prompt mostra o nome dele entre parênteses."},
        {"k": "conceito", "pergunta": "O que <code>pip freeze &gt; requirements.txt</code> faz?",
         "codigo": "pip freeze > requirements.txt",
         "opcoes": ["Grava num arquivo a lista dos pacotes instalados, com as versões", "Congela o ambiente para ninguém instalar mais nada", "Instala os pacotes listados no arquivo", "Apaga os pacotes que não estão no arquivo"],
         "correta": 0,
         "porques": ["", "Apesar do nome, freeze não trava nada: só lista os pacotes.", "Instalar a partir do arquivo é <code>pip install -r requirements.txt</code>.", "Nada é apagado: o comando só lê o que está instalado e grava a lista."],
         "passos": ["<code>pip freeze</code> lista os pacotes instalados no ambiente, com as versões (como <code>pandas==2.2.2</code>).",
                    "O <code>&gt;</code> manda essa lista para um arquivo, em vez de mostrá-la na tela.",
                    "O requirements.txt vira a receita para recriar o ambiente."],
         "x": "O <code>&gt;</code> manda a saída do comando para o arquivo. Com ele, outra pessoa recria o mesmo ambiente."},
        {"k": "conceito", "pergunta": "Você clonou um projeto que tem <code>requirements.txt</code>. Com o ambiente criado e ativo, qual comando instala tudo?",
         "opcoes": ["<code>pip install -r requirements.txt</code>", "<code>pip freeze requirements.txt</code>", "<code>python requirements.txt</code>", "<code>pip install requirements</code>"],
         "correta": 0,
         "porques": ["", "<code>pip freeze</code> lista os pacotes; não instala nada.", "<code>python requirements.txt</code> tentaria rodar o arquivo como programa.", "Sem o <code>-r</code>, o pip procura um pacote chamado requirements."],
         "passos": ["O arquivo lista os pacotes e as versões do projeto.",
                    "A opção <code>-r</code> manda o pip ler a lista de um arquivo.",
                    "<code>pip install -r requirements.txt</code> instala tudo de uma vez."],
         "x": "O <code>-r</code> diz ao pip para ler a lista de um arquivo e instalar cada pacote, nas versões indicadas."},
        {"k": "conceito", "pergunta": "A pasta <code>.venv</code> deve ir para o Git?",
         "opcoes": ["Não: ela é grande e depende da máquina. Vai para o <code>.gitignore</code>; o <code>requirements.txt</code> é que vai para o Git", "Sim: sem ela o projeto não roda", "Sim, mas só no primeiro commit", "Tanto faz"],
         "correta": 0,
         "porques": ["", "O projeto roda sem ela: quem clonar recria o ambiente com o requirements.txt.", "Nem no primeiro commit: a pasta é grande e feita para a sua máquina.", "Não é indiferente: subir a .venv incha o repositório e quebra em outros sistemas."],
         "passos": ["A .venv tem milhares de arquivos e depende do sistema e da versão do Python da sua máquina.",
                    "O que descreve o ambiente é o requirements.txt, pequeno e portátil.",
                    "Por isso a .venv vai para o .gitignore, e o requirements.txt, para o Git."],
         "x": "Quem clonar recria o ambiente a partir do <code>requirements.txt</code>, que é pequeno e serve em qualquer sistema."},
        {"k": "conceito", "pergunta": "O que o <code>==2.2.2</code> faz neste comando?",
         "codigo": "pip install pandas==2.2.2",
         "opcoes": ["Instala exatamente a versão 2.2.2", "Instala a versão mais nova, se for maior que 2.2.2", "Confere se a versão instalada é a 2.2.2, sem instalar", "Instala o pandas duas vezes"],
         "correta": 0,
         "porques": ["", "<code>==</code> fixa a versão exata; para aceitar versões maiores, seria <code>&gt;=</code>.", "O pip install instala: com ==, ele garante essa versão exata.", "O <code>==</code> não repete nada: indica a versão."],
         "passos": ["No pip, <code>pacote==versão</code> pede uma versão exata.",
                    "<code>pip install pandas==2.2.2</code> instala a 2.2.2 (trocando outra, se já houver).",
                    "Outros operadores: <code>&gt;=</code> (no mínimo) e <code>~=</code> (compatível)."],
         "x": "Fixar a versão evita surpresas: o código que funcionou hoje continua funcionando quando alguém instalar daqui a um ano."},
        {"k": "conceito", "pergunta": "Você rodou <code>pip install</code> sem ativar o ambiente. O que aconteceu?",
         "opcoes": ["O pacote foi para o Python global da máquina, e não para o projeto", "O pip recusou a instalação", "O pacote foi para o ambiente mesmo assim", "Nada foi instalado"],
         "correta": 0,
         "porques": ["", "O pip instala sem reclamar: ele só não sabe que você queria o ambiente.", "Sem ativar, o terminal não sabe do ambiente: o pip usado é o do Python global.", "A instalação aconteceu, só que no lugar errado."],
         "passos": ["Sem ativar, os comandos <code>python</code> e <code>pip</code> do terminal são os do Python principal.",
                    "O pacote foi instalado nesse Python global.",
                    "Ative o ambiente e instale de novo; para garantir, use <code>python -m pip install ...</code>."],
         "x": "Sem ativar, <code>pip</code> é o do Python principal. Ative primeiro, ou use <code>python -m pip</code> já dentro do ambiente."},
        {"k": "conceito", "pergunta": "Dois projetos precisam de versões diferentes do mesmo pacote. Como resolver?",
         "opcoes": ["Um ambiente virtual para cada projeto", "Instalar as duas versões no Python global", "Trocar a versão toda vez que mudar de projeto", "Não tem solução: use a versão mais nova nos dois"],
         "correta": 0,
         "porques": ["", "Um mesmo Python só guarda uma versão de cada pacote: a segunda instalação substitui a primeira.", "Trocar a cada vez funciona, mas é lento e fácil de esquecer: os ambientes resolvem isso de vez.", "Tem solução: cada projeto com o seu ambiente."],
         "passos": ["Cada ambiente virtual tem a sua própria pasta de pacotes.",
                    "Projeto A: ambiente com a versão 1; projeto B: ambiente com a versão 2.",
                    "Ao ativar o ambiente de cada projeto, cada um usa a sua versão."],
         "x": "É exatamente para isso que servem os ambientes: cada projeto com seus pacotes e versões, sem um atrapalhar o outro."},
        {"k": "conceito", "pergunta": "Você instalou o pandas, mas o script ainda dá este erro. Qual é a causa mais provável?",
         "codigo": "ModuleNotFoundError: No module named 'pandas'",
         "opcoes": ["O script está rodando com outro Python (o ambiente não está ativo no terminal ou não foi escolhido no editor)", "O pandas está com defeito", "Falta reiniciar o computador", "O nome do arquivo está errado"],
         "correta": 0,
         "porques": ["", "Um pacote com defeito daria outro erro; <code>No module named</code> quer dizer que o Python em uso não o encontrou.", "Reiniciar não muda qual Python roda o script.", "O erro fala do módulo pandas, e não do nome do seu arquivo."],
         "passos": ["<code>ModuleNotFoundError</code> quer dizer: o Python que está rodando não acha o pacote.",
                    "Se o pandas foi instalado num ambiente, mas o script roda com outro Python, ele não é achado.",
                    "Ative o ambiente no terminal e, no editor, escolha o interpretador da .venv."],
         "x": "O pacote está num Python e o script roda em outro. Ative o ambiente no terminal e, no editor, escolha o interpretador da pasta <code>.venv</code>."},
    ],

    # ------------------------------------------------------------------ Async
    "Python assíncrono (async/await)": [
        {"k": "saida", "codigo": c('''
            import asyncio

            async def dobro(x):
                return x * 2

            async def main():
                r = await asyncio.gather(dobro(1), dobro(2), dobro(3))
                print(r)

            asyncio.run(main())
         '''),
         "opcoes": ["[2, 4, 6]", "[1, 2, 3]", "(2, 4, 6)", "6"],
         "correta": 0,
         "porques": ["", "Esses são os argumentos; o gather devolve os resultados, os dobros.", "O gather devolve uma lista, e não uma tupla.", "6 é só o último resultado; o gather junta todos."],
         "passos": ["Cada <code>dobro(x)</code> é uma corrotina que devolve x * 2.",
                    "<code>asyncio.gather</code> roda as três e espera todas terminarem.",
                    "Os resultados vêm numa lista, na ordem da chamada: <code>[2, 4, 6]</code>."],
         "x": "<code>asyncio.gather</code> é o jeito de disparar várias tarefas assíncronas e esperar todas. O resultado vem numa lista, na mesma ordem dos argumentos."},
        {"k": "saida", "codigo": c('''
            import asyncio

            async def tarefa(nome, espera):
                await asyncio.sleep(espera)
                print("terminou", nome)
                return nome

            async def main():
                r = await asyncio.gather(tarefa("a", 0.03), tarefa("b", 0.01), tarefa("c", 0.02))
                print(r)

            asyncio.run(main())
         '''),
         "opcoes": ["terminou b\nterminou c\nterminou a\n['a', 'b', 'c']", "terminou a\nterminou b\nterminou c\n['a', 'b', 'c']", "terminou b\nterminou c\nterminou a\n['b', 'c', 'a']", "terminou a\nterminou b\nterminou c\n['b', 'c', 'a']"],
         "correta": 0,
         "porques": ["", "As tarefas esperam ao mesmo tempo: quem espera menos termina primeiro, então a ordem dos prints é b, c, a.", "A lista de resultados segue a ordem da chamada (a, b, c), e não a ordem em que as tarefas terminaram.", "Está tudo invertido: os prints saem na ordem de término (b, c, a), e a lista, na ordem da chamada."],
         "passos": ["As três tarefas começam juntas: a espera 0,03 s, b espera 0,01 s e c, 0,02 s.",
                    "Elas terminam por ordem de espera: <code>terminou b</code>, <code>terminou c</code> e <code>terminou a</code>.",
                    "O gather devolve os resultados na ordem da chamada: <code>['a', 'b', 'c']</code>."],
         "x": "As três esperam ao mesmo tempo, então terminam por ordem de espera: b, c, a. Já a lista de resultados mantém a ordem da chamada."},
        {"k": "saida", "codigo": c('''
            async def ola():
                return "oi"

            c = ola()
            print(type(c).__name__)
            c.close()
         '''),
         "opcoes": ["coroutine", "oi", "str", "function"],
         "correta": 0,
         "porques": ["", "O corpo da função não roda só com a chamada: o “oi” nunca é devolvido aqui.", "Chamar uma função async não devolve o valor do return: devolve uma corrotina.", "<code>ola</code> é uma função, mas <code>ola()</code> é o que ela cria: uma corrotina."],
         "passos": ["<code>ola()</code>, numa função <code>async</code>, não executa o corpo.",
                    "Ela devolve um objeto corrotina, que só roda com <code>await</code> ou <code>asyncio.run</code>.",
                    "O tipo desse objeto é <code>coroutine</code>. (O close() só descarta a corrotina, sem rodá-la.)"],
         "x": "Chamar uma função <code>async</code> não roda o corpo dela: só cria uma corrotina. Ela roda quando alguém faz <code>await</code> (ou <code>asyncio.run</code>)."},
        {"k": "saida", "pergunta": "Cinco chamadas, mas o semáforo deixa passar no máximo duas por vez. Qual foi o pico de chamadas ao mesmo tempo?",
         "codigo": c('''
            import asyncio

            async def chamar(limite, ativos, pico):
                async with limite:
                    ativos[0] += 1
                    pico[0] = max(pico[0], ativos[0])
                    await asyncio.sleep(0.01)
                    ativos[0] -= 1

            async def main():
                limite = asyncio.Semaphore(2)
                ativos, pico = [0], [0]
                await asyncio.gather(*(chamar(limite, ativos, pico) for _ in range(5)))
                print(pico[0])

            asyncio.run(main())
         '''),
         "opcoes": ["2", "5", "1", "0"],
         "correta": 0,
         "porques": ["", "O semáforo deixa passar só 2 por vez: as outras 3 esperam do lado de fora.", "Com duas vagas, duas chamadas chegam a rodar juntas: o pico é 2.", "As chamadas rodam, sim: pelo menos uma esteve ativa."],
         "passos": ["As 5 chamadas são disparadas juntas pelo gather.",
                    "<code>async with limite</code> só deixa entrar 2 de cada vez; as outras esperam uma vaga.",
                    "O contador de ativas nunca passa de 2: o pico é <code>2</code>."],
         "x": "O <code>Semaphore(2)</code> funciona como uma catraca com duas vagas: as outras chamadas esperam a vez. É assim que você respeita o limite de uso de uma API."},
        {"k": "lacuna", "pergunta": "Complete para esperar o resultado da corrotina e o programa mostrar <code>42</code>.",
         "codigo": c('''
            import asyncio

            async def buscar():
                await asyncio.sleep(0)
                return 42

            async def main():
                valor = ____ buscar()
                print(valor)

            asyncio.run(main())
         '''),
         "opcoes": ["await", "async", "yield", "return"], "correta": 0, "saida": "42",
         "porques": ["", "<code>async</code> serve para declarar funções (<code>async def</code>), e não para esperar resultados: SyntaxError.", "<code>yield</code> transforma main num gerador assíncrono, que o asyncio.run não aceita: TypeError.", "<code>valor = return ...</code> não é uma forma válida: SyntaxError."],
         "passos": ["<code>buscar()</code> cria uma corrotina; para pegar o resultado, é preciso esperá-la.",
                    "<code>await buscar()</code> espera e entrega o valor devolvido, 42.",
                    "O print mostra <code>42</code>."],
         "x": "<code>await</code> espera a corrotina terminar e entrega o valor que ela devolveu. Enquanto isso, o Python pode adiantar outras tarefas."},
        {"k": "lacuna", "pergunta": "Complete para rodar a corrotina principal a partir de um programa comum.",
         "codigo": c('''
            import asyncio

            async def main():
                print("rodando")

            asyncio.____(main())
         '''),
         "opcoes": ["run", "start", "executar", "loop"], "correta": 0, "saida": "rodando",
         "porques": ["", "O asyncio não tem uma função start: AttributeError.", "Os nomes do asyncio são em inglês, e executar não existe: AttributeError.", "Não existe <code>asyncio.loop</code>; o laço de eventos é criado pelo run: AttributeError."],
         "passos": ["Um programa comum não pode usar await direto.",
                    "<code>asyncio.run(main())</code> cria o laço de eventos e roda a corrotina até o fim.",
                    "main imprime <code>rodando</code>."],
         "x": "<code>asyncio.run(main())</code> é a porta de entrada: cria o laço de eventos, roda a corrotina até o fim e fecha tudo."},
        {"k": "erro", "codigo": c('''
            import asyncio

            async def dobro(x):
                return x * 2

            def main():
                r = await dobro(5)
                print(r)

            asyncio.run(main())
         '''),
         "linha": 6, "correcao": "async def main():", "saida": "10",
         "passos": ["A linha 7 usa <code>await</code>, mas main foi declarada com <code>def</code> comum, na linha 6.",
                    "<code>await</code> só é permitido dentro de <code>async def</code>: <code>SyntaxError</code>, e nada roda.",
                    "Com <code>async def main():</code>, o programa mostra <code>10</code>."],
         "x": "<code>await</code> só pode aparecer dentro de <code>async def</code>. Num <code>def</code> comum, é <code>SyntaxError</code>, e o programa nem começa."},
        {"k": "erro", "codigo": c('''
            import asyncio

            async def main():
                await asyncio.sleep(0)
                print("pronto")

            asyncio.run(main)
         '''),
         "linha": 7, "correcao": "asyncio.run(main())", "saida": "pronto",
         "passos": ["Na linha 7, <code>asyncio.run(main)</code> recebe a função, e não uma corrotina.",
                    "Uma corrotina só nasce quando a função async é chamada: <code>main()</code>. Sem isso, o run recusa com erro.",
                    "Com <code>asyncio.run(main())</code>, aparece <code>pronto</code>."],
         "x": "<code>asyncio.run</code> precisa de uma corrotina, que nasce ao chamar a função async: <code>main()</code>, com parênteses. O nome sozinho é só a função."},
        {"k": "conceito", "pergunta": "Em que situação o async faz o programa ficar mais rápido?",
         "opcoes": ["Quando o tempo é gasto esperando (rede, API, disco): enquanto uma resposta não chega, outras chamadas andam", "Em contas pesadas, porque usa mais núcleos do processador", "Em qualquer programa, sempre", "Só em programas com interface gráfica"],
         "correta": 0,
         "porques": ["", "Async roda tudo numa thread só: não usa mais núcleos nem acelera contas.", "Sem espera para aproveitar, o async não acelera nada (e pode até deixar mais lento).", "Interfaces gráficas usam outras técnicas; o async serve para qualquer programa que espera rede ou disco."],
         "passos": ["Muito do tempo de um programa que chama APIs é espera: a resposta ainda não chegou.",
                    "Com async, enquanto uma chamada espera, outra pode começar.",
                    "Dez esperas de 1 s acontecem ao mesmo tempo: o total cai para cerca de 1 s."],
         "x": "Async aproveita a espera. Dez chamadas de 1 segundo a uma API levam uns 10 s em sequência e cerca de 1 s com <code>gather</code>."},
        {"k": "conceito", "pergunta": "Uma função só faz contas pesadas, sem rede nem disco. Transformá-la em <code>async</code> vai acelerar?",
         "opcoes": ["Não: não há espera para aproveitar, e a conta ocupa o processador do mesmo jeito", "Sim, sempre fica 2 vezes mais rápida", "Sim, porque roda em outro computador", "Só se usar <code>asyncio.sleep</code>"],
         "correta": 0,
         "porques": ["", "Não há ganho automático: sem esperas, o async só muda a forma de escrever.", "O async não envia nada para outro computador: tudo roda no mesmo processo.", "<code>asyncio.sleep</code> só cria uma espera artificial; não acelera a conta."],
         "passos": ["Async acelera aproveitando esperas: enquanto uma tarefa espera, outra anda.",
                    "Uma conta pesada não espera nada: ocupa o processador o tempo todo.",
                    "Sem espera para aproveitar, o tempo é o mesmo. Para isso, vetorize com NumPy ou use vários processos."],
         "x": "Async é para quem espera, não para quem calcula. Para contas pesadas, o caminho é vetorizar (NumPy) ou usar vários processos."},
    ],

    # ------------------------------------------------------------------ Git
    "Git: commit, branch, merge": [
        {"k": "conceito", "pergunta": "O <code>git status</code> mostrou isto. O que fazer para incluir <code>app.py</code> no próximo commit?",
         "codigo": c('''
            Changes not staged for commit:
                    modified:   app.py
         '''),
         "opcoes": ["<code>git add app.py</code>", "<code>git commit app.py</code>", "<code>git merge app.py</code>", "Nada: o próximo commit já inclui"],
         "correta": 0,
         "porques": ["", "<code>git commit app.py</code> até grava o arquivo, mas pula a área de preparação; o fluxo padrão é preparar com <code>git add</code> e depois commitar.", "<code>git merge</code> junta branches, e não arquivos.", "Mudanças <i>not staged</i> ficam de fora do commit até serem adicionadas."],
         "passos": ["<i>Changes not staged</i> quer dizer: a mudança existe, mas ainda não foi preparada para o commit.",
                    "<code>git add app.py</code> coloca a mudança na área de preparação.",
                    "Depois, <code>git commit -m \"mensagem\"</code> grava o que foi preparado."],
         "x": "Mudança não preparada (<i>not staged</i>) fica de fora do commit. <code>git add</code> a coloca na área de preparação; depois vem o <code>git commit -m \"...\"</code>."},
        {"k": "conceito", "pergunta": "Qual é a ordem certa para registrar uma versão?",
         "opcoes": ["Editar → <code>git add</code> → <code>git commit -m \"mensagem\"</code>", "<code>git commit</code> → editar → <code>git add</code>", "<code>git add</code> → <code>git merge</code> → editar", "Editar → <code>git commit</code> → <code>git add</code>"],
         "correta": 0,
         "porques": ["", "Um commit antes de editar não grava a mudança, que ainda nem existe.", "O merge junta branches; não faz parte de registrar uma versão.", "Commitar antes do add grava só o que já estava preparado: a mudança nova fica de fora."],
         "passos": ["Edite os arquivos.",
                    "<code>git add</code> escolhe quais mudanças entram.",
                    "<code>git commit -m \"mensagem\"</code> grava a versão, com uma descrição."],
         "x": "<code>add</code> escolhe o que entra; <code>commit</code> fotografa e guarda essa versão, com uma mensagem."},
        {"k": "conceito", "pergunta": "Qual comando cria a branch <code>nova-tela</code> e já muda para ela?",
         "opcoes": ["<code>git switch -c nova-tela</code>", "<code>git branch</code>", "<code>git merge nova-tela</code>", "<code>git commit nova-tela</code>"],
         "correta": 0,
         "porques": ["", "<code>git branch</code> sozinho só lista as branches.", "<code>git merge</code> junta uma branch que já existe na atual.", "<code>git commit</code> grava uma versão; não cria branches."],
         "passos": ["Uma branch é uma linha de trabalho separada.",
                    "<code>git switch -c nova-tela</code> cria a branch (o -c vem de create) e já muda para ela.",
                    "O comando antigo equivalente é <code>git checkout -b nova-tela</code>."],
         "x": "<code>git switch -c</code> cria e troca (o antigo <code>git checkout -b</code> faz o mesmo). <code>git branch</code> sozinho só lista as branches."},
        {"k": "conceito", "pergunta": "Você está na <code>main</code> e quer trazer o trabalho da branch <code>login</code>. Qual comando?",
         "opcoes": ["<code>git merge login</code>", "<code>git switch login</code>", "<code>git add login</code>", "<code>git commit login</code>"],
         "correta": 0,
         "porques": ["", "<code>git switch login</code> muda para a branch login, sem trazer nada para a main.", "<code>git add</code> prepara arquivos, e não branches.", "<code>git commit</code> grava uma versão; não junta branches."],
         "passos": ["O merge traz o trabalho de outra branch para a branch atual.",
                    "Você já está na main.",
                    "<code>git merge login</code> junta os commits da login na main."],
         "x": "O <code>merge</code> junta a outra branch na branch em que você está. Por isso, primeiro vá para a <code>main</code>, depois faça o merge."},
        {"k": "conceito", "pergunta": "Depois de um merge, o arquivo ficou assim. O que isso significa?",
         "codigo": c('''
            <<<<<<< HEAD
            print("Olá")
            =======
            print("Oi")
            >>>>>>> saudacao
         '''),
         "opcoes": ["Conflito: as duas branches mudaram a mesma linha. Você escolhe a versão final, apaga as marcas e faz commit", "O Git corrompeu o arquivo", "O merge deu certo e guardou as duas versões", "É um comentário que o Git adiciona sempre"],
         "correta": 0,
         "porques": ["", "Nada foi corrompido: as marcas são o jeito de o Git mostrar o conflito.", "O merge parou: o Git não sabe qual versão manter e espera a sua decisão.", "As marcas só aparecem quando há conflito, e precisam ser removidas."],
         "passos": ["As duas branches mudaram a mesma linha de jeitos diferentes: o Git não sabe qual vale.",
                    "Ele marca as versões: a sua (HEAD) entre <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code> e <code>=======</code>, e a da outra branch até <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code>.",
                    "Você edita o trecho, deixa só a versão final, apaga as marcas e faz <code>git add</code> e commit."],
         "x": "O Git não adivinha qual mudança vale. Entre <code>&lt;&lt;&lt;</code> e <code>===</code> está a sua versão; entre <code>===</code> e <code>&gt;&gt;&gt;</code>, a da outra branch."},
        {"k": "conceito", "pergunta": "O que <code>git log --oneline</code> mostra?",
         "opcoes": ["Os commits, um por linha, com o código curto e a mensagem", "Só o último commit", "Os arquivos modificados e não salvos", "As branches remotas"],
         "correta": 0,
         "porques": ["", "O log mostra a história inteira, e não só o último commit.", "As mudanças não salvas aparecem no <code>git status</code> e no <code>git diff</code>.", "As branches remotas aparecem com <code>git branch -r</code>."],
         "passos": ["<code>git log</code> mostra a história de commits da branch.",
                    "<code>--oneline</code> resume cada commit numa linha: o código curto e a mensagem.",
                    "É o jeito rápido de ver o que mudou, e em que ordem."],
         "x": "É o jeito rápido de ver a história do projeto. Por isso mensagens claras importam: elas são a história."},
        {"k": "conceito", "pergunta": "Você mudou <code>app.py</code>, não gostou e quer voltar ao que estava no último commit. Qual comando?",
         "opcoes": ["<code>git restore app.py</code>", "<code>git add app.py</code>", "<code>git commit app.py</code>", "<code>git merge app.py</code>"],
         "correta": 0,
         "porques": ["", "<code>git add</code> prepara a mudança para o commit, o contrário do que você quer.", "<code>git commit</code> gravaria a mudança de que você não gostou.", "<code>git merge</code> junta branches; não desfaz mudanças."],
         "passos": ["A mudança ainda não foi commitada: o último commit tem a versão antiga.",
                    "<code>git restore app.py</code> traz o arquivo de volta como estava no último commit.",
                    "Atenção: a mudança descartada se perde de vez."],
         "x": "<code>git restore</code> descarta as mudanças não salvas do arquivo. Cuidado: o que não foi commitado se perde de vez."},
        {"k": "conceito", "pergunta": "Por que fazer commits pequenos, de uma mudança por vez?",
         "opcoes": ["Fica fácil entender, revisar e desfazer uma mudança específica", "O Git cobra por tamanho de commit", "Commits grandes não são aceitos", "Para ter mais commits no perfil"],
         "correta": 0,
         "porques": ["", "O Git é gratuito e não cobra por commit.", "Commits grandes são aceitos; só são difíceis de revisar e de desfazer.", "O objetivo não é quantidade: é poder entender e desfazer cada mudança."],
         "passos": ["Um commit com uma mudança só tem uma mensagem que a descreve bem.",
                    "Na revisão, fica fácil ver o que mudou e por quê.",
                    "Se algo quebrar, dá para desfazer só aquela mudança (com <code>git revert</code>)."],
         "x": "Um commit \"corrige o cálculo do desconto\" se desfaz sem levar junto outras mudanças. Um commit \"várias coisas\" não."},
        {"k": "conceito", "pergunta": "O que é a área de preparação (<i>staging area</i>)?",
         "opcoes": ["O lugar das mudanças escolhidas com <code>git add</code>, prontas para o próximo commit", "Uma branch especial do GitHub", "A pasta onde o Git guarda os backups", "O servidor onde o código é publicado"],
         "correta": 0,
         "porques": ["", "A área de preparação é local, do seu repositório, e não uma branch do GitHub.", "Os commits ficam na pasta .git; a área de preparação é só o que vai entrar no próximo.", "Publicar é o <code>git push</code>; a área de preparação fica na sua máquina."],
         "passos": ["O <code>git add</code> coloca mudanças na área de preparação.",
                    "O <code>git commit</code> grava exatamente o que está ali.",
                    "Assim dá para mudar vários arquivos e commitar só parte deles."],
         "x": "Ela permite montar o commit com calma: você pode mudar cinco arquivos e commitar só dois."},
        {"k": "conceito", "pergunta": "O que <code>git diff</code>, sem argumentos, mostra?",
         "opcoes": ["As mudanças nos arquivos que ainda não foram para a área de preparação", "A diferença entre duas branches remotas", "Os commits que faltam enviar ao GitHub", "Os arquivos que o Git ignora"],
         "correta": 0,
         "porques": ["", "Para comparar branches, é preciso nomeá-las: <code>git diff main..outra</code>.", "Os commits que faltam enviar aparecem no <code>git status</code> (ou no log).", "Os arquivos ignorados estão no .gitignore e não aparecem no diff."],
         "passos": ["Sem argumentos, <code>git diff</code> compara os arquivos com a área de preparação.",
                    "Ele mostra, linha a linha, o que mudou e ainda não foi adicionado.",
                    "Para ver o que já foi preparado, use <code>git diff --staged</code>."],
         "x": "Olhe o <code>git diff</code> antes do <code>add</code>: é a revisão final do que vai entrar no commit."},
    ],

    # ------------------------------------------------------------------ GitHub
    "GitHub: repositórios e README": [
        {"k": "conceito", "pergunta": "O que este comando faz?",
         "codigo": "git remote add origin https://github.com/ana/projeto.git",
         "opcoes": ["Liga o repositório local ao do GitHub, com o apelido <code>origin</code>", "Baixa o projeto do GitHub", "Cria o repositório no GitHub", "Envia os commits para o GitHub"],
         "correta": 0,
         "porques": ["", "Baixar um projeto é o <code>git clone</code> (ou o <code>git pull</code>).", "O repositório precisa já existir no GitHub; o comando só aponta para ele.", "Enviar é o <code>git push</code>; aqui só se registra o endereço."],
         "passos": ["<code>git remote add</code> registra um repositório remoto no seu repositório local.",
                    "<code>origin</code> é o apelido, e a URL é o endereço no GitHub.",
                    "Depois, <code>git push origin main</code> e <code>git pull</code> já sabem para onde ir."],
         "x": "Depois disso, <code>origin</code> passa a significar aquele endereço nos comandos <code>push</code> e <code>pull</code>."},
        {"k": "conceito", "pergunta": "Para que serve o <code>-u</code> em <code>git push -u origin main</code>?",
         "opcoes": ["Para o Git lembrar o destino: das próximas vezes basta <code>git push</code>", "Para enviar só os arquivos atualizados", "Para apagar a branch remota", "Para enviar sem pedir senha"],
         "correta": 0,
         "porques": ["", "O push sempre envia só os commits novos; o -u não muda isso.", "Apagar uma branch remota seria <code>git push origin --delete nome</code>.", "O -u não mexe em autenticação: só lembra o destino."],
         "passos": ["O <code>-u</code> (de upstream) liga a sua branch main à main do origin.",
                    "Na primeira vez, o comando completo é <code>git push -u origin main</code>.",
                    "Daí em diante, bastam <code>git push</code> e <code>git pull</code>."],
         "x": "O <code>-u</code> liga a sua <code>main</code> à <code>main</code> do GitHub. Daí em diante, <code>git push</code> e <code>git pull</code> já sabem para onde ir."},
        {"k": "conceito", "pergunta": "Você vai trabalhar num computador novo, num projeto que já está no GitHub. O primeiro comando é:",
         "opcoes": ["<code>git clone</code> com o endereço do repositório", "<code>git init</code>", "<code>git push</code>", "<code>git merge</code>"],
         "correta": 0,
         "porques": ["", "<code>git init</code> cria um repositório vazio, sem o projeto do GitHub.", "<code>git push</code> envia; num computador novo, ainda não há nada para enviar.", "<code>git merge</code> junta branches de um repositório que você ainda nem tem."],
         "passos": ["O projeto existe no GitHub, mas não no computador novo.",
                    "<code>git clone</code> + o endereço baixa o projeto inteiro, com toda a história.",
                    "O clone já configura o <code>origin</code>, apontando para o GitHub."],
         "x": "<code>clone</code> baixa o projeto inteiro, com toda a história, e já deixa o <code>origin</code> configurado."},
        {"k": "conceito", "pergunta": "Antes de começar a trabalhar num projeto em equipe, qual comando traz o que os colegas enviaram?",
         "opcoes": ["<code>git pull</code>", "<code>git push</code>", "<code>git add</code>", "<code>git status</code>"],
         "correta": 0,
         "porques": ["", "<code>git push</code> envia os seus commits; não traz os dos colegas.", "<code>git add</code> prepara mudanças locais para o commit.", "<code>git status</code> mostra o estado local; não baixa nada."],
         "passos": ["Os colegas enviaram commits para o GitHub.",
                    "<code>git pull</code> traz esses commits e junta com a sua cópia.",
                    "Começar sempre com pull evita trabalhar numa versão velha."],
         "x": "<code>pull</code> traz, <code>push</code> envia. Começar com <code>pull</code> evita trabalhar numa versão velha e ter conflitos depois."},
        {"k": "conceito", "pergunta": "O que deve aparecer logo no começo de um bom README?",
         "opcoes": ["O que o projeto faz e para quem, seguido de como instalar e rodar", "A lista de todos os commits", "As senhas de acesso", "O código completo do projeto"],
         "correta": 0,
         "porques": ["", "A lista de commits já está no Git (no <code>git log</code>); não é o que o leitor procura.", "Senhas nunca vão para o README, nem para o repositório.", "O código já está no repositório; o README explica o projeto."],
         "passos": ["Quem abre um repositório quer saber, primeiro, o que é aquilo.",
                    "Logo em seguida: como instalar e como rodar.",
                    "Detalhes, exemplos e licença vêm depois."],
         "x": "O README é a porta de entrada: em segundos a pessoa precisa entender o que é o projeto e como colocá-lo para rodar."},
        {"k": "conceito", "pergunta": "Qual destes deve ir para o <code>.gitignore</code>?",
         "opcoes": ["A pasta <code>.venv</code> e o arquivo <code>.env</code> com as chaves", "O <code>README.md</code>", "O <code>requirements.txt</code>", "O código <code>.py</code> do projeto"],
         "correta": 0,
         "porques": ["", "O README é a porta de entrada do projeto: precisa estar no repositório.", "O requirements.txt é o que permite recriar o ambiente: precisa estar no repositório.", "O código é o próprio projeto: precisa estar no repositório."],
         "passos": ["O .gitignore lista o que o Git deve ignorar.",
                    "A .venv é grande e feita para a sua máquina; o .env guarda chaves e senhas.",
                    "Os dois ficam de fora; o resto (código, README e requirements) vai para o Git."],
         "x": "Ambiente virtual, segredos e dados grandes ficam fora do repositório. README, código e lista de dependências vão para ele."},
        {"k": "conceito", "pergunta": "Você enviou sem querer uma chave de API para o GitHub. O que fazer primeiro?",
         "opcoes": ["Revogar a chave no serviço e gerar outra: apagar do repositório não basta, porque ela fica no histórico", "Apagar o arquivo e fazer um novo commit", "Deixar o repositório privado", "Nada, ninguém vai ver"],
         "correta": 0,
         "porques": ["", "A chave continua no histórico do Git, acessível nos commits antigos.", "Ela pode ter sido copiada antes; e fechar o repositório não invalida a chave.", "Robôs procuram chaves no GitHub o tempo todo: ela pode ser usada em minutos."],
         "passos": ["Uma chave publicada deve ser tratada como comprometida.",
                    "O primeiro passo é revogá-la no serviço e gerar uma nova.",
                    "Depois, tire a chave do código (use variáveis de ambiente, com o .env no .gitignore)."],
         "x": "Robôs varrem o GitHub atrás de chaves em minutos. A chave vazada precisa morrer; depois você limpa o repositório."},
        {"k": "conceito", "pergunta": "O que é um <i>pull request</i>?",
         "opcoes": ["Um pedido para juntar uma branch na principal, com espaço para revisão e comentários", "O comando <code>git pull</code> feito pelo site", "Um pedido para baixar um projeto", "Um aviso de erro do GitHub"],
         "correta": 0,
         "porques": ["", "Apesar do nome, não tem a ver com o <code>git pull</code>: é um pedido para juntar código.", "Baixar um projeto é o <code>git clone</code>.", "Um PR é um recurso de colaboração, e não um erro."],
         "passos": ["Você trabalha numa branch e envia os commits para o GitHub.",
                    "O pull request pede que essa branch seja juntada na principal.",
                    "Os colegas revisam e comentam, os testes rodam e, depois da aprovação, o PR é juntado."],
         "x": "O PR mostra as mudanças, roda testes e recebe revisões. Só depois de aprovado o código entra na <code>main</code>."},
        {"k": "conceito", "pergunta": "O <code>git push</code> foi recusado com esta mensagem. O que fazer?",
         "codigo": "! [rejected]  main -> main (fetch first)\nUpdates were rejected because the remote contains work that you do not have locally.",
         "opcoes": ["<code>git pull</code> para trazer o que está no GitHub, resolver conflitos se houver, e então <code>git push</code>", "Apagar o repositório e criar outro", "Usar <code>git push --force</code> sempre", "Esperar o GitHub voltar ao normal"],
         "correta": 0,
         "porques": ["", "Não há nada quebrado: só falta trazer os commits novos.", "O --force sobrescreve o GitHub com a sua versão e apaga os commits que você não tem.", "O GitHub está funcionando: ele recusou porque a sua cópia está desatualizada."],
         "passos": ["A mensagem diz que o GitHub tem commits que você não tem.",
                    "<code>git pull</code> traz esses commits e junta com os seus (resolvendo conflitos, se houver).",
                    "Agora o <code>git push</code> é aceito."],
         "x": "Alguém (ou você, em outro computador) enviou commits que você não tem. Traga-os primeiro. O <code>--force</code> apagaria o trabalho dos outros."},
        {"k": "conceito", "pergunta": "Num README escrito em Markdown, o que esta linha vira?",
         "codigo": "## Como instalar",
         "opcoes": ["Um subtítulo", "Um comentário que não aparece", "Um link", "Um bloco de código"],
         "correta": 0,
         "porques": ["", "Comentários em Markdown usam outra sintaxe; o <code>#</code> no começo da linha é título.", "Links em Markdown usam colchetes e parênteses: <code>[texto](url)</code>.", "Bloco de código usa três crases em volta."],
         "passos": ["Em Markdown, linhas que começam com <code>#</code> viram títulos.",
                    "Um <code>#</code> é título; dois (<code>##</code>) são um subtítulo; três, um subtítulo menor.",
                    "<code>## Como instalar</code> vira um subtítulo."],
         "x": "Em Markdown, <code>#</code> é título e <code>##</code> é subtítulo. Para código, use três crases em volta."},
    ],

    # ------------------------------------------------------------------ APIs
    "Consumir APIs com requests e JSON": [
        {"k": "saida", "pergunta": "Uma API respondeu este JSON. O que o programa mostra?",
         "codigo": c('''
            import json

            texto = '{"nome": "cpython", "dono": {"login": "python"}, "estrelas": 65000}'
            dados = json.loads(texto)
            print(dados["dono"]["login"], dados["estrelas"])
         '''),
         "opcoes": ["python 65000", "cpython 65000", "{'login': 'python'} 65000", "KeyError"],
         "correta": 0,
         "porques": ["", "cpython é o nome do repositório; o login está dentro de dono.", "Sozinho, <code>dados[\"dono\"]</code> é o dicionário inteiro; o <code>[\"login\"]</code> desce mais um nível.", "As duas chaves existem: dono (com login dentro) e estrelas."],
         "passos": ["<code>json.loads</code> transforma o texto num dicionário.",
                    "<code>dados[\"dono\"]</code> é outro dicionário, e <code>[\"login\"]</code> pega python.",
                    "<code>dados[\"estrelas\"]</code> é 65000: sai <code>python 65000</code>."],
         "x": "JSON vira dicionários e listas aninhados. Para chegar no login, desça um nível de cada vez: <code>dados[\"dono\"][\"login\"]</code>."},
        {"k": "saida", "codigo": c('''
            import json

            resposta = '{"resultados": [{"cidade": "Recife", "temp": 30}, {"cidade": "Curitiba", "temp": 18}]}'
            dados = json.loads(resposta)
            for item in dados["resultados"]:
                print(item["cidade"], item["temp"])
         '''),
         "opcoes": ["Recife 30\nCuritiba 18", "Recife Curitiba\n30 18", "resultados", "TypeError"],
         "correta": 0,
         "porques": ["", "Cada volta imprime uma linha com a cidade e a temperatura do mesmo item.", "O laço percorre a lista dentro de resultados e imprime os campos de cada item.", "Os itens são dicionários: ler <code>item[\"cidade\"]</code> funciona."],
         "passos": ["<code>dados[\"resultados\"]</code> é uma lista com dois dicionários.",
                    "O for pega um dicionário por volta.",
                    "Cada volta imprime a cidade e a temperatura: <code>Recife 30</code> e <code>Curitiba 18</code>."],
         "x": "Muita API devolve uma lista de itens dentro de uma chave (aqui, <code>\"resultados\"</code>). Percorra a lista e leia os campos de cada item."},
        {"k": "saida", "codigo": c('''
            def tratar(status):
                if 200 <= status < 300:
                    return "ok"
                if 400 <= status < 500:
                    return "erro do pedido"
                return "erro do servidor"

            print(tratar(200), "|", tratar(404), "|", tratar(503))
         '''),
         "opcoes": ["ok | erro do pedido | erro do servidor", "ok | erro do servidor | erro do pedido", "ok | ok | ok", "erro do pedido | erro do pedido | erro do servidor"],
         "correta": 0,
         "porques": ["", "Trocou os dois: 404 está na faixa 400 (erro do pedido), e 503, na faixa 500 (do servidor).", "Só o 200 está na faixa de 200 a 299; os outros caem nos outros testes.", "200 está entre 200 e 300: devolve ok."],
         "passos": ["200: está na faixa de 200 a 299, então <code>ok</code>.",
                    "404: está na faixa de 400 a 499, então <code>erro do pedido</code>.",
                    "503: não cai em nenhuma das duas faixas, então <code>erro do servidor</code>."],
         "x": "Faixa 200: deu certo. Faixa 400: o pedido tem problema (404 = não encontrado, 401 = sem autorização). Faixa 500: o servidor falhou."},
        {"k": "saida", "codigo": c('''
            import json

            dados = json.loads('{"nome": "Ana"}')
            print(dados.get("email", "sem email"))
            print(dados["email"])
         '''),
         "opcoes": ["sem email\nKeyError", "sem email\nNone", "None\nKeyError", "sem email\nsem email"],
         "correta": 0,
         "porques": ["", "Os colchetes não devolvem None: quebram com KeyError quando a chave falta.", "O get recebeu um padrão: devolve “sem email”, e não None.", "A 2ª linha usa colchetes, que não têm padrão: KeyError."],
         "passos": ["<code>dados.get(\"email\", \"sem email\")</code>: a chave falta, então vem o padrão.",
                    "<code>dados[\"email\"]</code>: a chave falta, e os colchetes quebram com <code>KeyError</code>.",
                    "Sai <code>sem email</code> e depois o erro."],
         "x": "Campos de API às vezes faltam. <code>.get(chave, padrão)</code> devolve o padrão; os colchetes quebram com <code>KeyError</code>."},
        {"k": "lacuna", "pergunta": "Complete para transformar o texto JSON em dicionário e o programa mostrar <code>4</code>.",
         "codigo": c('''
            import json

            dados = json.____('{"total": 3}')
            print(dados["total"] + 1)
         '''),
         "opcoes": ["loads", "dumps", "load", "read"], "correta": 0, "saida": "4",
         "porques": ["", "O <code>dumps</code> faz o caminho contrário (de objeto para texto): devolve um texto, e <code>texto[\"total\"]</code> dá TypeError.", "<code>load</code>, sem o s, lê de um arquivo aberto: com um texto, dá AttributeError.", "O módulo json não tem a função read: AttributeError."],
         "passos": ["O dado é um texto em JSON.",
                    "<code>json.loads</code> (load string) converte o texto num dicionário.",
                    "<code>dados[\"total\"] + 1</code> = 3 + 1 = <code>4</code>."],
         "x": "As quatro funções do módulo json: <code>loads</code> e <code>dumps</code> trabalham com textos; <code>load</code> e <code>dump</code>, com arquivos. O s no fim lembra string."},
        {"k": "lacuna", "pergunta": "Complete para mostrar o id do segundo item (<code>9</code>).",
         "codigo": c('''
            import json

            dados = json.loads('{"itens": [{"id": 7}, {"id": 9}]}')
            print(dados["itens"]____["id"])
         '''),
         "opcoes": ["[1]", "[0]", "[2]", "(1)"], "correta": 0, "saida": "9",
         "porques": ["", "<code>[0]</code> é o primeiro item, cujo id é 7.", "A lista tem 2 itens (índices 0 e 1): o 2 não existe.", "Listas não são chamadas com parênteses: TypeError."],
         "passos": ["<code>dados[\"itens\"]</code> é uma lista com dois dicionários.",
                    "O segundo item tem índice 1: <code>[1]</code>.",
                    "<code>[\"id\"]</code> lê o campo: <code>9</code>."],
         "x": "<code>dados[\"itens\"]</code> é uma lista; o segundo item tem índice 1. Depois, <code>[\"id\"]</code> lê o campo dele."},
        {"k": "erro", "codigo": c('''
            import json

            dados = json.loads('{"cidade": "Natal", "temp": 31}')
            print("Em " + dados["cidade"] + " faz " + dados["temp"] + " graus")
         '''),
         "linha": 4, "correcao": 'print("Em " + dados["cidade"] + " faz " + str(dados["temp"]) + " graus")', "saida": "Em Natal faz 31 graus",
         "passos": ["No JSON, <code>31</code> sem aspas vira o número 31.",
                    "Na linha 4, o <code>+</code> tenta juntar texto com esse número: <code>TypeError</code>.",
                    "Com <code>str(dados[\"temp\"])</code> (ou uma f-string), sai <code>Em Natal faz 31 graus</code>."],
         "x": "No JSON, <code>31</code> sem aspas vira número (int). Juntar texto com número dá <code>TypeError</code>: converta com <code>str()</code> ou use uma f-string."},
        {"k": "erro", "codigo": c('''
            import json

            dados = json.loads('{"usuario": {"nome": "Bia", "seguidores": 120}}')
            print(dados["nome"])
         '''),
         "linha": 4, "correcao": 'print(dados["usuario"]["nome"])', "saida": "Bia",
         "passos": ["O JSON tem uma chave só no primeiro nível: usuario.",
                    "Na linha 4, <code>dados[\"nome\"]</code> procura nome no primeiro nível: <code>KeyError</code>.",
                    "Descendo um nível, com <code>dados[\"usuario\"][\"nome\"]</code>, sai <code>Bia</code>."],
         "x": "O nome está dentro de <code>\"usuario\"</code>. No primeiro nível só existe essa chave, então <code>dados[\"nome\"]</code> dá <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Para que serve o <code>timeout=10</code>?",
         "codigo": 'r = requests.get("https://api.exemplo.com/clima", params={"cidade": "Recife"}, timeout=10)',
         "opcoes": ["Desiste se a resposta não chegar em 10 segundos, em vez de travar o programa", "Repete o pedido 10 vezes", "Espera 10 segundos antes de pedir", "Guarda a resposta por 10 minutos"],
         "correta": 0,
         "porques": ["", "O timeout não repete o pedido: só limita a espera.", "O pedido sai na hora; o timeout é o limite de espera pela resposta.", "O requests não guarda respostas; o timeout é sobre a espera."],
         "passos": ["Sem timeout, se o servidor não responder, o programa fica esperando para sempre.",
                    "<code>timeout=10</code> põe um limite: depois de 10 s sem resposta, o requests desiste com erro.",
                    "Esse erro pode ser tratado com try/except, por exemplo, para tentar de novo."],
         "x": "Sem timeout, um servidor lento pode deixar o programa parado para sempre. Já o <code>params</code> monta a URL com <code>?cidade=Recife</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>r.text</code> e <code>r.json()</code>?",
         "opcoes": ["<code>r.text</code> é o corpo da resposta como texto; <code>r.json()</code> converte o JSON em dicionários e listas", "Nenhuma", "<code>r.json()</code> é sempre mais lento e deve ser evitado", "<code>r.text</code> só funciona com HTML"],
         "correta": 0,
         "porques": ["", "Há diferença: um é texto puro, e o outro já vem convertido em estruturas do Python.", "A conversão é rápida, e <code>r.json()</code> é o jeito recomendado de ler JSON.", "<code>r.text</code> devolve o corpo de qualquer resposta como texto, seja HTML, JSON ou outro formato."],
         "passos": ["<code>r.text</code> é o corpo da resposta como uma string.",
                    "<code>r.json()</code> lê esse corpo como JSON e devolve dicionários e listas.",
                    "Com <code>r.json()</code>, você navega direto com colchetes."],
         "x": "Com <code>r.json()</code> você já navega com colchetes. E confira o <code>r.status_code</code> (ou chame <code>r.raise_for_status()</code>) antes de usar a resposta."},
    ],

    # ------------------------------------------------------------------ Assistentes
    "Desenvolver com assistentes de IA (Claude Code, Copilot, Cursor)": [
        {"k": "conceito", "pergunta": "Qual pedido ao assistente tende a dar o melhor resultado?",
         "opcoes": ["\"Na função <code>ler_notas</code> (notas.py), ignore linhas vazias. Exemplo: um arquivo com uma linha em branco no meio deve dar 2 notas. Pronto quando os testes passarem.\"", "\"Melhora esse código.\"", "\"Faz um sistema de notas completo.\"", "\"Corrige o bug.\""],
         "correta": 0,
         "porques": ["", "Vago demais: o assistente não sabe o que melhorar, nem como saber se ficou bom.", "Amplo demais: o assistente vai inventar decisões que eram suas.", "Sem dizer qual bug, onde e qual o resultado esperado, o assistente chuta."],
         "passos": ["Diga onde mexer: o arquivo e a função.",
                    "Dê um exemplo concreto: a entrada e a saída esperada.",
                    "Diga como saber que terminou: o critério de pronto."],
         "x": "Bons pedidos têm contexto (onde mexer), exemplo (entrada e saída esperadas) e critério de pronto. Pedido vago gera resposta vaga."},
        {"k": "saida", "pergunta": "O assistente gerou esta função de média e ela passou no primeiro teste. O que acontece no segundo?",
         "codigo": c('''
            def media(numeros):
                return sum(numeros) / len(numeros)

            print(media([7, 8, 9]))
            print(media([]))
         '''),
         "opcoes": ["8.0\nZeroDivisionError", "8.0\n0", "8.0\nNone", "8.0\n0.0"],
         "correta": 0,
         "porques": ["", "A função não trata a lista vazia: 0 / 0 dá erro, e não 0.", "Nada devolve None: a divisão por zero quebra antes.", "Não há tratamento que devolva 0.0: a divisão por zero dispara o erro."],
         "passos": ["<code>media([7, 8, 9])</code>: 24 / 3 = 8.0.",
                    "<code>media([])</code>: <code>sum([])</code> é 0, e <code>len([])</code> também é 0.",
                    "0 / 0: <code>ZeroDivisionError</code>."],
         "x": "Funcionou no caso feliz e quebrou na lista vazia: <code>0 / 0</code>. Teste os casos de borda antes de aceitar o código gerado."},
        {"k": "erro", "pergunta": "O assistente gerou esta função para somar de 1 até n, mas <code>soma_ate(4)</code> deveria dar 10. Em qual linha está o erro?",
         "codigo": c('''
            def soma_ate(n):
                total = 0
                for i in range(1, n):
                    total += i
                return total

            print(soma_ate(4))
         '''),
         "linha": 3, "correcao": "    for i in range(1, n + 1):", "saida": "10",
         "passos": ["Para somar de 1 até n, o laço precisa incluir o n.",
                    "Na linha 3, <code>range(1, n)</code> para antes de n: soma 1 + 2 + 3 = 6.",
                    "Com <code>range(1, n + 1)</code>, o 4 entra: 10."],
         "x": "<code>range(1, n)</code> para antes de n: soma 1 + 2 + 3 = 6. O código roda sem erro e entrega um resultado errado: só um teste com resposta conhecida pega isso."},
        {"k": "saida", "codigo": c('''
            def eh_par(n):
                return n % 2 == 1   # gerado pelo assistente

            assert eh_par(4) == True, "4 deveria ser par"
            print("passou")
         '''),
         "opcoes": ["AssertionError", "passou", "True", "False"],
         "correta": 0,
         "porques": ["", "<code>eh_par(4)</code> devolve False (4 % 2 é 0, e não 1): o assert falha antes do print.", "O assert não imprime nada quando passa; e aqui ele falha.", "False é o que a função devolve, mas o assert transforma isso em erro."],
         "passos": ["<code>eh_par(4)</code>: 4 % 2 é 0, e 0 == 1 é False.",
                    "<code>assert False == True, ...</code>: a condição é falsa.",
                    "O assert dispara <code>AssertionError</code>, e o print não roda."],
         "x": "A função testa ímpar em vez de par. O <code>assert</code> pegou o erro antes de o código entrar no projeto: por isso vale escrever testes para o código gerado."},
        {"k": "lacuna", "pergunta": "Complete para conferir a função gerada antes de usá-la.",
         "codigo": c('''
            def dobro(x):
                return x * 2

            ____ dobro(3) == 6
            print("teste ok")
         '''),
         "opcoes": ["assert", "if", "return", "print"], "correta": 0, "saida": "teste ok",
         "porques": ["", "<code>if</code> precisa de dois-pontos e de um bloco: sozinho assim, é SyntaxError.", "<code>return</code> só pode aparecer dentro de uma função: fora dela, é SyntaxError.", "<code>print dobro(3) == 6</code>, sem parênteses, não é Python válido: SyntaxError."],
         "passos": ["<code>assert condição</code> confere se a condição é verdadeira.",
                    "<code>dobro(3) == 6</code> é True: o assert passa em silêncio.",
                    "O programa segue e mostra <code>teste ok</code>."],
         "x": "<code>assert condição</code> não faz nada se a condição for verdadeira e quebra com <code>AssertionError</code> se for falsa. É o teste mais simples que existe."},
        {"k": "saida", "pergunta": "O assistente gerou uma função para devolver a lista ordenada. O que aparece?",
         "codigo": c('''
            def ordenada(v):
                v.sort()
                return v

            notas = [9, 6, 8]
            nova = ordenada(notas)
            print(notas)
         '''),
         "opcoes": ["[6, 8, 9]", "[9, 6, 8]", "None", "[9, 8, 6]"],
         "correta": 0,
         "porques": ["", "<code>v.sort()</code> mexe na lista recebida, que é a própria notas: ela muda.", "A função devolve a lista, e o print mostra notas, que é uma lista.", "<code>sort()</code> ordena do menor para o maior."],
         "passos": ["<code>ordenada(notas)</code> recebe a mesma lista, e não uma cópia.",
                    "<code>v.sort()</code> ordena essa lista no lugar: notas vira [6, 8, 9].",
                    "O print mostra <code>[6, 8, 9]</code>: a original mudou."],
         "x": "<code>sort()</code> mexe na lista original: as notas de fora mudaram sem ninguém pedir. Um revisor atento troca por <code>return sorted(v)</code>."},
        {"k": "conceito", "pergunta": "O assistente sugeriu instalar um pacote com nome quase igual ao de um famoso (ex.: <code>reqeusts</code>). O que fazer?",
         "opcoes": ["Conferir se o pacote existe e é o oficial antes de instalar: nomes parecidos podem ser falsos ou maliciosos", "Instalar, porque o assistente sabe o que faz", "Instalar e ver se funciona", "Instalar os dois para garantir"],
         "correta": 0,
         "porques": ["", "Assistentes erram e inventam nomes; a sugestão precisa ser conferida.", "Instalar já executa o código do pacote: se ele for malicioso, o estrago acontece na instalação.", "Instalar os dois traz o mesmo risco, em dobro."],
         "passos": ["Nomes quase iguais aos de pacotes famosos (o typosquatting) são uma armadilha conhecida.",
                    "Confira o nome no site oficial (pypi.org) e na documentação do projeto.",
                    "Só instale depois de confirmar que é o pacote certo."],
         "x": "Assistentes às vezes inventam ou erram nomes de pacotes, e há gente que publica pacotes maliciosos com esses nomes. Confira no site oficial."},
        {"k": "conceito", "pergunta": "Você precisa de ajuda com um erro num programa que lê dados de clientes. O que mandar para o assistente?",
         "opcoes": ["A mensagem de erro e um exemplo com dados inventados, no mesmo formato", "A planilha real com os dados dos clientes", "A senha do banco de dados, para ele testar", "Nada: assistentes não ajudam com erros"],
         "correta": 0,
         "porques": ["", "Dados reais de clientes não devem sair da empresa, nem ir para um prompt.", "Senhas nunca vão para um prompt: o assistente não precisa delas para entender o erro.", "Assistentes ajudam muito com erros, desde que recebam a mensagem e um exemplo."],
         "passos": ["Para entender o erro, o assistente precisa da mensagem e do formato dos dados.",
                    "Monte um exemplo com dados inventados, na mesma estrutura.",
                    "Assim o problema se resolve sem expor dados reais nem segredos."],
         "x": "Segredos e dados reais nunca vão para o prompt. Um exemplo falso com a mesma estrutura resolve o problema do mesmo jeito."},
        {"k": "conceito", "pergunta": "Como usar o assistente com segurança num projeto com Git?",
         "opcoes": ["Trabalhar numa branch, fazer commit antes de pedir uma mudança grande e revisar o diff antes de juntar", "Aceitar tudo direto na main", "Desligar o Git enquanto usa o assistente", "Pedir para o assistente fazer o push sem olhar"],
         "correta": 0,
         "porques": ["", "Direto na main, qualquer erro do assistente vai para a versão principal.", "Sem Git, não há como desfazer o que o assistente mudar.", "Publicar sem revisar leva bugs (e até segredos) direto para o repositório."],
         "passos": ["Trabalhe numa branch, separada da main.",
                    "Faça um commit antes de pedir uma mudança grande: assim qualquer estrago se desfaz.",
                    "Revise o <code>git diff</code> antes de juntar na main."],
         "x": "Com um commit antes, qualquer estrago se desfaz com um comando. E o <code>git diff</code> mostra exatamente o que o assistente mudou."},
        {"k": "conceito", "pergunta": "O assistente resolveu um exercício para você. Qual é o melhor jeito de aprender com a resposta?",
         "opcoes": ["Ler, entender cada linha e reescrever com as suas palavras; o que não entender, perguntar o porquê", "Copiar e seguir para o próximo exercício", "Pedir uma resposta mais curta", "Guardar para ler depois da prova"],
         "correta": 0,
         "porques": ["", "Copiar sem entender não ensina nada: na próxima vez, você depende do assistente de novo.", "Uma resposta mais curta não ajuda a entender; perguntar o porquê, sim.", "Adiar a leitura tira o aprendizado da hora em que ele mais importa."],
         "passos": ["Leia a resposta inteira e entenda o que cada linha faz.",
                    "Reescreva com as suas palavras, sem olhar.",
                    "O que não ficou claro, pergunte ao assistente o porquê."],
         "x": "Use o assistente como professor particular, não como cola. O que você não consegue explicar, você ainda não aprendeu."},
    ],
}
