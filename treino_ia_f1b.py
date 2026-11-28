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
         "x": "Sem <code>return</code>, a função devolve <code>None</code>. A variável <code>resultado</code> some quando a função termina."},
        {"k": "saida", "codigo": c('''
            def saudacao(nome, sinal="!"):
                return "Oi, " + nome + sinal

            print(saudacao("Ana"))
            print(saudacao("Bia", "?"))
         '''),
         "opcoes": ["Oi, Ana!\nOi, Bia?", "Oi, Ana!\nOi, Bia!", "Oi, Ana\nOi, Bia?", "TypeError"],
         "correta": 0,
         "x": "Sem o segundo argumento, <code>sinal</code> usa o valor padrão <code>\"!\"</code>. Quando você passa <code>\"?\"</code>, ele substitui o padrão."},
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
         "x": "O <code>return</code> encerra a função na hora. Com 5, ela devolve \"positivo\" e nem chega ao print. Com -1, passa pelo print e devolve \"outro\"."},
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
         "x": "<code>mostrar</code> imprime 20, mas não devolve nada: <code>a</code> fica <code>None</code>. <code>calcular</code> devolve 20, que pode ser guardado e reusado. Por isso <code>return</code> é mais útil que <code>print</code>."},
        {"k": "saida", "codigo": c('''
            def ola():
                print("oi")
         '''),
         "opcoes": ["(nada aparece)", "oi", "ola", "None"],
         "correta": 0,
         "x": "<code>def</code> só cria a função. Ela roda quando alguém a chama com <code>ola()</code>, e aqui ninguém chamou."},
        {"k": "lacuna", "pergunta": "Complete para a função entregar a área do triângulo e o programa mostrar <code>12.0</code>.",
         "codigo": c('''
            def area(base, altura):
                ____ base * altura / 2

            print(area(6, 4))
         '''),
         "opcoes": ["return", "print", "pass", "def"], "correta": 0, "saida": "12.0",
         "x": "<code>return</code> devolve o valor para quem chamou, e o <code>print</code> de fora o mostra. <code>print base * ...</code> sem parênteses nem é Python válido."},
        {"k": "lacuna", "pergunta": "Complete para o expoente ser 2 quando ninguém informar. Assim o programa mostra <code>9</code> e depois <code>8</code>.",
         "codigo": c('''
            def potencia(base, expoente____):
                return base ** expoente

            print(potencia(3))
            print(potencia(2, 3))
         '''),
         "opcoes": ["=2", "=3", "", ": 2"], "correta": 0, "saida": "9\n8",
         "x": "<code>expoente=2</code> é um valor padrão: vale quando o argumento não vem. Sem ele, <code>potencia(3)</code> dá <code>TypeError</code>, porque falta um argumento."},
        {"k": "erro", "codigo": c('''
            def media(a, b):
                return (a + b) / 2

            resultado = media(8)
            print(resultado)
         '''),
         "linha": 4, "correcao": "resultado = media(8, 6)", "saida": "7.0",
         "x": "A função pede dois argumentos e recebeu um: <code>TypeError: media() missing 1 required positional argument: 'b'</code>. A mensagem diz até qual faltou."},
        {"k": "erro", "pergunta": "O programa deveria mostrar <code>9</code>, mas mostra outra coisa. Em qual linha está o erro?",
         "codigo": c('''
            def triplo(x):
                return x * 3

            print(triplo)
         '''),
         "linha": 4, "correcao": "print(triplo(3))", "saida": "9",
         "x": "Sem os parênteses, você mostra a própria função (algo como <code>&lt;function triplo at 0x...&gt;</code>), e não o resultado. Para rodar a função, chame com <code>triplo(3)</code>."},
        {"k": "conceito", "pergunta": "Em <code>def f(x):</code> e depois <code>f(5)</code>, qual é o parâmetro e qual é o argumento?",
         "opcoes": ["<code>x</code> é o parâmetro (o nome na definição) e <code>5</code> é o argumento (o valor na chamada)", "<code>5</code> é o parâmetro e <code>x</code> é o argumento", "Os dois são parâmetros", "<code>f</code> é o parâmetro e <code>x</code> é o argumento"],
         "correta": 0,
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
         "x": "O <code>total = 0</code> de dentro cria uma variável local, que só existe na função. O <code>total</code> de fora continua 10."},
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
         "x": "Com <code>global</code>, a função mexe na variável de fora. Duas chamadas: 5 + 10 + 10 = 25. Funciona, mas o código fica difícil de seguir; prefira parâmetro e <code>return</code>."},
        {"k": "saida", "codigo": c('''
            def area(r):
                """Calcula a área de um círculo de raio r."""
                return 3.14 * r ** 2

            print(area.__doc__)
         '''),
         "opcoes": ["Calcula a área de um círculo de raio r.", "None", "3.14", "area"],
         "correta": 0,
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
         "x": "<code>if lista is None:</code> cria uma lista nova quando ninguém passou uma. É o jeito certo de ter uma lista como valor padrão."},
        {"k": "lacuna", "pergunta": "Complete para informar só a idade, deixando a cidade no padrão. O programa deve mostrar <code>Ana Recife 30</code>.",
         "codigo": c('''
            def apresentar(nome, cidade="Recife", idade=0):
                print(nome, cidade, idade)

            apresentar("Ana", ____)
         '''),
         "opcoes": ["idade=30", "30", "cidade=30", "idade==30"], "correta": 0, "saida": "Ana Recife 30",
         "x": "Com o nome do parâmetro (<code>idade=30</code>), você pula os opcionais do meio. Só <code>30</code> cairia na posição de <code>cidade</code>."},
        {"k": "erro", "codigo": c('''
            def preco_final(desconto=0, valor):
                return valor - desconto

            print(preco_final(valor=100, desconto=10))
         '''),
         "linha": 1, "correcao": "def preco_final(valor, desconto=0):", "saida": "90",
         "x": "Parâmetros com valor padrão vêm depois dos obrigatórios. Do contrário o Python nem roda: <code>SyntaxError</code>."},
        {"k": "erro", "codigo": c('''
            def calcular():
                resultado = 6 * 7
                return resultado

            calcular()
            print(resultado)
         '''),
         "linha": 5, "correcao": "resultado = calcular()", "saida": "42",
         "x": "<code>resultado</code> é local: some quando a função termina, e o print de fora dá <code>NameError</code>. Guarde o que a função devolve: <code>resultado = calcular()</code>."},
        {"k": "conceito", "pergunta": "Onde a docstring precisa estar para virar a documentação da função?",
         "opcoes": ["Na primeira linha do corpo, logo abaixo do <code>def</code>", "Num comentário <code>#</code> antes do <code>def</code>", "Depois do <code>return</code>", "Em qualquer lugar do arquivo"],
         "correta": 0,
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
         "x": "<code>floor</code> arredonda para baixo (3,7 vira 3) e <code>ceil</code>, para cima (3,2 vira 4)."},
        {"k": "saida", "codigo": c('''
            from math import sqrt, pi
            print(sqrt(25))
            print(round(pi, 2))
         '''),
         "opcoes": ["5.0\n3.14", "5\n3.14", "5.0\n3.141592653589793", "NameError"],
         "correta": 0,
         "x": "Com <code>from math import ...</code>, os nomes ficam disponíveis sem o prefixo <code>math.</code>. <code>sqrt</code> sempre devolve float, por isso <code>5.0</code>."},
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
         "x": "A semente fixa a sequência de sorteios: com a mesma semente, os mesmos números. É assim que experimentos de IA ficam reproduzíveis."},
        {"k": "saida", "codigo": c('''
            import statistics as st
            print(st.mean([2, 4, 9]))
         '''),
         "opcoes": ["5", "15", "4", "NameError"],
         "correta": 0,
         "x": "O apelido <code>st</code> substitui o nome longo: <code>st.mean</code> é a média do módulo <code>statistics</code> (15 / 3 = 5)."},
        {"k": "lacuna", "pergunta": "Complete para importar só a função <code>factorial</code> e o programa mostrar <code>120</code>.",
         "codigo": c('''
            ____ math import factorial
            print(factorial(5))
         '''),
         "opcoes": ["from", "import", "use", "with"], "correta": 0, "saida": "120",
         "x": "<code>from módulo import nome</code> traz só aquele nome. Depois, basta <code>factorial(5)</code>, sem o prefixo."},
        {"k": "lacuna", "pergunta": "O módulo foi importado com apelido. Complete para o programa mostrar <code>31</code>.",
         "codigo": c('''
            import datetime as dt
            d = ____.date(2025, 1, 31)
            print(d.day)
         '''),
         "opcoes": ["dt", "datetime", "date", "d"], "correta": 0, "saida": "31",
         "x": "Com <code>import datetime as dt</code>, o módulo passa a se chamar <code>dt</code> no seu código. O nome original não fica disponível."},
        {"k": "erro", "codigo": c('''
            import math
            raiz = sqrt(49)
            print(raiz)
         '''),
         "linha": 2, "correcao": "raiz = math.sqrt(49)", "saida": "7.0",
         "x": "Com <code>import math</code>, as funções ficam dentro de <code>math</code>: <code>math.sqrt</code>. Sozinho, <code>sqrt</code> dá <code>NameError</code>."},
        {"k": "erro", "codigo": c('''
            import random
            random.seed(1)
            nomes = ["Ana", "Bia", "Caio"]
            print(random.choise(nomes) in nomes)
         '''),
         "linha": 4, "correcao": "print(random.choice(nomes) in nomes)", "saida": "True",
         "x": "Erro de digitação no nome da função: <code>AttributeError: module 'random' has no attribute 'choise'</code>. O Python ainda sugere: <i>Did you mean: 'choice'?</i>"},
        {"k": "conceito", "pergunta": "Você criou um arquivo chamado <code>random.py</code> no seu projeto e, de repente, <code>random.randint</code> parou de funcionar. Por quê?",
         "opcoes": ["O <code>import random</code> passou a carregar o seu arquivo, e não a biblioteca padrão", "A biblioteca random foi apagada", "Falta instalar o random com pip", "Arquivos .py não podem ter nomes em inglês"],
         "correta": 0,
         "x": "O Python procura primeiro na pasta do seu programa. Um arquivo com o nome de uma biblioteca \"esconde\" a de verdade. Renomeie (ex.: <code>sorteio.py</code>)."},
        {"k": "conceito", "pergunta": "Qual a diferença entre módulo e pacote?",
         "opcoes": ["Módulo é um arquivo .py; pacote é uma pasta que reúne vários módulos", "Módulo é pago e pacote é gratuito", "São a mesma coisa", "Pacote é um módulo que não pode ser importado"],
         "correta": 0,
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
         "x": "O erro acontece no <code>int(\"dez\")</code>: o resto do <code>try</code> é pulado (o \"convertido\" não aparece) e o <code>except</code> assume. Depois, o programa segue normalmente."},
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
         "x": "Sem erro, roda o <code>else</code>. O <code>finally</code> roda sempre, com erro ou sem. E <code>/</code> sempre dá float: 5.0."},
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
         "x": "O primeiro saque funciona. No segundo, a própria função dispara o erro com <code>raise</code>, e o <code>except ... as e</code> mostra a mensagem."},
        {"k": "lacuna", "pergunta": "Complete para capturar só o erro certo e mostrar a mensagem amigável.",
         "codigo": c('''
            try:
                print(10 / 0)
            except ____:
                print("não dá para dividir por zero")
         '''),
         "opcoes": ["ZeroDivisionError", "ValueError", "IndexError", "TypeError"], "correta": 0, "saida": "não dá para dividir por zero",
         "x": "Capture o erro que você espera. Com outro tipo no <code>except</code>, o <code>ZeroDivisionError</code> passa direto e o programa quebra."},
        {"k": "lacuna", "pergunta": "Complete para guardar o erro numa variável e mostrar o tipo dele.",
         "codigo": c('''
            try:
                int("abc")
            except ValueError ____ erro:
                print(type(erro).__name__)
         '''),
         "opcoes": ["as", "in", "=", "is"], "correta": 0, "saida": "ValueError",
         "x": "<code>except Tipo as nome:</code> guarda o erro em <code>nome</code>. Dele dá para tirar a mensagem (<code>str(erro)</code>) e o tipo."},
        {"k": "erro", "codigo": c('''
            precos = {"pão": 1.5, "leite": 4.0}
            try:
                print(precos["café"])
            except IndexError:
                print("produto não encontrado")
         '''),
         "linha": 4, "correcao": "except KeyError:", "saida": "produto não encontrado",
         "x": "Chave que não existe no dicionário dá <code>KeyError</code>. O <code>except IndexError</code> não pega esse erro, e o programa quebra."},
        {"k": "erro", "codigo": c('''
            try:
                idade = int("vinte")
                print(idade)
            finally ValueError:
                print("idade inválida")
         '''),
         "linha": 4, "correcao": "except ValueError:", "saida": "idade inválida",
         "x": "Quem captura um tipo de erro é o <code>except</code>. O <code>finally</code> não leva tipo: ele roda sempre. Do jeito que está, é <code>SyntaxError</code>."},
        {"k": "conceito", "pergunta": "Quando o bloco <code>else</code> de um <code>try</code> roda?",
         "opcoes": ["Só quando o <code>try</code> termina sem erro", "Só quando dá erro", "Sempre, como o <code>finally</code>", "Nunca: <code>else</code> só existe no <code>if</code>"],
         "correta": 0,
         "x": "Ordem: <code>try</code> tenta; se der erro, <code>except</code>; se não der, <code>else</code>; e <code>finally</code> roda em qualquer caso."},
        {"k": "conceito", "pergunta": "Um programa lê a idade com <code>int(input(...))</code>. Onde colocar o <code>try</code>?",
         "opcoes": ["Só em volta da conversão, a linha que pode falhar", "Em volta do programa inteiro", "Em nenhum lugar: o Python trata sozinho", "Depois do print do resultado"],
         "correta": 0,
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
         "x": "Percorrer o arquivo com <code>for</code> entrega uma linha por vez. <code>int()</code> ignora o <code>\\n</code> do fim, então a soma dá 60."},
        {"k": "saida", "codigo": c('''
            import io
            arquivo = io.StringIO("a\\nb\\n")
            print(arquivo.readlines())
         '''),
         "opcoes": ["['a\\n', 'b\\n']", "['a', 'b']", "a\nb", "ab"],
         "correta": 0,
         "x": "<code>readlines()</code> devolve uma lista com todas as linhas, cada uma ainda com o <code>\\n</code> no fim."},
        {"k": "saida", "codigo": c('''
            import io
            arquivo = io.StringIO("linha 1\\nlinha 2")
            print(len(arquivo.read()))
            print(len(arquivo.read()))
         '''),
         "opcoes": ["15\n0", "15\n15", "14\n0", "2\n2"],
         "correta": 0,
         "x": "<code>read()</code> leva o \"cursor\" até o fim. Na segunda leitura não sobra nada: vem um texto vazio. Com arquivo de verdade é igual; para reler, abra de novo."},
        {"k": "lacuna", "pergunta": "Complete para tirar o <code>\\n</code> do fim de cada linha.",
         "codigo": c('''
            import io
            arquivo = io.StringIO("Ana\\nBia\\n")
            nomes = [linha.____() for linha in arquivo]
            print(nomes)
         '''),
         "opcoes": ["strip", "split", "upper", "read"], "correta": 0, "saida": "['Ana', 'Bia']",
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
         "x": "Diferente do <code>print</code>, <code>write</code> não pula linha sozinho: você inclui o <code>\\n</code>. Ao ler, você tira; ao gravar, você põe."},
        {"k": "erro", "codigo": c('''
            import io
            f = io.StringIO()
            nota = 9.5
            f.write(nota)
            print(f.getvalue())
         '''),
         "linha": 4, "correcao": "f.write(str(nota))", "saida": "9.5",
         "x": "<code>write</code> só aceita texto: <code>TypeError: string argument expected, got 'float'</code>. Converta antes com <code>str()</code> ou use uma f-string."},
        {"k": "erro", "codigo": c('''
            import io
            dados = io.StringIO("ana,30\\nbia,25\\n")
            for linha in dados:
                nome, idade = linha.strip().split(";")
                print(nome, int(idade) + 1)
         '''),
         "linha": 4, "correcao": '    nome, idade = linha.strip().split(",")', "saida": "ana 31\nbia 26",
         "x": "O separador do arquivo é a vírgula. Com <code>split(\";\")</code> a linha inteira vira um pedaço só, e desempacotar em duas variáveis dá <code>ValueError</code>."},
        {"k": "conceito", "pergunta": "Qual modo do <code>open</code> apaga o conteúdo do arquivo antes de gravar?",
         "opcoes": ["<code>\"w\"</code>", "<code>\"a\"</code>", "<code>\"r\"</code>", "Nenhum: o Python sempre acrescenta"],
         "correta": 0,
         "porques": ["", "<code>\"a\"</code> acrescenta no fim, sem apagar nada.", "<code>\"r\"</code> só lê.", "Com <code>\"w\"</code>, o conteúdo anterior some."],
         "x": "<code>\"w\"</code> (write) recomeça o arquivo do zero; <code>\"a\"</code> (append) acrescenta no fim; <code>\"r\"</code> (read) só lê. Errar o modo é um jeito clássico de perder dados."},
        {"k": "conceito", "pergunta": "Um arquivo com acentos aparece com caracteres estranhos (<code>Ã§</code> no lugar de <code>ç</code>). O que provavelmente faltou no <code>open</code>?",
         "opcoes": ["<code>encoding=\"utf-8\"</code>", "O modo <code>\"w\"</code>", "Um <code>strip()</code>", "Fechar o arquivo"],
         "correta": 0,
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
         "x": "O <code>__init__</code> roda ao criar o objeto (saldo começa em 0). Cada <code>depositar</code> soma no <code>self.saldo</code> daquele objeto: 0 + 50 + 30."},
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
         "x": "O <code>print</code> usa o <code>__str__</code> do objeto. O <code>:.2f</code> mostra duas casas decimais."},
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
         "x": "O <code>__init__</code> pede largura e altura (o <code>self</code> vem sozinho). Com um só argumento: <code>TypeError</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre classe e objeto?",
         "opcoes": ["A classe é o molde; cada objeto é um exemplar criado a partir dela, com os próprios valores", "São a mesma coisa", "O objeto é o molde e a classe é o exemplar", "Classe guarda dados; objeto guarda só funções"],
         "correta": 0,
         "x": "<code>Conta</code> é a classe; <code>Conta(\"Ana\")</code> e <code>Conta(\"Bia\")</code> são dois objetos, cada um com o próprio saldo."},
    ],

    # ------------------------------------------------------------------ Ambientes
    "Ambientes virtuais e pip": [
        {"k": "conceito", "pergunta": "Qual comando cria um ambiente virtual na pasta <code>.venv</code>?",
         "opcoes": ["<code>python -m venv .venv</code>", "<code>pip install venv</code>", "<code>python .venv</code>", "<code>git init .venv</code>"],
         "correta": 0,
         "x": "O <code>venv</code> já vem com o Python: <code>python -m venv .venv</code> cria uma pasta com um Python só do projeto."},
        {"k": "conceito", "pergunta": "No Windows (PowerShell), como ativar o ambiente criado em <code>.venv</code>?",
         "opcoes": ["<code>.venv\\Scripts\\Activate.ps1</code>", "<code>pip activate .venv</code>", "<code>python -m activate</code>", "<code>cd .venv</code>"],
         "correta": 0,
         "x": "No Linux e no macOS é <code>source .venv/bin/activate</code>. Entrar na pasta com <code>cd</code> não ativa nada."},
        {"k": "conceito", "pergunta": "Como saber se o ambiente virtual está ativo no terminal?",
         "opcoes": ["O nome dele, como <code>(.venv)</code>, aparece no começo da linha do terminal", "O terminal fica com outra cor", "Aparece uma janela avisando", "Não dá para saber"],
         "correta": 0,
         "x": "Com o ambiente ativo, <code>python</code> e <code>pip</code> passam a ser os do projeto, e o prompt mostra o nome dele entre parênteses."},
        {"k": "conceito", "pergunta": "O que <code>pip freeze &gt; requirements.txt</code> faz?",
         "codigo": "pip freeze > requirements.txt",
         "opcoes": ["Grava num arquivo a lista dos pacotes instalados, com as versões", "Congela o ambiente para ninguém instalar mais nada", "Instala os pacotes listados no arquivo", "Apaga os pacotes que não estão no arquivo"],
         "correta": 0,
         "x": "O <code>&gt;</code> manda a saída do comando para o arquivo. Com ele, outra pessoa recria o mesmo ambiente."},
        {"k": "conceito", "pergunta": "Você clonou um projeto que tem <code>requirements.txt</code>. Com o ambiente criado e ativo, qual comando instala tudo?",
         "opcoes": ["<code>pip install -r requirements.txt</code>", "<code>pip freeze requirements.txt</code>", "<code>python requirements.txt</code>", "<code>pip install requirements</code>"],
         "correta": 0,
         "x": "O <code>-r</code> diz ao pip para ler a lista de um arquivo e instalar cada pacote, nas versões indicadas."},
        {"k": "conceito", "pergunta": "A pasta <code>.venv</code> deve ir para o Git?",
         "opcoes": ["Não: ela é grande e depende da máquina. Vai para o <code>.gitignore</code>; o <code>requirements.txt</code> é que vai para o Git", "Sim: sem ela o projeto não roda", "Sim, mas só no primeiro commit", "Tanto faz"],
         "correta": 0,
         "x": "Quem clonar recria o ambiente a partir do <code>requirements.txt</code>, que é pequeno e serve em qualquer sistema."},
        {"k": "conceito", "pergunta": "O que o <code>==2.2.2</code> faz neste comando?",
         "codigo": "pip install pandas==2.2.2",
         "opcoes": ["Instala exatamente a versão 2.2.2", "Instala a versão mais nova, se for maior que 2.2.2", "Confere se a versão instalada é a 2.2.2, sem instalar", "Instala o pandas duas vezes"],
         "correta": 0,
         "x": "Fixar a versão evita surpresas: o código que funcionou hoje continua funcionando quando alguém instalar daqui a um ano."},
        {"k": "conceito", "pergunta": "Você rodou <code>pip install</code> sem ativar o ambiente. O que aconteceu?",
         "opcoes": ["O pacote foi para o Python global da máquina, e não para o projeto", "O pip recusou a instalação", "O pacote foi para o ambiente mesmo assim", "Nada foi instalado"],
         "correta": 0,
         "x": "Sem ativar, <code>pip</code> é o do Python principal. Ative primeiro, ou use <code>python -m pip</code> já dentro do ambiente."},
        {"k": "conceito", "pergunta": "Dois projetos precisam de versões diferentes do mesmo pacote. Como resolver?",
         "opcoes": ["Um ambiente virtual para cada projeto", "Instalar as duas versões no Python global", "Trocar a versão toda vez que mudar de projeto", "Não tem solução: use a versão mais nova nos dois"],
         "correta": 0,
         "x": "É exatamente para isso que servem os ambientes: cada projeto com seus pacotes e versões, sem um atrapalhar o outro."},
        {"k": "conceito", "pergunta": "Você instalou o pandas, mas o script ainda dá este erro. Qual é a causa mais provável?",
         "codigo": "ModuleNotFoundError: No module named 'pandas'",
         "opcoes": ["O script está rodando com outro Python (o ambiente não está ativo no terminal ou não foi escolhido no editor)", "O pandas está com defeito", "Falta reiniciar o computador", "O nome do arquivo está errado"],
         "correta": 0,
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
         "x": "<code>gather</code> roda as corrotinas juntas e devolve a lista de resultados, na ordem em que foram passadas."},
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
         "x": "<code>await</code> espera a corrotina terminar e entrega o valor que ela devolveu. Enquanto isso, o Python pode adiantar outras tarefas."},
        {"k": "lacuna", "pergunta": "Complete para rodar a corrotina principal a partir de um programa comum.",
         "codigo": c('''
            import asyncio

            async def main():
                print("rodando")

            asyncio.____(main())
         '''),
         "opcoes": ["run", "start", "executar", "loop"], "correta": 0, "saida": "rodando",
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
         "x": "<code>await</code> só pode aparecer dentro de <code>async def</code>. Num <code>def</code> comum, é <code>SyntaxError</code>, e o programa nem começa."},
        {"k": "erro", "codigo": c('''
            import asyncio

            async def main():
                await asyncio.sleep(0)
                print("pronto")

            asyncio.run(main)
         '''),
         "linha": 7, "correcao": "asyncio.run(main())", "saida": "pronto",
         "x": "<code>asyncio.run</code> espera uma corrotina, que nasce ao chamar <code>main()</code>. Passando só o nome da função, dá <code>ValueError: a coroutine was expected</code>."},
        {"k": "conceito", "pergunta": "Em que situação o async faz o programa ficar mais rápido?",
         "opcoes": ["Quando o tempo é gasto esperando (rede, API, disco): enquanto uma resposta não chega, outras chamadas andam", "Em contas pesadas, porque usa mais núcleos do processador", "Em qualquer programa, sempre", "Só em programas com interface gráfica"],
         "correta": 0,
         "x": "Async aproveita a espera. Dez chamadas de 1 segundo a uma API levam uns 10 s em sequência e cerca de 1 s com <code>gather</code>."},
        {"k": "conceito", "pergunta": "Uma função só faz contas pesadas, sem rede nem disco. Transformá-la em <code>async</code> vai acelerar?",
         "opcoes": ["Não: não há espera para aproveitar, e a conta ocupa o processador do mesmo jeito", "Sim, sempre fica 2 vezes mais rápida", "Sim, porque roda em outro computador", "Só se usar <code>asyncio.sleep</code>"],
         "correta": 0,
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
         "x": "Mudança não preparada (<i>not staged</i>) fica de fora do commit. <code>git add</code> a coloca na área de preparação; depois vem o <code>git commit -m \"...\"</code>."},
        {"k": "conceito", "pergunta": "Qual é a ordem certa para registrar uma versão?",
         "opcoes": ["Editar → <code>git add</code> → <code>git commit -m \"mensagem\"</code>", "<code>git commit</code> → editar → <code>git add</code>", "<code>git add</code> → <code>git merge</code> → editar", "Editar → <code>git commit</code> → <code>git add</code>"],
         "correta": 0,
         "x": "<code>add</code> escolhe o que entra; <code>commit</code> fotografa e guarda essa versão, com uma mensagem."},
        {"k": "conceito", "pergunta": "Qual comando cria a branch <code>nova-tela</code> e já muda para ela?",
         "opcoes": ["<code>git switch -c nova-tela</code>", "<code>git branch</code>", "<code>git merge nova-tela</code>", "<code>git commit nova-tela</code>"],
         "correta": 0,
         "x": "<code>git switch -c</code> cria e troca (o antigo <code>git checkout -b</code> faz o mesmo). <code>git branch</code> sozinho só lista as branches."},
        {"k": "conceito", "pergunta": "Você está na <code>main</code> e quer trazer o trabalho da branch <code>login</code>. Qual comando?",
         "opcoes": ["<code>git merge login</code>", "<code>git switch login</code>", "<code>git add login</code>", "<code>git commit login</code>"],
         "correta": 0,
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
         "x": "O Git não adivinha qual mudança vale. Entre <code>&lt;&lt;&lt;</code> e <code>===</code> está a sua versão; entre <code>===</code> e <code>&gt;&gt;&gt;</code>, a da outra branch."},
        {"k": "conceito", "pergunta": "O que <code>git log --oneline</code> mostra?",
         "opcoes": ["Os commits, um por linha, com o código curto e a mensagem", "Só o último commit", "Os arquivos modificados e não salvos", "As branches remotas"],
         "correta": 0,
         "x": "É o jeito rápido de ver a história do projeto. Por isso mensagens claras importam: elas são a história."},
        {"k": "conceito", "pergunta": "Você mudou <code>app.py</code>, não gostou e quer voltar ao que estava no último commit. Qual comando?",
         "opcoes": ["<code>git restore app.py</code>", "<code>git add app.py</code>", "<code>git commit app.py</code>", "<code>git merge app.py</code>"],
         "correta": 0,
         "x": "<code>git restore</code> descarta as mudanças não salvas do arquivo. Cuidado: o que não foi commitado se perde de vez."},
        {"k": "conceito", "pergunta": "Por que fazer commits pequenos, de uma mudança por vez?",
         "opcoes": ["Fica fácil entender, revisar e desfazer uma mudança específica", "O Git cobra por tamanho de commit", "Commits grandes não são aceitos", "Para ter mais commits no perfil"],
         "correta": 0,
         "x": "Um commit \"corrige o cálculo do desconto\" se desfaz sem levar junto outras mudanças. Um commit \"várias coisas\" não."},
        {"k": "conceito", "pergunta": "O que é a área de preparação (<i>staging area</i>)?",
         "opcoes": ["O lugar das mudanças escolhidas com <code>git add</code>, prontas para o próximo commit", "Uma branch especial do GitHub", "A pasta onde o Git guarda os backups", "O servidor onde o código é publicado"],
         "correta": 0,
         "x": "Ela permite montar o commit com calma: você pode mudar cinco arquivos e commitar só dois."},
        {"k": "conceito", "pergunta": "O que <code>git diff</code>, sem argumentos, mostra?",
         "opcoes": ["As mudanças nos arquivos que ainda não foram para a área de preparação", "A diferença entre duas branches remotas", "Os commits que faltam enviar ao GitHub", "Os arquivos que o Git ignora"],
         "correta": 0,
         "x": "Olhe o <code>git diff</code> antes do <code>add</code>: é a revisão final do que vai entrar no commit."},
    ],

    # ------------------------------------------------------------------ GitHub
    "GitHub: repositórios e README": [
        {"k": "conceito", "pergunta": "O que este comando faz?",
         "codigo": "git remote add origin https://github.com/ana/projeto.git",
         "opcoes": ["Liga o repositório local ao do GitHub, com o apelido <code>origin</code>", "Baixa o projeto do GitHub", "Cria o repositório no GitHub", "Envia os commits para o GitHub"],
         "correta": 0,
         "x": "Depois disso, <code>origin</code> passa a significar aquele endereço nos comandos <code>push</code> e <code>pull</code>."},
        {"k": "conceito", "pergunta": "Para que serve o <code>-u</code> em <code>git push -u origin main</code>?",
         "opcoes": ["Para o Git lembrar o destino: das próximas vezes basta <code>git push</code>", "Para enviar só os arquivos atualizados", "Para apagar a branch remota", "Para enviar sem pedir senha"],
         "correta": 0,
         "x": "O <code>-u</code> liga a sua <code>main</code> à <code>main</code> do GitHub. Daí em diante, <code>git push</code> e <code>git pull</code> já sabem para onde ir."},
        {"k": "conceito", "pergunta": "Você vai trabalhar num computador novo, num projeto que já está no GitHub. O primeiro comando é:",
         "opcoes": ["<code>git clone</code> com o endereço do repositório", "<code>git init</code>", "<code>git push</code>", "<code>git merge</code>"],
         "correta": 0,
         "x": "<code>clone</code> baixa o projeto inteiro, com toda a história, e já deixa o <code>origin</code> configurado."},
        {"k": "conceito", "pergunta": "Antes de começar a trabalhar num projeto em equipe, qual comando traz o que os colegas enviaram?",
         "opcoes": ["<code>git pull</code>", "<code>git push</code>", "<code>git add</code>", "<code>git status</code>"],
         "correta": 0,
         "x": "<code>pull</code> traz, <code>push</code> envia. Começar com <code>pull</code> evita trabalhar numa versão velha e ter conflitos depois."},
        {"k": "conceito", "pergunta": "O que deve aparecer logo no começo de um bom README?",
         "opcoes": ["O que o projeto faz e para quem, seguido de como instalar e rodar", "A lista de todos os commits", "As senhas de acesso", "O código completo do projeto"],
         "correta": 0,
         "x": "O README é a porta de entrada: em segundos a pessoa precisa entender o que é o projeto e como colocá-lo para rodar."},
        {"k": "conceito", "pergunta": "Qual destes deve ir para o <code>.gitignore</code>?",
         "opcoes": ["A pasta <code>.venv</code> e o arquivo <code>.env</code> com as chaves", "O <code>README.md</code>", "O <code>requirements.txt</code>", "O código <code>.py</code> do projeto"],
         "correta": 0,
         "x": "Ambiente virtual, segredos e dados grandes ficam fora do repositório. README, código e lista de dependências vão para ele."},
        {"k": "conceito", "pergunta": "Você enviou sem querer uma chave de API para o GitHub. O que fazer primeiro?",
         "opcoes": ["Revogar a chave no serviço e gerar outra: apagar do repositório não basta, porque ela fica no histórico", "Apagar o arquivo e fazer um novo commit", "Deixar o repositório privado", "Nada, ninguém vai ver"],
         "correta": 0,
         "x": "Robôs varrem o GitHub atrás de chaves em minutos. A chave vazada precisa morrer; depois você limpa o repositório."},
        {"k": "conceito", "pergunta": "O que é um <i>pull request</i>?",
         "opcoes": ["Um pedido para juntar uma branch na principal, com espaço para revisão e comentários", "O comando <code>git pull</code> feito pelo site", "Um pedido para baixar um projeto", "Um aviso de erro do GitHub"],
         "correta": 0,
         "x": "O PR mostra as mudanças, roda testes e recebe revisões. Só depois de aprovado o código entra na <code>main</code>."},
        {"k": "conceito", "pergunta": "O <code>git push</code> foi recusado com esta mensagem. O que fazer?",
         "codigo": "! [rejected]  main -> main (fetch first)\nUpdates were rejected because the remote contains work that you do not have locally.",
         "opcoes": ["<code>git pull</code> para trazer o que está no GitHub, resolver conflitos se houver, e então <code>git push</code>", "Apagar o repositório e criar outro", "Usar <code>git push --force</code> sempre", "Esperar o GitHub voltar ao normal"],
         "correta": 0,
         "x": "Alguém (ou você, em outro computador) enviou commits que você não tem. Traga-os primeiro. O <code>--force</code> apagaria o trabalho dos outros."},
        {"k": "conceito", "pergunta": "Num README escrito em Markdown, o que esta linha vira?",
         "codigo": "## Como instalar",
         "opcoes": ["Um subtítulo", "Um comentário que não aparece", "Um link", "Um bloco de código"],
         "correta": 0,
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
         "x": "Faixa 200: deu certo. Faixa 400: o pedido tem problema (404 = não encontrado, 401 = sem autorização). Faixa 500: o servidor falhou."},
        {"k": "saida", "codigo": c('''
            import json

            dados = json.loads('{"nome": "Ana"}')
            print(dados.get("email", "sem email"))
            print(dados["email"])
         '''),
         "opcoes": ["sem email\nKeyError", "sem email\nNone", "None\nKeyError", "sem email\nsem email"],
         "correta": 0,
         "x": "Campos de API às vezes faltam. <code>.get(chave, padrão)</code> devolve o padrão; os colchetes quebram com <code>KeyError</code>."},
        {"k": "lacuna", "pergunta": "Complete para transformar o texto JSON em dicionário e o programa mostrar <code>4</code>.",
         "codigo": c('''
            import json

            dados = json.____('{"total": 3}')
            print(dados["total"] + 1)
         '''),
         "opcoes": ["loads", "dumps", "load", "read"], "correta": 0, "saida": "4",
         "x": "<code>loads</code> (load string) lê um texto. <code>dumps</code> faz o caminho contrário, e <code>load</code>, sem o s, lê de um arquivo aberto."},
        {"k": "lacuna", "pergunta": "Complete para mostrar o id do segundo item (<code>9</code>).",
         "codigo": c('''
            import json

            dados = json.loads('{"itens": [{"id": 7}, {"id": 9}]}')
            print(dados["itens"]____["id"])
         '''),
         "opcoes": ["[1]", "[0]", "[2]", "(1)"], "correta": 0, "saida": "9",
         "x": "<code>dados[\"itens\"]</code> é uma lista; o segundo item tem índice 1. Depois, <code>[\"id\"]</code> lê o campo dele."},
        {"k": "erro", "codigo": c('''
            import json

            dados = json.loads('{"cidade": "Natal", "temp": 31}')
            print("Em " + dados["cidade"] + " faz " + dados["temp"] + " graus")
         '''),
         "linha": 4, "correcao": 'print("Em " + dados["cidade"] + " faz " + str(dados["temp"]) + " graus")', "saida": "Em Natal faz 31 graus",
         "x": "No JSON, <code>31</code> sem aspas vira número (int). Juntar texto com número dá <code>TypeError</code>: converta com <code>str()</code> ou use uma f-string."},
        {"k": "erro", "codigo": c('''
            import json

            dados = json.loads('{"usuario": {"nome": "Bia", "seguidores": 120}}')
            print(dados["nome"])
         '''),
         "linha": 4, "correcao": 'print(dados["usuario"]["nome"])', "saida": "Bia",
         "x": "O nome está dentro de <code>\"usuario\"</code>. No primeiro nível só existe essa chave, então <code>dados[\"nome\"]</code> dá <code>KeyError</code>."},
        {"k": "conceito", "pergunta": "Para que serve o <code>timeout=10</code>?",
         "codigo": 'r = requests.get("https://api.exemplo.com/clima", params={"cidade": "Recife"}, timeout=10)',
         "opcoes": ["Desiste se a resposta não chegar em 10 segundos, em vez de travar o programa", "Repete o pedido 10 vezes", "Espera 10 segundos antes de pedir", "Guarda a resposta por 10 minutos"],
         "correta": 0,
         "x": "Sem timeout, um servidor lento pode deixar o programa parado para sempre. Já o <code>params</code> monta a URL com <code>?cidade=Recife</code>."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>r.text</code> e <code>r.json()</code>?",
         "opcoes": ["<code>r.text</code> é o corpo da resposta como texto; <code>r.json()</code> converte o JSON em dicionários e listas", "Nenhuma", "<code>r.json()</code> é sempre mais lento e deve ser evitado", "<code>r.text</code> só funciona com HTML"],
         "correta": 0,
         "x": "Com <code>r.json()</code> você já navega com colchetes. E confira o <code>r.status_code</code> (ou chame <code>r.raise_for_status()</code>) antes de usar a resposta."},
    ],

    # ------------------------------------------------------------------ Assistentes
    "Desenvolver com assistentes de IA (Claude Code, Copilot, Cursor)": [
        {"k": "conceito", "pergunta": "Qual pedido ao assistente tende a dar o melhor resultado?",
         "opcoes": ["\"Na função <code>ler_notas</code> (notas.py), ignore linhas vazias. Exemplo: um arquivo com uma linha em branco no meio deve dar 2 notas. Pronto quando os testes passarem.\"", "\"Melhora esse código.\"", "\"Faz um sistema de notas completo.\"", "\"Corrige o bug.\""],
         "correta": 0,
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
         "x": "<code>range(1, n)</code> para antes de n: soma 1 + 2 + 3 = 6. O código roda sem erro e entrega um resultado errado: só um teste com resposta conhecida pega isso."},
        {"k": "saida", "codigo": c('''
            def eh_par(n):
                return n % 2 == 1   # gerado pelo assistente

            assert eh_par(4) == True, "4 deveria ser par"
            print("passou")
         '''),
         "opcoes": ["AssertionError", "passou", "True", "False"],
         "correta": 0,
         "x": "A função testa ímpar em vez de par. O <code>assert</code> pegou o erro antes de o código entrar no projeto: por isso vale escrever testes para o código gerado."},
        {"k": "lacuna", "pergunta": "Complete para conferir a função gerada antes de usá-la.",
         "codigo": c('''
            def dobro(x):
                return x * 2

            ____ dobro(3) == 6
            print("teste ok")
         '''),
         "opcoes": ["assert", "if", "return", "print"], "correta": 0, "saida": "teste ok",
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
         "x": "<code>sort()</code> mexe na lista original: as notas de fora mudaram sem ninguém pedir. Um revisor atento troca por <code>return sorted(v)</code>."},
        {"k": "conceito", "pergunta": "O assistente sugeriu instalar um pacote com nome quase igual ao de um famoso (ex.: <code>reqeusts</code>). O que fazer?",
         "opcoes": ["Conferir se o pacote existe e é o oficial antes de instalar: nomes parecidos podem ser falsos ou maliciosos", "Instalar, porque o assistente sabe o que faz", "Instalar e ver se funciona", "Instalar os dois para garantir"],
         "correta": 0,
         "x": "Assistentes às vezes inventam ou erram nomes de pacotes, e há gente que publica pacotes maliciosos com esses nomes. Confira no site oficial."},
        {"k": "conceito", "pergunta": "Você precisa de ajuda com um erro num programa que lê dados de clientes. O que mandar para o assistente?",
         "opcoes": ["A mensagem de erro e um exemplo com dados inventados, no mesmo formato", "A planilha real com os dados dos clientes", "A senha do banco de dados, para ele testar", "Nada: assistentes não ajudam com erros"],
         "correta": 0,
         "x": "Segredos e dados reais nunca vão para o prompt. Um exemplo falso com a mesma estrutura resolve o problema do mesmo jeito."},
        {"k": "conceito", "pergunta": "Como usar o assistente com segurança num projeto com Git?",
         "opcoes": ["Trabalhar numa branch, fazer commit antes de pedir uma mudança grande e revisar o diff antes de juntar", "Aceitar tudo direto na main", "Desligar o Git enquanto usa o assistente", "Pedir para o assistente fazer o push sem olhar"],
         "correta": 0,
         "x": "Com um commit antes, qualquer estrago se desfaz com um comando. E o <code>git diff</code> mostra exatamente o que o assistente mudou."},
        {"k": "conceito", "pergunta": "O assistente resolveu um exercício para você. Qual é o melhor jeito de aprender com a resposta?",
         "opcoes": ["Ler, entender cada linha e reescrever com as suas palavras; o que não entender, perguntar o porquê", "Copiar e seguir para o próximo exercício", "Pedir uma resposta mais curta", "Guardar para ler depois da prova"],
         "correta": 0,
         "x": "Use o assistente como professor particular, não como cola. O que você não consegue explicar, você ainda não aprendeu."},
    ],
}
