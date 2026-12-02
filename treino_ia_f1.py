# -*- coding: utf-8 -*-
"""
Treino · IA, Fase 1 (Fundamentos de Python): "Base da linguagem" e "Estruturas de dados".

Questões de marcar para fixar cada aula (formato em treino_js.py). Toda questão de código é conferida rodando
o Python de verdade (python -X utf8 treino.py): o gabarito é o que o programa mostra na tela.
"""
import textwrap


def c(s):
    """Código: tira a quebra de linha do começo e a indentação comum."""
    return textwrap.dedent(s).strip("\n")


TREINO = {
    # ------------------------------------------------------------------ Base da linguagem
    "Instalar Python e usar o terminal": [
        {"k": "conceito", "pergunta": "No terminal, você está em <code>C:\\Users\\ana</code> e roda <code>cd projetos</code> e depois <code>cd site</code>. Em que pasta você está agora?",
         "opcoes": ["<code>C:\\Users\\ana\\projetos\\site</code>", "<code>C:\\Users\\ana\\site</code>", "<code>C:\\site</code>", "<code>C:\\Users\\ana</code>"],
         "correta": 0,
         "porques": ["", r"Faltou o <code>projetos</code>: o <code>cd site</code> entra a partir de onde você já está, que é <code>C:\Users\ana\projetos</code>.", "Um <code>cd</code> com um nome simples não volta para a raiz do disco: ele entra numa pasta dentro da atual.", r"Os dois <code>cd</code> mudaram de pasta; para voltar a <code>C:\Users\ana</code>, seria preciso usar <code>cd ..</code> duas vezes."],
         "passos": [r"Você começa em <code>C:\Users\ana</code>.",
                    r"<code>cd projetos</code> entra na pasta <code>projetos</code>, que fica dentro dela: <code>C:\Users\ana\projetos</code>.",
                    r"<code>cd site</code> entra em <code>site</code>, dentro de <code>projetos</code>: <code>C:\Users\ana\projetos\site</code>."],
         "x": "Um caminho sem a pasta inteira, como <code>cd site</code>, parte sempre da pasta atual. Para conferir onde você está, use <code>pwd</code> (ou <code>cd</code> sozinho, no Prompt do Windows)."},
        {"k": "conceito", "pergunta": "Qual comando mostra a versão do Python instalada?",
         "opcoes": ["<code>python --version</code>", "<code>python version.py</code>", "<code>pip python</code>", "<code>cd python</code>"],
         "correta": 0,
         "porques": ["", "<code>python version.py</code> tentaria rodar um arquivo chamado version.py, que não existe.", "<code>pip</code> instala pacotes; <code>pip python</code> nem é um comando válido.", "<code>cd</code> muda de pasta; não mostra a versão de nada."],
         "passos": ["Os comandos do Python no terminal começam com <code>python</code>, e as opções vêm depois, com hífens.",
                    "A opção <code>--version</code> pede só a versão, sem rodar nenhum programa.",
                    "Sai algo como <code>Python 3.12.4</code>."],
         "x": "Conferir a versão é o primeiro teste depois de instalar: se o comando responde, o terminal achou o Python. No Mac e no Linux, pode ser <code>python3 --version</code>."},
        {"k": "conceito", "pergunta": "No modo interativo (<code>&gt;&gt;&gt;</code>), você digita <code>2 + 3</code> e aperta Enter. O que acontece?",
         "opcoes": ["Aparece <code>5</code> logo abaixo", "Nada: sem <code>print</code>, não aparece nada", "Dá erro, porque falta o <code>print</code>", "O Python salva a conta num arquivo"],
         "correta": 0,
         "porques": ["", "No modo interativo, o valor de cada expressão aparece sozinho. Dentro de um arquivo .py, sim, precisaria de print.", "Não é erro: no modo interativo a expressão é avaliada e mostrada.", "O modo interativo não salva nada em arquivo."],
         "passos": ["No modo interativo (o prompt <code>&gt;&gt;&gt;</code>), o Python lê uma linha, executa e mostra o valor dela.",
                    "<code>2 + 3</code> é uma expressão, e o valor dela é 5.",
                    "O 5 aparece logo abaixo, sem precisar de <code>print</code>."],
         "x": "O modo interativo avalia cada linha e mostra o resultado na hora. Ótimo para testar uma ideia rápida."},
        {"k": "conceito", "pergunta": "Você roda <code>python app.py</code> e aparece <code>can't open file 'app.py': No such file or directory</code>. O que provavelmente aconteceu?",
         "opcoes": ["O terminal está numa pasta diferente da do arquivo", "O Python não está instalado", "O app.py tem um erro de sintaxe", "Falta instalar o app.py com pip"],
         "correta": 0,
         "porques": ["", "Se o Python não estivesse instalado, o erro seria que o comando python não foi reconhecido.", "Com erro de sintaxe o Python abriria o arquivo e mostraria SyntaxError.", "Arquivos .py seus não se instalam com pip."],
         "passos": ["A mensagem <code>can't open file</code> vem do próprio Python: então ele está instalado e rodou.",
                    "O que falhou foi achar o arquivo: <code>No such file or directory</code> quer dizer que app.py não está na pasta atual.",
                    "O mais comum é o terminal estar em outra pasta. Confira com <code>dir</code> (Windows) ou <code>ls</code> e use <code>cd</code> até a pasta certa."],
         "x": "Ler a mensagem de erro com calma mostra quem falhou: aqui o Python funcionou, e quem não foi achado foi o arquivo. Um nome de arquivo sem pasta é procurado na pasta atual do terminal."},
        {"k": "conceito", "pergunta": "No Windows aparece <code>'python' não é reconhecido como um comando interno</code>. Qual é a causa mais comum?",
         "opcoes": ["O Python não foi adicionado ao PATH na instalação", "O arquivo tem nome com acento", "Você esqueceu o print", "O computador está sem internet"],
         "correta": 0,
         "porques": ["", "Acento no nome de um arquivo não faria o terminal deixar de reconhecer o comando python.", "O print é código Python; o erro acontece antes, quando o terminal nem acha o programa python.", "O comando python roda no próprio computador: não depende de internet."],
         "passos": ["A mensagem diz que o terminal não achou nenhum programa chamado python.",
                    "O terminal procura programas nas pastas listadas no PATH.",
                    "Se a instalação não colocou a pasta do Python no PATH, o comando não é reconhecido."],
         "x": "O PATH é a lista de pastas onde o terminal procura programas. Reinstale marcando <i>Add python.exe to PATH</i> (ou use o comando <code>py</code>)."},
        {"k": "saida", "codigo": c('''
            print("Olá")
            print("mundo")
         '''),
         "opcoes": ["Olá\nmundo", "Olá mundo", "Olámundo", "mundo\nOlá"],
         "correta": 0,
         "porques": ["", "Para sair na mesma linha, com espaço, os dois textos precisariam estar no mesmo print: <code>print(\"Olá\", \"mundo\")</code>.", "Cada print termina pulando de linha, então os textos não ficam colados.", "Os prints rodam na ordem em que aparecem: de cima para baixo."],
         "passos": ["O Python roda as linhas de cima para baixo.",
                    "O 1º print mostra <code>Olá</code> e pula de linha.",
                    "O 2º mostra <code>mundo</code> na linha de baixo."],
         "x": "Por padrão, cada <code>print</code> termina com uma quebra de linha. Para mudar isso, existe o parâmetro <code>end</code>, como em <code>print(\"Olá\", end=\" \")</code>."},
        {"k": "saida", "codigo": c('''
            print(2 + 3)
            print("2 + 3")
         '''),
         "opcoes": ["5\n5", "2 + 3\n2 + 3", "5\n2 + 3", "SyntaxError"],
         "correta": 2,
         "porques": ["A 2ª linha tem aspas: é texto, e texto sai do jeito que foi escrito, sem fazer a conta.", "A 1ª linha não tem aspas: é uma conta, e o print mostra o resultado, 5.", "", "As duas linhas são válidas: uma conta e um texto."],
         "passos": ["<code>print(2 + 3)</code>: sem aspas, é uma conta. O Python calcula e mostra <code>5</code>.",
                    "Em <code>print(\"2 + 3\")</code>, entre aspas, é texto. Sai exatamente <code>2 + 3</code>."],
         "x": "Aspas transformam qualquer coisa em texto: o Python não calcula o que está dentro delas. Sem aspas, ele interpreta o que está escrito como código."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>Oi, Python!</code> na tela.",
         "codigo": c('''
            ____("Oi, Python!")
         '''),
         "opcoes": ["print", "echo", "show", "input"], "correta": 0, "saida": "Oi, Python!",
         "porques": ["", "<code>echo</code> é um comando do terminal, e não do Python: dá NameError.", "<code>show</code> não existe no Python: dá NameError.", "<code>input</code> mostra o texto como pergunta e espera a pessoa digitar; sem ninguém digitando, o programa para com erro."],
         "passos": ["A função que mostra coisas na tela é <code>print</code>.",
                    "Com ela, <code>print(\"Oi, Python!\")</code> mostra <code>Oi, Python!</code>."],
         "x": "<code>print</code> é a função de saída do Python: tudo o que você quer mostrar na tela passa por ela. Comandos de outros lugares, como o <code>echo</code> do terminal, não existem dentro do Python."},
        {"k": "erro", "codigo": c('''
            print("Rodando o programa")
            print("Versão 1.0)
            print("Fim")
         '''),
         "linha": 2, "correcao": 'print("Versão 1.0")', "saida": "Rodando o programa\nVersão 1.0\nFim",
         "passos": ["O Python lê o arquivo inteiro antes de rodar. Na linha 2, as aspas abertas antes de <code>Versão</code> nunca fecham.",
                    "Isso é um erro de sintaxe (<code>SyntaxError</code>): o programa nem começa, por isso nem a 1ª linha aparece.",
                    "Fechando as aspas, <code>print(\"Versão 1.0\")</code>, as três linhas rodam."],
         "x": "Erros de sintaxe são encontrados antes de o programa rodar: nada é executado, nem as linhas certas. A mensagem aponta a linha (ou a seguinte) em que o Python se perdeu."},
        {"k": "erro", "codigo": c('''
            nome = "Ana"
            Print("Olá,", nome)
            print("Tchau")
         '''),
         "linha": 2, "correcao": 'print("Olá,", nome)', "saida": "Olá, Ana\nTchau",
         "passos": ["O Python diferencia maiúsculas de minúsculas: <code>Print</code> e <code>print</code> são nomes diferentes.",
                    "A linha 1 roda, mas na linha 2 o nome <code>Print</code> não existe: <code>NameError</code>.",
                    "Com <code>print</code> minúsculo, sai <code>Olá, Ana</code> e depois <code>Tchau</code>."],
         "x": "No Python, maiúsculas importam em todos os nomes: funções, variáveis e palavras-chave. Um <code>NameError</code> costuma ser um nome digitado diferente do que existe."},
    ],

    "Entrada e saída de dados": [
        {"k": "saida", "codigo": c('''
            preco = 4.5
            qtd = 3
            print(f"Total: R$ {preco * qtd:.2f}")
         '''),
         "opcoes": ["Total: R$ 13.5", "Total: R$ 13.50", "Total: R$ {preco * qtd:.2f}", "Total: R$ 13,50"],
         "correta": 1,
         "porques": ["Sem formatação seria 13.5; o :.2f força duas casas.", "", "Com o f antes das aspas, o que está entre chaves é calculado.", "O Python usa ponto como separador decimal."],
         "passos": ["Com o <code>f</code> antes das aspas, o que está entre chaves é calculado: 4.5 * 3 = 13.5.",
                    "O <code>:.2f</code> formata o número com exatamente 2 casas decimais: <code>13.50</code>.",
                    "O resto do texto sai como está, e o número formatado entra no lugar das chaves."],
         "x": "Dentro das chaves a conta é feita (13.5) e <code>:.2f</code> mostra com duas casas: <code>13.50</code>."},
        {"k": "saida", "pergunta": "A pessoa digita <code>20</code>. O que aparece na tela?",
         "codigo": c('''
            idade = input("Idade: ")
            print(idade + idade)
         '''), "entradas": ["20"],
         "opcoes": ["Idade: 20\n40", "Idade: 20\n2020", "Idade: 20\nTypeError", "Idade: 20\n20 20"],
         "correta": 1,
         "porques": ["Para dar 40, seria preciso converter com int().", "", "Texto + texto é permitido: junta os dois.", "O + junta sem espaço."],
         "passos": ["<code>input()</code> mostra <code>Idade: </code> e devolve, como texto, o que a pessoa digitou: <code>\"20\"</code>.",
                    "Texto + texto junta os dois: <code>\"20\" + \"20\"</code> é <code>\"2020\"</code>.",
                    "Na tela: a linha <code>Idade: 20</code> (com o que foi digitado) e depois <code>2020</code>."],
         "x": "<code>input()</code> sempre devolve texto. <code>\"20\" + \"20\"</code> junta os textos: <code>2020</code>."},
        {"k": "saida", "codigo": c('''
            x = int("7") + 3
            y = "7" + "3"
            print(x, y)
         '''),
         "opcoes": ["10 10", "73 73", "10 73", "TypeError"],
         "correta": 2,
         "porques": ["O y junta textos: <code>\"7\" + \"3\"</code> dá <code>73</code>, e não 10.", "O x converte primeiro: <code>int(\"7\")</code> é o número 7, e 7 + 3 = 10.", "", "Nenhuma das contas mistura tipos: x soma números, e y junta textos."],
         "passos": ["<code>int(\"7\")</code> converte o texto no número 7; 7 + 3 = 10.",
                    "<code>\"7\" + \"3\"</code> junta dois textos: <code>\"73\"</code>.",
                    "O print separa os valores com um espaço: <code>10 73</code>."],
         "x": "O operador <code>+</code> soma números e junta textos: o resultado depende do tipo. Converter com <code>int()</code> ou <code>float()</code> antes da conta faz o texto virar número."},
        {"k": "saida", "codigo": c('''
            media = 7.456
            print(f"{media:.1f}")
            print(round(media, 2))
         '''),
         "opcoes": ["7.4\n7.45", "7.5\n7.46", "7.456\n7.456", "7.5\n7.45"],
         "correta": 1,
         "porques": ["O Python arredonda, e não corta: 7.456 com 1 casa é 7.5, e com 2 casas é 7.46.", "", "As duas linhas formatam: nenhuma mostra o número inteiro.", "A 1ª está certa, mas <code>round(7.456, 2)</code> arredonda o 6 da terceira casa para cima: 7.46."],
         "passos": ["<code>{media:.1f}</code> mostra com 1 casa, arredondando: 7.456 → 7.5.",
                    "<code>round(media, 2)</code> arredonda para 2 casas: 7.456 → 7.46.",
                    "Cada print sai numa linha: <code>7.5</code> e <code>7.46</code>."],
         "x": "Formatar com <code>:.nf</code> e usar <code>round(x, n)</code> arredondam do mesmo jeito. A diferença é que a formatação gera texto para mostrar, e o <code>round</code> devolve um número para continuar fazendo contas."},
        {"k": "saida", "codigo": c('''
            print(int("4.90"))
         '''),
         "opcoes": ["4", "4.9", "5", "ValueError"],
         "correta": 3,
         "porques": ["<code>int()</code> não corta texto com ponto; ele só cortaria um número, como em <code>int(4.90)</code>.", "<code>int()</code> nunca devolve número com casas decimais.", "<code>int()</code> não arredonda e, com texto com ponto, nem chega a converter.", ""],
         "passos": ["<code>int()</code> converte textos que representam números inteiros, como <code>\"4\"</code>.",
                    "<code>\"4.90\"</code> tem ponto decimal: não é um inteiro escrito.",
                    "O Python avisa com <code>ValueError</code>. Para esse caso, use <code>float(\"4.90\")</code>."],
         "x": "Converter texto exige que ele já tenha o formato certo: <code>int()</code> aceita só inteiros escritos, e <code>float()</code> aceita decimais. Para cortar as casas de um decimal escrito, converta duas vezes: <code>int(float(\"4.90\"))</code>."},
        {"k": "lacuna", "pergunta": "A pessoa digita 2 e depois 3. Complete para o programa mostrar a soma, <code>5</code>.",
         "codigo": c('''
            a = ____(input("a: "))
            b = int(input("b: "))
            print(a + b)
         '''), "entradas": ["2", "3"],
         "opcoes": ["int", "str", "float", "len"], "correta": 0, "saida": "a: 2\nb: 3\n5",
         "porques": ["", "<code>str</code> mantém o texto; depois, texto + número dá TypeError na soma.", "<code>float</code> funciona, mas a soma vira 5.0, e não 5.", "<code>len</code> mede o tamanho do texto <code>\"2\"</code>, que é 1: a soma daria 4."],
         "passos": ["<code>input()</code> devolve texto: <code>\"2\"</code>.",
                    "Para somar, o texto precisa virar número inteiro: <code>int(\"2\")</code> é 2.",
                    "Com b = 3, <code>a + b</code> mostra <code>5</code>."],
         "x": "Tudo o que vem do <code>input()</code> é texto. Antes de fazer conta, converta com <code>int()</code> (inteiros) ou <code>float()</code> (decimais)."},
        {"k": "lacuna", "pergunta": "Complete para mostrar <code>Preço: 3.50</code>.",
         "codigo": c('''
            preco = 3.5
            print(f"Preço: {preco____}")
         '''),
         "opcoes": [":.2f", ".2f", ":2f", ":.2"], "correta": 0, "saida": "Preço: 3.50",
         "porques": ["", "Sem os dois-pontos, <code>{preco.2f}</code> vira um nome inválido: SyntaxError.", "<code>:2f</code> define a largura mínima (2), e não as casas; sem o ponto, vale o padrão de 6 casas: 3.500000.", "<code>:.2</code> sem o f usa 2 algarismos significativos no total: 3.5."],
         "passos": ["Numa f-string, o formato vem depois de dois-pontos, dentro das chaves.",
                    "<code>.2f</code> quer dizer: número com 2 casas decimais fixas.",
                    "<code>{preco:.2f}</code> mostra <code>3.50</code>."],
         "x": "A formatação tem uma mini-linguagem: <code>{valor:.2f}</code> fixa 2 casas, <code>{valor:,}</code> separa milhares e <code>{valor:%}</code> mostra em porcentagem. O formato sempre vem depois dos dois-pontos."},
        {"k": "erro", "pergunta": "A pessoa digita 2.5 e 4. Em qual linha está o erro?",
         "codigo": c('''
            preco = float(input("Preço: "))
            qtd = int(input("Quantidade: "))
            total = preco * qtd
            print(f"Total: {total:.2f")
         '''), "entradas": ["2.5", "4"],
         "linha": 4, "correcao": 'print(f"Total: {total:.2f}")', "saida": "Preço: 2.5\nQuantidade: 4\nTotal: 10.00",
         "passos": ["Na linha 4, a chave aberta em <code>{total:.2f</code> nunca fecha antes das aspas.",
                    "Isso é erro de sintaxe: o programa nem começa a rodar, então nem pergunta o preço.",
                    "Com <code>{total:.2f}</code>, o programa mostra <code>Total: 10.00</code>."],
         "x": "Numa f-string, cada <code>{</code> precisa do seu <code>}</code>. Como é erro de sintaxe, ele impede o programa inteiro de rodar, mesmo estando na última linha."},
        {"k": "erro", "pergunta": "A pessoa digita 1.6 e 64. Em qual linha está o erro?",
         "codigo": c('''
            altura = float(input("Altura: "))
            peso = float(input("Peso: "))
            imc = peso / altura ** 2
            print("IMC:" round(imc, 1))
         '''), "entradas": ["1.6", "64"],
         "linha": 4, "correcao": 'print("IMC:", round(imc, 1))', "saida": "Altura: 1.6\nPeso: 64\nIMC: 25.0",
         "passos": ["Na linha 4, <code>\"IMC:\"</code> e <code>round(imc, 1)</code> estão lado a lado, sem nada entre eles.",
                    "No print, valores diferentes são separados por vírgula; sem ela, o Python não entende a linha: <code>SyntaxError</code>.",
                    "Com a vírgula, sai <code>IMC: 25.0</code> (64 / 1,6² = 25)."],
         "x": "Os argumentos de uma função são separados por vírgulas. O print mostra os valores na tela com um espaço entre eles."},
        {"k": "conceito", "pergunta": "Você leu duas notas, <code>n1</code> e <code>n2</code>, como números. Qual linha mostra a média com 1 casa?",
         "opcoes": ['<code>print(f"Média: {(n1 + n2) / 2:.1f}")</code>', '<code>print(f"Média: {n1 + n2 / 2:.1f}")</code>',
                    '<code>print("Média: {(n1 + n2) / 2:.1f}")</code>', '<code>print(f"Média: {(n1 + n2) / 2}:.1f")</code>'],
         "correta": 0,
         "porques": ["", "Sem parênteses, a divisão acontece antes da soma: n1 + (n2 / 2).", "Sem o f antes das aspas, as chaves saem como texto.", "O :.1f precisa ficar dentro das chaves."],
         "passos": ["Primeiro some, depois divida: os parênteses garantem a ordem, <code>(n1 + n2) / 2</code>.",
                    "O <code>f</code> antes das aspas faz o Python calcular o que está entre chaves.",
                    "O <code>:.1f</code>, dentro das chaves e depois da conta, mostra o resultado com 1 casa."],
         "x": "Parênteses garantem a soma antes da divisão, o <code>f</code> ativa as chaves e o <code>:.1f</code>, dentro delas, formata."},
    ],

    "Variáveis e tipos (int, float, str, bool)": [
        {"k": "saida", "codigo": c('''
            print(type(3 / 2))
            print(type(3 // 2))
         '''),
         "opcoes": ["<class 'int'>\n<class 'int'>", "<class 'float'>\n<class 'float'>", "<class 'float'>\n<class 'int'>", "<class 'int'>\n<class 'float'>"],
         "correta": 2,
         "porques": ["A divisão com <code>/</code> sempre devolve float, mesmo entre inteiros: 3 / 2 = 1.5.", "A divisão inteira <code>//</code> entre dois inteiros devolve int: 3 // 2 = 1.", "", "Está invertido: <code>/</code> dá float, e <code>//</code> dá int."],
         "passos": ["<code>3 / 2</code> é 1.5: a divisão comum sempre devolve float.",
                    "<code>3 // 2</code> é 1: a divisão inteira entre inteiros devolve int.",
                    "<code>type()</code> mostra o tipo: <code>&lt;class 'float'&gt;</code> e <code>&lt;class 'int'&gt;</code>."],
         "x": "No Python 3, <code>/</code> é sempre a divisão de verdade (float), e <code>//</code> é a divisão inteira, que arredonda para baixo. O resto da divisão é <code>%</code>."},
        {"k": "saida", "codigo": c('''
            a = "5"
            b = 2
            print(a * b)
         '''),
         "opcoes": ["10", "55", "TypeError", "5 5"],
         "correta": 1,
         "porques": ["Seria 10 se a fosse o número 5, sem aspas.", "", "Texto vezes inteiro é permitido: repete o texto.", "A repetição não coloca espaço."],
         "passos": ["<code>a</code> é o texto <code>\"5\"</code>, e <code>b</code> é o número 2.",
                    "Texto vezes inteiro repete o texto: <code>\"5\" * 2</code> = <code>\"55\"</code>.",
                    "O print mostra <code>55</code>."],
         "x": "Texto vezes número repete o texto: <code>\"5\" * 2</code> é <code>\"55\"</code>. O mesmo operador muda de comportamento conforme o tipo."},
        {"k": "saida", "codigo": c('''
            x = 10
            y = x
            x = x + 5
            print(x, y)
         '''),
         "opcoes": ["15 15", "15 10", "10 15", "10 10"],
         "correta": 1,
         "porques": ["<code>y = x</code> guardou o valor que x tinha naquele momento, 10. Mudar x depois não muda y.", "", "Os valores estão trocados: x virou 15, e y ficou com 10.", "x mudou: <code>x = x + 5</code> faz x valer 15."],
         "passos": ["<code>x = 10</code>, e <code>y = x</code> faz y valer 10.",
                    "<code>x = x + 5</code> calcula 15 e guarda em x. O y não é tocado.",
                    "O print mostra <code>15 10</code>."],
         "x": "Atribuir um número a outra variável copia o valor daquele momento: depois, as duas seguem independentes. (Com listas é diferente: as duas variáveis apontariam para a mesma lista.)"},
        {"k": "saida", "codigo": c('''
            print(bool(0), bool("0"), bool(""))
         '''),
         "opcoes": ["False False False", "False True False", "True True False", "False True True"],
         "correta": 1,
         "porques": ["<code>\"0\"</code> é um texto com um caractere, e todo texto não vazio é verdadeiro.", "", "<code>bool(0)</code> é False: zero é falso.", "<code>bool(\"\")</code> é False: o texto vazio é falso."],
         "passos": ["<code>bool(0)</code>: o número zero é falso, False.",
                    "<code>bool(\"0\")</code>: um texto com um caractere não é vazio, True.",
                    "<code>bool(\"\")</code>: o texto vazio é falso, False."],
         "x": "Em Python, valores “vazios” são falsos: 0, 0.0, o texto vazio, a lista vazia e None. Todo o resto é verdadeiro, inclusive o texto <code>\"0\"</code>."},
        {"k": "saida", "codigo": c('''
            print(int(3.99), round(3.99))
         '''),
         "opcoes": ["4 4", "3 4", "3 3", "3.99 4"],
         "correta": 1,
         "porques": ["<code>int()</code> não arredonda: corta as casas decimais, e 3.99 vira 3.", "", "<code>round()</code> arredonda: 3.99 está mais perto de 4.", "<code>int()</code> devolve um inteiro, sem casas: 3, e não 3.99."],
         "passos": ["<code>int(3.99)</code> joga fora a parte decimal: 3.",
                    "<code>round(3.99)</code> arredonda para o inteiro mais próximo: 4.",
                    "O print mostra <code>3 4</code>."],
         "x": "<code>int()</code> trunca (corta em direção ao zero), e <code>round()</code> arredonda. Para arredondar sempre para baixo ou sempre para cima, existem <code>math.floor</code> e <code>math.ceil</code>."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>13.5</code>.",
         "codigo": c('''
            texto = "12.5"
            numero = ____(texto)
            print(numero + 1)
         '''),
         "opcoes": ["float", "int", "str", "bool"], "correta": 0, "saida": "13.5",
         "porques": ["", "<code>int(\"12.5\")</code> dá ValueError: int() não aceita texto com ponto decimal.", "<code>str</code> mantém o texto, e texto + 1 dá TypeError.", "<code>bool(\"12.5\")</code> é True, e True + 1 vale 2."],
         "passos": ["<code>texto</code> é <code>\"12.5\"</code>: um decimal escrito como texto.",
                    "<code>float(\"12.5\")</code> converte em 12.5.",
                    "12.5 + 1 = <code>13.5</code>."],
         "x": "Para converter texto em número, escolha a função pelo formato: <code>float()</code> para decimais, <code>int()</code> para inteiros. Na dúvida, o <code>float</code> aceita os dois."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>True</code>.",
         "codigo": c('''
            idade = 18
            print(idade ____ 18)
         '''),
         "opcoes": ["==", "=", "!=", ">"], "correta": 0, "saida": "True",
         "porques": ["", "Um <code>=</code> sozinho guarda valor; dentro do print, ele vira um argumento com nome que o print não aceita: TypeError.", "<code>!=</code> pergunta se são diferentes: 18 != 18 é False.", "<code>&gt;</code> pergunta se é maior: 18 &gt; 18 é False."],
         "passos": ["Para perguntar se dois valores são iguais, use <code>==</code>.",
                    "<code>idade == 18</code> compara 18 com 18: verdadeiro.",
                    "O print mostra <code>True</code>."],
         "x": "<code>=</code> guarda um valor numa variável; <code>==</code> compara e devolve True ou False. Confundir os dois é um dos erros mais comuns de quem está começando."},
        {"k": "erro", "codigo": c('''
            nome = "Bia"
            idade = 25
            print("Oi, " + nome + "! Você tem " + idade + " anos.")
            print("Ano que vem:", idade + 1)
         '''),
         "linha": 3, "correcao": 'print("Oi, " + nome + "! Você tem " + str(idade) + " anos.")', "saida": "Oi, Bia! Você tem 25 anos.\nAno que vem: 26",
         "passos": ["Na linha 3, o <code>+</code> tenta juntar textos com <code>idade</code>, que é o número 25.",
                    "Texto + número não é permitido: <code>TypeError</code>.",
                    "Convertendo com <code>str(idade)</code>, tudo vira texto, e a frase sai inteira."],
         "x": "Para montar frases com números, a f-string é o caminho mais simples: <code>f\"Você tem {idade} anos.\"</code> converte sozinha. Com <code>+</code>, tudo precisa ser texto."},
        {"k": "erro", "codigo": c('''
            preco = 10
            desconto = 0.1
            if desconto = 0.1:
                print("Promoção!")
            print(preco * (1 - desconto))
         '''),
         "linha": 3, "correcao": "if desconto == 0.1:", "saida": "Promoção!\n9.0",
         "passos": ["Na linha 3, o <code>if</code> precisa de uma comparação.",
                    "<code>desconto = 0.1</code> é uma atribuição, que não pode ficar ali: SyntaxError.",
                    "Com <code>==</code>, a comparação é verdadeira, e o programa mostra <code>Promoção!</code> e <code>9.0</code>."],
         "x": "Dentro de um <code>if</code> vai sempre uma condição, algo que é True ou False. O Python proíbe a atribuição comum ali justamente para pegar esse engano."},
        {"k": "conceito", "pergunta": "Qual destes nomes de variável dá erro no Python?",
         "opcoes": ["<code>2nota</code>", "<code>nota_2</code>", "<code>_nota</code>", "<code>notaFinal</code>"],
         "correta": 0,
         "porques": ["", "<code>nota_2</code> é válido: números podem aparecer depois do primeiro caractere.", "<code>_nota</code> é válido: o sublinhado pode começar um nome.", "<code>notaFinal</code> é válido (o estilo recomendado no Python, porém, é <code>nota_final</code>)."],
         "passos": ["Nomes de variável podem ter letras, números e o sublinhado <code>_</code>.",
                    "O primeiro caractere não pode ser um número.",
                    "<code>2nota</code> começa com 2: é o único inválido."],
         "x": "Nome de variável não pode começar com número. Letras, números e <code>_</code> valem, desde que o primeiro caractere não seja um número."},
    ],

    "Operadores aritméticos": [
        {"k": "saida", "codigo": c('''
            print(2 + 3 * 4 ** 2)
         '''),
         "opcoes": ["50", "80", "146", "400"],
         "correta": 0,
         "porques": ["", "Isso seria (2 + 3) * 4 ** 2: a soma não vem antes.", "Isso seria 2 + (3 * 4) ** 2: a potência vale só para o 4.", "Isso seria fazer tudo da esquerda para a direita."],
         "passos": ["Primeiro a potência: 4 ** 2 = 16.",
                    "Depois a multiplicação: 3 * 16 = 48.",
                    "Por fim a soma: 2 + 48 = <code>50</code>."],
         "x": "A ordem das operações no Python é a da matemática: parênteses, potência, multiplicação e divisão, e por último soma e subtração. Na dúvida, use parênteses."},
        {"k": "saida", "codigo": c('''
            print(17 // 5, 17 % 5, 17 / 5)
         '''),
         "opcoes": ["3 2 3.4", "3.4 2 3.4", "3 3 3.4", "2 3 3.4"],
         "correta": 0,
         "porques": ["", "<code>17 // 5</code> é a divisão inteira: 3, sem as casas decimais.", "O resto de 17 por 5 é 2 (5 · 3 = 15, sobram 2), e não 3.", "Trocou os dois: 17 // 5 é 3 (quantas vezes o 5 cabe), e 17 % 5 é 2 (o que sobra)."],
         "passos": ["<code>17 // 5</code>: o 5 cabe 3 vezes em 17 (5 · 3 = 15).",
                    "<code>17 % 5</code>: sobram 17 − 15 = 2.",
                    "<code>17 / 5</code>: a divisão comum, 3.4."],
         "x": "Divisão inteira e resto andam juntos: <code>a == (a // b) * b + a % b</code>. Com eles dá para converter segundos em minutos, separar dígitos ou testar se um número é par."},
        {"k": "saida", "codigo": c('''
            print(-7 // 2)
         '''),
         "opcoes": ["-3", "-4", "-3.5", "3"],
         "correta": 1,
         "porques": ["Cortar as casas decimais daria −3, mas o <code>//</code> arredonda para baixo, e abaixo de −3,5 vem −4.", "", "−3.5 seria a divisão comum, com <code>/</code>.", "O sinal não some: −7 dividido por 2 é negativo."],
         "passos": ["−7 / 2 = −3,5.",
                    "O <code>//</code> arredonda sempre para baixo, na direção do menos infinito.",
                    "Para baixo de −3,5 vem <code>-4</code>."],
         "x": "A divisão inteira do Python arredonda para baixo (piso), e não em direção ao zero. Com números negativos isso faz diferença: −7 // 2 é −4, enquanto <code>int(-7 / 2)</code> seria −3."},
        {"k": "saida", "codigo": c('''
            print(2 ** 3 ** 2)
         '''),
         "opcoes": ["64", "512", "36", "12"],
         "correta": 1,
         "porques": ["64 seria (2 ** 3) ** 2: a potência é calculada da direita para a esquerda.", "", "36 seria (2 · 3) ** 2: não há multiplicação aqui.", "12 seria 2 · 3 · 2: <code>**</code> é potência, e não multiplicação."],
         "passos": ["Potências encadeadas são calculadas da direita para a esquerda.",
                    "Primeiro 3 ** 2 = 9.",
                    "Depois 2 ** 9 = <code>512</code>."],
         "x": "A potência é a única operação do Python que se agrupa da direita para a esquerda, como na matemática: 2 elevado a 3² é 2⁹. Na dúvida, use parênteses."},
        {"k": "saida", "codigo": c('''
            total = 125
            print(total // 60, "min", total % 60, "s")
         '''),
         "opcoes": ["2 min 5 s", "2 min 2 s", "5 min 2 s", "2.08 min 5 s"],
         "correta": 0,
         "porques": ["", "O resto de 125 por 60 é 5 (60 · 2 = 120), e não 2.", "Os valores trocaram: 125 // 60 é 2 (minutos), e 125 % 60 é 5 (segundos).", "<code>//</code> é a divisão inteira: 2, sem as casas decimais de 125 / 60."],
         "passos": ["<code>125 // 60</code>: cabem 2 minutos inteiros (120 segundos).",
                    "<code>125 % 60</code>: sobram 5 segundos.",
                    "O print mostra <code>2 min 5 s</code>."],
         "x": "Para converter uma quantidade em unidades maiores, a divisão inteira dá as unidades completas, e o resto dá o que sobra. Vale para segundos, centavos, horas e dias."},
        {"k": "lacuna", "pergunta": "Complete para testar se <code>n</code> é par (deve mostrar <code>True</code>).",
         "codigo": c('''
            n = 14
            print(n ____ 2 == 0)
         '''),
         "opcoes": ["%", "//", "/", "**"], "correta": 0, "saida": "True",
         "porques": ["", "<code>14 // 2</code> é 7, e 7 == 0 é False.", "<code>14 / 2</code> é 7.0, e 7.0 == 0 é False.", "<code>14 ** 2</code> é 196, e 196 == 0 é False."],
         "passos": ["Um número é par quando a divisão por 2 não deixa resto.",
                    "<code>14 % 2</code> é 0.",
                    "<code>0 == 0</code> é True."],
         "x": "O operador <code>%</code> (resto) é a forma padrão de testar divisibilidade: <code>n % 2 == 0</code> para par, <code>n % 3 == 0</code> para múltiplo de 3, e assim por diante."},
        {"k": "lacuna", "pergunta": "Complete para calcular a média de 6 e 9 (deve mostrar <code>7.5</code>).",
         "codigo": c('''
            a = 6
            b = 9
            media = ____
            print(media)
         '''),
         "opcoes": ["(a + b) / 2", "a + b / 2", "(a + b) // 2", "a + b // 2"], "correta": 0, "saida": "7.5",
         "porques": ["", "Sem parênteses, a divisão vem antes: 6 + 9 / 2 = 6 + 4.5 = 10.5.", "<code>//</code> descarta a parte decimal: 15 // 2 = 7.", "Sem parênteses e com divisão inteira: 6 + 9 // 2 = 6 + 4 = 10."],
         "passos": ["Some primeiro: os parênteses garantem <code>(a + b)</code> = 15.",
                    "Divida com <code>/</code>, que mantém a parte decimal: 15 / 2 = 7.5.",
                    "O print mostra <code>7.5</code>."],
         "x": "Na média, a soma precisa vir antes da divisão, e só os parênteses garantem isso. E a divisão comum, <code>/</code>, preserva o .5 que a divisão inteira jogaria fora."},
        {"k": "erro", "pergunta": "A média de 8 e 6 deveria dar 7.0, mas o programa mostra 11.0. Em qual linha está o erro?",
         "codigo": c('''
            nota1 = 8
            nota2 = 6
            media = nota1 + nota2 / 2
            print("Média:", media)
         '''),
         "linha": 3, "correcao": "media = (nota1 + nota2) / 2", "saida": "Média: 7.0",
         "passos": ["Na linha 3, a divisão é feita antes da soma: o Python calcula 8 + 6 / 2.",
                    "Isso dá 8 + 3.0 = 11.0, e não a média.",
                    "Com <code>(nota1 + nota2) / 2</code>, a soma vem primeiro: 14 / 2 = 7.0."],
         "x": "Quando o programa roda mas o resultado sai errado, o erro está na lógica, e não na sintaxe: aqui, na ordem das operações. Parênteses deixam a ordem explícita."},
        {"k": "erro", "pergunta": "A área de um quadrado de lado 4 é 16, mas o programa mostra 6. Qual linha está errada?",
         "codigo": c('''
            lado = 4
            area = lado ^ 2
            print("Área:", area)
         '''),
         "linha": 2, "correcao": "area = lado ** 2", "saida": "Área: 16",
         "passos": ["Na linha 2, <code>^</code> parece potência, mas no Python não é.",
                    "<code>^</code> é o ou-exclusivo bit a bit: 4 ^ 2 compara os bits (100 e 010) e dá 110, que é 6.",
                    "A potência é <code>**</code>: <code>lado ** 2</code> = 16."],
         "x": "No Python, potência é <code>**</code>. O <code>^</code>, que em outras ferramentas significa potência (como no Excel), aqui é uma operação de bits: não dá erro, só um resultado errado."},
        {"k": "conceito", "pergunta": "50 alunos vão ser divididos em grupos de 6. Qual operador diz quantos grupos completos dá para formar?",
         "opcoes": ["<code>//</code>", "<code>%</code>", "<code>/</code>", "<code>**</code>"],
         "correta": 0,
         "porques": ["", "% diz quantos sobram (2 alunos).", "/ dá 8.33…, um número quebrado.", "** é potência."],
         "passos": ["Grupos completos: quantas vezes o 6 cabe inteiro em 50.",
                    "A divisão inteira responde isso: 50 // 6 = 8 (6 · 8 = 48).",
                    "Sobram 50 % 6 = 2 alunos, que não formam um grupo completo."],
         "x": "“Quantos cabem inteiros?” é pergunta para <code>//</code>; “quanto sobra?” é para <code>%</code>. Os dois juntos descrevem a divisão completa."},
    ],

    "Usar módulos prontos (import)": [
        {"k": "saida", "codigo": c('''
            import math
            print(math.sqrt(16), math.floor(2.7), math.ceil(2.1))
         '''),
         "opcoes": ["4 2 3", "4.0 2 3", "4.0 3 2", "4.0 2.7 3"],
         "correta": 1,
         "porques": ["<code>math.sqrt</code> devolve sempre float: 4.0, e não 4.", "", "Trocou floor e ceil: <code>floor</code> arredonda para baixo (2), e <code>ceil</code>, para cima (3).", "<code>floor(2.7)</code> arredonda para baixo e devolve um inteiro: 2."],
         "passos": ["<code>math.sqrt(16)</code>: a raiz quadrada, devolvida como float, 4.0.",
                    "<code>math.floor(2.7)</code>: arredonda para baixo, 2.",
                    "<code>math.ceil(2.1)</code>: arredonda para cima, 3."],
         "x": "O módulo <code>math</code> reúne funções matemáticas prontas. <code>floor</code> (piso) e <code>ceil</code> (teto) arredondam sempre para baixo e para cima, respectivamente, e devolvem inteiros."},
        {"k": "saida", "codigo": c('''
            from math import pi
            print(round(pi, 2))
         '''),
         "opcoes": ["3.14", "3.1416", "3", "NameError"],
         "correta": 0,
         "porques": ["", "<code>round(pi, 2)</code> deixa 2 casas: 3.14. Com 4 casas seria 3.1416.", "Com o 2, o round mantém 2 casas; só <code>round(pi)</code> daria 3.", "<code>from math import pi</code> traz o nome pi para o programa: ele existe."],
         "passos": ["<code>from math import pi</code> deixa o nome <code>pi</code> disponível direto, sem <code>math.</code>.",
                    "<code>pi</code> vale 3.14159…",
                    "<code>round(pi, 2)</code> arredonda para 2 casas: <code>3.14</code>."],
         "x": "<code>from módulo import nome</code> traz um nome específico para o programa. É prático, mas, se você criar uma variável com o mesmo nome, ela passa a esconder a importada."},
        {"k": "saida", "codigo": c('''
            import math
            print(sqrt(25))
         '''),
         "opcoes": ["5.0", "5", "NameError", "25"],
         "correta": 2,
         "porques": ["Seria 5.0 com <code>math.sqrt(25)</code>. Sem o prefixo, o nome sqrt não existe.", "Mesmo com o prefixo, a raiz sairia como float (5.0); e sem ele dá erro.", "", "O código nem chega a calcular: o nome sqrt não foi definido."],
         "passos": ["<code>import math</code> cria só o nome <code>math</code>; as funções ficam dentro dele.",
                    "Na linha 2, <code>sqrt</code> sozinho não existe.",
                    "O Python para com <code>NameError</code>."],
         "x": "Com <code>import math</code>, tudo o que vem do módulo é acessado pelo prefixo: <code>math.sqrt</code>, <code>math.pi</code>. Para usar só o nome, é preciso <code>from math import sqrt</code>."},
        {"k": "saida", "codigo": c('''
            import math as m
            print(m.floor(-2.5))
         '''),
         "opcoes": ["-2", "-3", "-2.5", "NameError"],
         "correta": 1,
         "porques": ["−2 seria cortar as casas (em direção ao zero). O <code>floor</code> vai para baixo: −3.", "", "<code>floor</code> devolve um inteiro, sem casas decimais.", "<code>as m</code> cria o apelido <code>m</code> para o módulo: <code>m.floor</code> existe."],
         "passos": ["<code>import math as m</code> importa o módulo com o apelido <code>m</code>.",
                    "<code>m.floor</code> é o mesmo que <code>math.floor</code>: arredonda para baixo.",
                    "Abaixo de −2,5, o primeiro inteiro é <code>-3</code>."],
         "x": "Apelidos com <code>as</code> encurtam nomes longos, e alguns viraram padrão: <code>import numpy as np</code> e <code>import pandas as pd</code>."},
        {"k": "lacuna", "pergunta": "Complete para usar <code>sqrt</code> sem escrever <code>math.</code> antes.",
         "codigo": c('''
            ____ math import sqrt
            print(sqrt(9))
         '''),
         "opcoes": ["from", "import", "use", "include"], "correta": 0, "saida": "3.0",
         "porques": ["", "<code>import math import sqrt</code> não é uma frase válida do Python: SyntaxError.", "<code>use</code> não é palavra do Python (é de outras linguagens): SyntaxError.", "<code>include</code> é de C e C++, e não do Python: SyntaxError."],
         "passos": ["Para importar só um nome de um módulo, a forma é <code>from módulo import nome</code>.",
                    "<code>from math import sqrt</code> deixa <code>sqrt</code> disponível direto.",
                    "<code>sqrt(9)</code> mostra <code>3.0</code>."],
         "x": "Há duas formas de importar: <code>import math</code> (usa-se <code>math.sqrt</code>) e <code>from math import sqrt</code> (usa-se só <code>sqrt</code>). As duas carregam o mesmo módulo."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>2</code>.",
         "codigo": c('''
            import math
            print(math.____(2.9))
         '''),
         "opcoes": ["floor", "ceil", "round", "sqrt"], "correta": 0, "saida": "2",
         "porques": ["", "<code>ceil</code> arredonda para cima: 3.", "<code>round</code> é uma função embutida do Python, e não do módulo math: <code>math.round</code> dá AttributeError.", "<code>sqrt</code> é a raiz quadrada: √2,9 ≈ 1.70."],
         "passos": ["Para ir de 2.9 a 2, é preciso arredondar para baixo.",
                    "<code>math.floor</code> faz isso.",
                    "<code>math.floor(2.9)</code> mostra <code>2</code>."],
         "x": "<code>floor</code> e <code>ceil</code> moram no módulo math; <code>round</code> é embutido e funciona sem importar nada. Saber onde cada função mora evita o <code>AttributeError</code>."},
        {"k": "erro", "codigo": c('''
            import math
            raio = 3
            area = math.pi * raio ** 2
            print(round(area, 1))
            perimetro = 2 * math.Pi * raio
            print(round(perimetro, 1))
         '''),
         "linha": 5, "correcao": "perimetro = 2 * math.pi * raio", "saida": "28.3\n18.8",
         "passos": ["As linhas 1 a 4 rodam e mostram 28.3.",
                    "Na linha 5, <code>math.Pi</code> não existe: o nome certo é <code>math.pi</code>, minúsculo. O Python para com <code>AttributeError</code>.",
                    "Com <code>math.pi</code>, o perímetro sai 18.8."],
         "x": "<code>AttributeError</code> quer dizer que o objeto existe (aqui, o módulo math), mas não tem aquele nome dentro dele. Quase sempre é erro de digitação ou de maiúsculas."},
        {"k": "erro", "codigo": c('''
            from random import randint
            a = randint(1, 6)
            b = random.randint(1, 6)
            print(1 <= a <= 6 and 1 <= b <= 6)
         '''),
         "linha": 3, "correcao": "b = randint(1, 6)", "saida": "True",
         "passos": ["A linha 1 importa só o nome <code>randint</code>, e não o módulo random.",
                    "Na linha 3, <code>random.randint</code> usa o nome <code>random</code>, que não existe aqui: <code>NameError</code>.",
                    "Usando <code>randint(1, 6)</code>, como na linha 2, o programa mostra <code>True</code>."],
         "x": "O jeito de importar decide como o nome é escrito depois: com <code>from random import randint</code>, use <code>randint</code>; com <code>import random</code>, use <code>random.randint</code>. Misturar os dois dá <code>NameError</code>."},
        {"k": "conceito", "pergunta": "Você salvou seu arquivo como <code>random.py</code> e, dentro dele, escreveu <code>import random</code>. O que acontece?",
         "opcoes": ["O Python importa o seu próprio arquivo em vez do módulo, e as funções dele não existem", "Funciona normalmente", "O Python pergunta qual dos dois usar", "O Python baixa o módulo de novo"],
         "correta": 0,
         "porques": ["", "Não funciona: o import acha primeiro o seu próprio random.py, que não tem as funções do módulo.", "O Python não pergunta nada: usa o primeiro que encontra.", "O import nunca baixa nada da internet: ele procura arquivos no computador."],
         "passos": ["Ao fazer <code>import random</code>, o Python procura primeiro na pasta do programa.",
                    "Lá ele acha o seu <code>random.py</code> e importa esse arquivo, e não o módulo padrão.",
                    "Quando o código chama algo como <code>random.randint</code>, dá <code>AttributeError</code>: o seu arquivo não tem essa função."],
         "x": "O Python procura primeiro na pasta do programa. Por isso, nunca dê ao seu arquivo o nome de um módulo (random.py, math.py, json.py…)."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>import math</code> e <code>from math import sqrt</code>?",
         "opcoes": ["No primeiro você escreve <code>math.sqrt(...)</code>; no segundo, só <code>sqrt(...)</code>", "O segundo baixa o módulo da internet", "O primeiro só funciona depois de pip install", "Nenhuma: nos dois se escreve só <code>sqrt(...)</code>"],
         "correta": 0,
         "porques": ["", "Nenhuma das duas formas baixa nada: as duas usam o módulo que já está instalado.", "O math vem com o Python: nenhuma das formas precisa de pip install.", "Com <code>import math</code>, é preciso o prefixo: <code>math.sqrt(...)</code>."],
         "passos": ["<code>import math</code> cria o nome <code>math</code>, e as funções ficam dentro dele: <code>math.sqrt(16)</code>.",
                    "<code>from math import sqrt</code> cria o nome <code>sqrt</code> direto no programa: <code>sqrt(16)</code>.",
                    "Os dois carregam o mesmo módulo; muda só o nome que você usa."],
         "x": "<code>import math</code> traz o módulo inteiro e exige o prefixo. <code>from math import sqrt</code> traz só aquele nome, que fica disponível direto."},
    ],

    "Manipular textos (strings)": [
        {"k": "saida", "codigo": c('''
            s = "Python"
            print(s[1:4], s[-2:])
         '''),
         "opcoes": ["yth on", "Pyt on", "ytho on", "yth n"],
         "correta": 0,
         "porques": ["", "A contagem começa em 0: a posição 1 é o y, e não o P.", "O fim do fatiamento não entra: <code>s[1:4]</code> para antes da posição 4 (o o).", "<code>s[-2:]</code> pega as duas últimas letras: on."],
         "passos": ["Posições em <code>Python</code>: P = 0, y = 1, t = 2, h = 3, o = 4 e n = 5.",
                    "<code>s[1:4]</code> pega as posições 1, 2 e 3: <code>yth</code> (a 4 não entra).",
                    "<code>s[-2:]</code> pega da penúltima até o fim: <code>on</code>."],
         "x": "No fatiamento <code>s[início:fim]</code>, o início entra e o fim não. Índices negativos contam do fim: −1 é a última posição."},
        {"k": "saida", "codigo": c('''
            nome = "  ana silva  "
            print(nome.strip().title())
         '''),
         "opcoes": ["Ana silva", "Ana Silva", "  Ana Silva  ", "ANA SILVA"],
         "correta": 1,
         "porques": ["<code>title()</code> põe maiúscula na primeira letra de cada palavra, e não só na da primeira (isso seria o <code>capitalize()</code>).", "", "<code>strip()</code> tira os espaços das pontas antes do <code>title()</code>.", "<code>title()</code> deixa maiúscula só a inicial de cada palavra; tudo maiúsculo seria o <code>upper()</code>."],
         "passos": ["<code>strip()</code> tira os espaços das pontas: <code>\"ana silva\"</code>.",
                    "<code>title()</code> põe a inicial de cada palavra em maiúscula: <code>Ana Silva</code>.",
                    "Os métodos encadeados rodam da esquerda para a direita."],
         "x": "Métodos de string podem ser encadeados, porque cada um devolve uma string nova. Limpar espaços e padronizar maiúsculas é o primeiro passo comum ao tratar nomes digitados."},
        {"k": "saida", "codigo": c('''
            s = "banana"
            s.upper()
            print(s)
         '''),
         "opcoes": ["BANANA", "banana", "Banana", "None"],
         "correta": 1,
         "porques": ["<code>s.upper()</code> devolveu BANANA, mas ninguém guardou o resultado: s continua igual.", "", "Nada mudou a primeira letra: s continua exatamente como foi criado.", "s nunca recebeu None: a linha 2 não guarda nada em s."],
         "passos": ["Strings não mudam (são imutáveis): <code>s.upper()</code> cria uma cópia nova, em maiúsculas.",
                    "Essa cópia não foi guardada em lugar nenhum e se perde.",
                    "<code>s</code> continua <code>banana</code>."],
         "x": "Strings não mudam. <code>s.upper()</code> devolve uma cópia em maiúsculas, mas ninguém guardou essa cópia. O certo seria <code>s = s.upper()</code>."},
        {"k": "saida", "codigo": c('''
            frase = "eu gosto de IA"
            palavras = frase.split()
            print(len(palavras), "-".join(palavras))
         '''),
         "opcoes": ["4 eu-gosto-de-IA", "14 eu-gosto-de-IA", "4 eu gosto de IA", "1 eu-gosto-de-IA"],
         "correta": 0,
         "porques": ["", "14 é o número de caracteres da frase. <code>len(palavras)</code> conta os itens da lista: 4.", "O <code>join</code> usa o separador <code>\"-\"</code>: as palavras saem ligadas por hífens, e não por espaços.", "<code>split()</code> separa nos espaços: são 4 palavras, e não 1."],
         "passos": ["<code>split()</code> separa nos espaços: <code>['eu', 'gosto', 'de', 'IA']</code>.",
                    "<code>len(palavras)</code> conta os itens: 4.",
                    "<code>\"-\".join(palavras)</code> junta com hífen: <code>eu-gosto-de-IA</code>."],
         "x": "<code>split</code> e <code>join</code> são opostos: um quebra o texto numa lista, e o outro junta a lista num texto, com o separador que você escolher."},
        {"k": "saida", "codigo": c('''
            email = "ana@gmail.com"
            print(email.replace("gmail", "empresa"))
            print(email.find("@"))
         '''),
         "opcoes": ["ana@empresa.com\n3", "ana@empresa.com\n4", "ana@gmail.com\n3", "empresa\n3"],
         "correta": 0,
         "porques": ["", "As posições começam em 0: a, n e a ocupam 0, 1 e 2, e o @ está na 3.", "O <code>replace</code> devolve o texto já trocado, e é ele que vai para o print.", "O <code>replace</code> devolve o e-mail inteiro, só com o trecho trocado."],
         "passos": ["<code>replace(\"gmail\", \"empresa\")</code> devolve uma cópia com o trecho trocado: <code>ana@empresa.com</code>.",
                    "<code>find(\"@\")</code> devolve a posição da primeira ocorrência, contando do 0.",
                    "a, n e a ocupam 0, 1 e 2: o @ está na posição <code>3</code>."],
         "x": "Métodos como <code>replace</code> nunca alteram a string original: devolvem uma nova. E <code>find</code> devolve −1 quando não acha o trecho, o que permite testar se ele existe."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>DADOS</code>.",
         "codigo": c('''
            palavra = "dados"
            print(palavra.____())
         '''),
         "opcoes": ["upper", "capitalize", "lower", "title"], "correta": 0, "saida": "DADOS",
         "porques": ["", "<code>capitalize()</code> põe só a primeira letra em maiúscula: Dados.", "<code>lower()</code> põe tudo em minúsculas: dados.", "<code>title()</code> põe a inicial de cada palavra em maiúscula: Dados."],
         "passos": ["O resultado pedido, <code>DADOS</code>, tem todas as letras maiúsculas.",
                    "<code>upper()</code> devolve a string toda em maiúsculas.",
                    "<code>palavra.upper()</code> mostra <code>DADOS</code>."],
         "x": "Para comparar textos sem se importar com maiúsculas, padronize os dois lados com <code>lower()</code> (ou <code>upper()</code>) antes de comparar."},
        {"k": "lacuna", "pergunta": "Complete para juntar a lista e mostrar <code>a, b, c</code>.",
         "codigo": c('''
            letras = ["a", "b", "c"]
            print(____)
         '''),
         "opcoes": ['", ".join(letras)', 'letras.join(", ")', '", ".split(letras)', '" ".join(letras)'], "correta": 0, "saida": "a, b, c",
         "porques": ["", "Lista não tem o método <code>join</code>: ele pertence às strings. Dá AttributeError.", "<code>split</code> quebra um texto; ele não recebe uma lista: TypeError.", "O separador é o que vai entre os itens: com um espaço só, sai a b c, sem as vírgulas."],
         "passos": ["O <code>join</code> é chamado no separador e recebe a lista.",
                    "O separador pedido é vírgula com espaço: <code>\", \"</code>.",
                    "<code>\", \".join(letras)</code> mostra <code>a, b, c</code>."],
         "x": "O <code>join</code> parece invertido à primeira vista: o separador vem primeiro, e a lista entra como argumento. Os itens da lista precisam ser strings."},
        {"k": "erro", "pergunta": "Era para mostrar só os números do CPF (12345678900). Qual linha está errada?",
         "codigo": c('''
            cpf = "123.456.789-00"
            numeros = cpf.replace(".", "")
            numeros = cpf.replace("-", "")
            print(numeros)
         '''),
         "linha": 3, "correcao": 'numeros = numeros.replace("-", "")', "saida": "12345678900",
         "passos": ["A linha 2 tira os pontos e guarda o resultado em <code>numeros</code>.",
                    "A linha 3 parte de novo do <code>cpf</code> original, que ainda tem os pontos, e joga fora a troca anterior.",
                    "Partindo de <code>numeros</code>, as duas trocas se acumulam: <code>12345678900</code>."],
         "x": "Como strings não mudam, cada <code>replace</code> devolve uma cópia nova. Para aplicar várias trocas, encadeie a partir do resultado anterior, como em <code>cpf.replace(\".\", \"\").replace(\"-\", \"\")</code>."},
        {"k": "erro", "codigo": c('''
            nome = "maria"
            nome[0] = "M"
            print(nome)
         '''),
         "linha": 2, "correcao": 'nome = "M" + nome[1:]', "saida": "Maria",
         "passos": ["Na linha 2, o código tenta trocar a primeira letra da string.",
                    "Strings são imutáveis: não aceitam atribuição a uma posição. O Python para com <code>TypeError</code>.",
                    "O jeito é montar uma string nova: <code>\"M\" + nome[1:]</code> dá <code>Maria</code>."],
         "x": "Strings são imutáveis: toda alteração cria uma string nova. Já as listas são mutáveis e aceitam <code>lista[0] = ...</code>."},
        {"k": "conceito", "pergunta": "Qual expressão conta quantas vezes a letra a aparece em <code>\"banana\"</code>?",
         "opcoes": ['<code>"banana".count("a")</code>', '<code>len("banana")</code>', '<code>"banana".find("a")</code>', '<code>"banana".index("a")</code>'],
         "correta": 0,
         "porques": ["", "len conta todos os caracteres (6).", "find diz a posição da 1ª ocorrência (1).", "index também diz a posição da 1ª ocorrência."],
         "passos": ["O método que conta ocorrências é <code>count</code>.",
                    "<code>\"banana\".count(\"a\")</code> percorre o texto e conta os a: 3.",
                    "<code>find</code> e <code>index</code> só dizem onde fica o primeiro a (na posição 1)."],
         "x": "<code>count</code> conta as ocorrências: 3. <code>find</code> e <code>index</code> dizem onde aparece a primeira."},
    ],

    "Condicionais (if, elif, else)": [
        {"k": "saida", "codigo": c('''
            nota = 7
            if nota >= 9:
                print("A")
            elif nota >= 7:
                print("B")
            elif nota >= 5:
                print("C")
            else:
                print("D")
         '''),
         "opcoes": ["B", "B\nC", "C", "A\nB"],
         "correta": 0,
         "porques": ["", "Numa cadeia de elif, só o primeiro bloco verdadeiro roda: depois do B, os testes seguintes são pulados.", "7 &gt;= 7 é verdadeiro, então a cadeia para no B, antes de chegar ao teste do C.", "7 &gt;= 9 é falso: o A não sai."],
         "passos": ["<code>nota &gt;= 9</code>: 7 &gt;= 9 é falso.",
                    "<code>nota &gt;= 7</code>: 7 &gt;= 7 é verdadeiro. Sai <code>B</code>.",
                    "Achado um bloco verdadeiro, o resto da cadeia (o C e o else) é ignorado."],
         "x": "Numa cadeia <code>if/elif/else</code>, o Python testa de cima para baixo e roda só o primeiro bloco cuja condição é verdadeira. A ordem dos testes importa."},
        {"k": "saida", "codigo": c('''
            x = 4
            if x > 2:
                print("maior que 2")
            if x > 3:
                print("maior que 3")
            else:
                print("até 3")
         '''),
         "opcoes": ["maior que 2", "maior que 2\nmaior que 3", "maior que 3", "maior que 2\naté 3"],
         "correta": 1,
         "porques": ["Os dois <code>if</code> são independentes: depois do primeiro, o segundo também é testado, e 4 &gt; 3 é verdadeiro.", "", "O primeiro if também é verdadeiro (4 &gt; 2), e ele roda antes.", "4 &gt; 3 é verdadeiro, então o else do segundo if não roda."],
         "passos": ["1º if: 4 &gt; 2 é verdadeiro, e sai <code>maior que 2</code>.",
                    "O 2º if é independente e também é testado: 4 &gt; 3 é verdadeiro, e sai <code>maior que 3</code>.",
                    "O <code>else</code> pertence só ao 2º if e não roda."],
         "x": "Cada <code>if</code> começa uma decisão nova; só o <code>elif</code> continua a anterior. Dois <code>if</code> seguidos podem rodar os dois, e o <code>else</code> pertence apenas ao <code>if</code> logo acima dele."},
        {"k": "saida", "codigo": c('''
            idade = 16
            tem_autorizacao = True
            if idade >= 18 or tem_autorizacao:
                print("pode entrar")
            else:
                print("não pode")
         '''),
         "opcoes": ["pode entrar", "não pode", "pode entrar\nnão pode", "SyntaxError"],
         "correta": 0,
         "porques": ["", "Com <code>or</code>, basta uma das condições: a autorização é True, então a condição toda é verdadeira.", "if e else são exclusivos: só um dos dois blocos roda.", "A linha é válida: <code>or</code> junta duas condições."],
         "passos": ["<code>idade &gt;= 18</code>: 16 &gt;= 18 é False.",
                    "<code>tem_autorizacao</code> é True.",
                    "False or True é True: sai <code>pode entrar</code>."],
         "x": "<code>or</code> é verdadeiro quando pelo menos uma das condições é; <code>and</code> exige as duas. Escolher entre eles é decidir se uma condição basta ou se todas são obrigatórias."},
        {"k": "saida", "codigo": c('''
            a = 5
            print(a > 3 and not a == 5)
         '''),
         "opcoes": ["True", "False", "5", "None"],
         "correta": 1,
         "porques": ["<code>not a == 5</code> é False (porque a é 5), e com <code>and</code> uma parte falsa basta para dar False.", "", "Comparações devolvem True ou False, e não o valor de a.", "A expressão sempre devolve um booleano; None não aparece aqui."],
         "passos": ["<code>a &gt; 3</code>: 5 &gt; 3 é True.",
                    "<code>a == 5</code> é True, então <code>not a == 5</code> é False.",
                    "True and False é <code>False</code>."],
         "x": "O <code>not</code> inverte um booleano e é aplicado antes do <code>and</code> e do <code>or</code>. Com <code>and</code>, uma única parte falsa deixa tudo falso."},
        {"k": "lacuna", "pergunta": "Complete para mostrar <code>reprovado</code> quando a nota não chega a 5.",
         "codigo": c('''
            nota = 3
            if nota >= 5:
                print("aprovado")
            ____:
                print("reprovado")
         '''),
         "opcoes": ["else", "elif", "if", "else nota < 5"], "correta": 0, "saida": "reprovado",
         "porques": ["", "<code>elif</code> precisa de uma condição depois dele; sozinho, é erro de sintaxe.", "<code>if</code> também precisa de uma condição; sozinho, é erro de sintaxe.", "<code>else</code> não aceita condição: ele pega todo o resto. Escrever uma condição ali é erro."],
         "passos": ["O caso que falta é tudo o que não é <code>nota &gt;= 5</code>.",
                    "<code>else</code> cobre exatamente esse resto, sem condição.",
                    "Com nota 3, o if é falso, e o else mostra <code>reprovado</code>."],
         "x": "<code>else</code> é o “caso contrário”: não leva condição e roda quando nenhuma das anteriores foi verdadeira. Se o resto precisa de um teste, use <code>elif</code> com a condição."},
        {"k": "lacuna", "pergunta": "Vai à praia só se fizer mais de 25 graus <b>e</b> não estiver chovendo. Com 20 graus, deve sair <code>casa</code>. Qual peça completa?",
         "codigo": c('''
            temperatura = 20
            chovendo = False
            if temperatura > 25 ____ not chovendo:
                print("praia!")
            else:
                print("casa")
         '''),
         "opcoes": ["and", "or", "+", "&"], "correta": 0, "saida": "casa",
         "porques": ["", "Com <code>or</code>, bastaria não estar chovendo, e sairia praia! mesmo com 20 graus.", "<code>+</code> soma números; não junta condições. Aqui vira erro de sintaxe.", "<code>&amp;</code> é o “e” de bits; misturado com <code>not</code> desse jeito, vira erro de sintaxe."],
         "passos": ["As duas condições precisam valer ao mesmo tempo: calor <b>e</b> sem chuva.",
                    "Isso é <code>and</code>: 20 &gt; 25 é False, então tudo é False.",
                    "Cai no else: <code>casa</code>."],
         "x": "Em condições, use as palavras <code>and</code>, <code>or</code> e <code>not</code>. Os símbolos <code>&amp;</code> e <code>|</code> existem, mas são operações de bits (e, no pandas, servem para filtrar tabelas)."},
        {"k": "erro", "codigo": c('''
            senha = "abc123"
            if senha == "abc123"
                print("acesso liberado")
         '''),
         "linha": 2, "correcao": 'if senha == "abc123":', "saida": "acesso liberado",
         "passos": ["Na linha 2, a linha do <code>if</code> termina sem os dois-pontos.",
                    "Sem eles, o Python não sabe onde começa o bloco: <code>SyntaxError</code>, e nada roda.",
                    "Com <code>if senha == \"abc123\":</code>, o programa mostra <code>acesso liberado</code>."],
         "x": "Os dois-pontos abrem um bloco e aparecem no fim de <code>if</code>, <code>elif</code>, <code>else</code>, <code>for</code>, <code>while</code> e <code>def</code>. O bloco é o que vem recuado logo abaixo."},
        {"k": "erro", "pergunta": "Com saldo 50, um saque de 80 deveria ser negado, mas o programa autoriza. Qual linha está errada?",
         "codigo": c('''
            saldo = 50
            saque = 80
            if saque > saldo:
                print("saque autorizado")
            else:
                print("saldo insuficiente")
         '''),
         "linha": 3, "correcao": "if saque <= saldo:", "saida": "saldo insuficiente",
         "passos": ["O saque só pode ser autorizado quando cabe no saldo: saque menor ou igual ao saldo.",
                    "A linha 3 testa o contrário: <code>saque &gt; saldo</code> (80 &gt; 50 é True) autoriza justamente quando falta dinheiro.",
                    "Com <code>saque &lt;= saldo</code>, 80 &lt;= 50 é False, e sai <code>saldo insuficiente</code>."],
         "x": "Quando o programa faz o oposto do esperado, desconfie de uma condição invertida. Teste os dois lados: um caso que deve passar e um que deve ser barrado."},
        {"k": "conceito", "pergunta": "Qual condição testa \"x entre 1 e 10, incluindo os dois\"?",
         "opcoes": ["<code>1 &lt;= x &lt;= 10</code>", "<code>1 &lt; x &lt; 10</code>", "<code>x &gt;= 1 or x &lt;= 10</code>", "<code>x =&gt; 1 and x =&lt; 10</code>"],
         "correta": 0,
         "porques": ["", "Com &lt; puro, o 1 e o 10 ficam de fora.", "Com or, qualquer número passa (todo número é maior que 1 ou menor que 10).", "=&gt; e =&lt; não existem: é &gt;= e &lt;=."],
         "passos": ["“Incluindo os dois” pede <code>&lt;=</code> nas duas pontas.",
                    "O Python aceita a comparação encadeada: <code>1 &lt;= x &lt;= 10</code>.",
                    "Ela equivale a <code>x &gt;= 1 and x &lt;= 10</code>."],
         "x": "O Python aceita comparação encadeada: <code>1 &lt;= x &lt;= 10</code> é o mesmo que <code>x &gt;= 1 and x &lt;= 10</code>."},
        {"k": "conceito", "pergunta": "Num <code>if</code>, quais destes valores contam como falso?",
         "opcoes": ["<code>0</code>, <code>\"\"</code> (texto vazio), <code>[]</code> (lista vazia) e <code>None</code>", "Só a palavra <code>False</code>", "Qualquer número negativo", "O texto <code>\"False\"</code>"],
         "correta": 0,
         "porques": ["", "Não é só False: o zero, os textos e as coleções vazias e o None também contam como falsos.", "Números negativos são verdadeiros: só o zero é falso.", "O texto <code>\"False\"</code> não está vazio, então é verdadeiro."],
         "passos": ["Num <code>if</code>, qualquer valor é convertido para True ou False.",
                    "São falsos: <code>False</code>, o zero, os vazios (<code>\"\"</code>, <code>[]</code>, <code>{}</code>) e <code>None</code>.",
                    "Todo o resto é verdadeiro, inclusive −1 e o texto <code>\"False\"</code>."],
         "x": "Zero, vazios e None são falsos; quase todo o resto é verdadeiro. Até o texto \"False\" é verdadeiro, porque não está vazio."},
    ],

    "Condições aninhadas e elif": [
        {"k": "saida", "codigo": c('''
            logado = True
            admin = False
            if logado:
                if admin:
                    print("painel")
                else:
                    print("perfil")
            else:
                print("login")
         '''),
         "opcoes": ["painel", "perfil", "login", "perfil\nlogin"],
         "correta": 1,
         "porques": ["admin é False, então o if de dentro não roda.", "", "logado é True: o programa entra no primeiro bloco, e não no else de fora.", "Os dois else são de ifs diferentes, e só um caminho roda: perfil."],
         "passos": ["<code>logado</code> é True: entra no bloco de fora.",
                    "Lá dentro, <code>admin</code> é False: cai no else de dentro.",
                    "Sai <code>perfil</code>, e o else de fora não roda."],
         "x": "Num if aninhado, cada else pertence ao if com o mesmo recuo. O programa desce um caminho só: primeiro decide o de fora, depois o de dentro."},
        {"k": "saida", "codigo": c('''
            t = 25
            if t > 30:
                print("quente")
            elif t > 20:
                print("agradável")
            elif t > 10:
                print("frio")
            print("fim")
         '''),
         "opcoes": ["agradável\nfim", "agradável\nfrio\nfim", "agradável", "fim"],
         "correta": 0,
         "porques": ["", "Depois do primeiro bloco verdadeiro, a cadeia para: o teste do frio nem é feito.", "O <code>print(\"fim\")</code> está fora da cadeia (sem recuo) e sempre roda.", "25 &gt; 20 é verdadeiro: o agradável sai antes do fim."],
         "passos": ["25 &gt; 30 é falso.",
                    "25 &gt; 20 é verdadeiro: sai <code>agradável</code>, e o resto da cadeia é pulado.",
                    "O print sem recuo vem depois da cadeia: sai <code>fim</code>."],
         "x": "O recuo define o que pertence a cada bloco. Uma linha sem recuo depois de uma cadeia <code>if/elif</code> roda sempre, qualquer que tenha sido o caminho."},
        {"k": "saida", "codigo": c('''
            n = 0
            if n > 0:
                print("positivo")
            elif n < 0:
                print("negativo")
         '''),
         "opcoes": ["positivo", "negativo", "zero", "(nada aparece)"],
         "correta": 3,
         "porques": ["0 &gt; 0 é falso: zero não é positivo.", "0 &lt; 0 é falso: zero não é negativo.", "Não existe nenhum bloco que mostre zero: falta um else.", ""],
         "passos": ["<code>n &gt; 0</code>: 0 &gt; 0 é falso.",
                    "<code>n &lt; 0</code>: 0 &lt; 0 é falso.",
                    "Não há <code>else</code>, então nada é impresso."],
         "x": "Sem um <code>else</code>, pode acontecer de nenhum bloco rodar. Ao escrever uma cadeia, pense em todos os casos, inclusive nos de fronteira, como o zero."},
        {"k": "saida", "codigo": c('''
            x = 7
            if x % 2 == 0:
                print("par")
            elif x % 3 == 0:
                print("múltiplo de 3")
            else:
                print("outro")
         '''),
         "opcoes": ["par", "múltiplo de 3", "outro", "(nada aparece)"],
         "correta": 2,
         "porques": ["7 % 2 é 1, e não 0: 7 é ímpar.", "7 % 3 é 1, e não 0: 7 não é múltiplo de 3.", "", "Há um else no fim, então algum bloco sempre roda."],
         "passos": ["<code>7 % 2 == 0</code>: o resto é 1, então é falso.",
                    "<code>7 % 3 == 0</code>: o resto é 1, então é falso.",
                    "Nenhum teste passou: o <code>else</code> mostra <code>outro</code>."],
         "x": "Um <code>else</code> no fim garante que a cadeia sempre tem uma resposta: ele recolhe tudo o que os testes anteriores não pegaram."},
        {"k": "lacuna", "pergunta": "Com nota 95 o programa deve mostrar <code>A</code>. Qual palavra completa a segunda condição?",
         "codigo": c('''
            nota = 95
            if nota >= 90:
                conceito = "A"
            ____ nota >= 80:
                conceito = "B"
            else:
                conceito = "C"
            print(conceito)
         '''),
         "opcoes": ["elif", "if", "else", "else if"], "correta": 0, "saida": "A",
         "porques": ["", "Com um segundo <code>if</code>, começa uma decisão nova, que também roda: 95 &gt;= 80 é verdadeiro, e o A vira B.", "<code>else</code> não aceita condição: <code>else nota &gt;= 80</code> é erro de sintaxe.", "No Python não existe <code>else if</code>: a forma é <code>elif</code>."],
         "passos": ["Com nota 95, o primeiro teste passa e guarda <code>A</code>.",
                    "Com <code>elif</code>, os testes seguintes da cadeia são pulados.",
                    "O print mostra <code>A</code>."],
         "x": "<code>elif</code> é a contração de “else if” e continua a mesma decisão. Trocar por um <code>if</code> novo cria uma segunda decisão, que pode sobrescrever o resultado da primeira."},
        {"k": "lacuna", "pergunta": "Adulto sem ingresso deve ver <code>compre o ingresso</code>. Qual condição completa o if de dentro?",
         "codigo": c('''
            idade = 20
            tem_ingresso = False
            if idade >= 18:
                if ____:
                    print("entra")
                else:
                    print("compre o ingresso")
            else:
                print("menor de idade")
         '''),
         "opcoes": ["tem_ingresso", "not tem_ingresso", "idade >= 18", "tem_ingresso or idade > 18"], "correta": 0, "saida": "compre o ingresso",
         "porques": ["", "<code>not tem_ingresso</code> é True: deixaria entrar justamente quem não tem ingresso.", "<code>idade &gt;= 18</code> já foi testado no if de fora; repetido aqui, é sempre True, e o ingresso nunca seria conferido.", "Com <code>or</code>, a idade (20 &gt; 18) basta para entrar, mesmo sem ingresso."],
         "passos": ["O if de fora já confirmou a maioridade (20 &gt;= 18).",
                    "A pergunta de dentro é se a pessoa tem ingresso: <code>tem_ingresso</code>.",
                    "Como é False, cai no else de dentro: <code>compre o ingresso</code>."],
         "x": "Num if aninhado, o if de dentro só roda depois que o de fora passou. Então ele deve testar o que ainda falta saber, sem repetir a pergunta de fora."},
        {"k": "erro", "pergunta": "Com nota 95 deveria sair excelente, mas sai bom. Qual linha causa o problema?",
         "codigo": c('''
            nota = 95
            if nota >= 70:
                faixa = "bom"
            elif nota >= 90:
                faixa = "excelente"
            else:
                faixa = "melhorar"
            print(faixa)
         '''),
         "linha": 2, "correcao": "if 70 <= nota < 90:", "saida": "excelente",
         "passos": ["Com nota 95, o primeiro teste, <code>nota &gt;= 70</code>, já é verdadeiro.",
                    "A cadeia para ali (faixa = bom), e o <code>elif nota &gt;= 90</code> nunca chega a ser testado.",
                    "Limitando a faixa a <code>70 &lt;= nota &lt; 90</code>, o 95 passa para o teste do 90: <code>excelente</code>."],
         "x": "Com <code>&gt;=</code> numa cadeia de elif, teste do maior limite para o menor (o 90 antes do 70). Senão, o teste mais amplo pega todos os casos antes dos específicos."},
        {"k": "erro", "indentacao": True, "codigo": c('''
            chuva = True
            frio = False
            if chuva:
                if frio:
                    print("casaco e guarda-chuva")
                else:
                    print("só guarda-chuva")
                else:
                    print("dia livre")
         '''),
         "linha": 8, "correcao": "else:", "saida": "só guarda-chuva",
         "passos": ["O <code>else</code> da linha 8 deveria pertencer ao <code>if chuva</code>, que está sem recuo.",
                    "Recuado, ele fica no nível do <code>if frio</code>, que já tem um else: dois else para o mesmo if é <code>SyntaxError</code>.",
                    "Sem o recuo, ele volta ao nível do <code>if chuva</code>, e o programa mostra <code>só guarda-chuva</code>."],
         "x": "No Python, o recuo decide a qual <code>if</code> cada <code>else</code> pertence. Alinhe o <code>else</code> exatamente com o seu <code>if</code>."},
        {"k": "conceito", "pergunta": "Quando vale a pena colocar um <code>if</code> dentro de outro?",
         "opcoes": ["Quando a segunda pergunta só faz sentido se a primeira for verdadeira", "Sempre que houver mais de duas condições", "Nunca: é sempre melhor usar and", "Quando o programa tem laço"],
         "correta": 0,
         "porques": ["", "Várias condições independentes ficam melhores numa cadeia de elif ou combinadas com and e or.", "Às vezes o aninhamento é o mais claro: quando cada nível tem o seu próprio else.", "O laço não tem relação com o aninhamento de ifs."],
         "passos": ["Aninhar faz sentido quando a 2ª pergunta depende da 1ª: só se pergunta se é admin depois de saber que está logado.",
                    "Assim, cada nível pode ter o seu próprio else (por exemplo, login e, depois, perfil).",
                    "Se as perguntas são independentes, <code>and</code> ou <code>elif</code> deixam o código mais simples."],
         "x": "Exemplo: \"está logado?\" e, só então, \"é admin?\". Se as perguntas são independentes, <code>and</code> ou <code>elif</code> costumam ficar mais simples."},
        {"k": "conceito", "pergunta": "IMC: abaixo de 18.5 é magreza, abaixo de 25 é normal, abaixo de 30 é sobrepeso e o resto, obesidade. Usando <code>&lt;</code> numa cadeia de elif, qual ordem funciona?",
         "opcoes": ["&lt; 18.5, depois &lt; 25, depois &lt; 30, e else", "&lt; 30, depois &lt; 25, depois &lt; 18.5, e else", "Qualquer ordem dá o mesmo resultado", "&lt; 25, depois &lt; 18.5, depois &lt; 30, e else"],
         "correta": 0,
         "porques": ["", "Começando por &lt; 30, todo IMC abaixo de 30 cai logo ali, inclusive um 17, que é magreza.", "A ordem importa: a cadeia para no primeiro teste verdadeiro.", "Começando por &lt; 25, um IMC de 17 cairia em normal antes de chegar ao teste de magreza."],
         "passos": ["Numa cadeia de elif, roda o primeiro teste verdadeiro.",
                    "Com <code>&lt;</code>, o teste mais restrito é o de 18.5: ele precisa vir primeiro.",
                    "Depois vêm &lt; 25 e &lt; 30, e o else pega a obesidade."],
         "x": "Faixas numa cadeia de elif seguem uma regra: com <code>&lt;</code>, do menor limite para o maior; com <code>&gt;=</code>, do maior para o menor. Assim cada teste só recebe os casos que os anteriores deixaram passar."},
    ],

    "Laços (for, while)": [
        {"k": "saida", "codigo": c('''
            for i in range(2, 11, 3):
                print(i)
         '''),
         "opcoes": ["2\n5\n8", "2\n5\n8\n11", "3\n6\n9", "2\n3\n4"],
         "correta": 0,
         "porques": ["", "O fim do range não entra: 11 é o limite, e o último valor é 8.", "O range começa no primeiro argumento, 2, e não no passo.", "O terceiro argumento é o passo: os valores pulam de 3 em 3."],
         "passos": ["<code>range(2, 11, 3)</code>: começa em 2 e vai até antes de 11, de 3 em 3.",
                    "Valores: 2, 5 e 8 (o próximo seria 11, que não entra).",
                    "Cada um sai numa linha."],
         "x": "<code>range(início, fim, passo)</code> gera números do início até antes do fim. O fim nunca entra, o que deixa <code>range(n)</code> com exatamente n valores."},
        {"k": "saida", "codigo": c('''
            total = 0
            for n in [3, 1, 4]:
                total = total + n
            print(total)
         '''),
         "opcoes": ["8", "3\n4\n8", "4", "[3, 1, 4]"],
         "correta": 0,
         "porques": ["", "O print está fora do laço (sem recuo): roda uma vez só, no fim.", "4 é só o último item; o total acumula os três: 3 + 1 + 4.", "O print mostra o total, e não a lista."],
         "passos": ["total começa em 0.",
                    "A cada volta, soma o item: 0 + 3 = 3, 3 + 1 = 4 e 4 + 4 = 8.",
                    "Depois do laço, o print mostra <code>8</code>."],
         "x": "O padrão acumulador: uma variável começa em 0 antes do laço e recebe um pouco a cada volta. É a base de somas, médias e contagens."},
        {"k": "saida", "codigo": c('''
            x = 1
            while x < 20:
                x = x * 3
            print(x)
         '''),
         "opcoes": ["9", "27", "20", "81"],
         "correta": 1,
         "porques": ["Com 9, a condição 9 &lt; 20 ainda é verdadeira, e o laço dá mais uma volta: 27.", "", "x só assume potências de 3 (1, 3, 9, 27); o 20 é só o limite do teste.", "Com 27, a condição 27 &lt; 20 é falsa, e o laço para antes de chegar a 81."],
         "passos": ["x começa em 1: 1 &lt; 20, então x vira 3.",
                    "3 &lt; 20, e x vira 9; 9 &lt; 20, e x vira 27.",
                    "27 &lt; 20 é falso: o laço para, e o print mostra <code>27</code>."],
         "x": "O <code>while</code> testa a condição antes de cada volta. O valor final é o primeiro que deixa a condição falsa, e por isso pode passar do limite."},
        {"k": "saida", "codigo": c('''
            for epoca in range(2):
                for lote in range(3):
                    pass
                print("época", epoca, "lote", lote)
         '''),
         "opcoes": ["época 0 lote 2\népoca 1 lote 2", "época 1 lote 2", "época 0 lote 3\népoca 1 lote 3", "época 2 lote 3"],
         "correta": 0,
         "porques": ["", "O print está no laço de fora: roda uma vez por época, duas vezes.", "range(3) vai de 0 a 2: o último lote é 2, e não 3.", "range(2) vai de 0 a 1, e o print roda uma vez por época: épocas 0 e 1."],
         "passos": ["Para cada época (0 e 1), o laço de dentro percorre os lotes 0, 1 e 2.",
                    "Quando o laço de dentro termina, lote fica com o último valor, 2.",
                    "O print, no nível do laço de fora, mostra <code>época 0 lote 2</code> e depois <code>época 1 lote 2</code>."],
         "x": "Como no treino de um modelo: cada época percorre todos os lotes (0, 1, 2). O print fica no laço de fora e mostra o último lote de cada época."},
        {"k": "lacuna", "pergunta": "Complete para mostrar 10, 8, 6, 4 e 2, um por linha.",
         "codigo": c('''
            for i in range(10, 0, ____):
                print(i)
         '''),
         "opcoes": ["-2", "2", "-1", "0"], "correta": 0, "saida": "10\n8\n6\n4\n2",
         "porques": ["", "Com passo positivo, o range sobe: começando em 10 com fim 0, não há nenhum valor.", "Com passo −1, descem todos: 10, 9, 8, …, 1.", "Passo 0 nunca chegaria ao fim: o range recusa com ValueError."],
         "passos": ["Para descer de 10, o passo precisa ser negativo.",
                    "Para pular de 2 em 2, o passo é −2: 10, 8, 6, 4 e 2.",
                    "O fim, 0, não entra."],
         "x": "Para contar de trás para frente com <code>range</code>, use um passo negativo, com o início maior que o fim. Outra opção é <code>reversed(range(...))</code>."},
        {"k": "lacuna", "pergunta": "Complete para a contagem terminar: deve mostrar 3, 2, 1 e Fogo!",
         "codigo": c('''
            n = 3
            while n > 0:
                print(n)
                ____
            print("Fogo!")
         '''),
         "opcoes": ["n = n - 1", "n = n + 1", "n - 1", "n == n - 1"], "correta": 0, "saida": "3\n2\n1\nFogo!",
         "porques": ["", "Somando 1, n só cresce, e a condição <code>n &gt; 0</code> nunca fica falsa: laço infinito.", "<code>n - 1</code> calcula, mas não guarda: n continua 3 para sempre.", "<code>n == n - 1</code> só compara (dá False) e não muda n: laço infinito."],
         "passos": ["O while repete enquanto <code>n &gt; 0</code>.",
                    "Cada volta precisa diminuir n e guardar o resultado: <code>n = n - 1</code>.",
                    "n passa por 3, 2 e 1; com 0, o laço para, e sai <code>Fogo!</code>."],
         "x": "Todo <code>while</code> precisa de algo, dentro do laço, que leve a condição a ficar falsa. Se nada muda, o laço é infinito."},
        {"k": "erro", "indentacao": True, "codigo": c('''
            i = 0
            while i < 3:
                print("treino", i)
            i = i + 1
         '''),
         "linha": 4, "correcao": "    i = i + 1", "saida": "treino 0\ntreino 1\ntreino 2",
         "passos": ["A linha 4 está sem recuo: fica fora do while.",
                    "Dentro do laço só sobra o print, e i nunca muda: <code>treino 0</code> se repete para sempre.",
                    "Recuando a linha 4, ela entra no laço: i vai a 1, 2 e 3, e o laço termina."],
         "x": "No Python, é o recuo que diz o que está dentro do laço. Um laço infinito costuma ser uma linha de atualização fora do lugar."},
        {"k": "erro", "pergunta": "Deveria mostrar a soma de 1 a 4 (10), mas mostra 4. Qual linha está errada?",
         "codigo": c('''
            soma = 0
            for n in range(1, 5):
                soma = n
            print("Soma de 1 a 4:", soma)
         '''),
         "linha": 3, "correcao": "    soma = soma + n", "saida": "Soma de 1 a 4: 10",
         "passos": ["Na linha 3, <code>soma = n</code> troca o valor a cada volta, em vez de somar.",
                    "Depois da última volta, sobra só o último n: 4.",
                    "Com <code>soma = soma + n</code>, acumula 1 + 2 + 3 + 4 = 10."],
         "x": "Acumular é somar ao que já tinha: <code>soma = soma + n</code> (ou <code>soma += n</code>). Atribuir direto descarta o que veio antes."},
        {"k": "conceito", "pergunta": "Quantas vezes roda <code>for i in range(5, 15, 5)</code>?",
         "opcoes": ["2", "3", "10", "15"],
         "correta": 0,
         "porques": ["", "O 15 é o fim e não entra: os valores são só 5 e 10.", "10 é o tamanho do intervalo (15 − 5); com passo 5, cabem só 2 valores.", "15 é o fim do range, e não a quantidade de voltas."],
         "passos": ["Começa em 5 e soma 5 a cada volta.",
                    "Valores: 5 e 10. O próximo seria 15, que é o fim e não entra.",
                    "São 2 voltas."],
         "x": "O número de voltas de <code>range(a, b, p)</code> é quantos valores cabem de a até antes de b, de p em p. Para conferir, liste: <code>list(range(5, 15, 5))</code> dá <code>[5, 10]</code>."},
        {"k": "conceito", "pergunta": "Qual é o jeito mais simples de passar por cada nome da lista <code>nomes</code>?",
         "opcoes": ["<code>for nome in nomes:</code>", "<code>for i in nomes[i]:</code>", "<code>while nomes:</code>", "<code>for nomes in nome:</code>"],
         "correta": 0,
         "porques": ["", "<code>nomes[i]</code> usa um i que ainda não existe: dá NameError.", "<code>while nomes:</code> repete enquanto a lista não está vazia, sem percorrer os itens; como nada é removido, é infinito.", "Está invertido: a variável da volta vem primeiro, e a lista, depois do <code>in</code>."],
         "passos": ["O <code>for</code> do Python percorre qualquer coleção, item por item.",
                    "<code>for nome in nomes:</code> entrega um nome por volta, na variável <code>nome</code>.",
                    "Não é preciso índice nem contador."],
         "x": "O <code>for</code> percorre a lista entregando um item por volta. Não precisa de índice nem de contador."},
    ],

    "Repetir enquanto (while)": [
        {"k": "saida", "codigo": c('''
            saldo = 100
            meses = 0
            while saldo < 150:
                saldo = saldo * 1.25
                meses = meses + 1
            print(meses)
         '''),
         "opcoes": ["1", "2", "3", "150"],
         "correta": 1,
         "porques": ["Depois do 1º mês, o saldo é 125, que ainda é menor que 150: o laço dá mais uma volta.", "", "No 2º mês o saldo já é 156,25, e a condição fica falsa: não há 3ª volta.", "O print mostra a contagem de meses, e não o saldo (que nem fica exatamente em 150)."],
         "passos": ["Mês 1: 100 · 1,25 = 125 (ainda &lt; 150).",
                    "Mês 2: 125 · 1,25 = 156,25 (agora &gt;= 150).",
                    "A condição fica falsa, o laço para, e o print mostra <code>2</code>."],
         "x": "O <code>while</code> é o laço certo quando não se sabe de antemão quantas voltas serão: ele repete até a condição falhar. Uma variável contadora registra quantas foram."},
        {"k": "saida", "codigo": c('''
            n = 10
            while n > 10:
                print(n)
                n = n - 1
            print("fim")
         '''),
         "opcoes": ["fim", "10\nfim", "(nada aparece)", "10\n9\nfim"],
         "correta": 0,
         "porques": ["", "10 &gt; 10 é falso: o laço não roda nem uma vez, então o 10 não é impresso.", "O <code>print(\"fim\")</code> fica fora do laço e roda mesmo assim.", "O laço nem começa: 10 não é maior que 10."],
         "passos": ["Antes da 1ª volta, o while testa <code>n &gt; 10</code>: 10 &gt; 10 é falso.",
                    "Com a condição falsa logo de cara, o laço roda zero vezes.",
                    "O programa segue: sai só <code>fim</code>."],
         "x": "O <code>while</code> testa a condição antes de cada volta, inclusive da primeira. Se ela já começa falsa, o corpo do laço nunca roda."},
        {"k": "saida", "codigo": c('''
            x = 64
            passos = 0
            while x > 1:
                x = x // 2
                passos = passos + 1
            print(passos, x)
         '''),
         "opcoes": ["6 1", "5 2", "7 0", "6 0"],
         "correta": 0,
         "porques": ["", "Com x = 2, a condição 2 &gt; 1 ainda é verdadeira: há mais uma divisão, até 1.", "Com x = 1, a condição 1 &gt; 1 é falsa: o laço para antes de chegar a 0.", "O laço para quando x vale 1 (1 &gt; 1 é falso): x termina em 1, e não em 0."],
         "passos": ["x: 64 → 32 → 16 → 8 → 4 → 2 → 1, uma divisão por volta.",
                    "São 6 divisões, então passos = 6.",
                    "Com x = 1, 1 &gt; 1 é falso: o print mostra <code>6 1</code>."],
         "x": "Contar quantas vezes dá para dividir por 2 até chegar a 1 é calcular o logaritmo na base 2: 2⁶ = 64. É por isso que a busca binária é tão rápida."},
        {"k": "saida", "pergunta": "A pessoa digita 5, depois 3, depois 0. O que aparece na tela?",
         "codigo": c('''
            total = 0
            valor = int(input("Valor: "))
            while valor != 0:
                total = total + valor
                valor = int(input("Valor: "))
            print("Total:", total)
         '''), "entradas": ["5", "3", "0"],
         "opcoes": ["Valor: 5\nValor: 3\nValor: 0\nTotal: 8", "Valor: 5\nValor: 3\nTotal: 8", "Valor: 5\nValor: 3\nValor: 0\nTotal: 0", "Valor: 5\nValor: 3\nValor: 0\nTotal: 5"],
         "correta": 0,
         "porques": ["", "O 0 também é lido pelo input, então a linha <code>Valor: 0</code> aparece; ele só não entra na soma.", "O total acumula os valores lidos antes do 0: 5 + 3 = 8.", "O 3 também entra na soma: ele é lido dentro do laço e somado na volta seguinte."],
         "passos": ["Lê 5 antes do laço; 5 != 0, então soma (total = 5) e lê 3.",
                    "3 != 0: soma (total = 8) e lê 0.",
                    "0 != 0 é falso: o laço para sem somar o 0, e sai <code>Total: 8</code>."],
         "x": "Com um valor de parada (sentinela), o programa lê antes do laço e de novo no fim de cada volta. Assim o sentinela é testado antes de ser usado e nunca entra na conta."},
        {"k": "lacuna", "pergunta": "Complete para o laço repetir até acertar (deve mostrar <code>Acertou na tentativa 3</code>).",
         "codigo": c('''
            tentativas = 0
            acertou = False
            while ____:
                tentativas = tentativas + 1
                if tentativas == 3:
                    acertou = True
            print("Acertou na tentativa", tentativas)
         '''),
         "opcoes": ["not acertou", "acertou", "acertou == True", "tentativas < 5"], "correta": 0, "saida": "Acertou na tentativa 3",
         "porques": ["", "acertou começa False, então <code>while acertou</code> nem começa: tentativa 0.", "É o mesmo que <code>while acertou</code>: como começa False, o laço não roda.", "Esse laço não olha o acerto: segue até 5 tentativas."],
         "passos": ["O laço deve repetir enquanto ainda <b>não</b> acertou: <code>not acertou</code>.",
                    "Como acertou começa False, a condição é True, e o laço roda.",
                    "Na 3ª volta, acertou vira True; <code>not acertou</code> fica False, e sai <code>Acertou na tentativa 3</code>."],
         "x": "Um laço controlado por uma variável booleana (uma flag) repete enquanto a flag diz que ainda não terminou. Quando a flag muda dentro do laço, o próximo teste encerra."},
        {"k": "lacuna", "pergunta": "n deve dobrar até passar de 100. Complete para mostrar <code>128</code>.",
         "codigo": c('''
            n = 1
            while n <= 100:
                n = n ____ 2
            print(n)
         '''),
         "opcoes": ["*", "+", "**", "//"], "correta": 0, "saida": "128",
         "porques": ["", "Somar 2 anda de 2 em 2 (1, 3, 5, …): para em 101, o primeiro valor acima de 100.", "<code>1 ** 2</code> é 1: n nunca sai do lugar, e o laço é infinito.", "<code>1 // 2</code> é 0, e 0 // 2 é 0: n nunca passa de 100, e o laço é infinito."],
         "passos": ["Dobrar é multiplicar por 2: <code>n = n * 2</code>.",
                    "n passa por 1, 2, 4, 8, 16, 32, 64 e 128.",
                    "128 &lt;= 100 é falso: o laço para, e o print mostra <code>128</code>."],
         "x": "Para um while terminar, a atualização precisa levar a variável na direção da condição de saída. Um passo que não sai do lugar (como 1 ** 2) prende o laço para sempre."},
        {"k": "erro", "codigo": c('''
            contador = 10
            while contador > 0:
                print(contador)
                contador = contador + 1
            print("Decolar!")
         '''),
         "linha": 4, "correcao": "    contador = contador - 1", "saida": "10\n9\n8\n7\n6\n5\n4\n3\n2\n1\nDecolar!",
         "passos": ["A condição é <code>contador &gt; 0</code>, e o contador começa em 10.",
                    "Na linha 4, o contador aumenta a cada volta (10, 11, 12…), e a condição nunca fica falsa: laço infinito.",
                    "Subtraindo, com <code>contador = contador - 1</code>, ele chega a 0, e sai <code>Decolar!</code>."],
         "x": "Numa contagem regressiva, o passo precisa diminuir a variável até a condição de parada. Quando o laço não termina, confira se o passo anda na direção certa."},
        {"k": "erro", "pergunta": "A pessoa digita 0000 e depois 1234. Em qual linha está o erro?",
         "codigo": c('''
            senha = ""
            while senha = "1234":
                senha = input("Senha: ")
            print("Entrou!")
         '''), "entradas": ["0000", "1234"],
         "linha": 2, "correcao": 'while senha != "1234":', "saida": "Senha: 0000\nSenha: 1234\nEntrou!",
         "passos": ["Na linha 2, o <code>=</code> guarda valor e não pode ficar numa condição: <code>SyntaxError</code>.",
                    "A ideia é repetir enquanto a senha for diferente da certa: <code>!=</code>.",
                    "Com <code>senha != \"1234\"</code>, o programa pede 0000, pede 1234 e mostra <code>Entrou!</code>."],
         "x": "Num laço de validação, a condição descreve quando continuar pedindo: enquanto a resposta estiver errada. Por isso o teste usa <code>!=</code>."},
        {"k": "conceito", "pergunta": "Quais são as três partes de um while que termina?",
         "opcoes": ["Valor inicial, condição e um passo que muda a variável dentro do laço", "Um import, uma lista e um print", "Condição, break e else", "Só a condição; o Python cuida do resto"],
         "correta": 0,
         "porques": ["", "Nada disso é obrigatório num while: ele precisa de uma variável, de uma condição e de algo que mude a variável.", "break e else são opcionais; sem um passo que mude a variável, o laço não termina.", "O Python não muda a variável sozinho: sem um passo dentro do laço, a condição nunca muda."],
         "passos": ["Valor inicial: a variável começa com algo, como <code>n = 3</code>.",
                    "Condição: <code>while n &gt; 0</code> decide se dá mais uma volta.",
                    "Passo: <code>n = n - 1</code>, dentro do laço, leva a condição a ficar falsa."],
         "x": "Exemplo: <code>n = 3</code> (início), <code>while n &gt; 0</code> (condição) e <code>n = n - 1</code> (passo). Sem o passo, o laço não termina."},
        {"k": "conceito", "pergunta": "O que é um valor de parada (sentinela)?",
         "opcoes": ["Um valor especial, como 0 ou \"sair\", que avisa o laço para terminar", "O último número de um range", "Um erro que o Python mostra quando o laço é infinito", "A variável que conta as voltas"],
         "correta": 0,
         "porques": ["", "O fim de um range é um limite de contagem, e não um valor digitado que avisa a parada.", "O Python não avisa laços infinitos: eles simplesmente não terminam.", "A variável que conta as voltas é um contador; o sentinela é um valor de dado."],
         "passos": ["Às vezes não se sabe quantos dados vão chegar.",
                    "Combina-se um valor especial, como 0 ou “sair”, que nunca seria um dado de verdade.",
                    "O laço lê até receber esse valor e para, sem usá-lo na conta."],
         "x": "Útil quando você não sabe quantos dados virão: o laço lê até chegar o valor combinado. E o sentinela não entra na conta."},
    ],

    "Interromper laços (break) e f-strings": [
        {"k": "saida", "codigo": c('''
            for n in [4, 7, 0, 9]:
                if n == 0:
                    break
                print(n)
         '''),
         "opcoes": ["4\n7", "4\n7\n0", "4\n7\n9", "4"],
         "correta": 0,
         "porques": ["", "O break vem antes do print: quando n é 0, o laço acaba sem imprimir o 0.", "O break encerra o laço inteiro: o 9 nunca é visitado.", "O 7 também é impresso: só o 0 dispara o break."],
         "passos": ["n = 4: não é 0, imprime 4.",
                    "n = 7: não é 0, imprime 7.",
                    "n = 0: o <code>break</code> encerra o laço na hora; nem o 0 nem o 9 aparecem."],
         "x": "<code>break</code> sai do laço imediatamente, no meio da volta: o que vem depois dele no bloco não roda, e as voltas restantes são abandonadas."},
        {"k": "saida", "codigo": c('''
            nome = "Ana"
            nota = 8.456
            print(f"{nome}: {nota:.1f} ({nota:.0f})")
         '''),
         "opcoes": ["Ana: 8.5 (8)", "Ana: 8.4 (8)", "Ana: 8.5 (8.456)", "{nome}: 8.5 (8)"],
         "correta": 0,
         "porques": ["", "A formatação arredonda: 8.456 com 1 casa é 8.5, e não 8.4.", "<code>:.0f</code> mostra o número sem nenhuma casa decimal: 8, e não o valor original.", "Com o <code>f</code> antes das aspas, as chaves são trocadas pelos valores: o nome também aparece."],
         "passos": ["<code>{nome}</code> vira <code>Ana</code>.",
                    "<code>{nota:.1f}</code> arredonda para 1 casa: 8.5.",
                    "<code>{nota:.0f}</code> arredonda para nenhuma casa: 8."],
         "x": "Numa f-string, cada par de chaves pode ter o seu próprio formato. O mesmo valor pode aparecer várias vezes, com precisões diferentes."},
        {"k": "saida", "codigo": c('''
            i = 0
            while True:
                i = i + 1
                if i * i > 30:
                    break
            print(i)
         '''),
         "opcoes": ["5", "6", "30", "36"],
         "correta": 1,
         "porques": ["Com i = 5, 5 · 5 = 25 ainda não passa de 30: o laço continua.", "", "30 é só o limite do teste; o print mostra i.", "36 é i · i, mas o print mostra i, que é 6."],
         "passos": ["i aumenta de 1 em 1: 1, 2, 3, 4, 5…",
                    "5 · 5 = 25 não passa de 30; 6 · 6 = 36 passa.",
                    "O <code>break</code> sai com i = 6, e o print mostra <code>6</code>."],
         "x": "O padrão <code>while True</code> + <code>if</code> + <code>break</code> serve quando a condição de saída só pode ser testada no meio da volta, depois de calcular algo."},
        {"k": "saida", "codigo": c('''
            for i in range(3):
                for j in range(3):
                    if j == 1:
                        break
                    print(i, j)
         '''),
         "opcoes": ["0 0", "0 0\n1 0\n2 0", "0 0\n0 1\n1 0", "0 0\n1 0\n2 0\n3 0"],
         "correta": 1,
         "porques": ["O break sai só do laço de dentro; o de fora continua.", "", "Com j == 1 o break acontece antes do print.", "range(3) vai só até 2."],
         "passos": ["Para cada i (0, 1 e 2), o laço de dentro começa com j = 0 e imprime <code>i 0</code>.",
                    "Com j = 1, o <code>break</code> encerra só o laço de dentro, antes do print.",
                    "O laço de fora segue para o próximo i: saem <code>0 0</code>, <code>1 0</code> e <code>2 0</code>."],
         "x": "O <code>break</code> encerra apenas o laço onde ele está (o do j). O laço do i continua e faz as 3 voltas."},
        {"k": "saida", "codigo": c('''
            print(f"{3.14159:.3f}")
         '''),
         "opcoes": ["3.141", "3.142", "3.14", "3.1416"],
         "correta": 1,
         "porques": ["A formatação arredonda, e não corta: o 5 da quarta casa faz o 1 virar 2.", "", "<code>.3f</code> mostra 3 casas, e não 2.", "<code>.3f</code> mostra 3 casas, e não 4."],
         "passos": ["<code>:.3f</code> quer dizer 3 casas decimais.",
                    "Em 3.14159, a quarta casa é 5, então a terceira (1) sobe para 2.",
                    "Sai <code>3.142</code>."],
         "x": "Formatar com <code>.nf</code> arredonda para n casas e serve só para mostrar: o número guardado continua o mesmo, com todas as casas."},
        {"k": "lacuna", "pergunta": "A pessoa digita 4, 6 e 0. Complete para o programa mostrar a soma até o 0.",
         "codigo": c('''
            total = 0
            while True:
                v = int(input("N: "))
                if v == 0:
                    ____
                total = total + v
            print("Soma:", total)
         '''), "entradas": ["4", "6", "0"],
         "opcoes": ["break", "continue", "pass", "exit"], "correta": 0, "saida": "N: 4\nN: 6\nN: 0\nSoma: 10",
         "porques": ["", "<code>continue</code> volta ao começo do laço e pede outro número: o laço nunca termina.", "<code>pass</code> não faz nada: o 0 é somado, e o laço continua pedindo números.", "<code>exit</code> sem parênteses é só um nome, que não é chamado: não faz nada."],
         "passos": ["<code>while True</code> não termina sozinho: precisa de um <code>break</code>.",
                    "Quando v é 0, o <code>break</code> sai do laço antes de somar.",
                    "A soma fica 4 + 6 = 10, e sai <code>Soma: 10</code>."],
         "x": "Dentro de um laço, <code>break</code> sai, <code>continue</code> pula para a próxima volta e <code>pass</code> não faz nada. Só o <code>break</code> encerra um <code>while True</code>."},
        {"k": "lacuna", "pergunta": "Complete para mostrar <code>café: R$ 4.50</code>.",
         "codigo": c('''
            item = "café"
            preco = 4.5
            print(____"{item}: R$ {preco:.2f}")
         '''),
         "opcoes": ["f", "r", "s", "b"], "correta": 0, "saida": "café: R$ 4.50",
         "porques": ["", "<code>r</code> faz uma string crua, que só desliga os escapes com barra invertida: as chaves saem como texto.", "<code>s</code> não é um prefixo de string válido: SyntaxError.", "<code>b</code> faz bytes, e não f-string: sai <code>b'...'</code>, com as chaves como texto."],
         "passos": ["Para as chaves virarem valores, a string precisa ser uma f-string.",
                    "O prefixo é <code>f</code>, colado às aspas.",
                    "<code>{item}</code> vira café, e <code>{preco:.2f}</code> vira 4.50."],
         "x": "Prefixos mudam o tipo de string: <code>f</code> para f-strings (com chaves), <code>r</code> para strings cruas (úteis em expressões regulares e caminhos do Windows) e <code>b</code> para bytes."},
        {"k": "erro", "pergunta": "A pessoa digita 8, 6 e -1 (para sair). Em qual linha está o erro?",
         "codigo": c('''
            total = 0
            qtd = 0
            while True:
                n = float(input("Nota: "))
                if n < 0:
                    continue
                total = total + n
                qtd = qtd + 1
            print(f"Média: {total / qtd:.1f}")
         '''), "entradas": ["8", "6", "-1"],
         "linha": 6, "correcao": "        break", "saida": "Nota: 8\nNota: 6\nNota: -1\nMédia: 7.0",
         "passos": ["O −1 deveria encerrar a leitura, mas a linha 6 usa <code>continue</code>.",
                    "<code>continue</code> volta ao começo do laço e pede outra nota; como não há mais entradas, o programa quebra.",
                    "Com <code>break</code>, o laço termina e sai <code>Média: 7.0</code>, (8 + 6) / 2."],
         "x": "<code>continue</code> pula o resto da volta, mas o laço segue; <code>break</code> sai dele. Para encerrar ao ler um valor de parada, é <code>break</code>."},
        {"k": "erro", "codigo": c('''
            for tentativa in range(1, 4):
                print(f"Tentativa {tentativa}")
                if tentativa == 2:
                    print("Acertou!")
                    brake
         '''),
         "linha": 5, "correcao": "        break", "saida": "Tentativa 1\nTentativa 2\nAcertou!",
         "passos": ["As tentativas 1 e 2 aparecem, e também <code>Acertou!</code>.",
                    "Na linha 5, <code>brake</code> não é palavra do Python: é lido como um nome de variável, que não existe. <code>NameError</code>.",
                    "Com <code>break</code>, o laço termina depois do acerto."],
         "x": "Palavras-chave como <code>break</code> não podem ter erro de digitação: escritas errado, viram nomes comuns, e o Python só reclama quando a linha roda."},
        {"k": "conceito", "pergunta": "Por que todo <code>while True</code> precisa de um <code>break</code>?",
         "opcoes": ["Porque a condição True nunca fica falsa; sem break o laço não termina", "Porque o Python exige, senão dá erro de sintaxe", "Para o laço rodar mais rápido", "Não precisa: o while True para sozinho no fim da lista"],
         "correta": 0,
         "porques": ["", "Não é erro de sintaxe: um while True sem break é válido; ele só nunca termina.", "O break não acelera nada: ele encerra o laço.", "while True não percorre lista nenhuma: a condição é sempre verdadeira."],
         "passos": ["A condição de um <code>while True</code> é literalmente True: nunca fica falsa.",
                    "Então o laço só para se algo, dentro dele, mandar parar.",
                    "Esse algo é o <code>break</code>, normalmente dentro de um <code>if</code>."],
         "x": "<code>while True</code> é um laço sem condição de saída. O <code>break</code>, dentro de um <code>if</code>, é a porta de saída."},
    ],

    # ------------------------------------------------------------------ Estruturas de dados
    "Tuplas e conjuntos": [
        {"k": "saida", "codigo": c('''
            ponto = (3, 4)
            x, y = ponto
            print(x + y, len(ponto))
         '''),
         "opcoes": ["7 2", "(3, 4) 2", "34 2", "7 1"],
         "correta": 0,
         "porques": ["", "x e y recebem os números separados, e x + y soma os dois: 7.", "x e y são números, e não textos: + soma, e não junta.", "<code>len(ponto)</code> conta os itens da tupla: 2."],
         "passos": ["<code>x, y = ponto</code> desempacota: x = 3 e y = 4.",
                    "x + y = 7.",
                    "A tupla tem 2 itens: <code>len(ponto)</code> = 2."],
         "x": "Desempacotar distribui os itens de uma tupla (ou lista) em várias variáveis de uma vez. É o que acontece em <code>for i, valor in enumerate(lista)</code>."},
        {"k": "saida", "codigo": c('''
            cores = {"azul", "verde", "azul", "rosa"}
            print(len(cores))
         '''),
         "opcoes": ["4", "3", "2", "TypeError"],
         "correta": 1,
         "porques": ["Conjuntos não guardam repetidos: o segundo azul some.", "", "Só o azul se repete: sobram azul, verde e rosa.", "Criar um conjunto com textos é válido."],
         "passos": ["Um conjunto guarda cada valor uma vez só.",
                    "O segundo <code>\"azul\"</code> é descartado: ficam azul, verde e rosa.",
                    "<code>len(cores)</code> = 3."],
         "x": "Conjuntos guardam valores únicos, sem ordem. Converter uma lista em <code>set</code> é o jeito mais rápido de tirar repetidos ou de testar se um valor está presente."},
        {"k": "saida", "codigo": c('''
            a = {1, 2, 3, 4}
            b = {3, 4, 5}
            print(a & b, a - b)
         '''),
         "opcoes": ["{3, 4} {1, 2}", "{1, 2, 3, 4, 5} {1, 2}", "{3, 4} {5}", "{1, 2} {3, 4}"],
         "correta": 0,
         "porques": ["", "<code>&amp;</code> é a interseção (o que está nos dois), e não a união (que seria <code>|</code>).", "<code>a - b</code> é o que está em a e não em b: 1 e 2. O 5 seria <code>b - a</code>.", "Trocou os dois: a interseção é {3, 4}, e a diferença a − b é {1, 2}."],
         "passos": ["<code>a &amp; b</code>: os valores que estão nos dois, {3, 4}.",
                    "<code>a - b</code>: os de a que não estão em b, {1, 2}.",
                    "O print mostra <code>{3, 4} {1, 2}</code>."],
         "x": "Conjuntos fazem as operações da teoria dos conjuntos: <code>|</code> une, <code>&amp;</code> intersecta e <code>-</code> tira a diferença. Servem para comparar listas de clientes, de palavras ou de rótulos."},
        {"k": "saida", "codigo": c('''
            t = (1, 2, 3)
            t[0] = 10
            print(t)
         '''),
         "opcoes": ["(10, 2, 3)", "TypeError", "(1, 2, 3)", "[10, 2, 3]"],
         "correta": 1,
         "porques": ["Tuplas não aceitam troca de itens: a linha 2 dá erro antes do print.", "", "O print nem roda: a linha 2 para o programa com TypeError.", "Uma tupla não vira lista sozinha; e a troca dá erro."],
         "passos": ["<code>t</code> é uma tupla: depois de criada, não muda.",
                    "Na linha 2, <code>t[0] = 10</code> tenta trocar um item: <code>TypeError</code>.",
                    "O programa para ali; o print não roda."],
         "x": "Tupla é imutável: depois de criada, não dá para trocar itens. Por isso ela é ótima para dados que não devem mudar."},
        {"k": "lacuna", "pergunta": "Complete para listar quem está em pelo menos uma das turmas: <code>['ana', 'bia', 'caio', 'davi']</code>.",
         "codigo": c('''
            turma_a = {"ana", "bia", "caio"}
            turma_b = {"bia", "davi"}
            print(sorted(turma_a ____ turma_b))
         '''),
         "opcoes": ["|", "&", "-", "+"], "correta": 0, "saida": "['ana', 'bia', 'caio', 'davi']",
         "porques": ["", "<code>&amp;</code> é a interseção: só quem está nas duas turmas, a Bia.", "<code>-</code> é a diferença: quem está só na turma A, ana e caio.", "Conjuntos não se somam com <code>+</code>: dá TypeError."],
         "passos": ["“Pelo menos uma das turmas” é a união.",
                    "<code>turma_a | turma_b</code> junta os dois, sem repetir a Bia.",
                    "<code>sorted</code> devolve uma lista em ordem: <code>['ana', 'bia', 'caio', 'davi']</code>."],
         "x": "Traduzir a pergunta ajuda a escolher a operação: “em pelo menos um” é união (<code>|</code>), “nos dois” é interseção (<code>&amp;</code>) e “só no primeiro” é diferença (<code>-</code>)."},
        {"k": "lacuna", "pergunta": "Complete para contar quantos valores diferentes há na lista (deve mostrar <code>3</code>).",
         "codigo": c('''
            nums = [3, 1, 3, 2, 1, 3]
            unicos = ____(nums)
            print(len(unicos))
         '''),
         "opcoes": ["set", "list", "tuple", "sorted"], "correta": 0, "saida": "3",
         "porques": ["", "<code>list</code> copia a lista com os repetidos: 6 itens.", "<code>tuple</code> também mantém todos os itens: 6.", "<code>sorted</code> só ordena; os repetidos continuam: 6."],
         "passos": ["<code>set(nums)</code> cria um conjunto, que descarta os repetidos.",
                    "Sobram 1, 2 e 3.",
                    "<code>len(unicos)</code> = 3."],
         "x": "<code>len(set(lista))</code> é o jeito clássico de contar valores distintos. No pandas, a mesma ideia é o <code>nunique()</code>."},
        {"k": "erro", "codigo": c('''
            coordenadas = (10, 20)
            x, y, z = coordenadas
            print(len(coordenadas), x + y)
         '''),
         "linha": 2, "correcao": "x, y = coordenadas", "saida": "2 30",
         "passos": ["A tupla tem 2 valores, (10, 20).",
                    "Na linha 2, ela é desempacotada em 3 variáveis: <code>ValueError</code> (faltam valores).",
                    "Com <code>x, y = coordenadas</code>, a quantidade bate, e sai <code>2 30</code>."],
         "x": "No desempacotamento, o número de variáveis precisa ser igual ao de itens. Para pegar só alguns, use <code>*</code>: <code>x, *resto = valores</code>."},
        {"k": "erro", "codigo": c('''
            tags = {"python", "ia"}
            tags.append("dados")
            tags.add("ia")
            print(len(tags), sorted(tags))
         '''),
         "linha": 2, "correcao": 'tags.add("dados")', "saida": "3 ['dados', 'ia', 'python']",
         "passos": ["Na linha 2, <code>append</code> é método de lista; conjunto não tem: <code>AttributeError</code>.",
                    "Para conjuntos, o método é <code>add</code>.",
                    "Com <code>add</code>, o conjunto fica com dados, ia e python; o <code>add(\"ia\")</code> da linha 3 não muda nada, porque ia já está lá."],
         "x": "Cada tipo tem os seus métodos: listas usam <code>append</code>, e conjuntos usam <code>add</code>. Num conjunto, adicionar algo que já existe é ignorado, sem erro."},
        {"k": "conceito", "pergunta": "Por que funções costumam devolver tuplas, como <code>return minimo, maximo</code>?",
         "opcoes": ["Porque dá para devolver vários valores de uma vez e desempacotar: <code>a, b = f()</code>", "Porque tuplas são mais rápidas de imprimir", "Porque funções não podem devolver listas", "Porque a tupla se ordena sozinha"],
         "correta": 0,
         "porques": ["", "A velocidade de impressão não tem nada a ver: o motivo é devolver vários valores.", "Funções podem devolver listas, sim; a tupla é só o jeito natural de <code>return a, b</code>.", "Tuplas não se ordenam sozinhas: guardam os itens na ordem em que foram criados."],
         "passos": ["<code>return minimo, maximo</code> cria uma tupla com os dois valores.",
                    "Quem chama recebe a tupla e pode desempacotar: <code>a, b = f()</code>.",
                    "Assim uma função devolve vários resultados de uma vez."],
         "x": "<code>return a, b</code> cria uma tupla, e quem chama a função recebe cada valor numa variável."},
        {"k": "conceito", "pergunta": "Qual destes NÃO pode ser item de um conjunto?",
         "opcoes": ["<code>[1, 2]</code> (uma lista)", "<code>(1, 2)</code> (uma tupla)", "<code>\"texto\"</code>", "<code>3.5</code>"],
         "correta": 0,
         "porques": ["", "Tuplas são imutáveis: podem ser itens de um conjunto.", "Textos são imutáveis: podem ser itens de um conjunto.", "Números são imutáveis: podem ser itens de um conjunto."],
         "passos": ["Conjuntos organizam os itens por um código, o hash, que não pode mudar.",
                    "Por isso só aceitam itens imutáveis: números, textos e tuplas.",
                    "Uma lista pode mudar, então não entra: <code>TypeError: unhashable type: 'list'</code>."],
         "x": "Itens de conjunto precisam ser imutáveis. Lista pode mudar, então não entra (<code>TypeError: unhashable type</code>); tupla, texto e número entram."},
    ],

    "Listas e fatiamento": [
        {"k": "saida", "codigo": c('''
            v = [4, 5, 6, 7]
            v.append(v[-1] * 2)
            print(v[1:4])
         '''),
         "opcoes": ["[5, 6, 7]", "[4, 5, 6]", "[5, 6, 7, 14]", "IndexError"],
         "correta": 0,
         "porques": ["", "Os índices começam em 0, então o 1 já é o 5.", "O 14 entrou mesmo na lista, só que no fim, e a fatia não chega até lá.", "Fatiar fora do tamanho não dá erro; e aqui nem sai do tamanho."],
         "passos": ["<code>v[-1]</code> é o último, 7; o append coloca 14 no fim: [4, 5, 6, 7, 14].",
                    "<code>v[1:4]</code> pega as posições 1, 2 e 3 (a 4 não entra).",
                    "Sai <code>[5, 6, 7]</code>."],
         "x": "Uma fatia depende só das posições que ela pede, e não do tamanho da lista: <code>v[1:4]</code> sempre traz no máximo 3 itens, mesmo que a lista cresça."},
        {"k": "saida", "codigo": c('''
            nums = [10, 20, 30, 40, 50]
            print(nums[-2], nums[:2], nums[3:])
         '''),
         "opcoes": ["40 [10, 20] [40, 50]", "30 [10, 20] [40, 50]", "40 [10, 20, 30] [30, 40, 50]", "40 [10, 20] [50]"],
         "correta": 0,
         "porques": ["", "−2 é o penúltimo: 40. O 30 seria o −3.", "O fim da fatia não entra: <code>[:2]</code> pega só as posições 0 e 1; e <code>[3:]</code> começa na posição 3 (o 40).", "<code>[3:]</code> começa na posição 3, que é o 40, e vai até o fim: [40, 50]."],
         "passos": ["<code>nums[-2]</code>: o penúltimo, 40.",
                    "<code>nums[:2]</code>: do começo até antes da posição 2, [10, 20].",
                    "<code>nums[3:]</code>: da posição 3 até o fim, [40, 50]."],
         "x": "Num fatiamento, omitir o início significa “desde o começo”, e omitir o fim, “até o final”. Assim, <code>v[:k]</code> e <code>v[k:]</code> dividem a lista em duas partes, sem sobrepor."},
        {"k": "saida", "codigo": c('''
            a = [1, 2, 3]
            b = a[:]
            b.append(4)
            print(a, b)
         '''),
         "opcoes": ["[1, 2, 3, 4] [1, 2, 3, 4]", "[1, 2, 3] [1, 2, 3, 4]", "[1, 2, 3] [4]", "[1, 2, 3, 4] [1, 2, 3]"],
         "correta": 1,
         "porques": ["<code>a[:]</code> criou uma cópia: o append em b não chega até a.", "", "b é uma cópia inteira de a, com 1, 2 e 3, e o append só acrescenta o 4.", "Está invertido: quem recebeu o 4 foi b."],
         "passos": ["<code>b = a[:]</code> fatia a lista inteira e cria uma lista nova, uma cópia.",
                    "<code>b.append(4)</code> mexe só em b.",
                    "O print mostra <code>[1, 2, 3] [1, 2, 3, 4]</code>."],
         "x": "<code>a[:]</code> cria uma lista nova, uma cópia. Mexer em b não afeta a. Com <code>b = a</code>, as duas seriam a mesma lista."},
        {"k": "saida", "codigo": c('''
            v = [3, 1, 2]
            w = v.sort()
            print(v, w)
         '''),
         "opcoes": ["[1, 2, 3] [1, 2, 3]", "[3, 1, 2] [1, 2, 3]", "[1, 2, 3] None", "[3, 1, 2] None"],
         "correta": 2,
         "porques": ["<code>sort()</code> ordena a própria lista, mas devolve None: w não recebe a lista.", "Está invertido: <code>sort()</code> muda v, e w fica com None.", "", "<code>sort()</code> muda a própria lista: v fica ordenada."],
         "passos": ["<code>v.sort()</code> ordena v no lugar: v vira [1, 2, 3].",
                    "O método não devolve a lista: devolve <code>None</code>, que vai para w.",
                    "O print mostra <code>[1, 2, 3] None</code>."],
         "x": "<code>sort()</code> ordena a própria lista e devolve <code>None</code>. Para ganhar uma lista nova e ordenada, use <code>sorted(v)</code>."},
        {"k": "lacuna", "pergunta": "Complete para o programa mostrar <code>['maçã', 'uva', 'pera']</code>.",
         "codigo": c('''
            frutas = ["maçã", "uva"]
            frutas.____("pera")
            print(frutas)
         '''),
         "opcoes": ["append", "add", "insert", "push"], "correta": 0, "saida": "['maçã', 'uva', 'pera']",
         "porques": ["", "<code>add</code> é método de conjunto, e não de lista: AttributeError.", "<code>insert</code> precisa de dois argumentos, a posição e o item; com um só, dá TypeError.", "<code>push</code> é de outras linguagens (como o JavaScript): a lista do Python não tem."],
         "passos": ["Para colocar um item no fim da lista, o método é <code>append</code>.",
                    "<code>frutas.append(\"pera\")</code> acrescenta pera depois de uva.",
                    "Sai <code>['maçã', 'uva', 'pera']</code>."],
         "x": "Listas crescem com <code>append</code> (um item no fim), <code>extend</code> (vários itens) e <code>insert</code> (numa posição). Os três mudam a própria lista e devolvem None."},
        {"k": "lacuna", "pergunta": "Complete para mostrar os 3 primeiros: <code>[5, 8, 2]</code>.",
         "codigo": c('''
            nums = [5, 8, 2, 9, 1]
            print(nums[____])
         '''),
         "opcoes": [":3", "1:3", "0:2", "3:"], "correta": 0, "saida": "[5, 8, 2]",
         "porques": ["", "<code>1:3</code> começa na posição 1: pula o 5.", "<code>0:2</code> para antes da posição 2: fica sem o 2.", "<code>3:</code> pega da posição 3 até o fim: os dois últimos."],
         "passos": ["Os 3 primeiros estão nas posições 0, 1 e 2.",
                    "Como o fim da fatia não entra, ele é 3: <code>nums[:3]</code>.",
                    "Sai <code>[5, 8, 2]</code>."],
         "x": "Para pegar os k primeiros, use <code>v[:k]</code>; para os k últimos, <code>v[-k:]</code>. É assim que se separa treino e teste numa lista de exemplos."},
        {"k": "erro", "codigo": c('''
            nomes = ["Ana", "Bia", "Caio"]
            ultimo = nomes[3]
            print(ultimo)
         '''),
         "linha": 2, "correcao": "ultimo = nomes[-1]", "saida": "Caio",
         "passos": ["A lista tem 3 itens, nas posições 0, 1 e 2.",
                    "Na linha 2, <code>nomes[3]</code> pede uma posição que não existe: <code>IndexError</code>.",
                    "O último item é sempre <code>nomes[-1]</code>: <code>Caio</code>."],
         "x": "Numa lista de tamanho n, os índices vão de 0 a n − 1. Para o último, <code>-1</code> é mais seguro que calcular a posição."},
        {"k": "erro", "codigo": c('''
            notas = [7, 9, 6]
            notas = notas.append(10)
            print(len(notas))
         '''),
         "linha": 2, "correcao": "notas.append(10)", "saida": "4",
         "passos": ["Na linha 2, <code>notas.append(10)</code> muda a lista e devolve <code>None</code>.",
                    "Atribuindo, <code>notas</code> passa a valer None, e na linha 3 <code>len(None)</code> dá <code>TypeError</code>.",
                    "Chamando só <code>notas.append(10)</code>, a lista fica com 4 itens."],
         "x": "Métodos que alteram a lista no lugar (<code>append</code>, <code>sort</code>, <code>reverse</code>) devolvem None. Não guarde o resultado deles: use a própria lista depois."},
        {"k": "conceito", "pergunta": "Qual a diferença entre <code>v.sort()</code> e <code>sorted(v)</code>?",
         "opcoes": ["<code>v.sort()</code> muda a própria lista e devolve None; <code>sorted(v)</code> devolve uma lista nova e não mexe em v", "Nenhuma", "<code>sorted</code> só funciona com números", "<code>v.sort()</code> ordena do maior para o menor"],
         "correta": 0,
         "porques": ["", "Há diferença: um muda a lista e devolve None; o outro cria uma lista nova.", "<code>sorted</code> funciona com qualquer coisa comparável: números, textos, tuplas.", "Os dois ordenam do menor para o maior; para inverter, existe <code>reverse=True</code>."],
         "passos": ["<code>v.sort()</code> reorganiza a própria lista v e devolve None.",
                    "<code>sorted(v)</code> cria uma lista nova, ordenada, e deixa v como estava.",
                    "Os dois aceitam <code>reverse=True</code> e <code>key=...</code>."],
         "x": "Use <code>sorted(v)</code> quando quiser manter a original; use <code>v.sort()</code> quando puder alterar a própria lista."},
        {"k": "conceito", "pergunta": "Como saber se \"uva\" está na lista <code>frutas</code>?",
         "opcoes": ['<code>"uva" in frutas</code>', '<code>frutas.has("uva")</code>', '<code>frutas.find("uva")</code>', '<code>frutas["uva"]</code>'],
         "correta": 0,
         "porques": ["", "Listas não têm o método <code>has</code>.", "<code>find</code> é método de string, e não de lista.", "O índice de uma lista é um número; com um texto, dá TypeError."],
         "passos": ["O operador <code>in</code> testa se um valor está numa coleção.",
                    "<code>\"uva\" in frutas</code> percorre a lista e devolve True ou False.",
                    "Ele funciona também com strings, tuplas, conjuntos e dicionários (nas chaves)."],
         "x": "<code>in</code> é o teste de pertencimento do Python. Em listas, ele confere item por item; em conjuntos e dicionários, é instantâneo, mesmo com milhões de itens."},
    ],

    "Listas compostas (listas dentro de listas)": [
        {"k": "saida", "codigo": c('''
            m = [[1, 2, 3],
                 [4, 5, 6]]
            print(m[1][0], m[0][2], len(m))
         '''),
         "opcoes": ["4 3 2", "2 4 2", "4 3 3", "2 3 6"],
         "correta": 0,
         "porques": ["", "O primeiro índice é a linha, e o segundo, a coluna: m[1][0] é a linha 1, coluna 0 (o 4).", "<code>len(m)</code> conta as linhas, que são 2, e não as colunas.", "m[1][0] é 4 (linha 1, coluna 0), e <code>len(m)</code> conta 2 linhas, e não 6 números."],
         "passos": ["<code>m[1][0]</code>: a linha 1 é [4, 5, 6]; a posição 0 dela é 4.",
                    "<code>m[0][2]</code>: a linha 0 é [1, 2, 3]; a posição 2 é 3.",
                    "<code>len(m)</code> conta as listas de dentro (as linhas): 2."],
         "x": "Numa lista de listas, o primeiro índice escolhe a linha, e o segundo, a coluna. É a mesma ideia das matrizes, que o NumPy escreve como <code>m[1, 0]</code>."},
        {"k": "saida", "codigo": c('''
            m = [[1, 2], [3, 4], [5, 6]]
            total = 0
            for linha in m:
                total = total + linha[1]
            print(total)
         '''),
         "opcoes": ["12", "9", "21", "6"],
         "correta": 0,
         "porques": ["", "9 seria somar a 1ª coluna (1 + 3 + 5). <code>linha[1]</code> é a 2ª.", "21 é a soma de todos os números. O laço soma só um por linha.", "6 é só o último valor da 2ª coluna; o laço acumula os três."],
         "passos": ["O laço passa por cada linha: [1, 2], [3, 4] e [5, 6].",
                    "<code>linha[1]</code> pega o 2º número de cada uma: 2, 4 e 6.",
                    "Acumulando: 2 + 4 + 6 = 12."],
         "x": "Percorrer as linhas e pegar sempre a mesma posição é ler uma coluna. Com tabelas de verdade, o pandas faz isso direto: <code>df[\"coluna\"].sum()</code>."},
        {"k": "saida", "codigo": c('''
            linha = [0, 0]
            m = [linha, linha]
            m[0][0] = 7
            print(m)
         '''),
         "opcoes": ["[[7, 0], [0, 0]]", "[[7, 0], [7, 0]]", "[[7, 7], [0, 0]]", "[[0, 0], [0, 0]]"],
         "correta": 1,
         "porques": ["As duas linhas são a mesma lista: mudar uma muda a outra.", "", "m[0][0] muda só a posição 0 da linha; a posição 1 continua 0.", "A linha 3 muda a lista, sim: m[0][0] passa a valer 7."],
         "passos": ["<code>m = [linha, linha]</code> guarda duas referências para a mesma lista.",
                    "<code>m[0][0] = 7</code> muda essa lista: ela vira [7, 0].",
                    "As duas posições de m mostram a mesma lista: <code>[[7, 0], [7, 0]]</code>."],
         "x": "As duas linhas são a <b>mesma</b> lista, guardada duas vezes. Mudar uma é mudar a outra. Para linhas independentes, crie cada uma: <code>[[0, 0], [0, 0]]</code>."},
        {"k": "saida", "codigo": c('''
            grade = [[1, 2], [3, 4]]
            for linha in grade:
                for x in linha:
                    print(x * 10)
         '''),
         "opcoes": ["10\n20\n30\n40", "10\n30\n20\n40", "[10, 20]\n[30, 40]", "100"],
         "correta": 0,
         "porques": ["", "O laço de dentro termina uma linha inteira antes de passar para a próxima: 1 e 2, depois 3 e 4.", "Cada x é um número, e o print mostra um número por vez, e não listas.", "Não há soma: cada número é impresso multiplicado por 10."],
         "passos": ["O laço de fora pega a linha [1, 2]; o de dentro imprime 10 e 20.",
                    "Depois pega [3, 4]; o de dentro imprime 30 e 40.",
                    "Um número por linha: 10, 20, 30 e 40."],
         "x": "Em laços aninhados, o de dentro dá todas as suas voltas para cada volta do de fora. A ordem de visita é linha por linha, como na leitura de um texto."},
        {"k": "lacuna", "pergunta": "Complete para mostrar a nota da Bia, <code>9</code>.",
         "codigo": c('''
            tabela = [["Ana", 8], ["Bia", 9], ["Caio", 7]]
            print(tabela____)
         '''),
         "opcoes": ["[1][1]", "[1][2]", "[2][1]", "[1, 1]"], "correta": 0, "saida": "9",
         "porques": ["", "Cada linha tem só 2 itens (posições 0 e 1): a posição 2 não existe.", "A linha 2 é a do Caio, que tirou 7.", "Lista não aceita dois índices separados por vírgula (isso é do NumPy): TypeError."],
         "passos": ["A Bia está na linha 1 (a segunda): <code>[\"Bia\", 9]</code>.",
                    "A nota fica na coluna 1.",
                    "<code>tabela[1][1]</code> mostra <code>9</code>."],
         "x": "Em listas aninhadas, cada par de colchetes desce um nível: o primeiro escolhe a linha, e o segundo, o item dentro dela. A vírgula, como em <code>[1, 1]</code>, só funciona em arrays do NumPy."},
        {"k": "lacuna", "pergunta": "Complete para pegar a última coluna: <code>[3, 6]</code>.",
         "codigo": c('''
            m = [[1, 2, 3], [4, 5, 6]]
            coluna = []
            for linha in m:
                coluna.append(linha[____])
            print(coluna)
         '''),
         "opcoes": ["2", "1", "3", "0"], "correta": 0, "saida": "[3, 6]",
         "porques": ["", "A posição 1 é a coluna do meio: 2 e 5.", "Cada linha tem 3 itens, nas posições 0, 1 e 2: a 3 não existe.", "A posição 0 é a primeira coluna: 1 e 4."],
         "passos": ["Cada linha tem 3 itens, nas posições 0, 1 e 2.",
                    "A última coluna é a posição 2 (ou −1).",
                    "O laço junta linha[2] de cada linha: <code>[3, 6]</code>."],
         "x": "A última posição de uma sequência de tamanho n é n − 1. Usar <code>-1</code> evita contar e funciona com qualquer tamanho."},
        {"k": "erro", "pergunta": "Era para mexer só na cópia, mas m também muda (aparece 100). Qual linha causa isso?",
         "codigo": c('''
            m = [[1, 2], [3, 4]]
            copia = m
            copia[0][0] = 100
            print(m[0][0])
         '''),
         "linha": 2, "correcao": "copia = [m[0][:], m[1][:]]", "saida": "1",
         "passos": ["Na linha 2, <code>copia = m</code> não copia nada: os dois nomes apontam para a mesma lista.",
                    "Mudar <code>copia[0][0]</code> muda m também: aparece 100.",
                    "Copiando cada linha, com <code>[m[0][:], m[1][:]]</code>, a cópia fica independente, e m continua com 1."],
         "x": "<code>copia = m</code> não copia nada: são dois nomes para a mesma lista. E cuidado: nem <code>m[:]</code> resolve aqui, porque copia só a lista de fora. É preciso copiar cada linha."},
        {"k": "erro", "codigo": c('''
            m = [[5, 1], [2, 8]]
            maior = 0
            for linha in m:
                for x in m:
                    if x > maior:
                        maior = x
            print(maior)
         '''),
         "linha": 4, "correcao": "    for x in linha:", "saida": "8",
         "passos": ["Na linha 4, o laço de dentro percorre <code>m</code>, e não a linha atual.",
                    "Então cada x é uma lista, e <code>x &gt; maior</code> compara lista com número: <code>TypeError</code>.",
                    "Com <code>for x in linha:</code>, x são os números, e o maior é 8."],
         "x": "Em laços aninhados, o de dentro deve percorrer o item do laço de fora (a linha), e não a coleção inteira de novo. Nomes claros, como <code>linha</code> e <code>x</code>, ajudam a pegar o engano."},
        {"k": "conceito", "pergunta": "Numa lista de listas <code>m</code>, o que <code>m[2]</code> devolve?",
         "opcoes": ["A 3ª linha inteira (uma lista)", "O 3º número da primeira linha", "A 3ª coluna", "O número 2"],
         "correta": 0,
         "porques": ["", "O 3º número da primeira linha seria <code>m[0][2]</code>: dois índices.", "Uma coluna não sai com um índice só: é preciso pegar a mesma posição em cada linha.", "O índice é uma posição, e não um valor: m[2] devolve o que está na posição 2."],
         "passos": ["<code>m</code> é uma lista cujos itens são listas (as linhas).",
                    "Com um índice só, <code>m[2]</code> pega o item da posição 2: a 3ª linha inteira.",
                    "Para chegar a um número, é preciso um segundo índice, como <code>m[2][0]</code>."],
         "x": "Com um índice só, você pega uma linha inteira. Para um número, são dois índices: <code>m[2][0]</code>."},
        {"k": "conceito", "pergunta": "Uma imagem em tons de cinza de 28 × 28 pixels, guardada como lista de listas, tem quantos números?",
         "opcoes": ["784", "56", "28", "2"],
         "correta": 0,
         "porques": ["", "56 é 28 + 28: linhas e colunas se multiplicam, e não se somam.", "28 é o número de linhas (ou de números em cada linha).", "2 é o número de dimensões (linhas e colunas), e não de números."],
         "passos": ["São 28 linhas.",
                    "Cada linha tem 28 números, um por pixel.",
                    "Total: 28 × 28 = 784."],
         "x": "28 linhas com 28 números cada: 28 × 28 = 784. É assim que redes neurais recebem imagens (como no conjunto MNIST)."},
    ],

    "Dicionários": [
        {"k": "saida", "codigo": c('''
            aluno = {"nome": "Ana", "nota": 8}
            aluno["nota"] = 9
            aluno["curso"] = "IA"
            print(len(aluno), aluno["nota"])
         '''),
         "opcoes": ["3 9", "2 9", "3 8", "4 9"],
         "correta": 0,
         "porques": ["", "<code>aluno[\"curso\"] = \"IA\"</code> cria uma chave nova: passam a ser 3.", "<code>aluno[\"nota\"] = 9</code> troca o valor da nota: ela passa a valer 9.", "nota já existia: a linha 2 só troca o valor, sem criar outra chave."],
         "passos": ["O dicionário começa com 2 chaves: nome e nota.",
                    "<code>aluno[\"nota\"] = 9</code> troca o valor da chave existente.",
                    "<code>aluno[\"curso\"] = \"IA\"</code> cria uma chave nova: o <code>len</code> dá 3, e a nota é 9."],
         "x": "Atribuir a <code>d[chave]</code> serve para as duas coisas: se a chave existe, troca o valor; se não existe, cria. Chaves são únicas: nunca há duas iguais."},
        {"k": "saida", "codigo": c('''
            estoque = {"maçã": 3}
            print(estoque.get("pera", 0), estoque.get("maçã", 0))
         '''),
         "opcoes": ["0 3", "None 3", "KeyError", "pera 3"],
         "correta": 0,
         "porques": ["", "Sem o padrão, o <code>get</code> devolveria None; aqui o padrão informado é 0.", "<code>get</code> não quebra quando a chave falta: devolve o padrão.", "<code>get</code> devolve o valor (ou o padrão), e não a chave."],
         "passos": ["<code>estoque.get(\"pera\", 0)</code>: pera não existe, então devolve o padrão, 0.",
                    "<code>estoque.get(\"maçã\", 0)</code>: maçã existe, então devolve o valor, 3.",
                    "O print mostra <code>0 3</code>."],
         "x": "<code>get(chave, padrão)</code> devolve o padrão (0) quando a chave não existe, sem quebrar o programa."},
        {"k": "saida", "codigo": c('''
            precos = {"café": 4, "pão": 1}
            total = 0
            for item, preco in precos.items():
                total = total + preco
            print(total)
         '''),
         "opcoes": ["5", "café pão", "2", "TypeError"],
         "correta": 0,
         "porques": ["", "O laço soma os preços (os valores), e o print mostra o total.", "2 é o número de itens; o total soma os preços, 4 + 1.", "Somar números é válido: cada preco é um número."],
         "passos": ["<code>items()</code> entrega pares (chave, valor): (café, 4) e (pão, 1).",
                    "O laço desempacota cada par em item e preco e soma o preco.",
                    "0 + 4 + 1 = 5."],
         "x": "<code>for chave, valor in d.items()</code> é o jeito padrão de percorrer um dicionário quando você precisa dos dois. Para só os valores, há <code>d.values()</code>."},
        {"k": "saida", "codigo": c('''
            d = {"a": 1}
            print(d["b"])
         '''),
         "opcoes": ["None", "KeyError", "0", "b"],
         "correta": 1,
         "porques": ["Ler com colchetes não devolve None: quebra com KeyError. Quem devolve None é o <code>get</code>.", "", "Os colchetes não têm valor padrão: a chave falta, e o programa quebra.", "O print não mostra o nome da chave: tenta ler o valor dela, que não existe."],
         "passos": ["O dicionário só tem a chave \"a\".",
                    "<code>d[\"b\"]</code> pede uma chave que não existe.",
                    "Com colchetes, isso quebra o programa: <code>KeyError</code>."],
         "x": "Ler com colchetes uma chave que não existe quebra o programa (<code>KeyError</code>). Para ler com segurança: <code>d.get(\"b\")</code>."},
        {"k": "saida", "codigo": c('''
            cont = {}
            for p in "o gato e o rato".split():
                cont[p] = cont.get(p, 0) + 1
            print(cont["o"], len(cont))
         '''),
         "opcoes": ["2 4", "2 5", "1 4", "3 4"],
         "correta": 0,
         "porques": ["", "São 5 palavras, mas o “o” se repete: há 4 chaves diferentes.", "O “o” aparece duas vezes: em “o gato” e em “o rato”.", "O “o” aparece 2 vezes; o “e” é outra palavra."],
         "passos": ["<code>split()</code> separa: o, gato, e, o, rato.",
                    "<code>cont.get(p, 0) + 1</code> soma 1 à contagem de cada palavra (começando de 0).",
                    "“o” fica com 2, e há 4 palavras diferentes: <code>2 4</code>."],
         "x": "Contar com <code>d[k] = d.get(k, 0) + 1</code> é o padrão clássico. O módulo collections tem o <code>Counter</code>, que faz o mesmo numa linha: <code>Counter(palavras)</code>."},
        {"k": "lacuna", "pergunta": "Complete para mostrar <code>Ana 30</code> e <code>Bia 25</code>.",
         "codigo": c('''
            idades = {"Ana": 30, "Bia": 25}
            for nome in idades:
                print(nome, idades____)
         '''),
         "opcoes": ["[nome]", ".nome", "(nome)", "[0]"], "correta": 0, "saida": "Ana 30\nBia 25",
         "porques": ["", "Dicionários não têm atributos com o nome das chaves: AttributeError.", "Dicionário não é função: não dá para chamá-lo com parênteses (TypeError).", "Dicionário não tem posições: <code>[0]</code> procura a chave 0, que não existe (KeyError)."],
         "passos": ["Percorrer um dicionário com <code>for</code> entrega as chaves: Ana e Bia.",
                    "O valor de cada chave se lê com colchetes: <code>idades[nome]</code>.",
                    "Sai <code>Ana 30</code> e <code>Bia 25</code>."],
         "x": "Nos dicionários, os colchetes recebem a chave, e não uma posição. Por isso <code>d[0]</code> só funciona se 0 for, de fato, uma das chaves."},
        {"k": "lacuna", "pergunta": "Complete para ler \"batch\" e usar 32 se a chave não existir.",
         "codigo": c('''
            config = {"lr": 0.01, "epocas": 10}
            print(config.____("batch", 32))
         '''),
         "opcoes": ["get", "items", "keys", "find"], "correta": 0, "saida": "32",
         "porques": ["", "<code>items()</code> não recebe argumentos: com dois, dá TypeError.", "<code>keys()</code> também não recebe argumentos: TypeError.", "Dicionário não tem o método <code>find</code> (ele é de string): AttributeError."],
         "passos": ["<code>get(chave, padrão)</code> devolve o valor da chave, ou o padrão quando ela falta.",
                    "\"batch\" não está em config.",
                    "<code>config.get(\"batch\", 32)</code> devolve <code>32</code>."],
         "x": "Configurações com valores padrão são o uso clássico do <code>get</code>: quem não informa um parâmetro recebe o padrão, e o programa não quebra."},
        {"k": "erro", "codigo": c('''
            pessoa = {"nome": "Caio", "idade": 40}
            print(pessoa[nome])
         '''),
         "linha": 2, "correcao": 'print(pessoa["nome"])', "saida": "Caio",
         "passos": ["A chave do dicionário é o texto <code>\"nome\"</code>, com aspas.",
                    "Na linha 2, <code>pessoa[nome]</code>, sem aspas, procura uma variável chamada nome, que não existe: <code>NameError</code>.",
                    "Com <code>pessoa[\"nome\"]</code>, sai <code>Caio</code>."],
         "x": "Chaves de texto vão entre aspas. Sem aspas, o Python entende um nome de variável, o que só funciona quando existe uma variável guardando o texto da chave."},
        {"k": "erro", "pergunta": "Era para contar os votos ({'sim': 2, 'não': 1}), mas tudo fica 0. Qual linha está errada?",
         "codigo": c('''
            votos = {"sim": 0, "não": 0}
            for v in ["sim", "não", "sim"]:
                votos[v] + 1
            print(votos)
         '''),
         "linha": 3, "correcao": "    votos[v] = votos[v] + 1", "saida": "{'sim': 2, 'não': 1}",
         "passos": ["Na linha 3, <code>votos[v] + 1</code> calcula um número, mas o resultado não vai para lugar nenhum.",
                    "O dicionário nunca muda: tudo fica 0.",
                    "Com <code>votos[v] = votos[v] + 1</code>, a contagem é guardada: <code>{'sim': 2, 'não': 1}</code>."],
         "x": "Uma expressão sozinha numa linha é calculada e descartada. Para mudar algo, é preciso atribuir; <code>votos[v] += 1</code> é o atalho."},
        {"k": "conceito", "pergunta": "A resposta de uma API em JSON vira o quê no Python?",
         "opcoes": ["Dicionários e listas, que podem estar um dentro do outro", "Uma tupla", "Uma string que não dá para ler", "Um conjunto"],
         "correta": 0,
         "porques": ["", "JSON não tem tuplas: os arrays viram listas.", "Com <code>json.loads</code> (ou <code>resposta.json()</code>), o texto vira estruturas do Python, fáceis de ler.", "JSON não tem conjuntos: objetos viram dicionários, e arrays, listas."],
         "passos": ["Um objeto JSON (entre chaves) vira um dicionário do Python.",
                    "Um array JSON (entre colchetes) vira uma lista.",
                    "Como podem estar um dentro do outro, o acesso fica em cadeia: <code>dados[\"itens\"][0][\"nome\"]</code>."],
         "x": "Objetos JSON viram dicionários e arrays viram listas. Por isso <code>dados[\"itens\"][0][\"nome\"]</code> é tão comum."},
    ],

    "List comprehension": [
        {"k": "saida", "codigo": c('''
            print([x * x for x in range(1, 5)])
         '''),
         "opcoes": ["[1, 4, 9, 16]", "[0, 1, 4, 9, 16]", "[1, 4, 9, 16, 25]", "[2, 4, 6, 8]"],
         "correta": 0,
         "porques": ["", "O range começa em 1, e não em 0.", "O 5 é o fim do range e não entra.", "<code>x * x</code> é o quadrado, e não o dobro (que seria x * 2)."],
         "passos": ["<code>range(1, 5)</code> dá 1, 2, 3 e 4.",
                    "Cada x vira x * x: 1, 4, 9 e 16.",
                    "A list comprehension junta tudo numa lista."],
         "x": "Uma list comprehension, <code>[expressão for x in coleção]</code>, cria uma lista nova aplicando a expressão a cada item. É o atalho para o laço com append."},
        {"k": "saida", "codigo": c('''
            print([n for n in [3, 8, 5, 10] if n > 4])
         '''),
         "opcoes": ["[8, 5, 10]", "[8, 10]", "[5, 8, 10]", "[False, True, True, True]"],
         "correta": 0,
         "porques": ["", "5 &gt; 4 é verdadeiro: o 5 também entra.", "O filtro mantém a ordem original: o 8 vem antes do 5.", "O if no final filtra os itens; não troca cada um por True ou False."],
         "passos": ["O <code>if n &gt; 4</code> no final testa cada número.",
                    "O 3 fica de fora; 8, 5 e 10 passam.",
                    "A ordem original é mantida: <code>[8, 5, 10]</code>."],
         "x": "O <code>if</code> no fim de uma list comprehension funciona como um filtro: só os itens que passam no teste entram na lista nova, na ordem em que apareciam."},
        {"k": "saida", "codigo": c('''
            nomes = ["ana", "bia"]
            print([n.upper() for n in nomes])
         '''),
         "opcoes": ["['ANA', 'BIA']", "['Ana', 'Bia']", "ANA BIA", "[ANA, BIA]"],
         "correta": 0,
         "porques": ["", "<code>upper()</code> põe todas as letras em maiúsculas, e não só a primeira.", "O resultado é uma lista, e o print mostra os colchetes.", "Listas de textos são impressas com aspas em volta de cada texto."],
         "passos": ["Para cada nome, <code>n.upper()</code> cria a versão em maiúsculas.",
                    "A list comprehension junta os resultados numa lista nova.",
                    "O print de uma lista de textos mostra as aspas: <code>['ANA', 'BIA']</code>."],
         "x": "List comprehensions transformam cada item de uma coleção. A lista original fica intacta: a comprehension sempre cria uma lista nova."},
        {"k": "saida", "codigo": c('''
            print(["par" if n % 2 == 0 else "ímpar" for n in [1, 2, 3]])
         '''),
         "opcoes": ["['ímpar', 'par', 'ímpar']", "['par']", "['ímpar', 'ímpar']", "SyntaxError"],
         "correta": 0,
         "porques": ["", "O if/else na frente não filtra: escolhe o valor de cada item, e os três aparecem.", "O if/else na frente não descarta ninguém: o 2 vira par.", "if/else na frente da comprehension é válido."],
         "passos": ["A expressão <code>\"par\" if n % 2 == 0 else \"ímpar\"</code> é calculada para cada n.",
                    "1 → ímpar, 2 → par, 3 → ímpar.",
                    "Ninguém é filtrado: a lista tem 3 itens."],
         "x": "Aqui o if/else fica na <b>frente</b> e escolhe o que colocar para cada item. Ninguém é filtrado. O <code>if</code> no final, sem else, é que filtra."},
        {"k": "saida", "codigo": c('''
            print(len([x for x in range(10) if x % 3 == 0]))
         '''),
         "opcoes": ["3", "4", "10", "[0, 3, 6, 9]"],
         "correta": 1,
         "porques": ["O 0 também é múltiplo de 3 (0 % 3 é 0): são 4, e não 3.", "", "10 é o tamanho do range; o filtro deixa só os múltiplos de 3.", "Essa é a lista; o <code>len</code> mostra o tamanho dela."],
         "passos": ["<code>range(10)</code> vai de 0 a 9.",
                    "Passam no filtro os múltiplos de 3: 0, 3, 6 e 9.",
                    "O <code>len</code> conta: 4."],
         "x": "Combinar uma comprehension com <code>len</code> conta quantos itens passam num teste. Para só contar, <code>sum(1 for x in ... if ...)</code> faz o mesmo sem montar a lista."},
        {"k": "lacuna", "pergunta": "Complete para aplicar 10% de desconto: <code>[9.0, 18.0, 27.0]</code>.",
         "codigo": c('''
            precos = [10, 20, 30]
            com_desconto = [____ for p in precos]
            print(com_desconto)
         '''),
         "opcoes": ["p * 0.9", "p - 0.1", "p * 0.1", "precos * 0.9"], "correta": 0, "saida": "[9.0, 18.0, 27.0]",
         "porques": ["", "<code>p - 0.1</code> tira 10 centavos, e não 10%.", "<code>p * 0.1</code> é só o valor do desconto, 10% do preço.", "<code>precos * 0.9</code> tenta multiplicar a lista inteira por um decimal: TypeError."],
         "passos": ["10% de desconto é pagar 90% do preço.",
                    "90% é multiplicar por 0.9: <code>p * 0.9</code>.",
                    "10 → 9.0, 20 → 18.0 e 30 → 27.0."],
         "x": "Porcentagens viram multiplicações: aumentar 10% é multiplicar por 1.1, e dar 10% de desconto, por 0.9. Na comprehension, a conta é aplicada a cada item."},
        {"k": "lacuna", "pergunta": "Complete para ficar só com as palavras de mais de 2 letras: <code>['python', 'dados']</code>.",
         "codigo": c('''
            palavras = ["ia", "python", "dados", "ml"]
            longas = [p for p in palavras ____]
            print(longas)
         '''),
         "opcoes": ["if len(p) > 2", "if p > 2", "len(p) > 2", "if len(p) >= 2"], "correta": 0, "saida": "['python', 'dados']",
         "porques": ["", "<code>p &gt; 2</code> compara um texto com um número: TypeError.", "Sem o <code>if</code>, a condição fica solta no fim da comprehension: SyntaxError.", "Com <code>&gt;= 2</code>, as palavras de 2 letras (ia e ml) também passam."],
         "passos": ["O filtro vem no fim: <code>if</code> + condição.",
                    "“Mais de 2 letras” é <code>len(p) &gt; 2</code>.",
                    "Passam python e dados: <code>['python', 'dados']</code>."],
         "x": "O filtro de uma comprehension é um <code>if</code> comum: qualquer condição que dê True ou False serve, inclusive com funções como <code>len</code>."},
        {"k": "erro", "codigo": c('''
            nums = [1, 2, 3, 4]
            dobros = [for n in nums: n * 2]
            print(dobros)
         '''),
         "linha": 2, "correcao": "dobros = [n * 2 for n in nums]", "saida": "[2, 4, 6, 8]",
         "passos": ["Na linha 2, a comprehension foi escrita na ordem do laço comum, com dois-pontos: <code>SyntaxError</code>.",
                    "Na comprehension, a expressão vem primeiro, e não há dois-pontos.",
                    "Com <code>[n * 2 for n in nums]</code>, sai <code>[2, 4, 6, 8]</code>."],
         "x": "A ordem da list comprehension é: o que fazer, depois de onde tirar, depois o filtro: <code>[expressão for x in coleção if condição]</code>."},
        {"k": "erro", "pergunta": "Quem tira 5 ou mais é aprovado, então deveria aparecer 3 aprovadas de 4. Qual linha está errada?",
         "codigo": c('''
            notas = [7, 4, 9, 5]
            aprovadas = [n for n in notas if n > 5]
            print(len(aprovadas), "aprovadas de", len(notas))
         '''),
         "linha": 2, "correcao": "aprovadas = [n for n in notas if n >= 5]", "saida": "3 aprovadas de 4",
         "passos": ["“5 ou mais” inclui o 5.",
                    "A linha 2 usa <code>&gt; 5</code>, que deixa o 5 de fora: só 7 e 9 passam.",
                    "Com <code>&gt;= 5</code>, passam 7, 9 e 5: <code>3 aprovadas de 4</code>."],
         "x": "Limites são o lugar mais comum de erros: “maior que” é <code>&gt;</code>, e “a partir de” ou “ou mais” é <code>&gt;=</code>. Teste sempre o valor exato da fronteira."},
        {"k": "conceito", "pergunta": "Qual list comprehension faz o mesmo que este laço?",
         "codigo": c('''
            r = []
            for x in v:
                if x != 0:
                    r.append(1 / x)
         '''),
         "opcoes": ["<code>r = [1 / x for x in v if x != 0]</code>", "<code>r = [x != 0 for x in v if 1 / x]</code>", "<code>r = [1 / x if x != 0 for x in v]</code>", "<code>r = [for x in v if x != 0: 1 / x]</code>"],
         "correta": 0,
         "porques": ["", "Os papéis trocaram: a expressão é <code>1 / x</code>, e o filtro, <code>x != 0</code>. Assim, a lista teria True e False, e 1 / 0 ainda daria erro.", "if na frente exige um else; sem ele, é SyntaxError. O filtro vai no final.", "Essa é a ordem do laço comum, com dois-pontos: numa comprehension, é SyntaxError."],
         "passos": ["No laço, a expressão adicionada é <code>1 / x</code>, e o filtro é <code>x != 0</code>.",
                    "Na comprehension, a expressão vem primeiro, e o filtro, no final.",
                    "Fica <code>[1 / x for x in v if x != 0]</code>."],
         "x": "Leia como frase: \"1 / x, para cada x em v, se x for diferente de 0\". O que fazer vem primeiro; o filtro, no final."},
    ],
}
